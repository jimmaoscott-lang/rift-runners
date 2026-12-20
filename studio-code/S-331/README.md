# S-331: Storm Gantry map, waves and health

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio 8e2a4af with S-326, S-327 and S-330.

## What it adds
- **The traced map** (`tools/power-plan/step9w6l4/map_traced.json`): two roads from the two rifts on the north edge run down the west and east legs, cross the one cross beam in opposite directions, go down the far legs and join at the foot; one road runs south, east, south and back west to the storm rod (the Rift Anchor). The three broken corners are open sky ("No tower can stand in open sky"); the storm rod is no-build. No bridges.
- **Tower ground** (1,363 spots on a 20 px grid) from `tools/placement/w6l4/buildGround_w6l4.ts`.
- **Seven waves** and an Easy list at 0.6 of every count (`waves_traced.json`). The first Hornet Drone comes alone at the end of Wave 1 (rift A), the first Airship alone at the end of Wave 2 (rift B).
- **Health** Easy 0.22, Normal 0.36, Hard 0.34, Expert 0.29; 700 start crystals; full trap power. Towers: Cloud Deck's plus the Missile Silo; Drone Swarm still waits for World 7.
- The Rift Anchor badge sits above the crystal from the start (the storm rod is low on the map, as on Cloud Deck).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |

Do not copy `S-331.patch`.

## Tests (scratch copy)
- Lab, built level (`BUILT=1`, results in `tools/power-plan/step9w6l4/results/built/`): plan A Expert 0.29 and 0.33 with a 95% reader 8 of 8, Anchor 20; Hard 0.34 8 of 8, Anchor 19.3; Normal 8 of 8, Anchor 15.8; Easy 8 of 8, Anchor 20. Plan C (no Silo) Expert 8 of 8 and Hard 8 of 8, Anchor 20. Careless plan B Easy 8 of 8, Anchor 15.8; plan B loses Normal (the floor alarm). Every line equals stage 1b.
- Browser `w6l4_play.py`: the painting loads, the smart plan's spots are legal, the corners and storm rod refuse towers, Waves 1 and 2 (Normal and Easy) spawn what the Lab file says.
