---
name: prompt-codes-eca
description: >
  Codes de prompt de l'écosystème ECA EXPERTISE : modificateurs à placer en
  début de message, appliqués par router-eca.
version: 2.0
---

# Codes de prompt ECA

Un code se place en début de message (`/critique Analyse ce protocole…`) et se
combine avec un autre. Il règle l'angle ou la forme de la réponse ; il ne suspend
jamais les règles permanentes : vérification à la source, contrôle des
références, plan à valider, distinction du certain et de l'incertain (y compris
sur un report 150-0 B ter : `socle-eca` § 5).

| Code | Effet | Limite |
|---|---|---|
| `/think` | Question à enjeu : examen approfondi, puis réponse avec ses fondements, les arguments contraires sérieux et ce qui reste ouvert | — |
| `/critique` | Failles, incohérences et angles morts d'un texte ou d'une position | — |
| `/devil` | Argumente contre la position défendue (skill `avocat-adverse`) | — |
| `/steelman` | Construit la version la plus solide d'une thèse, même adverse | — |
| `/gaps` | Ce qui manque dans une analyse, un acte ou un dossier | — |
| `/inversethink` | Part du résultat voulu et remonte aux moyens et conditions | — |
| `/compare` | Compare des options sur des critères précis | Chiffres réels du dossier, sinon pas de comparaison chiffrée |
| `/verbose` | Développe chaque point | — |
| `/concise` | Réponse la plus courte qui garde l'essentiel et les réserves | — |
| `/bulletproof` | Points clairs, sans prose superflue | Notes et veille |
| `/brutal` | Direct, sans précaution de forme | Usage interne |
| `/nohedge` | Supprime les formules de prudence superflues | Interdit sur un livrable client ou destiné à l'administration |
| `/human` | Ton naturel, sans jargon | Interdit sur consultations, actes et notes juridiques |
| `/firstperson` | Première personne, style de Yoann | Posts et communications internes ; interdit sur un livrable officiel |
| `/dashboard` `/calculator` `/chart` `/mindmap` `/kanban` | Visuel ou outil interactif (artifact) | Taux et données lus à la source avant l'outil |

**Combinaisons utiles** : `/think` + `/critique` (consultation à enjeu) ·
`/steelman` + `/devil` (préparation d'une audience) · `/verbose` + `/gaps`
(audit) · `/inversethink` + `/compare` (transmission) · `/human` +
`/bulletproof` (message client) · `/concise` + `/brutal` (point interne).
