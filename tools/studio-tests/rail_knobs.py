"""Adds test knobs to a SCRATCH copy of the Studio sim (never the Studio repo). Usage: python3 -I rail_knobs.py /home/claude/tests/scratch/src/balance/sim.ts
Knobs (set on globalThis by rail_stack.ts, allcells_rail.ts, diag2_rail.ts from env):
  __railCost(type, countOnField, cost)  RAIL_STEP (+ per Rail already on field), STEP_DIFFS
  __railFalloff                         RAIL_FALLOFF (pierce damage x falloff^k instead of flat 0.85)
  __igniteDelay, __burnMult             IGNITE (Wildfire burn waits this many seconds of foam), BURNMULT"""
import sys
p = sys.argv[1]; s = open(p).read()
s = s.replace("""        if (this.crystals < cfg.cost) {
          remaining.push(action);
          blockedByBudget = true;
          continue;
        }
        const pad = this.resolvePadForPlan(item);""", """        const __rc = (globalThis as any).__railCost ? (globalThis as any).__railCost(item.type, this.defenders.filter((d) => d.type === item.type).length, cfg.cost) : cfg.cost;
        if (this.crystals < __rc) {
          remaining.push(action);
          blockedByBudget = true;
          continue;
        }
        const pad = this.resolvePadForPlan(item);""", 1)
s = s.replace("""        const def = this.placeDefender(pad, item.type, action.planIndex, item.targetMode);
        this.defendersByPlan.set(action.planIndex, def);
        spent += cfg.cost;""", """        const def = this.placeDefender(pad, item.type, action.planIndex, item.targetMode);
        this.crystals -= (__rc - cfg.cost); def.spent += (__rc - cfg.cost);
        this.defendersByPlan.set(action.planIndex, def);
        spent += __rc;""", 1)
s = s.replace("""              const hitDmg = idx === 0 ? baseDmg : Math.round(baseDmg * 0.85);
              this.damageCreature(cr, hitDmg, {""", """              const __f = (globalThis as any).__railFalloff;
              const hitDmg = idx === 0 ? baseDmg : (__f !== undefined ? Math.round(baseDmg * Math.pow(__f, idx)) : Math.round(baseDmg * 0.85));
              this.damageCreature(cr, hitDmg, {""", 1)
s = s.replace("""        if (cr.foamTimer <= 0) {
          cr.foamSlow = 0;
          cr.foamBurnDps = 0;
          if (cr.slowTimer <= 0) cr.slowMult = 1;
        } else {""", """        if (cr.foamTimer <= 0) {
          cr.foamSlow = 0;
          cr.foamBurnDps = 0;
          (cr as any).__foamAge = 0;
          if (cr.slowTimer <= 0) cr.slowMult = 1;
        } else {
          (cr as any).__foamAge = ((cr as any).__foamAge || 0) + dt;""", 1)
s = s.replace("""          if (cr.foamBurnDps > 0) {
            this.damageCreature(cr, cr.foamBurnDps * dt, {""", """          if (cr.foamBurnDps > 0 && ((cr as any).__foamAge || 0) >= ((globalThis as any).__igniteDelay || 0)) {
            this.damageCreature(cr, cr.foamBurnDps * dt * ((globalThis as any).__burnMult || 1), {""", 1)
open(p, 'w').write(s); print('knobs:', s.count('__rc'), s.count('__railFalloff'), s.count('__igniteDelay'))
