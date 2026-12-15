# S-238: Cinder Gate's waves, towers, start crystals and health

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at d8e5568 with S-233 to S-237 applied. Nothing was pushed to the Studio. Script: `tools/studio-tests/w5l1/s238_patch.py`. Apply S-233 to S-237 first.

## What it adds (level1.ts, 2 edits)
- `W5_L1_WAVES` (7 waves) and `W5_L1_WAVES_EASY` (the same waves with half the flocks), placed just before `W5_LEVEL1`.
- In `W5_LEVEL1`, S-233's stand-in lines are replaced: 7 waves, 640 start crystals, Barnacle Wreck's tower list plus the Cryo Cannon, Deep Freeze locked (`lockedSpecs: { cryo: 'a' }`; the three upgrades World 4 held back are open), Easy flocks, and health **Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29**.

## The waves
| Wave | Magma Slugs | Ash Imps (Easy) | Tide Runners | Barnacle Brutes | Gull Swarms (Easy) |
|---|---|---|---|---|---|
| 1 | 1 (alone, last, road A) | 0 | 8 | 3 | 0 |
| 2 | 3 | 4 (2), alone, last, road B | 6 | 2 | 6 (3) |
| 3 | 4 | 5 (3) | 6 | 3 | 4 (3) |
| 4 | 5 | 6 (3) | 8 | 4 | 6 (3) |
| 5 | 6 | 7 (4) | 9 | 5 | 6 (3) |
| 6 | 7 | 8 (4) | 10 | 6 | 8 (4) |
| 7 | 8 | 10 (5) | 12 | 6 | 8 (4) |

## How the health was set (smart plans on the traced map; the robot is a floor alarm only)
| | Health | Smart plan | Robot (winning plans) |
|---|---|---|---|
| Easy | 0.08 | careless plan wins 8 of 8, Anchor 20 of 20 | 96% |
| Normal | 0.17 | careless plan wins 5 of 8 | 78% |
| Hard | 0.26 | best plan wins 8 of 8, Anchor 20; careless plan 0 of 8 | 47% |
| Expert | 0.29 | best plan, 95% reader: 8 of 8, Anchor 14 of 20 (two sets of rolls); 7 of 8 at 0.30 | 19% |

Rule 3 on Hard 0.26: without the Tesla Spire the robot's winning plans fall 13 points (47 to 34), inside the 15 point limit. Full table: `docs/BALANCE-RESULTS.md`.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 2 |
| `S-238.patch` | reference diff |
| `s235_238.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s235_238.test.ts`: 9 of 9 (waves, Easy flocks, health, crystals and towers equal `tools/power-plan/step9w5l1/waves_s2.json`; the best plan wins Expert on the built level with every spot legal; Barnacle Wreck keeps its own battle).
- Game in headless Chrome at both sizes (`s237_238_play.py`, 22 of 22): 640 crystals, the Cryo Cannon in the tower bar, Deep Freeze can not be bought and Ice Lance can, every wave's creatures and roads as in the table, Easy flocks. Console clean.
- The whole chain S-233 to S-238 applied to a fresh copy of d8e5568 equals the tested copy; `s233.test.mts` 7 of 7 and `s234.test.mts` 7 of 7 still pass on it.

## Not tested
- How the level feels. Mr. Scott's play at stage 8 is the final check on health.
