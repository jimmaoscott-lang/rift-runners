# Lab speed review: apply the "same numbers" speedups to a SCRATCH copy of src/balance/sim.ts.
# Never run this on the Studio clone. Each speedup has a letter so they can be timed one at a time.
# Usage: python3 -I fast_patch.py SCRATCH/src/balance/sim.ts [LETTERS]     (default ABCE)
#   A  getDefenderStats hands back the stats object from the data instead of copying it every call
#   B  each creature remembers its own data record (cfg) from the moment it spawns
#   C  "is this creature inside this circle" compares squared distances first, and only falls back to
#      the old Math.hypot test inside a one-in-a-million band around the edge
#   E  SmoothPath works out each trail piece's direction once, when the path is built
#   D  the two small helper functions created inside every battle step become ordinary methods
#   F  each creature remembers which trail piece it was on, so pointAt starts its search there
import re, sys
p = sys.argv[1]; flags = sys.argv[2] if len(sys.argv) > 2 else 'ABCE'
s = open(p).read()
def rep(a, b, count=1):
    global s
    assert s.count(a) >= 1, a
    if count: assert s.count(a) == count, (a, s.count(a))
    s = s.replace(a, b)

if 'A' in flags:
    rep("      return { ...cfg.spec[def.spec].stats };", "      return cfg.spec[def.spec].stats;")
    rep("    return { ...cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)] };",
        "    return cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)];")

if 'B' in flags:
    rep("interface CreatureRuntime {\n  id: string;\n  type: CreatureType;\n",
        "interface CreatureRuntime {\n  id: string;\n  type: CreatureType;\n  cfg: SimExtraCreatureDef;\n")
    rep("    const cr: CreatureRuntime = {\n      id: `cr-${this.idCounter++}`,\n      type,\n",
        "    const cr: CreatureRuntime = {\n      id: `cr-${this.idCounter++}`,\n      type,\n      cfg,\n")
    s, n = re.subn(r"this\.getCreatureDef\((cr|a|b|o|c|v|cand|primary)\.type\)", r"\1.cfg", s)
    print('B: creature lookups replaced:', n)

if 'C' in flags:
    helper = '''
// Same answer as Math.hypot(dx, dy) <= r (r must be 0 or more). The squared test settles every case
// except a hair-thin band at the edge, where the original Math.hypot test decides.
function within(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) <= r;
}
// Same answer as Math.hypot(dx, dy) < r.
function withinStrict(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) < r;
}

class HeadlessBattleSim {'''
    rep("\nclass HeadlessBattleSim {", helper)
    body_start = s.index("  private castHeroPower(")
    head, body = s[:body_start], s[body_start:]
    body, n1 = re.subn(r"Math\.hypot\(([^()]+)\) <= ([\w.]+)", r"within(\1, \2)", body)
    body, n2 = re.subn(r"Math\.hypot\(([^()]+)\) < 150", r"withinStrict(\1, 150)", body)
    s = head + body
    print('C: distance checks replaced:', n1, n2)

if 'E' in flags:
    rep("  private cumLen: number[] = [];\n  public totalLen = 1;\n\n  constructor(uvs: [number, number][]) {",
        "  private cumLen: number[] = [];\n  private segDx: number[] = [];\n  private segDy: number[] = [];\n"
        "  private segTx: number[] = [];\n  private segTy: number[] = [];\n  public totalLen = 1;\n\n  constructor(uvs: [number, number][]) {")
    rep("    this.totalLen = Math.max(1, acc);\n  }\n\n  private catmullRom",
        "    this.totalLen = Math.max(1, acc);\n"
        "    for (let i = 0; i < this.samples.length - 1; i++) {\n"
        "      const dx = this.samples[i + 1].x - this.samples[i].x;\n"
        "      const dy = this.samples[i + 1].y - this.samples[i].y;\n"
        "      const d = Math.hypot(dx, dy) || 1;\n"
        "      this.segDx.push(dx);\n      this.segDy.push(dy);\n      this.segTx.push(dx / d);\n      this.segTy.push(dy / d);\n"
        "    }\n  }\n\n  private catmullRom")
    old = '''    const a = this.samples[lo];
    const b = this.samples[hi];
    const dx = b.x - a.x;
    const dy = b.y - a.y;
    const d = Math.hypot(dx, dy) || 1;
    return {
      x: a.x + dx * frac,
      y: a.y + dy * frac,
      tx: dx / d,
      ty: dy / d,
    };'''
    new = '''    const a = this.samples[lo];
    if (hi !== lo + 1) {
      // Only possible on a path with a single sample; keep the original arithmetic.
      const b = this.samples[hi];
      const dx = b.x - a.x;
      const dy = b.y - a.y;
      const d = Math.hypot(dx, dy) || 1;
      return { x: a.x + dx * frac, y: a.y + dy * frac, tx: dx / d, ty: dy / d };
    }
    return {
      x: a.x + this.segDx[lo] * frac,
      y: a.y + this.segDy[lo] * frac,
      tx: this.segTx[lo],
      ty: this.segTy[lo],
    };'''
    assert s.count(old) >= 1
    s = s.replace(old, new, 1)   # first match is SmoothPath.pointAt in sim.ts

if 'D' in flags:
    old_a = """    const tagNewProjectiles = () => {
      if (!prevDef) return;
      for (let i = projStartIdx; i < this.projectiles.length; i++) {
        this.projectiles[i].owner = prevDef;
      }
    };
    const mergeSplitChildren = () => {
      if (this.creatures !== allCreatures) {
        for (const c of this.creatures) {
          if (!allCreatures.includes(c)) allCreatures.push(c);
        }
      }
    };
"""
    rep(old_a, "")
    rep("      mergeSplitChildren();\n      tagNewProjectiles();\n",
        "      this.mergeSplitChildren(allCreatures);\n      this.tagNewProjectiles(prevDef, projStartIdx);\n")
    rep("    mergeSplitChildren();\n    tagNewProjectiles();\n",
        "    this.mergeSplitChildren(allCreatures);\n    this.tagNewProjectiles(prevDef, projStartIdx);\n")
    rep("  private stepWaveTick(dt: number)", """  private tagNewProjectiles(prevDef: DefenderRuntime | null, projStartIdx: number): void {
    if (!prevDef) return;
    for (let i = projStartIdx; i < this.projectiles.length; i++) {
      this.projectiles[i].owner = prevDef;
    }
  }

  private mergeSplitChildren(allCreatures: CreatureRuntime[]): void {
    if (this.creatures !== allCreatures) {
      for (const c of this.creatures) {
        if (!allCreatures.includes(c)) allCreatures.push(c);
      }
    }
  }

  private stepWaveTick(dt: number)""")

if 'F' in flags:
    rep("  pointAt(s: number): { x: number; y: number; tx: number; ty: number } {\n"
        "    const clamped = Math.max(0, Math.min(1, s));\n"
        "    const target = clamped * this.totalLen;\n"
        "    let lo = 0;\n"
        "    let hi = this.cumLen.length - 1;\n"
        "    while (lo < hi - 1) {\n"
        "      const mid = (lo + hi) >> 1;\n"
        "      if (this.cumLen[mid] <= target) lo = mid;\n"
        "      else hi = mid;\n"
        "    }\n",
        "  public lastIdx = 0;\n\n"
        "  pointAt(s: number, hint = -1): { x: number; y: number; tx: number; ty: number } {\n"
        "    const clamped = Math.max(0, Math.min(1, s));\n"
        "    const target = clamped * this.totalLen;\n"
        "    let lo = 0;\n"
        "    let hi = this.cumLen.length - 1;\n"
        "    if (hint >= 0 && hi >= 1) {\n"
        "      // Walk from the remembered piece to the last piece whose start is at or before target.\n"
        "      // This is the same piece the halving search below lands on.\n"
        "      const last = hi - 1;\n"
        "      lo = hint > last ? last : hint;\n"
        "      while (lo < last && this.cumLen[lo + 1] <= target) lo++;\n"
        "      while (lo > 0 && this.cumLen[lo] > target) lo--;\n"
        "      hi = lo + 1;\n"
        "    } else {\n"
        "      while (lo < hi - 1) {\n"
        "        const mid = (lo + hi) >> 1;\n"
        "        if (this.cumLen[mid] <= target) lo = mid;\n"
        "        else hi = mid;\n"
        "      }\n"
        "    }\n"
        "    this.lastIdx = lo;\n", count=0)
    rep("  attackCd: number;\n  groundUntil: number;", "  attackCd: number;\n  seg: number;\n  groundUntil: number;")
    rep("      attackCd: 0.8,\n      groundUntil: 0,", "      attackCd: 0.8,\n      seg: 0,\n      groundUntil: 0,")
    rep("      const pt = this.path.pointAt(cr.s);\n      const nx = -pt.ty;\n      const ny = pt.tx;\n      cr.x = pt.x + nx * cr.lane;\n      cr.y = pt.y + ny * cr.lane;\n      cr.vx = cr.x - prevX;",
        "      const pt = this.path.pointAt(cr.s, cr.seg);\n      cr.seg = this.path.lastIdx;\n      const nx = -pt.ty;\n      const ny = pt.tx;\n      cr.x = pt.x + nx * cr.lane;\n      cr.y = pt.y + ny * cr.lane;\n      cr.vx = cr.x - prevX;")

open(p, 'w').write(s)
