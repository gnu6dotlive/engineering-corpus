#!/usr/bin/env python3
"""Lab F fixture: a journaled decision that keeps history and fails closed."""
import json
import re
import sys

REQUIRED = ('owner', 'date', 'scope', 'evidence', 'limit', 'fallback')
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def records():
    original = {
        'owner': 'operator', 'date': '2026-12-17', 'scope': 'docs/studio',
        'evidence': 'DOCS_EXPORT_CHECK_OK', 'limit': 'no deployment',
        'fallback': 'previous bundle',
    }
    return [dict(original)]


def check(records, rewrite=False):
    errors = []
    first = records[0]
    for key in REQUIRED:
        if not first.get(key):
            errors.append(f'missing {key}')
    if not DATE.match(first.get('date', '')):
        errors.append('invalid date')
    if first.get('limit') == 'all effects':
        errors.append('unbounded scope')
    if rewrite and len(records) == 1:
        errors.append('history rewritten')
    return errors


def main():
    flags = set(sys.argv[1:])
    entries = records()
    if '--missing-owner' in flags:
        entries[0]['owner'] = ''
    if '--no-fallback' in flags:
        entries[0]['fallback'] = ''
    if '--rewrite' in flags:
        pass  # a rewritten journal keeps a single entry instead of appending a revocation
    errors = check(entries, rewrite='--rewrite' in flags)
    if errors:
        print(json.dumps({'status': 'REFUSED', 'reasons': errors}, sort_keys=True, ensure_ascii=False))
        return 1
    print(json.dumps({'status': 'PASS', 'fields': len(REQUIRED), 'journal': len(entries)},
                     sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
