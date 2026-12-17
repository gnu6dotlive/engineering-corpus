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

## Documentation

- `README.md`, `AGENTS.md`, `CONTRIBUTING.md`
- `docs/ci.md`, `docs/calix-architecture.md`, `docs/legacy-references.md`, `docs/isolated-builds.md`, `docs/release-notes.md`
- `docs/workstreams/`, `docs/gpui/`, `docs/media/`

## See also

- [gnosix — desktop shell](gnosix.html)
- [skwir — file manager](skwir.html)
