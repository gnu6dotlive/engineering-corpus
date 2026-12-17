#!/usr/bin/env python3
"""DOCS-SPLIT-01 S1: deterministic offline canonical-docs content bundle."""
import hashlib
import json
from pathlib import Path
from export_shell_documents import ROOT, export_documents

OUT = ROOT / 'exports' / 'gnu6-docs-content.v1.json'

def make_bundle():
    semantic = export_documents(include_studio=True)
    entries = []
    for doc in semantic['documents']:
        route = doc['route']
        assert route.startswith('/docs/')
        new = dict(doc)
        new['route'] = route.removeprefix('/docs')
        new['legacy_routes'] = [route, doc['legacy_route']]
        new.pop('legacy_route')
        entries.append(new)
    studio = json.loads((ROOT / 'docs' / 'studio-registry.json').read_text('utf-8'))
    expected = 24 + 2 * len(studio['documents'])
    assert len(entries) == expected == 46 and len({d['route'] for d in entries}) == expected
    assert sum(d['kind'] == 'studio' for d in entries) == 2 * len(studio['documents'])
    return {
        'schema': 'gnu6.docs.content.v1',
        'canonical_origin': 'https://docs.gnu6.live',
        'source_commit': semantic['source_commit'],
        'source_edition': semantic['edition'],
        'locales': ['fr', 'en'],
        'license_policy': 'MIT where first-party rights permit; preserve third-party notices',
        'documents': entries,
    }

def serialize(bundle):
    return (json.dumps(bundle, sort_keys=True, ensure_ascii=False, separators=(',', ':'))+'\n').encode()

def main():
    data=serialize(make_bundle())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data)
    print('DOCS_CONTENT_BUNDLE_PASS',len(json.loads(data)['documents']),hashlib.sha256(data).hexdigest())

if __name__=='__main__':main()
