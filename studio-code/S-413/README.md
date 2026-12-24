# S-413: battle order check choices

Written and tested by Claude (Dec 24, 2026) on a scratch copy of Studio dfa11ff. Nothing was pushed to the Studio.

## What it changes
Data only. 173 of the 902 battle orders get new choices for the missing word check; in 38 of them a different word is hidden. The words of the orders do not change, and no new clip is needed. The card, pay, schedule and Rift Seal do not change.

## Files (copy exactly)
| File | What to do |
|---|---|
| `battleOrderCheckFixes.ts` | New file: copy to `src/data/battleOrderCheckFixes.ts` |
| `battleOrders.ts.edits.txt` | `src/data/battleOrders.ts`, 3 edits; each FIND appears once |

## For Claude, later
The key and choices of a listed order live in `battleOrderCheckFixes.ts`, which wins over the bank. New levels put good choices straight in their bank. A new level's line goes in `BATTLE_ORDER_BANKS` before the closing `});`.

## Tests (scratch copy)
- Lint and build pass. The edit file applied to dfa11ff gives exactly the tested file.
- `tools/studio-tests/s413/s413.test.mts` 7 of 7 (set `BASE` to a Studio folder without S-413 for the last one).
- `tools/studio-tests/s413/s413_play.py` 42 of 42 at 1366 x 768 and 1093 x 614.
- Every choice decodes at its level, passes the classroom-safe check and has a clip.
- Not tested: audio by ear, a Chromebook, students.
