# S-191: retraced tower ground on four maps (Mr. Scott's Dec 12 placement check)

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at 68420c7 (S-189 and S-190 synced). Nothing was pushed to the Studio. Pictures: `placement-check.html`, the S-191 section at the top.

## What it changes
Only where a tower may stand on four maps. The rule from S-189 is unchanged (whole tower base 26 px from the road line and on traced open ground).
- **W2-L3 Ironrift Crossing:** the stone ledge below the rift portal is open (17 spots on the 20 px grid). The rock floor below the last bridge, next to the Anchor, is open; the HUD band and the Anchor's own circle leave room for one row there. The rest of the ground beside that bridge is lava, so it stays closed.
- **W1-L4 Sunless Ruins:** the low ruin wall's cut now follows the wall stones (it used to cover the plaza and grass beside the wall, and missed the wall's bend, where towers could stand on the wall). The grass island with the dirt patch inside the right road loop is open (the arch cut covered it). The pillar by the camp is cut as a whole column. Grass strips narrower than a tower base (58 px) stay closed.
- **W3-L1 Dawnbreak Terrace:** the grass strip along the top, between the road and the fortress cliff, and the grass along the right cliff top are open. Both were covered by AI Studio's old no-build outlines, so two outlines in `src/data/level1.ts` are pulled back to the painted cliff and fortress edges (same labels, new points). The big lawn is unchanged.
- **W3-L4 Mistveil Gorge:** the misty ledge above the top road, up to the cliff foot, is open (one row of spots, across the road from the rift).

Counts (20 px grid, as the game checks): W2-L3 289 to 306; W1-L4 294 to 308 (40 opened, 26 closed, all closed spots on the low wall or the pillar); W3-L1 616 to 693; W3-L4 510 to 520. Spots within 160 px of the road: W2-L3 123 to 140, W1-L4 282 to 287, W3-L1 180 to 239, W3-L4 386 to 396.

## Files
| File | What to do |
|---|---|
| `files/src/data/buildGround.ts` | Replaces the file whole. Only the rows of `w1-l4`, `w2-l3`, `w3-l1` and `w3-l4` and one header line change; every other map is identical. |
| `level1.ts.edits.txt` | 2 edits to `src/data/level1.ts`: the W3-L1 'Fortress wall' and right 'Cliff drop' outlines. |
| `S-191.patch` | reference diff |

## Tests (all on the scratch copy)
- Lint and build pass.
- `studio-code/S-189/s189.test.mts` with MASKS: 84 of 84 on all 21 levels (every ground map equals Claude's tracing; the 17 untouched maps are identical). Lab robot tower spots: W1-L4 36, W2-L3 42, W3-L1 37, W3-L4 42.
- All 798 Lab tower spots pass the Python rule (`tools/placement/spot_check.py`).
- Built game against the Python rule (`tools/placement/engine_grid.py`): W1-L4, W2-L3, W3-L1, W3-L4 match exactly (0 differences of 3,520 points each).
- `tools/studio-tests/s191_smoke.py`: same spot counts at 1366 x 768 and 1093 x 614, no console errors.

## Not done here
- Health. The ground moved, so S-192 sets health on all levels after a Lab run on the final ground.
- The road lines on W1-L4 and W3-L1 run up to 20 to 28 px off the middle of the painted road in places (Test 92 problem 4). Creatures walk the line, so moving it is a balance change; not done. It costs at most about 15 px of grass on one side of those stretches.
