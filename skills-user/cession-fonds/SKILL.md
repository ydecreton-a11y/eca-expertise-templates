---
name: cession-fonds
description: "Cession de fonds de commerce, de fonds artisanal ou de clientèle (compromis sous conditions suspensives, acte définitif, séquestre, quittancement) pour ECA EXPERTISE, toujours pour un camp (cédant ou acquéreur). Couvre les formalités d'ordre public, le bail commercial, les salariés, la préemption de la commune, la solidarité fiscale, les droits d'enregistrement, la TVA, les contrats repris (crédits-baux, fournisseurs) et la non-concurrence. Déclencher sur : cession de fonds, vente de fonds de commerce, fonds artisanal, clientèle, droit au bail, compromis de cession de fonds, acte définitif de cession de fonds, séquestre du prix, opposition des créanciers, publicité BODACC, location-gérance (si cession à terme). NE PAS utiliser pour la lettre d'intention (→ lettre-intention), une cession de titres (→ protocole-cession), un apport de fonds en société (→ holding-apport) ou une simple analyse de bail (→ analyse-contrat)."
---

# Cession de fonds — ECA EXPERTISE

Le fonds se transmet par éléments, pas par titres : chaque élément (bail,
salariés, contrats, clientèle, matériel, autorisations) a son propre régime de
transfert. Le risque principal de l'acquéreur est de payer un prix sans
recevoir un fonds exploitable ; celui du cédant, de rester tenu après la vente.

Charger `socle-eca`. Rédaction : étapes 3 à 8 de `redaction-acte`. Les
références marquées « vérifié 23/10/2026 » ont été lues à la source à cette
date ; elles se relisent dans leur version applicable à la date de la vente.

> **Chaîne documentaire** : `lettre-intention` → **compromis** (Phase 4 A) →
> **acte définitif** (Phase 4 B) → formalités et séquestre (Phase 5).

---

## Phase 0 — Porte de posture (bloquante)

Déduire le camp du dossier (qui est le client ?). S'il est incertain :
s'arrêter et demander. Annoncer : « Posture : conseil du [cédant / acquéreur]. »

Mode :
```
Pas encore d'accord écrit          → lettre-intention (hors de ce skill)
Accord sur le prix, conditions     → COMPROMIS sous conditions suspensives (Phase 4 A)
Conditions levées                  → ACTE DÉFINITIF + séquestre + formalités (Phase 4 B)
Projet reçu de l'autre camp        → ANALYSE (puis contre-proposition)
```

## Phase 1 — Cartographie des éléments du fonds

Collecter (dossier, Granola, mails, Pennylane, Radar) et tabuler :

| Élément | Situation | Mode de transfert | Accord d'un tiers ? |
|---|---|---|---|
| Clientèle, enseigne, nom commercial, site, marques | | | |
| Droit au bail | bail, clause de cession, garantie solidaire, destination | | bailleur selon clauses |
| Matériel et outillage | propriété / crédit-bail / location | | crédit-bailleur, loueur |
| Stock | inventaire à date | | |
| Salariés | effectif, contrats, ancienneté, conventions | transfert légal des contrats | |
| Contrats clients et fournisseurs | clauses d'intuitu personae, de changement de cocontractant | | cocontractant |
| Autorisations, licences, qualifications, agréments | transférables ou personnelles ? | | administration |
| Dettes et sûretés | nantissements, privilèges, inscriptions | état des inscriptions | créanciers inscrits |
| Régime matrimonial du cédant personne physique | fonds commun ? | | conjoint (C. civ. 1424) |

Données financières : chiffre d'affaires et résultats des derniers exercices
(Pennylane si client), pour la déclaration du cédant et la cohérence du prix.

## Phase 2 — Points d'entrée juridiques et fiscaux

| Sujet | Règle (lue à la source) | Texte |
|---|---|---|
| Information des salariés (entreprises sans obligation de CSE à attributions élargies) | Information au plus tard un mois avant la vente ; vente possible avant si chaque salarié a fait connaître sa décision de ne pas présenter d'offre ; amende civile plafonnée à 0,5 % du montant de la vente, sur action en responsabilité et à la demande du ministère public | C. com. L. 141-23 à L. 141-27, rédaction issue de la loi n° 2026-403 (art. 22), applicable aux ventes conclues deux mois au moins après sa promulgation — vérifié 23/10/2026 |
| Information-consultation du CSE (attributions élargies) | Consultation sur le projet ; à défaut de CSE constaté selon L. 2314-9 C. trav., retour à L. 141-23 s. | C. com. L. 141-28 — vérifié 23/10/2026 |
| Conjoint commun en biens | Aliénation d'un fonds de commerce commun et perception des capitaux en provenant : accord des deux époux | C. civ. 1424 — vérifié 23/10/2026 |
| Transfert des contrats de travail | Les contrats en cours subsistent avec le nouvel employeur | C. trav. L. 1224-1 (vérifié 23/10/2026) et L. 1224-2 |
| Bail commercial | Clauses de cession, intervention du bailleur ; la garantie du cédant au profit du bailleur n'est invocable que pendant trois ans à compter de la cession | C. com. L. 145-16 ; L. 145-16-2 (vérifié 23/10/2026) ; bail lui-même |
| Bail commercial : loi n° 2026-403 | Obtenir l'état des loyers, tout commandement en cours et la liste des garanties ; garanties plafonnées à un trimestre pour un bail conclu ou renouvelé depuis le 26/05/2026 ; loyer mensuel de droit pour le preneur à jour ; droit de préférence du locataire si les murs sont aussi vendus | C. com. L. 145-32-1, L. 145-40, L. 145-41 et L. 145-46-1 (vérifiés 21/12/2026) ; détail : `analyse-contrat` § 3.2 |
| Droit de préemption de la commune | Dans un périmètre de sauvegarde : déclaration préalable du cédant **à peine de nullité** (prix, activité de l'acquéreur pressenti, salariés, conditions, bail, chiffre d'affaires) ; silence de deux mois à compter de la réception = renonciation | C. urb. L. 214-1 — vérifié 23/10/2026 |
| Publicité de la vente | Publication dans la quinzaine de sa date, à la diligence de l'acquéreur, sur un support d'annonces légales et au BODACC ; le texte vise toute vente « consentie même sous condition » | C. com. L. 141-12 — vérifié 23/10/2026 |
| Oppositions des créanciers | Délai courant de la dernière publication, forme à peine de nullité, inopposabilité de tout transport du prix aux opposants → séquestre | C. com. L. 141-14 (vérifié 23/10/2026) s. |
| Solidarité fiscale du cessionnaire | Responsabilité limitée au prix ; délai de mise en cause courant, pour un fonds de commerce, du **dépôt de la déclaration de résultat** du cédant (CGI art. 201, 3 et 3 bis), et non de l'avis de cession ; réduit lorsque trois conditions cumulatives sont réunies (avis de cession régulier, déclaration de résultat déposée dans le délai, obligations déclaratives et de paiement à jour) ; à défaut, délai plein courant de l'expiration du délai de dépôt de cette déclaration. Ne pas libérer le séquestre sans preuve du dépôt | CGI art. 1684, 1 (vérifié 21/12/2026) et art. 201 |
| Enregistrement | Actes portant transmission de propriété de fonds de commerce ou de clientèles : enregistrement dans le délai d'un mois à compter de leur date ; mutation sous condition suspensive : régime fiscal et valeurs imposables appréciés à la date de réalisation de la condition | CGI art. 635, 2, 5° et art. 676 — vérifiés 23/10/2026 |
| Droits d'enregistrement | Barème par fractions, assiette (achalandage, droit au bail, objets mobiliers ; inventaire détaillé et estimatif) ; marchandises neuves : régime propre | CGI art. 719 (vérifié 23/10/2026) ; art. 723 (vérifié 21/12/2026 : renvoi à l'art. 257 bis CGI jusqu'au 31/12/2026, au CIBS à compter du 01/01/2027, ordonnance n° 2026-671 — relire à la date de la vente) |
| TVA | Dispense de taxation en cas de transmission d'universalité ; le bénéficiaire continue la personne du cédant pour les régularisations | Jusqu'au 31/12/2026 : CGI art. 257 bis. À compter du 01/01/2027 : CIBS L. 211-107 et L. 211-108, « transmission d'une activité économique autonome » (vérifiés 21/12/2026 ; socle § 5) |
| Imposition du cédant | Plus-value professionnelle, exonérations éventuelles selon la taille et l'activité | Renvoi `calcul-plus-value` |
| Crédit-vendeur consenti par un cédant entreprise individuelle | Plan de règlement échelonné de l'impôt sur le revenu afférent aux plus-values à long terme, lorsque le prix est différé ou échelonné ; conditions cumulatives (petite entreprise, absence de rectification ou d'imposition d'office, obligations fiscales courantes respectées, garanties) ; demande au plus tard à la date limite de paiement de l'avis d'imposition ; durée plafonnée au 31 décembre de la cinquième année qui suit la cession ; soumis aux règlements de minimis | CGI art. 1681 F, I, II, III, IV et VIII — vérifié 23/10/2026 |
| Mentions de l'acte | Les mentions obligatoires historiques ont été supprimées en 2019 ; elles restent la bonne pratique (origine de propriété, chiffre d'affaires, résultats, privilèges, bail) | Vérifier le texte en vigueur avant d'affirmer l'absence d'obligation |

### ⚠️ Le compromis est-il « la vente » ?

Deux textes visent la vente, et le compromis sous conditions suspensives peut
en être une :
- **Information des salariés** (« au plus tard un mois avant la vente ») ;
- **Publicité** (« toute vente … consentie même sous condition », dans la
  quinzaine de sa date).

⚠️ INCERTAIN — le point de départ de ces délais lorsque la vente est conclue
sous condition suspensive n'est pas tranché par les textes lus. Conduite à
tenir par défaut :
1. **Informer les salariés au moins un mois avant la signature du compromis**
   (jamais seulement avant l'acte définitif).
2. **Organiser expressément la publicité** : soit publier dans la quinzaine
   du compromis, soit structurer le compromis pour que la vente ne soit formée
   qu'à la réitération (réitération érigée en élément constitutif du
   consentement). Cette seconde option a un coût : sans vente formée, le
   refus de réitérer ne se sanctionne plus par l'exécution forcée de la vente
   mais par la responsabilité contractuelle ou une clause pénale. *Pro
   cédant* : en principe défavorable ; *pro acquéreur* : souvent favorable.
   Avant de retenir cette option, rechercher la jurisprudence applicable via
   Pourvoi et la présenter à Yoann.

Note : la discordance relevée sur L. 23-10-7 (chapitre des titres, qui vise un
fonds de commerce) concerne les cessions de titres (`protocole-cession`), pas
les cessions de fonds, régies par L. 141-23 à L. 141-28.

## Phase 3 — Table des curseurs selon la posture

| Paramètre | Pro cédant | Pro acquéreur |
|---|---|---|
| Conditions suspensives | Peu nombreuses, levée rapide, caducité courte | Financement, agrément du bailleur, transfert des contrats clés, absence de préemption, état des inscriptions purgé, autorisations |
| Indemnité ou dépôt de garantie au compromis | Élevé, acquis au cédant si défaillance de l'acquéreur hors condition | Faible ou nul, séquestré, restitué en cas de défaillance d'une condition |
| Séquestre du prix | Montant limité aux oppositions et à la période de solidarité fiscale | Couvre oppositions, solidarité fiscale, dettes sociales, et la durée correspondante |
| Garanties du cédant | Déclarations limitées à la connaissance du cédant | Déclarations sur le chiffre d'affaires, la clientèle, le matériel, l'absence de litiges, la conformité ; indemnisation |
| Non-concurrence / non-rétablissement | Durée et périmètre courts | Durée, zone et activité calibrées ; clause pénale |
| Accompagnement | Court, rémunéré | Période de présentation de la clientèle prévue |
| Stock et prorata | Valorisé au prix de revient à date | Inventaire contradictoire ; marchandises non vendables exclues |
| Bail | Libération de la garantie dès que possible | Bail renouvelé ou durée résiduelle suffisante ; aucune dette locative |
| Crédits-baux | Reprise par l'acquéreur, accord du crédit-bailleur | Coût de reprise intégré au prix, accord préalable obtenu |
| Substitution | Refusée, ou substitué avec garantie solidaire de l'acquéreur initial | Libre, au profit d'une société à constituer |
| Formation de la vente | Vente formée dès le compromis (exécution forcée possible) | Vente formée à la réitération (voir encadré Phase 2) |

Calibrer chaque curseur, l'annoncer dans la note, et ne jamais céder un
curseur structurant par inadvertance rédactionnelle.

## Phase 4 — Rédaction

1. Précédents du dépôt (socle § 4) : séquence LOI → compromis → acte définitif
   d'un même dossier si disponible ; purger toute donnée client.
2. Standard du socle § 6 (définitions, délais qualifiés, procédure, clauses de
   style, annexe « Points de vigilance ECA »).
3. Si une LOI a été signée : la reprendre comme première ligne du contrôle
   de cohérence (prix, calendrier, exclusivité, conditions annoncées).

### 4 A — Ossature du compromis sous conditions suspensives

```
1.  Parties et pouvoirs ; intervention du conjoint si le fonds est commun
    (C. civ. 1424) ; acquéreur substituable
2.  Exposé préalable (ce qui a déterminé le consentement)
3.  Définitions et interprétation (identiques à celles de l'acte définitif)
4.  Objet — éléments cédés et éléments exclus
5.  Formation de la vente — vente formée dès la signature sous conditions
    suspensives, ou formée à la réitération (choix motivé, Phase 2)
6.  Prix et ventilation (incorporels / matériel / marchandises) ; méthode
    de valorisation du stock à la date de réalisation
7.  Indemnité ou dépôt de garantie — montant, séquestre, sort selon l'issue
    (réalisation : imputation sur le prix ; défaillance d'une condition :
    restitution ; défaillance fautive : acquisition au cédant)
8.  Conditions suspensives — liste, bénéficiaire, pièce de levée, forme de
    la renonciation ; financement assorti d'obligations de diligence précises
    (C. civ. 1304-2 : nullité de l'obligation contractée sous une condition
    dépendant de la seule volonté du débiteur, vérifié 21/12/2026 ; 1304-3 :
    condition réputée accomplie si la partie intéressée en a empêché
    l'accomplissement, vérifié 23/10/2026) ;
    accord du bailleur ; absence d'exercice de la préemption de la commune ;
    état des inscriptions ; transfert des contrats et autorisations
9.  Date butoir de réalisation (date certaine) et caducité ; prorogation par
    avenant écrit uniquement
10. Formalités préalables — information des salariés (accomplie avant la
    signature, justificatifs annexés), consultation du CSE le cas échéant,
    déclaration préalable à la commune (prix et conditions identiques à
    ceux du compromis)
11. Gestion intercalaire — exploitation normale, actes interdits sans
    accord, maintien du stock, absence de résiliation ou modification du
    bail et des contrats, information de l'acquéreur
12. Accès et présentation de la clientèle avant réalisation (sans
    immixtion dans la gestion)
13. Réitération — acte définitif, date, lieu, rédacteur, liste des remises,
    survie des stipulations non reprises et règle de primauté
14. Refus de réitérer — exécution forcée ou clause pénale (selon le choix de
    la ligne 5), calibrage motivé
15. Substitution — bénéficiaire, délai, garantie du substituant
16. Non-concurrence, accompagnement (principes, renvoi à l'acte définitif)
17. Publicité et enregistrement — qui publie, quand (encadré Phase 2) ;
    enregistrement (CGI art. 635, 2, 5° et 676)
18. Frais, droits, honoraires ; notifications ; droit applicable ;
    juridiction ; clauses de style
19. Annexes — bail, inventaire indicatif, liste du personnel, contrats
    repris, états financiers, justificatifs d'information des salariés,
    projet d'acte définitif
```

### 4 B — Ossature de l'acte définitif

Porte d'entrée : compromis lu intégralement ; tableau de levée des
conditions (condition | bénéficiaire | date limite | levée ou renoncée |
pièce) ; date butoir non dépassée, à défaut avenant de prorogation préalable.

Structure : parties et pouvoirs (conjoint le cas échéant) ; définitions ;
constat de la réalisation des conditions ; désignation des éléments du fonds ;
origine de propriété ; prix et ventilation (éléments incorporels / matériel /
marchandises) ; paiement et séquestre (conditions de libération) ; entrée en
jouissance ; bail ; salariés ; contrats repris et exclus ; déclarations et
garanties du cédant ; non-concurrence ; accompagnement ; charges et
conditions ; formalités et frais ; fiscalité (droits, TVA, solidarité,
déclaration de cessation) ; absence de novation du compromis et survie de ses
stipulations non reprises ; règle de primauté ; notifications ; droit
applicable ; annexes (inventaire, matériel, contrats, bail, états financiers).

Séquestre : convention distincte ou clause détaillée (séquestre désigné,
montant, événements de libération, sort des oppositions).

## Phase 5 — Calendrier et contrôles

Produire un **rétroplanning** à partir de la date de signature du compromis :
information des salariés (au moins un mois avant le compromis), déclaration
préalable à la commune et purge de la préemption, accord du bailleur, levée
des conditions, date butoir, acte définitif, publicité, oppositions,
déclaration de cessation, fin de la solidarité fiscale, libération du
séquestre. Chaque délai relu à la source et exprimé de façon qualifiée
(jours calendaires, ouvrés ou ouvrables, ou mois).

Cohérence inter-documents : LOI ↔ compromis ↔ déclaration à la commune ↔
acte définitif ↔ bail ↔ convention de séquestre (définitions, montants, dates,
renvois).

Puis : relecture adverse en sous-agent (socle § 9),
`legal-hallucination-checker` (bloquant), `positions-eca`, section « Échéances ».
