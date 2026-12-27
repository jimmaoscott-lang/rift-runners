# W8-L3 Hydra Pools: stage 1 Lab tools (Dec 27, 2026)

Everything the Lab part of the brief ran. The Studio repo is never changed; all runs use a scratch copy. Copied from `../step9w8l2/` and changed for this level.

## Set up

1. Clone the Studio (7abc826), run `npm install --legacy-peer-deps`. Copy its `src` to a scratch folder (here `/home/claude/lab-w8l3/scratch`) and link `node_modules` beside it.
2. Run `./patch_scratch.sh <scratch>`. It makes one small edit to the scratch copy only: two Intel lines for the Test Plans (`rifthydra: ['starfall', 'mortar', 'photonspire']`, `shadelord: ['radar', 'phasesniper', 'tesla']`) and the Starfall Array's specialty for the fixed plans. No rule had to be added to the Lab: at 7abc826 it already fights a true-damage blast (the Photon Cannon's code), a split, a hidden creature, a shield, and it reads the level's `trapPower` rows `chrono` and `gammaray`.
3. `source ./env.sh` (it sets `ROOT`, `TSX`, `TMPDIR` and `MAP=./map.json`).

`setup.mts` builds the scratch `w8-l3` at run time from the built `w8-l2`, with the planned Starfall Array, Rift Hydra and Shade Lord. It gives the Shade Lord `camoEasyVisible` (plainly visible on Easy), as every hidden creature built since World 4 has.

## Files

| File | What it is |
|---|---|
| `setup.mts`, `env.sh`, `patch_scratch.sh` | The scratch level and its settings. Env for `setup.mts`: MAP, EXCLUDE, STAR_JSON (for example `{"dmgX":0.85}`), HYDRA_JSON, SHADE_JSON, LIMS |
| `mkmaps.py` and `m1.json` (round 1: omegas, C shapes, islands), `mkmaps2.py` and `m2.json` (round 2: 213 sizes of three families), `mkmaps3.py` and `m3.json` (round 3: the hook with a wide flat pool), `mkmaps4.py` and `m4.json` (round 4: islands), `mkmaps5.py` and `m5.json` (round 5: the hook with a round bend) | Road sketches. `mapcand.mts` scores one, `runc.sh` a whole file. Scores: `results/m1.txt`, `m2_grid.txt`, `m3_grid.txt`, `m4.txt`, `m5.txt` |
| `mkmap.py`, `map.json`, `draw.py` | **The picked sketch** (the hook: `H_0.28_0.17_-30_0.13_0.12` of round 5 with the road joining the shore a little further along, A0 = 250) and the picture `docs/W8-L3-map-sketch.png` (`python3 draw.py map.json ../../../docs/W8-L3-map-sketch.png`). Its score line: `results/map_pick.txt` |
| `spots.mts` | How much of the road one spot sees with a medium reach (8.6), the Starfall Array's reach (13) and its specialties' reach (14), in how many passes. `results/spots.txt` |
| `mkwaves.py`, `waves_draft.json`, `waves_draft.txt` | **The draft waves** (mix h5: `MIX=h5 EASY=0.5 XC=1.1 CHRONO=0.4 GAMMA=0.5 H=0.36,0.42,0.54,0.54`). `tries/` holds the earlier mixes (h1 to h4), the what-if h6 (fewer Shade Lords) and the two full-power copies (`waves_gamma1.json`, `waves_chrono1.json`). The reasons for each mix are comments in `mkwaves.py` |
| `score.mts`, `sw.sh`, `coarse.sh`, `diag.mts`, `count.mts` | Robot sweeps (`sw.sh WAVES OUTDIR "SEEDS" "diff:h ..."`), one robot seed in detail (what gets through, the best plan, `PLANOUT`) |
| `r3.sh`, `r3q.sh` | Rule 3 rows (`r3q.sh WAVES OUTDIR DIFF H < "tower seed" lines`; it skips rows that already have a result) |
| `mkplans.py`, `fixp.sh`, `planopt.mts`, `plan.mts`, `p40.sh`, `plandump.mts`, `many.sh` | Hand start plans, moving towers to legal ground, the plan search, one plan on the 8 report rolls, one plan on 40 fresh rolls. Note: `EXCLUDE` in `planopt.mts` stops the search from adding a tower; it does not take that tower out of the start plan, so strip it from the start plan first |
| `mkwalls.py`, `wrap.mts`, `hr.sh` | The 30 wall plans; `tsx wrap.mts groundhold w8-l3 smart/A_draft.json results/gh/walls/*.json`; the headroom tool: `N=40 tsx wrap.mts ../../difficulty/headroom/headroom.mts w8-l3 hard smart/A_draft.json` |
| `solo.mts` | One tower alone and its harm per crystal. `ANCHOR=100000` gives a camp that cannot fall, so every tower meets all seven waves (without it a tower alone loses early and the ones that hold longest look far better than they are) |
| `splitcheck.mts` | The split question: seven waves of Rift Hydras only; kills and crystals from kills a wave. `results/splitcheck.txt` |
| `camocheck.mts` | The camo question and the zap question on the robot's own random plans, split by whether a plan holds a Radar, Sentinel Lens or Phase Sniper and by how many zap towers it holds |
| `tp.mts`, `tp_one.mts`, `tp_plan.mts` | Test Plans (all, one difficulty at one health, and why a fixed plan wins or loses) |
| `chain_final.sh`, `chain_tp.sh`, `chain_rest.sh` | The order the last plan work was run in, at the draft numbers. The Test Plans are slow, so they were split off into `chain_tp.sh` and the later half was run again as `chain_rest.sh`. The Normal rows in `chain_final.sh` use 0.40; Normal was then set to 0.42 and those rows were run again by hand (`results/smart_normal042.txt`, and the 0.42 line in `results/tp.txt`) |
| `smart/` | `A_draft` (the best found, two Starfall Arrays), `C_draft` (no Starfall Array), `E_draft` (no Gamma Ray), `B_draft` (careless), `A_nostar` and `A_nogamma` (plan A with that tower taken out), `zap_only` and `zap_radar` (the split question). `smart/tries/` holds the robot's best plans (`Ah_*`, `Ar_*`, `Ch_*`), the hand starts and every search step (A1 to A5, C1 to C5, E3 to E5; A4 became `A_draft`, C5 `C_draft`, E5 `E_draft`) |
| `results/` | See below |

## Results (mix h5, the draft)

| File | What it is |
|---|---|
| `c1.txt`, `s1.txt`, `s2.txt`, `s3.txt` (and the folders of the same names) | Robot sweeps: Easy, Normal and Hard by health |
| `r3.txt`, `r3_more.txt`, `r3/`, `r3_jobs.txt`, `r3_jobs_more.txt` | Rule 3 at Hard 0.54: the control, the Starfall Array and the Flamethrower on eight seeds, the Gamma Ray on four, every other tower on seeds 202 and 606 (`r3.txt`); then more seeds for the close rows (`r3_more.txt`, and `r3_all.txt`, the final table: it prints every row with all its seeds, Tesla, Radar, Plasma, Golem and Mortar on all eight). `r3_gamma1.txt`, `r3_gamma1/`: control and the no Gamma Ray row with the glow at full power. `r3_h042.txt`, `r3_h042/`: the key rows again at Hard 0.42, where the robot wins about 43% and a missing tower can show |
| `plans40.txt` | Plans A, C and E on 40 fresh Expert rolls, 0.50 to 0.60; plan A without its Starfalls and without its Gamma Rays; B and the zap plans |
| `smart_enh.txt`, `smart_normal042.txt`, `careless_easy.txt` | Every plan on Easy, Normal and Hard (8 report rolls); the careless plan on 40 Easy rolls by health |
| `headroom.txt`, `headroom_neighbors.txt` | Hard headroom at 0.54 for A, C and E; plan A at 0.46 to 0.58 |
| `gh/gh.txt`, `gh/walls/`, `gh/search/`, `gh/gh_search.txt` | The ground-hold check at Expert 0.54 and the wall search |
| `gh/gh_chrono1.txt`, `gh/gh_gamma1.txt`, `fullpower_plans.txt` | The two level-only settings at full power |
| `tp.txt`, `tp_plan.txt` | Test Plans |
| `solo.txt`, `star_trim.txt` | The Starfall Array's worth, and plan A with a weaker Starfall |
| `camocheck_easy.txt`, `camocheck_normal.txt`, `splitcheck.txt` | The camo and split questions |
| `opt/` | Plan search logs |
| `firstpass/` | Runs at numbers that were dropped (Expert 0.56, Easy 0.40) |
| `h4/` | Everything run on mix h4 (the same list with two Vault Guardians in Wave 1): sweeps, a first Rule 3 at Hard 0.52, Test Plans, the first ground-hold run |
| `h2h3/` | The first two sweeps, with Rift Wraiths in the last wave |

A robot cell takes about 45 seconds for one seed and uses more than one core; run three side by side at most. One battle of a saved plan takes about 0.05 to 0.3 seconds.

## Stage 1b (Dec 27): the traced map

`source ./env_traced.sh` first (it sets `MAP=./map_traced.json` and the scratch paths; `env.sh` keeps a `MAP` that is already set, so the older scripts that source it stay on the traced map). After `patch_scratch.sh`, run `python3 ground.py <scratch>`, so the Lab allows the same tower spots as the traced ground. `map_traced.json` is written by `tools/placement/w8l3/make_map.py`.

**The waves did not change** (mix h5). Health after stage 1b: Easy 0.28, Normal 0.42, Hard 0.56, Expert 0.56.

| File | What it is |
|---|---|
| `waves_traced.json`, `waves_traced.txt` | **The waves and health after stage 1b:** mix h5 as drafted, health 0.28 / 0.42 / 0.56 / 0.56. Made with `MIX=h5 EASY=0.5 XC=1.1 CHRONO=0.4 GAMMA=0.5 H=0.28,0.42,0.56,0.56 OUT=waves_traced.json python3 mkwaves.py` |
| `intel.mts` | One fixed Test Plan (default Intel cards) in the four versions the Test Plans page picks from, on the 8 report rolls: wins, the Anchor lost in each wave, what got through. `tsx intel.mts WAVES hard 0.52,0.56` |
| `mkwaves.py` mixes `t1` to `t6` and `h7`, `tries/waves_t*.json`, `tries/waves_h7.json` | The lighter early waves that were tried for the Intel cards plan and dropped (reasons in the comments). `h7` is `t2` |
| `smart/A_traced.json` | Plan A on the painting: the best all-round plan (Expert 0.56: 36 of 40 and 8 of 8 on the report rolls). In `smart/tries/` it is `AH_t1_32` |
| `smart/A_hard_traced.json` | The best plan found for Hard with the 80% reader (9 pieces, no Gamma Ray). The headroom rule is read from this one. In `smart/tries/` it is `AH_t4_71`; `AH_t5_81` and `AH_t5_82` are one more search round from it |
| `smart/C_traced.json`, `E_traced.json`, `B_traced.json` | The sketch plans moved to legal ground (C two towers, E one, B none). A search round on each of C and E did no better on fresh rolls (`smart/tries/C_t1.json`, `E_t1.json`) |
| `smart/tries/` | `*_firstfit.json` (the sketch plans moved to legal ground), `A_t1_*`, `A_t2_*` (plan A searched at Expert), `AH_t1_*` to `AH_t5_*` (searched at Hard with the 80% reader; t1 and t2 on mix h7, t3 to t5 on h5) |
| `mkwalls_traced.py` | The 30 ground-hold walls on the painted road (`results/traced/walls/`, then `fixp.sh`) |
| `summ.py` | The robot table for a folder of `*.out` files |
| `chain_traced.sh` (robot: Hard 0.54 control, Normal, Easy, Hard 0.52, Rule 3 at 0.54 for ten towers), `chain_traced2.sh` (Rule 3 at Hard 0.56: control and ten towers on 8 seeds, every other tower on the two seeds with the highest control; then Hard 0.42 on 4 seeds for seven towers), `chain_traced3.sh` (wall search), `chain_traced4.sh` (smart plans and Test Plans) | The long runs, in the order they were run |

`results/traced/`:

| File | What it is |
|---|---|
| `map_score.txt`, `spots.txt` | Coverage score of the traced map; what single spots see |
| `robot_h5.txt`, `robot_h5/` | The first robot look on the traced map (Hard 0.52 and Normal 0.42, 4 seeds) |
| `robot_enh.txt`, `robot/` | Robot: Normal 0.40, 0.42, 0.44 and Hard 0.52 on 8 seeds; Easy 0.28, 0.32, 0.36 on 4 |
| `r3_control.txt`, `r3.txt`, `r3/` | Hard 0.54: control and ten towers on 8 seeds |
| `r3_056_control.txt`, `r3_056.txt`, `r3_056_others.txt`, `r3_056/` | **Rule 3 at Hard 0.56** (`r3_056.txt` is the full table) |
| `r3_058_control.txt`, `r3_058/` | Robot at Hard 0.58 on 8 seeds |
| `r3_042.txt`, `r3_042/` | Rule 3 at Hard 0.42 (control and seven towers, 4 seeds), where the robot wins enough for a missing tower to show |
| `hard_vs_expert.txt` | Plans A, C and E on Hard 0.56 and 0.58 beside Expert 0.56, 40 rolls (Expert stays the harder one) |
| `intel_lines_whatif.txt` | The Intel cards plan on Hard with other Intel lines for the two new creatures (run on a second scratch copy, `/home/claude/lab-w8l3/scratch2`; none wins) |
| `headroom_final.txt` | Hard headroom, 0.48 to 0.60, for `A_hard_traced`, `A_traced`, `AH_t3_61`, C and E |
| `headroom_t5.txt` | The same for the two plans of one more search round |
| `headroom_120.txt` | Hard headroom on 120 rolls at 0.54, 0.56 and 0.58 for the three versions of the Hard plan and for plan A |
| `p40_expert.txt`, `p40_firstfit.txt` | Expert on 40 fresh rolls |
| `careless_easy.txt` | Plan B on 40 Easy rolls by health, and on 40 other rolls |
| `smart_enh.txt` | Every plan on the 8 report rolls on Easy, Normal and Hard |
| `gh.txt`, `walls/`, `search/`, `gh_search.txt` | The ground-hold check at Expert 0.56 |
| `intel_h5.txt`, `intel_hard.txt`, `intel_tries.txt` | The Intel cards plan on Hard by health, and on the lighter mixes |
| `tp_traced.txt`, `tp_plan.txt` | Test Plans |
| `robot_h7_normal.txt`, `robot_h7_normal/` | Normal on mix h7 (dropped) |
| `opt/` | Plan search logs |

## Stage 6 (Dec 27): the built level

Set `ROOT` to a copy of the built Studio. No setup step: these fight the level as the game file has it.

| File | What it is |
|---|---|
| `intel_built.mts` | `intel.mts` for the built level: `tsx intel_built.mts x hard 0.56` |
| `slows.mts` | The Intel cards plan with other towers and with Net Boats, 40 battles: `tsx slows.mts hard slowsfew` (or `cards`, `waveorder`, `fewer`, `slows`) |
| `plan.mts`, `tp.mts` with `BUILT=1` | Saved plans and Test Plans on the built level. `tp.mts` takes about 8 minutes beside other work |
| `results/stage6/` | Robot, plans on 40 battles (before and after S-491), Intel cards, slows, ground-hold, Test Plans |
