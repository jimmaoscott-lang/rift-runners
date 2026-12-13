# S-205: the Net Boat and deep water (W4-L5 tower)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at ae13bf5 with S-204 applied. Nothing was pushed to the Studio. Scripts: `tools/studio-tests/w4l5/s205_patch.py` (makes the change), `s205_game.py` (browser test). Apply S-204 first.

## What it adds
- **Net Boat** (code id `net`): cost 88, upgrades 62 and 92, at most 2 on the field. A `waterOnly` tower: it can stand only on deep water and never on land. Its nets slow every creature in range 8.0 by 0.5 (less by slow resist), ground and air.
- **Specs** (145 each): **a Grounding Nets** (range 8.5, slow 0.55, pulls a flier down to the ground for 2.5 seconds, once every 5 seconds per creature, so land towers can hit it); **b Barbed Nets** (range 8.5, slow 0.5, 10 damage a second).
- **Deep water:** `LevelConfig.waterPolys` (fractions of the map, like `noBuildPolys`). Only a water tower can be built inside one, and no ordinary tower can. A water tower is valid only when its centre and four points 16 px around it are all inside the water. It still follows the Anchor distance and the spacing rules. Placement messages: "Boats go on deep water" and "Deep water".
- Spanish names (Bote de Redes, Redes de Tierra, Redes de Puas), Test Plan spec, and the Net Boat is left out of the Power Plan's planned-tower lock.
- **Robot (bot.ts):** it never builds a water tower and never samples spots inside `waterPolys`. Health for W4-L5 is measured with no Net Boat (Claude tunes at stage 6).
- Nothing uses it yet: no level lists `net` or `waterPolys` until S-206 and S-203.

## Sprite (the one step AI Studio finishes)
`sprites.ts.edits.txt` points the key `net` at a stand-in (the Frost Totem picture). AI Studio copies the edits, then points `net` at the banked Net Boat from `docs/ART-LIST-W4.md` (W4-L5-B).

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 6 |
| `CanvasBattleEngine.ts.edits.txt` | 6 |
| `sim.ts.edits.txt` | 4 |
| `bot.ts.edits.txt` | 5 |
| `ellSpanish.ts.edits.txt`, `plannedLevels.ts.edits.txt`, `testPlans.ts.edits.txt` | 1 each |
| `sprites.ts.edits.txt` | 2 (stand-in path, see above) |
| `S-205.patch` | reference diff |
| `s205.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s205.test.ts` 7 of 7 (planned numbers; boat on water and not on land; an archer refused in water; Grounding Nets let a flame tower hit a Pirate Wraith; Barbed beats plain; no spots sampled in water; the robot never builds `net`).
- Browser (`s205_game.py`) at 1366 x 768 and 1093 x 614: 15 of 15 (placement reasons, limit of 2, slow 0.45, grounding 2.5 s then a 5 s cooldown, barbed 10 a second, plain does 0).
- Golden W4-L4 plans: 0 moved. The applied edits equal the tested copy (`apply_edits_check.py`).

## Not tested
- The banked picture, the look of the net effect and the real bay shapes (Claude checks at stage 6, after S-203 traces the water).
