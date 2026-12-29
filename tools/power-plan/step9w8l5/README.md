# W8-L5 Heart of the Rift: stage 1 Lab tools (Dec 28, 2026)

Everything the Lab part of the [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md) ran. The Studio repo is never changed; all runs use a scratch copy. Copied from `../step9w8l4/` and changed for this level.

## Set up

1. Clone the Studio (eabd3b4), run `npm install --legacy-peer-deps`. Copy its `src` to a scratch folder and link `node_modules` beside it.
2. `python3 patch_heart.py SCRATCH` adds the Heart's call (one Rift Champion out of each side rift under two thirds and one third of its health; env HEART_AT, HEART_N, HEART_CALL) and the Test Plans rows (`riftchampion: gammaray, arclance, nova`; `heartrift: fortress, phasesniper, arclance`; the Fortress's specialty b).
3. `source ./env.sh` (set ROOT, TSX and TMPDIR to your folders). `draw.py` needs Pillow.

`setup.mts` builds the scratch `w8-l5` at run time from the built `w8-l4`: its towers plus the planned Photon Fortress (no limit since Mr. Scott's answer of Dec 28; every run in the brief except `results/fortress_limit.txt` used one to a map, `LIMS='{"fortress":1}'`; Final Light's blast 5 wide, the plan said 4), the Rift Champion, the Heart (6,000 health), start 940, chrono 0.4 and gammaray 0.5, Expert count scale 1.1. Env: MAP, EXCLUDE, FORT_JSON, CHAMP_JSON, HEART_JSON, HEART_HP, LIMS.

## Files

| File | What it is |
|---|---|
| `mkmaps.py` (rounds 2 and 3), `m1.json` to `m3.json`, `runc.sh`, `mapcand.mts`, `mapsum.py` | Map sketches and their scores. Roads 0 and 1 (west and east) set the score; road 2, the Heart's way out of the pit, is shown apart as `heart`. Round 1 (three rifts in a row, no pit) was made by an earlier version of the tool; its sketches and scores are kept |
| `map.json`, `draw.py` | The pick (`N_330_300_550_730_500_1100_720_180`) and the picture `docs/W8-L5-map-sketch.png` |
| `mkwaves.py`, `wavestxt.py`, `waves_draft.json`, `waves_draft.txt` | The draft waves (`EASY=0.5 XC=1.1 H=0.22,0.32,0.36,0.39 python3 mkwaves.py`, mix H2). Every group names its road: 0 west, 1 east, 2 the pit |
| `planopt.mts`, `ladder.sh`, `plan.mts`, `p40.sh`, `show.py`, `fixp.sh` | The plan search (NOT=a,b never adds these towers; SEEDS sets the rolls), the search up a ladder of health, one plan on 8 or 40 rolls, a plan in short, moving a plan to legal ground |
| `hr.sh`, `wrap.mts` | Hard headroom; any trap-retune tool on the scratch level |
| `mkwalls.py`, `gh.sh` | The 60 walls and the ground-hold check, ten walls a process |
| `sw.sh`, `score.mts`, `summ.py`, `r3q.sh`, `diag.mts` | Robot sweeps and Rule 3 rows |
| `probe.mts` | The boss fight: where the Heart falls, after how long, and what hurt it |
| `solo.mts`, `champ.mts`, `airtest.mts` | One tower alone; which towers are good against a Rift Champion |
| `tp_one.mts`, `tp.mts`, `tp_plan.mts` | Test Plans |

## Smart plans (`smart/`)

A (one Photon Fortress), E (no Photon Fortress), C (no Nova Bomb), B (careless), `H_nochrono` (Hard, searched with no Chrono Tower), `H_noslow` (Hard, no slow tower of any kind). `tries/` holds every start plan and search step. Lines: the robot's plans `r_*`, then `A*`, `N`, `P*` (Hard), `X*`, `Y*` (Expert, the Heart at 5,000), `Z*`, `E*`, `F*`, `NF`, `NN`, `FA` (Expert, the Heart at 6,000). A is `FA`, E is `NF`, C is `NN`.

## Results (`results/`)

`m1.txt` to `m3.txt`, `map_pick.txt` (map); `s1/` Normal, `s2/` Easy 0.22 and Hard 0.34, `s3/` Hard 0.26 (robot); `x40_*.txt` (Expert on 40 fresh rolls); `hr1/` to `hr4/` (headroom; `hr4` is the final one, `hr1` to `hr3` are earlier plans); `gh/` (walls, the check, the wall search); `tp/` (Test Plans); `r3/`, `r3.txt` (Rule 3 at Hard 0.26); `slow_needed.txt`, `expert_nochrono.txt`; `heart_call.txt`; `solo_*.txt`; `opt/` (search logs).

Speeds here: a robot cell 8 to 40 seconds a seed, a plan search step about half a second on 12 rolls, four processes side by side.

## Stage 1b: the painted map (Dec 28)

Studio c1281ae. `patch_heart.py SCRATCH`, then `ground.py SCRATCH` (the traced tower ground), then `source ./env_traced.sh`. Trace tools: `../../placement/w8l5/`.

| File | What it is |
|---|---|
| `map_traced.json`, `waves_traced.json` | The painted map; the drafted waves with health 0.22 / 0.32 / 0.42 / 0.45 |
| `smart/*_traced.json` | A (one Photon Fortress), F3 (three), E (none), C (no Nova Bomb), X_nochrono (two Frost Totems), H (the 12-piece Hard plan), H_foamonly (Fire Foam is its only slow tower), B (careless) |
| `smart/tries_traced/` | Search steps. `t*` round 1 on 8 rolls, `u2F*` and `u3*` round 2 on 16 rolls, `slow_*` and `s_*` Hard with one kind of slow tower. A is `u3L1_0.48`, F3 `u2F_0.46`, E `u3L0_0.46`, C `u3C_0.42`, X `u3X_0.42`, H `tH_0.56`, H_foamonly `s_foam_0.36` |
| `chain_traced0.sh` to `chain_traced3.sh` | 0 robot; 1 plan searches; 2 Hard with one slow tower; 2b one search on 16 rolls; 2c the plans that leave a tower out; 3 every check at the final health |
| `p120.sh` | Like `p40.sh` on 120 fresh rolls |
| `mkwalls_traced.py`, `gh.sh` (`WALLS=` folder) | 68 walls: the sketch's kinds plus stacks of three and four Photon Fortresses |
| `results/traced/` | `robot_final.txt`, `easy_B.txt`, `x40_first.txt`, `smart_table.txt` (Easy at 0.24, Hard at 0.40), `hr1/` to `hr4/` (headroom; `hr4` is Hard 0.42 on 120 rolls), `slow_needed.txt`, `fortress_stack.txt`, `heart_probe.txt`, `tp/`, `gh/`, `r3.txt`, `map.txt` |

## Stage 2 (Dec 29)

Studio 95635ad with S-522 to S-528. **`patch_heart.py` is fixed:** every run above sent the helpers out of roads 1 and 2 (the east rift and the pit). It now uses roads 0 and 1 (west and east), as the game does; `HEART_ROADS=1,2` fights the old way.

| File | What it is |
|---|---|
| `results/stage2/` | `p120.txt` (Expert 0.45 and Hard 0.42 on 120 rolls), `headroom_hard042.txt`, `easy_B.txt`, `robot.txt` (Normal 8 seeds, Easy 4), `ground_hold.txt`, `bigger_heart.txt` (the Heart at 9,000), `realgame.txt` |
| `heart_time.mts` | How long the Heart lives and how far it gets, 24 rolls of the built level |
| `buylog.mts`, `realgame.py` | The real game in headless Chrome, as in `../step9w8l4/short/` (README there). `DIFF=Normal RUNS=2` |

`BUILT=1` makes `plan.mts` fight the level as the game file has it. `p40.sh` reads an empty reader setting as 95%; `p120.sh` reads it as the Lab's own number for the difficulty.

`his_expert/`: Mr. Scott's Expert board of Dec 29 (`board_uv.json` as read off the picture, `board.json` on legal ground), `money.mts` (the board with more start crystals) and `results.txt`.
