# S-200: Barnacle Wreck's tower ground (Mr. Scott's Dec 13 report)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at d56f7c4 (S-197, S-198 and S-199 synced). Nothing was pushed to the Studio. Pictures: `placement-check.html`, the S-200 section at the top.

Mr. Scott: "the map is really cool looking but the things sticking out the ground you can just build on." Barnacle Wreck had no traced ground yet (S-197 removed Siren Reef's stand-in, as planned), so a tower could stand anywhere off the road and outside AI Studio's outlines.

## What it changes
1. Where a tower may stand on W4-L4. The rule from S-189 is unchanged (the whole tower base 26 px from the road line and on traced open ground). Open ground is the sand. Left out:
- the broken mast and its crossbeam, the three crates, the ship ribs and the plank beside them, the seaweed by the hull
- the rocks and the tide pools
- the painted road edges (found from the painting, 4 px pad)
- AI Studio's own outlines stay as they are (cliff and sea cave, the wreck, the bell rock, the sea along the edges)

2. Final health on the traced roads and ground: Easy 0.16, Normal 0.30 (was 0.25), Hard 0.28, Expert 0.30 (was 0.285).

Tower spots on the 20 px grid, as the game checks them: 1,176 today, 618 after (558 closed, 0 opened). Spots within 160 px of the road: 784 to 364. The Lab robot keeps 36 tower spots on this map.

## Files
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | 2 edits to `src/data/buildGround.ts`: one header line, and the `'w4-l4'` rows added after the `'w4-l3'` rows. No other map changes. |
| `level1.ts.edits.txt` | 1 edit to `src/data/level1.ts`: the `W4_LEVEL4.balance` line. |
| `S-200.patch` | reference diff |

## Tests (all on the scratch copy)
- Lint and build pass.
- `studio-code/S-189/s189.test.mts` with MASKS: 64 of 64 (every ground map equals Claude's tracing; the other maps are unchanged).
- Compiled rows for every other map equal today's `buildGround.ts`.
- All Lab tower spots pass the Python rule (`tools/placement/spot_check.py`) except the one known W2-L3 spot, which fails the same way on today's build.
- Built game against the Python rule (`tools/placement/engine_grid.py`): W4-L4 618 and 618, 0 differences; W4-L3 unchanged (709, 0 differences).
- `tools/studio-tests/s198_barnacle.py` on the synced build: 14 of 14 at 1366 x 768 and 1093 x 614.

## Health (Lab, winning plans, tools/difficulty/score.mts, on this scratch copy)
| Difficulty | Target | Draft health on the traced roads and ground | Final |
|---|---|---|---|
| Easy | 85 to 95, random 70+ | 0.16: 91 (random 85) | 0.16 (kept) |
| Normal | 60 to 70, random 30+ | 0.25: 77 (random 57); 0.28: 71; 0.31: 66 (random 38) | 0.30: 67 (random 42), read from the level itself |
| Hard | 40 to 50, best 95+ | 0.28: 45 (best 100) | 0.28 (kept) |
| Expert | 25 to 30, best 80+ | 0.285: 36; 0.30: 29 (best 100); 0.315: 21 | 0.30 |

Rule 3 on Hard at 0.28 (no tower carries the level): control 45; no Fog 35 (drop 10), no Flame 48. Passes. Outputs: `tools/power-plan/step8w4l4/results/stage6/`.
