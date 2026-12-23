# mkpool.py: writes the W7-L3 Gilded Crypt pool into docs/word-plan.json (Claude, Dec 23, W7-L3 brief). Replaces the
# Dec 6 draft entry. Made-up word share 0.15 (DESIGN.md section 32): 59 real words and 11 runes needed; pool 64 and 12.
# Four locks, 16 real words and 3 runes each: un-, re-, pre-, dis- and mis-.
# Every word is split at the prefix (un-lock, re-start, dis-trust); the Dec 6 machine splits (res-tart, di-strust,
# u-na-ble) are gone. Words whose base is no word a student can use left the pool (repeat, pretend, present, preserve,
# retreat); prefix, prevent and prepare stay, and the rule card says a base is not always a word by itself.
# About half of the real words are middle school words (DESIGN.md section 33). Some carry an ending from Vault Gate or
# Rune Hall as well (unexpected, unprotected, prepayment). Runes: a prefix plus a made-up base whose clip already works
# (Vault Gate and World 4 bases; the S-378 lesson), tap only (noSpeak). Env: DRY=1 (do not write), V=1, REAL / RUNES.
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
UN = ('unlock=un-lock=un+lock unfair=un-fair=un+fair unsafe=un-safe=un+safe unclear=un-clear=un+clear '
      'unseen=un-seen=un+seen unpack=un-pack=un+pack unfold=un-fold=un+fold unhappy=un-hap-py=un+happy '
      'uncommon=un-com-mon=un+common unexpected=un-ex-pect-ed=un+expect+ed unfinished=un-fin-ished=un+finish+ed '
      'unprotected=un-pro-tect-ed=un+protect+ed unlimited=un-lim-it-ed=un+limit+ed unstable=un-sta-ble=un+stable '
      'unbroken=un-bro-ken=un+broken uneven=un-e-ven=un+even').split()
RE = ('restart=re-start=re+start refill=re-fill=re+fill rewrite=re-write=re+write replay=re-play=re+play '
      'reuse=re-use=re+use repay=re-pay=re+pay return=re-turn=re+turn rejoin=re-join=re+join '
      'replace=re-place=re+place recharge=re-charge=re+charge reconnect=re-con-nect=re+connect '
      'reconsider=re-con-sid-er=re+consider reconstruct=re-con-struct=re+construct reinvent=re-in-vent=re+invent '
      'reappear=re-ap-pear=re+appear restore=re-store=re+store').split()
PRE = ('preset=pre-set=pre+set prepaid=pre-paid=pre+paid preteen=pre-teen=pre+teen precook=pre-cook=pre+cook '
       'predate=pre-date=pre+date prepay=pre-pay=pre+pay predawn=pre-dawn=pre+dawn presale=pre-sale=pre+sale '
       'prewar=pre-war=pre+war preseason=pre-sea-son=pre+season prefix=pre-fix=pre+fix prevent=pre-vent=pre+vent '
       'prepare=pre-pare=pre+pare prejudge=pre-judge=pre+judge prehistoric=pre-his-tor-ic=pre+historic '
       'prepayment=pre-pay-ment=pre+pay+ment').split()
DIS_MIS = ('dislike=dis-like=dis+like disagree=dis-a-gree=dis+agree distrust=dis-trust=dis+trust disarm=dis-arm=dis+arm '
           'disorder=dis-or-der=dis+order disconnect=dis-con-nect=dis+connect disappear=dis-ap-pear=dis+appear '
           'disrespect=dis-re-spect=dis+respect mistake=mis-take=mis+take misplace=mis-place=mis+place '
           'misspell=mis-spell=mis+spell mislead=mis-lead=mis+lead misjudge=mis-judge=mis+judge '
           'mistreat=mis-treat=mis+treat misinform=mis-in-form=mis+inform '
           'misunderstand=mis-un-der-stand=mis+understand').split()
REAL = os.environ['REAL'].split() if os.environ.get('REAL') else UN + RE + PRE + DIS_MIS
RUNES = os.environ.get('RUNES', 'unzump=un+zump unshog=un+shog unblap=un+blap '
         'reflimp=re+flimp rezock=re+zock rechib=re+chib '
         'prevump=pre+vump precraim=pre+craim preploon=pre+ploon '
         'disclug=dis+clug misplish=mis+plish disflotch=dis+flotch').split()
MIDDLE = set('uncommon unexpected unfinished unprotected unlimited unstable unbroken uneven '
             'replace recharge reconnect reconsider reconstruct reinvent reappear restore '
             'prefix prevent prepare prejudge prehistoric prepayment preseason '
             'distrust disorder disconnect disappear disrespect mislead misjudge mistreat misinform '
             'misunderstand'.split())
P = os.path.join(R, 'docs', 'word-plan.json')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w7-l3'][0]
lvdef = dict(B.LEVELS[idx])
real = [B.entry_for(B.parse_token(tok), idx, lvdef, real=True) for tok in REAL]
runes = []
for tok in RUNES:
    t = B.parse_token(tok)
    pre, base = t['morph'].split('+')
    t['syl'] = pre + '-' + base
    e = B.entry_for(t, idx, lvdef, real=False)
    e['noSpeak'] = True
    runes.append(e)
old = next(x for x in d['levels'] if x['id'] == 'w7-l3')
lv = dict(old)
lv.update(runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11}, realWords=real, runes=runes,
          map='Gilded Crypt (own map, brief Dec 23)',
          note='Prefixes un-, re-, pre-, dis- and mis-. Every word is split at the prefix. The prefix is always the first tile; a '
               'one-beat base is one tile and a longer base is split into its beats. Made-up word share 0.15; runes are a prefix plus '
               'a made-up base and tap only (noSpeak). About half of the real words are middle school words.',
          swapSets=[])  # World 7 tap choices test the word part (DESIGN section 32)
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w7-l3' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
from collections import Counter
bad = [e['w'] for e in real + runes if e.get('pattern') in ('?', 'review') or e.get('review')]
print(len(real), 'real', len(runes), 'runes', Counter(e['pattern'] for e in real), 'middle school', len(MIDDLE & {e['w'] for e in real}), 'bad', bad)
if os.environ.get('V'):
    for e in real + runes: print(e['w'], e.get('syl'), e.get('morph'), e.get('tiles'), e.get('targetTileIdx'), e['pattern'], e.get('keys'))
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
for tok in RUNES:
    t = B.parse_token(tok)
    e = next(x for x in runes if x['w'] == t['w']); base = t['morph'].split('+')[1]
    if B.rune_ok(t['w'], e.get('syl'), t['morph'], idx, lvdef, set(), realset) is None: print('RUNE FAILS', t['w'])
    if B.P.cmu_has(base) or B.zipf(base) >= 1.5 or B.blocked(base) or B.sounds_blocked(base): print('RUNE BASE IS A WORD OR UNSAFE', base)
    if B.P.cmu_has(t['w']) or B.zipf(t['w']) >= 1.5 or B.blocked(t['w']) or B.sounds_blocked(t['w']): print('RUNE IS A WORD OR UNSAFE', t['w'])
