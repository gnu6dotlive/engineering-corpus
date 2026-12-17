---
id: gnu6-live-site
title: gnu6.live — the public site
status: draft
category: studio
---
# gnu6.live — the public site

**Role.** Bilingual static public site FR/EN (nginx, `public/`): gnosix landing, `/lab/`, `/docs/`; client portal at `/portail`.

| | |
|---|---|
| **Site** | <https://gnu6.live> |
| **Public repository** | <https://github.com/tension-atoi/gnu6-live> |
| **Contract** | `AGENTS.md`; claim authority: gnosix `docs/status/STATUS.md` |
| **Public state (2026-12-17)** | `main` @ `0f01306` (2026-12-15); `npm run verify` (79 tests) and `npm run test:e2e` (34 tests) passed on 2026-12-17 |

## Scope

The site has no database, no session, no application runtime. `content/registry.yaml` and
`docs/PUBLIC_CLAIM_LEDGER.md` describe the retired application: historical, neither extended nor
published. Every route has its `/en/` counterpart; no external network path, no dynamic
evaluation, no file/shell access.

Open points: the public portal `in.gnu6.live` / `auth.gnu6.live` is not deployed yet (routes
present in the public edge, 502 response until the `in-gnu6-live` stack is started).

## Architecture and interfaces

- Bilingual FR/EN static site served by nginx from `public/`: gnosix home, `/lab/`, `/docs/`, client portal `/portail`.
- Every route has its `/en/` counterpart; no database, no session, no application runtime.
- `content/registry.yaml` and `docs/PUBLIC_CLAIM_LEDGER.md` describe the retired application.
- Gates: `npm run verify`, `npm run test:e2e`; contracts `contracts/motion/`, deployments `deploy/lab/` and `deploy/production/`.

## What is verified and what remains open

| Verified | Still open |
|---|---|
| `npm run verify` (79 tests) and `npm run test:e2e` (34 tests) passed on 2026-12-17 | Public portal `in.gnu6.live` / `auth.gnu6.live` not deployed |
| No application runtime, no dynamic evaluation, no file/shell access | 502 response until the portal stack is started |
| FR/EN route parity | Retired application history is not published |

## Documentation

- `README.md`, `AGENTS.md`
- `docs/architecture/`, `docs/design/`, `docs/contracts/`, `docs/operations/`
- `docs/MAINTENANCE_GUIDE.md`, `docs/navigation-ledger.json`
- `contracts/motion/`, `deploy/lab/`, `deploy/production/`

## Dated history

| Date | Public fact |
|---|---|
| 2026-12-17 | Bilingual static site served under `/fr/` and `/en/`, with no database or session. |

## Evidence and limits

- **Class.** SOURCE-QUALIFIED: facts read in `README.md`, `content/registry.yaml`, `docs/PUBLIC_CLAIM_LEDGER.md` and `docs/architecture/`.
- **Gate.** No application runtime, no dynamic evaluation and no file or shell access from the site.
- **Limit.** The public portal is not deployed; no availability is guaranteed and the retired application history is not published.

## See also

- [gnosix — desktop shell](gnosix.html)
- [gnosix.ds — portable design system](gnosix-ds.html)
