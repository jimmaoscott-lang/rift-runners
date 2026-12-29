# S-525: the third word sound file (words3)

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 95635ad with S-524.

## What it adds
- words2 is closed at 20,016,237 bytes (the game check stops a sound file at 20 MB). Every new word clip, and every word recorded again, goes at the end of words3.
- The two Studio pages that name the open file now say words3.
- The clips are recorded by AI Studio in the same prompt. `npm run check:audio` fails until public/assets/audio/words3/ holds its sprite.mp3 and manifest.json.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BUILD.md.edits.txt` | BUILD.md, 1 block |
| `VOICE-RECORDING.md.edits.txt` | docs/VOICE-RECORDING.md, 2 blocks |
| `audio.ts.edits.txt` | src/lib/audio.ts, 1 block |
| `check-audio.mjs.edits.txt` | scripts/check-audio.mjs, 1 block |

Do not copy anything else (this folder has no other file).

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `words3_test.py` with a stand-in words3 of 35 clips: 10 of 10. Older words keep their file, new words play from words3, a word recorded again wins, a missing words3 is skipped, and the check refuses any change to words2.
- Not tested: AI Studio's own recording, the real sync, audio by ear.
