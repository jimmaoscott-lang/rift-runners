# S-190: ground maps for World 3 and World 4, and the old colour test removed

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at da28daf with S-189 applied. Nothing was pushed to the Studio. S-189 must be built first.

## What it changes
- **Ground maps for W3-L1 to W3-L6 and W4-L1 to W4-L3**, traced from the paintings like S-189's. Clouds, sky, cliff drops, fortress walls, rocks and buildings are left out. In World 4, open deep sea is left out (Mr. Scott, Dec 12: towers must not stand on deep water); shallows, sand bars, tide pools and islands stay buildable. The Mirror Pool island on W4-L2 stays buildable.
- **Barnacle Wreck (W4-L4)** shares Siren Reef's ground until its own map is wired in (one line at the end of the data file; the W4-L4 map prompt replaces it).
- **The painting colour test is gone** from `CanvasBattleEngine.ts` (`initTerrainMask`, `terrainPixels`, `sampleTerrainHazard` and the three fields). Every level with free placement now uses its ground map. The student sees "Build on open ground" where the old test said "Molten lava", "Over water" or "Cliff drop" by colour; the old no-build outlines keep their own names.

## Files
| File | What to do |
|---|---|
| `files/src/data/buildGround.ts` | Replaces the S-189 file whole (adds the nine maps and the W4-L4 line; the S-189 maps and W2-L5 pads are unchanged). |
| `CanvasBattleEngine.ts.edits.txt` | 6 edits (on the file after S-189) |
| `S-190.patch` | reference diff |

## Tests (all on the scratch copy)
- Lint and build pass.
- `studio-code/S-189/s189.test.mts`: 83 of 83 on all 21 levels. Ground maps match Claude's tracing cell for cell; the Lab robot finds at least 20 tower spots everywhere (W3: 42, 42, 37, 42, 42, 42; W4: 32, 33, 41, 41).
- All 802 Lab tower spots pass the Python rule (`tools/placement/spot_check.py`).
- Built game against the Python rule (`tools/placement/engine_grid.py`): W3-L1, W3-L2, W3-L4, W4-L1, W4-L2, W4-L3, W4-L4 and W2-L5 match exactly; W3-L6 differs on 1 point of 3,520 (a road distance of 25.96 against 26 px; the two road curves round differently). Earlier run: W3-L3, W3-L5 and W1-L2 also matched exactly.

## Not tested
- Balance on World 3 and World 4 with the new ground. S-191 retunes all levels after a full Lab run.
