"""Builds sound-alike-check.html: every made-up word of Worlds 5 to 8 with its two wrong tap choices, to check by ear
that the choices can be told apart (Mr. Scott, Dec 28). These words are tap only, so the clips are the whole test.
Usage: python3 -I tools/sound-alike-check/build.py STUDIO_FOLDER [choices-scored.json]
The optional file puts a gold "new" tag on choices to listen to (a list of {target, opts: [{said, pass: true}]}; for
example tools/sound-alike-check/new-2026-12-28.json, the choices S-517 changed and the Blackout Hollow rows). The page plays the live game's sounds."""
import json, os, re, sys
root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
S = sys.argv[1]; src = open(S + '/src/data/level1.ts', encoding='utf-8').read()
names = dict(re.findall(r"id: '(w[5678]-l\d)',[\s\S]{0,200}?\n  name: '([^']+)'", src))
flag = {}
if len(sys.argv) > 2:
    for b in json.load(open(sys.argv[2], encoding='utf-8')):
        for o in b['opts']:
            if o.get('pass'): flag[b['target'] + '|' + o['said']] = 1
levels = []; cur = None
for l in src.split('\n'):
    m = re.match(r'(?:export )?const (W[5678]_L\d)_RUNES', l)
    if m: cur = m.group(1).lower().replace('_', '-'); levels.append([cur, names.get(cur, cur), []]); continue
    if cur and (l.startswith(']') or l.startswith(')')): cur = None
    m = cur and re.match(r"  \{ w: '([a-z]+)', kind: 'rune'.*?options: \[([^\]]*)\]", l)
    if m: levels[-1][2].append([m.group(1)] + [[o, flag.get(m.group(1) + '|' + o, 0)] for o in re.findall(r"'([a-z]+)'", m.group(2))])
levels = [lv for lv in levels if lv[2]]
n = sum(len(lv[2]) for lv in levels)
page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html'), encoding='utf-8').read()
page = page.replace('/*LEVELS*/[]', json.dumps(levels, ensure_ascii=False)).replace('__N__', str(n))
open(os.path.join(root, 'sound-alike-check.html'), 'w', encoding='utf-8').write(page)
print(n, 'words,', len(levels), 'levels,', len(flag), 'choices tagged check first')
