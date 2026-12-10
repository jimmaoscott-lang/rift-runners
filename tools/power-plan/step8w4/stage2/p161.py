# S-161 (stage 2, Dec 10): two rift openings in the battle engine and in the Balance Lab.
#  - Level fields extraPathsUv (each a full road from its own rift to the Anchor) and extraRiftsUv (that rift's spot).
#  - Wave group field path: 0 (first rift), 1 (second rift), 'both' (alternate 0, 1, 0, 1 ...). Missing = 0.
#  - Wave field label ('intro' | 'normal' | 'test' | 'spike' | 'boss'): a name for the Lab; the game ignores it.
#  - A creature keeps its road (split children and called creatures too). Placement checks use the nearest road.
#  - The second rift opens (flash) the first time a wave sends a creature from it; about 4 seconds later the
#    recorded line hud.riftOpen plays with the toast "A second rift is open!" (never the computer voice).
#  - Lab: same road rules (from tools/power-plan/step8w4/patch_multi.py), the robot samples spots on every road,
#    and each wave's closest call (furthest share of the road any creature reached) is kept in the wave snapshot
#    and shown for the best plan.
# Levels with one road behave exactly as before. Usage: python3 -I p161.py STUDIO_ROOT
import re, sys

R = sys.argv[1]


def edit(rel, pairs):
    p = f'{R}/{rel}'
    t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        n = t.count(a)
        assert n == 1, (rel, a[:100], n)
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)


# ------------------------------------------------------------------ level1.ts (types only)
edit('src/data/level1.ts', [
    ("""  // S-152B: this group comes only when the wave is the Final Wave (the boss). Never in an extra or bonus wave.
  finalOnly?: boolean;
}

export interface WaveDef {
  hp: number;
  groups: WaveGroup[];
}""", """  // S-152B: this group comes only when the wave is the Final Wave (the boss). Never in an extra or bonus wave.
  finalOnly?: boolean;
  // S-161: which rift the group comes from on a level with two roads: 0 (the first rift, the default), 1 (the
  // second rift, extraPathsUv[0]) or 'both' (one from each in turn: 0, 1, 0, 1 ...). One-road levels ignore it.
  path?: 0 | 1 | 'both';
}

export interface WaveDef {
  hp: number;
  groups: WaveGroup[];
  // S-161: the wave's job in the level's shape (Balance Lab label only; the game ignores it).
  label?: 'intro' | 'normal' | 'test' | 'spike' | 'boss';
}"""),
    ("""  // S-144 reward rule: a specialty that is shown but cannot be bought on this level (see specOpensLabel).
  lockedSpecs?: Partial<Record<DefenderType, 'a' | 'b'>>;""", """  // S-144 reward rule: a specialty that is shown but cannot be bought on this level (see specOpensLabel).
  lockedSpecs?: Partial<Record<DefenderType, 'a' | 'b'>>;
  // S-161: more rift openings. Each extra road runs from its own rift to the Anchor (fractions of map width and
  // height, like pathUv); extraRiftsUv[k] is where extra road k's rift sits. Wave groups pick a road with path.
  extraPathsUv?: [number, number][][];
  extraRiftsUv?: [number, number][];"""),
])

# ------------------------------------------------------------------ CanvasBattleEngine.ts
E = 'src/game/CanvasBattleEngine.ts'
eng = open(f'{R}/{E}', encoding='utf-8').read()
assert eng.count("interface CreatureRuntime {\n  id: string;\n") == 1
edit(E, [
    ("interface CreatureRuntime {\n  id: string;\n",
     "interface CreatureRuntime {\n  id: string;\n  // S-161: which road the creature walks (0 = pathUv, k = extraPathsUv[k - 1]).\n  pathIdx: number;\n"),
    ("interface SpawnTicket {\n  type: CreatureType;\n  at: number;\n  hpMult: number;\n}",
     "interface SpawnTicket {\n  type: CreatureType;\n  at: number;\n  hpMult: number;\n  // S-161: the road (rift) this creature comes from.\n  path: number;\n}"),
    ("  private riftPos: Vec2;\n",
     "  private riftPos: Vec2;\n"
     "  // S-161: every road and rift. paths[0] is this.path and riftsPos[0] is this.riftPos.\n"
     "  private paths: SmoothPath[] = [];\n"
     "  private riftsPos: Vec2[] = [];\n"
     "  private riftOpened: boolean[] = [];\n"
     "  private riftOpenLineAt = 0;\n"),
    ("    this.path = new SmoothPath(level.pathUv);\n    this.riverPath = level.riverUv.length >= 2 ? new SmoothPath(level.riverUv) : null;\n    this.riftPos = { x: level.riftUv[0] * MAP_W, y: level.riftUv[1] * MAP_H };\n",
     "    this.path = new SmoothPath(level.pathUv);\n    this.riverPath = level.riverUv.length >= 2 ? new SmoothPath(level.riverUv) : null;\n    this.riftPos = { x: level.riftUv[0] * MAP_W, y: level.riftUv[1] * MAP_H };\n"
     "    // S-161: extra rift openings (a level with two roads). The first rift is open from the start.\n"
     "    this.paths = [this.path, ...(level.extraPathsUv || []).map((uv) => new SmoothPath(uv))];\n"
     "    this.riftsPos = [\n"
     "      this.riftPos,\n"
     "      ...(level.extraPathsUv || []).map((uv, k) => {\n"
     "        const r = level.extraRiftsUv?.[k] || uv[0];\n"
     "        return { x: r[0] * MAP_W, y: r[1] * MAP_H };\n"
     "      }),\n"
     "    ];\n"
     "    this.riftOpened = this.paths.map((_p, k) => k === 0);\n"
     "    this.riftOpenLineAt = 0;\n"),
    ("        s: p.kind === 'trail' ? this.path.nearestS(x, y) : 0,",
     "        s: p.kind === 'trail' ? this.nearestRoad(x, y).s : 0,"),
    ("    const cfg = DEFENDERS[type];\n    const nearest = this.path.nearestPoint(wx, wy);\n",
     "    const cfg = DEFENDERS[type];\n    // S-161: check against the nearest road (a level can have two).\n    const nearest = this.nearestRoad(wx, wy);\n"),
    ("      if (Math.hypot(px - this.riftPos.x, py - this.riftPos.y) < 70) {",
     "      if (this.riftsPos.some((rp) => Math.hypot(px - rp.x, py - rp.y) < 70)) {"),
    ("    if (Math.hypot(wx - this.riftPos.x, wy - this.riftPos.y) < 72) {",
     "    if (this.riftsPos.some((rp) => Math.hypot(wx - rp.x, wy - rp.y) < 72)) {"),
    # spawn queue: each ticket carries its road
    ("""      for (let i = 0; i < count; i++) {
        this.spawnQueue.push({
          type: grp.type,
          at: cursor,
          hpMult: hpScale,
        });
        cursor += grp.gap;
      }""", """      for (let i = 0; i < count; i++) {
        // S-161: the group's road. 'both' alternates 0, 1, 0, 1 ... A road the level does not have falls back to 0.
        const gp = grp.path === 'both' ? i % 2 : grp.path ?? 0;
        this.spawnQueue.push({
          type: grp.type,
          at: cursor,
          hpMult: hpScale,
          path: gp < this.paths.length ? gp : 0,
        });
        cursor += grp.gap;
      }"""),
    ("    this.spawnQueue.sort((a, b) => a.at - b.at);\n",
     "    this.spawnQueue.sort((a, b) => a.at - b.at);\n"
     "    // S-161: a rift that sends its first creature this wave opens now (flash), and its warning line plays about\n"
     "    // 4 seconds in, after the wave call.\n"
     "    for (let k = 1; k < this.paths.length; k++) {\n"
     "      if (!this.riftOpened[k] && this.spawnQueue.some((tk) => tk.path === k)) {\n"
     "        this.riftOpened[k] = true;\n"
     "        this.flashRift(k);\n"
     "        this.riftOpenLineAt = 4.0;\n"
     "      }\n"
     "    }\n"),
    ("        const ticket = this.spawnQueue.shift()!;\n        this.spawnCreature(ticket.type, ticket.hpMult);\n      }\n",
     "        const ticket = this.spawnQueue.shift()!;\n        this.spawnCreature(ticket.type, ticket.hpMult, 0, undefined, false, ticket.path);\n      }\n"
     "      // S-161: the second rift's warning line (recorded voice; the toast shows the same words).\n"
     "      if (this.riftOpenLineAt > 0 && this.waveClock >= this.riftOpenLineAt) {\n"
     "        this.riftOpenLineAt = 0;\n"
     "        this.callbacks.onToast('A second rift is open!', 'hud.riftOpen');\n"
     "      }\n"),
    ("""    startLane?: number,
    isSplitChild = false
  ) {
    const cfg = CREATURES[type];""", """    startLane?: number,
    isSplitChild = false,
    pathIdx = 0
  ) {
    const cfg = CREATURES[type];
    const road = this.paths[pathIdx] ? pathIdx : 0;"""),
    ("    const startPt = this.path.pointAt(startS);\n    const lane = startLane",
     "    const startPt = this.paths[road].pointAt(startS);\n    const lane = startLane"),
    ("    const cr: CreatureRuntime = {\n      id: `cr-${this.idCounter++}`,\n",
     "    const cr: CreatureRuntime = {\n      pathIdx: road,\n      id: `cr-${this.idCounter++}`,\n"),
    ("    if (startS === 0) {\n      this.spawnBurst(this.riftPos.x, this.riftPos.y, cfg.isBoss ? '#fbbf24' : '#e879f9', cfg.isBoss ? 18 : 8);",
     "    if (startS === 0) {\n      const rp = this.riftsPos[road] || this.riftPos;\n      this.spawnBurst(rp.x, rp.y, cfg.isBoss ? '#fbbf24' : '#e879f9', cfg.isBoss ? 18 : 8);"),
    ("""            Math.min(0.95, Math.max(0.02, cr.s)),
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true
          );""", """            Math.min(0.95, Math.max(0.02, cr.s)),
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true,
            cr.pathIdx
          );"""),
    ("            this.spawnCreature('frostwitch', FROSTFANG_RULES.callHp, Math.max(0.01, cr.s - 0.02), k === 0 ? -18 : 18);",
     "            this.spawnCreature('frostwitch', FROSTFANG_RULES.callHp, Math.max(0.01, cr.s - 0.02), k === 0 ? -18 : 18, false, cr.pathIdx);"),
    ("""                'cinderimp',
                1.25,
                Math.max(0.01, cr.s - 0.015),
                k === 0 ? -18 : 18
              );""", """                'cinderimp',
                1.25,
                Math.max(0.01, cr.s - 0.015),
                k === 0 ? -18 : 18,
                false,
                cr.pathIdx
              );"""),
    ("      const pt = this.path.pointAt(cr.s);\n      // Perpendicular lane offset",
     "      const pt = this.paths[cr.pathIdx].pointAt(cr.s);\n      // Perpendicular lane offset"),
    ("                cr.s = Math.max(0.01, cr.s - pull);\n                const pt = this.path.pointAt(cr.s);",
     "                cr.s = Math.max(0.01, cr.s - pull);\n                const pt = this.paths[cr.pathIdx].pointAt(cr.s);"),
    # legal trail highlight on every road
    ("""        ctx.beginPath();
        for (let i = 0; i <= 14; i++) {
          const p = this.path.pointAt((TRAIL_MIN_PROGRESS * i) / 14);
          if (i === 0) ctx.moveTo(p.x, p.y);
          else ctx.lineTo(p.x, p.y);
        }
        ctx.stroke();""", """        ctx.beginPath();
        for (const road of this.paths) {
          for (let i = 0; i <= 14; i++) {
            const p = road.pointAt((TRAIL_MIN_PROGRESS * i) / 14);
            if (i === 0) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          }
        }
        ctx.stroke();"""),
    ("""        ctx.beginPath();
        const legalSpan = 1 - TRAIL_MIN_PROGRESS;
        for (let i = 0; i <= 40; i++) {
          const p = this.path.pointAt(TRAIL_MIN_PROGRESS + (legalSpan * i) / 40);
          if (i === 0) ctx.moveTo(p.x, p.y);
          else ctx.lineTo(p.x, p.y);
        }
        ctx.stroke();""", """        ctx.beginPath();
        const legalSpan = 1 - TRAIL_MIN_PROGRESS;
        for (const road of this.paths) {
          for (let i = 0; i <= 40; i++) {
            const p = road.pointAt(TRAIL_MIN_PROGRESS + (legalSpan * i) / 40);
            if (i === 0) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          }
        }
        ctx.stroke();"""),
    # draw every open rift
    ("    // 3. Swirling Rift Portal vortex at upper-left\n    this.drawRiftPortal(ctx);\n",
     "    // 3. Swirling Rift Portal vortex at upper-left\n    this.drawRiftPortal(ctx);\n"
     "    // S-161: a second rift shows once it has opened. S-161 look: AI Studio may restyle.\n"
     "    for (let k = 1; k < this.riftsPos.length; k++) {\n"
     "      if (this.riftOpened[k]) this.drawRiftPortal(ctx, this.riftsPos[k]);\n"
     "    }\n"),
    ("  private drawRiftPortal(ctx: CanvasRenderingContext2D) {\n    const { x, y } = this.riftPos;\n",
     "  private drawRiftPortal(ctx: CanvasRenderingContext2D, at?: Vec2) {\n    const { x, y } = at || this.riftPos;\n"),
    # helpers before spawnCreature
    ("  private spawnCreature(\n",
     "  // S-161: the nearest point on any road (a level can have two). Same fields as SmoothPath.nearestPoint.\n"
     "  private nearestRoad(x: number, y: number): { x: number; y: number; s: number; dist: number; pathIdx: number } {\n"
     "    let best = { ...this.path.nearestPoint(x, y), pathIdx: 0 };\n"
     "    for (let k = 1; k < this.paths.length; k++) {\n"
     "      const n = this.paths[k].nearestPoint(x, y);\n"
     "      if (n.dist < best.dist) best = { ...n, pathIdx: k };\n"
     "    }\n"
     "    return best;\n"
     "  }\n\n"
     "  // S-161: a rift opening for the first time. S-161 look: AI Studio may restyle.\n"
     "  private flashRift(k: number) {\n"
     "    const rp = this.riftsPos[k];\n"
     "    if (!rp) return;\n"
     "    this.rings.push({ x: rp.x, y: rp.y, r0: 18, r1: 190, color: '#f0abfc', lineWidth: 6, age: 0, life: 1.1 });\n"
     "    this.spawnBurst(rp.x, rp.y, '#e879f9', 26);\n"
     "    this.shakeTimer = Math.max(this.shakeTimer, 0.3);\n"
     "    this.shakeStrength = Math.max(this.shakeStrength, 6);\n"
     "  }\n\n"
     "  private spawnCreature(\n"),
])

# ------------------------------------------------------------------ audio.ts: the rift line never falls back to the computer voice
edit('src/lib/audio.ts', [
    ("    if (id === 'battle.finalWave') {\n",
     "    // S-161 (Mr. Scott, Dec 10): the second rift's warning is a recorded voice only. No clip, no voice.\n"
     "    if (id === 'hud.riftOpen') {\n"
     "      if (map[id]) await this.playManifestEntry(this.uiManifest, '/assets/audio/ui', map[id], myToken);\n"
     "      return;\n"
     "    }\n\n"
     "    if (id === 'battle.finalWave') {\n"),
])

# ------------------------------------------------------------------ Lab: sim.ts and bot.ts (from patch_multi.py)
p = f'{R}/src/balance/sim.ts'
t = open(p, encoding='utf-8').read()


def rep(a, b, count=1):
    global t
    n = t.count(a)
    assert n == count if count != 'all' else n >= 1, (a[:90], n)
    t = t.replace(a, b)


rep("    this.path = getCachedPath(level);\n",
    "    this.path = getCachedPath(level);\n"
    "    // S-161: every road (a level can have two rift openings).\n"
    "    this.paths = [this.path, ...(level.extraPathsUv || []).map((u) => new SmoothPath(u))];\n")
rep("interface CreatureRuntime {\n  id: string;\n", "interface CreatureRuntime {\n  id: string;\n  // S-161: which road the creature walks.\n  pathIdx?: number;\n")
rep("this.path.nearestS(x, y)", "this.nearestAny(x, y).s")
rep("const nearest = this.path.nearestPoint(wx, wy);", "const nearest = this.nearestAny(wx, wy);")
rep("cfg.kind === 'trail' ? this.path.nearestPoint(wx, wy) : null", "cfg.kind === 'trail' ? this.nearestAny(wx, wy) : null")
rep("const trailPos = this.path.nearestPoint(pad.x, pad.y).s;", "const trailPos = this.nearestAny(pad.x, pad.y).s;")
rep("    startLane?: number,\n    isSplitChild = false\n  ) {",
    "    startLane?: number,\n    isSplitChild = false,\n    pathIdx?: number\n  ) {\n    const pIdx = pathIdx ?? this._spawnPathCtx ?? 0;")
rep("const startPt = this.path.pointAt(startS);", "const startPt = this.paths[pIdx].pointAt(startS);")
rep("    const cr: CreatureRuntime = {\n      id: `cr-${this.idCounter++}`,", "    const cr: CreatureRuntime = {\n      pathIdx: pIdx,\n      id: `cr-${this.idCounter++}`,")
rep("const pt = this.path.pointAt(cr.s);", "const pt = this.paths[cr.pathIdx || 0].pointAt(cr.s);", 'all')
rep("      if (cfg.splitsInto) {\n        const childHpMult", "      this._spawnPathCtx = cr.pathIdx || 0;\n      if (cfg.splitsInto) {\n        const childHpMult")
rep("""        this.spawnQueue.push({
          type: grp.type,
          at: cursor,
          hpMult: hpScale,
        });""", """        const gp = grp.path === 'both' ? i % 2 : grp.path ?? 0;
        this.spawnQueue.push({
          type: grp.type,
          at: cursor,
          hpMult: hpScale,
          path: gp < this.paths.length ? gp : 0,
        });""")
rep("this.spawnCreature(ticket.type, ticket.hpMult);", "this.spawnCreature(ticket.type, ticket.hpMult, 0, undefined, false, ticket.path ?? 0);")
m = re.search(r"    // Update creatures \(lines 2171-2452\)\n    for \(const cr of this\.creatures\) \{\n", t)
assert m
t = t[:m.end()] + "      this._spawnPathCtx = cr.pathIdx || 0;\n      if (cr.alive && cr.s > this._waveMaxS) this._waveMaxS = Math.min(1, cr.s);\n" + t[m.end():]
rep("  private spawnCreature(", """  // S-161: every road, the road a spawn inherits, and the wave's closest call.
  paths: SmoothPath[] = [];
  _spawnPathCtx = 0;
  _waveMaxS = 0;
  nearestAny(x: number, y: number) {
    let best = this.paths[0].nearestPoint(x, y);
    for (let k = 1; k < this.paths.length; k++) {
      const n = this.paths[k].nearestPoint(x, y);
      if (n.dist < best.dist) best = n;
    }
    return best;
  }
  private spawnCreature(""")
rep("    this.waveClock = 0;\n    this.spawnQueue = [];\n", "    this._waveMaxS = 0;\n    this.waveClock = 0;\n    this.spawnQueue = [];\n")
rep("        locksReady: this.locksReady,\n        defendersBuilt: waveDefendersBuilt,",
    "        locksReady: this.locksReady,\n        closest: +this._waveMaxS.toFixed(3),\n        defendersBuilt: waveDefendersBuilt,")
rep("  crystalsAfter: number;\n  kills: number;\n  durationSec: number;\n  locksReady: boolean;\n", "  crystalsAfter: number;\n  kills: number;\n  durationSec: number;\n  locksReady: boolean;\n  // S-161: closest call, the furthest share of the road (0 to 1) any creature reached this wave. 1 = a leak.\n  closest?: number;\n")
open(p, 'w', encoding='utf-8').write(t)

p = f'{R}/src/balance/bot.ts'
t = open(p, encoding='utf-8').read()
cls = """
// S-161: a level with two roads. The robot samples spots along every road and counts coverage on all of them.
class MultiSampler {
  parts: PathSampler[];
  constructor(lists: [number, number][][]) { this.parts = lists.map((l) => new PathSampler(l)); }
  pointAt(s: number) { const n = this.parts.length; const k = Math.min(n - 1, Math.floor(Math.max(0, Math.min(0.9999, s)) * n)); return this.parts[k].pointAt(s * n - k); }
  nearestPoint(x: number, y: number) { let b: any = null; for (const p of this.parts) { const r = p.nearestPoint(x, y); if (!b || r.dist < b.dist) b = r; } return b; }
  countCoveredSamples(x: number, y: number, r: number) { return this.parts.reduce((a, p) => a + p.countCoveredSamples(x, y, r), 0); }
  measureRailCoverage(x: number, y: number) { let c = 0, q = 0; for (const p of this.parts) { const r = p.measureRailCoverage(x, y); c += r.railCoverage; q += r.railPasses; } return { railCoverage: c, railPasses: q }; }
}
function makePathSampler(level: any): any {
  const ex = level.extraPathsUv as [number, number][][] | undefined;
  return ex && ex.length ? new MultiSampler([level.pathUv, ...ex]) : new PathSampler(level.pathUv);
}
"""
i = t.index("function isLegalFreeSpot(")
t = t[:i] + cls + "\n" + t[i:]
assert t.count("const path = new PathSampler(level.pathUv);") == 2
t = t.replace("const path = new PathSampler(level.pathUv);", "const path = makePathSampler(level);")
assert t.count("  path: PathSampler,\n  riverPath") == 1
t = t.replace("  path: PathSampler,\n  riverPath", "  path: any,\n  riverPath")
open(p, 'w', encoding='utf-8').write(t)

# sim's SpawnTicket type needs path
p = f'{R}/src/balance/sim.ts'
t = open(p, encoding='utf-8').read()
m = re.search(r"interface SpawnTicket \{[^}]*\}", t)
assert m, 'SpawnTicket'
blk = m.group(0)
t = t.replace(blk, blk[:-1] + "  path?: number;\n}")
open(p, 'w', encoding='utf-8').write(t)

# ------------------------------------------------------------------ labTypes + labRunner: closest call for the best plan, with wave labels
edit('src/balance/labTypes.ts', [
    ("  railOpenings?: RailOpeningsSummary;\n  noRailBest?: NoRailBestSummary;\n}\n\nexport interface RedCellSuggestion {",
     "  railOpenings?: RailOpeningsSummary;\n  noRailBest?: NoRailBestSummary;\n"
     "  // S-161: the best plan's closest call per wave (0 to 1, 1 = a leak) and each wave's label, when the level has them.\n"
     "  closestByWave?: number[];\n  waveLabels?: string[];\n}\n\nexport interface RedCellSuggestion {"),
])
edit('src/balance/labRunner.ts', [
    ("    wave1AnchorLost: optRes.waves[0]?.anchorLost ?? 0,\n",
     "    wave1AnchorLost: optRes.waves[0]?.anchorLost ?? 0,\n"
     "    closestByWave: optRes.waves.filter((w) => !w.isBonusWave).map((w) => w.closest ?? 0),\n"
     "    waveLabels: level.waves.some((w) => w.label) ? level.waves.map((w) => w.label || '') : undefined,\n"),
])
print('S-161 applied')
