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

## Two languages from the first edition
Publishing one language and promising a translation later creates two unequal editions. Parity applies to locked fields: identifier, status, duration, classification, references and route paths. Prose may differ; the authority of the document must not.

| Field | Parity rule |
|---|---|
| Identifier and method | Equal across locales |
| Status and classification | Equal across locales |
| References | Same identifiers, defined in each language |
| Routes | Same shape, prefixed by the locale |
| Internal content | Absent on both sides |

### Strict frontmatter
Frontmatter is not decoration: it carries identity, evidence, date and source. A missing or divergent field must block the export rather than be filled with a default value.

### Semantic tree
An export for a consumer carries no executable HTML. Only approved nodes and attributes pass; script, style, iframe, event handlers and `javascript:` links are refused. The artifact is sorted deterministically and shipped with its hash.

### Example check
A French page quotes a workstation path; the English page does not. The check must fail on both sides, not only in the language where the pattern happened to be noticed.

<details><summary>Self-check</summary>Compare locked fields, resolve every local route, parse each document with the same allowlist and search for internal patterns in both languages. A single-language check does not prove parity.</details>

## Problem addressed
A partial translation or a loose export can suggest that two languages carry the same authority while they do not contain the same facts.

## Reproducible method
1. Write both sources with the same identifier and locked fields.
2. Define every reference in both languages.
3. Convert internal links into valid locale routes.
4. Run the same semantic lint on all locales.
5. Produce a deterministic artifact and lock its hash.
6. Refuse parity drift instead of silently repairing it.

## Qualification and limits
Structural parity does not prove equal writing quality in both languages. It only guarantees that locked facts and routes remain comparable.
