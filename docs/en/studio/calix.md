---
id: calix
title: calix — Arch package manager
status: draft
category: studio
---
# calix — Arch package manager

**Role.** One native desktop surface (GPUI) for every Arch package source: official repositories, AUR, Flatpak, AppImages, Cargo, NPM; Zig 0.16 engine.

| | |
|---|---|
| **Public repository** | <https://github.com/gnu6dotlive/calix> |
| **Upstream** | <https://github.com/Seafoam-Labs/Shelly-ALPM> |
| **License** | GPL-3.0-only |
| **Contract** | `AGENTS.md`, `docs/ci.md`, `docs/calix-architecture.md`, `docs/legacy-references.md` |

## Scope

Rust frontend + GPUI 0.2, Zig 0.16 backend. Browse view (single ALPM/AUR search) and Installed view
(every ecosystem in one table). Push gate: `scripts/verify` then `scripts/ci-replay` inside
`archlinux:latest` from a clean export; `scripts/install-hooks` installs the pre-push hook.
The gate compiles Rust once (`cargo test --release --locked` + `cargo build --release --locked`),
builds the optional Flatpak backend and verifies Zig binary portability (base x86_64 CPU model, no
instructions above it). GitHub CI `.github/workflows/ci.yml` and `dependencies.yml`; job pinned to
an `archlinux:latest` date (Zig 0.17 breaks `build.zig`).

## Architecture and interfaces

- Rust frontend + GPUI 0.2; Zig 0.16 backend.
- Two views: **Browse** (single ALPM/AUR search) and **Installed** (all sources in one table).
- Covered sources: official Arch repositories, AUR, Flatpak, AppImages, Cargo, NPM.
- Push gate: `scripts/verify` then `scripts/ci-replay` in `archlinux:latest` from a clean export; pre-push hook via `scripts/install-hooks`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| Rust compilation (`cargo test --release --locked`, `cargo build --release --locked`) | Job pinned to an image date: Zig 0.17 breaks `build.zig` |
| Optional Flatpak backend built by the gate | Portability beyond the baseline x86_64 CPU model not checked |
| Zig binary portability on the baseline model | — |

## Documentation

- `README.md`, `AGENTS.md`, `CONTRIBUTING.md`
- `docs/ci.md`, `docs/calix-architecture.md`, `docs/legacy-references.md`, `docs/isolated-builds.md`, `docs/release-notes.md`
- `docs/workstreams/`, `docs/gpui/`, `docs/media/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | GPUI 0.2 frontend and Zig 0.16 backend verified from a clean export before push. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `AGENTS.md`, `docs/ci.md`, `docs/calix-architecture.md` and `docs/isolated-builds.md`.
- **Gate.** `scripts/verify` then `scripts/ci-replay` in a dated image; `scripts/install-hooks` installs the pre-push hook.
- **Limit.** The hosted job is pinned to an image date: Zig 0.17 breaks `build.zig`. Portability is checked on the baseline x86_64 CPU model, not beyond.

## See also

- [gnosix — desktop shell](gnosix.html)
- [skwir — file manager](skwir.html)
