# Robot voice mic test, all built worlds (December 23, 2026)

A sample run of the plan in `../README.md`: free offline voices read each word right and wrong, the clips go to the game's own speech worker, and the Studio's `scoreAzureWord` gives the verdict. No person's voice is in any file here. Report: Test 168 in `docs/STUDIO-TESTS.md`.

## What was run

- **All worlds:** 134 words (4 per level, 10 for Vault Gate), each read right and as its two tap choices, in 5 Piper LibriTTS voices (12, 87, 203, 415, 640). 2,010 clips, 39.9 minutes of Azure audio. Scored with Studio 0c465c4 plus S-381 to S-388 from `studio-code/` at repo commit 6709925.
- **Rune Hall:** 16 ending words, 60 readings, 5 voices, 300 clips, 6.4 minutes. Scored with the same code.

## Files

| File | What it is |
|---|---|
| `dump.mts` | Lists every built level's words (run with tsx from a Studio clone root, `OUT=words.json`) |
| `select.py` | Picks the risky words (rules in `../README.md`) and writes `sel.json` |
| `gen.py` | Makes the clips (needs `pip install piper-tts`, ffmpeg, and the voice in `voices/`). `gen-rune-hall.py` is the Rune Hall list |
| `run.py` | Sends each clip to the speech worker, one at a time. It skips clips already answered, so it can be stopped and started |
| `score.mts` | Scores the saved answers with a Studio copy (run with tsx from the Studio root, `RES=` and `OUT=`) |
| `replies-all-worlds.jsonl`, `replies-rune-hall.jsonl` | The checker's raw answers, one line per clip. **Replay these for free** after any mic rule change: run `score.mts` on them, no Azure time needed |
| `scored-all-worlds.json`, `scored-rune-hall.json` | The verdicts on Dec 23 |

## Reading the results

- ok 1: the word was read right, so the game should credit it. ok 0: a planned wrong reading, so the game should refuse it.
- A wrong reading counts as accepted only when 2 or more of the 5 voices pass it.
- Clean adult robot voices test "accepts wrong words" well and "refuses right words" only roughly.
- espeak sounded out the made-up tap choices. Six were fixed by hand in `gen.py` (FIX). The sounds used for every clip are in the `phon` field.
