# W8-L2 robot voice test (Dec 26, 2026)

Right and wrong readings of the 64 Greek word part words and the 16 phrases, sent to the live speech checker.

- `gen.py` makes the clips, `send.py` sends them, `phrases.py` does both for the phrases. `score.mts` scores the saved answers with the game's own code, so a rule change needs no new readings.
- `replies-w8l2.jsonl` (2,744 answers) and `replies-phrases.jsonl` (128). About $1.60.
- pico with sound tags misreads vowels, so it is left out of the scores. These are computer voices. They say nothing sure about a student.
