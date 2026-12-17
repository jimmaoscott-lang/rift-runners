# S-276: Titan Forge words and locks by sound

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio 60ffa0c.

## What it adds
- The level W5-L5 Titan Forge (boss): 60 real words and 22 runes, all picked from the W5-L1 to L4 banks, four locks (ar; or, ore, oar; er, ir, ur; air, are) through a new per-level `lockGroups` setting, three cutscene captions, the boss badge. It borrows Charger Ridge's map, towers and waves until S-280.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `App.tsx.edits.txt` | 1 FIND and REPLACE block |
| `RuneForgePanel.tsx.edits.txt` | 3 FIND and REPLACE blocks |
| `TitleScreen.tsx.edits.txt` | 1 FIND and REPLACE block |
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 6 FIND and REPLACE blocks |
| `lockRule.ts.edits.txt` | 1 FIND and REPLACE block |
| `metrics.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `sim.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE block |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. `s277.test.mts` (in S-277) covers it.
