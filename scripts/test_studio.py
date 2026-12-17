#!/usr/bin/env python3
"""STUDIO-01: bilingual public studio sheets — source parity and static checks."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re
import yaml
from gnu6_shell import SYSTEM_LINKS

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
REGISTRY = ROOT / 'docs' / 'studio-registry.json'
FORBIDDEN = re.compile(r'lab\.local|~/Projects|/home/|/mnt/|/tmp/|\b\d{1,3}(?:\.\d{1,3}){3}\b|Dokploy|Authentik|forge-pilot|spjoaillerie|\bsofia\b', re.I)
LINK = re.compile(r'\[[^\]]+\]\(([^)]+)\)')


class Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.refs = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'h1':
            self.h1 += 1
        for key in ('href', 'src'):
            if d.get(key):
                self.refs.append((tag, key, d[key]))


def metadata(path):
    raw = path.read_text('utf-8')
    if not raw.startswith('---\n'):
        raise ValueError(f'{path}: missing frontmatter')
    _, front, body = raw.split('---\n', 2)
    data = yaml.safe_load(front)
    if not isinstance(data, dict):
        raise ValueError(f'{path}: metadata must be mapping')
    return data, body


def main():
    reg = json.loads(REGISTRY.read_text('utf-8'))
    assert reg['schema'] == 'gnu6.studio.sheets.v1'
    assert reg['status'] == 'draft' and re.fullmatch(r'\d{4}-\d{2}-\d{2}', reg['edition'])
    assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', reg['updated'])
    docs = reg['documents']
    assert len(docs) == 11 and len({d['slug'] for d in docs}) == 11
    slugs = {d['slug'] for d in docs}
    repos = {d[k] for d in docs for k in ('repository', 'site', 'upstream') if d.get(k)}
    for d in docs:
        if d['repository']:
            assert d['repository'].startswith('https://github.com/'), d
        assert d['proof'] == 'SOURCE-QUALIFIED'
        assert d['visibility'] in ('public', 'private')
        assert isinstance(d.get('primary_sources'), list) and len(d['primary_sources']) >= 2
        assert all(isinstance(p, str) and p and not p.startswith('/') for p in d['primary_sources'])
    assert json.loads((DIST / 'registry' / 'studio-catalog.json').read_text('utf-8')) == reg
    for locale, other in (('fr', 'en'), ('en', 'fr')):
        for d in docs:
            path = ROOT / 'docs' / locale / 'studio' / f'{d["slug"]}.md'
            meta, body = metadata(path)
            assert meta['id'] == d['slug'] and meta['status'] == 'draft' and meta['category'] == 'studio', path
            assert meta['title'].strip(), path
            assert body.count('```') % 2 == 0, path
            assert len(re.findall(r'^# ', body, re.M)) == 1, path
            assert not FORBIDDEN.search(body), f'{path}: forbidden internal marker'
            for target in LINK.findall(body):
                assert target.endswith('.html') and target[:-5] in slugs, f'{path}: unexpected link {target}'
            html_path = DIST / locale / 'studio' / f'{d["slug"]}.html'
            html = html_path.read_text('utf-8')
            parsed = Refs()
            parsed.feed(html)
            assert parsed.h1 == 1, html_path
            assert f'/{other}/studio/{d["slug"]}.html' in html, html_path
            assert '/registry/studio-catalog.json' in html, html_path
            assert meta['title'] in html, html_path
            headings = ('Historique daté', 'Preuves et limites') if locale == 'fr' else ('Dated history', 'Evidence and limits')
            for heading in headings:
                assert heading in html, html_path
            assert reg['updated'] in html, html_path
            for tag, key, ref in parsed.refs:
                if ref.startswith(('https://', 'http://', '//')):
                    assert tag == 'a' and key == 'href' and (ref in repos or ref in SYSTEM_LINKS), f'{html_path}: external ref {ref}'
        index = DIST / locale / 'studio' / 'index.html'
        html = index.read_text('utf-8')
        parsed = Refs()
        parsed.feed(html)
        assert parsed.h1 == 1, index
        assert f'/{other}/studio/index.html' in html, index
        for d in docs:
            assert f'/{locale}/studio/{d["slug"]}.html' in html, index
        assert '/registry/studio-catalog.json' in html, index
    print('STUDIO_SHEETS_PASS locales=2 sheets=11')


if __name__ == '__main__':
    main()
