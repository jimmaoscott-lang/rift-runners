# Lab-only patch (W5-L4 brief, Dec 17): the Rock Charger's charge and the Shock Trap's stun in the scratch sim.ts.
import sys,re
p=sys.argv[1]; s=open(p).read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (a[:60], s.count(a)); s=s.replace(a,b)
# 1. charge rules
rep("interface DefenderRuntime {", """// W5-L4 (Lab draft): Rock Charger charge. A shot (not a DoT tick) starts a sprint; a stun or a Golem hold ends it.
export const CHARGE_RULES = { sprintSeconds: Number(process.env.CH_SPRINT ?? 2), speedMult: Number(process.env.CH_MULT ?? 2), restSeconds: Number(process.env.CH_REST ?? 3), dotStarts: process.env.CH_DOT === '1' };
interface DefenderRuntime {""")
# start the charge in damageCreature, after the zap-immune return
rep("    if (dType === 'electric' && zapCannotHurt(cfg)) return;\n",
"""    if (dType === 'electric' && zapCannotHurt(cfg)) return;
    if ((cfg as any).charges && !process.env.NO_CHARGE && (!opts?.isDot || CHARGE_RULES.dotStarts) && !((cr as any).chargeT > 0) && !((cr as any).chargeRest > 0) && !(cr.freezeTimer > 0)) {
      (cr as any).chargeT = CHARGE_RULES.sprintSeconds; (globalThis as any).__chg = ((globalThis as any).__chg || 0) + 1;
    }
""")
# timers + stun ends it
rep("""      if (cr.freezeTimer > 0) {
        cr.freezeTimer = Math.max(0, cr.freezeTimer - dt);
        continue;
      }
""","""      if ((cr as any).chargeT > 0 && (cr.freezeTimer > 0 || cr.heldBy)) { (cr as any).chargeT = 0; (cr as any).chargeRest = CHARGE_RULES.restSeconds; (globalThis as any).__stop = ((globalThis as any).__stop || 0) + 1; }
      if ((cr as any).chargeT > 0) { (cr as any).chargeT -= dt; if ((cr as any).chargeT <= 0) { (cr as any).chargeT = 0; (cr as any).chargeRest = CHARGE_RULES.restSeconds; } }
      else if ((cr as any).chargeRest > 0) (cr as any).chargeRest = Math.max(0, (cr as any).chargeRest - dt);
      if (cr.freezeTimer > 0) {
        cr.freezeTimer = Math.max(0, cr.freezeTimer - dt);
        continue;
      }
""")
rep("const dashMult = cr.dashTimer > 0 ? 1.85 : 1;","const dashMult = (cr.dashTimer > 0 ? 1.85 : 1) * ((cr as any).chargeT > 0 ? CHARGE_RULES.speedMult : 1);")
# 2. spike branch: owner damage type (zap for the Shock Trap) and the stun every freezeEvery
rep("""            this.damageCreature(cr, (st.dps || 12) * rateBoost * dt, {
              damageType: 'physical',""","""            this.damageCreature(cr, (st.dps || 12) * rateBoost * dt, {
              damageType: (this.getDefenderDef(def.type) as any).damageType || 'physical',""")
rep("""      } else if (behavior === 'gravity') {
        // Gravity Snare""","""        // W5-L4 Shock Trap: every freezeEvery seconds, stun every ground creature in the field (slow resist does not cut it; bosses 0.45).
        if (st.freezeEvery && st.freezeTime) {
          def.freezeCd -= dt * rateBoost;
          if (def.freezeCd <= 0) {
            const stunR = (st.radius || 2.2) * RANGE_UNIT_PX;
            const hit = this.creatures.filter((cr) => cr.alive && !this.isCreatureFlying(cr) && within(cr.x - def.pad.x, cr.y - def.pad.y, stunR));
            if (hit.length > 0) {
              def.freezeCd = st.freezeEvery;
              for (const cr of hit) {
                const dur = st.freezeTime * (cr.cfg.isBoss ? 0.45 : 1);
                cr.freezeTimer = Math.max(cr.freezeTimer, dur);
                this.recordSupport(def.type, cr);
              }
            }
          }
        }
      } else if (behavior === 'gravity') {
        // Gravity Snare""")
open(p,'w').write(s); print('patched')
