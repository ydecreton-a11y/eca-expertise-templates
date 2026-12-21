---
name: veille-juridique
description: "Skill ECA EXPERTISE pour toute veille, synthèse ou analyse d'un texte législatif ou réglementaire nouveau, et pour les deux tâches de veille programmées (lundi LinkedIn, mercredi PowerPoint ECA). Déclencher sur : loi de finances, ordonnance, décret, circulaire, directive européenne, arrêté, instruction fiscale, jurisprudence récente à impact client. Mots-clés : veille juridique, veille fiscale, actualité, nouveauté fiscale, qu'est-ce que change, analyse de la loi, synthèse réforme, impact réforme, LF 2026, LF 2027, décret récent, nouveauté législative, ce qui change, impact pour mes clients."
---

# Skill : Veille juridique et fiscale — ECA EXPERTISE

> **Socle** : charger `socle-eca` — ouverture du dossier (§ 1), carte des
> connecteurs (§ 2), règles de vérification (§ 3), accès aux modèles (§ 4),
> pièges datés (§ 5), standard de rédaction (§ 6), garde-fous (§ 7), Word ECA
> (§ 8), fin de livrable (§ 9). Aucun taux, seuil ou délai n'est repris de mémoire.

## PHASE 0 — Format demandé

```
Analyse ponctuelle d'un texte ou d'une décision   → NOTE DE VEILLE (phases 1 à 5)
Tâche programmée du lundi                         → POST LINKEDIN (§ Formats programmés A)
Tâche programmée du mercredi                      → VEILLE INTERNE + POWERPOINT ECA (§ B)
```

## PHASE 1 — Sourcing (sources primaires, jamais de mémoire)

Un texte récent peut avoir été corrigé par erratum, différé, ou attendre ses
décrets. Ordre de consultation (socle § 2) :
1. **JORF** : sommaire de chaque numéro de la période, toutes pages
   (Connecteurs juridiques), puis texte intégral (Légifrance), date d'entrée en
   vigueur, dispositions transitoires ; décrets encore attendus d'une loi :
   échéancier d'application.
2. **Textes consolidés à date** (LibreJustice) : droit antérieur vs droit
   nouveau, article par article.
3. **Doctrine** : actualités du BOFiP de la période, une par une, et version
   comparée du document touché (Connecteurs juridiques, copie quotidienne ;
   Legal Data Hunter ou Casus en repli) ; doctrine sociale : actualités du BOSS.
4. **Jurisprudence** : CE, CAA, TA (nouveautés de Connecteurs juridiques ;
   Légifrance, LibreJustice) ; Cass. et CA
   (Pourvoi, avec portée et parcours procédural) ; CJUE (OpenEU).
5. **Union** : directives, règlements, procédures législatives (OpenEU).
6. **Réponses ministérielles** publiées sur la période (JO Assemblée nationale
   et JO Sénat ; Connecteurs juridiques, source parlementaire, question par
   question) : texte intégral de la réponse lu avant reprise ; assemblée,
   législature, numéro, date et page.
7. **Base Notion Veille** : vérifier que le sujet n'a pas déjà été traité.

Ne retenir que des éléments datés de la période couverte, avec référence exacte
(NOR, date, numéro de décision) et lien officiel.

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
  concernés) et lancement de `maintenance-skills` en mode ciblé.

## PHASE 2 — Analyse du texte

### 2.1 Identification précise
- Référence complète : numéro, date, JORF
- Date d'entrée en vigueur (≠ date de publication)
- Décrets d'application publiés ? Attendus ?
- Rétroactivité éventuelle ?

### 2.2 Analyse substantielle
- Quoi change exactement ? (droit antérieur vs droit nouveau)
- Conditions d'application : qui est concerné, à partir de quand ?
- Exceptions et régimes transitoires
- ⚠️ Zones d'incertitude : texte en attente d'instruction, questions
  d'interprétation non tranchées

---

## PHASE 3 — Impact par profil client ECA (clé de valeur ajoutée)

Cette phase est ce qui distingue une veille cabinet d'un copier-coller
Légifrance. Pour chaque texte analysé, évaluer l'impact sur les profils
clients ECA :

| Profil client | Impact du texte | Urgence | Action recommandée |
|---------------|-----------------|---------|-------------------|
| LMNP/LMP | [impact spécifique] | 🔴/🟠/🟢 | [action] |
| Dirigeants SARL/SAS IS | [impact] | | |
| SCI à l'IS | [impact] | | |
| Transmission en cours | [impact] | | |
| Apport-cession en report | [impact] | | |
| Particuliers (dividendes, PV) | [impact] | | |

**Si impact nul ou marginal sur un profil → le dire explicitement.**
Ne pas gonfler l'impact pour donner l'impression de veille exhaustive.

---

## PHASE 4 — Structure de sortie

```
NOTE DE VEILLE JURIDIQUE ET FISCALE
[Référence — Date — YD]

I. TEXTE ANALYSÉ
   Référence complète, date JO, date d'entrée en vigueur.

II. SYNTHÈSE EN 3 LIGNES
   Ce que ça change. Pour qui. À partir de quand.
   [La synthèse doit être lisible par un expert-comptable en 30 secondes]

III. ANALYSE DÉTAILLÉE
   3.1 Droit antérieur
   3.2 Droit nouveau
   3.3 Dispositions transitoires
   3.4 ⚠️ Points d'incertitude / en attente d'instruction

IV. IMPACT PAR PROFIL CLIENT
   [Tableau §3 ci-dessus]

V. ACTIONS RECOMMANDÉES PAR LE CABINET
   — Dossiers à revoir en urgence (liste si applicable)
   — Conseils préventifs à déclencher
   — Points à aborder lors des prochains RDV clients concernés

VI. SOURCES
   Texte(s) vérifié(s) via Légifrance : [références]
   BOFiP consulté : [oui/non — instruction disponible : oui/non]
```

---

## PHASE 5 — Entrée Notion (si demandé ou si semaine de veille S[N])

Après rédaction de la note, proposer systématiquement l'entrée dans la base
Notion Veille Juridique ECA (data source ID : `f201a44e-556f-4420-8f61-eec1f8cb2d5a`).

Champs existants (schéma lu le 21/12/2026 ; le relire avant écriture, ne pas
modifier la structure de la base) :
- **Titre** : "[Référence exacte] — [Sujet en 5 mots]"
- **Semaine** : S[N] AAAA ; **Date détection** : date du jour
- **Source** (une seule valeur de la liste) : Légifrance JORF, BOFiP, Cour de
  cassation, Conseil d'État, Autre
- **Thématique** (valeurs de la liste, plusieurs possibles)
- **Résumé** : 3 à 4 lignes, avec l'impact client et la priorité
- **Lien source** : lien officiel

Corps de la page : analyse complète, réutilisable seule (référence, avant et
après ou faits et solution, personnes concernées, incertitudes, action du
cabinet, mots-clés et textes visés). Aucun nom de client.

---

## Exemple de veille bien formée (extrait)

**Synthèse en 3 lignes (bonne pratique) :**
> "La loi n° [référence vérifiée] porte le taux de CSG sur [catégorie de
> revenus] à [x] %, soit [y] % de prélèvements sociaux au total. Exception :
> [catégories exclues, lues dans le texte]. Applicable [date d'effet exacte]."
> (Exemple de forme : chaque valeur est lue dans le texte au jour de la veille.)

**Impact client correctement formulé :**
> "Dirigeants percevant des dividendes : hausse de [x] point(s).
> Sur une distribution de [montant], surcoût de [calcul].
> Action : [arbitrage de calendrier précis, daté]."

**❌ Ce qui est insuffisant :**
> "Les prélèvements sociaux augmentent. À surveiller pour vos clients."

---

## ENRICHISSEMENT — Gestion des cas particuliers

### Cas 1 — Erratum publié au JORF
Un texte de loi ou d'ordonnance peut être corrigé par un erratum dans les jours/
semaines suivant sa publication. **Toujours vérifier au JORF la version consolidée
en vigueur.**

```
recherche_journal_officiel(search="erratum [titre du texte ou numéro]", text_types=["LOI"])
```

Si erratum identifié :
- Signaler en tête de la note : « Note rédigée sur la base du texte tel que rectifié
  par l'erratum publié au JORF du [date] »
- Mentionner explicitement les passages corrigés si la veille les concerne

### Cas 2 — Décrets d'application en attente
Une loi peut être votée mais inapplicable tant que ses décrets ne sont pas publiés.

**Workflow :**
1. Identifier les renvois à décret dans le texte (« Un décret en Conseil d'État précise... »)
2. Vérifier sur Légifrance si les décrets ont été publiés
3. Si non publiés :
   - Signaler que le dispositif n'est pas encore opérationnel
   - Estimer le calendrier (référence au programme de travail du gouvernement si disponible)
   - ⚠️ INCERTAIN sur les modalités précises tant que le décret n'est pas paru

### Cas 3 — Jurisprudence à intégrer dans la veille
La veille n'est pas limitée aux textes législatifs. Une jurisprudence majeure
(CE Plénière, Cass. ch. mixte, Cons. const. QPC) peut renverser une position
établie et appelle une analyse veille.

**Critères de déclenchement :**
- Décision de juridiction suprême (CE, Cass., Cons. const.)
- Renversement, précision ou consécration d'une position
- Impact sur au moins un profil client ECA

**Workflow spécifique jurisprudence :**
```
1. Identification : juridiction, formation, date, numéro, mots-clés
2. Étude : faits, question de droit, solution, motivation, portée
3. Comparaison : ancienne position vs nouvelle (jurisprudence antérieure / BOFiP / doctrine)
4. Impact pratique :
   — Dossiers en cours concernés ?
   — Stratégies à réviser ?
   — Communication client requise ?
5. Action ECA recommandée : note d'information, mise à jour des skills
   (→ `maintenance-skills`), RDV ciblés
```

---

## EXEMPLE — Veille jurisprudence bien formée

**CE, 9 octobre 2024, n° 490685 (mentionné aux tables) — usufruit temporaire, art. 13, 5 CGI**

> « **Synthèse en 3 lignes**
> La « première cession » d'un usufruit temporaire, imposée selon les règles
> dérogatoires de l'art. 13, 5 CGI, s'entend de la constitution initiale à titre
> onéreux d'un usufruit sur un bien donné **pour une période donnée**. Une nouvelle
> constitution pour une période ultérieure est elle-même une première cession,
> même si elle suit une cession antérieure et que les parties la qualifient de
> « prorogation ».
> **Impact :** la « prorogation » onéreuse d'un usufruit temporaire ne fait pas
> échapper au régime de l'art. 13, 5 ; le prix ou, si elle est supérieure, la
> valeur vénale de l'usufruit est imposé dans la catégorie du revenu du bien.
> À rapprocher : CE, 30 mars 2026, n° 502243 (mentionné aux tables), même régime
> lorsque la cession est rémunérée par des titres de sociétés.
> **Applicable :** contentieux en cours et opérations futures. »

> **Impact par profil ECA :**
> | Profil | Impact | Urgence |
> |--------|--------|---------|
> | Cession d'usufruit temporaire (SCI, titres) | 🔴 Requalification en revenu de toute « prorogation » onéreuse | Élevée |
> | OBO ou montage avec usufruit temporaire | 🟠 Revoir les renouvellements prévus | Modérée |
> | Donation de nue-propriété | 🟢 Hors champ (transmission à titre gratuit) | Faible |

(Exemple de forme : vérifier l'arrêt et sa portée à la source avant toute reprise.)

> **Action ECA :** proposition de position ECA + entrée Notion Veille + signalement des dossiers actifs concernés.

---

## ✅ CHECKLIST AVANT REMISE

Contrôler chaque point sur le livrable final, pas de mémoire :

- [ ] Toutes les références citées vérifiées à la source primaire (socle § 2 et § 3)
- [ ] Zones d'incertitude explicitement balisées avec ⚠️ INCERTAIN
- [ ] La conclusion répond directement et précisément à la question posée
- [ ] Niveau de risque justifié par un argumentaire (pas seulement affiché)
- [ ] Aucune position incertaine présentée comme certaine
- [ ] legal-hallucination-checker déclenché sur 100 % des références, sans référence non vérifiée restante (bloquant)
- [ ] Word ECA conforme au socle § 8 (corps noir ; titres d'actes noir gras)
- [ ] Référence YD + expert-comptable signataire mentionnée
- [ ] Date d'entrée en vigueur ≠ date de publication vérifiée
- [ ] Décrets d'application identifiés (publiés / attendus)
- [ ] Erratum éventuel vérifié au JORF
- [ ] Impact par profil client ECA évalué (au moins 4 profils)
- [ ] Entrée Notion Veille Juridique préparée si demandée

**Si un seul item n'est pas validé → ne pas livrer. Reprendre la phase concernée.**

---
