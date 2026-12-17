---
id: gnosix
title: gnosix — coquille de bureau
status: draft
category: studio
---
# gnosix — coquille de bureau

**Rôle.** Coquille de bureau GPUI/Wayland ; première release expérimentale **26.11 « Ardoise »**, utilisée au quotidien par son auteur.

| | |
|---|---|
| **Dépôt public** | <https://github.com/gnu6dotlive/gnosix> |
| **Licence** | MIT |
| **Contrat** | `AGENTS.md`, `docs/status/STATUS.md`, `NAMING.md`, `contracts/` |
| **État public (2026-12-17)** | Release expérimentale 26.11 « Ardoise » ; acceptation complète de la release ouverte |

## Périmètre

Bar, Deck/AppStack, Utilities/OSD, Session, Dashboard, Workspaces. La frontière des affirmations est
`docs/status/STATUS.md` (vocabulaire PROVEN / QUALIFIED / SOURCE-QUALIFIED / EXPERIMENTAL / OPEN).
Les gates hermétiques sont `cargo xtask ci` ; `cargo xtask verify` touche l'hôte et ne s'utilise que
dans le cadre autorisé.

Points ouverts : acceptation release entière ; lisibilité lecteur d'écran non revendiquée ;
provisioning du profil personnel par défaut `SOURCE-QUALIFIED` ; handshake `gnos-ux-scene` séparé.

## Architecture et interfaces

- Coquille GPUI/Wayland : **Bar**, **Deck/AppStack**, **Utilities/OSD**, **Session**, **Dashboard**, **Workspaces**.
- Frontière des affirmations : `docs/status/STATUS.md` (PROVEN / QUALIFIED / SOURCE-QUALIFIED / EXPERIMENTAL / OPEN).
- Gates hermétiques `cargo xtask ci` ; `cargo xtask verify` touche l'hôte et reste dans un cadre autorisé.
- Contrats `contracts/`, nommage `NAMING.md`, autorité `AUTHORITY.md`.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Release expérimentale 26.11 « Ardoise », utilisée au quotidien | Acceptation complète de la release |
| Gates hermétiques et frontière des claims documentée | Lisibilité lecteur d'écran non revendiquée |
| Vocabulaire d'évidence explicite dans `STATUS.md` | Profil personnel par défaut `SOURCE-QUALIFIED` ; handshake `gnos-ux-scene` séparé |

## Documentation

- `README.md`, `ARCHITECTURE.md`, `AUTHORITY.md` (description produit)
- `docs/status/STATUS.md` (frontière des claims), `AGENTS.md`, `NAMING.md`, `contracts/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-11 | Première release expérimentale 26.11 « Ardoise ». |
| 2026-12-17 | Frontière des affirmations maintenue dans `docs/status/STATUS.md`. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `ARCHITECTURE.md`, `AUTHORITY.md` et `docs/status/STATUS.md`.
- **Gate.** `cargo xtask ci` est hermétique ; `cargo xtask verify` touche l’hôte et reste dans un cadre autorisé.
- **Limite.** Release expérimentale, pas une certification. L’acceptation complète reste ouverte et la lisibilité lecteur d’écran n’est pas revendiquée.

## Voir aussi

- [gnosix.ds — design system portable](gnosix-ds.html)
- [gnu6.live — le site public](gnu6-live-site.html)
- [prologue — vulgarisation des dépôts](prologue.html)
