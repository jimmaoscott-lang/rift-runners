# w8l3_mkpool.py: writes the W8-L3 Hydra Pools pool into docs/word-plan.json and the "### W8-L3 Hydra Pools" part of
# docs/WORD-PLAN.md (Claude, Dec 27, W8-L3 brief). Replaces the Dec 6 "dialogue" draft. Made-up word share 0.15: pool 64 real
# words and 12 runes. Four locks, 16 real words and 3 runes each. Every lock mixes word parts from Rift Edge (W8-L1) and
# Null Field (W8-L2), so no lock teaches a new part:
#   latin_a  con- and com-, in- and im-          latin_b  ex- and sub-, inter- and trans-
#   greek_a  tele- and auto-, photo- and micro-  greek_b  bio- and geo- (with -ology), graph and -meter
# Half of each lock (8 words) comes back from Rift Edge or Null Field, copied as it stands there (tiles, clips and mic rules
# are built). The other 8 are new words made of the same parts, so the student has to carry the part over to a word the
# game has not shown. Many of the Latin words are speech verbs (exclaim, explain, complain, command, confirm, confess,
# insist, inform, interrupt, comment), because this level's sentence cards teach dialogue.
# New words are written as in the two older tools: Latin "pre-rest-of-tiles", Greek "part|tiles=syllables(=base+ending)".
# Kept out: geomagnetic and autoshog (the Rift Scan's unpracticed words, docs/RIFT-SCAN.md).
# Runes: a taught part and a made-up base whose clip already works, tap only (noSpeak); none is a rune of W8-L1 or W8-L2.
# Env: DRY=1 (do not write), V=1. Do not run tools/word_plan/build.py.
import copy, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
BACK = {
 'latin_a': 'complain command convince conclude inspect invisible impossible impact',
 'latin_b': 'exclaim explode submerge subtract interrupt intercept transmit transport',
 'greek_a': 'telescope telephone automatic autograph photograph photon microscope microphone',
 'greek_b': 'biology biography geology geometry graph graphic thermometer kilometer'}
NEW_LATIN = {
 'latin_a': 'con-firm con-fess com-ment com-pose in-sist in-form in-com-plete im-bal-ance',
 'latin_b': 'ex-plain ex-tinct sub-side sub-plot inter-pret inter-val trans-la-tion trans-at-lan-tic'}
NEW_GREEK = {
 'greek_a': ('tele|tele-scop-ic=tel-e-scop-ic tele|tele-thon=tel-e-thon auto|auto-ma-ted=au-to-ma-ted=automate+ed '
             'auto|auto-no-my=au-ton-o-my photo|photo-gra-pher=pho-tog-ra-pher photo|pho-tons=pho-tons=photon+s '
             'micro|mi-crobes=mi-crobes=microbe+s micro|micro-scopes=mi-cro-scopes=microscope+s'),
 'greek_b': ('bio|bi-ome=bi-ome bio|bio-tech=bi-o-tech geo|geo-graph-ic=ge-o-graph-ic geo|geo-gra-pher=ge-og-ra-pher '
             'ology|zo-ology=zo-ol-o-gy ology|meth-od-ology=meth-od-ol-o-gy meter|o-do-meter=o-dom-e-ter '
             'graph|graph-i-cal=graph-i-cal')}
RUNES_LATIN = {'latin_a': 'con-shog im-flotch in-zump', 'latin_b': 'ex-flimp sub-shog trans-clug'}
RUNES_GREEK = {'greek_a': 'tele|tele-zump=tel-e-zump auto|auto-clug=au-to-clug micro|micro-vump=mi-cro-vump',
               'greek_b': 'geo|geo-shog=ge-o-shog bio|bio-plish=bi-o-plish meter|flimp-meter=flimp-me-ter'}
BLENDED = {'photons', 'microbes', 'biome'}   # the part runs into the rest, so the tiles are beats and the first is the target
SHIFT = {'autonomy': 'auto', 'photographer': 'photo', 'geographer': 'geo', 'odometer': 'meter'}   # new words only
# Everyday words; the rest are middle school words (grades 4 to 8 academic and content words).
EVERYDAY = set('complain command impossible comment explode explain telephone automatic photograph microphone graph graphic '
               'telethon photons inform'.split())
LABEL = {'latin_a': 'con- and com-, in- and im-', 'latin_b': 'ex- and sub-, inter- and trans-',
         'greek_a': 'tele- and auto-, photo- and micro-', 'greek_b': 'bio- and geo- (with -ology), graph and -meter'}
LOCKS = list(LABEL)
P = os.path.join(R, 'docs', 'word-plan.json'); MD = os.path.join(R, 'docs', 'WORD-PLAN.md')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w8-l3'][0]
lvdef = dict(B.LEVELS[idx])
older = {e['w']: (e, l['id']) for l in d['levels'] if l['id'] in ('w8-l1', 'w8-l2') for e in l['realWords'] + l['runes']}

def back(w, lock):
    e, lid = older[w]; e = copy.deepcopy(e); e.update(pattern=lock, back=lid); return e

def latin(tok, lock, real):
    tiles = tok.split('-'); w = ''.join(tiles); pre = tiles[0]
    syl = '-'.join((['in', 'ter'] if pre == 'inter' else [pre]) + tiles[1:])
    e = B.entry_for(B.parse_token(f'{w}={syl}={pre}+{w[len(pre):]}'), idx, lvdef, real=real)
    unread = e.get('pattern') == '?'
    e.update(w=w, syl=syl, morph=pre + '+' + w[len(pre):], prefix=pre, pattern=lock, tiles=tiles, targetTileIdx=0)
    return fin(e, real, unread)

def greek(tok, lock, real):
    part, rest = tok.split('|'); tl, syl, morph = (rest.split('=') + [None])[:3]
    tiles = tl.split('-'); w = ''.join(tiles)
    assert ''.join(syl.split('-')) == w, tok
    e = B.entry_for(B.parse_token(f'{w}={syl}' + (f'={morph}' if morph else '')), idx, lvdef, real=real)
    unread = e.get('pattern') == '?'
    ti = 0 if w in BLENDED else tiles.index(part)
    e.update(w=w, part=part, pattern=lock, tiles=tiles, targetTileIdx=ti, syl=syl)
    if w in SHIFT: e['stressShift'] = SHIFT[w]
    return fin(e, real, unread)

def fin(e, real, unread):
    for k in ('vowelSound', 'review'): e.pop(k, None)
    if not real: e['noSpeak'] = True
    if unread: e['_unread'] = True
    return e

real, runes = [], []
for k in LOCKS:
    real += [back(w, k) for w in BACK[k].split()]
    real += [latin(t, k, True) for t in NEW_LATIN.get(k, '').split()] + [greek(t, k, True) for t in NEW_GREEK.get(k, '').split()]
    runes += [latin(t, k, False) for t in RUNES_LATIN.get(k, '').split()] + [greek(t, k, False) for t in RUNES_GREEK.get(k, '').split()]
bad = [e['w'] for e in real + runes if e.pop('_unread', False) and B.P.cmu_has(e['w'])]
old = next(x for x in d['levels'] if x['id'] == 'w8-l3')
lv = dict(old)
lv.update(name='Hydra Pools', locks=LOCKS, teaches=[], runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11},
          realWords=real, runes=runes, swapSets=[],
          note='Sentence cards: whole sentences with their marks (period, comma, question mark, exclamation mark, quotation marks), '
               'docs/W8-L3-ORDERS.md. No new word part. Four locks that mix the Latin prefixes of W8-L1 and the Greek parts of W8-L2: '
               'half of each lock comes back from those levels ("back" names the level) and half is new words made of the same parts. '
               'Made-up word share 0.15; runes are a taught part plus a made-up base and tap only (noSpeak).')
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w8-l3' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
    sec = ['### W8-L3 Hydra Pools', '', '- **Map:** ' + lv['map'], '- **Locks:** ' + '; '.join(LABEL[k] for k in LOCKS),
           '- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: %d real words, %d runes, tap only.' % (len(real), len(runes)),
           '- Rewritten Dec 27 with the W8-L3 brief, `tools/word_plan/w8l3_mkpool.py`. No new word part: every lock mixes parts from '
           'Rift Edge and Null Field. Words marked * come back from those levels; the rest are new words made of the same parts. '
           'Words marked ^ move the stress. 16 sentence cards are in '
           '[docs/W8-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-ORDERS.md).',
           '', '| Pattern | Real words |', '|---|---|']
    for k in LOCKS:
        sec.append('| %s | %s |' % (LABEL[k], ', '.join('-'.join(e['tiles']) + ('*' if e.get('back') else '') + ('^' if e.get('stressShift') else '') for e in real if e['pattern'] == k)))
    sec += ['', 'Runes: ' + ', '.join('-'.join(e['tiles']) for e in runes), '', '']
    md = open(MD, encoding='utf-8').read()
    a = md.index('### W8-L3 Hydra Pools'); b = md.index('### ', a + 5)
    open(MD, 'w', encoding='utf-8').write(md[:a] + '\n'.join(sec) + md[b:])
from collections import Counter
ws = {e['w'] for e in real}
assert len(ws) == 64 and EVERYDAY <= ws, (len(ws), EVERYDAY - ws)
assert not ws & {'geomagnetic'} and 'autoshog' not in {e['w'] for e in runes}
print(len(real), 'real', len(runes), 'runes', dict(Counter(e['pattern'] for e in real)),
      dict(Counter(e.get('prefix') or e.get('part') for e in real)), 'back', sum(1 for e in real if e.get('back')),
      'middle school', len(ws - EVERYDAY))
print('the given syllables do not read or do not match the sound:', bad)
if os.environ.get('V'):
    for e in real + runes: print(e)
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
oldrunes = {e['w'] for l in d['levels'] if l['id'] != 'w8-l3' for e in l['runes']}
for e in runes:
    if B.P.cmu_has(e['w']) or B.zipf(e['w']) >= 1.5 or B.blocked(e['w']) or B.sounds_blocked(e['w']) or e['w'] in realset or e['w'] in oldrunes:
        print('RUNE IS A WORD, UNSAFE OR USED BEFORE', e['w'])
