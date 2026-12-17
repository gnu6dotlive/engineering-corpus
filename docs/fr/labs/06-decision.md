---
id: lab-decision
title: Atelier F — Décision journalisée
duration: 25
status: draft
category: lab
method_id: EC-L06
classification: recommendation
prerequisites:
- Python 3.10+
- Chapitres 01, 02 et 09
artifacts:
- Décision fictive à six champs
- Journal conservant l'entrée d'origine
- Journaux des trois refus explicites
success_criteria:
- "La décision valide réussit avec six champs et une entrée de journal."
- "Trois mutations échouent avec un motif explicite : propriétaire, repli, historique réécrit."
references:
- decision-journal
- reversibility
---
# Atelier F — Décision journalisée

**Scénario fictif :** une décision doit nommer son propriétaire, sa date, son périmètre, sa preuve, sa limite et son repli. Le contrôle refuse toute décision incomplète et toute réécriture de l'entrée d'origine.

## Ce que tu vas produire

| Étape | Production attendue |
|---|---|
| 1. Décision | Six champs obligatoires complets |
| 2. Date | Format `AAAA-MM-JJ` vérifié |
| 3. Périmètre | Limite explicite, pas de portée illimitée |
| 4. Repli | Artefact de retour nommé avant application |
| 5. Révocation | Nouvelle entrée, historique conservé |
| 6. Trace | Ligne JSON reproductible pour chaque cas |

## Exécuter hors réseau

```bash
python3 examples/decision_lab.py
# expected exit 0 — {"fields": 6, "journal": 1, "status": "PASS"}
python3 examples/decision_lab.py --missing-owner
# expected exit 1 — {"reasons": ["missing owner"], "status": "REFUSED"}
python3 examples/decision_lab.py --no-fallback
# expected exit 1 — {"reasons": ["missing fallback"], "status": "REFUSED"}
python3 examples/decision_lab.py --rewrite
# expected exit 1 — {"reasons": ["history rewritten"], "status": "REFUSED"}
```

[Télécharger le support](/examples/decision_lab.py). Le script n'écrit aucun fichier et n'ouvre aucun réseau. Il affiche une ligne JSON : `PASS` avec le nombre de champs et d'entrées, ou `REFUSED` avec les motifs de refus.

## Méthode opérationnelle

1. Vérifier les six champs obligatoires : propriétaire, date, périmètre, preuve, limite, repli.
2. Contrôler le format de la date ; une chaîne quelconque n'est pas une date.
3. Refuser un périmètre illimité : une décision sans limite n'est pas bornée.
4. Exiger un repli nommé avant l'application.
5. En cas de révocation, ajouter une entrée ; ne jamais réécrire l'entrée d'origine.
6. Rejouer le contrôle après amendement humain, sans réparation automatique.

## Exercice et contre-exemple

Prédis le motif de refus de chaque mutation. Une preuve datée ne remplace pas un propriétaire ; un repli nommé n'autorise pas un périmètre illimité ; une décision révoquée qui efface son origine n'est plus contestable.

<details><summary>Auto-évaluation</summary>Le cas valide retourne `PASS` avec `fields: 6` et `journal: 1`. Les mutations retournent un code non nul et respectivement `missing owner`, `missing fallback` et `history rewritten`. Aucun contrôle ne complète silencieusement la décision.</details>

## Qualification et limites

Un PASS prouve la discipline du scénario fictif, pas l'autorité réelle du propriétaire ni la qualité de la preuve. Le support ne vérifie ni signature, ni canal de publication, ni conformité juridique.
