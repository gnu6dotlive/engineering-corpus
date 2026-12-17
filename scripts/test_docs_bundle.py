"""DOCS-SPLIT-01: canonical routes, integrity and fail-closed document semantics."""
import hashlib
import json
import subprocess
from export_docs_bundle import OUT, ROOT, make_bundle, serialize
from export_shell_documents import UnsafeDocument, parse_semantic

def main():
    raw = serialize(make_bundle())
    assert raw == serialize(make_bundle()), 'non-deterministic export'
    bundle = json.loads(raw)
    assert bundle['schema'] == 'gnu6.docs.content.v1'
    assert bundle['canonical_origin'] == 'https://docs.gnu6.live'
    registry = json.loads((ROOT / 'docs' / 'studio-registry.json').read_text('utf-8'))
    slugs = {doc['slug'] for doc in registry['documents']}
    assert len(slugs) == 11
    expected = 24 + 2 * len(slugs)
    assert expected == 46
    assert len(bundle['documents']) == expected
    assert {d['locale'] for d in bundle['documents']} == {'fr', 'en'}
    assert len({d['route'] for d in bundle['documents']}) == expected
    studio = [d for d in bundle['documents'] if d['kind'] == 'studio']
    assert len(studio) == 2 * len(slugs)
    for d in bundle['documents']:
        assert d['route'].startswith('/' + d['locale'] + '/') or d['route'] == '/' + d['locale']
        assert not d['route'].startswith('/docs/')
        assert d['legacy_routes'][0].startswith('/docs/')
        assert d['status'] in ('draft', 'reviewed', 'adopted')
        assert hashlib.sha256((ROOT / d['source']).read_bytes()).hexdigest() == d['source_sha256']
        assert sum(n.get('tag') == 'h1' for n in d['nodes']) == 1
    for d in studio:
        assert d['id'] in slugs and d['route'] == f"/{d['locale']}/studio/{d['id']}"
        assert d['legacy_routes'] == [f"/docs/{d['locale']}/studio/{d['id']}", f"/{d['locale']}/studio/{d['id']}.html"]
        assert d['source'] == f"docs/{d['locale']}/studio/{d['id']}.md"
        assert d['anchors'] and len(set(d['anchors'])) == len(d['anchors'])
    for locale in ('fr', 'en'):
        assert {d['id'] for d in studio if d['locale'] == locale} == slugs
    persisted = json.loads(OUT.read_bytes())
    assert len(persisted['source_commit']) == 40
    subprocess.check_call(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor', persisted['source_commit'], 'HEAD'])
    assert {k: v for k, v in bundle.items() if k != 'source_commit'} == {
        k: v for k, v in persisted.items() if k != 'source_commit'
    }
    for bad in ['<script>x</script>', '<a href="javascript:alert(1)">bad</a>']:
        try:
            parse_semantic(bad)
        except UnsafeDocument:
            pass
        else:
            raise AssertionError('unsafe content accepted')
    print('DOCS_CONTENT_BUNDLE_TEST_PASS', len(bundle['documents']), hashlib.sha256(raw).hexdigest())

if __name__ == '__main__':
    main()
