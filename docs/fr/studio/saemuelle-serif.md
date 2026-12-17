---
id: saemuelle-serif
title: Sæmuelle Serif — polices dessinées en code
status: draft
category: studio
---
# Sæmuelle Serif — polices dessinées en code

**Rôle.** Deux polices à empattements dans l'esprit Garamond, dessinées en code avec une plume large simulée tenue en biais : **Sæmuelle Serif Titre** (titres et logos) et **Sæmuelle Serif Texte** (paragraphes et prix).

| | |
|---|---|
| **Dépôt public** | <https://github.com/tension-atoi/saemuelle-serif> |
| **Licence** | SIL OFL 1.1 (`OFL.txt`) |
| **Version** | 2.010 (ligatures anciennes `ct`, `st`, `Th` en `dlig` conditionnelles) |
| **Contrat** | `README.md`, `OFL.txt`, `CHANGELOG.md`, `docs/`, `outils/verifier.py` |

## Périmètre

Distribution : `.ttf` (bureau), `.woff2` (web), licence — dans `fonts/`. Source dans `source/`,
outils de génération et de planches dans `outils/` (`affiche.py`, `duo.py`, `inspecter.py`,
`planche.py`, `specimen.py`, `verifier.py`), essais et études dans `essais/`, `etude/`, affiches et
specimens dans `docs/`. Points ouverts : quelques caractères encore bruts sont assumés (cf. README).

## Architecture et interfaces

- Deux polices : **Sæmuelle Serif Titre** (titres et logos) et **Sæmuelle Serif Texte** (paragraphes et prix).
- Dessinées en code avec une plume large simulée tenue en biais ; source dans `source/`.
- Outils : `affiche.py`, `duo.py`, `inspecter.py`, `planche.py`, `specimen.py`, `verifier.py`.
- Distribution `.ttf` et `.woff2` dans `fonts/`, licence SIL OFL 1.1 (`OFL.txt`).

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Version 2.010 ; ligatures anciennes `ct`, `st`, `Th` en `dlig` conditionnelles | Quelques caractères encore bruts assumés |
| Planches, specimens et études dans `docs/`, `etude/`, `essais/` | Aucune couverture typographique universelle revendiquée |
| Licence OFL 1.1 et chaîne de génération dans `outils/` | — |

## Documentation

- `README.md`, `CHANGELOG.md`, `OFL.txt`
- `docs/`, `etude/`, `essais/`, `fonts/`, `source/`, `outils/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Distribution `.ttf` et `.woff2` sous licence OFL 1.1 ; planches et specimens dans `docs/`. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `CHANGELOG.md`, `OFL.txt`, `etude/` et `essais/`.
- **Chaîne.** Source dans `source/` ; outils de génération et de planches dans `outils/`.
- **Limite.** Quelques caractères encore bruts sont assumés ; aucune couverture typographique universelle n’est revendiquée.

## Voir aussi

- [gnosix.ds — design system portable](gnosix-ds.html)
