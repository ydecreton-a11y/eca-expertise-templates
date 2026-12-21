---
name: flux-internationaux
description: "Fiscalité et facturation des flux transfrontaliers des clients d'ECA EXPERTISE : résidence, convention fiscale, établissement stable, retenues à la source sur dividendes, intérêts, redevances et prestations, prix de transfert, TVA internationale (CGI puis CIBS), filiale ou associé étranger, comptes à l'étranger, affiliation sociale. Déclencher sur : client ou fournisseur étranger, facturer à l'étranger, filiale étrangère, non-résident, retenue à la source, convention fiscale, établissement stable, autoliquidation, télétravail à l'étranger, expatriation, management fees vers l'étranger. NE PAS utiliser pour un chiffrage de plus-value ou d'exit tax (→ calcul-plus-value), une veille européenne (→ veille-juridique) ou une procédure en cours (→ contentieux-fiscal)."
---

# Flux internationaux — ECA EXPERTISE

> **Socle** : charger `socle-eca` (ouverture du dossier, connecteurs,
> vérification, pièges datés § 5, fin de livrable § 9). Aucun taux ni article de
> convention n'est repris de mémoire : la convention se lit dans sa version
> consolidée, avenants et instrument multilatéral compris.

Un même paiement se qualifie **séparément** pour l'impôt sur le résultat, la
TVA, la retenue à la source, les cotisations et les déclarations. Répondre sur
la seule TVA est l'erreur la plus fréquente.

---

## Phase 0 — Fiche du flux

| À remplir | Précision |
|---|---|
| Qui paie, qui reçoit, bénéficiaire effectif | forme, État, numéro de TVA vérifié |
| Nature exacte | marchandise, service, droit, intérêt, dividende, salaire, prêt |
| Où l'on travaille, où l'on décide | jours, locaux, personnes, serveurs |
| Contrat et facture | parties, prix, droit applicable, monnaie |
| Lien entre les parties | capital, dirigeants, famille |
| Date | fait générateur et version des textes |

Schéma des flux obligatoire dès trois intervenants. Biens : ajouter douane,
importateur, stock et incoterm.

## Phase 1 — Ordre d'analyse

```
1 Résidence de chaque partie     droit interne, puis convention
2 Droit interne français         le flux est-il imposable en France ?
3 Convention                     qui a le droit d'imposer, quel plafond, quel crédit ?
4 Établissement stable           installation, agent, chantier, dirigeant à distance
5 Retenue à la source            due, réduite, supprimée ; formulaire et preuve
6 TVA                            lieu, redevable, mention, déclaration
7 Social                         État d'affiliation, certificat
8 Déclarations                   comptes, contrats, prix de transfert, échanges
9 Anti-abus                      substance, État non coopératif, régime privilégié
```

La convention limite le droit d'imposer : elle ne crée pas à elle seule
l'impôt français. Toujours commencer par le droit interne.

## Phase 2 — Textes d'entrée

| Sujet | Texte (vérifié 21/12/2026) |
|---|---|
| Domicile fiscal, primauté de la résidence conventionnelle | CGI art. 4 B |
| Territorialité de l'IS | CGI art. 209, I |
| Retenue sur dividendes versés à l'étranger, taux | CGI art. 119 bis et 187 |
| Prestations, redevances, revenus non salariaux payés à l'étranger | CGI art. 182 B |
| Rémunération logée dans une société étrangère | CGI art. 155 A |
| Prix de transfert | CGI art. 57 |
| Charges vers un régime fiscal privilégié | CGI art. 238 A |
| Comptes à l'étranger, sanctions, délai de reprise | CGI art. 1649 A et 1736 ; LPF art. L. 169 |
| Prélèvements sociaux et affiliation européenne | CSS art. L. 136-6 et L. 136-7 |

Pièces de preuve : certificat de résidence de l'année, formulaire
conventionnel signé avant paiement, preuve du bénéficiaire effectif et des
travaux. Sans elles, le taux de droit interne s'applique d'abord.

**Convention** : la chercher par État dans Connecteurs juridiques, puis Casus
(quand le quota le permet) ; contrôler sur le PDF officiel de
l'administration. Vérifier signature, entrée en vigueur, avenants, articles
résidence, établissement stable, bénéfices, dividendes, intérêts, redevances,
emploi, dirigeants, élimination des doubles impositions. Quand un territoire a
son propre accord (Québec, collectivités françaises, Hong Kong), identifier
**chaque impôt concerné et l'accord qui le couvre** : pour un client québécois,
l'entente avec le Québec vise l'impôt québécois et la convention avec le Canada
l'impôt fédéral ; lire les deux. Pas de convention : le dire et chiffrer la
double imposition.

## Phase 3 — TVA : avant et après le 01/01/2027

- Opérations jusqu'au 31/12/2026 : CGI art. 259 et suivants, 283.
- À compter du 01/01/2027 : code des impositions sur les biens et services,
  notamment CIBS art. L. 211-92 (lieu : établissement destinataire) et
  L. 215-5 (redevable), vérifié 21/12/2026. Mentions de facture à mettre à jour.
- **Service à un professionnel** : lieu du preneur, sauf exceptions (immeuble,
  transport, restauration, événement). Facture sans TVA française, mention du
  redevable, numéro contrôlé, déclaration européenne de services dans l'Union.
- **Service à un particulier** : règle inverse, exceptions du numérique et
  guichet unique.
- **Franchise en base** : elle ne dispense pas des obligations sur les achats
  de services étrangers ; numéro individuel à demander.
- **Biens** : export, livraison dans l'Union, vente à distance, importation :
  preuve de transport et importateur identifié avant toute réponse.

## Phase 4 — Situations fréquentes

| Situation | Points qui décident |
|---|---|
| Indépendant français, client étranger | lieu d'exécution, base fixe à l'étranger, crédit d'impôt, TVA du preneur, affiliation |
| Commission versée à une société étrangère | réalité, contrat, 182 B, 238 A, convention, TVA autoliquidée |
| Filiale étrangère d'une société cliente | direction effective, prix de transfert, remontée de dividendes, sortie, règles locales : correspondant sur place |
| Associé non résident d'une société française | dividende, liquidation, prélèvements sociaux selon affiliation, cession (→ `calcul-plus-value`) |
| Dirigeant qui part travailler ailleurs | résidence, siège de direction, établissement stable, social, sécurité des données |
| Plateforme ou vente de produits importés | importateur, TVA, douane, responsabilité du produit |
| Compte ou contrat étranger découvert | déclaration, années en cause, sanction par compte, régularisation |

**Droit étranger** : jamais affirmé de mémoire. Legal Data Hunter ou Radar
orientent ; la conclusion locale relève d'un confrère de l'État concerné et le
livrable le dit.

## Phase 5 — Risques

Classer 🔴 🟠 🟢 : activité occulte par établissement stable, retenue non
prélevée (le payeur est redevable), TVA non autoliquidée, charge refusée,
double affiliation, compte non déclaré. Pour chacun : montant en jeu, délai de
reprise, preuve manquante, régularisation possible.

## Phase 6 — Sortie

```
**En bref** : qui impose quoi, quelle facture, quelle retenue
**Hypothèses à confirmer** : [en tête]
1. Schéma et qualification du flux
2. Tableau : impôt / TVA / retenue / social / déclaration — France et étranger
3. Convention : article, plafond, méthode d'élimination
4. Risques et preuve
5. Actions : contrat, mention exacte de facture, formulaire, échéances
6. Points à confier à un conseil étranger
```

## Checklist avant remise

- [ ] Résidence établie sur pièces, à la bonne année
- [ ] Droit interne lu avant la convention
- [ ] Bon accord (ou les deux si deux niveaux d'impôt), avenants et entrée en vigueur contrôlés sur le texte officiel
- [ ] TVA traitée séparément, version CGI ou CIBS selon la date
- [ ] Retenue : taux interne, taux conventionnel, preuve à réunir
- [ ] Aucune affirmation de droit étranger non sourcée
- [ ] Déclarations et sanctions signalées
- [ ] Fin de livrable du socle § 9 (relecture adverse comprise)
