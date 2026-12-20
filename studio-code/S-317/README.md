# S-317: Cloud Deck map, waves and health

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio db307c4 with S-312, S-313 and S-316.

## What it adds
- **The traced map** (`tools/power-plan/step9w6l3/map_traced.json`): two roads from the two rifts on the west edge run round the open well on opposite sides, join south-east of it, and loop to the beacon (the Rift Anchor). The well and the two broken corners are open sky ("No tower can stand in open sky"); the beacon is no-build. No bridges.
- **Tower ground** (1,100 spots on a 20 px grid) from `tools/placement/w6l3/buildGround_w6l3.ts`.
- **Seven waves** and an Easy list at 0.6 of every count (`waves_traced.json`). The first Cloud Ray comes alone at the end of Wave 1, the first Storm Mech alone at the end of Wave 2.
- **Health** Easy 0.20, Normal 0.30, Hard 0.32, Expert 0.30; 700 start crystals; full trap power. Towers: Hangar Nine's plus the Radar Tower; Drone Swarm still waits for World 7.
- The Rift Anchor badge sits above the crystal from the start (the beacon is low on the map, as on Skyport Docks and Hangar Nine).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 3 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |

Do not copy `S-317.patch`.

## Tests (scratch copy)
- Lab, built level (`BUILT=1`): plan A Expert 0.30 with a 95% reader 8 of 8, Anchor 20; Hard 0.32 8 of 8, Anchor 20; Normal 8 of 8. Careless plan B Easy 8 of 8, Anchor 16.8; plan B loses Normal (the floor alarm, as at stage 1b). Plan C Expert 7 of 8, Anchor 13.8. Every number equals stage 1b.
- Browser `w6l3_play.py`: the painting loads, the smart plan's spots are legal, the holes and beacon refuse towers, Waves 1 and 2 (Normal and Easy) spawn what the Lab file says.
