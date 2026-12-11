# W4-L3 Siren Reef brief tools (December 11, 2026, Opus)

Scratch copy of the Studio at eff4008 in `/home/claude/tests/scratch` (`node_modules` linked from `/home/claude/tests/studio`). Lab only; nothing here is game code. No patch is needed: the Lab already runs any creature with `healer` like the Forge Weaver, and the planned Mortar uses the Ember Cannon's behavior.

Files:
- `setup.mts`: builds a scratch `LEVELS['w4-l3']` from the real The Mirror Shoals plus the locked planned Mortar, Siren and Tide Runner, the W4-L3 pool from `docs/word-plan.json`, the map (`map.json`, env `MAP`) and a wave file. Env `EXCLUDE`, `MORTAR_JSON`, `SIREN_JSON`, `RUNNER_JSON`.
- `mapcand.mts FILE.json INDEX`, `runc.sh FILE.json`: the two-road coverage score and strong areas (`zones`), as in step8w4l2. `mkmaps.py` (braids, lanes, one crossing), `mkmaps2.py` (lanes with a shared tail), `mkmaps3.py` (pinched lanes), `mkmaps4.py` (fine sweep), `m5.json` (the chosen shape moved down). Chosen: `m4` `R_g0.14_w0.14_S_x0.7_y0.42` moved down 0.08, saved as `map.json`. `draw.py OUT.png` draws `docs/W4-L3-map-sketch.png`.
- `score.mts LEVEL DIFF BAL [WAVES]`: the mix score (`CLOSE=1` closest call per wave). `tp.mts WAVES`: the Lab's Test Plans.
- `mkwaves.py OUT`: the planned waves with `path: 'both'` and labels (`waves_v1.json`). `waves_v2.json`: Wave 2 sends 1 Tide Runner alone, 2 more join Wave 3. `waves_draft.json`: v2 plus the draft health (Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285). `waves_low.json`: v2 at Easy 0.18, Normal 0.28.
- `hpshare.py WAVES`: wave health and flier share.
- `results/`: `target_w4l2_*` (The Mirror Shoals on eff4008, Expert 0.29), `v1_*` (planned waves at Power Plan health), `v2_*` (health tries), `r3_*` and `r3b_*` (rule 3, seeds 101,202 and 303 to 606), `tp_first.json` (Test Plans at Easy 0.30, Normal 0.36), `tp_low.json`, `tp_draft.json`, `m1.out` to `m5.out` (map scores).
