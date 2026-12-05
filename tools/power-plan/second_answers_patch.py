"""Power Plan step 2 rerun (Dec 5): model the second answers in the scratch sim (never the Studio repo).
Run after w4_patch.py.
- Overcharge Beam (Tesla specialty with beamRamp) pierces armor. Only the Tesla itself, not Laser stand-ins.
- Grounding Nets (Net Launcher specialty A, stats groundsAir / groundEvery): a flier inside the net's reach is
  pulled to the ground for groundsAir seconds, at most once every groundEvery seconds. While grounded it counts
  as a ground creature for every tower (ground-only towers, traps, Golem holds, gravity) and loses air rules.
"""
import re
T = '/home/claude/tests/scratch/src/balance/sim.ts'
s = open(T).read()

# 1. one helper for "is this creature flying right now"
s = s.replace("\nclass HeadlessBattleSim", "\nfunction __fly(cr: any): boolean { return Boolean((CREATURES as any)[cr.type].flying) && !((cr.__groundUntil || 0) > (cr.__simT || 0)); }\nclass HeadlessBattleSim", 1)
assert '__fly(cr: any)' in s, 'class anchor'

# 2. creature-level flying checks use the helper
n0 = s.count('CREATURES[cr.type].flying') + s.count('CREATURES[c.type].flying') + s.count('CREATURES[p.target.type].flying')
s = re.sub(r"CREATURES\[(cr|c|p\.target)\.type\]\.flying", r"__fly(\1)", s)
# visual line offsets for the Rail stay as they were (primary / cand)
# damageCreature and gravity use cfg.flying with cr in scope
s = s.replace("    if (__o?.groundOnly && cfg.flying) return;\n    if (__o?.airOnly && !cfg.flying) return;",
              "    if (__o?.groundOnly && __fly(cr)) return;\n    if (__o?.airOnly && !__fly(cr)) return;", 1)
s = s.replace("    if (__o?.airBonus && cfg.flying) dmg = dmg * __o.airBonus;", "    if (__o?.airBonus && __fly(cr)) dmg = dmg * __o.airBonus;", 1)
s = s.replace("          if (cfg.flying && !st.hitsAir) continue;", "          if (__fly(cr) && !st.hitsAir) continue;", 1)

# 3. sim clock stamped on every creature each tick (cheap), before the defender loop
a = "    const rateBoost = this.rallyTimer > 0 ? 2 : 1;\n    const __all = this.creatures;"
assert a in s, 'loop start'
s = s.replace(a, "    (this as any).__t = ((this as any).__t || 0) + dt; for (const __c of this.creatures) (__c as any).__simT = (this as any).__t;\n" + a, 1)

# 4. Grounding Nets inside the frost behavior (Net Launcher uses it)
f = "            const crCfg = CREATURES[cr.type];\n            if (!crCfg.frostproof) {"
assert f in s, 'frost'
s = s.replace(f, """            const crCfg = CREATURES[cr.type];
            if ((st as any).groundsAir && crCfg.flying && !((cr as any).__groundNext > (this as any).__t)) {
              (cr as any).__groundUntil = (this as any).__t + (st as any).groundsAir;
              (cr as any).__groundNext = (this as any).__t + ((st as any).groundEvery || 5);
              (globalThis as any).__G = ((globalThis as any).__G || 0) + 1;
            }
            if (!crCfg.frostproof) {""", 1)

# 5. Overcharge Beam pierces armor (Tesla only)
o = "              this.damageCreature(target, hitDmg, { damageType: 'electric' });"
assert o in s, 'beam'
s = s.replace(o, "              this.damageCreature(target, hitDmg, { damageType: 'electric', armorPierce: def.type === 'tesla' });", 1)
open(T, 'w').write(s)
print('flying checks swapped', n0, '| left', len(re.findall(r"CREATURES\[\w+\.type\]\.flying", s)))
