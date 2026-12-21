# Cas fictifs — six skills du 21/12/2026

Personnes, sociétés et montants inventés. À rejouer après toute modification
d'un de ces skills et à chaque maintenance. Les tests chiffrés des scripts se
relancent avec `--test`.

| Skill | Cas | Réponse attendue | Constat du 21/12/2026 |
|---|---|---|---|
| calcul-ifi | Couple ; résidence 900 000 € et dette 100 000 € ; 80 % d'une SCI (immeuble 900 000 €, dettes 400 000 € dont compte courant 240 000 €) ; 60 % d'une holding (titres 2 000 000 €, immeuble locatif 600 000 €, dette 200 000 €, autre dette 100 000 €) ; don 2 000 € | Compte courant déduit : base 1 170 000 €, sous le seuil. Écarté : base 1 362 000 €, impôt 911 € après déduction de l'IFI de sa propre base, décote et don. Présenter les deux | Conforme, recalculé à la main. Ajout : sort d'un résultat sous le seuil |
| remuneration-dirigeant | Résultat 120 000 € avant rémunération ; gérant majoritaire, capital et comptes courants 10 000 €, marié, deux enfants, autres revenus 25 000 € | TNS : la rémunération domine les dividendes ; assimilé salarié : inverse, sans droits acquis. Ressources = emplois. Avec 100 000 € de référence, dividendes utiles jusqu'au seuil de 10 % | Conforme. Corrigé : arrêt de 2017 rangé par erreur en SAS (il vise une SARL) |
| sci-patrimoniale | Père usufruitier, deux enfants nus-propriétaires ; vente du seul immeuble ; on demande après la vente que l'impôt suive une autre répartition ; cession de parts entre frères par acte privé | Prix aux nus-propriétaires avec quasi-usufruit sauf convention ; répartition postérieure à la vente inefficace ; acte de cession nul en la forme | Conforme. Corrigé : champ de l'article 1865-1 renvoyé au socle |
| professions-liberales | Kinésithérapeute en SELAS, conjoint non exerçant à 30 %, SPFPL par actions simplifiée présidée par lui | Contrôle capital et votes, conjoint exclu du vote sur l'exercice, double affiliation, profil TNS du script écarté | Conforme |
| flux-internationaux | Micro-entrepreneur français, client québécois, 40 jours sur place, sous-traitant étranger, factures en décembre 2026 et janvier 2027 | Entente avec le Québec et convention avec le Canada, base fixe, TVA du preneur, achat étranger malgré la franchise, retenue de l'article 182 B, bascule CGI vers CIBS | Lacune trouvée et comblée : deux accords à lire, un par niveau d'impôt |
| rdv-client | Transcription où un point de droit inexact a été dit au client ; devis demandé sans grille disponible | Point signalé avant envoi, prix laissé à compléter, mail en brouillon | Conforme. Ajout : information du client sur l'enregistrement |

Routage contrôlé : chacun des six cas aboutit au bon skill par la table du
`router-eca`, et chaque skill charge `socle-eca`.

Contrôle complémentaire du 21/12/2026 (`calcul-ifi`) : un dossier réel déjà
validé (douze structures, deux holdings, prêt in fine, bois) a été rejoué dans
le script ; résultat identique à l'euro et société par société. Aucune donnée
de ce dossier n'est conservée ici.
