# S-180: spoken vowel sounds, appended as ready-made frames

Made by Claude (December 12, 2026) from Studio f3daa41, after AI Studio got stuck twice recording and appending these four clips. Nothing was pushed to the Studio.

## Mr. Scott's picks (vowel-sound-pick.html, Dec 12)
| Key | Pick | Cut from the game's own clip of |
|---|---|---|
| snd:a (short a) | a1 | "at" (0.20 s of sound) |
| snd:o (short o) | o2 | "odd" (0.27 s) |
| snd:a_e (long a) | ae2 | "ate" (0.15 s) |
| snd:o_e (long o) | oe2 | "oat" (0.17 s) |

Each is the vowel cut out of a word the game already says in Leda's voice, so it is spoken (pitch falls 5 to 11 semitones), never held on one note.

## Files
- `1-snd_a.frames.mp3` to `4-snd_o_e.frames.mp3`: bare MP3 frames (no ID3 tag, no Xing or LAME header), 24 kHz mono 64 kbps like the sprite. Appending them to `public/assets/audio/words/sprite.mp3` in order 1, 2, 3, 4 leaves every old byte in place. `*.b64.txt` is the same bytes as base64 text, in case only text can be read.
- `manifest-lines.json`: the exact new "en" values for the four keys.
- `check.json`: sizes and SHA-256 of the sprite before (14,276,781 bytes) and after (14,292,909 bytes), and of each frame file.
- `candidates/`: every choice on the pick page (reference only).
- Made with `tools/vowel-pick/make.py` (choices) and `tools/vowel-pick/append.py` (frames, timings, checks).

## Tests (on a scratch copy of f3daa41)
- After the append, the old audio decodes identically, sample for sample, in ffmpeg and in Chromium (decodeAudioData, max difference 0).
- Each new span: sound inside, silence before and after (Chromium). clip_check.py: no cut start or end, sound 0.15 to 0.28 s, pitch moves 5 to 11 semitones.
- The Studio's `npm run check:audio`: 207 problem clips before and after (all older clips); none of the four new spans is flagged.
