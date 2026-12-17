---
id: 08-hygiene
title: Hygiène, release & rollback
duration: 15
status: draft
category: core
method_id: EC-M08
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- Inventaire Git ; hashes des travaux préservés ; log d’ascendance ; artefact précédent
  et candidat ; résultat du repli.
success_criteria:
- L’atelier C démontre la conservation des octets et la divergence de deux branches.
  Il ne simule pas tous les sous-modules, conflits, fichiers ignorés ou hooks d’un
  dépôt réel.
references:
- git-worktree
- git-merge-base
---
# Hygiène, release & rollback

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

L'hygiène n'est pas un grand nettoyage final : c'est un ensemble de gates continus qui empêchent un état inconnu de devenir une livraison. Un changement de branche peut abandonner du travail non committé ; un build vert peut pointer vers un artefact différent de celui qui sera livré ; un déploiement sans repli testé peut transformer une erreur en incident. Ce chapitre relie trois pratiques souvent séparées : protéger l'arbre de travail, qualifier un artefact, préparer le retour arrière.

La règle centrale est que **`merge` ne signifie pas `deploy`**. Une fusion approuve un diff ; une release produit un artefact avec provenance, décision humaine et repli ; un déploiement rend cet artefact accessible. Chaque étape a son propre gate.

## L'hygiène est un gate continu

| Fréquence | Gate | Preuve |
|---|---|---|
| chaque diff | format, lint, diff-check, secrets | sortie + statut |
| chaque tranche | tests ciblés + adjacents | environnement + commandes |
| chaque jalon | invariants, API diff, doc | rapport de qualification |
| mensuelle | licences, dépendances, sécurité | inventaire/version |
| pré-release | artefacts, signatures/sha256, rollback | gate signé |
| post-release | santé, observabilité, réversibilité | trace d'exploitation |

### Dépendances

Introduire une dépendance seulement avec justification, licence, provenance, version contrôlée, plan de suppression et évaluation d'autorité (réseau, fichiers, processus). Ne pas mettre à jour silencieusement une dépendance critique : un changement de version peut modifier un comportement sans modifier une ligne du dépôt.

### Release séparée

`merge` ne signifie pas `deploy`. Une release exige son propre paquet, une preuve de provenance, la décision humaine et une stratégie de repli testée. Un tag ou un numéro de version n'est pas une preuve : l'artefact doit porter son empreinte et la révision exacte qui l'a produit.

### Protéger les octets avant de muter

Avant tout changement de branche, de worktree ou de rebase, inventorier : `HEAD`, l'index, les fichiers suivis et non suivis, les worktrees. Un fichier sale n'est pas une gêne à effacer : c'est un travail à préserver. Utiliser un worktree séparé pour la tranche suivante ; ne jamais utiliser `reset --hard` ou `clean -fd` comme prévol.

## Exemple travaillé : l'arbre sale de Courier

Courier a une modification indexée, une modification non indexée et une note non suivie. Une nouvelle tranche doit partir d'une baseline explicite sans déplacer ni committer ce travail. L'inventaire avant/après montre :

```text
HEAD           : 9c1e4b7
index          : tracked.txt (staged)
worktree       : tracked.txt (modified), notes.txt (untracked)
sha256 before  : tracked.txt 3f2a…, notes.txt 7b91…
sha256 after   : tracked.txt 3f2a…, notes.txt 7b91…
worktree add   : ../courier-slice @ 9c1e4b7 (clean)
```

Le worktree `../courier-slice` partage les objets et les refs du dépôt mais possède son propre index et son propre répertoire de travail. Les octets sales restent dans le worktree d'origine, intacts. La divergence est vérifiée dans les deux sens avec `git merge-base --is-ancestor` : la nouvelle branche descend de la baseline, l'ancienne n'est pas son ancêtre. Un nom de branche identique ne prouve pas un commit identique : comparer les identifiants exacts.

Pour la release, l'artefact candidat est construit depuis un checkout propre, son SHA-256 est enregistré, et le repli est répété sur une copie fictive avant toute exposition. Si le build n'est pas reproductible, la promotion est bloquée : on fige les dépendances, on compare en environnement propre et on produit un nouvel artefact.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Nettoyage forcé | `reset --hard` pour un état « propre » | préserver les octets, travailler ailleurs |
| Branche = commit | même nom, commit différent | comparer les identifiants exacts |
| Build non reproductible | résultat différent selon la machine | figer dépendances, comparer en propre |
| Merge = deploy | une fusion déclenche la production | gate de release séparé |
| Repli jamais testé | retour arrière impossible en incident | répéter le repli sur copie fictive |
| Dépendance flottante | version changée sans trace | version contrôlée et inventaire |

## Méthode reproductible

1. **Inventorier HEAD, index, fichiers suivis/non suivis et worktrees.** Noter les hashes des fichiers sales.
2. **Conserver les octets avant mutation.** Ne pas committer ni supprimer le travail non lié.
3. **Partir d'une baseline explicite.** Un worktree propre au commit épinglé.
4. **Vérifier l'ascendance dans les deux sens.** `--is-ancestor` : code 0 pour vrai, 1 pour faux, autre code = erreur.
5. **Qualifier l'artefact final.** Empreinte, provenance, révision source, décision humaine.
6. **Répéter le repli sur une copie fictive.** Mesurer le retour à l'état précédent avant d'en avoir besoin.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Un build vert mais non reproductible est prêt à être déployé. Quelle décision ?

<details><summary>Auto-évaluation</summary>Bloquer la promotion, figer les dépendances, comparer le résultat en environnement propre et produire un nouvel artefact vérifié. Garder l'ancien artefact pour retour arrière. Un build vert qui ne se reproduit pas n'est pas une preuve de livraison.</details>

## Artefacts et qualification

Les livrables sont l'inventaire Git, les hashes des travaux préservés, le log d'ascendance, l'artefact précédent et l'artefact candidat, et le résultat du repli. La qualification exige que l'atelier C démontre la conservation des octets et la divergence de deux branches.

**Limites.** L'atelier C ne simule pas tous les sous-modules, conflits, fichiers ignorés ou hooks d'un dépôt réel. Le chapitre ne remplace pas une procédure d'incident ni une politique de sauvegarde.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple un hook pre-push qui modifie l'arbre, ou un artefact construit depuis un répertoire ignoré.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
