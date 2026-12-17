---
id: gnostral-rs
title: gnostral.rs — inférence locale en Rust
status: draft
category: studio
---
# gnostral.rs — inférence locale en Rust

**Rôle.** Atelier de recherche d'inférence locale en Rust sur GPU contraint (RTX 3070 8 GiB) : expériences, benchmarks avec preuves, contrat de moteur, chemin MoE quantifié, superviseur de processus d'inférence.

| | |
|---|---|
| **Dépôt public** | <https://github.com/gnu6dotlive/gnostral.rs> |
| **Licence** | MIT |
| **Release candidate** | v0.9.0-rc1 (2026-10-23, base `38c4134`) |
| **Contrat** | `QUESTLOG.md` (autorité d'exécution), `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md`, `docs/EVIDENCE_MODEL.md`, `docs/RELEASE.md`, `contracts/` |

## Périmètre

Revendication mesurée, jamais marketing : Q-010 (experts CPU Q2_K/Q3_K empruntés, médiane 9,51 →
20,18 tok/s, 2,12× sur un hôte et un modèle, pas une comparaison avec llama.cpp) ; Q-011 (placement
au chargement 22/21/21 → 13/12/13, pas de migration en ligne) ; Q-012 (un binaire, trois familles
dense/embeddings/MoE quantifié, 3/3) ; Q-013-C (cycle de vie dense réel, réponse exacte `GNOSTRAL`,
+8 Mio GPU ambiant après arrêt). Les classes de preuve et verdicts du QUESTLOG sont la référence :
une gate bornée `CLOSED` n'est pas une release produit.

Gates : `cargo test` du workspace ; runs d'évidence versionnés sous `evidence/runs/` et
`docs/lab/reports/` ; contrat de reproductibilité dans `docs/REPRODUCIBILITY.md`.

Points ouverts : Q-013-D (adaptateur moteur réel authentifié) NEXT / PROPOSED ; Q-014 (cycle de vie
de deux modèles), Q-015 (admission selon les ressources), Q-016 (SLO client) proposés non qualifiés ;
pas un serveur multi-modèle prêt à déployer.

## Architecture et interfaces

- Workspace Rust : moteur d'inférence, noyau, quantisation dense/embeddings/MoE, superviseur de processus, bancs d'essai.
- `QUESTLOG.md` est l'autorité d'exécution ; classes de preuve et verdicts dans `docs/EVIDENCE_MODEL.md`.
- `EngineProvider v0` (Rust) est le contrat expérimental épinglé : crate `0.0.1`, `publish = false`.
- Gates : `cargo test` du workspace ; runs d'évidence versionnés sous `evidence/runs/` et `docs/lab/reports/`.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| Q-010 : experts CPU Q2_K/Q3_K, médiane 9,51 → 20,18 tok/s sur un hôte et un modèle | Q-013-D : adaptateur moteur réel authentifié, NEXT / PROPOSED |
| Q-011 : placement au chargement 22/21/21 → 13/12/13 | Q-014 cycle de vie de deux modèles, Q-015 admission, Q-016 SLO client : proposés non qualifiés |
| Q-012 : un binaire, trois familles, 3/3 ; Q-013-C : cycle dense et +8 Mio GPU après arrêt | Pas un serveur multi-modèle prêt à déployer |

## Documentation

- `README.md`, `QUESTLOG.md`, `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md`
- `docs/ROADMAP.md`, `docs/ENGINE_PROGRAM.md`, `docs/EVIDENCE_MODEL.md`, `docs/ARCHITECTURE.md`
- `docs/REPRODUCIBILITY.md`, `docs/RELEASE.md`, `contracts/`, `evidence/runs/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Questions Q-010 à Q-013-C bornées dans le QUESTLOG ; aucune release produit revendiquée. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `QUESTLOG.md`, `docs/START_HERE.md`, `docs/CAPABILITY_MATRIX.md` et `docs/REPRODUCIBILITY.md`.
- **Gate.** `cargo test` du workspace ; runs d’évidence versionnés sous `evidence/runs/` et `docs/lab/reports/`.
- **Limite.** Q-013-D est NEXT/PROPOSED ; Q-014 à Q-016 sont proposés non qualifiés. Une gate bornée CLOSED n’est pas une release, et ce n’est pas un serveur multi-modèle prêt à déployer.

## Voir aussi

- [prologue — vulgarisation des dépôts](prologue.html)
