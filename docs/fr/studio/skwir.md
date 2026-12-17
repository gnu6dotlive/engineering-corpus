---
id: skwir
title: skwir — gestionnaire de fichiers
status: draft
category: studio
---
# skwir — gestionnaire de fichiers

**Rôle.** Gestionnaire de fichiers expérimental en Rust (GPUI) : petit noyau, tout le reste en plugins, pilotable par humains, scripts et agents ; `skwir.org`, app id `org.skwir.skwir`.

| | |
|---|---|
| **Site** | <https://skwir.org> |
| **Dépôt public** | <https://github.com/skwir-org/skwir> |
| **Version publiée** | 0.3.1 (2026-11-05), GitHub et trois bases AUR |
| **Contrat** | `AGENTS.md`, `docs/PLAN.md`, `docs/STATUS-LOG.md`, `docs/adr/`, `justfile` |

## Périmètre

Principes (ADR-000) : toujours réactif (rien de bloquant sur le fil UI, tout diffuse et s'annule),
léger (mémoire et démarrage budgétés), sans état ni démon (un cache supprimable), exploite
l'environnement (vignettes, icônes, MIME, favoris, index), petit noyau, prêt pour les agents
(commandes en données, plans avant application, identité stable, provenance). Phases 0 à 4, 5a et
6 passent leurs gates. Windows et macOS sont packagés depuis Linux, jamais exécutés sur leur cible.

Gates locales (`just`) : `just ci-check`, `just release-check` avant packaging, `just bench-check`
(budgets). CI GitHub `.github/workflows/` (`ci.yml`, `full.yml`, `packages.yml`, `release.yml`).

Points ouverts : budgets dépassés au repos (103,8 Mio pour 100 ; première image 147 ms pour 150 ms) ;
Phase 5b bloquée faute de Mac/Windows ; gates des Maps/Notes non clos ; CI hébergée réduite aux essentiels.

## Architecture et interfaces

- Gestionnaire de fichiers Rust/GPUI : petit noyau, tout le reste en plugins ; pilotable par humains, scripts et agents.
- Principes ADR-000 : toujours réactif, léger, sans état ni démon, exploite l'environnement, petit noyau, prêt pour les agents.
- Gates locales : `just ci-check`, `just release-check`, `just bench-check` ; CI GitHub `ci.yml`, `full.yml`, `packages.yml`, `release.yml`.
- Packaging Windows et macOS depuis Linux.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Version 0.3.1 (2026-11-05), GitHub et trois bases AUR | Budgets dépassés au repos (103,8 Mio pour 100 ; première image 147 ms pour 150 ms) |
| Phases 0 à 4, 5a et 6 passent leurs gates | Phase 5b bloquée faute de Mac/Windows |
| Gates de build, release et budgets | Gates des vues Maps et Notes non clos ; CI hébergée réduite aux essentiels |

## Documentation

- `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `CHANGELOG.md`
- `docs/PLAN.md`, `docs/STATUS-LOG.md`, `docs/adr/`, `docs/HELP-WANTED.md`, `docs/RELEASING.md`
- `justfile`, `flake.nix`, `tools/release/`, `tools/build/`, `tools/package/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Phases 0 à 4, 5a et 6 passent leurs gates ; Windows et macOS sont packagés depuis Linux. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `docs/PLAN.md`, `docs/STATUS-LOG.md`, `docs/adr/` et `justfile`.
- **Gates.** `just ci-check`, `just release-check` avant packaging, `just bench-check` pour les budgets.
- **Limite.** Budgets dépassés au repos ; Phase 5b bloquée faute de matériel cible ; gates des vues Maps et Notes non clos.

## Voir aussi

- [calix — gestionnaire de paquets Arch](calix.html)
- [gnosix — coquille de bureau](gnosix.html)
