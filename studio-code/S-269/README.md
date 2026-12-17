**Do not use (Dec 17, Test 124).** Every edit here is already inside studio-code/S-268. S-269 is cancelled.

# S-269: Shock Trap

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 0ae08ce with every earlier W5-L4 prompt applied (the S-268 state). Nothing was pushed to the Studio.

## What it adds
- the Shock Trap, a trail tower. It sits on the road (at most 2), hurts every ground creature in its field with electric damage over time, and every few seconds stuns each of them. Storm Trap (wide) and Overload Trap (hard zap, less stun) open with the tower. It never hits fliers. A trap with nobody in it stays ready, so the first creature in is zapped at once. The game engine and the Balance Lab both follow it (behavior 'shocktrap'). The sprite `sprite_shock_trap_1797476106988.jpg` is already in the Studio.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 7 FIND and REPLACE blocks |
| `ellSpanish.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `sim.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `testPlans.ts.edits.txt` | 1 FIND and REPLACE block |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass.
- Lab check: a Shock Trap alone adds 0.8 seconds to a Rock Charger's run; a trap placed after an Archer's first shot ends the sprint. Both numbers match the engine.
- Browser: a Shock Trap places on either road, hurts a Rock Charger on it and not a flier.
