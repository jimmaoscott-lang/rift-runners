# Balance Lab Results: Archive

Older runs, in their original order. Moved December 2, 2026.

<!-- Moved December 24, 2026 (office tidy): runs and notes older than the World 5, 6 and 7 results. -->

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

## Run after S-27 and S-28, and four-roll check (November 30, 2026)

Studio abb7e51. Claude's check of Mr. Scott's pasted run (below).

**Compared with the sweep:** 46 of 48 target cells match the prediction exactly. W2-L4 Normal had no full prediction. W2-L4 Expert was predicted 100%W / 69%A, any 25% and came in 90%W / 58%A, any 25%. All 48 any-plan grades match the S-28 formula.

**Any-plan grades, same new targets:** before S-27: 10 green, 3 yellow, 35 red (4 cells with wins under 90%). Now: 32 green, 8 yellow, 8 red (1 cell under 90%: W2-L5 Expert, 80%).

**Four-roll check:** the Lab always uses one random roll (seed 101). Claude reran the 16 off cells with seeds 101, 202, 303 and 404 (raw data: docs/balance-sweeps/2026-11-30-four-seed.jsonl). One cell can swing from 44% to 97% between rolls (W1-L4 Hard at 0.50). Green cells were not rerolled.

- More than 10 points off on the four-roll average: W1-L4 Hard (78, target 49), W1-L5 Hard (23, target 49), W2-L4 Normal (83, target 62), W2-L5 Normal (78, target 62), W3-L1 Normal (47, target 61), W3-L2 Normal (87, target 61).
- The other 10 flagged cells average within 10 points. No change needed before playtests.
- W2-L5 Expert at 0.35: good plans win 80, 100, 80, 60%. At 0.31: 100, 100, 100, 90%, any 50%.
- **Do not apply the Lab's two suggestions.** Full-size runs of W1-L4 Hard 0.59 give 80, 60, 90, 80% wins, and W2-L4 Normal 0.42 gives 80% wins on seed 101. The suggestion search uses 45 random plans and its own seeds; the table uses 200. Its estimates do not hold up.
- Health alone looks unable to fix W1-L4 Hard, W2-L4 Normal and W3-L2 Normal: good plans start losing before any-plan reaches target (or results turn unstable).
- Candidates for Opus: W1-L5 Hard 0.47 (any 39, wins 90 to 100%), W3-L1 Normal 0.45 (any 54, one roll 90% wins).

```
w1-l2 hard   0.57  t 49.6 | any avg   60 [43, 71, 70, 55] | wins [100, 100, 100, 100] | seed101 anchor 100
w1-l2 hard   0.6   t 49.6 | any avg   48 [28, 68, 56, 42] | wins [100, 100, 100, 100] | seed101 anchor 100
w1-l2 hard   0.63  t 49.6 | any avg   36 [18, 57, 43, 28] | wins [100, 100, 100, 100] | seed101 anchor 100
w1-l3 expert 0.68  t 26.7 | any avg   40 [43, 38, 35, 42] | wins [100, 100, 100, 100] | seed101 anchor 98
w1-l3 expert 0.7   t 26.7 | any avg   31 [36, 27, 30, 30] | wins [100, 100, 100, 100] | seed101 anchor 82
w1-l3 expert 0.72  t 26.7 | any avg   24 [30, 22, 21, 22] | wins [100, 100, 100, 100] | seed101 anchor 85
w1-l4 expert 0.65  t 26.5 | any avg   27 [32, 16, 36, 24] | wins [100, 100, 100, 90] | seed101 anchor 89
w1-l4 expert 0.67  t 26.5 | any avg   22 [24, 14, 31, 17] | wins [100, 100, 80, 100] | seed101 anchor 82
w1-l4 hard   0.5   t 48.9 | any avg   78 [96, 97, 74, 44] | wins [100, 90, 100, 100] | seed101 anchor 86
w1-l4 hard   0.54  t 48.9 | any avg   69 [90, 95, 62, 28] | wins [80, 100, 80, 90] | seed101 anchor 61
w1-l4 hard   0.57  t 48.9 | any avg   59 [86, 91, 43, 17] | wins [70, 60, 90, 80] | seed101 anchor 53
w1-l4 hard   0.59  t 48.9 | any avg   54 [80, 89, 36, 10] | wins [80, 60, 90, 80] | seed101 anchor 64
w1-l5 expert 0.55  t 26.4 | any avg   31 [41, 22, 27, 33] | wins [90, 100, 100, 90] | seed101 anchor 74
w1-l5 expert 0.57  t 26.4 | any avg   24 [33, 18, 21, 26] | wins [100, 90, 100, 100] | seed101 anchor 84
w1-l5 hard   0.47  t 48.6 | any avg   39 [56, 55, 32, 13] | wins [90, 100, 100, 100] | seed101 anchor 77
w1-l5 hard   0.5   t 48.6 | any avg   23 [37, 34, 14, 7] | wins [100, 100, 100, 100] | seed101 anchor 76
w2-l1 expert 0.55  t 26.2 | any avg   31 [37, 34, 27, 26] | wins [100, 100, 100, 100] | seed101 anchor 96
w2-l1 expert 0.57  t 26.2 | any avg   24 [28, 25, 21, 22] | wins [100, 100, 100, 100] | seed101 anchor 81
w2-l1 expert 0.59  t 26.2 | any avg   18 [22, 18, 14, 18] | wins [100, 100, 100, 100] | seed101 anchor 80
w2-l1 normal 0.6   t 63.1 | any avg   67 [74, 57, 85, 53] | wins [100, 100, 100, 100] | seed101 anchor 100
w2-l1 normal 0.63  t 63.1 | any avg   59 [70, 47, 79, 40] | wins [90, 100, 100, 100] | seed101 anchor 78
w2-l2 expert 0.5   t 26.1 | any avg   29 [31, 27, 22, 36] | wins [100, 90, 100, 100] | seed101 anchor 70
w2-l2 expert 0.52  t 26.1 | any avg   24 [28, 23, 19, 28] | wins [100, 100, 100, 100] | seed101 anchor 61
w2-l3 hard   0.42  t 47.5 | any avg   50 [36, 65, 43, 54] | wins [100, 100, 100, 100] | seed101 anchor 80
w2-l3 hard   0.45  t 47.5 | any avg   40 [28, 53, 36, 43] | wins [100, 100, 100, 90] | seed101 anchor 64
w2-l4 normal 0.37  t 61.9 | any avg   83 [92, 76, 83, 82] | wins [100, 100, 100, 100] | seed101 anchor 89
w2-l4 normal 0.42  t 61.9 | any avg   67 [85, 56, 57, 70] | wins [80, 100, 100, 100] | seed101 anchor 73
w2-l4 normal 0.44  t 61.9 | any avg   59 [80, 49, 47, 61] | wins [80, 100, 100, 100] | seed101 anchor 75
w2-l5 expert 0.31  t 25.6 | any avg   50 [53, 48, 52, 47] | wins [100, 100, 100, 90] | seed101 anchor 69
w2-l5 expert 0.33  t 25.6 | any avg   42 [42, 41, 45, 38] | wins [80, 100, 80, 60] | seed101 anchor 68
w2-l5 expert 0.35  t 25.6 | any avg   32 [34, 33, 33, 30] | wins [80, 100, 80, 60] | seed101 anchor 68
w2-l5 normal 0.45  t 61.5 | any avg   78 [73, 77, 79, 85] | wins [100, 100, 100, 100] | seed101 anchor 96
w2-l5 normal 0.47  t 61.5 | any avg   74 [67, 71, 75, 82] | wins [100, 90, 100, 100] | seed101 anchor 92
w3-l1 expert 0.38  t 25.5 | any avg   25 [24, 31, 23, 23] | wins [100, 100, 100, 100] | seed101 anchor 99
w3-l1 expert 0.4   t 25.5 | any avg   21 [21, 22, 22, 18] | wins [100, 100, 100, 100] | seed101 anchor 95
w3-l1 normal 0.45  t 61.2 | any avg   54 [56, 64, 49, 49] | wins [100, 90, 100, 100] | seed101 anchor 100
w3-l1 normal 0.48  t 61.2 | any avg   47 [48, 55, 41, 44] | wins [100, 100, 100, 100] | seed101 anchor 96
w3-l2 normal 0.35  t 60.8 | any avg   87 [91, 84, 88, 84] | wins [100, 100, 100, 100] | seed101 anchor 84
w3-l2 normal 0.37  t 60.8 | any avg   83 [88, 79, 82, 82] | wins [40, 100, 100, 100] | seed101 anchor 31
w3-l2 normal 0.39  t 60.8 | any avg   77 [82, 73, 77, 76] | wins [50, 100, 100, 100] | seed101 anchor 31
```

Pasted run:

```
Rift Runners Balance Lab Results
Robot: Plays like Mr. Scott
Grading: Ramp
Bot: Skilled student (Hero Powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85
Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21% (about 1 to 2, 2 to 3, 3 to 5 and 8 to 12 tries)
Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance E 0.7 / N 1 / H 0.8 / X 1.05
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 92% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 78%A                      100%W / 100%A [G] any 57% [G]     70%W / 61%A                       100%W / 100%A                     
Hard     70%W / 65%A                       50%W / 41%A                       100%W / 100%A [Y] any 47% [G]     100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         80%W / 67%A                       100%W / 100%A [R] any 25% [G]     
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 95.0% (got 92%, G)
  Normal target 95.0% Anchor (got 100%, G) | any plan wins target 65.0% (got 57%, G)
  Hard target 92.0% Anchor (got 100%, Y) | any plan wins target 50.0% (got 47%, G)
  Expert target 85.0% Anchor (got 100%, R) | any plan wins target 27.0% (got 25%, G)

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 0.6 / N 0.95 / H 0.6 / X 0.9
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 97% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 89%A                       100%W / 100%A [Y] any 62% [G]     100%W / 100%A                     100%W / 100%A                     
Hard     50%W / 50%A                       100%W / 95%A                      100%W / 100%A [Y] any 28% [R]     100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         50%W / 35%A                       100%W / 100%A [R] any 27% [G]     
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 94.6% (got 97%, G)
  Normal target 94.5% Anchor (got 100%, Y) | any plan wins target 64.6% (got 62%, G)
  Hard target 90.5% Anchor (got 100%, Y) | any plan wins target 49.6% (got 28%, R)
  Expert target 84.5% Anchor (got 100%, R) | any plan wins target 26.8% (got 27%, G)
Suggested changes for red target cells:
  Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Bramble Stalker)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.5 / N 0.75 / H 0.65 / X 0.7
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 91% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 71%A                      100%W / 97%A [G] any 73% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     0%W / 0%A                         30%W / 10%A                       100%W / 83%A [Y] any 49% [G]      100%W / 94%A                      
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 12%A                       100%W / 82%A [G] any 36% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 94.2% (got 91%, G)
  Normal target 94.0% Anchor (got 97%, G) | any plan wins target 64.2% (got 73%, G)
  Hard target 89.0% Anchor (got 83%, Y) | any plan wins target 49.3% (got 49%, G)
  Expert target 83.0% Anchor (got 82%, G) | any plan wins target 26.7% (got 36%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Bramble Stalker)

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.55 / N 0.75 / H 0.5 / X 0.65
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 91%A [G] any 98% [G]      100%W / 99%A                      100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 87%A                      100%W / 87%A [Y] any 61% [G]      100%W / 88%A                      100%W / 100%A                     
Hard     50%W / 34%A                       80%W / 47%A                       100%W / 86%A [G] any 96% [R]      100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 12%A                       100%W / 89%A [Y] any 32% [Y]      
  Easy target 95.0% Anchor (got 91%, G) | any plan wins target 93.8% (got 98%, G)
  Normal target 93.5% Anchor (got 87%, Y) | any plan wins target 63.8% (got 61%, G)
  Hard target 87.5% Anchor (got 86%, G) | any plan wins target 48.9% (got 96%, R)
  Expert target 81.5% Anchor (got 89%, Y) | any plan wins target 26.5% (got 32%, Y)
Suggested changes for red target cells:
  startCrystals: 205, balance: { easy: 0.55, normal: 0.75, hard: 0.59, expert: 0.65 }
  Hard @ Starts at 80% (Too easy): startCrystals 205 -> 205, balance 0.50 -> 0.59 (est 100%W / 57%A, any 47% Target)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.6 / N 0.7 / H 0.5 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [G]     90%W / 90%A                       100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 81%A                       100%W / 99%A [Y] any 73% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     50%W / 31%A                       50%W / 38%A                       100%W / 76%A [Y] any 37% [Y]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 17%A                       90%W / 74%A [Y] any 41% [R]       
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 93.5% (got 98%, G)
  Normal target 93.0% Anchor (got 99%, Y) | any plan wins target 63.5% (got 73%, G)
  Hard target 86.0% Anchor (got 76%, Y) | any plan wins target 48.6% (got 37%, Y)
  Expert target 80.0% Anchor (got 74%, Y) | any plan wins target 26.4% (got 41%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Ironbark Brute)

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.5 / N 0.6 / H 0.5 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 82%A [R] any 94% [G]      90%W / 86%A                       100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 85%A                       100%W / 100%A [Y] any 74% [Y]     100%W / 100%A                     100%W / 100%A                     
Hard     10%W / 3%A                        50%W / 38%A                       90%W / 81%A [Y] any 53% [G]       100%W / 96%A                      
Expert   0%W / 0%A                         0%W / 0%A                         60%W / 24%A                       100%W / 96%A [R] any 37% [R]      
  Easy target 95.0% Anchor (got 82%, R) | any plan wins target 93.1% (got 94%, G)
  Normal target 94.5% Anchor (got 100%, Y) | any plan wins target 63.1% (got 74%, Y)
  Hard target 90.5% Anchor (got 81%, Y) | any plan wins target 48.2% (got 53%, G)
  Expert target 84.5% Anchor (got 96%, R) | any plan wins target 26.2% (got 37%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Rift Bat)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.2 / N 0.45 / H 0.35 / X 0.5
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 94% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 95%A                      100%W / 99%A [Y] any 62% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     20%W / 8%A                        90%W / 49%A                       100%W / 90%A [G] any 52% [G]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         80%W / 44%A                       100%W / 70%A [R] any 31% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 92.7% (got 94%, G)
  Normal target 94.0% Anchor (got 99%, Y) | any plan wins target 62.7% (got 62%, G)
  Hard target 89.0% Anchor (got 90%, G) | any plan wins target 47.8% (got 52%, G)
  Expert target 83.0% Anchor (got 70%, R) | any plan wins target 26.1% (got 31%, Y)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.45 / N 0.5 / H 0.45 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 97%A [G] any 87% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 85%A                      100%W / 100%A [Y] any 68% [G]     100%W / 97%A                      100%W / 100%A                     
Hard     0%W / 0%A                         50%W / 34%A                       100%W / 64%A [R] any 28% [Y]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         80%W / 24%A                       100%W / 65%A [R] any 25% [G]      
  Easy target 95.0% Anchor (got 97%, G) | any plan wins target 92.3% (got 87%, G)
  Normal target 93.5% Anchor (got 100%, Y) | any plan wins target 62.3% (got 68%, G)
  Hard target 87.5% Anchor (got 64%, R) | any plan wins target 47.5% (got 28%, Y)
  Expert target 81.5% Anchor (got 65%, R) | any plan wins target 25.9% (got 25%, G)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.35 / N 0.37 / H 0.3 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 89%A [Y] any 93% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 89%A [G] any 92% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     20%W / 7%A                        80%W / 51%A                       100%W / 96%A [Y] any 56% [G]      100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         40%W / 21%A                       90%W / 58%A [R] any 25% [G]       
  Easy target 95.0% Anchor (got 89%, Y) | any plan wins target 91.9% (got 93%, G)
  Normal target 93.0% Anchor (got 89%, G) | any plan wins target 61.9% (got 92%, R)
  Hard target 86.0% Anchor (got 96%, Y) | any plan wins target 47.1% (got 56%, G)
  Expert target 80.0% Anchor (got 58%, R) | any plan wins target 25.8% (got 25%, G)
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.35, normal: 0.42, hard: 0.30, expert: 0.40 }
  Normal @ Starts at 60% (Too easy): startCrystals 440 -> 440, balance 0.37 -> 0.42 (est 100%W / 95%A, any 56% Target)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.4 / N 0.45 / H 0.3 / X 0.35
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 99%A [G] any 93% [G]      100%W / 100%A                     100%W / 99%A                      100%W / 100%A                     
Normal   90%W / 81%A                       100%W / 96%A [G] any 73% [Y]      100%W / 98%A                      100%W / 98%A                      
Hard     40%W / 15%A                       90%W / 63%A                       100%W / 77%A [Y] any 56% [G]      100%W / 77%A                      
Expert   0%W / 0%A                         10%W / 1%A                        20%W / 11%A                       80%W / 68%A [R] any 34% [R]       
  Easy target 95.0% Anchor (got 99%, G) | any plan wins target 91.5% (got 93%, G)
  Normal target 92.5% Anchor (got 96%, G) | any plan wins target 61.5% (got 73%, Y)
  Hard target 84.5% Anchor (got 77%, Y) | any plan wins target 46.8% (got 56%, G)
  Expert target 78.5% Anchor (got 68%, R) | any plan wins target 25.6% (got 34%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too hard): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.35 / N 0.48 / H 0.3 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 88% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   60%W / 60%A                       100%W / 96%A [G] any 48% [Y]      100%W / 100%A                     100%W / 100%A                     
Hard     70%W / 59%A                       100%W / 92%A                      100%W / 100%A [R] any 37% [G]     100%W / 100%A                     
Expert   0%W / 0%A                         30%W / 20%A                       100%W / 74%A                      100%W / 95%A [R] any 21% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 91.2% (got 88%, G)
  Normal target 94.0% Anchor (got 96%, G) | any plan wins target 61.2% (got 48%, Y)
  Hard target 89.0% Anchor (got 100%, R) | any plan wins target 46.4% (got 37%, G)
  Expert target 83.0% Anchor (got 95%, R) | any plan wins target 25.5% (got 21%, Y)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.2 / N 0.35 / H 0.3 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 96% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 73%A                      100%W / 84%A [Y] any 91% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     60%W / 40%A                       100%W / 99%A                      90%W / 82%A [Y] any 54% [G]       100%W / 100%A                     
Expert   0%W / 0%A                         10%W / 5%A                        30%W / 21%A                       100%W / 78%A [G] any 22% [G]      
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 90.8% (got 96%, G)
  Normal target 93.5% Anchor (got 84%, Y) | any plan wins target 60.8% (got 91%, R)
  Hard target 87.5% Anchor (got 82%, Y) | any plan wins target 46.1% (got 54%, G)
  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 25.3% (got 22%, G)
Suggested changes for red target cells:
  Normal @ Starts at 60% (Too easy): Needs wave redesign (most leaked: Cinder Imp)
```

## Run after S-26 (Ramp grading), November 30, 2026

Pasted by Mr. Scott from Builder Mode, Balance Lab, Copy results. Built at db8d5a7. Balance as before S-27.

```
Rift Runners Balance Lab Results
Robot: Plays like Mr. Scott
Grading: Ramp
Bot: Skilled student (Hero Powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85
Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 90 to 75% | Normal 60 to 40% | Hard 30 to 15% | Expert 10 to 2%
Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 50% [R]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 78%A                      100%W / 100%A [G] any 57% [G]     70%W / 61%A                       100%W / 100%A                     
Hard     0%W / 0%A                         30%W / 18%A                       90%W / 85%A [Y] any 26% [G]       100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         100%W / 85%A                      100%W / 95%A [Y] any 34% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 90.0% (got 50%, R)
  Normal target 95.0% Anchor (got 100%, G) | any plan wins target 60.0% (got 57%, G)
  Hard target 92.0% Anchor (got 85%, Y) | any plan wins target 30.0% (got 26%, G)
  Expert target 85.0% Anchor (got 95%, Y) | any plan wins target 10.0% (got 34%, R)

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 0.8 / H 0.7 / X 1
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 59% [R]     60%W / 39%A                       100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 93%A [G] any 85% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     60%W / 34%A                       90%W / 78%A                       100%W / 96%A [G] any 8% [R]       100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         10%W / 10%A                       100%W / 99%A [R] any 14% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 89.6% (got 59%, R)
  Normal target 94.5% Anchor (got 93%, G) | any plan wins target 59.5% (got 85%, R)
  Hard target 90.5% Anchor (got 96%, G) | any plan wins target 29.6% (got 8%, R)
  Expert target 84.5% Anchor (got 99%, R) | any plan wins target 9.8% (got 14%, Y)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Thornback)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 97%A [G] any 96% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 99% [R]     100%W / 100%A                     100%W / 100%A                     
Hard     90%W / 72%A                       100%W / 100%A                     100%W / 99%A [Y] any 100% [R]     100%W / 100%A                     
Expert   30%W / 13%A                       100%W / 69%A                      100%W / 100%A                     100%W / 92%A [Y] any 99% [R]      
  Easy target 95.0% Anchor (got 97%, G) | any plan wins target 89.2% (got 96%, G)
  Normal target 94.0% Anchor (got 100%, Y) | any plan wins target 59.0% (got 99%, R)
  Hard target 89.0% Anchor (got 99%, Y) | any plan wins target 29.2% (got 100%, R)
  Expert target 83.0% Anchor (got 92%, Y) | any plan wins target 9.6% (got 99%, R)

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 100% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   80%W / 76%A                       100%W / 93%A [G] any 98% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     70%W / 58%A                       90%W / 76%A                       100%W / 93%A [G] any 99% [R]      100%W / 99%A                      
Expert   30%W / 12%A                       100%W / 77%A                      100%W / 91%A                      100%W / 100%A [R] any 98% [R]     
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 88.8% (got 100%, Y)
  Normal target 93.5% Anchor (got 93%, G) | any plan wins target 58.5% (got 98%, R)
  Hard target 87.5% Anchor (got 93%, G) | any plan wins target 28.8% (got 99%, R)
  Expert target 81.5% Anchor (got 100%, R) | any plan wins target 9.4% (got 98%, R)
Suggested changes for red target cells:
  startCrystals: 205, balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.60 }
  Expert @ Starts at 100% (Too easy): startCrystals 205 -> 205, balance 0.40 -> 0.60 (est 100%W / 84%A Target)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 99% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 100% [R]    100%W / 100%A                     100%W / 100%A                     
Hard     80%W / 53%A                       80%W / 70%A                       100%W / 86%A [G] any 66% [R]      100%W / 100%A                     
Expert   30%W / 27%A                       90%W / 73%A                       100%W / 89%A                      100%W / 99%A [R] any 95% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 88.5% (got 99%, Y)
  Normal target 93.0% Anchor (got 100%, Y) | any plan wins target 57.9% (got 100%, R)
  Hard target 86.0% Anchor (got 86%, G) | any plan wins target 28.5% (got 66%, R)
  Expert target 80.0% Anchor (got 99%, R) | any plan wins target 9.2% (got 95%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Rift Wisp)

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 100% [Y]    100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 100% [R]    100%W / 99%A                      100%W / 100%A                     
Hard     60%W / 60%A                       100%W / 96%A                      100%W / 99%A [Y] any 99% [R]      100%W / 100%A                     
Expert   100%W / 92%A                      100%W / 90%A                      100%W / 100%A                     100%W / 100%A [R] any 100% [R]    
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 88.1% (got 100%, Y)
  Normal target 94.5% Anchor (got 100%, Y) | any plan wins target 57.4% (got 100%, R)
  Hard target 90.5% Anchor (got 99%, Y) | any plan wins target 28.1% (got 99%, R)
  Expert target 84.5% Anchor (got 100%, R) | any plan wins target 9.0% (got 100%, R)
Suggested changes for red target cells:
  startCrystals: 225, balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.55 }
  Expert @ Starts at 100% (Too easy): startCrystals 225 -> 225, balance 0.25 -> 0.55 (est 100%W / 80%A Target)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 91% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 99%A                      100%W / 99%A [G] any 90% [R]      100%W / 98%A                      100%W / 100%A                     
Hard     100%W / 76%A                      100%W / 94%A                      100%W / 99%A [R] any 85% [R]      100%W / 100%A                     
Expert   70%W / 40%A                       100%W / 74%A                      100%W / 99%A                      100%W / 99%A [R] any 96% [R]      
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 87.7% (got 91%, G)
  Normal target 94.0% Anchor (got 99%, G) | any plan wins target 56.9% (got 90%, R)
  Hard target 89.0% Anchor (got 99%, R) | any plan wins target 27.7% (got 85%, R)
  Expert target 83.0% Anchor (got 99%, R) | any plan wins target 8.8% (got 96%, R)
Suggested changes for red target cells:
  startCrystals: 245, balance: { easy: 0.25, normal: 0.25, hard: 0.31, expert: 0.43 }
  Hard @ Starts at 80% (Too easy): startCrystals 245 -> 245, balance 0.25 -> 0.31 (est 100%W / 89%A Target)
  Expert @ Starts at 100% (Too easy): startCrystals 245 -> 245, balance 0.25 -> 0.43 (est 100%W / 86%A Target)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [Y]     100%W / 99%A                      100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 97%A [G] any 99% [R]      100%W / 95%A                      100%W / 100%A                     
Hard     100%W / 77%A                      100%W / 99%A                      100%W / 100%A [R] any 97% [R]     100%W / 100%A                     
Expert   90%W / 72%A                       100%W / 87%A                      100%W / 100%A                     100%W / 99%A [R] any 99% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 87.3% (got 98%, Y)
  Normal target 93.5% Anchor (got 97%, G) | any plan wins target 56.4% (got 99%, R)
  Hard target 87.5% Anchor (got 100%, R) | any plan wins target 27.3% (got 97%, R)
  Expert target 81.5% Anchor (got 99%, R) | any plan wins target 8.6% (got 99%, R)
Suggested changes for red target cells:
  startCrystals: 255, balance: { easy: 0.25, normal: 0.25, hard: 0.31, expert: 0.25 }
  Hard @ Starts at 80% (Too easy): startCrystals 255 -> 255, balance 0.25 -> 0.31 (est 100%W / 89%A Target)
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Cinder Imp)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 96%A                      100%W / 100%A [Y] any 100% [R]    100%W / 100%A                     100%W / 100%A                     
Hard     70%W / 43%A                       90%W / 78%A                       100%W / 98%A [R] any 77% [R]      100%W / 100%A                     
Expert   20%W / 10%A                       60%W / 43%A                       100%W / 83%A                      100%W / 99%A [R] any 75% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 86.9% (got 98%, Y)
  Normal target 93.0% Anchor (got 100%, Y) | any plan wins target 55.9% (got 100%, R)
  Hard target 86.0% Anchor (got 98%, R) | any plan wins target 26.9% (got 77%, R)
  Expert target 80.0% Anchor (got 99%, R) | any plan wins target 8.4% (got 75%, R)
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.25, normal: 0.25, hard: 0.31, expert: 0.37 }
  Hard @ Starts at 80% (Too easy): startCrystals 440 -> 440, balance 0.25 -> 0.31 (est 100%W / 83%A Target)
  Expert @ Starts at 100% (Too easy): startCrystals 440 -> 440, balance 0.25 -> 0.37 (est 100%W / 81%A Target)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 99%A [G] any 100% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 97% [R]     100%W / 100%A                     100%W / 99%A                      
Hard     100%W / 83%A                      100%W / 89%A                      100%W / 99%A [R] any 81% [R]      100%W / 99%A                      
Expert   60%W / 52%A                       60%W / 53%A                       90%W / 64%A                       100%W / 92%A [R] any 79% [R]      
  Easy target 95.0% Anchor (got 99%, G) | any plan wins target 86.5% (got 100%, Y)
  Normal target 92.5% Anchor (got 100%, Y) | any plan wins target 55.4% (got 97%, R)
  Hard target 84.5% Anchor (got 99%, R) | any plan wins target 26.5% (got 81%, R)
  Expert target 78.5% Anchor (got 92%, R) | any plan wins target 8.2% (got 79%, R)
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.15, normal: 0.25, hard: 0.31, expert: 0.25 }
  Hard @ Starts at 80% (Too easy): startCrystals 440 -> 440, balance 0.25 -> 0.31 (est 100%W / 84%A Target)
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 98%A [G] any 21% [R]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   60%W / 60%A                       100%W / 99%A [G] any 36% [Y]      100%W / 100%A                     100%W / 100%A                     
Hard     0%W / 0%A                         20%W / 14%A                       50%W / 38%A [R] any 0% [R]        100%W / 81%A                      
Expert   0%W / 0%A                         0%W / 0%A                         70%W / 45%A                       80%W / 56%A [R] any 10% [G]       
  Easy target 95.0% Anchor (got 98%, G) | any plan wins target 86.2% (got 21%, R)
  Normal target 94.0% Anchor (got 99%, G) | any plan wins target 54.9% (got 36%, Y)
  Hard target 89.0% Anchor (got 38%, R) | any plan wins target 26.2% (got 0%, R)
  Expert target 83.0% Anchor (got 56%, R) | any plan wins target 7.9% (got 10%, G)
Suggested changes for red target cells:
  Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Too hard): Needs wave redesign (most leaked: Gale Wraith)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     50%W / 50%A [R] any 31% [R]       100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   40%W / 15%A                       100%W / 90%A [G] any 47% [G]      100%W / 96%A                      100%W / 100%A                     
Hard     0%W / 0%A                         0%W / 0%A                         50%W / 36%A [R] any 11% [Y]       100%W / 90%A                      
Expert   0%W / 0%A                         10%W / 5%A                        30%W / 21%A                       100%W / 78%A [G] any 22% [R]      
  Easy target 95.0% Anchor (got 50%, R) | any plan wins target 85.8% (got 31%, R)
  Normal target 93.5% Anchor (got 90%, G) | any plan wins target 54.4% (got 47%, G)
  Hard target 87.5% Anchor (got 36%, R) | any plan wins target 25.8% (got 11%, Y)
  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 7.7% (got 22%, R)
Suggested changes for red target cells:
  startCrystals: 520, balance: { easy: 0.10, normal: 0.54, hard: 0.40, expert: 0.43 }
  Easy @ Starts at 40% (Too hard): startCrystals 520 -> 520, balance 0.58 -> 0.10 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Too hard): startCrystals 520 -> 520, balance 0.49 -> 0.40 (est 100%W / 84%A Target)
```

## Fixed targets, proposed by Claude (replaced by the ramp above) (November 29, 2026; waiting on Mr. Scott)

Replaces comparing every level to W1-L1. The robot tests many plans and reports its best, so its wins stay near 100% on every difficulty; Anchor left separates them. Every Expert level aims at W3-L2 Expert (100%W / 78%A), per Mr. Scott's clarification.

| Difficulty | Robot reads | Wins | Anchor left |
|---|---|---|---|
| Easy | 40% | 100% | 90 to 100% |
| Normal | 60% | 100% | 85 to 100% |
| Hard | 80% | 90 to 100% | 80 to 92% |
| Expert | 100% | 90 to 100% | 70 to 85% |

Grades: G inside the range, Y within 10 points of it, R beyond Scored with tools/studio-tests/regrade_targets.py on the S-23 run below:

```
W1-L1
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard     90%W   85%A  [G] 
  Expert  100%W   95%A  [Y] too easy

W1-L2
  Easy    100%W  100%A  [G] 
  Normal  100%W   93%A  [G] 
  Hard    100%W   96%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W1-L3
  Easy    100%W   97%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W   92%A  [Y] too easy

W1-L4
  Easy    100%W   96%A  [G] 
  Normal  100%W   93%A  [G] 
  Hard    100%W   93%A  [Y] too easy
  Expert  100%W  100%A  [R] too easy

W1-L5
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   86%A  [G] 
  Expert  100%W   99%A  [R] too easy

W2-L1
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W  100%A  [R] too easy

W2-L2
  Easy    100%W   96%A  [G] 
  Normal  100%W   99%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W2-L3
  Easy    100%W  100%A  [G] 
  Normal  100%W   97%A  [G] 
  Hard    100%W  100%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W2-L4
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   98%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W2-L5
  Easy    100%W   99%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W   92%A  [Y] too easy

W3-L1
  Easy    100%W   98%A  [G] 
  Normal  100%W   99%A  [G] 
  Hard     50%W   38%A  [R] too hard
  Expert   80%W   56%A  [R] too hard (past ceiling)

W3-L2
  Easy     50%W   50%A  [R] too hard
  Normal  100%W   90%A  [G] 
  Hard     50%W   36%A  [R] too hard
  Expert  100%W   78%A  [G] 
```

## Run after S-23 (Robot: Plays like Mr. Scott), November 29, 2026

Pasted by Mr. Scott from Builder Mode, Balance Lab, Copy results. Built at 324e92d.

```
Rift Runners Balance Lab Results
Robot: Plays like Mr. Scott
Bot: Skilled student (Hero Powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 90%W / 85%A | Expert (100%): 100%W / 95%A
Expert ceiling (W3-L2 @ 100%): 100%W / 78%A (harder Expert cells marked Too hard)
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 78%A        100%W / 100%A [G]   70%W / 61%A         100%W / 100%A       
Hard     0%W / 0%A           30%W / 18%A         90%W / 85%A [G]     100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           100%W / 85%A        100%W / 95%A [G]    

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 0.8 / H 0.7 / X 1
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   60%W / 39%A         100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       
Hard     60%W / 34%A         90%W / 78%A         100%W / 96%A [Y]    100%W / 99%A        
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 99%A [G]    

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     90%W / 72%A         100%W / 100%A       100%W / 99%A [Y]    100%W / 100%A       
Expert   30%W / 13%A         100%W / 69%A        100%W / 100%A       100%W / 92%A [G]    

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 96%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   80%W / 76%A         100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       
Hard     70%W / 58%A         90%W / 76%A         100%W / 93%A [G]    100%W / 99%A        
Expert   30%W / 12%A         100%W / 77%A        100%W / 91%A        100%W / 100%A [G]   

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     80%W / 53%A         80%W / 70%A         100%W / 86%A [G]    100%W / 100%A       
Expert   30%W / 27%A         90%W / 73%A         100%W / 89%A        100%W / 99%A [G]    

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 99%A        100%W / 100%A       
Hard     60%W / 60%A         100%W / 96%A        100%W / 99%A [Y]    100%W / 100%A       
Expert   100%W / 92%A        100%W / 90%A        100%W / 100%A       100%W / 100%A [G]   

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 96%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 99%A [G]    100%W / 98%A        100%W / 100%A       
Hard     100%W / 76%A        100%W / 94%A        100%W / 99%A [Y]    100%W / 100%A       
Expert   70%W / 40%A         100%W / 74%A        100%W / 99%A        100%W / 99%A [G]    

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 99%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 97%A [G]    100%W / 95%A        100%W / 100%A       
Hard     100%W / 77%A        100%W / 99%A        100%W / 100%A [Y]   100%W / 100%A       
Expert   90%W / 72%A         100%W / 87%A        100%W / 100%A       100%W / 99%A [G]    

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 96%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     70%W / 43%A         90%W / 78%A         100%W / 98%A [Y]    100%W / 100%A       
Expert   20%W / 10%A         60%W / 43%A         100%W / 83%A        100%W / 99%A [G]    

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 100%A       100%W / 99%A        
Hard     100%W / 83%A        100%W / 89%A        100%W / 99%A [Y]    100%W / 99%A        
Expert   60%W / 52%A         60%W / 53%A         90%W / 64%A         100%W / 92%A [G]    

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 98%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   60%W / 60%A         100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         50%W / 38%A [R]     100%W / 81%A        
Expert   0%W / 0%A           0%W / 0%A           70%W / 45%A         80%W / 56%A [R]     
Suggested changes for red target cells:
  startCrystals: 520, balance: { easy: 0.58, normal: 0.54, hard: 0.49, expert: 0.35 }
  Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Too hard): startCrystals 520 -> 520, balance 0.43 -> 0.35 (est 100%W / 99%A Target)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     50%W / 50%A [R]     100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   40%W / 15%A         100%W / 90%A [G]    100%W / 96%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           50%W / 36%A [R]     100%W / 90%A        
Expert   0%W / 0%A           10%W / 5%A          30%W / 21%A         100%W / 78%A [Y]
```

Newest at the top. Pasted by Mr. Scott from the Studio Balance Lab (Copy results). Claude reads these and writes the apply prompts.

## Run 5 (partial): W1-L5 only (Nov 28)

Several cells differ from Run 4 although no new Studio commit is on GitHub (head a6f92b9). An unsynced change in AI Studio, possibly S-18, is the likely reason (inference).

```
W1-L5 (pasted alone, Nov 28, 10:23 PM) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%
Easy     100%W / 100%A [G]   100%W / 99%A        100%W / 100%A       100%W / 100%A
Normal   100%W / 100%A       100%W / 98%A [G]    100%W / 100%A       100%W / 100%A
Hard     30%W / 12%A         90%W / 70%A         100%W / 79%A [Y]    100%W / 100%A
Expert   0%W / 0%A           80%W / 64%A         100%W / 89%A        100%W / 96%A [G]
```

## Run 4: pasted by Mr. Scott after S-14 and S-15, all levels (Nov 28)

Claude's read: all 80 World 2 cells match Run 3 exactly (18 target cells green, 2 yellow: W2-L4 Normal and Hard). World 1 matches Run 2 except W1-L2 Normal, which S-13 moved from red to green. W3-L1 is still red on all four target cells. Its suggestions (0.10 to 0.20) are not approved to apply yet. This run covers all levels.

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 94%A        100%W / 100%A [G]   100%W / 84%A        100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         100%W / 95%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           90%W / 67%A         100%W / 100%A [G]   

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 0.8 / H 0.7 / X 1
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       
Hard     0%W / 0%A           70%W / 53%A         100%W / 96%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 80%A [Y]    

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       
Hard     100%W / 65%A        90%W / 69%A         100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 3%A          50%W / 33%A         100%W / 98%A        100%W / 98%A [G]    

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 91%A [G]    100%W / 99%A        100%W / 100%A       100%W / 100%A       
Normal   80%W / 78%A         100%W / 98%A [G]    100%W / 99%A        100%W / 100%A       
Hard     40%W / 26%A         70%W / 43%A         100%W / 94%A [G]    100%W / 100%A       
Expert   0%W / 0%A           90%W / 55%A         100%W / 77%A        100%W / 88%A [Y]    

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     90%W / 81%A [Y]     100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 93%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     20%W / 14%A         60%W / 56%A         90%W / 79%A [Y]     100%W / 100%A       
Expert   30%W / 14%A         90%W / 71%A         70%W / 45%A         100%W / 95%A [G]    

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 93%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 95%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     60%W / 57%A         100%W / 90%A        100%W / 100%A [G]   100%W / 100%A       
Expert   100%W / 78%A        100%W / 97%A        100%W / 99%A        100%W / 100%A [G]   

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 90%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     100%W / 80%A        100%W / 88%A        100%W / 96%A [G]    100%W / 99%A        
Expert   50%W / 46%A         100%W / 80%A        100%W / 97%A        100%W / 100%A [G]   

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     90%W / 66%A         100%W / 92%A        100%W / 99%A [G]    100%W / 100%A       
Expert   40%W / 33%A         90%W / 72%A         100%W / 100%A       100%W / 100%A [G]   

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 88%A [Y]    100%W / 100%A       100%W / 100%A       
Hard     10%W / 1%A          70%W / 53%A         100%W / 81%A [Y]    100%W / 100%A       
Expert   10%W / 1%A          10%W / 3%A          100%W / 68%A        100%W / 96%A [G]    

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 98%A [G]    100%W / 100%A       100%W / 100%A       
Hard     40%W / 25%A         100%W / 91%A        100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 2%A          90%W / 63%A         90%W / 76%A         100%W / 90%A [G]    

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     20%W / 17%A [R]     100%W / 93%A        100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           40%W / 14%A [R]     100%W / 76%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 520, balance: { easy: 0.10, normal: 0.10, hard: 0.20, expert: 0.10 }
  Easy @ Starts at 40% (Too hard): startCrystals 520 -> 520, balance 0.58 -> 0.10 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 520 -> 520, balance 0.54 -> 0.10 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 520 -> 520, balance 0.49 -> 0.20 (est 100%W / 96%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 520 -> 520, balance 0.43 -> 0.10 (est 100%W / 100%A Target)
```

## Run 3: Claude's sim of S-14 plus S-15, World 2 (Nov 28)

Not a pasted run. Claude ran the Studio's own Lab code headlessly (tools/studio-tests/lab_variant.ts) on commit e9698c7. A baseline run of W2-L1 matched Run 2 exactly. Settings tested: Cinder Imp slowResist 0.5 with no fire resist; balance 0.25 on every World 2 level (W2-L5 Easy 0.15); W2-L4 and W2-L5 start with 440 crystals.

Claude's read: every World 2 target cell is green or yellow, none red. Hard and Expert still lose at low reading accuracy, which is intended.

What the experiments showed (all with the real Lab bot):
- Cinder Imp resist change alone (slow 0.5, no fire): almost no change. World 2 Hard and Expert stayed at 0% wins.
- 35% fewer Cinder Imps alone: almost no change.
- Original Cinder Imps with balance 0.25: W2-L1 to W2-L3 all green. So Cinder Imps were the top leak only because they are the most numerous creature. The real cause: World 2 never got the health cut World 1 got (1.0 against World 1's 0.40).
- W2-L4 and W2-L5 at balance 0.40 or 0.25 with their old 265 and 280 start crystals: Hard and Expert still red. At 0.15 they turn green, and at 0.25 with 440 start crystals they turn green. Claude picked 0.25 plus 440, so creatures keep some weight and tower choice still matters.
- The Lab's "Needs wave redesign" notes for W2-L4 and W2-L5 came from its 0.40 suggestion floor (S-16 lowers it to 0.10).

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.40 to 1.20

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 93%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 95%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     60%W / 57%A         100%W / 90%A        100%W / 100%A [G]   100%W / 100%A       
Expert   100%W / 78%A        100%W / 97%A        100%W / 99%A        100%W / 100%A [G]   

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 90%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     100%W / 80%A        100%W / 88%A        100%W / 96%A [G]    100%W / 99%A        
Expert   50%W / 46%A         100%W / 80%A        100%W / 97%A        100%W / 100%A [G]   

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     90%W / 66%A         100%W / 92%A        100%W / 99%A [G]    100%W / 100%A       
Expert   40%W / 33%A         90%W / 72%A         100%W / 100%A       100%W / 100%A [G]

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 88%A [Y]    100%W / 100%A       100%W / 100%A       
Hard     10%W / 1%A          70%W / 53%A         100%W / 81%A [Y]    100%W / 100%A       
Expert   10%W / 1%A          10%W / 3%A          100%W / 68%A        100%W / 96%A [G]    

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 98%A [G]    100%W / 100%A       100%W / 100%A       
Hard     40%W / 25%A         100%W / 91%A        100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 2%A          90%W / 63%A         90%W / 76%A         100%W / 90%A [G]
```

## Run 2: after S-12, all levels (Nov 28)

Claude's read: W1-L3 all green (Mr. Scott's W1-L3 Hard playtest felt great). W1-L4 Expert yellow, fine. W1-L5 Easy and Hard yellow, but in real play W1-L5 started with 520 crystals, not 440 (bug, S-13), and felt too easy. W1-L2 Normal @ 60% still red at 72% Anchor (S-13 sets 0.80). World 2 and W3-L1 unchanged from Run 1 (no S-12 changes there).

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.40 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 94%A        100%W / 100%A [G]   100%W / 84%A        100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         100%W / 95%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           90%W / 67%A         100%W / 100%A [G]   

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 1 / H 0.7 / X 1
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 84%A        100%W / 72%A [R]    100%W / 99%A        100%W / 100%A       
Hard     0%W / 0%A           70%W / 53%A         100%W / 96%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 80%A [Y]    
Suggested changes for red target cells:
  startCrystals: 140, balance: { easy: 1.00, normal: 0.40, hard: 0.70, expert: 1.00 }
  Normal @ Starts at 60% (Too hard): startCrystals 140 -> 140, balance 1.00 -> 0.40 (est 100%W / 100%A Target)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       
Hard     100%W / 65%A        90%W / 69%A         100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 3%A          50%W / 33%A         100%W / 98%A        100%W / 98%A [G]    

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 91%A [G]    100%W / 99%A        100%W / 100%A       100%W / 100%A       
Normal   80%W / 78%A         100%W / 98%A [G]    100%W / 99%A        100%W / 100%A       
Hard     40%W / 26%A         70%W / 43%A         100%W / 94%A [G]    100%W / 100%A       
Expert   0%W / 0%A           90%W / 55%A         100%W / 77%A        100%W / 88%A [Y]    

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     90%W / 81%A [Y]     100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 93%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     20%W / 14%A         60%W / 56%A         90%W / 79%A [Y]     100%W / 100%A       
Expert   30%W / 14%A         90%W / 71%A         70%W / 45%A         100%W / 95%A [G]    

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     40%W / 29%A [R]     70%W / 61%A         100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           20%W / 15%A [R]     100%W / 74%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 225, balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 96%A Target)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 4%A [R]      40%W / 14%A         100%W / 61%A        100%W / 97%A        
Normal   0%W / 0%A           0%W / 0%A [R]       20%W / 3%A          100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 490, balance: { easy: 1.00, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 245 -> 340, balance 1.00 -> 0.40 (est 100%W / 97%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 245 -> 490, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 245 -> 420, balance 1.00 -> 0.40 (est 100%W / 93%A Target)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       50%W / 38%A         100%W / 80%A        100%W / 100%A       
Normal   0%W / 0%A           0%W / 0%A [R]       50%W / 40%A         100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 510, balance: { easy: 0.48, normal: 0.40, hard: 0.45, expert: 0.40 }
  Easy @ Starts at 40% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.48 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 255 -> 510, balance 1.00 -> 0.45 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 255 -> 340, balance 1.00 -> 0.40 (est 100%W / 91%A Target)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 265 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Shieldbearer)
  Normal @ Starts at 60% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 280 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 480, balance: { easy: 1.00, normal: 0.40, hard: 1.00, expert: 1.00 }
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 280 -> 480, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 10%A [R]     100%W / 83%A        100%W / 99%A        100%W / 98%A        
Normal   0%W / 0%A           40%W / 8%A [R]      100%W / 70%A        100%W / 84%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 700, balance: { easy: 0.58, normal: 0.40, hard: 0.49, expert: 0.43 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Normal @ Starts at 60% (Too hard): startCrystals 520 -> 700, balance 0.54 -> 0.40 (est 100%W / 96%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)
```

## Run 1: Prompt 6 Lab, all levels (Nov 28, before S-12)

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.40 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 94%A        100%W / 100%A [G]   100%W / 84%A        100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         100%W / 95%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           90%W / 67%A         100%W / 100%A [G]   

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 84%A        100%W / 72%A [R]    100%W / 99%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           30%W / 19%A [R]     100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 80%A [Y]    
Suggested changes for red target cells:
  startCrystals: 140, balance: { easy: 1.00, normal: 0.40, hard: 0.70, expert: 1.00 }
  Normal @ Starts at 60% (Too hard): startCrystals 140 -> 140, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Too hard): startCrystals 140 -> 140, balance 1.00 -> 0.70 (est 100%W / 97%A Target)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     70%W / 54%A [R]     100%W / 99%A        100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           90%W / 76%A [R]     100%W / 85%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       50%W / 18%A         
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 155, balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 97%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 99%A Target)

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     50%W / 36%A [R]     90%W / 83%A         100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           60%W / 35%A [R]     90%W / 71%A         100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       30%W / 13%A         
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 205, balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 205 -> 205, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 205 -> 205, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 205 -> 205, balance 1.00 -> 0.44 (est 100%W / 96%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 205 -> 205, balance 1.00 -> 0.40 (est 100%W / 100%A Target)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 255 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     20%W / 9%A [R]      100%W / 42%A        100%W / 48%A        100%W / 99%A        
Normal   0%W / 0%A           0%W / 0%A [R]       50%W / 23%A         100%W / 72%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.40, normal: 0.40, hard: 0.45, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 96%A Target)
  Normal @ Starts at 60% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 99%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 255 -> 440, balance 1.00 -> 0.45 (est 100%W / 97%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 255 -> 440, balance 1.00 -> 0.40 (est 100%W / 100%A Target)

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     40%W / 29%A [R]     70%W / 61%A         100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           20%W / 15%A [R]     100%W / 74%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 225, balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 96%A Target)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 4%A [R]      40%W / 14%A         100%W / 61%A        100%W / 97%A        
Normal   0%W / 0%A           0%W / 0%A [R]       20%W / 3%A          100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 490, balance: { easy: 1.00, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 245 -> 340, balance 1.00 -> 0.40 (est 100%W / 97%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 245 -> 490, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 245 -> 420, balance 1.00 -> 0.40 (est 100%W / 93%A Target)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       50%W / 38%A         100%W / 80%A        100%W / 100%A       
Normal   0%W / 0%A           0%W / 0%A [R]       50%W / 40%A         100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 510, balance: { easy: 0.48, normal: 0.40, hard: 0.45, expert: 0.40 }
  Easy @ Starts at 40% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.48 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 255 -> 510, balance 1.00 -> 0.45 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 255 -> 340, balance 1.00 -> 0.40 (est 100%W / 91%A Target)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 265 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Shieldbearer)
  Normal @ Starts at 60% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 280 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 480, balance: { easy: 1.00, normal: 0.40, hard: 1.00, expert: 1.00 }
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 280 -> 480, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 10%A [R]     100%W / 83%A        100%W / 99%A        100%W / 98%A        
Normal   0%W / 0%A           40%W / 8%A [R]      100%W / 70%A        100%W / 84%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 700, balance: { easy: 0.58, normal: 0.40, hard: 0.49, expert: 0.43 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Normal @ Starts at 60% (Too hard): startCrystals 520 -> 700, balance 0.54 -> 0.40 (est 100%W / 96%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)
```
