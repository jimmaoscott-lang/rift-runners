# Balance Lab Results

Older Lab runs and replaced targets are in `docs/archive/BALANCE-RESULTS-ARCHIVE.md`.

## W8-L5 Heart of the Rift on the traced map (December 28, 2026; stage 1b, scratch copy of Studio c1281ae)

Health: Easy 0.22 at half counts, Normal 0.32, Hard 0.42, Expert 0.45 with 10% more creatures (sketch 0.22 / 0.32 / 0.36 / 0.39). Robot Easy 95.0% (4 seeds), Normal 67.1% (8), Hard 0% at 0.40 (8). Hard headroom on 120 rolls: A 1.53, E (no Photon Fortress) 1.50, F3 (three of them) 1.50, X (no Chrono Tower) 1.35. Expert, 120 fresh rolls with a 95% reader: A 114, F3 112, E 107, C (no Nova Bomb) 85, X 79, careless B 0. Intel cards win 8, 8 and 0 of 8 on Easy, Normal and Hard. Ground-hold check passes (68 walls lose). Rule 3: passes for 15 towers at Hard 0.26 (worst Arc Lance, 6.0 under). Coverage 0.98. Raw: `tools/power-plan/step9w8l5/results/traced/`. Full numbers: [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md), section 1b.

Closed December 29 (Studio 412fd10, Test 253) at the same health. Mr. Scott won Expert with 4 of 20 on the Anchor (playtest buttons used as a fluent reader would, difficulty untouched), so Expert 0.45 is locked. In the Lab, with guessed buying orders, his board wins 0 of 160 buying orders at 0.45 with a 95% reader, and 10 of 16 with 3,000 more start crystals. Smart plans on 20 rolls: Expert A 19, E 20, F3 19, C 16, B 0. Raw: `tools/power-plan/step9w8l5/his_expert/`.

## W8-L4 Blackout Hollow as built (December 28, 2026; stage 6, Studio a7ee3c8)

Health unchanged: 0.30 / 0.40 / 0.56 / 0.58 with 10% more creatures on Expert. Expert, 40 rolls with a 95% reader: A 38, E (no Starfall Array) 36, C (no Nova Bomb) 0, careless B 0. Hard, 40 rolls: A 40, E 40, C 32; headroom 1.42. Robot Easy 94.0% (4 seeds), Normal 62.2% (8), Hard 0.5% (8). Ground-hold check passes (38 walls lose). Raw: `tools/power-plan/step9w8l4/results/stage6/`. Details: [Test 239](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## W8-L2 Null Field as built (December 27, 2026; stage 6, Studio 2cacff6)

Health unchanged: 0.16 / 0.40 / 0.52 / 0.56. Expert, 40 rolls: A 36, C 26, E 21, careless B 0, the same as stage 1b. Robot Easy 89.8% (4 seeds), Normal 66.8% (8 seeds; the first four alone gave 74.5), Hard 26.2% (8 seeds). Ground-hold check passes. Six Test Plan alarms on Hard, all answered. Raw: `tools/power-plan/step9w8l2/results/built/`. Details: [Test 213](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## W8-L2 Null Field on the traced map (December 26, 2026; stage 1b, scratch copy of Studio 19af795)

Health: Easy 0.16 at half counts, Normal 0.40, Hard 0.52, Expert 0.56 with 10% more creatures. Robot 90.8 / 65.2 (four seeds) / 27.1 (eight seeds; Hard is set by headroom). Hard headroom: plan A 1.56, C (no Photon Spire) 1.36, E (no Gamma Ray) 1.35; each wins 40 of 40. Expert, 40 fresh rolls with a 95% reader: A 36, C 26, E 21. Careless plan B wins Easy 8 of 8 and loses the rest. Intel cards win 8, 8 and 4 of 8 on Easy, Normal and Hard. Rule 3 passes (lowest: Radar 8.0 under). Ground-hold check passes (30 walls lose 10 of 10). Coverage 1.15. Full numbers: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md).

## Hard headroom, Worlds 5 to 8, and Rift Edge Hard 0.40 (December 26, 2026; Studio 0aa880a, [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))

**Headroom:** how many times harder the creatures could be before the level's best saved plan wins half its rolls (16 fresh rolls, the Lab's reader for the difficulty, Lab pay before S-460). Tool and raw output: `tools/difficulty/headroom/`.

| World | Hard, Levels 1 to 5 | Expert, Levels 1 to 5 |
|---|---|---|
| 5 | 1.47, 1.42, 1.36, 1.70, 1.51 | 1.10, 1.24, 1.25, 1.25, 1.21 |
| 6 | 1.36, 1.73, 1.67, 1.80, 1.42 | 1.27, 1.34, 1.41, 1.58, 1.20 |
| 7 | 1.56, over 2, 1.92, 1.60, 1.80 | 1.22, 1.23, 1.27, 1.15, 1.32 |
| 8 | 1.63 (1.47 at 0.40) | 1.21 |

Normal is 2 or more on every level. **Rule from W8-L2 on (Claude):** Hard headroom 1.35 to 1.55.

**Rift Edge Hard 0.40 (S-459; was 0.36).** Robot, four seeds: 0.36 46.8%, 0.40 38.2%, 0.42 32.8%, 0.44 29.5%. Plans A, C, E on 40 rolls with the 80% reader: 40, 39, 39 (Anchor 19.2, 15.9, 18.4); careless B 0. Rule 3 at 0.40, four seeds: control 38.2, without the Ion Beam 26.0 (12.2 under, limit 15), without the Photon Cannon 37.2. Raw: `tools/power-plan/step9w8l1/results/hard040/`.

**The Mega Forge pay (S-460).** Best plan at each level's own health, 40 rolls, Lab pay then game pay. Expert with a 95% reader: Rift Edge 39 then 27, Overlord Spire 38 then 26, Keeper Throne 40 then 35, Titan Forge 37 then 33; every other level of Worlds 5 to 7 moves by 2 wins or fewer. Expert with a reader who never misses: 40 of 40 everywhere but Rift Edge (37). Hard: no level moves by more than 2 wins. Rift Edge Expert with the game's pay and a 95% reader (plans A, C, E): 0.32 40, 36, 40; 0.34 37, 27, 37; 0.36 35, 21, 36; 0.38 27, 9, 25. Full table: `tools/difficulty/headroom/results/mega_pay_worlds5to8.json`.

## W8-L1 Rift Edge as built (December 25, 2026; stage 6, Studio 25f4324)

Health unchanged: 0.12 / 0.30 / 0.36 / 0.38. Expert, 40 rolls: A 39, C 36, E 38, careless B 0. Robot Normal 69% (4 seeds), Hard 39% (8 seeds). Ground-hold check passes; Test Plans the same as stage 2. Details: [Test 202](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## W8-L1 Rift Edge on the traced map (December 25, 2026; stage 1b, scratch copy of Studio e877b5f)

Health: Easy 0.12 at half counts, Normal 0.30, Hard 0.36, Expert 0.38 with 10% more creatures. Robot 88.2 / 65.8 (four seeds) / 47.2 (eight seeds). Expert, 40 fresh rolls: plan A 39, C (no Photon Cannon) 36, E (no Ion Beam) 38. Careless plan B wins Easy 8 of 8 and loses Normal and Hard. Rule 3 passes (Ion Beam 9.8 under on eight seeds). Ground-hold check passes (30 walls lose 10 of 10; top trap share 20%; plan A's top tower 29%). Coverage 1.06. Full numbers: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md).

## W8-L1 Rift Edge on the sketch (December 25, 2026; stage 1, scratch copy of Studio 41341d5)

Draft health: Easy 0.12 at half counts, Normal 0.28, Hard 0.32, Expert 0.36 with 10% more creatures. Robot 88 / 63 / 46.5 (four seeds each). Expert, 40 fresh rolls: plan A 37, C (no Photon Cannon) 34, E (no Ion Beam) 36. Careless plan wins Easy, loses the rest. Rule 3 on Hard: worst Ion Beam 11.2 under (limit 15). Ground-hold: 30 walls, all lose. Intel cards plan with the two new card lines: 8, 8 and 6 of 8. Full story: [docs/BRIEF-W8-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md), sections 7 to 9.

## W7-L5 Keeper Throne on the built level (December 25, 2026; stage 6, Studio 4c4a225)

Health unchanged: 0.20 / 0.32 / 0.36 / 0.38 with 10% more creatures on Expert. Smart plans on Expert, 40 fresh rolls: A 40, C 40, E 33. Careless plan wins Easy, loses the rest. Robot 96 / 72 / 40. Ground-hold: 28 walls, all lose. Intel cards plan: Easy 8 of 8, Normal 18 of 24, Hard 2 of 24. Alarms list empty. Raw output: `tools/power-plan/step9w7l5/results/built/`. Full story: [Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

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
