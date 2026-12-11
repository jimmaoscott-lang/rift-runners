# patch_laser.py ROOT: in the Lab (sim.ts), a laser tower never aims at a creature it cannot hurt (laserResist 1, the
# Mirror Crab). Without this the beam locks onto a Mirror Crab and does nothing until it leaves range. LASERSKIP=0 turns it off.
import sys
p = sys.argv[1] + '/src/balance/sim.ts'
s = open(p).read()
old = """          if (st.beamRamp) {
            let target: CreatureRuntime | null = null;"""
new = """          if (st.beamRamp) {
            let target: CreatureRuntime | null = null;
            const laserSkip = (cr: CreatureRuntime) =>
              process.env.LASERSKIP !== '0' && this.getDefenderDef(def.type)?.damageType === 'laser' && (cr.cfg.laserResist || 0) >= 1;"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = """                  cr.id === def.beamTargetId &&
                  within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)"""
assert s.count(old2) == 1
s = s.replace(old2, """                  cr.id === def.beamTargetId &&
                  !laserSkip(cr) &&
                  within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)""")
old3 = """                    cr.alive &&
                    this.canTarget(cr) &&
                    within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
                ),
                def.targetMode
              );
              target = inRange[0] || null;"""
assert s.count(old3) >= 1, s.count(old3)
i = s.index(new); j = s.index(old3, i)
s = s[:j] + old3.replace("this.canTarget(cr) &&", "this.canTarget(cr) &&\n                    !laserSkip(cr) &&", 1) + s[j + len(old3):]
open(p, 'w').write(s); print('patched')
