# S-307: Hangar Nine map, tower ground, waves and health

Written and tested by Claude (Dec 19, 2026) on a scratch copy of the Studio. Base: Studio a0a78ae with S-302, S-303 and S-306.

## What it adds
- The traced Hangar Nine map (Studio a0a78ae painting): two roads from the two hangar doors join at the head of the runway, which runs south, loops, and ends at the radar post (the Rift Anchor). The three open pits are no-build for every tower ("No tower can stand in open sky"), and so is the radar post. No bridges.
- Tower ground: the whole floor minus the pits, the post and the six stacks of crates (998 spots).
- Seven waves (no wave starts with the creature the wave before started with; a lone Jet Trooper ends Wave 1, a lone Riot Mech ends Wave 2), an Easy list at 0.6 of every count, health Easy 0.20, Normal 0.26, Hard 0.42, Expert 0.42, 700 start crystals, full trap power.
- Towers: every Skyport Docks tower plus the Sonic Cannon. Drone Swarm stays locked.

Made from the Lab files by `tools/studio-tests/w6l2/s307_patch.py`, so the game and the Balance Lab fight the same level.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 3 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-307.patch`.

## Tests (scratch copy)
- Balance Lab on the built level (`BUILT=1`, no setup): smart plan A wins Expert 8 of 8 with a 95% reader (Anchor 20) and Hard 8 of 8 (Anchor 20). Careless plan B wins Easy 8 of 8 (Anchor 19) and loses Normal 0 of 8. These match stage 1b.
- Browser `w6l2_play.py`: map, roads, pits, post, every spot of plan A legal, waves 1 and 2 as the Lab file.
