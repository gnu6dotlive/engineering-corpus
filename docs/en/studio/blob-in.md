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

## Documentation

- `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`
- `docs/` (audits, contract notes, gaps)
- `contracts/`, `research/`, `evidence/`, `scripts/`, `tests/`, `tools/`

## See also

- [in.gnu6 — scene engine](in-gnu6-moteur.html)
- [gnosix — desktop shell](gnosix.html)
- [prologue — explaining the repositories](prologue.html)
