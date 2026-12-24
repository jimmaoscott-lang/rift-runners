# S-421: Shifting Sands map, waves and health

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 1e670fa with S-415, S-416 and S-420.

## What it adds
- The traced map: one rift, one road that splits at the fork, the sand pit and the sunken floor with no towers.
- 1,201 tower spots, seven waves, an own list for Easy (half the creatures) and for Normal (one Sand Wraith fewer in Waves 3 to 7).
- Health 0.20 / 0.28 / 0.38 / 0.40, 10% more creatures on Expert, 760 start crystals, the Chrono Tower at two fifths of its harm.
- The Rift Anchor badge sits to the left of the lamp post.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-421.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files. They apply on Studio 1e670fa in every order with S-404, S-412 and S-414. S-413 must be built before S-416.
- See S-420. Test Plans on the built level: a student who builds what the Intel cards say wins Easy 8 of 8, Normal 6 of 8, Hard 2 of 8, Expert 0 of 8.
- Not tested: a real mic, audio by ear, a Chromebook.
