# W8-L4 robot voice test (Dec 27, 2026)

Right and wrong readings of the 24 new words and the 8 passages, sent to the live speech checker before the Words batch.

- `gen.py` makes the clips, `send.py` sends them, `passages.py` does both for the passages, `natural.py` does both in more natural voices. `score.mts` and `score_passages.mts` score the saved answers with the game's own code, so a rule change needs no new readings. For the natural passages, put lib12, lib87, lib203 and lib415 in the voice list of `score_passages.mts`.
- `replies-w8l4.jsonl` (1,000 answers), `replies-passages.jsonl` (144), `replies-natural-words.jsonl` (144), `replies-natural-passages.jsonl` (96). About $1 in all.
- **Words, right readings, natural voices:** 120 pass, 17 Sound check, 7 miss of 144. Rough voices (no pico with sound tags): 132, 33 and 9 of 174. First part left off: 0 pass.
- **Passages, right readings:** 63 of 64 pass (32 of 32 natural, 31 of 32 rough). One wrong word in a sentence: that word is marked 48 of 48 times.
- Found and fixed in S-500: the checker sends "yoo" as one sound (communicate, biofuel), and telepathy starts with a weak beat, so its t can sound like d and its p like k or t.
- Watch: telepathy (rough voices still refused 2 of 5) and subtotal (natural voices refused 2 of 6).
- These are computer voices. They say nothing sure about a student.
