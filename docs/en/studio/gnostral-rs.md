---
id: gnostral-rs
title: gnostral.rs — local inference in Rust
status: draft
category: studio
---
# gnostral.rs — local inference in Rust

**Role.** Rust local-inference research workbench on a constrained GPU (RTX 3070 8 GiB): experiments, benchmarks with evidence, engine contract, quantised MoE path, inference process supervisor.

| | |
|---|---|
| **Public repository** | <https://github.com/gnu6dotlive/gnostral.rs> |
| **License** | MIT |
| **Release candidate** | v0.9.0-rc1 (2026-10-23, base `38c4134`) |
| **Contract** | `QUESTLOG.md` (execution authority), `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md`, `docs/EVIDENCE_MODEL.md`, `docs/RELEASE.md`, `contracts/` |

## Scope

Measured claims, never marketing: Q-010 (borrowed CPU experts Q2_K/Q3_K, median 9.51 → 20.18 tok/s,
2.12× on one host and one model, not a comparison with llama.cpp); Q-011 (load-time placement
22/21/21 → 13/12/13, no online migration); Q-012 (one binary, three families dense/embeddings/
quantised MoE, 3/3); Q-013-C (real dense lifecycle, exact answer `GNOSTRAL`, +8 MiB ambient GPU after
shutdown). The QUESTLOG evidence classes and verdicts are the reference: a bounded gate marked
`CLOSED` is not a product release.

Gates: workspace `cargo test`; evidence runs versioned under `evidence/runs/` and
`docs/lab/reports/`; reproducibility contract in `docs/REPRODUCIBILITY.md`.

Open points: Q-013-D (authenticated real engine adapter) NEXT / PROPOSED; Q-014 (two-model
lifecycle), Q-015 (resource-based admission), Q-016 (client SLO) proposed, not qualified; not a
ready-to-deploy multi-model server.

## Architecture and interfaces

- Rust workspace: inference engine, kernel, dense/embeddings/MoE quantisation, process supervisor, benches.
- `QUESTLOG.md` is the execution authority; evidence classes and verdicts in `docs/EVIDENCE_MODEL.md`.
- `EngineProvider v0` (Rust) is the pinned experimental contract: crate `0.0.1`, `publish = false`.
- Gates: workspace `cargo test`; evidence runs versioned under `evidence/runs/` and `docs/lab/reports/`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| Q-010: borrowed Q2_K/Q3_K CPU experts, median 9.51 → 20.18 tok/s on one host and model | Q-013-D: authenticated real engine adapter, NEXT / PROPOSED |
| Q-011: load placement 22/21/21 → 13/12/13 | Q-014 two-model lifecycle, Q-015 admission, Q-016 client SLO: proposed, unqualified |
| Q-012: one binary, three families, 3/3; Q-013-C: dense lifecycle and +8 MiB GPU after stop | Not a deployable multi-model server |

## Documentation

- `README.md`, `QUESTLOG.md`, `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md`
- `docs/ROADMAP.md`, `docs/ENGINE_PROGRAM.md`, `docs/EVIDENCE_MODEL.md`, `docs/ARCHITECTURE.md`
- `docs/REPRODUCIBILITY.md`, `docs/RELEASE.md`, `contracts/`, `evidence/runs/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | Questions Q-010 to Q-013-C bounded in the QUESTLOG; no product release claimed. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `QUESTLOG.md`, `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md` and `docs/REPRODUCIBILITY.md`.
- **Gate.** Workspace `cargo test`; evidence runs versioned under `evidence/runs/` and `docs/lab/reports/`.
- **Limit.** Q-013-D is NEXT/PROPOSED; Q-014 to Q-016 are proposed and unqualified. A bounded CLOSED gate is not a release, and this is not a deployable multi-model server.

## See also

- [prologue — explaining the repositories](prologue.html)
