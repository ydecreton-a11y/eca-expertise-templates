# Outils du socle ECA

- `corpus.py` : inventaire, recherche plein texte et lecture intégrale du fonds
  documentaire du dépôt (`socle-eca` § 4 bis ; aide en tête du script).
- `controle_livrable.py` : contrôleur de livrable, décrit ci-dessous.

# Contrôleur de livrable ECA — version 3.2

Contrôle mécanique de forme d'un livrable avant remise (`socle-eca` § 9). Il
repère, il ne certifie pas : ni l'exactitude juridique, ni le contenu des
références (rôle du `legal-hallucination-checker` et de la relecture).

## Fichiers

| Fichier | Rôle |
|---|---|
| `controle_livrable.py` | Le contrôleur. Python 3, bibliothèque standard uniquement. |
| `controle_livrable_config.json` | Termes interdits, auteurs autorisés, résidus, mots du contexte fiscal. Se modifie sans toucher au script. |
| `banc_essai/generer_banc.py` | Banc d'essai : documents fictifs à erreurs connues et leur version propre (nécessite `python-docx`, pour le banc seul). |

## Usage

```
python3 controle_livrable.py LIVRABLE.docx --rapport rapport.md --json rapport.json
python3 controle_livrable.py PV.docx --modele MODELE_DU_DEPOT.docx                 # module G, bilan
python3 controle_livrable.py PACTE.docx --modele MODELE_DU_DEPOT.docx --fidelite   # module G, détail
```

Formats : `.docx`, `.md`, `.txt`. Code de sortie : `2` si une anomalie
bloquante subsiste, `0` sinon, `1` si le contrôle a échoué (ne jamais conclure
à l'absence d'anomalie dans ce cas).

## Modules

| Module | Contrôle | Gravité |
|---|---|---|
| A | Délai en jours non qualifié ; terme défini « Jours Ouvrés / Ouvrables » sans définition | Bloquant (à vérifier dans une citation entre guillemets) |
| B | Inventaire des références (articles, textes, BOI, jurisprudence, réponses ministérielles, taux en contexte fiscal), à transmettre au checker ; renvois internes listés à part | À vérifier |
| C | Auteurs et sources de modèles, outils d'IA, noms de précédents clients — texte, notes, en-têtes, commentaires, métadonnées | Bloquant ou à vérifier selon la configuration |
| D | Champs non remplis, suivi des modifications, commentaires, texte masqué, surlignages, métadonnées hors auteurs autorisés | Bloquant, à vérifier ou information |
| E | Montant ou nombre en chiffres discordant avec sa forme en lettres | Bloquant |
| F | Numérotation des articles (y compris numérotation automatique de Word, tables des matières écartées), sous-numérotation, renvois internes vers un article inexistant, termes définis jamais utilisés ou définis deux fois, expressions en majuscules employées sans définition (10 au plus par document) | Bloquant pour une numérotation saisie discontinue ou un renvoi au-delà du dernier article d'une structure fiable ; à vérifier sinon |
| H | Règles de forme validées par Yoann (second cerveau § 5) : ligne vide entre des puces Word (exception : deux puces longues), tirets ou puces tapés à la main, saut de page avant la première résolution ou décision, phrase d'introduction collée à la première puce, trois lignes vides consécutives, saut de page manuel dans un paragraphe de texte, « 1er » sans exposant, « 39, 4 », « YD/YD », « anciennement », espace ordinaire là où une insécable est attendue (nombre et « % » ou « € », guillemets, « : » d'un intertitre), police autre que Raleway, corps d'un PV ou d'une décision autre que 10 pt, intitulé suivi de son texte sur la même ligne, paragraphe, titre, phrase d'introduction ou liste que Word peut couper en bas de page, ligne de tableau sécable | Dans un acte, bloquant pour l'intitulé et les coupures (à vérifier dans une consultation, une note ou un courrier, et pour les tableaux). Bloquant pour les puces espacées (trois ou plus), les tirets tapés, le saut de page avant la première résolution, « 39, 4 » et « YD/YD » ; à vérifier sinon |
| G | Avec `--modele` : données du précédent restées dans le livrable (à vérifier), bilan des écarts de rédaction (information). Avec `--modele … --fidelite` : détail de chaque paragraphe modifié, ajouté ou supprimé, hors données du dossier. À réserver au pacte d'associés et aux clauses reprises mot pour mot : ailleurs, la rédaction est libre (second cerveau § 5) | À vérifier ou information |

## Banc d'essai (05/11/2026)

- Documents fictifs à erreurs insérées (modules A à F) et dérivés du modèle de
  procuration du dépôt (module G : version fidèle, reformulée, avec reliquat) :
  34 erreurs détectées sur 34 ; aucune alerte sur les versions propres.
- Module F sur les 94 livrables du dépôt : 3 numérotations d'articles
  discontinues, toutes réelles (article manquant dans deux statuts et une
  cession) ; points « à vérifier » limités, dont des noms propres en
  majuscules qu'il faut ignorer.
- 94 livrables réels du dépôt : aucun échec de lecture ; sur un échantillon
  aléatoire de 30 alertes bloquantes hors modèles, 30 correspondent à la règle
  ou à un champ non rempli, dont 3 à 4 reproductions de textes légaux non
  placées entre guillemets (non détectables comme citations).

## Module H (16/12/2026)

Essai sur les 94 fichiers .docx du dépôt : aucun échec de lecture. Sur les 12
PV et actes du dossier des PV, le module relève des tirets tapés dans les
modèles de référence eux-mêmes (PV d'AGE et procuration), des puces espacées
dans des actes antérieurs à la règle du 09/12/2026 et de nombreuses espaces
ordinaires avant « % », « € » et dans les guillemets. Documents fictifs : toutes
les erreurs insérées sont relevées ; sur la version conforme, seules restent
des alertes « à vérifier » justifiées.

Limites du module H : il lit les paragraphes de premier niveau du corps (les
tableaux sont exclus des règles d'espacement) ; il ne voit pas le rendu de
page (signature isolée, titre séparé de son texte, montant coupé en fin de
ligne) : le contrôle du rendu page par page reste obligatoire (depuis la version 3.2,
les réglages qui empêchent les coupures sont, eux, contrôlés) ; le « : »
d'intertitre est repéré sur les paragraphes courts terminés par « : », ce
qui peut viser une phrase d'introduction.

Limites connues : un délai reproduit d'un texte légal sans guillemets est
signalé comme bloquant (à vérifier si une règle de computation par défaut
existe dans l'acte) ; un nombre en lettres n'est comparé que s'il est accolé à
sa forme en chiffres entre parenthèses ; la reconstitution de la
numérotation automatique couvre les formats usuels (décimal, lettres,
romains), pas les numérotations liées à des champs ; le module G compare au
modèle désigné et ne choisit pas le modèle lui-même ; une phrase entièrement
réécrite apparaît comme un paragraphe supprimé et un paragraphe ajouté.

## Version 3.1 (22/12/2026)

Essai sur un PV d'AGE fictif rédigé librement à partir du modèle : aucune
anomalie bloquante, mais 101 lignes « à vérifier » du seul module G, qui
signalait chaque écart au modèle alors que la rédaction est libre depuis le
02/12/2026. Le module donne désormais un bilan ; le détail se demande avec
`--fidelite`. Les données d'un précédent restées dans l'acte sont toujours
relevées une à une. Banc d'essai relancé avec `--fidelite` : résultat inchangé.

## Version 3.2 (29/12/2026)

Demandée par Yoann après des actes remis avec des phrases coupées en bas de page
et des intitulés sur la ligne de leur texte. Trois contrôles ajoutés au module H :

- **H10, intitulés** (règle du 28/12/2026) : gras de tête terminé par un point,
  suivi du texte. Les définitions, annexes et énumérations restent admises en
  ligne ; « Libellé : Texte » n'est signalé que pour vérification.
- **H11, paragraphes** : « lignes solidaires » absent sur un paragraphe de plus
  d'une ligne.
- **H12, titres, phrases d'introduction, listes** : « paragraphes solidaires »
  absent, ligne vide intermédiaire comprise. Une liste de plus d'une page n'est
  plus exigée d'un seul tenant ; un titre placé après un saut de page est ignoré.

Le contrôle porte sur les réglages de Word, styles compris, et non sur le rendu :
il vaut quel que soit l'ordinateur qui ouvre le fichier. Banc d'essai : 40 erreurs
détectées sur 40, aucune alerte bloquante sur les versions propres. Essai sur les
97 fichiers .docx du dépôt : aucun échec de lecture. Beaucoup d'actes et de modèles
antérieurs à la règle sont bloqués : les réglages s'ajoutent à la génération, sans
reprendre ceux du modèle.
