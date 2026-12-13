# S-194: repair the Lab robot's tower spots on tight maps

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at db7252d. Nothing was pushed to the Studio. Source: docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md, finding B and Step 1.

## The flaw
When a map has little open ground (fewer than 30 tower spots from the robot's rings beside the road), the robot scans the map on a 20 px grid. The scan filled the list in reading order, top left first, and kept spots with no road in reach (no road within 7.5 range units, 195 px). Those spots took up places in the robot's 35 spot list, and the 50 px gap between spots let a weak corner block a strong spot beside it.

| Map | Robot tower spots before | Spots that reach no road, before | After |
|---|---|---|---|
| Ironrift Crossing (W2-L3) | 35 | 15 | 35 spots, 0 dead |
| The Furnace Core (W2-L5) | 34 | 14 | 23 spots, 0 dead |
| Hollow Bridge (W1-L3) | 35 | 0 | 35 spots, 0 dead (better ones) |
| Thornking's Heart (W1-L5) | 25 | 0 | 31 spots, 0 dead |
| The other 16 maps | unchanged | 0 | unchanged (the scan never runs there) |

## The repair
- The scan uses a 6 px grid.
- Painted build pads still go first, at their centres.
- The other scan points go in best road reach first (most road within 195 px), so the strongest spots claim their place before weaker ones beside them.
- Any tower spot that reaches no road is dropped, wherever it came from.
- The robot's version label becomes v2.9 (S-194, Dec 13 2026), so Lab copies show which robot made them.

The game's own placement rule is not touched. Every spot still passes the same ground check the game uses (`isLegalFreeSpot`, which calls `towerRoadReason` and `towerGroundReason`).

## Files
| File | What it is |
|---|---|
| `edits.txt` | 2 FIND and REPLACE blocks: one in `src/balance/bot.ts` (the scan, inside `samplePlacementSpots`), one in `src/balance/labTypes.ts` (the version label) |
| `S-194.patch` | The same change as a patch, for reference |

## What Claude tested
- Applying both edits to db7252d gives exactly the tested files. Each FIND appears once.
- `npm run lint` and `npm run build` pass.
- `studio-code/S-189/s189.test.mts`: 63 of 63 (every ground map in order; the robot finds at least 20 tower spots on every map).
- Dead spot count on all 20 maps (`tools/difficulty/dead_spots.mts`): 0 everywhere after the repair.
- The scan takes about 0.2 seconds per robot run on the four tight maps, once per run.
- Repaired robot against Mr. Scott's play (winning plans = share of every plan the robot tried that won; `tools/difficulty/score.mts`):

| Cell | Health | Winning plans | Random plans win | Best plan (wins / Anchor left) | Mr. Scott's play |
|---|---|---|---|---|---|
| Furnace Core Expert | 0.22 | 8% | 0% | 95 / 57 | approved, several tries |
| Mistveil Gorge Expert | 0.213 | 50% | 14% | 100 / 99 | approved, several tries |
| Furnace Core Normal | 0.323 | 39% | 5% | 90 / 81 | about 8 losses |
| Furnace Core Normal | 0.27 | 55% | 18% | 95 / 91 | won on the first try |
| Mirror Shoals Easy | 0.22 | 67% | 40% | 95 / 99 | not played yet at 0.22 |

Old robot against repaired robot on the maps whose spots change (same health): see the table below.

| Cell (today's health) | Old robot: winning plans, best | Repaired robot: winning plans, best |
|---|---|---|
| Ironrift Crossing Normal (0.414) | 65%, 100 / 99 | 74%, 100 / 100 |
| Hollow Bridge Expert (0.696) | 45%, 100 / 94 | 48%, 100 / 92 |
| Thornking's Heart Expert (0.483) | 48%, 100 / 100 | 52%, 100 / 96 |

Ironrift reads easier once the dead spots are gone (Fable's finding B). The two World 1 maps move 3 to 4 points, inside the noise. Mirror Shoals Easy (no change to its spots) reads 64% at 0.25 and 67% at 0.22.

## What does not change
Game code, levels, health, waves, towers, words, save data, the Lab screen. Only the robot's choice of tower spots on tight maps, and its version label.
