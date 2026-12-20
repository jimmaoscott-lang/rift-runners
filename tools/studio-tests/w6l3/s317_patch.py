# S-317 (Claude, Dec 20): Cloud Deck map, tower ground, waves, health and start crystals, made from the Lab files
# (tools/power-plan/step9w6l3/map_traced.json, waves_traced.json; tools/placement/w6l3/buildGround_w6l3.ts). Apply once
# after S-316. Usage: python3 s317_patch.py ROOT
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w6l3/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w6l3/waves_traced.json'))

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
level_new = f"""  runes: W6_L3_RUNES,
  cutscenes: W6_L3_CUTSCENES,
  // S-317: the Cloud Deck map, traced from the painting (Dec 20). Two roads come in from the two rifts on the west edge
  // and run round the open well on opposite sides (road A over the top, road B along the bottom); they join south-east
  // of the well, and one road loops east, south and back west to the beacon (the Rift Anchor). The
  // well and the two broken corners are open sky, no-build for every tower ("No tower can stand in open sky"), and so is
  // the beacon. No bridges: a road trap may sit anywhere on the road. Do not change a point without Claude.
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
  defenders: [...W6_LEVEL2.defenders, 'radar'],
  // Drone Swarm still waits for World 7. Both Radar Tower specialties open with the tower (W6-L3 brief).
  lockedSpecs: {{ drone: 'a' }},
  waves: W6_L3_WAVES,
  wavesByDifficulty: {{ easy: W6_L3_WAVES_EASY }},
  // S-317: health from the smart plans on the traced map (Dec 20; Expert judged with a 95% reader). Full trap power
  // (the ground-hold check passes). Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  enemiesSummary: 'Cloud Rays and Storm Mechs, with Hangar Nine and Skyport Docks machines',
  trapPower: undefined,
}};"""
old_level = "  runes: W6_L3_RUNES,\n  cutscenes: W6_L3_CUTSCENES,\n};"
assert s.count(old_level) == 1
s = s.replace(old_level, level_new)
waves_block = ("// S-317 (Claude, Dec 20): Cloud Deck waves. No wave starts with the same creature as the wave before (the scout\n"
  "// question needs a fresh answer); the first Cloud Ray comes alone at the end of Wave 1 from rift A, the first Storm\n"
  "// Mech alone at the end of Wave 2 from rift B. Only World 6 machines. Four creature kinds in Waves 2 to 5, so a scout\n"
  "// report is short enough to hold in mind. Easy has its own list: every count times 0.6, the lone scouts kept. Source:\n"
  "// tools/power-plan/step9w6l3/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W6_L3_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W6_L3_WAVES_EASY') + '\n\n')
anchor = "export const W6_LEVEL3: LevelConfig = {"
assert s.count(anchor) == 1
s = s.replace(anchor, waves_block + anchor)
open(f'{R}/{L}', 'w', encoding='utf8').write(s)

G = 'src/data/buildGround.ts'
rows = open(f'{REPO}/tools/placement/w6l3/buildGround_w6l3.ts').read()
body = rows[rows.index('['):].rstrip().rstrip(';').rstrip().rstrip(',')
assert body.endswith(']'), body[-40:]
rep(R, G, "// S-313: Cloud Deck (W6-L3) uses Hangar Nine's map until its own painting is wired in (S-317); it shares its ground.\nBUILD_GROUND['w6-l3'] = BUILD_GROUND['w6-l2'];",
    "// S-317: Cloud Deck (W6-L3) tower ground, made from the traced map: the whole deck minus the three open sky holes,\n// the beacon and the thirteen prop spots (1,100 spots on a 20 px grid).\nBUILD_GROUND['w6-l3'] = " + body + ";")

S = 'src/game/sprites.ts'
rep(R, S, "  'w6-l3': '/src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg', // S-313: Hangar Nine's map until the World batch",
    f"  'w6-l3': '{M['backdropImage']}', // S-317")
rep(R, L, """repo: do not add, drop or change a row without Claude. Until S-317 the level borrows Hangar Nine's map, towers,
// waves and health.""", "repo: do not add, drop or change a row without Claude. S-317 gives it its own map, towers, waves and health.")
# The Anchor badge goes above the crystal, as on Skyport Docks and Hangar Nine: the beacon sits low on the map.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "this.level.id === 'w5-l4' || this.level.id === 'w6-l1' || this.level.id === 'w6-l2' ? this.campPos.y - 66",
    "this.level.id === 'w5-l4' || this.level.id === 'w6-l1' || this.level.id === 'w6-l2' || this.level.id === 'w6-l3' ? this.campPos.y - 66")
rep(R, E, """    // of the painting, so there the badge goes above it and the Rift Locks bar cannot cover it. (S-272)""",
    """    // of the painting, so there the badge goes above it and the Rift Locks bar cannot cover it. (S-272)
    // S-317: Cloud Deck's beacon sits low too, so its badge goes above the crystal from the start (as S-300 and S-311).""")
print('S-317 applied')
