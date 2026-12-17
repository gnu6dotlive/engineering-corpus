---
id: 11-bilingual
title: Parité bilingue et export sémantique
duration: 14
status: draft
category: core
method_id: EC-M11
classification: recommendation
prerequisites:
- Chapitres 06 et 10
artifacts:
- Sources FR/EN appariées
- Bundle sémantique déterministe
- Rapport de parité des champs verrouillés
success_criteria:
- Chaque document possède une paire de locale et des identifiants égaux.
- Aucun chemin interne, hôte privé ou motif d'agent n'apparaît dans le contenu public.
references:
- locale-parity
- semantic-bundle
---
# Parité bilingue et export sémantique

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Deux langues dès la première édition
Publier une seule langue puis promettre une traduction crée deux éditions inégales. La parité porte sur les champs verrouillés : identifiant, statut, durée, classification, références et chemins de routes. La prose peut différer ; l'autorité du document ne doit pas différer.

| Champ | Règle de parité |
|---|---|
| Identifiant et méthode | Égaux entre locales |
| Statut et classification | Égaux entre locales |
| Références | Mêmes identifiants, définis dans chaque langue |
| Routes | Même forme, préfixée de la locale |
| Contenu interne | Absent des deux côtés |

### Frontmatter strict
Le frontmatter n'est pas une décoration : il porte l'identité du document, sa preuve, sa date et sa source. Un champ manquant ou divergent doit bloquer l'export plutôt que d'être comblé par une valeur par défaut.

### Arbre sémantique
Un export destiné à un consommateur ne transporte pas de HTML exécutable. Seuls les nœuds et attributs autorisés passent ; script, style, iframe, gestionnaire d'événement et lien `javascript:` sont refusés. L'artefact est trié de façon déterministe et emporté avec son empreinte.

### Exemple de contrôle
Une page FR cite un chemin de poste de travail ; la page EN ne le cite pas. Le contrôle doit échouer des deux côtés, pas seulement dans la langue où le motif a été remarqué.

<details><summary>Auto-évaluation</summary>Comparer les champs verrouillés, résoudre toutes les routes locales, analyser chaque document avec la même liste blanche et rechercher les motifs internes dans les deux langues. Un contrôle unilingue ne prouve pas la parité.</details>

## Problème traité
Une traduction partielle ou un export approximatif peut faire croire que les deux langues ont la même autorité alors qu'elles ne contiennent pas les mêmes faits.

## Méthode reproductible
1. Écrire les deux sources avec le même identifiant et les mêmes champs verrouillés.
2. Définir chaque référence dans les deux langues.
3. Convertir les liens internes en routes locales valides.
4. Exécuter le même lint sémantique sur toutes les locales.
5. Produire un artefact déterministe et en verrouiller l'empreinte.
6. Refuser toute divergence de parité au lieu de la corriger silencieusement.

## Qualification et limites
La parité structurelle ne prouve pas l'égalité de qualité des deux rédactions. Elle garantit seulement que les faits verrouillés et les routes restent comparables.
