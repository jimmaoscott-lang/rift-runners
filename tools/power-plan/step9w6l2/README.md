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
