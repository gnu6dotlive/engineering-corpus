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

## Architecture et interfaces

- Quatre étages : règles (`core/rules.json`, 30 obligations), tokens, rôles sémantiques, composants.
- Le sens portable est autoritaire : chaque cible (web, Compose, GPUI) dit ce qu'il vaut dans son idiome.
- Les tokens web (`profiles/web/tokens.css`) sont la source du rendu de la documentation du studio.
- 37 gates locales via `tools.ci`.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| 37 gates locales, contrat `core/rules.json` | Aucune certification d'accessibilité revendiquée |
| Version v4.6.0 et changelog public | Les cibles déclarent chacune leur idiome : pas de rendu unique imposé |
| Tokens web consommés par la documentation du studio | — |

## Documentation

- `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `ROADMAP.md`
- `docs/`, `core/`, `profiles/`, `ci/GATES.md`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-13 | Version 4.2.1 déclarée comme système honoré par les consommateurs. |
| 2026-12-17 | Les tokens web servent de source au rendu de la documentation du studio. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `CHANGELOG.md`, `ROADMAP.md`, `core/rules.json`, `profiles/web/tokens.css` et `ci/GATES.md`.
- **Gate.** 37 gates locales via `tools.ci`.
- **Limite.** Le sens portable est autoritaire, mais chaque cible dit ce qu’elle vaut dans son idiome ; aucune certification d’accessibilité n’est revendiquée.

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [gnu6.live — le site public](gnu6-live-site.html)
