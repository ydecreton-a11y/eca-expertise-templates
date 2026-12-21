---
name: remuneration-dirigeant
description: "Rémunération des dirigeants pour ECA EXPERTISE : statut social (gérant majoritaire TNS, gérant minoritaire ou président assimilé salarié), optimisation et arbitrage salaire ou dividendes chiffré par script, seuil de 10 %, option pour le barème, management fees et holding présidente, prime, régularité de la décision, risques URSSAF et fiscaux. Déclencher sur : rémunération du dirigeant, salaire ou dividendes, arbitrage, TNS ou assimilé salarié, SARL ou SAS pour le statut, prime de gérance, cotisations sur dividendes, combien me verser, management fees. NE PAS utiliser pour les actes annuels (→ juridique-annuel), créer la holding (→ holding-apport), les particularités d'une SEL ou d'un ordre (→ professions-liberales, en premier)."
---

# Rémunération du dirigeant — ECA EXPERTISE

> **Socle** : charger `socle-eca` (ouverture du dossier, connecteurs,
> vérification, pièges datés § 5, fin de livrable § 9). Aucun taux, plafond ou
> barème n'est repris de mémoire : chacun se relit à la source pour l'année
> traitée. **Aucune comparaison sans les chiffres réels du dossier** (règle du
> 01/12/2026).

La question posée est « salaire ou dividendes ? ». La question utile est :
**de combien le dirigeant a-t-il besoin, quels droits veut-il acquérir, et que
supporte la société ?** Le net maximal n'est qu'un des critères.

---

## Phase 0 — Données

| Bloc | À obtenir |
|---|---|
| Société | forme, capital libéré, primes, résultat avant rémunération, déficits, trésorerie, emprunts et clauses bancaires, chiffre d'affaires |
| Détention | capital du dirigeant, du conjoint ou partenaire et des enfants mineurs ; fonctions de chacun ; holding |
| Comptes courants | solde **moyen** annuel par personne du groupe familial |
| Foyer | parts, autres revenus, besoin net annuel, projets d'emprunt |
| Droits | âge, trimestres, retraite acquise, prévoyance, aides en cours (création, France Travail) |
| Droit des sociétés | statuts, dernière décision de rémunération, exercice en cours ou clos |

Pennylane pour les comptes. Donnée manquante : la demander ; à défaut, hypothèse
en tête du livrable.

## Phase 1 — Statut social

Textes : CSS art. L. 311-3 (11°, 23°) et L. 611-1 (vérifié 21/12/2026).

| Situation | Régime | Dividendes |
|---|---|---|
| Gérant majoritaire de SARL ou associé unique gérant | indépendant (TNS) | cotisations au-delà du seuil de 10 % |
| Gérant minoritaire ou égalitaire de SARL, rémunéré | assimilé salarié | prélèvements sociaux du capital |
| Président ou directeur général de SAS, rémunéré | assimilé salarié | prélèvements sociaux du capital |
| Président non rémunéré | pas d'affiliation à ce titre, donc aucun droit | idem |
| Holding présidente ou gérante | analyser la personne physique qui agit | Phase 4 |
| SEL, SPFPL, profession à ordre | `professions-liberales` d'abord | idem |

- La **majorité du gérant** se calcule avec les parts du conjoint, du
  partenaire de PACS et des enfants mineurs, et avec celles des autres gérants
  (collège). Usufruit et détention par une société interposée : à analyser, pas
  à supposer.
- L'assimilé salarié n'est pas couvert par l'assurance chômage au titre du
  mandat. Cumul avec un contrat de travail : fonctions distinctes, lien de
  subordination, contrat antérieur ou convention contrôlée.

## Phase 2 — Règles de calcul à relire

| Élément | Texte |
|---|---|
| Assiette sociale du TNS, abattement forfaitaire, plancher et plafond | CSS art. L. 131-6, L. 136-3 et D. 136-5 |
| Seuil de 10 % : capital libéré, primes, comptes courants (moyenne annuelle) | CSS art. L. 136-3 et R. 131-7 |
| Taux TNS par risque | CSS art. D. 621-1 à D. 621-3, D. 613-1, D. 633-3, D. 635-7 |
| CSG, CRDS et prélèvements sociaux du capital | CSS art. L. 136-8 ; socle § 5 |
| Impôt : rémunération, dividendes, frais professionnels | CGI art. 62, 83, 158, 200 A et 197 |
| Impôt sur les sociétés, taux réduit et ses conditions | CGI art. 219 |

(Vérifié 21/12/2026.)

Trois erreurs relevées dans d'anciens calculs du cabinet, à ne pas refaire :
1. compter l'impôt du dirigeant deux fois dans le « coût global » ;
2. oublier la part de dividendes et le compte courant **du conjoint** dans le
   seuil de 10 % ;
3. supposer le taux réduit d'IS sans contrôler ses conditions.

## Phase 3 — Arbitrage chiffré

1. Dans le clone du dépôt, retrouver par leur nom `arbitrage_remuneration.py`
   et `parametres_remuneration.json`. Relire les paramètres à la source, les
   corriger, puis lancer `--test` ; un échec interdit l'usage.
2. Lancer le dossier avec le statut réel. Comparer TNS et assimilé seulement si
   un changement de forme est envisageable.
3. Lire la grille **à coût constant pour la société** : charge, cotisations, IS,
   dividendes, prélèvements, impôt, net. Vérifier que ressources = emplois.
4. Profession à caisse propre : profil « tns » du script **inadapté** sans
   remplacer les cotisations vieillesse et invalidité-décès.
5. Affiner par simulateur officiel ou logiciel de paie avant remise d'un
   montant au client (AT-MP, prévoyance, taux propres à la société).

### Lecture du résultat

| Critère | Penche vers la rémunération | Penche vers les dividendes |
|---|---|---|
| Droits à retraite, indemnités journalières, invalidité | oui, seule créatrice de droits | non |
| Bénéfice taxé à l'IS au taux normal | oui (déductible) | moins |
| Tranche d'impôt faible du foyer | selon frais | option pour le barème à tester |
| TNS avec capital et compte courant faibles | oui, dividendes cotisés | jusqu'au seuil seulement |
| Assimilé salarié | coût social élevé | souvent mieux en net, sans droits |
| Besoin régulier, emprunt personnel | oui | irrégulier, après approbation des comptes |
| Bénéfice incertain | fixe modéré et prime | suppose un bénéfice distribuable |
| Exonération professionnelle d'IFI | oui, condition de rémunération | peut la faire perdre (`calcul-ifi`) |
| Dutreil, fonction exercée | à vérifier | à vérifier |

**Solution de base à tester en premier** : rémunération qui couvre le besoin
courant et valide les droits recherchés ; complément en dividendes jusqu'au
seuil de 10 % (TNS) ou selon la trésorerie (assimilé) ; surplus laissé en
société ou remonté à la holding. S'en écarter si les chiffres le justifient.

**Autres leviers à examiner**, chacun avec son texte : épargne retraite et
prévoyance (CGI art. 154 bis pour le TNS), épargne salariale, frais réels et
indemnités, loyer versé au dirigeant propriétaire, intérêts de compte courant,
véhicule, augmentation de capital ou blocage du compte courant pour relever le
seuil. Transformation SARL en SAS pour le seul statut social : chiffrer coût,
cession future et perte de protection, jamais sur le seul net.

## Phase 4 — Holding et management fees

- Convention : prestations réelles, distinctes des fonctions du dirigeant,
  prix justifié, facturation, autorisation. Sinon risques d'acte anormal de
  gestion, d'absence de cause et de **requalification en rémunération** :
  Cass. 2e civ. 04/06/2026 n° 23-20.189 (lu le 21/12/2026), sans que l'URSSAF
  ait à suivre l'abus de droit.
- Rémunération du dirigeant au niveau de la holding : décision de la holding,
  affiliation propre, refacturation et TVA. Mise en place : `holding-apport`.

## Phase 5 — Régularité et risques

| Point | Règle | Source |
|---|---|---|
| SARL, qui décide | rémunération fixée par les statuts ou les associés ; le gérant associé peut voter | C. com. art. L. 223-18 ; Cass. com. 04/05/2010 n° 09-13.205 |
| SARL, sans décision | restitution possible, même si le montant n'est pas excessif | Cass. com. 15/03/2017 n° 14-17.873 |
| SAS | organe et forme fixés par les statuts : les lire ; à défaut de clause, le faire régulariser | statuts |
| Conventions | avantage consenti hors mandat : contrôle | C. com. art. L. 223-19 et L. 227-10 |
| Rémunération excessive | non déductible et distribuée | CGI art. 39, 62 et 111 |
| Prime | décidée et exigible avant la clôture pour l'exercice visé | exercice à vérifier, pas de décision rétroactive |
| Dividendes | comptes approuvés, bénéfice distribuable, réserve légale ; acompte sur bilan certifié | `juridique-annuel` |

Ne jamais rédiger une décision antidatée. Exercice clos sans décision :
approbation par l'assemblée et risque expliqués.

## Phase 6 — Sortie

```
**En bref** : montant de rémunération, montant de dividendes, net du foyer
**Hypothèses à confirmer** : [en tête, obligatoires]
1. Statut social et preuve
2. Tableau comparatif (3 scénarios au plus : actuel, recommandé, repli)
3. Ce que le net ne montre pas : droits, trésorerie, risques
4. Recommandation et point de bascule (à partir de quel résultat elle change)
5. Décisions à prendre et dates → juridique-annuel ou redaction-acte
```

Classeur interne avec formules ; note client seulement sur demande
(`note-information-client`, 2 à 3 pages).

## Checklist avant remise

- [ ] Statut établi sur la répartition réelle, conjoint et enfants mineurs inclus
- [ ] Seuil de 10 % calculé sur le capital libéré et la moyenne des comptes
- [ ] Paramètres relus ; script `--test` réussi ; ressources = emplois
- [ ] Impôt non compté deux fois ; taux réduit d'IS vérifié
- [ ] Droits sociaux présentés à côté du net
- [ ] Décision régulière prévue avant tout versement
- [ ] Fin de livrable du socle § 9 (relecture adverse comprise)
