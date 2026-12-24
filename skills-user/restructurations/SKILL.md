---
name: restructurations
description: "Restructurations de sociétés pour ECA EXPERTISE : fusion (classique, simplifiée entre mère et filiale ou sœurs détenues à 100 %, à 90 %), scission, apport partiel d'actif (APA) sous le régime des scissions ou simplifié, fusion de sociétés civiles, et choix entre TUP, fusion simplifiée et APA. Couvre traité et mentions obligatoires, rapports, publicité, oppositions, date d'effet, contrats, bail, salariés, régime fiscal (210 A, 210 B, agrément), droits, TVA. Déclencher sur : fusion, absorption, fusion simplifiée, fusion-absorption, traité de fusion, projet de fusion, scission, apport partiel d'actif, APA, branche complète d'activité, filialisation d'une activité par une société, mali de fusion, 210 A, 210 B, restructuration de groupe, simplification de l'organigramme. NE PAS utiliser pour l'exécution d'une TUP (→ dissolution-liquidation-tup), un apport de titres à une holding par une personne physique (→ holding-apport) ou une cession (→ protocole-cession, cession-fonds)."
---

# Restructurations

Charger `socle-eca` ; rédaction selon les étapes 3 à 8 de `redaction-acte`.

Une restructuration transmet un patrimoine entier ou une branche. Le risque n'est pas
dans la transmission, mais dans ce qu'elle emporte sans qu'on l'ait vu : contrat
résiliable, prêt exigible, sûreté, autorisation personnelle, déficit perdu, plus-value
latente, salarié, créancier qui s'oppose.

## Phase 0. Cadrage

- **Client** : opération interne à un groupe à détention identique (conseil du groupe),
  ou parité négociée entre actionnariats différents (camp : `socle-eca` § 7.4). Un camp
  réapparaît aussi avec un minoritaire, ou si l'opération prépare une vente ou l'entrée
  d'un tiers ; vérifier alors l'absence de conflit d'intérêts du cabinet.
- **Objectif réel** en une ligne : simplifier, réunir ou isoler une activité, préparer
  une cession, remonter de la trésorerie, préserver des déficits, transmettre. Un
  objectif fiscal principal, ou l'un des objectifs principaux, exclut le régime de
  faveur ; l'absence de motif économique valable le fait présumer (CGI art. 210-0 A,
  III, vérifié 23/10/2026).
- **Organigramme avant et après** : capital, droits de vote, nature des titres,
  démembrements, régime fiscal de chaque entité.

## Phase 1. Choix de l'opération (à valider par Yoann avant toute rédaction)

Lire `references/choix-operation.md` : TUP, fusion simplifiée, fusion à 90 %, fusion
classique, scission, APA, comparés sur la détention, les décisions, les rapports, la
publicité, les créanciers, la date d'effet et la rémunération.

- **TUP ou fusion simplifiée** : date d'effet subie ou maîtrisée, rétroactivité,
  associé unique personne morale ou sociétés sœurs, coût, calendrier, option 210 A.
  Comparatif chiffré. TUP retenue : `dissolution-liquidation-tup`.
- **APA ou apport en nature simple** : la branche entière (contrats, dettes, salariés),
  ou des biens désignés. Apport par une personne physique : `holding-apport`.

## Phase 2. Inventaire de ce qui est transmis

Pour chaque société : statuts, pacte, Juriacte et Radar, bilans, situation
intermédiaire, déficits reportables, comptes courants, CAC. Puis un tableau (élément,
régime de transfert, accord ou formalité, risque) :
- **Bail commercial** : la bénéficiaire est substituée de plein droit au preneur,
  nonobstant toute stipulation contraire (fusion, scission, TUP, APA selon L. 236-27) ;
  le tribunal peut substituer une garantie (C. com. L. 145-16, vérifié 23/10/2026).
- **Contrats** : intuitu personae, changement de contrôle, exigibilité anticipée en cas
  de fusion, préservée par C. com. L. 236-15, dernier alinéa (vérifié 23/10/2026) :
  prêts, crédits-baux, clients, fournisseurs, franchise, marchés publics.
- **Autorisations et qualifications** personnelles ; **sûretés et cautions**.
- **Immeubles** : publicité foncière, notaire associé au calendrier ; **marques** :
  inscription des transmissions (INPI, EUIPO).
- **Salariés** : contrats maintenus de plein droit (C. trav. L. 1224-1) ; CSE consulté
  avant la décision (C. trav. L. 2312-8, II, 2°) (vérifiés 23/10/2026) ; accords
  collectifs, représentants, épargne salariale.
- **Comptes courants, dettes et conventions intragroupe** : confusion, conventions à
  résilier ou à réécrire pour le groupe nouveau (`conventions-intragroupe`), sortie
  d'intégration fiscale. Société absorbée ou absorbante en perte : assainir avant
  (`operations-capital`).

## Phase 3. Régime fiscal

Lire `references/fiscalite.md` avant le traité : 210 A et 210 B, agrément, déficits,
intégration, enregistrement, TVA, obligations déclaratives, valorisation comptable.
Chiffrer l'impôt évité ou différé, le coût d'un agrément, les déficits perdus.

## Phases 4 et 5. Calendrier et actes

Lire `references/traite-calendrier.md` : rétroplanning, déclaration de conformité,
mentions obligatoires du projet (R. 236-1), ossature du traité, actes d'accompagnement.
Aucun modèle de traité au dépôt au 23/10/2026 : construire selon l'ossature, puis
proposer un modèle anonymisé.

## Ce qui fait échouer une opération

- Détention à 100 % non **permanente** du dépôt à la réalisation (cession d'une action,
  BSA, AGA).
- Date d'effet hors des bornes de C. com. L. 236-4, ou date unique sans distinguer effet
  juridique et effet comptable et fiscal.
- Ensemble qualifié à tort de « branche complète » : régime de faveur perdu sans
  agrément.
- Titres reçus en APA : ils portent la plus-value latente des biens apportés (CGI
  art. 210 B, 2).
- Engagements de 210 A non reproduits intégralement ; rapport d'échange, prime, boni ou
  mali non recalculés par script.
- CSE consulté après la décision ; immeuble ou marque oubliés.

Fin de livrable : `socle-eca` § 9 (contradicteurs : administration, minoritaires,
créanciers).
