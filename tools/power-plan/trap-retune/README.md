# Road trap retune and the ground-hold check (Dec 18, 2026, Opus)

Used for Test 132 and S-284. Runs on a scratch copy of the built Studio (env `ROOT`, default `/home/claude/tests/scratch`, node_modules linked from a Studio clone; tsx from that clone). Both levels are built, so no `setup.mts` is needed. Never run on the Studio repo itself except read only (`ROOT=<clone>` gives the "before" numbers).

- **`groundhold.mts LEVEL PLAN_A WALL...`**: the ground-hold check ("no tower holds the ground alone"). Expert at the level's own health, 95% reader. Rules are in the file header and in `docs/LEVEL-WORKFLOW.md`. Exit code 1 when it fails.
  - Charger Ridge: `tsx groundhold.mts w5-l4 plans/w5l4_A.json plans/w5l4_scott.json plans/w5l4_scott_lens.json plans/w5l4_wall6_lens.json plans/w5l4_fogspike_lens.json`
  - Titan Forge: `tsx groundhold.mts w5-l5 plans/w5l5_A.json plans/w5l5_wall_search1.json plans/w5l5_wall_search2.json`
- `run.mts LEVEL PLAN DIFF [h1,h2]`: one hand plan, 10 seeds (or `SEEDS=`), wins, Anchor, kill and damage share by tower, leaks.
- `robot.mts LEVEL DIFF [h1,h2]`: the Lab robot (`LS=` Lab seeds, `EXCLUDE=` for rule 3, `PLANOUT=` saves best plans).
- `search.mts LEVEL DIFF N OUT.json`: random search and hill climb for the strongest trap wall (`TRAPSET`, `TOWERS`, `START`).
- `sweep.sh OUT < jobs`: runs `run.mts` jobs four at a time (make an `out/` folder first). `show2.py OUT`: one line per result.
- `patch.mts`: what-if switches for all of the above: `TPOW` (level trap power), `TS` (base trap damage), `STUN`, `LEAP` (creatures that leap traps), `PATCH`, `LIMITS`, `NOAIR`, `H4`. `final_patch.json` holds the S-284 Shock Trap numbers for runs on a copy without S-284.
- `plans/`: `w5l4_scott.json` is Mr. Scott's Dec 18 layout read off his screenshot (Overload Trap then Corrosive Fog at the first bend of each road, four Solar Prisms). `_scott_lens` adds two Lenses, `_wall6_lens` adds two Blade Pits, `_fogspike_lens` swaps the Shock Traps for Blade Pits. `w5l4_A.json` and `w5l5_A.json` are the new smart plans (robot best plans under the S-284 rules; copies in `step9w5l4/smart/A_s284.json` and `step9w5l5/smart/A_s284.json`). `w5l4_B.json` is the careless plan on legal ground. `w5l5_wall_search*.json` are the best Titan Forge walls the search found.
- `results/`: `gh*_before/after.txt` (the check), `sw*.txt` (the sweeps, in order), `fin4.txt`, `robot.jsonl` (robot runs before and after, rule 3).

What the sweeps showed, in order: at full trap numbers the wall holds the ground at any health and loses only to fliers; a trap alone (fliers removed) loses Wave 1, so "wins alone" is no use as a test and the check uses walls and damage share; cutting damage alone needs about 10% for the Shock Trap; hounds that leap traps cut the wall from 7 of 10 to 1 of 10 at 0.17 and leave the smart plan alone; with the leap, Shock Trap 18% and Spike Pit and Fog 50% put each trap's damage share close to its share of the plan's cost.
