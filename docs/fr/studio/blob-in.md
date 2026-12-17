---
id: blob-in
title: blob.in — surface native Wayland (showcase)
status: draft
category: studio
---
# blob.in — surface native Wayland (showcase)

**Rôle.** Surface native Wayland/Hyprland (Rust, winit + wgpu + egui) qui affiche les frames calculées par le runtime **blob.in** via le contrat `BLOB-FRAME-v1` (Unix `SOCK_SEQPACKET`, memfd scellé transmis par `SCM_RIGHTS`).

| | |
|---|---|
| **Dépôt** | sauvegarde GitHub privée ; pas de dépôt public à ce jour |
| **Point d'entrée** | `docs/PROGRAM-INTEGRATION-SPINE-20261012.md` |
| **Contrat** | `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`, `contracts/` |

## Périmètre

La surface ne calcule aucune géométrie : chaque pixel du viewport provient d'une frame reçue, sauf
les contours de contrôle tracés localement (masquables avec `G`). Le moteur blob.in est un moteur 2D
à champ de distance signée ; le mode « Éclairé » est un ombrage dérivé des normales calculées en
post-traitement 2D, pas un rendu 3D.

Crates : `blob-frame` (contrat client : types, validation, transport, memfd, session),
`blob-frame-testserver` (serveur de test isolé, mires et 19 pannes injectables), `showcase`
(binaire `blobin-showcase`). E2E : `scripts/e2e_hyprland.py` (vraie fenêtre Hyprland,
redimensionnement, captures, fermeture). Preuves dans `evidence/` (traces, journaux, captures,
`run.json` avec SHA-256).

Points ouverts : gates qualifiées/non qualifiées listées dans le spine d'intégration ; preuves
externes à archiver selon le README.

## Architecture et interfaces

- Surface Wayland/Hyprland en Rust (`winit`, `wgpu`, `egui`) : le runtime blob.in calcule les frames, la surface les affiche.
- Contrat `BLOB-FRAME-v1` : Unix `SOCK_SEQPACKET`, memfd scellé transmis par `SCM_RIGHTS`.
- Le viewport ne calcule aucune géométrie ; seuls les contours de contrôle sont locaux, masquables avec `G`.
- Le mode « Éclairé » est un ombrage 2D dérivé des normales, pas un rendu 3D.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Crates `blob-frame`, `blob-frame-testserver`, `showcase` et leurs rôles | Gates qualifiées/non qualifiées listées dans le spine d'intégration |
| Serveur de test isolé avec mires et 19 pannes injectables | Preuves externes à archiver selon le README |
| E2E `scripts/e2e_hyprland.py` sur une vraie fenêtre | Pas de dépôt public à ce jour |

## Documentation

- `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`
- `docs/` (audits, notes de contrat, écarts)
- `contracts/`, `research/`, `evidence/`, `scripts/`, `tests/`, `tools/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Showcase 2D à champ de distance signée ; preuves de session conservées dans `evidence/`. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `docs/PROGRAM-INTEGRATION-SPINE-20261012.md`, `contracts/` et `evidence/`.
- **Périmètre de preuve.** Le viewport est reconstruit depuis une frame reçue ; les contours de contrôle restent locaux et masquables.
- **Limite.** Code propriétaire sans dépôt public. Le mode « Éclairé » est un ombrage 2D dérivé des normales, pas un rendu 3D ; les preuves externes restent à archiver.

## Voir aussi

- [in.gnu6 — moteur de scènes](in-gnu6-moteur.html)
- [gnosix — coquille de bureau](gnosix.html)
- [prologue — vulgarisation des dépôts](prologue.html)
