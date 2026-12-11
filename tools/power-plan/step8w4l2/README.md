# W4-L2 The Mirror Shoals brief tools (December 11, 2026, Opus)

Scratch copy of the Studio at c5ed3b8 in `/home/claude/tests/scratch` (`node_modules` linked from `/home/claude/tests/studio`). Lab only; nothing here is game code. Saltglass Shore already put two roads, the Harpoon pin, the robot air fix and the World 4 rules into the real code, so only one patch is needed:

1. `patch_laser.py ROOT`: in `sim.ts`, a laser tower never aims at a creature with laser resist 1 (the Mirror Crab). `LASERSKIP=0` turns it off.

Files:
- `setup.mts`: builds a scratch `LEVELS['w4-l2']` from the real Saltglass Shore plus the locked planned Laser Turret, Mirror Crab and Deep Lurker, the word plan's pool (`w4l2_words.json`), the map (`map.json`, env `MAP`) and a wave file. Env `EXCLUDE`, `LASER_JSON`, `MCRAB_JSON`, `LURKER_JSON`.
- `mapcand.mts FILE.json INDEX`, `runc.sh FILE.json`: the coverage score for two roads (as `step8w4/mapcand2.mts`), plus `zones` (groups of spots within 90% of the best). `mkmaps.py` to `mkmaps7.py` make the sketch sets `m1.json` to `m7.json`; `m8.json` is the chosen shape moved down. Pick `dy0.1_same`, saved as `map.json`.
- `score.mts LEVEL DIFF BAL [WAVES]`: the mix score. `CLOSE=1` prints the closest call per wave for the best and good plans; `LEAK=1` the leaks.
- `mkwaves.py OUT`: the planned waves with `path: 'both'` and labels (`waves_v1.json`). `waves_v2.json` and `waves_v3.json`: Reef Crabs trimmed (see the brief). `waves_final.json`: v3 plus the draft health (Easy 0.25, Normal 0.33, Hard 0.285, Expert 0.30). `waves_low.json` and `waves_mid.json`: the same waves at the health tried for the Test Plans (mid is the draft).
- `hpshare.py WAVES`: wave health and flier share.
- `tp.mts WAVES`: the Lab's Test Plans (Kill box and the rest) on the scratch level.
- `batch2.sh` to `batch7.sh`: the runs quoted in the brief (b2 v1 health and rule 3, b3 v2, b4 and b5 rule 3 on v2 and v3, b6 robot-only health, b7 the draft). `tp_final.json` (robot-only health), `tp_low.json`, `tp_mid.json` (the draft) and `tp_w4l1_c5ed3b8.json` (Saltglass Shore) are the Test Plan runs. `results/`: their output. `target_w4l1_*.json`: Saltglass Shore at its final health on the same code (the targets).

Stage 6 (Dec 11, Test 85): `BUILT=1` makes `setup.mts` use the synced level as it is (traced roads, real waves), with only `EXCLUDE` applied; `ROOT` points at the synced Studio (score.mts, tp.mts, mapcand.mts). `stage6.sh [BAL x4] [TAG]` runs the four difficulties on 4 seeds. Results in `results/stage6/` (draft, Expert tries 0.29, 0.285, 0.27, 0.25, 0.23, Hard 0.295, rule 3 without Tesla, Flamethrower and Laser on Hard, `tp_draft.json`).
