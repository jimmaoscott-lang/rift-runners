"""S-387 (Claude, Dec 23): Rune Hall's own map, tower ground, waves, health, towers and start crystals, made from the Lab
files (tools/power-plan/step9w7l2/map_traced.json, waves_traced.json; tools/placement/w7l2/buildGround_w7l2.ts). Apply
once after S-386. Usage: python3 -I s387_patch.py ROOT"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w7l2/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w7l2/waves_traced.json'))

def num(x):
    return repr(round(x, 4)).rstrip('0').rstrip('.') if isinstance(x, float) else str(x)

def pts(points, per=6, ind='      '):
    items = [f'[{num(a)}, {num(b)}]' for a, b in points]
    lines = [', '.join(items[i:i + per]) for i in range(0, len(items), per)]
    return (',\n' + ind).join(lines)

def polys(ps):
    out = []
    for p in ps:
        out.append("    {\n      label: %s,\n      points: [\n        %s,\n      ],\n    }," % (json.dumps(p['label']), pts(p['points'], 6, '        ')))
    return '[\n' + '\n'.join(out) + '\n  ]'

def waves(ws, name):
    out = [f'export const {name}: WaveDef[] = [']
    for w in ws:
        out.append(f"  {{\n    hp: {num(float(w['hp']))},\n    groups: [")
        for g in w['groups']:
            assert set(g) <= {'type', 'count', 'gap', 'delay', 'path'}, g
            parts = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if g.get('delay'): parts.append(f"delay: {num(float(g['delay']))}")
            path = g.get('path', 'both')
            parts.append(f"path: '{path}'" if isinstance(path, str) else f'path: {path}')
            out.append('      { ' + ', '.join(parts) + ' },')
        out.append('    ],\n  },')
    out.append('];')
    return '\n'.join(out)

assert not M['bridgePolys'] and len(M['extraRiftsUv']) == 1 and len(M['extraPathsUv']) == 1
L = 'src/data/level1.ts'
b = W['balance']
rep(R, L, "  cutscenes: W7_L2_CUTSCENES,\n};", f"""  cutscenes: W7_L2_CUTSCENES,
  // S-387: the Rune Hall map, traced from the painting (Dec 22). Two rifts: the west door (riftUv) and the north door
  // (extraRiftsUv). The west road (pathUv) and the north road (extraPathsUv) cross once near the north door, go their own
  // ways, join, and run one last road to the lighthouse (the Rift Anchor). The sunken floor, the seven rune stones, the
  // wall, both doors, the torches, the crates and the lighthouse are no-build. No bridges. A road
  // trap just beside the crossing, on the west road, works on both roads (its dead center counts as too close to the north
  // rift). Do not change a point without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'], 6, '    ')},
  ],
  extraPathsUv: [
    [
      {pts(M['extraPathsUv'][0], 6, '      ')},
    ],
  ],
  riftUv: [{num(M['riftUv'][0])}, {num(M['riftUv'][1])}],
  extraRiftsUv: [[{num(M['extraRiftsUv'][0][0])}, {num(M['extraRiftsUv'][0][1])}]],
  campUv: [{num(M['campUv'][0])}, {num(M['campUv'][1])}],
  wardenUv: [{num(M['wardenUv'][0])}, {num(M['wardenUv'][1])}],
  noBuildPolys: {polys(M['noBuildPolys'])},
  startCrystals: {W['start']},
  defenders: [...W7_LEVEL1.defenders, 'arclance'],
  // The Arc Lance's first specialty, Arc Spear, opens in World 8 (S-144 reward rule).
  lockedSpecs: {{ arclance: 'a' }},
  waves: W7_L2_WAVES,
  wavesByDifficulty: {{ easy: W7_L2_WAVES_EASY }},
  // S-387: health from the smart plans on the traced map (Dec 22; Expert judged with a 95% reader), and 10% more creatures
  // on Expert as at Vault Gate (Mr. Scott's rule for World 7). Full trap power. Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Rune Golems and hidden Glyph Wisps',
}};""")
rep(R, L, "export const W7_LEVEL2: LevelConfig = {",
  "// S-387 (Claude, Dec 23): Rune Hall waves. path 0 is the west door, path 1 the north door, 'both' sends a group in through\n"
  "// the two doors in turn. The first Rune Golem comes alone at the end of Wave 1 from the west, the first Glyph Wisps alone\n"
  "// at the end of Wave 2 from the north. Easy has its own list: about 0.6 of the counts, the first ones kept. Source:\n"
  "// tools/power-plan/step9w7l2/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W7_L2_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W7_L2_WAVES_EASY') + "\n\nexport const W7_LEVEL2: LevelConfig = {")

rows = open(f'{REPO}/tools/placement/w7l2/buildGround_w7l2.ts').read()
body = rows[rows.index("'w7-l2': [") + len("'w7-l2': "):].rstrip().rstrip(',')
assert body.startswith('[') and body.endswith(']'), body[-40:]
rep(R, 'src/data/buildGround.ts', "// S-382: Rune Hall (W7-L2) stands in on Vault Gate's map until the World batch, so it shares that ground.\nBUILD_GROUND['w7-l2'] = BUILD_GROUND['w7-l1'];",
    "// S-387: Rune Hall (W7-L2) tower ground, made from the traced map: the stone floor minus the wall, the doors, the sunken\n// floor, the seven rune stones, the torches, the crates and the lighthouse (20 px grid).\nBUILD_GROUND['w7-l2'] = " + body + ";")
rep(R, 'src/game/sprites.ts', "  'w7-l2': '/src/assets/images/map_w7_l1_vault_gate_1797957830090.jpg', // S-382: stand-in until the World batch",
    f"  'w7-l2': '{M['backdropImage']}', // S-387")
print('S-387 applied')
