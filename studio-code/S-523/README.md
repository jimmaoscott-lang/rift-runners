# S-523: Heart of the Rift words, locks and story

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 95635ad with S-522.

## What it adds
- The last level: 64 real words and 8 made-up words (tap only), all from the levels that taught them; four locks, one for each way to read a long word; the story "The Road So Far" in eight parts; scene captions in English and Spanish.
- The level is open with the Blackout Hollow map, waves and towers as a stand-in. S-526 to S-528 bring its own.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |
| `stories.ts.edits.txt` | src/data/stories.ts, 1 block |

Do not copy `S-523.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s522_524.test.mts` (in S-524): 11 of 11. Every word is the very row of the level that taught it.
- Robot voices on the story: 48 of 48 right readings pass and 24 of 24 wrong words are marked (`tools/robot-voice-test/w8l5/`).
