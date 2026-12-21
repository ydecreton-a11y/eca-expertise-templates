#!/usr/bin/env python3
"""Calcul de contrôle de l'IFI — skill calcul-ifi (ECA EXPERTISE).

  python3 calcul_ifi.py dossier.json [parametres_ifi.json]
  python3 calcul_ifi.py --test        (rejoue les exemples chiffrés du BOFiP)

Recalcul indépendant du classeur Excel remis à Yoann. Le script NE QUALIFIE
RIEN : l'utilisateur ne porte dans « immeubles_imposables » que les immeubles
imposables après qualification (CGI 965, 975, 976), et classe chaque dette.
Il ne remplace ni la lecture des textes ni le contrôle des paramètres datés.

dossier.json
{
 "societes": {
   "A": {"valeur_venale": 0,          # 100 % des titres, valeur vénale réelle
         "actif_total": 0,            # valeur vénale réelle de tout l'actif
         "immeubles_imposables": 0,   # détenus directement, après exclusions
         "dettes_afferentes": 0,      # TOUTES les dettes afférentes aux immeubles
                                      # imposables, y compris celles des lignes II et III
         "dettes_II": 0,              # part écartée par CGI 973, II (comptes courants
                                      # du foyer, prêts familiaux ou intragroupe...)
         "correction_III": 0,         # part écartée par CGI 973, III (in fine, sans terme)
         "dettes_non_afferentes": 0,  # CGI 973, IV
         "participations": [{"societe": "B", "pct": 0.5, "dette_acquisition": 0}]}},
 "detentions": [{"societe": "A", "pct": 0.6}],      # foyer ; usufruit compté pour la
                                                    # pleine propriété (CGI 968) sauf exception
 "immeubles_directs": [{"nom": "RP", "valeur": 0, "residence_principale": true, "dettes": 0}],
 "autres_actifs_imposables": 0,                     # ex. unités de compte immobilières
 "autres_dettes": 0,                                # CGI 974, I, admises
 "dettes_hors_plafond_IV": 0,                       # CGI 974, IV, al. 2 (preuve faite)
 "dons_eligibles": 0,
 "impot_etranger": 0,                               # impôt sur la fortune étranger imputable (980)
 "deduire_ifi": true,                               # l'IFI est une dette de sa propre base
                                                    # (BOI-PAT-IFI-20-40-10 § 80) ; true par défaut
 "plafonnement": {"impots_revenus_n1": 0, "revenus_n1": 0}
}
Bien partiellement exonéré (bois, parts de groupement forestier, bail rural) :
porter la seule fraction imposable de l'actif ET de la dette qui le finance
(CGI 974, I ; BOI-PAT-IFI-20-40-10 § 160). Taxes foncières : dans autres_dettes.
"""
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))


def sans_terme(capital, annees):
    """Fraction ÉCARTÉE d'un prêt sans terme (974, II, al. 2) : 1/20 par année écoulée."""
    return min(capital, capital * annees / 20)


def in_fine(capital, annees, duree):
    """Fraction ÉCARTÉE d'un prêt in fine (974, II, al. 1)."""
    return min(capital, capital * annees / duree)


def societe(nom, S, memo=None, pile=()):
    memo = {} if memo is None else memo
    if nom in memo:
        return memo[nom]
    if nom in pile:
        raise SystemExit("Participations croisées : %s. Résoudre à la main (système d'équations)."
                         % " > ".join(pile + (nom,)))
    s = S[nom]
    g = lambda k: float(s.get(k, 0) or 0)
    for k in ("valeur_venale", "actif_total"):
        if k not in s:
            raise SystemExit("%s : donnée manquante « %s »" % (nom, k))
    if g("dettes_II") + g("correction_III") > g("dettes_afferentes") + 0.5:
        raise SystemExit("%s : les dettes II et III doivent être comprises dans dettes_afferentes" % nom)
    II = g("dettes_II") + g("correction_III")
    imm, imm0 = g("immeubles_imposables"), g("immeubles_imposables")
    remontee, dette_titres, dette_titres0 = 0.0, 0.0, 0.0
    for p in s.get("participations", []):
        f = societe(p["societe"], S, memo, pile + (nom,))
        imm += f["imposable"] * p["pct"]
        imm0 += f["imposable_sans_majoration"] * p["pct"]
        remontee += f["majoration"] * p["pct"]
        d = float(p.get("dette_acquisition", 0) or 0)
        if d:  # BOI-PAT-IFI-20-30-30 § 340, remarque 2
            vv = f["valeur_venale"] * p["pct"]
            dette_titres += d * min(1.0, f["imposable_sans_majoration"] * p["pct"] / vv) if vv else 0
    maj = II + remontee
    actif = g("actif_total") + remontee
    coef = imm / actif if actif else 0.0
    if coef > 1.0001:
        raise SystemExit("%s : immeubles imposables supérieurs à l'actif total" % nom)
    v1 = (g("valeur_venale") + maj + g("dettes_non_afferentes")) * coef
    v2 = g("valeur_venale") + maj
    v3 = imm - g("dettes_afferentes") - dette_titres + II
    coef0 = imm0 / g("actif_total") if g("actif_total") else 0.0
    w = [(g("valeur_venale") + g("dettes_non_afferentes")) * coef0, g("valeur_venale"),
         imm0 - g("dettes_afferentes") - dette_titres]
    r = {"coefficient": coef, "1_fraction": v1, "2_valeur_venale": v2, "3_net_immobilier": v3,
         "imposable": max(0.0, min(v1, v2, v3)), "imposable_sans_majoration": max(0.0, min(w)),
         "majoration": maj, "valeur_venale": g("valeur_venale")}
    r["limite_retenue"] = min((v1, "1. fraction immobilière"), (v2, "2. valeur vénale des titres"),
                              (v3, "3. actif immobilier net"))[1]
    memo[nom] = r
    return r


def bareme(base, P):
    if base <= P["seuil"]:
        return 0.0, 0.0
    impot, bas = 0.0, 0.0
    for haut, taux in P["bareme"]:
        haut = float("inf") if haut is None else haut
        if base > bas:
            impot += (min(base, haut) - bas) * taux
        bas = haut
    d = P["decote"]
    dec = max(0.0, d["forfait"] - d["taux"] * base) if d["de"] <= base < d["a"] else 0.0
    return impot, dec


def calcule(D, P):
    S, memo, L = D.get("societes", {}), {}, []
    brut = net_dettes = 0.0
    for t in D.get("detentions", []):
        r = societe(t["societe"], S, memo)
        v = r["imposable"] * t["pct"]
        brut += v
        L.append(("Titres %s (%.2f %%)" % (t["societe"], 100 * t["pct"]), v, r["limite_retenue"]))
    for i in D.get("immeubles_directs", []):
        rp = bool(i.get("residence_principale"))
        v = i["valeur"] * (1 - P["abattement_residence_principale"]) if rp else i["valeur"]
        dt = float(i.get("dettes", 0) or 0)
        if rp:
            dt = min(dt, v)   # BOI-PAT-IFI-20-40-10 § 160
        brut += v
        net_dettes += dt
        L.append((i.get("nom", "Immeuble"), v, "abattement résidence principale" if rp else ""))
    if sum(bool(i.get("residence_principale")) for i in D.get("immeubles_directs", [])) > 1:
        raise SystemExit("Une seule résidence principale (CGI 973, I)")
    brut += float(D.get("autres_actifs_imposables", 0) or 0)
    net_dettes += float(D.get("autres_dettes", 0) or 0)
    p4 = P["plafond_dettes"]
    etr = float(D.get("impot_etranger", 0) or 0)

    def nette(dettes):
        e = 0.0
        if brut > p4["seuil_actif"]:
            visees = dettes - float(D.get("dettes_hors_plafond_IV", 0) or 0)
            e = max(0.0, visees - p4["ratio"] * brut) * p4["part_ecartee"]
        return max(0.0, brut - dettes + e), e
    base, ecartees = nette(net_dettes)
    avant, theorique = base, 0.0
    if D.get("deduire_ifi", True):
        i, d = bareme(base, P)
        theorique = max(0.0, i - d - etr)
        base, ecartees = nette(net_dettes + theorique)
    impot, dec = bareme(base, P)
    apres = max(0.0, impot - dec - etr)
    pl, red = D.get("plafonnement"), 0.0
    dons = min(P["dons"]["plafond"], P["dons"]["taux"] * float(D.get("dons_eligibles", 0) or 0))
    dons = min(dons, max(0.0, apres))
    if pl:
        red = max(0.0, apres + pl["impots_revenus_n1"] - P["plafonnement"] * pl["revenus_n1"])
        red = min(red, apres)
    return {"lignes": L, "societes": memo, "actif_brut": brut, "dettes": net_dettes,
            "dettes_ecartees_974_IV": ecartees, "base_avant_ifi": avant, "ifi_theorique_deduit": theorique,
            "base": base, "impot_bareme": impot, "decote": dec,
            "reduction_plafonnement": red, "reduction_dons": min(dons, apres - red),
            "ifi": round(max(0.0, apres - red - min(dons, apres - red)))}


def test():
    ok = True

    def v(nom, obtenu, attendu, tol=1.0):
        nonlocal ok
        bon = abs(obtenu - attendu) <= tol
        ok &= bon
        print("%s %-52s %12.0f  attendu %12.0f" % ("OK " if bon else "KO ", nom, obtenu, attendu))
    a = {"A": dict(valeur_venale=150000, actif_total=1e6, immeubles_imposables=300000,
                   dettes_afferentes=100000, dettes_non_afferentes=750000)}
    v("20-20-20-10 § 100", societe("A", a)["imposable"] * .7, 105000)
    a = {"A": dict(valeur_venale=375000, actif_total=1.2e6, immeubles_imposables=300000,
                   dettes_afferentes=125000, dettes_non_afferentes=700000)}
    v("20-20-20-10 § 105", societe("A", a)["imposable"] * .8, 140000)
    a = {"A": dict(valeur_venale=800000, actif_total=1.5e6, immeubles_imposables=400000,
                   dettes_afferentes=340000, dettes_non_afferentes=360000,
                   participations=[{"societe": "B", "pct": .5}]),
         "B": dict(valeur_venale=700000, actif_total=1e6, immeubles_imposables=900000,
                   dettes_afferentes=180000, dettes_non_afferentes=120000)}
    v("20-20-20-10 § 130 (chaîne)", societe("A", a)["imposable"] * .5, 205000)
    a = {"A": dict(valeur_venale=1e6, actif_total=1.6e6, immeubles_imposables=400000,
                   dettes_afferentes=100000, dettes_non_afferentes=500000,
                   participations=[{"societe": "B", "pct": .5}, {"societe": "C", "pct": .5}]),
         "B": dict(valeur_venale=500000, actif_total=900000, immeubles_imposables=300000,
                   dettes_afferentes=240000, dettes_non_afferentes=160000),
         "C": dict(valeur_venale=400000, actif_total=600000, immeubles_imposables=200000,
                   dettes_non_afferentes=200000, participations=[{"societe": "D", "pct": .5}]),
         "D": dict(valeur_venale=200000, actif_total=200000, immeubles_imposables=200000)}
    v("20-20-20-10 § 140, titres A", societe("A", a)["imposable"] * .5, 240000)
    v("20-20-20-10 § 140, titres C", societe("C", a)["imposable"] * .2, 60000)
    a = {"A": dict(valeur_venale=1e6, actif_total=1.8e6, immeubles_imposables=600000,
                   dettes_afferentes=500000, dettes_II=400000,
                   participations=[{"societe": "B", "pct": .5}]),
         "B": dict(valeur_venale=500000, actif_total=700000, immeubles_imposables=240000,
                   dettes_afferentes=200000, dettes_II=75000)}
    v("20-30-30 § 320 (comptes courants)", societe("A", a)["imposable"] * .6 +
      societe("B", a)["imposable"] * .2, 331623)
    a = {"A": dict(valeur_venale=300000, actif_total=1.2e6, immeubles_imposables=600000,
                   dettes_afferentes=400000, correction_III=sans_terme(400000, 5),
                   dettes_non_afferentes=440000,
                   participations=[{"societe": "B", "pct": .5, "dette_acquisition": 60000}]),
         "B": dict(valeur_venale=150000, actif_total=1e6, immeubles_imposables=300000,
                   dettes_afferentes=190000, dettes_II=90000, dettes_non_afferentes=660000)}
    v("20-30-30 § 350 (dettes II, III et IV)", societe("A", a)["imposable"] * .6 +
      societe("B", a)["imposable"] * .2, 253600)
    P = json.load(open(os.path.join(ICI, "parametres_ifi.json")))
    v("Barème : 1 300 000 €", calcule({"deduire_ifi": False, "immeubles_directs": [{"valeur": 1300000}]}, P)["ifi"], 0)
    v("Barème : 1 350 000 € (décote)", calcule({"deduire_ifi": False, "immeubles_directs": [{"valeur": 1350000}]}, P)["ifi"], 2225)
    v("Barème : 2 000 000 €", calcule({"deduire_ifi": False, "immeubles_directs": [{"valeur": 2000000}]}, P)["ifi"], 7400)
    e = calcule({"immeubles_directs": [{"valeur": 8000000}], "impot_etranger": 5000}, P)
    v("20-40-10 § 80 (IFI déduit, impôt étranger)", e["ifi"], 67338)
    v("20-40-10 § 80, base nette", e["base"], 7931810)
    e = calcule({"deduire_ifi": False, "immeubles_directs": [{"valeur": 6000000, "dettes": 5500000}]}, P)
    v("20-40-10 § 300 (plafond des dettes)", e["base"], 6000000 - 4550000)
    v("20-40-20 § 30 (prêt in fine, 1 an sur 15)", 1000000 - in_fine(1000000, 1, 15), 933333)
    print("TOUS LES TESTS SONT BONS" if ok else "ÉCHEC")
    return 0 if ok else 1


def main():
    if "--test" in sys.argv:
        sys.exit(test())
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    D = json.load(open(sys.argv[1]))
    P = json.load(open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(ICI, "parametres_ifi.json")))
    R = calcule(D, P)
    f = lambda x: "{:,.0f} €".format(x).replace(",", " ")
    print("Paramètres vérifiés le", P["verifie_le"], "— à relire à la source pour l'année d'imposition")
    for n, r in R["societes"].items():
        print("\n%s : coefficient %.4f\n   1. fraction immobilière  %14s\n   2. valeur vénale         %14s"
              "\n   3. actif immobilier net  %14s\n   retenu (100 %%)           %14s  [%s]" %
              (n, r["coefficient"], f(r["1_fraction"]), f(r["2_valeur_venale"]), f(r["3_net_immobilier"]),
               f(r["imposable"]), r["limite_retenue"]))
    print()
    for nom, val, note in R["lignes"]:
        print("%-44s %16s  %s" % (nom, f(val), note))
    for k in ("actif_brut", "dettes", "dettes_ecartees_974_IV", "base_avant_ifi", "ifi_theorique_deduit",
              "base", "impot_bareme", "decote",
              "reduction_plafonnement", "reduction_dons", "ifi"):
        print("%-44s %16s" % (k, f(R[k])))


if __name__ == "__main__":
    main()
