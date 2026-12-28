# w8l5_mkpool.py: writes the W8-L5 Heart of the Rift pool into docs/word-plan.json (entry w8-boss) and its part of docs/WORD-PLAN.md
# (Claude, Dec 28, W8-L5 brief). Replaces the Dec 6 "story" draft. The last boss reviews every way to read a long word that the game
# teaches: World 6 (words in beats), World 7 (endings and prefixes), World 8 Latin parts, World 8 Greek parts. Every word and every made-up
# word is copied, with its tiles and keys, from the built level it was taught on, so each keeps its clip, tap choices, card and mic rule.
# Made-up word share 0.10 (8 made-up words, tap only). Env DRY=1. Do not run tools/word_plan/build.py.
import copy, json, os, re
from collections import Counter
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); P = os.path.join(R, 'docs', 'word-plan.json'); MD = os.path.join(R, 'docs', 'WORD-PLAN.md')
LOCKS = ['beats', 'ends', 'latin', 'greek']
LABEL = {'beats': 'long words in beats (World 6)', 'ends': 'endings and prefixes (World 7)', 'latin': 'Latin parts (World 8)', 'greek': 'Greek parts (World 8)'}
REAL = {
 'beats': 'fortress monster rescue battle struggle remember understand volcano planet thunderstorm giant final secret sunrise starlight energy',
 'ends': 'powerful fearless darkness suddenly completely strongest protected stopped exploding unexpected unbroken reconnect disappear explosion adventure invisible',
 'latin': 'connect construct command combine communicate incomplete impossible inspect impact expand explore submerge interrupt intersection transmit transform',
 'greek': 'telescope telegraph teleport automatic automated photon photograph microscope microphone biology biologist geology geography graphic speedometer thermometer'}
RUNES = {'beats': 'zinkodeb pruggle', 'ends': 'unzump flimption', 'latin': 'conflimp transblap', 'greek': 'televump microplish'}
# the first level that taught the word decides its card and mic rule
FROM = {'beats': ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4'], 'ends': ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4'], 'latin': ['w8-l1', 'w8-l3', 'w8-l4'], 'greek': ['w8-l2', 'w8-l3', 'w8-l4']}
EVERYDAY = set('monster rescue battle final secret sunrise starlight giant planet stopped connect teleport explore graphic speedometer photograph remember fearless'.split())
d = json.load(open(P)); by = {l['id']: l for l in d['levels']}
def find(w, lock, k):
    for lid in FROM[lock]:
        for e in by[lid][k]:
            if e['w'] == w:
                e = copy.deepcopy(e); e['own'] = e.get('own') or e['pattern']; e['pattern'] = lock; e['back'] = lid; return e
    raise SystemExit(f'{w}: not on {FROM[lock]}')
real = [find(w, k, 'realWords') for k in LOCKS for w in REAL[k].split()]; runes = [find(w, k, 'runes') for k in LOCKS for w in RUNES[k].split()]
assert len(real) == 64 == len({e['w'] for e in real}) and all(len(REAL[k].split()) == 16 for k in LOCKS) and len(runes) == 8
lv = {'id': 'w8-boss', 'world': 8, 'name': 'Heart of the Rift (final boss)', 'map': 'Own map (brief Dec 28)', 'locks': LOCKS, 'teaches': [], 'runeShare': 0.1,
      'note': 'Final boss: every way to read a long word. Four locks: words in beats (World 6), endings and prefixes (World 7), Latin parts and Greek parts (World 8). Every word comes from a built level with its own tiles, choices, clips, card and speech rule. Made-up words tap only. Story cards (The Road So Far) and the last Rift Seal.',
      'need': {'reads': 49, 'real': 62, 'runes': 7}, 'reuseRunes': True, 'realWords': real, 'runes': runes, 'swapSets': []}
mid = [e['w'] for e in real if e['w'] not in EVERYDAY]
print('64 real, 8 made-up, middle school', len(mid)); print({k: Counter(e['own'] for e in real if e['pattern'] == k) for k in LOCKS})
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w8-boss' else x for x in d['levels']]; json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
    t = open(MD).read(); i = t.index('### W8-BOSS'); j = t.index('### World 8 heart words')
    sec = ['### W8-BOSS Heart of the Rift (final boss)', '', '- **Map:** its own (brief Dec 28)', '- **Locks (4):** ' + '; '.join(LABEL[k] for k in LOCKS),
           '- **Made-up word share 0.10.** Pool: 64 real words, 8 made-up words (tap only). Every word comes back from the level that taught it.', '- Story cards (The Road So Far) and the last Rift Seal.', '', '| Lock | Real words |', '|---|---|']
    for k in LOCKS: sec.append(f'| {LABEL[k]} | ' + ', '.join('-'.join(e.get('tiles') or [e['w']]) for e in real if e['pattern'] == k) + ' |')
    sec += ['', 'Runes: ' + ', '.join('-'.join(e.get('tiles') or [e['w']]) for e in runes), '', '']
    open(MD, 'w').write(t[:i] + '\n'.join(sec) + t[j:])
