# mkpool.py: writes the W6-L1 Skyport Docks pool into docs/word-plan.json (Claude, Dec 17, W6-L1 brief). Replaces the Dec 6
# draft entry. Rune share 0.15 (DESIGN.md, Dec 17): 59 real words and 11 runes needed (49 reads, 40% spare); pool 64 and 12.
# Changes from the draft: playground split play+ground; dropped mountain and captain (ai says a schwa), success (cc says ks),
# respect and effect (first syllable is not a closed short vowel), skyline-type words (y says long i waits for W6-L2);
# added order and sky words that are true closed + closed (basket, magnet, helmet, cannon, tablet, contest, trumpet, rescue,
# escape, collect, connect, follow) and compounds (airship, lookout, takeoff, sandstorm, moonlight, starlight, windmill,
# sunburn), and trimmed to 64 (dropped meanwhile, feedback, coastline, textbook, landslide, rainbow (bow says two ways),
# western, expect, subject, traffic, artist, window, tablet, trumpet). Runes: closed + closed only, short vowels, every one noSpeak (tap only; the mic cannot judge a made-up
# two-syllable word). Entries are built with tools/word_plan/build.py's entry_for, so tiles are syllables.
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
COMPOUND = ('out+side in+side sun+set air+port net+work bed+room rail+way rail+road mid+night lap+top '
            'high+way back+ground down+town class+room light+house foot+print sun+rise '
            'play+ground=play-ground space+ship ship+wreck sun+light air+ship look+out=look-out take+off sand+storm moon+light '
            'star+light wind+mill sun+burn').split()
VCCV = ('public problem market common perfect happen attack forget normal contact insect '
        'sister impact winter bottom target silver garden border chapter signal button pattern '
        'plastic shelter basket magnet helmet cannon contest rescue escape collect connect follow').split()
RUNES = 'hup-jen vum-fom rin-fup jun-dig bib-vig nat-fop kag-teb rig-min dop-shob led-dond chet-chen fit-sheg'.split()
COG = {'airport', 'public', 'problem', 'perfect', 'normal', 'contact', 'insect', 'impact', 'traffic', 'artist',
       'signal', 'pattern', 'plastic', 'helmet', 'cannon', 'contest', 'rescue', 'collect', 'connect', 'target', 'magnet', 'tablet'}
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w6-l1'][0]
lvdef = dict(B.LEVELS[idx])
real = []
for tok in COMPOUND + VCCV:
    head = tok.split('=')[0]
    t = B.parse_token(tok)
    t['cognate'] = t['w'] in COG
    real.append(B.entry_for(t, idx, lvdef, real=True))
runes = []
for s in RUNES:
    e = B.entry_for(dict(w=s.replace('-', ''), cognate=False, heart=False, syl=s, morph=None), idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w6-l1')
keep = {s['w'] for s in old.get('swapSets', [])}
words = {e['w'] for e in real}
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Skyport Docks (own map, brief Dec 17)',
          note='First two-syllable words. Locks: compound words (sun-set) and VC/CV (bas-ket), two consonants in the middle split '
               'between them. Tiles are syllables. Rune share 0.15; runes are closed + closed and tap only (noSpeak).',
          swapSets=[s for s in old.get('swapSets', []) if s['w'] in words])
d['levels'] = [lv if x['id'] == 'w6-l1' else x for x in d['levels']]
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'swap', len(lv['swapSets']), 'bad', bad)
for e in real + runes: print(e['w'], e.get('syl'), e['tiles'], e['targetTileIdx'], e['pattern'], e.get('vowelSound', ''))
