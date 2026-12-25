# S-448: World 8 and the Rift Edge words, locks and battle orders

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 02faa1d with S-447.

## What it adds
- World 8, The Rift Core, and its first level, Rift Edge: 64 real words, 12 made-up words (tap only), four Rift Locks (con- and com-; in- and im-; ex- and sub-; inter- and trans-), scene captions and 48 battle orders.
- Meanings in Spanish and English for every real word, and Spanish scene captions.
- Until S-453 the level borrows the Shifting Sands map, towers, waves and health.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 1 block |

Do not copy `S-448.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s447_449.test.mts` (in S-449): 12 of 12. Older levels, their words and orders are unchanged.
- Not tested: audio by ear, a Chromebook.
