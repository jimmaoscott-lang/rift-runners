# mkpool.py: writes the W8-L1 Rift Edge pool into docs/word-plan.json (Claude, Dec 25, W8-L1 brief). Replaces the Dec 6 draft
# entry. Made-up word share 0.15: pool 64 real words and 12 runes. Four locks, 16 real words and 3 runes each: con- and com-,
# in- and im-, ex- and sub-, inter- and trans-, eight words a prefix. The prefix is always the first tile; a one-beat base is
# one tile and a longer base is split into its beats (the Gilded Crypt rule), so inter- is one tile here.
# Left out: words that change their sound with their job (contract, conduct, contest, compact, compress, extract, subject,
# object). Runes: a prefix on a made-up base whose clip already works, tap only (noSpeak). Each word also carries the prefix
# in "prefix". Env: DRY=1 (do not write), V=1. Do not run tools/word_plan/build.py.
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
SETS = {
 'con_com': ('con-nect con-clude con-sult con-fuse con-vince con-dense con-crete con-tain '
             'com-bine com-pare com-plete com-pete com-pute com-mand com-mit com-plain'),
 'in_im': ('in-clude in-vent in-flate in-hale in-spect in-ac-tive in-di-rect in-vis-i-ble '
           'im-port im-press im-poss-i-ble im-per-fect im-po-lite im-pact im-pose im-pulse'),
 'ex_sub': ('ex-hale ex-pand ex-tend ex-plode ex-clude ex-claim ex-port ex-pel '
            'sub-ma-rine sub-merge sub-tract sub-way sub-mit sub-ze-ro sub-set sub-ti-tle'),
 'inter_trans': ('inter-act inter-sect inter-lock inter-net inter-cept inter-state inter-rupt inter-ject '
                 'trans-port trans-form trans-mit trans-late trans-fer trans-plant trans-ac-tion trans-it')}
RUNES = {'con_com': 'con-flimp com-blap con-vump', 'in_im': 'in-shog im-plish in-chib', 'ex_sub': 'ex-clug sub-flotch ex-vump',
         'inter_trans': 'inter-zump trans-blap inter-flimp'}
MIDDLE = set('contain impose conclude consult convince condense concrete compute command commit invent inflate inspect inactive indirect invisible '
             'imperfect impact impulse expand extend exclude exclaim export expel submerge subtract submit subset interact intersect '
             'intercept interrupt interject transport transform transmit translate transfer transplant transaction transit'.split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w8-l1'][0]
lvdef = dict(B.LEVELS[idx])
def mk(tok, lock, real):
    tiles = tok.split('-'); w = ''.join(tiles); pre = tiles[0]
    syl = '-'.join((['in', 'ter'] if pre == 'inter' else [pre]) + tiles[1:])
    t = B.parse_token(f'{w}={syl}={pre}+{w[len(pre):]}')
    e = B.entry_for(t, idx, lvdef, real=real)
    # ible sits on one tile, as in Shifting Sands
    if tiles[-2:] == ['i', 'ble']: tiles = tiles[:-2] + ['ible']
    e.update(w=w, syl=syl, morph=pre + '+' + w[len(pre):], prefix=pre, pattern=lock, tiles=tiles, targetTileIdx=0)
    for k in ('vowelSound', 'review'): e.pop(k, None)
    if not real: e['noSpeak'] = True
    return e
real = [mk(t, k, True) for k, v in SETS.items() for t in v.split()]
runes = [mk(t, k, False) for k, v in RUNES.items() for t in v.split()]
old = next(x for x in d['levels'] if x['id'] == 'w8-l1')
lv = dict(old)
lv.update(name='Rift Edge', locks=list(SETS), teaches=[], runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Rift Edge (own map, brief Dec 25)', swapSets=[],
          note='Latin prefixes con- and com-, in- and im-, ex- and sub-, inter- and trans-, eight words each, plus phrase cards (docs/W8-L1-ORDERS.md). '
               'The prefix is always the first tile; a one-beat base is one tile and a longer base is split into its beats. Made-up word share '
               '0.15; runes are a prefix plus a made-up base and tap only (noSpeak). Greek parts (ph, graph, bio) start in W8-L2.')
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w8-l1' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), Counter(e['prefix'] for e in real), 'middle school', len(MIDDLE & {e['w'] for e in real}))
bad = [e['w'] for e in real + runes if e.get('review')]; print('review', bad)
if os.environ.get('V'):
    for e in real + runes: print(e)
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
for e in runes:
    if B.P.cmu_has(e['w']) or B.zipf(e['w']) >= 1.5 or B.blocked(e['w']) or B.sounds_blocked(e['w']) or e['w'] in realset: print('RUNE IS A WORD OR UNSAFE', e['w'])
