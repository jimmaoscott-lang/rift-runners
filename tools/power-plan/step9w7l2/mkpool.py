# mkpool.py: writes the W7-L2 Rune Hall pool into docs/word-plan.json (Claude, Dec 22, W7-L2 brief). Replaces the Dec 6
# draft entry. Made-up word share 0.15 (DESIGN.md section 32): 59 real words and 11 runes needed; pool 64 and 12.
# Four locks, 16 real words and 3 runes each: -er and -est, -ly, -ful and -less, -ness and -ment. Change y to i is
# taught on a rule card with no lock and lives inside the locks (happier, easiest, happily, easily, happiness,
# emptiness). Doubling and drop e carry on from W7-L1 (bigger, biggest, safer).
# The -er lock holds both jobs of -er: "more" (faster) and "one who does it" (teacher, defender). One spelling, one
# sound, two meanings; the rule card says both.
# About one third of the real words are middle school words (DESIGN.md section 33): bases of two or more beats from
# Worlds 5 and 6. Runes: a made-up closed base plus a real ending, tap only (noSpeak). Every base is a W7-L1 rune base,
# or a World 4 rune (craim, snoad, ploon: S-392, Dec 23), so the base clips already work (the S-378 lesson). Env: DRY=1 (do not write), V=1 (print every entry), REAL / RUNES.
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
ER_EST = ('faster=fast+er strongest=strong+est harder=hard+er bigger=big+er biggest=big+est deeper=deep+er '
          'longest=long+est safer=safe+er darker=dark+er happier=happy+er easiest=easy+est '
          'teacher=teach+er leader=lead+er defender=defend+er explorer=explore+er invader=invade+er').split()
LY = ('quickly=quick+ly clearly=clear+ly nearly=near+ly sadly=sad+ly deeply=deep+ly safely=safe+ly '
      'happily=happy+ly easily=easy+ly slowly=slow+ly lately=late+ly '
      'suddenly=sudden+ly completely=complete+ly exactly=exact+ly directly=direct+ly instantly=instant+ly '
      'perfectly=perfect+ly').split()
FUL_LESS = ('careful=care+ful helpful=help+ful hopeful=hope+ful useful=use+ful thankful=thank+ful painful=pain+ful '
            'endless=end+less helpless=help+less careless=care+less fearless=fear+less harmless=harm+less '
            'powerful=power+ful respectful=respect+ful successful=success+ful powerless=power+less '
            'regardless=regard+less').split()
NESS_MENT = ('darkness=dark+ness kindness=kind+ness sickness=sick+ness weakness=weak+ness sadness=sad+ness '
             'happiness=happy+ness payment=pay+ment shipment=ship+ment statement=state+ment treatment=treat+ment '
             'agreement=agree+ment punishment=punish+ment settlement=settle+ment amendment=amend+ment '
             'development=develop+ment emptiness=empty+ness').split()
REAL = os.environ['REAL'].split() if os.environ.get('REAL') else ER_EST + LY + FUL_LESS + NESS_MENT
RUNES = os.environ.get('RUNES', 'zumpest=zump+est flimper=flimp+er cluggest=clug+est '
         'shogly=shog+ly zockly=zock+ly craimly=craim+ly '
         'vumpful=vump+ful snoadless=snoad+less blapful=blap+ful '
         'chibness=chib+ness ploonment=ploon+ment spoitment=spoit+ment').split()
# The middle school words (DESIGN.md section 33), for the count the brief reports.
MIDDLE = set('defender explorer invader suddenly completely exactly directly instantly perfectly powerful respectful '
             'successful powerless regardless agreement punishment settlement amendment development emptiness '
             'statement'.split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w7-l2'][0]
lvdef = dict(B.LEVELS[idx])
real = [B.entry_for(B.parse_token(tok), idx, lvdef, real=True) for tok in REAL]
runes = []
for tok in RUNES:
    t = B.parse_token(tok)
    base, sfx = t['morph'].split('+')
    t['syl'] = t['w'][:-len(sfx)] + '-' + sfx
    e = B.entry_for(t, idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w7-l2')
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Rune Hall (own map, brief Dec 22)',
          note='-er and -est, -ly, -ful and -less, -ness and -ment. Change y to i (happiness) is taught with no lock. '
               'Tiles are word parts: the base word and its ending. Made-up word share 0.15; runes are a made-up base '
               'plus a real ending and tap only (noSpeak). About one third of the real words are middle school words.',
          swapSets=[])  # World 7 tap choices test the ending (DESIGN section 32)
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w7-l2' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review') or e.get('review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'middle school', len(MIDDLE & {e['w'] for e in real}), 'bad', bad)
if os.environ.get('V'):
    for e in real + runes: print(e['w'], e.get('syl'), e.get('morph'), e.get('tiles'), e.get('targetTileIdx'), e['pattern'], e.get('keys'))
# rune safety, the builder's own test
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
for tok in RUNES:
    t = B.parse_token(tok)
    e = next(x for x in runes if x['w'] == t['w']); base = t['morph'].split('+')[0]
    if B.rune_ok(t['w'], e.get('syl'), t['morph'], idx, lvdef, set(), realset) is None: print('RUNE FAILS', t['w'])
    if B.P.cmu_has(base) or B.zipf(base) >= 1.5 or B.blocked(base) or B.sounds_blocked(base): print('RUNE BASE IS A WORD OR UNSAFE', base)
    if B.P.cmu_has(t['w']) or B.zipf(t['w']) >= 1.5 or B.blocked(t['w']) or B.sounds_blocked(t['w']): print('RUNE IS A WORD OR UNSAFE', t['w'])
