---
id: lab-bilingual
title: Lab E — Bilingual parity
duration: 25
status: draft
category: lab
method_id: EC-L05
classification: recommendation
prerequisites:
- Python 3.10+
- Chapters 06 and 11
artifacts:
- Fictional FR/EN pair
- Divergent fields report
- Logs of three explicit refusals
success_criteria:
- The valid pair succeeds with two locales and five locked fields.
- Three mutations fail with an explicit reason for status, references and internal pattern.
references:
- locale-parity
- semantic-bundle
---
# Lab E — Bilingual parity

**Fictional scenario:** two paired documents share their locked fields while their prose differs. The check must detect any status drift, reference drift or internal pattern without silently repairing the pair.

## What you will produce

| Step | Expected production |
|---|---|
| 1. Pair | Two FR/EN documents with a common identifier |
| 2. Fields | `id`, `status`, `duration`, `classification`, `references` |
| 3. Comparison | Field-by-field divergence, named locale |
| 4. Patterns | Internal-pattern lint on both languages |
| 5. Refusal | Three mutations, three explicit reports |
| 6. Trace | Reproducible JSON line per case |

## Run offline

```bash
python3 examples/bilingual_lab.py
# expected exit 0 — {"locales": 2, "locked_fields": 5, "status": "PASS"}
python3 examples/bilingual_lab.py --broken-status
# expected exit 1 — {"fields": ["status"], "status": "REFUSED"}
python3 examples/bilingual_lab.py --broken-reference
# expected exit 1 — {"fields": ["references"], "status": "REFUSED"}
python3 examples/bilingual_lab.py --internal-pattern
# expected exit 1 — {"fields": ["en:internal-pattern"], "status": "REFUSED"}
```

[Download the fixture](/examples/bilingual_lab.py). The script writes no file and opens no network. It prints one JSON line: `PASS` with locale and locked-field counts, or `REFUSED` with the divergent fields.

## Operational method

1. Read the five locked fields: identifier, status, duration, classification, references.
2. Compare each field across locales without using prose to decide authority.
3. Parse both prose versions with the same internal-pattern list.
4. Refuse the whole pair as soon as a field differs or an internal pattern appears.
5. Keep the divergence report for challenge; never auto-repair.
6. Rerun after human correction, with the same command.

## Exercise and counterexample

Predict the reported field for each mutation before running it. Identical prose does not prove parity when references differ; equal status does not prove the absence of an internal pattern. The three checks are complementary.

<details><summary>Self-check</summary>The valid case returns `PASS` with `locales: 2` and `locked_fields: 5`. Mutations return a non-zero code and respectively `status`, `references` and `fr:internal-pattern` or `en:internal-pattern`. No check rewrites the pair.</details>

## Qualification and limits

A PASS proves structural parity for the fictional scenario, not equivalent writing quality. The fixture checks neither human translation, accessibility nor editorial congruence.
