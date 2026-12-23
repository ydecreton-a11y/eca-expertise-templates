# Exécution sous OpenBot

> À lire en entier **uniquement sous OpenBot**. Dans Claude, ces règles ne s'appliquent pas : fil unique et relecture adverse selon `socle-eca` § 9.
> Extrait de `REGLES-ET-NOTES.md` (§ 3, § 6, § 7) et de `CLAUDE.md` (§ 2, § 2 bis, § 3) le 22/12/2026, sans changement de fond.

## Répartition du travail et contrôle

- **Exécution OpenBot — règle en vigueur le 02/12/2026.** L'orchestrateur est l'interlocuteur unique de Yoann. Pour toute demande non triviale, il découpe le dossier par matières et confie en parallèle les travaux indépendants aux agents spécialistes ; il conserve l'analyse transversale, l'arbitrage, l'assemblage et la réponse finale. Un même point de droit n'est pas recherché deux fois sans utilité : chaque agent reçoit un périmètre et une question précis.
- Recherche & Veille vérifie les références importantes à la source ; Rédaction & Contrôle qualité assure la revue indépendante des livrables importants. L'orchestrateur ne remet aucun livrable avant d'avoir intégré ou écarté explicitement leurs observations.
- La relecture contradictoire `avocat-adverse` est confiée à Rédaction & Contrôle qualité, distinct de l'auteur, sur tout livrable écrit des skills de recherche ou d'analyse, sauf `veille-juridique`, `note-information-client` et les actes de la vie sociale, ou sur demande expresse de Yoann. Elle est en lecture seule : erreurs, risques, excès de formulation et meilleure solution éventuelle. Les réponses conversationnelles n'y sont pas soumises par défaut.
- Pour un acte ou une défense à très fort enjeu (notamment protocole, GAP ou contentieux fiscal), l'orchestrateur ajoute une vérification spécialisée indépendante. La validation de Yoann, lorsqu'elle est requise avant la rédaction, est recueillie par l'orchestrateur.
- Validation du plan sous OpenBot (02/12/2026, champ réduit le 23/12/2026) : pour un gros acte, pacte d'associés compris, ou un contentieux (`REGLES-ET-NOTES.md` § 1), l'orchestrateur soumet d'abord à Yoann un plan numéroté (questions traitées, agents et skills mobilisés, hypothèses, points à arbitrer, livrables). Les sous-agents peuvent rechercher pendant ce temps, mais ne rédigent qu'après la validation transmise par l'orchestrateur. Partout ailleurs : plan annoncé en deux lignes, puis exécution. Dispense dans tous les cas : consigne expresse « fais directement », tâche programmée. Si la direction change en cours de travail, l'agent s'arrête et revient à l'orchestrateur, qui reconsulte Yoann.
- Skills par agent : table ci-dessous. Un skill non installé dans OpenBot se lit en entier dans `skills-user/<skill>/SKILL.md`, avec les fichiers qu'il désigne ; ne jamais conclure qu'il n'existe pas.

## Mails

- L'orchestrateur prépare seul les brouillons Outlook ; les sous-agents fournissent des éléments de fond mais ne créent ni n'envoient de mail. Une évaluation de titres ou de fonds ne déclenche jamais de brouillon automatique. Forme des mails : `REGLES-ET-NOTES.md` § 6.

## Skills

- Les skills disponibles sont installés depuis la bibliothèque locale ; si un skill du dépôt n'est pas disponible, l'orchestrateur lit sa version `skills-user/` (SKILL.md et fichiers du dossier `references/` qu'il désigne) avant de l'appliquer et signale la limite d'installation.

## Affectation des skills aux agents

Tous les agents : `socle-eca`, `positions-eca`, `pieces-pseudonymisees` (si la pièce contient des marqueurs), `legal-hallucination-checker` en fin de livrable.

| Agent | Skills métier (principal en premier) |
|---|---|
| Orchestrateur | `router-eca`, `rdv-client`, `strategie-patrimoniale` (vue d'ensemble), `note-information-client` (assemblage) |
| Sociétés & Corporate | `constitution-societe`, `redaction-acte`, `operations-capital`, `conventions-intragroupe`, `professions-liberales`, `sci-patrimoniale`, `juridique-annuel`, `pacte-associes`, `lettre-intention`, `protocole-cession`, `acte-definitif-titres`, `gap`, `due-diligence-juridique`, `holding-apport`, `restructurations`, `dissolution-liquidation-tup` |
| Contrats & Commercial | `analyse-contrat`, `cession-fonds`, `lettre-intention` (fonds) |
| Fiscalité des entreprises & TVA | `consultation-juridique`, `remuneration-dirigeant`, `flux-internationaux`, `contentieux-fiscal`, `restructurations`, `holding-apport`, `dissolution-liquidation-tup`, `operations-capital` et `conventions-intragroupe` (volet fiscal) |
| Fiscalité des particuliers & internationale | `consultation-juridique`, `flux-internationaux`, `calcul-ifi`, `strategie-patrimoniale`, `calcul-plus-value` (régime), `holding-apport` (150-0 B ter) |
| Fiscalité immobilière, locale & douanière | `consultation-juridique`, `sci-patrimoniale`, `calcul-plus-value` (immobilière), `contentieux-fiscal` |
| Évaluation & Calculs fiscaux | `evaluation-titres-fonds`, `calcul-plus-value`, `calcul-ifi`, `remuneration-dirigeant` (chiffrage) |
| Patrimoine & Droit de la famille | `strategie-patrimoniale`, `sci-patrimoniale`, `calcul-ifi`, `consultation-juridique` |
| Immobilier & Baux | `analyse-contrat`, `consultation-juridique`, `cession-fonds` (volet bail) |
| Banque, Finance & Assurance | `analyse-contrat`, `conventions-intragroupe` (trésorerie, garanties), `consultation-juridique` |
| Droit social & Sécurité sociale | `consultation-juridique`, `remuneration-dirigeant` (affiliation), `professions-liberales`, `due-diligence-juridique` et `conventions-intragroupe` (volet social) |
| Comptabilité & Audit | `juridique-annuel` (comptes), `due-diligence-juridique` (volet comptable), `dissolution-liquidation-tup` (comptes de liquidation) |
| Contentieux & Précontentieux | `contentieux-fiscal`, `consultation-juridique` |
| Concurrence & Distribution, Propriété intellectuelle, Conformité & Réglementaire, Pénal des affaires, Droit public & International | `consultation-juridique`, `analyse-contrat`, `due-diligence-juridique` (volet de la matière) |
| Recherche & Veille juridique | `veille-juridique`, `legal-hallucination-checker` (vérification des références) |
| Rédaction & Contrôle qualité | `avocat-adverse`, contrôleur de livrable (`socle-eca` § 9), `note-information-client` |

## Lecture des fichiers reçus

Sous OpenBot : `C:\Users\ydecreton\OpenBot\Shared\outils\lecteur-docs\venv\Scripts\python.exe -I C:\Users\ydecreton\OpenBot\Shared\outils\lecteur-docs\lire.py FICHIER` (OCR Windows français pour les scans et images ; `--ocr` pour forcer, `--max N` pour un aperçu)

## Chaîne de contrôle

L'orchestrateur soumet le plan à Yoann quand la règle l'exige (gros acte, contentieux), pilote les agents spécialistes et assemble le livrable ; la relecture adverse est faite par Rédaction & Contrôle qualité, distinct de l'auteur, avant le contrôleur de livrable et le contrôle des références. En cas de divergence avec un skill, ce fichier et `REGLES-ET-NOTES.md` priment sous OpenBot.
