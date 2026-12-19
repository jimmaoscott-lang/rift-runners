# S-307 (Claude, Dec 19): Hangar Nine map, tower ground, waves, health and start crystals, made from the Lab files
# (tools/power-plan/step9w6l2/map_traced.json, waves_traced.json; tools/placement/w6l2/buildGround_w6l2.ts). Apply once
# after S-306. Usage: python3 s307_patch.py ROOT
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'w6l1'))
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w6l2/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w6l2/waves_traced.json'))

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

assert not M['bridgePolys'] and not M['extraRiftsUv'][1:] and len(M['extraPathsUv']) == 1
L = 'src/data/level1.ts'
s = open(f'{R}/{L}', encoding='utf8').read()
b = W['balance']
level_new = f"""  runes: W6_L2_RUNES,
  cutscenes: W6_L2_CUTSCENES,
  // S-307: the Hangar Nine map, traced from the painting (Dec 19). Two roads come in at the two hangar doors and join
  // at the head of the runway; the runway runs south, loops round, and ends at the radar post (the Rift Anchor). The
  // three open pits are no-build for every tower ("No tower can stand in open sky"), and so is the radar post. No
  // bridges: a road trap or a Sonic Cannon may sit anywhere on the road. Do not change a point without Claude.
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
  bridgePolys: [],
  waterPolys: [],
  separateRoads: false,
  minWaves: 7,
  startCrystals: {W['start']},
  defenders: [...W6_LEVEL1.defenders, 'sonic'],
  // Drone Swarm still waits for World 7. Both Sonic Cannon specialties open with the tower (W6-L2 brief).
  lockedSpecs: {{ drone: 'a' }},
  waves: W6_L2_WAVES,
  wavesByDifficulty: {{ easy: W6_L2_WAVES_EASY }},
  // S-307: health from the smart plans on the traced map (Dec 19; Expert judged with a 95% reader). Full trap power
  // (the ground-hold check passes). Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  enemiesSummary: 'Jet Troopers and Riot Mechs, with Skyport Docks and World 5 creatures',
  trapPower: undefined,
}};"""
old_level = "  runes: W6_L2_RUNES,\n  cutscenes: W6_L2_CUTSCENES,\n};"
assert s.count(old_level) == 1
s = s.replace(old_level, level_new)
waves_block = ("// S-307 (Claude, Dec 19): Hangar Nine waves. No wave starts with the same creature as the wave before (the scout\n"
  "// question needs a fresh answer); the first Jet Trooper comes alone at the end of Wave 1 from the west door, the first\n"
  "// Riot Mech alone at the end of Wave 2 from the east door. Four creature kinds in Waves 2 to 5, so a scout report is\n"
  "// short enough to hold in mind. Easy has its own list: every count times 0.6, the lone scouts kept. Source:\n"
  "// tools/power-plan/step9w6l2/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W6_L2_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W6_L2_WAVES_EASY') + '\n\n')
anchor = "export const W6_LEVEL2: LevelConfig = {"
assert s.count(anchor) == 1
s = s.replace(anchor, waves_block + anchor)
open(f'{R}/{L}', 'w', encoding='utf8').write(s)

G = 'src/data/buildGround.ts'
rows = open(f'{REPO}/tools/placement/w6l2/buildGround_w6l2.ts').read()
body = rows[rows.index('['):].rstrip().rstrip(';').rstrip().rstrip(',')
assert body.endswith(']'), body[-40:]
rep(R, G, "// S-303: Hangar Nine (W6-L2) uses Skyport Docks' map until its own painting is wired in; it shares its ground.\nBUILD_GROUND['w6-l2'] = BUILD_GROUND['w6-l1'];",
    "// S-307: Hangar Nine (W6-L2) tower ground, made from the traced map: the whole hangar floor minus the three open pits,\n// the radar post and the six stacks of crates (998 spots on a 20 px grid).\nBUILD_GROUND['w6-l2'] = " + body + ";")

S = 'src/game/sprites.ts'
rep(R, S, "  'w6-l2': '/src/assets/images/map_w6_l1_skyport_docks_1797555230096.jpg', // S-303: Skyport Docks' map until the World batch",
    f"  'w6-l2': '{M['backdropImage']}', // S-307")
rep(R, L, "repo: do not add, drop or change a row without Claude. Until the World batch it borrows Skyport Docks' battle.",
    "repo: do not add, drop or change a row without Claude. S-307 gives it its own map, towers, waves and health.")
print('S-307 applied')
