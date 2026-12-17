---
id: lab-api
title: Lab B — Verifiable API
duration: 25
status: draft
category: lab
method_id: EC-L02
classification: recommendation
prerequisites:
- Python 3.10+
- Chapters 01–06
artifacts:
- RED/GREEN logs
- Bounded conclusion
success_criteria:
- Expected failure of the negative case; exit 0 for the positive case
references:
- python-unittest
---
# Lab B — Publish an API without hallucination

**Fictional scenario:** an agent produces an SDK page from a fictional library. You will verify that the documentation describes a real surface and that every cited symbol exists in the target commit's inventory.

## What you will produce

| Step | Expected production |
|---|---|
| 1. Inventory | Public exports extracted from the target commit |
| 2. Status | `public-stable`, `public-experimental` or `internal` per interface |
| 3. Proposal | Guide written from the inventory (LLM optional) |
| 4. Validation | Unknown symbol refused, known example executed |
| 5. Evidence | Every claim tied to E1, E2 or higher |
| 6. Edition | FR + EN, reciprocal links, release notes |

## Run the fixture

From the repository root, without installation or model:

```bash
python3 examples/api_lab.py --symbol Queue.morph_to
# expected exit 1 — unknown symbol: Queue.morph_to; inventory: ['Queue.enqueue']
python3 examples/api_lab.py
# expected exit 0 — {"example": ["parcel"], "exports": ["Queue.enqueue"], "symbol": "Queue.enqueue"}
python3 scripts/test_labs.py
# expected exit 0
```

[Download the fixture](/examples/api_lab.py). The script extracts a minimal AST inventory from a fictional library and compares the requested symbol. No network, no cloud access, no file written.

## Operational method

1. **Pin the commit and extract public exports.** For a Rust project, `rustdoc` and API extraction with a pinned toolchain; for the Python fixture, AST.
2. **Declare each interface status.** One explicit label per surface; a missing label blocks publication.
3. **Produce a guide proposal.** By an isolated local LLM if available, otherwise directly from the inventory; the model never has authority over the symbol list.
4. **Compile and run a minimal example.** The document's code is executed, not merely proofread.
5. **Tie every claim to evidence.** E1, E2 or higher as appropriate; no silent promotion.
6. **Produce FR + EN.** Reciprocal links, release notes, same symbols and same commit.

## Observation and exercise

The negative case requests `Queue.morph_to`, absent from the AST inventory; the positive case uses `Queue.enqueue` and checks its result. Add a fictional export and its example, then an unknown signature. The Python fixture lowers prerequisites; transferring to Rust requires separate evidence with a pinned toolchain.

<details><summary>Success criteria</summary>No invented symbols, no implicit cloud access, examples that compile, published classification with limits and documented human review.</details>

## Evidence, limits and cleanup

Keep commands, outputs, exit codes and HEAD. RED must fail on the unknown symbol, never on a broken environment. Compilation alone proves neither usability nor future API stability; the fixture certifies no distributed SDK.
