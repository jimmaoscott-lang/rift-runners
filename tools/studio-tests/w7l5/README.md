# W7-L5 Keeper Throne: stage 2 tools (Dec 25, 2026)

- `mkcopies.sh BASE OUT 434 435 437 438 439`: chained scratch copies of the Studio, one for each prompt. The `s###_patch.py` files are the source of the studio-code folders (edit files made with `tools/power-plan/round3/make_edits.py`, checked with `../apply_edits_check.py`).
- `s434_435.test.mts`: words, orders, Seal. `WORLD=1` after S-438, `CLIPS=1` after S-436. `s437_439.test.mts`: tower, creatures, map, waves, scout reports, the Lab.
- `built_vs_draft.mts LAB_COPY BUILT_COPY`: the built level against the Lab draft (64 battles, 0 different).
- `w7l5_words_play.py`, `w7l5_play.py`: headless Chrome, with `PYTHONPATH=tools/studio-tests/pyshim`. Set `PART=1`, `2` or `3` on the first and parts `a`, `b`, `c` on the second to run them side by side.
