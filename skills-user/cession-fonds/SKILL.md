---
name: cession-fonds
description: "Cession de fonds de commerce, de fonds artisanal ou de clientèle (compromis sous conditions suspensives, acte définitif, séquestre, quittancement) pour ECA EXPERTISE, toujours pour un camp (cédant ou acquéreur). Couvre les formalités d'ordre public, le bail commercial, les salariés, la préemption de la commune, la solidarité fiscale, les droits d'enregistrement, la TVA, les contrats repris (crédits-baux, fournisseurs) et la non-concurrence. Déclencher sur : cession de fonds, vente de fonds de commerce, fonds artisanal, clientèle, droit au bail, compromis de cession de fonds, acte définitif de cession de fonds, séquestre du prix, opposition des créanciers, publicité BODACC, location-gérance (si cession à terme). NE PAS utiliser pour la lettre d'intention (→ lettre-intention), une cession de titres (→ protocole-cession), un apport de fonds en société (→ holding-apport) ou une simple analyse de bail (→ analyse-contrat)."
---

# Cession de fonds

Charger `socle-eca` ; rédaction selon les étapes 3 à 8 de `redaction-acte`. Le fonds
se transmet **élément par élément** : bail, salariés, contrats, clientèle, matériel et
autorisations ont chacun leur régime. L'acquéreur risque de payer un fonds
inexploitable ; le cédant, de rester tenu après la vente.

Chaîne : `lettre-intention` → **compromis** (4 A) → **acte définitif** (4 B) →
formalités et séquestre.

## Posture (bloquante)

Camp et règles de posture : `socle-eca` § 7.4. Pas encore d'accord écrit :
`lettre-intention`. Projet reçu de l'autre camp : analyse sur la table des curseurs,
puis contre-proposition rédigée.

## Inventaire du fonds

Un tableau : élément, situation, mode de transfert, accord d'un tiers. Y passer :
clientèle, enseigne, nom, site, marques ; droit au bail (cession, garantie, destination)
; matériel détenu, en crédit-bail ou loué ; stock ; salariés ; contrats clients et
fournisseurs (intuitu personae) ; licences et qualifications, transférables ou
personnelles ; inscriptions et nantissements ; régime matrimonial du cédant (C. civ.
1424). Chiffre d'affaires et résultats des derniers exercices pour la déclaration du
cédant et la cohérence du prix.

## À lire

- `references/formalites-fiscalite.md`, **toujours** : information des salariés et CSE,
  bail et réforme de 2026, préemption de la commune, publicité, oppositions, solidarité
  fiscale, enregistrement, TVA, crédit-vendeur, et l'encadré « Le compromis est-il la
  vente ? ».
- `references/curseurs-ossatures.md` : position de chaque camp, ossature du compromis et
  de l'acte définitif.

## Ce qui fait perdre un dossier

1. Salariés informés avant l'acte définitif seulement : les informer **un mois au moins
   avant le compromis**.
2. Publicité oubliée au compromis : décider si la vente est formée dès la signature ou à
   la réitération, et en assumer le coût (exécution forcée ou non).
3. Séquestre libéré sans preuve du dépôt de la déclaration de résultat du cédant : la
   solidarité fiscale de l'acquéreur court encore (CGI art. 1684).
4. Déclaration à la commune qui ne reprend pas exactement le prix et les conditions du
   compromis : nullité.
5. Bail : dette locative, garantie du cédant, destination, durée restante.
6. Contrat ou autorisation personnelle découverts après la vente.

Un séquestre se calibre sur le risque : inutile dans une opération intrafamiliale ou à
soi-même, imposé par la prudence face à un tiers inconnu (second cerveau § 5).

## Rédaction et calendrier

- Standard du `socle-eca` § 6 ; précédents LOI → compromis → acte définitif d'un même
  dossier. Une LOI signée est la première ligne du contrôle de cohérence.
- **Acte définitif** : compromis lu en entier, tableau de levée des conditions
  (condition, bénéficiaire, date limite, levée ou renoncée, pièce), date butoir non
  dépassée, sinon avenant de prorogation préalable.
- **Rétroplanning** depuis la date du compromis : salariés, commune, bailleur,
  conditions, date butoir, acte définitif, publicité, oppositions, cessation, fin de la
  solidarité fiscale, libération du séquestre ; chaque délai relu à la source et
  qualifié.
- **Cohérence** : LOI, compromis, déclaration à la commune, acte définitif, bail,
  séquestre (définitions, montants, dates).

Imposition du cédant : `calcul-plus-value`. Fin de livrable : `socle-eca` § 9.
