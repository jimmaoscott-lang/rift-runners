# S-500: Blackout Hollow word parts: new words

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 0f2983e.

## What it adds
- 24 new words and 12 made-up words in the Latin and Greek word tables: parts, tile sounds, second cards and the place of the loud vowel.
- Two names in the Sound check's list (altimeter, topographic).
- Telepathy starts with a weak beat, so its t may sound like d, and its light p opens a Sound check in place of a miss.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `greekWords.ts.edits.txt` | src/data/greekWords.ts, 2 blocks |
| `latinWords.ts.edits.txt` | src/data/latinWords.ts, 3 blocks |
| `speech.ts.edits.txt` | src/lib/speech.ts, 1 block |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 1 block |

Do not copy `S-500.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s500_502.test.mts` (in S-502) after S-502: 17 of 17.
- 32,046 saved mic readings of older words: 0 different.
- Robot voices: `tools/robot-voice-test/w8l4/`.
