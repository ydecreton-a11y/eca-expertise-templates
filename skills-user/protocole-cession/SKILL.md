---
name: protocole-cession
description: "Skill ECA EXPERTISE pour tout protocole de cession de titres sociaux (parts sociales ou actions) : négociation, analyse d'un projet reçu, rédaction du protocole sous conditions suspensives ou de la promesse (synallagmatique ou unilatérale), prix et ajustement, earn-out, crédit-vendeur, gestion intercalaire, non-concurrence, ainsi que la cession simple signée en un temps. TOUJOURS pour un camp. Déclencher sur : protocole de cession, SPA, promesse de cession, cession de parts sociales, cession d'actions, cession de titres, condition suspensive, ajustement de prix, complément de prix, earn-out, crédit-vendeur, séquestre du prix, gestion intercalaire. NE PAS utiliser pour la lettre d'intention ou la term sheet (→ lettre-intention), l'acte définitif ou le closing après levée des conditions (→ acte-definitif-titres), la GAP (→ gap), un audit de cible (→ due-diligence-juridique), un chiffrage de plus-value (→ calcul-plus-value), un pacte (→ pacte-associes) ou un fonds de commerce (→ cession-fonds)."
---

# Protocole de cession de titres

Charger `socle-eca`. Le protocole fixe le prix, le calendrier et les conditions ; la
GAP fixe le risque. Une incohérence entre les deux est la première cause de
contentieux après la cession.

Chaîne : `lettre-intention` → **ce skill** → `gap` → `acte-definitif-titres`
(réitération et closing).

## Phase 0-P. Posture (bloquante)

Camp et règles de posture : `socle-eca` § 7.4.

## À lire selon le besoin

| Fichier | Contenu | Quand |
|---|---|---|
| `references/formalites-ordre-public.md` | Forme du transfert par forme sociale (§ 2.2), agrément, préemption, salariés, conjoint, concentrations, investissements étrangers (§ 2.3) | Toute cession |
| `references/fiscalite.md` | Enregistrement, imposition du cédant (§ 4.2), crédit-vendeur, acquéreur | Toute cession |
| `references/curseurs.md` | Vingt-trois paramètres avec la position de chaque camp : prix, earn-out, conditions, gestion intercalaire, closing (§ 3.1 à 3.5) | Analyse, rédaction ou négociation d'un protocole |

Statuts et pacte se lisent **avant** toute rédaction : agrément, préemption,
inaliénabilité, sortie conjointe. Leur respect devient condition suspensive ou
déclaration.

## Phase 0-S. Cession simple, signée en un temps

Entrée ou sortie d'associé, reclassement familial ou intragroupe, cession à la
holding, sans protocole préalable. Produire : agrément ou renonciation à la
préemption ; acte de cession au standard du `socle-eca` § 6 (déclarations du cédant,
prix et paiement, transfert, garantie proportionnée) ; ordre de mouvement ou
formalités d'opposabilité ; déclaration fiscale et courrier d'enregistrement ;
statuts et bénéficiaires effectifs à jour ; adhésion ou avenant au pacte
(`pacte-associes`). Contrôler : formalités d'ordre public, conjoint, salariés,
cohérence du prix avec la valeur des titres et sort des comptes courants.

## 2.1 Nature de l'engagement

Le protocole synallagmatique **est la vente** (C. civ. art. 1583), sous conditions
suspensives ; le closing l'exécute, et un refus sans motif tiré d'une condition
expose à l'exécution forcée. Promesse unilatérale : seul le promettant est engagé ;
régler l'indemnité d'immobilisation et la durée de l'option. LOI : cohérence à
vérifier.
- *Pro cédant* : signer vite, limiter les portes de sortie. *Pro acquéreur* : signer
  après l'audit, ou avec des conditions réellement libératoires.
- Prévoir dès le protocole : acte réitératif ou non, date et lieu, liste des remises,
  survie des clauses, primauté entre protocole et acte définitif.

## Ce qui fait perdre un dossier

1. **Salariés** informés trop tard : un mois au moins avant la **signature du
   protocole**, pas avant le closing. **Conjoint** absent à l'acte (parts communes) :
   aliénation et perception du prix.
2. **Société à prépondérance immobilière** : forme de l'acte à peine de nullité, taux
   d'enregistrement différent.
3. **Séquestre et prix différé** : imposables dès la cession ; crédit-vendeur
   incompatible avec l'étalement de l'impôt (CGI art. 1681 F, I bis).
4. **Mécanique de prix** non tranchée (*locked box* ou *closing accounts*), sans
   exemple chiffré ; mission de l'expert sans référentiel.
5. **Earn-out** sans protection de l'indicateur, ou servant aussi de garantie par
   compensation : l'acquéreur devient juge et partie.
6. **Condition de financement** sans obligation de diligence (C. civ. art. 1304-2 et
   1304-3) ; bénéficiaire, délai, forme de la levée et de la renonciation non écrits.
7. **Cautions personnelles** du cédant et **comptes courants** laissés au silence.
8. **Clause MAC** subjective prise pour une vraie porte de sortie ; gestion
   intercalaire qui donne la direction avant le closing (*gun jumping*).
9. Plus-value du cédant non chiffrée **avant** la signature (`calcul-plus-value`).

## Restitution

### 5.1 Projet reçu

```
POSTURE ; signable en l'état ? conditions minimales
1. Lecture stratégique : qui a rédigé, ce que le texte cherche, ce qui manque
2. Nature de l'engagement, forme sociale, régime du transfert
3. Formalités d'ordre public : applicable ? traitée ? risque
4. Curseurs : paramètre | projet | notre cible | écart | criticité 🔴🟠🟢
5. Clauses pièges : citation → effet réel → riposte rédigée
6. Fiscalité : enregistrement, fait générateur, séquestre, earn-out, crédit-vendeur
7. Cohérence LOI ↔ protocole ↔ GAP ↔ statuts ↔ pacte
8. Riposte : lignes rouges, priorités, concessions monnayables et contreparties
```

### 5.2 Projet à émettre

Note d'intention à Yoann (positions, replis, clauses qui seront contestées), puis
texte intégral au standard du `socle-eca` § 6 :

comparution et qualités (conjoint) · exposé préalable, avec ce qui détermine le
consentement (C. civ. art. 1188) · définitions **identiques à celles de la GAP** ·
objet, titres, jouissance · prix et ajustement, exemple chiffré annexé · complément de
prix · paiement, séquestre, crédit-vendeur, sûretés · conditions suspensives · formalités
préalables · gestion intercalaire (liste fermée) · MAC objectivée, si retenue ·
réalisation (lieu, date, ordre des opérations, remises, survie, primauté) · déclarations
et garanties, réitérées à la réalisation · non-concurrence et non-sollicitation ·
accompagnement · cautions et comptes courants · confidentialité, exclusivité,
communication · substitution · frais, droits, formalités · notifications, intégralité,
divisibilité · loi, juridiction, conciliation · annexes (comptes de référence, annexe de
divulgation, projet de GAP, ordre de mouvement, projet d'acte réitératif, exemple
d'ajustement).

Tenir la plume déplace la charge de la contestation : le rappeler quand c'est possible.

### 5.3 Négociation en cours

Positions (clause, nous, eux, écart, statut) ; pour chaque point : ouverture, repli,
ligne rouge, contrepartie, coût chiffré ; ordre des concessions ; combinaison de sortie.
Prix, ajustement et séquestre forment un système. Allonger la liste des conditions sans
raccourcir le délai est une double concession du cédant. La non-concurrence se concède
tard.

### 5.4 Après signature

Closing : `acte-definitif-titres`. Ce skill reste compétent pour interpréter le protocole
et rédiger un avenant (prorogation, prix, conditions).

## Phase 6. Cohérence entre documents

| Contrôle | Ce qui doit concorder |
|---|---|
| LOI ↔ protocole | Prix, calendrier, exclusivité, conditions annoncées |
| Protocole ↔ GAP | **Définitions identiques**, comptes de référence, plafonds, dates, renvois |
| Protocole ↔ acte définitif | Définitions, survie, primauté, absence de novation |
| Protocole ↔ statuts et pacte | Agrément, préemption, inaliénabilité, majorités, sortie conjointe, engagements qui survivent |
| Protocole ↔ contrats de la cible | Changement de contrôle relevé en audit |
| Protocole ↔ financement | Conditions bancaires, sûretés, calendrier de déblocage |

Fin de livrable : `socle-eca` § 9.
