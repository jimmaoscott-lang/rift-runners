# Dec 24, 2026: Worlds 1 and 5, and words that start with j, ch, sh or y

Report: Test 181 in `docs/STUDIO-TESTS.md`. Azure Speech was on the Standard plan. 3,870 clips, 74.5 minutes of audio, 0 failed answers. No person's voice is in any file here.

- `sel.json` (203 words): every World 1 word that the Dec 23 run did not use, every World 5 word that starts or ends with ch or sh or starts with j, and 6 real and 3 made-up words of each World 5 pattern. Each is read right and as its two tap choices. `select.py` picks them (needs `words.json` from `../2026-12-23/dump.mts`).
- `sel-pal.json` (33 words): every short-vowel word of Worlds 1 and 2 that starts with j, ch, sh or y, read right and with each of the other four short vowels. `genpal.py` builds the sounds by hand, so no clip depends on how the voice reads a made-up spelling.
- `gen.py`, `genpal.py`: make the clips (Piper LibriTTS voices 12, 87, 203, 415, 640). `fix.json`: three made-up tap choices whose sounds were fixed by hand. `run.py MANIFEST OUT`: sends the clips, three at a time.
- `replies-w1-w5.jsonl`, `replies-j-ch-sh-y.jsonl`: the checker's raw answers. **Replay these for free** after any mic rule change.
- **Held-back half:** words whose md5 hash starts with an even byte were kept out of tuning for S-411 and used once as its fair check (`studio-code/S-411/s411.test.mts`, `isHold`). They have now been looked at, so another pass needs new clips for a fair check.
