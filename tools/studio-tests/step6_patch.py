# Robot fix plan step 6: creature health spread behind env HPSPREAD (fraction, e.g. 0.08). Bosses and split children get none.
# Own random stream (seeded from the run seed) so word rolls and lanes do not shift.
import sys, re
p = sys.argv[1] + '/sim.ts'
s = open(p).read()
s = s.replace("    this.rng = createRng(input.seed ?? 1);\n",
 "    this.rng = createRng(input.seed ?? 1);\n    this.hpRng = createRng((((input.seed ?? 1) ^ 0x5bd1e995) >>> 0) || 7);\n", 1)
s = s.replace("  private readonly rng: () => number;\n", "  private readonly rng: () => number;\n  private readonly hpRng: () => number;\n", 1)
old = """  private spawnCreature(type: CreatureType, hpMult: number, startS = 0, startLane?: number) {
    // CanvasBattleEngine.ts lines 1700-1750
    const cfg = CREATURES[type];
    const diffCfg = DIFFICULTIES[this.difficulty] || DIFFICULTIES.normal;
    const levelScale = this.overrideBalanceScale ?? (this.level.balance?.[this.difficulty] ?? 1);
    const scaledHp = Math.max(
      1,
      Math.round(cfg.hp * hpMult * diffCfg.hpMult * levelScale * (this.dial.healthPct / 100))
    );"""
new = """  private spawnCreature(type: CreatureType, hpMult: number, startS = 0, startLane?: number, isSplitChild = false) {
    // CanvasBattleEngine.ts lines 1700-1750
    const cfg = CREATURES[type];
    const diffCfg = DIFFICULTIES[this.difficulty] || DIFFICULTIES.normal;
    const levelScale = this.overrideBalanceScale ?? (this.level.balance?.[this.difficulty] ?? 1);
    const SPREAD = Number((globalThis as any).process?.env?.HPSPREAD || 0);
    const spreadRoll = this.hpRng();
    const spread = (cfg.isBoss || isSplitChild || SPREAD <= 0) ? 1 : 1 + (spreadRoll * 2 - 1) * SPREAD;
    const scaledHp = Math.max(
      1,
      Math.round(cfg.hp * hpMult * diffCfg.hpMult * levelScale * (this.dial.healthPct / 100) * spread)
    );"""
assert old in s; s = s.replace(old, new, 1)
# split children: add flag
old2 = """            Math.min(0.95, Math.max(0.02, cr.s)),
            Math.max(-24, Math.min(24, cr.lane + offset))
          );"""
assert s.count(old2) == 1
s = s.replace(old2, """            Math.min(0.95, Math.max(0.02, cr.s)),
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true
          );""")
open(p, 'w').write(s)
print('patched')
