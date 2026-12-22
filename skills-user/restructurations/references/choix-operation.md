# Choix de l'opération (Phase 1)

> À lire en entier avant de recommander une voie. Références « vérifié » : lues à la source le 23/10/2026 sauf autre date indiquée, dans la rédaction issue de l'ordonnance n° 2023-393 du 24 mai 2023 et du décret n° 2023-430 du 2 juin 2023 (projets déposés au greffe à compter du 1er juillet 2023) ; à relire dans la version applicable à la date de dépôt du projet. Les autres sont des points d'entrée à lire avant d'être citées.

| Critère | TUP | Fusion simplifiée | Fusion « 90 % » | Fusion classique | Scission | APA (régime des scissions) |
|---|---|---|---|---|---|---|
| Condition de détention | Associé unique personne morale (inapplicable à un associé personne physique) | 100 % détenu en permanence, du dépôt du projet à la réalisation, par l'absorbante, ou absorbante et absorbées détenues à 100 % par une même société | 90 % au moins des droits de vote détenus en permanence, sans la totalité | Aucune | Aucune | Aucune ; régime simplifié si 100 % (mère, fille ou sœurs) |
| Texte (vérifié) | C. civ. 1844-5 | C. com. L. 236-11 | C. com. L. 236-12 | C. com. L. 236-1 s. | C. com. L. 236-18 s. | C. com. L. 236-27 ; L. 236-28 |
| Décision des associés | Décision de dissolution de l'associé unique | Pas d'AGE des sociétés participantes (sauf demande d'associés de l'absorbante détenant 5 %) | Pas d'AGE de l'absorbante (même réserve) | Chaque société, aux conditions de modification des statuts (L. 236-2) | Idem | Option commune des sociétés ; pas d'AGE en régime simplifié (sauf demande en justice d'associés de l'**apporteuse** détenant 5 %, L. 236-28, al. 2) |
| Rapports | Aucun | Ni rapport des dirigeants ni commissaire à la fusion | Dispense si rachat des minoritaires offert à la valeur | Rapport des dirigeants (fusion entre sociétés par actions uniquement, **SAS comprises** ; non requis par L. 236-9 si une SARL participe, L. 236-8) et commissaire à la fusion, sauf renonciation unanime ; commissaire aux apports si apports en nature | Idem fusion | Idem ; dispense en régime simplifié |
| Publicité, dépôt | Publication de la dissolution | Projet déposé et publié trente jours au moins avant la prise d'effet (R. 236-2) | Projet déposé et publié selon R. 236-2 | Trente jours au moins avant la première assemblée (R. 236-2) | Idem | Idem |
| Créanciers | Opposition dans les trente jours de la publication ; la transmission n'a lieu qu'à l'issue du délai ou après rejet, remboursement ou garanties | Opposition (R. 236-11 : trente jours à compter de la dernière insertion) ; ne bloque pas l'opération ; à défaut de remboursement ou de garanties ordonnés, opération inopposable au créancier (L. 236-15) | Idem | Idem | Idem (règles propres de la scission à lire) | Idem |
| Date d'effet | Fin du délai d'opposition ou issue des oppositions : pas de date choisie | Date fixée par le traité, au plus tôt trente jours après dépôt et publicité (R. 236-2) ; rétroactivité comptable et fiscale dans les bornes de L. 236-4 | Assemblée de l'absorbée, qui reste requise (dépôt et publicité trente jours au moins avant, R. 236-2), ou date du traité dans les bornes de L. 236-4 | Dernière assemblée, ou date du traité dans les bornes de L. 236-4 | Idem | Idem |
| Rémunération | Aucune | Aucun échange de titres (L. 236-3, II) | Échange pour les minoritaires | Échange, soulte limitée à 10 % du nominal (L. 236-1) | Échange (L. 236-18) | Titres à l'apporteuse ou, sur option, directement à ses associés (L. 236-27) |
| Exécution | `dissolution-liquidation-tup` | Ce skill | Ce skill | Ce skill | Ce skill | Ce skill |

**Bornes de la date d'effet (L. 236-4, vérifié)** : création d'une société
nouvelle → date d'immatriculation ; sinon date de la dernière assemblée ayant
approuvé, sauf date conventionnelle, qui ne peut être ni postérieure à la
clôture de l'exercice en cours de la bénéficiaire, ni antérieure à la clôture
du dernier exercice clos des sociétés qui transmettent leur patrimoine.
⚠️ Distinguer dans le traité l'**effet juridique** (transmission opposable aux
tiers, jamais antérieure aux formalités et aux approbations) de l'**effet
comptable et fiscal**, qui peut rétroagir dans ces bornes (R. 236-1, 5°) ; ne
jamais écrire une date unique sans dire à quoi elle s'applique.

**Absence d'échange (L. 236-3, II, vérifié)** : titres détenus par la
bénéficiaire, par la société qui disparaît, par une société détenant la
totalité des deux, ou par des associés détenant les mêmes proportions dans
toutes les sociétés qui fusionnent lorsque ces proportions sont conservées.

**Sociétés civiles** : fusion et scission possibles, même en liquidation,
décidées aux conditions de modification des statuts (C. civ. 1844-4, vérifié) ;
lire les règles applicables à la société civile (publicité, opposition, effet)
avant d'appliquer par analogie le code de commerce.

**TUP ou fusion simplifiée ?** Questions décisives : date d'effet maîtrisée
(fusion) ou subie (TUP) ; rétroactivité comptable et fiscale souhaitée ;
associé unique personne morale ou détention indirecte (sœurs → fusion) ;
coût et calendrier ; traitement fiscal et option 210 A (lire la doctrine
applicable à la TUP avant de conclure). Présenter le comparatif chiffré à
Yoann ; une fois la TUP retenue, passer à `dissolution-liquidation-tup`.

**APA ou apport en nature simple ?** L'APA placé sous le régime des scissions
transmet universellement la branche (contrats, dettes, salariés) ; l'apport en
nature simple transmet des biens désignés, sans transmission des dettes non
reprises expressément. Un apport par une personne physique (titres ou fonds
d'entreprise individuelle) relève de `holding-apport`.
