---
name: router-eca
description: "Point d'entrée de l'écosystème ECA EXPERTISE quand la demande est floue, mélange plusieurs sujets ou peut relever de plusieurs skills : reformule l'intention, choisit le ou les skills et leur ordre, applique les codes de prompt. Déclencher sur : « j'ai un client qui… », « que faire dans ce cas », « comment traiter », « quel skill utiliser », « je ne sais pas quel skill », faits bruts sans question, plusieurs opérations mélangées, message commençant par un code (/think, /critique, /gaps…). NE PAS utiliser quand la demande désigne clairement un skill (mot-clé en tête, document joint, livrable précisé) : appeler ce skill directement."
---

# Router ECA

Les descriptions des skills suffisent dans la majorité des cas. Ce skill sert à
trois choses : reformuler une intention floue, enchaîner plusieurs skills dans le
bon ordre, appliquer un code de prompt. Le skill retenu se charge avec
`socle-eca`. Un skill absent de l'environnement se lit dans le dépôt
(`skills-user/<nom>/SKILL.md`) ; ne jamais conclure qu'il n'existe pas.

## 1. Codes de prompt

Message commençant par un code (`/think`, `/critique`, `/devil`, `/steelman`,
`/gaps`, `/verbose`, `/concise`, `/brutal`, `/compare`…) : appliquer
`skills-user/prompt-codes-eca.md`, puis router. Un code ne suspend jamais les
règles permanentes. `/nohedge` et `/human` : jamais sur un livrable juridique
client.

## 2. Demande floue

Reformuler avant d'exécuter quand ni la question ni le livrable ne se déduisent du
message (faits bruts, phrase nominale, plusieurs sujets sans question centrale) :

```
📋 REFORMULATION
Dossier : [fiche mémoire / historique, ou « ? »]
Opération : [1 ligne] · Question centrale : [1 phrase]
Skill(s) : [A → B] · Livrable : [consultation / acte / calcul / note / mail]
→ Je lance sur cette base ?
```

« go » ou une correction courte : exécuter. Une seule question discriminante au
plus. Si l'intention se déduit, dire en une ligne « Cette demande active [A] pour
[x], puis [B] pour [y] » et travailler ; ne jamais fusionner deux cadres en
silence.

## 3. Frontières où l'on se trompe

| Demande | Skill |
|---|---|
| Accord préliminaire sur le prix → avant-contrat → réalisation (titres) | lettre-intention → protocole-cession → acte-definitif-titres |
| Cession de titres signée en un temps | protocole-cession (cession simple) |
| Cession d'un fonds, compromis ou acte définitif | cession-fonds |
| Créer une société / modifier ses statuts, la transformer | constitution-societe / redaction-acte |
| Créer une SEL ou une SPFPL / une SCI familiale / une holding par apport | professions-liberales / sci-patrimoniale / holding-apport, puis constitution-societe (statuts, formation) |
| Augmenter ou réduire le capital, faire racheter un associé par la société / céder des titres entre associés | operations-capital / protocole-cession |
| Capitaux propres sous la moitié du capital : décision annuelle / reconstitution | juridique-annuel / operations-capital |
| Convention entre sociétés liées, avance à la SCI, garantie, abandon de créance / rémunération du dirigeant lui-même | conventions-intragroupe / remuneration-dirigeant |
| Apport de titres par une personne physique / d'une branche par une société | holding-apport / restructurations |
| Choix entre TUP et fusion / exécution de la TUP | restructurations / dissolution-liquidation-tup |
| Régime d'une plus-value / montant de l'impôt | consultation-juridique / calcul-plus-value |
| Outil de transmission à choisir / question ciblée sur un outil choisi | strategie-patrimoniale / consultation-juridique |
| Vie d'une SCI / PV sans question de fond | sci-patrimoniale / redaction-acte |
| Rémunération du dirigeant / décision annuelle à acter | remuneration-dirigeant / juridique-annuel |
| Même question dans une profession à ordre ou un office | professions-liberales d'abord |
| Élément étranger (associé, filiale, client, résidence) | flux-internationaux d'abord |
| Valeur des titres ou du fonds / valeur imposable à l'IFI | evaluation-titres-fonds / calcul-ifi |
| Contrat, bail, NDA / pacte / GAP | analyse-contrat / pacte-associes / gap |
| Contrôle ou réclamation en cours / question fiscale sans procédure | contentieux-fiscal / consultation-juridique |
| Courrier, mail, note pour un client ou un collègue | note-information-client |
| Évaluer ou alléger un skill / vérifier ses références | darwin-skill / maintenance-skills |
| Pièce avec marqueurs [PERSONNE_1]… | pieces-pseudonymisees, en plus du skill métier |

## 4. Enchaînements fréquents

| Situation | Ordre |
|---|---|
| Dirigeant qui veut céder | strategie-patrimoniale → calcul-plus-value → holding-apport ou protocole-cession |
| Acquisition de titres | lettre-intention → due-diligence-juridique → protocole-cession → gap → acte-definitif-titres |
| Cession de titres (camp cédant) | calcul-plus-value → lettre-intention (analyse ou contre-proposition) → protocole-cession → gap → acte-definitif-titres |
| Reprise d'un fonds | lettre-intention → due-diligence-juridique (allégée) → cession-fonds |
| Création à plusieurs | constitution-societe → pacte-associes → remuneration-dirigeant |
| Sortie ou rachat d'un associé | evaluation-titres-fonds → calcul-plus-value (cédant) → protocole-cession (cession simple) ou operations-capital (rachat par la société) |
| Entrée d'un associé ou d'un salarié | operations-capital (choix de l'outil, prix) → protocole-cession si cession → pacte-associes |
| Société en perte | operations-capital → conventions-intragroupe (abandon, blocage) → juridique-annuel |
| Groupe avec avances ou factures sans écrit | conventions-intragroupe → juridique-annuel (rapport, approbation) |
| Simplification d'un groupe | restructurations (Phase 1) → dissolution-liquidation-tup si TUP retenue → redaction-acte (statuts de la bénéficiaire) |
| Filialisation d'une activité exploitée par une société | restructurations (APA) → pacte-associes si entrée d'un tiers |
| Clôture d'exercice avec distribution | remuneration-dirigeant (si arbitrage) → juridique-annuel |
| SCI qui vend un immeuble, parts démembrées | sci-patrimoniale (qui reçoit, acte avant la vente) → calcul-plus-value → redaction-acte → calcul-ifi si foyer redevable |
| Création ou changement de forme pour le statut du dirigeant | remuneration-dirigeant → constitution-societe ou redaction-acte (transformation) |
| Holding envisagée pour remonter la trésorerie | remuneration-dirigeant → holding-apport → conventions-intragroupe → calcul-ifi si immobilier logé dans le groupe |
| Professionnel libéral qui passe en société | professions-liberales → evaluation-titres-fonds (patientèle) → calcul-plus-value → remuneration-dirigeant → constitution-societe |
| Patrimoine immobilier à transmettre | strategie-patrimoniale → sci-patrimoniale → calcul-ifi |
| Rendez-vous client | rdv-client (préparation) → skill métier → rdv-client (compte rendu, devis) |
| Réforme et clients concernés | veille-juridique → note-information-client |
| Contrôle fiscal | contentieux-fiscal → note-information-client |

La relecture adverse et le contrôle des références suivent `socle-eca` § 9.
