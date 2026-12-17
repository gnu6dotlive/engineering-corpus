---
id: 01-mandate
title: Mandate & slicing
duration: 12
status: draft
category: core
method_id: EC-M01
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- MANDATE.md with baseline, rights, oracle, exclusions and deadline; file inventory
  before and after.
success_criteria:
- The diff touches only the sorter; the test verifies order and stability; the owner
  explicitly accepts the scope. A file inventory alone does not prove the quality
  of the sort.
references:
- git-worktree
---
# Mandate & slicing

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

A request is not a capacity for action. Between "can you improve notification sorting?" and work that can be accepted or refused, one piece is missing: the **mandate**. A mandate ties an objective to a reference state, bounded rights and observable closure criteria. Without it, the author works on one interpretation, the reviewer judges another, and nobody can tell whether the result is what was asked for.

This chapter gives the minimal form of a mandate, how to slice a programme into verifiable work units, and the gates that keep a slice from starting on dangerous unknowns or ending on a task list. It replaces neither a legal contract nor a product specification: it makes the work **challengeable**.

## Why a mandate?

An unbounded objective expands. "Improve sorting" authorises rewriting storage, changing the input format, deploying earlier. Conversely, an over-narrow mandate blocks useful work. A good mandate is one a third party can read without knowing the original conversation: it names the starting point, what is allowed, what is forbidden, and how everyone will know it is done.

| Dimension | Question to answer | Required piece |
|---|---|---|
| Baseline | Which repository, commit and worktree? | Hash + `git status` |
| Scope | Which areas may be modified? | Allowed paths and exclusions |
| Authority | Who may read, write, execute or publish? | Explicit, bounded grant |
| Gate | What does success/failure mean? | RED/GREEN tests, expected results |
| Output | Which deliverables may be produced? | Patch, evidence, doc, decision |
| Prohibitions | What stops the slice? | Explicit list of non-rights |
| Deadline | Until when is the mandate valid? | Date or expiry condition |

The baseline is not paperwork: without an exact commit, evidence becomes untraceable as soon as the branch moves. Prohibitions are not politeness: they turn an implicit limit into a verifiable criterion. A deadline prevents an old mandate from being reused for new work.

### Work units

A **programme** contains workstreams; a **workstream** contains causal slices; a **slice** has one verifiable objective. This hierarchy avoids confusing a task list with proof of completion.

- **Programme**: "make notification sorting reliable" — several workstreams, several weeks.
- **Workstream**: "stabilise the order of urgent items" — a set of slices linked by one cause.
- **Slice**: "ensure two urgent items keep their relative order" — one oracle, a bounded diff, a reproducible result.

A slice that touches storage and sorting at once is not a slice: it is two disguised workstreams. Slicing it lets you say which diff caused which effect.

### Entry gate and exit gate

A slice may start only when dangerous unknowns are identified. Hypotheses are allowed, but they remain marked as such: "we assume the input order is stable" is a hypothesis, not a verified fact. The entry gate lists these hypotheses and how to test them; the exit gate requires the planned evidence and explicit scope acceptance.

## Worked example: Courier's notification sorter

Courier, a fictional service, receives notifications and displays them in the order `[urgent, normal, urgent]`. The initial request is: "improve sorting". The mandate written for the slice looks like this:

```text
MANDATE.md — slice T-014
Baseline      : courier repository @ commit 4f2a1c, clean worktree
Objective     : urgent items keep their relative order; output [urgent, urgent, normal]
Scope         : src/sort.py, tests/test_sort.py
Exclusions    : src/storage.py, migrations/, production configuration
Authority     : write in the worktree; run pytest; no network, no push
Oracle        : test_sort.py::test_urgent_stability and test_urgent_then_normal
Stop          : if storage must change, stop the slice and request an amendment
Deadline      : 2026-12-20 or end of the slice
Owner         : notifications team (accepts the diff)
```

The mandate makes three things visible. First the exact scope: two files, not the repository. Then the prohibition that matters: touching storage invalidates the slice, even if sorting becomes simpler. Finally the oracle: a test for order and stability, not a visual impression.

The accepted diff modifies only `src/sort.py` and `tests/test_sort.py`. The before/after inventory confirms it. The owner writes "scope accepted" on the commit. The evidence is complete; it says nothing about the quality of the rest of the service, and the mandate does not claim it does.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Vague verb | "improve", "optimise", "modernise" | replace with an input, an output and an oracle |
| Missing baseline | evidence attached to a moving branch | pin the commit and worktree |
| Elastic scope | the diff touches an unlisted file | stop and request a traceable amendment |
| Missing oracle | the reviewer judges style | write the test before coding |
| Implicit prohibition | "it was obvious not to touch storage" | write the exclusion in the mandate |
| Mandate without deadline | an October agreement authorises December work | date it or tie it to slice end |

The most common drift is not malicious: a new requirement arrives mid-slice and expands the mandate without a trace. The answer is not to refuse all change, but to require a dated amendment naming the new limit and the new evidence.

## Reproducible method

1. **Pin the baseline.** Record commit, branch, worktree and `git status`. If the tree is dirty, note the affected files without modifying them.
2. **State the objective in one verifiable sentence.** One input, one expected output, one property to preserve. Ban judgement verbs.
3. **Bound the scope.** List allowed paths and, separately, explicit exclusions.
4. **Declare rights.** Read, write, execute, publish: each right is named or refused. A write right implies neither push nor merge.
5. **Write the oracle before the work.** A test that fails for the right reason on the initial state and passes after the minimal change.
6. **Name the owner and the deadline.** The owner is the person who can accept or refuse the diff; the deadline bounds the mandate's validity.
7. **Plan the stop.** If a condition leaves the scope, the slice stops and an amendment is requested. A documented stop is a result, not a failure.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

Write a `MANDATE.md` for a fictional notification component: implement a new sorting method without touching the storage service. Add three explicit prohibitions.

<details><summary>Self-check</summary>Your mandate must name a commit, a file scope, the prohibitions, a deterministic test, a stop criterion and an inspectable output. It must not tacitly authorise deployment. Check that a reader who did not attend the conversation can tell, without asking, what is allowed and what is excluded.</details>

## Artifacts and qualification

The deliverable is a dated `MANDATE.md`, together with the before/after file inventory and the test results. Qualification requires the diff to stay within scope, the oracle to cover the requested property, and the owner to accept the scope explicitly.

A file inventory alone does not prove the quality of the sort: it shows where the code changed, not whether behaviour is correct. Conversely, a green test outside the scope does not prove the mandate was respected. Both pieces are required.

**Limits.** This chapter describes a working discipline, not a result guarantee. A well-written mandate compensates neither for a weak oracle nor for a wrong specification. It simply makes disagreements visible before they become expensive rework.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example an input containing two strictly identical notifications, or a sorting requirement that depends on the time zone.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
