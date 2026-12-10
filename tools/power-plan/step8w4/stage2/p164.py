# S-164 (stage 2, Dec 10): Saltglass Shore's own waves (seven, labeled, each group from its rift) and draft health,
# from the W4-L1 brief (tools/power-plan/step8w4/waves_final.json), and the World 4 start of 580 crystals.
# Placed after the level entry, so it does not touch the map lines S-162 changes. Usage: python3 -I p164.py STUDIO_ROOT
import json, os, sys
R = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
w = json.load(open(os.path.join(HERE, '..', 'waves_final.json')))
def grp(g):
    parts = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {g['gap']}"]
    if 'delay' in g: parts.append(f"delay: {g['delay']}")
    p = g.get('path', 0)
    parts.append("path: 'both'" if p == 'both' else f"path: {p}")
    return '      { ' + ', '.join(parts) + ' },'
lines = []
for i, wave in enumerate(w['waves'], 1):
    lines.append(f"  {{ hp: {wave['hp']}, label: '{wave['label']}', groups: [")
    lines += [grp(g) for g in wave['groups']]
    lines.append('  ] },')
b = dict(w['balance'])
# Stage 2 rebase (Dec 10): on the Lab after bc558cd, Expert at 0.265 scored 0.46 against the 0.79 target; 0.25 scores 0.84.
b['expert'] = 0.25
block = ("\n// S-164 (Dec 10, 2026, Claude): Saltglass Shore's own waves and health. DRAFT: set on the brief's sketched roads\n"
         "// (2 Lab seeds; Expert 0.25 after the Studio's Dec 10 Lab fix); Claude sets final health on AI Studio's traced roads at stage 6. Wave 1 comes from the west rift\n"
         "// only, Wave 2 from the new rift only, then both (each group alternates rifts). Labels are for the Balance Lab.\n"
         "// Do not change without Claude.\n"
         "W4_LEVEL1.startCrystals = 580;\n"
         "W4_LEVEL1.waves = [\n" + '\n'.join(lines) + "\n];\n"
         "W4_LEVEL1.wavesByDifficulty = undefined;\n"
         "W4_LEVEL1.countScale = undefined;\n"
         f"W4_LEVEL1.balance = {{ easy: {b['easy']}, normal: {b['normal']}, hard: {b['hard']}, expert: {b['expert']} }};\n")
p = f'{R}/src/data/level1.ts'; t = open(p, encoding='utf-8').read()
a = "  realWords: W4_L1_REAL_WORDS,\n  runes: W4_L1_RUNES,\n  cutscenes: W4_L1_CUTSCENES,\n};\n"
assert t.count(a) == 1
t = t.replace(a, a + block); open(p, 'w', encoding='utf-8').write(t)
print('S-164 applied')
