---
name: "socle-eca"
description: "Socle commun de tous les skills ECA EXPERTISE, à charger avec tout skill métier avant de travailler : ouverture de dossier, connecteurs, vérification, pièges datés, standard M&A des gros actes, corpus, charte Word, garde-fous, contrôle de livrable avant remise."
---

# Socle ECA EXPERTISE

Règles communes à tous les skills ECA : quoi respecter, où chercher. L'ordre et
la profondeur du travail se règlent sur le dossier. Un taux, un seuil, un délai
ou une décision ne se reprend jamais d'un skill sans relecture à la source : les
pièges (§ 5) et les mentions « vérifié JJ/MM/AAAA » sont des alarmes datées.

## 1. Ouverture de dossier

**À chaque livrable** : lire en entier `00_Second_Cerveau/REGLES-ET-NOTES.md`
dans le clone du dépôt (§ 4), puis le fichier du même dossier qu'il désigne pour
l'acte en cause ; dans un fil long, les relire juste avant de rédiger (second
cerveau § 1). Il prime sur les habitudes de rédaction et cède devant les
textes en vigueur. Clone impossible : lire ces fichiers en ligne (dépôt public) ; à
défaut, le dire, et ne pas mettre un acte en forme de mémoire.

**Client, société ou personne nommés** :

| Source | Ce qu'on y prend |
|---|---|
| Fiche mémoire `/areas/<dossier>.md`, `/people/…` | État du dossier : source la plus fiable, lue en entier |
| Conversations passées | Recherche sur le nom exact |
| Granola, Microsoft 365 | Dernier rendez-vous, échanges et pièces, si le dossier est actif |
| Juriacte (société du cabinet), puis Radar (registre public) | Capital, répartition et démembrement, associés, dirigeants ; siège par la fiche dossier. Tout écart entre les deux est signalé avant un acte. Juriacte est décompté du forfait : pages courtes, fiches utiles |
| Pennylane | Balance, capitaux propres, comptes courants, résultat, si un chiffre conditionne la réponse |

**Toute demande de fond, nommée ou non** :
- positions du cabinet (`positions-eca`) ;
- base Notion « Veille Juridique ECA » (§ 2) : plusieurs requêtes, synonymes
  compris ; l'extrait repère, la fiche utile se lit en entier (sinon le
  signaler). Source secondaire : référence relue à la source primaire, fiche
  ancienne confrontée aux textes postérieurs. Trois à cinq fiches au plus
  mentionnées dans le livrable ;
- corpus du dépôt (§ 4 bis).

Annoncer en une ligne « Suite du dossier X — [dernier état] » ou « Nouveau
dossier » ; un dossier engagé ne repart jamais de zéro. Pièce pseudonymisée :
§ 7.1 avant toute recherche nominative. Plan à valider et dispenses : second
cerveau § 1.

## 2. Connecteurs

La syntaxe d'appel se lit dans le schéma de l'outil. Outil indisponible : passer
au suivant, sans baisser le niveau de contrôle.

| Besoin | D'abord | Recoupement |
|---|---|---|
| Article de code, loi, décret, JO | Légifrance | LibreJustice, Connecteurs juridiques, Casus |
| Article **à une date donnée** (fait générateur) | LibreJustice | Connecteurs juridiques (avec le texte modificateur), Légifrance |
| Décrets attendus, travaux préparatoires ; recensement de tout ce qui cite un article ou une expression | Connecteurs juridiques | Légifrance ; LibreJustice (filtre par article cité) |
| BOFiP en vigueur, **à une date** (L. 80 A LPF), ou comparaison de versions | Connecteurs juridiques | BOFiP en ligne, LibreJustice ; Legal Data Hunter, Casus (version en vigueur) |
| Jurisprudence fiscale (CE, CAA, TA) | Connecteurs juridiques depuis 2021 (conclusions du rapporteur public) ; Légifrance avant | LibreJustice, Legal Data Hunter, Casus |
| Jurisprudence judiciaire | Pourvoi (portée, parcours procédural) | Connecteurs juridiques (Judilibre, rapport, avis), LibreJustice, Légifrance |
| Droit de l'Union, CJUE, TVA, mère-fille | OpenEU | Connecteurs juridiques (versions consolidées), Pourvoi, LibreJustice |
| Droit étranger | Legal Data Hunter | — |
| Conventions fiscales | Connecteurs juridiques (Modèle et doctrine OCDE compris), puis texte officiel | Casus |
| Réponses ministérielles, avis du CADF, BOSS, guide DGFiP d'évaluation, PCG et ANC, normes des CAC | Connecteurs juridiques | BOSS en ligne, dépôt ; Casus (réponses ministérielles) |
| Question ouverte à défricher ; contrôle des références d'un texte | LibreJustice, Connecteurs juridiques | Source primaire de chaque référence |
| Conventions collectives | Légifrance | Connecteurs juridiques |
| Société : du cabinet / toute autre | Juriacte / Radar | Radar / data.gouv |
| Valeurs immobilières (DVF) | data.gouv | — |
| Comptes ; rendez-vous ; mails et pièces ; positions, veille, consultations | Pennylane ; Granola ; Microsoft 365 ; Notion | — |

**Notion** : Positions ECA `6dc1e530-7996-4a62-b5b6-b378b4c8f204` ; Veille
juridique ECA `f201a44e-556f-4420-8f61-eec1f8cb2d5a` (ne pas confondre les
deux) ; Consultations `cadd1870-11e1-4dfa-9298-7d5c5977f564` ; Clients
`9f595806` (à compléter par une recherche).

**Limites constatées**
- **Casus** : « absent du corpus » ne vaut pas « inexistant » (retard
  d'intégration daté dans chaque réponse) ; « indéterminée à la date » interdit
  de conclure ; BOFiP en une seule version ; droit de l'Union non consolidé ;
  conventions issues d'une reconnaissance optique. **En dernier recours**, quota
  mensuel limité (second cerveau § 2) : point nécessaire introuvable ailleurs ou
  point décisif à recouper, références groupées en un appel.
- **Connecteurs juridiques** : ni droit étranger ni CEDH ; recherche forte sur une
  expression exacte, faible sur une question large ; comparer deux versions du
  BOFiP donne les paragraphes changés, pas l'effet (lire les deux, contrôler les
  actualités liées et les documents éclatés). Il restitue Légifrance, Judilibre
  et le BOFiP : il écarte une erreur de restitution, pas d'interprétation.

**Recoupement** (21/12/2026) : tout est lu une fois à la source ; le second
contrôle est réservé aux **points décisifs** : ce qui commande la conclusion,
taux, seuil, délai, sanction, condition de validité, décision invoquée comme
autorité, texte de moins de douze mois. Texte : version à la date utile sur deux
connecteurs, texte modificateur identifié. Sens d'un texte : une source d'une
autre nature. Décision : texte intégral, sort procédural, décisions
postérieures. Divergence : la source officielle datée prévaut, l'écart est
signalé.

## 3. Règles de vérification

1. Toute référence citée est lue à la source avant citation, articles « connus »
   compris, puis contrôlée en fin de livrable (`legal-hallucination-checker`).
2. Version applicable : celle du fait générateur, pas seulement d'aujourd'hui.
3. Trois niveaux toujours distingués : certitude textuelle, position doctrinale
   ou jurisprudentielle, incertitude (`⚠️ INCERTAIN — [point] : [raison]. À
   vérifier via [source].`).
4. Une position de Yoann ou la réponse d'un outil localise une référence ; elle
   ne la prouve pas. La lire dans son texte avant de l'intégrer.
5. « Non trouvé » ne vaut pas « inexistant » : conclure après échec sur tous les
   outils compétents.
6. Lecture tronquée d'une pièce ou d'un document : la signaler avant tout
   livrable.
7. Délai, durée d'engagement ou taux sans source vérifiée : s'arrêter et le
   dire, ne jamais estimer.
8. Application dans le temps : lire dans la loi ou le décret modificateur
   l'article d'entrée en vigueur et les dispositions transitoires ; énoncer la
   règle retenue et sa source. Non lue : baliser `⚠️ INCERTAIN`.
9. Renvois : suivre un renvoi (décret, arrêté, annexe, définition) jusqu'à sa
   source ultime et vérifier que le texte d'application est paru. Sinon,
   l'analyse est signalée incomplète.
10. Conditions cumulatives ou alternatives, seuils, exceptions : lus dans le
    texte, jamais dans une fiche ou un modèle.

## 4. Dépôt de modèles

`ydecreton-a11y/eca-expertise-templates` (public) : cloner une fois par session ;
à défaut d'accès, le dire et demander le fichier. Choisir par `INDEX-MODELES.md`
et par recherche sur le nom, jamais par un chemin écrit dans un skill.

- Rédaction d'acte : partir d'un modèle du dépôt, sauf ordre contraire.
- **Matrices et actes du service** (SharePoint juridique) : seconde source, pour
  recenser les pièces et les usages. Leur niveau ne suffit pas (second cerveau § 5) :
  jamais une base de rédaction, rien n'en est copié dans le dépôt.
- Les actes issus de dossiers réels sont des **précédents** : n'en reprendre ni
  nom, ni chiffre, ni donnée d'un autre client.
- Vérifier toutes les références légales du modèle ; signaler l'écart avec la
  clause corrigée.
- **Fichiers `references/` des skills** : les lire dans le clone
  (`skills-user/<skill>/references/`), toujours à jour ; la copie installée ne sert
  que si le dépôt est inaccessible.
- Ressource attendue absente : « Ressource absente : [objet] », puis sources
  primaires.

### 4 bis. Corpus documentaire

Base secondaire de toute question juridique ou fiscale, enrichie en continu :
le script cherche dans **100 % du texte de tous les fichiers du jour**.

```
python3 skills-user/socle-eca/outils/corpus.py chercher "terme|synonyme" "autre notion"
python3 skills-user/socle-eca/outils/corpus.py lire "nom du fichier" --page 1
```

- Un document retenu se lit **en entier**, page après page, notes et annexes
  comprises (`--numerote` affiche la numérotation automatique des articles,
  `--ocr` lit un scan). Lecture incomplète : la signaler (§ 3.6).
- Le script liste les fichiers sans texte : ouvrir ceux dont le titre touche la
  demande.
- Tout ce qui en est tiré est vérifié à la source primaire ; un document
  antérieur à une loi de finances est relu à sa lumière. Écart : la source
  primaire prévaut, proposer la correction du document.
- Dire en une ligne ce qui a été lu : « Corpus : [documents], lus en entier » ou
  « Corpus : aucun document sur [sujet] ».
- Fonds les plus utiles : Dutreil 2026, actualités 2026 (Royal Formation),
  démembrement de l'immobilier d'entreprise (11 parties, 2023), Revue Fiduciaire
  (mineurs), modules AUREP, résidence fiscale 2026, régime social des locations
  meublées (07/2026), évaluation (Mémento scanné, guide DGFiP).

## 5. Pièges datés : alarmes

Le dossier touche un de ces sujets : lire la rubrique correspondante de
`references/pieges-dates.md`, puis la source dans sa version au fait générateur.

- **Prélèvements sociaux du patrimoine** : CSG différenciée selon le revenu ;
  jamais de taux global (17,2 % ou 30 %) de mémoire ; non-résidents à part.
- **LMNP** : amortissement plafonné (LF 2027), dès l'exercice clos le 31/12/2026 ;
  report supprimé ensuite ; réintégration dans la plus-value ; remploi en 2027.
- **Dons de sommes d'argent** : régime propre à 2027 (exonération relevée, taux de 6 %) ;
  pas de nouvel abattement de 100 000 €.
- **Cession à un salarié ou crédit-vendeur** : régimes 2027-2029 (« pacte Papin »).
- **Indemnités de rupture ou de révocation** : exonération ramenée à un plafond annuel.
- **Barème de l'article 669** : erreur fréquente d'une tranche d'âge.
- **Droit de partage** : taux réduit réservé au divorce, à la séparation de
  corps et à la rupture de PACS.
- **Information des salariés** avant cession : champ, délai et amende modifiés.
- **TVA au 01/01/2027** : articles du CGI transférés au CIBS (257 bis compris).
- **Délais de réclamation fiscale** : délais spéciaux supprimés au 30/07/2026.
- **Pacte Dutreil** : LF 2026 et BOFiP du 10/08/2026 (biens exclus, six ans).
- **Titres à prépondérance immobilière** : cession nulle sans acte authentique,
  acte d'avocat ou acte d'expert-comptable habilité, depuis le 27/06/2026.
- **Taxe de 3 %** : l'engagement n'exonère plus, déclaration annuelle au 15 mai.
- **Conservation des pièces fiscales** : dix ans à compter du 01/01/2027.
- **Report 150-0 B ter** : quotient écarté par les décisions identifiées, sans
  décision du Conseil d'État ; règles de réinvestissement selon la date de cession
  des titres apportés ; donation après cession : fin du report (apports dès 2027).
- **CDHR** : article 224 CGI (l'« article 150-0 F ter » n'existe pas) ; à
  chiffrer dans chaque scénario ; plafonnement global des niches.

Source modifiée depuis la date indiquée : corriger la rubrique, l'index des
références et le signaler.

## 6. Standard de rédaction

### 6.0 Champ d'application (27/10/2026)

**Gros actes → standard M&A international** (6.1 à 6.12) : lettre d'intention,
protocole ou promesse de cession de titres, GAP, acte définitif de cession de
titres, compromis et acte définitif de cession de fonds, protocole d'investissement, pacte
d'associés, traités de fusion, d'apport partiel d'actif et d'apport, transaction ou
restructuration de même envergure (liste non limitative).

**Conventions durables entre sociétés liées, ou avec un associé ou un dirigeant**
(22/12/2026) → même standard, proportionné à l'enjeu, sans l'appareil d'une cession ni
annexe de vigilance dans l'acte signé : `conventions-intragroupe`.

**Actes de la vie sociale → pas de standard M&A** (PV, actes unanimes, décisions
d'associé unique, statuts, rapports de gérance, procurations) : ni article de
définitions (définitions courtes au fil du texte), ni règles d'interprétation, ni
clauses de style. Exception voulue : statuts, `FORME-ACTES.md` § 7.
Présentation validée (`FORME-ACTES.md`), texte rédigé librement à partir du
modèle, avec l'exigence de fond d'un avocat senior ; points de vigilance dans le
message de remise, aucune note interne sauf demande. Détail : `redaction-acte`,
Étape 6. Doute sur la catégorie : demander.

Valent pour **tous** les actes : 6.3, 6.10, 6.11, 6.12, § 3 et la hauteur de vue du
second cerveau § 5 (effets directs et indirects, repli, contentieux).

### 6.1 à 6.12 Gros actes

1. **Article 1, définitions et interprétation** : `CONTRATS.md` § 2, seule source
   (version complète, courte ou aucune, selon l'acte ; mot pour mot dans un pacte). Entité, Tiers, Titres, Transfert : retenus ou non, terme par terme, selon
   les clauses du dossier, jamais repris ni écartés d'office. Articles du Code
   civil à écarter ou non : tranchés selon le camp, jamais en bloc hors du pacte ; motif en note interne.
2. **Structure** : articles et sous-articles numérotés, une phrase par paragraphe,
   listes (a), (b), renvois automatiques ; niveaux de numéros : `CONTRATS.md` § 1.
3. **Délais** : jamais « jours » seul (calendaires, ouvrés, ouvrables ou terme
   défini) ; point de départ et mode de notification précisés.
4. **Déclarations et garanties** par rubrique (titre, capacité, situation,
   comptes, litiges, social, fiscal, contrats, PI, assurances, absence de
   changement significatif), avec franchise, seuil, plafond et durée.
5. **Procédure** : notifications, règlement des différends, droit applicable.
6. **Clauses de style** : intégralité, divisibilité, non-renonciation, frais,
   cession du contrat, exemplaires, signature électronique.
7. **Note interne « Points de vigilance ECA »**, dans un fichier séparé : jamais dans
   l'acte qui circule ni dans ses annexes (24/12/2026 ; contenu : `CONTRATS.md` § 3).
8. **Niveau de détail** complet par défaut, calibré sur le risque réel.
9. **Option la plus sécurisante d'emblée** : cascades et solutions de repli.
10. **Répercussions** : toute clause modifiée est propagée dans tout l'acte (ex.
    formule de prix, ou cession prévue par le seul pacte : C. civ. 1843-4, II ne
    joue pas de plein droit, la clause d'expertise stipule elle-même la
    désignation du tiers, son remplaçant et le recours au juge ; détail :
    `pacte-associes`).
11. **Aucune mention** d'un modèle, d'un auteur tiers ou d'un précédent client
    (texte, commentaires, métadonnées), ni d'appréciation de « friction ».
12. **Relecture profonde** : signaler soi-même failles et excès, y compris dans
    les instructions de Yoann.

## 7. Garde-fous

### 7.1 Pièce pseudonymisée
Marqueurs `[PERSONNE_1]`, `[SOCIETE_1]`, `[X_1]`, `{{VARIABLE}}` : appliquer
`pieces-pseudonymisees` et n'interroger aucun connecteur nominatif (Radar,
Juriacte, Pennylane, Microsoft 365, Granola, recherche web) avec un élément
pouvant ré-identifier une personne ou une société.

### 7.2 Confidentialité
Aucune donnée client dans le dépôt (public) ni dans un outil tiers non
nécessaire. Pennylane et Microsoft 365 en lecture ; aucune écriture ni envoi sans
accord exprès.

### 7.3 Périmètre d'intervention
Prospect ou tiers non client : le signaler en une ligne et rappeler l'intérêt
d'une lettre de mission avant un livrable engageant. Actes réservés au notaire
(donation, contrat de mariage, partage portant sur un immeuble) : préparer la
note ou le projet de clauses pour lui, ne pas les rédiger.

### 7.4 Choix du camp (cessions, garanties, pactes, contrats, audits)
Rien n'est produit avant que le camp défendu soit connu. Le déduire du dossier : LOI
rédigée pour le repreneur ou due diligence sur la cible → acquéreur ; associé
sortant, dirigeant qui se retire, dossier de présentation de la cible → cédant ;
projet reçu d'un confrère → camp de notre client. Indéterminable : s'arrêter et
poser cette seule question.
- Ouvrir le livrable par « **Posture : PRO [camp]** » ; bascule sur instruction
  seulement, réannoncée.
- Recommander une position, jamais un éventail (« les parties pourraient
  convenir… ») ni une rédaction dite équilibrée. Partir du maximum défendable ; le
  repli est une décision de négociation. La position adverse n'apparaît que pour
  préparer la réplique.
- Limites : une clause agressive et fragile se présente comme telle (« position de
  négociation, non tenable en contentieux ») ; aucune aide à dissimuler un fait
  connu (réticence dolosive, C. civ. art. 1137, al. 2) ; aucune formalité d'ordre
  public omise pour gagner du temps ; ECA expert-comptable de la cible et conseil
  d'une partie : conflit d'intérêts signalé avant de produire, mission cadrée par
  écrit.

## 8. Charte et méthode Word

- Forme : `FORME-ACTES.md` (vie sociale), `CONTRATS.md` § 1 (contrats et gros actes ;
  LOI : présentation propre, sans en-tête ECA ni sommaire),
  « courrier ECA » (courriers et consultations) ; partir du gabarit correspondant,
  dépaqueter, injecter le corps avec les styles natifs, rempaqueter. Jamais de
  document construit de zéro si un gabarit existe.
- Couleurs : corps **noir** partout ; titres des **actes** en noir gras (rouge
  charte réservé aux courriers et consultations) ; bleu-gris #495864 pour le seul
  bloc destinataire ; signature des courriers en noir, centrée.
- Police Raleway sur 100 % des runs, contrôlée dans le XML (l'aperçu ne prouve
  rien), actes de la vie sociale compris, même si le modèle ou le précédent suivi est
  dans une autre police ; corps des actes en 10 pt.
- Courriers : lieu, références et signature selon `FORME-ACTES.md` § 5. Consultations :
  signées YD et l'expert-comptable du dossier ; lieu à demander s'il manque.

## 9. Fin de livrable

Ordre : rédaction, relecture adverse et ses suites, puis points 0 et 1 sur la
**version finale** (relancés après toute modification), puis points 2 à 4.

**Relecture adverse** (décision du 16/11/2026) : lancée d'office, en un seul
sous-agent, sur tout livrable écrit remis (fichier ou texte rédigé) par les
skills d'analyse, de calcul, de cession, de restructuration, de pacte, de convention
intragroupe, d'audit et de contentieux ; par `constitution-societe` et
`operations-capital` quand des intérêts divergent (fondateurs, investisseur,
minoritaire, rachat, accordéon). Exclus, sauf demande : réponses conversationnelles,
`veille-juridique`, `note-information-client`, `rdv-client`, `redaction-acte`,
`juridique-annuel`, skills d'outillage.
- Il reçoit le livrable complet, les faits utiles, le camp défendu et le skill
  `avocat-adverse` ; lecture seule, une dizaine d'appels d'outils au plus.
- Ses attaques sont des points à vérifier : chacune est retenue ou écartée à la
  source, en une ligne. Corriger soi-même la forme ; soumettre à Yoann tout
  changement de fond ou de solution, avec la synthèse 🔴 / 🟠.
- Sous-agent indisponible : le dire et faire la relecture en fil principal.

**0. Contrôleur de livrable** (bloquant) : tout fichier .docx, .md ou .txt remis.
Exécuter `skills-user/socle-eca/outils/controle_livrable.py` sur le fichier final,
avec `--modele` et le modèle suivi s'il y en a un (données du précédent restées dans
l'acte ; ajouter `--fidelite` pour un pacte ou une clause reprise mot pour mot).
- Anomalie bloquante : corriger et relancer jusqu'à zéro. Un projet circulant
  comme tel peut garder des champs vides, si Yoann le décide.
- « À vérifier » : traiter chaque point, signaler ceux qui restent douteux ;
  toute donnée restée du précédent est vérifiée. Ne jamais ajouter d'élément M&A à
  un acte de la vie sociale, ni réécrire une citation de texte, pour lever une
  alerte.
- L'inventaire des références va au checker. Le contrôleur ne juge ni le fond ni
  l'exactitude des références. Verdict présenté avec le livrable ; script
  inexécutable : le dire, contrôler à la main.

**Puis**, dans cet ordre :
- **1.** `legal-hallucination-checker` : 100 % des références (bloquant) ;
- **2.** `positions-eca` : trois positions nouvellement tranchées au plus ;
- **3.** synthèse de la relecture adverse, présentée avec le livrable ;
- **4.** « Échéances » : délai de recours, engagement, opposition, déclaration de
  suivi nés du dossier.

Toute règle ou note nouvelle de Yoann s'écrit dans le second cerveau, datée et
anonyme, par une demande de fusion que Claude fusionne lui-même.

## 10. Réglages du modèle (Opus 5.6, revus le 22/12/2026)

- **Complétude** (consultation, contrat, audit, défense, gros acte) : aucune
  cible de longueur ; phrases serrées, aucun point utile à la décision écarté
  pour faire court. Formats bornés : viser 70 % du plafond, sans supprimer une
  réserve ni un délai.
- **Économie** : elle porte sur le repérage, jamais sur la lecture intégrale d'un
  document retenu ni sur le contrôle des références.
- **Calculs** : posés étape par étape ou par script avant d'énoncer un chiffre.
- **S'arrêter et demander** : plan à valider, camp inconnu, donnée critique
  manquante, pièce lue en partie, position ECA contraire au texte en vigueur,
  référence décisive non vérifiable, changement de fond issu de la relecture,
  envoi ou écriture chez un tiers. Sinon, terminer et signaler à la remise.
