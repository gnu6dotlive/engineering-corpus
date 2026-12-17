---
id: lab-api
title: Atelier B — API vérifiable
duration: 25
status: draft
category: lab
method_id: EC-L02
classification: recommendation
prerequisites:
- Python 3.10+
- Chapitres 01–06
artifacts:
- Logs RED/GREEN
- Conclusion bornée
success_criteria:
- Échec attendu du cas négatif ; code 0 pour le cas positif
references:
- python-unittest
---
# Atelier B — Publier une API sans hallucination

**Scénario fictif :** un agent produit une page SDK à partir d'une bibliothèque fictive. Tu vas vérifier que la documentation décrit une surface réelle et que chaque symbole cité existe dans l'inventaire du commit cible.

## Ce que tu vas produire

| Étape | Production attendue |
|---|---|
| 1. Inventaire | Exports publics extraits du commit cible |
| 2. Statut | `public-stable`, `public-experimental` ou `internal` par interface |
| 3. Proposition | Guide rédigé à partir de l'inventaire (LLM optionnel) |
| 4. Validation | Symbole inconnu refusé, exemple connu exécuté |
| 5. Preuve | Chaque affirmation reliée à E1, E2 ou supérieure |
| 6. Édition | FR + EN, liens réciproques, notes de version |

## Exécuter le support

Depuis la racine du dépôt, sans installation ni modèle :

```bash
python3 examples/api_lab.py --symbol Queue.morph_to
# expected exit 1 — unknown symbol: Queue.morph_to; inventory: ['Queue.enqueue']
python3 examples/api_lab.py
# expected exit 0 — {"example": ["parcel"], "exports": ["Queue.enqueue"], "symbol": "Queue.enqueue"}
python3 scripts/test_labs.py
# expected exit 0
```

[Télécharger le support](/examples/api_lab.py). Le script extrait un inventaire minimal par AST depuis une bibliothèque fictive et compare le symbole demandé. Aucun réseau, aucun accès cloud, aucun fichier écrit.

## Méthode opérationnelle

1. **Épingler le commit et extraire les exports publics.** Pour un projet Rust, `rustdoc` et extraction d'API avec une toolchain épinglée ; pour le support Python, AST.
2. **Déclarer le statut de chaque interface.** Un label explicite par surface ; l'absence de label bloque la publication.
3. **Faire produire une proposition de guide.** Par un LLM local isolé si disponible, sinon directement depuis l'inventaire ; le modèle n'a jamais autorité sur la liste des symboles.
4. **Compiler et exécuter un exemple minimal.** Le code du document est lancé, pas seulement relu.
5. **Relier toute affirmation à une preuve.** Type E1, E2 ou supérieure adaptée ; pas de promotion silencieuse.
6. **Produire FR + EN.** Liens réciproques, notes de version, mêmes symboles et même commit.

## Observation et exercice

Le cas négatif demande `Queue.morph_to`, absent de l'inventaire AST ; le cas positif utilise `Queue.enqueue` et vérifie son résultat. Ajoute un export fictif et son exemple, puis une signature inconnue. Le support Python réduit les prérequis ; le transfert vers Rust exige une preuve séparée avec toolchain épinglée.

<details><summary>Critères de réussite</summary>Pas de symboles inventés, aucun accès cloud implicite, exemples qui compilent, classification publiée avec limites et revue humaine documentée.</details>

## Preuves, limites et nettoyage

Conserve commandes, sorties, codes de retour et HEAD. Le RED doit échouer sur le symbole inconnu, jamais sur un environnement cassé. La compilation seule ne prouve ni l'ergonomie ni la stabilité future de l'API ; le support ne certifie aucun SDK distribué.
