# W6-L2 Hangar Nine brief: Lab tools (Dec 19, 2026, Opus)

Used for `docs/BRIEF-W6-L2.md`. Runs on a scratch copy of the Studio (c77e4ae), never on the Studio repo. Env `ROOT` = the scratch copy (node_modules linked from a Studio clone), `TSX` = that clone's `node_modules/.bin/tsx`. Most files are copies of `../step9w6l1/` with the w6-l2 ids.

- `setup.mts`: scratch `w6-l2` from the built W6-L1 with the planned Sonic Cannon, Jet Trooper and Riot Mech (env `MAP`, `EXCLUDE`, `SONIC_JSON`, `JET_JSON`, `MECH_JSON`).
- `mkpool.py`: writes the W6-L2 pool into `docs/word-plan.json` (64 real words, 12 runes, all runes noSpeak). `wordcheck_w6l2.py`: the planned-level word check (0 flags).
- Map: `mkmaps.py` (`m1.json`, 48 tries), `runc.sh m1.json` (scores in `m1.out`), `mapcand.mts`, `legal_spots.mts`. `map.json` = the chosen sketch (score 1.05). `draw.py` drew `docs/W6-L2-map-sketch.png`.
- Waves: `dump_waves.mts` (`waves_plan.json`, the locked plan), `mkwaves.py`. `waves_v1.json` = first hand mix; `waves_v2.json` = a trial with fewer jets (not used); **`waves_draft.json`** = the brief's waves with health 0.20 / 0.26 / 0.42 / 0.42 and the Easy list at 0.6 counts.
- `score.mts`, `coarse.sh WAVES OUT` (env `EH NH HH XH`), `diag.mts`, `plan.mts PLAN DIFF h1,h2 WAVES` (`ACC=0.95` for Expert, `FIX=1`), `r3.sh`, `tp.mts`, `solo.mts`, `w6wrap.mts groundhold` (the ground-hold check).
- `smart/`: **`A_draft.json`** (plan A: the robot's best Expert plan, seed 404), `B_draft.json` and **`B_fix.json`** (careless plan B), `B2_*` (a second careless plan with Flak Cannons).
- **`scout.mts`**: the scout report bonus run. It needs a scratch-only patch of `src/balance/sim.ts` `runReadingExtras`: the scout branch reads `globalThis.__SCOUT = {ready, show, hide, second, policy: 'show' | 'hide', mem}` (pay in Forge words) in place of the built pay. The patch is not in the Studio; stage 2 writes the real rule.
- `results/`: `c1`, `c2`, `c2.txt` (robot sweeps), `v1/` (plans, Test Plans `tp2.out` at Normal 0.26), `r3/` and `r3.txt` (rule 3, Hard 0.42, 2 seeds), `gh/` (ground-hold walls and `gh_full.txt`), `scout/` (the bonus run), `robot_x028_101.json`.
- The golden set for Skyport Docks (`tools/studio-tests/golden_c77e4ae_w6l1.json`) was saved in the same session with the scratch `bot.ts` returning `allEvaluated`.

## Stage 1b (Dec 19, 2026, Opus): the traced map
- Scratch on Studio a0a78ae (c77e4ae plus the map and the three sprites): copy the Studio (no node_modules, .git, dist), link node_modules, and add the `w6-l2` rows from `tools/placement/w6l2/buildGround_w6l2.ts` to the scratch `src/data/buildGround.ts` (before `BUILD_PADS`). Every tool runs with `MAP=./map_traced.json` (from `tools/placement/w6l2/make_map.py`).
- `waves_traced.json`: the same waves and health as `waves_draft.json` (Easy 0.20, Normal 0.26, Hard 0.42, Expert 0.42). Nothing changed.
- `smart/A_traced.json` (plan A on legal ground: 2 of 13 buys moved a hair, both Frost Totems), `smart/B_traced.json` (careless plan B on legal ground, 2 of 11 buys moved, `FIX=1 FIXR=0.3`).
- `results/traced/`: `A_*.out`, `B_*.out` (plans; `A_x_sweep.out` Expert 0.38 to 0.50, `A_x_fresh.out` seeds 11 to 88), `c1/` (robot sweep), `r3/` and `r3.txt` (rule 3, Hard 0.42, 2 seeds), `tp.out` (Test Plans), `gh/` (walls moved to legal ground with `plan.mts FIX=1`, then `gh_full.txt`).
