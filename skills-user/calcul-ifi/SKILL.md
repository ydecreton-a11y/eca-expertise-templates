---
name: calcul-ifi
description: "Calcul et sécurisation de l'IFI pour ECA EXPERTISE : redevable et foyer, immeubles détenus en direct, parts de SCI et de holdings (coefficient, double limite), exonération professionnelle, dettes, comptes courants, démembrement, barème, plafonnement, dons, rappels. Déclencher sur : IFI, impôt sur la fortune immobilière, 2042-IFI, valeur IFI des parts, patrimoine immobilier taxable, compte courant et IFI, plafonnement IFI, contrôle ou rappel d'IFI. NE PAS utiliser pour une stratégie de transmission globale (→ strategie-patrimoniale), l'évaluation des titres eux-mêmes (→ evaluation-titres-fonds) ou une procédure en cours (→ contentieux-fiscal)."
---

# Calcul de l'IFI — ECA EXPERTISE

> **Socle** : charger `socle-eca` (ouverture du dossier, connecteurs,
> vérification, pièges datés § 5, fin de livrable § 9). Aucun taux, seuil ou
> barème n'est repris de mémoire : chacun se relit **dans sa version applicable
> au 1er janvier de l'année d'imposition**.

L'erreur coûteuse n'est presque jamais le barème : c'est une dette déduite à
tort, un compte courant oublié, une exonération professionnelle supposée ou une
valeur de parts reprise d'un bilan comptable. Le calcul est **exécuté par
script**, la qualification est faite avant lui.

---

## Phase 0 — Données

| Bloc | À obtenir |
|---|---|
| Foyer | composition au 1er janvier, résidence fiscale (et arrivée en France), enfants mineurs et leurs biens |
| Immeubles directs | nature, usage, valeur vénale au 1er janvier et méthode, démembrement, dettes par immeuble |
| Sociétés | organigramme complet avec pourcentages directs et indirects, activité, bilan, valeur vénale des titres **et** de chaque immeuble, affectation de chaque immeuble |
| Dettes | contrat, objet financé, date, durée, échéancier, prêteur, solde au 1er janvier |
| Autres | contrats d'assurance-vie en unités de compte, usufruits, trusts, dons, revenus et impôts de l'année précédente |

Sources : Pennylane (bilans, comptes courants), Juriacte et Radar
(détentions), Data.gouv (ventes comparables). Une valeur nette comptable n'est
jamais une valeur vénale. Donnée manquante : hypothèse annoncée en tête du
livrable, jamais intégrée en silence.

## Phase 1 — Qualification (avant tout calcul)

```
Q1 Foyer redevable, résident ou non ?                  → 964 (couple, concubinage notoire, impatriés)
Q2 Bien détenu en direct ou par une société ?          → 965, 1° ou 2°
Q3 Participation inférieure à 10 % dans une société     → exclusion possible, conditions du 965, 2°
   opérationnelle ?
Q4 Immeuble affecté à l'activité de la société          → hors du coefficient (965, 2°, a et b)
   qui le détient ou d'une société du groupe ?
Q5 Activité opérationnelle au sens du texte ?           → 966 (location nue, gestion patrimoniale : non ;
                                                          holding animatrice : à prouver)
Q6 Exonération professionnelle du redevable ?           → 975 (fonction, seuil de détention, rémunération
                                                          normale et prépondérante ; loueur en meublé)
Q7 Bien démembré ?                                     → 968 : usufruitier sur la pleine propriété,
                                                          sauf les trois exceptions du texte
Q8 Bois, parts de groupements forestiers, baux ruraux ? → 976
```

- **Usufruit du conjoint survivant** : usufruit **légal** (C. civ. art. 757) =
  répartition selon l'article 669 du CGI ; usufruit issu d'une donation entre
  époux ou d'un testament = pleine propriété chez l'usufruitier. Lire l'acte.
- **Exonération professionnelle** : la rémunération se compare aux revenus
  professionnels du redevable. Un dirigeant payé en dividendes peut la perdre :
  lien direct avec `remuneration-dirigeant`.
- **Holding** : l'animation se prouve par des pièces (convention, organes,
  comptes rendus), pas par l'objet social.

## Phase 2 — Valeur imposable des parts

Textes : CGI art. 965 et 973 (vérifié 21/12/2026) ;
BOI-PAT-IFI-20-20-20-10 et BOI-PAT-IFI-20-30-30 (05/06/2024).

1. **Partir du bas de la chaîne** et remonter société par société.
2. Pour chaque société, **classer chaque dette** :
   - II : dette envers le foyer, un membre de la famille, une société
     contrôlée, ou vente à soi-même → écartée, à proportion prévue par le texte,
     sauf preuve contraire ;
   - III : prêt in fine ou sans terme → déductible en partie seulement ;
   - IV : dette sans lien avec un actif imposable → neutralisée, avec la double
     limite de la LF 2024 ;
   - autre dette afférente à un immeuble imposable → déductible.
3. Valeur des parts = **le plus faible** de :
   (1) valeur retraitée des dettes écartées × coefficient immobilier ;
   (2) valeur vénale des parts, augmentée des dettes II et III ;
   (3) immeubles imposables moins leurs dettes, augmentés des dettes II et III.
4. Dette d'acquisition des titres d'une filiale : réduction particulière
   (BOI-PAT-IFI-20-30-30 § 340, remarque 2).

**Décote** sur les parts (illiquidité, minorité) : seulement motivée, appliquée
une fois, et cohérente avec toute autre évaluation du même bien (donation,
succession, cession récente). Une décote maximale adoptée d'emblée appelle la
rectification.

## Phase 3 — Comptes courants d'associés (point sensible du cabinet)

Le compte courant du foyer dans sa SCI relève du 973, II : **écarté par
principe**, sauf si le redevable justifie que le prêt n'a pas été contracté dans
un objectif principalement fiscal. Les tribunaux sont partagés ; décisions de
premier ressort, sort en appel à vérifier avant usage (lues le 21/12/2026) :

| Décision | Apport |
|---|---|
| TJ Bobigny 28/11/2024 n° 22/06875 | compte courant antérieur à l'IFI admis ; les « conditions normales » ne visent que le 3° |
| TJ Compiègne 02/09/2025 n° 24/00911 | balance de tous les avantages, pas purement mathématique ; dégrèvement |
| TJ Nanterre 29/09/2025 n° 24/01787 | compte courant traité comme prêt sans terme : un vingtième écarté par année écoulée |
| TJ Grasse 06/08/2026 n° 25/05439 | antériorité à l'IFI insuffisante : ni convention, ni échéancier, SCI sans revenus logeant ses associés ; rejet |

Conséquences pratiques :
- présenter toujours **deux chiffrages** : compte courant déduit et non déduit ;
- dossier de preuve : convention écrite, date certaine, origine des fonds,
  intérêt, échéancier respecté, capacité de remboursement de la SCI, motif
  patrimonial ou civil étranger à l'impôt ;
- même si la preuve est faite au II, le compte sans terme reste exposé au III.

## Phase 4 — Passif personnel, impôt, plafonnement

1. Passif : CGI art. 974 (vérifié 21/12/2026) et BOI-PAT-IFI-20-40-10 : dette
   existante au 1er janvier, afférente à un bien imposable, dépense visée par le
   texte ; prêts in fine et sans terme réduits ; prêts familiaux ; plafonnement
   au-delà d'un certain patrimoine. Dette de la résidence principale : limitée à
   la valeur après abattement (§ 160).
2. Impôt : CGI art. 977, décote comprise ; réductions pour dons (978) ;
   plafonnement (979) avec sa clause anti-abus sur les revenus logés dans une
   société ; impôt étranger (980).
3. **Script** (obligatoire) : dans le clone du dépôt, retrouver
   `calcul_ifi.py` et `parametres_ifi.json` par leur nom.
   - relire les paramètres à la source pour l'année traitée et corriger le
     fichier si besoin ;
   - lancer `--test` (exemples chiffrés du BOFiP) ; un échec interdit l'usage ;
   - lancer le dossier, puis recouper avec le classeur. Écart = erreur à
     trouver avant toute remise.
   Script indisponible : refaire le calcul par un second moyen et le dire.
4. Résultat sous le seuil : le dire avec la marge, et conserver le dossier de
   calcul (l'administration peut discuter les valeurs plus tard).
5. Redevable proche du seuil : montrer la sensibilité (valeur d'un immeuble
   plus ou moins 10 %, compte courant déduit ou non).

## Phase 5 — Risques et leviers

- **Reprise** : CGI et LPF art. L. 180 (délai abrégé si l'exigibilité ressort
  de la déclaration) et L. 186 (vérifié 21/12/2026). Une rubrique non remplie
  fait perdre le délai court.
- **Bonne foi** : dirigeant ou associé minoritaire qui ne pouvait pas connaître
  la fraction imposable (965, 3°) : demande d'information écrite à la société.
- **Régularisation** spontanée quand une année antérieure est fausse : chiffrer
  droits et intérêts, puis comparer au risque.
- **Leviers à examiner**, chacun avec son risque : emprunt bancaire amortissable
  plutôt que compte courant, donation temporaire d'usufruit, exonération
  professionnelle rétablie, dons, cession d'actifs, bois et baux ruraux. Tout
  montage dont le seul effet est l'IFI est signalé (LPF art. L. 64 et L. 64 A).

## Phase 6 — Sortie

```
## IFI [année] — [foyer]
**Résultat** : base nette, impôt, position par rapport au seuil
**Hypothèses à confirmer** : [liste, en tête]
1. Périmètre et exclusions (bien, texte, pièce)
2. Valeur imposable par société (les trois montants, limite retenue)
3. Passif admis et passif écarté (motif)
4. Impôt, réductions, plafonnement
5. Variante défavorable (comptes courants, exonération refusée)
6. Certain / discuté / incertain — recommandations et repli
7. Échéances
```

Classeur interne par défaut : feuilles Hypothèses, Immeubles, Sociétés, Passif,
Impôt, Sensibilité ; formules vivantes.

## Checklist avant remise

- [ ] Date de référence 1er janvier partout ; versions des textes à cette date
- [ ] Chaque société calculée du bas vers le haut, trois montants visibles
- [ ] Chaque dette classée et sourcée ; comptes courants chiffrés deux fois
- [ ] Une seule résidence principale ; résidence logée en SCI : abattement non
      appliqué sans texte
- [ ] Script `--test` réussi, résultat identique au classeur
- [ ] Hypothèses en tête, valeurs vénales justifiées
- [ ] Fin de livrable du socle § 9 (relecture adverse comprise)
