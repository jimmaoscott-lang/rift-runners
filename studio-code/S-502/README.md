# S-502: Blackout Hollow words, locks, battle orders and passages

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 0f2983e with S-501.

## What it adds
- 64 real words (40 come back, picked by name; 24 are new) and 12 made-up words (tap only), four mixed locks, 48 battle orders, 8 passages with 24 questions, Spanish glosses, scene captions.
- The level is open with the Hydra Pools map, waves and towers as a stand-in, without the Net Boat. S-505 to S-507 bring its own.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `passages.ts.edits.txt` | src/data/passages.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-502.patch` or `s500_502.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s500_502.test.mts`: 17 of 17. Run it from the Studio root with BASE, IPA and DOC set.
- Headless Chrome: cards 38 of 38, tap 24 of 24, mic 21 of 21 at 1366 x 768 and 1093 x 614.
