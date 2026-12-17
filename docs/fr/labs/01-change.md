---
id: lab-change
title: Atelier A — Modification qualifiée
duration: 25
status: draft
category: lab
method_id: EC-L01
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
# Atelier A — Qualifier une modification

**Scénario fictif :** un composant d'interface doit changer d'ancrage pendant une transition, sans perdre son état ni exécuter une action privilégiée. Tu vas qualifier une modification en séparant ce qui est prouvé de ce qui est seulement visible.

## Ce que tu vas produire

| Étape | Production attendue |
|---|---|
| 1. Mandat | Délimiter paths, HEAD, interdictions |
| 2. Contrat | Définir cible, interruption, cycle de vie et autorité |
| 3. Oracle | Faire échouer un test sur interruption/reprise |
| 4. Implémentation | Réaliser une tranche minimale dans un worktree |
| 5. Vérification | Tests unitaires, intégration, captures, diff |
| 6. Publication | Séparer preuve comportementale et marketing |

Chaque ligne correspond à une preuve distincte. Un mandat n'est pas un test ; un contrat n'est pas une capture ; une capture n'est pas une preuve d'unicité. Le piège principal est qu'une animation visuellement convaincante peut masquer une action déclenchée deux fois : l'oracle doit isoler cette causalité.

## Exécuter le support

Depuis la racine du dépôt, sans installation ni modèle :

```bash
python3 examples/change_lab.py --broken
# expected exit 1 — AssertionError: expected one r1 action, got ['r1', 'r1']
python3 examples/change_lab.py
# expected exit 0 — {"actions": ["r1"], "denied_action_count": 0, "target": "left"}
python3 scripts/test_labs.py
# expected exit 0
```

[Télécharger le support](/examples/change_lab.py). Le script ne lit aucun dépôt réel, n'écrit aucun fichier et n'ouvre aucun réseau. Il imite une transition avec deux demandes `r1` et `r2` : la version fautive rejoue `r1` après l'interruption ; la version corrigée déduplique `r1` et refuse `r2`.

## Méthode opérationnelle

1. **Écrire le mandat.** Commit, fichiers autorisés, interdictions (pas de réseau, pas de push), oracle attendu.
2. **Écrire le contrat.** États `idle`, `moving`, `denied`, `done` ; identité `request_id` ; qui possède l'action.
3. **Préparer le RED.** Exécuter le cas négatif et vérifier que l'échec nomme le doublon d'action, pas une erreur d'import.
4. **Corriger au minimum.** La correction ne touche que la déduplication ; le reste du composant reste inchangé.
5. **Vérifier le GREEN.** Même entrée, même commande ; le cas positif produit une seule action et zéro action refusée.
6. **Clore avec les preuves.** Commandes, sorties, codes de retour, HEAD et diff borné.

## Observation et exercice

Le cas fautif répète `r1` après interruption ; le cas corrigé déduplique `r1` et refuse `r2`. Change les cibles et ajoute une identité indépendante : prédis la liste d'actions avant d'exécuter.

<details><summary>Critères de réussite</summary>Aucun changement de production ; un contrat d'interruption explicite ; un test qui prouve l'unicité des actions ; un jeu de preuves horodatées ; un rollback démontrable. Le RED échoue sur le doublon, jamais sur un environnement cassé.</details>

## Preuves, limites et nettoyage

Conserve commandes, sorties, codes de retour et HEAD. Ces supports n'exécutent aucune action système ni moteur graphique, et ne certifient aucune API externe. Un PASS prouve le scénario fictif et la causalité du test, pas la continuité d'une vraie interface graphique.
