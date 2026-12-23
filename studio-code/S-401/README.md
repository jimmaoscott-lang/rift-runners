# S-401: Gilded Crypt map, three rifts, waves and health

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio ea4c66b with S-395, S-396 and S-400.

## What it adds
- The traced map: west, north and east rifts, three roads, two joins, one last road. No tower on the roads, the five gold statues, the sunken floor, the wall or the doors.
- Wave groups may use road 2, the third rift.
- Seven waves, and a separate list for Easy. 760 start crystals. Health Easy 0.14, Normal 0.28, Hard 0.30, Expert 0.38, with 10% more creatures on Expert. Chrono Tower harm 0.4 here.
- The Rift Anchor badge sits beside the lamp post, clear of the Rift Locks bar.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 3 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-401.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all six folders applied in order to ea4c66b give exactly the tested files.
- Lab on the built level, Expert, 40 fresh rolls: plan A 38, plan C 35, plan D 40, plan E 35. Plan A wins 8 of 8 on Easy, Normal and Hard. All 27 ground-hold walls lose. Rule 3 on Hard: worst 7 under, limit 15.
- `tools/studio-tests/w7l3/w7l3_play.py` part a: 17 of 17 at both sizes. Badge clear at 1366 x 650 and 1093 x 500.
- Not tested: a real mic, audio by ear, a Chromebook.
