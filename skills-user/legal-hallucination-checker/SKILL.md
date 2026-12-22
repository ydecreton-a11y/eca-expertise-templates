---
name: legal-hallucination-checker
description: "Vérification bloquante de 100 % des références juridiques (articles, décisions, BOFiP, textes) en fin de tout livrable juridique ou fiscal ECA EXPERTISE : existence, version applicable, règle réellement posée par le texte, fidélité des citations, portée et sort procédural ; en Phase 0, contrôleur de livrable sur tout fichier remis. Déclencher automatiquement en fin de livrable, et sur : vérifie les références, checker, hallucination, contrôle des citations, est-ce que cet arrêt existe, cet article est-il en vigueur."
---

# Vérification des références ECA

Une référence fausse, une décision cassée ou un arrêt d'espèce présenté comme un
principe, cités à un client ou à un juge, sont une faute. Ce contrôle est le
dernier avant la remise. Il porte sur **100 % des références**, articles
« connus » compris, dans un fichier comme dans une réponse conversationnelle qui
en cite une.

**Ce qui se relit, ce qui ne se relit pas.** Un texte déjà lu en entier dans la
session, dans la bonne version, ne se recharge pas : on confronte la phrase du
livrable au texte lu. Tout le reste est lu maintenant, à la source. Deuxième
connecteur : pour les seuls points décisifs (`socle-eca` § 2).

## Phase 0. Contrôleur de livrable

Pour tout fichier remis (.docx, .md, .txt) : `socle-eca` § 9, point 0. Son
inventaire des références (module B) complète le relevé ci-dessous. Déjà exécuté
sur la version finale : reprendre son rapport.

## Phase 1. Relevé

Relever chaque référence **avec la proposition qu'elle fonde** dans le livrable :
règle, condition, taux, seuil, délai, sanction, interprétation, solution ou
portée d'une décision. Une référence citée en fin de phrase sans guillemets fonde
la phrase. Seul un simple renvoi (« régime prévu aux articles X et suivants »)
est dit indicatif ; en cas de doute, il fonde une proposition.

## Phase 2. Contrôles

| Contrôle | Ce qui est vérifié |
|---|---|
| **Existence et identité** | Numéro, juridiction, chambre, date sur le texte rendu ; numéros inversés ou transposés |
| **Version** | Celle du fait générateur ; entrée en vigueur différée et dispositions transitoires du texte modificateur (`socle-eca` § 3, règle 8) ; date de la version pour un BOFiP |
| **Fondement** | Le texte pose-t-il la règle qu'on lui attribue ? |
| **Citation** | Texte entre guillemets, renvoi précis, signal |
| **Portée et sort** | Autorité réelle de la décision, suites procédurales, revirement |

### Fondement (articles, textes, BOFiP)

L'erreur la plus difficile à voir : la référence est exacte, mais le texte ne dit
pas cela. Lire **en entier** la subdivision qui porte la règle, avec ses renvois
et ses exceptions (« sous réserve de », « par dérogation », « sauf »), puis
confronter la proposition élément par élément : champ, conditions, taux, seuils,
délais, sanctions, date d'effet, exceptions.

- Condition omise, exception tue, champ élargi ou restreint : 🟠, avec la
  reformulation exacte.
- Règle venue d'un autre texte, de la jurisprudence ou de la doctrine
  administrative : 🟠 ; citer la véritable source, elle-même contrôlée. Une
  tolérance du BOFiP n'est pas « la loi », et l'inverse.
- Règle différente ou contraire : 🔴.

### Citations, renvois et signaux

- Texte entre guillemets comparé mot à mot à la source : mot changé, négation
  retirée ou coupe qui altère le sens : 🔴 ; coquille : 🟡.
- Point, considérant, paragraphe ou alinéa retrouvé au numéro cité ; sinon 🟠.
- « Voir », « cf. », « comp. » : le passage doit soutenir la proposition. Une
  réserve d'interprétation ne se cite jamais comme une validation.
- La décision porte bien sur le texte qu'on lui rattache (ex. QPC 2016-538 :
  art. 150-0 D, non 150-0 B ter).
- Un aperçu ou un résumé d'outil (LibreJustice, fiche Pourvoi, extrait Casus)
  oriente ; il ne valide ni citation ni portée. Décision lue en extrait seulement :
  le signaler.

### Portée et sort procédural

Obligatoire pour toute décision de cour d'appel, de TA ou de CAA citée comme
autorité, et pour tout arrêt de cassation avec renvoi.

- Suites : parcours procédural (Pourvoi), chronologie de l'affaire
  (LibreJustice, Connecteurs juridiques). Parcours vide : écrire « sort non
  connu ».
- Une décision du fond est une « application d'espèce », jamais une
  « jurisprudence constante ». Un arrêt de cassation non publié n'est pas un arrêt
  de principe.
- Décision décisive : rechercher un revirement postérieur.
- Décision cassée, annulée, infirmée ou abandonnée sur le point cité : 🔴.

## Trouver une référence

Un échec n'a de valeur que sur un outil **compétent** :

| Outil | N'y prouve rien |
|---|---|
| Légifrance | BOFiP, droit de l'Union, CEDH, TJ, tribunaux de commerce, réponses ministérielles ; TA et cours d'appel partiels ; décisions du Conseil constitutionnel rendues sous plusieurs numéros joints (les chercher sur LibreJustice) |
| Pourvoi | Textes, BOFiP, juridictions administratives, Conseil constitutionnel, TJ et tribunaux de commerce ; Cass. avant 2010, cours d'appel avant 2022. En fiscal, il ne sert qu'au contentieux judiciaire (enregistrement, IFI, mutations à titre gratuit) |
| Casus | Textes non codifiés, tribunaux de commerce, BOSS, avis du CADF ; TA avant 2022 ; BOFiP en une seule version ; droit de l'Union non consolidé |
| Connecteurs juridiques | CEDH, droit étranger |
| LibreJustice, Legal Data Hunter | Réponses ministérielles, BOSS, CADF : couverture variable |
| OpenEU | Tout ce qui n'est pas droit de l'Union |

- Deux stratégies au moins par outil : numéro exact, puis mots-clés du sujet et
  date approchée.
- Un résultat positif suffit pour l'**existence**. L'inexistence ne se conclut
  qu'après échec concordant sur tous les outils compétents, trois au moins. Une
  décision de TA non indexée reste « non trouvée », pas inventée.
- Désaccord entre outils sur le contenu ou la portée : signaler la divergence.
- Plusieurs décisions sous un même numéro : départager par la juridiction et la
  date, jamais au hasard.

**Pièges d'outils constatés**
- Casus : « trouvée avec écart » (corriger selon la note) ; « indéterminée à la
  date » (ne pas conclure, lire la version datée ailleurs) ; « hors corpus » (lire
  au JO). Contrôle en lot : 50 références par appel.
- Connecteurs juridiques, BOFiP : demander les versions avant de valider une date
  de publication ; deux numéros de paragraphe demandés sont lus comme une plage ;
  un paragraphe vide entre parenthèses a été supprimé, le texte est ailleurs.
- Légifrance, juridictions administratives : pas de recherche par champ
  « numéro d'affaire » ; chercher dans tous les champs.
- Pourvoi : la recherche par question est sévère et peut rester vide ; seule la
  recherche par référence vaut contrôle d'existence.

## Phase 3. Statuts et suites

| Statut | Sens | Suite avant remise |
|---|---|---|
| ✅ | Existence, version, fondement, citation et sort contrôlés | — |
| 🟡 | Écart mineur (coquille, date approchée) | Corriger |
| 🟠 | Fondement, portée ou renvoi en partie inexacts | Reformuler |
| 🔴 | Erreur de fond, décision cassée ou abandonnée | Corriger ou retirer |
| ⛔ | Introuvable sur tous les outils compétents, éléments incohérents | Retirer |
| ⚪ | Non confirmée | Retirer, ou soumettre à Yoann avec les outils essayés ; jamais conservée sans mention |

Un contrôle obligatoire non fait interdit le ✅ : écrire « contrôle incomplet :
[lequel] ». Toute correction ou référence de remplacement repasse par le contrôle.

**Blocage** : aucun livrable n'est final tant qu'une référence n'est pas ✅ ou
corrigée, ni tant que le contrôleur signale une anomalie bloquante. Une référence
venue d'un skill n'est pas mieux traitée que les autres (l'« article 150-0 F ter »
y a figuré ; il n'existe pas).

## Phase 4. Rapport

Court, présenté avec le livrable :

```
Références contrôlées : N (✅ N · corrigées N · retirées N · non confirmées N)
Décisions dont le sort a été contrôlé : N
Corrections faites : [référence → ce qui était faux → texte corrigé]
À trancher par Yoann : [référence, outils essayés, raison]
Références indicatives : [liste, si utile]
```

Le détail par référence se donne à la demande. Rien à corriger : le dire en une
ligne.
