# Helper 3 report: W4-L5 The Leviathan Deep, "wide and slow" (Frost + Tide Mortar)

Best version: **v4** (`/home/claude/helpers/h3/v4.json`). All versions: 0 placement warnings in spot.mts. Wave 1 asks for 675 of the 700 start crystals in every version.
Numbers below all come from run.mts (8 seeds, Lab accuracy Expert 1.0, Hard 0.8, Normal 0.6).

## What I learned about the Lab (drove the changes)
- **Leftover crystals go to the cheapest upgrades**, every wave, after the plan's due actions. Specialties (150 to 200) almost never get bought, and Lens, Archer and Frost upgrades soak up spare crystals. A plan steers money only through actions that are already due, so new Mortars must be scheduled, not hoped for.
- **A new Mortar is the best buy per crystal** (42.5 damage for 135), better than Mortar L2 or L3.
- **Barnacle Brutes** regrow too fast for Mortars alone (armor 0.5 halves the shell). Poison Fog stops the regrowth and strips armor, so the Mortars hit at full power. Fog works best **mid-to-late on each road, inside Frost and Mortar coverage** (v3).
- **Pirate Wraiths** can only be hit inside a Lens ring. The east Lens at (0.72, 0.54) sits between two east folds, so Wraiths pass through its ring twice. A Flak, plus a Harpoon upgraded to L3, inside that ring do the killing.
- **Wave 1** needs 3 Mortars, or a Reef Crab leaks at the east end. It also needs some anti-air on each road (the west Archer, 60 crystals, is enough for the first Gull Swarm).
- A Mortar placed in the middle, between both road ends, is weak early but fine late.

## v1: frost and mortar on both roads, plus anti-air
Wave 1: 3 Mortars (west fold pocket, east fold pocket, east road end), east Lens, east Flak, west Archer. Wave 2: 2 Frosts at the outer fold tips and 2 Fogs at mid-road. Wave 3 and later: west Flak, Harpoon, 4th Mortar, 2 inner Frosts, camp Lens. Mortars were planned to L3 plus spec a (the specs were never bought).
Outcome: the Anchor held to the Final Wave, and the Final Wave broke it. Brutes, Wraiths and the Leviathan leaked.

| Difficulty | Health | Wins | Avg Anchor | Top leaks (per run) |
|---|---|---|---|---|
| expert | 0.16 | 6/8 | 13.3 | barnaclebrute 0.8, deeplurker 0.3, eelstrike 0.3 |
| expert | 0.18 | 1/8 | 1.5 | barnaclebrute 2.5, piratewraith 0.8, leviathan 0.5 |
| expert | 0.2 | 1/8 | 1 | barnaclebrute 2.3, piratewraith 1.6, leviathan 0.5 |
| expert | 0.22 | 0/8 | 0 | piratewraith 3, leviathan 0.9, eelstrike 0.9 |
| expert | 0.24 | 0/8 | 0 | piratewraith 2.5, eelstrike 1.3, barnaclebrute 1 |
| hard | 0.08 | 8/8 | 20 | none |
| hard | 0.095 | 8/8 | 20 | none |
| hard | 0.11 | 8/8 | 17.3 | eelstrike 0.3, leviathan 0.1, barnaclebrute 0.1 |
| hard | 0.13 | 6/8 | 14.3 | barnaclebrute 0.6, leviathan 0.3, piratewraith 0.1 |
| normal | 0.06 | 8/8 | 20 | none |
| normal | 0.07 | 8/8 | 20 | none |
| normal | 0.09 | 8/8 | 20 | none |
| normal | 0.11 | 8/8 | 20 | none |

## v2: two more Mortars at wave 6, Fog planned to L3
Leaks showed the final waves were short of ground damage. Two extra Mortars went in at (0.705, 0.788) and (0.32, 0.644). This gave the biggest single gain, Expert 0.20 going from 1/8 to 6/8. Wraiths then became the top leak at 0.22.

| Difficulty | Health | Wins | Avg Anchor | Top leaks (per run) |
|---|---|---|---|---|
| expert | 0.16 | 8/8 | 18.3 | piratewraith 0.3, barnaclebrute 0.1, deeplurker 0.1 |
| expert | 0.18 | 8/8 | 16.5 | piratewraith 0.6, barnaclebrute 0.4, deeplurker 0.1 |
| expert | 0.2 | 6/8 | 5 | barnaclebrute 1.8, piratewraith 1.5, deeplurker 0.5 |
| expert | 0.22 | 1/8 | 1 | piratewraith 3, barnaclebrute 1.4, eelstrike 1.1 |
| expert | 0.24 | 0/8 | 0 | piratewraith 2.6, eelstrike 1.4, deeplurker 1.1 |
| hard | 0.08 | 8/8 | 20 | none |
| hard | 0.095 | 8/8 | 20 | none |
| hard | 0.11 | 8/8 | 20 | none |
| hard | 0.13 | 8/8 | 19.5 | piratewraith 0.3 |
| normal | 0.06 | 8/8 | 20 | none |
| normal | 0.07 | 8/8 | 20 | none |
| normal | 0.09 | 8/8 | 20 | none |
| normal | 0.11 | 8/8 | 20 | none |

## v3: buy order tightened, Fog moved, east air doubled
- Every Mortar is scheduled earlier (waves 1, 1, 1, 3, 3, 4) with explicit L2 steps, plus 2 more Mortars at wave 6 (centre-south and east fold), so money goes to Mortars before leftover spending drains it.
- Harpoon moved to wave 3 and planned to L3, and a 2nd east Flak added at (0.80, 0.30). Together these cut Wraith leaks about in half.
- **The Fogs moved from the outer folds to (0.33, 0.38) west and (0.67, 0.62) east.** Brutes now meet the Fog while 3 or 4 Mortars and a Frost overlap there. Brute leaks went to almost zero.
- The planned Mortar specialties and Lens upgrades were dropped (the Lab never reached them).

| Difficulty | Health | Wins | Avg Anchor | Top leaks (per run) |
|---|---|---|---|---|
| expert | 0.16 | 8/8 | 19.5 | piratewraith 0.1, eelstrike 0.1 |
| expert | 0.18 | 8/8 | 19.5 | piratewraith 0.1, eelstrike 0.1 |
| expert | 0.2 | 7/8 | 15.1 | piratewraith 0.9, eelstrike 0.3, deeplurker 0.1 |
| expert | 0.22 | 6/8 | 12.6 | piratewraith 1.4, eelstrike 0.6, gullswarm 0.4 |
| expert | 0.24 | 4/8 | 3.9 | piratewraith 2.1, gullswarm 1, eelstrike 0.8 |
| hard | 0.08 | 8/8 | 20 | none |
| hard | 0.095 | 8/8 | 20 | none |
| hard | 0.11 | 8/8 | 20 | none |
| hard | 0.13 | 8/8 | 19.8 | piratewraith 0.1 |
| normal | 0.06 | 8/8 | 20 | none |
| normal | 0.07 | 8/8 | 20 | none |
| normal | 0.09 | 8/8 | 20 | none |
| normal | 0.11 | 8/8 | 20 | none |

## v4 (best): two late Mortars, earlier camp Lens and inner Frost, honest west Flak timing
- 2 more Mortars at wave 7: south-east (0.605, 0.812) and north-centre (0.47, 0.308).
- Camp Lens moved from wave 5 to 4 (more Wraith exposure near the end) and the west inner Frost from 5 to 4.
- West Flak moved from wave 2 to 3, to match income (this made no difference to results).

| Difficulty | Health | Wins | Avg Anchor | Top leaks (per run) |
|---|---|---|---|---|
| expert | 0.16 | 8/8 | 19.8 | eelstrike 0.1 |
| expert | 0.18 | 8/8 | 19.8 | eelstrike 0.1 |
| expert | 0.2 | 8/8 | 17.4 | piratewraith 1.1, gullswarm 0.1, eelstrike 0.1 |
| expert | 0.22 | 6/8 | 12 | piratewraith 1.6, gullswarm 0.5, leviathan 0.3 |
| expert | 0.24 | 5/8 | 6.5 | piratewraith 2.1, gullswarm 1.3, leviathan 0.5 |
| hard | 0.08 | 8/8 | 20 | none |
| hard | 0.095 | 8/8 | 20 | none |
| hard | 0.11 | 8/8 | 20 | none |
| hard | 0.13 | 8/8 | 19.8 | piratewraith 0.1 |
| normal | 0.06 | 8/8 | 20 | none |
| normal | 0.07 | 8/8 | 20 | none |
| normal | 0.09 | 8/8 | 20 | none |
| normal | 0.11 | 8/8 | 20 | none |

### v4 plan (23 towers; buy wave; planned upgrades)
- Mortar x10: (0.273, 0.42) w1, (0.814, 0.50) w1, (0.64, 0.572) w1 [L2 w4/5, L3 w7]; (0.36, 0.66) w3, (0.705, 0.788) w3, (0.32, 0.644) w4 [L2 w6]; (0.43, 0.676) w6, (0.84, 0.41) w6 [L2 w7]; (0.605, 0.812) w7, (0.47, 0.308) w7 [L2 w8]
- Frost x4: (0.187, 0.55) w2, (0.815, 0.56) w2, (0.36, 0.43) w4, (0.63, 0.46) w5
- Poison Fog x2: (0.33, 0.38) w2, (0.67, 0.62) w2
- Sentinel Lens x2: (0.72, 0.542) w1, (0.585, 0.70) w4
- Flak x3: (0.735, 0.764) w1 [L2 w5], (0.30, 0.30) w3, (0.80, 0.30) w4 [L2 w6]
- Harpoon x1: (0.66, 0.45) w3 [L2 w5, L3 w6]; Archer x1: (0.19, 0.44) w1

## Still open on v4
- **Pirate Wraiths are the top leak at Expert 0.22 to 0.24** (1.6 to 2.1 a run, 2 Anchor each). More air would take money from the Mortars. Each attempt to add air (a 2nd Harpoon by the camp Lens, a Lens specialty) cost more on the ground than it saved.
- At 0.24, Gull Swarms (wave 5, 12 gulls) and the Leviathan leak a little. The final-wave loss at 0.24 is mostly the Leviathan (14 Anchor) on the east road.
- Hard and Normal are 8/8 on every rung, so these plans are far stronger than those difficulties need.

Study scripts in this folder (not used for reported numbers): fix.mts (moves a tower to the nearest legal spot), diag.mts and w1.mts (per-wave loss and leak damage), mk.py (plan builder), q.sh, q2.sh and ladder.sh (wrappers around run.mts), var/ (scratch variants).
