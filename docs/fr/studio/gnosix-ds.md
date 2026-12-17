---
id: gnosix-ds
title: gnosix.ds — design system portable
status: draft
category: studio
---
# gnosix.ds — design system portable

**Rôle.** Contrat d'interface portable : règles, tokens, rôles sémantiques, composants et scènes de référence — du navigateur à Compose et GPUI.

| | |
|---|---|
| **Dépôt public** | <https://github.com/gnu6dotlive/gnosix.ds> |
| **Licence** | MIT |
| **Version** | v4.6.0 |
| **Contrat** | `README.md`, `core/rules.json` (30 obligations), `CHANGELOG.md`, `ROADMAP.md` |

## Périmètre

Quatre étages : règles (`core/rules.json`), tokens, rôles sémantiques, composants. **37 gates**
locales (`tools.ci`). Le sens portable est autoritaire : chaque cible dit ce qu'il vaut dans son
idiome. Les tokens web (`profiles/web/tokens.css`) sont la source du rendu de la documentation du
studio.

## Documentation

- `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `ROADMAP.md`
- `docs/`, `core/`, `profiles/`, `ci/GATES.md`

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [gnu6.live — le site public](gnu6-live-site.html)
