# S-438: Keeper Throne map, waves and health

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 28b7d43 with S-434 to S-437.

## What it adds
- The traced map (one rift behind the throne, one road), its tower ground, seven waves with a list for Easy, a list for Normal and one for Hard and Expert.
- Health: Easy 0.20, Normal 0.32, Hard 0.36, Expert 0.38 with 10% more creatures. 880 start crystals. Chrono harm 0.4.
- The Rift label sits on the wall to the right of the door, and the Rift Anchor badge to the right of the lamp, clear of the Keeper's name bar.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-438.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s437_439.test.mts`: map, ground and waves equal the Lab files.
- Robot on the built level: Easy 96%, Normal 72%, Hard 37%. Expert, 40 word rolls, 95% reader: plan A 40, plan C 40, plan E 33.
- Headless Chrome, `w7l5_play.py` part a: 17 of 17 at 1366 x 768 and 1093 x 614; labels looked at again at 1366 x 650 and 1093 x 500.
