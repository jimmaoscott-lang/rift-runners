# W8-L3 robot voice test (Dec 27, 2026)

Right and wrong readings of the 32 new words and the 16 sentence cards, sent to the live speech checker.

- `gen.py` makes the clips, `send.py` sends them, `sentences.py` does both for the sentences. `score.mts` and `score_sentences.mts` score the saved answers with the game's own code, so a rule change needs no new readings.
- `replies-w8l3.jsonl` (1,272 answers) and `replies-sentences.jsonl` (128, with the two question sentences changed at stage 2). About $0.80.
- Words, without the pico voice with sound tags (it misreads vowels): right 182 pass, 30 Sound check, 5 miss of 217. First part left off: 0 pass.
- Sentences: 60 of 64 right readings pass, 64 of 64 wrong ones are caught with the changed word marked.
- "read" can not be used in a sentence card: the checker scores it as "red" and fails every right reading (4 of 4).
- These are computer voices. They say nothing sure about a student.
