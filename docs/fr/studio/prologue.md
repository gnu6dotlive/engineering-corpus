---
id: prologue
title: prologue — vulgarisation des dépôts
status: draft
category: studio
---
# prologue — vulgarisation des dépôts

**Rôle.** Point d'entrée public « Quatre dépôts, expliqués sans jargon » (gnosix, gnostral.rs, Calix, in.gnu6) : ce qu'ils font, ce qu'ils prouvent, ce qu'ils ne promettent pas ; FR/EN avec PDF.

| | |
|---|---|
| **Site** | <https://gnu6dotlive.github.io/prologue/> (EN : `/en/`) |
| **Dépôt public** | <https://github.com/gnu6dotlive/prologue> |
| **Instantané** | 29 octobre 2026 (tag `2026-10-29`) |
| **Contrat** | `README.md`, `docs/COQUILLE.md`, `package.json` (`build`, `check`) |

## Périmètre

Instantané éditorial daté : ce dossier ne suit pas les projets en continu ; en cas de divergence,
les dépôts font foi. Application statique (`app.html`, `index.html`, `assets/`, `src/`, `tests/`,
`tools/`) et pages thématiques (`gnosix.html`, `gnosix-ds.html`, `gnostral.html`, `calix.html`,
`ingnu6.html`, `blob-in.html`, `comprendre.html`, `methode.html`, `parcours.html`, `chronologie.html`,
`verifier.html`), version anglaise sous `en/`, exports PDF sous `exports/`, reçus de vérification
sous `receipts/`.

Gates : `npm run check`, `npm run build` ; tests dans `tests/`.

## Documentation

- `README.md`, `docs/COQUILLE.md`, `package.json`
- `contenu/`, `edition/`, `exports/`, `receipts/`, `tools/`

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [gnostral.rs — inférence locale en Rust](gnostral-rs.html)
- [calix — gestionnaire de paquets Arch](calix.html)
- [in.gnu6 — moteur de scènes](in-gnu6-moteur.html)
- [engineering-corpus — corpus méthodologique](engineering-corpus.html)
