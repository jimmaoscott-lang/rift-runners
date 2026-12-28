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
