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

## Architecture et interfaces

- Noyau TypeScript headless : scène partagée, relations, hiérarchies, coordonnées, contraintes, temps déterministe, dynamique, observations reproductibles.
- Les renderers observent et projettent ; les produits gardent leurs intentions métier ; renderer navigateur de référence PixiJS/WebGL.
- Contrats : `contracts/TRONC_COMMUN.md`, `CONTRACT.md`, `QUESTLOG.md`.
- Gates : `npm run check` (format, lint, typecheck, tests), `npm run test:browser`, `npm run test:performance`.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Noyau MQ-00→MQ-15 ratifié pour le mandat documenté | CP03 HYBRID-60 OPEN (latence entrée-à-photon, audit, gates non clos) |
| Renderer navigateur PixiJS/WebGL de référence | Vulkan natif en recherche (GPU-05, preuves locales partielles) |
| Gates check, browser et performance | Pas d'API publique stable ni de publication npm |

## Documentation

- `README.md`, `AGENTS.md`, `CONTRACT.md`, `QUESTLOG.md`
- `contracts/TRONC_COMMUN.md`, `docs/`, `docs/evidence/`, `experiments/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Noyau MQ-00→MQ-15 ratifié pour le mandat documenté ; renderer navigateur PixiJS/WebGL de référence. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `CONTRACT.md`, `QUESTLOG.md` et `contracts/TRONC_COMMUN.md`.
- **Gates.** `npm run check`, `npm run test:browser`, `npm run test:performance`.
- **Limite.** CP03 HYBRID-60 reste OPEN ; pas d’API publique stable ni de publication npm. Le renderer Vulkan est en recherche avec des preuves locales partielles.

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [blob.in — surface native Wayland](blob-in.html)
