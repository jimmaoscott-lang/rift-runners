# S-282: close the white gap in the Ashfall Titan picture

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio 2124dab.

## What it does
The Titan picture has a white gap closed in by its arm and anvil, which the background cut cannot reach. This lists one
point inside the gap so it is cut too. No picture file changes and no other creature changes.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `sprites.ts.edits.txt` | 3 FIND and REPLACE blocks, for `src/game/sprites.ts` |

## Tests (scratch copy)
Type check and build pass. Headless screenshot at 1366 x 768: the white patch is gone.
