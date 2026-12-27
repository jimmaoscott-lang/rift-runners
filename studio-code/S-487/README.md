# S-487: Hydra Pools Hard health 0.56 to 0.52 (ON HOLD)

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d with S-485.

## What it adds
- One number. Run it only if Mr. Scott's play says Hard is too hard and Claude says to run it.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |

Do not copy `S-487.patch`.

## Tests (scratch copy)
- Lint passes. The edit file gives exactly the tested file.
- At 0.52 the four smart plans still win 8 of 8 on Hard. A strong player has more room there (headroom 1.68, over the 1.55 rule), so 0.56 is the first choice.
