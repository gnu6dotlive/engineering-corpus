---
id: engineering-corpus
title: engineering-corpus — methodological corpus
status: draft
category: studio
---
# engineering-corpus — methodological corpus

**Role.** Public **gnu.in.labs** corpus "Open methodology · Thinking hygiene · Local-first · Reproducible evidence · FR/EN": mandates, authority boundaries, architecture, slices, verification, reproducible evidence, documentation, release discipline.

| | |
|---|---|
| **Public repository** | <https://github.com/tension-atoi/engineering-corpus> |
| **Documentation hub** | <https://docs.gnu6.live> |
| **Editorial status** | `DRAFT / ADOPTION_PENDING` |
| **Contract** | `README.md`, `METHOD.md`, `CONTRIBUTING.md`, `justfile`, `docs/contracts/`, `docs/catalog.json` |

## Scope

The corpus is a public, inspectable study project; its first curriculum covers collaborative
software engineering, with fictional examples. The documentation hub `docs.gnu6.live` exposes the
independently versioned corpus (French at the root, English under `/en/`), with browser-local study
progress. The corpus is not an adopted standard nor a certification; the product direction beyond
engineering is an intention, not delivered content.

Gates: `just build`, `just check`, `just verify`, `just check-negative`, `just labs`; research,
reviews and experiments versioned in `research/`, `reviews/`, `evidence/`, `experiments/`; PDF
export in `exports/`; deployment in `deployment/` and `DEPLOYMENT.md`.

## Architecture and interfaces

- FR/EN Markdown sources under `docs/`, catalogue `docs/catalog.json`, hub `docs/hub.json`, machine registries `docs/*.json`.
- Deterministic offline build (`scripts/build.py`); gates `just build`, `just check`, `just verify`, `just check-negative`, `just labs`.
- Two semantic bundles: `exports/gnu6-shell-documents.v1.json` (corpus) and `exports/gnu6-docs-content.v1.json` (corpus + studio sheets).
- Study progress stored only in the browser; no account, no telemetry.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| 11 chapters, 6 runnable labs, 11 FR/EN studio sheets | Not an adopted standard: `DRAFT / ADOPTION_PENDING` |
| Canonical bundle at 46 documents, verified hash | `docs.gnu6.live` host declared offline |
| Negative controls of the checker and consumer | No distributed SDK or production API |

## Documentation

- `README.md`, `METHOD.md`, `CONTRIBUTING.md`
- `docs/` (contracts, experiments, diagrams, evidence)
- `research/`, `reviews/`, `evidence/`, `exports/`, `deployment/`, `ops/federation/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | Curriculum expanded to 11 chapters and 4 labs; canonical bundle at 46 documents. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `METHOD.md`, `docs/DOCS-SPLIT-01-ARCHITECTURE.md`, `exports/` and `evidence/`.
- **Gates.** `just build`, `just check`, `just verify`, `just check-negative`, `just labs`.
- **Limit.** DRAFT / ADOPTION_PENDING edition: neither adopted standard nor certification. The `docs.gnu6.live` host is declared offline; the build remains readable under `dist/`.

## See also

- [gnu6.live — the public site](gnu6-live-site.html)
- [prologue — explaining the repositories](prologue.html)
