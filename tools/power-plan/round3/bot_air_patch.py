# Fix round 3 (Dec 7, 2026): the robot's air answer must really hurt each flier (Power Plan rules only).
# Before: any tower that can shoot up and whose behavior resist is low counted, so a laser tower counted as the
# answer to a laser-proof flier (Prism Drake) and an arrow tower to an armored one. Now, under Power Plan rules,
# every flier in the wave needs a tower whose damage table (towerDamageMult: armor, resists, laser-proof, air bonus)
# is 0.5 or more; if one is missing, the robot adds an air tower chosen for the fliers still unanswered.
# Built levels (no Power Plan context) are unchanged. Usage: python3 -I bot_air_patch.py STUDIO_ROOT
import sys
p = f'{sys.argv[1]}/src/balance/bot.ts'
s = open(p).read()
old = """          canTowerDamageAir(g.type) &&
          threat.flyingTypes.some((f) => getTowerResistAgainst(g.type, f) < 0.35)
      );
      if (!hasAirAnswer) {
        const airPool = availableTowers.filter((t) => canTowerDamageAir(t));
        const chosen = pickWeightedCounterType(rng, airPool, threat.flyingTypes, false);"""
new = """          canTowerDamageAir(g.type) &&
          threat.flyingTypes.some((f) => getTowerResistAgainst(g.type, f) < 0.35)
      ) && unansweredFliers(ownedByWave(), threat.flyingTypes).length === 0;
      if (!hasAirAnswer) {
        const unanswered = unansweredFliers(ownedByWave(), threat.flyingTypes);
        const airPool = availableTowers.filter(
          (t) =>
            canTowerDamageAir(t) &&
            (!activePowerPlanCtx || unanswered.some((f) => towerDamageMult(t, f) >= 0.5))
        );
        const chosen = pickWeightedCounterType(
          rng,
          airPool,
          unanswered.length > 0 ? unanswered : threat.flyingTypes,
          false
        );"""
assert s.count(old) == 2, s.count(old)
s = s.replace(old, new)
anchor = "function getTowerResistAgainst(type: DefenderType, creature: CreatureType): number {"
assert s.count(anchor) == 1
helper = """// Fix round 3: under Power Plan rules an air answer must really hurt each flier (armor, resists,
// laser-proof, air bonus), read from the same damage table as the armor answer. Built levels: always answered.
function unansweredFliers(genes: Array<{ type: DefenderType }>, fliers: CreatureType[]): CreatureType[] {
  if (!activePowerPlanCtx) return [];
  return fliers.filter((f) => !genes.some((g) => towerDamageMult(g.type, f) >= 0.5));
}

"""
s = s.replace(anchor, helper + anchor)
open(p, 'w').write(s)
print('bot air patch')
