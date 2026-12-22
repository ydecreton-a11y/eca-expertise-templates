---
name: consultation-juridique
description: >
  Skill central ECA EXPERTISE pour toute question juridique ou fiscale nécessitant
  une analyse de fond : régime fiscal, qualification, règle applicable, risque,
  optimisation, report d'imposition, droit social, procédure.
  Déclencher sur : "quel est le régime", "comment qualifier", "quelles conséquences",
  "est-il possible de", "quels risques", "comment optimiser", "fais un point sur",
  "rédige une consultation", note juridique, note fiscale, avis juridique.
  NE PAS utiliser si : un contrat est fourni (→ analyse-contrat), phase exploratoire
  sans opération définie (→ strategie-patrimoniale), texte nouveau
  (→ veille-juridique), acte sans question de fond (→ redaction-acte), ou skill
  spécialisé : IFI (→ calcul-ifi), SCI (→ sci-patrimoniale), rémunération
  (→ remuneration-dirigeant), profession réglementée
  (→ professions-liberales), flux étranger (→ flux-internationaux), société à créer
  (→ constitution-societe), capital (→ operations-capital), convention de groupe
  (→ conventions-intragroupe).
---

# Consultation juridique et fiscale

Charger `socle-eca`. Si un point de la demande relève d'un skill spécialisé, le
charger en plus pour ce point : chiffrage → `calcul-plus-value` ou `calcul-ifi` ;
procédure en cours → `contentieux-fiscal` ; holding et apport → `holding-apport` ;
restructuration → `restructurations` ; société à créer → `constitution-societe` ;
capital → `operations-capital` ; flux et garanties de groupe →
`conventions-intragroupe`.

## Ce que la réponse doit établir

Le contenu exigé d'une analyse de fond est au second cerveau § 1 (niveau de
restitution, contenu d'une analyse). S'y ajoutent, à ne pas manquer :

- **Les faits qui commandent la réponse** : forme sociale, régime fiscal, dates,
  montants, structure du capital, statut social, qualité des parties. S'il en
  manque un qui change la conclusion : le demander précisément, ou répondre sous
  hypothèses nommées.
- **La question réelle**, qui n'est pas toujours celle qui est posée : dire quand
  l'opération envisagée ne sert pas l'objectif, ou quand une autre voie est plus
  sûre.
- **Le risque de requalification** : abus de droit, acte anormal de gestion,
  fictivité, gérance de fait, changement d'activité.
- **La fiscalité de tout flux** : impôt de chaque partie, TVA, enregistrement,
  prélèvements sociaux, cotisations.

## Recherche

- Question ouverte : Casus d'abord (quota épuisé : LibreJustice) pour repérer
  ensemble articles, BOFiP, jurisprudence et réponses ministérielles, puis lecture
  intégrale de chaque résultat retenu.
- Textes et BOFiP dans la version du fait générateur ; relever le paragraphe et la
  date de la version (opposabilité, LPF L. 80 A).
- Jurisprudence : lire la décision, pas son résumé ; en qualifier la portée
  (principe ou espèce, publiée ou non). En fiscal, les conclusions du rapporteur
  public éclairent souvent le critère.
- **Sur le point qui commande la conclusion** : tout ce qui cite l'article en
  cause, réponses ministérielles récentes comprises, et les décisions
  défavorables.
- Texte ambigu ou récent : travaux préparatoires, échéancier des décrets.
- Recherche sans résultat : le dire (outil, requête) et baliser `⚠️ INCERTAIN`.

Droit social au-delà du droit des dirigeants : proposer de consulter Gilberto Da
Veiga (responsable social du cabinet).

## Forme

Plan par défaut, à adapter au dossier. La conclusion ne s'écrit qu'une fois, en
tête.

```
RÉPONSE (5 à 10 lignes)
   Position retenue, niveau de risque 🔴/🟠/🟢 justifié, condition de fait qui la
   commande, action recommandée, échéance.
1. FAITS DÉTERMINANTS ET QUESTION
   Courts ; hypothèses et pièces manquantes nommées.
2. FONDEMENTS ET ANALYSE
   Textes, doctrine administrative et jurisprudence distingués ; faits confrontés
   aux conditions légales une par une.
3. CONSÉQUENCES CHIFFRÉES (si les données du dossier le permettent)
   Paramètres sourcés et datés, options comparées, calcul par script.
4. RISQUES
   Cotés (probabilité, gravité) ; arguments contraires sérieux et parade ; zones
   ⚠️ INCERTAIN. En matière fiscale : intérêt de retard et majorations
   (CGI art. 1727 et s.), abus de droit (LPF L. 64, but exclusivement fiscal ; L. 64 A,
   motif principalement fiscal, rectifications notifiées depuis le 01/01/2021 sur
   des actes réalisés depuis le 01/01/2020 — vérifié 26/10/2026).
5. RECOMMANDATIONS
   Actions, options de repli, conséquences sur les actes, preuve à constituer,
   échéances.
```

Une incertitude se formule avec sa cause et sa portée :

> ⚠️ INCERTAIN — À la date de la transmission (15/04/2026), le BOFiP en ligne
> (BOI-ENR-DMTG-10-20-40-10, version du 30/05/2024) ne traitait pas des règles de
> la loi n° 2026-103 du 19 février 2026 (art. 8), commentées seulement le
> 10/08/2026. Appliquer la loi ; ne pas présenter la version du 30/05/2024 comme
> une garantie sur ces points.

**Livrable** : Word ECA (`socle-eca` § 8), signé YD et l'expert-comptable du
dossier ; réponse dans la conversation si la question est simple. Client non
juriste : note séparée (`note-information-client`). Fin de livrable :
`socle-eca` § 9.
