# w8l4_mkpool.py: writes the W8-L4 Blackout Hollow pool into docs/word-plan.json and the "### W8-L4 Blackout Hollow" part of
# docs/WORD-PLAN.md (Claude, Dec 27, W8-L4 brief). Replaces the Dec 6 "passage" draft. Made-up word share 0.15: pool 64 real
# words and 12 runes. Four locks, 16 real words (8 Latin, 8 Greek) and 3 runes each. No new word part. Hydra Pools mixed
# inside each family; this level mixes across the two families, one Latin pair from Rift Edge with one Greek pair from
# Null Field:
#   con_com      con- and com-  with  tele- and auto-       in_im        in- and im-       with  photo- and micro-
#   ex_sub       ex- and sub-   with  bio- and geo- (-ology) inter_trans  inter- and trans- with  graph and -meter
# Lock ids are the older Latin pattern ids, as the game will name them (lockGroups: tele_auto -> con_com,
# photo_micro -> in_im, bio_geo -> ex_sub, graph_meter -> inter_trans). In this file's output "pattern" is the lock (as on
# W8-L3, so the order tool and the word check read it) and "own" is the word's own older pattern, the one its row keeps
# in the game so that its rule card and mic rule are the built ones.
# 10 words of each lock come back from W8-L1, W8-L2 or W8-L3, copied as they stand there (tiles, clips and mic rules are
# built; "back" names the first level that has the word). 6 are new words made of the same parts.
# New words are written as in the older tools: Latin "pre-rest-of-tiles", Greek "part|tiles=syllables(=base+ending)".
# Kept out: geomagnetic and autoshog (the Rift Scan's unpracticed words, docs/RIFT-SCAN.md).
# Runes: a taught part and a made-up base whose clip already works, tap only (noSpeak); none is a rune of W8-L1 to W8-L3.
# Env: DRY=1 (do not write), V=1. Do not run tools/word_plan/build.py.
import copy, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
BACK = {
 'con_com': 'connect combine compare confirm compose telegraph teleport autopilot telethon automated',
 'in_im': 'include invent import impolite incomplete photogenic photography microwave microchip microbes',
 'ex_sub': 'expand extend extinct subzero submit biologist biome zoology geography geothermal',
 'inter_trans': 'interact internet interval translate transfer graphics infographic speedometer centimeter odometer'}
NEW_LATIN = {
 'con_com': 'con-struct con-sid-er com-mu-ni-cate',
 'in_im': 'in-hab-it im-print im-mi-grate',
 'ex_sub': 'ex-plore ex-pect sub-to-tal',
 'inter_trans': 'inter-sec-tion inter-face trans-lu-cent'}
NEW_GREEK = {
 'con_com': 'tele|tele-pa-thy=te-lep-a-thy auto|auto-fo-cus=au-to-fo-cus auto|auto-com-plete=au-to-com-plete',
 'in_im': ('photo|photo-shoot=pho-to-shoot photo|photo-cop-ies=pho-to-cop-ies=photocopy+es '
           'micro|micro-plas-tic=mi-cro-plas-tic'),
 'ex_sub': 'bio|bio-fuel=bi-o-fuel bio|bio-de-grad-able=bi-o-de-gra-da-ble geo|geo-sci-ence=ge-o-sci-ence',
 'inter_trans': 'graph|top-o-graph-ic=top-o-graph-ic meter|al-ti-meter=al-tim-e-ter graph|graph-ed=graphed=graph+ed'}
RUNES_LATIN = {'con_com': 'com-zump', 'in_im': 'im-vump', 'ex_sub': 'ex-shog sub-plish', 'inter_trans': 'inter-clug trans-vump'}
RUNES_GREEK = {'con_com': 'tele|tele-clug=tel-e-clug auto|auto-flimp=au-to-flimp',
               'in_im': 'photo|photo-clug=pho-to-clug micro|micro-zump=mi-cro-zump',
               'ex_sub': 'geo|geo-vump=ge-o-vump', 'inter_trans': 'meter|plish-meter=plish-me-ter'}
BLENDED = set()   # new words where the part runs into the rest, so the tiles are beats (none; microbes and biome come back built)
SHIFT = {'telepathy': 'tele', 'altimeter': 'meter'}   # new words only; words that come back keep their own mark
# Everyday words; the rest are middle school words (grades 4 to 8 academic and content words). Words that come back keep
# the call of the W8-L2 and W8-L3 tools. Rift Edge had no list in a tool, so its five are judged here.
EVERYDAY = set('teleport autopilot photogenic microwave microchip graphics speedometer telethon '
               'connect invent internet subzero impolite '
               'autofocus autocomplete photoshoot photocopies explore expect'.split())
OWN = {'con': 'con_com', 'com': 'con_com', 'in': 'in_im', 'im': 'in_im', 'ex': 'ex_sub', 'sub': 'ex_sub',
       'inter': 'inter_trans', 'trans': 'inter_trans', 'tele': 'tele_auto', 'auto': 'tele_auto', 'photo': 'photo_micro',
       'micro': 'photo_micro', 'bio': 'bio_geo', 'geo': 'bio_geo', 'ology': 'bio_geo', 'graph': 'graph_meter',
       'meter': 'graph_meter'}
GROUPS = {'tele_auto': 'con_com', 'photo_micro': 'in_im', 'bio_geo': 'ex_sub', 'graph_meter': 'inter_trans'}
LABEL = {'con_com': 'con-, com-, tele- and auto-', 'in_im': 'in-, im-, photo- and micro-',
         'ex_sub': 'ex-, sub-, bio- and geo- (with -ology)', 'inter_trans': 'inter-, trans-, graph and -meter'}
LOCKS = list(LABEL)
P = os.path.join(R, 'docs', 'word-plan.json'); MD = os.path.join(R, 'docs', 'WORD-PLAN.md')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w8-l4'][0]
lvdef = dict(B.LEVELS[idx])
older = {}
for l in d['levels']:
    if l['id'] in ('w8-l1', 'w8-l2', 'w8-l3'):
        for e in l['realWords'] + l['runes']: older.setdefault(e['w'], (e, e.get('back') or l['id']))

def own(e, lock):
    o = OWN[e.get('prefix') or e['part']]
    assert GROUPS.get(o, o) == lock, (e['w'], o, lock)
    return o

def back(w, lock):
    e, lid = older[w]; e = copy.deepcopy(e); e.update(pattern=lock, back=lid); e['own'] = own(e, lock); return e

def latin(tok, lock, real):
    tiles = tok.split('-'); w = ''.join(tiles); pre = tiles[0]
    syl = '-'.join((['in', 'ter'] if pre == 'inter' else [pre]) + tiles[1:])
    e = B.entry_for(B.parse_token(f'{w}={syl}={pre}+{w[len(pre):]}'), idx, lvdef, real=real)
    unread = e.get('pattern') == '?'
    e.update(w=w, syl=syl, morph=pre + '+' + w[len(pre):], prefix=pre, pattern=lock, tiles=tiles, targetTileIdx=0)
    return fin(e, real, unread, lock)

def greek(tok, lock, real):
    part, rest = tok.split('|'); tl, syl, morph = (rest.split('=') + [None])[:3]
    tiles = tl.split('-'); w = ''.join(tiles)
    assert ''.join(syl.split('-')) == w, tok
    e = B.entry_for(B.parse_token(f'{w}={syl}' + (f'={morph}' if morph else '')), idx, lvdef, real=real)
    unread = e.get('pattern') == '?'
    ti = 0 if w in BLENDED else tiles.index(part)
    e.update(w=w, part=part, pattern=lock, tiles=tiles, targetTileIdx=ti, syl=syl)
    if w in SHIFT: e['stressShift'] = SHIFT[w]
    return fin(e, real, unread, lock)

def fin(e, real, unread, lock):
    for k in ('vowelSound', 'review'): e.pop(k, None)
    e['own'] = own(e, lock)
    if not real: e['noSpeak'] = True
    if unread: e['_unread'] = True
    return e

real, runes = [], []
for k in LOCKS:
    real += [back(w, k) for w in BACK[k].split()]
    real += [latin(t, k, True) for t in NEW_LATIN.get(k, '').split()] + [greek(t, k, True) for t in NEW_GREEK.get(k, '').split()]
    runes += [latin(t, k, False) for t in RUNES_LATIN.get(k, '').split()] + [greek(t, k, False) for t in RUNES_GREEK.get(k, '').split()]
bad = [e['w'] for e in real + runes if e.pop('_unread', False) and B.P.cmu_has(e['w'])]
old = next(x for x in d['levels'] if x['id'] == 'w8-l4')
lv = dict(old)
lv.update(name='Blackout Hollow', locks=LOCKS, lockGroups=GROUPS, teaches=[], runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11},
          realWords=real, runes=runes, swapSets=[],
          note='Passage cards: a short passage of three sentences, read three times (docs/W8-L4-ORDERS.md). No new word part. '
               'Four locks, each one Latin prefix pair of W8-L1 with one Greek pair of W8-L2 (lockGroups; "pattern" is the lock, '
               '"own" is the pattern the word keeps in the game). 10 words of each lock come back from W8-L1 to W8-L3 ("back" names '
               'the level) and 6 are new words made of the same parts. '
               'Made-up word share 0.15; runes are a taught part plus a made-up base and tap only (noSpeak).')
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w8-l4' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
    sec = ['### W8-L4 Blackout Hollow', '', '- **Map:** ' + lv['map'], '- **Locks:** ' + '; '.join(LABEL[k] for k in LOCKS),
           '- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: %d real words, %d runes, tap only.' % (len(real), len(runes)),
           '- Rewritten Dec 27 with the W8-L4 brief, `tools/word_plan/w8l4_mkpool.py`. No new word part: every lock holds one Latin '
           'prefix pair from Rift Edge and one Greek pair from Null Field. Words marked * come back from W8-L1 to W8-L3; the rest are '
           'new words made of the same parts. Words marked ^ move the stress. 8 passage cards are in '
           '[docs/W8-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-ORDERS.md).',
           '', '| Pattern | Real words |', '|---|---|']
    for k in LOCKS:
        sec.append('| %s | %s |' % (LABEL[k], ', '.join('-'.join(e['tiles']) + ('*' if e.get('back') else '') + ('^' if e.get('stressShift') else '') for e in real if e['pattern'] == k)))
    sec += ['', 'Runes: ' + ', '.join('-'.join(e['tiles']) for e in runes), '', '']
    md = open(MD, encoding='utf-8').read()
    a = md.index('### W8-L4 Blackout Hollow'); b = md.index('### ', a + 5)
    open(MD, 'w', encoding='utf-8').write(md[:a] + '\n'.join(sec) + md[b:])
from collections import Counter
ws = {e['w'] for e in real}
assert len(ws) == 64 and EVERYDAY <= ws, (len(ws), EVERYDAY - ws)
assert not ws & {'geomagnetic'} and 'autoshog' not in {e['w'] for e in runes}
for k in LOCKS:
    n = Counter(('latin' if e.get('prefix') else 'greek', bool(e.get('back'))) for e in real if e['pattern'] == k)
    assert n == {('latin', True): 5, ('greek', True): 5, ('latin', False): 3, ('greek', False): 3}, (k, n)
print(len(real), 'real', len(runes), 'runes', dict(Counter(e['pattern'] for e in real)),
      dict(Counter(e.get('prefix') or e.get('part') for e in real)), 'back', sum(1 for e in real if e.get('back')),
      'middle school', len(ws - EVERYDAY), 'stress shift', sorted(e['w'] for e in real if e.get('stressShift')))
print('the given syllables do not read or do not match the sound:', bad)
if os.environ.get('V'):
    for e in real + runes: print(e)
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
oldrunes = {e['w'] for l in d['levels'] if l['id'] != 'w8-l4' for e in l['runes']}
for e in runes:
    if B.P.cmu_has(e['w']) or B.zipf(e['w']) >= 1.5 or B.blocked(e['w']) or B.sounds_blocked(e['w']) or e['w'] in realset or e['w'] in oldrunes:
        print('RUNE IS A WORD, UNSAFE OR USED BEFORE', e['w'])
for e in real + runes:
    for t in e['tiles']:
        if B.blocked(t) or B.sounds_blocked(t): print('TILE ON OR SOUNDS LIKE THE BLOCKED LIST', e['w'], t)
