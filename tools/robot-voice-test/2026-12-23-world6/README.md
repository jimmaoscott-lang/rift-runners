# More World 6 words, robot voices (December 23, 2026)

A second set for the World 6 mic rule (S-390, Test 169). `select.py` picked 99 World 6 real words that were not in `../2026-12-23/`: 36 with their two wrong readings, 63 read right only. 855 clips planned.

- `replies-world6-more.jsonl`: the checker's raw answers for the first 220 clips (25 words; 20 wrong readings of 10 of them). Then the speech worker began answering azure-400 for every clip, so the run stopped.
- **Still to run: 635 clips.** They were never used to set the rule, so they are the fair check of it. Run `gen.py` (it uses this folder's `sel.json`), then `../2026-12-23/run.py`, when the checker answers again.
- `gen.py` has 22 wrong readings fixed by hand, because espeak read them another way (`FIX`).
- Score with `../2026-12-23/score.mts`, or run `studio-code/S-390/s390.test.mts`. The voices and file format match `../2026-12-23/README.md`.
