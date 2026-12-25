"""S-453 (Claude, Dec 25): Rift Edge's own map, tower ground, waves, health, towers and start crystals, made from the Lab files
(tools/power-plan/step9w8l1/map_traced.json, waves_traced.json; tools/placement/w8l1/buildGround_w8l1.ts). Apply after S-452.
Usage: python3 s453_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; REPO = os.path.abspath(os.path.join(HERE, '../../..')); PP = f'{REPO}/tools/power-plan/step9w8l1'
M = json.load(open(f'{PP}/map_traced.json')); W = json.load(open(f'{PP}/waves_traced.json'))
def num(x): return repr(round(x, 4)).rstrip('0').rstrip('.') if isinstance(x, float) else str(x)
def pt(p): return f'[{num(p[0])}, {num(p[1])}]'
def pts(ps, per=6, ind='    '): return (',\n' + ind).join(', '.join(map(pt, ps[i:i + per])) for i in range(0, len(ps), per))
def polys(ps): return '[\n' + '\n'.join("    {\n      label: %s,\n      points: [\n        %s,\n      ],\n    }," % (json.dumps(p['label']), pts(p['points'], 6, '        ')) for p in ps) + '\n  ]'
def waves(ws, name):
    out = [f'export const {name}: WaveDef[] = [']
    for w in ws:
        out.append(f"  {{\n    hp: {num(float(w['hp']))},\n    groups: [")
        for g in w['groups']:
            assert set(g) <= {'type', 'count', 'gap', 'delay', 'path'}, g
            ps = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if g.get('delay'): ps.append(f"delay: {num(float(g['delay']))}")
            ps.append("path: 'both'" if g['path'] == 'both' else f"path: {g['path']}"); out.append('      { ' + ', '.join(ps) + ' },')
        out.append('    ],\n  },')
    return '\n'.join(out + ['];'])
assert not any(M[k] for k in ('bridgePolys', 'waterPolys', 'riverUv', 'noBuildZones')) and set(W) == {'waves', 'start', 'wavesEasy', 'balance', 'countScale', 'trapPower'}
L = 'src/data/level1.ts'; b = W['balance']
rep(R, L, "  cutscenes: W8_L1_CUTSCENES,\n};", f"""  cutscenes: W8_L1_CUTSCENES,
  // S-453: the Rift Edge map, traced from the painting (Dec 25). Two rifts and two roads with the glowing crack between them. They run
  // side by side and meet only at the camp (the Rift Anchor). The crack, the open rift and the north edge are no-build. Do not change
  // a point without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'])},
  ],
  extraPathsUv: [
{chr(10).join('    [' + chr(10) + '      ' + pts(p, 6, '      ') + ',' + chr(10) + '    ],' for p in M['extraPathsUv'])}
  ],
  riftUv: {pt(M['riftUv'])},
  extraRiftsUv: [{', '.join(map(pt, M['extraRiftsUv']))}],
  campUv: {pt(M['campUv'])},
  wardenUv: {pt(M['wardenUv'])},
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: {polys(M['noBuildPolys'])},
  bridgePolys: [],
  waterPolys: [],
  startCrystals: {W['start']},
  defenders: [...W7_LEVEL5.defenders, 'photon'],
  // World 8 opens Arc Spear, Gamma Burst, Ion Storm and Ghost Round (S-144 reward rule). The Photon Cannon has both of its own.
  lockedSpecs: {{}},
  // The Chrono Tower does two fifths of its harm here, as in World 7. Its slow is unchanged.
  trapPower: {{ chrono: {num(W['trapPower']['chrono'])} }},
  waves: W8_L1_WAVES,
  wavesByDifficulty: {{ easy: W8_L1_WAVES_EASY }},
  // S-453: health from the smart plans on the traced map (Dec 25; Expert judged with a 95% reader), and 10% more creatures on
  // Expert. Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Rift Wraiths that shots go past, and slow Void Hulks with thick plates',
}};""")
rep(R, L, "export const W8_LEVEL1: LevelConfig = {", """// S-453 (Claude, Dec 25): Rift Edge waves. path: 0 is the outside road, 1 the inside road, 'both' splits the group. The first Rift
// Wraith comes alone at the end of Wave 1, and the first Void Hulk alone at the end of Wave 2. Easy has its own list (half the
// counts). Source: tools/power-plan/step9w8l1/waves_traced.json in the director's repo. Do not change without Claude.
""" + waves(W['waves'], 'W8_L1_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W8_L1_WAVES_EASY') + "\n\nexport const W8_LEVEL1: LevelConfig = {")
rows = open(f'{REPO}/tools/placement/w8l1/buildGround_w8l1.ts').read(); body = rows[rows.index("'w8-l1': [") + len("'w8-l1': "):].rstrip().rstrip(','); assert body.startswith('[') and body.endswith(']'), body[-40:]
bg = open(f'{R}/src/data/buildGround.ts', encoding='utf8').read(); m = re.search(r"(//[^\n]*S-448[^\n]*\n(?://[^\n]*\n)*)?BUILD_GROUND\['w8-l1'\] = BUILD_GROUND\['w7-l4'\];", bg).group(0)
rep(R, 'src/data/buildGround.ts', m, "// S-453: Rift Edge (W8-L1) tower ground, made from the traced map: the rock minus the crack, the open rift and the edge (20 px grid).\nBUILD_GROUND['w8-l1'] = " + body + ";")
row = re.search(r"^  'w8-l1': '[^']+', // S-448.*$", open(f'{R}/src/game/sprites.ts', encoding='utf8').read(), re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w8-l1': '{M['backdropImage']}', // S-453")
if os.path.exists(f'{HERE}/s453_badges.py'): exec(open(f'{HERE}/s453_badges.py').read())
print('S-453 applied')
