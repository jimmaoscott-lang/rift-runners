# S-373: Chrono Tower, Vault Guardian and Tomb Swarm

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio 8f84675 with the Vault Gate code prompts before this one (S-368, S-369, S-373, S-374, S-375, in that order; S-370 to S-372 are audio only).

## What it adds
- **Chrono Tower:** cost 150, upgrades 100 and 150, range 9, slows ground and air to 50%, damage 6 / 8.64 / 12, at most 2 on the field. Time Lock (215): slow 55%, stops the ring 1.6 seconds every 5. Decay Field (215): slow 45%, damage 30. Its ring never makes a creature blink.
- **Vault Guardian:** arrows and Rail shots do nothing ("NO HARM"); plain hits and blasts do 28%; light, fire and zaps 70%.
- **Tomb Swarm:** many small, fast bugs.
- Two roads from one rift: one rift is drawn, with no warning for the second road (`sharesFirstRift`).
- The game and the Balance Lab (`sim.ts`) use the same rules. Intel cards, Spanish, sprite sizes, Test Plan counters.
- The finished look of the ring, the giant and the swarm is S-376.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 27 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 7 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 4 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 3 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 6 blocks |

Do not copy `S-373.patch` or `s373_375.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 8f84675 give exactly the tested files.
- `s373_375.test.mts` 7 of 7 (after S-375): older levels, towers, creatures and Test Plans unchanged.
- Golden plans (Overlord Spire, Storm Gantry, Cloud Deck, Titan Forge): 0 moved.
- Not tested: a real mic, audio by ear, a Chromebook.
