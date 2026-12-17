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

## Ce que ce chapitre installe

Publier une seule langue puis promettre une traduction crée deux éditions inégales : la version anglaise devient une annexe, les corrections n'arrivent que d'un côté, et les liens divergent. Ce chapitre montre comment traiter le bilinguisme comme une propriété vérifiable — la **parité** — et comment exporter un document vers un consommateur sans lui livrer de HTML exécutable.

Deux mécanismes distincts : la parité porte sur les champs verrouillés (identifiant, statut, durée, classification, références, routes) ; l'export sémantique transporte un arbre de nœuds autorisés, avec une empreinte et une révision. La prose peut différer entre les langues ; l'autorité du document ne doit pas différer.

## Deux langues dès la première édition

| Champ | Règle de parité |
|---|---|
| Identifiant et méthode | Égaux entre locales |
| Statut et classification | Égaux entre locales |
| Références | Mêmes identifiants, définis dans chaque langue |
| Routes | Même forme, préfixée de la locale |
| Contenu interne | Absent des deux côtés |

### Frontmatter strict

Le frontmatter n'est pas une décoration : il porte l'identité du document, sa preuve, sa date et sa source. Un champ manquant ou divergent doit bloquer l'export plutôt que d'être comblé par une valeur par défaut. Un statut `draft` d'un côté et `adopted` de l'autre est une divergence d'autorité, pas une faute de frappe.

### Arbre sémantique

Un export destiné à un consommateur ne transporte pas de HTML exécutable. Seuls les nœuds et attributs autorisés passent ; script, style, iframe, gestionnaire d'événement et lien `javascript:` sont refusés. L'artefact est trié de façon déterministe et emporté avec son empreinte. Le consommateur vérifie cette empreinte, la révision source et le nombre de documents ; toute divergence échoue fermé.

## Exemple travaillé : la fiche de Courier

Une page FR cite un chemin de poste de travail ; la page EN ne le cite pas. Le contrôle doit échouer des deux côtés, pas seulement dans la langue où le motif a été remarqué. De même, si la page FR référence `decision-journal` et la page EN seulement `reversibility`, la parité des références échoue même si les deux textes semblent équivalents.

```text
parity_report — gnosix
locales          : fr, en
locked fields    : id, status, duration, classification, references
divergence       : en.references missing decision-journal
internal pattern : fr line 12 matches /home/
result           : REFUSED (2 findings)
```

Le rapport nomme la locale et le champ ; il ne corrige pas. Corriger automatiquement une divergence de statut reviendrait à choisir l'autorité à la place du propriétaire. Le contrôle bloque, l'auteur tranche, puis relance.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Traduction partielle | une page EN vide ou absente | exiger la paire avant publication |
| Statut divergent | FR `adopted`, EN `draft` | bloquer, faire trancher le propriétaire |
| Références asymétriques | une référence définie d'un seul côté | définir dans les deux langues |
| Motif interne | un chemin ou un hôte privé fuit | lint des deux langues, refus fermé |
| Contrôle unilingue | seul FR analysé | exécuter le même lint partout |
| Export exécutable | script ou gestionnaire d'événement dans le bundle | liste blanche de nœuds et attributs |

## Méthode reproductible

1. **Écrire les deux sources avec le même identifiant et les mêmes champs verrouillés.** Le frontmatter est la première preuve de parité.
2. **Définir chaque référence dans les deux langues.** Une référence manquante est une divergence, pas un détail.
3. **Convertir les liens internes en routes locales valides.** Les liens wiki ou chemins relatifs sont résolus ou refusés.
4. **Exécuter le même lint sémantique sur toutes les locales.** Même liste blanche, mêmes motifs internes.
5. **Produire un artefact déterministe et en verrouiller l'empreinte.** Tri stable, révision source, nombre de documents.
6. **Refuser toute divergence de parité au lieu de la corriger silencieusement.** Le rapport nomme le champ et la locale.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Une page FR cite un chemin local absent de la page EN. Le contrôle unilingue EN passe-t-il ? Que doit faire le gate ?

<details><summary>Auto-évaluation</summary>Le contrôle EN passe, mais le contrôle FR échoue ; le gate doit refuser la paire entière et nommer la locale fautive. Un contrôle qui ne lit qu'une langue ne prouve pas la parité. Ajoute le cas d'un statut divergent entre les deux langues.</details>

## Artefacts et qualification

Les livrables sont les sources FR/EN appariées, le bundle sémantique déterministe et le rapport de parité des champs verrouillés. La qualification exige que chaque document possède une paire de locale avec des identifiants égaux et qu'aucun chemin interne, hôte privé ou motif d'agent n'apparaisse dans le contenu public.

**Limites.** La parité structurelle ne prouve pas l'égalité de qualité des deux rédactions. Elle garantit seulement que les faits verrouillés et les routes restent comparables. Le chapitre ne certifie aucune traduction humaine ni aucune conformité linguistique.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple une page EN qui ajoute une section absente en FR, ou un export qui omet un document d'une locale.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
