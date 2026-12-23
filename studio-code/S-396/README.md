# S-396: Gilded Crypt words, locks and battle orders

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio ea4c66b with S-395.

## What it adds
- 64 real words, 16 for each lock, and 12 made-up words, with tap choices, Spanish and tile splits.
- 48 battle orders and the scene captions.
- The level stands in on Rune Hall's map, waves and health until S-401.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-396.patch` or `s396.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all six folders applied in order to ea4c66b give exactly the tested files.
- `s396.test.mts`: 5 of 5.
- `tools/studio-tests/w7l3/w7l3_words_play.py`: 23 of 23 at 1366 x 768 and 1093 x 614.
- Not tested: a real mic, audio by ear, a Chromebook.
