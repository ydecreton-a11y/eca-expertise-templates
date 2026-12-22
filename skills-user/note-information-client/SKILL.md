---
name: note-information-client
description: >
  Skill ECA EXPERTISE pour toute communication destinée à un client non-juriste :
  note d'information, note pédagogique, synthèse vulgarisée, lettre explicative,
  fiche pratique, résumé client. À utiliser après qu'une analyse de fond a été
  faite (consultation-juridique ou veille-juridique). Mots-clés : note client,
  expliquer à mon client, vulgariser, reformuler pour un client, fiche pratique,
  lettre d'information, résumé non technique, synthèse client. Couvre aussi les
  écrits courts du cabinet : courrier au service de l'enregistrement, au SIE ou
  au greffe, réponse à un collègue, brouillon de mail client (courrier, mail,
  réponse à Aurélien / Nadège / Rebecca…).
---

# Note d'information client et écrits courts

Charger `socle-eca`. L'analyse de fond est faite avant (`consultation-juridique`,
`veille-juridique` ou skill métier) ; ce skill la rend lisible sans la fausser.

## Le lecteur

La note doit lui permettre de comprendre sa situation, de décider et d'agir. Adapter le
registre : dirigeant (concret, chiffré, orienté décision), entrepreneur individuel ou
particulier (étapes simples), associé averti (plus technique, plus court). Attentions
propres :
- **Héritier, conjoint survivant** : ton calme, aucune pression ; délai de dépôt de la
  déclaration de succession (CGI art. 641) et option successorale ; droits du conjoint
  (quasi-usufruit, réversion, droit viager).
- **Bénéficiaire d'assurance-vie** : distinguer selon l'âge de l'assuré au versement des
  primes (CGI art. 990 I et 757 B).
- **Donataire** : obligations futures, rappel fiscal des donations antérieures (CGI
  art. 784).
- **Dirigeant en cession** : calendrier serré, impôt chiffré. **Patrimoine immobilier** :
  cas chiffrés, régime matrimonial, seuil d'IFI.

Un client en deuil, en divorce ou en conflit familial ne lit pas comme un dirigeant
reposé : régler le ton avant le contenu.

## Écrire

- Le fait concret d'abord, puis pourquoi maintenant, ce que cela change, ce qu'il doit
  faire et quand.
- Mots du client : vendeur, acheteur, « société dont l'actif est surtout immobilier ».
  Tout terme technique conservé est expliqué ; un article de code n'est jamais cité seul.
- Ni alarmiste ni minimisant. **Une simplification ne supprime ni condition, ni réserve,
  ni délai.** Une incertitude se dit avec des mots simples.
- Taux et seuils lus à la source le jour de la note ; exemples calculés par script, sur
  les chiffres du dossier.
- Note de synthèse : 2 à 3 pages au plus. Style : second cerveau § 4.

## Structure

```
[Objet : titre court et explicite]
[Deux lignes : le fait et son effet direct]
1. VOTRE SITUATION, ou CE QUI CHANGE
2. CE QUE CELA SIGNIFIE POUR VOUS (chiffré si possible)
3. CE QUE VOUS DEVEZ FAIRE (actions numérotées, délais)
Votre contact : [nom, coordonnées]
```

Calendrier ou étapes à suivre : fiche d'une page, `references/fiche-pratique.md`.

## Courriers et messages

- **Administration** (enregistrement, SIE, greffe) : gabarit « courrier ECA »
  (`socle-eca` § 8, `FORME-ACTES.md` § 5), objet précis, références du dossier, pièces
  listées ; signature « Le Service Juridique » si Yoann le demande ; lieu à demander.
- **Collègue** : réponse en une phrase, justification courte, références vérifiées, ce
  qu'il doit faire ; une simplification qui fausse la règle est interdite.
- **Mail client** : brouillon seulement, forme du second cerveau § 6 à la lettre.

**Remise** : Word ECA (`socle-eca` § 8), YD et l'expert-comptable du dossier. Références
contrôlées comme dans tout livrable (`socle-eca` § 9), même si la note les cite peu.
