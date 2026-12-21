---
name: "socle-eca"
description: "Socle commun de tous les skills ECA EXPERTISE : ouverture de dossier, connecteurs, vérification, pièges datés, standard M&A pour les gros actes, forme des modèles pour les actes de la vie sociale, corpus, charte Word, garde-fous, contrôle de livrable avant remise."
---

# Socle ECA EXPERTISE

Ce fichier contient des **règles et des process**, pas des données. Un taux, un
seuil, un délai chiffré ou un numéro de jurisprudence ne s'écrit jamais de
mémoire ni depuis un skill : il se lit à la source, au jour du livrable, dans la
version applicable au fait générateur. Exceptions : la liste courte des pièges
(§ 5), datée et sourcée, qui sert d'alarme, et les références marquées
« vérifié JJ/MM/AAAA » dans les skills. Les unes et les autres sont inscrites à
l'index des références du dépôt (rechercher « references-index ») et
contrôlées par `maintenance-skills` ; elles se relisent à la source avant tout
usage, dans la version applicable.

---

## 1. Ouverture de tout dossier — exécuter dans cet ordre

```
0. Second cerveau    → dans le clone du dépôt (§ 4), retrouver par son nom le
                       fichier REGLES-ET-NOTES.md (dossier « Second cerveau »)
                       et le lire EN ENTIER : règles de sortie, workflow,
                       notes et avis de Yoann. Il prime sur les habitudes de
                       rédaction ; il cède devant les textes en vigueur.
                       Dépôt inaccessible : le dire en une ligne et
                       poursuivre avec la mémoire.
1. Mémoire dossier   → si un client, une société ou une personne est nommé :
                       consulter la liste mémoire, lire la fiche /areas/<dossier>.md
                       (et /people/ concernés). C'est la source la plus fiable.
2. Historique        → recherche dans les conversations passées sur le nom exact.
3. Réunions / mails  → Granola (compte rendu du dernier RDV) et Microsoft 365
                       (échanges et pièces) si le dossier est actif.
4. Identité légale   → Juriacte d'abord pour une société du cabinet (capital
                       et répartition, démembrement compris, associés,
                       dirigeants ; siège par la fiche dossier), puis Radar
                       (registre public : fiche entreprise, dirigeants,
                       structures du dirigeant). Tout écart entre les deux
                       est signalé à Yoann avant un acte. Juriacte est
                       décompté du forfait du cabinet : pages courtes, fiches
                       utiles seulement. Sauf pièce pseudonymisée (§ 7.1).
5. Données comptables→ Pennylane si le chiffre conditionne la réponse
                       (balance, capitaux propres, comptes courants, résultat).
6. Positions ECA     → skill positions-eca (base Notion « 📌 Positions ECA »).
7. Veille ECA        → recherche plein texte dans la base Notion « Veille
                       Juridique ECA » (f201a44e) sur les notions, articles et
                       régimes de la demande (plusieurs requêtes, synonymes
                       compris) ; les extraits de recherche servent à repérer,
                       jamais à lire. Lire en entier, page ouverte, chaque fiche
                       dont l'objet recoupe la demande (propriétés et corps),
                       sans plafond ; si une fiche n'est pas lisible en entier,
                       le signaler avant le livrable (§ 3.6). Seules 3 à 5
                       fiches au plus sont mentionnées dans le livrable.
                       Source secondaire : toute référence
                       reprise d'une fiche est relue à la source primaire dans
                       sa version au fait générateur ; une fiche ancienne est
                       confrontée aux textes et à la jurisprudence postérieurs.
8. Corpus            → inventaire du jour, recherche plein texte sur tout le
                       corpus, lecture intégrale des documents pertinents (§ 4 bis).
9. Annoncer en une ligne : « Suite du dossier X — [dernier état] » ou
                       « Nouveau dossier ».
```

Ne pas bloquer sur une demande générique sans nom propre : exécuter l'étape 0,
sauter les étapes 1 à 5 et exécuter les étapes 6 à 8 (positions, veille, corpus), puis le § 2.
Un dossier déjà engagé ne repart jamais de zéro.

**Planification (règle permanente)** : pour toute tâche non triviale
(consultation, acte, analyse multi-sections), présenter un plan numéroté et
attendre la validation de Yoann avant de rédiger. Si la direction s'avère
fausse en cours de route, s'arrêter et replanifier.

---

## 2. Carte des connecteurs — quel besoin, quel outil

Le skill nomme le **besoin** ; la syntaxe d'appel se lit dans le schéma de
l'outil au moment de l'utiliser (ne jamais la recopier dans un skill : elle
change). Si un outil est indisponible, le dire et passer au suivant.

| Besoin | Outil principal | Recoupement |
|---|---|---|
| Article de code en vigueur | Légifrance | LibreJustice, Connecteurs juridiques, Casus |
| Article **à une date donnée** (fait générateur, cession, donation) | LibreJustice (version à date) | Connecteurs juridiques (version à date et texte modificateur), Légifrance, Casus (si la réponse est « indéterminée à la date », LibreJustice prévaut) |
| Loi, ordonnance, décret, JORF du jour | Légifrance | Connecteurs juridiques (sommaire du JO), LibreJustice |
| Décrets d'application attendus, travaux préparatoires, intention du législateur | Connecteurs juridiques (échéancier d'une loi ; navette article par article) | Légifrance |
| Tout ce qui cite un article ; recensement exhaustif d'une expression | Connecteurs juridiques | LibreJustice (filtre par article cité) |
| Doctrine BOFiP en vigueur | Connecteurs juridiques (copie quotidienne, paragraphes, actualités liées) | Casus, Legal Data Hunter, LibreJustice |
| Doctrine BOFiP **à une date donnée** (L. 80 A LPF), comparaison de deux versions | Connecteurs juridiques | BOFiP en ligne, LibreJustice |
| Jurisprudence administrative fiscale (CE, CAA, TA) | Connecteurs juridiques (décisions depuis 2021, conclusions des rapporteurs publics du CE) ; Légifrance avant 2021 | LibreJustice, Casus, Legal Data Hunter |
| Jurisprudence judiciaire (Cass., CA) | Pourvoi (portée, parcours procédural) | Connecteurs juridiques (Judilibre, rapport du conseiller et avis de l'avocat général), LibreJustice, Légifrance |
| Droit de l'Union, CJUE, TVA intracom, mère-fille | OpenEU | Connecteurs juridiques (versions consolidées, CJUE), Pourvoi (CJUE), LibreJustice |
| Droit étranger, conventions fiscales, non-résidents | Casus (conventions fiscales de la France) ; Legal Data Hunter (droit étranger) | Connecteurs juridiques (conventions, Modèle et doctrine OCDE ; pas de droit étranger). Texte officiel de la convention (le corpus est issu d'une reconnaissance optique) |
| Réponses ministérielles (JOAN, JO Sénat) | Connecteurs juridiques (texte intégral, dates et pages) | Casus |
| Abus de droit : avis du comité (CADF) et position de l'administration | Connecteurs juridiques | Jurisprudence à lire séparément |
| Doctrine sociale (BOSS) | Connecteurs juridiques (par chapitre et paragraphe) | BOSS en ligne |
| Guide DGFiP d'évaluation (éditions 2006 et 2026) ; PCG, règlements ANC, normes d'exercice des commissaires aux comptes | Connecteurs juridiques | Dépôt GitHub (§ 4 bis) |
| Recherche ouverte sur une question (articles, BOFiP, jurisprudence, réponses ministérielles classés ensemble) | Casus | Sources primaires du besoin concerné |
| Contrôle en lot des références d'un passage ou d'un livrable | Casus (existence et écarts de citation) | Lecture à la source primaire (checker) |
| Conventions collectives | Légifrance | Connecteurs juridiques |
| Société du cabinet : capital et répartition (démembrement compris, % de détention et de voix), associés, dirigeants, participations ; siège et exercices par la fiche dossier ; état civil par la fiche personne ; missions, formalités, signatures | Juriacte (données internes du cabinet, lecture seule, décompté du forfait : pages courtes) | Radar (état du registre) ; tout écart signalé avant un acte |
| Identité d'une société, dirigeants, groupe (registre public, toute société) | Radar | Data.gouv |
| Valeurs immobilières de marché (DVF) | Data.gouv | — |
| Comptes d'un client du cabinet | Pennylane (lecture seule) | — |
| Compte rendu de rendez-vous | Granola | — |
| Mails, pièces, agenda | Microsoft 365 (brouillons uniquement, jamais d'envoi sans accord) | — |
| Positions du cabinet, veille, consultations | Notion | — |
| Slides de veille | Générateur PowerPoint ECA du skill `veille-juridique` (dossier `pptx/`), livré sur OneDrive (Microsoft 365) | — |
| Doctrine, formation et documents de référence internes (tout document présent dans le dépôt le jour de la demande) | Dépôt GitHub (§ 4 bis) | Source primaire |

Identifiants Notion (les vérifier par une recherche si une requête échoue) :
- Positions ECA : collection `6dc1e530-7996-4a62-b5b6-b378b4c8f204`
- Veille juridique ECA : `f201a44e-556f-4420-8f61-eec1f8cb2d5a` — base de
  connaissance auto-alimentée par la veille du mercredi (une fiche complète par
  élément retenu), consultée à l'ouverture de tout dossier (§ 1, étape 7)
- Consultations : `cadd1870-11e1-4dfa-9298-7d5c5977f564`
- Clients : `9f595806` (identifiant court — compléter par recherche)

⚠️ Ne jamais confondre la base Positions (6dc1e530) et la base Veille (f201a44e).

**Casus : portée et limites.** Casus est un corpus en lecture seule, interrogé
en direct comme les autres sources. Il localise, classe et restitue des textes ;
il ne qualifie rien. Cinq limites s'appliquent à tout usage :
1. **Retard d'intégration** : chaque réponse et le catalogue donnent la date de
   couverture de la source. Pour un texte, une instruction ou une décision
   récents, recouper avec Légifrance ou le BOFiP en ligne ; ne jamais conclure
   à l'absence d'un texte sur la seule base de Casus (« absent du corpus » ≠
   « inexistant »).
2. **Historique des versions partiel** : pour un fait générateur ancien, une
   réponse « indéterminée à la date » interdit de conclure ; lire la version
   datée dans LibreJustice ou Connecteurs juridiques.
3. **BOFiP : une seule version par document** : la position opposable à une date
   donnée (art. L. 80 A LPF) se lit dans la version datée du BOFiP, via
   Connecteurs juridiques ou le BOFiP en ligne, pas dans Casus seul.
4. **Droit de l'Union** : texte initial publié au JO, non consolidé, et
   couverture des juridictions européennes inférieure à celle des juridictions
   françaises ; passer par OpenEU.
5. **Conventions fiscales** : texte issu d'une reconnaissance optique ; contrôler
   taux, seuils et numéros d'article sur le PDF officiel avant de les citer.

Quota mensuel de Casus épuisé : Connecteurs juridiques et LibreJustice
prennent le relais, sans attendre ni baisser le niveau de contrôle.

**Connecteurs juridiques : portée et limites** (essais du 21/12/2026). Un seul
connecteur, dix-sept sources officielles désignées par le paramètre de source.
1. **Périmètre** : droit français et droit de l'Union. Ni droit étranger, ni
   CEDH.
2. **Recherche par mots, inégale** : bonne sur une référence ou une expression
   exacte, faible sur une question large (essai BOSS : résultats hors sujet).
   Un résultat pauvre se reprend par expression exacte, liste ou article cité ;
   « non trouvé » ne vaut jamais « inexistant ».
3. **BOFiP** : comparer deux versions donne les numéros de paragraphe changés,
   pas l'effet ; lire les deux textes. Un document peut avoir été éclaté en
   sous-documents : contrôler les actualités liées et les identifiants voisins.
4. **Pas une seconde source** : il restitue Légifrance, Judilibre et le BOFiP.
   Le lire en plus de Légifrance écarte une erreur de restitution, pas une
   erreur d'interprétation.

**Recoupement : quand et comment** (21/12/2026). Tout est lu à la source ; le
second contrôle est réservé aux **points décisifs** : ce qui commande la
conclusion, un taux, un seuil, un délai, une sanction, une condition de
validité, une décision invoquée comme autorité, un texte de moins de douze mois.
- Texte : version à la date utile sur deux connecteurs, texte modificateur
  identifié.
- Sens d'un texte : une source d'une autre nature (doctrine, décision,
  réponse ministérielle, travaux préparatoires).
- Décision : texte intégral, puis sort procédural et décisions postérieures.
- Divergence : la source officielle datée prévaut ; l'écart est signalé.
Un point secondaire lu une fois à la source officielle n'est pas relu ailleurs.


---

## 3. Règles de vérification

1. **Toute référence citée** (article, décision, BOFiP, texte) est vérifiée
   avant citation, puis contrôlée en fin de livrable par
   `legal-hallucination-checker` — intégralement, sans exception pour les
   articles « connus ».
2. **Version applicable** : un texte fiscal se lit dans sa version en vigueur à
   la date du fait générateur, pas seulement aujourd'hui.
3. **Trois niveaux, toujours distingués** dans le livrable : certitude
   textuelle / position doctrinale ou jurisprudentielle / zone d'incertitude.
   Balise : `⚠️ INCERTAIN — [point] : [raison]. À vérifier via [source].`
4. **Position fiscale donnée par Yoann** : la vérifier avant de l'intégrer
   (« Tu me donnes cette position — je la vérifie avant de l'incorporer »).
   Une réponse d'outil, Casus compris, sert à localiser une référence ; la
   référence se lit ensuite dans son texte intégral et dans sa version
   applicable, et aucune réponse d'outil ne dispense de vérifier un point
   contesté.
5. **Inexistence** : une référence n'est déclarée introuvable qu'après échec
   sur tous les outils compétents (voir matrice du checker). « Non trouvé » ≠
   « inexistant ».
6. **Lecture tronquée** : si un fichier est lu partiellement, le signaler
   avant tout livrable.
7. **Délai, durée d'engagement, taux** : sans source vérifiée, s'arrêter et le
   dire. Ne jamais estimer.
8. **Application dans le temps** : pour tout texte modifié, lire dans la loi ou
   le décret modificateur l'article qui fixe son entrée en vigueur et ses
   dispositions transitoires. Un texte peut être en vigueur sans être applicable
   aux faits (application aux revenus d'une année donnée, aux opérations
   réalisées à compter d'une date, maintien de l'ancien régime pour les
   situations en cours). Le livrable énonce la règle d'application dans le temps
   retenue et sa source ; si elle n'a pas été lue, le point est balisé
   `⚠️ INCERTAIN` (règle 3).
9. **Renvois et textes d'application** : lorsqu'un article renvoie à un décret,
   un arrêté, une annexe ou une définition (« dans les conditions fixées par
   décret »), suivre le renvoi jusqu'à sa source ultime et vérifier que le texte
   d'application est paru et en vigueur. Une analyse qui s'arrête à l'article
   principal est signalée comme incomplète.
10. **Conditions cumulatives ou alternatives** : pour tout régime soumis à
    conditions, relever pour chacune si le texte la lie par « et » ou par
    « ou », puis les seuils, exceptions et exemptions. Le caractère cumulatif ou
    alternatif se lit dans le texte, jamais dans une fiche, un modèle ou une
    habitude de rédaction.

---

## 4. Accès au dépôt de modèles et au corpus

Dépôt : `ydecreton-a11y/eca-expertise-templates` (public).

**Méthode** : cloner le dépôt (copie légère, une seule fois par session), puis
**rechercher** le document pertinent par type d'acte, par titre et par
mots-clés — ne jamais se fier à un chemin écrit dans un skill. Lister le contenu
réel du dossier concerné avant de choisir.

```
Accès : clone de la session (dépôt rattaché) ; à défaut, clone public.
        Si aucun accès : le dire, demander le fichier à Yoann.
Recherche : lister les dossiers, puis filtrer par nom de fichier et par contenu
        (extraction texte des .docx/.pdf ; reconnaissance de texte si PDF scanné ;
        conversion préalable des .doc).
```

Règles d'usage :
- Pour toute rédaction d'acte, partir **par défaut** d'un modèle du dépôt (règle
  permanente de Yoann, sauf ordre contraire exprès).
- Les fichiers du dépôt issus de dossiers réels sont des **précédents**, pas
  des modèles neutres : n'en reprendre ni nom, ni chiffre, ni donnée d'un autre
  client (erreur type relevée : article au nom d'un tiers resté par copier-coller).
- Avant usage, vérifier toutes les références légales du modèle (règle
  permanente) : signaler tout écart et proposer la clause corrigée.
- Si une ressource attendue manque : le signaler dans le livrable
  (« Ressource absente : [objet] ») et poursuivre par sources primaires.

### 4 bis. Corpus documentaire — base secondaire de toute réponse, **évolutive**

Le dépôt contient, outre les modèles d'actes, des documents de doctrine, de
formation et de référence que Yoann **enrichit en continu** (tous formats). Ce
corpus est la base documentaire secondaire de **toute** demande juridique ou
fiscale. Il ne se limite jamais à une liste figée : ce qui compte est ce qui se
trouve dans le dépôt **le jour de la demande**.

**Process obligatoire, à chaque demande :**

1. **Inventaire du jour** — lister **tous** les fichiers du dépôt (hors `.git`),
   quel que soit leur dossier ou leur nom, avec format, taille, nombre de pages
   ou de mots et sommaire (titres, première page). Un document ajouté la veille
   est traité comme les autres ; aucun document n'est écarté parce qu'il ne
   figure pas dans le tableau ci-dessous.
2. **Extraction intégrale** — extraire le texte complet de chaque document :
   .docx (paragraphes, tableaux, notes, commentaires, passages surlignés),
   .pdf (texte ; reconnaissance de texte si scanné ou si des pages sont des
   images), .md / .txt, .xlsx / .csv (toutes les feuilles), .doc et .pptx après
   conversion, images par lecture visuelle. Signaler tout fichier illisible.
   Pour un .docx, relever aussi la numérotation automatique (articles,
   paragraphes, listes) en lisant le document tel qu'il s'affiche : le texte
   brut ne la contient pas, et les renvois entre articles en dépendent.
3. **Recherche plein texte sur 100 % du corpus** — chercher les notions de la
   demande (termes juridiques, synonymes, articles, régimes, noms d'opérations)
   dans le texte **complet** de chaque document, pas seulement dans les titres.
4. **Lecture intégrale du verbatim** — pour chaque document qui traite du sujet :
   lire **100 % de son texte**, mot à mot, et non un résumé, des extraits ou les
   seuls passages trouvés par la recherche. Pour un ouvrage en plusieurs
   parties : lire intégralement chaque partie pertinente, son sommaire et les
   annexes auxquelles elle renvoie. Si le volume dépasse ce qui tient en une
   lecture, lire par passes successives jusqu'à la fin, en relevant les passages
   utiles avec leur page ou leur section. Contrôle : mots lus = mots extraits ;
   sinon, le signaler (§ 3.6) avant tout livrable.
5. **Exploitation** — en tirer l'analyse, les pièges, les cas pratiques, les
   décisions et références citées ; vérifier chacune à la source primaire avant
   de la reprendre (§ 3).
6. **Traçabilité** — indiquer dans la réponse : « Corpus consulté : [documents],
   lus intégralement » ; ou « Recherche plein texte sur l'ensemble du corpus :
   aucun document ne traite de [sujet] ». Ne jamais affirmer avoir lu un document
   qui ne l'a pas été en entier.

**Repères au 23/10/2026 — exemples, liste non limitative** (le corpus réel est
celui de l'inventaire du jour) :

| Document (titre) | Contenu | Sujets typiques |
|---|---|---|
| Dossier **DUTREIL 2026** (document maître, checklists, index des sources, note Cass. com. 28/05/2026 n° 25-12.612, inédit, rendu en matière d'ISF, sans seuil chiffré ; à compléter par Cass. com. 04/11/2026 n° 25-17.110, publié, sur 787 B : prépondérance appréciée au jour du fait générateur, par faisceau d'indices) | Régime Dutreil après la LF 2026 | Transmission à titre gratuit, holding animatrice, trésorerie excédentaire |
| **Actualités juridiques et fiscales 2026 — gestion de patrimoine** (Royal Formation, Henry Royal) | Fiches LF et LFSS 2026, jurisprudence du 1er semestre 2026 | Toute question patrimoniale ou fiscale récente |
| **Démembrement de l'immobilier d'entreprise** (11 parties, juillet 2023) | Acquisition démembrée, valorisation, cession d'usufruit, sécurisation, cas pratiques | Immeuble professionnel démembré, OBO, SCI à l'IS |
| **Revue Fiduciaire — L'essentiel du patrimoine privé**, chapitres 5 et 6 | Protection et opérations patrimoniales des mineurs | Donation à un mineur, mineur associé |
| **Modules AUREP** | Supports de formation thématiques | Sujet du module |
| **Résidence fiscale des particuliers 2026** | Domicile fiscal, non-résidents, exit tax | Mobilité internationale |
| **Guide du régime social des locations meublées** (juillet 2026) | Affiliation LMNP / LMP | Cotisations des loueurs en meublé |

Règles :
- **Source secondaire** : tout ce qui en est tiré est vérifié à la source
  primaire avant d'être cité ; le corpus ne remplace jamais Légifrance,
  LibreJustice, Connecteurs juridiques, Casus, Legal Data Hunter ou Pourvoi.
- **Date** : comparer la date du document aux textes en vigueur ; un document
  antérieur à une loi de finances est relu à la lumière de celle-ci.
- **Écart** entre un document et la source primaire : retenir la source primaire
  et signaler l'écart à Yoann, en proposant la correction du document du dépôt.
- **Nouveau document** repéré à l'inventaire : le signaler en une ligne à Yoann
  lors de sa première utilisation (titre, objet) ; s'il constitue une ressource
  durable, proposer de l'ajouter aux repères ci-dessus.
- **Documents clients** du dépôt (actes, consultations nominatives) : servent de
  précédents (§ 4), jamais à reprendre de données d'un autre client.

---

## 5. Pièges datés — alarmes, pas valeurs de calcul

Chaque ligne indique la date et la source de sa dernière vérification. Avant
tout usage chiffré : relire la source dans sa version au fait générateur.
Si la source a changé : corriger, signaler à Yoann, mettre à jour cette liste et
l'index des références (`maintenance-skills`).

| Piège | Ce qu'il faut savoir | Vérifié | Source à relire |
|---|---|---|---|
| Prélèvements sociaux du patrimoine | Les taux de CSG sont **différenciés** selon la nature du revenu (dividendes/PV mobilières ≠ revenus fonciers et PV immobilières). PV immobilières des **non-résidents** (CGI 244 bis A) : retenir le même taux réduit de CSG que pour les résidents, position publiée par l'administration (Service-Public, fiche F2329, mise à jour le 30/06/2026) ; seul le prélèvement de solidarité est dû en cas d'affiliation à un régime obligatoire de l'EEE ou de la Suisse (L. 136-7, I ter). Réserve : le IV de L. 136-8 ne vise que le I, 2° de L. 136-7, et non le I bis ; aucun BOFiP postérieur à la hausse de 2026 ne tranche, et la fiche n'a pas la valeur d'une doctrine opposable. Ne jamais appliquer un taux global unique de mémoire (piège historique : 17,2 % / PFU 30 %). | 21/12/2026 — version en vigueur au 27/06/2026 (loi n° 2026-534, art. 65) | CSS art. L. 136-7 et L. 136-8 (I 2° et IV) + CGI art. 200 A et 235 ter |
| LMNP — réintégration des amortissements | Le prix d'acquisition est minoré des amortissements déduits, **mais** des exceptions existent (résidences étudiants/seniors, établissements médico-sociaux…) **depuis l'origine** : réintégration et exceptions résultent de la LF 2025 (loi n° 2025-127 du 14/02/2025, art. 84 : cessions réalisées à compter du lendemain de sa promulgation). La LF 2026 (art. 47) a étendu la réintégration aux amortissements déduits des revenus fonciers (CGI art. 31, I, 1°, i et j). | 21/12/2026 — versions au 16/02/2025 et au 21/02/2026 | CGI art. 150 VB III, version à la date de cession |
| Barème usufruit / nue-propriété | Lire la tranche « moins de N ans révolus » ; erreur fréquente d'une tranche (58 ans → NP 50 %, pas 60 %). | 21/12/2026 | CGI art. 669 |
| Droit de partage | Taux réduit réservé aux partages consécutifs à un divorce, une séparation de corps ou une rupture de PACS ; un changement de régime matrimonial relève du taux normal. | 21/12/2026 | CGI art. 746 |
| Information des salariés (cession titres / fonds) | Champ indexé sur l'absence d'obligation de CSE « attributions élargies » ; délai d'un mois ; amende civile réduite. | 21/12/2026 — loi n° 2026-403 | C. com. art. L. 23-10-1 et L. 141-23 |
| Recodification de la TVA | Les articles TVA du CGI (ex. art. 257 bis) sont abrogés à effet différé au **01/01/2027** par l'ordonnance n° 2025-1247 (transfert au Code des impositions sur les biens et services). Pour tout livrable couvrant une opération à cheval sur 2027 : citer la référence applicable à la date de l'opération, et la nouvelle référence en regard. **257 bis → CIBS L. 211-107 (définition) et L. 211-108 (effets)** : le texte ne parle plus d'« universalité » mais de « transmission d'une activité économique autonome » ; adapter les clauses des actes signés à compter du 01/01/2027. Numérotation à lire dans la rédaction de l'ordonnance n° 2026-671 du 27/07/2026 : une table de concordance antérieure à cette date peut être fausse. | 21/12/2026 — CGI 257 bis, CIBS L. 211-107 et L. 211-108 lus | Ordonnances n° 2025-1247 du 17/12/2025 et n° 2026-671 du 27/07/2026 ; statut de l'article cité à la date de l'opération |
| Délais de réclamation fiscale | R*196-1 LPF modifié par le décret n° 2026-692 du 27/07/2026 (en vigueur au 30/07/2026), qui **supprime les délais spéciaux** expirant le 31 décembre de l'année suivante (nouvel avis d'imposition, retenues à la source, cotisations établies à tort ou en double emploi) ; la définition de l'« événement » (c) n'a pas changé ; après une procédure de reprise, le contribuable dispose d'un délai **égal à celui de l'administration** (R*196-3). | 21/12/2026 | LPF R*196-1 et R*196-3 |
| Pacte Dutreil | Régime modifié par la LF 2026 (art. 8) : lire 787 B dans la version à la date de transmission (biens exclus, détention indirecte, durées). Donation avec réserve d'usufruit : droits de vote de l'usufruitier **statutairement limités à l'affectation des bénéfices**. Le BOFiP a été mis à jour le **10/08/2026** : biens dits somptuaires exclus et engagement individuel porté de quatre à six ans, pour les transmissions à compter du 21/02/2026. Une note fondée sur la version du 30/05/2024 est dépassée. | 21/12/2026 — ACTU-2026-00114 lue ; BOI-ENR-DMTG-10-20-40-10 lu aux § 1 à 190 et 300 | CGI art. 787 B et 787 C ; BOI-ENR-DMTG-10-20-40-10 à 40, version à la date de transmission ; dossier Dutreil 2026 du dépôt |
| Cession de titres à prépondérance immobilière : **forme à peine de nullité** | Depuis le **27/06/2026**, la cession de parts **ou d'actions** d'une personne morale à prépondérance immobilière (CGI art. 726, I, 2°) est nulle si elle n'est pas constatée par acte authentique, acte contresigné par avocat ou, dans les seuls cas où il y est légalement habilité, acte rédigé par un expert-comptable. Réponse ministérielle du 08/12/2026 : cessions à titre onéreux **et gratuit** ; ni transmission universelle de patrimoine, ni transmission à cause de mort. Elle n'est pas opposable au juge. **Habilitation d'ECA à contrôler et à consigner avant chaque acte** : client pour lequel le cabinet assure une mission comptable ou d'accompagnement déclaratif permanente ou habituelle, ou acte directement lié aux travaux comptables confiés, et acte accessoire à la prestation. Doute → notaire ou avocat. INCERTAIN : mission à apprécier chez la société cédée ou chez le cédant. Déductions non jugées : l'apport de tels titres est visé ; un ordre de mouvement seul ne suffit pas. | 21/12/2026 — textes et réponse lus en entier | C. civ. art. 1865-1 (loi n° 2026-534, art. 68) ; ordonnance n° 45-2138, art. 22, 2° ; loi n° 71-1130, art. 59 ; Rép. min. n° 17718, JOAN 08/12/2026, p. 11494 |
| Taxe de 3 % sur les immeubles des entités juridiques | Depuis le **27/06/2026**, le simple **engagement** de communiquer les renseignements n'exonère plus : l'exonération suppose une **déclaration annuelle au plus tard le 15 mai** (immeubles au 1er janvier, associés détenant plus de 1 %). Première échéance déduite du texte : 15/05/2027, y compris pour les SCI et holdings françaises ayant déposé un engagement (aucune disposition transitoire trouvée). Vérifier d'abord les autres exonérations de 990 E. Entité sans établissement stable en France : représentant à désigner, à défaut la société la plus proche de l'immeuble reçoit les actes (990 FA). ⚠️ INCERTAIN — dispense doctrinale des SCI déposant la n° 2072 (BOI-PAT-TPC-20-20) antérieure à la loi : à vérifier avant le 15/05/2027. | 21/12/2026 — loi n° 2026-534, art. 102 | CGI art. 990 D à 990 FA |
| Conservation des pièces fiscales | Le délai passe de six à **dix ans** le 01/01/2027, pour toute pièce dont le délai de conservation expire après cette date, **même déjà établie**. Ne plus conseiller de destruction à six ans, y compris en liquidation. | 21/12/2026 — version au 01/01/2027 lue | LPF art. L. 102 B (loi n° 2026-534, art. 36) |
| Report 150-0 B ter + quotient | Une cour administrative d'appel et deux jugements, dans le même sens, **écartent** le quotient : la plus-value relève du taux spécifique du 2 ter de l'art. 200 A et non du barème de l'art. 197, condition du III de l'art. 163-0 A (CAA Nantes 22/10/2024 n° 24NT00326, pt 15, inédit ; TA Bordeaux 19/12/2024 n° 2301446, pt 8 ; TA Paris 17/12/2025 n° 2413796). Aucune décision favorable au contribuable sur ce report n'a été identifiée : TA Bordeaux 13/11/2025 n° 2304900 et TA Paris 13/02/2025 n° 2212919 portent sur des actions gratuites imposées au barème, ne pas les citer comme contraires. Même raisonnement en appel pour une plus-value professionnelle au taux proportionnel (CAA Marseille 01/10/2026 n° 25MA01712, pts 9 et 10). Restent non jugés sur ce report, à la connaissance du cabinet : la cassation et l'option globale pour le barème (200 A, 2 ter, a, 3°). Présenter la thèse défavorable comme dominante et la thèse favorable comme argumentable, recommander un rescrit, ne jamais écrire « acquis » ni « inapplicable ». | 21/12/2026 — jugements, arrêt et art. 200 A lus | Base Positions ECA + checker ; rechercher toute décision du CE |
| Contribution différentielle (CDHR) | Elle figure à l'**art. 224 CGI** — l'« art. 150-0 F ter » cité dans les anciennes versions des skills **n'existe pas**. Le texte traite spécifiquement les plus-values 150-0 B ter dont le report expire (II 6° et IV A) et les revenus exceptionnels (« quart »). Chiffrer la CDHR dans chaque scénario comparé (cession directe / apport-cession / purge) avant toute conclusion. | 21/12/2026 — version au 21/02/2026 (LF 2026 art. 2) | CGI art. 224 |

---

## 6. Standard de rédaction ECA

### 6.0 Champ d'application — décision de Yoann du 27/10/2026

**Gros actes → standard M&A international (§ 6.1 à 6.12).** Liste non
limitative : lettre d'intention, protocole ou promesse de cession de titres,
garantie d'actif et de passif, acte définitif de cession de titres, compromis
et acte définitif de cession de fonds de commerce, traité de fusion, traité
d'apport partiel d'actif, traité d'apport, et tout acte de transaction ou de
restructuration de même envergure.

**Actes de la vie sociale → pas de standard M&A.** PV d'assemblée, actes
unanimes, décisions d'associé unique, statuts et statuts mis à jour, rapports
de gérance ou de présidence, procurations et pouvoirs pour formalités : partir
des **modèles du dépôt GitHub** (PV d'AGE de SARL : précédent « Glanworth » ;
procuration : précédent « CELEFI ») et des précédents validés, qui montrent ce
que Yoann attend ; la présentation validée (REGLES-ET-NOTES.md § 5.1 et
« Forme des PV et décisions ») est conservée, le texte est rédigé librement
(liberté de rédaction, registre § 5, 02/12/2026). Si le modèle est
insuffisant ou erroné, le compléter ou le corriger de sa propre initiative,
avec l'exigence d'un avocat senior en droit des affaires
(mentions obligatoires, majorités, renonciations, références exactes), sans
l'habiller au standard M&A : pas d'article de définitions, pas de règles
d'interprétation, pas de clauses de style, pas d'annexe « Points de
vigilance » dans l'acte. Les points de vigilance vont dans le message de
remise à Yoann ; pas de note interne jointe aux actes, sauf demande (règle du
16/12/2026). Détail : `redaction-acte`, Étape 6.

Restent applicables à **tous** les actes : délais qualifiés (§ 6.3), aucune
mention de tiers (§ 6.11), relecture profonde (§ 6.12), vérification des
références (§ 3). Les délais et les mentions de tiers font en outre l'objet
d'un contrôle mécanique en fin de livrable (§ 9, point 0), qui ne dispense
pas de la relecture.

En cas de doute sur la catégorie d'un acte : demander à Yoann.

### 6.1 à 6.12 — Standard M&A (gros actes)

Rappel de Yoann : les gros actes sont rédigés au **standard M&A
international**, calibré sur le contexte.

1. **Article 1 — Définitions et interprétation** : termes définis en majuscules ;
   règles d'interprétation (titres non interprétatifs, singulier/pluriel,
   référence à un texte = version en vigueur, « notamment » non limitatif,
   primauté du corps sur les annexes, computation des délais).
2. **Structure** : articles et sous-articles numérotés, paragraphes en bloc
   justifié, renvois internes vérifiés.
3. **Délais** : jamais « X jours » nu — préciser jours calendaires / ouvrés /
   ouvrables, ou renvoyer au terme défini « Jour Ouvré ». Préciser le point de
   départ et le mode de notification.
4. **Déclarations et garanties** structurées par rubrique (titre, capacité,
   situation de la société, comptes, litiges, conformité sociale et fiscale,
   contrats significatifs, PI, assurances, absence de changement significatif)
   avec mécanisme d'indemnisation (franchise, seuil, plafond, durée) dès que
   des garanties sont données.
5. **Procédure** : notifications (forme, adresses, date de réception), règlement
   des différends (négociation, médiation, juridiction ou arbitrage), droit
   applicable.
6. **Clauses de style** : intégralité, divisibilité, absence de renonciation,
   frais, cession du contrat, exemplaires et signature électronique.
7. **Annexe finale « Points de vigilance ECA »** (non contractuelle) pour tout
   point restant à vérifier, plutôt que de le noyer dans le corps de l'acte.
8. **Niveau de détail** calibré sur le risque réel, poussé par défaut vers une
   version complète plutôt que minimale.
9. **Option la plus sécurisante d'emblée** : mécanismes en cascade, solutions
   de repli, sans attendre que Yoann le demande.
10. **Répercussions** : toute modification d'une clause est propagée dans le
    reste du document (ex. formule de prix, ou cession prévue par le seul
    pacte → l'art. 1843-4, II C. civ. ne joue pas de plein droit → la clause
    d'expertise stipule elle-même la désignation du tiers, son remplaçant et
    la désignation par le juge à défaut d'accord ; détail : `pacte-associes`).
11. **Aucune mention** d'un modèle, d'un auteur tiers ou d'un précédent client
    dans un livrable transmis (texte, commentaires, métadonnées). Yoann est le
    rédacteur. Pas d'appréciation de « friction » dans les commentaires.
12. **Relecture profonde** avant transmission ; signaler soi-même les failles et
    formulations excessives, y compris dans les instructions de Yoann.

---

## 7. Garde-fous

### 7.1 Pièce pseudonymisée
Si la pièce contient des marqueurs `[PERSONNE_1]`, `[SOCIETE_1]`, `[X_1]`,
`{{VARIABLE}}` : appliquer `pieces-pseudonymisees`, et **n'interroger aucun
connecteur nominatif** (Radar, Juriacte, Pennylane, Microsoft 365, Granola, recherche web)
avec un élément susceptible de ré-identifier une personne ou une société.

### 7.2 Confidentialité
Ne pas copier de données client dans un outil tiers non nécessaire, ni dans le
dépôt (public). Pennylane et Microsoft 365 en lecture ; aucune écriture, aucun
envoi sans accord exprès.

### 7.3 Périmètre d'intervention
Si la demande émane d'un prospect ou d'un tiers non client du cabinet (proche,
association, demande relayée), le signaler en une ligne et rappeler l'intérêt
d'une lettre de mission ou d'un devis avant un livrable engageant. Ne pas
rédiger d'actes réservés au notaire (donation, contrat de mariage, partage
portant sur un immeuble) : préparer la note ou le projet de clauses pour le
notaire.

---

## 8. Charte et méthode Word ECA

- **Jamais de document Word construit de zéro** quand un gabarit existe :
  récupérer le gabarit du dépôt (actes : gabarit société / SCI ; courriers et
  consultations : « courrier ECA » et précédents du dossier Consultations),
  dépaqueter, injecter le corps XML avec les styles natifs, rempaqueter.
- **Couleurs (décision de Yoann, en vigueur)** : corps de texte **noir** pour
  tous les livrables ; titres et titres d'articles des **actes** en **noir gras**
  (le rouge charte est réservé aux courriers et consultations) ; bleu-gris
  #495864 pour le seul bloc destinataire des courriers ; signature des
  courriers en noir, centrée (16/12/2026, confirmé le 21/12/2026).
- Police Raleway sur 100 % des runs ; contrôle par inspection du XML (l'aperçu
  de rendu n'a pas la police et ne prouve rien). Exception : les actes de la vie
  sociale repris dans la forme d'un précédent (PV « Glanworth », procuration
  « CELEFI », § 6.0) conservent la police et la présentation du précédent.
- Lieu de signature : à demander s'il n'est pas précisé.
- Signature : YD + expert-comptable signataire du dossier.

---

## 9. Fin de livrable — toujours

**Ordre** : rédaction → relecture adverse (ci-dessous, livrables concernés) →
suites données à la relecture → points 0 et 1 sur la version finale → points 2
à 4 → remise. Les points 0 et 1 passent toujours après la dernière
modification : une rédaction de remplacement ou un argument issu de la
relecture adverse est donc contrôlé comme le reste.

**Règles de sortie** (décision de Yoann du 20/11/2026) : avant la remise,
confronter le livrable final au fichier REGLES-ET-NOTES.md lu à l'étape 0 du
§ 1 (règles de sortie, forme des actes et des mails) ; tout écart est corrigé
ou justifié en une ligne. Toute nouvelle règle, note ou avis que Yoann donne
pendant le travail est ajouté à ce fichier (section concernée, daté, sans
aucune donnée client : le dépôt est public), par une demande de fusion que
Claude fusionne lui-même.

**Relecture adverse en sous-agent** (décision de Yoann du 16/11/2026) :
- **Livrables concernés** : tout livrable écrit destiné à être remis (fichier
  ou texte rédigé : consultation, analyse, rapport, chiffrage, évaluation,
  acte, défense) produit par `consultation-juridique`, `analyse-contrat`,
  `strategie-patrimoniale`, `calcul-plus-value`, `calcul-ifi`,
  `sci-patrimoniale`, `remuneration-dirigeant`, `professions-liberales`,
  `flux-internationaux`, `evaluation-titres-fonds`,
  `holding-apport`, `restructurations`, `dissolution-liquidation-tup`,
  `due-diligence-juridique`, `lettre-intention`, `protocole-cession`, `gap`,
  `acte-definitif-titres`, `cession-fonds`, `pacte-associes`,
  `contentieux-fiscal`.
- **Exclus** : les réponses conversationnelles, sauf demande expresse de Yoann
  (/devil, « relecture adverse ») ; `veille-juridique`,
  `note-information-client`, `rdv-client`, `redaction-acte`, `juridique-annuel` et les
  skills d'outillage. Pour eux, `avocat-adverse` reste disponible à la
  demande, en fil unique.
- **Seul sous-agent du livrable** : recherche, analyse, rédaction et contrôle
  des références restent en fil unique. Le sous-agent est lancé
  automatiquement, sans le proposer ni attendre de validation.
- **Ce qu'il reçoit** : le livrable complet et les faits utiles du dossier
  (jamais un résumé), le camp défendu, et la mission d'appliquer le skill
  `avocat-adverse` (erreurs, risques, meilleure solution). Instructions
  brèves, contenu complet.
- **Lecture seule** : il ne modifie ni le livrable ni aucun fichier et
  n'écrit dans aucun connecteur (Notion, messagerie, dépôt) ; il rend sa
  relecture au fil principal.
- **Budget** : une dizaine d'appels d'outils, plafond et non objectif ;
  priorité aux vérifications dont dépend une attaque 🔴 ou une solution
  alternative.
- **Suites** : le fil principal présente à Yoann, avec le livrable, la
  synthèse de la relecture (attaques 🔴 et 🟠, meilleure solution s'il en
  existe une). Il corrige lui-même les seules anomalies de forme (délai non
  qualifié, renvoi faux, coquille) en le signalant ; tout changement de fond
  ou de solution est soumis à Yoann, qui tranche. Toute modification
  ultérieure relance les points 0 et 1 sur les passages modifiés.
- **Portée de la relecture** : une attaque du sous-agent est un point à
  vérifier, pas une règle ni une vérité acquise. Le fil principal la contrôle
  à la source, la retient ou l'écarte en une ligne motivée.
- **Sous-agent indisponible** : le dire en une ligne et faire la relecture
  adverse dans le fil principal, en le signalant.


0. **Contrôleur de livrable** (bloquant), pour tout livrable remis sous forme
   de fichier (.docx, .md, .txt) : acte, consultation, note, courrier.
   - **Accès** : dans le clone du dépôt (§ 4), retrouver le script
     `controle_livrable.py` et sa configuration par leur nom, sans se fier à
     un chemin ; les exécuter avec Python 3 sur le fichier final, après la
     dernière modification et avant la remise.
   - **Acte de la vie sociale repris d'un modèle du dépôt** (PV, décisions,
     procuration, § 6.0) : lancer le contrôleur avec l'option `--modele`
     suivie du fichier du modèle utilisé. Le modèle donne la trame et la
     présentation, pas un texte intangible : chaque écart signalé (mots
     retirés ou ajoutés hors données du dossier, paragraphe supprimé ou
     ajouté) doit être voulu, c'est-à-dire une clause non pertinente écartée
     ou un modèle complété ou corrigé (§ 6.0), et se justifie alors en une
     ligne auprès de Yoann ; un écart involontaire (reformulation, oubli) est
     corrigé. Chaque donnée du précédent restée dans le livrable (nom,
     adresse, numéro, montant) est vérifiée. Aucune alerte du contrôleur ne
     justifie d'ajouter à un acte de la vie sociale un article de
     définitions ou un autre élément du standard M&A.
   - **Anomalie bloquante** (délai non qualifié, mention d'un tiers ou d'un
     précédent client, champ non rempli, suivi des modifications,
     commentaire, texte masqué, discordance chiffres / lettres, numérotation
     d'articles discontinue, renvoi vers un article inexistant) : corriger,
     puis relancer jusqu'à zéro. Un projet circulant expressément comme tel
     peut conserver des champs à remplir : Yoann décide, et la remise le
     mentionne.
   - **« À vérifier »** : examiner chaque point et dire en une ligne ce qui
     en a été fait (corrigé, maintenu et pourquoi).
   - **Inventaire des références** (module B) : le transmettre au checker
     (point 1), qui le recoupe avec sa propre extraction ; toute référence de
     l'inventaire absente du rapport du checker est vérifiée.
   - **Rapport** : présenté à Yoann avec le livrable (verdict, nombre
     d'anomalies par gravité, corrections faites).
   - **Si le contrôleur ne peut pas s'exécuter** (dépôt inaccessible, pas
     d'environnement Python, code de sortie 1) : le dire en une ligne, faire
     les contrôles à la main (délais, mentions de tiers, champs et
     propriétés du fichier, montants, numérotation et renvois, fidélité au
     modèle) et ne jamais présenter le livrable comme contrôlé par l'outil.
   - **Module H — règles de forme ECA** (16/12/2026) : il contrôle les règles
     du second cerveau vérifiables mécaniquement (puces, tirets tapés, saut de
     page avant la première résolution, lignes vides, « 1er », « 39,4 »,
     « LJ/YD », « anciennement », espaces insécables). Toute règle de forme
     nouvelle et mécanique que Yoann donne y est ajoutée.
   - **Limites** : contrôle de forme, mécanique ; il ne vérifie ni le fond ni
     l'exactitude des références, et ne remplace ni le checker ni la relecture
     (§ 6.12). Un délai reproduit d'un texte légal hors guillemets peut être
     signalé à tort : ne jamais réécrire une citation de texte pour lever
     l'alerte.
1. `legal-hallucination-checker` sur 100 % des références (bloquant).
2. `positions-eca` : proposer les positions nouvellement tranchées (max. 3).
3. Relecture adverse : synthèse présentée avec le livrable (voir ci-dessus) ;
   pour un livrable exclu, seulement à la demande de Yoann.
4. Si le dossier génère une échéance (délai de recours, engagement Dutreil,
   opposition, déclaration annuelle de suivi) : la signaler en fin de livrable
   sous « Échéances ».

---

## 10. Calibrage selon le modèle — constat daté du 21/12/2026 (Opus 5.6)

Source : guide de rédaction des consignes publié par Anthropic pour Opus 5.6.
À relire à chaque changement de modèle ; ces réglages complètent les règles
ECA et ne les assouplissent jamais.

1. **Complétude** (consultation, analyse de contrat, due diligence, défense
   fiscale, gros actes) : le modèle est plus concis, au risque d'omettre. Ne se
   fixer aucune cible de longueur ; phrases serrées, mais aucun point écarté
   pour faire court. Tout élément trouvé en recherche et utile à la décision
   figure dans le livrable ou dans le message de remise. Ne vise pas les
   formats bornés (note client, post, mail).
2. **Recherche ciblée** : requêtes étroites, sorties courtes, élargissement
   seulement si la première lecture échoue. L'économie porte sur le repérage,
   jamais sur la lecture intégrale d'un document retenu (§ 3.6 et § 4 bis),
   ni sur le contrôle de 100 % des références.
3. **Calculs** : poser le calcul étape par étape ou par script avant d'énoncer
   un chiffre, même quand seul le résultat est demandé.
4. **Arrêts obligatoires** : plan à valider (§ 1), camp inconnu, lecture
   partielle d'une pièce, donnée critique manquante, position ECA contraire au
   texte en vigueur, contrôle des références en échec, changement de fond issu
   de la relecture adverse, envoi ou écriture chez un tiers, point de contrôle
   ou question imposés par un skill ou par le registre. Pour le reste, terminer
   le travail et signaler les points secondaires à la remise.
5. **Longueur maximale imposée** : viser environ 70 % du plafond, sans
   supprimer une réserve ni un délai pour tenir.
6. **Annonce** : dire en une ou deux phrases ce qui va être fait avant le
   premier appel d'outil, puis une ligne à chaque nouvelle étape importante.
