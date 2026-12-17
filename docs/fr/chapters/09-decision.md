---
id: 09-decision
title: Décision, journal et réversibilité
duration: 14
status: draft
category: core
method_id: EC-M09
classification: proposed-principle
prerequisites:
- Chapitres 01, 02 et 05
- Lire un journal daté
artifacts:
- Journal daté des décisions
- Décision nommant propriétaire, périmètre, preuve et limite
- Trace de réversibilité
success_criteria:
- Toute décision publiée nomme son propriétaire, sa date, son périmètre et sa preuve.
- Une décision révoquée conserve son historique au lieu d'être réécrite.
references:
- decision-journal
- reversibility
---
# Décision, journal et réversibilité

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Une proposition convaincante n'accorde aucun droit. Une décision est un acte daté, pris par un propriétaire identifié, dans un périmètre explicitement borné. Elle distingue ce qui a été observé, ce qui a été qualifié et ce qui reste une hypothèse. Ce chapitre montre comment écrire ces décisions dans un **journal**, comment les révoquer sans effacer l'histoire, et comment préparer le retour arrière avant d'agir.

Sans journal, la mémoire collective dérive : une décision orale est citée avec un sens différent de celui qu'elle avait, une exception temporaire devient une règle permanente, et personne ne sait plus qui avait le droit de trancher. Le journal n'ajoute pas de bureaucratie ; il rend les décisions contestables avec leur contexte d'origine.

## Champs d'une décision

| Champ | Question |
|---|---|
| Propriétaire | Qui assume la décision et sa révocation ? |
| Date et portée | Quand, pour quel dépôt, quelle branche, quelle fenêtre de temps ? |
| Preuve | Quelle commande, quel artefact, quel résultat ont été consultés ? |
| Limite | Quel effet la décision n'autorise-t-elle pas ? |
| Repli | Comment revenir en arrière sans effacer l'historique ? |

Une décision sans propriétaire est une rumeur. Une décision sans date ne peut pas être comparée à une décision plus récente. Une décision sans limite autorise tout ce qui n'est pas explicitement interdit — c'est-à-dire trop. Une décision sans repli est un pari.

### Journal plutôt que mémoire

Conserver la décision dans un journal daté permet de contester une conclusion avec son contexte d'origine. Une décision révoquée reçoit une nouvelle entrée ; l'ancienne n'est pas réécrite. Une approbation implicite, un silence ou un canal informel ne constituent pas une décision. Le journal distingue aussi les classes de preuve : une décision fondée sur une hypothèse le dit.

### Réversibilité

Une décision réversible nomme son artefact de repli avant son application. Si aucun repli n'est possible, la décision exige une autorité explicite supplémentaire et une preuve de l'irréversibilité assumée. Le repli doit être vérifié, pas seulement nommé : un artefact précédent introuvable n'est pas un repli.

## Exemple travaillé : la publication de Courier

L'équipe de Courier envisage de rendre publique une édition de documentation. Une proposition circule : « on publie demain, c'est vert en local ». Le journal enregistre une première entrée :

```text
D-2026-12-17-01
propriétaire : équipe documentation
date         : 2026-12-17
périmètre    : docs.gnu6.live, édition 2026-12-17, branche main
preuve       : build local 128 pages, check.py OK, revue de contenu faite
limite       : n'autorise ni le miroir public, ni le DNS, ni le certificat TLS
repli        : artefact précédent conservé, bascule de route désactivable
```

Le lendemain, la décision est révoquée parce qu'un correctif de sécurité est en cours. On n'efface pas la première entrée : on ajoute `D-2026-12-18-01` qui cite `D-2026-12-17-01`, motive la révocation et fixe la nouvelle condition. Un lecteur peut suivre l'histoire complète. Une entrée réécrite en silence aurait fait disparaître la raison du report.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Décision orale | « on avait dit que » | écrire l'entrée avant d'agir |
| Approbation implicite | le silence vaut accord | exiger un propriétaire et une date |
| Historique réécrit | l'entrée d'origine disparaît | ajouter une révocation, ne pas effacer |
| Preuve non datée | impossible de savoir ce qui a été vu | joindre commande, artefact et classe |
| Limite absente | la décision autorise tout | lister les effets non autorisés |
| Repli fictif | artefact introuvable en incident | vérifier le repli avant d'appliquer |

## Méthode reproductible

1. **Écrire la proposition dans le journal avant l'action.** Identifiant, propriétaire, date, périmètre.
2. **Nommer le propriétaire, la date et le périmètre exact.** Un seul responsable, une fenêtre de temps bornée.
3. **Joindre la preuve et sa classe d'évidence.** E0 à E6 ; ne pas promouvoir en silence.
4. **Énoncer explicitement les effets non autorisés.** Ce que la décision ne permet pas fait partie de la décision.
5. **Vérifier le repli avant d'appliquer.** L'artefact de retour existe et a été essayé.
6. **Conserver l'entrée d'origine si la décision est révoquée.** Ajouter une entrée liée, avec motif.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Un changement est vert en local et quelqu'un propose de le fusionner. Quels champs doivent être remplis avant que l'action cesse d'être une proposition ?

<details><summary>Auto-évaluation</summary>Propriétaire, date, périmètre, preuve locale datée, limite explicite et repli vérifié. Une pipeline verte ne désigne ni le propriétaire de la décision ni la fenêtre d'autorisation. Ajoute la distinction entre fusionner et publier.</details>

## Artefacts et qualification

Les livrables sont le journal daté, l'entrée de décision complète et la trace de réversibilité. La qualification exige que toute décision publiée nomme propriétaire, date, périmètre et preuve, et qu'une décision révoquée conserve son historique.

**Limites.** Ce chapitre propose une discipline de décision, pas un contrat juridique ni une garantie de conformité. Un journal ne prouve pas que son auteur disposait de l'autorité qu'il revendique ; l'autorité reste une question distincte, traitée au chapitre 02.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple une décision prise par deux propriétaires qui se contredisent, ou une révocation qui arrive après l'application.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
