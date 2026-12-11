"""Builds spanish-review.html: every Spanish line in the game on one page, for the Spanish teacher.

Usage: python3 -I tools/spanish-review/build_page.py CURRENT_DUMP.json STUDIO_BUILD_ID
CURRENT_DUMP.json comes from tools/spanish-review/dump.mts run on a read-only Studio clone.
Lines not in docs/spanish-review/spanish-lines-82d82d1.json (the Dec 6 review sheet) are tagged New.
Lines in the "New lines" markdown files that the dump does not cover (screen text) get their own section.
"""
import glob, html, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.normpath(os.path.join(here, '..', '..'))
cur = json.load(open(sys.argv[1], encoding='utf-8')); build = sys.argv[2]
old = json.load(open(os.path.join(root, 'docs/spanish-review/spanish-lines-82d82d1.json'), encoding='utf-8'))
norm = lambda s: re.sub(r'\s+', ' ', (s or '')).strip().lower()
old_es = {norm(r.get('es')) for r in old['words'] + old['captions']} | {norm(r.get('tipEs')) for r in old['tips']}
rows = []  # [section, where, english, spanish, isNew]
for r in cur['words']:
    rows.append(['Word meanings', r['word'] + ' (' + r['level'] + ')' + (' cognate' if r.get('cognate') else ''), r.get('enDef', ''), r['es'], norm(r['es']) not in old_es])
for r in cur['tips']:
    rows.append(['Sound tips', r['pattern'], r.get('en', ''), r['labelEs'] + '. ' + r['tipEs'] + ' ' + (r.get('bridgeEs') or ''), norm(r['tipEs']) not in old_es])
for r in cur['captions']:
    rows.append(['Towers, creatures and tutorial', r['where'], r.get('en', ''), r['es'], norm(r['es']) not in old_es])
have = ' '.join(norm(r[3]) for r in rows)
for path in sorted(glob.glob(os.path.join(root, 'docs/spanish-review/New lines*.md'))):
    head = None
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('|'):
            cells = [c.strip() for c in line.strip('|').split('|')]
            if set(''.join(cells)) <= set('-: '): continue
            if head is None or cells[0] in ('English', 'Where', 'Pattern'): head = cells; continue
            d = dict(zip(head, cells))
            if 'Spanish' not in d: continue  # sound tip tables are covered by the dump
            es = d['Spanish']
            if norm(es)[:40] in have: continue
            rows.append(['Other screen text', d.get('Where', ''), d.get('English', ''), es, True])
        else:
            head = None
            if line.startswith('- ') and re.search('[áéíóúñ¿¡]', line) and norm(line[2:])[:40] not in have:
                parts = [p for p in re.findall(r'"([^"]+)"', line)]
                txt = line[2:]
                if not any(norm(p)[:40] in have for p in parts if len(p) > 20): rows.append(['Other screen text', '', '', txt, True])
data = json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')
page = open(os.path.join(here, 'page-template.html'), encoding='utf-8').read().replace('__BUILD__', build).replace('__ROWS__', data)
open(os.path.join(root, 'spanish-review.html'), 'w', encoding='utf-8').write(page)
from collections import Counter
print('rows', len(rows), 'new', sum(1 for r in rows if r[4]), dict(Counter(r[0] for r in rows)))
