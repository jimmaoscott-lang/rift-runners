# S-237: Cinder Gate's map, the lava pools, the bridges and the tower ground

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at d8e5568 with S-233 to S-236 applied. Nothing was pushed to the Studio. Script: `tools/studio-tests/w5l1/s237_patch.py`. Apply S-233 to S-236 first.

## What it adds
- **The bridge rule (level1.ts, CanvasBattleEngine.ts, sim.ts, bot.ts):** `LevelConfig.bridgePolys`. No trail defender (Spike Pit, Stone Golem, Gravity Snare, Poison Fog) can be placed on the road inside a bridge (Mr. Scott, Dec 12). The game says **"Not on a bridge"**. The Lab and its robot follow the same rule. Only Cinder Gate has bridges.
- **The level's own map (level1.ts):** the painting `map_w5_l1_cinder_gate_1797305116088.jpg`, two traced roads (road A from the west rift, road B from the east rift, 21 points each), both rifts, the Anchor, the Warden, two lava pools where no tower can stand, and the two bridge areas. S-233's stand-in comment is updated: only the towers, waves and health are still Barnacle Wreck's.
- **The painting (sprites.ts) and the tower ground (buildGround.ts):** S-233's two stand-in lines are replaced by the real painting and the ground Claude traced from it.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 2 |
| `buildGround.ts.edits.txt` | 1 |
| `sprites.ts.edits.txt` | 1 |
| `CanvasBattleEngine.ts.edits.txt`, `sim.ts.edits.txt`, `bot.ts.edits.txt` | 1 each |
| `S-237.patch` | reference diff |
| `s235_238.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s235_238.test.ts` with `UPTO=237`: 7 of 7 (every map field equals `tools/power-plan/step9w5l1/map_traced.json`; the ground equals `tools/placement/w5l1/buildGround_w5l1.ts`; no robot tower spot on lava and no robot trail spot on a bridge; the Lab refuses a Poison Fog and a Stone Golem on a bridge and a tower on lava).
- Game in headless Chrome at both sizes (`tools/studio-tests/w5l1/s237_238_play.py`): the level opens on its own painting, two roads from two rifts end on the Anchor, a tower is refused on both lava pools and on a road, all four trail defenders are refused on a bridge with "Not on a bridge" and fine on the road elsewhere. No sideways scroll. Console clean.
- The applied edits equal the tested copy.

## Not tested
- Mr. Scott's eye on the map: creatures staying on the painted road, and towers standing only where it looks right. The placement check page covers this at stage 6.
