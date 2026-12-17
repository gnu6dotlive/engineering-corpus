---
id: 06-documentation
title: Documentation & SDK
duration: 14
status: draft
category: core
method_id: EC-M06
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- Inventaire d’exports ; exemple exécutable ; erreurs de symbole ; références et édition
  cible.
success_criteria:
- L’atelier B bloque le symbole inconnu et exécute l’exemple connu. La compilation
  seule ne prouve ni l’ergonomie ni la stabilité future de l’API.
references:
- diataxis
- python-unittest
---
# Documentation & SDK

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

La documentation ne crée pas une API. Elle décrit ce qui existe dans un artefact versionné, avec un statut explicite. Quand un guide mentionne un symbole absent du code, le lecteur ne peut pas compiler son exemple ; quand un tutoriel promet une stabilité que le code n'a jamais eue, la documentation devient une source de dette. Ce chapitre montre comment distinguer les genres documentaires, extraire la surface réelle, refuser un symbole inconnu et publier FR/EN ensemble.

La règle de base est simple : **aucun document ne promeut une API**. Un guide, un tutoriel ou une page de référence décrivent une surface ; seul le code et son contrat décident de ce qui est public, expérimental ou interne.

## Quatre genres, quatre autorités

| Type | Source de vérité | Vérification |
|---|---|---|
| API Rust | signatures publiques et `rustdoc` | doctests, API diff |
| SDK d'intégration | guides + exemples versions ciblées | compilation/contrats |
| Protocole réseau | schéma réellement exposé | tests de contrat |
| Architecture | décisions et frontières | liens vers code et ADR |
| Runbook | opérations autorisées | répétition contrôlée |

Une **référence** décrit la surface compilée ; un **guide** explique la composition ; un **tutoriel** exerce l'apprentissage ; un **runbook** régit l'exploitation. Ces genres n'ont pas la même autorité éditoriale : un runbook n'est pas une promesse d'API, un tutoriel n'est pas une référence exhaustive, et un guide ne peut pas inventer un export.

```mermaid
flowchart LR
  SRC[Code versionné] --> EXT[Extraction déterministe]
  EXT --> LLM[Proposition LLM locale]
  LLM --> VAL[Tests + symboles + liens]
  VAL --> HUM[Revue éditoriale]
  HUM --> WEB[Site statique FR/EN]
```

### Labels obligatoires

`public-stable`, `public-experimental`, `internal`, `deprecated`, `retired`. Un label est une déclaration de compatibilité, pas une décoration : `public-stable` promet qu'une rupture suivra un cycle de dépréciation ; `public-experimental` dit qu'aucune stabilité n'est acquise. Documentation publiée ≠ engagement de compatibilité : l'absence de label est un défaut, pas un neutre.

### Extraction avant rédaction

Avant d'écrire, extraire : la liste des exports publics au commit cible, les signatures, les types d'erreur, les exemples exécutables et les tests qui les couvrent. Cette extraction est déterministe ; elle ne dépend ni d'un modèle ni d'un résumé. Un LLM peut proposer une rédaction, jamais la liste des symboles.

## Exemple travaillé : la file de Courier et le symbole inventé

Un agent rédige une page de guide pour une bibliothèque fictive `Queue`. Il écrit : « appelez `Surface::morph_to` pour changer d'ancrage ». L'inventaire d'exports, extrait du commit cible, contient `Queue.enqueue`, `Queue.dequeue`, `Queue.len` et rien d'autre. Le validateur compare chaque symbole cité à l'inventaire : `Surface::morph_to` est inconnu, la publication est bloquée.

```text
validate_doc.py — rapport
target commit : 9c1e4b7
symbols cited : Queue.enqueue, Queue.dequeue, Surface::morph_to
inventory     : Queue.enqueue, Queue.dequeue, Queue.len
result        : REFUSED — unknown symbol Surface::morph_to (guide/queue.md:14)
```

L'exemple `Queue.enqueue` est ensuite extrait dans un fichier compilable et exécuté. Le guide ne passe que si le symbole existe **et** si l'exemple tourne. La compilation seule ne prouve ni l'ergonomie ni la stabilité future de l'API : elle prouve que le texte décrit une surface réelle au commit épinglé.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Symbole inventé | le lecteur ne compile pas l'exemple | extraction déterministe + validation |
| Inventaire d'un autre commit | le symbole existait avant, plus maintenant | épingler l'inventaire au commit cible |
| Label manquant | impossible de savoir si l'API est stable | exiger un label par surface |
| Tutoriel sans exemple exécutable | le lecteur ne peut pas vérifier | extraire et exécuter l'exemple |
| FR seul | l'édition EN diverge en silence | maintenir FR/EN ensemble |
| Runbook dans la référence | l'opérationnel contamine le contrat | séparer les genres |

## Méthode reproductible

1. **Choisir le genre.** Référence, tutoriel, guide ou runbook ; l'autorité éditoriale en découle.
2. **Épingler la version cible.** Commit ou tag exact ; l'inventaire est produit sur cet état.
3. **Extraire les exports.** Liste déterministe des symboles publics et de leurs signatures.
4. **Associer chaque symbole utilisé à l'inventaire.** Un symbole absent bloque la publication.
5. **Exécuter l'exemple.** Le code du document est compilé et lancé, pas seulement relu.
6. **Distinguer comportement observé et statut de compatibilité.** Le résultat du test ne promeut pas le label.
7. **Maintenir FR/EN ensemble.** Les deux langues partagent les mêmes symboles, le même commit et le même statut.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Un agent invente `Surface::morph_to` dans un guide. Définir l'automate qui bloque sa publication.

<details><summary>Auto-évaluation</summary>Extraire symboles depuis HEAD cible, valider liens et importer un exemple compilable ; un nom inconnu provoque un échec. L'agent n'a pas le pouvoir de promouvoir l'API. Ajoute le cas d'un exemple qui compile mais dont le symbole a été déprécié.</details>

## Artefacts et qualification

Les livrables sont un inventaire d'exports, un exemple exécutable, les erreurs de symbole et les références de l'édition cible. La qualification exige que l'atelier B bloque le symbole inconnu et exécute l'exemple connu.

**Limites.** La compilation seule ne prouve ni l'ergonomie ni la stabilité future de l'API. Ce chapitre ne certifie aucun SDK distribué : il décrit une méthode de vérification documentaire.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple un guide qui reste vrai pour `Queue.enqueue` mais faux pour une surcharge ajoutée dans une autre langue, ou une version dépréciée encore citée.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
