# S-420: Ion Beam, Sand Wraith and Shadow Twin

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 1e670fa with S-415 and S-416.

## What it adds
- The Ion Beam: a steady beam of light on one creature, ground or air, stronger the longer it stays (7 steps). Ion Spear is open. Ion Storm opens in World 8.
- The sand rule: only light (Laser Turret, Prism Tower, Orbital Laser, Ion Beam) and true damage (Meteor, the Mega Rune Forge) hurt a Sand Wraith. Other towers do not aim at it. An Ion Beam hit makes it solid for 3 seconds, and then every tower can hit it. The game and the Lab read one function, `phaseStops`.
- The Shadow Twin: hidden outside a ring of light, plain to see on Easy, leaves two Glyph Wisps.
- Intel cards, tower cards, Spanish, the Lab's robot and the Test Plans know all three.
- The beam is drawn every frame and never blinks.
- **The three pictures are stand-ins.** The three lines in `sprites.ts` marked "S-420 stand-in" must point at Mr. Scott's pictures; the prompt says how.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 23 blocks |
| `bot.ts.edits.txt` | src/balance/bot.ts, 2 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 9 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 9 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-420.patch` or `s420_422.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files. They apply on Studio 1e670fa in every order with S-404, S-412 and S-414. S-413 must be built before S-416.
- `s420_422.test.mts` (run after S-422): 8 of 8. Older towers, creatures, levels and Test Plans are unchanged.
- Golden plans of 34 level sets, 1,088 battles on the old and the new build: 0 different.
- The built level against the Lab draft it came from: 64 battles, 0 different, so every stage 1b number holds.
- Headless Chrome: `w7l4_play.py`, 39 of 39 at 1366 x 768, 1093 x 614, and the map and cards at 1366 x 650 and 1093 x 500.
- Not tested: a real mic, audio by ear, a Chromebook.
