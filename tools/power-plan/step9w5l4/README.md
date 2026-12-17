# W5-L4 Charger Ridge brief: Lab tools (Dec 17, 2026)

Used for `docs/BRIEF-W5-L4.md`. Runs on a scratch copy of the Studio (409fc2f), never on the Studio repo. Env `ROOT` = the scratch copy (with node_modules).

- `wordcheck_w5l4.py`: word check of the W5-L4 pool (0 flags).
- `setup.mts`: builds a scratch `w5-l4` from the built W5-L3 with the planned Shock Trap, Rock Charger and Ember Hound, locks air are ear eer, rune share 0.32. The charge rule is not in the Lab yet (brief section 8).
- `mkmaps.py` (`m1.json`, 24 tries), `mkmaps2.py` (`m2.json`, 32 tries), `mapcand.mts FILE [i]`, `runc.sh FILE` (scores in `m1.out`, `m2.out`). `map.json` is the chosen sketch (m1 try 11). `draw.py` drew `docs/W5-L4-map-sketch.png`.

## Second half (Dec 17, Opus): charge rule, waves, health, smart plans

Scratch Studio c44eb54 at `/home/claude/tests/scratch` (env `ROOT`), tsx from `/home/claude/tests/studio/node_modules`.

- **Scratch patch** `patch_charge.py` (run on the scratch `src/balance/sim.ts`): the Rock Charger's charge (`CHARGE_RULES`: 2 s at double speed, 3 s rest; a shot starts it, damage over time does not; a stun or a Golem hold ends it; env `NO_CHARGE=1` turns it off, `CH_SPRINT`, `CH_MULT`, `CH_REST`, `CH_DOT=1` to try other numbers) and the Shock Trap (trail towers use their own damage type; `freezeEvery`/`freezeTime` stun every ground creature in the field, slow resist does not cut it, bosses 45%). Lab only; stage 2 writes the real code.
- `setup.mts` now sets `separateRoads: true` (the W4-L5 robot setting: the robot splits its towers between two roads that never meet).
- `chargecheck.mts`: one Rock Charger on the west road, with no towers, an Archer on the charge run, a Shock Trap below it, and both (time to the flare, sprints started and stopped).
- `dump_waves.mts` (`waves_plan.json`), `mkwaves.py` (env `H1`, `K`, `HK`, `CK`, Easy `EMI`, `EHO`, `EDR`, `ECH`, `ESH`, `BAL`, `OUT`). **`waves_draft.json`** = `EDR=0 EMI=0.34 ECH=0.5 EHO=0.34` with health Easy 0.06, Normal 0.07, Hard 0.10, Expert 0.11 (EDR=0 still leaves one drake a wave). Other tries: `waves_v1.json` (Easy halves), `waves_k05.json`, `waves_e1.json` to `waves_e6.json` (Easy tries; e6 is the draft's Easy).
- `score.mts`, `coarse.sh WAVES OUT` (4 at a time), `r3.sh WAVES H OUT towers...`, `diag.mts DIFF H WAVES`, `plan.mts PLAN DIFF h1,h2 WAVES`, `smartopt.mts` (stage 1b), `tp.mts WAVES`, as in step9w5l3.
- `rndlook.mts DIFF H WAVES`: the robot's random plans split by where their Wave 1 towers stand (both ridges or one); wins and leaks of each.
- `map_m2_2.json`, `map_m2_3.json`: two round 2 map tries, used to check whether roads that run close near the Anchor fix the Easy floor (they do not: random 46% and 24% before `separateRoads`).
- `smart/`: `A_fix.json` (plan A), `robot_x011_101.json` and `_202` (robot plans at Expert 0.11), `A_draft.json` (= robot 101), `A_v1.json` to `A_v3.json` (tries), `B_draft.json` (plan B), `B_try.json` (before placement fix).
- `results/`: `v1/` (first sweep, no `separateRoads`), `probe/` (Easy floor probes), `e6/` (sweep with the draft's Easy), `draft/` (robot, plan A and B, Test Plans `tp.out` at the draft health), `r3/` (rule 3 on Hard 0.10).

## Stage 1b (done Dec 17, Opus)

Scratch Studio 0ae08ce at `/home/claude/tests/scratch` with `patch_charge.py` applied and the `w5-l4` rows from `tools/placement/w5l4/buildGround_w5l4.ts` appended to its `src/data/buildGround.ts`. All runs with `MAP=./map_traced.json`.
- `map_traced.json` (from `tools/placement/w5l4/`), `waves_traced.json` (the draft waves with health Easy 0.06, Normal 0.09, Hard 0.12, Expert 0.13).
- `smart/A_traced.json`: plan A on the real map (the robot's best Expert plan at 0.13, seed 101; it wins 8 of 8 with a 95% reader as it is). `A_fix.json` no longer fits (its trail towers sat on the sketch roads).
- `results/traced/`: `draft/` (robot at the sketch health), `sweep2/` (higher health), `expert_013.out`, `diag_x013_*.out`, `A_fix_x.out` (old plan A, 7 illegal spots), `A_expert_fresh.out` (`SEEDS=11..18`), `A_other.out`, `B_fix_h.out` and `B_fix_h_nocharge.out` (careless plan on Hard with and without the charge), `B_fix_n.out`, `B_easy.out`, `r3/` (rule 3 on Hard 0.12), `tp.out` (Test Plans).
