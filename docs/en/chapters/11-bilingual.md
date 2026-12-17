---
id: 11-bilingual
title: Bilingual parity and semantic export
duration: 14
status: draft
category: core
method_id: EC-M11
classification: recommendation
prerequisites:
- Chapters 06 and 10
artifacts:
- Paired FR/EN sources
- Deterministic semantic bundle
- Parity report for locked fields
success_criteria:
- Every document has a locale pair and equal identifiers.
- No internal path, private host or agent marker appears in public content.
references:
- locale-parity
- semantic-bundle
---
# Bilingual parity and semantic export

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

Publishing one language and promising a translation later creates two unequal editions: the English version becomes an appendix, fixes land on one side only, and links diverge. This chapter shows how to treat bilingualism as a verifiable property — **parity** — and how to export a document to a consumer without shipping executable HTML.

Two distinct mechanisms: parity covers locked fields (identifier, status, duration, classification, references, routes); semantic export carries a tree of approved nodes, with a hash and a revision. Prose may differ between languages; the authority of the document must not.

## Two languages from the first edition

| Field | Parity rule |
|---|---|
| Identifier and method | Equal across locales |
| Status and classification | Equal across locales |
| References | Same identifiers, defined in each language |
| Routes | Same shape, prefixed by the locale |
| Internal content | Absent on both sides |

### Strict frontmatter

Frontmatter is not decoration: it carries identity, evidence, date and source. A missing or divergent field must block the export rather than be filled with a default value. A `draft` status on one side and `adopted` on the other is an authority divergence, not a typo.

### Semantic tree

An export for a consumer carries no executable HTML. Only approved nodes and attributes pass; script, style, iframe, event handlers and `javascript:` links are refused. The artifact is sorted deterministically and shipped with its hash. The consumer verifies this hash, the source revision and the document count; any divergence fails closed.

## Worked example: Courier's sheet

A French page quotes a workstation path; the English page does not. The check must fail on both sides, not only in the language where the pattern happened to be noticed. Similarly, if the French page references `decision-journal` and the English page only `reversibility`, reference parity fails even if both texts look equivalent.

```text
parity_report — gnosix
locales          : fr, en
locked fields    : id, status, duration, classification, references
divergence       : en.references missing decision-journal
internal pattern : fr line 12 matches /home/
result           : REFUSED (2 findings)
```

The report names the locale and the field; it does not repair. Automatically fixing a status divergence would mean choosing authority on the owner's behalf. The check blocks, the author decides, then reruns.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Partial translation | an empty or missing EN page | require the pair before publication |
| Divergent status | FR `adopted`, EN `draft` | block and let the owner decide |
| Asymmetric references | a reference defined on one side only | define it in both languages |
| Internal pattern | a path or private host leaks | lint both languages, fail closed |
| Single-language check | only FR analysed | run the same lint everywhere |
| Executable export | script or event handler in the bundle | node and attribute allowlist |

## Reproducible method

1. **Write both sources with the same identifier and locked fields.** Frontmatter is the first parity evidence.
2. **Define every reference in both languages.** A missing reference is a divergence, not a detail.
3. **Convert internal links into valid locale routes.** Wiki links or relative paths are resolved or refused.
4. **Run the same semantic lint on all locales.** Same allowlist, same internal patterns.
5. **Produce a deterministic artifact and lock its hash.** Stable sort, source revision, document count.
6. **Refuse parity drift instead of silently repairing it.** The report names field and locale.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

A French page quotes a local path absent from the English page. Does the single-language EN check pass? What must the gate do?

<details><summary>Self-check</summary>The EN check passes, but the FR check fails; the gate must refuse the whole pair and name the faulty locale. A check that reads only one language does not prove parity. Add the case of a status divergence between the two languages.</details>

## Artifacts and qualification

The deliverables are the paired FR/EN sources, the deterministic semantic bundle and the parity report for locked fields. Qualification requires every document to have a locale pair with equal identifiers and no internal path, private host or agent marker in public content.

**Limits.** Structural parity does not prove equal writing quality in both languages. It only guarantees that locked facts and routes remain comparable. The chapter certifies neither human translation nor linguistic compliance.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example an EN page adding a section absent from FR, or an export omitting one locale's document.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
