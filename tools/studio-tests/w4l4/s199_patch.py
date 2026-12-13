# S-199 (Claude, Dec 13): Barnacle Wreck's own waves and draft health, from the brief's waves_draft.json.
# Usage: python3 -I s199_patch.py ROOT [easy normal hard expert]   (after S-198; health overrides the file)
import json, os, sys
ROOT = sys.argv[1]
RR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d = json.load(open(os.path.join(RR, 'tools/power-plan/step8w4l4/waves_draft.json')))
def num(x):
    return ('%g' % x)
def path(p):
    return "'both'" if p == 'both' else str(p)
lines = []
for w in d['waves']:
    lines.append("  { hp: %s, label: '%s', groups: [" % (num(w['hp']), w['label']))
    for g in w['groups']:
        parts = ["type: '%s'" % g['type'], 'count: %d' % g['count'], 'gap: %s' % num(g['gap'])]
        if 'delay' in g:
            parts.append('delay: %s' % num(g['delay']))
        parts.append('path: %s' % path(g['path']))
        lines.append('      { ' + ', '.join(parts) + ' },')
    lines.append('  ] },')
b = d['balance']
if len(sys.argv) > 2:
    b = dict(zip(['easy', 'normal', 'hard', 'expert'], map(float, sys.argv[2:6])))
block = """

// S-199 (Dec 13, 2026, Claude): Barnacle Wreck's own waves and health. DRAFT: set on the brief's sketched roads with
// the Lab's winning plans; Claude sets final health on the traced roads and the traced ground at stage 6. Both rifts
// from Wave 1: every group alternates rifts. New creatures come alone first (a Barnacle Brute at the end of Wave 1, a
// Jelly Drifter at the end of Wave 2, a Mist Stalker at the end of Wave 3). Labels are for the Balance Lab. Do not
// change without Claude.
W4_LEVEL4.startCrystals = 580;
W4_LEVEL4.waves = [
""" + "\n".join(lines) + """
];
W4_LEVEL4.wavesByDifficulty = undefined;
W4_LEVEL4.countScale = undefined;
W4_LEVEL4.balance = { easy: %s, normal: %s, hard: %s, expert: %s };""" % (num(b['easy']), num(b['normal']), num(b['hard']), num(b['expert']))
p = os.path.join(ROOT, 'src/data/level1.ts')
s = open(p, encoding='utf-8').read()
old = """  cutscenes: W4_L4_CUTSCENES,
};"""
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, old + block))
print('patched')
