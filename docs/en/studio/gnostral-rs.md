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

## Documentation

- `README.md`, `QUESTLOG.md`, `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md`
- `docs/ROADMAP.md`, `docs/ENGINE_PROGRAM.md`, `docs/EVIDENCE_MODEL.md`, `docs/ARCHITECTURE.md`
- `docs/REPRODUCIBILITY.md`, `docs/RELEASE.md`, `contracts/`, `evidence/runs/`

## See also

- [prologue — explaining the repositories](prologue.html)
