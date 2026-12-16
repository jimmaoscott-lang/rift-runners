# S-256: Obsidian Hall map, waves and health

Written and tested by Claude (December 16, 2026) on a scratch copy of the Studio at d79e5bf with S-253 and S-255 applied. Nothing was pushed to the Studio.

## What it adds
- The traced map: Mr. Scott's painting, two roads that join, eight pillars with no building, tower ground.
- Seven waves (with an Easy list), start crystals 640, the Prism Tower on the tower bar, Rainbow Prism locked.
- Health: Easy 0.12, Normal 0.22, Hard 0.25, Expert 0.27.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE block |

## Tests (scratch copy)
- Lint passes. Covered by `studio-code/S-257/s257.test.mts`.
- Balance Lab on the built level: the smart plan wins 8 of 8 on every difficulty (Anchor left: Easy 20, Normal 20, Hard 19.4, Expert 17 with a 95% reader). The careless plan loses Normal (no Sentinel Lens) and wins Easy.
- Robot: Easy random plans win 81%; Hard rule 3 passes (the most any one tower is worth is 6 points; the limit is 15).
- Browser play 31 of 31 at both sizes.
