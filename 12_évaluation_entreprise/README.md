# 12_évaluation_entreprise

Documentation de référence pour l'évaluation de titres de sociétés non cotées et de fonds de commerce, déposée par Yoann DECRETON et lue par le skill `evaluation-titres-fonds`. Elle ne remplace pas la vérification des textes et décisions à la source primaire.

**Lire** : les deux extraits du Mémento sont des scans. `corpus.py chercher … --ocr` les inclut dans la recherche (moins de deux minutes la première fois, prévoir un délai d'exécution de trois minutes) ; `corpus.py lire "évaluation 1" --ocr` ou `lire "titre 9" --ocr` en donne le texte, page par page. **Tout chiffre retenu se contrôle à l'œil sur la page du PDF.**

| Fichier | Contenu |
|---|---|
| `évaluation 1 société.pdf` (65 p.) | **Titres non cotés** : Mémento Transmission d'entreprise 2025-2026, chapitre complet, n° 73000 à 74060 |
| `évaluation titre 9 société.pdf` (25 p.) | **Fonds de commerce** (malgré son nom) : même Mémento, n° 71100 à 71290, avec le barème par profession |
| `guide_eval_entreprises.pdf` (82 p.) | Guide DGFiP de l'évaluation des entreprises et des titres de sociétés |

Les extraits partiels « évaluation 2 » à « 7 » reprennent des sections de « évaluation 1 » (comparaison du 28/12/2026 : aucun passage propre) ; ils sont dans `archives/evaluation-extraits-partiels/`, hors recherche.

## Titres non cotés : `évaluation 1 société.pdf`

| Sujet | N° | Page |
|---|---|---|
| Facteurs de la valeur, diagnostic, notion de valeur vénale, jurisprudence administrative et judiciaire | 73000 à 73090 | 1 à 8 |
| Valeur de comparaison : cessions antérieures, comparaisons boursières, PER, MBA | 73150 à 73195 | 8 à 11 |
| Multiples de résultat d'exploitation et d'EBE (EBIT, EBITDA) | 73205 à 73235 | 12 à 15 |
| Valeur mathématique, actif net réévalué : terrains, constructions, matériel, incorporels, crédit-bail, titres, stocks, provisions, dettes | 73250 à 73405 | 16 à 22 |
| Valeur de rendement (dividendes), sociétés familiales, limites | 73415 à 73450 | 22 à 26 |
| Valeur de productivité, taux de capitalisation, prime de risque | 73460 à 73490 | 26 à 31 |
| Moyenne de rentabilité ; actualisation des flux de trésorerie (DCF) | 73495 à 73545 | 32 à 37 |
| Survaleur, goodwill, rente de survaleur | 73560 à 73665 | 38 à 42 |
| Combinaison et pondération des méthodes selon le pouvoir de décision et l'activité ; location-gérance ; SCI et sociétés patrimoniales | 73680 à 73745 | 43 à 48 |
| Pondérations du guide de l'administration ; décote de non-liquidité ; clause d'agrément ou d'incessibilité | 73750 à 73790 | 49 à 51 |
| Décote de minorité ; prime de contrôle ; actions de préférence ; obligations convertibles | 73800 à 73830 | 52 à 54 |
| Titres démembrés (usufruit, nue-propriété) ; indivision ; dépendance à un cadre ; décès du dirigeant | 73835 à 73890 | 54 à 57 |
| Catégories de titres différentes | 73895 à 73897 | 58 |
| Petit fonds de commerce en société | 73900 | 59 |
| Holding financière, holding animatrice, consolidation | 73910 à 73965 | 59 à 63 |
| Sociétés d'attribution, de construction-vente, SCPI ; SCM et SCP | 73980 à 74060 | 63 à 65 |

## Fonds de commerce : `évaluation titre 9 société.pdf`

| Sujet | N° | Page |
|---|---|---|
| Comparaison ; chiffre d'affaires ; bénéfices ; EBE ; EBE et droit au bail | 71100 à 71152 | 1 à 5 |
| Flux futurs et limites de la méthode | 71155 à 71165 | 6 à 8 |
| Mode d'emploi et limites des barèmes par profession | 71180 à 71217 | 8 à 10 |
| **Barème par profession** (barème d'auteur, sans valeur officielle : le Mémento le rappelle lui-même) | 71220 | 11 à 18 |
| Commerces de gros ; succursales multiples ; fonds artisanal | 71230 à 71250 | 18 à 20 |
| Droit au bail : coefficient de loyer, méthode différentielle, économie de loyer, comparaison | 71255 à 71287 | 21 à 24 |
| Stock de marchandises | 71290 | 25 |

Professions du barème, par page :

- **p. 11** : accessoires automobiles, administrateur de biens et syndic, agence de publicité, agence de voyages, agence immobilière, agence matrimoniale, alimentation générale, ambulances, ameublement, animalerie, antiquités, appareils médicaux, armurier, articles de bureau, de pêche et de sport, arts de la table, courtage d'assurances ;
- **p. 12** : auto-école, avocat, bar, bar à vins, bazar, bijouterie, horlogerie, blanchisserie, pressing, bonneterie, lingerie, mercerie, boucherie, boulangerie, pâtisserie, bricolage, brocante, cabinet d'expertise comptable, cabinet de radiologie, cabinet dentaire, cabinet médical, cadeaux, café-tabac, carrelage, carterie, cave à vins, centre de remise en forme, chapellerie ;
- **p. 13** : charcuterie, chaussures, cheminées, chemiserie, cinéma, clinique, coiffeur, commerce de gros, confection pour enfant, confiserie, contrôle technique automobile, cordonnerie, crèmerie, crêperie, croissanterie, cuirs et fourrures, cuisines, cycles et motos, déménagement, diététique, discothèque, discount, disquaire, droguerie, ébénisterie, menuiserie, électricité automobile ;
- **p. 14** : électricité générale, électroménager, épicerie en libre-service, épicerie fine, faïence et verrerie, fleuriste, fromagerie, fruits et légumes, galerie d'art, garage (atelier, station-service, garage-hôtel, vente de voitures), grains, herboriste, hôtel meublé, hôtel de tourisme, impression de documents, informatique ;
- **p. 15** : informatique (logiciel, conseil, vente de matériel), institut de beauté, instruments de musique, jardinerie, paysagiste, jeux et jouets, journaux, laboratoire de biologie médicale, laverie automatique, librairie, papeterie, licence IV, lingerie, location de véhicules, luminaires, maçonnerie, couverture, maison de retraite, marbrerie et articles funéraires ;
- **p. 16** : maroquinerie, meubles, entreprise de nettoyage, office notarial, optique, orfèvrerie, parfumerie, pâtisserie, peinture et revêtement de sols, pharmacie, photo, pizzas à emporter, pizzeria, plats cuisinés, traiteur, plomberie, chauffage, poissonnerie, pressing, prêt-à-porter, sécurité et alarme, laboratoire de prothèses dentaires, quincaillerie, réparation d'électroménager ;
- **p. 17** : réparation de cycles et motocycles, reprographie, restaurant, restauration rapide, salon de thé, serrurerie, services à la personne, solderie, supérette, supermarché, surgelés, énergies renouvelables, tapisserie et décoration, taxis, teinturerie, télématique, théâtre, tissus, toilettage canin, torréfaction, transports routiers ;
- **p. 18** : vins à emporter.
