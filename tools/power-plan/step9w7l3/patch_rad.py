#!/usr/bin/env python3
"""patch_rad.py ROOT: run once on the scratch Studio copy. Adds the Gamma Ray's glow to the scratch src/balance/sim.ts
(W7-L3 brief, Dec 23, 2026). A tower whose level stats carry glowDps and glowSec fires like an Acid Sprayer (behavior
'acid': ground only, the hit ignores armor) but strips no armor. Each creature it hits glows for glowSec seconds and
loses glowDps health a second wherever it walks, so the Lab counts the damage that goes on after the tower. A second ray
does not stack a second glow (strongest dps, longest time). The ray aims first at a creature in reach that is not glowing.
This is the draft of the rule stage 2 prewrites for game and Lab."""
import sys
p = sys.argv[1] + '/src/balance/sim.ts'
s = open(p).read()
if 'glowDps' in s: print('already patched'); sys.exit(0)
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
# 1. the shot carries the glow, and strips no armor
rep("              armorShred: st.armorShred || 2.5,\n            });",
    "              armorShred: (st as any).glowDps ? 0 : st.armorShred || 2.5,\n              ...({ glowDps: (st as any).glowDps, glowSec: (st as any).glowSec } as any),\n            });")
# 2. aim: a creature that is not glowing first
i = s.index("} else if (behavior === 'acid') {"); j = s.index("const target = inRange[0] || null;", i)
s = s[:j] + "const target = ((st as any).glowDps ? inRange.find((c) => !((c as any).glowUntil > this.simClock + 0.5)) : null) || inRange[0] || null;" + s[j + len("const target = inRange[0] || null;"):]
# 3. the hit
rep("          const shredSec = p.armorShred || 2.5;\n",
    "          const glow = (p as any).glowDps as number | undefined;\n          const shredSec = glow ? 0 : p.armorShred || 2.5;\n          const mark = (cr: CreatureRuntime) => { if (glow && cr.alive) { (cr as any).glowUntil = Math.max((cr as any).glowUntil || 0, this.simClock + ((p as any).glowSec || 5)); (cr as any).glowDps = Math.max((cr as any).glowUntil > this.simClock ? (cr as any).glowDps || 0 : 0, glow); (cr as any).glowSrc = p.owner?.type ?? 'gammaray'; } };\n")
rep("""                this.damageCreature(cr, p.dmg, {
                  damageType: 'acid',
                  armorShred: shredSec,
                  corrode: shredSec,
                });
""", """                this.damageCreature(cr, p.dmg, {
                  damageType: 'acid',
                  armorShred: shredSec,
                  corrode: shredSec,
                });
                mark(cr);
""")
rep("""            this.damageCreature(p.target, p.dmg, {
              damageType: 'acid',
              armorShred: shredSec,
              corrode: shredSec,
            });
""", """            this.damageCreature(p.target, p.dmg, {
              damageType: 'acid',
              armorShred: shredSec,
              corrode: shredSec,
            });
            mark(p.target);
""")
# 3b. A ray that is not ground only also aims at fliers and marks them (the Acid Sprayer's code skips every flier).
i = s.index("} else if (behavior === 'acid') {")
a_ = "                !this.isCreatureFlying(cr) &&\n"
j = s.index(a_, i); assert j - i < 600
s = s[:j] + "                (((st as any).glowDps && !this.getDefenderDef(def.type)?.groundOnly) || !this.isCreatureFlying(cr)) &&\n" + s[j + len(a_):]
rep("if (!cr.alive || this.isCreatureFlying(cr)) continue;\n              if (within(cr.x - p.tx, cr.y - p.ty, p.splashRadius)) {\n                this.damageCreature(cr, p.dmg, {\n                  damageType: 'acid',",
    "if (!cr.alive || (this.isCreatureFlying(cr) && !glowAir)) continue;\n              if (within(cr.x - p.tx, cr.y - p.ty, p.splashRadius)) {\n                this.damageCreature(cr, p.dmg, {\n                  damageType: 'acid',")
rep("} else if (p.target.alive && !this.isCreatureFlying(p.target)) {\n            this.damageCreature(p.target, p.dmg, {\n              damageType: 'acid',",
    "} else if (p.target.alive && (glowAir || !this.isCreatureFlying(p.target))) {\n            this.damageCreature(p.target, p.dmg, {\n              damageType: 'acid',")
rep("const glow = (p as any).glowDps as number | undefined;\n", "const glow = (p as any).glowDps as number | undefined;\n          const glowAir = Boolean(glow && p.owner && !this.getDefenderDef(p.owner.type)?.groundOnly);\n")
# 4. the glow goes on wherever the creature walks
rep("""      if (cr.burnTimer > 0) {
        cr.burnTimer = Math.max(0, cr.burnTimer - dt);
      }
""", """      if (cr.burnTimer > 0) {
        cr.burnTimer = Math.max(0, cr.burnTimer - dt);
      }
      if ((cr as any).glowUntil > this.simClock) {
        this.damageCreature(cr, ((cr as any).glowDps || 0) * dt, { damageType: 'true', isDot: true, source: (cr as any).glowSrc });
        if (!cr.alive) continue;
      }
""")
open(p, 'w').write(s); print('patched')

# 5. The robot learns the glow. It rates a tower from dmg x rate, so it rated the ray near the bottom and never bought it
# (0 of 200 random plans). The glow's damage counts at 0.4 when there are several creatures to mark (a pack), and at
# 0.3 against one creature (the ray then re-marks the one that is already glowing).
p = sys.argv[1] + '/src/balance/bot.ts'
s = open(p).read()
if 'glowDps' not in s:
    rep("  if (st.burnDps) dps += st.burnDps * 0.5;\n", "  if (st.burnDps) dps += st.burnDps * 0.5;\n  if (st.glowDps) dps += st.glowDps * (st.glowSec || 5) * (st.rate || 1) * (pack ? 0.4 : 0.3);\n")
    open(p, 'w').write(s); print('robot patched')
