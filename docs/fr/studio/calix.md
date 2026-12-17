---
id: calix
title: calix — gestionnaire de paquets Arch
status: draft
category: studio
---
# calix — gestionnaire de paquets Arch

**Rôle.** Une seule surface de bureau native (GPUI) pour toutes les sources de paquets Arch : dépôts officiels, AUR, Flatpak, AppImages, Cargo, NPM ; moteur Zig 0.16.

| | |
|---|---|
| **Dépôt public** | <https://github.com/gnu6dotlive/calix> |
| **Amont** | <https://github.com/Seafoam-Labs/Shelly-ALPM> |
| **Licence** | GPL-3.0-only |
| **Contrat** | `AGENTS.md`, `docs/ci.md`, `docs/calix-architecture.md`, `docs/legacy-references.md` |

## Périmètre

Frontend Rust + GPUI 0.2, backend Zig 0.16. Vues Browse (recherche unique ALPM/AUR) et Installed
(toutes écosystèmes dans une table). Gate de push : `scripts/verify` puis `scripts/ci-replay` dans
`archlinux:latest` à partir d'un export propre ; `scripts/install-hooks` installe le hook pre-push.
Le gate compile Rust une fois (`cargo test --release --locked` + `cargo build --release --locked`),
construit le backend Flatpak optionnel et vérifie la portabilité des binaires Zig (modèle CPU x86_64
de base, pas d'instructions au-dessus). CI GitHub `.github/workflows/ci.yml` et `dependencies.yml` ;
job épinglé sur une date d'`archlinux:latest` (Zig 0.17 casse `build.zig`).

## Architecture et interfaces

- Frontend Rust + GPUI 0.2 ; backend Zig 0.16.
- Deux vues : **Browse** (recherche unique ALPM/AUR) et **Installed** (toutes les sources dans une table).
- Sources couvertes : dépôts officiels Arch, AUR, Flatpak, AppImages, Cargo, NPM.
- Gate de push : `scripts/verify` puis `scripts/ci-replay` dans `archlinux:latest` depuis un export propre ; hook pre-push via `scripts/install-hooks`.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Compilation Rust (`cargo test --release --locked`, `cargo build --release --locked`) | Job épinglé sur une date d'image : Zig 0.17 casse `build.zig` |
| Backend Flatpak optionnel construit par le gate | Portabilité au-delà du modèle CPU x86_64 de base non vérifiée |
| Portabilité des binaires Zig sur le modèle de base | — |

## Documentation

- `README.md`, `AGENTS.md`, `CONTRIBUTING.md`
- `docs/ci.md`, `docs/calix-architecture.md`, `docs/legacy-references.md`, `docs/isolated-builds.md`, `docs/release-notes.md`
- `docs/workstreams/`, `docs/gpui/`, `docs/media/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Frontend GPUI 0.2 et backend Zig 0.16 vérifiés par un export propre avant push. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `AGENTS.md`, `docs/ci.md`, `docs/calix-architecture.md` et `docs/isolated-builds.md`.
- **Gate.** `scripts/verify` puis `scripts/ci-replay` dans une image datée ; `scripts/install-hooks` installe le hook pre-push.
- **Limite.** Le job hébergé est épinglé sur une date d’image : Zig 0.17 casse `build.zig`. La portabilité est vérifiée sur le modèle CPU x86_64 de base, pas au-delà.

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [skwir — gestionnaire de fichiers](skwir.html)
