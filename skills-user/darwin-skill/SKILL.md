---
name: darwin-skill
description: "Audit et amélioration des consignes de Claude pour ECA EXPERTISE : skills, second cerveau, CLAUDE.md, mémoire, codes de prompt et tâches programmées. Trouve ce qui bride, répète, contredit ou coûte sans servir, corrige, puis compare l'ancienne et la nouvelle version sur des cas fictifs avant de garder. Déclencher sur : optimise mes skills, évalue mes skills, améliore le skill, allège mes skills, audit de mes consignes, prompt-audit, doctor, darwin, skill review, quels skills sont faibles, changement de modèle. NE PAS utiliser pour vérifier des références ou intégrer des règles (→ maintenance-skills)."
---

# Darwin : audit et amélioration des consignes

Un skill se juge sur **ce que Claude produit avec lui**, pas sur sa mise en forme.
Un ajout qui n'améliore aucun cas de test s'annule ; à résultat égal, la version
la plus courte l'emporte.

## Ce qu'un skill doit contenir

Ce que Claude ne peut pas savoir seul : positions du cabinet, pièges constatés,
sources à lire et leur compétence, contenu attendu d'un livrable, décisions de
Yoann, frontières avec les autres skills. Tout le reste est à retirer.

**Degré de liberté selon la fragilité** : une consultation reçoit un résultat
attendu, pas une méthode de pensée ; une forme d'acte, un calcul ou un contrôle
mécanique reçoit une règle exacte ou, mieux, un script.

## Défauts à chercher

| Défaut | Exemple | Correction |
|---|---|---|
| Ordre de raisonnement imposé | « exécuter mentalement dans cet ordre », raisonnement à écrire | Dire ce que la réponse doit contenir |
| Liste de contrôle qui répète le corps | Cases à cocher en fin de skill | Supprimer, ou en faire un script |
| Règle écrite à plusieurs endroits | Délais qualifiés rappelés dans quinze skills | Un seul endroit (second cerveau, socle), un renvoi ailleurs |
| Règles contraires | Deux plans de consultation différents | Trancher selon la règle la plus récente de Yoann |
| Détail chargé pour rien | Régime du bail lu pour tout contrat | `references/`, lu dans le cas indiqué |
| Journal, historique, justification d'une règle ancienne | Dates de passage dans le corps | Journal séparé |
| Contrôle final redondant | Relire une source déjà lue en entier dans la session | Dire ce qui ne se relit pas |
| Syntaxe d'appel d'un outil | Exemples de requêtes | Le schéma de l'outil suffit ; garder les pièges constatés |
| Donnée volatile | Taux, seuil, délai sans date | Source à lire, ou « vérifié JJ/MM/AAAA » inscrit à l'index |
| Description faible | Ni déclencheurs, ni frontières | Mots que Yoann emploie, skill voisin à préférer ; 1 024 caractères au plus |
| Réglage d'un ancien modèle | Consigne ajoutée pour corriger un défaut disparu | Retirer, puis rejouer les cas |

**À ne jamais retirer sans décision de Yoann** : lecture à la source, contrôle de
100 % des références, choix du camp, positions ECA, tables de négociation, pièges
datés, formes d'actes validées, arrêts obligatoires, scripts testés.

## Déroulement

1. **Périmètre et version** : partir du dépôt (`skills-user/`), source de vérité ;
   signaler tout écart avec les skills installés. Branche dédiée. Lire **en
   entier** les fichiers visés avant de juger.
2. **Mesurer** : taille de ce qui se charge pour une demande type (second cerveau
   + socle + skill + vérificateur), règles répétées, contradictions, cases à
   cocher, renvois cassés.
3. **Fixer les cas avant de modifier** : deux à quatre demandes fictives et
   réalistes, avec la grille de réponse (points obligatoires, pièges, erreurs
   éliminatoires). Cas existants : `skills-user/maintenance/tests/`. Aucune donnée
   client : le dépôt est public.
4. **Corriger** : déplacer le détail juridique mot pour mot, par script, dans
   `references/` (un seul niveau, sommaire au-delà de 100 lignes, condition de
   lecture écrite dans le SKILL.md) ; réécrire le reste. Conserver les numéros de
   section cités ailleurs.
5. **Contrôler mécaniquement** : ensemble des références juridiques identique
   avant et après (`refs.py extract` sur les deux versions), renvois internes
   valides, scripts relancés avec leurs tests.
6. **Comparer** : même demande, ancienne et nouvelle version, dans deux contextes
   indépendants qui ne savent pas laquelle ils utilisent, jugées sur la grille.
   Une erreur ou une omission de plus : corriger ou revenir en arrière
   (`git revert`). Comparaison impossible : le dire, ne pas simuler un résultat.
7. **Livrer** : fusion, consignes des tâches programmées qui citent un passage
   déplacé, skills à réinstaller (`propose_skills` pour un SKILL.md seul, fichier
   `.skill` du dossier complet sinon), cas et résultats ajoutés aux tests, une
   ligne au journal du second cerveau.

**Validation** : présenter à Yoann les constats et le plan, puis s'arrêter, sauf
s'il a délégué. Une évaluation demandée seule ne modifie rien.

**Changement de modèle** : lire le guide de rédaction publié pour ce modèle,
rejouer les cas, ne corriger que l'écart constaté, puis mettre à jour
`socle-eca` § 10.

## Compte rendu

```
AUDIT DES CONSIGNES — [date]
Lu pour une demande type : [avant] → [après]
Défauts corrigés : [liste courte]
Tests : [cas] → ancienne [résultat] / nouvelle [résultat]
Gardé tel quel, et pourquoi : …
À installer : [skills] · Restent à trancher par Yoann : …
```
