# S-250: Scout report card: logic and wiring

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at ddc9d71 with S-246 to S-249 applied. Nothing was pushed to the Studio.

## What it adds
- `src/lib/scoutReport.ts`: which gap gets which card (World 5: scout before Waves 3, 5 and 7, battle order before 4 and 6), the pay and the tappable words.
- `App.tsx`: opens the card between waves.
- **AI Studio writes the card itself** (`src/components/ScoutReportCard.tsx`); the prompt says how. The build fails until that file exists.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `App.tsx.edits.txt` | 9 FIND and REPLACE blocks |
| `scoutReport.ts` | New file: copy whole to `src/lib/scoutReport.ts` |

## Tests (scratch copy)
- `s250.test.mts` 5 of 5.
- `tools/studio-tests/w5l2/s248_251_play.py` in headless Chrome: 31 of 31 at 1366 x 768 and at 1093 x 614 (the scout card there was a throwaway stand-in).
