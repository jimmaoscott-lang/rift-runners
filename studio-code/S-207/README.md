# S-207: The Leviathan Deep's tower ground and final health

Written and tested by Claude (December 13, 2026, Test 101) on a scratch copy of the Studio at c231533 (S-203 to S-206 synced). Nothing was pushed to the Studio.

## What it changes
1. **Tower ground for W4-L5** (`src/data/buildGround.ts`): where a tower may stand. The S-189 rule is unchanged (the whole tower base 26 px from the road line and on traced open ground). Left out: both bay shores, the two tide pools, seaweed by the bays and the reef, rocks, the cliff base and the painted road edges. AI Studio's outlines from S-203 stay. Traced in `tools/placement/areas.json` (`w4-l5`).
2. **Final health** (`src/data/level1.ts`, the `W4_LEVEL5.balance` line): Easy 0.06 (kept), Normal 0.07 (was 0.10), Hard 0.095 (was 0.09), Expert 0.115 (was 0.11).

## Files
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | 2 edits: one header line and the `'w4-l5'` rows added after the last map's rows |
| `level1.ts.edits.txt` | 1 edit: the `W4_LEVEL5.balance` line |
| `S-207.patch` | reference diff |

## Tests (scratch copy)
- Lint and build pass. Built game against the Python rule (`tools/placement/engine_grid.py`): W4-L5 621 and 621, 0 differences.
- Health (`tools/difficulty/score.mts`, winning plans): see Test 101 in docs/STUDIO-TESTS.md.
