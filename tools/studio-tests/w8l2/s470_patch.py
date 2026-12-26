"""S-470 (Claude, Dec 26): Null Field's own map, tower ground, waves, health, towers and start crystals, made from the Lab files
(tools/power-plan/step9w8l2/map_traced.json, waves_traced.json; tools/placement/w8l2/buildGround_w8l2.ts). Apply after S-469.
Usage: python3 s470_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; REPO = os.path.abspath(os.path.join(HERE, '../../..')); PP = f'{REPO}/tools/power-plan/step9w8l2'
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
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index('export const W8_LEVEL2: LevelConfig = {'); e = s.index('\n};\n', i); block = s[i:e]
assert block.count('...W8_LEVEL1') == 1 and 'pathUv' not in block and s.count(block) == 1, block[:400]
rep(R, L, block + '\n};\n', waves(W['waves'], 'W8_L2_WAVES').join(["""// S-470 (Claude, Dec 26): Null Field waves, one road. The first Null Swarm comes alone at the end of Wave 1, and the first Mirror Knight
// alone at the end of Wave 2. Easy has its own list (half the counts, and one Rift Wraith, in Wave 7 only). Source:
// tools/power-plan/step9w8l2/waves_traced.json in the director's repo. Do not change without Claude.
""", '\n\n']) + waves(W['wavesEasy'], 'W8_L2_WAVES_EASY') + '\n\n' + block + f"""
  // S-470: the Null Field map, traced from the painting (Dec 26). One rift and one road that crosses over itself, so every creature
  // walks through the crossing twice. The null glass, the open rift and the north edge are no-build. Do not change a point without
  // Claude.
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
  defenders: [...W8_LEVEL1.defenders, 'photonspire'],
  lockedSpecs: {{}},
  // The Chrono Tower does two fifths of its harm here, as on Rift Edge (its slow is unchanged). The Gamma Ray's glow does half.
  trapPower: {{ chrono: {num(t['chrono'])}, gammaray: {num(t['gammaray'])} }},
  waves: W8_L2_WAVES,
  wavesByDifficulty: {{ easy: W8_L2_WAVES_EASY }},
  // S-470: health from the smart plans on the traced map (Dec 26; Expert judged with a 95% reader), and 10% more creatures on
  // Expert. Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Fast, zap-proof Null Swarms and slow, light-proof Mirror Knights',
}};
""")
rows = open(f'{REPO}/tools/placement/w8l2/buildGround_w8l2.ts').read(); body = rows[rows.index("'w8-l2': [") + len("'w8-l2': "):].rstrip().rstrip(','); assert body.startswith('[') and body.endswith(']'), body[-40:]
bg = open(f'{R}/src/data/buildGround.ts', encoding='utf8').read(); m = re.search(r"((?://[^\n]*\n)+)?BUILD_GROUND\['w8-l2'\] = BUILD_GROUND\['w8-l1'\];", bg).group(0)
rep(R, 'src/data/buildGround.ts', m, "// S-470: Null Field (W8-L2) tower ground, made from the traced map: the rock minus the null glass, the open rift and the edge (20 px grid).\nBUILD_GROUND['w8-l2'] = " + body + ";")
row = re.search(r"^  'w8-l2': '[^']+',.*$", open(f'{R}/src/game/sprites.ts', encoding='utf8').read(), re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w8-l2': '{M['backdropImage']}', // S-470")
if os.path.exists(f'{HERE}/s470_badges.py'): exec(open(f'{HERE}/s470_badges.py').read())
print('S-470 applied')
