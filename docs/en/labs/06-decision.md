---
id: lab-decision
title: Lab F — Journaled decision
duration: 25
status: draft
category: lab
method_id: EC-L06
classification: recommendation
prerequisites:
- Python 3.10+
- Chapters 01, 02 and 09
artifacts:
- Fictional six-field decision
- Journal keeping the original entry
- Logs of three explicit refusals
success_criteria:
- The valid decision succeeds with six fields and one journal entry.
- "Three mutations fail with an explicit reason: owner, fallback, rewritten history."
references:
- decision-journal
- reversibility
---
# Lab F — Journaled decision

**Fictional scenario:** a decision must name its owner, date, scope, evidence, limit and fallback. The check refuses any incomplete decision and any rewrite of the original entry.

## Run offline
```bash
python3 examples/decision_lab.py
python3 examples/decision_lab.py --missing-owner
python3 examples/decision_lab.py --no-fallback
python3 examples/decision_lab.py --rewrite
```

[Download the fixture](/examples/decision_lab.py). The script writes no file and opens no network. It prints one JSON line: `PASS` with field and journal counts, or `REFUSED` with the refusal reasons.

## Operational method
1. Check the six required fields: owner, date, scope, evidence, limit, fallback.
2. Check the date format; an arbitrary string is not a date.
3. Refuse an unbounded scope: a decision without a limit is not bounded.
4. Require a named fallback before application.
5. On revocation, append an entry; never rewrite the original entry.

## Exercise and counterexample
Predict the refusal reason for each mutation. Dated evidence does not replace an owner; a named fallback does not authorize an unbounded scope; a revoked decision that erases its origin is no longer challengeable.

<details><summary>Self-check</summary>The valid case returns `PASS` with `fields: 6` and `journal: 1`. Mutations return a non-zero code and respectively `missing owner`, `missing fallback` and `history rewritten`. No check silently completes the decision.</details>

## Qualification and limits
A PASS proves the fictional decision discipline, not the real authority of the owner or the quality of the evidence. The fixture checks neither signature, publication channel nor legal compliance.
