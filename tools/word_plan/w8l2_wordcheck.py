# w8l2_wordcheck.py: runs tools/studio-tests/word_check.py's planned-level check (decodability, classroom-safe words,
# tiles, runes, swap sets) on W8-L2 straight from docs/word-plan.json, without rebuilding the word plan.
# It also runs every real word through the sentence checker's word test (tools/word_plan/check_passages.py check_word:
# in the dictionary, common enough, spelling matches the sound), because pool words are read in battle orders and phrases.
# Usage (repo root): python3 -I tools/word_plan/w8l2_wordcheck.py [EXTRA_WORDS.txt]
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'studio-tests'))
import word_check as wc
from check_decodable import blocked, sounds_blocked
d = json.load(open(os.path.join(R, 'docs', 'word-plan.json')))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan'))
from levels import BASE
taught, flags, all_real = set(BASE) | set(d['base']), [], {}
heart_by_world = {int(k): {x.lower() for x in v} for k, v in (d.get('heart') or {}).items()} if isinstance(d.get('heart'), dict) else {}
for lv in d['levels']:
    for e in lv['realWords']: all_real.setdefault(e['w'], lv['id'])
add = lambda lid, w, msg, kind: flags.append((lid, w, msg, kind))
for lv in d['levels']:
    tb = set(taught)
    lv = dict(lv); lv['vowels'] = lv.get('locks') or lv.get('vowels') or []
    taught |= set(lv['vowels']) | set(lv.get('teaches', []))
    if lv['id'] == 'w8-l2': taught |= {'roots', 'phrase', 'ph'}
    if lv['id'] == 'w8-l2':
        wc.check_plan_level(lv['id'], lv, set(taught), tb, heart_by_world, all_real, add)
        print('W8-L2:', len(lv['realWords']), 'words,', len(lv['runes']), 'runes,', len(lv.get('swapSets', [])), 'swap sets')
        break
if len(sys.argv) > 1:
    for w in open(sys.argv[1]).read().split():
        if blocked(w) or sounds_blocked(w): flags.append(('extra', w, 'on or sounds like the blocked list', 'SAFE'))
import check_passages as C
t8, world = C.taught_at('w8-l2'); hw = C.hearts(d, world)
for e in next(x for x in d['levels'] if x['id'] == 'w8-l2')['realWords']:
    r = C.check_word(e['w'], t8, world, hw)
    if r: flags.append(('w8-l2', e['w'], r, 'sentence checker'))
print(len(flags), 'flags'); [print(f) for f in flags]
