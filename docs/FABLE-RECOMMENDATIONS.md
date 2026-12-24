# Fable Recommendations

Written by Claude Fable on December 3, 2026, for the outside review described in `docs/FABLE-REVIEW.md`.

Build reviewed: `rift-runners-studio` commit 7204e09 (the build of Tests 43 and 44), which is still the newest Studio commit. Director repo read at f1d3e7c. I read and tested only. No game code changed. Every what-if ran in a scratch copy outside both repos. No student data was used; the only speech data touched was Mr. Scott's own saved mic tries in `tools/studio-tests/mic-fixtures/`.

While the review ran, `main` gained S-77 (one-word Playtest buttons), S-78 (the Fire Foam Tower becomes the Rift Crystal Launcher with the same numbers; S-74 and S-75 cancelled) and a hold on S-76. None of them is built yet. This file describes the 7204e09 build and says where those prompts change a finding.

Words used below:

- **Health** means the level's `balance` number for one difficulty.
- **Break-even health** means the highest health at which a plan still wins at least half its games. A plan that breaks even at 0.51 on a level set to 0.35 has a lot of room to spare.
- **Random plans win** is the Lab's number: the share of the robot's 200 random plans that win.
- **Lab Anchor** is the Lab's "Lab A": the average Anchor kept by the robot's best plan and its "good" plan.

## 1. Summary for Mr. Scott

1. Drop S-76 and cap Rail Turrets at 3 on the field instead, like Golems and Spike Pits at 2. In the Lab that ends the Rail wall and keeps most levels near target, but Skyreach Bridge Expert stays easy for a strong player until its health goes up.
2. The robot puts a Rail in almost every plan it tries, so the Lab cannot show whether other towers matter. Have it also score a few simple named plans.
3. The Lab's battle rules match the real game: on the same defenses, kills agreed within about 1%. A few things outside the battle rules differ.
4. The cliff is real: every Expert roll is the same game, and one point of creature health can decide a kill. A little random creature health would smooth it.
5. In World 3, kills pay about as many crystals as reading, and more than reading for a struggling reader. Fire Foam (soon the Rift Crystal Launcher, same numbers) is one of the weakest towers; a Frost Totem by the Rift does its job far better.

## 2. Ranked recommendations

### R1. Drop S-76 and cap Rail Turrets at 3 (Question 3)

**What I found.** The Piercing Rail is the best purchase at every point in a level, and S-76 leaves that true. A field limit of 3 fixes the wall with one number, using a rule students already know.

Why the Rail carries, from the code:

- Nothing reduces Rail damage. `damageCreature` (the same lines in `CanvasBattleEngine.ts` and `sim.ts`) has no resist entry for the `'rail'` type, and `armorPierce` skips armor. Acid is the only other damage treated that way, and Acid cannot reach fliers. Every other type is cut by armor or a resist, and eight of the nine Skyreach Bridge creatures have armor.
- The Piercing Rail specialty adds damage (47 to 62), range (10.6 to 11.8), and up to three pass-through hits at 85%. The pass-through beam is 76 px wide and also hits creatures standing in front of the target (`proj < 16` is the only near limit).
- It reaches fliers and ties for the longest range in the game (11.8, with the Sharpshooter Tower). One Piercing Rail covers about a third of the Skyreach Bridge road (20 to 38% from the seven spots I measured).
- The price is ordinary: 580 crystals fully upgraded. A fluent reader in the Lab earns about 34 crystals a word on Skyreach Bridge with the Mega Forge and about 20 without it, so a full Piercing Rail is 17 to 29 words of reading, and kills pay about as much again (R9). ARSENAL.md's own price band for a "Super" defender (it lists the Railgun there) adds up to 72 to 91 words.

**Evidence** (Skyreach Bridge Expert; scratch copy; robot rows use Lab seeds 101, 202, 303, 404, so 800 random plans a row; plan rows use sim seeds 1 to 8).

Plans made of one tower type only, bought as fast as crystals allow:

| Only this tower | Break-even health (level is 0.35) |
|---|---|
| Piercing Rail | 0.51 |
| Rail Turret, level 3, no specialty | 0.25 |
| Shatter Coil | 0.24 |
| Tesla Storm Conduit | 0.22 |
| Ember Inferno Mortar | 0.17 |
| Archer Volley Tower | 0.15 |
| The other Tesla, Ember, Archer and Acid specialties | 0.12 or less |

Piercing Rails by count: 1 Rail 0.04, 2 Rails 0.225, 3 Rails 0.335, 4 Rails 0.425, 5 Rails 0.475, 6 Rails 0.51. Four Rails alone beat today's Expert and three alone fall just short. That is why 3 is the number.

Robot results for each change I tried:

| Change | Health | Random plans win | Best plan wins / Anchor | Rails in best plan |
|---|---|---|---|---|
| Today (24 seeds; 27% on the four seeds used below) | 0.35 | 26% | 100 / 100 | 4.3 |
| **Limit 3 Rails** | 0.35 | 24% | 100 / 100 | 3.0 |
| Limit 4 Rails | 0.35 | 25% | 100 / 100 | 3.2 |
| Limit 2 Rails | 0.35 | 19% | 100 / 99 | 2.0 |
| S-76 (pierce x0.6 per creature, +50 per extra Rail) | 0.34 | 1% | 100 / 71 | 3.5 |
| S-76, health lowered | 0.28 | 23% | 100 / 98 | 3.8 |
| Pierce x0.6 only | 0.35 | 1% | 100 / 88 | 4.5 |
| Pierce x0.6 only, health lowered | 0.30 | 24% | 100 / 99 | 4.8 |
| Pierce hits 2 creatures (today 4) | 0.35 | 0% | 95 / 53 | 3.2 |
| Pierce hits 2, health lowered | 0.28 | 33% | 100 / 99 | 5.0 |
| Narrow beam (36 px), only behind the target | 0.35 | 1% | 65 / 44 | 3.8 |
| Narrow beam, health lowered | 0.28 | 25% | 100 / 100 | 4.5 |
| Rails cannot hit fliers | 0.35 | 0% | 100 / 58 | 3.0 |
| Rails cannot hit fliers, health lowered | 0.28 | 5% | 100 / 99 | 1.8 |
| Piercing specialty costs 320 (today 200) | 0.35 | 14% | 100 / 90 | 5.0 |
| Piercing range 9.6 (today 11.8) | 0.35 | 18% | 100 / 97 | 4.5 |
| Piercing rate 0.6 (today 0.92) | 0.35 | 0% | 80 / 48 | 5.0 |
| No Rail Turret in the level | 0.35 | 0% | 0 / 0 | 0 |
| No Rail Turret, health lowered | 0.18 | 43% | 100 / 100 | 0 |

How to read it: every change that weakens the Rail's shot needs health lowered to bring ordinary plans back, and then the best plan holds 4 to 5 Rails again (3.8 for S-76). Claude found the same thing in `docs/balance-sweeps/2026-12-03-rail-foam.md` (at 0.28 the wall is perfect again). The cap is the one change that keeps today's health and changes what a good plan looks like. With the cap the robot's best plans hold 3 Rails plus Archers, a Gravity Snare, Acid, a Golem and a Tesla.

One row stands apart. With fliers taken away from the Rail, the best plan at 0.28 held 1.8 Rails and a real mix. Only 5% of random plans won there, because the robot's openings count on Rails for fliers (R2). That makes it the best candidate for a real Rail weakness later, and it cannot be judged fairly until the robot stops opening with Rails.

The cap on every level that has Rails (Lab seeds 101, 202, 303; 600 random plans per cell; one cell is good to about 4 points either way). Random plans win, today then with a limit of 3:

| Level | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| W2-L2 | 92 to 94 | 67 to 71 | 50 to 51 | 24 to 27 |
| W2-L3 | 87 to 90 | 60 to 71 | 37 to 47 | 26 to 27 |
| W2-L4 | 91 to 93 | 54 to 58 | 50 to 57 | 28 to 22 |
| W2-L5 | 91 to 85 | 57 to 49 | 49 to 40 | 30 to 31 |
| W3-L1 | 91 to 91 | 55 to 70 | 44 to 54 | 22 to 11 |
| W3-L2 | 93 to 92 | 59 to 42 | 43 to 36 | 23 to 11 |
| W3-L3 | 91 to 89 | 67 to 59 | 50 to 51 | 26 to 23 |

Seven of 28 cells move 10 points or more, four up and three down. Some Hard and Normal cells get easier with the cap, and I did not find out why. The best plan wins 87 to 100% in every capped cell (100% in 21 of 28), the same range as today. Compare Claude's game-wide pierce test in the same sweep file: all six Expert cells fell to between 0 and 14, and W3-L1 Expert became unwinnable.

Retune probes with the cap (3 seeds each): W3-L1 Expert gives 11% at today's 0.40 and 24% at 0.37. W3-L2 Expert gives 11% at today's 0.30, 20% at 0.28 and 33% at 0.26. W2-L4 Expert gives 22% at today's 0.39 and 29% at 0.37. The retunes are small.

What the cap does not do:

- Three Rails are still in every best plan. The cap ends the wall, and the Rail stays required. Making it optional needs the Rail to lose something (the flier row above, and R10 item 1).
- It does not make Expert hard for a strong player. See R6.

**How sure.** High that the cap ends the wall and that S-76 leaves Rails as the core once health is retuned. Medium for the game-wide table (3 seeds per cell). I did not play it; Mr. Scott and his son should judge the feel.

**Size of change.** Small. One entry, `rail: 3`, in `DEFENDER_FIELD_LIMITS` in `src/balance/sim.ts`. The engine already imports that constant (`getDefenderLimitToast`) and the robot already reads it (`canAddDefenderType`), so game and Lab stay in step with no new rule. The limit toast already has a general wording. I checked this in the real engine: with the entry set in memory, `placeDefender` refused the fourth Rail. Add the count to the Rail card if wanted. Then a normal retune pass on about seven cells. S-76 touches five files and adds a pricing rule that exists nowhere else in the game.

**How Claude can test it first.** In the scratch copy set `DEFENDER_FIELD_LIMITS.rail = 3`. Run `allcells.ts` on W2-L2 to W3-L3 with `LABSEED` 101, 202 and 303 before and after, and compare with the table above. Run `rail_stack.ts` with `PLANS=wall6`; the sim should refuse the fourth Rail and log "Field limit reached for rail (max 3)". Then Mr. Scott and his son play Skyreach Bridge Expert.

### R2. The robot only tries Rail plans. Add measures that do not depend on its habits (Questions 2 and 6)

**What I found.** "Random plans win" counts how often the robot's own plan writer wins. That writer is far from random, and on Rail levels most of what it writes is three hand-written openings modeled on Mr. Scott's play. The number is steady from run to run, yet it says little about a student's first try, and it cannot show whether a tower other than the Rail matters.

**Evidence.**

- Across all seven Rail levels and four difficulties (3 seeds each), 16,795 of 16,800 random plans contain a Rail. On Skyreach Bridge Expert (24 seeds, 4,800 plans) 83% hold five or more, and only 15 hold fewer than two (none of those won). Test 44 found that every winning robot plan uses 3 or more Rails. That is true because nearly every plan the robot writes does.
- Cause in `src/balance/bot.ts`, `generateRandomGenesMrScott`: when the level has a Rail, 65% of plans start from one of three openings (one Piercing Rail plus an Archer; up to four Rails plus a Gravity Snare; "Mr. Scott's layout" of Rails along the first 45% of the road, Volley Archers along the last quarter and Gravity Snares between the Rails). After that, `getTowerEffectiveness` multiplies Rail and Acid by 1.45 and again by 1.25 against armor, and `pickWeightedCounterType` takes the top score most of the time. In World 3 nearly every creature is armored, so it keeps adding Rails. `chooseDefaultSmartSpec` in `sim.ts` always picks Piercing when spare crystals upgrade a Rail.
- I switched off only those three openings and left the game alone. Random plans win fell from 27% to 2% on Skyreach Bridge Expert, 30% to 2% on W2-L5 Expert, 23% to 2% on W3-L2 Expert, and 50% to 16% on Skyreach Bridge Hard (same seeds before and after). The number the levels are tuned to is mostly "how often do Mr. Scott's own openings win."
- Test 42 already showed the same weakness from the other side: one robot rule (S-71) moved W1-L2 Normal from 66 to 52 with no change to the game.
- With the Rail removed from the level, the robot wins 0 of 800 random plans on Skyreach Bridge Expert and its best plan wins 0%. The same happens on W2-L5 Expert and W3-L2 Expert (2 seeds each). Skyreach Bridge without Rails: Hard 2% (today 50), Normal 5% (today 67), Easy 42% (today 91). A caution on these: without its Rail openings the robot buys Archers in only one plan in eight, so a person may do better than the robot here. My best hand-made plan with no Rails broke even at 0.25.
- The robot's habit hides better plans from its own search. At health 0.48 its best plan won half its rolls with no limit and every roll with a limit of 3 Rails (2 seeds each). Every capped plan is also legal with no cap, so the search missed it. Six Piercing Rails placed by hand break even at 0.51, which also beats the robot's best. Treat "best plan" as a floor.
- Simple named plans tell a different story from the random-plan number. Skyreach Bridge, break-even health as a multiple of today's health, 16 sim seeds, each difficulty's own reader:

| Named plan | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| A. Ten Archers along the road | 0.41 | 0.45 | 0.40 | 0.34 |
| B. One of each tower | 0.97 | 0.61 | 0.63 | 0.50 |
| C. The three newest (Foam, Acid, Gravity) | 0.16 | 0.09 | 0.13 | 0.11 |
| D. What the Intel cards say (2 Rails, Frost, Ember, Foam, Golem, Tesla, Acid, 2 Archers) | 1.29 | 0.82 | 0.71 | 0.64 |
| E. Kill box (Golem, 3 Teslas, 3 Embers) | 1.19 | 1.05 | 0.90 | 0.71 |
| F. Six Piercing Rails | 2.38 | 1.82 | 1.79 | 1.46 |

A plan wins when its number is above 1. The Lab says 91% of random plans win Easy, yet "one of each tower" wins only 38% of Easy games, and the plan the game's own Intel cards describe loses Normal every time. Only the Rail wall wins Hard and Expert. These six are my own guesses at student plans; Mr. Scott knows better what his students build.

**What to do.**

1. Keep "random plans win" for comparing a level with itself before and after a change. Stop reading it as tries to win.
2. Add a **plan ladder** to each Lab row: four to six named plans per level, fixed in a file, each reported as break-even health over today's health. Suggested targets to start: Easy lets "one of each" win, Normal lets the Intel-card plan win, Hard needs a planned kill box, Expert needs the best plan. It costs seconds per level and does not move when the robot changes. ARSENAL.md already asks for two of these checks (Archers alone must lose; "a typical reader who builds the matching defenders must win most runs"). Plan D is the second one, and it fails Normal today.
3. Add two automatic checks before any new level ships. **Single-tower check:** a plan built from one tower type must lose on Hard and Expert. **Leave-one-out check:** take one tower type out of the level at a time; the best plan must still win at every difficulty and random plans win should keep at least half its value. Skyreach Bridge fails both today because of the Rail.
4. Take the three Rail openings out of the random pool, or report them as their own row.

**How sure.** High for the counts and the switch-off test. Medium for the ladder as a stand-in for students; it needs Mr. Scott's eye.

**Size of change.** Lab only: a plan file per level and about 100 lines in the Lab. No game change.

**How Claude can test it first.** Everything above runs today on the scratch copy with `simulateBattle` and a list of fixed plans (the way `rail_stack.ts` does). The six plans and their spots are in section 3.

### R3. The battle rules match. Keep them matched by test now, and by one shared engine before World 4 (Question 1)

**What I found.** I ran the real `BattleEngine` class from `CanvasBattleEngine.ts`, unmodified, in Node with a stand-in canvas, and played the same pre-built defenses in it and in `sim.ts`. The battle rules agree. Reading the two files block by block, I found the same rules for damage, armor, resists, targeting order, Rail pierce, Tesla chains, Golem holds, Spike, Gravity, Frost, Foam, Acid, Regen, Splitters, the Weaver, the Iron Warden, Gale Wraith dashes, hero power effects, wave spawning and health scaling.

**Evidence** (Skyreach Bridge Expert, 30 seeds each, same 0.05 second step, no hero powers, four defenses that between them use all ten defenders and every specialty):

| Pre-built defense | Health | Kills, sim | Kills, engine |
|---|---|---|---|
| 1. Six Piercing Rails | 0.70 | 190.9 | 191.0 |
| 1. Six Piercing Rails | 0.75 | 185.0 | 186.7 |
| 2. Archers, Embers, Teslas, Rails | 0.25 | 215.4 | 214.8 |
| 2. Archers, Embers, Teslas, Rails | 0.30 | 197.2 | 197.7 |
| 3. Frost, Foam, Acid, Golems, Spikes, Gravity, with two Rails, an Ember and a Tesla | 0.40 | 219.0 | 220.5 |
| 3. The same | 0.50 | 203.6 | 204.1 |
| 4. All ten defenders at levels 1 to 3 | 0.15 | 208.9 | 207.6 |
| 4. The same | 0.20 | 167.3 | 166.7 |

Anchor loss lands in the same waves, and wave lengths agree within about a second (1.5 at most). Four more defenses built around the Glacier Totem, the Stasis Anchor, the Gravity pull and Golems agreed within 1% as well. Kill crystals plus the wave bonus agree to the crystal (83, 145, 174, 239, 284, 346, 399 by wave). Forge pay in `RuneForgePanel.tsx` (`currentPayout`) matches the sim's reading model, and the Rift Lock rule in `metrics.ts` matches too. Defense 3 wins 87% of games in the sim and 100% in the engine at 0.40; item 4 below explains that.

Differences I found, largest first:

1. **Mega Forge blast.** `triggerMegaBlast` in the engine does 25 damage to every creature on the field each time a student reads 8 words in a row cleanly. The sim reads only between waves, so it never fires during a battle. A fluent student who keeps reading through a wave gets it. With one blast every 24 seconds in the real engine, kills rose 2% for defense 2, 6% for defense 3 (which went from 0% to 50% wins) and 15% for defense 4. The Rail wall gained nothing. The blast is also worth far more on low-health cells: 25 damage is most of a Wave 1 Rime Hound on Expert (31 health).
2. **The Playtest buttons Mr. Scott uses.** "Fluent" pays one full round of clean words per click and, as its label says, does not launch the wave (`onSimulatedRound` counts words toward the next wave only while a wave is running). Clicks between waves are unlimited. Each click also charges all three hero powers by a full round of words, deals its words evenly across the Rift Locks (so locks can fill faster than in real reading), and fires the Mega blast if a wave is running. His test income equals the Lab's only if he clicks exactly once per wave. S-77, written while this review ran, replaces these buttons with one-word buttons that run through the real word code. Once it is built, this difference goes away.
3. **Speak pay.** The Lab always pays the speak rate (18 per clean real word). A student in tap mode earns 12. In my named plans that lowered break-even health by 4 to 12%.
4. **Timers between waves.** The Glacier freeze, Stasis freeze and Gravity pull timers keep running in the game while the student reads; the sim carries them over. This moved defense 3 from 87% to 100% wins in the engine at its break point and had no visible effect on the others.
5. **Building on lava and water.** The game refuses spots by reading the painted map (`sampleTerrainHazard`). The sim and robot have no such rule. By my reading of the map files the game would refuse 7 of the robot's 35 tower spots on W2-L5, 4 on W1-L2, 2 each on W2-L3 and W2-L4, 1 on W1-L5, and none on W3-L2 or W3-L3 (W3-L1 shows none or two, depending on how the image is shrunk). This is an estimate from the images and should be checked in the real game.
6. **Frame rate and the 2x button.** The game's step follows the frame time; the sim uses 0.05 seconds. In the engine at 60 frames per second and at 2x speed, kills moved by 3% at most.
7. **Numbers in the data that the code ignores, in both copies.** Rally is listed as `haste: 1.25` and the code doubles the fire rate. Meteor is listed as `radius: 3.5` (91 px) and the code uses 195 px. The Golem lists `respawn: 14` and `regen: 2`, and the Mountain Golem's card promises "rebuilds faster" with `respawn: 9`; the code uses 10 seconds and 8% a second for every Golem.

**What to do.**

- **Now, no Studio change:** keep a side-by-side check. After each sync, play four fixed defenses in the real engine and in the sim over 20 seeds and require kills within 2%. My harness for this is described in section 3. It needs no browser and no web server.
- **Before World 4:** let the Lab drive the real engine so the rules exist once. With drawing skipped, the real engine ran a battle in 16 to 19 ms against the sim's 10 to 14 ms for the Rail wall, and 108 to 127 ms against 75 to 80 ms for defense 3 (three timings). That is about one and a half times the sim's time, which is fast enough. The engine needs a `headless` option (no canvas, no drawing, no sound, a seeded random source for creature lanes, a fixed step) and a public step method. Meteor damage lives in `stepEffects`, so the headless step must include it. `sim.ts` keeps its reading model, its plan buyer and its reports, and loses its copy of the battle (about 1,000 lines).
- If that is too large for one prompt, a smaller first step is one shared file for the pure pieces (`damageCreature` math, `sortTargetsByPriority`, Rail and Tesla target picking, the wave spawn list), checked by the side-by-side test after each move.
- Decide items 1 and 3 as modeling choices: add a "reads during waves" reader to the Lab and a tap-mode column. S-77 takes care of item 2.

**How sure.** High that the battle rules match today. Medium on the size of each listed difference (each was measured on a few defenses on one level).

**Size of change.** The check is Claude-side only. The headless option is a medium Studio change that removes code.

**How Claude can test it first.** Run the side-by-side check on every synced build. Before the headless prompt, confirm in a scratch copy that `allcells.ts` rows are unchanged when the Lab calls the engine.

### R4. Why balance is cliff-like, and how to soften it (Question 4)

**What I found.** The cliff is real and has three causes that stack. The 8-roll sample is a small part of it.

1. **Every Expert roll is the same game.** The Expert reader never misses, so a roll changes only which words come up and where each creature walks within 10 px. At health 0.35 the six-Rail wall ended with exactly 13 Anchor in 16 of 16 rolls. Eight rolls on Expert are close to one roll.
2. **Whole-number kills.** All creatures of a type have the same health, and a Rail hit is a fixed amount. Whether a creature dies in one hit or two flips at an exact health, for every creature of that type, in every roll.
3. **One kill zone and a 20-point Anchor.** When a clustered defense falls behind, everything that passes it walks to the Anchor, and a few leaks at 2 to 4 Anchor each end the level.

**Evidence** (Skyreach Bridge Expert, six Piercing Rails bought as fast as crystals allow, 32 sim seeds for win rates and 16 for the per-wave numbers):

- Today's rules: 97% wins at 0.51 and 0% at 0.52. Wave 1 costs exactly 7 Anchor in every roll from 0.35 to 0.53. Wave 2 costs about 7 at 0.51 and all 13 that remain at 0.52.
- S-76 rules: 100% wins with 66% Anchor at 0.33, 84% with 20% at 0.34, 31% with 4% at 0.35. This matches Claude's 8-roll numbers (100, 88, 25), so the sample was fine. Wave 1 costs 1 Anchor at 0.33 and 7 at 0.34 in every roll. The cause is one creature: a Wave 1 Gale Wraith has 61 health at 0.33 and 63 at 0.34, and a Piercing Rail hit does 62. When I lowered the Wraith's base health from 165 to 162 at 0.34, Wave 1 loss went back to 1 and the wall kept about 12 Anchor in place of 5.
- A mixed plan (3 Rails, a Golem, 2 Teslas) fades over five steps: 100% at 0.42, then 88, 69, 34, 13, 3% at 0.47.
- With each creature's health varied at random by up to 8% either way, today's wall fades too: 100% at 0.47, then 97, 97, 81, 66, 50, 22, 3% at 0.54.

**What to do.**

- Add a small random spread to creature health (about 8% either way) in the game and the Lab together. It removes cause 2 and most of cause 1, and it makes Lab rolls mean something on Expert.
- Tune Expert on a smooth signal: break-even health, or Anchor lost per wave, in place of win or lose over 8 rolls.
- Expect a sharp edge for any plan built around one kill zone. Wave lists that reward a second line of defense soften it.

**How sure.** High on causes 1 and 2 (shown directly). Medium on how much the health spread helps across levels (one plan, one level).

**Size of change.** Small: one line where creatures spawn (`spawnCreature`), in both copies, or once after R3.

**How Claude can test it first.** Add the spread in the scratch `sim.ts` (`spawnCreature`), rerun `rail_stack.ts` with `PLANS=wall6`, `SEEDS=32` and `BAL` from 0.44 to 0.58 in 0.01 steps, and compare with the two curves above. My curves came from `plans.ts`, which buys the same six Rails as fast as crystals allow.

### R5. Are the samples big enough? (Question 5)

**What I found.** For "random plans win," 200 plans is too few for Expert's narrow band, and 8 seeds is enough. The best-plan numbers are steady on Expert and noisy elsewhere. The "good plan" and the Anchor grades from one seed are close to noise.

**Evidence** (24 Lab seeds, 101 to 2424, per cell, robot unchanged):

| Cell | Random plans win: mean, spread across seeds | Best plan Anchor, 5 Lab rolls | Best plan Anchor, 30 fresh rolls | "Good plan" Anchor: mean, lowest to highest seed |
|---|---|---|---|---|
| W3-L3 Expert 0.35 | 25.9, from 21 to 35.5 | 99.8 | 98.7 | 94.6, from 76 to 100 |
| W3-L2 Expert 0.30 | 20.0, from 15 to 24 | 98.1 | 95.5 | 75.9, from 54 to 94 |
| W3-L3 Hard 0.31 | 46.3, from 37.5 to 54 | 99.3 | 97.7 | 97.4, from 86 to 100 |
| W2-L5 Normal 0.56 | 55.8, from 51.5 to 62 | 96.2 | 92.3 | 81.2, from 42 to 97 |

- The seed-to-seed spread of "random plans win" is 2.5 to 3.6 points, which is what 200 coin flips give. One seed is good to about 5 to 7 points either way, four seeds to about 3, eight seeds to about 2. The Expert green band is 4 points either way (`ANY_PLAN_WIN_TARGETS` in `labTypes.ts`), so one seed cannot place an Expert cell. The note in `archive/BALANCE-RESULTS-ARCHIVE.md` that "a single Lab run is now enough to judge random plans win" holds for the 10-point bands of Easy, Normal and Hard only.
- The Lab Anchor for W2-L5 Normal ranged from 69.5 to 97.5 across seeds. The ramp grades (green within 5, yellow within 10) cannot be read from one seed.
- The best plan is chosen from the top six by its average on the five Lab rolls and is then reported on those same rolls, and one of the five is the roll it was found on (`evalMultiSeed` in `bot.ts`). On fresh rolls its Anchor is 1 to 4 points lower.
- The "good plan" is the 75th percentile of all 380 plans tried, and 180 of those are small changes to the top 20. It is closer to "a typical refined plan" than to a good first try.
- W3-L2 Expert averages 20.0% over 24 seeds against a target of 25.3, just outside its green band.

**What to do.** Pool 8 seeds for any Expert decision (Claude already does this for new waves; make it the rule for retunes too). Report best and good plans on 20 or more fresh rolls. Grade Anchor on the pooled number only.

**How sure.** High.

**Size of change.** Lab reporting only.

**How Claude can test it first.** Rerun any cell with `diag2.ts` over two different sets of 8 seeds and compare.

### R6. Skyreach Bridge cannot meet the Expert reference at any health (Questions 2 and 3)

**What I found.** Mr. Scott's Expert reference (WORLD3-PLAN.md, set on Stonewatch Pass; `EXPERT_CEILING` in `labTypes.ts`) asks for three things at once: random plans win 19 to 25%, the best plan wins at least 90%, and the Lab Anchor is 70 to 85%. The World 2 Expert cells and W3-L2 meet all three or come close. Skyreach Bridge and W3-L1 do not: where their random plans win about 25%, the Lab Anchor is 92 to 97%. On Skyreach Bridge no health number fixes that, because where the Lab Anchor falls into the band, random plans win under 10%. That gap is why he and his son win Skyreach Bridge Expert easily while its Lab row looks on target.

**Evidence.**

- Lab Anchor on Expert today (3 seeds each; 24 seeds for the last two): W2-L2 77, W2-L3 80, W2-L4 82, W2-L5 86, W3-L1 92, W3-L2 87, W3-L3 97.
- Skyreach Bridge by health: 0.35 gives random plans 26% and Lab Anchor 97. Claude's S-73 sweep (8 rolls) gives 9% and 84 at 0.40. My run at 0.42 gives 4% and 58 (2 seeds).
- The cause is the distance between ordinary plans and the best plan. Six Rails placed by hand break even at 0.51, which is 46% above today's health, and the robot's best plan still wins every roll at 0.42 with 96% Anchor.
- The cap in R1 does not close the gap by itself. With a limit of 3 Rails at 0.35 the Lab Anchor is still 95 (4 seeds).
- STATUS.md has an Expert hero power item on hold for this. Hero powers are a small part of the gap. With hero powers switched off, break-even health for four fixed plans on Skyreach Bridge Expert fell by 0 to 5% (16 seeds: six Rails 0.51 both ways; three Rails 0.335 to 0.32; three Rails with a Golem and two Teslas 0.45 to 0.43; the kill box 0.25 both ways).

**The decision for Mr. Scott.** For Skyreach Bridge and W3-L1, one of the measures has to lead. Choice A keeps random plans near 25% and accepts that a strong player keeps almost all the Anchor. Choice B sets health from the Lab Anchor band (near 0.40 on Skyreach Bridge) and accepts that fewer than 10% of the robot's ordinary plans win. My suggestion is B, judged with the plan ladder from R2, because "random plans win" is the shakier of the two measures. Do R1 first, because the cap changes the best plan.

**How sure.** High on the numbers. Medium on W3-L1, where I ran the robot and no hand plans.

**Size of change.** A choice of which measure leads, then a retune of two Expert cells.

**How Claude can test it first.** With the cap in a scratch copy, sweep Skyreach Bridge and W3-L1 Expert upward with `diag2.ts` (8 seeds) until the Lab Anchor reaches 75 to 85, and report where random plans and the ladder plans land. With the cap, the best plan on Skyreach Bridge still won every roll at 0.48 with 59% Anchor (2 seeds), so there is room.

### R7. Is the robot a fair Mr. Scott? (Question 6)

**What I found.** Only on Expert, and only for Rail plans.

- **Reader.** The Lab plays Hard with an 80% reader and Normal with a 60% reader (`TARGET_ACCURACY_BY_DIFF`). Mr. Scott often tests with the Fluent button, a 100% reader. Random plans win at the same health, Lab reader then fluent reader (3 seeds): W1-L4 Hard 43% then 88%; Skyreach Bridge Normal 67% then 98%; Skyreach Bridge Hard 50% then 65%; W3-L1 Hard 44% then 57%. His easy wins on Normal and Hard with Fluent income are what the Lab predicts for a fluent reader and say little about the cell's own reader. His "Steady" button is the closer match for Normal. After S-77, pressing "1st try" for every word is the same 100% reader.
- **Income.** See R3 item 2. His playtest notes in `archive/BALANCE-RESULTS-ARCHIVE.md` end with 160 to 953 crystals unspent, while the robot spends everything.
- **Build order.** Upgrading one tower fully before buying the next matters a great deal. The same six Rails break even at 0.51 bought tall and 0.36 bought wide.
- **Placement spots.** The robot picks from 35 tower spots per level, at least 62 px apart and no more than 156 px from the road (`samplePlacementSpots`), plus 15 trail spots. With 110 spots, 48 px apart and up to 200 px out, its best plan on Skyreach Bridge Expert at health 0.48 went from winning half its rolls with 14% Anchor to winning all with 73% (2 seeds). The same test on W3-L2 at 0.36 showed no gain. So the spot list hides stronger layouts on at least one tight map.
- **Support towers.** The robot buys Frost in 32% of its Skyreach Expert plans and Frost shows up in only 8% of the winners, which reads as "Frost is bad." In a fixed test a Blizzard Totem by the Rift was the strongest partner for three Rails (R8). The robot places a Frost Totem the way it places any tower, by how much road the spot covers or how close it is to its kill box, so it rarely tries the placement that works.
- **Plan size.** The robot stops at 12 to 16 towers. Allowing 12 to 14 more changed little on W1-L4 Hard or Skyreach Bridge Expert. His World 1 builds of about 39 level-1 towers are larger still; the fluent reader above explains those wins.
- **His kill box** (Golem at the bridge with Teslas and Embers) breaks even at 0.25 on Skyreach Bridge Expert in my hand-made version. The robot's own best plan without Rails also wins at 0.25, so the robot already knows that idea. Without Rails it falls short at 0.35.

**What to do.** Record which Playtest buttons he pressed, and how many per wave, with every playtest note. Add a fluent-reader row for Normal and Hard to the Lab report when the note being compared came from Fluent play. Raise the spot count to about 100 and let support towers be placed "just ahead of the damage towers." After R2, drop the hand-written openings.

**How sure.** High on the reader gap. Medium on spots (2 seeds, mixed result). Medium on support placement.

**Size of change.** Lab only, plus a habit for playtest notes.

**How Claude can test it first.** `diag2.ts` with `ACC=1.0` on the Hard and Normal cells he has played. For spots, raise the three numbers in a scratch `bot.ts` (`clampedTarget`, the 62 px gap, the `offsets` list) and rerun `diag2.ts` at a health where today's best plan struggles.

### R8. Which defenders are too strong or too weak for their price (Question 7)

**What I found.** By the Lab, the Piercing Rail specialty is far too strong for its price, Fire Foam is one of the weakest towers for its price (Mega Splatter mid-road added nothing in either test), and Frost is better than the robot's results suggest. The robot's "which towers do winners use" numbers are a poor guide here because of R2 and R7, so I measured each tower by adding it to a fixed defense.

**Evidence** (Skyreach Bridge Expert, pre-built so money and timing are out of the picture, no hero powers, 8 sim seeds; break-even health):

| Add one tower to three Piercing Rails (0.320 alone) | Break-even |
|---|---|
| Blizzard Totem by the Rift | 0.440 |
| Glacier Totem by the Rift | 0.415 |
| A fourth Piercing Rail | 0.405 |
| Tesla Storm Conduit, Blizzard Totem or Quake Golem, mid-road | 0.365 |
| Shatter Coil | 0.355 |
| Glacier Totem, Melt Jet, Mountain Golem, Tar Pit, mid-road; Wildfire Foam by the Rift | 0.350 |
| Overcharge Beam, either Ember, either Archer, Wildfire Foam, Blade Pit, mid-road; Mega Splatter by the Rift | 0.335 |
| Caustic Cloud, Singularity Well | 0.330 |
| Stasis Anchor | 0.325 |
| Mega Splatter mid-road | 0.320 (adds nothing) |

The same test on a base of two Storm Conduits and two Inferno Mortars (0.140 alone, at a higher price than three Piercing Rails) ranks them the same way: Blizzard 0.210, Piercing Rail 0.200, Mega Splatter 0.140.

- **Piercing Rail.** Three of them (1,740 crystals) hold 0.32. Two Storm Conduits and two Inferno Mortars (2,030 crystals) hold 0.14. In the real engine each Piercing Rail shot in the six-Rail wall hit 1.7 creatures on average at today's health and 2.0 at twice the health, so the specialty step roughly doubles the tower for 200 crystals.
- **Fire Foam.** S-78 renames it the Rift Crystal Launcher (Wildfire Foam becomes Ember Crystals, Mega Splatter becomes Crystal Bloom) and keeps every number, so this finding carries over. Its burn will start 2 seconds late, which can only make Ember Crystals weaker than the Wildfire Foam I tested. A Frost Totem costs less (385 against 455 fully upgraded), slows everything in a ring including fliers, and added three to eight times as much by the Rift. Reasons in the code: Foam aims at the creature farthest along and its splash is 44 to 83 px, while creatures spawn 140 to 390 px apart, so it mostly re-coats the front creature. It cannot touch fliers. Its slow (0.5) is the same as Frost's and the two do not add. It also does not stop a Gale Wraith's dash, because the dash check reads `slowTimer`, which foam never sets. The Wraith is the most common creature on Skyreach Bridge, and its Intel card says a cold Wraith cannot dash. I tried five foam changes in the scratch copy: stopping the dash, slow 0.7, Blizzard's range, double fire rate, Wildfire burn 30. Each alone added 0.015 or less mid-road. All five together brought Wildfire to 0.380. Aiming at creatures not yet coated added 0.010 to 0.015.
- **Golem and Spike Pit.** A Quake Golem is a fair buy on Skyreach Bridge and a Blade Pit a weak one. I ran one layout on W1-L4 Expert, where a single Golem added little, a Tar Pit more, and Frost the most. I did not find the Golem plus Spike box too strong under today's limits of two each, with low confidence.
- **Weak for their price here:** Stasis Anchor, Overcharge Beam, Sharpshooter, both Ember specialties (eight of nine Skyreach creatures have armor, and two also resist fire), Blade Pit, Caustic Cloud.

**What to do.** Do R1. Give Foam (the Rift Crystal Launcher) a job Frost cannot do; that is Mr. Scott's design call, and the add-one test above will score any idea in a minute. Raise the Piercing specialty's price only after the cap is in and retuned. Have Claude run the add-one test for each new defender before its numbers go in a prompt.

**How sure.** Medium to high for the ranking on this level. Low for World 1 (one layout).

**Size of change.** None until Mr. Scott picks a direction for Foam.

**How Claude can test it first.** The add-one test: `simulateBattle` with `overrideStartCrystals` set very high, a base plan, one added tower, and a search over `overrideBalanceScale` for the highest value that still wins half of 8 seeds.

### R9. Kills now pay about as much as reading (Questions 1 and 8)

**What I found.** Mr. Scott's decision of November 27 says reading is the main income and "a few crystals per kill and a small wave-clear bonus are fine." That still describes World 1. It has drifted since, because waves grew and reading pay stayed the same. In World 3 a game where every creature dies pays about as many crystals from kills as from reading, and more than reading for the Lab's Easy and Normal readers. The game and the Lab agree on kill pay to the crystal (R3), so this is a design question.

**Evidence.** Share of the crystals earned during a level that come from kills plus the wave bonus. Every creature dies; each cell uses its own Lab reader; 6 sim seeds; start crystals are left out; Rift Lock bonuses count as reading.

| Level | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| W1-L1 | 44% | 35% | 25% | 22% |
| W1-L2 | 51% | 36% | 31% | 25% |
| W1-L3 | 52% | 39% | 32% | 28% |
| W1-L4 | 56% | 42% | 29% | 32% |
| W1-L5 | 59% | 45% | 38% | 35% |
| W2-L1 | 62% | 47% | 39% | 35% |
| W2-L2 | 63% | 49% | 41% | 39% |
| W2-L3 | 64% | 53% | 43% | 40% |
| W2-L4 | 67% | 57% | 53% | 50% |
| W2-L5 | 71% | 55% | 50% | 48% |
| W3-L1 | 77% | 69% | 62% | 59% |
| W3-L2 | 74% | 57% | 54% | 51% |
| W3-L3 | 69% | 55% | 50% | 47% |

- In crystals, Expert: W1-L1 pays 1,362 from reading and 200 from locks against 286 from kills and 150 from wave bonuses. Skyreach Bridge pays 1,676 and 200 against 1,425 and 245. W3-L1 pays 1,675 and 200 against 2,423 and 245.
- Reading pay per level is nearly flat across the game (about 1,000 to 1,700 crystals). Kill crystals on Expert grew from about 290 to between 1,400 and 2,400.
- The Easy column is highest because a weaker reader needs more waves to fill the Rift Locks (about 11 waves against 7 on Skyreach Bridge), and every extra wave pays kills.
- Kill crystals carry real weight in every plan. With kill crystals halved, break-even health for my named plans fell 6 to 22%. With them removed it fell 16 to 38%.
- ARSENAL.md section 3 still says "kill income stays off" and prices Worlds 4 to 8 in words of reading.

Two cautions. A game that leaks earns fewer kill crystals, so real games sit a little under these shares. The sim reads only between waves; a student who keeps reading during a long wave earns more from reading than the Lab shows.

**What to do.** This is Mr. Scott's call. If today's mix is what he wants, change nothing and correct ARSENAL.md. If reading should stay the main income the way World 1 has it, scale the crystals paid per kill by level so the share stays near a quarter to a third on Expert, and retune. Either way, have the Lab print this share in every row so it cannot drift unseen.

**How sure.** High on the shares. They come from the sim's own per-wave fields, and the engine paid the same kill crystals to the crystal.

**Size of change.** One Lab column if nothing changes. If kill pay is cut: a per-level multiplier on kill crystals in the game and the sim, then a retune of World 2 and World 3. On Skyreach Bridge, halving kill crystals brought the Expert share to about a third and moved random plans win from 26% to 14%; health 0.31 restored it (26%). Normal went from 67% to 44%; health 0.42 restored it (65%). Those runs used 3 seeds.

**How Claude can test it first.** Sum `crystalsFromReading`, `crystalsFromLocks`, `crystalsFromKills` and `crystalsFromWaveBonus` from the wave records `simulateBattle` returns, for any plan that kills everything. To try a cut, halve `shards` on every entry of `CREATURES` in the scratch copy and rerun `allcells.ts`.

### R10. The plan for Worlds 4 to 8 (Question 8)

**What I found.** The trait idea in ARSENAL.md is a sound way to force mixed defenses, with four conditions. The built game has already broken the first one, and the Rail is the result.

1. **Every damage type needs something that stops it, and every defender needs a stated limit.** ARSENAL.md says Pierce is weak against Armored and Shielded. The built Rail ignores armor, is resisted by nothing, hits fliers and ties for the longest range. Before World 4, write one "cannot do" line into the data for every defender and have the Lab check it.
2. **Give every defender a field limit from the start**, stored with the defender in `DEFENDERS`. R1 shows a limit works where price and damage changes did not. With Gear Up (8 defenders per level), limits also make the choice of 8 matter.
3. **Check every new level three ways before its prompt is written** (R2): single-tower plans lose on Hard and Expert, the level is still winnable at every difficulty with any one tower removed, and no tower takes more than about half the crystals in the top 20 plans. ARSENAL.md already asks that Archers alone must lose. This widens it to every tower.
4. **Keep immunities partial, or limit how much of a wave is immune.** Fireproof, Grounded and Mirror are written as "does nothing," and Phase lets only two damage types through. With 8 of 50 defenders in a loadout, one wrong pick could make a level unwinnable. A floor like today's 22% damage, or a rule that immune creatures are under a third of a wave, lets a wrong pick cost Anchor in place of the whole level. Change the fairness rule from "at least one counter that is already unlocked" to two counters, plus the leave-one-out check.

Other points:

- **Camo and the Sentinel Lens (W3-L4).** STATUS.md calls camo "a natural check on Rail walls." If the Lens lets every tower in its ring see camo, the answer becomes one Lens plus the same wall. Test that in the scratch sim before writing the prompt. The cap in R1 does not depend on it.
- **Prices.** By ARSENAL.md's own bands the Railgun class costs 72 to 91 words. The built Piercing Rail costs 17 to 29 (R1), and about half of a World 3 level's crystals come from kills (R9). Settle R9 before pricing World 4.
- **Intel cards.** The Skyreach Bridge cards name the Rail Turret in the answer for five of nine creatures. The card plan should win Normal (R2, plan D); today it does not. Make "the card plan wins Normal" a Lab check, since reading the card is the point.
- **Creature speed depends on the map.** Creatures move a fixed share of the road per second (`pathUnitFactor` in the engine and `PATH_UNIT_FACTOR` in the sim, both 0.055), so a creature with speed 1 walks 97 px a second on W1-L2 (1,758 px of road) and 183 px a second on W3-L2 (3,322 px), while tower ranges are in px. That is a large part of why the new Stonewatch Pass map, with its road almost twice as long as Dawnbreak Terrace's, needed Expert health near 0.30 where the old map had 0.43. With more than one rift opening in World 4, creatures on a short road would crawl. Give new levels speed in px per second before then.
- **Flat damage against scaled health.** Meteor (55) and the Mega blast (25) are fixed while creature health is scaled by difficulty and `balance` together, from about 8% of the listed health (W3-L2 Easy) to 105% (W1-L1 Expert). Those powers swing by a factor of ten in strength between cells. Scale them with the cell.
- **Teaching the robot.** Replace its hand-written lists (`getTowerResistAgainst`, `isHeavyArmorAnswerGene`, `canTowerDamageAir`, the Rail openings) with one table worked out from the game's own damage function: damage per second of each defender level against each creature, with range, armor, resists, traits and air included. New defenders and traits then need no robot edits. For Gear Up, have the robot choose its 8 from that table and report both "robot's 8" and "Recommended 8."
- **One copy of the rules first** (R3). Forty more defenders and eighty more creatures in two hand-kept copies, plus the robot's lists, is where drift will come from. Move special creature behavior out of `if (cr.type === 'weaver')` blocks and into data.

**How sure.** Medium. This is design advice drawn from the Skyreach Bridge results.

**Size of change.** A planning change before World 4, plus the Lab checks.

**How Claude can test it first.** Run the three checks on the built levels now; they show what a failing level looks like.

### R11. Speech checking (lower priority)

**What I found.** The checker is much stricter than it was on November 30 and fair to correct readings, on the only recordings that exist. There are no saved tries for World 2 or World 3 patterns, so I cannot say whether a later level is still too easy.

**Evidence.** I replayed Mr. Scott's 150 saved tries (W1-L1 to W1-L3, his own marks and notes) through today's `scoreAzureWord`. He marked 141 of them. Wrong readings accepted: 24 of 54 then, 8 of 54 now. Correct readings rejected: 2 of 87 then, none now. Six of the 8 that still pass are first-consonant swaps by his notes (deb for web, meg for peg, lit for hit, pit for fit, wed for bed, bed for fed); the other two have no note. For two of the six, Azure scored the first consonant 19 and 23; the floor is 8 (`consonantEachMin`). Among the 87 accepted correct readings the lowest first-consonant score was 28. For the other four, Azure itself scored the wrong consonant 46 to 90, so no rule on these scores could catch them.

**What to do.** Have Mr. Scott record a small set per pattern for Worlds 2 and 3 (about ten right and ten wrong readings each of sh, ch, th, ck, blends, and each silent e vowel) with the mic test page, and save them beside the others. Then try a first-consonant floor of about 25 that gives a free redo in place of a miss.

**How sure.** Medium for World 1. One adult voice, one mic.

**Size of change.** One threshold, after the recordings exist.

**How Claude can test it first.** `mic_replay.mts` on the new fixtures, old and new `speech.ts`.

### R12. Chromebook frame rate (lower priority)

**What I found.** I could not measure a Chromebook. I counted what the engine asks the canvas to do, and four things stand out from the code.

**Evidence.** In the real engine with a counting canvas, frames with 25 or more creatures made 2,400 to 3,700 canvas calls on average and up to 5,500. Focus Mode cut that by about a quarter.

1. `drawCreatureSprite` sets `ctx.filter` on any creature that is flashing from a hit, frozen, slowed or in acid. In a slow-heavy defense that was 24 creatures per frame on average. Canvas filters are slow on low-power machines. Pre-tint each sprite once per state and reuse it.
2. Floating damage numbers reached 50 on screen on average and 100 at peak, each drawn as an outline and a fill. Cap them and merge hits on the same creature.
3. `drawExplosions` builds two radial gradients per explosion with additive blending, and `drawProjectiles` builds more; together 17 to 53 a frame on busy frames. `drawLightningArcs` strokes every arc twice with `shadowBlur`.
4. The canvas is sized at up to twice the screen's pixels (`handleResize`), and the whole map is redrawn every frame.

Two particle sites in `stepSimulation` push straight to the list and skip the 340 cap in `pushParticle` (I saw 344). The game's own logic took about 1 ms a frame on a server, so the cost is in drawing.

**How sure.** Low to medium. These are counts and code reading.

**Size of change.** Item 1 is a small, safe prompt. The rest are small each.

**How Claude can test it first.** `screen_check.py` already measures frame rate. Run it on a busy wave with Chrome's CPU slowdown at 4x and 6x, with a Frost Totem and a Tesla covering the road, before and after.

### R13. Small things found along the way

- **Slows can stick.** A creature keeps the strongest slow it has met for as long as any weaker slow keeps refreshing its timer (`slowMult` only resets when `slowTimer` runs out). Same in both copies.
- **Balance numbers hide the real stats.** A Skyreach Bridge creature has 13%, 25%, 29% and 35% of the health listed in ROSTER.md on Easy, Normal, Hard and Expert, before the wave multiplier. A column of real health per level in ROSTER.md would help.
- **`chooseDefaultSmartSpec`** in `sim.ts` returns Piercing for every Rail. If the Shatter Coil is meant to be a real choice, the robot never tests it that way.

## 3. What I ran

Setup, as the directions describe: cloned both repos, `npm install --legacy-peer-deps` in the Studio clone (it added an untracked `package-lock.json` there and nothing else), copied its `src` to `/home/claude/tests/scratch/src` with a `node_modules` link, kept a second untouched copy at `/home/claude/tests/pristine/src`, copied the `.ts` tools to `/home/claude/tests`, and ran everything with `./node_modules/.bin/tsx` from there. `LEVELS=w3-l3 tsx allcells.ts` on the untouched copy gave Easy 92 (100/100), Normal 61 (90/87), Hard 54 (100/100), Expert 22 (100/99), the same as Test 43.

Scratch-copy edits (none reach the Studio repo). With no knob set, the W3-L3 seed 101 row and the W1-L2 and W2-L5 rows are unchanged.

- `rail_knobs.py` from `tools/studio-tests` (pierce falloff and price step).
- The robot's report also returns every random plan with its own-roll result, and the best and good plans' rolls. No behavior change.
- Knobs read from `globalThis`, each one line: Rail pierce half-width (38) and "behind the target only" in the Rail block of `stepWaveTick`; Rails blind to fliers (also taught to `canTowerDamageAir` in `bot.ts`); skip the three Rail openings in `generateRandomGenesMrScott`; spot count, spot gap and spot distances in `samplePlacementSpots`; extra towers per plan; foam stops the Gale Wraith dash; foam aims at an uncoated creature; random creature health spread in `spawnCreature`.
- The zip holds `scratch_vs_pristine.diff`, the full record of these edits (two files, `sim.ts` and `bot.ts`). The health spread is `globalThis.__hpJitter = 0.08`: each creature's health is multiplied by a random factor from 0.92 to 1.08 in `spawnCreature`.
- Changes that need no code edit were made at run time on the imported objects: `DEFENDER_FIELD_LIMITS.rail = 3`, `DEFENDERS.rail.spec.a.stats.pierceCount = 2`, `LEVELS['w3-l3'].defenders` without `'rail'`, `CREATURES[k].shards` halved, and so on.

Scripts I wrote (kept outside both repos; the person who ran this review has them, with their outputs, as `fable-review-scripts.zip`):

- `cell.ts LEVEL DIFF HEALTH SEEDS`: one Lab cell through `runBalanceBot` with the Lab's own settings (`MAIN_RANDOM_PLANS`, `MAIN_TOP_K`, `MAIN_REFINE_ROUNDS`, `MAIN_MUTATIONS_PER_PLAN`, `LAB_WORD_ROLL_SEEDS`, `robotMode: 'mr_scott'`, hero powers on, `getLabCellSeed`), printing random plans win, best and good plan results, tower counts, Rails per plan, and an optional re-run of the best and good plans on fresh rolls (`HOLD=30`). `MUT` holds a line of JavaScript applied to `DEFENDERS`, `CREATURES`, `LEVELS`, the field limits and the knobs. `ACC` overrides the reader.
- `plans.ts`: fixed plans through `simulateBattle` with the robot's settings (`buyDuringWaves`, `spendLeftoverCrystals`, `preservePlanOrder`, hero powers on). Modes: break-even health by halving between 0.04 and 2.0 (wins at least half of `SEEDS` sim seeds, default 8), or a win and Anchor curve over a health grid. `PREBUILT=1` gives unlimited crystals. `ORDER=wide` buys every tower before any upgrade. `HERO=0` switches hero powers off. `READMODE=tap` pays the tap rate.
- `engine_harness.ts` and `parity.ts`: the real engine in Node. Stubs: `window`, `document.createElement('canvas')` returning an object whose 2D context is a `Proxy` that counts calls, `requestAnimationFrame` as a no-op, an `Image` that never loads (so the map-pixel check is off and placement rules equal the sim's), a controlled `performance.now`, and a seeded `Math.random`. It builds `new BattleEngine(container, level, callbacks, difficulty)`, places towers through `evaluateFreePlacement` and `placeDefender`, upgrades through `upgradeSelected`, sets `locksReady` so the Final Wave falls on the same wave as the sim's, calls `callWave()`, and steps with `eng.loop(ts)` at 50 ms. The sim side runs the same towers with `overrideStartCrystals: 999999`, `useHeroPowers: false`, `buyDuringWaves: false`. Options: frame time, speed, seconds of idle between waves, a Mega blast every N seconds.
- `income_all.ts` (R9), `perf_count.ts` (canvas calls per frame), `hazard_check.py` (the map-pixel rule in Python on the map JPGs), `cover.ts` (road covered by one ring), `var_stats.py` and `summ.py` (summaries).

Runs and seeds:

- Seed spread (R5): `cell.ts` on W3-L3 Expert, W3-L2 Expert, W3-L3 Hard, W2-L5 Normal, Lab seeds 101, 202, up to 2424 (24 seeds), `HOLD=30`.
- Rail changes (R1): `cell.ts w3-l3 expert` at the health values in the table, Lab seeds 101 to 404, one `MUT` per row. S-76 is `G.__railFalloff=0.6; G.__railCost=(t,n,c)=>t==='rail'?c+50*n:c`.
- Limit across levels (R1): `cell.ts` on W2-L2 to W3-L3, all four difficulties, Lab seeds 101, 202, 303, with and without `LIMITS.rail = 3`; limits 2 and 4 on Expert; retune probes at the health values given.
- Robot checks (R2, R7): openings off; Rail removed; `ACC=1.0`; 110 spots (`__spotTarget=110, __spotMax=110, __spotMinGap=48, __spotCandGap=40, __spotOffsets=[44,70,96,122,156,200]`); 12 to 14 extra towers. Seeds 101 to 303, or 101 and 202 where noted.
- Fixed plans on W3-L3. Spot names and (u, v) are the ones in `rail_stack.ts`: tw-7 (0.457, 0.296), tw-9 (0.494, 0.398), tw-6 (0.430, 0.407), tw-11 (0.531, 0.362), tw-5 (0.292, 0.224), tw-2 (0.169, 0.274), tw-12 (0.515, 0.216), tw-13 (0.568, 0.274), tw-44 (0.466, 0.482), tw-45 (0.504, 0.471), tw-4 (0.219, 0.292), tw-3 (0.237, 0.186), and my own trail point tr-a (0.455, 0.352). The wall is Piercing Rails at tw-7, tw-9, tw-6, tw-11, tw-5, tw-2 in that order. "By the Rift" is tw-5; "mid-road" is tw-12; trail towers in the add-one test are at tr-a.
- Plan ladder (R2). Other spots are robot ids from `samplePlacementSpots('w3-l3', 50)`: tw-16 (0.597, 0.226), tw-17 (0.637, 0.199), tw-20 (0.730, 0.205), tw-22 (0.772, 0.233), tw-29 (0.803, 0.342), tw-33 (0.744, 0.525), tw-37 (0.640, 0.538), tw-38 (0.702, 0.778), tw-51 (0.751, 0.298), tw-52 (0.717, 0.344), tr-1 (0.440, 0.352), tr-3 (0.513, 0.315), tr-6 (0.592, 0.167), tr-9 (0.707, 0.141). Plans A to D buy every tower at level 1 in the order listed, then spare crystals upgrade the cheapest first (`STRICT=0`). A: Archers at tw-4, 6, 12, 17, 20, 22, 29, 33, 37, 38. B: Archer tw-4, Spike tr-3, Golem tr-6, Frost tw-7, Ember tw-9, Tesla tw-12, Rail tw-16, Gravity tr-9, Acid tw-51, Foam tw-22. C: Foam tw-4, Acid tw-6, Gravity tr-1, Foam tw-7, Acid tw-9, Foam tw-11, Acid tw-12, Gravity tr-3. D: Rail tw-7, Frost tw-9, Ember tw-6, Foam tw-11, Golem tr-3, Tesla tw-12, Acid tw-13, Archer tw-51, Rail tw-52, Archer tw-33. E: Mountain Golem tr-1, then Storm Conduit tw-7, Inferno Mortar tw-6, Storm Conduit tw-9, Inferno Mortar tw-11, Storm Conduit tw-44, Inferno Mortar tw-12, each fully upgraded in turn. F: the wall. 16 sim seeds.
- Side-by-side (R3): `parity.ts` on the four defenses in the table, 30 seeds; again with engine frame times 16.67 ms, 33.33 ms at 2x and 50 ms at 2x (20 seeds); idle 0, 3 and 10 seconds; a Mega blast every 24 seconds; four more defenses (Glacier, Stasis, pull, Golems) at 0.14 and 0.18.
- Cliff (R4): `plans.ts` curves with 32 seeds, per-wave Anchor loss with 16 seeds, creature health edits through `MUT`.
- Hero powers (R6): `plans.ts` with `HERO=1` and `HERO=0` on four plans, 16 seeds.
- Kill income (R9): `income_all.ts` builds 14 level-3 towers on the robot's first 14 tower spots, cycling through the level's damage towers, with `overrideStartCrystals: 999999`, `overrideBalanceScale: 0.02`, hero powers off, the cell's reader, sim seeds 1 to 6, and sums the four crystal fields. Halved kill crystals: `cell.ts w3-l3 expert` at 0.35, 0.31, 0.28 and `normal` at 0.49, 0.42, 0.36, Lab seeds 101 to 303; `plans.ts` on the ladder with `shards` halved and set to 0.
- Speech (R11): `mic_replay.mts` in plain mode on the three fixtures.

## 4. What I did not get to

- **Playing the game in a browser.** Nothing was played in Chrome and nothing was heard. Frame-rate findings are counts, with no Chromebook measurement.
- **A whole level bought as you go, in the real engine.** The side-by-side check used pre-built defenses. Buying during waves and hero power timing were compared by reading the code. Hero powers were off in the side-by-side runs.
- **The map-pixel placement estimate** was worked out from the map files and was not confirmed in the running game.
- **Speech beyond World 1.** No recordings exist for later patterns, and I did not read all 800 lines of `scoreAzureWord`.
- **World 1 and early World 2.** Almost all plan tests were on Skyreach Bridge. The Golem and Spike Pit result rests on one W1-L4 layout.
- **A retune.** I measured where the cap moves each cell and probed three cells. I did not produce new balance numbers.
- **Why some cells get easier with the cap.** I saw it and did not trace it.
- **A health sweep on W3-L1 Expert.** R6 rests on Skyreach Bridge sweeps; W3-L1 has one health only.
- **Bonus Surge waves**, which the Lab also skips.
- **Readers below 100% in the cliff and add-one tests.** Those used the Expert reader to keep luck out.
- **A fix for Fire Foam.** I measured why it is weak and tried simple number changes. Its new job is a design choice.
