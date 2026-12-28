# W8-L4 Blackout Hollow: stage 2 tools (Dec 27, 2026)

Every patch script changes a scratch copy, never the Studio. Chain them in number order: s500, s501, s502, s505, s506 (it runs `s506_badges.py`), s507, s509 (on hold, on top of s507). The word list is `../w8l4_list.py`. The new files of S-501 are in `new/`.

- `mkcopies.sh STUDIO OUT 500 501 502 505 506 507` makes the copies; `pack.sh PREV THIS ### [COMMIT]` makes `studio-code/S-###` and runs `apply_edits_check.py`.
- `cliplists.py STUDIO [--write]`: the clip lists in `docs/drafts/w8l4-*.json` and the new word keys in `docs/word-ipa.json`. The 8 passages and 4 card lines are for the ui pack.
- `s500_502.test.mts` and `s505_507.test.mts`: rule tests, run from the Studio root; the first lines say which settings they need (also DOC=docs/W8-L4-ORDERS.md; WORLD=1 after S-506, CLIPS=1 after S-504).
- `built_vs_draft.mts LAB_COPY BUILT_COPY` (PLANS=A runs one plan): the built level against the Lab copy its health was set on (`patch_scratch.sh` and `ground.py` in `tools/power-plan/step9w8l4/`). 64 of 64 the same.
- `words_all.sh W H PORT LOGS [parts]` and `world_all.sh W H PORT LOGS [parts]` run `w8l4_words_play.py` and `w8l4_world_play.py` in headless Chrome, parts side by side (one to two minutes). SHOTS=<folder> for pictures. Serve the build with `../range_server.py`.
- Tower ground: `tools/placement/engine_grid.py PORT tools/placement/w8l4/levels_w8l4.json tools/placement/w8l4 8:4` (849 spots, 0 differ).
- Stage 6 (Test 239): `s508_looks.py W H PORT PARTS` (n = Nova Bomb loading, shell and ring; j = a jam; m = moth; d = drake; g = the ring's contrast; c = drawing cost, run alone; two or three parts can go side by side; `S518=1` once S-518 is in). Before S-518, two "grows brighter" lines and part g fail. `s518_patch.py STUDIO_COPY` writes S-518.
- Stage 4: `cardwords.mts tools/word-sound-check/extras docs/W8-L4-ORDERS.md` (run from the Studio root) makes the listening page extras `x0000000000000.json` (card words) and its `a` (word parts); they go last. The passages are in the ui pack, so they are on the learning card page (`dump_rules.mts` adds them).
- `built_vs_draft.mts`: take the line `BUILD_GROUND['w8-l4'] = BUILD_GROUND['w8-l3'];` out of the Lab copy before `ground.py` (S-502 put it there as a stand-in).
- `s521_patch.py STUDIO_COPY` writes S-521 (Test 241). `w8l4_words_play.py` parts again and again2 test it; they need S-521 in the build. The older parts work with or without it.
