# S-170 (Claude, Dec 11): The Mirror Shoals' own waves and draft health, from the brief's waves_final.json.
# Usage: python3 -I s170_patch.py ROOT   (after S-169)
import json, os, sys
ROOT = sys.argv[1]
RR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d = json.load(open(os.path.join(RR, 'tools/power-plan/step8w4l2/waves_final.json')))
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
block = """

// S-170 (Dec 11, 2026, Claude): The Mirror Shoals' own waves and health. DRAFT: set on the brief's sketched roads
// (2 Lab seeds), between the robot and the Test Plans; Claude sets final health on AI Studio's traced roads at stage 6.
// Both rifts from Wave 1 (Mr. Scott, Dec 11): every group alternates rifts. New creatures come alone first (a Mirror
// Crab at the end of Wave 1, a Deep Lurker at the end of Wave 2). Labels are for the Balance Lab.
// Do not change without Claude.
W4_LEVEL2.startCrystals = 580;
W4_LEVEL2.waves = [
""" + "\n".join(lines) + """
];
W4_LEVEL2.wavesByDifficulty = undefined;
W4_LEVEL2.countScale = undefined;
W4_LEVEL2.balance = { easy: %s, normal: %s, hard: %s, expert: %s };""" % (num(b['easy']), num(b['normal']), num(b['hard']), num(b['expert']))
p = os.path.join(ROOT, 'src/data/level1.ts')
s = open(p, encoding='utf-8').read()
old = """  cutscenes: W4_L2_CUTSCENES,
};"""
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, old + block))
print('patched')
