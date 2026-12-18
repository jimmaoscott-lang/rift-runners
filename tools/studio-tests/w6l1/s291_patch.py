# S-291 (Claude, Dec 18): Skyport Docks map, tower ground, waves, health and start crystals, made from the Lab files
# (tools/power-plan/step9w6l1/map_traced.json, waves_traced.json; tools/placement/w6l1/buildGround_w6l1.ts). Apply once
# after S-290. Usage: python3 s291_patch.py ROOT
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from rep import rep
R = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w6l1/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w6l1/waves_traced.json'))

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
            path = g.get('path', 'both')
            parts = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if 'delay' in g: parts.append(f"delay: {num(float(g['delay']))}")
            parts.append(f"path: {json.dumps(path) if isinstance(path, str) else path}".replace('"', "'"))
            out.append('      { ' + ', '.join(parts) + ' },')
        out.append('    ],\n  },')
    out.append('];')
    return '\n'.join(out)

L = 'src/data/level1.ts'
s = open(f'{R}/{L}', encoding='utf8').read()
assert 'WaveDef' in s
b = W['balance']
level_new = f"""  runes: W6_L1_RUNES,
  cutscenes: W6_L1_CUTSCENES,
  // S-291: the Skyport Docks map, traced from the painting (Dec 18). Two roads cross open sky on rope bridges to the
  // hub, where they join; one road runs south to the lighthouse (the Rift Anchor). Open sky is no-build for every
  // tower; the three bridges take no road trap or Golem. Do not change a point without Claude.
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
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: {polys(M['noBuildPolys'])},
  bridgePolys: {polys(M['bridgePolys'])},
  waterPolys: [],
  separateRoads: false,
  minWaves: 7,
  startCrystals: {W['start']},
  defenders: [...W5_LEVEL5.defenders, 'drone'],
  // World 6 opens Deep Freeze, Swarm Rockets, Rainbow Prism and Plasma Storm (S-144 reward rule); Drone Swarm waits for World 7.
  lockedSpecs: {{ drone: 'a' }},
  waves: W6_L1_WAVES,
  wavesByDifficulty: {{ easy: W6_L1_WAVES_EASY }},
  // S-291: health from the smart plans on the traced map with the S-284 Shock Trap (Dec 18; Expert judged with a 95%
  // reader). Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  enemiesSummary: 'Sky Gliders and Hover Bots, with World 5 creatures',
  trapPower: undefined,
}};"""
old_level = "  runes: W6_L1_RUNES,\n  cutscenes: W6_L1_CUTSCENES,\n  trapPower: undefined,\n};"
assert s.count(old_level) == 1
s = s.replace(old_level, level_new)
waves_block = ("// S-291 (Claude, Dec 18): Skyport Docks waves. Each wave starts with a different creature (the scout question needs\n"
  "// a fresh answer); the first Sky Glider comes alone at the end of Wave 1 from the west rift, the first Hover Bot alone\n"
  "// at the end of Wave 2 from the east rift. Easy has its own list: every count times 0.6, the lone scouts kept. Source:\n"
  "// tools/power-plan/step9w6l1/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W6_L1_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W6_L1_WAVES_EASY') + '\n\n')
anchor = "export const W6_LEVEL1: LevelConfig = {"
assert s.count(anchor) == 1
s = s.replace(anchor, waves_block + anchor)
open(f'{R}/{L}', 'w', encoding='utf8').write(s)

rep(R, L, "without Claude. Until the World sitting it borrows Charger Ridge's map, towers, waves and health (stand-in, like\n// S-233). Road traps", "without Claude. S-291 gives it its own map, towers, waves and health. Road traps")

G = 'src/data/buildGround.ts'
rows = open(f'{REPO}/tools/placement/w6l1/buildGround_w6l1.ts').read()
body = rows[rows.index('['):].rstrip().rstrip(',')
rep(R, G, "// S-287: Skyport Docks (W6-L1) uses Charger Ridge's map until its own painting is wired in; it shares its ground.\nBUILD_GROUND['w6-l1'] = BUILD_GROUND['w5-l4'];",
    "// S-291: Skyport Docks (W6-L1) tower ground, made from the traced map: the four dock tops, minus crates, rope and the\n// lighthouse (131 spots on a 20 px grid).\nBUILD_GROUND['w6-l1'] = " + body + ";")

S = 'src/game/sprites.ts'
rep(R, S, "  'w6-l1': '', // S-287: set just below this list", f"  'w6-l1': '{M['backdropImage']}', // S-291")
rep(R, S, "// S-287: stand-in until the World sitting wires the Skyport Docks painting: the level shows Charger Ridge's map.\nMAP_URLS['w6-l1'] = MAP_URLS['w5-l4'];\n\n", "")
print('S-291 applied')
