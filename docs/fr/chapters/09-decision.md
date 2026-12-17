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

## La décision n'est pas un ton
Une proposition convaincante n'accorde aucun droit. Une décision est un acte daté, pris par un propriétaire identifié, dans un périmètre explicitement borné. Elle distingue ce qui a été observé, ce qui a été qualifié et ce qui reste une hypothèse.

| Champ | Question |
|---|---|
| Propriétaire | Qui assume la décision et sa révocation ? |
| Date et portée | Quand, pour quel dépôt, quelle branche, quelle fenêtre de temps ? |
| Preuve | Quelle commande, quel artefact, quel résultat ont été consultés ? |
| Limite | Quel effet la décision n'autorise-t-elle pas ? |
| Repli | Comment revenir en arrière sans effacer l'historique ? |

### Journal plutôt que mémoire
Conserver la décision dans un journal daté permet de contester une conclusion avec son contexte d'origine. Une décision révoquée reçoit une nouvelle entrée ; l'ancienne n'est pas réécrite. Une approbation implicite, un silence ou un canal informel ne constituent pas une décision.

### Réversibilité
Une décision réversible nomme son artefact de repli avant son application. Si aucun repli n'est possible, la décision exige une autorité explicite supplémentaire et une preuve de l'irréversibilité assumée.

### Exercice
Un changement est vert en local et quelqu'un propose de le fusionner. Quels champs doivent être remplis avant que l'action cesse d'être une proposition ?

<details><summary>Auto-évaluation</summary>Propriétaire, date, périmètre, preuve locale datée, limite explicite et repli vérifié. Une pipeline verte ne désigne ni le propriétaire de la décision ni la fenêtre d'autorisation.</details>

## Problème traité
Une décision orale ou tacite peut être invoquée plus tard avec un sens différent de celui qu'elle avait au moment où elle a été prise.

## Méthode reproductible
1. Écrire la proposition dans le journal avant l'action.
2. Nommer le propriétaire, la date et le périmètre exact.
3. Joindre la preuve et sa classe d'évidence.
4. Énoncer explicitement les effets non autorisés.
5. Vérifier le repli avant d'appliquer.
6. Conserver l'entrée d'origine si la décision est révoquée.

## Qualification et limites
Ce chapitre propose une discipline de décision, pas un contrat juridique ni une garantie de conformité. Un journal ne prouve pas que son auteur disposait de l'autorité qu'il revendique ; l'autorité reste une question distincte.
