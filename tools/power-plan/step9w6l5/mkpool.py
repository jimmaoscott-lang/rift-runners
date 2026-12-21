# mkpool.py: writes the W6-L5 Overlord Spire pool into docs/word-plan.json (Claude, Dec 21). Every word and rune is
# taken, with its tiles and keys, from the built World 6 levels in the word plan, so each keeps the speech rule, tap
# choices and clips it already has. Made-up word share 0.15 (DESIGN.md, Dec 17). Locks by the way a word splits:
# two consonants in the middle (vccv: VC/CV, compound, three middle consonants), one consonant in the middle (open:
# open and the flex), consonant-le (cle), long words (multi3: three or more parts and V/V). Review, no lock: y as a vowel.
import json, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
REAL = ('target signal magnet helmet cannon rescue attack impact airship lookout takeoff spaceship monster fortress explode hundred '
        'robot pilot hero zero final secret broken bonus radar program protect planet comet metal level finish '
        'battle puzzle simple single handle temple jungle struggle shuttle throttle table cable noble eagle '
        'fantastic gigantic magnetic electric satellite helicopter altitude hurricane volcano enemy giant lion riot fuel '
        'sky fly happy heavy').split()
RUNES = 'hupjen vumfom natfop prufeg smojod frodib blupple pruggle fluddle blinfatep zinkodeb voem'.split()
src_r, src_n, src_s = {}, {}, {}
for lv in d['levels']:
    if lv['id'] in ('w6-l1', 'w6-l2', 'w6-l3', 'w6-l4'):
        for e in lv['realWords']: src_r.setdefault(e['w'], e)
        for e in lv['runes']: src_n.setdefault(e['w'], e)
        for s in lv.get('swapSets', []): src_s.setdefault(s['w'], s)
assert len(REAL) == 64 and len(set(REAL)) == 64 and len(RUNES) == 12, (len(REAL), len(set(REAL)), len(RUNES))
miss = [w for w in REAL if w not in src_r] + [w for w in RUNES if w not in src_n]
assert not miss, miss
lv = {'id': 'w6-boss', 'world': 6, 'name': 'Overlord Spire (boss)', 'map': 'Overlord Spire (own map, brief Dec 21)',
      'locks': ['vccv', 'open', 'cle', 'multi3'], 'teaches': [], 'runeShare': 0.15,
      'lockGroups': {'compound': 'vccv', 'vcccv': 'vccv', 'flex': 'open', 'vcv_flex': 'open', 'v_v': 'multi3'},
      'note': 'Boss: every way to split a word. Four locks by the split: two consonants in the middle (bas-ket, sun-set, hun-dred); one consonant in the middle (ro-bot, cab-in); consonant-le (can-dle, ta-ble); long words (fan-tas-tic, li-on). Review, no lock: y as a vowel. Every word and rune comes from W6-L1 to W6-L4 with its own tiles, choices, clips and speech rule. Runes tap only.',
      'need': {'reads': 49, 'real': 59, 'runes': 11},
      'reuseRunes': True,
      'realWords': [dict(src_r[w], review=True) if src_r[w]['pattern'] in ('y_i', 'y_e') else src_r[w] for w in REAL], 'runes': [src_n[w] for w in RUNES],
      'swapSets': [src_s[w] for w in REAL if w in src_s]}
d['levels'] = [x for x in d['levels'] if x['id'] != 'w6-boss']
i = [k for k, x in enumerate(d['levels']) if x['id'] == 'w6-l4'][0]
d['levels'].insert(i + 1, lv)
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(e['pattern'] for e in lv['realWords']), Counter(e['pattern'] for e in lv['runes']), len(lv['swapSets']), 'swap sets', [s['w'] for s in lv['swapSets']])
