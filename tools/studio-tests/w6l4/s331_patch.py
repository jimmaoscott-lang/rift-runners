# S-331 (Claude, Dec 20): Storm Gantry map, tower ground, waves, health and start crystals, made from the Lab files
# (tools/power-plan/step9w6l4/map_traced.json, waves_traced.json; tools/placement/w6l4/buildGround_w6l4.ts). Apply once
# after S-330. Usage: python3 s317_patch.py ROOT
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w6l4/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w6l4/waves_traced.json'))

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
level_new = f"""  cutscenes: W6_L4_CUTSCENES,
  // S-331: the Storm Gantry map, traced from the painting (Dec 20). Two roads come in from the two rifts on the north
  // edge, run down the west and east legs and cross the one cross beam in opposite directions, then go down the far
  // legs and join at the foot; one road runs south, east, south and back west to the storm rod (the Rift Anchor). The
  // three broken corners are open sky, no-build for every tower ("No tower can stand in open sky"), and so is the storm
  // rod. No bridges: a road trap may sit anywhere on the road. Do not change a point without Claude.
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
  defenders: [...W6_LEVEL3.defenders, 'missile'],
  // Drone Swarm still waits for World 7. Both Missile Silo specialties open with the tower (W6-L4 brief).
  lockedSpecs: {{ drone: 'a' }},
  waves: W6_L4_WAVES,
  wavesByDifficulty: {{ easy: W6_L4_WAVES_EASY }},
  // S-331: health from the smart plans on the traced map (Dec 20; Expert judged with a 95% reader). Full trap power.
  // Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  enemiesSummary: 'Airships and Hornet Drones, with Cloud Deck and Hangar Nine machines',
  trapPower: undefined,
}};"""
old_level = "  cutscenes: W6_L4_CUTSCENES,\n};"
assert s.count(old_level) == 1
s = s.replace(old_level, level_new)
waves_block = ("// S-331 (Claude, Dec 20): Storm Gantry waves. No wave starts with the same creature as the wave before (the scout\n"
  "// question needs a fresh answer); the first Hornet Drone comes alone at the end of Wave 1 from rift A, the first\n"
  "// Airship alone at the end of Wave 2 from rift B. Only World 6 machines. Four creature kinds in Waves 2 to 5, so a\n"
  "// scout report is short enough to hold in mind. Easy has its own list: every count times 0.6, the lone scouts kept.\n"
  "// Source: tools/power-plan/step9w6l4/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W6_L4_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W6_L4_WAVES_EASY') + '\n\n')
anchor = "export const W6_LEVEL4: LevelConfig = {"
assert s.count(anchor) == 1
s = s.replace(anchor, waves_block + anchor)
open(f'{R}/{L}', 'w', encoding='utf8').write(s)

G = 'src/data/buildGround.ts'
rows = open(f'{REPO}/tools/placement/w6l4/buildGround_w6l4.ts').read()
body = rows[rows.index('['):].rstrip().rstrip(';').rstrip().rstrip(',')
assert body.endswith(']'), body[-40:]
rep(R, G, "// S-327: Storm Gantry (W6-L4) uses Cloud Deck's map until its own painting is wired in (S-331); it shares its ground.\nBUILD_GROUND['w6-l4'] = BUILD_GROUND['w6-l3'];",
    "// S-331: Storm Gantry (W6-L4) tower ground, made from the traced map: the whole deck minus the three open sky\n// corners, the storm rod and the ten prop spots (1,363 spots on a 20 px grid).\nBUILD_GROUND['w6-l4'] = " + body + ";")

S = 'src/game/sprites.ts'
rep(R, S, "  'w6-l4': '/src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg', // S-327: Cloud Deck's map until the World batch",
    f"  'w6-l4': '{M['backdropImage']}', // S-331")
# The Anchor badge goes above the crystal: the storm rod sits low on the map.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "this.level.id === 'w6-l2' || this.level.id === 'w6-l3' ? this.campPos.y - 66",
    "this.level.id === 'w6-l2' || this.level.id === 'w6-l3' || this.level.id === 'w6-l4' ? this.campPos.y - 66")
rep(R, E, "    // S-317: Cloud Deck's beacon sits low too, so its badge goes above the crystal from the start (as S-300 and S-311).",
    "    // S-317: Cloud Deck's beacon sits low too, so its badge goes above the crystal from the start (as S-300 and S-311).\n    // S-331: and Storm Gantry's storm rod.")
print('S-331 applied')
