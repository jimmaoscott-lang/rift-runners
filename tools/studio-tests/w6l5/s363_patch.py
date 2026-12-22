"""S-363 (Claude, Dec 22): Overlord Spire's own map, tower ground, waves, health and start crystals, made from the Lab files
(tools/power-plan/step9w6l5/map_traced.json, waves_traced.json; tools/placement/w6l5/buildGround_w6l5.ts). Apply once
after S-362. Usage: python3 -I s363_patch.py ROOT"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
M = json.load(open(f'{REPO}/tools/power-plan/step9w6l5/map_traced.json'))
W = json.load(open(f'{REPO}/tools/power-plan/step9w6l5/waves_traced.json'))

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
            assert set(g) <= {'type', 'count', 'gap', 'delay', 'finalOnly'}, g
            parts = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if g.get('delay'): parts.append(f"delay: {num(float(g['delay']))}")
            if g.get('finalOnly'): parts.append('finalOnly: true')
            out.append('      { ' + ', '.join(parts) + ' },')
        out.append('    ],\n  },')
    out.append('];')
    return '\n'.join(out)

assert not M['bridgePolys'] and not M['extraRiftsUv'] and not M['extraPathsUv']
L = 'src/data/level1.ts'
b = W['balance']
rep(R, L, "  cutscenes: W6_L5_CUTSCENES,\n};", f"""  cutscenes: W6_L5_CUTSCENES,
  // S-363: the Overlord Spire map, traced from the painting (Dec 22). One road from the rift in the fortress gate, back
  // and forth down four terraces to the signal lamp (the Rift Anchor). The open sky on both sides, the fortress, the
  // rift, the lamp and the props are no-build. No bridges: a road trap may sit anywhere on the road. Do not change a
  // point without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'], 6, '    ')},
  ],
  extraPathsUv: [],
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
  defenders: [...W6_LEVEL4.defenders, 'orbital'],
  // Drone Swarm still waits for World 7. Both Orbital Laser specialties open with the tower (W6-L5 brief).
  lockedSpecs: {{ drone: 'a' }},
  waves: W6_L5_WAVES,
  wavesByDifficulty: {{ easy: W6_L5_WAVES_EASY }},
  // S-363: health from the smart plans on the traced map (Dec 22; Expert judged with a 95% reader). Full trap power.
  // Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  enemiesSummary: 'Escort Gunships with every World 6 machine, then the Skyport Overlord',
  trapPower: undefined,
}};""")
rep(R, L, "export const W6_LEVEL5: LevelConfig = {",
  "// S-363 (Claude, Dec 22): Overlord Spire waves. No wave starts with the same creature as the wave before (the scout\n"
  "// question needs a fresh answer); the first Escort Gunship comes alone at the end of Wave 1. The Skyport Overlord comes\n"
  "// in the Final Wave only (finalOnly), fifth of six groups, with the Jet Troopers right behind it (Mr. Scott, Dec 21).\n"
  "// Easy has its own list: every count times 0.6, the lone scout kept. Source:\n"
  "// tools/power-plan/step9w6l5/waves_traced.json in the director's repo. Do not change without Claude.\n"
  + waves(W['waves'], 'W6_L5_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W6_L5_WAVES_EASY') + "\n\nexport const W6_LEVEL5: LevelConfig = {")
rep(R, L, "same tiles, tap choices, speech rule and clip, so they are picked from those banks by name (sky, fly, happy and heavy\n// are review and fill no lock). Do not add, drop or change a word without Claude. Until the World batch it borrows Storm\n// Gantry's map, towers, waves and health (stand-in, like S-276).",
  "same tiles, tap choices, speech rule and clip, so they are picked from those banks by name (sky, fly, happy and heavy\n// are review and fill no lock). Do not add, drop or change a word without Claude.")

rows = open(f'{REPO}/tools/placement/w6l5/buildGround_w6l5.ts').read()
body = rows[rows.index(': [') + 2:].rstrip().rstrip(',')
assert body.startswith('[') and body.endswith(']'), body[-40:]
rep(R, 'src/data/buildGround.ts', "// S-359: Overlord Spire (W6-L5) stands in on Storm Gantry's map until the World batch, so it shares that ground.\nBUILD_GROUND['w6-l5'] = BUILD_GROUND['w6-l4'];",
    "// S-363: Overlord Spire (W6-L5) tower ground, made from the traced map: the four terraces minus the open sky, the\n// fortress, the rift, the lamp and the props (20 px grid).\nBUILD_GROUND['w6-l5'] = " + body + ";")
rep(R, 'src/game/sprites.ts', "  'w6-l5': '/src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg', // S-359: stand-in until the World batch",
    f"  'w6-l5': '{M['backdropImage']}', // S-363")
# The Anchor badge goes below the signal lamp: the lamp is tall, and creatures arrive beside it on the road.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    // S-331: and Storm Gantry's storm rod.\n", "    // S-331: and Storm Gantry's storm rod. S-363: Overlord Spire's lamp is tall, so its badge goes below the lamp's foot.\n")
rep(R, E, "this.level.id === 'w6-l4' ? this.campPos.y - 66 : this.campPos.y + 44,",
    "this.level.id === 'w6-l4' ? this.campPos.y - 66 : this.level.id === 'w6-l5' ? this.campPos.y + 138 : this.campPos.y + 44,")
# The Rift label goes beside the gate on this level: below it, it would cover the Overlord's name bar on the second terrace.
rep(R, E, "    this.drawWorldPill(ctx, this.riftPos.x + 28, riftLabelY, riftLabel, '#d946ef', '#fdf4ff');",
    """    // S-363: on Overlord Spire the label sits to the right of the gate, clear of the road and the boss's name bar.
    const riftBesideGate = this.level.id === 'w6-l5';
    this.drawWorldPill(
      ctx,
      riftBesideGate ? this.riftPos.x + 400 : this.riftPos.x + 28,
      riftBesideGate ? this.riftPos.y + 20 : riftLabelY,
      riftLabel,
      '#d946ef',
      '#fdf4ff'
    );""")
print('S-363 applied')
