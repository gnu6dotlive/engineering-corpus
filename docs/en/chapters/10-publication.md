---
id: 10-publication
title: Publication, provenance and mirrors
duration: 16
status: draft
category: core
method_id: EC-M10
classification: proposed-principle
prerequisites:
- Chapters 05, 06 and 08
artifacts:
- Publication manifest
- Versioned machine-readable registry
- Artifact hash and source revision
- Dated local gate proof
success_criteria:
- The canonical source, publication mirror and locked consumer are distinguished.
- A green merge is never presented as a deployment.
references:
- canonical-origin
- artifact-hash
- mirror
---
# Publication, provenance and mirrors

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## One canonical host, one mirror
A documentation edition names a canonical host. A publication mirror makes the same source more accessible; it does not create a second editorial authority. The two are linked by a source revision and an artifact hash, never by assumption.

| Object | Role | What it does not do |
|---|---|---|
| Canonical source | Prevails in case of divergence | Does not guarantee availability |
| Publication mirror | Distributes the source | Does not authorize editorial change |
| Locked artifact | Pins bytes and a revision | Does not prove a deployment |
| Deployment | Makes the artifact reachable | Is not inferred from a merge |

### Local first
Building and verifying offline before any remote write separates a method error from an infrastructure error. A remote pipeline is not a test bench: it attests a state already proven locally.

### Provenance and lock
A consumer verifies the exact artifact hash, the source revision, the route inventory and the document count. Any divergence fails closed. A hash without a named revision does not identify an edition.

### Publication decision
Pushing to a public mirror, changing DNS, issuing a certificate and exposing a service are separate acts. Each needs its own owner, date and fallback. A publication state section must say explicitly what is not online.

### Exercise
An artifact is built locally, a review is green and the mirror is up to date. Can you claim the site is online?

<details><summary>Self-check</summary>No. Build, review and mirror prove an edition available as source. Going online requires a separate deployment decision, a host check and a known fallback.</details>

## Problem addressed
A green merge and an up-to-date mirror can wrongly suggest that a service is published and usable.

## Reproducible method
1. Name the canonical host and mirror in the documentation contract.
2. Build the artifact offline and record its hash.
3. Pin the source revision in the consumer.
4. Verify the consumer refuses an altered artifact.
5. Decide each remote write and each deployment separately.
6. Document the real publication state, including offline status.

## Qualification and limits
This chapter describes a publication discipline, not a hosting procedure or an availability guarantee. It certifies no service, certificate or infrastructure.
