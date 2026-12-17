#!/usr/bin/env python3
"""Atelier F oracle: a journaled decision accepts the valid record and refuses three defects."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ([], 0, '"status": "PASS"', '"fields": 6'),
    (['--missing-owner'], 1, 'missing owner'),
    (['--no-fallback'], 1, 'missing fallback'),
    (['--rewrite'], 1, 'history rewritten'),
]


def main():
    records = []
    for flags, expected, *needles in CASES:
        result = subprocess.run(
            [sys.executable, 'examples/decision_lab.py', *flags],
            cwd=ROOT, capture_output=True, text=True,
        )
        output = result.stdout + result.stderr
        record = {'flags': flags, 'exit_code': result.returncode, 'expected_exit': expected, 'output': output}
        records.append(record)
        assert result.returncode == expected and all(n in output for n in needles), record
        json.loads(output.strip())
    path = ROOT / 'evidence/runs/labs'
    path.mkdir(parents=True, exist_ok=True)
    (path / 'decision.json').write_text(json.dumps(records, indent=2) + '\n')
    print('DECISION_LAB_OK positive=1 expected_negative=3')


if __name__ == '__main__':
    main()
