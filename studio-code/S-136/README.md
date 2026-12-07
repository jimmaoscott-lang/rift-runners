# S-136: camo rule for the Balance Lab (prewritten and tested)

Base: Studio commit 08c2f1a. Scratch copy tested here; the real Studio checkout was not touched. Nothing was pushed.

## What it does
1. **Camo rule in `src/balance/sim.ts`.** A creature whose def has `camo: true` can be picked as a target only while it is inside the detection ring of at least one defender whose def has `detects: true`. The ring is a circle around that defender's pad with radius = its current range (base, upgrade or specialty; `range || 6.8` if a stat block has no range) times the usual range unit. The rule lives in ONE small exported helper, `camoVisible(cr, rings)`, and one private method `canTarget(cr)` that every target pick calls. Rings are rebuilt once per tick, after creatures move and before defenders fire.
   - Target picks that now check it: Archer, Ember, Acid, Foam, Rail (primary target), Tesla beam (new target and the kept target), Tesla chain (first target AND every chain jump).
   - Still hit a hidden camo creature (they do not pick a target): splash from a shot aimed at another creature, Spike Pit, Golem hold and cleave, Gravity and Frost fields and their freezes, Hero Powers (Meteor, Freeze), and shots already in flight.
   - Reads `camo` and `detects` from whichever def object the sim gets (`extraCreatures`/`extraDefenders` first, else the real `CREATURES`/`DEFENDERS`). So the real W3-L4 (once its defs have `camo: true` on `miststalker` and `detects: true` on `lens`) and the planned W4 to W8 levels get the rule with no further change. Planned defs that already carry `detects`: lens, radar, phasesniper. Planned camo creatures: miststalker, piratewraith, smokephantom, cloudray, glyphwisp, shadowtwin, shadelord.
2. **Robot (`src/balance/bot.ts`).** Three small edits. A new check (helpers `waveHasCamo`, `detectorTypes`) runs in both plan builders (the random builder `generateRandomGenes` and the Mr. Scott builder the Lab uses, `generateRandomGenesMrScott`), right after the "air counter" step: if the wave being planned has a camo creature, the level's defender list has a detecting tower, and the plan does not yet own one by that wave, add one (`pick(rng, detectors)`) at a spot chosen by the normal spot picker (it favors high road coverage). Nothing else changed: no change when no wave has camo, so no change to the random stream and no change to any built level. Mutation (the search's "small changes") can still swap or drop the Lens, as with any other tower; I left that alone.
3. Levels with no camo creature give byte-identical Lab results (see tests).

## Files and edit counts
| File | Edits | Notes |
|---|---|---|
| `sim.edits.txt` (same file as `sim.ts.edits.txt`) | 12 | helper + field, `canTarget`, ring build, 9 target-pick guards |
| `bot.edits.txt` (same file as `bot.ts.edits.txt`) | 3 | helper functions, two plan-builder inserts |
`S-136.patch` is the whole diff vs the base (git diff, 83 lines added, 6 changed in 2 files). `verify_edits.py BASE EDITS.txt PATCHED` parses an edits file, applies it to a fresh base copy (each FIND must appear exactly once) and compares with the patched file: both pass ("12 edits OK, result identical", "3 edits OK, result identical"). `make_*_edits.py` are the sources of the edits files, `apply_edits.py` and `write_edits_txt.py` the helpers.

## Tests (all on the scratch copy; scripts in `tests/`)
- `npm run lint` passes (tsc clean, with the test folders outside the project). `VITE_BASE_PATH=/rift-runners-studio/ npm run build` passes.
- **Golden plans: 0 of 120 moved** vs `golden_8eddb92.json`. Every replayed result also matches the saved wins and Anchor % exactly (`golden_new.txt`).
- **Built-level Lab hashes unchanged.** `labhash.ts` runs every built level (w1-l1 to w3-l6, 16 levels) x 4 difficulties at the Lab's own settings (200 random plans, mr_scott robot, start plans) for Lab seeds 101 and 202 and prints a sha1 of the full report minus timing. Base vs patched: 64 of 64 identical for seed 101 and 64 of 64 for seed 202 (`hash_base_*.txt` vs `hash_patched_*.txt`; diff is empty).
- **Camo unit test** (`camo_unit.ts`, output in `camo_unit_patched.txt` and `camo_unit_base.txt`): W3-L4 map, one wave, test-only defs for `lens` and `miststalker` taken from the planned files, plus a test-only `decoy` (a visible copy of the Mist Stalker with 400 health so splash and chain have something to aim at). "Hits on stalkers" is counted by wrapping the sim's `damageCreature`. Same seed before (base) and after (patched):

| Scenario (8 Mist Stalkers, or 6 decoys + 6 stalkers) | Before: stalker leaks, hits on stalkers | After: stalker leaks, hits on stalkers |
|---|---|---|
| 3 Archers, no Lens | 2 leak, 34 archer hits | 8 leak, 0 hits |
| 3 Archers + Lens | 0 leak | 0 leak, 28 archer + 12 lens hits |
| Spike Pit alone | 8 leak, 136 spike hits | 8 leak, 136 spike hits (same) |
| Golem alone | 6 leak, 8 golem hits | 6 leak, 8 golem hits (same) |
| Ember alone, stalkers only | 6 leak, 8 ember hits | 8 leak, 0 hits |
| Ember, decoys + stalkers together (splash) | 4 leak, 6 ember hits | 4 leak, 6 ember hits (splash still reaches them) |
| Tesla alone, decoys + stalkers together | 4 leak, 8 tesla hits | 5 leak, 0 hits (the chain never jumps to a stalker) |
| Rail alone | 7 leak, 9 rail hits | 8 leak, 0 hits |
| Rail + Lens | 0 leak | 0 leak, 8 rail + 10 lens hits |
All 9 PASS lines print on the patched copy.

## Power Plan stand-ins (planned levels that contain camo creatures), Hard, default health, mode "all", seeds 101 and 202 run separately
Run with `pp_cell_await.mts` (`pp_camo.sh`). Cell = random-plans-win% / Lab win% / Lab Anchor% | best win% / Anchor% | good win% / Anchor%. Full table with all 19 levels: `tests/pp_table.txt`.
Camo levels at Hard: w4-l5 (piratewraith), w5-l1 to w5-l2 (piratewraith), w5-l3 to w5-l5 and w6-l1 (smokephantom), w6-l3 to w6-l5 (cloudray), w7-l2 to w7-l3 (glyphwisp), w7-l4 (glyphwisp + shadowtwin), w7-l5, w8-l1, w8-l2 (shadowtwin), w8-l3 to w8-l5 (shadelord). No planned level uses miststalker.

Highlights (seed 101 / seed 202; before -> after, Lab win% / Lab Anchor%, best Anchor%):
- **w4-l5: 80/72 and 90/68 -> 10/8 and 0/0 (best Anchor 51 and 87 -> 17 and 0). This level has camo Pirate Wraiths and NO detecting defender in its defender list, so the Lab now cannot win it. Needs a Lens in its list (or no camo) before it is judged.** Every other camo level has `lens` in its list.
- w5-l1: 100/96 and 90/82 -> 70/42 and 40/34. w5-l2: 100/67 and 100/95 -> 80/61 and 80/57. w5-l3: 100/70, 100/98 -> 90/62, 100/82. w5-l5: 90/64, 80/56 -> 100/71, 100/98 (up). w6-l3: 80/78, 80/65 -> 90/66, 50/47. w6-l5: 100/81, 90/51 -> 90/63, 90/81.
- W7 and W8 mostly stay at or near 100% Lab win; the "good plan" Anchor falls on several (w7-l3 100/100 -> 100/74 and good 100 -> 47 on seed 101; w8-l3 56 -> 28 good Anchor) and the first-try "random plans win" falls on most levels by a few points (for example w5-l1 2 -> 1, w6-l5 27 -> 16, w8-l3 6 -> 4). Two cells go UP (w5-l5 seed 202 Lab Anchor 56 -> 98, w8-l5 seed 202 Lab win 60 -> 100): there the old plans lacked a good answer and the robot's forced Lens helps; small samples (10 rolls per plan), not a result to trust at one point.
- Nothing was tuned.

**What the robot change adds.** On the sim-only copy (rule in, robot unchanged) w5-l1 Hard seed 202 gives Lab 0 / 0, best 0 / 0, and the best plan has no Lens; with the robot change the same cell gives Lab 40 / 34, best 80 / 68. Seed 101 sim-only: Lab 50 / 49, best 100 / 98, good 0 / 0. w6-l3 sim-only: Lab 90 / 58 and 50 / 50 vs with robot change 90 / 66 and 50 / 47. So random plans without a Lens do lose to camo (as expected, and acceptable); the forced Lens makes the search able to find winning plans (`pp_simonly_a.txt`).

## Decisions I made (please check)
- **Rail pierce stays as is:** the second to fourth targets of a Rail line are not "picked", so a hidden creature standing on the line is still hit (like splash). Only the Rail's primary target needs the Lens. Easy to change: add `this.canTarget(cand)` in the `extras` loop.
- **Detection ring = detecting defender's current-level range**, from its pad (towers). A detector that is itself a trail defender is not special-cased (none exist in the planned defs). A Golem that is down does not matter (no detector is a Golem).
- **Hero Powers (Meteor, Freeze) hit hidden camo creatures** and Rally is unaffected. Shots already in the air keep flying at a creature that turns hidden.
- Creatures that turn hidden mid-fight: a Tesla beam drops its stacks when its target is hidden (it falls into the "no target" branch), others simply re-pick next shot.
- The Lens is added by the robot at its normal pick of spot rather than forced onto a computed best-road-coverage point; the spot picker already prefers high-coverage spots near the plan's chosen choke. A Lens range of 8 world units (planned numbers) is much longer than the Archer's 6.8, so this covers the road in practice.
- `pick(rng, detectors)` draws one random number only when a camo wave and a detector exist, so levels without camo keep the exact same random stream.

## Not tested
- The real game engine (`CanvasBattleEngine`), which another agent is changing. The Lab matches it only if both use the same ring rule (current range, from the defender's pad) and the same set of "target picks".
- W3-L4 with the real `lens` and `miststalker` defs (they do not exist in the Studio at 08c2f1a); the camo unit test used the planned numbers on W3-L4's map.
- Browser Lab and the web worker (the same sim code, but only the Node runs were run); Lab timing (the extra per-tick ring build is a loop over placed defenders and is skipped in effect when no def has `detects`).
- Power Plan tuning: no health was tuned; only Hard, mode "all", 2 seeds.
- Ranges of upgrades/specialties of detecting defenders other than the planned ones (radar, phasesniper) beyond what the planned stats say.

## Claude's check (Dec 7)
Applied with S-134 on top of Studio ff62a62 (S-135 map synced): every FIND appears once, lint and build pass. The Lab's camo rule matches S-134's game rule (current range from the Lens's spot; chain skips hidden camo; Rail pierce still hits it). For fix round 4: Power Plan numbers for Worlds 4 to 8 moved with camo modeled (pp_table.txt); W4-L5 has camo Pirate Wraiths but no Lens in its list and collapses (10/8). Round 4 starts from these numbers and gives W4-L5 a Lens.
