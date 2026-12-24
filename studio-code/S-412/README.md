# S-412: scout report wording and World 6 question order

Written and tested by Claude (Dec 24, 2026) on a scratch copy of Studio dfa11ff. Nothing was pushed to the Studio.

## What it changes
Data only, 22 of the scout reports.
- "close it out" is gone from every report. The recorded clip for close says the "near" word, so a tap on it gave the wrong sound.
- Vault Gate Wave 6 no longer says a ray hides. On Easy a ray is plainly visible, so the line was false there. The report now asks what the clock does to the swarm.
- Cloud Deck, Storm Gantry and Overlord Spire each ask their kinds of question in their own order. Before, four levels in a row asked the same three kinds before Waves 2, 4 and 6.
- No new word needs a clip. The card, pay, schedule, waves and pictures do not change.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 9 blocks |

Do not copy `S-412.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit file applied to dfa11ff gives exactly the tested file.
- `tools/studio-tests/s412/s412.test.mts` 7 of 7.
- `tools/studio-tests/s412/s412_play.py` 76 of 76 at 1366 x 768 and 1093 x 614.
- Word check: 0 flags.
- Not tested: audio by ear, a real mic, a Chromebook.
