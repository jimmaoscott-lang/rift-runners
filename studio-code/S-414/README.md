# S-414: Rift Seal questions that need the passage

Written and tested by Claude (Dec 24, 2026) on a scratch copy of Studio dfa11ff. Nothing was pushed to the Studio.

## What it changes
Data only: the tap path questions of all four Rift Seals (40 questions: 3 on short, 3 on normal, 4 on long). The passages, titles, screen, pay and the 2 of 3 or 3 of 4 rule do not change. No new clip is needed.

## Files (copy exactly)
| File | What to do |
|---|---|
| `riftSeal.ts.edits.txt` | `src/data/riftSeal.ts`, 5 edits in order; each FIND appears once |

## Tests (scratch copy)
- Lint and build pass. The edit file applied to dfa11ff gives exactly the tested file.
- `tools/studio-tests/s414/s414.test.mts` 7 of 7 (set `BASE` to a Studio folder without S-414 for the last one).
- `tools/studio-tests/s414/s414_play.py` 168 of 168 at 1366 x 768 and at 1093 x 614: every question of every Seal at every length.
- Every choice decodes at its level, passes the classroom-safe check and has a clip.
- Not tested: audio by ear, a Chromebook, students.
