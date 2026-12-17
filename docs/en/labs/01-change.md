---
id: lab-change
title: Lab A — Qualified change
duration: 25
status: draft
category: lab
method_id: EC-L01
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
# Lab A — Qualified change

**Fictional scenario:** an interface component must change anchor during a transition without losing its state or executing a privileged action. You will qualify a change by separating what is proven from what is merely visible.

## What you will produce

| Step | Expected production |
|---|---|
| 1. Mandate | Bound paths, HEAD and prohibitions |
| 2. Contract | Define target, interruption, lifecycle and authority |
| 3. Oracle | Make a test fail on interruption/resumption |
| 4. Implementation | Build a minimal slice in a worktree |
| 5. Verification | Unit tests, integration, captures, diff |
| 6. Publication | Separate behavioural evidence from marketing |

Each row is distinct evidence. A mandate is not a test; a contract is not a capture; a capture is not proof of uniqueness. The main trap is that a visually convincing animation can hide an action triggered twice: the oracle must isolate that causality.

## Run the fixture

From the repository root, without installation or model:

```bash
python3 examples/change_lab.py --broken
# expected exit 1 — AssertionError: expected one r1 action, got ['r1', 'r1']
python3 examples/change_lab.py
# expected exit 0 — {"actions": ["r1"], "denied_action_count": 0, "target": "left"}
python3 scripts/test_labs.py
# expected exit 0
```

[Download the fixture](/examples/change_lab.py). The script reads no real repository, writes no file and opens no network. It imitates a transition with two requests `r1` and `r2`: the faulty version replays `r1` after interruption; the fixed version deduplicates `r1` and refuses `r2`.

## Operational method

1. **Write the mandate.** Commit, allowed files, prohibitions (no network, no push), expected oracle.
2. **Write the contract.** States `idle`, `moving`, `denied`, `done`; `request_id` identity; who owns the action.
3. **Prepare RED.** Run the negative case and check that the failure names the duplicate action, not an import error.
4. **Fix minimally.** The fix touches only deduplication; the rest of the component stays unchanged.
5. **Verify GREEN.** Same input, same command; the positive case produces one action and zero refused actions.
6. **Close with evidence.** Commands, outputs, exit codes, HEAD and bounded diff.

## Observation and exercise

The faulty case repeats `r1` after interruption; the fixed case deduplicates `r1` and refuses `r2`. Change targets and add an independent identity: predict the action list before running.

<details><summary>Success criteria</summary>No production change; an explicit interruption contract; a test proving action uniqueness; a set of timestamped evidence; a demonstrable rollback. RED fails on the duplicate, never on a broken environment.</details>

## Evidence, limits and cleanup

Keep commands, outputs, exit codes and HEAD. These fixtures execute no system action and no graphics engine, and certify no external API. A PASS proves the fictional scenario and test causality, not the continuity of a real graphical interface.
