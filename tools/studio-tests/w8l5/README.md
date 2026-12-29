# W8-L5 Heart of the Rift: stage 2 tools (Dec 29, 2026)

Every patch script changes a scratch copy, never the Studio. Chain them in number order: s522, s523, s524, s525, s526, s527 (it runs `s527_badges.py`), s528, s530 (on hold, on top of s528). The new files of S-522 are in `new/`. All text comes from `tools/battle-orders/w8l5_text.py`.

- `mkcopies.sh STUDIO OUT 522 523 524 526 527 528` makes the copies; `pack.sh PREV THIS ### [COMMIT]` makes `studio-code/S-###` and runs `apply_edits_check.py`. S-525 also edits two Studio docs and a script, so its edit files were made with `tools/power-plan/round3/make_edits.py`.
- Stage 4: `cardwords.mts tools/word-sound-check/extras docs/W8-L5-ORDERS.md` (run from the Studio root) makes the listening page extra `x00000000000000.json`; it goes last. The story parts and lines are on the learning card page (`dump_rules.mts` adds them).
- `cliplists.py STUDIO [--write]`: `docs/drafts/w8l5-card-ipa.json` (35 words, words3) and `w8l5-story-ui.json` (8 parts, 2 lines), and the new keys in `docs/word-ipa.json`.
- `s522_524.test.mts` and `s526_528.test.mts`: rule tests, run from the Studio root with BASE and DOC set (WORLD=1 after S-527, CLIPS=1 after S-525). `words3_test.py SCRATCH`: the third sound file with a stand-in.
- `built_vs_draft.mts LAB_COPY BUILT_COPY` (PLANS=A runs one plan). LAB_COPY = the Studio with `patch_heart.py` and `ground.py` from `tools/power-plan/step9w8l5/`. 80 of 80 the same.
- `words_all.sh W H PORT LOGS [parts]` and `world_all.sh W H PORT LOGS [parts]` run `w8l5_words_play.py` and `w8l5_world_play.py`, parts side by side (JOBS sets how many). SHOTS=<folder> for pictures. Give each call about six parts, or it takes over two minutes. Serve the build with `../range_server.py`.
- `seal_aloud.py PORT OUT LEVEL LENGTH W H`: reads any Seal aloud with a stand-in checker and says whether the lit sentence and the Next button are on the screen (LEVEL like 7:5).
- Tower ground: `tools/placement/engine_grid.py PORT tools/placement/w8l5/levels_w8l5.json tools/placement/w8l5 8:5` (1,477 spots, 0 differ).
- The real game: `tools/power-plan/step9w8l5/buylog.mts` and `realgame.py`.
- Stage 6 (Test 251): `looks_all.sh W H PORT LOGS [part or part:calm ...]` runs `s529_looks.py` (n = the Fortress loading, its ball and ring; h = the Heart's climb, walk, crack and call; f = its fall, the pit, and a count of holes in the falling beast; w = a win with the Heart last; m = Rift Champion; r = the two rifts; g = the ring's contrast; c = drawing cost). SHOTS=<folder> for pictures. On Studio e979713 part w fails (S-533) and "has no hole through it" fails (S-534); both pass on a scratch copy with the repairs. A crowd walking out of a rift reads as flicker at a fixed point on every level, so part r opens the rift with no creature.
- On Studio 412fd10 every part passes. At 1093 x 614 run part g again with `DSF=1.25` (a Chromebook's real pixels): without it the ring reads too faint and the part fails.
- `built_vs_draft.mts`: make LAB_COPY from Studio 95635ad (before S-523). A later Studio has a stand-in tower ground for this level, `ground.py` then skips it, and every battle differs for no reason.
