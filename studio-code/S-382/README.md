# S-382: Rune Hall words, locks and battle orders

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 with the Rune Hall code prompts before this one (S-381, S-382, S-386, S-387, S-388, in that order; S-383 to S-385 are audio only).

## What it adds
- Level W7-L2 Rune Hall: 64 real words, 12 made-up words, four locks (-er and -est, -ly, -ful and -less, -ness and -ment), scene captions, 48 battle orders, Spanish.
- Until S-387 it stands in on Vault Gate's map, ground and waves.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-382.patch` or `s382.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 0c465c4 give exactly the tested files.
- `s382.test.mts` 5 of 5 (run with `WORLD=1` once S-387 is in: 4 of 4).
- `tools/studio-tests/w7l2/w7l2_words_play.py` 15 of 15 at both screen sizes.
- Not tested: a real mic, audio by ear, a Chromebook.
