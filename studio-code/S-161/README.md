# S-161: two rift openings (battle engine and Balance Lab)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e11ea87 plus S-159 and S-160. Nothing was pushed to the Studio. First prompt of the W4-L1 World sitting. Levels with one road play exactly as before.

## What it adds
- **Level fields** (`level1.ts`): `extraPathsUv` (each extra road runs from its own rift to the Anchor, like `pathUv`) and `extraRiftsUv` (where each extra rift sits). **Wave group field** `path`: 0 (the first rift, the default), 1 (the second) or `'both'` (one from each in turn: 0, 1, 0, 1 ...). **Wave field** `label` ('intro', 'normal', 'test', 'spike', 'boss'), for the Balance Lab only.
- **Battle engine** (`CanvasBattleEngine.ts`):
  - Every creature keeps its road (`pathIdx`). Split children, Frost Witch calls and Iron Warden imps stay on their parent's road. Gravity pull moves a creature back along its own road.
  - Placement: the nearest road decides "Too close to trail", "Place on trail" and the early-road block; both rifts block building near them. Pads and trail traps take their place on the nearest road. The legal-trail glow covers every road.
  - The second rift opens the first time a wave sends a creature from it: it flashes (ring, burst, small shake) and is drawn from then on. About 4 seconds into that wave (after the "Wave 2" call) the toast "A second rift is open!" shows and the recorded clip `hud.riftOpen` plays. **If the clip is missing, nothing is spoken** (`audio.ts`: never the computer voice, Mr. Scott Dec 10).
  - Looks marked `S-161 look: AI Studio may restyle`: the second rift's portal (the same vortex as the first) and its opening flash.
- **Balance Lab** (`sim.ts`, `bot.ts`, `labRunner.ts`, `labTypes.ts`): the same road rules (from the W4-L1 brief's `patch_multi.py`); the robot samples spots along every road and counts coverage on all of them; each wave snapshot keeps its **closest call** (`closest`: the furthest share of the road any creature reached, 1 = a leak), and every Lab cell carries the best plan's `closestByWave` and the level's `waveLabels`.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 22 |
| `sim.ts.edits.txt` | 17 |
| `bot.ts.edits.txt` | 3 |
| `level1.ts.edits.txt` | 2 (types only) |
| `labRunner.ts.edits.txt`, `labTypes.ts.edits.txt`, `audio.ts.edits.txt` | 1 each |
| `S-161.patch` | reference diff |

S-161 has no level data: Saltglass Shore gets its roads in S-162 and its waves (with `path` and `label`) in S-164.

## Tests
- Lint and build pass; the edits applied in order to e11ea87 plus S-159 and S-160 give the tested files byte for byte (and the whole S-159 to S-164 chain gives the tested scratch).
- **One-road levels unchanged:** golden plan replays (W1-L1 to W3-L5 set `golden_82d82d1`, `golden_169eaa7_w3l5`, `golden_a0c78c9_w3l4_w3l6`) print identical results before and after S-161, line for line.
- With S-162 (stand-in roads), S-163 and S-164, `s161_163_164.test.ts`: the robot has spots near the new road; every wave has a closest call between 0 and 1; the same battle on one road comes out different.
- Browser (`tools/studio-tests/s161_164_shore.py`), 17 of 17 at 1366 x 768 and 1093 x 614: two roads and two rifts, only the west rift open at the start; Wave 1 only from the west rift and its creatures on road 0; Wave 2 only from the new rift, which opens at once; the warning shows after about 4 seconds with the exact words; Wave 3 alternates in every group with no second warning; a tower on the new road is refused, a Spike Pit fits on it but not next to its rift; console clean apart from the known speech-worker messages.

## Not tested
- The recorded line (S-160 makes it); the look of the second portal beyond screenshots; a Chromebook.
