---
name: sci-patrimoniale
description: "Vie des SCI et sociétés patrimoniales pour ECA EXPERTISE : création, choix IR ou IS et bascule, statuts sur mesure, capital démembré, vote et bénéfices entre usufruitier et nu-propriétaire, clé de répartition d'une plus-value avant la vente, comptes courants, logement gratuit, décès, retrait, agrément. Déclencher sur : SCI, société civile, option IS, revenus fonciers en société, usufruitier de parts, distribution du prix de vente, compte courant de SCI, retrait d'un associé, décès d'un associé, sortie d'un immeuble. NE PAS utiliser pour un chiffrage seul (→ calcul-plus-value), l'IFI (→ calcul-ifi), une liquidation (→ dissolution-liquidation-tup), une stratégie familiale globale (→ strategie-patrimoniale) ou un acte sans question de fond (→ redaction-acte)."
---

# SCI et sociétés patrimoniales — ECA EXPERTISE

Charger `socle-eca` (actes notariés : § 7.3). Tout taux, seuil ou délai se relit à la
source, à la date de l'opération.

Le dossier SCI est le plus fréquent du cabinet et le plus trompeur : la règle
applicable dépend presque toujours des **statuts** et de la **date**. Lire les
statuts à jour en entier, et les actes de démembrement, avant toute réponse.

---

## Phase 0 — Données

1. Statuts à jour, actes modificatifs, donations de parts et conventions de
   démembrement ou de quasi-usufruit (lecture intégrale).
2. Répartition des parts : pleine propriété, usufruit, nue-propriété, numéros,
   origine, régimes matrimoniaux, mineurs ou majeurs protégés.
3. Régime fiscal **effectif** : option déposée, déclarations 2072 ou liasse,
   location nue ou meublée, TVA.
4. Immeubles : prix, dates, travaux, amortissements, emprunts et garanties.
5. Comptes courants par associé, conventions, origine des fonds.

Avec Juriacte et Radar pour la situation légale, Pennylane pour les comptes.

## Phase 1 — Aiguillage

| Demande | Traitement |
|---|---|
| Créer, choisir le régime | Phase 2, puis `constitution-societe` (statuts, formation, options) |
| Distribuer, vendre un immeuble, partager un prix | Phase 3, puis `calcul-plus-value` |
| Avancer, rembourser, laisser un compte débiteur ; avance par la société d'exploitation | Phase 4 |
| Loger un associé, louer meublé, louer à la société d'exploitation | Phase 5 |
| Décès, retrait, exclusion, agrément, cession ou donation de parts | Phase 6 |
| Sortir l'immeuble, dissoudre | Phase 7, puis `dissolution-liquidation-tup` |

## Phase 2 — IR ou IS : la décision à ne pas prendre sur un taux

Textes : CGI art. 8, 206, 239, 202 ter (vérifié 21/12/2026).

- **À comparer sur la durée du projet**, sortie comprise : impôt annuel,
  distribution, plus-value sur valeur nette comptable à l'IS contre régime des
  particuliers à l'IR, IFI, transmission. Un tableau limité à l'impôt des
  premières années est refusé.
- **Location meublée** : elle entraîne l'IS de plein droit (206, 2) sous réserve
  d'une tolérance à lire au BOFiP. À vérifier avant toute rédaction d'objet
  social.
- **Option** : date limite, forme, faculté de renonciation puis irrévocabilité
  (239, 1) ; option de la société distincte de l'accord des associés exigé par
  les statuts.
- **Bascule IR vers IS** : effets de cessation, déclarations dans le délai du
  202 ter, choix d'inscription au bilan d'ouverture (valeur d'origine et
  amortissements, ou valeur réelle). Une bascule de fait, par la location
  meublée, laisse un exercice à régulariser.
- **Associés soumis à l'IS** : part de résultat selon le 238 bis K, même quand
  la SCI reste à l'IR.
- **Clause statutaire** : les bénéfices sociaux répartis autrement que selon le
  capital doivent l'être par un acte dont la date est utile fiscalement
  (Phase 3).

## Phase 3 — Démembrement : qui vote, qui reçoit, qui paie

| Flux | Règle de départ | Attention |
|---|---|---|
| Bénéfice courant | usufruitier (C. civ. art. 1844, vote sur l'affectation) | convention de vote possible, sans priver le nu-propriétaire du droit de participer |
| Réserves distribuées | nu-propriétaire en capital ; usufruitier en quasi-usufruit | Cass. com. 27/05/2015 n° 14-16.246 ; Cass. 1re civ. 22/06/2016 n° 15-19.471 |
| Prix de vente de la totalité des actifs | nu-propriétaire, avec quasi-usufruit de l'usufruitier, sauf convention | Cass. 3e civ. 19/09/2024 n° 22-18.687 |
| Dette de restitution | passif successoral sous condition | CGI art. 774 bis (somme d'argent, exceptions du texte) |

(Arrêts et textes lus le 21/12/2026.)

**Clé de répartition de la plus-value** (position du cabinet, à relire dans
`positions-eca`) : une répartition différente du capital n'est utile que si elle
résulte d'un acte **enregistré avant la vente**. Après la vente, elle ne
protège plus. CGI art. 150 VF, II, et doctrine à relire ; ne jamais antidater.

**Usufruitier** : il n'est pas associé (Cass. 3e civ. 16/02/2022 n° 20-15.164),
mais il participe aux décisions collectives selon le texte et les statuts. Toute
AG de SCI démembrée convoque usufruitiers et nus-propriétaires.

**Rédaction** : prévoir dans les statuts le sort des réserves, du prix de vente,
du compte courant, du quasi-usufruit (garantie, emploi, date certaine) et la
charge de l'impôt de plus-value quand celui qui paie n'est pas celui qui reçoit.

## Phase 4 — Comptes courants

- **Remboursable à tout moment** sauf convention ou statuts contraires
  (Cass. com. 10/05/2011 n° 10-18.749 ; Cass. com. 12/02/2025 n° 23-17.483 ;
  lus le 21/12/2026). Pour une SCI endettée : convention de blocage écrite,
  compatible avec la banque.
- **Débiteur** : aucune interdiction générale propre à la SCI, mais objet
  social, intérêt social, intérêts, et imposition possible à l'IS (CGI art. 111,
  a). Clause de confusion ou de compensation à vérifier au décès.
- **Avance de la société d'exploitation à la SCI du dirigeant** : en principe
  écartée (personne interposée, monopole bancaire, intérêt social) ; voies de
  remplacement dans `conventions-intragroupe`, fiche trésorerie.
- **Donation du compte ou des fonds** : l'inscription au nom des enfants n'est
  pas une donation prouvée. Acte, déclaration de don, traçabilité.
- **IFI** : compte courant du foyer écarté par principe (→ `calcul-ifi`).

## Phase 5 — Occupation et locations

| Situation | SCI à l'IR | SCI à l'IS |
|---|---|---|
| Associé logé gratuitement | pas de loyer imposé pour le logement réservé (CGI art. 15, II), charges non déductibles | loyer normal réintégré et avantage distribué : TA Nîmes 16/02/2024 n° 2202021 ; TA Nice 12/12/2024 n° 2203671 |
| Location à la société d'exploitation | bail écrit, loyer de marché prouvé, TVA sur option, aménagements du locataire : `analyse-contrat`, fiche bail, § 4 | idem ; conventions entre sociétés liées |
| Location meublée | risque d'IS de plein droit ; à l'IR, plafonds d'amortissement du loueur non professionnel applicables aussi par société (CGI art. 39 C, socle § 5) | à valider avec l'objet social |

Mise à disposition gratuite : objet social **et** décision des associés ;
sans eux, la responsabilité du gérant et la validité de l'acte sont en jeu.

**Taxe annuelle de 3 %** sur les immeubles : l'engagement ancien ne suffit
plus, une déclaration annuelle peut être due par la SCI. Contrôler l'exonération
et l'échéance (CGI art. 990 E ; socle § 5).

## Phase 6 — Parts : cession, donation, décès, retrait

1. **Forme de la cession** (société à prépondérance immobilière) : à peine de
   nullité, acte authentique, acte contresigné par avocat, ou acte rédigé par
   l'expert-comptable **dans les seuls cas où il y est légalement habilité**
   (C. civ. art. 1865-1, vérifié 21/12/2026 ; socle § 5). Un acte signé entre
   associés seuls est nul. Champ (donation, apport, décès) : socle § 5 et
   réponse ministérielle qui y figure ; dans le doute, forme protectrice.
   Donation : notaire.
2. **Agrément** : statuts d'abord, puis texte supplétif ; conjoint commun en
   biens (C. civ. art. 1832-2).
3. **Décès** : lire d'abord la clause des statuts (continuation, agrément) ;
   l'héritier non agréé n'a droit qu'à la valeur des parts, fixée au jour du
   décès (C. civ. art. 1870-1). Indivision des parts : mandataire commun.
4. **Retrait** : statuts, unanimité ou juste motif (C. civ. art. 1869) ;
   remboursement en valeur, expert de l'article 1843-4 ; vérifier que la SCI
   peut payer avant de conseiller. Rachat, annulation, intérêts d'emprunt et droits :
   `operations-capital`, fiche réduction.
5. **Valeur** : `evaluation-titres-fonds`.
6. **Dette sociale** : chaque associé répond indéfiniment à proportion de sa
   part (C. civ. art. 1857) : à dire avant l'entrée d'un enfant ou d'une
   société d'exploitation au capital.

## Phase 7 — Sortir l'immeuble

Comparer au moins : vente puis distribution, attribution en liquidation,
retrait d'associé payé en nature, cession des parts, conservation. Pour chaque
voie : impôt de la société, impôt des associés, droits et taxe de publicité
foncière, notaire, trésorerie. À l'IS, la valeur nette comptable commande.
Associé unique après cession ou décès : pas de dissolution de plein droit, mais
elle peut être demandée en justice sans régularisation dans l'année (C. civ.
art. 1844-5) : prévoir vite un second associé.

## Phase 8 — Sortie

```
**En bref** : réponse et action à mener
1. Ce que disent les statuts (articles cités)
2. Règle, texte ou arrêt — certain / discuté / incertain
3. Chiffres réels du dossier (jamais une comparaison théorique)
4. Recommandation, repli, clause proposée
5. Actes à établir (skill), qui signe, ordre, échéances
6. Effets sur l'IFI et la succession, avec le skill à charger
```

Actes : `redaction-acte` (décès : fiche F16), forme des modèles, sans standard M&A.

Fin de livrable : `socle-eca` § 9 (relecture adverse comprise).
