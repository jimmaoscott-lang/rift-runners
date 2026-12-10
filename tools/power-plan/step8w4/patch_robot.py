# patch_robot.py ROOT : the robot counts a tower's air bonus when it scores towers against fliers (it did not;
# the Harpoon's 1.6x on fliers was invisible to it). Lab only.
import sys
root = sys.argv[1]; p = f'{root}/src/balance/bot.ts'; t = open(p).read()
a = "  let mult = Math.max(0.22, armorFactor * typeFactor);\n  if (activePowerPlanCtx && dType === 'frost' && cfg.frostWeak) {\n"
assert t.count(a) == 1
t = t.replace(a, "  let mult = Math.max(0.22, armorFactor * typeFactor);\n  if (cfg.flying && (def as any)?.airBonus) mult *= (def as any).airBonus;\n  if (activePowerPlanCtx && dType === 'frost' && cfg.frostWeak) {\n")
open(p, 'w').write(t); print('ok robot airBonus')
