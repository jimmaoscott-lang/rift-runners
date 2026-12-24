# S-416: Shifting Sands words, locks and battle orders

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 1e670fa with S-415. S-413 must be built first.

## What it adds
- World 7 Level 4, Shifting Sands: 64 real words, 12 made-up words, four Rift Locks (-tion and -sion; -ture; -able and -ible; roots), scene captions and 48 battle orders.
- Meanings in Spanish and English for every real word, and Spanish scene captions.
- Until S-421 the level borrows Gilded Crypt's map, towers, waves and health.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-416.patch` or `s416.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files. They apply on Studio 1e670fa in every order with S-404, S-412 and S-414. S-413 must be built before S-416.
- `s416.test.mts`: 5 of 5 (WORLD=1 after the World batch, 4 of 4; CLIPS=1 after S-418). Older levels and their orders are unchanged.
- Not tested: a real mic, audio by ear, a Chromebook.
