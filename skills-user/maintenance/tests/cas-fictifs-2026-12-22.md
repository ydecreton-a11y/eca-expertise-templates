# Tests de l'allègement du 22/12/2026

Personnes, sociétés et montants inventés.

## 1. Références juridiques (mécanique)

`refs.py comparer` entre la version du 21/12/2026 et la version allégée : aucun
article, aucun BOFiP, aucune décision ni aucun texte utile perdu. Les seuls
absents sont des exemples de forme (numéros servant à illustrer un format, chiffres
d'exemples, bornes de l'ancien score). Aucun renvoi cassé.

## 2. Couverture (mécanique)

`python3 skills-user/maintenance/tests/couverture.py --avant <copie antérieure>` :
huit demandes fictives, 174 points attendus (règles, pièges, arrêts, formes).

| Cas | Points avant | Points après | Lecture |
|---|---|---|---|
| Architecte voulant une SASU pour ses dividendes | 18/18 | 18/18 | − 56 % |
| PV d'AGE : siège et objet social | 28/28 | 28/28 | − 51 % |
| GAP reçue, camp acquéreur | 29/29 | 29/29 | − 51 % |
| Juridique annuel, dividendes à une holding | 32/32 | 32/32 | − 52 % |
| Compromis de fonds, camp acquéreur | 22/22 | 22/22 | − 58 % |
| Fusion simplifiée | 18/18 | 18/18 | − 54 % |
| Rectification, pénalité de 40 % | 15/15 | 15/15 | − 60 % |
| Bail commercial, camp preneur | 12/12 | 12/12 | − 58 % |

Limite : ce test prouve que l'information est encore chargée, pas que la réponse
est meilleure. La comparaison à l'aveugle de deux réponses, dans deux contextes
séparés, n'a pas été faite.

## 3. Acte réel sur données fictives

PV d'AGE d'une SARL (transfert de siège dans un autre département, extension
d'objet) rédigé avec `FORME-ACTES.md` et le modèle du dépôt, après lecture à la
source de C. com. L. 223-30, L. 145-47 et R. 223-24 et de CGI art. 221. Contrôleur :
aucune anomalie bloquante, aucune alerte de forme. Rendu relu page par page : trois
pages, dernière résolution, clôture et signature sur la même page.

Défaut trouvé et corrigé : le module de comparaison au modèle produisait 101 lignes
« à vérifier » alors que la rédaction est libre. Il donne désormais un bilan, le
détail se demande avec `--fidelite`. Banc d'essai : 34 erreurs détectées sur 34,
comme avant.

## 4. Scripts

`calcul_ifi.py --test`, `arbitrage_remuneration.py --test` : tous les tests bons.
`corpus.py` : 160 fichiers et un million de mots cherchés en moins d'une seconde
après la première extraction (22 secondes) ; 8 documents scannés signalés, lisibles
avec `--ocr`.

## 5. Nouveaux skills (même jour)

`constitution-societe`, `operations-capital`, `conventions-intragroupe`, fiches
ajoutées à `redaction-acte` et `analyse-contrat`. Cinq demandes fictives de plus
(cas 9 à 13), comparées à la version précédente des consignes :

| Cas | Points avant | Points après |
|---|---|---|
| SAS à 50/50, bail signé avant l'immatriculation, époux commun en biens | 4/18 | 18/18 |
| Avance à la SCI du gérant, holding qui facture la direction | 4/19 | 19/19 |
| SARL en perte, minoritaire à faire sortir, compte courant à incorporer | 2/20 | 20/20 |
| SARL en SAS avant cession, établissement, décès, commissaire aux comptes | 3/18 | 18/18 |
| Cadre à associer, dividendes déjà versés | 0/12 | 12/12 |

Les huit premiers cas ne perdent aucun point. `couverture.py --avant` charge
désormais les mêmes fichiers dans les deux versions ; `charge_avant` ne sert que si
un fichier n'existait pas encore.

**Acte d'essai** : procès-verbal d'une SARL fictive (rachat des parts d'un associé et
réduction de capital) rédigé avec `resolutions.md`. Contrôleur : ni anomalie
bloquante, ni alerte de forme ; rendu relu, trois pages.

**Défauts trouvés par ces essais, corrigés à la source** :

- transfert de siège hors ressort : la première rédaction de la fiche F2 ne gardait
  qu'un avis au lieu de deux ;
- rachat laissant une seule personne physique dans une SARL à l'IS : passage à l'IR à
  défaut d'option dans les trois mois, absent des fiches (F11, `operations-capital`) ;
- précédent de réduction de capital du dépôt : deux actes distincts, donc droit de
  cession sur le rachat ; signalé à `INDEX-MODELES.md`.

**Références** : 579 articles à l'index, tous lus à la source ; 90 décisions des
nouvelles fiches contrôlées une à une (date, numéro, publication, portée).
