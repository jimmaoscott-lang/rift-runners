# S-530: Heart of the Rift Hard health 0.42 to 0.40 (NOT RUN: the level closed Dec 29 with Hard at 0.42)

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio c9ece64 with S-528.

## What it adds
- One number. Only if Mr. Scott finds Hard too hard. In the Lab the best plans then read a headroom of 1.56 and 1.57 (the band is 1.35 to 1.55).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |

Do not copy `S-530.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- Not run in the browser: it changes one number.
