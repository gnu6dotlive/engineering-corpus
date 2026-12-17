---
id: 06-documentation
title: Documentation & SDK
duration: 14
status: draft
category: core
method_id: EC-M06
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- Export inventory; runnable example; symbol errors; references and target edition.
success_criteria:
- Lab B blocks the unknown symbol and runs the known example. Compilation alone proves
  neither usability nor future API stability.
references:
- diataxis
- python-unittest
---
# Documentation & SDK

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

Documentation does not create an API. It describes what exists in a versioned artifact, with an explicit status. When a guide mentions a symbol absent from the code, the reader cannot compile the example; when a tutorial promises stability the code never had, documentation becomes a source of debt. This chapter shows how to distinguish documentation genres, extract the real surface, refuse an unknown symbol and publish FR/EN together.

The base rule is simple: **no document promotes an API**. A guide, tutorial or reference page describes a surface; only code and its contract decide what is public, experimental or internal.

## Four genres, four authorities

| Type | Source of truth | Verification |
|---|---|---|
| Rust API | public signatures and `rustdoc` | doctests, API diff |
| Integration SDK | guides + version-targeted examples | compilation/contracts |
| Network protocol | actually exposed schema | contract tests |
| Architecture | decisions and boundaries | links to code and ADRs |
| Runbook | authorised operations | controlled rehearsal |

A **reference** describes the compiled surface; a **guide** explains composition; a **tutorial** exercises learning; a **runbook** governs operations. These genres do not share editorial authority: a runbook is not an API promise, a tutorial is not an exhaustive reference, and a guide cannot invent an export.

```mermaid
flowchart LR
  SRC[Versioned code] --> EXT[Deterministic extraction]
  EXT --> LLM[Local LLM proposal]
  LLM --> VAL[Tests + symbols + links]
  VAL --> HUM[Editorial review]
  HUM --> WEB[Static FR/EN site]
```

### Mandatory labels

`public-stable`, `public-experimental`, `internal`, `deprecated`, `retired`. A label is a compatibility statement, not decoration: `public-stable` promises that a breaking change will follow a deprecation cycle; `public-experimental` says no stability is acquired. Published documentation ≠ compatibility commitment: a missing label is a defect, not a neutral.

### Extraction before writing

Before writing, extract: the list of public exports at the target commit, signatures, error types, runnable examples and the tests covering them. This extraction is deterministic; it depends on neither a model nor a summary. An LLM may propose prose, never the symbol list.

## Worked example: Courier's queue and the invented symbol

An agent writes a guide page for a fictional `Queue` library. It says: "call `Surface::morph_to` to change anchor". The export inventory extracted from the target commit contains `Queue.enqueue`, `Queue.dequeue`, `Queue.len` and nothing else. The validator compares every cited symbol to the inventory: `Surface::morph_to` is unknown, publication is blocked.

```text
validate_doc.py — report
target commit : 9c1e4b7
symbols cited : Queue.enqueue, Queue.dequeue, Surface::morph_to
inventory     : Queue.enqueue, Queue.dequeue, Queue.len
result        : REFUSED — unknown symbol Surface::morph_to (guide/queue.md:14)
```

The `Queue.enqueue` example is then extracted into a compilable file and executed. The guide passes only if the symbol exists **and** the example runs. Compilation alone proves neither usability nor future API stability: it proves the text describes a real surface at the pinned commit.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Invented symbol | the reader cannot compile the example | deterministic extraction + validation |
| Inventory from another commit | the symbol existed before, not now | pin the inventory to the target commit |
| Missing label | impossible to know whether the API is stable | require one label per surface |
| Tutorial without runnable example | the reader cannot verify | extract and run the example |
| FR only | the EN edition drifts silently | maintain FR/EN together |
| Runbook inside reference | operations contaminate the contract | separate the genres |

## Reproducible method

1. **Choose the genre.** Reference, tutorial, guide or runbook; editorial authority follows.
2. **Pin the target version.** Exact commit or tag; the inventory is produced on that state.
3. **Extract the exports.** Deterministic list of public symbols and their signatures.
4. **Match every used symbol to the inventory.** A missing symbol blocks publication.
5. **Run the example.** The document's code is compiled and executed, not merely proofread.
6. **Separate observed behaviour from compatibility status.** A test result does not promote the label.
7. **Maintain FR/EN together.** Both languages share the same symbols, commit and status.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

An agent fabricates `Surface::morph_to` in a guide. Design the automaton that blocks its publication.

<details><summary>Self-check</summary>Extract symbols from the target HEAD, validate links and import a compilable example; an unknown name fails. The agent has no power to promote the API. Add the case of an example that compiles but whose symbol has been deprecated.</details>

## Artifacts and qualification

The deliverables are an export inventory, a runnable example, the symbol errors and the target edition references. Qualification requires Lab B to block the unknown symbol and run the known example.

**Limits.** Compilation alone proves neither usability nor future API stability. This chapter certifies no distributed SDK: it describes a documentation verification method.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a guide still true for `Queue.enqueue` but false for an overload added in another language, or a deprecated version still cited.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
