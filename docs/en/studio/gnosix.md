---
id: gnosix
title: gnosix — desktop shell
status: draft
category: studio
---
# gnosix — desktop shell

**Role.** GPUI/Wayland desktop shell; first experimental release **26.11 "Ardoise"**, used daily by its author.

| | |
|---|---|
| **Public repository** | <https://github.com/gnu6dotlive/gnosix> |
| **License** | MIT |
| **Contract** | `AGENTS.md`, `docs/status/STATUS.md`, `NAMING.md`, `contracts/` |
| **Public state (2026-12-17)** | Experimental 26.11 "Ardoise" release; full release acceptance open |

## Scope

Bar, Deck/AppStack, Utilities/OSD, Session, Dashboard, Workspaces. The claim boundary is
`docs/status/STATUS.md` (vocabulary PROVEN / QUALIFIED / SOURCE-QUALIFIED / EXPERIMENTAL / OPEN).
The hermetic gates are `cargo xtask ci`; `cargo xtask verify` touches the host and is only used
within the authorised frame.

Open points: full release acceptance; screen-reader legibility not claimed; default personal
profile provisioning `SOURCE-QUALIFIED`; separate `gnos-ux-scene` handshake.

## Architecture and interfaces

- GPUI/Wayland shell: **Bar**, **Deck/AppStack**, **Utilities/OSD**, **Session**, **Dashboard**, **Workspaces**.
- Claim boundary: `docs/status/STATUS.md` (PROVEN / QUALIFIED / SOURCE-QUALIFIED / EXPERIMENTAL / OPEN).
- Hermetic gates `cargo xtask ci`; `cargo xtask verify` touches the host and stays within an authorised frame.
- Contracts `contracts/`, naming `NAMING.md`, authority `AUTHORITY.md`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| Experimental 26.11 "Ardoise" release, used daily | Full release acceptance |
| Hermetic gates and documented claim boundary | Screen-reader legibility not claimed |
| Explicit evidence vocabulary in `STATUS.md` | Default personal profile `SOURCE-QUALIFIED`; separate `gnos-ux-scene` handshake |

## Documentation

- `README.md`, `ARCHITECTURE.md`, `AUTHORITY.md` (product description)
- `docs/status/STATUS.md` (claim boundary), `AGENTS.md`, `NAMING.md`, `contracts/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-11 | First experimental 26.11 "Ardoise" release. |
| 2026-12-17 | Claim boundary maintained in `docs/status/STATUS.md`. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `ARCHITECTURE.md`, `AUTHORITY.md` and `docs/status/STATUS.md`.
- **Gate.** `cargo xtask ci` is hermetic; `cargo xtask verify` touches the host and stays within an authorised frame.
- **Limit.** Experimental release, not a certification. Full release acceptance remains open and screen-reader legibility is not claimed.

## See also

- [gnosix.ds — portable design system](gnosix-ds.html)
- [gnu6.live — the public site](gnu6-live-site.html)
- [prologue — explaining the repositories](prologue.html)
