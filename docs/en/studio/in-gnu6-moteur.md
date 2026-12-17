---
id: in-gnu6-moteur
title: in.gnu6 — scene engine
status: draft
category: studio
---
# in.gnu6 — scene engine

**Role.** **Headless** scene, space and topology engine: "one scene, several projections, one semantic authority".

| | |
|---|---|
| **Public repository** | <https://github.com/gnu6dotlive/in.gnu6> |
| **Status** | Research — `2026.10.0-research` |
| **Contract** | `contracts/TRONC_COMMUN.md`, `CONTRACT.md`, `QUESTLOG.md` |

## Scope

The TypeScript core maintains shared scene, relations, hierarchies, coordinates, constraints,
deterministic time, dynamics and reproducible observations. Renderers observe and project;
products keep their business intentions. MQ-00→MQ-15 core ratified for the documented mandate;
PixiJS/WebGL browser renderer of reference; native Vulkan under research (GPU-05, partial local
evidence).

Gates: `npm run check` (format, lint, typecheck, tests), `npm run test:browser`,
`npm run test:performance`.

Open points: **CP03 HYBRID-60 OPEN** (input-to-photon latency, audit, gates not closed); no stable
public API and no npm publication.

## Architecture and interfaces

- Headless TypeScript kernel: shared scene, relations, hierarchies, coordinates, constraints, deterministic time, dynamics, reproducible observations.
- Renderers observe and project; products keep their business intent; reference browser renderer is PixiJS/WebGL.
- Contracts: `contracts/TRONC_COMMUN.md`, `CONTRACT.md`, `QUESTLOG.md`.
- Gates: `npm run check` (format, lint, typecheck, tests), `npm run test:browser`, `npm run test:performance`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| MQ-00→MQ-15 kernel ratified for the documented mandate | CP03 HYBRID-60 OPEN (input-to-photon latency, audit, gates not closed) |
| Reference PixiJS/WebGL browser renderer | Native Vulkan in research (GPU-05, partial local evidence) |
| Check, browser and performance gates | No stable public API and no npm publication |

## Documentation

- `README.md`, `AGENTS.md`, `CONTRACT.md`, `QUESTLOG.md`
- `contracts/TRONC_COMMUN.md`, `docs/`, `docs/evidence/`, `experiments/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | MQ-00→MQ-15 core ratified for the documented mandate; reference PixiJS/WebGL browser renderer. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `CONTRACT.md`, `QUESTLOG.md` and `contracts/TRONC_COMMUN.md`.
- **Gates.** `npm run check`, `npm run test:browser`, `npm run test:performance`.
- **Limit.** CP03 HYBRID-60 remains OPEN; no stable public API and no npm publication. The Vulkan renderer is research with partial local evidence.

## See also

- [gnosix — desktop shell](gnosix.html)
- [blob.in — native Wayland surface](blob-in.html)
