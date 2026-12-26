# S-466: Null Field words, locks, battle orders and phrases

Written and tested by Claude (Dec 26, 2026) on a scratch copy of the Studio. Base: Studio 9656c90 with S-465.

## What it adds
- 64 real words and 12 made-up words (tap only), four locks, 48 battle orders, 16 phrase cards, Spanish glosses, scene captions.
- The level is open with the Rift Edge map, waves and towers as a stand-in. S-469 to S-471 bring its own.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `phrases.ts.edits.txt` | src/data/phrases.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-466.patch` or `s465_466.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s465_466.test.mts`: 13 of 13. Run it from the Studio root with BASE and IPA set (first lines of the file).
- Headless Chrome, `tools/studio-tests/w8l2/w8l2_words_play.py`: cards 29 of 29, tap 11 of 11, mic 10 of 10 at 1366 x 768 and 1093 x 614.
- Phrases on robot voices: right readings 55 of 64 pass, wrong readings 62 of 64 caught.
