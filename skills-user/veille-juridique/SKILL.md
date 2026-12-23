---
name: veille-juridique
description: "Skill ECA EXPERTISE pour toute veille, synthèse ou analyse d'un texte législatif ou réglementaire nouveau, et pour les deux tâches de veille programmées (lundi LinkedIn, mercredi PowerPoint ECA). Déclencher sur : loi de finances, ordonnance, décret, circulaire, directive européenne, arrêté, instruction fiscale, jurisprudence récente à impact client. Mots-clés : veille juridique, veille fiscale, actualité, nouveauté fiscale, qu'est-ce que change, analyse de la loi, synthèse réforme, impact réforme, LF 2026, LF 2027, décret récent, nouveauté législative, ce qui change, impact pour mes clients."
---

# Veille juridique et fiscale

Charger `socle-eca`.

| Demande | Format |
|---|---|
| Analyse d'un texte ou d'une décision | Note de veille |
| Tâche programmée du lundi | Post LinkedIn (« Formats programmés », A) |
| Tâche programmée du mercredi | Veille interne et PowerPoint ECA (B) |

## PHASE 1. Sources

Sources primaires, dans l'ordre utile à la période (`socle-eca` § 2) :
1. **JORF** : sommaire de chaque numéro de la période, toutes pages (Connecteurs
   juridiques), puis texte intégral (Légifrance), date d'entrée en vigueur,
   dispositions transitoires, erratum ; décrets encore attendus : échéancier
   d'application.
2. **Textes consolidés à date** (LibreJustice) : droit antérieur et droit nouveau,
   article par article.
3. **Doctrine** : actualités du BOFiP de la période, une par une, et version comparée du
   document touché (Connecteurs juridiques ; Legal Data Hunter ou Casus en repli) ;
   actualités du BOSS.
4. **Jurisprudence** : CE, CAA, TA (nouveautés de Connecteurs juridiques ; Légifrance,
   LibreJustice) ; Cass. et CA (Pourvoi, avec portée et parcours procédural) ; CJUE
   (OpenEU).
5. **Union** : directives, règlements, procédures législatives (OpenEU).
6. **Réponses ministérielles** publiées sur la période (Connecteurs juridiques, source
   parlementaire) : texte intégral lu ; assemblée, législature, numéro, date, page.
7. **Base Notion Veille** : le sujet a-t-il déjà été traité ?

Ne retenir que des éléments datés de la période, avec référence exacte (NOR, date, numéro)
et lien officiel.

## Formats programmés

### A. Lundi — post LinkedIn ECA (relecture par Yoann)
- Période : 7 derniers jours ; à défaut d'actualité forte, angle de fond utile
  aux dirigeants de PME.
- Thèmes : transmission, fiscalité, droit des sociétés, restructuration,
  contentieux fiscal, droit social des dirigeants.
- Forme : accroche, contexte, 3 à 5 points lisibles, message clé, appel à
  l'échange ; 300 à 350 mots ; signature du **cabinet** (jamais personnelle) ;
  4 à 6 hashtags ; ton professionnel accessible.
- Style : règles des textes de diffusion (REGLES-ET-NOTES.md § 4), sans tics
  d'écriture IA ni tirets cadratins.
- Toute référence citée vérifiée (checker) avant envoi ; aucun conseil
  individualisé.
- Livraison : envoi à Yoann seul pour relecture ; il transmet lui-même le post
  à la personne qui publie. Jamais d'envoi direct à un tiers.

### B. Mercredi — veille interne et PowerPoint ECA
- Période : 7 derniers jours ; sources dans l'ordre de la phase 1.
- Filtre : impact direct sur les dossiers du cabinet et les PME clientes ;
  écarter ce qui ne concerne que les grands groupes.
- **Équilibre des matières** (Yoann, 09/12/2026) : la veille n'est pas presque
  toute fiscale. Balayage dédié du droit des sociétés et du droit des affaires
  à chaque exécution ; aucun élément retenu → l'écrire, avec les sources
  balayées.
- Pour chaque élément : titre, référence exacte et lien, ce qui change, qui est
  concerné, action cabinet.
- PowerPoint natif ECA, sans limite de slides (décision de Yoann du
  26/10/2026, en remplacement de Gamma) : produit avec le générateur du
  dossier `pptx/` de ce skill dans le dépôt (lire son README en entier) ;
  charte du courrier ECA (logo, ardoise, rouge, Raleway). Le contenu est
  fourni en JSON ; si le générateur refuse un champ trop long, raccourcir le
  texte, ne jamais modifier les budgets ni la mise en page. Aucun nom de
  client dans les slides.
- Enregistrement des entrées dans la base Notion Veille (socle § 2).
- **Lien dossiers** : si un élément touche un dossier actif (fiche mémoire),
  le signaler nommément à Yoann dans la synthèse.
- **Impact skills** : croiser les textes de la semaine avec l'index des
  références du dépôt (rechercher « references-index »). Si un texte modifie,
  abroge ou renumérote une référence indexée, ou s'il s'agit d'une loi de
  finances, d'une loi de finances rectificative ou d'une LFSS : section
  « Impact skills » dans la synthèse (texte, références touchées, skills
  concernés, « maintenance conseillée »). Ne jamais lancer la maintenance :
  Yoann décide (23/12/2026).

## Analyser un texte ou une décision

- **Identification** : référence complète, publication, **entrée en vigueur** (rarement la
  même date), rétroactivité, mesures transitoires.
- **Erratum** : le chercher au JORF ; s'il existe, le dire en tête de la note et viser le
  texte rectifié.
- **Décret attendu** : dispositif non opérationnel tant qu'il n'est pas paru ; le dire,
  donner le calendrier annoncé s'il existe, baliser les modalités `⚠️ INCERTAIN`.
- **Ce qui change** : droit antérieur, droit nouveau, conditions, exceptions.
- **Décision** : juridiction, formation, faits, question, solution, portée ; ancienne
  position et nouvelle ; dossiers en cours et stratégies à revoir. Retenir celles des
  juridictions suprêmes qui renversent, précisent ou consacrent une position utile à un
  client du cabinet.

**Effet par profil de clients** : c'est ce qui distingue cette veille d'une copie de
Légifrance. Loueurs en meublé, dirigeants de SARL et de SAS, SCI à l'IS, transmissions en
cours, apports-cessions en report, particuliers (dividendes, plus-values) : effet, urgence
🔴/🟠/🟢, action. Effet nul ou marginal : le dire, ne pas gonfler.

## Note de veille

```
SYNTHÈSE (3 lignes) : ce que ça change, pour qui, à partir de quand ; lisible en 30
secondes par un expert-comptable
1. Texte ou décision : référence, dates
2. Droit antérieur / droit nouveau / transition / ⚠️ incertitudes
3. Effet par profil de clients
4. Actions du cabinet : dossiers à revoir, conseils préventifs, points de rendez-vous
5. Sources lues
```

Bonne synthèse : « La loi n° … porte le taux de … à [x] %. Exception : […]. Applicable
aux revenus perçus à compter du […]. » Insuffisant : « Les prélèvements augmentent, à
surveiller. »

Une position nouvelle est proposée à `positions-eca` ; un texte qui touche un skill,
signalé à `maintenance-skills`. Remise : Word ECA (`socle-eca` § 8), YD et
l'expert-comptable du dossier ; `socle-eca` § 9, sans relecture adverse automatique.

## Entrée Notion

Après la note ou la veille du mercredi, base Veille Juridique ECA (collection
`f201a44e-556f-4420-8f61-eec1f8cb2d5a`). Champs (schéma lu le 21/12/2026, à relire avant
écriture, structure à ne pas modifier) :
- **Titre** : « [Référence exacte] — [Sujet en 5 mots] »
- **Semaine** : S[N] AAAA ; **Date détection** : date du jour
- **Source** (une seule valeur) : Légifrance JORF, BOFiP, Cour de cassation, Conseil
  d'État, Autre
- **Thématique** (valeurs de la liste, plusieurs possibles)
- **Résumé** : 3 à 4 lignes, avec l'effet client et la priorité
- **Lien source** : lien officiel

Corps de la page : analyse complète, réutilisable seule (référence, avant et après ou faits
et solution, personnes concernées, incertitudes, action du cabinet, mots-clés et textes
visés). Aucun nom de client.
