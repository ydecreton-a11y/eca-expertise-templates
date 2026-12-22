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
