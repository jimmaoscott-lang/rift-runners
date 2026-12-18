# S-284: road traps retuned (Charger Ridge and Titan Forge)

Written and tested by Claude (Dec 18, 2026) on a scratch copy of the Studio at 006d90b. Nothing was pushed to the Studio.

## Why
Mr. Scott's Charger Ridge layout (an Overload Trap and a Poison Fog at the first bend of each road, four Prisms, nothing else) won Expert 10 of 10 in the Lab at health 0.17. The Shock Traps dealt 69% of all damage and made 77% of the kills. Fog and Blade Pits with four Prisms did the same without the Shock Trap. A road trap hurts every creature on it at once, and creature health on these levels is low, so two traps held a whole road.

## What changes
1. **Ember Hounds leap road traps** (Mr. Scott's idea, Dec 18). The pack takes no damage and no stun from a Spike Pit, Poison Fog or Shock Trap, and a Stone Golem cannot hold it. New flag `leapsFog` (the Eel Strike does not get it, so World 4 plays as before).
2. **Shock Trap damage is 18% of what it was.** 44.5, 64.0, 88.9 become 8.0, 11.5, 16.0; Storm Trap 104.6 becomes 18.8; Overload Trap 143.9 becomes 25.9. Cost, size and stun are unchanged.
3. **Road trap power per level** (`trapPower` on a level, read through `trapPowerFor`): Spike Pit and Poison Fog deal half damage on Charger Ridge and Titan Forge. Every other level is unchanged (power 1).
4. **Health:** Charger Ridge Expert 0.17 becomes 0.14. Titan Forge Expert 0.19 becomes 0.20. Easy, Normal and Hard stay.
5. **Ember Hound Intel card** says it leaps traps (text passed the reading check, 0 flags; new Spanish lines for the Spanish teacher review).

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 10 FIND and REPLACE blocks, in order (src/data/level1.ts) |
| `sim.ts.edits.txt` | 3 blocks (src/balance/sim.ts, the Balance Lab) |
| `CanvasBattleEngine.ts.edits.txt` | 4 blocks (src/game/CanvasBattleEngine.ts, the game) |
| `intel.ts.edits.txt` | 1 block (src/data/intel.ts) |

Each FIND appears exactly once. If one is missing, stop and tell Mr. Scott.

## Tests (scratch copy, 006d90b plus these edits)
- `npm run lint` and `npm run build` pass.
- **Ground-hold check** (`tools/power-plan/trap-retune/groundhold.mts`, Expert, 95% reader). Before: fails on Charger Ridge (his layout 10 of 10, Shock Trap 69% of damage). After: passes on both levels. Charger Ridge at 0.14: his layout 1 of 10, with a Lens 1 of 10, all six traps 0 of 10, Fog and Blade Pits 1 of 10; the top trap deals 25 to 29% of damage; smart plan A 8 of 8, Anchor 15.5. Titan Forge at 0.20: trap walls 0 of 10; smart plan A 8 of 8, Anchor 15.8.
- **Lab robot, 4 seeds, before and after.** Charger Ridge winning plans: Easy 83 and 82, Normal 65 and 64, Hard 43 and 36. Titan Forge: Easy 86 and 86, Normal 65 and 61, Hard 49 and 43. Rule 3 on Charger Ridge Hard (control 37): without Shock Trap 37, without Fog 39.
- **Browser** (`tools/studio-tests/w5l4/s284_traps.py`): 17 of 17 at 1366 x 768 and 1093 x 614. Hounds take nothing from all three traps; trap damage is halved on the two levels and full on Obsidian Hall; the Eel Strike on The Leviathan Deep is unchanged. Charger Ridge play test 24 of 24, Titan Forge 28 of 28.
- Not tested: audio, a real mic, a Chromebook. No picture or sound changes here.
