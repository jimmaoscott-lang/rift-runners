# S-291: Skyport Docks map, tower ground, waves and health

Written and tested by Claude (Dec 18, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio fe5bebc with S-287 and S-290 applied.

## What it adds
- The traced Skyport Docks map (Studio c21d8d8 painting): two roads from two rifts, across the west and east rope bridges to the hub, then one road over the south bridge to the lighthouse. Open sky is no-build for every tower, with the message "No tower can stand in open sky". The three bridges take no road trap or Golem. The lighthouse is no-build.
- Tower ground: the four dock tops, minus crates, rope and the lighthouse.
- Seven waves (each starts with a different creature; a lone Sky Glider ends Wave 1, a lone Hover Bot ends Wave 2), an Easy list at 0.6 of every count, health Easy 0.12, Normal 0.20, Hard 0.24, Expert 0.22, 700 start crystals, road traps at full power.
- Towers: every Titan Forge tower plus the Drone Bay. World 6 opens Deep Freeze, Swarm Rockets, Rainbow Prism and Plasma Storm; Drone Swarm stays locked.

Made from the Lab files by `tools/studio-tests/w6l1/s291_patch.py`, so the game and the Balance Lab fight the same level (`tools/power-plan/step9w6l1/dumplevel.mts`: no field differs).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 3 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-291.patch`. It is for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. Balance Lab on the built level (no setup, `BUILT=1`): smart plan A wins Expert 8 of 8 with a 95% reader (Anchor 19.4), Hard and Normal 8 of 8 (Anchor 20). Careless plan B wins Easy 8 of 8, Normal 4 of 8 (Anchor 2.4), Hard 0 of 8. These equal the stage 2 numbers.
- Browser `w6l1_play.py` 29 of 29 at both sizes.
