---
name: analyse-contrat
description: "Skill ECA EXPERTISE pour toute analyse, relecture, rédaction ou sécurisation d'un document contractuel : contrat, convention, bail, CGV, pacte, NDA, MOU, lettre de mission, protocole, acte de cession, garantie. Déclencher dès qu'un document contractuel est fourni ou qu'une clause doit être analysée ou rédigée. Mots-clés : analyser, relire, vérifier, sécuriser, rédiger, améliorer un contrat, une clause, un accord, un avenant. NE PAS utiliser si : la demande est une consultation de droit pur sans document fourni (→ consultation-juridique), si un acte de droit des sociétés doit être créé de zéro (→ redaction-acte), ou si le document est une convention entre sociétés liées (→ conventions-intragroupe), un pacte d'associés (→ pacte-associes), un protocole ou une cession de titres (→ protocole-cession), une GAP (→ gap) ou une cession de fonds (→ cession-fonds)."
---

# Analyse contractuelle

Charger `socle-eca`. Lecture critique et stratégique, jamais un résumé : ce que
chaque clause produira en cas de conflit, ce qu'elle coûte au client, ce qu'il
faut écrire à la place.

## 1. Camp et contexte

- **Camp** : qui ECA conseille. Inconnu et décisif : le demander. Recommandations
  et rédactions servent ce camp ; dire loyalement quelle clause favorable un juge
  risque d'écarter.
- **Contexte** : qui a rédigé, rapport de force, enjeu réel du client (prix,
  continuité, responsabilité, sortie).

## 2. Droit applicable et pièce reçue

- **Droit applicable** : qualification du contrat, régime impératif, date de
  conclusion (contrat antérieur à la réforme de 2016 : droit ancien), ordre public
  sectoriel (consommation, commerce, travail, baux), droit de l'Union ou droit
  étranger s'il est international (`socle-eca` § 2).
- **Extrait seulement** : le dire en tête, lister les clauses manquantes et ne pas
  conclure sur la sécurité globale.
- **Langue étrangère** : analyser le texte original en signalant que l'avis porte
  sur cette version ; traduction certifiée recommandée pour les clauses décisives
  avant signature ou litige ; vérifier la clause de langue applicable.

## 3. Analyse

### 3.1 Points à examiner

Seulement ceux que le contrat soulève, clauses absentes comprises :

- objet, périmètre, obligations de moyens ou de résultat ; pouvoirs du signataire ;
- prix, révision, indexation, TVA, pénalités, délais de paiement ;
- durée, reconduction, résiliation (C. civ. art. 1211 et s.), effets de la sortie ;
- responsabilité, plafonds, garanties, clauses pénales, assurances ;
- force majeure (C. civ. art. 1218), imprévision (C. civ. art. 1195) ;
- confidentialité, non-sollicitation, non-concurrence (durée, zone, contrepartie,
  proportionnalité), propriété intellectuelle ;
- cession du contrat, changement de contrôle, sous-traitance ;
- juridiction, arbitrage, droit applicable, preuve et notifications ;
- **déséquilibres** : clauses abusives en B2C (C. conso. art. L212-1),
  déséquilibre significatif en B2B (C. com. art. L442-1), contrat d'adhésion,
  clauses réputées non écrites ; clauses imprécises que chaque partie lira
  différemment ;
- **fiscalité de tout flux** : qualification des sommes, TVA (exonération,
  autoliquidation, taux), droits d'enregistrement, prix anormal ou acte anormal de
  gestion, convention réglementée si un dirigeant est intéressé.

### 3.2 Bail commercial, sous-traitance, assurance, propriété intellectuelle

- **Bail commercial ou professionnel, à analyser, rédiger ou modifier** : lire en
  entier `references/bail-commercial.md` (choix du contrat, loi n° 2026-403, clauses
  à risque, bailleur et locataire liés, avenant, renouvellement, rédactions).
- Rubrique concernée de `references/contrats-speciaux.md` : vigilance du maître de
  l'ouvrage à compter du 25/12/2026, résiliation des contrats d'assurance, cession de
  droits d'auteur.
- Convention entre sociétés liées ou avec leur dirigeant (prestations, trésorerie,
  garantie, abandon de créance) : → `conventions-intragroupe`.

## 4. Restitution

```
AVIS (en tête)
   Signable en l'état ? Sinon, conditions minimales ; trois risques principaux ;
   prochaine action.
1. Qualification, parties, pouvoirs, droit applicable
2. Clauses à risque : clause → effet concret, y compris en contentieux →
   criticité 🔴/🟠/🟢 justifiée → rédaction de remplacement
3. Fiscalité et réglementation
4. Négociation : non négociable, négociable, à concéder ; ordre des demandes
```

- **Chaque risque 🔴 reçoit sa rédaction de remplacement**, jamais « clause à
  renégocier ». Points de départ : `references/clauses-types.md` (limitation de
  responsabilité, non-concurrence, force majeure, imprévision, indexation).
- Une clause conforme se signale en un mot ; ne pas commenter ce qui ne pose pas de
  difficulté.
- Exemple de granularité attendue : « Art. 8 plafonne la responsabilité du
  prestataire à la dernière mensualité : un arrêt de production ne serait pas
  indemnisé. 🔴 Porter le plafond aux honoraires des douze derniers mois. »

**Livrable** : Word ECA (`socle-eca` § 8), signé YD et l'expert-comptable du
dossier. Fin de livrable : `socle-eca` § 9.
