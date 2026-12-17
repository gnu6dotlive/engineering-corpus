#!/usr/bin/env python3
"""Lab E fixture: bilingual parity with fail-closed refusals, offline."""
import json
import re
import sys

LOCKED = ('id', 'status', 'duration', 'classification', 'references')
FORBIDDEN = re.compile(r'\b(?:private-host|internal-path)\b', re.I)


def pair():
    return {
        'fr': {
            'id': 'gnosix', 'status': 'draft', 'duration': 14,
            'classification': 'proposed-principle', 'references': ['decision-journal', 'reversibility'],
            'prose': 'Coquille de bureau, release expérimentale.',
        },
        'en': {
            'id': 'gnosix', 'status': 'draft', 'duration': 14,
            'classification': 'proposed-principle', 'references': ['decision-journal', 'reversibility'],
            'prose': 'Desktop shell, experimental release.',
        },
    }


def compare(documents):
    fr, en = documents['fr'], documents['en']
    drift = [key for key in LOCKED if fr.get(key) != en.get(key)]
    for locale, document in documents.items():
        if FORBIDDEN.search(document['prose']):
            drift.append(f'{locale}:internal-pattern')
    return drift


def main():
    documents = pair()
    flags = set(sys.argv[1:])
    if '--broken-status' in flags:
        documents['en']['status'] = 'adopted'
    if '--broken-reference' in flags:
        documents['en']['references'] = ['decision-journal']
    if '--internal-pattern' in flags:
        documents['en']['prose'] += ' internal-path'
    drift = compare(documents)
    if drift:
        print(json.dumps({'status': 'REFUSED', 'fields': drift}, sort_keys=True, ensure_ascii=False))
        return 1
    print(json.dumps({'status': 'PASS', 'locales': 2, 'locked_fields': len(LOCKED)},
                     sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
