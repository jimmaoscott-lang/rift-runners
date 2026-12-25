# S-442: the Keeper's name bar stays in sight

Written and tested by Claude (Dec 25, 2026) on a scratch copy of Studio 4c4a225 with S-441.

When the Vault Keeper is near the top of the map, his name and health bar slide down to sit just under the top bar. Drawing only, and only for the Vault Keeper.

| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |

Tests: lint and build pass; the edit file gives exactly the tested file. The name is in sight at four spots on the road at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500. `w7l5_play.py`: part a at 1093 x 614, part b at 1366 x 768 and part c at 1093 x 500 all pass; `s437_439.test.mts` 8 of 8; the Keeper's looks 12 of 12 at both full sizes.
