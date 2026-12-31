---
name: due-diligence-juridique
description: "Audit de due diligence juridique, fiscal et social d'une cible pour ECA EXPERTISE (acquisition, cession, entrée au capital, fusion), toujours pour un camp : grille d'analyse, revue de la data room et des contrats clés, passif latent, rapport de DD avec cotation des risques et traduction en instructions de négociation (prix, conditions, garanties). Déclencher sur : due diligence, DD, audit juridique, audit d'acquisition, audit fiscal de cible, revue de passif, data room, rapport de DD, vendor due diligence. NE PAS utiliser pour rédiger la GAP (→ gap), la lettre d'intention (→ lettre-intention), le protocole de cession de titres (→ protocole-cession), le compromis ou l'acte de cession de fonds (→ cession-fonds), une question de droit sans cible (→ consultation-juridique) ou un seul contrat (→ analyse-contrat)."
---

# Due diligence juridique, fiscale et sociale

Charger `socle-eca`. Camp et règles de posture : § 7.4 (bloquant). L'audit ne vaut que
par ce qu'il change dans la négociation : chaque constat renvoie à la pièce qui le fonde
et devient une instruction (prix, condition, garantie).

## Périmètre

| Opération | Priorités |
|---|---|
| Cession de titres | Passif fiscal latent, litiges sociaux, contrats clés, pacte |
| Cession de fonds | Bail, contrats de travail (C. trav. L. 1224-1), licences, marques |
| Fusion, TUP | Traité, valeurs d'apport, passif transmis, accords des cocontractants |
| Entrée au capital | Statuts, pacte, valorisation, droits préférentiels, anti-dilution |

Sources : Radar et Juriacte (identité, groupe, dépôts), Pennylane si la cible est cliente,
data room, jurisprudence sur les litiges identifiés.

## Grille

**Juridique** : historique du capital et des cessions ; agrément, préemption,
inaliénabilité ; pacte (sortie conjointe, sortie forcée, droits préférentiels) ; litiges
et menaces ; contrats essentiels, renouvellement, **changement de contrôle** ; conventions
réglementées et conventions du groupe vendeur (trésorerie, prestations, garanties,
intégration fiscale : lecture hostile dans `conventions-intragroupe` § 1) ; opérations
passées sur le capital (libération, rapports, droit préférentiel : `operations-capital`) ;
assurances ; conformité et données personnelles.

**Fiscal** : déclarations des exercices non prescrits (délais de reprise, cas allongés
compris : § 2.4, `gap/references/fiscalite-delais.md`) ; contrôles en cours ou récents ;
TVA ; régularité des dividendes ; plus-values latentes ; régimes de faveur remis en
cause ; taxe de 3 % sur les immeubles (`socle-eca` § 5) ; commerce de détail : certificats
de caisse et terminaux, contrôle inopiné (LPF L. 80 O, vérifié 21/12/2026).

**Social** : effectif, contrats atypiques, accords collectifs, forfaits jours, heures
supplémentaires ; litiges et provisions ; travail dissimulé et sous-traitance :
attestations de vigilance, solidarité du donneur d'ordre et, pour les opérations engagées
à compter du 25/12/2026, du maître de l'ouvrage (C. trav. L. 8222-1-1, vérifié
21/12/2026) ; majorations de redressement et réitération dans les cinq ans (CSS
L. 243-7-7, vérifié 21/12/2026 ; nouvelle version au 25/12/2026 à relire) ; privilège de
l'Urssaf hors registre et porté à quatre ans : l'état des inscriptions ne suffit plus,
exiger l'attestation (CSS R. 243-46, vérifié 31/12/2026).

**Actifs** : propriété ou bail (durée restante, loyers, garanties, commandements :
`analyse-contrat/references/bail-commercial.md`) ; sûretés ; marques, brevets, logiciels
et droits des salariés ou prestataires ; environnement et autorisations.

**Discordances entre pièces** : confronter les pièces entre elles, et pas seulement au
droit (statuts, registre des mouvements et registre public ; comptes, déclarations et
contrats ; procès-verbaux et actes qu'ils autorisent ; affirmations du cédant et pièces).
Chaque discordance est un constat du rapport : les deux passages cités, ce qu'elle change,
la pièce à demander, l'instruction qui en découle. Ne jamais retenir en silence la version
la plus vraisemblable.

**Data room incomplète** : lister les zones non documentées, écrire en tête « DD partielle,
zones non documentées : […] » et demander les compléments avant la signature du protocole
ou du compromis.

## Rapport

```
SYNTHÈSE : risque global 🔴/🟠/🟢 ; points bloquants ; points à garantir ;
           discordances entre pièces ; zones non documentées
1. Périmètre et méthode
2. Juridique   3. Fiscal   4. Social   5. Actifs
   Par constat : fait, pièce, texte, exposition chiffrée, criticité
6. Tableau : risque | domaine | criticité | exposition | instruction de négociation
7. Recommandations : prix ; conditions suspensives ; garanties ; suivi après la cession
```

- Chaque risque reçoit **une instruction précise** : ajustement de prix, condition
  suspensive, déclaration ou garantie spécifique sans franchise, séquestre. Exemple :
  « deux contrats, 60 % du chiffre d'affaires, exigent l'accord du client en cas de
  changement de contrôle → condition suspensive d'accord écrit ».
- Ne pas rédiger ici de clause concurrente : garanties dans `gap`, prix et conditions
  dans `protocole-cession` ou `cession-fonds`, avec la même posture.
- Écart avec la LOI signée (prix, périmètre, conditions) : le signaler, puis
  `lettre-intention` pour mesurer ce qui engage déjà les parties.

**Livrable** : Word ECA (`socle-eca` § 8), YD et l'expert-comptable du dossier. Fin de
livrable : `socle-eca` § 9.
