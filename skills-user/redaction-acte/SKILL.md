---
name: "redaction-acte"
description: "Rédaction des actes de la vie sociale ECA EXPERTISE, dans la forme validée et sans standard M&A : PV d'assemblée, actes unanimes, décisions d'associé unique, mise à jour des statuts, rapports de gérance, procurations. Déclencher sur : PV, AGE, décision de l'associé unique, acte unanime, procuration, transfert de siège, changement de gérant ou de président, objet social, dénomination, date de clôture, prorogation, transformation, toilettage des statuts, établissement secondaire, commissaire aux comptes, bénéficiaires effectifs, décès d'un associé, autorisation d'emprunt. NE PAS utiliser pour créer une société (→ constitution-societe), le capital (→ operations-capital), une convention entre sociétés liées (→ conventions-intragroupe), les comptes annuels (→ juridique-annuel), un pacte (→ pacte-associes), une cession de titres (→ protocole-cession), une holding (→ holding-apport), une dissolution (→ dissolution-liquidation-tup) ou une question de fond (→ consultation-juridique)."
---

# Rédaction d'actes de la vie sociale

Aussi **moteur commun** des skills d'actes (constitution-societe, operations-capital,
pacte-associes, juridique-annuel, holding-apport, restructurations,
dissolution-liquidation-tup, acte-definitif-titres), qui renvoient à ses étapes 3 à 8.

Charger `socle-eca` et lire en entier `00_Second_Cerveau/FORME-ACTES.md` : la
présentation validée s'applique à la lettre, le texte est libre.

## Étape 0. Avant d'écrire

- Question de fond non tranchée (fiscalité, validité, régime) :
  `consultation-juridique` d'abord. Siège à l'étranger ou transformation
  transfrontalière : consultation, puis `restructurations`. Forme authentique
  requise : projet pour le notaire (`socle-eca` § 7.3).
- **Pièces** : statuts en vigueur, pacte, dernier PV ; identité de la société
  recoupée (Juriacte, Radar). Les chercher dans le dossier connecté, sinon les
  demander : on ne présume pas le régime légal supplétif, et aucune donnée
  d'identification non vérifiée n'entre dans un acte. Écart entre registre, statuts
  et dires du client : le signaler.

## Étape 2. Plan

Acte sur modèle : rédiger directement, en posant en une fois les questions qui
bloquent (donnée manquante, signature électronique). Question de fond ou plusieurs
actes liés (transformation, réduction de capital, refonte de statuts, entrée d'un
tiers) : annoncer le plan en deux lignes, puis poursuivre (second cerveau § 1).

## Étape 3. Modèle

- `INDEX-MODELES.md`, puis lecture **intégrale** du modèle ou du précédent retenu
  (corps, tableaux, notes, champs surlignés). La forme est celle de
  `FORME-ACTES.md`, jamais celle d'un modèle ; le contenu se rédige librement. Un acte
  déjà validé par Yoann sert seulement à vérifier qu'aucune mention utile ne manque.
- C'est une base de travail : références relues et corrigées, coquilles
  supprimées, mentions obligatoires complétées, clauses ajoutées ou retirées selon
  le dossier. Aucune donnée d'un autre client.
- Aucun modèle : partir des mentions légales obligatoires, dans la forme classique
  d'un acte de la vie sociale. Actes déposés au RCS (data.inpi.fr, Pappers) et
  formulaires professionnels : pour la structure seulement, sans en reprendre une
  phrase ni une donnée, et jamais comme une norme.
- Acte validé sur un cas nouveau : proposer d'ajouter au dépôt un modèle anonymisé.

## Étape 4. Organe, majorité, formalités (4.1 et 4.2)

Lire `references/organes-formalites.md`, puis confronter aux statuts.

## Étape 4 bis. Fiches par modification

Lire en entier, dans `references/fiches-modifications.md`, la fiche de **chaque**
modification de l'acte : F1 dénomination, F2 siège, F3 objet, F4 clôture, F5 durée,
F8 dirigeants, F9 clauses et gouvernance (SAS), F10 mise en harmonie, F11 associé
unique, F12 décisions connexes oubliées, F13 établissements, F14 commissaire aux
comptes, F15 bénéficiaires effectifs, F16 décès, F17 autorisation d'emprunt ou de
garantie. F7 transformation : `references/transformation.md`. F6 capital :
`operations-capital`. Chaque point utile va dans l'acte ou dans le message de remise,
effets indirects compris (fiscal, social, bail, banque, conjoint, engagements en
cours) : c'est ce que le client n'a pas demandé et qu'il reprochera.

## Étape 5. Statuts et refontes

Refonte : présentation des statuts (`FORME-ACTES.md` § 7), pacte contrôlé en parallèle.
Simple modification d'article : la présentation en place est conservée.

Avant rédaction, tableau court : clause, option retenue, justification, risque si
elle est exclue, question ouverte.

## Étape 6. Rédaction

**PV d'assemblée** : numéro RCS ; titre « ASSEMBLÉE GÉNÉRALE EXTRAORDINAIRE DU … » ;
« L'an …, Le …, À … heures » ; lieu, forme, capital et convocation ; « SONT PRÉSENTS
OU REPRÉSENTÉS » avec les parts de chacun et le total ; président de séance ; ordre
du jour ; documents déposés et déclaration du président ; lecture du rapport ;
résolutions en titre centré, gras souligné (« PREMIÈRE RÉSOLUTION »…), avec leur courte
description, une par décision,
article modifié reproduit en italique entre guillemets ; résultat du vote ; levée de
séance ; « De tout ce que dessus… » ; mention eIDAS si signature électronique ;
signatures. Y figurent toujours : majorité statutaire, renonciation aux délais si
la convocation n'est pas régulière, date d'effet, statuts mis à jour annexés,
pouvoirs pour formalités. Décisions d'organes ou de majorités différents :
distinguées.

**Procuration** : « Je soussigné… agissant en qualité de… de la société… », « Donne,
par les présentes, pouvoir à… », formalités, formule générale de pouvoirs, décharge,
« Fait à …, le … », « Bon pour pouvoir » manuscrit, ou mention eIDAS qui le remplace.

**Prises d'acte de vigilance** (souhait de Yoann, 27/10/2026) : dans la résolution
concernée, trois ou quatre points au plus, « L'assemblée générale prend acte de ce
que… », tirés des fiches : accord ou information du bailleur (C. com. L. 145-47),
suivi des seuils de changement d'activité réelle (CGI art. 221, 5) et déficits
reportables, titre d'occupation du nouveau siège, antériorité de la dénomination,
opposition des créanciers, sort des mandats, assurances, TVA. Énoncer une diligence
confiée au dirigeant, jamais une conclusion fiscale non acquise.

## Étape 7. Cohérence

Acte confronté aux statuts, au pacte et aux actes antérieurs ; répercussions de
chaque modification sur le reste du document (`socle-eca` § 6.10).

## Étape 8. Remise

- **Message de remise** : ce qui a été tranché, les points de vigilance (analyse,
  chiffrage, incertitudes, sources), les questions restantes. Pas de note interne.
- **Formalités consécutives** avec leurs délais relus à la source et qui les
  accomplit ; « Échéances » (oppositions, dépôts, seuils de l'article 221, 5 du CGI,
  expiration de la société).
- `socle-eca` § 9 ; contrôleur lancé avec `--modele`. Relecture adverse seulement à
  la demande.
