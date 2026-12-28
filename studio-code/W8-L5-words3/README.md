# The third word sound file (words3), for the W8-L5 Words batch

Written and tested by Claude (Dec 28, 2026) on a scratch copy of Studio eabd3b4. **Not a prompt yet.** It goes into the first W8-L5 prompt that records clips (stage 2), because `check:audio` fails when words3 is on the list and the file is not there.

## Why
words2/sprite.mp3 is 20,016,237 bytes, and the game's own check stops a sound file at 20 MB (20,971,520). GitHub sync drops a sound file past about 33 MB.

## What it does
- **words2 is closed** at 20,016,237 bytes, SHA-256 607b156a8c7b516ddd55ff9aae1491c6a761ac1c74057b0cad2bbb3a02057bd8. Nothing is added to it again. Its manifest may still lose a key when a clip is recorded again.
- **words3 is new:** public/assets/audio/words3/sprite.mp3 and manifest.json, the same kind of file (24,000 Hz, mono, 64 kbps constant bit rate). Every new word clip, and every word recorded again, goes at its end.
- The game code that joins the files (`mergeWordPacks`, S-337) already takes any number of them, so only the list changes.

## Files
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 1 edit |
| `check-audio.mjs.edits.txt` | scripts/check-audio.mjs, 1 edit |

Do not copy `apply.py` (Claude's test helper).

## Also change at stage 2
- Studio BUILD.md and docs/VOICE-RECORDING.md: "words2" becomes "words3" as the open file, words2 closed.
- This repo: `tools/word-sound-check/build.py` and `tools/studio-tests/clip_scan.py` and `clip_hear.py` read words and words2 by name; add words3.
- AI-STUDIO.md, the line "Two words sound files".

## Tests
`tools/studio-tests/w8l5/words3_test.py SCRATCH`: 10 of 10. Stand-in words3 of 35 clips, 0.41 MB. Not tested: AI Studio's own recording, the real sync, a browser, audio by ear.
