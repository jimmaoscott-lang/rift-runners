# patch_multi.py ROOT : two rift openings in a scratch Lab (sim.ts and bot.ts). Lab only; not game code.
# Level field extraPathsUv: [[u,v]...][] (each a full road from its own rift to the Anchor).
# Wave group field path: 0 (first opening), 1 (second), 'both' (alternate 0,1,0,1...).
# Also records closest call per wave: furthest share of the road any creature reached (closestByWave).
import sys, re
root = sys.argv[1]
p = f'{root}/src/balance/sim.ts'; t = open(p).read()
def rep(a, b, count=1):
    global t
    n = t.count(a)
    assert n >= (1 if count == 'all' else count), (a, n)
    t = t.replace(a, b) if count == 'all' else t.replace(a, b, count)
rep("    this.path = getCachedPath(level);\n",
    "    this.path = getCachedPath(level);\n    this.paths = [this.path, ...(((level as any).extraPathsUv || []) as [number, number][][]).map((u) => new SmoothPath(u))];\n")
rep("interface CreatureRuntime {\n  id: string;\n", "interface CreatureRuntime {\n  id: string;\n  pathIdx?: number;\n")
# nearest over all roads
rep("this.path.nearestS(x, y)", "this.nearestAny(x, y).s")
rep("const nearest = this.path.nearestPoint(wx, wy);", "const nearest = this.nearestAny(wx, wy);")
rep("cfg.kind === 'trail' ? this.path.nearestPoint(wx, wy) : null", "cfg.kind === 'trail' ? this.nearestAny(wx, wy) : null")
rep("const trailPos = this.path.nearestPoint(pad.x, pad.y).s;", "const trailPos = this.nearestAny(pad.x, pad.y).s;")
# spawn on a road
rep("    startLane?: number,\n    isSplitChild = false\n  ) {", "    startLane?: number,\n    isSplitChild = false,\n    pathIdx?: number\n  ) {\n    const pIdx = pathIdx ?? this._spawnPathCtx ?? 0;")
rep("const startPt = this.path.pointAt(startS);", "const startPt = this.paths[pIdx].pointAt(startS);")
rep("    const cr: CreatureRuntime = {\n      id: `cr-${this.idCounter++}`,", "    const cr: CreatureRuntime = {\n      pathIdx: pIdx,\n      id: `cr-${this.idCounter++}`,")
rep("const pt = this.path.pointAt(cr.s);", "const pt = this.paths[cr.pathIdx || 0].pointAt(cr.s);", 'all')
rep("      if (cfg.splitsInto) {\n        const childHpMult", "      this._spawnPathCtx = cr.pathIdx || 0;\n      if (cfg.splitsInto) {\n        const childHpMult")
# queue carries the road
rep("""        this.spawnQueue.push({
          type: grp.type,
          at: cursor,
          hpMult: hpScale,
        });""", """        const gp: any = (grp as any).path;
        this.spawnQueue.push({
          type: grp.type,
          at: cursor,
          hpMult: hpScale,
          path: gp === 'both' ? i % 2 : gp ?? 0,
        } as any);""")
rep("this.spawnCreature(ticket.type, ticket.hpMult);", "this.spawnCreature(ticket.type, ticket.hpMult, 0, undefined, false, (ticket as any).path ?? 0);")
# creature loop sets the context (Witch calls, Warden imps)
m = re.search(r"    // Update creatures \(lines 2171-2452\)\n    for \(const cr of this\.creatures\) \{\n", t)
assert m
t = t[:m.end()] + "      this._spawnPathCtx = cr.pathIdx || 0;\n      if (cr.alive && cr.s > this._waveMaxS) this._waveMaxS = cr.s;\n" + t[m.end():]
# helpers + fields: put before the first 'private spawnCreature('
rep("  private spawnCreature(", """  paths: any[] = [];
  _spawnPathCtx = 0;
  _waveMaxS = 0;
  closestByWave: number[] = [];
  nearestAny(x: number, y: number) {
    let best: any = null;
    for (const pp of this.paths) { const n = pp.nearestPoint(x, y); if (!best || n.dist < best.dist) best = n; }
    return best;
  }
  private spawnCreature(""")
# closest call: reset at wave start, store at wave start of next / end
rep("    this.waveClock = 0;\n    this.spawnQueue = [];\n", "    if (this.waveClock > 0) this.closestByWave.push(+this._waveMaxS.toFixed(3));\n    this._waveMaxS = 0;\n    this.waveClock = 0;\n    this.spawnQueue = [];\n")
open(p, 'w').write(t)

p = f'{root}/src/balance/bot.ts'; t = open(p).read()
cls = """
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
t = t.replace("  path: PathSampler,\n  riverPath", "  path: any,\n  riverPath")
open(p, 'w').write(t)
print('ok')

# World 4 rules in the real game (brief decision): World 4+ levels run the Power Plan rules (reading pay x1.15 a world,
# Overcharge Beam pierces armor, the rest as planned). Worlds 1 to 3 unchanged.
p = f'{root}/src/balance/sim.ts'; t = open(p).read()
a = "    this.powerPlanRules = Boolean(input.powerPlanRules);\n"
assert t.count(a) == 1
t = t.replace(a, "    this.powerPlanRules = Boolean(input.powerPlanRules) || (Number(String(level.worldId).replace('w', '')) || 1) >= 4;\n")
open(p, 'w').write(t); print('ok w4 rules')

# closest call in the result (the last wave is added when the run ends)
t = open(p).read()
a = "      leakedByType: this.leakedByType,\n"
assert t.count(a) == 1
t = t.replace(a, a + "      closestByWave: [...this.closestByWave, +this._waveMaxS.toFixed(3)],\n")
open(p, 'w').write(t); print('ok closest in result')
