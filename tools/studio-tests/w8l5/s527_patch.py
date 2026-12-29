"""S-527 (Claude, Dec 29): Heart of the Rift's own map, tower ground, waves, health, towers and start crystals, made from the Lab files
(tools/power-plan/step9w8l5/map_traced.json, waves_traced.json; tools/placement/w8l5/buildGround_w8l5.ts), and the rifts that take turns.
Apply after S-526. Usage: python3 s527_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; REPO = os.path.abspath(os.path.join(HERE, '../../..')); PP = f'{REPO}/tools/power-plan/step9w8l5'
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
            assert set(g) <= {'type', 'count', 'gap', 'delay', 'path', 'finalOnly'} and g['path'] in (0, 1, 2), g
            ps = [f"type: '{g['type']}'", f"count: {g['count']}", f"gap: {num(float(g['gap']))}"]
            if g.get('delay'): ps.append(f"delay: {num(float(g['delay']))}")
            ps.append(f"path: {g['path']}")
            if g.get('finalOnly'): ps.append('finalOnly: true')
            out.append('      { ' + ', '.join(ps) + ' },')
        out.append('    ],\n  },')
    return '\n'.join(out + ['];'])
assert not any(M[k] for k in ('bridgePolys', 'waterPolys', 'riverUv', 'noBuildZones')) and set(W) == {'waves', 'start', 'wavesEasy', 'balance', 'countScale', 'trapPower'}, set(W)
assert len(M['extraPathsUv']) == 2 == len(M['extraRiftsUv'])
L = 'src/data/level1.ts'; b = W['balance']; t = W['trapPower']; assert set(t) == {'chrono', 'gammaray'}
A = "  lockGroups?: Partial<Record<PatternKey, PatternKey>>;\n"
rep(R, L, A, A + """  // S-527: the rifts take turns. Only the rift that sends creatures in this wave glows, so before a wave just the scout report tells which one
  // is next. The third road starts in a pit: it has no swirl, and a soft light at pitLight (across, down; half width, half height in px).
  riftsTakeTurns?: boolean;
  pitLight?: { at: [number, number]; rx: number; ry: number };
""")
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index('export const W8_LEVEL5: LevelConfig = {'); e = s.index('\n};\n', i); block = s[i:e]
assert block.count('...W8_LEVEL4') == 1 and 'pathUv' not in block and s.count(block) == 1
rep(R, L, block + '\n};\n', """// S-527 (Claude, Dec 29): Heart of the Rift waves. path 0 is the west rift, 1 the east rift, 2 the pit. Waves 1 to 5 come from one rift each
// (west, east, west, east, west), and the scout report says which. The first Rift Champion comes alone at the end of Wave 2. The Heart comes
// up out of the pit in Wave 7 only when it is the Final Wave (finalOnly). Easy has its own list (half the counts; the lone champion and the
// Heart stay). Source: tools/power-plan/step9w8l5/waves_traced.json in the director's repo. Do not change without Claude.
""" + waves(W['waves'], 'W8_L5_WAVES') + '\n\n' + waves(W['wavesEasy'], 'W8_L5_WAVES_EASY') + '\n\n' + block + f"""
  // S-527: the Heart of the Rift map, traced from the painting (Dec 28). Two rifts, west and east. Their roads meet at the top middle and
  // become one last road round a deep pit to the camp. The third road is the Heart's own way up the broken steps of the pit. No tower
  // stands over the open rift, on the pit, or on the two wide cracks (no open ground there). Do not change a point without Claude.
  backdropImage: '{M['backdropImage']}',
  pathUv: [
    {pts(M['pathUv'])},
  ],
  extraPathsUv: [
{''.join('    [' + chr(10) + '      ' + pts(p, 6, '      ') + ',' + chr(10) + '    ],' + chr(10) for p in M['extraPathsUv'])}  ],
  riftUv: {pt(M['riftUv'])},
  extraRiftsUv: [{', '.join(map(pt, M['extraRiftsUv']))}],
  riftsTakeTurns: true,
  pitLight: {{ at: [0.4986, 0.545], rx: 92, ry: 26 }},
  campUv: {pt(M['campUv'])},
  wardenUv: {pt(M['wardenUv'])},
  riverUv: [],
  noBuildZones: [],
  noBuildPolys: {polys(M['noBuildPolys'])},
  bridgePolys: [],
  waterPolys: [],
  startCrystals: {W['start']},
  defenders: [...W8_LEVEL4.defenders, 'fortress'],
  lockedSpecs: {{}},
  // The Chrono Tower does two fifths of its harm here, as on the last three levels (its slow is unchanged). The Gamma Ray's glow does half.
  trapPower: {{ chrono: {num(t['chrono'])}, gammaray: {num(t['gammaray'])} }},
  waves: W8_L5_WAVES,
  wavesByDifficulty: {{ easy: W8_L5_WAVES_EASY }},
  // S-527: health from the smart plans on the traced map (Dec 28; Expert judged with a 95% reader), and 10% more creatures on
  // Expert. Do not change without Claude.
  balance: {{ easy: {num(b['easy'])}, normal: {num(b['normal'])}, hard: {num(b['hard'])}, expert: {num(b['expert'])} }},
  countScale: {{ expert: {num(W['countScale']['expert'])} }},
  enemiesSummary: 'Rift Champions in a thick coat and a shell, and the Heart of the Rift that comes up out of the pit',
}};
""")
rows = open(f'{REPO}/tools/placement/w8l5/buildGround_w8l5.ts').read(); body = rows[rows.index("'w8-l5': [") + len("'w8-l5': "):].rstrip().rstrip(','); assert body.startswith('[') and body.endswith(']'), body[-40:]
bg = open(f'{R}/src/data/buildGround.ts', encoding='utf8').read(); m = re.search(r"((?://[^\n]*\n)+)?BUILD_GROUND\['w8-l5'\] = BUILD_GROUND\['w8-l4'\];", bg).group(0)
rep(R, 'src/data/buildGround.ts', m, "// S-527: Heart of the Rift (W8-L5) tower ground, made from the traced map: the rock, minus the pit, the two wide cracks, the open rift, the swirls, crystals, the lamp, the crates and the edge (20 px grid).\nBUILD_GROUND['w8-l5'] = " + body + ";")
row = re.search(r"^  'w8-l5': '[^']+',.*$", open(f'{R}/src/game/sprites.ts', encoding='utf8').read(), re.M).group(0)
rep(R, 'src/game/sprites.ts', row, f"  'w8-l5': '{M['backdropImage']}', // S-527")
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "      return { x: wx, y: wy, s: 0, valid: false, reason: 'Too close to Rift', kind: 'tower' };", "      // S-527: the third road of Heart of the Rift starts in the pit.\n      const inPit = Boolean(this.level.pitLight) && Math.hypot(wx - this.riftsPos[2].x, wy - this.riftsPos[2].y) < 72;\n      return { x: wx, y: wy, s: 0, valid: false, reason: inPit ? 'No tower can stand on the pit' : 'Too close to Rift', kind: 'tower' };")
# ---- the game: rifts that take turns, the pit's light, the two labels
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "        this.riftOpened[k] = true;\n        this.flashRift(k);\n        this.riftOpenLineAt = 4.0;\n", "        this.riftOpened[k] = true;\n        if (this.level.riftsTakeTurns) continue; // S-527: the glow and the label say which rift is open\n        this.flashRift(k);\n        this.riftOpenLineAt = 4.0;\n")
rep(R, E, "    this.rings.push({\n      x: this.riftPos.x,\n      y: this.riftPos.y,\n      r0: 18,\n      r1: 150,\n      color: this.bonusActive ? '#38e0ff' : '#e879f9',\n      lineWidth: 5,\n      age: 0,\n      life: 0.75,\n    });\n", """    // S-527: with rifts that take turns the ring opens at each rift that sends creatures in this wave.
    for (const rp of this.level.riftsTakeTurns ? this.riftsPos.filter((_r, k) => k < 2 && this.spawnQueue.some((tk) => tk.path === k)) : [this.riftPos])
      this.rings.push({
        x: rp.x,
        y: rp.y,
        r0: 18,
        r1: 150,
        color: this.bonusActive ? '#38e0ff' : '#e879f9',
        lineWidth: 5,
        age: 0,
        life: 0.75,
      });
""")
rep(R, E, "    this.drawRiftPortal(ctx);\n    // S-161: a second rift", "    if (this.level.riftsTakeTurns) this.drawRiftTurns(ctx); // S-527\n    else this.drawRiftPortal(ctx);\n    // S-161: a second rift")
rep(R, E, "    for (let k = 1; k < this.riftsPos.length; k++) {\n      if (this.riftOpened[k] &&", "    for (let k = 1; k < this.riftsPos.length && !this.level.riftsTakeTurns; k++) {\n      if (this.riftOpened[k] &&")
rep(R, E, "  private drawRiftPortal(ctx: CanvasRenderingContext2D, at?: Vec2) {\n", """  // S-527: is rift k open now? In a wave, while it still has creatures to send or one of its creatures is close to it.
  private riftIsOpen(k: number): boolean {
    if (this.phase !== 'wave') return false;
    return this.spawnQueue.some((tk) => tk.path === k) || this.creatures.some((cr) => cr.alive && cr.pathIdx === k && cr.s < 0.12);
  }

  // S-527 look: AI Studio may restyle. Rifts that take turns (Heart of the Rift). Between waves both swirls are dim and look the same. The
  // rift that sends creatures in this wave grows bright over about half a second, and fades when its last one is out. The pit has no swirl:
  // a soft violet light at its bottom swells slowly, once in 2.6 seconds (steady in calm motion). Nothing blinks.
  private riftGlow: number[] = [0, 0];
  private riftGlowAt = 0;
  private drawRiftTurns(ctx: CanvasRenderingContext2D) {
    const step = Math.max(0, Math.min(0.1, this.clock - this.riftGlowAt)) / 0.5;
    this.riftGlowAt = this.clock;
    for (let k = 0; k < 2; k++) {
      this.riftGlow[k] = Math.max(0, Math.min(1, this.riftGlow[k] + (this.riftIsOpen(k) ? step : -step)));
      ctx.save();
      ctx.globalAlpha = 0.16 + 0.84 * this.riftGlow[k];
      this.drawRiftPortal(ctx, this.riftsPos[k]);
      ctx.restore();
    }
    const pit = this.level.pitLight;
    if (!pit) return;
    const beat = this.isCalmMotion() ? 0.5 : 0.5 + 0.5 * Math.sin((this.clock * Math.PI * 2) / 2.6);
    ctx.save();
    ctx.translate(pit.at[0] * MAP_W, pit.at[1] * MAP_H);
    ctx.scale(1, pit.ry / pit.rx);
    const r = pit.rx * (1.05 + 0.12 * beat);
    const g = ctx.createRadialGradient(0, 0, 4, 0, 0, r);
    g.addColorStop(0, `rgba(237, 233, 254, ${(0.34 + 0.24 * beat).toFixed(3)})`);
    g.addColorStop(0.55, `rgba(167, 139, 250, ${(0.2 + 0.16 * beat).toFixed(3)})`);
    g.addColorStop(1, 'rgba(139, 92, 246, 0)');
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  private drawRiftPortal(ctx: CanvasRenderingContext2D, at?: Vec2) {
""")
rep(R, E, "    const riftLabelY = this.riftPos.y - 62 < 130", """    // S-527: two rifts that take turns share one label between them. In a wave it says which one is open.
    if (this.level.riftsTakeTurns) {
      const west = this.riftIsOpen(0);
      const east = this.riftIsOpen(1);
      this.drawWorldPill(
        ctx,
        RIFT_TURNS_LABEL.x,
        RIFT_TURNS_LABEL.y,
        west && east ? 'Both rifts are open' : west ? 'The west rift is open' : east ? 'The east rift is open' : this.phase === 'wave' ? 'The rifts · dark' : this.finalWave ? 'The rifts · final wave ready' : 'The rifts · quiet',
        '#d946ef',
        '#fdf4ff'
      );
    }
    const riftLabelY = this.riftPos.y - 62 < 130""")
rep(R, E, "    this.drawWorldPill(\n      ctx,\n      riftBesideGate ? this.riftPos.x + 400", "    if (!this.level.riftsTakeTurns) this.drawWorldPill(\n      ctx,\n      riftBesideGate ? this.riftPos.x + 400")
s = open(f'{R}/{E}', encoding='utf8').read(); k = s.index('export class BattleEngine {'); ln = s.rfind('\n\n', 0, k) + 2
open(f'{R}/{E}', 'w', encoding='utf8').write(s[:ln] + "/** S-527: where the shared rift label sits on Heart of the Rift: on the rock above the east half of the road, clear of both rifts and of the\n *  Heart's name when it comes up out of the pit. */\nconst RIFT_TURNS_LABEL = { x: 905, y: 122 };\n\n" + s[ln:])
exec(open(f'{HERE}/s527_badges.py').read())
print('S-527 applied')
