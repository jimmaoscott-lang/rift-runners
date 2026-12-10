# S-154: Stormspire Keep's own waves and health (draft numbers)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at 7f01bb1 plus S-149, S-152, S-152B and S-153. Nothing was pushed to the Studio.

## What it changes
One edit to `src/data/level1.ts`, placed after the level entry so it does not touch the map lines S-151 changes:
- 7 waves of Stormspire Keep's own (brief section 4). Frost Witches from Wave 2 (1, 2, 3, 3, 4, 4). The Frostfang Wyrm is in Wave 7, marked `finalOnly`, so it comes once, in the Final Wave after the Rift Seal.
- Health: Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22.
- **These are draft numbers.** They were measured on the sketched road. Claude sets them again on AI Studio's traced road (after S-151 syncs), with the 16-seed check that no tower carries the level.

## Lab results on the real code and the sketched road (4 Lab seeds)
| Difficulty | Health | Random plans win | Good plan wins / Anchor | Best plan wins / Anchor |
|---|---|---|---|---|
| Easy | 0.156 | 72% | 100 / 93 | 100 / 99 |
| Normal | 0.30 | 39% | 80 / 77 | 90 / 74 |
| Hard | 0.247 | 7% | 85 / 52 | 100 / 87 |
| Expert | 0.22 | 10% | 95 / 65 | 100 / 100 |

These match the brief's model within a few points (the brief had Hard 8%, 90 / 56, 100 / 77). Without the Flamethrower: Hard good plan 95 / 53, Expert 100 / 83. Without the Rail: Hard 80 / 30, Expert 95 / 41. Neither tower carries the level on this measure; the 16-seed check on the traced road decides.

## Tests
- The FIND is found once; lint passes. `s154.test.ts`: 5 of 5 (run with `BASE=` a copy before S-154): 7 waves, every creature exists, the Wyrm once in Wave 7 and `finalOnly`, the health numbers, nothing else in any level changed.

## Not tested
- The traced road (not painted yet), a played battle, a Chromebook.

## Final (December 10, 2026, Test 80)
On AI Studio's traced road (Studio da2a8ca, coverage 0.99, trail 2,158 px) the same numbers hold, so they are final. 4 seeds: Easy 77% random wins, Normal 45, Hard 11, Expert 17; best plans win 85 to 100%. 16 seeds: Hard good plan 89 (control), 93 without the Flamethrower, 79 without the Rail (gap 10, on the line); Expert best plan 100 in all three. The Wyrm landing at 80% health was tried and did not help. Results: `tools/power-plan/step8/out/` (`tr4_`, `r3_`, `l80_`).
