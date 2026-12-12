# S-189: one ground rule for towers (Basic Training, World 1, World 2)

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at da28daf (S-188 synced). Nothing was pushed to the Studio. Plan: `docs/PLACEMENT-FIX-PLAN.md`.

## What it changes
- **Trail gap.** The old test only kept a tower's centre 36 px from the road's centre line, so a tower's base could sit on the painted road. Now nine points around the tower's base (the shadow ellipse drawn under every tower, 29 x 13 px) must each be at least 26 px from the nearest road's centre line. In practice a tower sits about 55 px beside a road and 43 px below one.
- **Open ground.** Each traced map gets a ground map: 10 x 10 px cells where a tower base may sit. Claude traced them from the paintings: painted roads, rocks, cliffs, water, lava, trees and buildings are left out. All nine base points must be on open ground. The student sees "Too close to trail" near a road and "Build on open ground" elsewhere.
- **Game and Lab agree.** The game (`CanvasBattleEngine.ts`), the Lab battle (`sim.ts`) and the Lab robot (`bot.ts`) all call the same two functions, so the Lab never plans a tower the game refuses.
- **The painting colour test** (`sampleTerrainHazard`) still runs on levels without a ground map (World 3 and World 4 until S-190). S-190 adds their ground maps and removes it.
- **Lab robot spots:** its first ring of tower spots moves from 50 px to 62 px off the road (rings 62, 84, 106, 130, 156), and a map with fewer than 30 tower spots also gets a 20 px grid scan. Without this the robot found only 8 to 17 spots on W1-L5, W2-L3 and W2-L5.
- **Painted build pads.** W2-L5 (The Furnace Core) has twelve painted rune pads, and its traced road runs over seven of them. A tower centred on a pad (within 30 x 18 px of its centre) skips both checks, as today; rifts, the Anchor, lava and the old outlines still apply. Pad centres are in `BUILD_PADS` in the data file.
- Old no-build circles and outlines stay as they are (they still run first and give their own reasons, such as "Molten lava").

## Files
| File | What to do |
|---|---|
| `files/src/game/buildGround.ts` | New file. Copy whole. |
| `files/src/data/buildGround.ts` | New file (ground maps for `placement`, `w1-l1` to `w1-l5`, `w2-l1` to `w2-l5`, and W2-L5's pads). Copy whole. Do not edit by hand. |
| `CanvasBattleEngine.ts.edits.txt` | 3 edits |
| `sim.ts.edits.txt` | 3 edits |
| `bot.ts.edits.txt` | 5 edits |
| `S-189.patch` | reference diff of all five files |
| `s189.test.mts` | Claude's test, not copied into the Studio |

## Tests (all on the scratch copy)
- Lint and build pass.
- `s189.test.mts`: 44 of 44. Every ground map decodes to exactly the mask Claude traced (0 cells differ on 11 maps), rows and spans are in order, and the Lab robot finds at least 20 tower spots on every map (placement 42, W1: 42, 42, 36, 36, 25; W2: 42, 32, 42, 35, 34).
- All 408 Lab tower spots also pass the Python copy of the rule (`tools/placement/spot_check.py`).
- In the built game (`tools/placement/engine_grid.py`, 3,520 grid points per map): the game allows exactly the same points as the Python rule on W1-L1 (462), W1-L3 (208), W2-L3 (289) and W2-L5 (191). 0 differences.
- Balance: the 80 saved robot plans for W1 and W2 (golden_8eddb92), replayed on 20 rolls, move on 70 (their towers sat in spots that are now closed). The robot's fresh best plans (Lab seed 101): W1-L3 wins 19, 19, 15, 20 of 20 (Easy to Expert; today 19, 20, 18, 17); W1-L5 10, 20, 20, 20 (today 20, 20, 20, 20); W2-L5 20, 16, 13, 10 (today 20 on all four). S-191 retunes after a full Lab run.

## Not tested
- How it feels with a finger on a Chromebook (the preview and the red ring use the same check, so they follow the rule). Mr. Scott's play check covers it.
