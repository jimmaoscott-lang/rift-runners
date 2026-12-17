# mkpool.py: writes the W5-L5 Titan Forge pool into docs/word-plan.json (Claude, Dec 17). Every word and rune is taken,
# with its tiles and keys, from the built World 5 levels in the word plan, so each keeps the speech rule and clip it already
# has. Locks by sound: ar; or (or, ore, oar); er (er, ir, ur); air (air, are). Review: ear, eer, w rule.
import json, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
REAL = ('spark charge march harsh sharp scar barn chart yard arch star dark carve '
        'forge storm horn torch scorn thorn fork score shore core swore roar board soar '
        'stern serve verse herd swerve first birth third swirl stir burn burst curve churn surge '
        'air chair stair flair lair share scare square glare flare stare spare '
        'near clear spear steer cheer swarm').split()
RUNES = ('plarth slarb drarp crart flark blorsh grorch prorl plore jore stoard '
         'sherb plerk frerf smirb flirb blurp drurt pairf glairl slare plare').split()
src_r, src_n, src_s = {}, {}, {}
for lv in d['levels']:
    if lv['id'] in ('w5-l1', 'w5-l2', 'w5-l3', 'w5-l4'):
        for e in lv['realWords']: src_r.setdefault(e['w'], e)
        for e in lv['runes']: src_n.setdefault(e['w'], e)
        for s in lv.get('swapSets', []): src_s.setdefault(s['w'], s)
assert len(REAL) == 60 and len(RUNES) == 22 and len(set(REAL)) == 60, (len(REAL), len(RUNES))
lv = {'id': 'w5-l5', 'world': 5, 'name': 'Titan Forge (boss)', 'map': 'Titan Forge (own map, brief Dec 17)',
      'locks': ['ar', 'or', 'er', 'air'], 'teaches': [], 'runeShare': 0.30,
      'note': 'Boss: every r sound. Locks by sound: ar; or (or, ore, oar); er (er, ir, ur); air (air, are). Review: ear, eer, w rule. Every word and rune comes from W5-L1 to W5-L4 with its own clip and speech rule.',
      'need': {'reads': 49, 'real': 49, 'runes': 21},
      'realWords': [src_r[w] for w in REAL], 'runes': [src_n[w] for w in RUNES],
      'swapSets': [src_s[w] for w in REAL if w in src_s]}
d['levels'] = [x for x in d['levels'] if x['id'] != 'w5-l5']
i = [k for k, x in enumerate(d['levels']) if x['id'] == 'w5-l4'][0]
d['levels'].insert(i + 1, lv)
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(e['pattern'] for e in lv['realWords']), Counter(e['pattern'] for e in lv['runes']), len(lv['swapSets']), 'swap sets')
