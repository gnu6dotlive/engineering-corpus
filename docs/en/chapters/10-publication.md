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

## What this chapter establishes

Publishing is not one gesture. It is a chain of distinct objects: a canonical source, a built artifact, a mirror that distributes, a consumer that locks, a deployment that exposes. Each object carries a different authority; confusing them produces false sentences such as "it is online" when only a repository was pushed.

This chapter proposes a publication discipline: name the canonical host, build locally, lock the artifact by hash and revision, decide each public write and each deployment separately, and state explicitly what is not online.

## One canonical host, one mirror

A documentation edition names a canonical host. A publication mirror makes the same source more accessible; it does not create a second editorial authority. The two are linked by a source revision and an artifact hash, never by assumption.

| Object | Role | What it does not do |
|---|---|---|
| Canonical source | Prevails in case of divergence | Does not guarantee availability |
| Publication mirror | Distributes the source | Does not authorize editorial change |
| Locked artifact | Pins bytes and a revision | Does not prove a deployment |
| Deployment | Makes the artifact reachable | Is not inferred from a merge |

### Local first

Building and verifying offline before any remote write separates a method error from an infrastructure error. A remote pipeline is not a test bench: it attests a state already proven locally. If CI fails while local passes, the environment difference is information; if CI passes while local fails, CI must not be used to bypass the problem.

### Provenance and lock

A consumer verifies the exact artifact hash, the source revision, the route inventory and the document count. Any divergence fails closed. A hash without a named revision does not identify an edition: two builds could produce the same hash by accident, or the same revision could produce two different artifacts.

### Publication decision

Pushing to a public mirror, changing DNS, issuing a certificate and exposing a service are separate acts. Each needs its own owner, date and fallback. A publication state section must say explicitly what is not online, without euphemism.

## Worked example: the docs.gnu6.live chain

The `gnu6/engineering-corpus` forge is the canonical source. The GitHub repository `gnu6dotlive/engineering-corpus` is the publication mirror: it receives `main` by push and redirects the former address. A static consumer locks the bundle by its SHA-256 and source revision. The `docs.gnu6.live` host is declared **offline**; the built hub remains readable under `dist/`.

The verified chain looks like this:

```text
canonical source : forge gnu6/engineering-corpus @ a3355bc
bundle           : exports/gnu6-docs-content.v1.json
sha256           : 7e8ef33b… (46 documents)
consumer         : gnu6-docs-portal, content/bundle.lock.json
checks           : exact hash, source revision, document count
refusals         : altered sha256, wrong revision, count 40 instead of 46
mirror           : github.com/gnu6dotlive/engineering-corpus @ a3355bc
public host      : docs.gnu6.live — offline, not deployed
```

Three negative controls are required: an altered hash, a wrong revision and a modified document count must each make the consumer fail with an explicit reason. A consumer that silently repairs the lock protects nothing.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Green merge = online | "it is deployed" after an MR | separate merge, mirror and deployment |
| Mirror = second authority | two divergent versions | name the canonical host, link by revision |
| Hash alone | revision unknown | attach the source revision to the hash |
| Repairing consumer | mismatch silently fixed | fail closed with an explicit reason |
| Blurry publication state | "soon online" | say offline and what remains local |
| CI as test bench | errors discovered remotely | prove locally before pushing |

## Reproducible method

1. **Name the canonical host and mirror in the documentation contract.** Who prevails, who distributes.
2. **Build the artifact offline and record its hash.** The build is deterministic and needs no network.
3. **Pin the source revision in the consumer.** The lock holds hash, revision and document count.
4. **Verify the consumer refuses an altered artifact.** Three mutations, three explicit refusals.
5. **Decide each remote write and each deployment separately.** Each act has its owner, date and fallback.
6. **Document the real publication state, including offline status.** The reader must not guess whether the site responds.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

An artifact is built locally, a review is green and the mirror is up to date. Can you claim the site is online?

<details><summary>Self-check</summary>No. Build, review and mirror prove an edition available as source. Going online requires a separate deployment decision, a host check and a known fallback. Add what you would verify after deployment: certificate, routes, headers, exact 404.</details>

## Artifacts and qualification

The deliverables are the publication manifest, the versioned machine-readable registry, the artifact hash with its source revision and the dated local gate proof. Qualification requires the canonical source, mirror and locked consumer to be distinguished and a green merge never to be presented as a deployment.

**Limits.** This chapter describes a publication discipline, not a hosting procedure or an availability guarantee. It certifies no service, certificate or infrastructure.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a mirror updated before the canonical source, or a deployment serving an artifact built from another commit.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
