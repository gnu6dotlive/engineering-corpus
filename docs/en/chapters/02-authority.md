---
id: 02-authority
title: Authority & agents
duration: 14
status: draft
category: core
method_id: EC-M02
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- Capability table; allowed, refused and expired cases; zero-write trace for refusals.
success_criteria:
- Every refused case keeps the witness file byte for byte. The trace proves only
  instrumented operations, not the absence of all network egress.
references:
- git-worktree
---
# Authority & agents

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

An agent that speaks confidently gains no additional right. **Authority** is a verifiable object: a bounded capability naming a subject, a resource, permitted operations, a duration and a trace. This chapter shows how to write these grants, how to check them at the point of execution, and why an agent — human or software — can neither extend its own mandate nor approve its own result.

The central distinction is simple: a capability describes what is **permitted**, not what is **desirable**. "The agent should only read" is an intention; "read allowed on `docs/**`, write refused, expires 2026-12-20T12:00Z" is a capability.

## Authority zones

| Zone | Examples | Rule |
|---|---|---|
| Observation | read files, inspect tests | no mutation |
| Proposal | produce an isolated patch | no integration |
| Bounded mutation | write allowed paths | diff audit |
| Integration | merge a branch | separate gate |
| Publication | public push, DNS, deployment | dedicated approval |

```mermaid
flowchart TD
  H[Operator] --> G[Explicit grant]
  G --> A[Local or remote agent]
  A --> R[Limited read]
  A --> P[Isolated proposal]
  P --> V{Independent review}
  V -->|approved| M[Bounded mutation or integration]
  V -->|refused| S[Stop]
```

Each zone is a boundary, not an automatic step. Moving from "proposal" to "bounded mutation" requires a new grant; moving from "mutation" to "publication" requires yet another. The same actor may occupy several zones, but never through a single implicit right.

### Anatomy of a capability

A complete capability has six fields: **subject** (who acts), **resource** (what), **operations** (read, write, execute, publish), **conditions** (paths, environment, time), **expiry** (UTC date or end of task), **evidence** (where the decision and refusal are logged). A missing field makes the capability uninterpretable; the default is then refusal.

### No transitive permissions

Permission to write in a worktree authorises neither `main`, nor push, nor key handling, nor approval of one's own result. A child process inherits its parent's rights only when the grant says so explicitly; a third-party tool, plugin or hook never creates a new right.

### LLM boundaries

The Copilot entry point is not proof that prompts stay local. Before reading secrets or private code, verify the real provider, network egress, telemetry, extensions, child processes and logs. A test with no observed outbound traffic does not prove the provider is local: it only proves that this test saw nothing.

## Worked example: Courier and the report

The fictional Courier component wants to write a report. Its agent holds a read right on the repository and nothing else. The request "generate the report" creates no write right: the agent produces a report proposal that stays outside the repository until a human accepts it.

If the owner grants a bounded mutation, the grant looks like this:

```text
grant G-07
subject     : agent-courier
resource    : courier worktree @ 4f2a1c
operations  : write
conditions  : examples/report.txt only; no network; no push
expires     : 2026-12-20T12:00:00Z
evidence    : execution trace + before/after hash
```

Three test cases are required. The **allowed** case writes `examples/report.txt` before expiry. The **refused** case attempts `src/report.py`: the witness file remains identical byte for byte. The **expired** case reuses the same grant after the deadline: the refusal is logged without copying protected content. The trace proves instrumented operations; it does not prove the absence of unobserved network egress.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| UI-only check | a hidden button stands in for access control | check the right at the execution boundary |
| Checked too early | right checked before a wait, reused after expiry | re-check at operation time |
| Implicit right | "the agent read, so it may write" | name every operation |
| Verbose log | the refusal copies a secret | log the reason, not the payload |
| Self-approval | the agent merges its own diff | independent review required |

The subtlest case is expiry: a grant valid at the start of a long task may expire during the wait. A system that checks only once at entry lets writes through after the deadline. The rule is to check at the point of execution, for every operation.

## Reproducible method

1. **List resource, operation and expiry.** Write the capability before granting it; if a field is missing, refuse.
2. **Check the right at the point of execution.** Not only at process entry: when the operation is attempted.
3. **Refuse by default for absent operations.** An unlisted operation is not "probably allowed".
4. **Separate proposal from publication.** A local patch is neither a merge nor a push; each needs its own grant.
5. **Log the refusal without copying protected data.** Reason and identifier suffice; the secret stays out of the log.
6. **Test the three cases.** Allowed, refused, expired — with a witness file whose hash is compared before and after.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

Draw the rights of an agent that may modify `examples/` but not `src/`, and show the tests without using the network.

<details><summary>Self-check</summary>The permissions must name `examples/**`, refuse `src/**`, forbid network and push, and bound the mandate duration. Logs are traces, not delegations. Also check the case where the agent attempts a relative path that escapes `examples/`.</details>

## Artifacts and qualification

The deliverables are a capability table, the allowed, refused and expired cases, and a trace showing zero writes for refusals. Qualification requires every refused case to keep the witness file byte for byte and expiry to be checked at execution time.

**Limits.** The trace proves only instrumented operations, not the absence of all network egress. This chapter certifies neither an LLM provider, nor a real configuration, nor regulatory compliance.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a symbolic link inside `examples/` pointing to `src/`, or an agent that bypasses the log.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
