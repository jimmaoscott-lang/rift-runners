# mkpool.py: writes the W7-L1 Vault Gate pool into docs/word-plan.json (Claude, Dec 22, W7-L1 brief). Replaces the Dec 6
# draft entry. Made-up word share 0.15 (DESIGN.md, Dec 17): 59 real words and 11 runes needed; pool 64 and 12.
# Changes from the draft: dropped rights and facts (trim), asked (the skt ending is said many ways and the mic cannot
# judge it), traded, raised, trading, spending; added order words (stones, locks, torches, flashes, blasted, locked,
# attacked, opened, attacking, jumping, blasting). Runes rewritten: a made-up closed base plus a real ending, the
# last letter doubled where the doubling rule asks for it; every rune is noSpeak (tap only).
# Stage 2 (Dec 22, DESIGN.md section 33): 12 words with two and three part bases from World 6 came in (planets limits signals
# establishes, collected invented protected finished, expanding finishing connecting exploding) for games songs churches
# taxes, voted blasted printed fixed, sitting voting landing blasting.
# Dec 22 (S-377, S-378): zumps clugs spoited blapping zocking for jomps zunds frinted thopping plending (the voice could not say
# them); their bases are older runes that already have clips.
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
S_ES = ('days=day+s things=thing+s hands=hand+s points=point+s plans=plan+s rules=rule+s '
        'steps=step+s stones=stone+s locks=lock+s boxes=box+es classes=class+es wishes=wish+es '
        'matches=match+es branches=branch+es torches=torch+es flashes=flash+es '
        'planets=planet+s limits=limit+s signals=signal+s establishes=establish+es').split()
ED = ('started=start+ed wanted=want+ed landed=land+ed melted=melt+ed '
      'collected=collect+ed invented=invent+ed protected=protect+ed '
      'helped=help+ed jumped=jump+ed stopped=stop+ed dropped=drop+ed hoped=hope+ed marched=march+ed finished=finish+ed '
      'locked=lock+ed attacked=attack+ed played=play+ed turned=turn+ed named=name+ed planned=plan+ed saved=save+ed '
      'opened=open+ed').split()
ING = ('making=make+ing taking=take+ing using=use+ing writing=write+ing getting=get+ing '
       'running=run+ing stopping=stop+ing hoping=hope+ing playing=play+ing sleeping=sleep+ing thinking=think+ing '
       'standing=stand+ing saving=save+ing driving=drive+ing planning=plan+ing '
       'marching=march+ing attacking=attack+ing jumping=jump+ing '
       'expanding=expand+ing finishing=finish+ing connecting=connect+ing exploding=explode+ing').split()
RUNES = os.environ.get('RUNES', 'zumps=zump+s clugs=clug+s plishes=plish+es flotches=flotch+es '
         'vumped=vump+ed jeshed=jesh+ed chibbed=chib+ed spoited=spoit+ed '
         'shogging=shog+ing blapping=blap+ing flimping=flimp+ing zocking=zock+ing').split()
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w7-l1'][0]
lvdef = dict(B.LEVELS[idx])
real = [B.entry_for(B.parse_token(tok), idx, lvdef, real=True) for tok in S_ES + ED + ING]
runes = []
for tok in RUNES:
    t = B.parse_token(tok)
    if t['w'].endswith('ing') or (t['w'].endswith('ed') and t['morph'].split('+')[0][-1] in 'td'): t['syl'] = t['w'][:-3] + '-' + t['w'][-3:] if t['w'].endswith('ing') else t['w'][:-2] + '-ed'
    if t['w'].endswith('es') and t['morph'].endswith('+es'): t['syl'] = t['w'][:-2] + '-es'
    e = B.entry_for(t, idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w7-l1')
words = {e['w'] for e in real}
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Vault Gate (own map, brief Dec 22)',
          note='-s and -es, -ed (three sounds) and -ing, with doubling (stopping) and drop e (hoping). Tiles are word '
               'parts: the base word and its ending. Made-up word share 0.15; runes are a made-up base plus a real ending and tap only (noSpeak).',
          swapSets=[])  # World 7 tap choices test the ending (DESIGN section 32)
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w7-l1' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review') or e.get('review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), Counter(e.get('vowelSound') for e in real if e['pattern'] == 'ed'), 'swap', len(lv['swapSets']), 'bad', bad)
if os.environ.get('V'):
    for e in real + runes: print(e['w'], e.get('syl'), e.get('morph'), e.get('tiles'), e.get('targetTileIdx'), e['pattern'], e.get('vowelSound', ''), e.get('keys'))
# rune safety, the builder's own test
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
for tok in RUNES:
    t = B.parse_token(tok)
    e = next(x for x in runes if x['w'] == t['w']); base = t['morph'].split('+')[0]
    if B.rune_ok(t['w'], e.get('syl'), t['morph'], idx, lvdef, set(), realset) is None: print('RUNE FAILS', t['w'])
    if B.P.cmu_has(base) or B.zipf(base) >= 1.5 or B.blocked(base) or B.sounds_blocked(base): print('RUNE BASE IS A WORD OR UNSAFE', base)
