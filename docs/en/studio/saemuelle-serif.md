---
id: saemuelle-serif
title: Sæmuelle Serif — typefaces drawn in code
status: draft
category: studio
---
# Sæmuelle Serif — typefaces drawn in code

**Role.** Two serif typefaces in the spirit of Garamond, drawn in code with a simulated broad nib held at an angle: **Sæmuelle Serif Titre** (headings and logos) and **Sæmuelle Serif Texte** (paragraphs and prices).

| | |
|---|---|
| **Public repository** | <https://github.com/tension-atoi/saemuelle-serif> |
| **License** | SIL OFL 1.1 (`OFL.txt`) |
| **Version** | 2.010 (historical ligatures `ct`, `st`, `Th` as conditional `dlig`) |
| **Contract** | `README.md`, `OFL.txt`, `CHANGELOG.md`, `docs/`, `outils/verifier.py` |

## Scope

Distribution: `.ttf` (desktop), `.woff2` (web), license — in `fonts/`. Source in `source/`,
generation and specimen tools in `outils/` (`affiche.py`, `duo.py`, `inspecter.py`, `planche.py`,
`specimen.py`, `verifier.py`), trials and studies in `essais/`, `etude/`, posters and specimens in
`docs/`. Open points: a few still-rough glyphs are acknowledged (see README).

## Architecture and interfaces

- Two typefaces: **Sæmuelle Serif Titre** (headlines and logos) and **Sæmuelle Serif Texte** (paragraphs and prices).
- Drawn in code with a simulated broad nib held at an angle; source under `source/`.
- Tools: `affiche.py`, `duo.py`, `inspecter.py`, `planche.py`, `specimen.py`, `verifier.py`.
- `.ttf` and `.woff2` distribution under `fonts/`, SIL OFL 1.1 licence (`OFL.txt`).

## What is verified and what remains open

| Verified | Still open |
|---|---|
| Version 2.010; old ligatures `ct`, `st`, `Th` as conditional `dlig` | A few still-rough glyphs accepted |
| Specimens and studies under `docs/`, `etude/`, `essais/` | No universal typographic coverage claimed |
| OFL 1.1 licence and generation chain under `outils/` | — |

## Documentation

- `README.md`, `CHANGELOG.md`, `OFL.txt`
- `docs/`, `etude/`, `essais/`, `fonts/`, `source/`, `outils/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | `.ttf` and `.woff2` distribution under OFL 1.1; specimens under `docs/`. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `CHANGELOG.md`, `OFL.txt`, `etude/` and `essais/`.
- **Pipeline.** Source under `source/`; generation and specimen tools under `outils/`.
- **Limit.** A few still-rough glyphs are accepted; no universal typographic coverage is claimed.

## See also

- [gnosix.ds — portable design system](gnosix-ds.html)
