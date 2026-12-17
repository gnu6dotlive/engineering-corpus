---
id: 02-authority
title: Autorité & agents
duration: 14
status: draft
category: core
method_id: EC-M02
classification: proposed-principle
prerequisites:
- Bases de Git
- Lire le résultat d’un test
artifacts:
- Table de capacités ; cas autorisé, refusé et expiré ; trace de zéro écriture pour
  les refus.
success_criteria:
- Chaque cas refusé conserve le fichier témoin byte pour byte. La trace ne démontre
  que les opérations instrumentées, pas l’absence de toute sortie réseau.
references:
- git-worktree
---
# Autorité & agents

> Statut : brouillon méthodologique, à adapter — non ratifié dans les projets consommateurs.

## Ce que ce chapitre installe

Un agent qui parle avec assurance n'obtient aucun droit additionnel. L'**autorité** est un objet vérifiable : une capacité bornée qui nomme un sujet, une ressource, des opérations permises, une durée et une trace. Ce chapitre montre comment écrire ces octrois, comment les vérifier au point d'exécution, et pourquoi un agent — humain ou logiciel — ne peut ni étendre son propre mandat ni approuver son propre résultat.

La distinction centrale est simple : une capacité décrit ce qui est **permis**, pas ce qui est **souhaitable**. « L'agent devrait seulement lire » est une intention ; « lecture autorisée sur `docs/**`, écriture refusée, expiration 2026-12-20T12:00Z » est une capacité.

## Les zones d'autorité

| Zone | Exemples | Règle |
|---|---|---|
| Observation | lire fichiers, inspecter tests | aucune mutation |
| Proposition | produire patch isolé | aucune intégration |
| Mutation bornée | écrire chemins autorisés | audit du diff |
| Intégration | fusionner une branche | gate distinct |
| Publication | push public, DNS, déploiement | approbation dédiée |

```mermaid
flowchart TD
  H[Opérateur] --> G[Octroi explicite]
  G --> A[Agent local ou distant]
  A --> R[Lecture limitée]
  A --> P[Proposition isolée]
  P --> V{Revue indépendante}
  V -->|approuvé| M[Mutation ou intégration bornée]
  V -->|refusé| S[Arrêt]
```

Chaque zone est une frontière, pas une étape automatique. Passer de « proposition » à « mutation bornée » demande un nouvel octroi ; passer de « mutation » à « publication » en demande un autre encore. Le même acteur peut occuper plusieurs zones, mais jamais avec un seul droit implicite.

### Anatomie d'une capacité

Une capacité complète tient en six champs : **sujet** (qui agit), **ressource** (quoi), **opérations** (lire, écrire, exécuter, publier), **conditions** (chemins, environnement, heure), **expiration** (date UTC ou fin de tâche), **preuve** (où la décision et le refus sont journalisés). Un champ manquant rend la capacité ininterprétable ; il faut alors refuser par défaut.

### Interdiction des permissions transitives

La permission d'écrire dans un worktree n'autorise ni `main`, ni push, ni manipulation de clés, ni approbation de son propre résultat. Un sous-processus hérite des droits de son parent seulement si l'octroi le dit explicitement ; un outil tiers, un plugin ou un hook ne crée jamais de droit nouveau.

### Frontières LLM

Le point d'entrée Copilot n'est pas une preuve que les prompts restent locaux. Avant toute lecture de secrets ou de code privé, vérifier le fournisseur réel, les points de sortie réseau, la télémétrie, les extensions, les processus enfants et les logs. Un test sans trafic sortant observé ne démontre pas que le fournisseur est local : il démontre seulement que ce test-là n'a rien vu.

## Exemple travaillé : Courier et le rapport

Le composant fictif Courier veut écrire un rapport. Son agent possède un droit de lecture sur le dépôt et rien d'autre. La demande « génère le rapport » ne crée pas un droit d'écriture : l'agent produit une proposition de rapport, qui reste hors du dépôt tant qu'un humain ne l'a pas acceptée.

Si le propriétaire accorde une mutation bornée, l'octroi ressemble à ceci :

```text
grant G-07
subject     : agent-courier
resource    : worktree courier @ 4f2a1c
operations  : write
conditions  : examples/report.txt uniquement ; pas de réseau ; pas de push
expires     : 2026-12-20T12:00:00Z
evidence    : trace d'exécution + hash avant/après
```

Trois cas de test sont exigés. Le cas **autorisé** écrit `examples/report.txt` avant l'expiration. Le cas **refusé** tente `src/report.py` : le fichier témoin reste identique octet pour octet. Le cas **expiré** réutilise le même octroi après l'échéance : le refus est journalisé sans recopier le contenu protégé. La trace prouve les opérations instrumentées ; elle ne prouve pas l'absence de toute sortie réseau non observée.

## Contre-exemples et modes d'échec

| Mode d'échec | Symptôme | Correction |
|---|---|---|
| Contrôle dans l'interface | un bouton caché tient lieu de contrôle d'accès | vérifier le droit à la frontière d'exécution |
| Vérification trop tôt | droit contrôlé avant une attente, réutilisé après expiration | revérifier au moment de l'opération |
| Droit implicite | « l'agent a lu, donc il peut écrire » | nommer chaque opération |
| Journal trop bavard | le refus recopie un secret | journaliser le motif, pas la charge |
| Approbation par l'auteur | l'agent fusionne son propre diff | revue indépendante obligatoire |

Le cas le plus subtil est l'expiration : un octroi valide au début d'une tâche longue peut expirer pendant l'attente. Un système qui vérifie une seule fois à l'entrée laisse passer des écritures après l'échéance. La règle est de vérifier au point d'exécution, à chaque opération.

## Méthode reproductible

1. **Lister ressource, opération et expiration.** Écrire la capacité avant de l'accorder ; si un champ manque, refuser.
2. **Vérifier le droit au point d'exécution.** Pas seulement à l'entrée du processus : au moment où l'opération est tentée.
3. **Refuser par défaut les opérations absentes.** Une opération non listée n'est pas « probablement permise ».
4. **Distinguer proposition et publication.** Un patch local n'est ni une fusion ni un push ; chacun demande son propre octroi.
5. **Journaliser le refus sans recopier les données protégées.** Le motif et l'identifiant suffisent ; le secret reste hors du journal.
6. **Tester les trois cas.** Autorisé, refusé, expiré — avec un fichier témoin dont le hash est comparé avant et après.

**Responsabilités :** l'auteur propose et enregistre les résultats ; le relecteur critique l'oracle ; le propriétaire du projet décide de l'adoption.

## Exercice

Dessine les droits d'un agent qui peut modifier `examples/` mais pas `src/`, et montre les tests sans utiliser le réseau.

<details><summary>Auto-évaluation</summary>Les permissions doivent nommer `examples/**`, refuser `src/**`, interdire réseau et push, et limiter la durée du mandat. Les logs constituent des traces, pas des délégations. Vérifie aussi le cas où l'agent tente un chemin relatif qui remonte hors de `examples/`.</details>

## Artefacts et qualification

Les livrables sont une table de capacités, les cas autorisé, refusé et expiré, et une trace montrant zéro écriture pour les refus. La qualification exige que chaque cas refusé conserve le fichier témoin octet pour octet et que l'expiration soit vérifiée à l'exécution.

**Limites.** La trace ne démontre que les opérations instrumentées, pas l'absence de toute sortie réseau. Ce chapitre ne certifie ni un fournisseur LLM, ni une configuration réelle, ni une conformité réglementaire.

## Exercice de transfert

Applique la méthode au service fictif Courier. Produis les artefacts ci-dessus, puis invente un cas qui invalide une conclusion trop large — par exemple un lien symbolique dans `examples/` qui pointe vers `src/`, ou un agent qui contourne le journal.

<details><summary>Critères d’auto-évaluation</summary>Le cas est fictif et reproductible ; la baseline est nommée ; la procédure et le résultat attendu sont explicites ; un échec est conservé ; la conclusion cite les artefacts et leurs limites. Si un critère manque, corrige avant de déclarer la méthode appliquée.</details>
