# W8-L1 robot voice test (Dec 25, 2026)

Right and wrong readings of the 64 Latin prefix words and the 16 phrases, sent to the live speech checker.

- `gen.py` makes the word clips and sends them; `phrases.py` does the same for the phrases (on the Rift Seal's passage check). `score.mts` and `phrases_score.mts` score the saved answers with the game's own code, so a rule change needs no new readings.
- `replies-w8l1.jsonl` (2,568 answers) and `replies-phrases.jsonl` (128). 2,696 readings, about $1.50.
- Voices: flite rms, slt and awb, and pico2wave, all free from apt. A voice name ending in `-t` was given plain text and sounds the most human. pico with sound tags misreads r vowels, so it is left out of the scores.
- These are computer voices. They say nothing sure about a student.
