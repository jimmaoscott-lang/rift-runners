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
