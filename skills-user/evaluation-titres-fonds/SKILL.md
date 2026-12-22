---
name: "evaluation-titres-fonds"
description: "Évaluation de titres de société non cotée (100 % ou bloc) et de fonds de commerce, fonds artisanal ou clientèle pour ECA EXPERTISE : choix des méthodes, retraitements, pondération, décotes et classeur Excel formulé. Déclencher sur : évaluation de parts ou d'actions, valeur des titres, combien vaut la société, valeur d'un bloc, sortie ou rachat d'un associé, évaluation d'un fonds ou d'une patientèle, droit au bail, barème de fonds, multiple d'EBE, valeur mathématique, valeur de productivité, décote de minorité ou d'illiquidité, valeur d'apport ou de donation. NE PAS utiliser pour l'impôt du cédant (→ calcul-plus-value), un acte de cession de titres (→ protocole-cession) ou de fonds (→ cession-fonds), ou une garantie (→ gap)."
---

# Évaluation de titres non cotés et de fonds

Charger `socle-eca`. Ce skill fournit la valeur motivée ; les skills d'opération
(`lettre-intention`, `protocole-cession`, `cession-fonds`, `holding-apport`,
`operations-capital` pour une prime d'émission ou un rachat, `strategie-patrimoniale`,
`calcul-plus-value`) l'appellent plutôt que de la recalculer.

## Principes

1. **Deux temps, validation entre les deux** : note de méthodes **sans calcul**, puis
   calculs après accord exprès de Yoann.
2. **Lecture intégrale** des pièces du dossier, scans compris, et de la documentation
   d'évaluation du dépôt utile au cas (Mémento : titres non cotés, fonds, barèmes par
   profession ; guide DGFiP) : `corpus.py lire`, avec `--ocr` pour les scans et contrôle
   visuel de tout tableau chiffré décisif.
3. **Sources** : guide DGFiP, édition en vigueur du **30/06/2026** (vérifié 21/12/2026),
   à citer avec son édition ; celle de 2006 sert à discuter une évaluation antérieure. Un
   résumé doctrinal n'est pas une source primaire : relire la décision et signaler l'écart.
4. **Chaque hypothèse de jugement est isolée, sourcée et modifiable** (coefficient, taux,
   multiple, décote, part de chiffre d'affaires perdue).
5. **Un risque n'est traité qu'à un seul endroit** : flux, prime de taux ou décote.
6. **Livrable par défaut : le seul classeur Excel**, document de travail interne. Ni mail,
   ni Word, ni PowerPoint sans consigne expresse.

## Cadrage (préalable)

- Qui demande, pour quoi, à quelle date : cession à un tiers, sortie ou rachat d'un
  associé, donation ou succession, apport, valeur fiscale ; 100 % ou bloc, majoritaire,
  minorité de blocage ou minoritaire. Date par défaut : derniers comptes clos ; situation
  intermédiaire seulement si le cabinet l'a arrêtée.
- **Donation d'une PME dirigée par le donateur** : proposer le rescrit-valeur (LPF L. 18,
  vérifié 21/12/2026 : silence de six mois valant accord ; réserves dans
  `strategie-patrimoniale`).
- **Demande d'un associé alors qu'ECA est l'expert-comptable de la société** : signaler le
  conflit d'intérêts (code de déontologie, décret n° 2012-432, art. 145, 5°) et le secret
  professionnel (ordonnance n° 45-2138, art. 21), vérifiés 28/10/2026, à relire. Proposer,
  de la plus sûre à la moins sûre : A. évaluation neutre commandée par la société ou tous
  les associés, même rapport pour tous (recommandée) ; B. mission personnelle avec lettre
  distincte (ECA ne pourra plus être expert au sens de l'article 1843-4) ; C. décliner et
  orienter vers un évaluateur indépendant.

## Premier temps : diagnostic et note de méthodes

**Pièces** : comptes N et N-1 au moins, statuts et pacte, bail, PV d'AG, rapports,
demande du client. **Pennylane** : états clos, grand livre des comptes à expliquer
(charges à payer, attente, salaires), rémunérations et charges des dirigeants (641, 644,
CSG en 637), totaux du bilan.

**Statuts** : agrément et préemption, entre associés et pour les tiers ; clause de prix
(l'expert de l'article 1843-4 doit l'appliquer) ; exclusion, retrait, non-concurrence ;
majorités et révocation ; comptes courants ; droits attachés aux parts.

**Cible** : taille, ancienneté, dépendance aux dirigeants ou praticiens, fonds créé ou
acquis, bailleur lié, trésorerie et BFR (avances, cartes cadeaux), distributions, rotation
des stocks, faits postérieurs à la clôture.

Lire en entier `references/methodes.md`, puis répondre **dans la conversation** : cadre ;
méthodes retenues et exclues avec leur motif ; retraitements ; pondération ; primes et
décotes (certain, doctrine ou jurisprudence, incertain) ; pièces manquantes ; décisions
attendues.

## Second temps : classeur (skill xlsx)

`<CLIENT>_Evaluation_<objet>_<date>_TRAVAIL_INTERNE.xlsx`, onglets :

1. **Synthèse** : valeur de 100 %, unitaire, blocs par associé, comptes courants pour
   mémoire, contrôles (valeur / EBE, valeur / CA, écart patrimoine et rentabilité).
2. **Données** : compte de résultat et bilan, totaux égaux aux comptes approuvés, source
   par ligne.
3. **Hypothèses** : cellules jaunes, texte bleu, justification et source.
4. **EBE_normatif** : retraitements par scénario et seuils.
5. **Valeur_mathématique** et / ou **Fonds**.
6. **Rentabilité** : coût du capital, éléments de passage, productivité, multiple d'EBE.
7. **Sensibilités** : barème, pondérations, perte de chiffre d'affaires, taux.
8. **Méthodes_Références** : méthodes retenues et exclues, références et leur statut.

Formules seulement, aucune valeur calculée en dur ; planchers à 0 motivés ; recalcul
jusqu'à zéro erreur ; rendu contrôlé ; copie dans le dossier client si le poste est relié.

## Remise

Chaque chiffre de la réponse rapproché du classeur ; statut de chaque référence
(primaire, doctrine du dépôt, secondaire : taux de marché, prime, population) ; pièces non
vues. Fin de livrable : `socle-eca` § 9 ; la relecture adverse prend le rôle du
vérificateur, puis de l'expert de l'autre partie. Réponse courte, avec ses sources.

Sur consigne expresse seulement : brouillon de mail (jamais envoyé, fichier à joindre à
la main), rapport ou courrier Word, présentation.
