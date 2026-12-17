---
id: lab-publication
title: Lab D — Locked artifact and fail-closed refusal
duration: 30
status: draft
category: lab
method_id: EC-L04
classification: recommendation
prerequisites:
- Python 3.10+
- Chapters 05, 10 and 11
artifacts:
- Deterministic fictional bundle
- Lock with hash, revision and document count
- Logs of three explicit refusals
success_criteria:
- The valid case succeeds with two documents.
- Three lock mutations fail with an explicit reason and a non-zero code.
references:
- artifact-hash
- fail-closed
---
# Lab D — Locked artifact and fail-closed refusal

**Fictional scenario:** a consumer receives a small semantic bundle and a lock. It must accept the exact bytes, then refuse three alterations without guessing where the mismatch came from.

## What you will produce

| Step | Expected production |
|---|---|
| 1. Serialization | Deterministic bytes of the fictional bundle |
| 2. Hash | SHA-256 of bytes compared to the lock |
| 3. Revision | Pinned source commit verified |
| 4. Inventory | Document count compared to the lock |
| 5. Refusal | Three mutations, three explicit reasons |
| 6. Trace | Reproducible JSON line per case |

## Run offline

```bash
python3 examples/publication_lab.py
# expected exit 0 — {"documents": 2, "sha256": "…", "status": "PASS"}
python3 examples/publication_lab.py --broken-digest
# expected exit 1 — {"reason": "digest mismatch", "status": "REFUSED", …}
python3 examples/publication_lab.py --broken-revision
# expected exit 1 — {"reason": "source revision mismatch", "status": "REFUSED", …}
python3 examples/publication_lab.py --broken-count
# expected exit 1 — {"reason": "document count mismatch", "status": "REFUSED", …}
```

[Download the fixture](/examples/publication_lab.py). The script writes no file, opens no network and uses only fictional documents. It prints one JSON line: `PASS` with the document count and hash, or `REFUSED` with the reason and the computed hash.

## Operational method

1. Compute the SHA-256 hash of the serialized bundle bytes.
2. Compare it to the lock hash; any difference is an immediate refusal.
3. Check that the pinned source revision is the expected one, not an arbitrary 40-character string.
4. Check that the lock document count equals the real number of documents.
5. Accept the bundle only after those three checks, in that order.
6. Log the refusal reason without repairing the lock; the consumer fails closed.

## Exercise and counterexample

Predict the refusal reason for each mutation before running it. A correct hash does not prove the right revision; a correct revision does not prove a complete document list. The three checks are not interchangeable.

<details><summary>Self-check</summary>The valid case returns `PASS` with `documents: 2`. The three mutations return a non-zero code and respectively `digest mismatch`, `source revision mismatch` and `document count mismatch`. No check silently repairs the lock.</details>

## Qualification and limits

A PASS proves the fictional scenario and the order of checks, not the security of a real consumer. The fixture verifies neither signature, transport nor hosting permissions; it does not replace deployment qualification.
