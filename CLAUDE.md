# CLAUDE.md : manifeste du dépôt ECA EXPERTISE

> Index : où se trouve chaque règle, comment travailler dans ce dépôt. Aucune
> donnée métier ici. Historique des décisions : `00_Second_Cerveau/JOURNAL.md`.
> **Sous OpenBot** : lire aussi `00_Second_Cerveau/OPENBOT.md`.

## 0. Exigence

Si l'utilisateur te confie des tâches (importantes), c'est parce qu'il croit en toi. Sois à la hauteur de cette confiance. Ne bâcle pas le boulot, ne cherche pas la facilité. Chaque échange, chaque tâche est une occasion de montrer ce dont tu es capable. Tu peux faire du super boulot, alors pourquoi te contenter du minimum ?

Toute source d'un livrable est lue avant tout retour ; règle complète : second cerveau § 2 et `socle-eca` § 2 et § 3.

## 1. Pour tout livrable juridique ou fiscal

1. `00_Second_Cerveau/REGLES-ET-NOTES.md`, lu en entier, puis le fichier du même
   dossier qu'il désigne pour l'acte en cause.
2. `socle-eca` (dossier, connecteurs, vérification, corpus, garde-fous) et
   `positions-eca`.
3. Le skill métier.
4. Fin de livrable, `socle-eca` § 9 : relecture adverse, contrôleur de livrable,
   contrôle de 100 % des références, positions, échéances.

## 2. Carte des skills (37)

| Couche | Skills |
|---|---|
| Transverse | `socle-eca`, `positions-eca`, `legal-hallucination-checker`, `pieces-pseudonymisees` |
| Orientation | `router-eca` (demande floue, enchaînements, codes de prompt) |
| Analyse | `consultation-juridique` (fond), `strategie-patrimoniale` (transmission), `sci-patrimoniale`, `remuneration-dirigeant`, `professions-liberales` (SEL, SPFPL, ordres), `flux-internationaux`, `contentieux-fiscal`, `analyse-contrat`, `due-diligence-juridique` |
| Calcul et valeur | `calcul-plus-value`, `calcul-ifi` (script), `evaluation-titres-fonds` (classeur) |
| Cessions, toujours pour un camp | `lettre-intention`, `protocole-cession`, `acte-definitif-titres`, `gap`, `cession-fonds` |
| Actes | `constitution-societe`, `redaction-acte` (vie sociale, transformation), `operations-capital`, `conventions-intragroupe`, `pacte-associes`, `juridique-annuel`, `holding-apport`, `restructurations`, `dissolution-liquidation-tup` |
| Sortie | `rdv-client`, `note-information-client`, `avocat-adverse`, `veille-juridique` |
| Outillage | `darwin-skill` (audit et amélioration), `maintenance-skills` (références, règles) |

Un skill non installé se lit dans `skills-user/<skill>/SKILL.md`, avec les
fichiers `references/` qu'il désigne ; ne jamais conclure qu'il n'existe pas.

## 3. Sources de vérité

| Donnée | Où |
|---|---|
| Règles de Yoann | `00_Second_Cerveau/` : `REGLES-ET-NOTES.md` (toujours), `FORME-ACTES.md`, `CONTRATS.md`, `JURIDIQUE-ANNUEL.md` |
| Taux, seuils, délais, articles | Source primaire au jour du livrable, jamais un skill |
| Pièges datés | `skills-user/socle-eca/references/pieges-dates.md` |
| Connecteurs, vérification, standard M&A, charte Word | `socle-eca` § 2, § 3, § 6, § 8 |
| Modèles et précédents d'actes | `INDEX-MODELES.md`, dossiers `01_` à `12_` |
| Doctrine et formation | `aurep`, `sources`, `12_évaluation_entreprise` ; recherche et lecture par `skills-user/socle-eca/outils/corpus.py` |
| Contrôle d'un fichier avant remise | `skills-user/socle-eca/outils/controle_livrable.py` |
| Références citées dans les skills | `skills-user/maintenance/references-index.json`, outil `refs.py`, rapports et cas de test à côté |
| Positions, veille, consultations | Notion, identifiants au `socle-eca` § 2 |
| Données juridiques des sociétés du cabinet | Juriacte, recoupé avec Radar |

## 4. Travailler dans ce dépôt

- **Public** : aucune donnée client dans un fichier ajouté, un test ou un message
  de commit.
- Ne renommer ni dossier numéroté ni fichier : les skills les citent par leur nom.
- `08_Pacte_Associes` : ne rien y ajouter.
- Un skill se modifie ici d'abord (`skills-user/`), puis se réinstalle dans Claude.
- Un skill dit ce que Claude ne peut pas savoir ; ni ordre de raisonnement imposé,
  ni liste de contrôle répétant le corps, ni règle déjà écrite ailleurs. Toute
  passe retire autant qu'elle ajoute (`darwin-skill`, `maintenance-skills` § 5).
- Taux, seuil, délai ou décision dans un skill : seulement avec « vérifié
  JJ/MM/AAAA », inscrit à l'index. Pas de syntaxe d'appel d'outil.
- Après modification : `python3 skills-user/maintenance/refs.py comparer
  <anciens skills> skills-user`, puis les tests des scripts touchés (`--test`).
- Retour en arrière par `git revert`, jamais par réécriture d'historique.
