"""Builds the three Spanish pages from one dump of the Studio game:
  spanish-review.html      every Spanish line (for reading more of one group)
  spanish-short-list.html  what the Spanish teacher reads: doubtful lines, every sound tip, the parent letter, 50 random lines
  spanish-audio-test.html  hear the Spanish the way the game says it
Usage: python3 -I tools/spanish-review/build_page.py DUMP.json STUDIO_BUILD_ID     (README.md here has every step)
Fixes in fixes-s597.json are laid over the dump: a line still wrong in the game shows its corrected Spanish. Once the game has
the fix, the line is simply right. short-list-picks.json keeps the 50 random picks, so a rebuild never changes the teacher's list."""
import html, json, os, random, re, sys
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.normpath(os.path.join(here, '..', '..'))
def load(n): return json.load(open(os.path.join(here, n), encoding='utf-8'))
rows = json.load(open(sys.argv[1], encoding='utf-8')); build = sys.argv[2]
fixes, doubt, tips_en, steps, clips = load('fixes-s597.json'), load('doubtful.json'), load('tips-in-english.json'), load('tip-steps.json'), load('recorded-clips.json')
used = set()
for r in rows:
    new = r['es']
    for i, f in enumerate(fixes):
        if f.get('word'):
            if r.get('word') == f['word'] and r['es'] in (f['old'], f['new']): new = f['new']; used.add(i)
        elif not r.get('word'):
            if f['new'] in new: used.add(i)
            elif f['old'] in new and (r['es'] == f['old'] or len(f['old']) > 11): new = new.replace(f['old'], f['new']); used.add(i)
    show = lambda s: re.sub(r'[{}]', '', s)
    r['now'], r['new'] = show(r['es']), show(new); r['en'] = r['en'] or ''
left = [fixes[i] for i in range(len(fixes)) if i not in used]
assert not left, ('fixes that match no line', left)
for r in rows:
    if r['sec'] == 'Word meanings': r['where2'] = r['word'] + ' (' + r['level'] + ')' + (', marked as a cognate' if r.get('cognate') else '')
    elif r['sec'] == 'Sound tips': r['where2'] = 'Tip for ' + r['where'] + ': ' + r['label']; r['en'] = tips_en[r['where']]
    else: r['where2'] = r['where']
def page(tpl, out, **kw):
    s = open(os.path.join(here, tpl), encoding='utf-8').read().replace('__CSS__', open(os.path.join(here, 'shared.css'), encoding='utf-8').read()).replace('__BUILD__', build)
    for k, v in kw.items(): s = s.replace('__' + k + '__', v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    assert '__' not in re.sub(r'"[^"]*"', '', s).replace('__proto__', ''), 'a placeholder is left'
    open(os.path.join(root, out), 'w', encoding='utf-8').write(s)
waiting = sum(r['new'] != r['now'] for r in rows)
page('template-review.html', 'spanish-review.html', N=format(len(rows), ','), HIDE='' if waiting else ' hidden', ROWS=[[r['sec'], r['where2'], r['en'], r['now'], r['new'] if r['new'] != r['now'] else ''] for r in rows])

# ---- the short list ----
fixed = {id(r) for r in rows if r['new'] != r['now']}; doubted = set(); p1 = []
for d in doubt['words']:
    r = next(r for r in rows if r.get('word') == d['word']); doubted.add(id(r)); p1.append(dict(id='w:' + d['word'], group='Word meanings', where='Word: ' + d['word'] + ' (' + r['level'] + ')', en=r['en'], es=r['new'], q=d['q'], back=d['back'], sugg=d['sugg']))
for n, d in enumerate(doubt['lines']):
    r = next(r for r in rows if r['new'] == d['es']); doubted.add(id(r)); p1.append(dict(id='l:%d' % n, group=r['sec'], where=r['sec'] + ': ' + r['where2'], en=r['en'], es=r['new'], q=d['q'], back=d['back'], sugg=d['sugg']))
p2 = [dict(id='t:' + r['where'], group='Sound tips', where=r['where2'], en='', es=r['new'], back=r['en']) for r in rows if r['sec'] == 'Sound tips']
letter = open(os.path.join(root, 'parent-letter.html'), encoding='utf-8').read()
def blocks(m): return [re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', b))).strip() for t, b in re.findall(r'<(h1|h2|p|li)(?: [^>]*)?>(.*?)</\1>', m, re.S) if 'class="note"' not in t]
mains = re.findall(r'<main[^>]*>(.*?)</main>', letter, re.S); mains[0] = re.sub(r'<p class="note">.*?</p>', '', mains[0], flags=re.S); en, es = map(blocks, mains)
assert len(en) == len(es), (len(en), len(es))
p3 = [dict(id='p:%d' % i, group='Parent letter', where='Letter, part %d' % (i + 1), en=a, es=b) for i, (a, b) in enumerate(zip(en, es)) if re.search('[a-záéíóú]{3}', b)]
GROUPS = [('Word meanings', {'Word meanings'}, 20), ('Cutscenes', {'Cutscenes', 'Video captions'}, 10), ('Towers and powers', {'Towers and powers'}, 6), ('Creature cards', {'Creature cards'}, 6),
          ('Screen text, tutorial, reading cards, scan and report questions', {'Other screen text', 'Tutorial', 'Reading cards', 'Rift Scan', 'Scout report questions'}, 8)]
path = os.path.join(here, 'short-list-picks.json'); key = lambda r: r['sec'] + '|' + r['where'] + '|' + r['new']
if not os.path.exists(path):
    rnd = random.Random(20261231)
    json.dump({g: [key(r) for r in rnd.sample([r for r in rows if r['sec'] in s and id(r) not in fixed and id(r) not in doubted], n)] for g, s, n in GROUPS}, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
picks = load('short-list-picks.json'); bykey = {key(r): r for r in rows}
p4 = [dict(id='r:%s:%d' % (g[:4], i), group=g, where=g.split(',')[0] + ': ' + bykey[k]['where2'], en=bykey[k]['en'], es=bykey[k]['new']) for g in picks for i, k in enumerate(picks[g])]
p5 = [dict(id='n:%d' % i, group='New lines', where=bykey[k]['where2'], en=bykey[k]['en'], es=bykey[k]['new']) for i, k in enumerate(load('short-list-new.json'))]
parts = [dict(title='Lines the computer check was not sure about', note='Each one has a question. Your answer decides it.', rows=p1),
         dict(title='Sound tips', note='These tell a Spanish speaker how to make an English sound. Is the advice right, and is the Spanish clear to a teenager? English example words stand in quotes.', rows=p2),
         dict(title='The letter to parents', note='This goes home on paper. It must be correct, polite and easy to read.', rows=p3),
         dict(title='Fifty lines picked at random', note='A sample of everything else. If 2 or more in one group need a change, more lines from that group need a person.', rows=p4),
         dict(title='New lines', note='Written in January 2027. A student sees these when the mic opens, when the game breaks, or when the computer cannot save.', rows=p5)]
page('template-short.html', 'spanish-short-list.html', N=str(sum(len(p['rows']) for p in parts)), ALL=format(len(rows) + len(p3), ','), PARTS=parts)

# ---- the audio test ----
recorded = {c['id']: c for c in clips}; words = [r for r in rows if r['sec'] == 'Word meanings' and r['new'] not in recorded]; rnd = random.Random(94)
fixed_word = [r for r in words if r['word'] in ('scale', 'chip', 'shell', 'back', 'loud', 'east', 'knock', 'day')]; pool = [r for r in words if r not in fixed_word]
slash = rnd.sample([r for r in pool if '/' in r['new']], 8); marks = rnd.sample([r for r in pool if '/' not in r['new'] and re.search('[ñáéíóúü]', r['new'])], 12); sample = fixed_word + slash + marks; sample += rnd.sample([r for r in pool if r not in sample], 40 - len(sample))
order = {id(r): i for i, r in enumerate(rows)}; sample.sort(key=lambda r: order[id(r)])
spoken = lambda s: re.sub(r'\s*/\s*', ', ', s)
a1 = [dict(id='w:' + r['word'], where=r['word'] + ' (' + r['level'] + ')', en=r['word'] + ': ' + r['en'], es=r['new'], spoken=spoken(r['new'])) for r in sample]
def step(s): return dict(es=s['es']) if 'es' in s else dict(file='en/' + s['word'] + '.mp3') if os.path.exists(os.path.join(root, 'assets/audio/spanish/en', s['word'] + '.mp3')) else dict(en=s['word'])
a2 = [dict(id='t:' + r['where'], where=r['where2'], en=r['en'], es=r['new'], spoken=r['new'], steps=[step(s) for s in steps[r['where']]]) for r in rows if r['sec'] == 'Sound tips']
shown = {r['now'] for r in rows if r.get('word')}; en_word = {}
for r in rows:
    if r.get('word'): en_word.setdefault(r['new'], r['word'])
strings = json.load(open(os.path.join(root, 'game/data/strings.json'), encoding='utf-8'))['en']
OLD = {'cierre': 'zipper', 'en forma': 'fit, healthy', 'gas': 'gas', 'ventilador o aficionado': 'fan (a machine or a person)'}
a3 = [dict(id='c:' + c['id'], where=('Word meaning' if c['kind'] == 'word' else 'Battle and card voice') , en=(OLD.get(c['id']) or en_word.get(c['id'], '')) if c['kind'] == 'word' else strings[c['id']], es=c['es'], file=c['file'], used=c['kind'] == 'word' and c['id'] in shown) for c in clips]
assert all(x['en'] for x in a3), [x for x in a3 if not x['en']]
used_n = sum(x['used'] for x in a3)
page('template-audio.html', 'spanish-audio-test.html', PARTS=[
  dict(title='Word meanings', kind='word', note='Forty meanings out of 1,495. The game says a meaning when the student taps it. A line with a slash has two meanings, said with a short stop between them. The phone may put "and" there. That is fine.', rows=a1),
  dict(title='Sound tips', kind='tip', note='Every tip. The Spanish voice says the Spanish, and each English example word plays its own English recording. The phone is listening for Spanish, so it may mishear an English word, such as luck for lock. That is fine.', rows=a2),
  dict(title='Recorded clips', kind='clip', note='The 52 Spanish recordings in the game, all by one voice (Jorge). The game plays only %d of them today: %d word meanings. The other %d are left from the old game or from meanings that changed later. Check the %d first.' % (used_n, used_n, len(a3) - used_n, used_n), rows=sorted(a3, key=lambda x: not x['used']))])
print(dict(Counter(r['sec'] for r in rows))); print(len(rows), 'lines,', len(fixed), 'corrected; short list', [len(p['rows']) for p in parts], '; audio', len(a1), len(a2), len(a3), 'used', used_n, '; English words with no recording', sorted({s['en'] for r in a2 for s in r['steps'] if 'en' in s}))
