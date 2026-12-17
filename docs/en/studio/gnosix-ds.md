---
id: gnosix-ds
title: gnosix.ds — portable design system
status: draft
category: studio
---
# gnosix.ds — portable design system

**Role.** Portable interface contract: rules, tokens, semantic roles, components and reference scenes — from the browser to Compose and GPUI.

| | |
|---|---|
| **Public repository** | <https://github.com/gnu6dotlive/gnosix.ds> |
| **License** | MIT |
| **Version** | v4.6.0 |
| **Contract** | `README.md`, `core/rules.json` (30 obligations), `CHANGELOG.md`, `ROADMAP.md` |

## Scope

Four layers: rules (`core/rules.json`), tokens, semantic roles, components. **37 local gates**
(`tools.ci`). Portable meaning is authoritative: each target states what it is worth in its own
idiom. The web tokens (`profiles/web/tokens.css`) are the source of the studio documentation
rendering.

## Architecture and interfaces

- Four layers: rules (`core/rules.json`, 30 obligations), tokens, semantic roles, components.
- Portable meaning is authoritative: each target (web, Compose, GPUI) states what it holds in its own idiom.
- Web tokens (`profiles/web/tokens.css`) are the source of the studio documentation rendering.
- 37 local gates via `tools.ci`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| 37 local gates, `core/rules.json` contract | No accessibility certification claimed |
| Version v4.6.0 and public changelog | Targets each declare their idiom: no single rendering imposed |
| Web tokens consumed by the studio documentation | — |

## Documentation

- `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `ROADMAP.md`
- `docs/`, `core/`, `profiles/`, `ci/GATES.md`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-13 | Version 4.2.1 declared as the system honoured by consumers. |
| 2026-12-17 | Web tokens are the source of the studio documentation rendering. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `CHANGELOG.md`, `ROADMAP.md`, `core/rules.json`, `profiles/web/tokens.css` and `ci/GATES.md`.
- **Gate.** 37 local gates via `tools.ci`.
- **Limit.** Portable meaning is authoritative, but each target states what it holds in its own idiom; no accessibility certification is claimed.

## See also

- [gnosix — desktop shell](gnosix.html)
- [gnu6.live — the public site](gnu6-live-site.html)
