# S-268: Rock Charger, Ember Hound, the charge and the Shock Trap

**Also holds all of the old S-269 (Shock Trap), found in Test 124. Run S-268, then S-270.**

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 0ae08ce with every earlier W5-L4 prompt applied (the S-266 state). Nothing was pushed to the Studio.

## What it adds
- two new creatures and the charge rule. The first shot that hurts a Rock Charger starts a 2 second sprint at double speed, then a 3 second rest in which no hit starts a new sprint. A stun or a Stone Golem hold ends the sprint at once and starts the rest. Damage over time (burn, Spike Pit, Poison Fog, Shock Trap) never starts a sprint. The game engine and the Balance Lab both follow the rule (`CHARGE_RULES` in level1.ts). The Ember Hound uses the Rime Hound picture as a stand-in until its own sprite is banked.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 12 FIND and REPLACE blocks |
| `ellSpanish.ts.edits.txt` | 1 FIND and REPLACE block |
| `intel.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 8 FIND and REPLACE blocks |
| `sim.ts.edits.txt` | 7 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `testPlans.ts.edits.txt` | 2 FIND and REPLACE blocks |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass.
- Lab check (`tools/power-plan/step9w5l4/chargecheck.mts`): one Rock Charger on the traced map arrives 1.95 seconds sooner when an Archer shoots it than when nothing does, and the Ember Hound does not change.
- Browser (`tools/studio-tests/w5l4/w5l4_play.py`): the first shot sets a 2 second sprint; a stun ends it and starts the rest.
