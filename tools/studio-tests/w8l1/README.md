# W8-L1 Rift Edge: stage 2 tools (Dec 25, 2026)

- `mkcopies.sh BASE OUT 447 448 449 452 453 454`: chained scratch copies of the Studio, one for each prompt. The `s###_patch.py` files (with `s453_badges.py` and the `.txt` sources) make the studio-code folders (edit files from `tools/power-plan/round3/make_edits.py`, checked with `../apply_edits_check.py`).
- `../w8l1_list.py`: the word list, tiles, sounds and clip needs (`--ts`, `--table`, `--gloss`, `--mic OUT.json`).
- `cliplists.py STUDIO PATCHED [--write]`: `docs/drafts/w8l1-{word,choice,card,phrase}-ipa.json` and the new keys in `docs/word-ipa.json`.
- `s447_449.test.mts` (env BASE = Studio before S-447, IPA = the `--mic` file; WORLD=1 after S-453, CLIPS=1 after S-451). `s452_454.test.mts` (env BASE = Studio with S-449 on).
- `built_vs_draft.mts LAB_COPY BUILT_COPY`: the built level against the Lab draft (64 battles, 0 different). LAB_COPY is S-449 plus the traced ground.
- `w8l1_words_play.py W H PORT` (PART=cards, tap or mic) and `w8l1_world_play.py W H PORT PARTS` (a map, b tower and creatures, c cards, v labels): headless Chrome, with `PYTHONPATH=tools/studio-tests/pyshim`. Run the parts side by side.
- Lab results on the built level: `tools/power-plan/step9w8l1/results/built/` (every tool there takes `BUILT=1`).
- `cardwords.mts tools/word-sound-check/extras docs/W8-L1-ORDERS.md` (run from the Studio root; stage 4, Test 201): makes the listening page extras `x0000000000.json` (card words), `x0000000000a.json` (word parts) and `x0000000000b.json` (phrases), which go last to `build.py` in that order. Rebuild after listening with CHANGED_SINCE set to the merged 833e47f manifests.
- `s457_patch.py STUDIO_COPY` (Build C) and `s457_look.py PORT SHOTS_DIR [x]`: how much of each road is under the first rift's label at four window sizes, and the color of the strip below the map on Worlds 1, 6, 7 and 8 (a third argument skips the strips).
- `s455_looks.py W H PORT PARTS` (p light, w wraith, h hulk, c drawing cost, run alone): flashing, calm motion, ring size and falls after S-455.
