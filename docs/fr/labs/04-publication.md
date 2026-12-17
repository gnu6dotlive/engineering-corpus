---
id: lab-publication
title: Atelier D — Artefact verrouillé et refus fail-closed
duration: 30
status: draft
category: lab
method_id: EC-L04
classification: recommendation
prerequisites:
- Python 3.10+
- Chapitres 05, 10 et 11
artifacts:
- Bundle fictif déterministe
- Verrou avec empreinte, révision et nombre de documents
- Journaux des trois refus explicites
success_criteria:
- Le cas valide réussit avec deux documents.
- Trois mutations du verrou échouent avec un motif explicite et un code non nul.
references:
- artifact-hash
- fail-closed
---
# Atelier D — Artefact verrouillé et refus fail-closed

**Scénario fictif :** un consommateur reçoit un petit bundle sémantique et un verrou. Il doit accepter les octets exacts, puis refuser trois altérations sans deviner d'où vient l'écart.

## Exécuter hors réseau
```bash
python3 examples/publication_lab.py
python3 examples/publication_lab.py --broken-digest
python3 examples/publication_lab.py --broken-revision
python3 examples/publication_lab.py --broken-count
```

[Télécharger le support](/examples/publication_lab.py). Le script n'écrit aucun fichier, n'ouvre aucun réseau et n'utilise que des documents fictifs. Il affiche une ligne JSON : `PASS` avec le nombre de documents et l'empreinte, ou `REFUSED` avec le motif et l'empreinte calculée.

## Méthode opérationnelle
1. Calculer l'empreinte SHA-256 des octets sérialisés du bundle.
2. Comparer cette empreinte à celle du verrou ; un écart est un refus immédiat.
3. Vérifier que la révision source épinglée est celle attendue, pas une chaîne quelconque de 40 caractères.
4. Vérifier que le nombre de documents du verrou égal le nombre réel de documents.
5. N'accepter le bundle qu'après ces trois contrôles, dans cet ordre.

## Exercice et contre-exemple
Prédis le motif de refus pour chaque mutation avant de l'exécuter. Une empreinte correcte ne prouve pas que la révision est la bonne ; une révision correcte ne prouve pas que la liste de documents est complète. Les trois contrôles ne sont pas interchangeables.

<details><summary>Auto-évaluation</summary>Le cas valide retourne `PASS` avec `documents: 2`. Les trois mutations retournent un code non nul et respectivement `digest mismatch`, `source revision mismatch` et `document count mismatch`. Aucun contrôle ne répare silencieusement le verrou.</details>

## Qualification et limites
Un PASS prouve le scénario fictif et l'ordre des contrôles, pas la sécurité d'un consommateur réel. Le support ne vérifie ni signature, ni transport, ni permissions d'hébergement ; il ne remplace pas une qualification de déploiement.
