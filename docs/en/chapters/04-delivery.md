---
id: 04-delivery
title: Slices & verification
duration: 12
status: draft
category: core
method_id: EC-M04
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- Expected RED log; GREEN log; adjacent test; bounded diff; slice manifest.
success_criteria:
- RED fails on the targeted property and GREEN passes on the same input. This causality
  does not replace a review of missing cases or production validation.
references:
- python-unittest
---
# Slices & verification

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

A slice starts with an oracle that fails **for the expected reason**, continues with the minimal change that makes it pass, and ends with recorded evidence. This cycle, often summarised `RED → GREEN → evidence`, is a discipline of causality: it shows that the test measures the change, not a favourable environment.

A `GREEN` without environment control is not enough. A `RED` caused by a missing import proves nothing about sorting. This chapter shows how to make the loop verifiable: preflight, causal oracle, minimal fix, adjacent tests, review and closure. It also shows the limits: a green test says nothing about the cases it does not cover.

## RED → GREEN → evidence

```mermaid
flowchart LR
  A[Baseline] --> R[Causal red test]
  R --> I[Minimal change]
  I --> G[Green tests]
  G --> P[Evidence + comparison]
  P --> C{Review gate}
  C -->|fail| R
  C -->|pass| D[Docs and closure]
```

| Gate | Minimum observed |
|---|---|
| Preflight | Git status + tool versions |
| Causality | expected initial failure |
| Correction | targeted tests green |
| Non-regression | adjacent tests + lint |
| Quality | diff-check + security |
| Closure | commit, limitations, evidence |

### What is a causal RED?

A red test is causal when its failure points at the targeted property and not at an environment accident. Three conditions: the test runs up to the assertion (no import error or missing fixture), the failure message names the property (`[urgent, urgent, normal]` expected, `[urgent, normal, urgent]` obtained), and the initial state fails reproducibly on the same input.

### Isolation

One worktree or sandbox per independent slice. Do not turn `main` into a test bench. Never make remote CI the only reproducibility evidence: CI can attest a state already proven locally, not replace local proof. A described local environment (versions, variables, command) makes the result readable again.

## Worked example: Courier's sorter

Courier receives `[urgent, normal, urgent]` and must produce `[urgent, urgent, normal]` while keeping the relative order of urgent items. The oracle targets two properties: priority sorting and stability.

```python
def test_urgent_then_normal():
    assert sort_notifications([("urgent", 1), ("normal", 2), ("urgent", 3)]) == [
        ("urgent", 1), ("urgent", 3), ("normal", 2)
    ]
```

Preflight records commit `4f2a1c`, empty `git status --short`, Python and pytest versions. The test fails on the faulty version with order `[urgent(1), normal(2), urgent(3)]`: the assertion compares identities, not just element count. A first failure caused by `ModuleNotFoundError` would have been a false RED: fix the environment before concluding.

After the minimal fix in `src/sort.py`, the targeted test passes, then the adjacent tests (existing sort, empty inputs, unknown priorities) and lint. The diff touches only `src/sort.py` and `tests/test_sort.py`. Closure records the exact command, exit codes, diff and the limit: "sorting unknown priorities is not handled here".

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Accidental RED | missing import, missing fixture | fix the environment, rerun |
| Tautological test | the test calls the same function as the code | write the expectation by hand |
| Incomplete oracle | counts two callbacks without examining identities | assert identities and order |
| Undescribed local GREEN | versions and command unknown | record environment and command |
| CI-only proof | "it passes on the runner" | replay locally and compare |
| Broad diff | the fix touches a neighbouring module | isolate in another slice |

The tautological test deserves special attention: `assert sort(x) == sorted(x, key=...)` reproduces the implementation and always passes. The oracle must be written from the business expectation, with values chosen to discriminate.

## Reproducible method

1. **Capture preflight.** Commit, `git status`, tool versions, relevant variables.
2. **Write an oracle on identities and order.** The expectation is written by hand, not recomputed by the tested code.
3. **Run the faulty version.** Check that the failure comes from the targeted property and record the exact message.
4. **Apply the minimal fix.** One objective per slice; everything else goes in another slice.
5. **Run adjacent cases.** Neighbouring tests, lint, diff-check; record the results.
6. **Record commands, exit codes and diff.** A reader must be able to replay the slice without guessing.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

Write a gate that fails if the expected number of events changes. Identify a case where that gate would be insufficient.

<details><summary>Self-check</summary>Count alone misses identities: also check the sorted inventory or a digest and explain why an exemption must be causally proven. For example, two events with different identities can produce the same count as a duplicated pair.</details>

## Artifacts and qualification

The deliverables are the expected RED log, the GREEN log, the adjacent test, the bounded diff and the slice manifest. Qualification requires RED to fail on the targeted property and GREEN to pass on the same input.

**Limits.** This causality replaces neither a review of missing cases nor production validation. A green test on a fictional scenario does not prove how the real system behaves under load, nor the quality of input data.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example an empty input, or an urgent item whose creation date changes the expected order.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
