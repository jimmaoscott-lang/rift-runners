# S-380: Vault Gate Expert gets harder

Written and tested by Claude (Dec 22, 2026). Base: Studio 23d825a (S-379). Level numbers only.

## Why
Mr. Scott won Expert on his first try and found it a little easy. He played again with his Builder Mode dials at 120% health and 110% creatures, won with 8 of 20 Anchor, and said it felt better.

## What it changes
- Vault Gate, Expert only: health 0.32 to 0.384, and 10% more creatures (`countScale: { expert: 1.1 }`).
- Easy, Normal and Hard stay the same.

## Files (copy exactly; the FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |

## Tests (scratch copy)
- Lint and build pass; s373_375.test.mts 7 of 7; w7l1_play.py part a 15 of 15 at 1093 x 614.
- `w7l1/s380_dials.py`: Expert sends the same creatures with the same health as the old build with his dials, in all 7 waves. Easy, Normal and Hard did not move.
- Lab, 95% reader: two different plans win 8 of 8 on the report rolls and 16 of 16 on fresh rolls. Ground-hold check passes.
