# Balance Lab Results

Older Lab runs and replaced targets are in `docs/archive/BALANCE-RESULTS-ARCHIVE.md`.

## W7-L3 Gilded Crypt on the built level (December 23, 2026; stage 2, scratch copy with S-395 to S-402)

Health unchanged: 0.14 / 0.28 / 0.30 / 0.38 with 10% more creatures on Expert. Plan A 8 of 8 on Easy, Normal and Hard, Expert 38 of 40 fresh rolls; plans C 35, D 40, E 35. Careless plan wins Easy, loses Normal (2 of 8) and Hard. Robot winning plans 84 / 64 / 46 / 3. Ground-hold: 27 walls, all lose. Rule 3 on Hard, two seeds, control 45.5: worst Sonic 38.5 (7 under, limit 15). Golden plans of eight older levels: 0 moved. Raw output: `tools/power-plan/step9w7l3/results/built/`. Full story: [brief, section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md).

## W7-L3 Gilded Crypt on the traced map (December 23, 2026; stage 1b, scratch copy of Studio 88eb4c1)

Health: Easy 0.14 at half counts, Normal 0.28, Hard 0.30, Expert 0.38 with 10% more creatures. Chrono Tower harm 0.4 on this level. Smart plan A 8 of 8 on all four (Anchor 20, 20, 20, 16.9; Expert with a 95% reader, 39 of 40 on fresh seeds). Plan C with no Gamma Ray 38 of 40, no Plasma 40 of 40, no Arc Lance 35 of 40. Compact two-Chrono plan 0 of 40 (39 of 40 with normal Chrono harm). Careless plan wins Easy, loses Normal 6 of 8. Robot winning plans 82 / 61 / 46 / 0 to 1. Rule 3 on Hard: worst 4 under (Prism, at 0.32), 3 under at 0.30 (Gamma Ray). Ground-hold: 27 walls, all 0 of 10. Raw output: `tools/power-plan/step9w7l3/results/traced/`.

## W7-L2 Rune Hall on the built level (December 23, 2026; stage 2, scratch copy with S-381 to S-388)

Health unchanged: 0.22 / 0.26 / 0.30 / 0.40 with 10% more creatures on Expert. Plan A 8 of 8 on Easy, Normal and Hard, Expert 6 of 8 (32 of 40 fresh rolls). Plan C Expert 8 of 8 (38 of 40). Best compact plan 4 of 40, limit 12. Expert is harder than the stage 1b numbers below, because the built level has four Rift Locks and the stage 1b copy had three. Robot averages over three seed sets: Normal 72, Hard 40; Easy 92 (one set), Expert 3 (two sets). Golden plans of 13 older levels: 0 moved. **Rule 3 on the built level (Hard, 4 seeds): passes.** Control 41%; without the Tesla 36 (5 under, the worst; limit 15), Chrono 36.5, Arc Lance 38, Plasma 39; every other tower at or above the control. Full table: [brief, section 2b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md).

## W7-L2 Rune Hall on the traced map (December 22, 2026; stage 1b, scratch copy of Studio 0c465c4)

Health: Easy 0.22, Normal 0.26, Hard 0.30, Expert 0.40 with 10% more creatures. Smart plan A 8 of 8 on all four (Anchor 20, 20, 20, 14; Expert with a 95% reader, 40 of 40 on fresh seeds). Plan C with no Arc Lance 8 of 8 and 40 of 40 on Expert. Careless plan wins Easy, loses Normal 5 of 8. Robot winning plans 91 / 66 / 44 / 0. Rule 3 on Hard: worst tower 7 under, limit 15 (Radar Tower; Arc Lance and Chrono 4, Tesla 1). Ground-hold passes: 22 walls, best 2 of 10; the compact plan won 10 of 10 before Waves 5 and 6 got more Hornet Drones and Expert went from 0.36 to 0.40. Full story: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md).

## W7-L1 Vault Gate on the traced map (December 22, 2026; stage 1b, scratch copy of Studio 8f84675)

Health: Easy 0.20, Normal 0.30, Hard 0.36, Expert 0.32. Chrono Tower at most 2, slow 50%. Smart plan A 8 of 8 on all four (Anchor 20, 20, 20, 19.5; Expert with a 95% reader, fresh seeds 8 of 8). A plan with no Chrono wins Expert 8 of 8. Careless plan wins Easy, loses Normal. Robot winning plans 88 / 70 / 45 / 30. Rule 3 on Hard: control 44, worst Chrono 32 (12 under). Ground-hold passes at full trap power with walls that buy shooters first. Open: Kill box loses Normal (hidden Cloud Rays), checked again at stage 2. Full story: [BRIEF-W7-L1 section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L1.md).

## W6-L5 Overlord Spire on the traced map (December 22, 2026; stage 1b, scratch copy of Studio d98aaf4)

Health: Easy 0.20, Normal 0.42, Hard 0.38, Expert 0.38; Overlord 3,600. Smart plan A 8 of 8 on all four (Anchor 20, 18.5, 20, 20; Expert with a 95% reader, fresh seeds 8 of 8). Careless plan wins Easy, loses Normal. Robot winning plans 99 / 75 / 43 / 30. Rule 3 on Hard: control 43, worst Harpoon Gun 38. Ground-hold passes. Full story: [BRIEF-W6-L5 section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L5.md).

## W5-L4 Charger Ridge and W5-L5 Titan Forge after the trap retune (December 18, 2026; S-284 on a scratch copy of 006d90b)

Rules: Ember Hounds leap road traps and the Golem; Shock Trap damage 18%; Spike Pit and Poison Fog at trap power 0.5 on these two levels. Raw output: `tools/power-plan/trap-retune/results/`. Report: Test 132.

| Level | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| Charger Ridge health | 0.06 | 0.09 | 0.12 | **0.14** (was 0.17) |
| Smart plan A (`step9w5l4/smart/A_s284.json`) | 8 / 8, Anchor 20 | 8 / 8, Anchor 19.5 | 8 / 8, Anchor 20 | 8 / 8, Anchor 15.5; fresh seeds 8 / 8, 18.5; 0.15: 6 / 8 |
| Careless plan B | 8 / 8 | 0 / 8 | 0 / 8 | |
| Robot winning plans, 4 seeds (before) | 82 (83) | 64 (65) | 36 (43) | best plan wins 100%, Anchor 68% at 0.13 |
| Titan Forge health | 0.11 | 0.23 | 0.19 | **0.20** (was 0.19) |
| Smart plan A (`step9w5l5/smart/A_s284.json`) | 8 / 8, Anchor 20 | 8 / 8, Anchor 19 | 8 / 8, Anchor 20 | 8 / 8, Anchor 15.8; 0.21: 7 / 8, Anchor 7.4 |
| Careless plan B | 8 / 8 | 0 / 8 | 0 / 8 | |
| Robot winning plans, 4 seeds (before) | 86 (86) | 61 (65) | 43 (49) | |

Ground-hold check on Charger Ridge Expert, wins of 10 before and after: Mr. Scott's layout 10 and 1; with Lenses 7 and 1; all six traps 3 and 0; Fog and Blade Pits 10 and 1. Top trap's share of damage 69 to 74% before, 25 to 29% after. Titan Forge walls 0 of 10 before and after. Rule 3 on Charger Ridge Hard (control 37): without Shock Trap 37, Fog 39, Tesla 30.

## W5-L3 Obsidian Hall on the built level (December 16, 2026; S-253 to S-257 on a scratch copy)

Health: Easy 0.12, Normal 0.22, Hard 0.25, Expert 0.27. Smart plan A 8 of 8 on all four (Anchor 20, 20, 19.4, 17; Expert with a 95% reader). Careless plan loses Normal, wins Easy. Robot: Easy random plans 81%; Hard winning plans 26% (4 seeds, spread 3 to 44). Rule 3 on Hard: control 26; without Prism 22, Lens 28, Tesla 20, Harpoon 20, Rocket 31, Fog 24, Cryo 27. All pass.

## W5-L2 Lava Steps, draft health on the sketch (December 15, 2026; brief)

Scratch copy of Studio a10568b. Smart plans (8 rolls; Expert with a 95% reader) set health; the robot is a floor alarm. Raw output: `tools/power-plan/step9w5l2/results/`. Full story: `docs/BRIEF-W5-L2.md` sections 7 and 8. Rerun on the traced map at stage 1b.

| Cell | Health | Smart plan | Robot winning plans | Random plans |
|---|---|---|---|---|
| Easy | 0.18 | careless 8 of 8, Anchor 20 | 98 | 93 |
| Normal | 0.22 | careless 7 of 8, Anchor 8 | 92 | 75 |
| Hard | 0.32 | best 8 of 8, Anchor 17.5; careless 0 of 8 | 49 | 11 |
| Expert | 0.30 | best 8 of 8, Anchor 16 (fresh rolls too) | 32 | 7 |

Rule 3 on Hard 0.32: control 49, without Tesla 39, without Rocket 44 (pass). Golem trap Hard 2 of 8, Build only Hard 0 of 8.

## W5-L1 Cinder Gate, stage 2 health on the traced map (December 15, 2026; prompt S-238)

Scratch copy of Studio d8e5568 with S-233 to S-238. Health is set with smart plans (8 rolls; Expert with a 95% reader); the robot is a floor alarm. Raw output: `tools/power-plan/step9w5l1/results/s2/`. Full story: `docs/BRIEF-W5-L1.md` section 1c.

| Cell | Health | Smart plan | Robot winning plans | Random plans |
|---|---|---|---|---|
| Easy | 0.08 | careless 8 of 8, Anchor 20 | 96 | 93 |
| Normal | 0.17 | careless 5 of 8, Anchor 7 | 78 | 66 |
| Hard | 0.26 | best 8 of 8, Anchor 20; careless 0 of 8 | 47 | 10 |
| Expert | 0.29 | best 8 of 8, Anchor 14 (7 of 8 at 0.30) | 19 | 1 |

Rule 3, Hard 0.26, winning plans without each tower (control 47): Tesla 34, Cryo Cannon 43, Harpoon 44, Laser 47, Mortar 47, Archer 48, Golem 49, Flamethrower 54. All inside 15 points. Waves: Ash Imps 4, 5, 6, 7, 8, 10 and Gull Swarms 6, 4, 6, 6, 8, 8 (the draft flocks failed rule 3 on the Tesla by 22 points). Alarm kept for stage 6: Tesla, Harpoon and Laser alone each win Hard 8 of 8.

## World 3 Expert, robot fix plan step 7 first part (December 4, 2026, Opus; prompt S-89)

Robot v2.8, 8 Lab seeds, Lab W / A = best plan on fresh rolls. Full table and calls: docs/balance-sweeps/2026-12-04-step7-w3-expert.md.

| Cell | Old to new | Lab W / A (ramp A) |
|---|---|---|
| W3-L1 Expert | 0.40 stays | 86 / 70 (83) |
| W3-L2 Expert | 0.30 to 0.31 | 99 / 81.5 to 93 / 72 (81.5) |
| W3-L3 Expert | 0.35 to 0.38 | 97.5 / 91 to 99 / 78 (80) |

The old Expert ceiling (W3-L2, 78 Anchor) is retired by Mr. Scott's playtest. Random plans win is 0 to 4% on every World 3 Expert cell and is not used to grade them.

## Stonewatch Pass on the new map (December 2, 2026, Opus; prompt S-59, Test 37)

Synced code 07e95c5 (new map, Acid Sprayer, Crag Troll, Granite Shellback). Plays like Mr. Scott, target reader per difficulty. Raw data: docs/balance-sweeps/2026-12-02-w3l2-new-map.md.

Old waves on the new map, seed 101: Easy 97% random, Normal 57%, Hard 37%, Expert 0% (best plan 0%). Expert with old waves: 0.30 gives 26%, 0.15 gives 99%. The map, not the creatures, moved the numbers.

New waves (S-59): troll scout alone in Wave 1, Shellback scout alone in Wave 2, troll rush closes Wave 7 (6, gap 1.1, delay 20). The first draft lost the best plan to Rift Shriekers on Normal (the robot spends on acid, which cannot hit fliers), so Shriekers were cut by about a third and late Cinder Imps by about a quarter.

| Cell, 8 rolls | Health | Random plans win (target) | Lab W / A (target A) | Seed 101 |
|---|---|---|---|---|
| Easy | 0.20 | 94 (91) | 95 / 89 (95) | 93, 80 / 75 (unlucky roll) |
| Normal | 0.44 | 60 (61) | 98 / 93 (93.5) | 58, 100 / 92 |
| Hard | 0.28 | 44 (46) | 99 / 93 (87.5) | 43, 100 / 100 |
| Expert | 0.30 | 21 (19 to 25, reference) | 100 / 84 (70 to 85) | 23, 100 / 83 |

Hard 0.27 gave 50%. Expert 0.29 gave 28% (4 rolls), 0.31 gave 16% with the best plan losing 1 roll in 10. The new Expert sits inside the old W3-L2 reference.

## S-53 check (December 2, 2026, Sonnet; Test 34)

S-53 passed on Studio 513f20f. Tables are in STUDIO-TESTS.md, Test 34. Ten borderline cells checked on 8 rolls and left as they are.

## Retune of 8 cells (December 2, 2026, Opus; prompt S-53, Test 32)

Health only, 8 rolls (seeds 101 to 808). Raw data: docs/balance-sweeps/2026-12-02-retune-8-cells.md.

| Cell | Old to new | Random plans win, 8 rolls (target) | Lab W / A, 8 rolls | Seed 101: random, W / A |
|---|---|---|---|---|
| W1-L2 Normal | 0.95 to 0.87 | 65 (65) | 98 / 94 | 66, 100 / 99 |
| W1-L3 Normal | 0.75 to 0.81 | 64 (64) | 100 / 92 | 66, 100 / 76 (unlucky roll) |
| W1-L3 Hard | 0.65 to 0.59 | 48 (49) | 93 / 81 | 49, 100 / 96 |
| W1-L5 Normal | 0.70 to 0.74 | 65 (63) | 99 / 91 | 64, 100 / 97 |
| W2-L1 Hard | 0.50 to 0.45 | 48 (48) | 96 / 91 | 52, 100 / 96 |
| W2-L2 Hard | 0.35 to 0.39 | 49 (48) | 100 / 85 | 53, 100 / 84 |
| W2-L3 Normal | 0.50 to 0.57 | 61 (62) | 99 / 89 | 60, 100 / 96 |
| W2-L5 Hard | 0.30 to 0.33 | 49 (47) | 98 / 75 | 53, 100 / 77 |

Slopes run about 3 to 4 points of random plans win per 0.01 of health (W2-L5 Hard about 6). Use 0.01 steps when tuning.

## Full Lab run after S-52 (December 2, 2026, Opus; Test 31)

Synced code 2c2f9bc, Plays like Mr. Scott, target reader per difficulty. Random plans win now uses 200 word rolls. Seed 101 matches the Test 30 prediction in every cell.

| Cell | Target | Seed 101 | Seed 202 | Average | Lab W / A |
|---|---|---|---|---|---|
| W1-L1 Easy | 95 | 95 | 96 | 95.5 | 100W / 100A |
| W1-L1 Normal | 65 | 56 | 59 | 57.5 | 100W / 100A |
| W1-L1 Hard | 50 | 39 | 46 | 42.5 | 100W / 100A |
| W1-L1 Expert | 27 | 31 | 28 | 29.5 | 100W / 100A |
| W1-L2 Easy | 95 | 96 | 96 | 96 | 100W / 100A |
| W1-L2 Normal | 65 | 51 | 49 | 50 | 100W / 100A |
| W1-L2 Hard | 50 | 50 | 47 | 48.5 | 100W / 100A |
| W1-L2 Expert | 27 | 28 | 27 | 27.5 | 100W / 100A |
| W1-L3 Easy | 94 | 92 | 96 | 94 | 100W / 100A |
| W1-L3 Normal | 64 | 75 | 74 | 74.5 | 100W / 97A |
| W1-L3 Hard | 49 | 32 | 31 | 31.5 | 100W / 83A |
| W1-L3 Expert | 27 | 28 | 24 | 26 | 100W / 85A |
| W1-L4 Easy | 94 | 96 | 93 | 94.5 | 100W / 91A |
| W1-L4 Normal | 64 | 66 | 74 | 70 | 100W / 87A |
| W1-L4 Hard | 49 | 38 | 49 | 43.5 | 80W / 75A |
| W1-L4 Expert | 27 | 27 | 23 | 25 | 100W / 89A |
| W1-L5 Easy | 93 | 95 | 94 | 94.5 | 100W / 100A |
| W1-L5 Normal | 63 | 73 | 73 | 73 | 100W / 99A |
| W1-L5 Hard | 49 | 54 | 55 | 54.5 | 100W / 89A |
| W1-L5 Expert | 26 | 29 | 25 | 27 | 90W / 72A |
| W2-L1 Easy | 93 | 92 | 90 | 91 | 100W / 82A |
| W2-L1 Normal | 63 | 65 | 74 | 69.5 | 100W / 100A |
| W2-L1 Hard | 48 | 34 | 30 | 32 | 90W / 81A |
| W2-L1 Expert | 26 | 27 | 23 | 25 | 100W / 81A |
| W2-L2 Easy | 93 | 90 | 92 | 91 | 100W / 100A |
| W2-L2 Normal | 63 | 73 | 66 | 69.5 | 100W / 99A |
| W2-L2 Hard | 48 | 63 | 65 | 64 | 100W / 90A |
| W2-L2 Expert | 26 | 31 | 32 | 31.5 | 100W / 85A |
| W2-L3 Easy | 92 | 82 | 88 | 85 | 100W / 97A |
| W2-L3 Normal | 62 | 79 | 80 | 79.5 | 100W / 100A |
| W2-L3 Hard | 47 | 38 | 41 | 39.5 | 100W / 64A |
| W2-L3 Expert | 26 | 28 | 28 | 28 | 100W / 81A |
| W2-L4 Easy | 92 | 92 | 89 | 90.5 | 100W / 89A |
| W2-L4 Normal | 62 | 53 | 58 | 55.5 | 100W / 73A |
| W2-L4 Hard | 47 | 52 | 53 | 52.5 | 100W / 96A |
| W2-L4 Expert | 26 | 28 | 18 | 23 | 100W / 89A |
| W2-L5 Easy | 92 | 90 | 91 | 90.5 | 100W / 99A |
| W2-L5 Normal | 62 | 56 | 53 | 54.5 | 100W / 97A |
| W2-L5 Hard | 47 | 65 | 62 | 63.5 | 100W / 77A |
| W2-L5 Expert | 26 | 29 | 30 | 29.5 | 100W / 81A |
| W3-L1 Easy | 91 | 90 | 94 | 92 | 100W / 100A |
| W3-L1 Normal | 61 | 57 | 70 | 63.5 | 100W / 99A |
| W3-L1 Hard | 46 | 47 | 36 | 41.5 | 100W / 100A |
| W3-L1 Expert | 25 | 23 | 28 | 25.5 | 100W / 95A |
| W3-L2 Easy | 91 | 97 | 98 | 97.5 | 100W / 96A |
| W3-L2 Normal | 61 | 63 | 67 | 65 | 100W / 100A |
| W3-L2 Hard | 46 | 43 | 50 | 46.5 | 90W / 82A |
| W3-L2 Expert | 25 | 19 | 18 | 18.5 | 100W / 78A |

Retune list (10+ points off, average of both seeds): W1-L2 Normal (50, target 65), W1-L3 Hard (31.5, 49), W2-L1 Hard (32, 48) are too hard; W1-L3 Normal (74.5, 64), W1-L5 Normal (73, 63), W2-L2 Hard (64, 48), W2-L3 Normal (79.5, 62), W2-L5 Hard (63.5, 47) are too easy.

## Lab fix: random plans on their own word rolls (December 2, 2026, Opus; prompt S-52, Test 30)

After S-52, "random plans win" counts each of the 200 random plans on its own word roll. Best plan and Anchor do not change. Expect the numbers below for Lab seed 101. A single Lab run is now enough to judge random plans win (a few points of noise); the 8-roll rule (wave rule 7) is still needed for best plan and Anchor.

| Cell | Target | Now (shared roll) | After S-52 | Lab W / A (both) |
|---|---|---|---|---|
| W1-L1 Easy | 95 | 92 | 95 | 100W / 100A |
| W1-L1 Normal | 65 | 57 | 56 | 100W / 100A |
| W1-L1 Hard | 50 | 47 | 39 | 100W / 100A |
| W1-L1 Expert | 27 | 25 | 31 | 100W / 100A |
| W1-L2 Easy | 95 | 97 | 96 | 100W / 100A |
| W1-L2 Normal | 65 | 62 | 51 | 100W / 100A |
| W1-L2 Hard | 50 | 51 | 50 | 100W / 100A |
| W1-L2 Expert | 27 | 27 | 28 | 100W / 100A |
| W1-L3 Easy | 94 | 91 | 92 | 100W / 100A |
| W1-L3 Normal | 64 | 73 | 75 | 100W / 97A |
| W1-L3 Hard | 49 | 49 | 32 | 100W / 83A |
| W1-L3 Expert | 27 | 30 | 28 | 100W / 85A |
| W1-L4 Easy | 94 | 98 | 96 | 100W / 91A |
| W1-L4 Normal | 64 | 61 | 66 | 100W / 87A |
| W1-L4 Hard | 49 | 68 | 38 | 80W / 75A |
| W1-L4 Expert | 27 | 32 | 27 | 100W / 89A |
| W1-L5 Easy | 93 | 98 | 95 | 100W / 100A |
| W1-L5 Normal | 63 | 73 | 73 | 100W / 99A |
| W1-L5 Hard | 49 | 49 | 54 | 100W / 89A |
| W1-L5 Expert | 26 | 37 | 29 | 90W / 72A |
| W2-L1 Easy | 93 | 94 | 92 | 100W / 82A |
| W2-L1 Normal | 63 | 74 | 65 | 100W / 100A |
| W2-L1 Hard | 48 | 53 | 34 | 90W / 81A |
| W2-L1 Expert | 26 | 28 | 27 | 100W / 81A |
| W2-L2 Easy | 93 | 94 | 90 | 100W / 100A |
| W2-L2 Normal | 63 | 62 | 73 | 100W / 99A |
| W2-L2 Hard | 48 | 52 | 63 | 100W / 90A |
| W2-L2 Expert | 26 | 32 | 31 | 100W / 85A |
| W2-L3 Easy | 92 | 87 | 82 | 100W / 97A |
| W2-L3 Normal | 62 | 68 | 79 | 100W / 100A |
| W2-L3 Hard | 47 | 28 | 38 | 100W / 64A |
| W2-L3 Expert | 26 | 27 | 28 | 100W / 81A |
| W2-L4 Easy | 92 | 93 | 92 | 100W / 89A |
| W2-L4 Normal | 62 | 73 | 53 | 100W / 73A |
| W2-L4 Hard | 47 | 56 | 52 | 100W / 96A |
| W2-L4 Expert | 26 | 31 | 28 | 100W / 89A |
| W2-L5 Easy | 92 | 93 | 90 | 100W / 99A |
| W2-L5 Normal | 62 | 47 | 56 | 100W / 97A |
| W2-L5 Hard | 47 | 56 | 65 | 100W / 77A |
| W2-L5 Expert | 26 | 31 | 29 | 100W / 81A |
| W3-L1 Easy | 91 | 88 | 90 | 100W / 100A |
| W3-L1 Normal | 61 | 59 | 57 | 100W / 99A |
| W3-L1 Hard | 46 | 37 | 47 | 100W / 100A |
| W3-L1 Expert | 25 | 21 | 23 | 100W / 95A |
| W3-L2 Easy | 91 | 96 | 97 | 100W / 96A |
| W3-L2 Normal | 61 | 60 | 63 | 100W / 100A |
| W3-L2 Hard | 46 | 54 | 43 | 90W / 82A |
| W3-L2 Expert | 25 | 22 | 19 | 100W / 78A |

Cells now clearly off the random-plans target (more than about 8 points): Hard W1-L1, W1-L3, W1-L4, W2-L1, W2-L3 too hard; Hard W2-L2, W2-L5 too easy; Normal W1-L2 too hard; Normal W2-L2, W2-L3, W2-L4 off. Retune after a full Lab run on the synced S-52 code.

## Expert batch result (December 2, 2026)

S-50 and S-51 passed (Studio d4e3c23). Mr. Scott's Lab, seed 101, W1-L5 Expert: random 37%, 90%W / 72%A [Y][R], exactly as predicted; seed 101 is a lucky roll there (8 rolls: 25%, 98W / 81A). Ignore its "Needs wave redesign" note. Claude ran World 2 Expert on the synced code, seed 101: W2-L1 28% 100W/81A, W2-L2 32% 100W/85A, W2-L3 27% 100W/81A, W2-L4 31% 100W/89A, W2-L5 31% 100W/81A, all as predicted.

## Wave design rules (Claude, Dec 2, from the wave redesign)

Use these for every new level so it starts close to target. Then check it on the robot (tools/studio-tests: diag2.ts over 8 rolls, diag3.ts or diag5.ts to see where plans lose) before writing the prompt.

1. Look at where plans lose before touching health. If random plans lose in Waves 1 and 2, the level is decided by reading luck (Hard) or by an opening no plan can hold (Expert); health cannot fix that.
2. Hard openings must hold without a Mega Forge. About 1 roll in 6 at 80% gets 8 clean reads before Wave 1 (+115 crystals). Waves 1 and 2 must be beatable on about 120 crystals of reading plus startCrystals.
3. The plan should decide in the late waves. Ramp smoothly through Wave 4, put weight in Waves 5 and 6, and close with a tight rush of the level's signature creature (Splitter rush on W1-L4, Bramble Stalker rush on W1-L2: 5 to 6 creatures, gap 1.0 to 1.2, delay 20).
4. No fast creatures early. Cinder Imps (or any creature as fast as about 2.7) in Wave 1 leak before any plan can build, which costs every plan Anchor alike. Keep Wave 1 fast packs to 4 or 5, delayed to about 10 seconds, or leave them out.
5. Expert (100% reader) has no reading luck, so health alone often works. Its window is narrow: check 0.01 to 0.02 steps.
6. When one difficulty needs different waves, give that difficulty its own list (wavesByDifficulty) and leave the others alone. Use only creatures already in the main waves. For a Wave 1 fix, use the main waves with only Wave 1 replaced.
7. Judge by 8 rolls; give Mr. Scott the seed 101 numbers as the Done when check, and say when seed 101 is a lucky or unlucky roll.
8. Tries to win is the main target. A good plan must still win (Hard and Expert 90%). Anchor is the second check.

## Expert batch: W1-L5, W2-L1 to W2-L5, W3-L1 (December 2, 2026, Opus; prompts S-50 and S-51)

S-49 passed: Mr. Scott's Lab, seed 101, W1-L3 Expert 100%W / 85%A, random 30%, as predicted.

| Expert cell, 8 rolls | Change | Random plans win (target) | Lab W / A (target A) | Seed 101 |
|---|---|---|---|---|
| W1-L5 | 0.55 to 0.56 | 25% (26) | 98W / 81A (80) | 37%, 90W / 72A |
| W2-L1 | 0.55 to 0.57 | 25% (26) | 100W / 92A (84.5) | 28%, 100W / 81A |
| W2-L2 | 0.50 to 0.53, Wave 1 with no imps | 27% (26) | 98W / 74A (83) | 32%, 100W / 85A |
| W2-L3 | 0.55 to 0.56, Wave 1 imps 5 at delay 10 | 29% (26) | 99W / 79A (81.5) | 27%, 100W / 81A |
| W2-L4 | 0.40 to 0.39, Wave 1 imps 5 at delay 10 | 25% (26) | 100W / 83A (80) | 31%, 100W / 89A |
| W2-L5 | 0.35 to 0.39, lighter Wave 1 | 28% (26) | 99W / 85A (78.5) | 31%, 100W / 81A |
| W3-L1 | none | 23 to 25% (25) | 100W / 96A (83) | moved to the hero power item |

Health alone, 4 rolls, before the Wave 1 fix: W2-L2 0.45 any 46 / 83A, 0.50 any 29 / 68A, 0.55 any 11 / 44A; W2-L3 0.50 any 37 / 81A, 0.55 any 26 / 52A; W2-L4 0.35 any 31 / 76A, 0.40 any 24 / 61A; W2-L5 best plan won only 80% at every health (one roll lost all 20 Anchor in Wave 1). Most Anchor loss was Wave 1 Cinder Imps.

## W1-L3 Expert (December 2, 2026, Opus; prompt S-49)

S-48 passed: Mr. Scott's Lab, seed 101, W1-L2 Hard 100%W / 100%A, random 51%, exactly as predicted; other rows unchanged.

W1-L3 Expert needs no new waves. Expert reads every word right, so there is no reading-luck swing; health alone works, but the window is narrow (a cliff past 0.74).

| W1-L3 Expert, 8 rolls | Random plans win (target 27) | Best plan wins | Lab Anchor (target 83) |
|---|---|---|---|
| 0.70 (now) | 32% (27 to 40) | 100% | 90% |
| 0.72 (S-49) | 25% (21 to 31) | 100% | 86% |
| 0.73 | 20% | 99% | 81% |
| 0.74 | 19% | 96% | 78% |
| 0.76 | 14% | 99% | 77% |
| 0.82 | 7% | 90% | 60% |

Seed 101 at 0.72: random 30%, 100%W / 85%A.

## Wave redesign, W1-L2 Hard (December 2, 2026, Opus; prompt S-48)

Same cause as W1-L4: random plans lost in Waves 2 and 3 on unlucky reading rolls. Seed 101 is unlucky here (income before Wave 1: 109). New Hard list: lighter Waves 1 to 3, heavier Waves 4 to 6, a Bramble Stalker rush closing Waves 5 and 6. Random plans now mostly lose in Wave 5.

| W1-L2 Hard, 8 rolls | Random plans win (target 50) | Best plan wins | Lab Anchor (target 90.5) | Seed 101 |
|---|---|---|---|---|
| Now (0.60) | 60% (rolls 28 to 94) | 100% | 91% | 28%, 100W/100A |
| New list 0.60 | 60% | 100% | 93% | |
| New list 0.63 (S-48) | 51% (rolls 25 to 82) | 100% | 97% | 51%, 100W/100A |
| New list 0.66 | 44% | 100% | 94% | |
| New list 0.72 | 33% | 95% | 90% | |

Other readers at 0.63 (4 rolls): 60% reader random 11% (was 20), best plan still 100% wins; 100% reader random 91% (was 98).

## W1-L4 Hard result after S-46 and S-47 (December 2, 2026)

Mr. Scott's Lab, seed 101: Hard 80%W / 75%A [R], random 68% [Y], exactly as predicted; Easy, Normal, Expert unchanged. Synced code (e9a3378), 8 rolls: random 49%, best plan 98% wins, Lab 91W/78A. Passed. The Lab's suggestion (0.59) comes from the lucky seed 101 roll; ignore it.

## Wave redesign, W1-L4 Hard (December 2, 2026, Opus; prompts S-46 and S-47)

Raw data: docs/balance-sweeps/2026-12-02-wave-redesign-w1l4-hard.txt. Tools: tools/studio-tests/diag2.ts, diag3.ts, runv.py.

Why balance alone failed: the Mega Forge (8 clean reads in a row, +115) lands before Wave 1 on about 1 roll in 6 for an 80% reader. Income before Wave 1 is about 120 without it and 280 with it. The Lab gives all 200 random plans one shared word roll, so "random plans win" swung from 11% to 91% between rolls. Without the Mega Forge most plans fell in Wave 2 however they were built. Lab seed 101 (Mr. Scott's Lab) is a lucky roll.

Fix: Hard gets its own wave list. Light Waves 1 and 2, smooth ramp, heavy Wave 5, and a 6-Splitter rush closing the Final Wave. countScale removed (counts are written in), balance 0.66.

| W1-L4 Hard, 8 rolls | Random plans win (target 49) | Best plan wins | Lab Anchor (target 87.5) |
|---|---|---|---|
| Now (0.60, countScale 0.77) | 58% (rolls 11 to 91) | 91% | 66% |
| New list, 0.64 | 55% | 96% | 82% |
| New list, 0.66 (S-47) | 50% | 91% (7 of 8 rolls 100%) | 78% |
| New list, 0.68 | 42% | 95% | 82% |

Seed 101 at 0.66 should read: random plans win 68%, best plan 80% wins / 75% Anchor.

Same waves for every difficulty would make W1-L4 Expert far too easy (random plans win 49%, target 27%), so the list is Hard only (S-46 adds wavesByDifficulty).

Lesson for the rest of the redesign: check each new list over 8 rolls and look at where random plans lose. A cell whose losses all happen in Waves 1 and 2 is decided by reading luck, not by the plan.

## Full Lab run after S-43, and W1-L4 Hard tries (December 2, 2026)

Full run and W1-L4 reruns saved in `docs/balance-sweeps/2026-12-02-full-run-after-S-43.md`. Start the wave redesign from that file.

- S-43 passed: W2-L4 Normal at 0.51 gives best plan 100% wins / 91% Anchor (G), random plans win 73% (Y).
- countScale cells: W2-L5 Normal and W3-L2 Normal are fine (no red). W1-L4 Hard could not be tuned by balance:

| W1-L4 Hard | Best plan Anchor (target 87.5) | Random plans win (target 49) |
|---|---|---|
| 0.63 | 74% R | 45% G |
| 0.57 (S-44) | 83% G | 71% R |
| 0.60 (S-45) | 64% R, 80% wins | 58% G |

Mr. Scott's decision (Dec 2): W1-L4 Hard stays at 0.60 until the wave redesign.

Wave redesign list: Hard W1-L4 (Rift Splitter), W1-L2 (Bramble Stalker); Expert W1-L3, W1-L5, W2-L1, W2-L2, W2-L3, W2-L4, W2-L5, W3-L1.

## W2-L4 Normal recheck after S-42 (December 2, 2026, Test 29)

Eight rolls, random plans that win: 0.49 = 69%, 0.50 = 66%, 0.51 = 63% (target 62%). Best plan wins every roll at 0.51. Set by S-43.

## S-40 and S-41 check (December 2, 2026, Test 28)

| Cell | Predicted | Studio 23b671f | With bot fix (test copy) |
|---|---|---|---|
| W1-L4 Hard | 45 / 90 / 74 | 52 / 100 / 83 | 45 / 90 / 74 |
| W1-L5 Hard | 49 / 100 / 89 | 49 / 100 / 89 | not affected |
| W2-L4 Normal | 78 / 100 / 95 | 75 / 100 / 81 | 79 / 90 / 73 |
| W2-L5 Normal | 47 / 100 / 97 | 51 / 100 / 91 | 47 / 100 / 97 |
| W3-L1 Normal | 59 / 100 / 99 | 59 / 100 / 99 | not affected |
| W3-L2 Normal | 65 / 100 / 100 | 69 / 100 / 100 | 60 / 100 / 100 |

Columns: random plans that win / best plan wins / Anchor left, percent, seed 101.

Keep the S-41 numbers. Recheck W2-L4 Normal after S-42.

## Six cells, eight rolls, wave check (December 2, 2026, Opus; prompts S-40 and S-41)

Raw data: docs/balance-sweeps/2026-12-02-wave-check.txt. Tool: tools/studio-tests/wavevar.ts.

Health alone could not fix W1-L4 Hard, W2-L4 Normal, W2-L5 Normal or W3-L2 Normal. Fewer, tougher creatures (counts x0.77, health raised) separates planned builds from careless ones. New setting countScale (S-40), numbers in S-41:

| Cell | New | Random plans that win, 8 rolls (was) | Target |
|---|---|---|---|
| W1-L4 Hard | 0.63, countScale 0.77 | 51% (71%) | 49% |
| W1-L5 Hard | 0.48 | 51% (40%) | 49% |
| W2-L4 Normal | 0.49, countScale 0.77 | 67% (83%, 4 rolls) | 62% |
| W2-L5 Normal | 0.56, countScale 0.77 | 58% (78%, 4 rolls) | 62% |
| W3-L1 Normal | 0.44 | 59% (50%) | 61% |
| W3-L2 Normal | 0.45, countScale 0.77 | 60% (87%, 4 rolls) | 61% |

Mr. Scott's World 1 build-only line still wins W1-L4 Hard for a fluent reader (his Dec 1 call: World 1 Hard is a warm-up).

## Sweep and calibration, Nov 30 (Claude; prompts S-27 and S-28)

### Calibrating "any plan wins" from Mr. Scott's games

| Cell | Mr. Scott | Lab random plans that win |
|---|---|---|
| W1-L4 Hard (0.44) | won first try, 19/20 | about 96% |
| W2-L5 Expert (0.25) | won first try, 20/20 | 79% |
| W3-L2 Expert (0.43) | 10 to 12 tries | 22% |
| W3-L1 Hard (0.49) | about 7 losses, no win | 0% |

The Lab's random plans are stronger than a first try, so the S-26 guesses (Hard 30 to 15%, Expert 10 to 2%) were far too low. A curve through these points (tries about (1 / any)^1.6) turns his tries table into: Easy 1 to 2 tries = 95 to 80%, Normal 2 to 3 = 65 to 50%, Hard 3 to 5 = 50 to 36%, Expert 8 to 12 = 27 to 21%. Built on four games, so recheck as he plays more.

Decision (Claude, balance call): tries to win is the main target. The Anchor ramp stays as a second check. When both cannot be met, a good plan must still win (Easy and Normal 100%, Hard and Expert 90%), and the any-plan target decides.

### How the numbers were picked

tools/studio-tests/balance_sweep.ts ran the Studio Lab's own bot (Plays like Mr. Scott, Lab seed 101) on every graded cell at 13 balance values, then 5 values around the best one with two seeds (101 and 202). Raw data: docs/balance-sweeps/2026-11-30-*.jsonl; picker: tools/studio-tests/balance_choose.py. The bot at seed 101 reproduced the pasted S-26 numbers exactly (W1-L4 Expert 100%W / 100%A, any 98%).

Findings:
- The old cuts (0.25 in World 2, 0.40 in World 1) were set for the weaker pre-S-23 robot; with the new robot most plans win. Most levels need more health.
- W1-L1 and W1-L2 Easy were too hard for a 40% reader (only half of plans won); they get less health.
- W3-L1 Hard falls off a cliff between 0.43 and 0.49 (all plans win to none). 0.30 matches his 7 losses.
- Results swing a lot between nearby values and seeds (W1-L4 Hard, W2-L4 Normal, W3-L2 Normal). Where a cell sat on a cliff Claude picked the easier side.
- W3-L2 Expert stays 0.43 (his Expert reference).

Expected at the S-27 numbers (seed 101; t = new any-plan target):

| Level | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| W1-L1 | 0.7 → 100%W/100%A, any 92% (t 95) | 1.0 → 100%W/100%A, any 57% (t 65) | 0.8 → 100%W/100%A, any 47% (t 50) | 1.05 → 100%W/100%A, any 25% (t 27) |
| W1-L2 | 0.6 → 100%W/100%A, any 97% (t 95) | 0.95 → 100%W/100%A, any 62% (t 65) | 0.6 → 100%W/100%A, any 28% (t 50) | 0.9 → 100%W/100%A, any 27% (t 27) |
| W1-L3 | 0.5 → 100%W/100%A, any 91% (t 94) | 0.75 → 100%W/97%A, any 73% (t 64) | 0.65 → 100%W/83%A, any 49% (t 49) | 0.7 → 100%W/82%A, any 36% (t 27) |
| W1-L4 | 0.55 → 100%W/91%A, any 98% (t 94) | 0.75 → 100%W/87%A, any 61% (t 64) | 0.5 → 100%W/86%A, any 96% (t 49) | 0.65 → 100%W/89%A, any 32% (t 27) |
| W1-L5 | 0.6 → 100%W/100%A, any 98% (t 93) | 0.7 → 100%W/99%A, any 73% (t 63) | 0.5 → 100%W/76%A, any 37% (t 49) | 0.55 → 90%W/74%A, any 41% (t 26) |
| W2-L1 | 0.5 → 100%W/82%A, any 94% (t 93) | 0.6 → 100%W/100%A, any 74% (t 63) | 0.5 → 90%W/81%A, any 53% (t 48) | 0.55 → 100%W/96%A, any 37% (t 26) |
| W2-L2 | 0.2 → 100%W/100%A, any 94% (t 93) | 0.45 → 100%W/99%A, any 62% (t 63) | 0.35 → 100%W/90%A, any 52% (t 48) | 0.5 → 100%W/70%A, any 31% (t 26) |
| W2-L3 | 0.45 → 100%W/97%A, any 87% (t 92) | 0.5 → 100%W/100%A, any 68% (t 62) | 0.45 → 100%W/64%A, any 28% (t 47) | 0.55 → 100%W/65%A, any 25% (t 26) |
| W2-L4 | 0.35 → 100%W/89%A, any 93% (t 92) | 0.37 → (2 seeds only) | 0.3 → 100%W/96%A, any 56% (t 47) | 0.4 → 100%W/69%A, any 25% (t 26) |
| W2-L5 | 0.4 → 100%W/99%A, any 93% (t 92) | 0.45 → 100%W/96%A, any 73% (t 62) | 0.3 → 100%W/77%A, any 56% (t 47) | 0.35 → 80%W/68%A, any 34% (t 26) |
| W3-L1 | 0.35 → 100%W/100%A, any 88% (t 91) | 0.48 → 100%W/96%A, any 48% (t 61) | 0.3 → 100%W/100%A, any 37% (t 46) | 0.4 → 100%W/95%A, any 21% (t 25) |
| W3-L2 | 0.2 → 100%W/96%A, any 96% (t 91) | 0.35 → 100%W/84%A, any 91% (t 61) | 0.3 → 90%W/82%A, any 54% (t 46) | 0.43 → 100%W/78%A, any 22% (t 25) |

## Mr. Scott's wins (screenshots for the Lab robot)

### W1-L4 Sunless Ruins, Hard (after S-41: 0.63, countScale 0.77), Dec 2

Game 1, Fluent every round, tower spam (Golem at the first bend, about 20 Ember Cannons and 17 Archers, no upgrades): won, Anchor 19/20, needed Rally in the Final Wave. On Nov 30 the same build won 20/20 with no powers.

Game 2, Fluent and Steady alternating (stand-in for the 80% reader): lost the first try (Golem not set up first), won the second, Anchor 16/20, used Rally.

Claude's read: the change works. Spam still wins for a fluent reader (his World 1 warm-up call) but now needs a power, and the 80% reader needs the right opening. Two tries is a little under the Hard target of 3 to 5, but he knows this map well. Keep S-41.

### W3-L2 Stonewatch Pass, Normal (after S-41: 0.45, countScale 0.77), Dec 2

Game 1, his best plan (kill box at the bends: Rails, Teslas, Embers, Frost, Gravity Snare), Steady until the locks stalled around Wave 10, then Fluent: won, Anchor 20/20, no powers, 953 crystals left.

Game 2, looser layout (about 14 towers, Golem and Gravity Snare in the middle bend), 3 rounds Steady then Fluent: won, Anchor 20/20, used Rally once.

Claude's read: easy for him, but both games ran mostly on Fluent income, and Normal is tuned for a 60% reader. Not enough to change S-41. If he tests again: Steady every round through Wave 7, then Fluent to close the locks. A third easy 20/20 that way raises W3-L2 Normal to 0.48.

### W3-L1 Dawnbreak Terrace, Hard (balance 0.30, after S-27), Nov 30: won with a mass build, Anchor 7/20

Every tower at level 1: about 20 Ember Cannons and 18 Rail Turrets along the whole trail, one Gravity Snare, one Spike Pit by the Anchor. Used Rally twice. 602 crystals unspent in the Bonus Surge. His first try after S-27 (he had already lost this map 7 times before S-27, so he knew it).

Second game, his normal way: about 12 upgraded towers (Rails and Embers near the Rift, a Frost Totem, two Archers at the bend). Won with Anchor 5/20, used Freeze. 663 crystals unspent.

Claude's read: after S-27 this level is winnable on Hard (it was 7 losses before). Mass building does not break it: the win was tight and needed hero powers, which is how Hard should feel. A first-try win sits under the Hard target of 3 to 5 tries, but he already knew the map and the Gale Wraith counters, and the win was close; a new student should take more tries. Leave 0.30. So the mass-build problem is W1-L4 Hard (and maybe other early levels), not every level. The 602 unspent crystals show crystals still pile up late in a level.

### W1-L4 Sunless Ruins, Hard (balance 0.50, after S-27), Nov 30: flawless win, Anchor 20/20, no hero powers

Build at the end: Golem at the first bend, about 9 Ember Cannons in a block around the Rift and the first bend, about 11 Archers lining the middle and last stretch. All hero powers charged and unused. 305 crystals in the Bonus Surge.

Second win the same night: no Golem, every tower left at level 1 (no upgrades), about 25 Ember Cannons and 14 Archers plus one Spike Pit by the Anchor. Anchor 20/20, no hero powers, 295 crystals left.

Claude's read: still too easy on Hard, as the four-roll check said (any plan wins about 78%, target 49). Health alone could not fix this cell without the robot's good plans starting to lose, so it needs a wave change, not a balance number. The second win points at the real cause: crystals buy so many cheap towers that upgrades and tower choice do not matter. Mass building beats health changes. Options for Mr. Scott: a tower limit per level, or each extra tower of the same kind costing more. Queue for the next balance prompt (Opus).

### W1-L2 Bramble Crossing, Expert (balance 0.90), Nov 30: won without the Golem, Anchor 3/20

Build at the end: about 14 Archer Towers and 16 Ember Cannons packed along the whole trail from the Rift to the bridge, no Golem, no Spike Pit, no Frost. All three hero powers used (Rally, Meteor and Freeze all recharging at the end). Went into the Bonus Surge with 160 crystals.

Claude's read: this is the Expert feel Mr. Scott asked for. A second plan wins, but only barely, and only with every hero power used. With the Golem it is easy (his words). Keep 0.90. The robot should learn "tower wall along the whole first half" as a plan type.

### W3-L1 Dawnbreak Terrace, Hard, Nov 29: lost (in Wave 2)

End of Wave 1: Anchor 13/20 (7 lost), 60 crystals. Build: Rail Turret beside the Rift (upgraded), Archer Tower at the middle bend.

Second try: Rail Turret moved further down the first stretch, Archer inside the bend covering two passes. End of Wave 1: Anchor 16/20 (4 lost), 78 crystals. Lost in Wave 2 again.

Third try: Archer moved back inside the bend (covers more of the trail). Anchor 20/20 through Wave 3, 18/20 after Waves 4 and 5, lost in the Final Wave. Build: Rail Turret on the first stretch, second Rail at the top of the bend (Wave 2), Archers by the Anchor (two by Wave 3, a third at the far bend by Wave 4), third and fourth Rails near the Rift (Wave 4), Tesla Spire and Gravity Snare at the inner bend (Wave 5), fifth Rail at the far bend before the Final Wave with 393 crystals. Used Rally once before the Final Wave.

Read after try 3: with a Rail-heavy layout the wall moves from Wave 1 to the Final Wave. Waves 1 to 5 can be held almost clean; the Final Wave (18 Gale Wraiths, 13 Shieldbearers, 8 Weavers, 16 Shriekers, 6 Brutes, 7 Splitters, 26 Cinder Imps) is a big jump from Wave 6. Three losses so far fits the Hard tries-to-win target (3 to 5), so the fix is a gentler Final Wave on Hard (and a softer Wave 1 for students who open with Archers), with the rest of the level kept.

Tries 4 to 7 (Nov 29): about four more tries, no win. Seven losses in all, past the Hard target of 3 to 5 tries, from the player the Lab robot is modeled on. Verdict: W3-L1 Hard is not winnable as it stands for a strong player; the Final Wave is the main wall.

Claude's read: Wave 1 opens with 6 Gale Wraiths. They are fast (1.57), cost 2 Anchor each, shrug off a quarter of arrow damage and half of Tesla damage, so an Archer opening leaks them. The Lab agrees (Hard 50%W / 38%A, most leaked Gale Wraith; ramp target 89). Verdict: W3-L1 Hard is too hard, and the wall is Wave 1. The rebalance after S-26 fixes it, starting with fewer or slower Gale Wraiths in Wave 1 on Hard so a student has time to learn the counter.

### W1-L4 Sunless Ruins (map identified from screenshots), Hard, Nov 29: win with Anchor 19/20

Fluent between waves, building during waves. Lost 1 Anchor in Wave 1, then nothing. Hero powers charged and never used. Went into the Bonus Surge with 418 crystals.

Build by wave (end-of-wave screenshots):
- Wave 1: Stone Golem and Spike Pit together on the trail at the first bend; Ember Cannon on the stone circle beside them.
- Wave 2: Archer Tower beside the Rift, upgraded to Volley Tower.
- Wave 3: second Archer below it along the first stretch; second Ember on the far side of the Rift.
- Wave 4: third Archer, continuing the line down the first stretch.
- Final Wave: third Ember at the bottom of the Archer line, beside the Golem.
- Bonus: fourth Archer in the line.

Strategy for the robot: same kill box idea. Everything sits along the first quarter of the trail, from the Rift down to the first bend, with the Golem and Spike Pit holding creatures where every tower reaches. The back half of the map is never used.

Claude's read: the ramp target for W1-L4 Hard is 87.5% Anchor; he got 95% (19/20), and the Lab got 93%. Both say a little too easy (yellow). Two wins in a row without hero powers is a pattern: the powers are not needed on these levels.

### W2-L5 The Furnace Core, Expert, Nov 29: flawless win (Anchor 20/20)

Played with Fluent between waves, building during waves. No creature crossed the first bridge or reached the Golem. Hero powers were charged from Wave 2 on and never used.

Build by wave (from his screenshots):
- Wave 1: Tesla Spire on the pad beside the Rift (already level 3), Rail Turret on the first pad past the bridge.
- Wave 2: Tesla to Storm Conduit. Ember Cannon on the pad at the Rift.
- Wave 3: Stone Golem on the trail beside the Rail.
- Wave 4: second Tesla (Storm Conduit) and second Rail on the pads right after the Rail, where the trail starts to wind.
- Wave 5: Ember Cannon to Inferno Mortar; second Ember beside the first Rail.
- Final Wave: third Tesla behind the cluster, going to a specialty.

Strategy for the robot: a kill box at the mouth of the bridge. Every defender sits around the first 15% of the trail; the rest of the map is never used. Teslas (chain hits) plus Rails at the choke, the Golem holding them there, Ember behind.

Claude's read: the Lab's best plan on this cell is 100%W / 92%A, and the ramp target is 78.5, so the Lab already calls W2-L5 Expert too easy. A no-loss win without hero powers confirms it. The rebalance after S-26 should fix it. The bridge kill box is the same pattern his son used, so the robot must try it on every level (S-23 opening template 3c covers the first 45% of the trail; check after S-26 that it finds this build).

## Losing is part of the fun (Mr. Scott, November 29, 2026)

Winning every time is boring; losing, then figuring out how to win, is the fun part. The ramp below grades the robot's best plans (a student who has figured the level out). Add a second measure: the share of all plans the robot tried that won, as a stand-in for a student's first try. Proposed tries until a first win: Easy 1 to 2, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12 (W3-L2 Expert took Mr. Scott 10 to 12). Exact "any plan wins" targets get set from W3-L2 Expert once the Lab reports it (bot.ts already counts totalWins over allEvaluated; Copy results does not show it). Tries table OK'd by Mr. Scott. Measurement call (Claude, S-26): "any plan wins" uses the robot's 200 random plans per cell (bot.ts winRateRandom). The refined plans are tweaks of the best plans and would make first tries look too easy. S-26 grades it against the ranges below until W3-L2 Expert gives real numbers.

Feel per difficulty (Mr. Scott): Easy, just about any plan works if you play; Normal, a little strategy; Hard, a good strategy but a little forgiving; Expert, bring your A game. Claude's numbers for the share of all robot plans that win: Easy 75 to 90%, Normal 40 to 60%, Hard 15 to 30%, Expert 2 to 10%. Early levels sit at the top of each range, World 8 at the bottom. The best plan must still win on every level, with its Anchor on the ramp below.

## Difficulty ramp (proposed by Claude, OK'd by Mr. Scott November 29, 2026; Lab prompt S-26)

40 levels (8 worlds, 5 levels each in the Studio). Target is the Lab robot's average Anchor left; the robot should still win 90 to 100% of games on every difficulty. Lower Anchor means harder.

- Sawtooth: each level in a world is a bit harder; each new world starts easier than the last world's Level 5 but harder than its Level 1.
- Easy: flat, 95% on every level (green 90 to 100).
- Normal: starts 95, minus 0.5 per level and 0.5 per world (World 8 Level 5: 89.5).
- Hard: starts 92, minus 1.5 per level and 1.5 per world (W8-L5: 75.5).
- Expert: starts 86, minus 1.5 per level and 1.5 per world, kept between 70 and 85 so every Expert level stays about as hard as W3-L2 (Mr. Scott's Expert decision). W1-L1: 85; W3-L2: 81.5, near today's 78; W8-L5: 70.
- Grades: green within 5 points of the level's target, yellow within 10, red beyond, or under 90% wins.

S-23 run graded against the ramp (tools/studio-tests/regrade_ramp.py):

```

W1-L1
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  95.0  [G] 
  Hard     90%W   85%A  target  92.0  [Y] too hard
  Expert  100%W   95%A  target  86.0  [Y] too easy

W1-L2
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W   93%A  target  94.5  [G] 
  Hard    100%W   96%A  target  90.5  [Y] too easy
  Expert  100%W   99%A  target  84.5  [R] too easy

W1-L3
  Easy    100%W   97%A  target  95.0  [G] 
  Normal  100%W  100%A  target  94.0  [Y] too easy
  Hard    100%W   99%A  target  89.0  [Y] too easy
  Expert  100%W   92%A  target  83.0  [Y] too easy

W1-L4
  Easy    100%W   96%A  target  95.0  [G] 
  Normal  100%W   93%A  target  93.5  [G] 
  Hard    100%W   93%A  target  87.5  [Y] too easy
  Expert  100%W  100%A  target  81.5  [R] too easy

W1-L5
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  93.0  [Y] too easy
  Hard    100%W   86%A  target  86.0  [G] 
  Expert  100%W   99%A  target  80.0  [R] too easy

W2-L1
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  94.5  [Y] too easy
  Hard    100%W   99%A  target  90.5  [Y] too easy
  Expert  100%W  100%A  target  84.5  [R] too easy

W2-L2
  Easy    100%W   96%A  target  95.0  [G] 
  Normal  100%W   99%A  target  94.0  [G] 
  Hard    100%W   99%A  target  89.0  [Y] too easy
  Expert  100%W   99%A  target  83.0  [R] too easy

W2-L3
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W   97%A  target  93.5  [G] 
  Hard    100%W  100%A  target  87.5  [R] too easy
  Expert  100%W   99%A  target  81.5  [R] too easy

W2-L4
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  93.0  [Y] too easy
  Hard    100%W   98%A  target  86.0  [R] too easy
  Expert  100%W   99%A  target  80.0  [R] too easy

W2-L5
  Easy    100%W   99%A  target  95.0  [G] 
  Normal  100%W  100%A  target  92.5  [Y] too easy
  Hard    100%W   99%A  target  84.5  [R] too easy
  Expert  100%W   92%A  target  78.5  [R] too easy

W3-L1
  Easy    100%W   98%A  target  95.0  [G] 
  Normal  100%W   99%A  target  94.0  [G] 
  Hard     50%W   38%A  target  89.0  [R] too hard (wins under 90%)
  Expert   80%W   56%A  target  83.0  [R] too hard (wins under 90%)

W3-L2
  Easy     50%W   50%A  target  95.0  [R] too hard (wins under 90%)
  Normal  100%W   90%A  target  93.5  [G] 
  Hard     50%W   36%A  target  87.5  [R] too hard (wins under 90%)
  Expert  100%W   78%A  target  81.5  [G] 
```
