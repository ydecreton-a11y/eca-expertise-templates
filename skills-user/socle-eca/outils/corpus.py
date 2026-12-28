#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fonds documentaire du dépôt ECA : inventaire, recherche plein texte, lecture intégrale.

Trois commandes (Python 3, bibliothèque standard ; pdftotext pour les PDF ;
LibreOffice et Tesseract, s'ils sont présents, pour les .doc et les scans) :

  corpus.py inventaire [--depuis AAAA-MM-JJ]
  corpus.py chercher "terme|synonyme" "autre notion" [--max 15] [--extraits 1] [--dossier aurep] [--ocr]
  corpus.py lire "fragment du nom" [--page 2] [--numerote] [--ocr]

- La recherche porte sur 100 % du texte de tous les fichiers du dépôt, hors
  skills, second cerveau et fichiers d'index. Elle ignore la casse et les
  accents. Un argument = une notion ; « | » sépare les synonymes.
- La lecture se fait par pages d'environ 24 000 caractères, jusqu'à la
  dernière : le bandeau dit combien de mots restent à lire.
- Le texte extrait est gardé en cache ; un fichier modifié est réextrait.
- Un PDF sans texte est signalé « SCAN » : « lire --ocr » ou « chercher --ocr »
  (environ une seconde par page, une seule fois par session ; les recherches
  suivantes l'incluent d'office).
- Un export de conversation avec un assistant est signalé : piste de recherche,
  jamais un précédent.
"""
import argparse, csv, datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata, zipfile
from concurrent.futures import ThreadPoolExecutor

RACINE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "eca-corpus")
EXCLUS_DOSSIERS = {".git", "skills-user", "skills", "archives", "00_Second_Cerveau", "node_modules"}
EXCLUS_FICHIERS = {"CLAUDE.md", "README.md", "INDEX-MODELES.md", "AGENTS.md"}
FORMATS = {".docx", ".doc", ".pdf", ".md", ".txt", ".xlsx", ".csv", ".pptx", ".rtf", ".odt"}
TAILLE_PAGE = 24000
VERSION = 3
EXPORT = re.compile(r"Generated on .{5,60}?\s+User\s*:", re.S)


def sans_accent(t):
    t = t.replace("\u2019", "'").replace("\u00a0", " ").replace("\u202f", " ").replace("œ", "oe").replace("Œ", "OE")
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()


def positions(t):
    """Pour chaque caractère du texte sans accent, sa position dans le texte d'origine."""
    pos = []
    for i, c in enumerate(t):
        pos.extend([i] * len(sans_accent(c)))
    return pos


def fichiers():
    for d, ds, fs in os.walk(RACINE):
        ds[:] = sorted(x for x in ds if x not in EXCLUS_DOSSIERS)
        for f in sorted(fs):
            if os.path.splitext(f)[1].lower() not in FORMATS or f.startswith("~$"):
                continue
            if f in EXCLUS_FICHIERS and os.path.abspath(d) == RACINE:
                continue
            yield os.path.join(d, f)


def _xml_docx(brut):
    x = brut.decode("utf-8", "ignore")
    x = re.sub(r"<w:tab[ /][^>]*>|<w:tab/>", "\t", x)
    x = re.sub(r"<w:br[^>]*/>", "\n", x)
    x = re.sub(r"</w:tc>", " | ", x)
    x = re.sub(r"</w:p>", "\n", x)
    x = re.sub(r"<w:delText[^>]*>.*?</w:delText>", "", x, flags=re.S)
    x = re.sub(r"<w:instrText[^>]*>.*?</w:instrText>", "", x, flags=re.S)
    x = re.sub(r"<[^>]+>", "", x)
    for a, b in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
        x = x.replace(a, b)
    return re.sub(r"\n{3,}", "\n\n", x)


def _docx(p):
    z = zipfile.ZipFile(p)
    noms = z.namelist()
    t = _xml_docx(z.read("word/document.xml"))
    for n, titre in (("word/footnotes.xml", "NOTES DE BAS DE PAGE"), ("word/endnotes.xml", "NOTES DE FIN"),
                     ("word/comments.xml", "COMMENTAIRES")):
        if n in noms:
            x = _xml_docx(z.read(n)).strip()
            if x:
                t += "\n\n[%s]\n%s" % (titre, x)
    return t


def _pptx(p):
    z = zipfile.ZipFile(p)
    num = lambda n: int(re.search(r"(\d+)", os.path.basename(n)).group(1))
    out = []
    for n in sorted((n for n in z.namelist() if re.match(r"ppt/(slides|notesSlides)/\w+\d+\.xml$", n)), key=num):
        x = re.sub(r"</a:p>", "\n", z.read(n).decode("utf-8", "ignore"))
        out.append("[%s]\n%s" % (os.path.basename(n), re.sub(r"<[^>]+>", "", x)))
    return "\n\n".join(out)


def _xlsx(p):
    try:
        import openpyxl
    except ImportError:
        return None
    out = []
    for f in openpyxl.load_workbook(p, data_only=True, read_only=True).worksheets:
        out.append("[Feuille %s]" % f.title)
        for l in f.iter_rows(values_only=True):
            if any(c is not None for c in l):
                out.append(" | ".join("" if c is None else str(c) for c in l))
    return "\n".join(out)


def _libreoffice(p, ext="txt:Text (encoded):UTF8"):
    so = shutil.which("soffice") or shutil.which("libreoffice")
    if not so:
        return None
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([so, "--headless", "-env:UserInstallation=file://%s/profil" % d, "--convert-to", ext, "--outdir", d, p],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
        for f in os.listdir(d):
            if f.endswith(".txt"):
                return open(os.path.join(d, f), encoding="utf-8", errors="ignore").read()
    return None


def _ocr(p):
    if not (shutil.which("pdftoppm") and shutil.which("tesseract")):
        return None
    env = dict(os.environ, OMP_THREAD_LIMIT="1")  # une page par cœur : deux fois plus rapide
    page = lambda f: subprocess.run(["tesseract", f, "-", "-l", "fra"], capture_output=True, env=env).stdout.decode("utf-8", "ignore")
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "200", "-gray", "-png", p, os.path.join(d, "p")], check=True)
        with ThreadPoolExecutor(os.cpu_count() or 1) as ex:
            out = list(ex.map(page, [os.path.join(d, f) for f in sorted(os.listdir(d))]))
    return "\n".join("[page PDF %d]\n%s" % (i, t) for i, t in enumerate(out, 1)) if any(t.strip() for t in out) else None


def _brut(p, ext, ocr):
    """Renvoie (texte, pages, remarque)."""
    if ext in (".md", ".txt"):
        return open(p, encoding="utf-8", errors="ignore").read(), None, ""
    if ext == ".docx":
        return _docx(p), None, ""
    if ext == ".pdf":
        t = subprocess.run(["pdftotext", "-q", "-layout", p, "-"], capture_output=True, timeout=300).stdout.decode("utf-8", "ignore")
        pages = max(1, t.count("\f"))
        if len(t.split()) < 40 * pages:
            if ocr:
                o = _ocr(p)
                return (o or t), pages, "texte issu d'une reconnaissance optique : contrôler chiffres et numéros" if o else "SCAN (OCR indisponible)"
            return t, pages, "SCAN : relire avec --ocr"
        return t, pages, ""
    if ext == ".pptx":
        return _pptx(p), None, ""
    if ext == ".xlsx":
        t = _xlsx(p)
        return (t or ""), None, "" if t is not None else "ILLISIBLE : openpyxl absent"
    if ext == ".csv":
        return "\n".join(" | ".join(l) for l in csv.reader(open(p, encoding="utf-8", errors="ignore"))), None, ""
    t = _libreoffice(p)
    return (t or ""), None, "" if t else "ILLISIBLE : conversion impossible"


def _cache(p, ocr=False, numerote=False):
    s = os.stat(p)
    cle = hashlib.sha1(("%s|%d|%d|%s|%s|%d" % (os.path.relpath(p, RACINE), s.st_size, int(s.st_mtime), ocr, numerote, VERSION)).encode()).hexdigest()
    return os.path.join(CACHE, cle + ".json")


def texte(p, ocr=False, numerote=False):
    f = _cache(p, ocr, numerote)
    if os.path.exists(f):
        return json.load(open(f, encoding="utf-8"))
    ext = os.path.splitext(p)[1].lower()
    try:
        if open(p, "rb").read(40).startswith(b"version https://git-lfs"):
            r = {"texte": "", "pages": None, "note": "ILLISIBLE : pointeur Git LFS non téléchargé"}
        elif numerote and ext in (".docx", ".doc"):
            r = {"texte": _libreoffice(p) or _docx(p), "pages": None, "note": "numérotation automatique affichée"}
        else:
            t, pages, note = _brut(p, ext, ocr)
            r = {"texte": t, "pages": pages, "note": note}
    except Exception as e:  # fichier abîmé : signalé, jamais passé sous silence
        r = {"texte": "", "pages": None, "note": "ILLISIBLE : %s" % str(e)[:80]}
    if not r["note"] and EXPORT.search(r["texte"][:1500]):
        r["note"] = "EXPORT D'ASSISTANT : piste de recherche, jamais un précédent"
    r["mots"] = len(r["texte"].split())
    os.makedirs(CACHE, exist_ok=True)
    json.dump(r, open(f, "w", encoding="utf-8"), ensure_ascii=False)
    return r


def _date_git(p):
    r = subprocess.run(["git", "-C", RACINE, "log", "-1", "--format=%cs", "--", p], capture_output=True, text=True)
    return r.stdout.strip()


def inventaire(a):
    tot = n = 0
    dossier = None
    for p in fichiers():
        rel = os.path.relpath(p, RACINE)
        if a.depuis and _date_git(p) < a.depuis:
            continue
        r = texte(p)
        d = os.path.dirname(rel) or "(racine)"
        if d != dossier:
            print("\n%s" % d)
            dossier = d
        print("  %7d mots%s  %s%s" % (r["mots"], (" / %d p." % r["pages"]) if r["pages"] else "", os.path.basename(rel),
                                       ("  [%s]" % r["note"]) if r["note"] else ""))
        tot += r["mots"]
        n += 1
    print("\n%d fichiers, %d mots." % (n, tot))


def chercher(a):
    notions = []
    for x in a.termes:
        alt = [sans_accent(t.strip()) for t in x.split("|") if t.strip()]
        motif = "|".join(r"\s+".join(re.escape(m) for m in t.split()) for t in alt)
        # (?<!\w) : début de mot ; la fin reste libre pour couvrir pluriels et accords
        notions.append((x, re.compile(r"(?<!\w)(?:%s)" % motif)))
    res, muets, n = [], [], 0
    for p in fichiers():
        rel = os.path.relpath(p, RACINE)
        if a.dossier and sans_accent(a.dossier) not in sans_accent(rel):
            continue
        n += 1
        r = texte(p)
        if r["note"].startswith("SCAN") and (a.ocr or os.path.exists(_cache(p, ocr=True))):
            r = texte(p, ocr=True)
        if r["note"].startswith(("SCAN", "ILLISIBLE")):
            muets.append("%s [%s]" % (rel, r["note"]))
            if not r["mots"]:
                continue
        plat = sans_accent(r["texte"])
        occ = [(nom, [m.start() for m in m_re.finditer(plat)]) for nom, m_re in notions]
        trouve = [o for o in occ if o[1]]
        if trouve:
            res.append((len(trouve), sum(min(len(o[1]), 50) for o in trouve), rel, r, trouve, len(plat)))
    res.sort(key=lambda x: (-x[0], -x[1]))
    print("%d fichiers cherchés en texte intégral ; %d contiennent au moins une notion (%d affichés, --max pour plus)." % (n, len(res), min(a.max, len(res))))
    for couv, _, rel, r, trouve, long_plat in res[:a.max]:
        src = r["texte"]
        pos = positions(src) if long_plat != len(src) and a.extraits else None
        print("\n%s  (%d mots%s)%s" % (rel, r["mots"], (", %d p." % r["pages"]) if r["pages"] else "", ("  [%s]" % r["note"]) if r["note"] else ""))
        print("  notions %d/%d : %s" % (couv, len(notions), " ; ".join("%s x%d" % (nom.split("|")[0], len(o)) for nom, o in trouve)))
        for nom, o in trouve:
            for i in o[:a.extraits]:
                i = pos[i] if pos else i
                e = re.sub(r"\s+", " ", src[max(0, i - 90): i + 170]).strip()
                print("   · …%s…" % e)
    if muets:
        print("\nNon cherchés faute de texte (relancer la même recherche avec --ocr si le sujet peut s'y trouver) :")
        for m in muets:
            print("  - " + m)


def lire(a):
    cible = sans_accent(a.fichier)
    cands = [p for p in fichiers() if cible in sans_accent(os.path.relpath(p, RACINE))]
    if len(cands) != 1:
        exacts = [p for p in cands if sans_accent(os.path.basename(p)) == cible]
        if len(exacts) == 1:
            cands = exacts
    if len(cands) != 1:
        print("%d fichiers correspondent ; préciser :" % len(cands))
        for p in cands[:40]:
            print("  " + os.path.relpath(p, RACINE))
        return 1
    p = cands[0]
    r = texte(p, ocr=a.ocr, numerote=a.numerote)
    t = r["texte"]
    pages, i = [], 0
    while i < len(t):
        j = min(len(t), i + TAILLE_PAGE)
        if j < len(t):
            k = t.rfind("\n", i + TAILLE_PAGE // 2, j)
            j = k + 1 if k > 0 else j
        pages.append(t[i:j])
        i = j
    n = len(pages) or 1
    k = max(1, min(a.page, n))
    lus = sum(len(x.split()) for x in pages[:k])
    print("=== %s | page %d/%d | mots lus %d sur %d%s ===" % (os.path.relpath(p, RACINE), k, n, lus, r["mots"], (" | " + r["note"]) if r["note"] else ""))
    if pages:
        print(pages[k - 1])
    print("=== %s ===" % ("fin du document : lecture intégrale si toutes les pages ont été lues" if k == n else "LECTURE PARTIELLE : continuer avec --page %d" % (k + 1)))
    return 0


def main():
    ap = argparse.ArgumentParser(description="Fonds documentaire ECA : inventaire, recherche plein texte, lecture intégrale.")
    sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("inventaire"); x.add_argument("--depuis", help="AAAA-MM-JJ : seuls les fichiers modifiés depuis cette date")
    x = sp.add_parser("chercher"); x.add_argument("termes", nargs="+"); x.add_argument("--max", type=int, default=15)
    x.add_argument("--extraits", type=int, default=1); x.add_argument("--dossier")
    x.add_argument("--ocr", action="store_true", help="cherche aussi dans les scans (reconnaissance optique)")
    x = sp.add_parser("lire"); x.add_argument("fichier"); x.add_argument("--page", type=int, default=1)
    x.add_argument("--ocr", action="store_true"); x.add_argument("--numerote", action="store_true", help="affiche la numérotation automatique des articles (.docx, .doc)")
    a = ap.parse_args()
    if a.cmd == "inventaire" and a.depuis:
        datetime.date.fromisoformat(a.depuis)
    return {"inventaire": inventaire, "chercher": chercher, "lire": lire}[a.cmd](a) or 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
