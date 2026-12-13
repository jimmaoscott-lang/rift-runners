# S-199: Barnacle Wreck's own waves and draft health

Written and tested by Claude (December 13, 2026) on Studio 8993f1e plus S-197 (mocked on the brief's sketched roads) and S-198. One edit to `src/data/level1.ts`, placed right after the `W4_LEVEL4` entry. It does not touch the map lines S-197 adds, so it fits AI Studio's real trace too.

## What it sets
- Start 580 crystals. Seven waves from the brief (`tools/power-plan/step8w4l4/waves_draft.json`), labeled for the Lab, every group alternating the two rifts from Wave 1. New creatures come alone first: a Barnacle Brute at the end of Wave 1, a Jelly Drifter at the end of Wave 2, a Mist Stalker at the end of Wave 3.
- **Draft health: Easy 0.16, Normal 0.25, Hard 0.28, Expert 0.285.** Final health comes at stage 6 on AI Studio's traced roads and Claude's traced ground.

## How the health was set (winning plans, `tools/difficulty/score.mts`, repaired robot v3.1)
Measured on the scratch copy with the real Fog, Brute, Jelly and zap rule (S-198) on the sketched roads. Siren Reef (closed, played and approved) at its own health on the same build for comparison.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| Target (winning plans) | 85 to 95 (random 70+) | 60 to 70 (random 30+) | 40 to 50 (best 95+) | 25 to 30 (best 80+) |
| Barnacle Wreck at the brief's draft (0.16, 0.21, 0.28, 0.285) | 87 (random 81) | 79 (random 62) | 43 (best 98) | 30 (best 100) |
| Barnacle Wreck, Normal at 0.25 | | 73 (random 49) | | |
| Siren Reef at its health (0.24, 0.32, 0.285, 0.285) | 86 (random 77) | 74 (random 43) | 37 (best 100) | 36 (best 100) |

Easy, Hard and Expert sit inside their targets at the brief's draft and stay. Normal came out easier than Siren Reef and above its range, so it moves from 0.21 to 0.25 (73, level with Siren Reef; Mr. Scott finds every level a tiny bit easy, and level 4 should not be easier than level 3). 4 Lab seeds on Easy and Normal, 8 on Hard and Expert.

## Files
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 1 |
| `S-199.patch` | reference diff |

Claude's test: `studio-code/S-198/s198_199.test.ts` (with `WAVES=tools/power-plan/step8w4l4/waves_draft.json HEALTH=0.16,0.25,0.28,0.285`): 6 of 6. Lint and build pass. Browser `tools/studio-tests/s198_barnacle.py` 14 of 14 at both sizes. Made with `tools/studio-tests/w4l4/s199_patch.py ROOT 0.16 0.25 0.28 0.285`.
