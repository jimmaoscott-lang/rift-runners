# S-177: Siren Reef nt and nch tiles

Written and tested by Claude (December 12, 2026) on Studio commit ae16243 (S-175 and S-176 synced). Nothing was pushed to the Studio.

## What it changes
Five Siren Reef words ended in a tile with no recorded sound (nt or nch), so the game used the computer voice for that tile. They are now split like paint and count, using sounds already recorded:
- point p | oi | n | t, joint j | oi | n | t, haunt h | au | n | t, taunt t | au | n | t, launch l | au | n | ch.
The target tile (oi or au) stays the second tile. Nothing else changes.

## Files
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 5 (one line each) |
| `S-177.patch` | reference diff |
| `s177.test.ts` | Claude's test, not copied into the Studio |

## Tests
- Lint and build pass.
- `s177.test.ts` 3 of 3 with the edits (0 of 3 on ae16243 without them): the five words' tiles; every tile of every word in every level has a recorded `snd:` clip; the n, t and ch tiles play n, t and ch and the team tile still plays oi or aw.
- `s175.test.ts` with CLIPS=1 and the updated `studio-code/S-175/w4l3-words.ts`: 7 of 7.
- Applying `level1.ts.edits.txt` to ae16243 gives the tested file exactly.
