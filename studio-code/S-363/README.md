# S-363: Overlord Spire map, waves and health

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio d98aaf4 with S-359, S-360 and S-362.

## What it adds
- **The traced map** (`tools/power-plan/step9w6l5/map_traced.json`): one road from the gate down four terraces to the signal lamp (the Rift Anchor). Open sky, the fortress, the rift, the lamp and the props take no tower.
- **Tower ground** (650 spots on a 20 px grid) from `tools/placement/w6l5/buildGround_w6l5.ts`.
- **Seven waves** and an Easy list at 0.6 of every count (`waves_traced.json`). The first Escort Gunship comes alone at the end of Wave 1. The Overlord comes in the Final Wave, fifth of six groups, with Jet Troopers right behind it (Mr. Scott's idea).
- **Health** Easy 0.20, Normal 0.42, Hard 0.38, Expert 0.38; 820 start crystals; full trap power.
- The Rift Anchor badge sits below the lamp's mast, and the "The Rift" label sits to the right of the gate, so neither covers the road or the boss's name bar.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 3 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-363.patch`.

## Tests (scratch copy)
- Lint and build pass after each prompt. The edit files of S-359, S-360, S-362, S-363 and S-364 applied in order to d98aaf4 give exactly the tested files.
- Lab on the built level (`BUILT=1`): plan A Expert 0.38 with a 95% reader 8 of 8, Anchor 20; Hard 8 of 8, 20; Normal 8 of 8, 18.5; Easy 8 of 8, 20. A plan with no Orbital Laser wins Expert 8 of 8, Anchor 18.9. The careless plan wins Easy 8 of 8 and loses Normal 8 of 8. Every line equals stage 1b. Ground-hold check passes.
- Browser: the painting loads, the smart plan's spots are legal, the sky, fortress and lamp refuse towers, Wave 1 spawns what the Lab file says.
