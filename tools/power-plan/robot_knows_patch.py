"""Power Plan step 2 rerun (Dec 5): the robot learns the second answers (rule 7: a player reads the card).
Run after second_answers_patch.py. Scratch bot.ts only.
- Tesla Spire picks Overcharge Beam (b) about 72% of the time when the level has heavy armor, as the Rail does.
- Net Launcher picks Grounding Nets (a) about 78% of the time when the level has fliers.
- Overcharge Beam counts as an armor answer and a heavy-armor answer."""
T = '/home/claude/tests/scratch/src/balance/bot.ts'
s = open(T).read()
a = "  if (beh(type) === 'tesla') {\n    if (anyBoss && rng() < 0.45) return 'b';"
assert a in s
s = s.replace(a, "  if (type === 'tesla' && anyHeavyArmor) return rng() < 0.72 ? 'b' : 'a';\n  if (type === ('net' as any) && levelThreats.some((t) => t.hasFlying)) return rng() < 0.78 ? 'a' : 'b';\n" + a, 1)
for fn in ('isArmorAnswerGene', 'isHeavyArmorAnswerGene'):
    k = f"function {fn}(g: InternalTowerGene): boolean {{\n  return beh(g.type) === 'rail' ||"
    assert k in s, fn
    s = s.replace(k, f"function {fn}(g: InternalTowerGene): boolean {{\n  return (g.type === 'tesla' && g.spec === 'b') || beh(g.type) === 'rail' ||", 1)
open(T, 'w').write(s)
print('robot patched')
