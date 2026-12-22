"""S-374 (Claude, Dec 22): Vault Gate's own map, tower ground, waves, health, towers and start crystals, made from the Lab
files (tools/power-plan/step9w7l1/map_traced.json, waves_traced.json; tools/placement/w7l1/buildGround_w7l1.ts). Apply
once after S-373. Usage: python3 -I s374_patch.py ROOT"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w7l1/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w7l1/waves_traced.json'))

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

assert not M['bridgePolys'] and not M['extraRiftsUv'] and len(M['extraPathsUv']) == 1
L = 'src/data/level1.ts'
b = W['balance']
rep(R, L, "  cutscenes: W7_L1_CUTSCENES,\n};", f"""  cutscenes: W7_L1_CUTSCENES,
  // S-374: the Vault Gate map, traced from the painting (Dec 22). One rift in the vault gate; the road splits at the fork,
  // goes round the flooded court on the west and the east, joins again south of it, and winds to the lighthouse (the Rift
  // Anchor). Creatures take the west road (pathUv) and the east road (extraPathsUv) in turn. The pools, the wall, the gate,
  // the lighthouse and the props are no-build. No bridges: a road trap may sit anywhere on the road. Do not change a point
  // without Claude.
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
  extraRiftsUv: [],
  campUv: [{num(M['campUv'][0])}, {num(M['campUv'][1])}],
  wardenUv: [{num(M['wardenUv'][0])}, {num(M['wardenUv'][1])}],
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: {polys(M['noBuildPolys'])},
  bridgePolys: [],
  waterPolys: [],
  separateRoads: false,
  minWaves: 7,
  startCrystals: {W['start']},
  defenders: [...W6_LEVEL5.defenders, 'chrono'],
  // World 7 opens Drone Swarm (S-144 reward rule). Both Chrono Tower specialties open with the tower (W7-L1 brief).
  lockedSpecs: {{}},
  waves: W7_L1_WAVES,
  wavesByDifficulty: {{ easy: W7_L1_WAVES_EASY }},
  // S-374: health from the smart plans on the traced map (Dec 22; Expert judged with a 95% reader). Full trap power.
  // Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  enemiesSummary: 'Vault Guardians of stone and the Tomb Swarm, with World 6 machines',
  trapPower: undefined,
}};""")
rep(R, L, "export const W7_LEVEL1: LevelConfig = {",
  "// S-374 (Claude, Dec 22): Vault Gate waves. path 'both' sends a group down the west and the east road in turn. The first\n"
  "// Vault Guardian comes alone at the end of Wave 1 on the west road, the first Tomb Swarm alone at the end of Wave 2 on the\n"
  "// east road. Easy has its own list: about 0.6 of the counts, the first ones kept. Source:\n"
  "// tools/power-plan/step9w7l1/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W7_L1_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W7_L1_WAVES_EASY') + "\n\nexport const W7_LEVEL1: LevelConfig = {")

rows = open(f'{REPO}/tools/placement/w7l1/buildGround_w7l1.ts').read()
body = rows[rows.index("'w7-l1': [") + len("'w7-l1': "):].rstrip().rstrip(',')
assert body.startswith('[') and body.endswith(']'), body[-40:]
rep(R, 'src/data/buildGround.ts', "// S-369: Vault Gate (W7-L1) stands in on Storm Gantry's map until the World batch, so it shares that ground.\nBUILD_GROUND['w7-l1'] = BUILD_GROUND['w6-l4'];",
    "// S-374: Vault Gate (W7-L1) tower ground, made from the traced map: the stone floor minus the wall, the gate, all water,\n// the lighthouse and the props (20 px grid).\nBUILD_GROUND['w7-l1'] = " + body + ";")
rep(R, 'src/game/sprites.ts', "  'w7-l1': '/src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg', // S-369: stand-in until the World batch",
    f"  'w7-l1': '{M['backdropImage']}', // S-374")
print('S-374 applied')
