---
id: 05-evidence
title: Preuves & vérité publique
duration: 16
status: draft
category: core
method_id: EC-M05
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- EVIDENCE.json ; échantillons bruts ; calcul de médiane ; phrase de portée bornée.
success_criteria:
- Un autre lecteur retrouve 10 ms avec les cinq valeurs. Ce calcul pédagogique n’est
  pas un benchmark réel ; cinq mesures ne suffisent pas à estimer une p95 fiable.
references:
- python-statistics
---
# Preuves & vérité publique

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Une affirmation publique n'a de valeur que si un lecteur peut retrouver ce qu'elle mesure, sur quel artefact, dans quel environnement et avec quelles limites. Une capture du bureau prouve une observation visuelle bornée ; un test Rust prouve un scénario exécutable ; un benchmark prouve une mesure reproductible **dans son environnement**. Aucun de ces éléments ne prouve la stabilité de toutes les API, ni la qualité d'un produit.

Ce chapitre propose un langage commun : des classes de preuve distinctes, une règle de publication qui relie chaque phrase forte à un enregistrement vérifiable, et une méthode de mesure qui refuse de confondre une impression avec une observation.

## Faire correspondre l'affirmation à sa preuve

| Classe | Nature | Exemple de preuve | Limite |
|---|---|---|---|
| E0 | Intention | mandat signé | aucune exécution |
| E1 | Statique | symbole + commit | aucune réussite runtime |
| E2 | Exécutable | test reproductible | scénario borné |
| E3 | Mesuré | médiane, dispersion, machine | environnement limité |
| E4 | Observé | trace/screenshot daté | observation ponctuelle |
| E5 | Intégré | chemin causal multi-module | pas d'exploitation longue |
| E6 | Exploité | historique monitoré | pas de preuve universelle |

La règle est de ne jamais promouvoir une classe en silence. Un symbole présent dans le code (E1) ne devient pas « fonctionne » (E2) sans test exécuté ; un test vert (E2) ne devient pas « rapide » (E3) sans mesure ; une mesure (E3) ne devient pas « fiable en production » (E6) sans historique d'exploitation. Dans le doute, l'affirmation redescend à la classe la plus basse que la preuve soutient réellement.

### Règle de publication

Toute affirmation forte pointe vers un enregistrement avec `claim_id`, `source_commit`, date UTC, environnement, commande, code de sortie, hash d'artefact, limites et relecteur. La preuve expirée doit être revalidée. Un `claim_id` orphelin — une phrase qui cite une preuve absente ou introuvable — est un défaut de publication, pas un détail de mise en forme.

### Une mesure correcte

Publier la commande, le warmup, les répétitions, la machine, les limites CPU/GPU, la variance et les cas exclus. Ne pas confondre débit moyen et latence p95. Une moyenne calculée sur trois valeurs favorables n'est pas une mesure : c'est une sélection. La médiane et l'étendue décrivent l'échantillon ; elles ne remplacent pas une distribution quand l'échantillon est trop petit.

## Exemple travaillé : la latence de Beacon

Le rapport fictif Beacon annonce « latence générale : 9 ms » à partir d'un seul échantillon favorable. La première correction est de publier les cinq valeurs réellement observées : `[9, 10, 10, 11, 100]` ms. La médiane est `10 ms`, l'étendue `9–100 ms`. L'écart entre la médiane et le maximum est visible ; le lecteur peut contester.

Un enregistrement conforme ressemble à ceci :

```json
{
  "claim_id": "beacon-latency-2026-12-17",
  "class": "E3",
  "source_commit": "9c1e4b7",
  "observed_at": "2026-12-17T10:00:00Z",
  "environment": "linux-x86_64, 8 logical CPUs, no GPU, idle host",
  "command": "python3 bench.py --warmup 2 --samples 5",
  "samples_ms": [9, 10, 10, 11, 100],
  "median_ms": 10,
  "range_ms": [9, 100],
  "limitations": "five samples; one outlier retained; no p95 claimed; idle host only"
}
```

La phrase publique devient : « Sur cet hôte au repos, cinq échantillons après deux échauffements donnent une médiane de 10 ms et une étendue de 9 à 100 ms ; aucune p95 n'est estimée. » Elle est plus longue, mais elle ne peut pas être contredite par les données. L'outlier `100` n'est pas retiré : sans règle d'exclusion préalable, le retirer serait choisir son résultat.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Capture comme preuve universelle | « 2 % GPU idle » après une capture | reformuler en observation ponctuelle datée |
| Moyenne d'un seul bon échantillon | « latence 9 ms » | publier tous les échantillons, médiane et étendue |
| Outlier supprimé après coup | résultat plus flatteur | règle d'exclusion écrite avant la mesure |
| Benchmark sans environnement | machine et charge inconnues | décrire hôte, charge, versions |
| Confusion débit / latence | p95 comparée à une moyenne | nommer métrique et unité |
| Preuve périmée | commit d'il y a six mois | revalider ou abaisser la classe |

## Méthode reproductible

1. **Définir métrique, unité et population.** Ce qui est mesuré, sur quoi, pendant combien de temps.
2. **Figer code et environnement.** Commit, dépendances, machine, charge de fond, limites CPU/GPU.
3. **Effectuer un warmup puis au moins cinq répétitions.** Conserver la commande exacte et les codes de sortie.
4. **Conserver tous les échantillons.** Les valeurs aberrantes restent visibles ; une exclusion éventuelle obéit à une règle écrite avant la mesure.
5. **Calculer médiane et étendue.** Pour un petit échantillon, ne pas prétendre à une p95 ; pour un grand échantillon, décrire la méthode.
6. **Relier la phrase publique au manifeste et aux exclusions.** La phrase cite la classe, la date et la limite.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Un README affirme « 2 % GPU idle » après une seule capture. Quelle reformulation et quelle expérience exigées ?

<details><summary>Auto-évaluation</summary>Reformuler comme observation ponctuelle contextualisée. Exiger méthode, métrique définie, instrumentation, échantillons, machine, charge, référence et marge d'erreur avant une affirmation générale. Une capture unique reste une preuve E4, pas E3.</details>

## Artefacts et qualification

Les livrables sont un `EVIDENCE.json`, les échantillons bruts, le calcul de médiane et une phrase de portée bornée. La qualification exige qu'un autre lecteur retrouve `10 ms` avec les cinq valeurs fournies.

**Limites.** Ce calcul pédagogique n'est pas un benchmark réel ; cinq mesures ne suffisent pas à estimer une p95 fiable. Le chapitre ne fournit ni outil de profilage ni protocole statistique complet.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple un hôte partagé où la charge de fond change la médiane, ou un échantillon dont l'outlier est en réalité le comportement normal.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
