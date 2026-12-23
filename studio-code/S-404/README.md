# S-404: the mic rule for prefixes. DO NOT COPY YET

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio ea4c66b with S-395 and S-396 (it also fits after S-400 to S-402).

## What it adds
- Waits for the robot voice test (about Jan 1). The prompt's Status line says when it is ready.
- The base alone (lock for unlock) opens the Sound check and counts no miss. Another prefix, or re- read as "rye", is a miss.
- The clear and the quick re- and pre- both pass.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `prefixWords.ts.edits.txt` | src/data/prefixWords.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 5 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 1 block |

Do not copy `S-404.patch` or `s404.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all six folders applied in order to ea4c66b give exactly the tested files.
- `s404.test.mts`: 12 of 12. 4,521 older cases unchanged.
- Mic replay: 1,551 saved lines and 2,310 saved robot replies give the same answer.
- `tools/studio-tests/w7l3/w7l3_words_play.py` with S404=1: 24 of 24 at both sizes.
- Not tested: answers from the real speech checker on these words.
- Not tested: a real mic, audio by ear, a Chromebook.
