# S-152B prewrite (the Balance Lab: src/balance/sim.ts). Usage: python3 -I s152_sim.py STUDIO_ROOT
# The same rules as the engine, read from FROSTFANG_RULES in level1.ts. Real-level version of step7/patch_sim.py.
import sys
p = sys.argv[1] + '/src/balance/sim.ts'; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a))
    s = s.replace(a, b)
rep("  FORGE_CONFIG,\n", "  FORGE_CONFIG,\n  FROSTFANG_RULES,\n")
rep("interface DefenderRuntime {\n  id: string;\n", "interface DefenderRuntime {\n  id: string;\n  /** S-152B Frost Breath: the tower does nothing until the sim clock passes this. */\n  frozenUntil?: number;\n")
rep("interface CreatureRuntime {\n  id: string;\n", "interface CreatureRuntime {\n  id: string;\n  /** S-152B Frost Ward: seconds of ice shell left (adds armor; any fire hit melts it). */\n  frostWard?: number;\n")
rep("      !(this.powerPlanRules && cr.groundUntil > this.simClock)",
    "      // S-152B: the Frostfang Wyrm is on the ground during a swoop and after its wing is torn (real levels too).\n      !((this.powerPlanRules || cr.type === 'frostwyrm') && cr.groundUntil > this.simClock)")
rep("    const shieldArmor = cr.shieldTimer > 0 ? 0.25 : 0;",
    "    // S-152B: a Frost Ward counts like a shield (the two do not stack).\n    const shieldArmor = cr.shieldTimer > 0 || (cr.frostWard || 0) > 0 ? FROSTFANG_RULES.wardArmor : 0;")
rep("    if (dType === 'fire') {\n      cr.burnTimer = Math.max(cr.burnTimer, 2.0);",
    "    if (dType === 'fire') {\n      // S-152B: any fire hit melts a Frost Ward.\n      cr.frostWard = 0;\n      cr.burnTimer = Math.max(cr.burnTimer, 2.0);")
rep("      if (cr.shieldTimer > 0) {\n        cr.shieldTimer = Math.max(0, cr.shieldTimer - dt);",
    "      if ((cr.frostWard || 0) > 0) cr.frostWard = Math.max(0, (cr.frostWard || 0) - dt);\n      if (cr.shieldTimer > 0) {\n        cr.shieldTimer = Math.max(0, cr.shieldTimer - dt);")
W = r"""      } else if (crCfg.frostWard) {
        // S-152B Frost Witch: Frost Ward on up to 3 nearby creatures (the boss first, then the toughest).
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = FROSTFANG_RULES.wardEvery;
          const auraR = FROSTFANG_RULES.wardRange * RANGE_UNIT_PX;
          const allies = this.creatures
            .filter((a) => a.alive && a !== cr && !a.cfg.frostWard && within(a.x - cr.x, a.y - cr.y, auraR))
            .sort((a, b) => (b.cfg.isBoss ? 1 : 0) - (a.cfg.isBoss ? 1 : 0) || b.maxHp - a.maxHp)
            .slice(0, FROSTFANG_RULES.wardCount);
          for (const ally of allies) {
            ally.frostWard = Math.max(ally.frostWard || 0, FROSTFANG_RULES.wardSeconds);
          }
        }
      } else if (cr.type === 'frostwyrm') {
        // S-152B The Frostfang Wyrm: Frost Breath freezes the closest tower in reach (not traps) and it swoops to
        // the ground; under 3/4 health it lands for good; at 2/3 and 1/3 health it calls 2 Frost Witches.
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          const reach = FROSTFANG_RULES.breathRange * RANGE_UNIT_PX;
          let best: DefenderRuntime | null = null;
          let bestD = Infinity;
          for (const d of this.defenders) {
            if (this.getBehavior(d.type) === 'spike' || (d.frozenUntil || 0) > this.simClock) continue;
            const dd = Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y);
            if (dd <= reach && dd < bestD) {
              bestD = dd;
              best = d;
            }
          }
          if (best) {
            best.frozenUntil = this.simClock + FROSTFANG_RULES.breathFreeze;
            cr.abilityCd = FROSTFANG_RULES.breathEvery;
            cr.groundUntil = Math.max(cr.groundUntil, this.simClock + FROSTFANG_RULES.swoopSeconds);
          }
        }
        const frac = cr.hp / Math.max(1, cr.maxHp);
        if (frac < FROSTFANG_RULES.landAt) cr.groundUntil = Infinity;
        const calls = FROSTFANG_RULES.callCount;
        if (
          (cr.summonsUsed === 0 && frac < FROSTFANG_RULES.callAt[0]) ||
          (cr.summonsUsed === calls && frac < FROSTFANG_RULES.callAt[1])
        ) {
          cr.summonsUsed += calls;
          for (let k = 0; k < calls; k++) {
            this.spawnCreature('frostwitch', FROSTFANG_RULES.callHp, Math.max(0.01, cr.s - 0.02), k === 0 ? -18 : 18);
          }
        }
"""
rep("      } else if (cr.type === 'ironwarden') {\n        // Iron Warden boss: Iron Aegis shield slam", W + "      } else if (cr.type === 'ironwarden') {\n        // Iron Warden boss: Iron Aegis shield slam")
rep("      this.curDef = def;\n      const defCfg = this.getDefenderDef(def.type);",
    "      this.curDef = def;\n      // S-152B Frost Breath: a frozen tower does nothing until it thaws.\n      if ((def.frozenUntil || 0) > this.simClock) continue;\n      const defCfg = this.getDefenderDef(def.type);")
rep("    for (const grp of waveDef.groups) {\n      const startAt = grp.delay !== undefined ? Math.max(0.6, grp.delay) : t;",
    "    for (const grp of waveDef.groups) {\n      // S-152B: a finalOnly group (the Frostfang Wyrm) comes only in the Final Wave.\n      if (grp.finalOnly && !this.finalWave) continue;\n      const startAt = grp.delay !== undefined ? Math.max(0.6, grp.delay) : t;")
open(p, 'w').write(s); print('sim patched')
