---
name: maintenance-skills
description: "Maintenance des skills ECA EXPERTISE : contrôle à la source des références citées dans les skills (articles, BOFiP, jurisprudence, pièges datés, échéances), effet sur chaque passage, correction dans le dépôt, élagage, cartes de mise à jour, rapport ; en mode Règles, intégration mensuelle des règles du second cerveau dans les skills et le contrôleur. Chaque trimestre, après chaque loi de finances, chaque mois (mode Règles) ou à la demande. Déclencher sur : maintenance des skills, skills à jour, vérifier les références des skills, impact de la loi de finances sur les skills, intègre mes règles, aligne les skills sur le second cerveau. NE PAS utiliser pour vérifier un livrable (→ legal-hallucination-checker), auditer ou alléger la rédaction d'un skill (→ darwin-skill) ou analyser un texte nouveau (→ veille-juridique)."
---

# Maintenance des skills ECA

Une référence « vérifié JJ/MM/AAAA » ou un piège daté ne vaut qu'à sa date. Ce
skill les relit à la source, mesure l'effet de tout changement sur chaque passage
qui les cite, corrige, et retire ce qui n'a plus d'objet. Charger `socle-eca`
(§ 2, § 3, § 4, § 7) et `legal-hallucination-checker` (compétence des outils,
« non trouvé » ≠ « inexistant »).

> **Limite.** Aucune exécution n'installe un skill dans claude.ai : seul Yoann le
> fait (carte de mise à jour ou fichier). Ce skill tient le dépôt à jour, prépare
> les cartes et prévient.

## 0. Modes

| Mode | Déclenchement | Périmètre |
|---|---|---|
| Complet | Tâche trimestrielle ; « maintenance complète » | Toutes les entrées de l'index, pièges datés, échéances du trimestre à venir, veilles du mercredi (§ 2.9) |
| Loi de finances | Demande de Yoann, signalée ou non par la veille | Dispositions du texte publié au JORF et entrées de l'index touchées |
| Ciblé | Demande de Yoann, signalée ou non par la veille | Références listées et toutes leurs occurrences |
| Règles | Tâche mensuelle ; « intègre mes règles » | Second cerveau confronté aux skills et au contrôleur (§ 2.8) |

Mode précisé par le message de lancement, à défaut complet. Sans surveillance :
aucune question, décider selon le § 5 et tout consigner dans le rapport.

## 1. Préparation

1. Cloner le dépôt avec droit d'écriture ; branche `maintenance/AAAAMMJJ`
   (corrections de fond) et, s'il y a lieu, `elagage/AAAAMMJJ`. La version du dépôt
   prime sur la version installée de ce skill.
2. Index : `skills-user/maintenance/references-index.json` (source) et `.md`
   (vue) ; outil `refs.py` à côté.
3. `refs.py extract skills-user <sortie.json>`, puis `refs.py reconcile` :
   nouvelles références « à vérifier », références plus citées retirées.
   L'extraction couvre les SKILL.md, leurs fichiers `references/` et le second
   cerveau. Elle est heuristique : la relire ; une attribution fausse se corrige
   dans les tables de l'outil, jamais en silence.
4. Comparer les skills du dépôt aux copies installées si elles sont dans la
   session (fichiers `references/` compris). Écart : le signaler en tête du
   rapport ; corriger une version que Yoann n'utilise pas ne sert à rien.

## 2. Contrôle à la source

### 2.1 Articles de code

LibreJustice (statut, versions, textes modificateurs) ; recoupement Connecteurs
juridiques, Légifrance, Casus (contrôle en lot ; « indéterminée à la date » se
tranche dans LibreJustice). Classer par rapport à la dernière vérification :

| Constat | Classement | Suite |
|---|---|---|
| En vigueur, aucun texte modificateur postérieur | INCHANGÉ | Date mise à jour ; passage relu seulement si l'entrée était « à vérifier » |
| Version ou texte modificateur postérieur | MODIFIÉ | Lire l'ancienne et la nouvelle version ; § 3 |
| Version future annoncée, même si l'actuelle est dite « abrogée à effet différé » | MODIFICATION DIFFÉRÉE | Lire la version future ; § 3 ; échéance |
| « Abrogée à effet différé » sans version future | ABROGATION DIFFÉRÉE | Chercher le texte de transfert ; § 3 ; échéance |
| Abrogé | ABROGÉ | Chercher l'article de reprise ; § 3 |
| Introuvable (deux stratégies, deux outils compétents) | INTROUVABLE | Renumérotation probable : recherche par objet |

Toute entrée « à vérifier » ou autre qu'INCHANGÉ est lue **en entier** dans la
version utile et chaque passage qui la cite est confronté au texte.

⚠️ Piège constaté le 23/10/2026 (C. mon. fin. L. 561-46) : une version « abrogée
à effet différé » suivie d'une version « en vigueur différée » est une nouvelle
rédaction, pas une abrogation.

### 2.2 Loi de finances : décalage de consolidation

Les codes consolidés peuvent ne pas intégrer une loi récente. Lire la loi au JORF
en entier et relever chaque article modifié, abrogé ou créé, avec sa date d'effet
et ses mesures transitoires ; lire la décision du Conseil constitutionnel s'il y
en a une ; croiser avec l'index **et** avec les régimes que les skills nomment sans
article (Dutreil, report, holding animatrice…). Consolidation non faite :
travailler sur la loi, marquer « consolidation en attente », reprendre au
trimestre suivant.

### 2.3 BOFiP

Demander d'abord la **liste des versions** (Connecteurs juridiques) : une version
postérieure impose de comparer puis de lire les deux textes. Contrôler les
sous-documents et les actualités liées. Le 21/12/2026, deux documents remplacés le
10/08/2026 étaient encore cités dans leur ancienne version, dont un marqué
« vérifié ». Repli : LibreJustice, Casus, Legal Data Hunter.

### 2.4 Jurisprudence

Existence, contenu et sort procédural selon le checker ; recherche, triée par
date, d'une décision contraire ou d'un revirement depuis la dernière vérification.
Référence sans numéro : la compléter ou la retirer.

### 2.5 Textes cités et articles nouveaux

Lois, ordonnances, décrets, actes de l'Union : existence, erratum, censure, dates
d'effet, décrets attendus. **L'index ne contrôle que ce que les skills citent
déjà** : pour chaque loi publiée depuis la dernière maintenance, relever aussi les
articles **créés** et le skill qui devrait les citer (précédent : C. civ. art.
1865-1, créé le 27/06/2026, absent de tous les skills jusqu'au 21/12/2026).

### 2.6 Pièges datés (`socle-eca/references/pieges-dates.md`)

Relire chaque source ; mettre à jour la date et, si besoin, la ligne d'alarme du
`socle-eca` § 5. Piège devenu sans objet : § 5.

### 2.7 Échéances

Échéance de l'index tombant avant le prochain contrôle trimestriel (trois mois
calendaires) : préparer la bascule (ex. référence CIBS en regard du CGI au
01/01/2027). Inscrire les échéances nouvelles.

### 2.8 Règles du second cerveau (mode Règles)

Objet : aucune règle de Yoann contredite par un skill, règles mécaniques
contrôlées par l'outil, **et aucune règle recopiée** : les skills renvoient au
second cerveau.

1. **Périmètre** : lire en entier `REGLES-ET-NOTES.md` et chaque fichier de règles que
   son tableau désigne (`FORME-ACTES.md`, `CONTRATS.md`, `JURIDIQUE-ANNUEL.md`, et tout
   fichier ajouté depuis) ; ne traiter que les règles ajoutées ou modifiées depuis la
   dernière ligne « Passe des règles du … » de `JOURNAL.md` (journal et historique git
   du dossier). Règle déjà intégrée le jour où Yoann l'a donnée : vérifier seulement
   qu'aucun skill ne la contredit.
2. **Mémoire** : si les préférences de Yoann sont visibles, les confronter au
   second cerveau. Règle absente du dépôt : l'y ajouter, anonyme. Contradiction :
   la signaler, ne jamais modifier la mémoire.
3. **Traiter chaque règle selon sa nature** :

| Nature | Traitement |
|---|---|
| Forme ou sortie d'un type de livrable | Une seule écriture, dans le fichier concerné du second cerveau ; le skill y renvoie |
| Remplace une règle antérieure | Chercher l'ancienne partout (skills, `references/`, CLAUDE.md, second cerveau) et corriger chaque occurrence |
| Mécanique (« 39,4 », « YD/YD ») | Module H du contrôleur, avec un cas fictif qui la viole et un qui la respecte ; relancer sur les .docx du dépôt |
| Pratique déduite du dossier | Ni recopie ni contrôle |
| Fond juridique ou fiscal | Relue à la source avant d'entrer dans un skill ; datée |

4. **Contradictions** : chercher dans tous les skills les formulations contraires
   à une règle en vigueur. Deux règles incompatibles entre elles : arbitrage de
   Yoann.
5. **Modèles** : relancer le module H sur les modèles de référence
   (`INDEX-MODELES.md`) ; un écart est signalé avec la correction proposée.
6. **Élagage** (§ 5) : limité aux skills touchés par la passe ; l'élagage général
   revient à la maintenance trimestrielle.
7. **Écriture** : branche `regles/AAAAMMJJ`, demande de fusion ; une ligne en tête
   de `JOURNAL.md` : « Passe des règles du JJ/MM/AAAA : [règles intégrées, skills
   touchés, retraits, points soumis à Yoann] ». Règles déjà validées : Claude
   fusionne et le signale (consigne du 02/11/2026). Rien de nouveau : une ligne au
   journal et une notification, sans branche.

### 2.9 Reprise des veilles du mercredi (mode complet, 30/12/2026)

Les veilles relèvent des changements que l'index ne voit pas (régime nommé sans
article, règle nouvelle). Les reprendre à chaque passage, sans message de Yoann :

1. **Période** : depuis le dernier rapport « mode complet » de `rapports/`, non
   depuis la date de l'index, qu'un autre passage peut avancer.
2. **À lire**, en lecture seule : fiches de la base Notion Veille (`socle-eca` § 2)
   dont la « Date détection » tombe dans la période ; section « Impact skills » des
   mails de la veille du mercredi.
3. **Tri** : chercher dans tous les skills les articles, textes et régimes visés.
   Retenir ce qui rend un passage faux ou incomplet, ou crée une règle qu'un skill
   devrait citer ; écarter le reste.
4. **Correction** : la fiche est une piste, jamais une source ; relire le texte à la
   source primaire, puis § 3 et § 5. Référence ajoutée : l'inscrire à l'index.
5. **Loi de finances, rectificative ou de financement de la sécurité sociale** publiée
   dans la période : la traiter au même passage (§ 2.2).

Les mails de veille nomment des clients : n'en reprendre que « Impact skills »
(dépôt public).

## 3. Effet sur chaque passage

Relire chaque occurrence avec son contexte (l'extrait de l'index sert d'ancre),
puis qualifier ; en cas de doute, **de fond** :

| Effet | Définition |
|---|---|
| NUL | Le passage reste exact |
| MÉCANIQUE | Date de vérification, renumérotation à droit constant, texte modificateur, renvoi interne : ni règle, condition, seuil, taux, délai, champ ou sanction changés |
| DE FOND | Le skill dit autre chose que le texte, ou la règle change ; passage déjà inexact |

Chaque correction passe par `legal-hallucination-checker` (bloquant) et se propage
aux skills voisins, aux pièges, au routeur et au CLAUDE.md.

## 4. Index

Pour chaque entrée lue : date du contrôle, statut, date de version, versions
futures, dernier texte modificateur. Date de dernière maintenance, puis
`refs.py render`.

## 5. Ce qui s'enregistre sans validation

| Nature | Où | Validation |
|---|---|---|
| Index, rapport, corrections MÉCANIQUES | `main` | Aucune, tracé au rapport |
| Élagage (ci-dessous) | Branche et demande de fusion, que Claude fusionne | Aucune, tracé au rapport |
| Corrections DE FOND | Branche et demande de fusion | Yoann |

**Élagage (22/12/2026)** : toute passe retire autant qu'elle ajoute. À retirer :
règle déjà écrite ailleurs (garder un renvoi), contrôle répété, historique,
exemple devenu inutile, piège sans objet depuis plus d'un an, détail à déplacer
mot pour mot dans `references/`. Un skill qui grossit de plus de 10 % sur une
passe est justifié au rapport. Jamais retirés sans Yoann : règle de vérification,
position ECA, forme d'acte validée, table de négociation, skill entier.

Élagage et corrections de fond : deux branches, car elles ne se fusionnent pas dans
les mêmes conditions. Avant toute fusion : `refs.py comparer` (aucune référence utile
perdue, aucun renvoi cassé) et `tests/couverture.py`. Messages de commit précis, retour
par `git revert`, aucune donnée client (dépôt public). Ne pas modifier une tâche
programmée. Écriture refusée : remettre dans la session les fichiers corrigés et le rapport.

## 6. Cartes de mise à jour

Yoann installe lui-même : ne lui demander que ce qui sert.
- **Seuls des fichiers `references/` ou des scripts ont changé** : rien à installer,
  les skills les lisent dans le dépôt (`socle-eca` § 4). Le dire au rapport.
- **SKILL.md changé** : carte `propose_skills`, avec les modifications ou le texte
  complet de la branche, comparé à la version installée, et la description d'origine
  (1 024 caractères au plus, sans chevrons). Skill dont la copie installée contient des
  fichiers `references/` et doit rester complète : dossier entier en fichier `.skill`,
  jamais une partie.
- **Écart déjà connu** entre dépôt et skills installés : le proposer au même moment.

Outil absent : remettre les fichiers dans la session. Valider une carte de fond suppose
aussi de fusionner la demande.

## 7. Rapport et livraison

`skills-user/maintenance/rapports/AAAA-MM-JJ.md` :

```
MAINTENANCE DES SKILLS ECA — [date] — mode […]
Synthèse : N contrôlées | inchangées | modifiées | différées | abrogées |
           introuvables | consolidation en attente | encore à vérifier
Désynchronisation dépôt / skills installés : [néant / liste]
Corrections
| Référence | Skill (passage) | Changement à la source | Effet | Correction | Statut |
Taille avant / après, retraits
Reprise des veilles : [semaines, éléments retenus et skill, écartés en une ligne, non lus]
Échéances avant le prochain contrôle
Points ⚠️ INCERTAIN
Actions demandées à Yoann : cartes, demande de fusion, arbitrages
Contrôle des références des corrections : [rapport du checker]
```

Mode Règles : règles examinées, skills modifiés, contrôles ajoutés au module H,
contradictions corrigées, modèles non conformes, retraits, arbitrages.

Livraison : un brouillon Outlook non envoyé, à Yoann seul (second cerveau § 6), objet
« Maintenance des skills ECA – [date] – [n] corrections » (synthèse, actions, lien vers le
rapport : le connecteur n'admet pas de pièce jointe), et une notification courte. Aucun
changement : une ligne au journal ou au rapport et la notification, sans branche ni
brouillon.

## 8. Exécution longue

Ordre : échéances proches ; entrées jamais vérifiées, en commençant par celles
citées dans le plus de skills ; pièges datés ; entrées déjà vérifiées. Lots de 20
références au plus, index enregistré après chaque lot (commit sur `main`) : une
exécution interrompue reprend au premier lot non traité, signalé au rapport.
Article renuméroté : rubrique « ancien article » de LibreJustice. Quota Casus
épuisé : continuer sur les autres connecteurs.
