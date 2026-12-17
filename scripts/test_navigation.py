#!/usr/bin/env python3
"""Navigation contract: complete spine, generated search map, pagers and studio rail."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
REGISTRY = json.loads((ROOT / 'docs' / 'studio-registry.json').read_text('utf-8'))
SLUGS = [d['slug'] for d in REGISTRY['documents']]


def load_map():
    raw = (DIST / 'spine-map.js').read_text('utf-8')
    assert raw.startswith('window.GNU6_MAP = ') and raw.rstrip().endswith(';')
    return json.loads(raw[len('window.GNU6_MAP = '):].rstrip().rstrip(';'))


def main():
    nav = load_map()
    assert nav['schema'] == 'gnu6.navmap.v1'
    assert nav['origins'] == {'live': 'https://gnu6.live', 'docs': ''}
    docs = [p for p in nav['pages'] if p['domain'] == 'docs']
    by_path = {p['path']: p for p in docs}
    assert len(by_path) == len(docs), 'duplicate map route'
    actual = {'/' + f.relative_to(DIST).as_posix() for f in DIST.glob('fr/**/*.html')} | {'/' + f.relative_to(DIST).as_posix() for f in DIST.glob('en/**/*.html')}
    assert set(by_path) == actual, f'map drift missing={sorted(actual - set(by_path))[:5]} extra={sorted(set(by_path) - actual)[:5]}'
    for locale in ('fr', 'en'):
        assert len([p for p in docs if p['locale'] == locale]) == len([x for x in actual if x.startswith('/' + locale + '/')])
        for slug in SLUGS:
            assert f'/{locale}/studio/{slug}.html' in by_path
        for slug in ('09-decision', '10-publication', '11-bilingual'):
            assert f'/{locale}/chapters/{slug}.html' in by_path
        for slug in ('04-publication', '05-bilingual', '06-decision'):
            assert f'/{locale}/labs/{slug}.html' in by_path
        chapters = [f'/{locale}/chapters/{x}.html' for x in ('01-mandate','02-authority','03-contract','04-delivery','05-evidence','06-documentation','07-llm','08-hygiene','09-decision','10-publication','11-bilingual')]
        assert by_path[chapters[0]]['prev'] is None and by_path[chapters[0]]['next'] == chapters[1]
        assert by_path[chapters[-1]]['next'] is None and by_path[chapters[-1]]['prev'] == chapters[-2]
        for i in range(1, len(chapters) - 1):
            assert by_path[chapters[i]]['prev'] == chapters[i - 1] and by_path[chapters[i]]['next'] == chapters[i + 1]
        labs = [f'/{locale}/labs/{x}.html' for x in ('01-change','02-api','03-workspace','04-publication','05-bilingual','06-decision')]
        for i in range(len(labs) - 1):
            assert by_path[labs[i]]['next'] == labs[i + 1]
        sheets = [f'/{locale}/studio/{s}.html' for s in SLUGS]
        assert by_path[sheets[0]]['prev'] is None and by_path[sheets[-1]]['next'] is None
        for i in range(len(sheets) - 1):
            assert by_path[sheets[i]]['next'] == sheets[i + 1] and by_path[sheets[i + 1]]['prev'] == sheets[i]
        assert by_path[f'/{locale}/chapters/11-bilingual.html']['sections'], 'search sections missing'
        assert any('langues' in s['title'].lower() or 'languages' in s['title'].lower() for s in by_path[f'/{locale}/chapters/11-bilingual.html']['sections'])
    # Every page carries the complete spine, and the masthead exposes studio and projects.
    for page in sorted(DIST.glob('fr/**/*.html')) + sorted(DIST.glob('en/**/*.html')):
        locale = page.relative_to(DIST).parts[0]
        html = page.read_text('utf-8')
        for target in (f'/{locale}/hub.html', f'/{locale}/index.html', f'/{locale}/studio/index.html', f'/{locale}/projects.html',
                       f'/{locale}/experiments.html', f'/{locale}/challenges.html', f'/{locale}/guides.html', f'/{locale}/api.html',
                       f'/{locale}/sdk.html', f'/{locale}/releases.html', f'/{locale}/ecosystem.html', f'/{locale}/templates.html',
                       f'/{locale}/topologies.html', f'/{locale}/references.html', f'/{locale}/governance.html'):
            assert f'href="{target}"' in html, (page, target)
        assert 'g6-masthead' in html and f'href="/{locale}/studio/index.html"' in html.split('g6-masthead', 1)[1].split('</nav>', 1)[0], page
    # Pagers on ordered pages.
    for locale, other in (('fr', 'en'), ('en', 'fr')):
        first = (DIST / locale / 'chapters' / '01-mandate.html').read_text('utf-8')
        assert 'class="g6-pager"' in first and f'href="/{locale}/chapters/02-authority.html"' in first
        last = (DIST / locale / 'chapters' / '11-bilingual.html').read_text('utf-8')
        assert f'href="/{locale}/chapters/10-publication.html"' in last
        lab = (DIST / locale / 'labs' / '04-publication.html').read_text('utf-8')
        assert f'href="/{locale}/labs/03-workspace.html"' in lab and f'href="/{locale}/labs/05-bilingual.html"' in lab
        for slug in SLUGS:
            sheet = (DIST / locale / 'studio' / f'{slug}.html').read_text('utf-8')
            assert 'class="g6-pager"' in sheet, (locale, slug)
            assert f'<nav class="g6-rail" aria-label="Studio">' in sheet, (locale, slug)
            assert f'href="/{locale}/studio/index.html"' in sheet, (locale, slug)
            rail = sheet.split('<nav class="g6-rail" aria-label="Studio">', 1)[1].split('</nav>', 1)[0]
            for target in SLUGS:
                assert f'href="/{locale}/studio/{target}.html"' in rail, (locale, slug, target)
        hub = (DIST / locale / 'hub.html').read_text('utf-8')
        assert 'class="g6-paths"' in hub and f'href="/{locale}/studio/index.html"' in hub and f'href="/{locale}/experiments.html"' in hub
    print('NAVIGATION_PASS pages=%d map_pages=%d' % (len(actual), len(docs)))


if __name__ == '__main__':
    main()
