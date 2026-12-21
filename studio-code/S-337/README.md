# S-337: split the words sound into two files (words and words2)

Written and tested by Claude (Dec 21, 2026) on a scratch copy of the Studio. Base: Studio 2b5d32c (S-330 to S-352 synced).

## Why
The AI Studio sync to GitHub stopped carrying public/assets/audio/words/sprite.mp3 once it grew past about 33 MB (S-319 once, then S-328 and S-335: Tests 144, 148, 150). Every version up to 33,162,477 bytes synced; the 34.8 MB ones did not, and the sync shows no error. So all 185 Storm Gantry word, rune and part clips point past the end of the file on GitHub, and they play nothing.

## What it does
- **words/ is closed.** words/sprite.mp3 stays exactly the file on GitHub today: 33,162,477 bytes, SHA-256 7935828b0108e52549410ffd7cbce4cafe59f39f5caa41f7b7b158956213f2d2, 4,145.28 seconds. Nothing is added to it again.
- **words2/ is new:** public/assets/audio/words2/sprite.mp3 and manifest.json, the same kind of file (24,000 Hz, mono, 64 kbps constant bit rate, made with ffmpeg and libmp3lame), so S-336 still plays each clip from its own few kilobytes. It starts with the 185 Storm Gantry clips; S-329 and S-333 then add to its end, as every level did before with words/.
- **The game reads both.** audio.ts lists the packs (WORD_PACKS = words, words2) and puts every words2 clip into the one word list with its own sound file beside it. A key in a later pack wins, so a clip recorded again later goes in the newest pack. If words2 cannot be read, it is skipped and every older word still plays.
- **check:audio checks both packs.** It fails if words/sprite.mp3 is not the closed file byte for byte (size and SHA-256), if a key is in both manifests, if a pack's manifest names the wrong sound file, if a pack is not the layout S-336 needs, or if the open pack passes 20 MB (then Claude starts words3). It prints one line per pack.

## Files
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 4 edits |
| `check-audio.mjs` | scripts/check-audio.mjs: replace the whole file with this one |

Do not copy `S-337.patch` (reference only). The tests are in `tools/studio-tests/s337/`.

## How words2 is made (AI Studio, no new recording)
AI Studio's own copy of words/sprite.mp3 already holds the 185 clips S-335 recorded (it runs to 4,363.80 s, 34,910,637 bytes; the clips sit at 4,145.5 to 4,363.3 s by its manifest). It decodes each one by its manifest start and length, joins them with 0.3 s of quiet, encodes once with

    ffmpeg -i joined.wav -ar 24000 -ac 1 -c:a libmp3lame -b:a 64k public/assets/audio/words2/sprite.mp3

and writes each clip's new start and length into words2/manifest.json. Then it removes those 185 keys from words/manifest.json and cuts its words/sprite.mp3 back to its first 33,162,477 bytes. AI Studio has always added clips by appending frames and never rewrote the start of the file (the header's frame count is still the old one), so the cut gives the GitHub file exactly; check:audio confirms it by SHA-256.

## Tests (scratch copy of 2b5d32c)
- The edit file applied to 2b5d32c gives exactly the tested audio.ts (`apply_edits_check.py`). Lint and build pass.
- Stand-in words2 (`tools/studio-tests/s337/make_words2.py`): the 185 keys, each a real clip cut out of words/sprite.mp3, joined and encoded with the command above, 1.55 MB. A second step (`append_words2.py`) appends 160 more clips the way AI Studio appends (stand-ins for S-329's 151 choices and S-333's 9 card words): 345 clips, 2.91 MB.
- `s337.test.mts` 11 of 11: the merge (later pack wins, own sound file kept, a missing pack skipped); words/ is the closed file byte for byte; words2 has the S-336 layout; every key in docs/word-ipa.json has a clip in exactly one pack and every clip ends inside its own file; check:audio passes the built packs and refuses an append to words/, a key in both, a 44.1 kHz VBR words2 and a manifest naming the wrong file.
- check:audio on the scratch: the words pack's results are the same 211 older lines as before the split (key for key); re-encoding the 185 added no new failure (all 16 flagged stand-ins come from clips that already failed in words/).
- `s337_play.py` (vite preview, byte ranges): 20 of 20 at 1366 x 768, 19 of 19 at 1093 x 614. World 1 and Cloud Deck words play from small pieces of words/; Storm Gantry's word plays from words2/, its Sound tiles play their parts, and every played piece equals the clip from a full decode of its own file, sample for sample; with words2 missing, World 1 still plays and Storm Gantry stays quiet with no big download; 150 words2 clips by byte range equal the full decode (difference 0).
- `w6l4/s327_words_play.py` (now reads both packs) 11 of 11 at both sizes; `s336.test.mts` 6 of 6.
- The listening page (word-sound-check.html) now reads words2 as well; checked with and without it.
- Not tested: AI Studio's own cut and encode, the real sync (the reason for the change), a Chromebook, audio by ear.
