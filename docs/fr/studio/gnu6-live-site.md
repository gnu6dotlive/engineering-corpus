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

## Documentation

- `README.md`, `AGENTS.md`
- `docs/architecture/`, `docs/design/`, `docs/contracts/`, `docs/operations/`
- `docs/MAINTENANCE_GUIDE.md`, `docs/navigation-ledger.json`
- `contracts/motion/`, `deploy/lab/`, `deploy/production/`

## Voir aussi

- [gnosix — coquille de bureau](gnosix.html)
- [gnosix.ds — design system portable](gnosix-ds.html)
