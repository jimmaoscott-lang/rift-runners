# S-336: play each clip from its own small piece of the sound file

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio 47e50c4. One file: src/lib/audio.ts.

## Why
Every word, part and rune clip lives in one sound file, public/assets/audio/words/sprite.mp3 (69 minutes, 33 MB). Before any clip could play, the game downloaded the whole file and decoded all of it: about 800 MB of memory at the usual 48,000 samples a second (730 MB at 44,100). A school laptop or Chromebook cannot give that much, so the decode failed and every tap-to-read sound in every world went silent (Mr. Scott, Dec 20). The UI file (rule cards, 20 minutes) needed about 230 MB the same way.

## What it does
- Reads the first 4 KB of each sound file once and works out its layout: every frame in both files is exactly 192 bytes and 24 ms long, the audio starts at byte 237, and the encoder delay is in the file's header (576 + 529 = 1,105 samples).
- To play a clip, it fetches only that clip's frames plus 4 frames of lead-in (a frame may borrow up to 511 bytes from the frames before it), about 10 KB for a word, decodes that, and plays from the right spot. The last 80 clips are kept, so a second tap needs no download.
- Falls back to the old whole-file way only when a file's layout is different (another bit rate or sample rate, a VBR file, no header) or the server does not answer byte ranges. A network error just fails that one tap and asks again next time.
- Nothing else changes: the manifests, the sound files, how AI Studio adds clips (append to the end, as now), volumes, the stop and sequence rules.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 5 blocks |

Do not copy `S-336.patch` or `s336.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit file applied to 47e50c4 gives exactly the tested file.
- `s336.test.mts` 6 of 6: both files' layouts read right; every manifest clip's byte range is whole frames, has its lead-in and covers the clip; a file with no Info frame, a VBR header, a broken frame, a padded frame or extra bytes at the end is refused; a 44.1 kHz file is refused (plays the old way).
- `tools/studio-tests/s336/s336_play.py` (served with byte ranges by vite preview): 16 of 16 at 1366 x 768, 15 of 15 at 1093 x 614, 12 of 12 at the browser's own sample rate. Tapping "Hear the word" on World 1, World 4 and Cloud Deck plays sound, fetches only small pieces (never the whole file), and each piece equals the clip cut from a full decode sample for sample; 345 random clips from both files: difference 0. Storm Gantry stays silent until S-335 (its clips are past the end of the synced file) and does not fall back to the big download.
- `w6l3/w6l3_play.py` 32 of 32; `w6l4/s327_words_play.py` 9 of 11 (the same two misses as Test 148, waiting on S-335).
- Not tested: a real Chromebook (the reason for the change), real speakers.
