# S-369: Vault Gate words, locks and battle orders

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio 8f84675 with the Vault Gate code prompts before this one (S-368, S-369, S-373, S-374, S-375, in that order; S-370 to S-372 are audio only).

## What it adds
- World 7, The Sunken Vault, on the title page, and `w7-l1` Vault Gate after Overlord Spire. It borrows Storm Gantry's map until S-374.
- 64 real words, 12 made-up words (tap only), tap choices that differ in the ending, short meanings, Spanish lines, scene captions, three locks.
- 48 battle orders.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 1 block |
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-369.patch` or `s369.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 8f84675 give exactly the tested files.
- `s369.test.mts` 5 of 5. Browser `tools/studio-tests/w7l1/w7l1_words_play.py` 15 of 15 at 1366 x 768 and at 1093 x 614 (a stand-in for the mic).
- Not tested: a real mic, audio by ear, a Chromebook.
