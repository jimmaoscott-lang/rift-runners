# S-386: Arc Lance, Rune Golem and Glyph Wisp

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 with the Rune Hall code prompts before this one (S-381, S-382, S-386, S-387, S-388, in that order; S-383 to S-385 are audio only).

## What it adds
- **Arc Lance:** cost 190, upgrades 130 and 190, range 12, one zap bolt a second at one creature, ground or air, damage 38.7 / 55.8 / 77.4. Breaker Lance hits harder and strips a metal coat. Arc Spear (up to four in a line) stays locked until World 8. A zap does nothing to a Storm Mech.
- **Rune Golem:** a rune shell cuts every hit to a third. Any zap (Tesla Spire, Shock Trap, Arc Lance) breaks the shell for 4 seconds; that zap and every hit in the 4 seconds do full harm.
- **Glyph Wisp:** small, fast and hidden, seen inside a Sentinel Lens or Radar ring. Plainly visible on Easy. It moves on the ground, so road traps work on it, and so do towers that cannot aim at the sky once it is seen (the picture floats, the creature does not fly).
- The game and the Balance Lab (`sim.ts`) use the same rules. Intel cards, Spanish, sprite sizes, Test Plan counters.
- **Sprites are stand-ins.** Three lines in `sprites.ts` marked "stand-in" point at older pictures. The prompt has AI Studio point them at the real ones. The finished look is S-389.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 18 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 8 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 3 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-386.patch` or `s386_388.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 0c465c4 give exactly the tested files.
- `s386_388.test.mts` 6 of 6 (after S-388): older levels, towers, creatures and Test Plans unchanged. Run with `ART=1` once the real sprites are wired.
- Golden plans: 13 older levels (W4-L4 to W7-L1), 0 moved. The W4-L1 to W4-L3 sets are out of date and move the same way on the untouched Studio.
- `tools/studio-tests/w7l2/w7l2_play.py` part b, 14 of 14 at both screen sizes.
- Not tested: a real mic, audio by ear, a Chromebook.
