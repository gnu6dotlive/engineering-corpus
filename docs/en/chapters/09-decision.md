---
id: 09-decision
title: Decision, journal and reversibility
duration: 14
status: draft
category: core
method_id: EC-M09
classification: proposed-principle
prerequisites:
- Chapters 01, 02 and 05
- Reading a dated journal
artifacts:
- Dated decision journal
- Decision naming owner, scope, evidence and limit
- Reversibility trace
success_criteria:
- Every published decision names its owner, date, scope and evidence.
- A revoked decision keeps its history instead of being rewritten.
references:
- decision-journal
- reversibility
---
# Decision, journal and reversibility

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

A persuasive proposal grants no right. A decision is a dated act, taken by an identified owner, within an explicitly bounded scope. It separates what was observed, what was qualified and what remains a hypothesis. This chapter shows how to write these decisions in a **journal**, how to revoke them without erasing history, and how to prepare the way back before acting.

Without a journal, collective memory drifts: an oral decision is quoted with a different meaning, a temporary exception becomes a permanent rule, and nobody remembers who had the right to decide. A journal adds no bureaucracy; it makes decisions challengeable with their original context.

## Decision fields

| Field | Question |
|---|---|
| Owner | Who carries the decision and its revocation? |
| Date and scope | When, for which repository, branch and time window? |
| Evidence | Which command, artifact and result were consulted? |
| Limit | Which effect does the decision not authorize? |
| Fallback | How can it be undone without erasing the history? |

A decision without an owner is a rumour. A decision without a date cannot be compared with a newer one. A decision without a limit authorises everything not explicitly forbidden — which is too much. A decision without a fallback is a bet.

### Journal over memory

Keeping the decision in a dated journal lets a reader challenge a conclusion with its original context. A revoked decision receives a new entry; the old one is not rewritten. Implicit approval, silence and informal channels are not decisions. The journal also distinguishes evidence classes: a decision based on a hypothesis says so.

### Reversibility

A reversible decision names its fallback artifact before it is applied. When no fallback exists, the decision requires additional explicit authority and proof that the irreversibility was accepted. The fallback must be verified, not merely named: a missing previous artifact is not a fallback.

## Worked example: Courier's publication

The Courier team considers publishing a documentation edition. A proposal circulates: "we publish tomorrow, it is green locally". The journal records a first entry:

```text
D-2026-12-17-01
owner    : documentation team
date     : 2026-12-17
scope    : docs.gnu6.live, edition 2026-12-17, main branch
evidence : local build 128 pages, check.py OK, content review done
limit    : authorises neither the public mirror, nor DNS, nor the TLS certificate
fallback : previous artifact kept, route switch can be disabled
```

The next day the decision is revoked because a security fix is in progress. The first entry is not erased: `D-2026-12-18-01` is appended, citing `D-2026-12-17-01`, stating the reason and the new condition. A reader can follow the complete story. A silently rewritten entry would have erased the reason for the delay.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Oral decision | "we had said that" | write the entry before acting |
| Implicit approval | silence means agreement | require an owner and a date |
| Rewritten history | the original entry disappears | append a revocation, do not erase |
| Undated evidence | impossible to know what was seen | attach command, artifact and class |
| Missing limit | the decision authorises everything | list unauthorised effects |
| Fictional fallback | artifact missing during an incident | verify the fallback before applying |

## Reproducible method

1. **Write the proposal in the journal before acting.** Identifier, owner, date, scope.
2. **Name the owner, date and exact scope.** One responsible person, a bounded time window.
3. **Attach the evidence and its evidence class.** E0 to E6; never promote silently.
4. **State the unauthorised effects explicitly.** What the decision does not allow is part of the decision.
5. **Verify the fallback before applying.** The return artifact exists and has been tried.
6. **Keep the original entry if the decision is revoked.** Append a linked entry with a reason.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

A local change is green and someone proposes merging it. Which fields must be filled before the action stops being a proposal?

<details><summary>Self-check</summary>Owner, date, scope, dated local evidence, explicit limit and verified fallback. A green pipeline names neither the decision owner nor the authorization window. Add the distinction between merging and publishing.</details>

## Artifacts and qualification

The deliverables are the dated journal, the complete decision entry and the reversibility trace. Qualification requires every published decision to name owner, date, scope and evidence, and a revoked decision to keep its history.

**Limits.** This chapter proposes a decision discipline, not a legal contract or a compliance guarantee. A journal does not prove that its author held the authority they claim; authority remains a separate question, addressed in chapter 02.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a decision taken by two owners who contradict each other, or a revocation arriving after application.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
