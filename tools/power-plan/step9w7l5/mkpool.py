# mkpool.py: writes the W7-L5 Keeper Throne pool into docs/word-plan.json (Claude, Dec 24). Every word and made-up word is
# taken, with its tiles and keys, from the built World 7 levels in the word plan, so each keeps the speech rule, tap
# choices and clips it already has. Made-up word share 0.15. Four locks, one for each World 7 level:
# ed (Vault Gate: -s and -es, -ed, -ing), ly (Rune Hall: -er and -est, -ly, -ful and -less, -ness and -ment),
# re (Gilded Crypt: un-, re-, pre-, dis- and mis-), tion_sion (Shifting Sands: -tion and -sion, -ture, -able and -ible, roots).
# Do not run tools/word_plan/build.py.
import json, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
REAL = ('matches branches signals limits establishes collected protected stopped finished attacked planned planning hoping exploding connecting expanding '
        'strongest happier defender explorer suddenly completely exactly instantly powerful successful fearless regardless darkness happiness agreement development '
        'unexpected unfinished unlimited unstable reconnect reconstruct reappear recharge prevent prepare prehistoric prepayment disappear disconnect mislead misunderstand '
        'protection construction explosion expansion structure adventure creature fracture predictable remarkable invisible flexible inspect interrupt contradict distract').split()
RUNES = 'plishes spoited flimping zumpest zockly vumpful unzump rechib misplish flimption zockture prestruct'.split()
src_r, src_n = {}, {}
for lv in d['levels']:
    if lv['id'] in ('w7-l1', 'w7-l2', 'w7-l3', 'w7-l4'):
        for e in lv['realWords']: src_r.setdefault(e['w'], e)
        for e in lv['runes']: src_n.setdefault(e['w'], e)
assert len(REAL) == 64 and len(set(REAL)) == 64 and len(RUNES) == 12, (len(REAL), len(set(REAL)), len(RUNES))
miss = [w for w in REAL if w not in src_r] + [w for w in RUNES if w not in src_n]
assert not miss, miss
G = {'s_es': 'ed', 'ing': 'ed', 'er_est': 'ly', 'ful_less': 'ly', 'ness_ment': 'ly', 'un': 're', 'pre': 're', 'dis_mis': 're', 'ture': 'tion_sion', 'able': 'tion_sion', 'roots': 'tion_sion'}
lv = {'id': 'w7-boss', 'world': 7, 'name': 'Keeper Throne (boss)', 'map': 'Keeper Throne (own map, brief Dec 24)',
      'locks': ['ed', 'ly', 're', 'tion_sion'], 'teaches': [], 'runeShare': 0.15, 'lockGroups': G,
      'note': 'Boss: every word part of World 7. Four locks, one for each level of the world: first endings (-s, -es, -ed, -ing); endings that build words (-er, -est, -ly, -ful, -less, -ness, -ment); prefixes (un-, re-, pre-, dis-, mis-); long endings and roots (-tion, -sion, -ture, -able, -ible, and the eight roots). Every word and made-up word comes from W7-L1 to W7-L4 with its own tiles, choices, clips and speech rule. Made-up words tap only. Rift Seal passage with questions.',
      'need': {'reads': 49, 'real': 59, 'runes': 11},
      'reuseRunes': True,
      'realWords': [src_r[w] for w in REAL], 'runes': [src_n[w] for w in RUNES], 'swapSets': []}
d['levels'] = [x for x in d['levels'] if x['id'] != 'w7-boss']
i = [k for k, x in enumerate(d['levels']) if x['id'] == 'w7-l4'][0]
d['levels'].insert(i + 1, lv)
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
c = Counter(G.get(e['pattern'], e['pattern']) for e in lv['realWords'])
print(c, Counter(e['pattern'] for e in lv['realWords']), Counter(G.get(e['pattern'], e['pattern']) for e in lv['runes']))
