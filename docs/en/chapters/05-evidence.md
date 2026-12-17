---
id: 05-evidence
title: Evidence & public truth
duration: 16
status: draft
category: core
method_id: EC-M05
classification: proposed-principle
prerequisites:
- Git basics
- Reading a test result
artifacts:
- EVIDENCE.json; raw samples; median calculation; bounded scope statement.
success_criteria:
- Another reader recovers 10 ms from the five values. This teaching calculation is
  not a real benchmark; five samples cannot establish a reliable p95.
references:
- python-statistics
---
# Evidence & public truth

> Status: methodological draft, to be adapted — not ratified in consuming projects.

## What this chapter establishes

A public claim is only as good as a reader's ability to recover what it measured, on which artifact, in which environment and with which limits. A desktop screenshot proves a bounded visual observation; a Rust test proves an executable scenario; a benchmark proves a reproducible measurement **within its environment**. None of these proves the stability of every API or the quality of a product.

This chapter proposes a shared language: distinct evidence classes, a publication rule that ties every strong sentence to a verifiable record, and a measurement method that refuses to confuse an impression with an observation.

## Matching claim to evidence

| Class | Nature | Evidence example | Limit |
|---|---|---|---|
| E0 | Intention | signed mandate | no execution |
| E1 | Static | symbol + commit | no runtime success |
| E2 | Executable | reproducible test | bounded scenario |
| E3 | Measured | median, dispersion, machine | limited environment |
| E4 | Observed | dated trace/screenshot | one-off observation |
| E5 | Integrated | multi-module causal path | no long operation |
| E6 | Operated | monitored history | no universal proof |

The rule is never to promote a class silently. A symbol present in code (E1) does not become "works" (E2) without an executed test; a green test (E2) does not become "fast" (E3) without measurement; a measurement (E3) does not become "reliable in production" (E6) without an operating history. When in doubt, the claim drops to the lowest class the evidence actually supports.

### Publication rule

Every strong claim points to a record with `claim_id`, `source_commit`, UTC date, environment, command, exit status, artifact hash, limits and reviewer. Stale evidence must be requalified. An orphan `claim_id` — a sentence citing missing or unfindable evidence — is a publication defect, not a formatting detail.

### A correct measurement

Publish the command, warmup, repetitions, machine, CPU/GPU limits, variance and excluded cases. Do not confuse average throughput with p95 latency. A mean computed from three favourable values is not a measurement: it is a selection. Median and range describe the sample; they do not replace a distribution when the sample is too small.

## Worked example: Beacon latency

The fictional Beacon report announces "general latency: 9 ms" from one favourable sample. The first correction is to publish the five values actually observed: `[9, 10, 10, 11, 100]` ms. The median is `10 ms`, the range `9–100 ms`. The gap between median and maximum is visible; the reader can challenge it.

A compliant record looks like this:

```json
{
  "claim_id": "beacon-latency-2026-12-17",
  "class": "E3",
  "source_commit": "9c1e4b7",
  "observed_at": "2026-12-17T10:00:00Z",
  "environment": "linux-x86_64, 8 logical CPUs, no GPU, idle host",
  "command": "python3 bench.py --warmup 2 --samples 5",
  "samples_ms": [9, 10, 10, 11, 100],
  "median_ms": 10,
  "range_ms": [9, 100],
  "limitations": "five samples; one outlier retained; no p95 claimed; idle host only"
}
```

The public sentence becomes: "On this idle host, five samples after two warmups give a median of 10 ms and a range from 9 to 100 ms; no p95 is estimated." It is longer, but the data cannot contradict it. The `100` outlier is not removed: without a prior exclusion rule, removing it would be choosing the result.

## Counterexamples and failure modes

| Failure mode | Symptom | Correction |
|---|---|---|
| Screenshot as universal proof | "2% GPU idle" after one capture | restate as a dated one-off observation |
| Mean of one good sample | "latency 9 ms" | publish all samples, median and range |
| Outlier removed afterwards | flattering result | write the exclusion rule before measuring |
| Benchmark without environment | machine and load unknown | describe host, load, versions |
| Throughput / latency confusion | p95 compared to a mean | name metric and unit |
| Stale evidence | commit from six months ago | requalify or lower the class |

## Reproducible method

1. **Define metric, unit and population.** What is measured, on what, for how long.
2. **Pin code and environment.** Commit, dependencies, machine, background load, CPU/GPU limits.
3. **Warm up, then run at least five repetitions.** Keep the exact command and exit codes.
4. **Retain every sample.** Outliers stay visible; any exclusion follows a rule written before measuring.
5. **Compute median and range.** For a small sample, do not claim a p95; for a large sample, describe the method.
6. **Tie the public sentence to the manifest and exclusions.** The sentence cites the class, date and limit.

**Responsibilities:** the author proposes and records results; the reviewer challenges the oracle; the project owner decides adoption.

## Exercise

A README claims "2% GPU idle" after a single capture. What restatement and what experiment are required?

<details><summary>Self-check</summary>Restate as a contextual one-off observation. Require method, defined metric, instrumentation, samples, machine, load, baseline and error margin before a general claim. A single capture remains E4 evidence, not E3.</details>

## Artifacts and qualification

The deliverables are an `EVIDENCE.json`, the raw samples, the median calculation and a bounded scope statement. Qualification requires another reader to recover `10 ms` from the five provided values.

**Limits.** This teaching calculation is not a real benchmark; five samples cannot establish a reliable p95. The chapter provides neither profiling tools nor a complete statistical protocol.

## Transfer exercise

Apply the method to fictional Courier. Produce the artifacts above, then invent a case that invalidates an overbroad conclusion — for example a shared host where background load changes the median, or a sample whose outlier is actually normal behaviour.

<details><summary>Transfer self-check</summary>The case is fictional and reproducible; baseline is identified; procedure and expected result are explicit; a failure is retained; the conclusion cites artifacts and limits. If any criterion is missing, revise before declaring the method applied.</details>
