---
name: constitution-societe
description: "Création d'une société pour ECA EXPERTISE (SAS, SASU, SARL, EURL, société civile) : choix de la forme et de ses effets, apports et capital, conjoint, statuts sur mesure, actes passés pendant la formation et leur reprise, dirigeants, dépôt des fonds, siège, options fiscales, bénéficiaires effectifs, immatriculation. Déclencher sur : créer une société, constitution, statuts constitutifs, SAS ou SARL pour un projet, passer en société, société en formation, reprise des engagements, dépôt du capital, apport en numéraire, en nature ou en industrie, dispense de commissaire aux apports, domiciliation, immatriculation. NE PAS utiliser pour une SEL, une SPFPL ou une profession à ordre (→ professions-liberales, en premier), un apport de titres à une holding (→ holding-apport), la stratégie d'une SCI familiale (→ sci-patrimoniale, en premier), une modification ultérieure des statuts (→ redaction-acte) ou une opération sur le capital (→ operations-capital)."
---

# Constitution d'une société

Charger `socle-eca` et lire `00_Second_Cerveau/FORME-ACTES.md`. Les statuts
sont un acte de la vie sociale, avec leur présentation propre (§ 7 : sommaire, définitions
légères, délais et notifications, pacte, adaptation à la forme), sans appareil M&A.
L'exigence porte sur le fond. Chaque clause est écrite pour le jour où un
associé part, meurt, divorce, bloque ou vend ; chaque choix est relié à ses
effets fiscaux, sociaux et patrimoniaux, et la remise les dit.

Toutes les références de ce fichier ont été lues à la source le 22/12/2026 ;
les relire à la date de l'acte.

| Sujet | Fiche à lire en entier |
|---|---|
| Apports, capital, commissaire, conjoint, apport d'une entreprise | `references/apports-fondateurs.md` |
| Contrats signés avant l'immatriculation, reprise | `references/societe-en-formation.md` |
| Clauses décisives des statuts, avec rédactions | `references/clauses-statuts.md` |
| Siège, dépôt des fonds, publicité, bénéficiaires effectifs, options et échéances | `references/formalites-options.md` |

SAS : appliquer en plus `01_Statuts/DEFAUTS_CONNUS_MODELES_SAS.md`.

## 1. Ce qui commande les statuts

À connaître avant d'écrire ; ce qui manque se demande en une fois.

- **Projet à cinq ans** : investisseur, salariés au capital, cession,
  transmission, holding. Si l'un de ces événements est probable, la SAS évite
  une transformation ultérieure (unanimité, commissaire à la transformation).
- **Fondateurs** : capacité, mineur, personne morale, régime matrimonial,
  résidence fiscale, interdiction de gérer, engagements envers un employeur ou
  un ancien associé (non-concurrence, loyauté). Une clause d'exclusivité ne peut
  être opposée au salarié créateur pendant un an, l'obligation de loyauté
  demeure (C. trav. L. 1222-5).
- **Rapport de force** : qui décide si les fondateurs ne s'entendent plus. À
  50/50, une sortie de blocage est écrite dès l'origine.
- **Contrats urgents** : bail, prêt, franchise, achat de matériel ou de fonds à
  signer avant l'immatriculation.
- **Activité** : diplôme, carte, agrément, assurance obligatoire, marque et
  dénomination antérieures.

## 2. Forme sociale : effets directs et indirects

| Effet | SAS, SASU | SARL, EURL | Société civile |
|---|---|---|---|
| Dettes sociales | Limitées aux apports (L. 227-1) | Limitées aux apports (L. 223-1) | Obligation indéfinie, à proportion du capital (C. civ. 1857) |
| Dirigeant et statut social | Président, personne physique ou morale ; régime général (CSS L. 311-3, 23°) | Gérant personne physique (L. 223-18) ; régime général si les gérants ne détiennent pas ensemble plus de la moitié du capital, parts du conjoint, du partenaire et des enfants mineurs comprises (CSS L. 311-3, 11°), sinon indépendant | Gérant associé ou tiers (C. civ. 1846) |
| Liberté statutaire | Direction, majorités, agrément, exclusion, inaliénabilité, changement de contrôle (L. 227-5, L. 227-9, L. 227-13 à L. 227-17) | Majorités légales (L. 223-29, L. 223-30) ; agrément des tiers d'ordre public (L. 223-14) | Unanimité à défaut de clause (C. civ. 1836, 1852) ; agrément (C. civ. 1861) |
| Investisseurs, salariés | Actions de préférence, bons, actions gratuites (→ `operations-capital`) | Aucun de ces titres | Aucun de ces titres |
| Époux commun en biens | Actions négociables : ni revendication de la qualité d'associé (C. civ. 1832-2), ni accord du conjoint pour céder (C. civ. 1424) ; leur valeur reste commune | Avertissement du conjoint justifié dans l'acte, droit de revendiquer la moitié des parts, accord pour céder | Comme la SARL |
| Décès | Transmission libre, sauf clause visant expressément la succession | Libre, sauf clause d'agrément (L. 223-13) | Continuation avec les héritiers, sauf clause (C. civ. 1870) ; valeur au jour du décès (C. civ. 1870-1) |
| Droits de cession (CGI 726) | 0,1 % | 3 % après abattement de 23 000 € rapporté aux parts | 3 %, même abattement |
| Prépondérance immobilière | 5 % et acte authentique, d'avocat ou d'expert-comptable habilité, à peine de nullité (C. civ. 1865-1) | Idem | Idem |
| Impôt | IS ; option temporaire pour l'IR (CGI 239 bis AB) | IS ; IR de plein droit si l'associé unique est une personne physique (CGI art. 8) ; options 239 bis AA (famille) et 239 bis AB | IR ; IS si l'activité est commerciale (CGI 206) ou sur option (CGI 239) |
| Décision irrégulière | Statuts violés : nullité seulement si les statuts la prévoient (L. 227-20-1) | Règles des articles L. 223-29 et L. 223-30 violées : décision annulable | Violation des statuts : pas de nullité de ce seul chef (C. civ. 1844-10) |

Le statut social et l'arbitrage salaire ou dividendes se chiffrent avec
`remuneration-dirigeant` avant de choisir la forme. SNC et commandites :
consultation préalable.

## 3. Points qui coûtent le plus cher

- **Contrat signé « par la société » avant qu'elle existe**, reprise supposée
  acquise par l'immatriculation : fiche société en formation.
- **Capital libéré en partie** : il ferme le taux réduit d'IS (CGI 219, I, b),
  la déduction des intérêts de comptes courants (CGI 39, 1, 3°) et toute
  augmentation en numéraire, à peine de nullité en SARL (L. 223-7), interdite en
  SAS (L. 225-131). Recommander la libération intégrale.
- **Capital symbolique** : la première perte place les capitaux propres sous la
  moitié du capital, ferme le crédit et reporte le risque sur les cautions
  personnelles des fondateurs. Le calibrer sur le besoin de financement et les
  pertes de démarrage.
- **Commissaire aux apports écarté** : responsabilité solidaire de cinq ans des
  associés envers les tiers ; à refuser dès que la valeur est discutable.
- **Rémunération, durée et révocation du dirigeant de SAS laissées à une lettre
  ou à un procès-verbal** : une décision, même unanime, ne déroge pas aux
  statuts (Cass. com. 09/07/2025 n° 24-10.428 ; Cass. com. 12/10/2022
  n° 21-15.382) ; un mandat à durée déterminée ne se reconduit pas tacitement
  (Cass. com. 17/03/2021 n° 19-14.525).
- **Majorité statutaire inférieure à la moitié des voix exprimées** : réputée
  non écrite en SAS (Cass. ass. plén. 15/11/2024 n° 23-16.670).
- **Statuts et pacte contradictoires** : ce qui doit être opposable à tous et
  sanctionné par la nullité va dans les statuts, le reste au pacte
  (→ `pacte-associes`). La signature des statuts suffit à donner la qualité
  d'associé : promesses et agréments donnés le même jour engagent, avant même le
  dépôt des fonds (Cass. com. 11/02/2026 n° 24-18.698).
- **Option fiscale oubliée** ou irrévocable mal mesurée : fiche formalités.

## 4. Effets à traiter avant la remise

| Plan | Questions |
|---|---|
| Social | Affiliation du dirigeant ; conjoint participant à l'activité ; exonération de début d'activité, réservée depuis 2026 à certains publics et zones, sur demande (CSS L. 131-6-4) ; allocations chômage (guide du dépôt, `10_Operationnel_Immatriculation`) |
| Fiscal | Régime d'imposition et de TVA, CFE, réduction d'impôt des souscripteurs (CGI 199 terdecies-0 A), apport d'une entreprise individuelle (CGI 151 octies), droits d'enregistrement |
| Patrimonial | Origine des fonds, propres ou communs, et clause de remploi ; mineur, usufruit ; protection de la résidence ; cautions demandées aux fondateurs |
| Contrats | Bail ou domiciliation, financement et assurance emprunteur, marque et nom de domaine au nom d'un fondateur, contrat de travail d'un associé |
| Gouvernance | Sortie de blocage, départ et décès d'un fondateur, clause d'exclusion, pacte |
| Avenir | Cession (droits, garantie), transmission (engagements Dutreil), entrée d'un tiers, filiales |

## 5. Livrables

Statuts ; état des actes accomplis et mandat pour les actes à accomplir ;
information du conjoint et, s'il y a lieu, sa renonciation ; rapport du
commissaire aux apports ou décision unanime de dispense ; nomination des
dirigeants (acceptation, déclaration de non-condamnation, statut du conjoint) ;
titre d'occupation du siège ; certificat du dépositaire ; avis de constitution ;
déclaration des bénéficiaires effectifs ; pouvoir pour formalités ; lettres
d'option fiscale ; registre des décisions et des mouvements de titres. Gabarits :
`INDEX-MODELES.md`.

Message de remise : choix de forme motivé en quelques lignes, effets du § 4 qui
concernent ce client, points restés ouverts, **échéancier daté** (libération du
capital, options, déclarations, reprise des actes, fin de domiciliation).

Suites : pacte (`pacte-associes`), conventions avec une holding ou une société
liée (`conventions-intragroupe`), rémunération (`remuneration-dirigeant`). Fin
de livrable : `socle-eca` § 9.
