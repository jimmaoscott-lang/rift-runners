# Dec 27, 2026: the words the mic refused in Mr. Scott's Sheet data

Report: Test 218 in `docs/STUDIO-TESTS.md`. 306 clips, about $0.17. No person's voice is in any file here.

- `words.json`: the 33 words from his Dec 26 night sitting that were not right on the first try (pattern and checker spelling from Studio 7ba812d).
- `gen.py`: right readings only. flite rms, slt and awb from sounds; flite and pico from text for real words. `send.py` posts them (it sends each word's checker spelling).
- `replies-right.jsonl` (174 answers): 133 pass, 41 miss with the Studio 7ba812d rules. These voices are refused about 1 time in 4 on any word, so this is a hint only. It did not reproduce blast and blend.
- `gen_cut.py`, `replies-cut-start.jsonl` (132 answers): the same clips with the first 50 or 90 thousandths of a second of the word cut off. Of 56 accepted clips, 19 and 30 turn into a miss.
- His own readings of six of these words are in `tools/studio-tests/mic-fixtures/2026-12-27b.json`. They, and not these clips, are the evidence for S-488.
