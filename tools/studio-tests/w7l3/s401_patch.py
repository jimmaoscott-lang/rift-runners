"""S-401 (Claude, Dec 23): Gilded Crypt's own map, tower ground, waves, health, towers and start crystals, made from the Lab
files (tools/power-plan/step9w7l3/map_traced.json, waves_traced.json; tools/placement/w7l3/buildGround_w7l3.ts). Apply
once after S-400. Usage: python3 -I s401_patch.py ROOT"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w7l3/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w7l3/waves_traced.json'))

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

assert not M['bridgePolys'] and not M['waterPolys'] and len(M['extraRiftsUv']) == 2 and len(M['extraPathsUv']) == 2 and M['pathUv'][0] == M['riftUv']
L = 'src/data/level1.ts'
b = W['balance']
rep(R, L, "  // second rift, extraPathsUv[0]) or 'both' (one from each in turn: 0, 1, 0, 1 ...). One-road levels ignore it.\n  path?: 0 | 1 | 'both';",
    "  // second rift, extraPathsUv[0]), 2 (the third rift, S-401) or 'both' (0 and 1 in turn: 0, 1, 0, 1 ...). One-road levels\n  // ignore it.\n  path?: 0 | 1 | 2 | 'both';")
rep(R, L, "  cutscenes: W7_L3_CUTSCENES,\n};", f"""  cutscenes: W7_L3_CUTSCENES,
  // S-401: the Gilded Crypt map, traced from the painting (Dec 23). Three rifts: the west door (riftUv, path 0), the north door
  // (extraRiftsUv[0], path 1) and the east door (extraRiftsUv[1], path 2). The west and north roads join in the middle; the
  // east road joins them late, and one last road runs to the camp (the Rift Anchor). The sunken floor, the five gold statues,
  // the north wall and the three doors are no-build. No bridges. Do not change a point without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'], 6, '    ')},
  ],
  extraPathsUv: [
    [
      {pts(M['extraPathsUv'][0], 6, '      ')},
    ],
    [
      {pts(M['extraPathsUv'][1], 6, '      ')},
    ],
  ],
  riftUv: [{num(M['riftUv'][0])}, {num(M['riftUv'][1])}],
  extraRiftsUv: [{', '.join('[%s, %s]' % (num(a), num(b)) for a, b in M['extraRiftsUv'])}],
  campUv: [{num(M['campUv'][0])}, {num(M['campUv'][1])}],
  wardenUv: [{num(M['wardenUv'][0])}, {num(M['wardenUv'][1])}],
  noBuildPolys: {polys(M['noBuildPolys'])},
  startCrystals: {W['start']},
  defenders: [...W7_LEVEL2.defenders, 'gammaray'],
  // The first specialty of the Arc Lance and of the Gamma Ray opens in World 8 (S-144 reward rule).
  lockedSpecs: {{ arclance: 'a', gammaray: 'a' }},
  // The Chrono Tower does two fifths of its harm here (ground-hold check, Dec 23: two of them in one bunch won Expert alone).
  // Its slow is unchanged.
  trapPower: {{ chrono: {num(W['trapPower']['chrono'])} }},
  waves: W7_L3_WAVES,
  wavesByDifficulty: {{ easy: W7_L3_WAVES_EASY }},
  // S-401: health from the smart plans on the traced map (Dec 23; Expert judged with a 95% reader), and 10% more creatures
  // on Expert (Mr. Scott's rule for World 7). Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Gilded Beetles in gold armor and Crystal Spiders that split',
}};""")
rep(R, L, "export const W7_LEVEL3: LevelConfig = {",
  "// S-401 (Claude, Dec 23): Gilded Crypt waves. path 0 is the west door, path 1 the north door, path 2 the east door. The first\n"
  "// Gilded Beetle comes alone at the end of Wave 1 from the west; the first Crystal Spiders alone at the end of Wave 2, when the\n"
  "// east door opens. Easy has its own list: half the counts, the first ones kept. Source:\n"
  "// tools/power-plan/step9w7l3/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W7_L3_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W7_L3_WAVES_EASY') + "\n\nexport const W7_LEVEL3: LevelConfig = {")

rows = open(f'{REPO}/tools/placement/w7l3/buildGround_w7l3.ts').read()
body = rows[rows.index("'w7-l3': [") + len("'w7-l3': "):].rstrip().rstrip(',')
assert body.startswith('[') and body.endswith(']'), body[-40:]
rep(R, 'src/data/buildGround.ts', "// S-396: Gilded Crypt (W7-L3) stands in on Rune Hall's map until the World batch, so it shares that ground.\nBUILD_GROUND['w7-l3'] = BUILD_GROUND['w7-l2'];",
    "// S-401: Gilded Crypt (W7-L3) tower ground, made from the traced map: the stone floor minus the wall, the three doors, the\n// sunken floor and the five gold statues (20 px grid).\nBUILD_GROUND['w7-l3'] = " + body + ";")
import re
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
row = re.search(r"^  'w7-l3': '[^']+', // S-396.*$", sp, re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w7-l3': '{M['backdropImage']}', // S-401")
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    const anchorBesideLamp = this.level.id === 'w7-l2';\n", "    // S-401: Gilded Crypt has the same lantern; its road runs closer above, so the badge sits a little lower beside the post.\n    const anchorBesideLamp = this.level.id === 'w7-l2' || this.level.id === 'w7-l3';\n")
rep(R, E, "anchorBesideLamp ? this.campPos.y - 92 :", "anchorBesideLamp ? this.campPos.y - (this.level.id === 'w7-l3' ? 66 : 92) :")
print('S-401 applied')
