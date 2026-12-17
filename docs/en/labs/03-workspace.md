---
id: lab-workspace
title: Lab C — Workspace Hygiene & Git Topology
duration: 40
status: draft
category: lab
method_id: EC-L03
classification: recommendation
prerequisites:
- Git 2.30+
- Python 3.10+
- Chapter 08
artifacts:
- Git inventory
- Hashes of preserved bytes and index
- Ancestry in both directions
success_criteria:
- Dirty files and index unchanged; divergence proven both ways
references:
- git-worktree
- git-merge-base
---
# Lab C — Workspace Hygiene & Git Topology

## Problem and invariants

Courier has a staged change, an unstaged change and an untracked note. You must create a slice from an explicit baseline without moving, erasing or committing that work. Worktrees share objects and refs: they are not security boundaries.

## What you will produce

| Step | Expected production |
|---|---|
| 1. Inventory | `git status --porcelain`, `HEAD`, `git worktree list` |
| 2. Preservation | Hashes of dirty bytes and index content |
| 3. Baseline | Clean worktree at the pinned commit |
| 4. Topology | Two independent commits from the baseline |
| 5. Ancestry | Four `--is-ancestor` checks and 1/1 divergence |
| 6. Closure | Before/after comparison, repository kept |

## Run on fictional repositories only

From the root, use an empty evidence directory chosen for the lab:

```bash
python3 examples/workspace_lab.py --output evidence/runs/workspace-trial
# expected exit 0 — manifest.json + logs + preserved worktrees
```

[Download the fixture](/examples/workspace_lab.py). The script creates a new temporary repository under that directory; it accepts no existing repository as a target and keeps worktrees for inspection. It neutralises global Git configuration and hooks. No network or private repository access.

## Operational method

1. Read `git status --porcelain`, `git rev-parse HEAD` and `git worktree list --porcelain` in the fictional repository named by the manifest.
2. Compare hashes of `tracked.txt` and `notes.txt` and the content of `git show :tracked.txt`; backing up bytes is not backing up the index.
3. Read the two independent commits created from the baseline. No dirty work is transferred to the worktrees.
4. Check `git merge-base --is-ancestor baseline slice`: exit 0. Check slice → other and other → slice: exit 1 both ways; any other code is an error, not divergence.
5. Check `git rev-list --left-right --count slice...other`: 1 and 1. The common merge-base must equal the baseline.
6. Compare files, index, status and HEAD before/after. Keep the repository for challenge; no forced deletion.

## Exercise and counterexample

Predict ancestry if a branch starts from the slice commit instead of the baseline, then adapt a copy of the fixture. Two branches existing does not mean they diverge. `reset --hard` or `clean -fd` can destroy work; it is never a preflight tool in this lab.

<details><summary>Self-check</summary>The manifest contains three exact commits, the preserved index and hashes, the four ancestry checks, the 1/1 divergence and raw logs. For the descending variant, slice is an ancestor of the new branch (0), the reverse returns 1. Distinguish expected failure from Git error.</details>

## Qualification and limits

A PASS proves the fictional scenario, not every conflict, submodule, ignored file, Git filter or recovery after failure. The fixture preserves data; it does not demonstrate restoring a real repository. To remove an exercise worktree, check it is clean then use `git worktree remove` without `--force`; keep useful notes and logs.
