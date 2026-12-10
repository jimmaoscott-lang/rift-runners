# Lab-only patch for a SCRATCH copy of the Studio's src/balance/sim.ts (W3-L6 brief, Dec 10, 2026).
# Models the brief's draft boss rules so the robot can play them: Frost Witch "Frost Ward", fire melts the ward,
# the Frostfang Wyrm's Frost Breath (freezes the closest tower) and its Witch calls at 2/3 and 1/3 health.
# Usage: python3 patch_sim.py /home/claude/tests/scratch/src/balance/sim.ts   (env knobs read at run time, see WARD_*, BREATH_*)
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
rep("const shieldArmor = cr.shieldTimer > 0 ? 0.25 : 0;",
    "const shieldArmor = cr.shieldTimer > 0 || (cr as any).frostWard > 0 ? 0.25 : 0;")
rep("    if (dType === 'fire') {\n      cr.burnTimer = Math.max(cr.burnTimer, 2.0);",
    "    if (dType === 'fire') {\n      if (!process.env.NOMELT) (cr as any).frostWard = 0;\n      cr.burnTimer = Math.max(cr.burnTimer, 2.0);")
rep("      if (cr.shieldTimer > 0) {\n        cr.shieldTimer = Math.max(0, cr.shieldTimer - dt);",
    "      if ((cr as any).frostWard > 0) (cr as any).frostWard = Math.max(0, (cr as any).frostWard - dt);\n      if (cr.shieldTimer > 0) {\n        cr.shieldTimer = Math.max(0, cr.shieldTimer - dt);")
W = r"""      } else if (crCfg.shieldsOthers) {
        // W3-L6 draft: Frost Witch "Frost Ward" on up to 3 nearby allies (boss first)
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = Number(process.env.WARD_CD || 4);
          const auraR = Number(process.env.WARD_R || 3) * RANGE_UNIT_PX;
          const allies = this.creatures
            .filter((a) => a.alive && a !== cr && !a.cfg.shieldsOthers && !(process.env.WARD_NOBOSS && a.cfg.isBoss) && !(process.env.WARD_GROUND && this.isCreatureFlying(a) && !a.cfg.isBoss) && within(a.x - cr.x, a.y - cr.y, auraR))
            .sort((a, b) => (b.cfg.isBoss ? 1 : 0) - (a.cfg.isBoss ? 1 : 0) || b.maxHp - a.maxHp)
            .slice(0, 3);
          for (const ally of allies) (ally as any).frostWard = Math.max((ally as any).frostWard || 0, Number(process.env.WARD_T || 3.5));
        }
      } else if (cr.type === 'frostwyrm') {
        // W3-L6 draft: Frost Breath freezes the closest tower in reach; calls 2 Frost Witches at 2/3 and 1/3 health
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0 && !process.env.NOBREATH) {
          const reach = Number(process.env.BREATH_R || 4) * RANGE_UNIT_PX;
          let best: any = null; let bd = Infinity;
          for (const d of this.defenders) {
            if (this.getBehavior(d.type) === 'spike') continue;
            const dd = Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y);
            if (dd <= reach && dd < bd && !((d as any).frozenUntil > this.simClock)) { bd = dd; best = d; }
          }
          if (best) { best.frozenUntil = this.simClock + Number(process.env.BREATH_T || 2.5); cr.abilityCd = Number(process.env.BREATH_CD || 9); }
        }
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const calls = process.env.NOCALL ? 0 : Number(process.env.CALL_N || 2);
        if (calls > 0 && ((cr.summonsUsed === 0 && frac < 0.67) || (cr.summonsUsed === calls && frac < 0.34))) {
          cr.summonsUsed += calls;
          for (let k = 0; k < calls; k++) this.spawnCreature('frostwitch' as any, Number(process.env.CALL_HP || 1.6), Math.max(0.01, cr.s - 0.02), k === 0 ? -18 : 18);
        }
"""
rep("      } else if (cr.type === 'ironwarden') {", W + "      } else if (cr.type === 'ironwarden') {")
rep("      this.curDef = def;\n      const defCfg = this.getDefenderDef(def.type);",
    "      this.curDef = def;\n      if ((def as any).frozenUntil > this.simClock) continue;\n      const defCfg = this.getDefenderDef(def.type);")
open(p, 'w').write(s); print('patched')
# Part 2 (same session): the Wyrm swoops to the ground for SWOOP_T seconds each time it breathes (ground towers can hit it).
s = open(p).read()
def rep2(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
rep2("      !(this.powerPlanRules && cr.groundUntil > this.simClock)",
     "      !((this.powerPlanRules || cr.type === ('frostwyrm' as any)) && cr.groundUntil > this.simClock)")
rep2("cr.abilityCd = Number(process.env.BREATH_CD || 9); }",
     "cr.abilityCd = Number(process.env.BREATH_CD || 9); if (!process.env.NOSWOOP) cr.groundUntil = this.simClock + Number(process.env.SWOOP_T || 3); }")
open(p, 'w').write(s); print('patched part 2')
# Part 3 (same session): a group marked finalOnly (the Wyrm) spawns only in the final wave, never in extra or bonus waves.
s = open(p).read()
rep2("    for (const grp of waveDef.groups) {\n      const startAt",
     "    for (const grp of waveDef.groups) {\n      if ((grp as any).finalOnly && !this.finalWave) continue;\n      const startAt")
open(p, 'w').write(s); print('patched part 3')
# Part 4 (same session): LAND_AT (0 to 1): below that share of health the Wyrm lands for good (a ground creature from then on).
s = open(p).read()
rep2("        const frac = cr.hp / Math.max(1, cr.maxHp);\n",
     "        const frac = cr.hp / Math.max(1, cr.maxHp);\n        if (process.env.LAND_AT && frac < Number(process.env.LAND_AT)) cr.groundUntil = Infinity;\n")
open(p, 'w').write(s); print('patched part 4')
