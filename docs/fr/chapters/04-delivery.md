---
id: 04-delivery
title: Tranches & vérification
duration: 12
status: draft
category: core
method_id: EC-M04
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- Log RED attendu ; log GREEN ; test adjacent ; diff borné ; manifeste de tranche.
success_criteria:
- RED échoue sur la propriété ciblée et GREEN passe sur la même entrée. Cette causalité
  ne remplace pas une revue des cas absents ni une validation de production.
references:
- python-unittest
---
# Tranches & vérification

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Une tranche commence avec un oracle qui échoue **pour la raison attendue**, se poursuit par le changement minimal qui le fait passer, et se termine par des preuves enregistrées. Ce cycle, souvent résumé `RED → GREEN → preuve`, est une discipline de causalité : il montre que le test mesure le changement, et pas un environnement favorable.

Un `GREEN` sans contrôle d'environnement ne suffit pas. Un `RED` provoqué par un import absent ne prouve rien sur le tri. Ce chapitre montre comment rendre la boucle vérifiable : prévol, oracle causal, correction minimale, tests adjacents, revue et clôture. Il montre aussi ses limites : un test vert ne dit rien des cas qu'il ne couvre pas.

## RED → GREEN → preuve

```mermaid
flowchart LR
  A[Baseline] --> R[Test rouge causal]
  R --> I[Changement minimal]
  I --> G[Tests verts]
  G --> P[Preuves + comparaison]
  P --> C{Gate de revue}
  C -->|échec| R
  C -->|pass| D[Docs et clôture]
```

| Gate | Minimum observé |
|---|---|
| Prévol | statut Git + outils et versions |
| Causalité | échec initial attendu |
| Correction | tests ciblés verts |
| Non-régression | tests adjacents + lint |
| Qualité | diff-check + sécurité |
| Clôture | commit, limitations, preuve |

### Ce qu'est un RED causal

Un test rouge est causal quand son échec pointe la propriété visée et pas un accident de l'environnement. Trois conditions : le test s'exécute jusqu'à l'assertion (pas d'erreur d'import ni de fixture manquante), le message d'échec nomme la propriété (`[urgent, urgent, normal]` attendu, `[urgent, normal, urgent]` obtenu), et l'état initial échoue de façon reproductible sur la même entrée.

### Isolation

Un worktree ou une sandbox par tranche indépendante. Ne pas transformer `main` en banc de test. Ne jamais faire d'un CI distant la seule preuve de reproductibilité : la CI peut attester un état déjà prouvé localement, pas remplacer la preuve locale. Un environnement local décrit (versions, variables, commande) rend le résultat relisible.

## Exemple travaillé : le trieur de Courier

Courier reçoit `[urgent, normal, urgent]` et doit produire `[urgent, urgent, normal]` en conservant l'ordre relatif des urgents. L'oracle cible deux propriétés : le tri par priorité et la stabilité.

```python
def test_urgent_then_normal():
    assert sort_notifications([("urgent", 1), ("normal", 2), ("urgent", 3)]) == [
        ("urgent", 1), ("urgent", 3), ("normal", 2)
    ]
```

Le prévol enregistre le commit `4f2a1c`, `git status --short` vide, Python et pytest versions. Le test échoue sur la version fautive avec l'ordre `[urgent(1), normal(2), urgent(3)]` : l'assertion compare les identités, pas seulement le nombre d'éléments. Un premier échec dû à `ModuleNotFoundError` aurait été un faux RED : on répare l'environnement avant de conclure.

Après la correction minimale dans `src/sort.py`, le test ciblé passe, puis les tests adjacents (tri déjà existant, entrées vides, priorités inconnues) et le lint. Le diff ne touche que `src/sort.py` et `tests/test_sort.py`. La clôture enregistre la commande exacte, les codes de sortie, le diff et la limite : « le tri des priorités inconnues n'est pas traité ici ».

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| RED accidentel | import manquant, fixture absente | réparer l'environnement, relancer |
| Test tautologique | le test appelle la même fonction que le code | écrire l'attendu à la main |
| Oracle incomplet | compte deux callbacks sans examiner leurs identités | asserter les identités et l'ordre |
| GREEN local non décrit | versions et commande inconnues | consigner environnement et commande |
| CI seule preuve | « ça passe sur le runner » | rejouer localement et comparer |
| Diff élargi | le correctif touche un module voisin | isoler dans une autre tranche |

Le test tautologique mérite une attention particulière : `assert sort(x) == sorted(x, key=...)` reproduit l'implémentation et passe toujours. L'oracle doit être écrit à partir de l'attendu métier, avec des valeurs choisies pour discriminer.

## Méthode reproductible

1. **Capturer le prévol.** Commit, `git status`, versions d'outils, variables utiles.
2. **Écrire un oracle sur les identités et l'ordre.** L'attendu est écrit à la main, pas recalculé par le code testé.
3. **Exécuter la version fautive.** Vérifier que l'échec vient de la propriété ciblée et noter le message exact.
4. **Appliquer la correction minimale.** Un seul objectif par tranche ; tout le reste part dans une autre tranche.
5. **Exécuter les cas adjacents.** Tests voisins, lint, diff-check ; consigner les résultats.
6. **Enregistrer commandes, codes de sortie et diff.** Un lecteur doit pouvoir rejouer la tranche sans deviner.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Écris un gate qui échoue si le nombre d'événements attendus change. Identifie un cas où ce gate serait insuffisant.

<details><summary>Auto-évaluation</summary>Le nombre seul manque des identités : vérifier également l'inventaire trié ou un digest et expliquer pourquoi une exemption doit être causalement prouvée. Par exemple, deux événements d'identités différentes peuvent produire le même compte qu'une paire dupliquée.</details>

## Artefacts et qualification

Les livrables sont le log RED attendu, le log GREEN, le test adjacent, le diff borné et le manifeste de tranche. La qualification exige que RED échoue sur la propriété ciblée et que GREEN passe sur la même entrée.

**Limites.** Cette causalité ne remplace ni une revue des cas absents ni une validation de production. Un test vert sur un scénario fictif ne prouve pas le comportement du système réel sous charge, ni la qualité des données d'entrée.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple une entrée vide, ou un urgent dont la date de création change l'ordre attendu.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
