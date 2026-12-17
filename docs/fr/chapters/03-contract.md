---
id: 03-contract
title: Architecture & contrats
duration: 14
status: draft
category: core
method_id: EC-M03
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- CONTRACT.md ; table de transitions ; exemple exécutable de l’atelier A ; journal
  des identités d’action.
success_criteria:
- Une demande valide produit une action unique ; une demande refusée n’en produit
  aucune. Le modèle pédagogique ne prouve pas la continuité d’un vrai moteur graphique.
references:
- python-unittest
---
# Architecture & contrats

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Une architecture se reconnaît moins à ses boîtes qu'à ce que chaque boîte **refuse** de faire. Une bibliothèque fournit des capacités ; un profil compose des politiques et des comportements ; une surface présente une vue ; l'autorité décide si une action peut s'exécuter. Ces catégories ne sont pas interchangeables, et les mélanger produit des systèmes où la permission se cache dans une animation et où la donnée invente sa propre provenance.

Ce chapitre montre comment écrire un **contrat d'interface** qui rend ces frontières explicites : entrées, sorties, erreurs, propriété, cycle de vie, concurrence, annulation, dépréciation et niveau de surface. Il donne aussi un cas concret, le menu animé qui déclenche une action, pour montrer où placer la permission et ce que devient l'animation quand l'action est refusée.

## Séparer les responsabilités

| Responsabilité | Exemple de contrat | Refus explicite |
|---|---|---|
| Géométrie | rectangles et transformations typées | ne décide pas du contenu |
| Mouvement | chronologie, interruption, continuité | ne signe pas d'action système |
| Rendu | projection visible de l'état | n'invente pas la source de données |
| Contenu | état et identité des éléments | ne détermine pas une permission |
| Événements | ordre et causalité | ne dépasse pas un grant |
| Data providers | provenance, cadence, erreur | n'autorise pas une mutation |
| Policy/actions | vérification des capacités | n'impose pas un thème UI |

La colonne « refus explicite » est la plus importante. Un composant qui ne sait pas ce qu'il ne fait pas finit par le faire : le renderer lance l'action « parce qu'il est là », le provider met en cache une donnée qui devait expirer, le mouvement décide qu'un clic vaut approbation.

### Le contrat d'interface en neuf champs

| Champ | Question | Exemple |
|---|---|---|
| `inputs` | Que reçoit le composant, sous quels types et invariants ? | `request_id`, `target`, `grant` |
| `outputs` | Que produit-il, dans quel ordre ? | événement `done` unique ou `denied` |
| `errors` | Quelles erreurs sont publiques, lesquelles internes ? | `denied` est un état, pas une exception |
| `ownership` | Qui possède l'action et son identité ? | l'orchestrateur, pas le renderer |
| `lifecycle` | Quels états, quelles transitions permises ? | `idle → moving → done / denied` |
| `concurrency` | Que se passe-t-il en cas de doublon ? | même `request_id` = même action |
| `cancellation` | Comment annuler sans effet résiduel ? | annuler avant `done` ne produit rien |
| `deprecation` | Comment retirer une surface ? | annonce, période, remplacement |
| `surface` | `public-stable`, `public-experimental`, `internal` ? | explicite, jamais déduit du nom |

Un contrat qui omet la concurrence laisse passer deux actions pour une demande. Un contrat qui omet l'annulation laisse une animation « annulée » produire quand même son effet. Chaque champ manquant est une décision prise par défaut par le code, pas par l'auteur.

### Exemple de transition

Lorsqu'une surface change d'ancrage pendant un mouvement, expliciter le point de départ observé, l'état cible, la règle d'interruption et les invariants géométriques. Une animation visuellement fluide n'est pas une preuve de correction des responsabilités : elle montre que le pixel a bougé, pas que l'action a été autorisée une seule fois.

## Exemple travaillé : le menu animé de Courier

Un menu fictif s'ouvre, se déplace et propose « Exporter ». L'utilisateur clique ; le menu demande l'exécution d'une action. Trois questions structurent le contrat.

1. **Où placer la permission ?** À la frontière d'exécution, dans l'orchestrateur qui possède le `grant`. La courbe d'animation ne vérifie jamais un droit : elle ne fait que refléter un état.
2. **Que devient l'animation si l'action est refusée ?** Le refus est un état métier explicite (`denied`) que le rendu peut afficher ; le menu revient à sa position initiale sans lancer de processus.
3. **Que se passe-t-il si l'utilisateur clique deux fois pendant l'interruption ?** Le second clic réutilise ou rejette le même `request_id` ; il ne crée pas une seconde action.

```text
CONTRACT.md — menu Exporter
inputs      : request_id (uuid), target (chemin autorisé), grant (capacité)
outputs     : done(request_id) | denied(request_id, reason)
states      : idle → moving → done | denied
ownership   : orchestrateur ; le renderer ne crée jamais d'action
concurrency : request_id identique ⇒ une seule action ; doublon ignoré
cancellation: avant done, annule sans effet ; après done, aucun rappel
surface     : public-experimental
```

Le journal des identités d'action montre une seule entrée `done` pour deux clics rapprochés, et zéro entrée pour un clic refusé. C'est cela, la preuve de contrat : pas la fluidité de l'animation, mais l'unicité et le refus.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Renderer souverain | le renderer lance l'action à chaque frame | déplacer la permission à la frontière d'exécution |
| Retry sans identité | un nouvel essai contourne la déduplication | conserver `request_id` dans le retry |
| Refus non modélisé | l'action refusée laisse une animation « terminée » | ajouter l'état `denied` au contrat |
| Annulation cosmétique | l'élément disparaît, l'effet persiste | spécifier l'annulation avant `done` |
| Contrat implicite | la concurrence est « gérée quelque part » | écrire la règle dans le contrat |

## Méthode reproductible

1. **Nommer les états.** `idle`, `moving`, `denied`, `done` ; chaque transition a une condition d'entrée et une sortie.
2. **Préciser les entrées.** `request_id` et `target` typés ; une entrée invalide est refusée avant tout effet.
3. **Décider qui possède l'action.** Un seul propriétaire ; les autres composants observent ou projettent.
4. **Spécifier doublons et annulation.** Même identité = même action ; annuler avant `done` ne produit aucun effet.
5. **Écrire des oracles.** Interruption, refus et reprise : chaque cas vérifie le nombre d'actions et leur identité.
6. **Déclarer la surface.** `public-stable`, `public-experimental` ou `internal`, et la règle de dépréciation.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Un menu animé veut lancer un processus. Où placer la permission ? Que devient l'animation si l'action est refusée ?

<details><summary>Auto-évaluation</summary>La permission est vérifiée à la frontière d'exécution, non dans la courbe d'animation. Le refus est un état métier explicite que le rendu peut refléter sans attribuer d'autorité au composant visuel. Ajoute le cas du double clic et celui de l'annulation pendant le mouvement.</details>

## Artefacts et qualification

Les livrables sont un `CONTRACT.md`, une table de transitions, l'exemple exécutable de l'atelier A et le journal des identités d'action. La qualification exige qu'une demande valide produise une action unique et qu'une demande refusée n'en produise aucune.

**Limites.** Le modèle pédagogique ne prouve pas la continuité d'un vrai moteur graphique, ni les conditions de course d'un framework réel. Il prouve la cohérence du contrat sur les cas testés.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple un retry qui change de cible mais conserve son identité, ou une annulation qui arrive après `done`.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
