---
id: 03-contract
title: Architecture & contracts
duration: 14
status: draft
category: core
method_id: EC-M03
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- CONTRACT.md; transition table; runnable example from Lab A; action identity log.
success_criteria:
- A valid request produces one action; a refused request produces none. The teaching
  model does not prove continuity of a real graphics engine.
references:
- python-unittest
---
# Architecture & contracts

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

An architecture is recognised less by its boxes than by what each box **refuses** to do. A library provides capabilities; a profile composes policies and behaviours; a surface presents a view; authority decides whether an action may run. These categories are not interchangeable, and mixing them produces systems where permission hides in an animation and data invents its own provenance.

This chapter shows how to write an **interface contract** that makes these boundaries explicit: inputs, outputs, errors, ownership, lifecycle, concurrency, cancellation, deprecation and surface level. It also uses a concrete case, the animated menu that triggers an action, to show where permission belongs and what the animation becomes when the action is refused.

## Separating responsibilities

| Responsibility | Contract example | Explicit refusal |
|---|---|---|
| Geometry | typed rectangles and transforms | does not decide content |
| Motion | timeline, interruption, continuity | does not sign a system action |
| Rendering | visible projection of state | does not invent the data source |
| Content | state and identity of elements | does not determine permission |
| Events | order and causality | does not exceed a grant |
| Data providers | provenance, cadence, error | does not authorise mutation |
| Policy/actions | capability checks | does not impose a UI theme |

The "explicit refusal" column matters most. A component that does not know what it does not do eventually does it: the renderer launches the action "because it is there", the provider caches data that should expire, motion decides that a click means approval.

### The interface contract in nine fields

| Field | Question | Example |
|---|---|---|
| `inputs` | What does the component receive, with which types and invariants? | `request_id`, `target`, `grant` |
| `outputs` | What does it produce, in which order? | one `done` event or `denied` |
| `errors` | Which errors are public, which internal? | `denied` is a state, not an exception |
| `ownership` | Who owns the action and its identity? | the orchestrator, not the renderer |
| `lifecycle` | Which states, which allowed transitions? | `idle → moving → done / denied` |
| `concurrency` | What happens on a duplicate? | same `request_id` = same action |
| `cancellation` | How to cancel without residual effect? | cancel before `done` produces nothing |
| `deprecation` | How is a surface retired? | notice, period, replacement |
| `surface` | `public-stable`, `public-experimental`, `internal`? | explicit, never inferred from the name |

A contract that omits concurrency lets two actions through for one request. A contract that omits cancellation lets a "cancelled" animation still produce its effect. Every missing field is a decision made by default by the code, not by the author.

### Transition example

When a surface changes anchor during a motion, state the observed start point, the target state, the interruption rule and the geometric invariants. A visually smooth animation is not proof that responsibilities are correct: it shows that pixels moved, not that the action was authorised exactly once.

## Worked example: Courier's animated menu

A fictional menu opens, moves and offers "Export". The user clicks; the menu requests an action. Three questions structure the contract.

1. **Where does permission go?** At the execution boundary, in the orchestrator that owns the `grant`. The animation curve never checks a right: it only reflects a state.
2. **What happens to the animation if the action is refused?** Refusal is an explicit business state (`denied`) the rendering may display; the menu returns to its initial position without launching a process.
3. **What if the user clicks twice during the interruption?** The second click reuses or rejects the same `request_id`; it does not create a second action.

```text
CONTRACT.md — Export menu
inputs      : request_id (uuid), target (allowed path), grant (capability)
outputs     : done(request_id) | denied(request_id, reason)
states      : idle → moving → done | denied
ownership   : orchestrator; the renderer never creates an action
concurrency : identical request_id ⇒ one action; duplicate ignored
cancellation: before done, cancels without effect; after done, no callback
surface     : public-experimental
```

The action identity log shows one `done` entry for two close clicks, and zero entries for a refused click. That is contract evidence: not animation smoothness, but uniqueness and refusal.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Sovereign renderer | the renderer launches the action on every frame | move permission to the execution boundary |
| Retry without identity | a new attempt bypasses deduplication | keep `request_id` in the retry |
| Unmodelled refusal | a refused action leaves a "finished" animation | add the `denied` state to the contract |
| Cosmetic cancellation | the element disappears, the effect persists | specify cancellation before `done` |
| Implicit contract | concurrency is "handled somewhere" | write the rule in the contract |

## Reproducible method

1. **Name the states.** `idle`, `moving`, `denied`, `done`; each transition has an entry condition and an output.
2. **Specify the inputs.** Typed `request_id` and `target`; an invalid input is refused before any effect.
3. **Decide who owns the action.** One owner; other components observe or project.
4. **Specify duplicates and cancellation.** Same identity = same action; cancel before `done` produces no effect.
5. **Write oracles.** Interruption, refusal and resumption: each case checks the number of actions and their identity.
6. **Declare the surface.** `public-stable`, `public-experimental` or `internal`, and the deprecation rule.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

An animated menu wants to launch a process. Where does permission go? What becomes of the animation if the action is refused?

<details><summary>Self-check</summary>Permission is checked at the execution boundary, not in the animation curve. Refusal is an explicit business state the rendering may reflect without giving authority to the visual component. Add the double-click case and cancellation during motion.</details>

## Artifacts and qualification

The deliverables are a `CONTRACT.md`, a transition table, the runnable example from Lab A and the action identity log. Qualification requires a valid request to produce one action and a refused request to produce none.

**Limits.** The teaching model does not prove the continuity of a real graphics engine, nor the race conditions of a real framework. It proves contract coherence on the tested cases.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a retry that changes target but keeps its identity, or a cancellation arriving after `done`.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
