"""S-438 (Claude, Dec 24): Keeper Throne's own map, tower ground, waves, health, towers and start crystals, made from the Lab files
(tools/power-plan/step9w7l5/map_traced.json, waves_traced.json; tools/placement/w7l5/buildGround_w7l5.ts). Apply once after
S-437. Usage: python3 s438_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w7l5/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w7l5/waves_traced.json'))

def num(x):
    return repr(round(x, 4)).rstrip('0').rstrip('.') if isinstance(x, float) else str(x)
def pts(points, per=6, ind='      '):
    items = [f'[{num(a)}, {num(b)}]' for a, b in points]
    return (',\n' + ind).join(', '.join(items[i:i + per]) for i in range(0, len(items), per))
def polys(ps):
    return '[\n' + '\n'.join("    {\n      label: %s,\n      points: [\n        %s,\n      ],\n    }," % (json.dumps(p['label']), pts(p['points'], 6, '        ')) for p in ps) + '\n  ]'
def waves(ws, name):
    out = [f'export const {name}: WaveDef[] = [']
    for w in ws:
        out.append(f"  {{\n    hp: {num(float(w['hp']))},\n    groups: [")
        for g in w['groups']:
            assert set(g) <= {'type', 'count', 'gap', 'delay', 'finalOnly'}, g
            parts = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if g.get('delay'): parts.append(f"delay: {num(float(g['delay']))}")
            if g.get('finalOnly'): parts.append('finalOnly: true')
            out.append('      { ' + ', '.join(parts) + ' },')
        out.append('    ],\n  },')
    return '\n'.join(out + ['];'])

assert not M['bridgePolys'] and not M['waterPolys'] and not M['extraPathsUv'] and not M['extraRiftsUv']
L = 'src/data/level1.ts'
b = W['balance']
rep(R, L, "  cutscenes: W7_L5_CUTSCENES,\n};", f"""  cutscenes: W7_L5_CUTSCENES,
  // S-438: the Keeper Throne map, traced from the painting (Dec 24). One rift, the door behind the throne, and one road: down the
  // throne steps, across the room in one long stretch, and round two bends to the camp (the Rift Anchor). The north wall, the
  // throne steps and the sunken floor are no-build. Do not change a point without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'], 6, '    ')},
  ],
  extraPathsUv: [],
  riftUv: [{num(M['riftUv'][0])}, {num(M['riftUv'][1])}],
  extraRiftsUv: [],
  campUv: [{num(M['campUv'][0])}, {num(M['campUv'][1])}],
  wardenUv: [{num(M['wardenUv'][0])}, {num(M['wardenUv'][1])}],
  noBuildPolys: {polys(M['noBuildPolys'])},
  startCrystals: {W['start']},
  defenders: [...W7_LEVEL4.defenders, 'phasesniper'],
  // The first specialty of the Arc Lance, the Gamma Ray, the Ion Beam and the Phase Sniper opens in World 8 (S-144 reward rule).
  lockedSpecs: {{ arclance: 'a', gammaray: 'a', ion: 'a', phasesniper: 'a' }},
  // The Chrono Tower does two fifths of its harm here, as at Gilded Crypt and Shifting Sands. Its slow is unchanged.
  trapPower: {{ chrono: {num(W['trapPower']['chrono'])} }},
  waves: W7_L5_WAVES,
  wavesByDifficulty: {{ easy: W7_L5_WAVES_EASY, normal: W7_L5_WAVES_NORMAL }},
  // S-438: health from the smart plans on the traced map (Dec 24; Expert judged with a 95% reader), and 10% more creatures
  // on Expert (Mr. Scott's rule for World 7). Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Vault Drakes that shots go past, and the Vault Keeper that turns to sand',
}};""")
rep(R, L, "export const W7_LEVEL5: LevelConfig = {",
  "// S-438 (Claude, Dec 24): Keeper Throne waves. The first Vault Drake comes alone at the end of Wave 1. The Vault Keeper walks in\n"
  "// Wave 7 only when it is the Final Wave (finalOnly), with Vault Drakes right behind it. Easy has its own list (0.6 of the counts),\n"
  "// and so has Normal (one Vault Drake in Waves 3 and 4). Source: tools/power-plan/step9w7l5/waves_traced.json in the director's\n"
  "// repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W7_L5_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W7_L5_WAVES_EASY') + '\n\n' + waves(W['wavesNormal'], 'W7_L5_WAVES_NORMAL') + "\n\nexport const W7_LEVEL5: LevelConfig = {")
rows = open(f'{REPO}/tools/placement/w7l5/buildGround_w7l5.ts').read()
body = rows[rows.index("'w7-l5': [") + len("'w7-l5': "):].rstrip().rstrip(',')
assert body.startswith('[') and body.endswith(']'), body[-40:]
rep(R, 'src/data/buildGround.ts', "// S-434: Keeper Throne (W7-L5) stands in on Shifting Sands' map until the World batch, so it shares that ground.\nBUILD_GROUND['w7-l5'] = BUILD_GROUND['w7-l4'];",
    "// S-438: Keeper Throne (W7-L5) tower ground, made from the traced map: the stone floor minus the wall, the throne steps and the\n// sunken floor (20 px grid).\nBUILD_GROUND['w7-l5'] = " + body + ";")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
row = re.search(r"^  'w7-l5': '[^']+', // S-434.*$", sp, re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w7-l5': '{M['backdropImage']}', // S-438")
exec(open(os.path.join(HERE, 's438_badges.py')).read())
print('S-438 applied')
