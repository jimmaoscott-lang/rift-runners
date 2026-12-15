# patch_lab.py ROOT: W5-L1 brief Lab rules on a scratch Studio copy (Lab only, never the Studio repo).
# 1 fireproof: fireResist >= 1 means fire does nothing (no damage, no burn, so fire never stops regrowth).
# 2 frostStopsRegen: a frost hit (Cryo Cannon, Frost Totem) stops that creature's regrowth for 2 seconds.
# 3 bridgePolys: no trail defender (Spike Pit, Golem, Gravity Snare, Poison Fog, foam) on a bridge; robot and sim.
import sys, re
root = sys.argv[1]
p = f'{root}/src/balance/sim.ts'; s = open(p).read()
a = "    if (dType === 'fire') {\n      typeResist = cfg.fireResist || 0;\n"
assert s.count(a) == 1
s = s.replace(a, a + "      if (typeResist >= 1) return; // W5-L1 brief: fireproof\n")
b = "    if (dType === 'fire') {\n      // S-152B: any fire hit melts a Frost Ward."
assert s.count(b) == 1
s = s.replace(b, "    if (dType === 'frost' && (cfg as any).frostStopsRegen) cr.corrodeTimer = Math.max(cr.corrodeTimer, 2.0); // W5-L1 brief\n" + b)
c = "      if (nearest.s < TRAIL_MIN_PROGRESS) {\n        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Too close to Rift', kind: 'trail' };\n      }\n"
assert s.count(c) == 1
s = s.replace(c, c + "      if (((this.level as any).bridgePolys || []).some((bp: any) => this.isInsideNoBuildPoly(px, py, bp.points, 0))) {\n        return { x: px, y: py, s: nearest.s, valid: false, reason: 'Not on the bridge', kind: 'trail' };\n      }\n")
open(p, 'w').write(s)
p = f'{root}/src/balance/bot.ts'; s = open(p).read()
d = "    if (nearest.s < TRAIL_MIN_PROGRESS) return { valid: false, x: px, y: py, pathS: nearest.s };\n"
assert s.count(d) == 1
s = s.replace(d, d + "    if (((level as any).bridgePolys || []).some((bp: any) => isInsideNoBuildPoly(px, py, bp.points, 0))) return { valid: false, x: px, y: py, pathS: nearest.s };\n")
open(p, 'w').write(s)
print('patched')
