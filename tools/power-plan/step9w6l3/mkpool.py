# mkpool.py: writes the W6-L3 Cloud Deck pool into docs/word-plan.json (Claude, Dec 19, W6-L3 brief). Replaces the Dec 6
# draft entry. Made-up word share 0.15 (DESIGN.md, Dec 17): 59 real words and 11 runes needed (49 reads, 40% spare); pool
# 64 and 12. Consonant-le is split by counting back three letters (ta-ble, can-dle, ea-gle, mar-ble); the Dec 6 draft's
# eag-le and need-le splits are fixed. Three middle consonants keep the blend together (hun-dred, mon-ster, emp-ty).
# Runes: 7 consonant-le (2 with an open first part) and 5 with three middle consonants; none has a real word inside;
# every one noSpeak (World 6 runes are tap only, S-287).
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
CLOSED = ('lit-tle mid-dle bat-tle bot-tle set-tle puz-zle sim-ple sin-gle han-dle can-dle jun-gle tem-ple an-gle tum-ble '
          'rum-ble scram-ble strug-gle shut-tle throt-tle top-ple hud-dle').split()
OPENF = 'ta-ble ca-ble sta-ble no-ble ti-tle a-ble i-dle'.split()
RFIRST = 'mar-ble cir-cle pur-ple star-tle spar-kle'.split()
TEAM = 'ea-gle nee-dle bee-tle'.split()
V3 = ('hun-dred chil-dren mon-ster com-plete com-plex dis-trict ex-tra ad-dress ex-plain con-flict ex-treme emp-ty in-stant '
      'con-trast hun-gry an-gry ex-plore ex-plode in-spect for-tress sen-try en-try trans-mit in-struct con-struct part-ner '
      'sur-prise sand-wich').split()
RUNES = 'blup-ple prug-gle plap-ple flud-dle blib-ble fla-dle smi-ble tem-frop snin-drid tril-stot crun-blen min-plim'.split()
COG = set('battle bottle simple temple angle jungle cable stable noble title circle eagle monster complete complex district '
          'extra conflict extreme instant contrast explore explode inspect fortress entry transmit instruct construct surprise'.split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w6-l3'][0]
lvdef = dict(B.LEVELS[idx])
real = []
for s in CLOSED + OPENF + RFIRST + TEAM + V3:
    t = dict(w=s.replace('-', ''), cognate=s.replace('-', '') in COG, heart=False, syl=s if '-' in s else None, morph=None)
    real.append(B.entry_for(t, idx, lvdef, real=True))
runes = []
for s in RUNES:
    e = B.entry_for(dict(w=s.replace('-', ''), cognate=False, heart=False, syl=s if '-' in s else None, morph=None), idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w6-l3')
words = {e['w'] for e in real}
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Cloud Deck (own map, brief Dec 19)',
          note='Consonant-le: a consonant and le at the end of a word are their own part. Count back three letters and '
               'split there (can-dle, ta-ble). If the first part ends in a vowel, the vowel is long. Three consonants in '
               'the middle: two of them stay together as a blend (hun-dred, mon-ster, emp-ty). Rune share 0.15; runes '
               'are tap only (noSpeak).',
          swapSets=[s for s in old.get('swapSets', []) if s['w'] in words])
d['levels'] = [lv if x['id'] == 'w6-l3' else x for x in d['levels']]
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'swap', len(lv['swapSets']), 'bad', bad)
for e in real + runes: print(e['w'], e.get('syl'), e['tiles'], e['targetTileIdx'], e['pattern'], e.get('vowelSound', ''))
