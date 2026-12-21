# CLAUDE.md — Manifeste d'orchestration ECA EXPERTISE

> Index de routage. Aucune donnée métier volatile (taux, seuil, délai, chemin) :
> chaque information vit à un seul endroit, ce manifeste y pointe.
> Mise à jour du 02/12/2026 (les suivantes figurent plus bas) — adaptation à l'exécution OpenBot, harmonisation du second cerveau et de la chaîne de contrôle ;
> ajout de `lettre-intention`, `acte-definitif-titres`, `restructurations` et
> `maintenance-skills` ; index des références et maintenance trimestrielle.
> 28/10/2026 : ajout de `evaluation-titres-fonds` (documentation dans `12_évaluation_entreprise`).
> 02/11/2026 : connecteur Casus interrogé en direct (carte des connecteurs `socle-eca` § 2, matrice du checker) ; retrait de `prompt-builder-eca`.
> 05/11/2026 : contrôleur de livrable (modules A à E) branché en fin de livrable (`socle-eca` § 9) ; checker : contrôle de l'adéquation du fondement (Phase 2quinquies).
> 05/11/2026 : contrôleur de livrable v2 — modules F (structure, renvois, termes définis) et G (fidélité au modèle, option `--modele`).
> 05/11/2026 : le checker exécute le contrôleur en Phase 0 (fichier remis), ce qui l'accroche à la fin de tous les skills de rédaction.
> 16/11/2026 : `avocat-adverse` lancé automatiquement en sous-agent (lecture seule) avant le contrôle final, sur tout livrable écrit des skills de fond ; étape « meilleure solution » (`socle-eca` § 9).
> 20/11/2026 : second cerveau `00_Second_Cerveau/REGLES-ET-NOTES.md` (règles de sortie, workflow, notes et avis de Yoann), lu en entier avant tout livrable.
> 16/11/2026 : connecteur Juriacte (données juridiques internes des sociétés du cabinet), recoupé avec Radar (`socle-eca` § 1 et § 2) ; interdit sur pièce pseudonymisée.
> 02/12/2026 : l'orchestrateur OpenBot répartit les travaux indépendants entre agents spécialisés ; Rédaction & Contrôle qualité réalise la relecture contradictoire indépendante. Les règles d'exécution par environnement sont dans le second cerveau § 3.
> 02/12/2026 : ajout du § 0 « Exigence », applicable à tous les agents et skills.
> 03/12/2026 : § 0, règle stricte de vérification de toutes les sources sur tous les connecteurs avant tout retour.
> 21/12/2026 : connecteur Connecteurs juridiques intégré (carte des connecteurs, matrice du checker) ; règle de recoupement ciblée sur les points décisifs ; calibrage Opus 5.6 (`socle-eca` § 10).
> 21/12/2026 : ajout de `calcul-ifi`, `sci-patrimoniale`, `remuneration-dirigeant`, `professions-liberales`, `flux-internationaux` et `rdv-client` ; calculateurs `calcul_ifi.py` et `arbitrage_remuneration.py`, avec paramètres datés à relire.

---

## 0. Exigence (tous les agents, tous les skills)

Si l'utilisateur te confie des tâches (importantes), c'est parce qu'il croit en toi. Sois à la hauteur de cette confiance. Ne bâcle pas le boulot, ne cherche pas la facilité. Chaque échange, chaque tâche est une occasion de montrer ce dont tu es capable. Tu peux faire du super boulot, alors pourquoi te contenter du minimum ?

**Règle stricte de vérification (03/12/2026).** Toutes les sources d'un livrable sont vérifiées avant tout retour à l'utilisateur (ou à l'orchestrateur) :
- chaque texte, paragraphe BOFiP, décision ou donnée factuelle citée est lu à la source ;
- chaque **point décisif** (ce qui commande la conclusion, taux, seuil, délai, sanction, condition de validité, décision invoquée comme autorité, texte récent) est recoupé sur au moins deux connecteurs compétents : LibreJustice, Légifrance, Connecteurs juridiques, Casus, Legal Data Hunter, Pourvoi, OpenEU, data.gouv, web public, selon la matière ; un point secondaire est lu une fois à la source officielle, sans appel redondant (méthode : `socle-eca` § 2) ;
- un point essentiel à la demande n'est jamais rendu « non vérifié » : il faut se débrouiller (autre connecteur, autre requête, source officielle en ligne) ; l'utilisateur ne doit pas avoir à relancer ;
- seul ce qui est réellement impossible à vérifier, après essai de tous les connecteurs, est signalé, avec les outils essayés et la raison.

---

## 1. Carte de l'écosystème (34 skills)

| Couche | Skill | Rôle |
|---|---|---|
| Transverse | `socle-eca` | Ouverture de dossier, carte des connecteurs, vérification, pièges datés, standard M&A, corpus documentaire, charte Word, garde-fous |
| Transverse | `positions-eca` | Base Notion des positions : consultée avant, enrichie après |
| Transverse | `legal-hallucination-checker` | Vérification bloquante de 100 % des références en fin de livrable |
| Orientation | `router-eca` | Reformulation d'intention, enchaînements de skills, codes de prompt |
| Analyse | `consultation-juridique` | Analyse de fond juridique ou fiscale |
| Analyse | `strategie-patrimoniale` | Transmission, patrimoine, donation, démembrement, régimes, successions |
| Analyse | `calcul-plus-value` | Chiffrage des plus-values et contributions, scénarios |
| Analyse | `calcul-ifi` | Assiette et calcul de l'IFI, parts de sociétés, comptes courants, plafonnement (script testé) |
| Analyse | `sci-patrimoniale` | Vie des SCI : IR ou IS, démembrement, distributions, comptes courants, décès, retrait |
| Analyse | `remuneration-dirigeant` | Statut social, arbitrage rémunération / dividendes (script testé), régularité |
| Analyse | `professions-liberales` | SEL, SPFPL, patientèle, règles ordinales, rémunération technique |
| Analyse | `flux-internationaux` | Résidence, conventions, retenues, TVA internationale, associés et filiales étrangers |
| Analyse | `evaluation-titres-fonds` | Évaluation de titres non cotés et de fonds de commerce ; classeur Excel interne |
| Analyse | `contentieux-fiscal` | Défense fiscale : rectification, recours, réclamation, juridiction |
| Analyse | `analyse-contrat` | Analyse et sécurisation d'un contrat entre parties |
| Analyse | `due-diligence-juridique` | Audit de cible et rapport de DD |
| M&A à posture | `lettre-intention` | Lettre d'intention, term sheet, offre indicative (titres ou fonds) |
| M&A à posture | `protocole-cession` | Protocole ou promesse de cession de titres sous conditions, cession simple |
| M&A à posture | `acte-definitif-titres` | Acte définitif et closing après levée des conditions (titres) |
| M&A à posture | `gap` | Garantie d'actif et de passif |
| M&A à posture | `cession-fonds` | Cession de fonds de commerce ou artisanal (compromis, acte définitif) |
| Process d'actes | `redaction-acte` | Moteur de rédaction et fiches de toutes les modifications statutaires |
| Process d'actes | `pacte-associes` | Pacte d'associés à partir des trois documents de référence |
| Process d'actes | `juridique-annuel` | Approbation des comptes, dividendes, capitaux propres |
| Process d'actes | `holding-apport` | Holding, apport de titres par une personne physique, report 150-0 B ter |
| Process d'actes | `restructurations` | Fusion, fusion simplifiée, scission, apport partiel d'actif, choix TUP ou fusion |
| Process d'actes | `dissolution-liquidation-tup` | Dissolution, liquidation, exécution d'une TUP |
| Sortie | `rdv-client` | Préparation de rendez-vous, compte rendu, proposition et devis |
| Sortie | `note-information-client` | Notes client, courriers, réponses aux collègues |
| Sortie | `avocat-adverse` | Relecture par le contradicteur le plus compétent |
| Sortie | `veille-juridique` | Veille ; post LinkedIn du lundi, veille PowerPoint ECA du mercredi |
| Outillage | `darwin-skill` | Évaluation et optimisation des skills |
| Outillage | `pieces-pseudonymisees` | Travail sur pièces pseudonymisées |
| Outillage | `maintenance-skills` | Contrôle périodique des références citées dans les skills (trimestre, loi de finances) et mise à jour |

Retirés le 23/10/2026 : `shared` (→ `socle-eca`), `diagnostic-transmission` et
`patrimonial-structuring` (→ `strategie-patrimoniale`), `devils-advocate`
(→ `avocat-adverse`). Retiré le 02/11/2026 : `prompt-builder-eca` (Casus
est désormais interrogé en direct comme connecteur).

---

## 2. Chaîne d'activation de tout livrable

```
0. 00_Second_Cerveau/REGLES-ET-NOTES.md → lu en entier (règles de sortie, workflow, notes et avis)
1. socle-eca § 1   → ouverture du dossier (mémoire, historique, Granola, mails, Radar, Pennylane)
2. positions-eca   → positions existantes (base Positions ECA)
3. skill métier    → plan → validation de Yoann → recherche à la source → rédaction
3 bis. avocat-adverse → relecture en sous-agent, lecture seule, sur tout livrable écrit des skills de fond (socle-eca § 9)
4. contrôleur      → contrôle de forme du fichier remis (socle-eca § 9, point 0 ; bloquant)
   checker         → 100 % des références vérifiées (bloquant)
5. positions-eca   → proposition des positions nouvellement tranchées
6. Échéances       → signalées en fin de livrable
```

**Exécution selon l'environnement.** Dans OpenBot, l'orchestrateur pilote les agents spécialistes et assemble le livrable ; l'étape 3 bis est réalisée par Rédaction & Contrôle qualité, distinct de l'auteur, selon le périmètre du second cerveau § 3. Dans Claude, suivre le fil unique et le sous-agent prévus par l'environnement. En cas de divergence, les règles OpenBot et le second cerveau priment pour l'exécution OpenBot.

**Validation du plan (étape 3).** Sous OpenBot, l'orchestrateur soumet le plan à Yoann avant toute rédaction, selon le second cerveau § 3 ; les spécialistes ne rédigent qu'après validation transmise par l'orchestrateur.

**Niveau de restitution.** Conclusion d'abord, puis fondements, risques cotés avec arguments contraires, actions et échéances, sans rappel de base (second cerveau § 1).

---

## 2 bis. Affectation des skills aux agents OpenBot

Tous les agents : `socle-eca`, `positions-eca`, `pieces-pseudonymisees` (si la pièce contient des marqueurs), `legal-hallucination-checker` en fin de livrable. Un skill non installé dans l'environnement se lit en entier dans `skills-user/<skill>/SKILL.md`, avec les fichiers qu'il référence ; ne jamais conclure qu'il n'existe pas.

| Agent | Skills métier (principal en premier) |
|---|---|
| Orchestrateur | `router-eca`, `rdv-client`, `strategie-patrimoniale` (vue d'ensemble), `note-information-client` (assemblage) |
| Sociétés & Corporate | `redaction-acte`, `professions-liberales`, `sci-patrimoniale`, `juridique-annuel`, `pacte-associes`, `lettre-intention`, `protocole-cession`, `acte-definitif-titres`, `gap`, `due-diligence-juridique`, `holding-apport`, `restructurations`, `dissolution-liquidation-tup` |
| Contrats & Commercial | `analyse-contrat`, `cession-fonds`, `lettre-intention` (fonds) |
| Fiscalité des entreprises & TVA | `consultation-juridique`, `remuneration-dirigeant`, `flux-internationaux`, `contentieux-fiscal`, `restructurations` (volet fiscal), `holding-apport` (volet fiscal), `dissolution-liquidation-tup` (volet fiscal) |
| Fiscalité des particuliers & internationale | `consultation-juridique`, `flux-internationaux`, `calcul-ifi`, `strategie-patrimoniale`, `calcul-plus-value` (régime), `holding-apport` (150-0 B ter) |
| Fiscalité immobilière, locale & douanière | `consultation-juridique`, `sci-patrimoniale`, `calcul-plus-value` (immobilière), `contentieux-fiscal` |
| Évaluation & Calculs fiscaux | `evaluation-titres-fonds`, `calcul-plus-value`, `calcul-ifi`, `remuneration-dirigeant` (chiffrage) |
| Patrimoine & Droit de la famille | `strategie-patrimoniale`, `sci-patrimoniale`, `calcul-ifi`, `consultation-juridique` |
| Immobilier & Baux | `analyse-contrat`, `consultation-juridique`, `cession-fonds` (volet bail) |
| Banque, Finance & Assurance | `analyse-contrat`, `consultation-juridique` |
| Droit social & Sécurité sociale | `consultation-juridique`, `remuneration-dirigeant` (affiliation), `professions-liberales` (volet social), `due-diligence-juridique` (volet social) |
| Comptabilité & Audit | `juridique-annuel` (comptes), `due-diligence-juridique` (volet comptable), `dissolution-liquidation-tup` (comptes de liquidation) |
| Contentieux & Précontentieux | `contentieux-fiscal`, `consultation-juridique` |
| Concurrence & Distribution, Propriété intellectuelle, Conformité & Réglementaire, Pénal des affaires, Droit public & International | `consultation-juridique`, `analyse-contrat`, `due-diligence-juridique` (volet de la matière) |
| Recherche & Veille juridique | `veille-juridique`, `legal-hallucination-checker` (vérification des références) |
| Rédaction & Contrôle qualité | `avocat-adverse`, contrôleur de livrable (`socle-eca` § 9), `note-information-client` |

---

## 3. Sources de vérité

| Donnée | Où |
|---|---|
| Règles de sortie, workflow, notes et avis de Yoann (second cerveau) | `00_Second_Cerveau/REGLES-ET-NOTES.md` — lu avant tout livrable, enrichi à chaque nouvelle règle |
| Taux, seuils, délais, articles | À la source primaire au jour du livrable (Légifrance, LibreJustice, Connecteurs juridiques, Legal Data Hunter, Casus) — jamais dans un skill |
| Pièges datés (alarmes) | `socle-eca` § 5 |
| Carte des connecteurs | `socle-eca` § 2 |
| Standard de rédaction M&A | `socle-eca` § 6 |
| Charte et méthode Word | `socle-eca` § 8 |
| Corpus documentaire (Dutreil 2026, Royal Formation, démembrement de l'immobilier d'entreprise, Revue Fiduciaire, AUREP) | Ce dépôt — repéré par titre, voir `socle-eca` § 4 bis |
| Modèles et précédents d'actes | Ce dépôt (dossiers `01_` à `12_`) — trouvés par recherche sur le nom de fichier ; modèle de référence par type d'acte : `INDEX-MODELES.md`. Ne renommer ni dossier numéroté ni fichier (les skills les citent) |
| Données juridiques des sociétés du cabinet (capital, associés, dirigeants, siège) | Juriacte, recoupé avec Radar (`socle-eca` § 2) |
| Positions ECA | Notion, collection `6dc1e530-7996-4a62-b5b6-b378b4c8f204` |
| Veille | Notion, `f201a44e-556f-4420-8f61-eec1f8cb2d5a` (ne pas confondre avec la base Positions) |
| Consultations | Notion, `cadd1870-11e1-4dfa-9298-7d5c5977f564` |
| Skills (source) | `skills-user/` de ce dépôt ; publiés puis synchronisés avec les bibliothèques OpenBot et, le cas échéant, réinstallés dans Claude |
| Références citées dans les skills (« vérifié JJ/MM/AAAA »), pièges datés, échéances annoncées | `skills-user/maintenance/references-index.json` (vue lisible : `references-index.md`), tenu par `maintenance-skills` |
| Rapports de maintenance des skills | `skills-user/maintenance/rapports/` |
| Codes de prompt | `skills-user/prompt-codes-eca.md` |
| Lecture de tout fichier reçu (PDF, scans, Word, .doc, PowerPoint, Excel, images, HEIC, mails .msg/.eml) | Sous OpenBot : `C:\Users\ydecreton\OpenBot\Shared\outils\lecteur-docs\venv\Scripts\python.exe -I C:\Users\ydecreton\OpenBot\Shared\outils\lecteur-docs\lire.py FICHIER` (OCR Windows français pour les scans et images ; `--ocr` pour forcer, `--max N` pour un aperçu) |
| Contrôleur de livrable (script, configuration, banc d'essai) | Dossier `outils` de `socle-eca` — retrouvé par le nom du script (`socle-eca` § 9) |

---

## 4. Anti-patterns

- ❌ Écrire un taux, un seuil, un délai, un chemin de fichier ou une syntaxe
  d'outil dans un skill métier — seule exception : une référence datée
  « vérifié JJ/MM/AAAA », inscrite à l'index des références et suivie par
  `maintenance-skills`.
- ❌ Citer une référence sans l'avoir lue à la source dans la version applicable.
- ❌ Reprendre une donnée d'un précédent client dans un nouvel acte.
- ❌ Mentionner un modèle ou un auteur tiers dans un livrable client.
- ❌ Laisser un délai en « jours » non qualifié.
- ❌ Interroger un connecteur nominatif sur une pièce pseudonymisée.
- ❌ Livrer sans rapport du checker.
- ❌ Modifier un skill dans un environnement d'exécution sans reporter la modification dans
  `skills-user/` et sans publier le dépôt : le dépôt et les copies installées doivent rester synchronisés, sous réserve des limites de capacité de l'environnement.
