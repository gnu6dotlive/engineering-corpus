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

## Documentation

- `README.md`, `ARCHITECTURE.md`, `AUTHORITY.md` (product description)
- `docs/status/STATUS.md` (claim boundary), `AGENTS.md`, `NAMING.md`, `contracts/`

## See also

- [gnosix.ds — portable design system](gnosix-ds.html)
- [gnu6.live — the public site](gnu6-live-site.html)
- [prologue — explaining the repositories](prologue.html)
