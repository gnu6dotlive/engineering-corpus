---
id: blob-in
title: blob.in — native Wayland surface (showcase)
status: draft
category: studio
---
# blob.in — native Wayland surface (showcase)

**Role.** Native Wayland/Hyprland surface (Rust, winit + wgpu + egui) displaying frames computed by the **blob.in** runtime through the `BLOB-FRAME-v1` contract (Unix `SOCK_SEQPACKET`, sealed memfd passed via `SCM_RIGHTS`).

| | |
|---|---|
| **Repository** | private GitHub backup; no public repository to date |
| **Entry point** | `docs/PROGRAM-INTEGRATION-SPINE-20261012.md` |
| **Contract** | `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`, `contracts/` |

## Scope

The surface computes no geometry: every viewport pixel comes from a received frame, except locally
drawn control outlines (maskable with `G`). The blob.in engine is a 2D signed-distance-field engine;
the "Lit" mode is shading derived from normals computed in 2D post-processing, not 3D rendering.

Crates: `blob-frame` (client contract: types, validation, transport, memfd, session),
`blob-frame-testserver` (isolated test server, test patterns and 19 injectable faults), `showcase`
(`blobin-showcase` binary). E2E: `scripts/e2e_hyprland.py` (real Hyprland window, resizing,
captures, close). Evidence in `evidence/` (traces, logs, captures, `run.json` with SHA-256).

Open points: qualified/unqualified gates listed in the integration spine; external evidence to
archive per the README.

## Architecture and interfaces

- Rust Wayland/Hyprland surface (`winit`, `wgpu`, `egui`): the blob.in runtime computes frames, the surface displays them.
- `BLOB-FRAME-v1` contract: Unix `SOCK_SEQPACKET`, sealed memfd transmitted through `SCM_RIGHTS`.
- The viewport computes no geometry; only control outlines are local and can be hidden with `G`.
- "Lit" mode is 2D shading derived from normals, not 3D rendering.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| `blob-frame`, `blob-frame-testserver`, `showcase` crates and their roles | Qualified/unqualified gates listed in the integration spine |
| Isolated test server with test patterns and 19 injectable faults | External evidence still to archive per the README |
| E2E `scripts/e2e_hyprland.py` on a real window | No public repository to date |

## Documentation

- `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`
- `docs/` (audits, contract notes, gaps)
- `contracts/`, `research/`, `evidence/`, `scripts/`, `tests/`, `tools/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | Signed-distance-field 2D showcase; session evidence kept under `evidence/`. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`, `contracts/` and `evidence/`.
- **Evidence scope.** The viewport is rebuilt from a received frame; control outlines remain local and can be hidden.
- **Limit.** Proprietary code with no public repository. "Lit" mode is 2D shading derived from normals, not 3D rendering; external evidence still needs archiving.

## See also

- [in.gnu6 — scene engine](in-gnu6-moteur.html)
- [gnosix — desktop shell](gnosix.html)
- [prologue — explaining the repositories](prologue.html)
