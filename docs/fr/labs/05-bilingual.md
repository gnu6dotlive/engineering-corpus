---
id: lab-bilingual
title: Atelier E — Parité bilingue
duration: 25
status: draft
category: lab
method_id: EC-L05
classification: recommendation
prerequisites:
- Python 3.10+
- Chapitres 06 et 11
artifacts:
- Paire FR/EN fictive
- Rapport des champs en divergence
- Journaux des trois refus explicites
success_criteria:
- La paire valide réussit avec deux locales et cinq champs verrouillés.
- Trois mutations échouent avec un motif explicite pour statut, références et motif interne.
references:
- locale-parity
- semantic-bundle
---
# Atelier E — Parité bilingue

**Scénario fictif :** deux documents appariés partagent leurs champs verrouillés mais leur prose diffère. Le contrôle doit détecter toute divergence de statut, de références ou tout motif interne, sans réparer silencieusement la paire.

## Ce que tu vas produire

| Étape | Production attendue |
|---|---|
| 1. Paire | Deux documents FR/EN avec identifiant commun |
| 2. Champs | `id`, `status`, `duration`, `classification`, `references` |
| 3. Comparaison | Divergence champ par champ, locale nommée |
| 4. Motifs | Lint des motifs internes sur les deux langues |
| 5. Refus | Trois mutations, trois rapports explicites |
| 6. Trace | Ligne JSON reproductible pour chaque cas |

## Exécuter hors réseau

```bash
python3 examples/bilingual_lab.py
# expected exit 0 — {"locales": 2, "locked_fields": 5, "status": "PASS"}
python3 examples/bilingual_lab.py --broken-status
# expected exit 1 — {"fields": ["status"], "status": "REFUSED"}
python3 examples/bilingual_lab.py --broken-reference
# expected exit 1 — {"fields": ["references"], "status": "REFUSED"}
python3 examples/bilingual_lab.py --internal-pattern
# expected exit 1 — {"fields": ["en:internal-pattern"], "status": "REFUSED"}
```

[Télécharger le support](/examples/bilingual_lab.py). Le script n'écrit aucun fichier et n'ouvre aucun réseau. Il affiche une ligne JSON : `PASS` avec le nombre de locales et de champs verrouillés, ou `REFUSED` avec la liste des champs en divergence.

## Méthode opérationnelle

1. Lire les cinq champs verrouillés : identifiant, statut, durée, classification, références.
2. Comparer chaque champ entre les deux locales, sans examiner la prose pour décider de l'autorité.
3. Analyser la prose des deux langues avec la même liste de motifs internes.
4. Refuser la paire entière dès qu'un champ diffère ou qu'un motif interne apparaît.
5. Conserver le rapport des divergences pour contestation ; ne pas corriger automatiquement.
6. Rejouer après correction humaine, avec la même commande.

## Exercice et contre-exemple

Prédis le champ rapporté pour chaque mutation avant de l'exécuter. Une prose identique ne prouve pas la parité si les références diffèrent ; un statut égal ne prouve pas l'absence de motif interne. Les trois contrôles sont complémentaires.

<details><summary>Auto-évaluation</summary>Le cas valide retourne `PASS` avec `locales: 2` et `locked_fields: 5`. Les mutations retournent un code non nul et respectivement `status`, `references` et `fr:internal-pattern` ou `en:internal-pattern`. Aucun contrôle ne réécrit la paire.</details>

## Qualification et limites

Un PASS prouve la parité structurelle du scénario fictif, pas la qualité équivalente des deux rédactions. Le support ne vérifie ni traduction humaine, ni accessibilité, ni cohérence éditoriale.
