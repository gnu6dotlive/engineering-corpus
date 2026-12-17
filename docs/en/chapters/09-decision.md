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

## A decision is not a tone
A persuasive proposal grants no right. A decision is a dated act, taken by an identified owner, within an explicitly bounded scope. It separates what was observed, what was qualified and what remains a hypothesis.

| Field | Question |
|---|---|
| Owner | Who carries the decision and its revocation? |
| Date and scope | When, for which repository, branch and time window? |
| Evidence | Which command, artifact and result were consulted? |
| Limit | Which effect does the decision not authorize? |
| Fallback | How can it be undone without erasing the history? |

### Journal over memory
Keeping the decision in a dated journal lets a reader challenge a conclusion with its original context. A revoked decision receives a new entry; the old one is not rewritten. Implicit approval, silence and informal channels are not decisions.

### Reversibility
A reversible decision names its fallback artifact before it is applied. When no fallback exists, the decision requires additional explicit authority and proof that the irreversibility was accepted.

### Exercise
A local change is green and someone proposes merging it. Which fields must be filled before the action stops being a proposal?

<details><summary>Self-check</summary>Owner, date, scope, dated local evidence, explicit limit and verified fallback. A green pipeline names neither the decision owner nor the authorization window.</details>

## Problem addressed
An oral or tacit decision can later be invoked with a meaning different from the one it had when it was made.

## Reproducible method
1. Write the proposal in the journal before acting.
2. Name the owner, date and exact scope.
3. Attach the evidence and its evidence class.
4. State the effects that are not authorized.
5. Verify the fallback before applying the decision.
6. Keep the original entry if the decision is revoked.

## Qualification and limits
This chapter proposes a decision discipline, not a legal contract or a compliance guarantee. A journal does not prove that its author held the authority they claim; authority remains a separate question.
