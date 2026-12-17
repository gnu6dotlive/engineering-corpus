---
id: in-gnu6-moteur
title: in.gnu6 — moteur de scènes
status: draft
category: studio
---
# in.gnu6 — moteur de scènes

**Rôle.** Moteur **headless** de scènes, d'espace et de topologies : « une scène, plusieurs projections, une seule autorité sémantique ».

| | |
|---|---|
| **Dépôt public** | <https://github.com/gnu6dotlive/in.gnu6> |
| **Statut** | Recherche — `2026.10.0-research` |
| **Contrat** | `contracts/TRONC_COMMUN.md`, `CONTRACT.md`, `QUESTLOG.md` |

## Périmètre

Le noyau TypeScript maintient scène partagée, relations, hiérarchies, coordonnées, contraintes, temps
déterministe, dynamique et observations reproductibles. Les renderers observent et projettent ; les
produits gardent leurs intentions métier. Noyau MQ-00→MQ-15 ratifiés pour le mandat documenté ;
renderer navigateur de référence PixiJS/WebGL ; Vulkan natif en recherche (GPU-05, preuves locales
partielles).

Gates : `npm run check` (format, lint, typecheck, tests), `npm run test:browser`,
`npm run test:performance`.

Points ouverts : **CP03 HYBRID-60 OPEN** (latence entrée-à-photon, audit, gates non clos) ; pas d'API
publique stable ni de publication npm.

## Documentation

- `README.md`, `AGENTS.md`, `CONTRACT.md`, `QUESTLOG.md`
- `contracts/TRONC_COMMUN.md`, `docs/`, `docs/evidence/`, `experiments/`

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [blob.in — surface native Wayland](blob-in.html)
