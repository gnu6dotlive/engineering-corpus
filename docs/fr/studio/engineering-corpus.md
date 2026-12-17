---
id: engineering-corpus
title: engineering-corpus — corpus méthodologique
status: draft
category: studio
---
# engineering-corpus — corpus méthodologique

**Rôle.** Corpus public **gnu.in.labs** « Méthodologie ouverte · Hygiène de la pensée · Local-first · Preuves reproductibles · FR/EN » : mandats, frontières d'autorité, architecture, tranches, vérification, évidence reproductible, documentation, discipline de release.

| | |
|---|---|
| **Dépôt public** | <https://github.com/tension-atoi/engineering-corpus> |
| **Hub de documentation** | <https://docs.gnu6.live> |
| **Statut éditorial** | `DRAFT / ADOPTION_PENDING` |
| **Contrat** | `README.md`, `METHOD.md`, `CONTRIBUTING.md`, `justfile`, `docs/contracts/`, `docs/catalog.json` |

## Périmètre

Le corpus est un projet d'étude public et inspectable ; son premier curriculum couvre le génie
logiciel collaboratif, avec exemples fictifs. Le hub de documentation `docs.gnu6.live` expose le
corpus indépendamment versionné (français à la racine, anglais sous `/en/`), avec progression
d'étude locale au navigateur. Le corpus n'est pas un standard adopté ni une certification ; la
direction produit au-delà de l'ingénierie est une intention, pas un contenu livré.

Gates : `just build`, `just check`, `just verify`, `just check-negative`, `just labs` ; recherches,
revues et expériences versionnées dans `research/`, `reviews/`, `evidence/`, `experiments/` ;
export PDF dans `exports/` ; déploiement dans `deployment/` et `DEPLOYMENT.md`.

## Architecture et interfaces

- Sources Markdown FR/EN sous `docs/`, catalogue `docs/catalog.json`, hub `docs/hub.json`, registres machine `docs/*.json`.
- Build déterministe hors ligne (`scripts/build.py`) ; gates `just build`, `just check`, `just verify`, `just check-negative`, `just labs`.
- Deux bundles sémantiques : `exports/gnu6-shell-documents.v1.json` (corpus) et `exports/gnu6-docs-content.v1.json` (corpus + fiches studio).
- Progression d'étude stockée uniquement dans le navigateur ; pas de compte, pas de télémétrie.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| 11 chapitres, 6 ateliers exécutables, 11 fiches studio FR/EN | Standard non adopté : `DRAFT / ADOPTION_PENDING` |
| Bundle canonique à 46 documents, empreinte vérifiée | Hôte `docs.gnu6.live` déclaré hors ligne |
| Contrôles négatifs du checker et du consommateur | Aucun SDK distribué ni API de production |

## Documentation

- `README.md`, `METHOD.md`, `CONTRIBUTING.md`
- `docs/` (contrats, expériences, diagrammes, preuves)
- `research/`, `reviews/`, `evidence/`, `exports/`, `deployment/`, `ops/federation/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Parcours porté à 11 chapitres et 4 ateliers ; bundle canonique à 46 documents. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `METHOD.md`, `docs/DOCS-SPLIT-01-ARCHITECTURE.md`, `exports/` et `evidence/`.
- **Gates.** `just build`, `just check`, `just verify`, `just check-negative`, `just labs`.
- **Limite.** Édition DRAFT / ADOPTION_PENDING : ni standard adopté ni certification. L’hôte `docs.gnu6.live` est déclaré hors ligne ; le build reste consultable sous `dist/`.

## Voir aussi

- [gnu6.live — le site public](gnu6-live-site.html)
- [prologue — vulgarisation des dépôts](prologue.html)
