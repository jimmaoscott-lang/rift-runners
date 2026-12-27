# S-480: Hydra Pools words, locks, battle orders and sentences

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d with S-479.

## What it adds
- 64 real words (32 come back, picked by name; 32 are new) and 12 made-up words (tap only), four mixed locks, 48 battle orders, 16 sentence cards, Spanish glosses, scene captions.
- The level is open with the Null Field map, waves and towers as a stand-in. S-483 to S-485 bring its own.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `phrases.ts.edits.txt` | src/data/phrases.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-480.patch` or `s478_480.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s478_480.test.mts`: 13 of 13. Run it from the Studio root with BASE and IPA set (first lines of the file).
- Headless Chrome, `tools/studio-tests/w8l3/w8l3_words_play.py`: cards 44 of 44, tap 16 of 16, mic 13 of 13 at 1366 x 768 and 1093 x 614.
