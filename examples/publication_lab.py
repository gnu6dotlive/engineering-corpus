#!/usr/bin/env python3
"""Lab D fixture: locked artifact, fail-closed refusal, offline and deterministic."""
import hashlib
import json
import sys

SOURCE_COMMIT = 'a' * 40


def serialize(documents):
    return (json.dumps(documents, sort_keys=True, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8')


def make():
    documents = [
        {'id': 'gnosix', 'locale': 'fr', 'route': '/fr/studio/gnosix', 'sha256': 'b' * 64},
        {'id': 'gnosix', 'locale': 'en', 'route': '/en/studio/gnosix', 'sha256': 'c' * 64},
    ]
    raw = serialize(documents)
    lock = {
        'sha256': hashlib.sha256(raw).hexdigest(),
        'source_commit': SOURCE_COMMIT,
        'covered_documents': len(documents),
    }
    return raw, lock


def verify(raw, lock):
    digest = hashlib.sha256(raw).hexdigest()
    if digest != lock['sha256']:
        raise ValueError('digest mismatch')
    documents = json.loads(raw)
    if lock['source_commit'] != SOURCE_COMMIT:
        raise ValueError('source revision mismatch')
    if lock['covered_documents'] != len(documents):
        raise ValueError('document count mismatch')
    return documents


def main():
    raw, lock = make()
    flags = set(sys.argv[1:])
    if '--broken-digest' in flags:
        lock['sha256'] = '0' * 64
    if '--broken-revision' in flags:
        lock['source_commit'] = '0' * 40
    if '--broken-count' in flags:
        lock['covered_documents'] = 1
    digest = hashlib.sha256(raw).hexdigest()
    try:
        documents = verify(raw, lock)
    except ValueError as exc:
        print(json.dumps({'status': 'REFUSED', 'reason': str(exc), 'sha256': digest},
                         sort_keys=True, ensure_ascii=False))
        return 1
    print(json.dumps({'status': 'PASS', 'documents': len(documents), 'sha256': digest},
                     sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
