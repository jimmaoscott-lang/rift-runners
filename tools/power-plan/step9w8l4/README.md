# W8-L4 Blackout Hollow: stage 1 Lab tools (Dec 27, 2026)

**Names:** Mr. Scott renamed the level (it was Leech Hollow) and the Rift Leech (now the Gloom Moth) after these runs. The tools and results keep the old names and the id `riftleech`. The numbers are unchanged.

Everything the Lab part of the brief ran. The Studio repo is never changed; all runs use a scratch copy. Copied from `../step9w8l3/` and changed for this level.

## Set up

1. Clone the Studio (9f75816), run `npm install --legacy-peer-deps`. Copy its `src` to a scratch folder (here `/home/claude/lab-w8l4/scratch/src`) and link `node_modules` beside it (`/home/claude/lab-w8l4/scratch/node_modules`).
2. Run `./patch_scratch.sh <scratch>`. It makes one small edit to the scratch copy only: two Intel lines for the Test Plans (`riftleech: ['nova', 'mortar', 'starfall']`, `prismdrake: ['gammaray', 'arclance', 'phasesniper']`) and the Nova Bomb's specialty for the fixed plans (Supernova). No rule had to be added to the Lab: at 9f75816 it already fights a true-damage blast (the Ember Cannon's code with damage type `true`), the jam rule on any creature that carries `jam` (S-330, the Hornet Drone's rule), a creature no laser can hurt (`laserResist: 1`), and it reads the level's `trapPower` rows `chrono` and `gammaray`.
3. `source ./env.sh` (it sets `ROOT`, `TSX`, `TMPDIR` and `MAP=./map.json`). The map tools need Python with `shapely` and `Pillow`.

`setup.mts` builds the scratch `w8-l4` at run time from the built `w8-l3`: the same towers without the Net Boat, plus the planned Nova Bomb; the planned Rift Leech and Prism Drake; start 820; trap power chrono 0.4 and gammaray 0.5; Expert count scale 1.1. The Rift Leech's planned flag `disables` has no code, so the leech carries the built jam rule as data. The picked numbers are the constant `JAM` in `setup.mts`: `{ range: 4.5, every: 4, seconds: 2 }`.

## Files

| File | What it is |
|---|---|
| `setup.mts`, `env.sh`, `patch_scratch.sh` | The scratch level and its settings. Env for `setup.mts`: MAP, EXCLUDE, NOVA_JSON (for example `{"dmgX":0.85}`), LEECH_JSON, DRAKE_JSON, JAM_JSON (`null` takes the jam off), LIMS |
| `hollow.py` | The map geometry: a road from corner points with round corners; the floor (the road, 55 px each side, plus the pockets between its legs); the slope band round it; the rim outside. Also the worst turn in 20 px of road |
| `mkmaps.py`, `m1.json` to `m4.json`, `runc.sh`, `mapcand.mts`, `mapsum.py` | Road sketches by round (1: fifteen hand sizes of four families, S, Z, W, V; 2: 108 sizes of the S with a long middle road; 3: 288 sizes round the best, both ways round, slope band 100 px; 4: the pick with a camp yard). `mapcand.mts` scores one sketch (coverage score, and floor and rim apart: what a reach of 8.6, 9 and 13 sees, how far the rim is from the road, how much floor lies inside jam range of one and of two passes). `mapsum.py` prints one line a sketch with a mark for each target. Scores: `results/m1.txt` to `m4.txt` |
| `mkmap.py`, `map.json`, `draw.py` | **The picked sketch** (`S_900_230_170_170_1240_380_760`, floor 55 px, slope band 90 px, camp yard 115 px) and the picture `docs/W8-L4-map-sketch.png` (`python3 draw.py map.json OUT.png '[[u, v, "label"], ...]'`; the third argument is the list of labels and may be left out). Its score line: `results/map_pick.txt`. Every legal spot with what it sees: `results/spots_all.json`. `results/band_whatif.txt`: the same road with a slope band of 90, 110 and 130 px |
| `spots.mts` | What one spot sees with a reach of 8.6, 13 and 14 |
| `towers.mts`, `airtest.mts` | Every tower the level allows with its reach, damage type and limit (`results/towers.txt`); which towers hurt a plain flier and a Prism Drake, one tower alone (`results/airtest.txt`) |
| `jamstat.mts`, `jampass.mts`, `jamgrid.py` | The jam question. `jamstat.mts` counts how long towers stand stopped (used by `plan.mts` with `JAMSTAT=1`). `jampass.mts` walks one pack that cannot be killed past towers beside the road (`results/jampass.txt`, `jampass_together.txt`: nine and five settings; `jampass_pick.txt`: the picked numbers). `jamgrid.py` runs saved plans on 40 rolls under eight jam settings (`results/jamgrid.txt`: the floor-only and the rim-only plan on Normal 0.6; `results/jamgrid_easy.txt`: the careless plan and the floor-only plan on Easy 0.28) |
| `mkwaves.py`, `wavestxt.py`, `waves_draft.json`, `waves_draft.txt` | **The draft waves** (mix L1: `MIX=L1 EASY=0.5 XC=1.1 CHRONO=0.4 GAMMA=0.5 H=0.30,0.40,0.58,0.60 OUT=waves_draft.json python3 mkwaves.py`, then `python3 wavestxt.py waves_draft.json > waves_draft.txt`). `tries/waves_L1.json` is the same file |
| `score.mts`, `sw.sh`, `coarse.sh`, `diag.mts`, `count.mts`, `summ.py` | Robot sweeps (`sw.sh WAVES OUTDIR "SEEDS" "diff:h ..."`), one robot seed in detail (what gets through, the best plan, `PLANOUT`) |
| `r3.sh`, `r3q.sh` | Rule 3 rows (`r3q.sh WAVES OUTDIR DIFF H < "tower seed" lines`; it skips rows that already have a result) |
| `mkplans.py`, `fixp.sh`, `planopt.mts`, `ladder.sh`, `plan.mts`, `p40.sh`, `plandump.mts`, `many.sh`, `where.py` | Hand start plans, moving towers to legal ground, the plan search, the search up a ladder of health values, one plan on the 8 report rolls, one plan on 40 fresh rolls, and how many of a plan's towers stand on the floor, the rim and the road. New in `planopt.mts`: `SPOTSET=floor` or `rim` (tower spots only inside or only outside the slope ring), `NOT=a,b` (the search never adds these towers; strip them from the start plan too), `NOTRAPS=1`. The search is blind when a plan wins 0 of 8 with nothing left on the Anchor, so start low and climb (`ladder.sh`) |
| `mkwalls.py`, `wrap.mts`, `hr.sh` | The 38 wall plans; `tsx wrap.mts groundhold w8-l4 smart/A_draft.json results/gh/walls/*.json`; the headroom tool: `./hr.sh OUTDIR "h1 h2" PLAN...` |
| `solo.mts` | One tower alone and its harm per crystal. `ANCHOR=100000` gives a camp that cannot fall, so every tower meets all seven waves |
| `tp.mts`, `tp_one.mts`, `tp_plan.mts`, `intel.mts` | Test Plans (all, one difficulty at one health, why a fixed plan wins or loses, and the Intel cards plan by wave) |
| `intel_whatif.sh` | The Intel cards plan with other Intel lines for the two new creatures, on a second scratch copy (`/home/claude/lab-w8l4/scratch2`) |
| `chain1.sh` to `chain5.sh`, `chainp.sh`, `chainp2.sh` | The long runs in the order they were run: robot sweeps; Rule 3 at Hard 0.52; Test Plans; the wall search; four more seeds for the closest Rule 3 rows; the plan searches for C and E. The chains wait for each other with marker files (`results/*.done`, removed at the end) |
| `smart/` | See below |
| `results/` | See below |

## Smart plans (`smart/`)

| File | What it is |
|---|---|
| `A_draft.json` | The best found for Expert (in `tries/` it is `An2_0.70`). Line: the robot's best Hard plan (`Ar_h044`), searched on Hard (`Ah_*`), on Expert (`Ax_*`), then two Nova Bombs added by hand and searched again (`An_*`, `An2_*`) |
| `A_hard_draft.json` | Plan A searched on Hard with the 80% reader (`AHn_0.68`). It wins all 8 report rolls up to Hard 0.68, but on 40 fresh rolls it has less headroom than plan A itself (1.31 against 1.45 at Hard 0.58), so the headroom rule is read from `A_draft.json` |
| `C_draft.json` | Built with no Nova Bomb (`C3_0.58`: plan A with its Novas taken out, searched with `NOT=nova`). Two other lines did worse (`C_*`, `C2_*`) |
| `E_draft.json` | Built with no Starfall Array (`E_0.62`: plan A without its Starfall, 200 more steps) |
| `B_draft.json` | The careless plan: eight pieces close to the road, no Radar, no Nova Bomb |
| `floor_only.json`, `rim_only.json` | Every tower on the floor of the hollow, and every tower on the rim (`Fn_0.48`, `Rn_0.48`: searched on Normal with `SPOTSET`) |
| `A_nonova.json`, `A_nostar.json` | Plan A with its Novas taken out, and with its Starfall taken out |
| `tries/` | Every start plan and search step |

## Results

| File | What it is |
|---|---|
| `map_pick.txt`, `m1.txt` to `m4.txt`, `spots_all.json`, `band_whatif.txt` | The map (see above) |
| `towers.txt`, `airtest.txt` | Tower table; what hurts a flier and a Prism Drake |
| `jampass*.txt`, `jamgrid.txt`, `jamgrid_easy.txt`, `floor_rim.txt` | The jam numbers; the floor-only and rim-only plans on Normal and Hard at the picked numbers |
| `first/` | The first robot looks (one seed) that showed how much the jam setting moves Normal: no jam, 4.5/6/2, 4.5/4/2 and 5/3/2.5 at Normal 0.42; Hard 0.44 and Expert 0.40 at 5/3/2.5 |
| `s1.txt`, `s2.txt`, `s4.txt`, `c1.txt`, `s3.txt`, `s5.txt` (and the folders of the same names) | Robot sweeps: Normal 0.30 to 0.46 (8 seeds; `s4` is 0.40), Easy 0.24 to 0.36 (4 seeds), Hard 0.50 and 0.60 (8 seeds), Hard 0.58 (8 seeds) |
| `careless_easy.txt` | The careless plan on 40 Easy rolls by health |
| `hr1/`, `hr2/`, `hr3/` | Hard headroom: `A_hard_draft` at 0.50 to 0.68 (`hr1`); plans A, C and E at 0.52 (`hr2`); plan A at 0.54 to 0.62 and all four at 0.58 (`hr3`) |
| `plans40.txt`, `A_without.txt`, `nova_trim.txt` | Expert on 40 fresh rolls: plans A, E and C at 0.54 to 0.66, and B, floor-only and rim-only at 0.60; plan A without its Novas and without its Starfall; plan A with a weaker Nova |
| `smart_enh.txt` | Every plan on the 8 report rolls on Easy 0.30, Normal 0.40, Hard 0.52 and (the last seven lines) Hard 0.58 |
| `r3_jobs*.txt`, `r3.txt`, `r3_all.txt`, `r3_final.txt`, `r3/` | Rule 3 at Hard 0.52 (the robot wins 14.2% there; at the draft Hard 0.58 it wins 5.6%, too little for a missing tower to show). `r3_final.txt` is the full table: the control, Gamma Ray, Starfall Array, Frost Totem and Nova Bomb on eight seeds; Flamethrower, Mortar, Tesla, Radar, Golem, Chrono Tower and Sonic Cannon on four |
| `gh/gh.txt`, `gh/walls/`, `gh/raw/`, `gh/search/`, `gh/gh_search.txt`, `gh/at062/` | The ground-hold check at Expert 0.60 and the wall search (400 tries on each of four walls at 0.62; only one wall got better, so `search/` holds one plan). `at062/` is the same check at Expert 0.62 |
| `tp.txt`, `tp_plan.txt`, `intel_hard.txt`, `intel_normal.txt`, `intel_lines_whatif.txt` | Test Plans at Easy 0.30, Normal 0.40 and Hard 0.52; the Intel cards plan by health; the same plan with other Intel lines |
| `slow_needed.txt` | Plans A and `A_hard_draft` with their slow pieces taken out, on Hard |
| `solo.txt`, `solo_first.txt` | One tower alone on the rim and on the floor (Normal 0.40; `solo_first.txt` is the first look at 0.42) |
| `opt/` | Plan search logs |

A robot cell took one to three minutes for one seed here with three side by side and a plan search on the fourth core. One battle of a saved plan takes about 0.05 to 0.3 seconds.

## Draft numbers (Dec 27)

Jam: range 4.5, every 4 s, 2 s. Health: Easy 0.30, Normal 0.40, Hard 0.58, Expert 0.60 with 10% more creatures. Easy has its own list with half of every count. These are sketch numbers; stage 1b repeats the health runs on the painted map.


## Stage 1b: the painted map (Dec 27)

`source ./env_traced.sh`, run `patch_scratch.sh` and `ground.py SCRATCH` (the traced tower ground), and change the two Intel lines in the scratch `testPlans.ts` to the ones the brief decided: `riftleech: ['nova', 'chrono', 'mortar']`, `prismdrake: ['gammaray', 'sonic', 'arclance']`.

| File | What it is |
|---|---|
| `map_traced.json`, `waves_traced.json`, `waves_traced.txt` | The painted map; the final waves (the draft mix L1) and health 0.30 / 0.40 / 0.56 / 0.58 |
| `smart/*_traced.json`, `smart/tries_traced/` | The plans searched again on the painting (`chain_traced1.sh`): A is `A_0.60`, the Hard plan `H_0.72`, E `E_0.64`, C `C_0.48`; the floor-only and rim-only plans |
| `mkwaves.py` mixes L2 to L5, `results/traced/mix/` | The lighter Wave 2 and 3 tries. `first.txt` is 8 rolls, `intel40.txt` is 40 rolls, which showed the 8-roll lead was luck. `intel.mts` now takes `SEEDS` and `ORDER` |
| `chain_traced2.sh`, `results/traced/robot.txt` | Robot sweeps (Normal 0.38 to 0.42, Easy 0.28 and 0.30) |
| `chain_traced3.sh`, `results/traced/r3_*` | The robot's Hard share at 0.56; Rule 3 at Hard 0.42 |
| `results/traced/hr1/`, `hr2/` | Hard headroom: the searched plans on 40 rolls; plan A at 0.54 to 0.60 on 120 |
| `results/traced/p40_*.txt`, `nova_trim.txt`, `nova_shell.txt` | Plans on 40 rolls; a weaker Nova; the Nova specialties (plan A never buys one on Expert) |
| `mkwalls_traced.py`, `results/traced/gh.txt` | The ground-hold check |
