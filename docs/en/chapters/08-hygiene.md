---
id: 08-hygiene
title: Hygiene, release & rollback
duration: 15
status: draft
category: core
method_id: EC-M08
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- Git inventory; hashes of preserved work; ancestry log; previous and candidate
  artifact; fallback result.
success_criteria:
- Lab C demonstrates byte preservation and divergence of two branches. It does not
  simulate every submodule, conflict, ignored file or hook in a real repository.
references:
- git-worktree
- git-merge-base
---
# Hygiene, release & rollback

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

Hygiene is not a final big cleanup: it is a set of continuous gates that keep an unknown state from becoming a delivery. A branch switch can abandon uncommitted work; a green build can point to an artifact different from the one delivered; a deployment without a tested fallback can turn an error into an incident. This chapter links three often separate practices: protect the working tree, qualify an artifact, prepare the way back.

The central rule is that **`merge` does not mean `deploy`**. A merge approves a diff; a release produces an artifact with provenance, a human decision and a fallback; a deployment makes that artifact reachable. Each step has its own gate.

## Hygiene is a continuous gate

| Frequency | Gate | Evidence |
|---|---|---|
| every diff | format, lint, diff-check, secrets | output + status |
| every slice | targeted + adjacent tests | environment + commands |
| every milestone | invariants, API diff, docs | qualification report |
| monthly | licences, dependencies, security | version inventory |
| pre-release | artifacts, signatures/sha256, rollback | signed gate |
| post-release | health, observability, reversibility | operations trace |

### Dependencies

Adopt a dependency only with rationale, licence, provenance, pinned version, removal plan and authority assessment (network, files, processes). Do not silently update a critical dependency: a version change can alter behaviour without changing a line in the repository.

### Separate release gate

`merge` does not mean `deploy`. A release needs its own package, provenance evidence, a human decision and a tested fallback. A tag or version number is not evidence: the artifact must carry its hash and the exact revision that produced it.

### Protect bytes before mutating

Before any branch switch, worktree change or rebase, inventory: `HEAD`, the index, tracked and untracked files, worktrees. A dirty file is not clutter to erase: it is work to preserve. Use a separate worktree for the next slice; never use `reset --hard` or `clean -fd` as a preflight.

## Worked example: Courier's dirty tree

Courier has a staged change, an unstaged change and an untracked note. A new slice must start from an explicit baseline without moving or committing that work. The before/after inventory shows:

```text
HEAD           : 9c1e4b7
index          : tracked.txt (staged)
worktree       : tracked.txt (modified), notes.txt (untracked)
sha256 before  : tracked.txt 3f2a…, notes.txt 7b91…
sha256 after   : tracked.txt 3f2a…, notes.txt 7b91…
worktree add   : ../courier-slice @ 9c1e4b7 (clean)
```

The `../courier-slice` worktree shares the repository objects and refs but has its own index and working directory. Dirty bytes stay intact in the original worktree. Divergence is checked both ways with `git merge-base --is-ancestor`: the new branch descends from the baseline, the old one is not its ancestor. The same branch name does not prove the same commit: compare exact identifiers.

For the release, the candidate artifact is built from a clean checkout, its SHA-256 is recorded, and the fallback is rehearsed on a fictional copy before any exposure. If the build is not reproducible, promotion is blocked: pin dependencies, compare in a clean environment and produce a new artifact.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Forced cleanup | `reset --hard` to get a "clean" state | preserve bytes, work elsewhere |
| Branch = commit | same name, different commit | compare exact identifiers |
| Non-reproducible build | result differs by machine | pin dependencies, compare clean |
| Merge = deploy | a merge triggers production | separate release gate |
| Untested fallback | no way back during an incident | rehearse rollback on a fictional copy |
| Floating dependency | version changed without trace | pinned version and inventory |

## Reproducible method

1. **Inventory HEAD, index, tracked/untracked files and worktrees.** Record hashes of dirty files.
2. **Preserve bytes before mutation.** Do not commit or delete unrelated work.
3. **Start from an explicit baseline.** A clean worktree at the pinned commit.
4. **Check ancestry both ways.** `--is-ancestor`: exit 0 for true, 1 for false, other codes are errors.
5. **Qualify the final artifact.** Hash, provenance, source revision, human decision.
6. **Rehearse the fallback on a fictional copy.** Measure the return to the previous state before needing it.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

A green but non-reproducible build is ready to deploy. What is the decision?

<details><summary>Self-check</summary>Block promotion, pin dependencies, compare the result in a clean environment and produce a new verified artifact. Keep the previous artifact for rollback. A green build that does not reproduce is not delivery evidence.</details>

## Artifacts and qualification

The deliverables are the Git inventory, hashes of preserved work, the ancestry log, the previous and candidate artifacts, and the fallback result. Qualification requires Lab C to demonstrate byte preservation and the divergence of two branches.

**Limits.** Lab C does not simulate every submodule, conflict, ignored file or hook in a real repository. The chapter replaces neither an incident procedure nor a backup policy.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a pre-push hook that modifies the tree, or an artifact built from an ignored directory.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
