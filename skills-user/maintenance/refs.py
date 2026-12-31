#!/usr/bin/env python3
"""Outil de l'index des références des skills ECA (utilisé par maintenance-skills).

  python3 refs.py extract   <dossier_skills> <sortie.json>
  python3 refs.py reconcile <references-index.json> <extraction.json> [AAAA-MM-JJ]
  python3 refs.py render    <references-index.json> <references-index.md>
  python3 refs.py comparer  <skills_ancienne_version> <skills_nouvelle_version>

extract   : relève les références d'articles citées dans tous les SKILL.md, leurs
            fichiers references/*.md et le second cerveau du dépôt
            (dossier contenant un sous-dossier par skill, ou des fichiers .md).
reconcile : ajoute à l'index les références nouvelles (statut « a_verifier »),
            retire celles qui ne sont plus citées, rafraîchit les occurrences ;
            affiche le bilan, dont les entrées « verifie » qu'aucune marque de
            vérification des skills ne soutient plus (à revoir, jamais
            rétrogradées en silence) ; relit la liste des pièges datés dans
            socle-eca/references/pieges-dates.md. Ne touche ni aux BOFiP, ni à la
            jurisprudence, ni aux textes et échéances (tenus à la main).
render    : régénère la vue lisible .md à partir du .json.
comparer  : après un allègement, liste ce que la nouvelle version a perdu
            (articles, décisions, BOFiP, textes, montants, taux, délais) avec la
            ligne d'origine, la taille par skill et les renvois internes cassés.
            Une perte n'est pas une faute : chacune se justifie ou se corrige.
L'extraction travaille par bloc logique (paragraphe, élément de liste, ligne de
tableau, titre) : un code ou une marque « vérifié » placés sur la ligne voisine
d'un paragraphe replié sont pris en compte (règles détaillées dans extract).
Elle est heuristique : son résultat se relit (les faux positifs se corrigent
dans REMAP / DROP ci-dessous, jamais en silence). Révision du 22/12/2026.
"""
import json, re, os, sys, collections, datetime
CGI = 'code-general-des-impots'
CODES = [
    (r'\bCGI\b|code général des impôts', CGI),
    (r'\bC\. ?com\.|code de commerce', 'code-de-commerce'),
    (r'\bC\. ?civ\.|code civil', 'code-civil'),
    (r'\bC\. ?trav\.|code du travail', 'code-du-travail'),
    (r'\bC\. ?mon\. ?fin\.|\bCMF\b', 'code-monetaire-et-financier'),
    (r'\bLPF\b', 'livre-des-procedures-fiscales'),
    (r'\bCSS\b|sécurité sociale', 'code-de-la-securite-sociale'),
    (r'\bC\. ?prop\. ?intell\.|\bCPI\b', 'code-de-la-propriete-intellectuelle'),
    (r'\bC\. ?conso\.', 'code-de-la-consommation'),
    (r'\bC\. ?assur\.', 'code-des-assurances'),
    (r'\bCIBS\b', 'code-des-impositions-sur-les-biens-et-services'),
    (r'\bC\. ?urb\.', 'code-de-l-urbanisme'),
    (r'\bC\. ?env\.', 'code-de-l-environnement'),
    (r'\bCCH\b', 'code-de-la-construction-et-de-l-habitation'),
    (r'\bCSP\b', 'code-de-la-sante-publique'),
    (r'\bC\. ?rur\.', 'code-rural'),
]
ART = re.compile(r"(?<![\w/-])(?:(?:art\.|Art\.|articles?|Article)\s*)?((?:[LRD]\.?\s?\*?\s?)?\d{1,4}(?:-\d{1,3}){0,3}(?:\s(?:AA|FA|A|B|C|D|E|F|G|H|O|[LNR](?!\.)|bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies|undecies|duodecies|terdecies-0|terdecies|quaterdecies|quindecies)\b(?:\s(?:AA|AB|AC|A|B|C|D|E|F|G|H|bis|ter|quater))?)?)(?=[\s,.;:)»|\]\"]|$)")
REMAP = {('code-de-commerce', '123-51'): ('code-de-commerce', 'A. 123-51'),
         ('code-civil', 'L. 221-14'): ('code-de-commerce', 'L. 221-14'),
         ('code-de-la-securite-sociale', '223 sexies'): (CGI, '223 sexies'),
         ('code-de-la-securite-sociale', '224'): (CGI, '224'),
         (CGI, 'L. 80 A'): ('livre-des-procedures-fiscales', 'L. 80 A'),
         (CGI, 'L. 132-12'): ('code-des-assurances', 'L. 132-12'),
         (CGI, '1075'): ('code-civil', '1075'),
         ('code-civil', '3'): ('code-civil', '1137'),
         ('code-civil', '669'): (CGI, '669'),
         (CGI, '2 ter'): (CGI, '200 A'),
         ('code-du-travail', 'L. 141-23'): ('code-de-commerce', 'L. 141-23'),
         ('code-de-commerce', 'L. 113-15-2-1'): ('code-des-assurances', 'L. 113-15-2-1'),
         ('code-de-commerce', 'L. 121-18'): ('code-des-assurances', 'L. 121-18'),
         ('code-de-commerce', 'L. 188 A'): ('livre-des-procedures-fiscales', 'L. 188 A'),
         ('code-de-commerce', 'L. 188 B'): ('livre-des-procedures-fiscales', 'L. 188 B'),
         ('code-de-commerce', 'L. 188 AA'): ('livre-des-procedures-fiscales', 'L. 188 AA'),
         ('code-de-commerce', 'L. 132-12'): ('code-des-assurances', 'L. 132-12'),
         ('code-de-commerce', 'L. 137-13'): ('code-de-la-securite-sociale', 'L. 137-13'),
         ('code-de-commerce', 'L. 312-2'): ('code-monetaire-et-financier', 'L. 312-2'),
         ('code-de-commerce', 'L. 511-5'): ('code-monetaire-et-financier', 'L. 511-5'),
         ('code-de-commerce', 'L. 511-6'): ('code-monetaire-et-financier', 'L. 511-6'),
         ('code-de-commerce', 'R. 511-2-1-1'): ('code-monetaire-et-financier', 'R. 511-2-1-1'),
         ('code-de-commerce', 'R. 511-2-1-2'): ('code-monetaire-et-financier', 'R. 511-2-1-2'),
         ('livre-des-procedures-fiscales', 'L. 571-3'): ('code-monetaire-et-financier', 'L. 571-3'),
         ('livre-des-procedures-fiscales', 'L. 574-5'): ('code-monetaire-et-financier', 'L. 574-5'),
         ('code-de-la-securite-sociale', 'L. 223-18'): ('code-de-commerce', 'L. 223-18'),
         ('code-de-commerce', 'L. 151-4'): ('code-monetaire-et-financier', 'L. 151-4'),
         (CGI, 'L. 136-7'): ('code-de-la-securite-sociale', 'L. 136-7'),
         (CGI, 'L. 136-8'): ('code-de-la-securite-sociale', 'L. 136-8'),
         (CGI, '39 decies'): (CGI, '39 decies J'),
         ('livre-des-procedures-fiscales', 'L. 47'): ('livre-des-procedures-fiscales', 'L. 47 AB')}
DROP = {('code-de-commerce', '09-13'), ('code-de-commerce', '205'), ('code-civil', '2026-534'), ('code-civil', '68'), ('code-civil', '22'),
        ('code-de-commerce', '2026-403'), ('code-de-commerce', '22'), (CGI, '2 bis'),
        ('code-de-la-securite-sociale', '2026-534'), ('code-de-la-securite-sociale', '65'),
        ('livre-des-procedures-fiscales', '2026-692'), (CGI, '2'),
        (CGI, '2026-403'), (CGI, '6'), (CGI, '3 bis'), (CGI, '3'), (CGI, '2026-534'), (CGI, '102'),
        ('livre-des-procedures-fiscales', '2026-534'), ('livre-des-procedures-fiscales', '36'),
        ('code-de-commerce', '2025-229'),
        ('code-civil', '98-18'), ('code-de-commerce', 'L. 188'),
        ('code-des-impositions-sur-les-biens-et-services', '257 bis'),
        ('code-des-impositions-sur-les-biens-et-services', '2026-671'),
        ('code-de-commerce', '2023-171'), (CGI, '000'),
        # numéros d'articles de lois et de décrets (LF et LFSS 2027, décrets de 12/2026)
        (CGI, '9'), (CGI, '10'), (CGI, '14'), (CGI, '17'), (CGI, '22'), (CGI, '36'), (CGI, '101'),
        ('code-de-commerce', '10'), ('code-de-la-securite-sociale', '8'),
        ('livre-des-procedures-fiscales', '103')}
INEXISTANTS = {(CGI, '150-0 F ter')}

def _code_for(line, a_start, a_end, art):
    """Code applicable, par ordre de priorité : marqueur collé après l'article
    (« Art. 1218 C. civ. »), marqueur le plus proche avant l'article (90
    caractères), marqueur peu après (« l'article 39, 1-5° du CGI »), repli par
    préfixe."""
    best, bd = None, (9, 999)
    for rx, slug in CODES:
        for m in re.finditer(rx, line):
            gap = m.start() - a_end
            if -1 <= gap <= 2:
                d = (0, gap)
            elif m.end() <= a_start and a_start - m.end() <= 90:
                d = (1, a_start - m.end())
            elif 0 <= gap <= 15:
                d = (2, gap)
            else:
                continue
            if d < bd:
                bd, best = d, slug
    if best in (CGI, 'code-civil') and re.match(r'[LRD]\b', art):
        best = None  # ces deux codes n'ont ni article L., ni R., ni D.
    if best:
        return best
    a = art.replace(' ', '').replace('.', '').replace('*', '')
    m = re.match(r'([LRD])\*?(\d+)', a)
    if m:
        p, n = m.group(1), int(m.group(2))
        if a.startswith(('L1224', 'L2312', 'L2314')): return 'code-du-travail'
        if a.startswith(('L561', 'R561', 'L151-3', 'L211-1')): return 'code-monetaire-et-financier'
        if a.startswith('L711'): return 'code-de-la-propriete-intellectuelle'
        if a.startswith(('L64', 'L57', 'L10', 'L169', 'L176', 'L190', 'L59', 'R196', 'R57', 'R59', 'R199', 'L80')): return 'livre-des-procedures-fiscales'
        if a.startswith(('L136-', 'L244-3')): return 'code-de-la-securite-sociale'
        if p in 'LR' and (100 <= n <= 950 or a.startswith('L23-10')): return 'code-de-commerce'
    return None

def _norm(code, a):
    a = a.strip()
    if code in ('code-civil', 'code-de-commerce', 'code-de-la-consommation', 'code-du-travail', 'code-de-la-propriete-intellectuelle') and a.endswith(' C'):
        a = a[:-2]
    a = re.sub(r'^([LRD])\.?\s?(\*?)\s?(\d)', lambda m: m.group(1) + (m.group(2) if m.group(2) else '. ') + m.group(3), a)
    return re.sub(r'\s+', ' ', a)

def _files(d):
    """(skill, chemin, fichier annexe ou None). Un sous-dossier par skill : son
    SKILL.md, puis ses fichiers references/*.md ; puis le second cerveau du dépôt
    (hors journal et règles OpenBot). À défaut de skill : fichiers .md à plat."""
    skills = [r for r, _, fs in sorted(os.walk(d)) if 'SKILL.md' in fs]
    if not skills:
        for f in sorted(os.listdir(d)):
            if f.endswith('.md'):
                yield f[:-3], os.path.join(d, f), None
        return
    for r in skills:
        yield os.path.basename(r), os.path.join(r, 'SKILL.md'), None
        ref = os.path.join(r, 'references')
        if os.path.isdir(ref):
            for f in sorted(os.listdir(ref)):
                if f.endswith('.md'):
                    yield os.path.basename(r), os.path.join(ref, f), 'references/' + f
    sc = os.path.join(os.path.dirname(os.path.abspath(d)), '00_Second_Cerveau')
    if os.path.isdir(sc):
        for f in sorted(os.listdir(sc)):
            if f.endswith('.md') and f not in ('JOURNAL.md', 'OPENBOT.md'):
                yield 'second-cerveau', os.path.join(sc, f), f

ABBR = {'art', 'Art', 'civ', 'com', 'trav', 'mon', 'fin', 'prop', 'intell', 'conso',
        'assur', 'al', 's', 'cf', 'ex', 'Cass', 'n', 'req', 'éd', 'p', 'soc', 'crim', 'ass', 'plén'}
DATED = re.compile(r"[vV]érifiée?s?(?:\s+(?:via|sur|à|au|dans)\s[^.;|()\n]{0,30}?)?\s*,?\s*(?:le\s+)?\(?(\d{2}/\d{2}/\d{4})")
NUMERO = re.compile(r"n°s?\s*[\d][\w./-]*|\b\d{2}-\d{2}\.\d{3}\b")
FICHIER_LU = re.compile(r"(?:[Tt]outes les r|\bR)éférences(?: de ce fichier)?(?: ont été)? lues à la source le (\d{2}/\d{2}/\d{4})")
BARE = re.compile(r"(?<!non )\b[vV]érifiée?s?\b")
NOT_VERIFIED_BEFORE = re.compile(r"\b[Ll]ire\b[^;|]{0,40}$")
NOT_VERIFIED_AFTER = re.compile(r"^[^;|]{0,30}?\b(?:à lire|à vérifier)\b")

def _blocks(lines, first):
    """Blocs logiques (paragraphe, élément de liste, ligne de tableau, titre,
    ligne de code) : liste de (indices de lignes). first = première ligne utile."""
    out, cur, fence = [], [], False
    def flush():
        if cur:
            out.append(list(cur)); cur.clear()
    for i in range(first, len(lines)):
        s = lines[i].strip()
        if s.startswith('```'):
            flush(); fence = not fence; continue
        if fence:
            if s: out.append([i])
            continue
        if not s or s == '>':
            flush(); continue
        if s.startswith('#') or s.startswith('|'):
            flush(); out.append([i]); continue
        if re.match(r'^(?:>\s*)?(?:[-*+]|\d+\.)\s', s):
            flush()
        cur.append(i)
    flush()
    return out

def _join(lines, idx):
    """Texte joint du bloc et table position -> numéro de ligne (0-based)."""
    parts, owner, pos = [], [], 0
    for i in idx:
        s = lines[i].strip()
        if parts:
            parts.append(' '); owner.append(i); pos += 1
        parts.append(s); owner.extend([i] * len(s)); pos += len(s)
    return ''.join(parts), owner

def _paren_group(text, p):
    """Bornes (ouvrante, fermante) du groupe de parenthèses le plus intérieur
    contenant la position p, ou None."""
    depth, o = 0, None
    for k in range(p - 1, -1, -1):
        c = text[k]
        if c == ')':
            depth += 1
        elif c == '(':
            if depth == 0:
                o = k; break
            depth -= 1
    if o is None:
        return None
    depth = 0
    for k in range(p, len(text)):
        c = text[k]
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                return (o, k)
            depth -= 1
    return None

def _first_sentence_end(text, start=0):
    for m in re.finditer(r'\.', text[start:]):
        k = start + m.start()
        w = re.search(r'(\w+)$', text[:k])
        if w and (w.group(1) in ABBR or re.fullmatch(r'[A-Z]', w.group(1))):
            continue
        nxt = text[k + 1:k + 4]
        if nxt == '' or re.match(r'\s+[A-ZÀÂÉÈÊÎÔÙÛÇ«*⚠]|\s*$', nxt):
            return k + 1
    return len(text)

def _group_date(g, hdr_date):
    m = DATED.search(g)
    if m:
        return m.group(1)
    if hdr_date and BARE.search(g):
        return hdr_date
    return None

def extract(d):
    """Relève les références d'articles. Le code s'attribue sur le bloc logique
    (lignes repliées comprises) ; la date de vérification se lit sur la ligne
    (règle d'origine) et, à défaut, dans le groupe de parenthèses qui contient
    la référence, dans le premier énoncé d'un bloc ouvert par une étiquette
    datée (« **Règle (vérifiée JJ/MM/AAAA)** : … »), dans tout le bloc ouvert
    par « **Vérifié … JJ/MM/AAAA** », ou dans un tableau placé sous un titre
    daté. Une référence précédée de « lire » ou suivie de « à lire » /
    « à vérifier » n'est jamais réputée vérifiée. À défaut de date plus proche, la
    référence prend celle du titre de sa rubrique, puis celle du fichier quand il
    annonce que toutes ses références ont été lues à la source à une date. Un
    nombre précédé de « § » (paragraphe BOFiP ou de skill) n'est jamais lu comme un
    article."""
    refs = collections.OrderedDict()
    def add(c, a, occ):
        refs.setdefault((c, a), []).append(occ)
    for skill, path, annexe in _files(d):
        txt = open(path, encoding='utf-8').read()
        lines = txt.split('\n')
        hdr = re.search(r'« vérifié\s+(\d{2}/\d{2}/\d{4})\s*»', txt)
        hdr_date = hdr.group(1) if hdr else None
        tout = FICHIER_LU.search(re.sub(r'\s+(?:>\s*)?', ' ', txt))
        file_date = tout.group(1) if tout else None
        first = 0
        if lines and lines[0].strip() == '---':
            for j in range(1, len(lines)):
                if lines[j].strip() == '---':
                    first = j + 1; break
        table_date, in_table, section_date = None, False, None
        for blk in _blocks(lines, first):
            text, owner = _join(lines, blk)
            head = lines[blk[0]].strip()
            is_row = head.startswith('|')
            if head.startswith('#'):
                m = DATED.search(head)
                table_date, in_table = (m.group(1) if m else None), False
                section_date = table_date
            elif is_row:
                in_table = True
            else:
                table_date, in_table = None, False
            lead_scope, lead_date = None, None
            body = re.sub(r'^(?:>\s*)?(?:[-*+]|\d+\.)?\s*(?:\[.\]\s*)?(?:⚠️\s*)?', '', text)
            off = len(text) - len(body)
            lm = re.match(r'\*\*(.+?)\*\*', body)
            if lm:
                dm = DATED.search(lm.group(1))
                if dm:
                    lead_date = dm.group(1)
                    if re.match(r'[vV]érifi', lm.group(1)):
                        lead_scope = (0, len(text))
                    else:
                        lead_scope = (0, _first_sentence_end(text, off + lm.end()))
            numeros = [x.span() for x in NUMERO.finditer(text)]
            for m in ART.finditer(text):
                art = m.group(1).strip()
                pre = text[max(0, m.start() - 15):m.start() + 1]
                if re.search(r'§\s*(?:\d+\s*(?:et|,|à|-)\s*)*$', text[max(0, m.start() - 30):m.start()]):
                    continue
                suite = text[m.end(1):m.end(1) + 12]
                if any(a <= m.start(1) < b for a, b in numeros) or art == '000' \
                        or re.match(r'\s\d{3}\b|\s?(?:€|%|k€|M€|m²|mois|ans|jours)', suite):
                    continue
                if re.fullmatch(r'\d{1,2}', art) and not re.search(r'(art\.|Art\.|article)\s*$', text[max(0, m.start() - 12):m.start() + len(m.group(0)) - len(art)]):
                    continue
                if re.fullmatch(r'\d{4}', art) and art.startswith(('19', '20')) and not re.search(r'(art\.|Art\.|C\. ?civ\.)', pre + m.group(0)):
                    continue
                code = _code_for(text, m.start(1), m.end(1), art)
                if not code:
                    continue
                a = _norm(code, art)
                if (code, a) in DROP:
                    continue
                code, a = REMAP.get((code, a), (code, a))
                li = owner[m.start(1)]
                line = lines[li]
                v = re.search(r'vérifiée?s?\s*(?:le\s*)?\(?(\d{2}/\d{2}/\d{4})', line)
                vd = v.group(1) if v else (hdr_date if hdr_date and re.search(r'vérifiée?s?\b', line) else None)
                if not vd:
                    g = _paren_group(text, m.start(1))
                    if g:
                        vd = _group_date(text[g[0]:g[1] + 1], hdr_date)
                if not vd and lead_scope and lead_scope[0] <= m.start(1) < lead_scope[1]:
                    vd = lead_date
                if not vd and is_row and table_date:
                    vd = table_date
                if not vd:
                    vd = section_date or file_date
                if vd and (NOT_VERIFIED_BEFORE.search(text[max(0, m.start(1) - 45):m.start(1)])
                           or NOT_VERIFIED_AFTER.search(text[m.end(1):m.end(1) + 40])):
                    vd = None
                occ = {'skill': skill, 'ligne': li + 1, 'verifie': vd, 'extrait': line.strip()[:160]}
                if annexe:
                    occ['fichier'] = annexe
                if code == CGI and a == '990' and text[m.end():m.end() + 2] == ' I':
                    a = '990 I'
                if code == CGI and a == '150':
                    for x in (['150 U', '150 VH'] if '150 U' in text else ['150 VB']):
                        add(code, x, dict(occ))
                    continue
                add(code, a, occ)
    return refs

def lj_key(art):
    return re.sub(r'\s+', '-', art.lower().replace('. ', '').replace('.', '').replace('*', '').strip())

def cmd_extract(d, out):
    refs = extract(d)
    data = [{'code': c, 'article': a, 'occurrences': o} for (c, a), o in refs.items()]
    json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(data), 'références extraites')

def _iso(d):
    return datetime.datetime.strptime(d, '%d/%m/%Y').date().isoformat()

def _pieges(idx_path):
    """Rubriques de socle-eca/references/pieges-dates.md : la liste de l'index en
    est tirée, elle ne se tient plus à la main."""
    f = os.path.join(os.path.dirname(os.path.abspath(idx_path)), '..', 'socle-eca', 'references', 'pieges-dates.md')
    if not os.path.exists(f):
        return None
    out = []
    for bloc in re.split(r'\n(?=## )', open(f, encoding='utf-8').read())[1:]:
        titre = bloc.split('\n', 1)[0][3:].strip()
        v = re.search(r'\*\*Vérifié le (\d{2}/\d{2}/\d{4})\*\*(?: \(([^)]*(?:\([^)]*\)[^)]*)*)\))?', bloc)
        s = re.search(r'^Source à relire : (.+)$', bloc, re.M)
        out.append({'piege': titre, 'verifie': (v.group(1) + ((' — ' + v.group(2)) if v.group(2) else '')) if v else 'à vérifier',
                    'sources': s.group(1).strip() if s else ''})
    return out

def cmd_reconcile(idx_path, ext_path, today=None):
    idx = json.load(open(idx_path, encoding='utf-8'))
    ext = json.load(open(ext_path, encoding='utf-8'))
    cur = {(r['code'], r['article']): r for r in idx['references']}
    seen, new = set(), []
    for e in ext:
        k = (e['code'], e['article']); seen.add(k)
        occ = [{kk: vv for kk, vv in o.items() if kk != 'verifie'} for o in e['occurrences']]
        dates = [_iso(o['verifie']) for o in e['occurrences'] if o.get('verifie')]
        if k in cur:
            r = cur[k]; r['occurrences'] = occ
            if dates and (not r.get('derniere_verification') or max(dates) > r['derniere_verification']) and r['statut_verification'] != 'verifie':
                r['derniere_verification'] = max(dates); r['statut_verification'] = 'verifie'
        else:
            r = {'id': f'{k[0]}:{k[1]}', 'type': 'mention_inexistante' if k in INEXISTANTS else 'article', 'code': k[0], 'article': k[1],
                 'cle_librejustice': lj_key(k[1]),
                 'statut_verification': 'verifie' if dates else 'a_verifier',
                 'derniere_verification': max(dates) if dates else None,
                 'etat_source': None, 'occurrences': occ}
            idx['references'].append(r); new.append(k)
    gone = [k for k in cur if k not in seen and not any(o.get('ligne') is None for o in cur[k]['occurrences'])]
    idx['references'] = [r for r in idx['references'] if (r['code'], r['article']) not in set(gone)]
    pieges = _pieges(idx_path)
    if pieges:
        idx['pieges_dates_socle'] = pieges
    json.dump(idx, open(idx_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Pièges datés du socle :', len(idx['pieges_dates_socle']))
    print('Nouvelles références :', len(new)); [print('  +', c, a) for c, a in new]
    print('Références plus citées (retirées) :', len(gone)); [print('  -', c, a) for c, a in gone]
    dated = {(e['code'], e['article']) for e in ext if any(o.get('verifie') for o in e['occurrences'])}
    review = [(r['code'], r['article']) for r in idx['references'] if r['statut_verification'] == 'verifie'
              and r['type'] == 'article' and not r.get('etat_source') and (r['code'], r['article']) not in dated]
    print('Vérifiées à l\'index sans marque de vérification dans les skills (à revoir, statut inchangé) :', len(review))
    [print('  ?', c, a) for c, a in review]

def cmd_render(idx_path, md_path):
    idx = json.load(open(idx_path, encoding='utf-8'))
    out = idx['references']
    L = ['# Index des références citées dans les skills ECA', '',
         f"Créé le {idx['date_creation']} — dernière maintenance : {idx.get('derniere_maintenance') or 'aucune'}. Tenu par `maintenance-skills` ; source de vérité : `references-index.json` (ce fichier en est la vue lisible, régénérée par `refs.py render`).", '',
         idx['regle'], '']
    nv = sum(1 for r in out if r['statut_verification'] == 'verifie')
    L += [f"**{len(out)} articles** ({nv} vérifiés, {len(out) - nv} à vérifier) · {len(idx['bofip'])} BOFiP · {len(idx['jurisprudence'])} décisions · {len(idx['textes'])} textes · {len(idx['pieges_dates_socle'])} pièges datés · {len(idx['echeances'])} échéances", '']
    L += ['## Échéances annoncées', '', '| Date | Objet | Action | Skills |', '|---|---|---|---|']
    L += [f"| {e['date']} | {e['objet']} | {e['action']} | {', '.join(e['skills'])} |" for e in idx['echeances']] + ['']
    L += ['## Articles', '', '| Code | Article | Dernière vérification | État connu | Skills |', '|---|---|---|---|---|']
    for r in sorted(out, key=lambda r: (r['code'], r['article'])):
        es = ''
        if r.get('etat_source'):
            s = r['etat_source']; es = s.get('statut', '') + (f" jusqu'au {s['version_jusqu_a']}" if s.get('version_jusqu_a') else '')
            if s.get('versions_futures'): es += ' ; version future au ' + ', '.join(v['depuis'] for v in s['versions_futures'])
        if r['type'] == 'mention_inexistante': es = 'cité comme inexistant'
        L.append(f"| {r['code']} | {r['article']} | {r.get('derniere_verification') or 'à vérifier'} | {es} | {', '.join(sorted(set(o['skill'] for o in r['occurrences'])))} |")
    L += ['', '## BOFiP', '', '| Identifiant | Skills | Dernière vérification | Note |', '|---|---|---|---|']
    L += [f"| {b['id']} | {', '.join(b['skills'])} | {b.get('derniere_verification') or 'à vérifier'} | {b.get('note', '')} |" for b in idx['bofip']]
    L += ['', '## Jurisprudence', '', '| Décision | Skills | Portée retenue | Dernière vérification | Note |', '|---|---|---|---|---|']
    L += [f"| {j['id']} | {', '.join(j['skills'])} | {j['portee_retenue']} | {j.get('derniere_verification') or 'à vérifier'} | {j.get('note', '')} |" for j in idx['jurisprudence']]
    L += ['', '## Textes', '', '| Texte | Objet | Skills | Dernière vérification |', '|---|---|---|---|']
    L += [f"| {t['id']} | {t['objet']} | {', '.join(t['skills'])} | {t.get('derniere_verification') or 'à vérifier'} |" for t in idx['textes']]
    L += ['', '## Pièges datés du socle (§ 5)', '', '| Piège | Vérifié | Sources |', '|---|---|---|']
    L += [f"| {p['piege']} | {p['verifie']} | {p['sources']} |" for p in idx['pieges_dates_socle']]
    open(md_path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('Vue régénérée :', md_path)

NB = r"\d{1,3}(?:[ \u00a0\u202f.]\d{3})+|\d+(?:,\d+)?"
MOTS_NB = r"une?|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|douze|quinze|vingt|trente|quarante|soixante"
JETONS = {
    'BOFiP': re.compile(r"BOI-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    'Décision': re.compile(r"\b\d{2}-\d{2}\.\d{3}\b|\b\d{2}[A-Z]{2}\d{5}\b|\bC-\d{1,3}/\d{2}\b|\b\d{4}-\d{2,4}(?:/\d+)* QPC|(?<=n° )\d{6,7}\b|(?<=n°)\d{6,7}\b|\b\d{2}/\d{4,5}\b"),
    'Texte': re.compile(r"(?<![\d/-])(?:19[4-9]\d|20[0-3]\d|\d{2})-\d{2,4}(?![\d/.-])"),
    'Montant ou taux': re.compile(r"(?:%s)\s?(?:€|k€|M€|%%)" % NB),
    'Délai': re.compile(r"\b(?:\d+|%s)\s+(?:jours?|semaines?|mois|ans|années|exercices)\b(?:\s+(?:calendaires?|ouvrés?|ouvrables?|francs?))?" % MOTS_NB, re.I),
}

def _textes(d):
    out = collections.OrderedDict()
    for skill, path, annexe in _files(d):
        out.setdefault(skill, []).append((annexe or 'SKILL.md', open(path, encoding='utf-8').read()))
    return out

def _plat(x):
    return re.sub(r'[\s\u00a0\u202f]+', ' ', x).strip().lower()

def cmd_comparer(da, db):
    A, B = _textes(da), _textes(db)
    ra, rb = extract(da), extract(db)
    perdus = [k for k in ra if k not in rb]
    print('ARTICLES : %d avant, %d après, %d perdus' % (len(ra), len(rb), len(perdus)))
    for k in perdus:
        o = ra[k][0]
        print('  - %s %s  [%s l.%d] %s' % (k[0], k[1], o['skill'], o['ligne'], o['extrait'][:140]))
    tb = ' '.join(_plat(x) for l in B.values() for _, x in l)
    for nom, rx in JETONS.items():
        vus, manque = set(), []
        for skill, l in A.items():
            for fic, x in l:
                for i, ligne in enumerate(x.split('\n'), 1):
                    for m in rx.finditer(ligne):
                        j = _plat(m.group(0))
                        if j in vus:
                            continue
                        vus.add(j)
                        if not re.search(r'(?<![\w])' + re.escape(j) + r'(?![\w])', tb):
                            manque.append((m.group(0), skill, fic, i, ligne.strip()))
        print('%s : %d distincts avant, %d absents après' % (nom.upper(), len(vus), len(manque)))
        for j, skill, fic, i, ligne in manque:
            print('  - %s  [%s %s l.%d] %s' % (j, skill, fic, i, ligne[:150]))
    print('TAILLE (octets)')
    ta = tb_ = 0
    for s in list(A) + [s for s in B if s not in A]:
        a = sum(len(x.encode()) for _, x in A.get(s, []))
        b0 = sum(len(x.encode()) for f, x in B.get(s, []) if f == 'SKILL.md' or s == 'second-cerveau')
        b1 = sum(len(x.encode()) for _, x in B.get(s, []))
        ta += a; tb_ += b0
        if a != b1:
            print('  %-30s %7d -> %7d%s' % (s, a, b0, ('  (+ %d en références lues à la demande)' % (b1 - b0)) if b1 > b0 else ''))
    print('  %-30s %7d -> %7d' % ('TOTAL', ta, tb_))
    print('RENVOIS CASSÉS (nouvelle version)')
    noms, n = set(B), 0
    for s, l in B.items():
        for fic, x in l:
            for m in re.finditer(r'`((?:[\w-]+/)?references/[\w.-]+\.md)`', x):
                c = m.group(1)
                q = os.path.join(db, c) if not c.startswith('references/') else os.path.join(db, s, c)
                if not os.path.exists(q):
                    n += 1; print('  -', s, fic, '->', c)
            for m in re.finditer(r'→ ([a-z][a-z-]+[a-z])\)', x):
                if m.group(1) not in noms and '-' in m.group(1):
                    n += 1; print('  -', s, fic, '-> skill inconnu', m.group(1))
    print('  %d' % n)

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c == 'extract': cmd_extract(sys.argv[2], sys.argv[3])
    elif c == 'reconcile': cmd_reconcile(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif c == 'render': cmd_render(sys.argv[2], sys.argv[3])
    elif c == 'comparer': cmd_comparer(sys.argv[2], sys.argv[3])
    else: print(__doc__)
