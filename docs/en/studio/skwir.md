---
id: skwir
title: skwir — file manager
status: draft
category: studio
---
# skwir — file manager

**Role.** Experimental Rust (GPUI) file manager: small core, everything else as plugins, drivable by humans, scripts and agents; `skwir.org`, app id `org.skwir.skwir`.

| | |
|---|---|
| **Site** | <https://skwir.org> |
| **Public repository** | <https://github.com/skwir-org/skwir> |
| **Published version** | 0.3.1 (2026-11-05), GitHub and three AUR bases |
| **Contract** | `AGENTS.md`, `docs/PLAN.md`, `docs/STATUS-LOG.md`, `docs/adr/`, `justfile` |

## Scope

Principles (ADR-000): always responsive (nothing blocking on the UI thread, everything streams and
cancels), light (memory and startup budgeted), stateless and daemonless (a deletable cache), exploit
the environment (thumbnails, icons, MIME, bookmarks, index), small core, ready for agents
(data-driven commands, plans before applying, stable identity, provenance). Phases 0 to 4, 5a and
6 pass their gates. Windows and macOS are packaged from Linux, never executed on their target.

Local gates (`just`): `just ci-check`, `just release-check` before packaging, `just bench-check`
(budgets). GitHub CI `.github/workflows/` (`ci.yml`, `full.yml`, `packages.yml`, `release.yml`).

Open points: budgets exceeded at rest (103.8 MiB for 100; first image 147 ms for 150 ms); Phase 5b
blocked for lack of a Mac/Windows machine; Maps/Notes gates not closed; hosted CI reduced to
essentials.

## Documentation

- `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `CHANGELOG.md`
- `docs/PLAN.md`, `docs/STATUS-LOG.md`, `docs/adr/`, `docs/HELP-WANTED.md`, `docs/RELEASING.md`
- `justfile`, `flake.nix`, `tools/release/`, `tools/build/`, `tools/package/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | Phases 0–4, 5a and 6 pass their gates; Windows and macOS are packaged from Linux. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `docs/PLAN.md`, `docs/STATUS-LOG.md`, `docs/adr/` and `justfile`.
- **Gates.** `just ci-check`, `just release-check` before packaging, `just bench-check` for budgets.
- **Limit.** Budgets exceeded at rest; Phase 5b blocked without target hardware; Maps and Notes views gates not closed.

## See also

- [calix — Arch package manager](calix.html)
- [gnosix — desktop shell](gnosix.html)
