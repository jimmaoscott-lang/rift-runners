# S-145: writes The Silver Crown's waves (waves_v2.json, the brief's draft) and health into a scratch copy's level1.ts,
# and pins Stormspire Keep's waves so it keeps what it plays now. Usage: python3 -I patch_s145.py ROOT HEALTH_JSON_OR_DEFAULT
import sys, json, os
root = sys.argv[1]
H = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {"easy": 0.235, "normal": 0.41, "hard": 0.27, "expert": 0.275}
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'waves_v2.json')))['waves']
def num(x):
    s = repr(float(x));  return s[:-2] if s.endswith('.0') else s
def grp(g):
    parts = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(g['gap'])}"]
    if 'delay' in g: parts.append(f"delay: {num(g['delay'])}")
    return '      { ' + ', '.join(parts) + ' },'
lines = ['  // S-145 (Claude, Dec 10, 2026): The Silver Crown waves. Fliers are about half of the creature health from Wave 3;',
         '  // Wave 2 ends with one Storm Hawk scout, Wave 3 with one Ice Gargoyle, Wave 7 with a flock of 10 Storm Hawks.',
         '  waves: [']
for w in W:
    lines.append(f"    {{ hp: {num(w['hp'])}, groups: [")
    lines += [grp(g) for g in w['groups']]
    lines.append('    ] },')
lines.append('  ],')
fmt = lambda v: f"{v:.3f}".rstrip('0').rstrip('.') if v != int(v) else str(v)
lines.append('  // S-145: health set on the robot so a first try plays about as hard as Mistveil Gorge, a little under it.')
lines.append(f"  balance: {{ easy: {fmt(H['easy'])}, normal: {fmt(H['normal'])}, hard: {fmt(H['hard'])}, expert: {fmt(H['expert'])} }},")
new5 = '\n'.join(lines) + '\n'
p = root + '/src/data/level1.ts'; s = open(p).read()
old5 = """  // S-137: W3-L5 and W3-L6 copy W3-L4, so they keep the waves and balance they had before Mistveil Gorge got its own.
  waves: W3_LEVEL3.waves,
  // Fix round 4 (Dec 8, 2026): own balance after the Rail cut and the kill cap.
  balance: { easy: 0.224, normal: 0.317, hard: 0.186, expert: 0.228 },
"""
assert s.count(old5) == 1; s = s.replace(old5, new5)
old6 = """  // Fix round 4 (Dec 8, 2026): own balance after the Rail cut and the kill cap.
  balance: { easy: 0.177, normal: 0.329, hard: 0.213, expert: 0.228 },
  id: 'w3-l6',"""
new6 = """  // S-145: W3-L6 copies W3-L5, so it pins the waves it has played since S-137 until its own level brief.
  waves: W3_LEVEL3.waves,
  // Fix round 4 (Dec 8, 2026): own balance after the Rail cut and the kill cap.
  balance: { easy: 0.177, normal: 0.329, hard: 0.213, expert: 0.228 },
  id: 'w3-l6',"""
assert s.count(old6) == 1; s = s.replace(old6, new6)
open(p, 'w').write(s); print('ok', H)
