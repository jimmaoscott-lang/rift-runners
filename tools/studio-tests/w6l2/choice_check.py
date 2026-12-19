"""W6-L2 tap choices and syllable parts: classroom-safe and sound checks (Claude, Dec 19).
Tap choices are sound buttons, so they are checked for safety and for sounding like the word, not for decoding.
Every syl: part is checked on its own against the blocked list (a part is heard alone).
Run: python3 -I tools/studio-tests/w6l2/choice_check.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'word_plan'))
import w6l2_list as L
import word_check as W
from check_decodable import blocked, sounds_blocked

real, runes = L.rows()
flags = []
for e in real + runes:
    w = e['w']
    for o in e['options']:
        if blocked(o) or (o not in W.REAL_OK and sounds_blocked(o)):
            flags.append((w, o, 'choice on or sounds like the blocked list'))
        if W.same_sound(w, o) or W.cmu_same(w, o):
            flags.append((w, o, 'choice sounds the same as the word'))
        if W.pin_pen(w, o):
            flags.append((w, o, 'pin/pen'))
        if W.cot_caught(w, o):
            flags.append((w, o, 'cot/caught'))
    ipa_w = L.WORDS[w][3] if w in L.WORDS else L.RUNES[w][1]
    for o in e['options']:
        ipa_o = L.CHOICE_IPA.get(o) or L.RUNE_CHOICE_IPA[o]
        if ipa_o.replace('ˈ', '') == ipa_w.replace('ˈ', ''):
            flags.append((w, o, 'choice IPA equals the word'))
# Reviewed by Claude (Dec 19): six (the number, the first part of sixty) only looks like a blocked word on paper.
REVIEWED = {'six'}
for t in L.syl_parts(real, runes):
    if t not in REVIEWED and (blocked(t) or sounds_blocked(t)):
        flags.append(('syl', t, 'part on or sounds like the blocked list'))
for line in [L.WORDS[w][2] for w in L.WORDS]:
    for x in line.replace(';', ' ').replace(',', ' ').replace('.', ' ').replace("'", ' ').split():
        if blocked(x.lower()):
            flags.append(('meaning', x, 'blocked word in a meaning'))
for w, o, m in flags:
    print(f'  {w} {o}: {m}')
print(len(flags), 'flags;', sum(len(e['options']) for e in real + runes), 'choices,', len(L.syl_parts(real, runes)), 'parts')
