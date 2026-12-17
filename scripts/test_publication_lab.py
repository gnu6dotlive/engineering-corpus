#!/usr/bin/env python3
"""Atelier D oracle: locked artifact accepts exact bytes and refuses three mutations."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ([], 0, '"status": "PASS"', '"documents": 2'),
    (['--broken-digest'], 1, 'digest mismatch'),
    (['--broken-revision'], 1, 'source revision mismatch'),
    (['--broken-count'], 1, 'document count mismatch'),
]


def main():
    records = []
    for flags, expected, *needles in CASES:
        result = subprocess.run(
            [sys.executable, 'examples/publication_lab.py', *flags],
            cwd=ROOT, capture_output=True, text=True,
        )
        output = result.stdout + result.stderr
        record = {'flags': flags, 'exit_code': result.returncode, 'expected_exit': expected, 'output': output}
        records.append(record)
        assert result.returncode == expected and all(n in output for n in needles), record
        json.loads(output.strip())
    path = ROOT / 'evidence/runs/labs'
    path.mkdir(parents=True, exist_ok=True)
    (path / 'publication.json').write_text(json.dumps(records, indent=2) + '\n')
    print('PUBLICATION_LAB_OK positive=1 expected_negative=3')


if __name__ == '__main__':
    main()
