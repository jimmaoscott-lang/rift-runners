# Dec 27, 2026 (night): the words Mr. Scott missed in World 4, and a sweep of every made-up word

Report: Test 229 in `docs/STUDIO-TESTS.md`. Studio b586a85. About 2,650 clips sent, about $1.50. No person's voice is in any file here.

- `gen.py`, `replies-right.jsonl` (180 answers): the 17 words he missed on the first try in World 4 on Hard and three he did not miss (paif, glaim, train), read right by nine voices (flite rms, slt, awb from sounds; piper libritts 12, 87, 203, 415, 640, 300). `score.mts` scores them with the Studio's own rules (run it with tsx from a Studio copy).
- `sweep.py`, `replies-sweep.jsonl` (1,428 answers), `sweep-scored.json`: all 476 made-up words, read right by three piper voices from `docs/word-ipa.json`. **Use it for the sounds the checker expects, not for pass counts:** the sweep clips have no stress mark and pass far less often than the nine-voice clips. 53 words are never read the wanted way; the list is in Test 229.
- `refs.py`, `replies-refs2.jsonl` (855), `replies-refs1.jsonl` (63), `replies-theng.jsonl` (180): other checker spellings (azureRef) for ten of those words, each with right and wrong readings. `score_refs.mts` prints passes by word, reading and spelling.
- Result: prompt S-511 changes five spellings (grob, plaip, houn, thoab, doip). rupe, vede and theng are tap only already (`noSpeak`). No spelling was found for theng: every one that accepts "theng" accepts "thing" too.
- Not explained: praif. The checker expects the right sounds and seven of nine voices pass. His own readings are needed (the mic test page).
