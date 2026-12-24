# W7-L3 Gilded Crypt brief: Lab tools (Dec 23, 2026, Opus)

Used for `docs/BRIEF-W7-L3.md`. Runs on a scratch copy of the Studio (e17936f), never on the Studio repo. Env `ROOT` = the scratch copy (node_modules linked from a Studio clone), `TSX` = that clone's `node_modules/.bin/tsx`, `TMPDIR` for the map tool. Python needs cmudict, wordfreq and pillow. The tools are the Rune Hall ones (`../step9w7l2/`, README there) with the level id changed.

- `patch_rad.py ROOT`: run once on the scratch copy. Adds the glow to the scratch `src/balance/sim.ts` (a ray hit marks a creature with `glowUntil`, `glowDps`; the glow deals damage no armor stops wherever the creature walks; a second ray does not stack; the ray aims first at a creature that is not glowing; a ray that is not ground only can hit fliers) and teaches the scratch `src/balance/bot.ts` to count the glow when it rates a tower (weight 0.4 against a pack, 0.3 against one creature). Without the bot change the robot never buys the ray.
- `setup.mts`: scratch `w7-l3` from the built W7-L2 (four locks) with the Gamma Ray (`gammaray`), Gilded Beetle (`gildedbeetle`) and Crystal Spider (`crystalspider`). Gamma Burst is locked (`UNLOCKA=1` opens it). Env `MAP`, `EXCLUDE`, `RAY_JSON`, `BEETLE_JSON`, `SPIDER_JSON`, `RAY_GROUND=1` (the plan's ground only ray), `NANITE=1` (the plan's Nanite Hive as written).
- `mkpool.py`, `wordcheck_w7l3.py`: the word pool into `docs/word-plan.json` and its check (0 flags). **Do not run `tools/word_plan/build.py` afterwards: it rebuilds the plan from the Dec 6 sources and wipes every pool written this way.** If it happens, restore the two files with git and run the `mkpool.py` of each level again.
- Map: `mkmaps.py` (`m1.json`, six sketches A to F; `m2.json` variants), `mapcand.mts` scores them. **`map.json`** = the chosen sketch A (`m_final.out`, score 0.93). `draw.py` drew `docs/W7-L3-map-sketch.png`.
- Waves: `dump_waves.mts` (`waves_plan.json`, the locked plan: 159,648 health with the swarms inside the spiders, no fliers), `mkwaves.py`. Three roads are written as one group for each road, with a tripled gap and a staggered delay, because `'both'` only knows two roads. **`waves_draft.json`** = the brief's waves (`waves_v2` mix; health 0.14 / 0.28 / 0.32 / 0.38, Easy at half counts, Expert count scale 1.1, start 760). `waves_v1` too heavy; `waves_v3` a try; `waves_v4` hornet heavy (dropped, see the brief, section 5).
- Sweeps: `coarse.sh WAVES OUTDIR`, `score.mts`. `results/c1` to `c5` the older waves, `c6`, `c7` and **`results/draft/c`** the draft. `results/ray/try1` to `try3`: the ground only ray and stronger numbers for it. `count.mts`: how often the robot's plans hold a tower. Rule 3: `r3.sh` (`results/draft/r3`, `r3b`).
- Plans: `plan.mts`, `planopt.mts`. `smart/A_draft.json` (holds a Gamma Ray), `C_draft.json` (none), `B_draft.json` (careless). `A_v4*`, `C_v4`: plans tightened for `waves_v4`. `results/draft/plans/report.txt`, `A40.txt`, `C40.txt` (40 fresh rolls, `many.sh`).
- Ground-hold: `w7wrap.mts groundhold w7-l3 smart/A_draft.json results/gh/walls/*.json` (`results/gh/gh_draft.txt`). The compact plans: `results/gh/compact_arc.txt`, `compact_ray.txt`. `search.mts` was not run; stage 1b runs it on the traced map.
- Test Plans: `tp_one.mts WAVES DIFF HEALTH` (`results/draft/tp/`).

## Stage 1b (Dec 23, 2026, Opus): the traced map
- Scratch copy of Studio 88eb4c1 with the rows of `tools/placement/w7l3/buildGround_w7l3.ts` added to its `src/data/buildGround.ts` as `BUILD_GROUND['w7-l3'] = [...]` (before `BUILD_PADS`), then `patch_rad.py`, then **`patch_chrono.py`** (the Chrono ring reads `trapPower.chrono`). Every tool runs with `MAP=./map_traced.json`.
- **`waves_traced.json`** = the draft waves unchanged, `trapPower {chrono: 0.4}`, health 0.14 / 0.28 / 0.30 / 0.38, Expert count scale 1.1. Written by `Q=1 CHRONO=0.4 H=0.14,0.28,0.30,0.38 python3 mkwaves_traced.py`; its `SET=` option swaps creatures for tries.
- Plans in `smart/`: **`A_traced.json`** (one Gamma Ray), **`C_traced.json`** (none), `D_traced.json` (no Plasma), `E_traced.json` (no Arc Lance), `B_traced.json` (careless, on legal ground).
- `results/traced/`: `c/` (robot, one file a seed; `hard030_*` is the final Hard, `r3/none_*` Hard 0.32), `r3/` (rule 3 at 0.32), `r3_h030/` (the closest three at 0.30), `gh/` (27 walls, `gh_traced.txt`), `tp/` (Test Plans), `plans.txt`, `plans40.txt`, `tries/` (README there).
- New tools: `r3seed.sh` (rule 3, one seed a run, shares four cores evenly), `tp_plan.mts` (where a fixed Test Plan stands and what leaks; much quicker than `tp_one.mts`, which takes about three minutes for each difficulty). `planopt.mts` now refuses a locked specialty: the Lab plays it as the other one.

## Stage 2 (Dec 23): the built level

`BUILT=1` runs every tool on the level as the game file has it (no `patch_rad.py`, no `patch_chrono.py`). `ROOT` is a Studio copy with S-395 to S-402. Output: `results/built/`.

## Mr. Scott's win (Dec 24)
`scott.py` reads his Expert win (third try, Anchor 13 of 20) from his screenshot: towers, spots and specialties. The buying order is a guess, so there are three: `smart/scott_spread.json`, `scott_ray_first.json`, `scott_lance_first.json`. The Lab wins 0 of 20 with each. Do not use them to set health.
