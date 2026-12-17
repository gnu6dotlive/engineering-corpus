---
id: prologue
title: prologue — explaining the repositories
status: draft
category: studio
---
# prologue — explaining the repositories

**Role.** Public entry point "Four repositories, explained without jargon" (gnosix, gnostral.rs, Calix, in.gnu6): what they do, what they prove, what they do not promise; FR/EN with PDF.

| | |
|---|---|
| **Site** | <https://gnu6dotlive.github.io/prologue/> (EN: `/en/`) |
| **Public repository** | <https://github.com/gnu6dotlive/prologue> |
| **Snapshot** | 29 October 2026 (tag `2026-10-29`) |
| **Contract** | `README.md`, `docs/COQUILLE.md`, `package.json` (`build`, `check`) |

## Scope

Dated editorial snapshot: this folder does not track the projects continuously; in case of
divergence, the repositories prevail. Static application (`app.html`, `index.html`, `assets/`,
`src/`, `tests/`, `tools/`) and theme pages (`gnosix.html`, `gnosix-ds.html`, `gnostral.html`,
`calix.html`, `ingnu6.html`, `blob-in.html`, `comprendre.html`, `methode.html`, `parcours.html`,
`chronologie.html`, `verifier.html`), English version under `en/`, PDF exports under `exports/`,
verification receipts under `receipts/`.

Gates: `npm run check`, `npm run build`; tests in `tests/`.

## Architecture and interfaces

- Static application (`app.html`, `index.html`, `assets/`, `src/`, `tests/`, `tools/`) and thematic pages: `gnosix.html`, `gnosix-ds.html`, `gnostral.html`, `calix.html`, `ingnu6.html`, `blob-in.html`, `comprendre.html`, `methode.html`, `parcours.html`, `chronologie.html`, `verifier.html`.
- English version under `en/`, PDF exports under `exports/`, verification receipts under `receipts/`.
- Dated editorial snapshot (tag `2026-10-29`); public repositories prevail in case of divergence.
- Gates: `npm run check`, `npm run build`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| Dated snapshot, FR/EN pages, PDF exports and receipts | Does not track projects continuously |
| Static application without remote build dependency | Facts may diverge from repositories since the snapshot |
| Four repositories explained without jargon | — |

## Documentation

- `README.md`, `docs/COQUILLE.md`, `package.json`
- `contenu/`, `edition/`, `exports/`, `receipts/`, `tools/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | Dated editorial snapshot, English version under `en/`, PDF exports under `exports/`. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `docs/COQUILLE.md`, `contenu/`, `edition/` and `receipts/`.
- **Gates.** `npm run check` and `npm run build`; tests under `tests/`.
- **Limit.** This folder does not track projects continuously; public repositories prevail in case of divergence.

## See also

- [gnosix — desktop shell](gnosix.html)
- [gnostral.rs — local inference in Rust](gnostral-rs.html)
- [calix — Arch package manager](calix.html)
- [in.gnu6 — scene engine](in-gnu6-moteur.html)
- [engineering-corpus — methodological corpus](engineering-corpus.html)
