"""S-421 (Claude, Dec 24): Shifting Sands' own map, tower ground, waves, health, towers and start crystals, made from the Lab
files (tools/power-plan/step9w7l4/map_traced.json, waves_traced.json; tools/placement/w7l4/buildGround_w7l4.ts). Apply
once after S-420. Usage: python3 s421_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w7l4/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w7l4/waves_traced.json'))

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

assert not M['bridgePolys'] and not M['waterPolys'] and len(M['extraPathsUv']) == 1 and M['extraRiftsUv'] == [M['riftUv']]
L = 'src/data/level1.ts'
b = W['balance']
rep(R, L, "  cutscenes: W7_L4_CUTSCENES,\n};", f"""  cutscenes: W7_L4_CUTSCENES,
  // S-421: the Shifting Sands map, traced from the painting (Dec 24). One rift, the north door, and one road that splits at the
  // fork: the west road (pathUv, path 0) and the east road (extraPathsUv[0], path 1) run round the sand pit to the camp (the
  // Rift Anchor). The sand pit, the sunken floor and the north wall are no-build. No bridges. Do not change a point without
  // Claude.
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
  extraRiftsUv: [[{num(M['riftUv'][0])}, {num(M['riftUv'][1])}]],
  campUv: [{num(M['campUv'][0])}, {num(M['campUv'][1])}],
  wardenUv: [{num(M['wardenUv'][0])}, {num(M['wardenUv'][1])}],
  noBuildPolys: {polys(M['noBuildPolys'])},
  startCrystals: {W['start']},
  defenders: [...W7_LEVEL3.defenders, 'ion'],
  // The first specialty of the Arc Lance, the Gamma Ray and the Ion Beam opens in World 8 (S-144 reward rule).
  lockedSpecs: {{ arclance: 'a', gammaray: 'a', ion: 'a' }},
  // The Chrono Tower does two fifths of its harm here, as at Gilded Crypt. Its slow is unchanged.
  trapPower: {{ chrono: {num(W['trapPower']['chrono'])} }},
  waves: W7_L4_WAVES,
  wavesByDifficulty: {{ easy: W7_L4_WAVES_EASY, normal: W7_L4_WAVES_NORMAL }},
  // S-421: health from the smart plans on the traced map (Dec 24; Expert judged with a 95% reader), and 10% more creatures
  // on Expert (Mr. Scott's rule for World 7). Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Sand Wraiths that shots go past, and hidden Shadow Twins that split',
}};""")
rep(R, L, "export const W7_LEVEL4: LevelConfig = {",
  "// S-421 (Claude, Dec 24): Shifting Sands waves. path 0 is the west road, path 1 the east road, both from one rift. The first\n"
  "// Sand Wraith comes alone at the end of Wave 1 on the west road; the first two Shadow Twins alone at the end of Wave 2 on the\n"
  "// east road. Easy has its own list (half the counts, the first ones kept), and so has Normal (one Sand Wraith fewer in Waves\n"
  "// 3 to 7). Source: tools/power-plan/step9w7l4/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W7_L4_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W7_L4_WAVES_EASY') + '\n\n' + waves(W['wavesNormal'], 'W7_L4_WAVES_NORMAL') + "\n\nexport const W7_LEVEL4: LevelConfig = {")
rows = open(f'{REPO}/tools/placement/w7l4/buildGround_w7l4.ts').read()
body = rows[rows.index("'w7-l4': [") + len("'w7-l4': "):].rstrip().rstrip(',')
assert body.startswith('[') and body.endswith(']'), body[-40:]
rep(R, 'src/data/buildGround.ts', "// S-416: Shifting Sands (W7-L4) stands in on Gilded Crypt's map until the World batch, so it shares that ground.\nBUILD_GROUND['w7-l4'] = BUILD_GROUND['w7-l3'];",
    "// S-421: Shifting Sands (W7-L4) tower ground, made from the traced map: the stone floor minus the wall, the sand pit and the\n// sunken floor (20 px grid).\nBUILD_GROUND['w7-l4'] = " + body + ";")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
row = re.search(r"^  'w7-l4': '[^']+', // S-416.*$", sp, re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w7-l4': '{M['backdropImage']}', // S-421")
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    const anchorBesideLamp = this.level.id === 'w7-l2' || this.level.id === 'w7-l3';\n", "    // S-421: Shifting Sands has the lantern too; the badge sits beside it, as at Gilded Crypt.\n    const anchorBesideLamp = this.level.id === 'w7-l2' || this.level.id === 'w7-l3' || this.level.id === 'w7-l4';\n")
rep(R, E, "(this.level.id === 'w7-l3' ? 66 : 92)", "(this.level.id === 'w7-l2' ? 92 : 66)")
print('S-421 applied')
