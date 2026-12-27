# W8-L3 Hydra Pools: stage 2 tools (Dec 27, 2026)

S-490 (the Net Boat on the pool): `s490_trace.py`, `s490_patch.py`, `s490_boat_play.py`. The World tests expect S-490 to be in.

Stage 6 (Test 221): `s486_looks.py W H PORT PARTS` (s = Starfall bolts, h = hydra and split, l = Shade Lord, g = contrast, c = drawing cost, run alone). Two parts can go side by side. `s491_patch.py STUDIO_COPY` writes S-491. `s492_patch.py STUDIO_COPY` writes S-492 (Test 222) and `s492_play.py MODE PORT` tests it. `s483_485.test.mts` compares the Hydra card with docs/W8-L3-ORDERS.md, so 1 of 8 fails on a Studio without S-491.

Every patch script changes a scratch copy, never the Studio. Chain them in number order: s478, s479, s480, s483, s484 (it runs `s484_badges.py`), s485, s487 (on hold). The word list is `../w8l3_list.py`.

- `s###_patch.py STUDIO_COPY`: writes one prompt's code. `mkcopies.sh STUDIO OUT 478 479 480 483 484 485` makes the copies; `pack.sh PREV THIS ### [COMMIT]` makes `studio-code/S-###` and runs `apply_edits_check.py`.
- `cliplists.py STUDIO [--write]`: the clip lists in `docs/drafts/w8l3-*.json` and the new keys in `docs/word-ipa.json`.
- `s478_480.test.mts` and `s483_485.test.mts`: rule tests, run from the Studio root; the first lines say which settings they need (WORLD=1, CLIPS=1, ART=1 for the stages after).
- `built_vs_draft.mts DRAFT BUILT`: the built level against the Lab copy the health was set on. 64 of 64 the same with a copy made with `NOFAN=1` (S-483 without the change that puts the hydra's third small one beside the others); 32 battles differ in small ways with it, and the wins are the same. `fan40.mts BEFORE AFTER PLAN DIFFICULTY` shows that on 40 rolls.
- `replay.mts A B tools/robot-voice-test`: older mic readings, old code against new.
- `w8l3_words_play.py W H PORT` (PART=cards, tap or mic; PHRASES=the copy's src/data/phrases.ts until S-482 is in, so stand-in sound entries exist for the sentences) and `w8l3_world_play.py W H PORT PARTS`: headless Chrome. Need `PYTHONPATH=tools/studio-tests/pyshim`, `SHOTS=<folder>` and a built copy served by `range_server.py`.
- `cardwords.mts tools/word-sound-check/extras docs/W8-L3-ORDERS.md` (run from the Studio root; stage 4, Test 219): the listening page extras `x000000000000.json` (card words), `...a.json` (word parts), `...b.json` (sentences, with `shown`, the text with its marks). They go last in the extras order of `../w8l2/README.md`.
- `../../mic-test/check_cases_w8l3.mts OUT.json` picks Hydra Pools cases for `check_page.py`.
- `../clip_hear.py STUDIO OLD_STUDIO WORK_FOLDER [SENTENCE_LIST.json]`: sends every new words2 clip to the game's speech checker and lists what it heard wrong, and how the pitch ends on each sentence.
