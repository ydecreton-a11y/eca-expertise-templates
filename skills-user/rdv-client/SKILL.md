---
name: rdv-client
description: "Préparation et suite des rendez-vous clients d'ECA EXPERTISE : fiche d'une page avant le rendez-vous (situation, points à soulever, questions, pièces), compte rendu fidèle après, relevé de décisions, tâches et échéances, proposition de mission ou devis, brouillon de mail. Déclencher sur : prépare mon rendez-vous, j'ai un RDV, je vois un client, fiche client, compte rendu de rendez-vous, notes de réunion, suite à mon entretien, proposition d'honoraires, devis juridique, relance après rendez-vous. NE PAS utiliser pour l'analyse de fond elle-même (→ consultation-juridique ou skill métier) ou une note pédagogique (→ note-information-client)."
---

# Rendez-vous client — ECA EXPERTISE

> **Socle** : charger `socle-eca` (ouverture du dossier § 1, connecteurs,
> garde-fous § 7, périmètre d'intervention du cabinet, mails). Ce skill prépare
> et suit ; il ne tranche aucune question de droit.

Un bon rendez-vous se joue sur trois choses : ce que Yoann sait déjà, les deux
ou trois sujets que le client n'a pas vus, et ce qui part le jour même.

---

## Phase 0 — Quel temps ?

| Demande | Mode |
|---|---|
| Rendez-vous à venir | A. Préparation |
| Rendez-vous passé, notes ou transcription | B. Compte rendu |
| Mission à proposer | C. Proposition et devis |

Client ambigu (homonyme, groupe) : demander lequel, une seule question.

## Mode A — Préparation

1. **Rendez-vous** : agenda Microsoft 365 (date, participants, objet).
2. **Historique** : mémoire et fiche du dossier, derniers mails, Granola ou
   Wispr Flow pour les réunions antérieures.
3. **Société** : Juriacte (capital, mandats, échéances), Radar (situation
   publique), Pennylane (derniers comptes) ; dater chaque donnée.
4. **Ce que le client n'a pas demandé** — balayer, ne garder que ce qui ressort
   des données :

| Signal | Sujet | Skill |
|---|---|---|
| Mandat, prorogation ou approbation en retard | régularisation | juridique-annuel, redaction-acte |
| Capitaux propres faibles, compte courant débiteur | risque immédiat | juridique-annuel |
| Trésorerie excédentaire, bénéfice stable | rémunération, holding | remuneration-dirigeant, holding-apport |
| Dirigeant proche de la retraite, enfant dans la société | transmission | strategie-patrimoniale |
| Immobilier important | IFI, SCI | calcul-ifi, sci-patrimoniale |
| Plusieurs associés sans pacte | conflit, sortie | pacte-associes |
| Client, associé ou filiale à l'étranger | flux | flux-internationaux |
| Texte nouveau touchant son activité | alerte | veille-juridique |

5. **Fiche d'une page** :

```
# RDV [client] — [date, heure, lieu]
**Objet et ce que le client attend**
**À savoir en 5 lignes** (société, associés, chiffres datés, dossiers en cours)
**À ne pas manquer** : 3 sujets au plus, avec le motif
**Questions à poser** : 8 au plus, dans l'ordre
**Pièces à demander**
**À ne pas promettre** : points non vérifiés, délai, résultat fiscal
**Décisions attendues à la sortie**
```

Point de droit douteux : écrit « à vérifier », jamais donné comme réponse prête
à dire. Un chiffre fiscal ne figure dans la fiche que s'il vient d'un calcul
contrôlé.

## Mode B — Compte rendu

1. Lire la transcription ou les notes **en entier** ; partie illisible ou
   manquante : le signaler. Réunion enregistrée : rappeler que le client doit
   en avoir été informé si rien ne le montre.
2. Séparer : **dit par le client**, **dit par Yoann**, **décidé**,
   **à vérifier**. Ne rien compléter. Un montant, une date ou un nom incertain
   est marqué « à confirmer ».
3. Ce que Yoann a dit de vive voix sur le droit est repris « à vérifier » :
   s'il est inexact, l'écrire clairement avant l'envoi au client.
4. Sortie :

```
# Compte rendu — [client], [date]
Présents
1. Situation exposée
2. Points abordés
3. Décisions
4. Tâches : quoi / qui / échéance (jours calendaires, ouvrés ou ouvrables)
5. Pièces attendues
6. Points à vérifier avant toute réponse → skill
```

5. Version client séparée de la version interne : ni appréciation personnelle,
   ni information sur un autre client, ni opinion non vérifiée.
6. Appréciation sur la santé ou la famille : seulement si le dossier l'exige.

## Mode C — Proposition de mission et devis

1. **Périmètre d'abord** : consultation et actes sous signature privée
   accessoires à la mission comptable ; actes notariés et représentation en
   justice orientés vers le professionnel compétent. Textes et limites : socle
   et `positions-eca`. Mission douteuse : le dire avant de chiffrer.
2. **Contenu** : objet, livrables, exclusions, pièces et délais du client,
   calendrier, honoraires HT et TTC, débours et droits séparés, conditions de
   révision, acceptation.
3. **Prix** : grille tarifaire du cabinet en vigueur, lue dans la source
   interne. Grille introuvable : laisser « [à compléter par Yoann] » ; aucun
   prix n'est inventé ni repris de mémoire.
4. **Forme** : `Devis_ECA_Constitution_SAS.docx` du dépôt, retrouvé par son nom ;
   en-tête ECA, références du dossier. Aucun travail engagé au-delà du
   rendez-vous sans accord écrit, sauf urgence signalée.

## Suites

- Mail de suite en **brouillon**, forme des mails du second cerveau, jamais
  envoyé sans accord. Trois éléments : ce qui a été convenu, les pièces, la
  prochaine date.
- Tâches et rappels : proposés, créés seulement avec l'accord de Yoann.
- Analyse à mener : passer la main au skill métier avec les faits établis.
- Mise à jour de la mémoire : selon les règles du socle.

## Checklist avant remise

- [ ] Bon client, bonne société, données datées
- [ ] Trois sujets utiles au plus, chacun fondé sur une donnée
- [ ] Faits, décisions et points à vérifier séparés
- [ ] Aucun point de droit présenté comme acquis sans contrôle
- [ ] Délais qualifiés, responsables nommés
- [ ] Aucun prix inventé ; périmètre du cabinet respecté
- [ ] Mail en brouillon ; aucune donnée d'un autre client
- [ ] Fin de livrable du socle § 9 pour tout fichier remis
