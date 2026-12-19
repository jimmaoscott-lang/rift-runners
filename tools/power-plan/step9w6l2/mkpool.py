# mkpool.py: writes the W6-L2 Hangar Nine pool into docs/word-plan.json (Claude, Dec 19, W6-L2 brief). Replaces the Dec 6
# draft entry. Made-up word share 0.15 (DESIGN.md, Dec 17): 59 real words and 11 runes needed (49 reads, 40% spare); pool
# 64 and 12. Changes from the draft: dropped climate (mate says "mit"), crisis, item, lucky, city, study, modern, novel,
# panel (trim); added game and sky words (defend, begin, bonus, moment, silent, radar, glider, sonic) and y words (sunny,
# sixty, funny, windy, fifty; empty and angry have three consonants in the middle, W6-L3). Runes: 8 open + closed with the split shown, 4 one-syllable y runes; none has a real word
# inside; every one noSpeak (World 6 runes are tap only, S-287).
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
OPEN = ('mu-sic hu-man o-pen fi-nal lo-cal ba-sic ro-bot ti-ger pi-lot he-ro ze-ro fo-cus stu-dent se-cret pro-tect '
        'de-fend be-gin bro-ken bo-nus mo-ment si-lent ra-dar gli-der pro-gram ti-ny na-vy du-ty cra-zy').split()
FLEX = 'nev-er sec-ond lev-el sev-en riv-er vis-it mod-el trav-el sol-id fin-ish lim-it plan-et cab-in com-et met-al son-ic'.split()
YI = 'try fly dry sky cry shy spy why'.split()
YE = 'hap-py par-ty ar-my plen-ty twen-ty hea-vy dir-ty sun-ny six-ty fun-ny win-dy fif-ty'.split()
RUNES = 'pru-feg gla-chab smo-jod pli-rimp li-chib vi-dramp zu-mep fro-dib gly sny bly smy'.split()
COG = set('music human final local basic robot tiger pilot hero zero student secret protect defend bonus moment silent radar '
          'program second visit model solid limit planet cabin comet metal sonic'.split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w6-l2'][0]
lvdef = dict(B.LEVELS[idx])
real = []
for s in OPEN + FLEX + YI + YE:
    t = dict(w=s.replace('-', ''), cognate=s.replace('-', '') in COG, heart=False, syl=s if '-' in s else None, morph=None)
    real.append(B.entry_for(t, idx, lvdef, real=True))
runes = []
for s in RUNES:
    e = B.entry_for(dict(w=s.replace('-', ''), cognate=False, heart=False, syl=s if '-' in s else None, morph=None), idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w6-l2')
words = {e['w'] for e in real}
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Hangar Nine (own map, brief Dec 19)',
          note='Open syllables (ro-bot): the first part ends in a vowel, so try the long sound. If that is not a word you '
               'know, close the part and try the short sound (cab-in). y as a vowel: long i at the end of a short word (fly), '
               'long e at the end of a longer word (happy). Rune share 0.15; runes are tap only (noSpeak).',
          swapSets=[s for s in old.get('swapSets', []) if s['w'] in words])
d['levels'] = [lv if x['id'] == 'w6-l2' else x for x in d['levels']]
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'swap', len(lv['swapSets']), 'bad', bad)
for e in real + runes: print(e['w'], e.get('syl'), e['tiles'], e['targetTileIdx'], e['pattern'], e.get('vowelSound', ''))
