#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test de couverture des consignes : après une modification des skills, tout ce
qu'une réponse doit contenir est-il encore dans les fichiers que Claude charge ?

  python3 couverture.py                      # version de travail
  python3 couverture.py --avant DOSSIER      # compare à une copie antérieure du dépôt

Chaque cas (cas-couverture.json) est une demande fictive avec sa grille, écrite
avant la modification : points obligatoires, pièges, règles de forme. Pour chaque
version, le test additionne les fichiers chargés et cherche chaque point.
Limite : il prouve que l'information est disponible, pas que la réponse sera
bonne. Un point « perdu » interdit la fusion tant qu'il n'est pas expliqué.
"""
import argparse, json, os, re, sys, unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", "..", ".."))


def plat(t):
    t = t.replace("\u2019", "'")
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()
    t = re.sub(r"[*`_>|]", " ", t)
    return re.sub(r"\s+", " ", t)


def charge(racine, fichiers):
    txt, octets, absents = [], 0, []
    for f in fichiers:
        p = os.path.join(racine, f)
        if not os.path.exists(p):
            absents.append(f)
            continue
        x = open(p, encoding="utf-8").read()
        octets += len(x.encode())
        txt.append(plat(x))
    return " ".join(txt), octets, absents


def main():
    a = argparse.ArgumentParser(description="Couverture des consignes sur des cas fictifs.")
    a.add_argument("--avant", help="racine d'une copie antérieure du dépôt")
    a.add_argument("--cas", default=os.path.join(ICI, "cas-couverture.json"))
    a.add_argument("--detail", action="store_true")
    a = a.parse_args()
    cas = json.load(open(a.cas, encoding="utf-8"))
    perdus = 0
    for c in cas:
        apres, oa, abs_a = charge(RACINE, c["charge"])
        av = charge(a.avant, c["charge"]) if a.avant else None
        if av and av[2] and "charge_avant" in c:   # fichiers créés depuis : ancienne liste
            av = charge(a.avant, c["charge_avant"])
        ok = ko = 0
        lignes = []
        for point, motif in c["grille"].items():
            r = re.compile(plat(motif) if not motif.startswith("re:") else motif[3:])
            n = bool(r.search(apres))
            v = bool(r.search(av[0])) if av else None
            ok += n
            if not n:
                ko += 1
                lignes.append("   MANQUE%s : %s" % (" (présent avant)" if v else (" (absent avant aussi)" if av else ""), point))
                perdus += bool(v) if av else 1
            elif av and not v:
                lignes.append("   ajouté : %s" % point)
            elif a.detail:
                lignes.append("   ok : %s" % point)
        print("\n%s" % c["cas"])
        print("   points couverts : %d/%d%s" % (ok, len(c["grille"]), ""))
        if av:
            nb = sum(bool(re.compile(plat(m) if not m.startswith("re:") else m[3:]).search(av[0])) for m in c["grille"].values())
            print("   version précédente : %d/%d ; lecture %d -> %d octets (%+d %%)" % (nb, len(c["grille"]), av[1], oa, round(100 * (oa - av[1]) / av[1])))
        else:
            print("   lecture : %d octets" % oa)
        for f in abs_a:
            print("   FICHIER ABSENT : %s" % f)
            perdus += 1
        print("\n".join(lignes)) if lignes else None
    print("\n%s" % ("AUCUN POINT PERDU" if not perdus else "%d POINT(S) PERDU(S)" % perdus))
    return 1 if perdus else 0


if __name__ == "__main__":
    sys.exit(main())
