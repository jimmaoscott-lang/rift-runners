# w8l5_wordcheck.py: runs tools/studio-tests/word_check.py's planned-level check (decodability, classroom-safe words,
# tiles, runes, swap sets) on W8-L5 straight from docs/word-plan.json, without rebuilding the word plan.
# It also runs every real word through the sentence checker's word test (tools/word_plan/check_passages.py check_word:
# in the dictionary, common enough, spelling matches the sound), because pool words are read in battle orders and passages.
# New on this level (Claude, Dec 27): a taught World 8 part on a word the pronouncing dictionary does not list
# (autofocus, biofuel) passes when the rest of the word passes the same test (focus, fuel). It is the W7-L3 prefix rule of
# check_passages.py (reglow, unglowing) carried to the World 8 parts. Each word that passes this way is printed.
# It also checks every tile of the level against the classroom-safe list.
# Usage (repo root): python3 -I tools/word_plan/w8l5_wordcheck.py [EXTRA_WORDS.txt]
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'studio-tests'))
import word_check as wc
from check_decodable import blocked, sounds_blocked
d = json.load(open(os.path.join(R, 'docs', 'word-plan.json')))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan'))
from levels import BASE
LID = 'w8-boss'
PARTS = 'con com in im ex sub inter trans tele auto photo micro bio geo'.split()
taught, flags, all_real = set(BASE) | set(d['base']), [], {}
heart_by_world = {int(k): {x.lower() for x in v} for k, v in (d.get('heart') or {}).items()} if isinstance(d.get('heart'), dict) else {}
for lv in d['levels']:
    for e in lv['realWords']: all_real.setdefault(e['w'], lv['id'])
add = lambda lid, w, msg, kind: flags.append((lid, w, msg, kind))
for lv in d['levels']:
    tb = set(taught)
    lv = dict(lv); lv['vowels'] = lv.get('locks') or lv.get('vowels') or []
    taught |= set(lv['vowels']) | set(lv.get('teaches', []))
    if lv['id'] == LID:
        taught |= {'roots', 'phrase', 'ph'}
        wc.check_plan_level(lv['id'], lv, set(taught), tb, heart_by_world, all_real, add)
        print('W8-L5:', len(lv['realWords']), 'words,', len(lv['runes']), 'runes,', len(lv.get('swapSets', [])), 'swap sets')
        for e in lv['realWords'] + lv['runes']:
            for t in e['tiles']:
                if blocked(t) or sounds_blocked(t): flags.append((LID, e['w'], 'tile %s is on or sounds like the blocked list' % t, 'SAFE'))
        break
if len(sys.argv) > 1:
    for w in open(sys.argv[1]).read().split():
        if blocked(w) or sounds_blocked(w): flags.append(('extra', w, 'on or sounds like the blocked list', 'SAFE'))
import check_passages as C
t8, world = C.taught_at(LID); hw = C.hearts(d, world)
by_part = []
for e in next(x for x in d['levels'] if x['id'] == LID)['realWords']:
    w = e['w']; r = C.check_word(w, t8, world, hw)
    if r and not C.P.cmu_has(w):
        p = e.get('prefix') or e.get('part')
        if p in PARTS and w.startswith(p) and len(w) - len(p) >= 3 and C.check_word(w[len(p):], t8, world, hw) is None:
            by_part.append('%s (%s + %s)' % (w, p, w[len(p):])); r = None
    if r: flags.append((LID, w, r, 'sentence checker'))
print('not in the pronouncing dictionary, passed as a taught part plus a word that passes:', ', '.join(by_part) or 'none')
print(len(flags), 'flags'); [print(f) for f in flags]
