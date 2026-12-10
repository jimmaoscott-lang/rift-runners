# patch_pin.py ROOT : Harpoon pin (brief rule, env-gated for testing). A Harpoon hit on a flier (not a boss) holds it
# in place for PIN_T seconds (default 1.5); the same creature can be pinned again after PIN_CD seconds (default 4).
# PIN_T=0 turns it off. Lab only.
import sys
root = sys.argv[1]; p = f'{root}/src/balance/sim.ts'; t = open(p).read()
a = "    if (ownerCfg?.airOnly && !isFlying) return;\n"
assert t.count(a) == 1
t = t.replace(a, a + """    if (ownerCfg?.id === 'harpoon' && isFlying && !cfg.isBoss && PIN_T > 0 && !((cr as any).pinNext > this.simClock)) {
      (cr as any).pinnedUntil = this.simClock + PIN_T;
      (cr as any).pinNext = this.simClock + PIN_CD;
      this.recordSupport('harpoon', cr);
    }
""")
a = "      cr.s += cr.speed * cr.slowMult * dashMult * PATH_UNIT_FACTOR * dt;\n"
assert t.count(a) == 1
t = t.replace(a, "      if (!((cr as any).pinnedUntil > this.simClock)) cr.s += cr.speed * cr.slowMult * dashMult * PATH_UNIT_FACTOR * dt;\n")
a = "const PATH_UNIT_FACTOR = 0.055;"
t = t.replace(a, a + "\nconst PIN_T = Number(process.env.PIN_T ?? 1.5);\nconst PIN_CD = Number(process.env.PIN_CD ?? 4);", 1)
open(p, 'w').write(t); print('ok pin')

# Harpoon aims at fliers first (FLIERS_FIRST=0 turns it off): among targets in range, fliers come first.
t = open(p).read()
a = """          const primary = inRange[0] || null;
          if (primary) {
            def.cd = 1 / (st.rate || 0.72);"""
assert t.count(a) == 1
t = t.replace(a, """          if (def.type === 'harpoon' && process.env.FLIERS_FIRST !== '0') { const fl = inRange.filter((c) => this.isCreatureFlying(c)); if (fl.length) inRange.splice(0, inRange.length, ...fl, ...inRange.filter((c) => !this.isCreatureFlying(c))); }
          const primary = inRange[0] || null;
          if (primary) {
            def.cd = 1 / (st.rate || 0.72);""")
open(p, 'w').write(t); print('ok fliers first')
