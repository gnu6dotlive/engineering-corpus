---
id: 01-mandate
title: Mandat & découpage
duration: 12
status: draft
category: core
method_id: EC-M01
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- MANDATE.md avec baseline, droits, oracle, exclusions et échéance ; inventaire des
  fichiers avant/après.
success_criteria:
- Le diff ne touche que le trieur ; le test vérifie l’ordre et la stabilité ; le propriétaire
  accepte explicitement le périmètre. Un inventaire de chemins seul ne prouve pas
  la qualité du tri.
references:
- git-worktree
---
# Mandat & découpage

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Une demande n'est pas une capacité d'action. Entre « peux-tu améliorer le tri des notifications ? » et un travail que l'on peut accepter ou refuser, il manque une pièce : le **mandat**. Le mandat lie un objectif à un état de référence, à des droits bornés et à des critères de clôture observables. Sans lui, l'auteur travaille sur une interprétation, le relecteur juge une autre interprétation, et personne ne peut dire si le résultat est celui qui était demandé.

Ce chapitre donne la forme minimale d'un mandat, la façon de découper un programme en tranches vérifiables, et les gates qui empêchent une tranche de commencer sur des inconnues dangereuses ou de finir sur une liste de tâches. Il ne remplace ni le contrat juridique, ni la spécification produit : il rend le travail **discutable**.

## Pourquoi un mandat ?

Un objectif sans cadre se dilate. « Améliorer le tri » autorise à réécrire le stockage, à changer le format d'entrée, à déployer plus tôt. À l'inverse, un mandat trop étroit bloque le travail utile. Le bon mandat est celui qu'un tiers peut relire sans connaître la conversation d'origine : il nomme le point de départ, ce qui est permis, ce qui est interdit, comment on saura que c'est fini.

| Dimension | Question à résoudre | Pièce requise |
|---|---|---|
| Baseline | Quel dépôt, commit et worktree ? | Empreinte + `git status` |
| Périmètre | Quelles zones peut-on modifier ? | Chemins autorisés et exclusions |
| Autorité | Qui peut lire, écrire, exécuter ou publier ? | Octroi explicite, borné |
| Gate | Que signifie succès/échec ? | Tests RED/GREEN, résultats attendus |
| Sortie | Quels livrables peuvent être produits ? | Patch, preuve, doc, décision |
| Interdictions | Qu'est-ce qui arrête la tranche ? | Liste explicite de non-droits |
| Échéance | Jusqu'à quand le mandat vaut-il ? | Date ou condition d'expiration |

La baseline n'est pas un détail administratif : sans commit exact, une preuve devient intraçable dès que la branche bouge. Les interdictions ne sont pas une politesse : elles transforment une limite implicite en critère vérifiable. L'échéance empêche un mandat ancien d'être réutilisé pour un travail nouveau.

### Unités de travail

Un **programme** contient des chantiers ; un **chantier** contient des tranches causales ; une **tranche** possède un seul objectif vérifiable. Cette hiérarchie évite de confondre une liste de tâches avec une preuve de réalisation.

- **Programme** : « rendre le tri des notifications fiable » — plusieurs chantiers, plusieurs semaines.
- **Chantier** : « stabiliser l'ordre des urgents » — un ensemble de tranches liées par une même cause.
- **Tranche** : « garantir que deux urgents conservent leur ordre relatif » — un oracle, un diff borné, un résultat reproductible.

Une tranche qui touche au stockage et au tri en même temps n'est pas une tranche : c'est deux chantiers déguisés. La découper permet de dire quel diff a causé quel effet.

### Gate d'entrée et gate de sortie

Une tranche peut commencer seulement si les inconnues dangereuses sont identifiées. Les hypothèses sont permises, mais elles restent marquées comme telles : « on suppose que l'ordre d'entrée est stable » est une hypothèse, pas un fait vérifié. Le gate d'entrée liste ces hypothèses et le moyen de les tester ; le gate de sortie exige les preuves prévues et l'acceptation explicite du périmètre.

## Exemple travaillé : le trieur de notifications de Courier

Courier, service fictif, reçoit des notifications et les affiche dans l'ordre `[urgent, normal, urgent]`. La demande initiale est : « améliorer le tri ». Le mandat rédigé pour la tranche ressemble à ceci :

```text
MANDATE.md — tranche T-014
Baseline      : dépôt courier @ commit 4f2a1c, worktree propre
Objectif      : les urgents conservent leur ordre relatif ; sortie [urgent, urgent, normal]
Périmètre     : src/sort.py, tests/test_sort.py
Exclusions    : src/storage.py, migrations/, configuration de production
Autorité      : écrire dans le worktree ; exécuter pytest ; aucun réseau, aucun push
Oracle        : test_sort.py::test_urgent_stability et test_urgent_then_normal
Arrêt         : si le stockage doit changer, la tranche s'arrête et un amendement est demandé
Échéance      : 2026-12-20 ou fin de la tranche
Propriétaire  : équipe notifications (accepte le diff)
```

Le mandat rend trois choses visibles. D'abord le périmètre exact : deux fichiers, pas le dépôt. Ensuite l'interdiction qui compte : toucher au stockage invalide la tranche, même si le tri devient plus simple. Enfin l'oracle : un test d'ordre et de stabilité, pas une impression visuelle.

Le diff accepté ne modifie que `src/sort.py` et `tests/test_sort.py`. L'inventaire avant/après le confirme. Le propriétaire écrit « périmètre accepté » sur le commit. La preuve est complète ; elle ne dit rien de la qualité du reste du service, et le mandat ne le prétend pas.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Verbe vague | « améliorer », « optimiser », « moderniser » | remplacer par une entrée, une sortie et un oracle |
| Baseline absente | preuve rattachée à une branche mouvante | épingler le commit et le worktree |
| Périmètre élastique | le diff touche un fichier non listé | arrêter, demander un amendement traçable |
| Oracle absent | le relecteur juge au style | écrire le test avant de coder |
| Interdiction implicite | « il était évident de ne pas toucher au stockage » | écrire l'exclusion dans le mandat |
| Mandat sans échéance | un accord d'octobre autorise un travail de décembre | dater ou rattacher à la fin de la tranche |

Le glissement le plus fréquent n'est pas malveillant : une nouvelle exigence arrive en cours de route et agrandit le mandat sans trace. La réponse n'est pas de refuser tout changement, mais d'exiger un amendement daté qui nomme la nouvelle limite et la nouvelle preuve.

## Méthode reproductible

1. **Épingler la baseline.** Relever le commit, la branche, le worktree et `git status`. Si l'arbre est sale, noter les fichiers concernés sans les modifier.
2. **Formuler l'objectif en une phrase vérifiable.** Une entrée, une sortie attendue, une propriété à préserver. Bannir les verbes d'appréciation.
3. **Borner le périmètre.** Lister les chemins autorisés et, séparément, les exclusions explicites.
4. **Déclarer les droits.** Lire, écrire, exécuter, publier : chaque droit est nommé ou refusé. Un droit d'écrire n'implique ni push ni fusion.
5. **Écrire l'oracle avant le travail.** Un test qui échoue pour la bonne raison sur l'état initial, et qui passe après le changement minimal.
6. **Nommer le propriétaire et l'échéance.** Le propriétaire est celui qui peut accepter ou refuser le diff ; l'échéance borne la validité du mandat.
7. **Prévoir l'arrêt.** Si une condition sort du périmètre, la tranche s'arrête et un amendement est demandé. Un arrêt documenté est un résultat, pas un échec.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Rédige un `MANDATE.md` pour un composant fictif de notification : implémenter une nouvelle méthode de tri sans toucher au service de stockage. Ajoute trois interdictions explicites.

<details><summary>Auto-évaluation</summary>Ton mandat doit nommer un commit, un périmètre de fichiers, les interdictions, un test déterministe, un critère d'arrêt et une sortie inspectable. Il ne doit pas autoriser tacitement le déploiement. Vérifie qu'un lecteur qui n'a pas assisté à la conversation peut dire, sans poser de question, ce qui est permis et ce qui est exclu.</details>

## Artefacts et qualification

Le livrable est un `MANDATE.md` daté, accompagné de l'inventaire des fichiers avant/après et du résultat des tests. La qualification exige que le diff reste dans le périmètre, que l'oracle couvre la propriété demandée et que le propriétaire accepte explicitement le périmètre.

Un inventaire de chemins seul ne prouve pas la qualité du tri : il montre où le code a changé, pas si le comportement est correct. À l'inverse, un test vert hors périmètre ne prouve pas que le mandat a été respecté. Les deux pièces sont nécessaires.

**Limites.** Ce chapitre décrit une discipline de travail, pas une garantie de résultat. Un mandat bien écrit ne compense ni un oracle faible ni une spécification fausse. Il rend simplement les désaccords visibles avant qu'ils ne deviennent des reprises coûteuses.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple une entrée contenant deux notifications strictement identiques, ou une exigence de tri qui dépend du fuseau horaire.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
