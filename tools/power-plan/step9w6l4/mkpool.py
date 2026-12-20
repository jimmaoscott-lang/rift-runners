# mkpool.py: writes the W6-L4 Storm Gantry pool into docs/word-plan.json (Claude, Dec 20, W6-L4 brief). Replaces the
# Dec 6 draft entry. Made-up word share 0.15 (DESIGN.md, Dec 17): 59 real words and 11 runes needed (49 reads, 40%
# spare); pool 64 and 12. Long words are split with the rules already taught, one split at a time. V/V: two vowels side
# by side that are not a team are split between them and the first is long (li-on); five words carry the "i before a
# vowel says ee" note (ra-di-o). Runes: 8 with three parts and 4 V/V; no part is a real word; every one noSpeak.
# Stage 2 (Dec 20, Claude): telescope (tel-e-scope) replaces asteroid and thunderstorm (thun-der-storm) replaces
# disaster, because the part "as" said alone is caught by the classroom-safe sound check (the same reason humble
# replaced rumble on Cloud Deck). The rune druen replaces bruen (a family name in the word lists).
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
M3 = os.environ.get('M3') or ('fan-tas-tic gi-gan-tic mag-net-ic e-lec-tric ro-bot-ic in-ter-cept re-mem-ber gen-er-ate in-ter-rupt cap-i-tal '
      'hel-i-cop-ter pro-pel-ler sky-scra-per sat-el-lite tel-e-scope al-ti-tude hur-ri-cane tor-na-do vol-ca-no '
      'un-der-stand un-der-ground o-ver-load o-ver-head af-ter-noon an-i-mal en-e-my fam-i-ly en-er-gy dif-fer-ent '
      'dif-fi-cult im-por-tant pres-i-dent doc-u-ment ben-e-fit es-tab-lish ex-am-ple hos-pit-al nav-i-gate '
      'cal-cu-late en-gi-neer vol-un-teer in-ter-net thun-der-storm')
VV = os.environ.get('VV') or ('li-on di-et qui-et gi-ant po-em po-et cru-el fu-el du-el ne-on ri-ot ru-in flu-id re-act vid-e-o '
      'i-de-a vi-o-lin pi-o-neer ra-di-o stu-di-o au-di-o')
RUNES = os.environ.get('RUNES') or 'blin-fa-tep mos-ti-vun frad-mu-lesh zin-ko-deb trel-ba-zom crun-ti-fesp sken-ti-vap plom-pe-rist vo-em fli-ad gri-om dru-en'
COG = set(('fantastic gigantic magnetic electric robotic intercept generate interrupt capital helicopter satellite telescope altitude '
           'hurricane tornado volcano animal enemy family energy different difficult important president document benefit '
           'establish example hospital navigate calculate engineer volunteer internet lion diet quiet giant poem '
           'cruel poet react pioneer video idea violin radio studio audio fluid ruin neon').split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w6-l4'][0]
lvdef = dict(B.LEVELS[idx])
real = []
for s in M3.split() + VV.split():
    t = dict(w=s.replace('-', ''), cognate=s.replace('-', '') in COG, heart=False, syl=s if '-' in s else None, morph=None)
    real.append(B.entry_for(t, idx, lvdef, real=True))
runes = []
for s in RUNES.split():
    e = B.entry_for(dict(w=s.replace('-', ''), cognate=False, heart=False, syl=s if '-' in s else None, morph=None), idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w6-l4')
words = {e['w'] for e in real}
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Storm Gantry (own map, brief Dec 20)',
          note='Long words: find the vowels, split with the rules already taught one split at a time, read each part, '
               'then say the word the way you know it (fan-tas-tic). Two vowels side by side that are not a team: split '
               'between them and the first is long (li-on). In a long word, i before a vowel can say ee (ra-di-o). Rune '
               'share 0.15; runes are tap only (noSpeak).',
          swapSets=[s for s in old.get('swapSets', []) if s['w'] in words])
d['levels'] = [lv if x['id'] == 'w6-l4' else x for x in d['levels']]
if not os.environ.get('DRY'): json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'swap', len(lv['swapSets']), 'bad', bad)
for e in real + runes: print(e['w'], e.get('syl'), e.get('tiles'), e.get('targetTileIdx'), e['pattern'], e.get('vowelSound', ''))
