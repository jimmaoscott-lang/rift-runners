# mkpool.py: writes the W7-L4 Shifting Sands pool into docs/word-plan.json (Claude, Dec 24, W7-L4 brief). Replaces the
# Dec 6 draft entry. Made-up word share 0.15 (DESIGN.md section 32): pool 64 real words and 12 runes.
# Four locks, 16 real words and 3 runes each: -tion and -sion, -ture, -able and -ible, and eight Latin roots (port,
# struct, ject, rupt, spect, dict, tract, form), two words a root.
# Every word is split at its word parts: the ending is one tile (read-able, vis-ible, struc-ture, in-spec-tion) and a
# root is one tile (re-port, in-spect). The Dec 6 machine splits (rea-dab-le, tran-sport, res-pect) are gone.
# graph, photograph and "ph says f" moved to W8-L2; transport and transform wait for trans- in W8-L1 (DESIGN 33).
# Runes are tap only (noSpeak). Env: DRY=1 (do not write), V=1, REAL / RUNES.
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
TION = ('action=ac-tion station=sta-tion motion=mo-tion direction=di-rec-tion protection=pro-tec-tion '
        'inspection=in-spec-tion construction=con-struc-tion prediction=pre-dic-tion eruption=e-rup-tion '
        'information=in-for-ma-tion tension=ten-sion expansion=ex-pan-sion extension=ex-ten-sion '
        'invasion=in-va-sion explosion=ex-plo-sion version=ver-sion').split()
TURE = ('picture=pic-ture future=fu-ture nature=na-ture capture=cap-ture mixture=mix-ture creature=crea-ture '
        'adventure=ad-ven-ture structure=struc-ture texture=tex-ture fracture=frac-ture culture=cul-ture '
        'feature=fea-ture lecture=lec-ture moisture=mois-ture departure=de-par-ture furniture=fur-ni-ture').split()
ABLE = ('readable=read-a-ble=read+able washable=wash-a-ble=wash+able enjoyable=en-joy-a-ble=enjoy+able '
        'fixable=fix-a-ble=fix+able portable=port-a-ble=port+able predictable=pre-dict-a-ble=pre+dict+able '
        'affordable=af-ford-a-ble=afford+able remarkable=re-mark-a-ble=remark+able '
        'dependable=de-pend-a-ble=depend+able reasonable=rea-son-a-ble=reason+able '
        'visible=vis-i-ble=vis+ible possible=pos-si-ble=poss+ible invisible=in-vis-i-ble=in+vis+ible '
        'flexible=flex-i-ble=flex+ible sensible=sen-si-ble=sens+ible incredible=in-cred-i-ble=in+cred+ible').split()
ROOTS = ('report=re-port=re+port export=ex-port=ex+port construct=con-struct=con+struct '
         'instruct=in-struct=in+struct reject=re-ject=re+ject inject=in-ject=in+ject erupt=e-rupt=e+rupt '
         'interrupt=in-ter-rupt=inter+rupt inspect=in-spect=in+spect respect=re-spect=re+spect '
         'predict=pre-dict=pre+dict contradict=con-tra-dict=contra+dict subtract=sub-tract=sub+tract '
         'distract=dis-tract=dis+tract inform=in-form=in+form perform=per-form=per+form').split()
REAL = os.environ['REAL'].split() if os.environ.get('REAL') else TION + TURE + ABLE + ROOTS
RUNES = os.environ.get('RUNES', 'zumption=zump-tion flimption=flimp-tion blaption=blap-tion '
         'zockture=zock-ture vumpture=vump-ture shogture=shog-ture '
         'zumpable=zump-a-ble=zump+able zockable=zock-a-ble=zock+able plishible=plish-i-ble=plish+ible '
         'prestruct=pre-struct=pre+struct misrupt=mis-rupt=mis+rupt unject=un-ject=un+ject').split()
MIDDLE = set((os.environ.get('MIDDLE') or 'protection inspection construction prediction eruption information tension '
             'expansion extension invasion explosion structure texture fracture culture lecture moisture '
             'departure portable predictable affordable remarkable dependable reasonable invisible flexible sensible '
             'incredible export construct instruct inject erupt interrupt inspect predict contradict subtract '
             'distract').split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w7-l4'][0]
lvdef = dict(B.LEVELS[idx])
if os.environ.get('V'): print(lvdef)
def mk(tok, real):
    t = B.parse_token(tok)
    e = B.entry_for(t, idx, lvdef, real=real)
    m = (t.get('morph') or '').split('+')
    if m[-1] in ('able', 'ible') and e.get('tiles'):
        base = e['w'][:-4]; head = e['tiles'][:-2]; head[-1] = base[len(''.join(head[:-1])):]
        e['tiles'] = head + [m[-1]]; e['targetTileIdx'] = len(e['tiles']) - 1
    # Stage 2 (Dec 24): the first part of prediction is one tile (its middle beat alone is not classroom safe), and the target
    # tile is always the last one, the ending or the root.
    if e['w'] == 'prediction': e['tiles'] = ['predic', 'tion']
    if e.get('tiles'): e['targetTileIdx'] = len(e['tiles']) - 1
    return e
real = [mk(tok, True) for tok in REAL]
runes = []
for tok in RUNES:
    e = mk(tok, False); e['noSpeak'] = True; runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w7-l4')
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes, teaches=[],
          map='Shifting Sands (own map, brief Dec 24)',
          note='-tion and -sion, -ture, -able and -ible, and eight Latin roots (port, struct, ject, rupt, spect, dict, tract, form). '
               'Every word is split at its word parts: an ending is one tile and a root is one tile. Made-up word share 0.15; runes '
               'are tap only (noSpeak). About half of the real words are middle school words. graph and ph moved to W8-L2.',
          swapSets=[])
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w7-l4' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [(e['w'], e.get('pattern')) for e in real + runes if e.get('pattern') in ('?', 'review') or e.get('review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'middle school', len(MIDDLE & {e['w'] for e in real}), 'bad', bad)
if os.environ.get('V'):
    for e in real + runes: print(e['w'], e.get('syl'), e.get('morph'), e.get('tiles'), e.get('targetTileIdx'), e['pattern'], e.get('keys'), e.get('vowelSound'))
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
for tok in RUNES:
    t = B.parse_token(tok)
    if B.P.cmu_has(t['w']) or B.zipf(t['w']) >= 1.5 or B.blocked(t['w']) or B.sounds_blocked(t['w']): print('RUNE IS A WORD OR UNSAFE', t['w'])
