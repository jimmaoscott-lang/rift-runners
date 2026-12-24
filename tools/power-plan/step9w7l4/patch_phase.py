#!/usr/bin/env python3
"""patch_phase.py ROOT: run once on the scratch Studio copy (W7-L4 brief, Dec 24, 2026). The Lab already knows the Power
Plan's phase rule (only light or true damage hurts a creature with `phase`; a tower with `breaksPhase` makes it solid for
that many seconds). This adds the three things the brief's rule needs:
1. A tower that cannot hurt a sand wraith does not aim at it (the Mirror Crab rule for lasers, turned round).
2. The Gamma Ray leaves no glow on a wraith that is not solid.
3. The robot counts the rule on a built level too (it only did inside a Power Plan run).
This is the draft of what stage 2 prewrites for the game and the Lab."""
import sys
R = sys.argv[1]
p = R + '/src/balance/sim.ts'; s = open(p).read()
if '_curDef' in s: print('already patched'); sys.exit(0)
a = """  private canTarget(cr: CreatureRuntime): boolean {
"""
assert s.count(a) == 1
s = s.replace(a, a + """    const cur = (this as any)._curDef;
    if (cur && (cr.cfg as any).phase && !(cr.phaseBrokenUntil > this.simClock)) {
      const t = this.getDefenderDef(cur.type)?.damageType;
      if (t !== 'laser' && t !== 'true') return false;
    }
""")
i = s.index('const behavior = this.getBehavior(def.type);')
j = s.rindex('for (const def of this.defenders) {', 0, i)
k = j + len('for (const def of this.defenders) {')
s = s[:k] + '\n      (this as any)._curDef = def;' + s[k:]
a = """            for (const cr of hits) {
              this.damageCreature(cr, p.dmg, { damageType: 'acid' });"""
assert s.count(a) == 1
s = s.replace(a, """            for (const cr of hits) {
              if ((cr.cfg as any).phase && !(cr.phaseBrokenUntil > this.simClock)) continue;
              this.damageCreature(cr, p.dmg, { damageType: 'acid' });""")
open(p, 'w').write(s)
p = R + '/src/balance/bot.ts'; b = open(p).read()
n = b.count('activePowerPlanCtx && cfg.phase'); assert n == 2, n
b = b.replace('activePowerPlanCtx && cfg.phase', 'cfg.phase')
open(p, 'w').write(b); print('patched')
