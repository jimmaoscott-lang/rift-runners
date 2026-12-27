"""S-484 (Claude, Dec 27): Hydra Pools's own map, tower ground, waves, health, towers and start crystals, made from the Lab files
(tools/power-plan/step9w8l3/map_traced.json, waves_traced.json; tools/placement/w8l3/buildGround_w8l3.ts). Apply after S-483.
Usage: python3 s484_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; REPO = os.path.abspath(os.path.join(HERE, '../../..')); PP = f'{REPO}/tools/power-plan/step9w8l3'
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
            assert set(g) <= {'type', 'count', 'gap', 'delay'}, g
            ps = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if g.get('delay'): ps.append(f"delay: {num(float(g['delay']))}")
            out.append('      { ' + ', '.join(ps) + ' },')
        out.append('    ],\n  },')
    return '\n'.join(out + ['];'])
assert not any(M[k] for k in ('bridgePolys', 'waterPolys', 'riverUv', 'noBuildZones', 'extraPathsUv', 'extraRiftsUv')) and set(W) == {'waves', 'start', 'wavesEasy', 'balance', 'countScale', 'trapPower'}, (set(W))
L = 'src/data/level1.ts'; b = W['balance']; t = W['trapPower']; assert set(t) == {'chrono', 'gammaray'}
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index('export const W8_LEVEL3: LevelConfig = {'); e = s.index('\n};\n', i); block = s[i:e]
assert block.count('...W8_LEVEL2') == 1 and 'pathUv' not in block and s.count(block) == 1, block[:400]
rep(R, L, block + '\n};\n', waves(W['waves'], 'W8_L3_WAVES').join(["""// S-484 (Claude, Dec 27): Hydra Pools waves, one road. The first Rift Hydra comes alone at the end of Wave 1, and the first Shade Lord
// alone at the end of Wave 2. Easy has its own list (half the counts, and one Rift Wraith, in Wave 6 only). Source:
// tools/power-plan/step9w8l3/waves_traced.json in the director's repo. Do not change without Claude.
""", '\n\n']) + waves(W['wavesEasy'], 'W8_L3_WAVES_EASY') + '\n\n' + block + f"""
  // S-484: the Hydra Pools map, traced from the painting (Dec 27). One rift and one road that runs three quarters of the way round a long
  // pool, hooks round and comes down to the camp. The pool with its stone rim and the open rift are no-build. Do not change a point
  // without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'])},
  ],
  extraPathsUv: [],
  riftUv: {pt(M['riftUv'])},
  extraRiftsUv: [],
  campUv: {pt(M['campUv'])},
  wardenUv: {pt(M['wardenUv'])},
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: {polys(M['noBuildPolys'])},
  bridgePolys: [],
  waterPolys: [],
  startCrystals: {W['start']},
  defenders: [...W8_LEVEL2.defenders, 'starfall'],
  lockedSpecs: {{}},
  // The Chrono Tower does two fifths of its harm here, as on Null Field (its slow is unchanged). The Gamma Ray's glow does half.
  trapPower: {{ chrono: {num(t['chrono'])}, gammaray: {num(t['gammaray'])} }},
  waves: W8_L3_WAVES,
  wavesByDifficulty: {{ easy: W8_L3_WAVES_EASY }},
  // S-484: health from the smart plans on the traced map (Dec 27; Expert judged with a 95% reader), and 10% more creatures on
  // Expert. Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Rift Hydras that split into three Null Swarm, and hidden Shade Lords',
}};
""")
rows = open(f'{REPO}/tools/placement/w8l3/buildGround_w8l3.ts').read(); body = rows[rows.index("'w8-l3': [") + len("'w8-l3': "):].rstrip().rstrip(','); assert body.startswith('[') and body.endswith(']'), body[-40:]
bg = open(f'{R}/src/data/buildGround.ts', encoding='utf8').read(); m = re.search(r"((?://[^\n]*\n)+)?BUILD_GROUND\['w8-l3'\] = BUILD_GROUND\['w8-l2'\];", bg).group(0)
rep(R, 'src/data/buildGround.ts', m, "// S-484: Hydra Pools (W8-L3) tower ground, made from the traced map: the rock minus the pool, its rim, the open rift and the edge (20 px grid).\nBUILD_GROUND['w8-l3'] = " + body + ";")
row = re.search(r"^  'w8-l3': '[^']+',.*$", open(f'{R}/src/game/sprites.ts', encoding='utf8').read(), re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w8-l3': '{M['backdropImage']}', // S-484")
if os.path.exists(f'{HERE}/s484_badges.py'): exec(open(f'{HERE}/s484_badges.py').read())
print('S-484 applied')
