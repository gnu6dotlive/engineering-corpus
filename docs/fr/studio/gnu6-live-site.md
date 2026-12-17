---
id: gnu6-live-site
title: gnu6.live — le site public
status: draft
category: studio
---
# gnu6.live — le site public

**Rôle.** Site public statique bilingue FR/EN (nginx, `public/`) : accueil gnosix, `/lab/`, `/docs/` ; portail client sur `/portail`.

| | |
|---|---|
| **Site** | <https://gnu6.live> |
| **Dépôt public** | <https://github.com/tension-atoi/gnu6-live> |
| **Contrat** | `AGENTS.md` ; autorité des claims : gnosix `docs/status/STATUS.md` |
| **État public (2026-12-17)** | `main` @ `0f01306` (2026-12-15) ; `npm run verify` (79 tests) et `npm run test:e2e` (34 tests) passés le 2026-12-17 |

## Périmètre

Le site n'a ni base, ni session, ni runtime applicatif. `content/registry.yaml` et
`docs/PUBLIC_CLAIM_LEDGER.md` décrivent l'application retirée : historiques, ni étendus ni publiés.
Chaque route a son pendant `/en/` ; pas de chemin réseau externe, pas d'évaluation dynamique, pas
d'accès fichier/shell.

Points ouverts : le portail public `in.gnu6.live` / `auth.gnu6.live` n'est pas encore déployé (routes
présentes dans l'edge public, réponse 502 tant que la pile `in-gnu6-live` n'est pas lancée).

## Architecture et interfaces

- Site statique bilingue FR/EN servi par nginx depuis `public/` : accueil gnosix, `/lab/`, `/docs/`, portail client `/portail`.
- Chaque route a son pendant `/en/` ; pas de base, pas de session, pas de runtime applicatif.
- `content/registry.yaml` et `docs/PUBLIC_CLAIM_LEDGER.md` décrivent l'application retirée.
- Gates : `npm run verify`, `npm run test:e2e` ; contrats `contracts/motion/`, déploiements `deploy/lab/` et `deploy/production/`.

## Ce qui est vérifié et ce qui reste ouvert

| Vérifié | Reste ouvert |
|---|---|
| `npm run verify` (79 tests) et `npm run test:e2e` (34 tests) passés le 2026-12-17 | Portail public `in.gnu6.live` / `auth.gnu6.live` non déployé |
| Aucun runtime applicatif, aucune évaluation dynamique, aucun accès fichier/shell | Réponse 502 tant que la pile du portail n'est pas lancée |
| Parité des routes FR/EN | Les historiques de l'application retirée ne sont pas publiés |

## Documentation

- `README.md`, `AGENTS.md`
- `docs/architecture/`, `docs/design/`, `docs/contracts/`, `docs/operations/`
- `docs/MAINTENANCE_GUIDE.md`, `docs/navigation-ledger.json`
- `contracts/motion/`, `deploy/lab/`, `deploy/production/`

## Historique daté

| Date | Fait public |
|---|---|
| 2026-12-17 | Site statique bilingue servi sous `/fr/` et `/en/`, sans base ni session. |

## Preuves et limites

- **Classe.** SOURCE-QUALIFIED : faits lus dans `README.md`, `content/registry.yaml`, `docs/PUBLIC_CLAIM_LEDGER.md` et `docs/architecture/`.
- **Gate.** Aucun runtime applicatif, aucune évaluation dynamique, aucun accès fichier ou shell depuis le site.
- **Limite.** Le portail public n’est pas déployé ; aucune disponibilité n’est garantie et les historiques de l’application retirée ne sont pas publiés.

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [gnosix.ds — design system portable](gnosix-ds.html)
