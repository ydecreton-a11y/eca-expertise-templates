#!/usr/bin/env python3
"""Arbitrage rémunération / dividendes — skill remuneration-dirigeant (ECA EXPERTISE).

  python3 arbitrage_remuneration.py dossier.json [parametres_remuneration.json]
  python3 arbitrage_remuneration.py --test

dossier.json (chiffres RÉELS du dossier, règle du 01/12/2026) :
{
 "resultat_avant_remuneration": 120000,   # avant IS, rémunération et charges du dirigeant
 "deficits_reportables": 0,
 "statuts": ["tns", "assimile"],          # un seul si le statut est déjà fixé
 "reference_10pct": 10000,                # capital libéré + primes + solde MOYEN annuel des
                                          # comptes courants, dirigeant + conjoint + enfants
                                          # mineurs (CSS L. 136-3, II, 2° ; R. 131-7)
 "part_dividendes_foyer": 1.0,            # part du capital de ce même groupe
 "taux_reduit_is": true,                  # conditions du CGI 219, I b vérifiées
 "parts_fiscales": 1, "couple": false,
 "autres_revenus_nets_imposables": 0,     # après abattement de 10 %
 "taux_distribution": 1.0,                # part du bénéfice distribuable mise en paiement
 "dotation_reserve_legale": 0,
 "pas": 10,                               # nombre de paliers de rémunération testés
 "net_cible": null                        # besoin annuel net après impôt du dirigeant
}

Portée : TNS artisan, commerçant ou libéral non réglementé ; président de SAS.
Profession à caisse propre (CSS L. 640-1, avocats) : cotisations vieillesse et
invalidité-décès différentes, NE PAS utiliser le profil « tns » sans adapter
les paramètres. Hors champ : CEHR, CDHR, exonérations, versement mobilité,
retraite supplémentaire, valeur des droits acquis (à traiter dans l'analyse).
Hypothèse : les cotisations sur dividendes d'un TNS sont payées par lui et ne
sont pas déduites (hypothèse prudente, à discuter dossier par dossier).
"""
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))


def cotis_tns(brut, P):
    """Cotisations et contributions ; brut = rémunération + cotisations + dividendes assujettis."""
    T, S = P["tns"], P["pass"]
    if brut <= 0:
        a = 0.0
    else:
        ab = min(max(T["abattement"] * brut, T["plancher_pass"] * S), T["plafond_pass"] * S)
        a = max(0.0, brut - ab)
    x, pts = a / S, T["maladie_points"]
    tm = pts[-1][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            tm = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
            break
    mal = a * tm if x <= 3 else 3 * S * pts[-1][1] + (a - 3 * S) * T["maladie_au_dela_3pass"]
    ij = T["ij"]["taux"] * min(max(a, T["ij"]["min_pass"] * S), T["ij"]["max_pass"] * S)
    av = max(a, T["vieillesse_min_heures_smic"] * P["smic_horaire"])
    vb = T["vieillesse_plafonnee"] * min(av, S) + T["vieillesse_deplafonnee"] * av
    rc = T["complementaire_t1"] * min(a, S) + T["complementaire_t2"] * max(
        0, min(a, T["complementaire_max_pass"] * S) - S)
    idc = T["invalidite_deces"] * min(max(a, T["invalidite_deces_min_pass"] * S), S)
    af = T["allocations_familiales"]
    ta = af["taux"] * min(1, max(0, (x - af["de_pass"]) / (af["a_pass"] - af["de_pass"])))
    csg = T["csg_crds"] * a
    d = {"maladie": mal, "indemnites_journalieres": ij, "retraite_base": vb, "retraite_compl": rc,
         "invalidite_deces": idc, "famille": a * ta, "csg_crds": csg, "formation": T["cfp"] * S}
    d["total"] = sum(d.values())
    d["assiette"] = a
    d["non_deductible"] = T["csg_crds_non_deductible"] * a
    return d


def paie(brut, P):
    A, S = P["assimile"], P["pass"]
    t1, t2 = min(brut, S), max(0, min(brut, 8 * S) - S)
    cet = min(brut, 8 * S) if brut > S else 0
    p, q = A["patronal"], A["salarial"]
    pat = (brut * (p["maladie"] + p["csa"] + p["vieillesse_deplaf"] + p["famille"] + p["dialogue_social"] + p["at_mp"])
           + t1 * (p["vieillesse_plaf"] + p["fnal_plaf"] + p["agirc_t1"] + p["ceg_t1"] + p["prevoyance_t1"])
           + t2 * (p["agirc_t2"] + p["ceg_t2"]) + cet * p["cet"] + min(brut, 4 * S) * p["apec"])
    sal = (brut * q["vieillesse_deplaf"] + t1 * (q["vieillesse_plaf"] + q["agirc_t1"] + q["ceg_t1"])
           + t2 * (q["agirc_t2"] + q["ceg_t2"]) + cet * q["cet"] + min(brut, 4 * S) * q["apec"])
    m = A["assiette_csg_max_pass"] * S
    b = A["assiette_csg"] * min(brut, m) + max(0, brut - m)
    return pat, sal + A["csg_crds"] * b, A["csg_crds_non_deductible"] * b


def inverse(f, cible):
    lo, hi = 0.0, max(1.0, cible)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < cible else (lo, mid)
    return (lo + hi) / 2


def ir(revenu, parts, couple, P):
    I = P["ir"]

    def b(q):
        t, bas = 0.0, 0.0
        for haut, taux in I["tranches"]:
            haut = float("inf") if haut is None else haut
            if q > bas:
                t += (min(q, haut) - bas) * taux
            bas = haut
        return t
    base = 2 if couple else 1
    n, plein = parts * b(revenu / parts), base * b(revenu / base)
    n = max(n, plein - 2 * max(0, parts - base) * I["plafond_demi_part"])
    n = max(0, n - max(0, I["decote_couple" if couple else "decote_seul"] - I["decote_taux"] * n))
    return n


def imposable(net_fiscal, P):
    f = P["ir"]["frais_pro"]
    return max(0, net_fiscal - min(max(f["taux"] * net_fiscal, min(f["min"], max(net_fiscal, 0))), f["max"]))


def scenario(statut, cout, D, P):
    """cout = charge totale de la société pour le dirigeant (rémunération et cotisations)."""
    parts, couple = D.get("parts_fiscales", 1), bool(D.get("couple"))
    autres = float(D.get("autres_revenus_nets_imposables", 0) or 0)
    res = float(D["resultat_avant_remuneration"])
    ben = res - cout
    fisc = max(0, ben - float(D.get("deficits_reportables", 0) or 0))
    I = P["is"]
    impot_s = (I["taux_reduit"] * min(fisc, I["limite"]) + I["taux_normal"] * max(0, fisc - I["limite"])
               if D.get("taux_reduit_is") else I["taux_normal"] * fisc)
    div = max(0, ben - impot_s - float(D.get("dotation_reserve_legale", 0) or 0)) * D.get("taux_distribution", 1)
    div *= D.get("part_dividendes_foyer", 1)
    Q = P["dividendes"]
    if statut == "tns":
        c0 = cotis_tns(cout, P)
        if cout < c0["total"]:           # cotisations minimales non couvertes
            net, nf = cout - c0["total"], 0.0
        else:
            net, nf = cout - c0["total"], cout - c0["total"] + c0["non_deductible"]
        exc = max(0, div - Q["seuil_tns"] * float(D.get("reference_10pct", 0) or 0))
        cot_div = cotis_tns(cout + exc, P)["total"] - c0["total"]
        ps, cot = Q["prelevements_sociaux"] * (div - exc), c0["total"]
        remun, assiette_ret = cout - c0["total"], c0["assiette"]
    else:
        brut = inverse(lambda x: x + paie(x, P)[0], cout) if cout else 0.0
        pat, sal, nd = paie(brut, P)
        net, nf, cot = brut - sal, brut - sal + nd, pat + sal
        exc, cot_div, ps, remun, assiette_ret = 0, 0, Q["prelevements_sociaux"] * div, brut, brut
    base = imposable(nf, P)
    ir0 = ir(autres, parts, couple, P)
    ir1 = ir(autres + base, parts, couple, P)
    forf = ir1 + Q["ir_forfaitaire"] * div
    csgd = Q["csg_deductible"] * (div - exc)
    bar = ir(max(0, autres + base + div * (1 - Q["abattement_bareme"]) - csgd), parts, couple, P)
    impot = min(forf, bar) - ir0
    return {"statut": statut, "cout": cout, "remuneration": remun, "cotisations": cot, "is": impot_s,
            "dividendes": div, "div_assujettis": exc, "cotis_div": cot_div, "ps_div": ps, "ir": impot,
            "option": "barème" if bar < forf - 0.5 else "12,8 %", "net": net + div - cot_div - ps - impot,
            "assiette_retraite": assiette_ret, "capitalise": max(0, ben - impot_s) - div if D.get("part_dividendes_foyer", 1) == 1 else None}


def grille(D, P):
    n, r = int(D.get("pas", 10)), float(D["resultat_avant_remuneration"])
    return [scenario(s, r * i / n, D, P) for s in D.get("statuts", ["tns", "assimile"]) for i in range(n + 1)]


def affiche(L):
    e = lambda x: "{:,.0f}".format(x).replace(",", " ")
    t = ("Statut", "Charge", "Rémun.", "Cotis.", "IS", "Divid.", "dont>10%", "Cot.div", "PS div", "IR", "Option", "NET")
    print("%-9s" % t[0] + "".join("%10s" % c for c in t[1:]))
    for r in L:
        print("%-9s" % r["statut"] + "".join("%10s" % e(r[k]) for k in (
            "cout", "remuneration", "cotisations", "is", "dividendes", "div_assujettis", "cotis_div", "ps_div", "ir"))
            + "%10s" % r["option"] + "%10s" % e(r["net"]))


def test(P):
    ok = True

    def v(n, a, b, tol):
        nonlocal ok
        ok &= abs(a - b) <= tol
        print("%s %-58s %12.2f  attendu %12.2f" % ("OK " if abs(a - b) <= tol else "KO ", n, a, b))
    S = P["pass"]
    c = cotis_tns(50000, P)
    v("Assiette : 50 000 € moins 26 %", c["assiette"], 37000, .01)
    v("Retraite de base sur 37 000 €", c["retraite_base"], 37000 * .1787, .01)
    v("Maladie : taux au point 60 % du plafond", cotis_tns(.6 * S / .74, P)["maladie"] / (.6 * S), .04, 1e-6)
    v("Maladie : taux au point 200 % du plafond", cotis_tns(2 * S / .74, P)["maladie"] / (2 * S), .077, 1e-6)
    v("Abattement plafonné à 130 % du plafond", cotis_tns(400000, P)["assiette"], 400000 - 1.3 * S, .01)
    v("Invalidité-décès minimale (72 €)", cotis_tns(0, P)["invalidite_deces"], 72, .5)
    v("Indemnités journalières minimales (96 €)", cotis_tns(0, P)["indemnites_journalieres"], 96, .5)
    v("Retraite de base minimale (967 €)", cotis_tns(0, P)["retraite_base"], 967, 1)
    v("IR : célibataire, 50 000 €", ir(50000, 1, False, P), 17979 * .11 + (50000 - 29579) * .30, .01)
    pat, sal, _ = paie(S, P)
    v("Salarié au plafond : retenues salariales / brut", sal / S,
      .069 + .004 + .0315 + .0086 + .00024 + .097 * .9825, 1e-6)
    D = dict(resultat_avant_remuneration=100000, reference_10pct=10000, taux_reduit_is=True)
    a = scenario("assimile", 0, D, P)
    v("IS sur 100 000 € au taux réduit PME", a["is"], 42500 * .15 + 57500 * .25, .01)
    v("SASU sans rémunération : PS + 12,8 % au plus = 31,4 %", (a["ps_div"] + a["dividendes"] * .128) / a["dividendes"], .314, 1e-9)
    t = scenario("tns", 0, D, P)
    v("TNS : dividendes au-delà de 10 %", t["div_assujettis"], t["dividendes"] - 1000, .01)
    for r in grille(dict(D, pas=4), P):
        dep = r["cout"] + r["is"] + r["dividendes"]
        v("Emplois = ressources (%s, charge %d)" % (r["statut"], r["cout"]), dep, 100000, .5)
    print("TOUS LES TESTS SONT BONS" if ok else "ÉCHEC")
    return 0 if ok else 1


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    P = json.load(open(a[1] if len(a) > 1 else os.path.join(ICI, "parametres_remuneration.json")))
    if "--test" in sys.argv:
        sys.exit(test(P))
    if not a:
        sys.exit(__doc__)
    D = json.load(open(a[0]))
    print("Paramètres vérifiés le %s (%s) — à relire à la source" % (P["verifie_le"], P["periode"]))
    L = grille(D, P)
    affiche(L)
    r = float(D["resultat_avant_remuneration"])
    for s in D.get("statuts", ["tns", "assimile"]):
        fin = [scenario(s, r * i / 200, D, P) for i in range(201)]
        m = max(fin, key=lambda x: x["net"])
        print("\nNet maximal (%s) :" % s)
        affiche([m])
        if D.get("net_cible"):
            c = [x for x in fin if x["net"] >= D["net_cible"]]
            print("Besoin de %s € net : %s" % (D["net_cible"], "couvert dans %d paliers sur 201" % len(c) if c
                                              else "NON couvert, maximum %d €" % m["net"]))
    print("\nLe net maximal n'est pas la recommandation : ajouter droits à retraite, prévoyance, "
          "trésorerie, risque de contrôle et besoins du foyer (skill, Phase 3).")


if __name__ == "__main__":
    main()
