# S-251: Lava Steps waves and health

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at ddc9d71 with S-246 to S-250 applied. Nothing was pushed to the Studio.

## What it adds
- Seven waves on one road, Easy flocks, 640 start crystals, health Easy 0.16, Normal 0.22, Hard 0.34, Expert 0.34, the Rocket Launcher in the tower bar.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 2 FIND and REPLACE blocks |

## Tests (scratch copy)
- Lint and build pass.
- `tools/studio-tests/w5l2/s248_251_play.py` in headless Chrome: 31 of 31 at 1366 x 768 and at 1093 x 614 (the scout card there was a throwaway stand-in).
- Smart plan on the built level: Easy 8 of 8, Normal 8 of 8, Hard 8 of 8, Expert (95% reader) 8 of 8. Careless plan: Normal 7 of 8, Hard 0 of 8.
