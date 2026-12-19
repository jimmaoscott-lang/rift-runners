# S-306: Sonic Cannon, Jet Trooper and Riot Mech

Written and tested by Claude (Dec 19, 2026) on a scratch copy of the Studio. Base: Studio a0a78ae with S-302 and S-303.

## What it adds
- **The Sonic Cannon** (World 6 tower): a road defender like the Gravity Snare. It sits on the road and works on everything in its ring, ground and air: plain damage, a 50% slow, and every 2.4 seconds it pushes each creature in the ring back about 55 px along its road; a pushed creature cannot be pushed again for 5.5 seconds, and bosses are pushed less. A shell halves its damage and a metal coat cuts it. Ember Hounds do not leap it. At most 2 on the field. Shockwave (bigger ring, harder push) and Resonator (cracks the metal coat for 3 seconds; the shell stays) both open with the tower. Planned numbers.
- In the game it runs the Gravity Snare's code with its own numbers and pale blue rings that spread out from the cannon (the Snare's purple rings pull in). Its look (S-310) is AI Studio's.
- **Jet Trooper** (flies fast, metal coat 25%) and **Riot Mech** (slow, metal coat 40%, the Hover Bot's shell), with Intel cards, Spanish lines (for the Spanish teacher review) and the banked pictures.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 8 blocks |
| `sim.ts.edits.txt` | src/balance/sim.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |

Do not copy `S-306.patch` or `s306_308.test.mts`.

## Tests (scratch copy, after S-308)
- Lint and build pass. The edit files of S-302, S-303, S-306, S-307 and S-308 applied in order to a0a78ae give exactly the tested files.
- `s306_308.test.mts` 6 of 6. Browser `tools/studio-tests/w6l2/w6l2_play.py` 42 of 42 at 1366 x 768 and 1093 x 614.
- Golden plans (Skyport Docks, Titan Forge, Lava Steps): 0 plans moved.
