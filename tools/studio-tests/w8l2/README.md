# W8-L2 Null Field: stage 2 tools (Dec 26, 2026)

Every patch script changes a scratch copy, never the Studio. Chain them in number order: s465, s466, s469, s470 (it runs `s470_badges.py`), s471, s473.

- `s###_patch.py STUDIO_COPY`: writes one prompt's code. `pack.sh PREV THIS ### [COMMIT]` then makes `studio-code/S-###` and runs `apply_edits_check.py`. `mkcopies.sh` makes the first copies.
- `cliplists.py [--write]`: the clip lists in `docs/drafts/w8l2-*.json`.
- `s465_466.test.mts` and `s469_471.test.mts`: rule tests. Run from the Studio root; the first lines say which settings they need.
- `built_vs_draft.mts DRAFT BUILT`: the built level against the Lab copy the health was set on.
- `later_pass.mts BEFORE AFTER`: levels where a road trap's spot changed. Only w8-l2 may.
- `replay.mts`, `rep.py`: older mic readings, old code against new.
- `w8l2_words_play.py`, `w8l2_world_play.py W H PORT PARTS`, `s473_play.py W H PORT`: headless Chrome. Need `PYTHONPATH=tools/studio-tests/pyshim`, `SHOTS=<folder>` and a built copy served by `range_server.py`; `s473_play.py` also needs `STUDIO=<copy>`.
- `cardwords.mts tools/word-sound-check/extras docs/W8-L2-ORDERS.md` (run from the Studio root; stage 4, Test 211): the listening page extras `x00000000000.json` (card words), `...a.json` (word parts), `...b.json` (phrases). Extras order for `tools/word-sound-check/build.py` (keeps every older section in place): x09 to x01, x00a, x00, x00b, x000, x0000, then for each longer name the plain file, its a, its b. After listening, rebuild with CHANGED_SINCE set to the merged a6ea232 manifests.
- `../../mic-test/check_cases_w8l2.mts OUT.json` picks Null Field cases for `check_page.py`.
- `s472_looks.py W H PORT PARTS` (Test 213): flashes, calm motion, falls and drawing time of the S-472 looks. Parts x and y are the controls beside older creatures. `s476_contrast.py PORT`: how well the Photon Spire's light stands out on the road and on the rock.
- `../old_new_plans.mts OLD NEW SHARD SHARDS`: every saved plan on two builds, 0 different expected (six shards take about a minute together).
