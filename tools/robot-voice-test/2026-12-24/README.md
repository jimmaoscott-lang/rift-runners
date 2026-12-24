# Dec 24, 2026: the rest of the World 6 clips, and Mr. Scott's 60 words

Report: Test 177 in `docs/STUDIO-TESTS.md`. Azure Speech was on the Standard plan for both.

- `replies-world6-rest.jsonl`: the checker's raw answers for the 635 clips that `../2026-12-23-world6/` could not run (made with that folder's `gen.py` and `sel.json`). **Replay these for free** after any mic rule change with `../2026-12-23/score.mts`. 0 azure-400 answers in 635.
- `scored-world6-rest.json`: the verdicts with Studio dfa11ff (S-390 is in).
- `real-voice-mr-scott.json`: Mr. Scott's own 63 tries on the 60 real-voice words from the mic test page. Scores only, no recording, an adult's voice. Never put a student's file here.
- **Held-back half (Test 178):** words of `replies-world6-rest.jsonl` whose md5 hash starts with an even byte were kept out of tuning for S-406 and used once as its fair check (`studio-code/S-406/s406.test.mts`, `isHold`). They have now been looked at, so a third pass needs new clips for a fair check.
