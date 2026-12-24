---
name: conventions-intragroupe
description: "Conventions entre sociétés liées, et avec leurs associés ou dirigeants, pour ECA EXPERTISE : trésorerie et prêts intragroupe, prestations administratives ou de direction (management fees), animation, mise à disposition de personnel, intégration fiscale, comptes courants d'associés, abandon de créance et retour à meilleure fortune, garanties de groupe, refacturations, locaux et marque. Couvre cartographie des flux, qui peut prêter, approbation, prix et preuves, fiscalité, TVA, rédaction. Déclencher sur : convention de trésorerie, avance ou prêt entre sociétés, cash pooling, prestations de services intragroupe, management fees, convention d'animation, d'intégration fiscale ou de compte courant, abandon de créance, refacturation, caution d'une filiale, avance à la SCI. NE PAS utiliser pour créer la holding (→ holding-apport), fixer la rémunération du dirigeant (→ remuneration-dirigeant), un flux avec l'étranger (→ flux-internationaux, en premier) ou une dette transformée en capital (→ operations-capital)."
---

# Conventions intragroupe

Charger `socle-eca`. Ces conventions suivent le standard contractuel des gros
actes (`socle-eca` § 6), **proportionné** à l'enjeu : définitions, obligations,
prix, durée, sortie, différends, sans l'appareil d'une cession ; pas d'en-tête ECA
(`CONTRATS.md`, forme selon le poids de l'acte). La décision qui
les approuve reste un acte de la vie sociale (`FORME-ACTES.md`).

Toutes les références de ce fichier ont été lues à la source le 22/12/2026 ;
les relire à la date de la convention.

| Sujet | Fiche à lire en entier |
|---|---|
| Qui peut prêter à qui, taux, centralisation, avance à la SCI, difficultés | `references/tresorerie-et-prets.md` |
| Management fees, holding dirigeante, animation, TVA et taxe sur les salaires de la holding, personnel | `references/prestations-animation-personnel.md` |
| Répartition de l'impôt de groupe, entrée et sortie | `references/integration-fiscale.md` |
| Comptes courants, blocage, abandon de créance, garanties, locaux, marque | `references/comptes-courants-abandons-garanties.md` |
| Rédactions du cabinet, décision d'approbation, régularisation | `references/clauses.md` |

## 1. Le principe qui commande la rédaction

Un groupe n'a ni personnalité ni intérêt propre : chaque société est jugée sur
**son** intérêt. La convention se rédige pour ceux qui la liront contre le client.

| Lecteur | Ce qu'il cherche | Ce qu'il obtient |
|---|---|---|
| Associé minoritaire, nouvel associé | Prix sans méthode, approbation omise | Conséquences à la charge du dirigeant ou de l'associé (L. 223-19, L. 227-10) ; responsabilité du gérant **même si la convention a été approuvée** (Cass. com. 18/12/2024 n° 22-21.487, publié) |
| Vérificateur | Service non rendu, avance gratuite, dépense d'une autre société | Acte anormal de gestion, revenu distribué, TVA refusée |
| URSSAF | Rémunération du dirigeant versée sous un autre nom | Réintégration dans l'assiette (Cass. 2e civ. 04/06/2026 n° 23-20.189) |
| Liquidateur | Flux sans écrit, sans intérêt, sans remboursement | Extension de la procédure (L. 621-2), nullités de la période suspecte (L. 632-1) |
| Acquéreur d'une filiale | Dettes, garanties et impôts de groupe | Baisse de prix, garantie, remboursement au closing |
| Juge pénal | Usage contraire à l'intérêt social | Abus de biens sociaux, cinq ans et 375 000 € (L. 241-3, L. 242-6), sauf effort demandé dans un intérêt commun, au titre d'une politique de groupe, avec contrepartie et dans la limite des moyens de la société (Cass. crim. 04/02/1985 n° 84-91.581) |

Toute convention énonce donc l'intérêt de **chaque** partie, le prix et sa
méthode, la preuve du service et la sortie du groupe. Une seule convention par
nature de flux : trésorerie, prestations, animation et impôt n'ont ni la même
approbation, ni la même TVA, ni la même fin.

## 2. Cartographier avant d'écrire

- **Organigramme** : pourcentages de capital et de vote, directs et indirects,
  associés personnes physiques, dirigeants communs, minoritaires.
- **Régimes** : IS ou IR, capital libéré, intégration, TVA, dates de clôture.
- **Flux réels** des deux derniers exercices : comptes 455, 451, 467 et 471,
  factures internes, intérêts, garanties données, locaux, salariés partagés,
  assurances, marque. L'écrit existant se compare à la comptabilité.
- **Contraintes** : engagements bancaires (subordination, plafond d'avances),
  pacte, limitations statutaires de pouvoirs, objet social.

| Fait constaté | Convention | Alerte |
|---|---|---|
| Virements réguliers entre sociétés | Trésorerie | Lien de contrôle, intérêt, plafond |
| La société d'exploitation paie pour la SCI du dirigeant | Aucune par défaut : chercher une autre voie | Nullité, restitution par le dirigeant lui-même |
| La holding facture un pourcentage du chiffre d'affaires | Prestations, à refonder | Double emploi, prix sans méthode |
| La holding se dit animatrice | Animation, **et** preuves annuelles | L'écrit seul ne prouve rien |
| Filiales à 95 % soumises à l'IS | Intégration fiscale | Sortie, déficits, solidarité |
| Associé créancier de longue date | Compte courant, blocage ou capital | Remboursement à tout moment |
| Filiale aux capitaux propres négatifs | Abandon ou capital (→ `operations-capital`) | Déduction limitée |
| Banque qui demande la caution d'une société sœur | Garantie et rémunération | Intérêt social du garant |

## 3. Qui approuve, qui signe

| Forme | Contrôle | Contrats interdits |
|---|---|---|
| SARL | Rapport du gérant ou du commissaire aux comptes, puis vote sans l'intéressé ; approbation **préalable** si le gérant n'est pas associé et qu'il n'y a pas de commissaire ; contrôle étendu aux sociétés dont un dirigeant est aussi gérant ou associé de la SARL (L. 223-19). Associé unique contractant : mention au registre | Prêt, découvert, caution au profit d'un gérant ou associé personne physique, du représentant d'un associé personne morale, de leurs proches ou de toute **personne interposée** : contrat nul (L. 223-21) |
| SAS | Rapport du commissaire ou du président, puis vote : président, dirigeant, actionnaire de plus de 10 % des droits de vote, société qui le contrôle (L. 227-10). Associé unique : mention au registre | Mêmes interdits pour le président et les dirigeants personnes physiques (L. 227-12, L. 225-43) |
| SA | Autorisation **préalable** et motivée du conseil (L. 225-38), sauf entre sociétés détenues à 100 % (L. 225-39) ; garanties autorisées par le conseil (L. 225-35) | L. 225-43 |
| Société civile ayant une activité économique, association | Rapport et vote sur les conventions avec un dirigeant ou une société qu'il dirige (L. 612-5) | Ceux des statuts |

- La dispense à 100 % ne vaut que pour la SA. Celle des opérations courantes à des
  conditions normales (L. 223-20, L. 227-11) ne se présume pas : par défaut,
  soumettre au vote trésorerie, prestations de direction, intégration, garanties
  et abandons.
- Une convention non approuvée reste valable. Approuvée ou non, elle peut être
  annulée selon le droit commun des contrats, sans la prescription de trois ans
  (Cass. com. 03/04/2013 n° 12-15.492, publié).
- Un même dirigeant peut signer pour deux sociétés : l'article 1161 du Code civil
  ne vise que la représentation des personnes physiques. Prévoir tout de même
  deux signataires, ou une décision autorisant expressément la double signature.
- **Jamais d'antidate.** Le passé se traite par un acte daté du jour (`clauses.md`,
  § 8).

## 4. Choisir l'outil

| Besoin | D'abord | Repli | À écarter |
|---|---|---|---|
| Faire circuler les excédents | Convention de trésorerie avec pivot, plafonds et intérêts | Prêts écrits, échéancés | Virements sans écrit |
| Rembourser l'emprunt d'acquisition de la holding | Dividendes, intégration | Prêt de la filiale dans ses moyens | Avances permanentes jamais remboursées |
| Financer l'immeuble de la SCI du dirigeant | Bail au loyer de marché ; apports des associés en compte courant grâce à leurs dividendes ; SCI détenue par la holding | Prêt bancaire et hypothèque | Avance de la société d'exploitation |
| Rémunérer le dirigeant par la holding | Mandat social de la holding, rémunéré selon les statuts, et prestations distinctes | Rémunération directe | « Assistance à la direction » générale |
| Soutenir une filiale | Capital par compensation (→ `operations-capital`) | Abandon avec retour à meilleure fortune ; blocage du compte courant | Abandon décidé pour présenter un bilan |
| Garantir la dette d'une autre société | Garantie de la mère | Garantie plafonnée et rémunérée de la filiale | Hypothèque du seul immeuble d'une société civile |

## 5. Effets à traiter avant la remise

| Plan | Questions |
|---|---|
| Fiscal | Taux et plafond des intérêts, capital libéré, charge utile à la société qui la supporte, revenu distribué, abandon non déductible |
| TVA | Prestations taxées, intérêts exonérés, coefficient de déduction de la holding, facturation électronique |
| Social | Taxe sur les salaires, prêt de main-d'œuvre, participation, statut du dirigeant |
| Sociétés | Capitaux propres, annexe et rapport de gestion, seuils de désignation d'un commissaire aux comptes, limitations de pouvoirs |
| Banques | Interdiction d'avances, subordination, garanties déjà données |
| Transmission | Preuve de l'animation, comptes courants, trésorerie excédentaire |
| Cession | Sortie de la filiale : soldes, mainlevées, impôt de groupe, garantie de passif |
| Difficultés | Suspension automatique des avances, remboursements anormaux |

## 6. Livrables et suivi

Convention et annexes (liste des sociétés, prix, plafonds, échelle d'intérêts,
liste des services) ; décision d'approbation ou mention au registre pour
**chaque** société ; rapport sur les conventions ; tableau de suivi (arrêtés de
compte, factures, révision annuelle, déclarations). La poursuite des conventions
se contrôle chaque année avec `juridique-annuel`.

Message de remise : intérêt de chaque société en une phrase, points refusés et
pourquoi, risques restants, preuves à conserver, échéancier. Fin de livrable :
`socle-eca` § 9 ; contradicteurs à simuler : vérificateur, URSSAF, liquidateur.
