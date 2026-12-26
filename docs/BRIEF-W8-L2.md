# W8-L2 Null Field: level brief (stage 1)

Written December 26, 2026 (Claude). Two helper sessions did the Lab runs and the reading text; Claude set the reading design and made the calls marked "Decided". Studio 7c82bbf, read only. All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w8l2/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w8l2/README.md)).

Null Field is the second level of World 8, The Rift Core. Its two new creatures each switch off one family of towers, and its new tower is the one that neither of them can stop.

## Where the level stands

| | |
|---|---|
| Level | W8-L2 Null Field, World 8: The Rift Core |
| Reading lesson | Greek word parts: tele- and auto-, photo- and micro-, bio- and geo-, graph and -meter. ph says f. Phrase cards stay at 3 to 5 words |
| Map | Own map, painted and traced (section 1b). **One road that crosses itself: it comes down, loops round and passes over its own first stretch before it reaches the camp** |
| New tower | Photon Spire (a chain of light that jumps from creature to creature; goes through armor and shields; nothing on this level is safe from it) |
| New creatures | Null Swarm (small, fast, comes in a tight pack; zaps cannot hurt it), Mirror Knight (armored, shielded; beams of light cannot hurt it) |
| Waves | 7 |
| Start | 820 crystals |
| Health (stage 1b, on the painted map) | Easy 0.16 with half the creatures, Normal 0.40, Hard 0.52, Expert 0.56 with 10% more creatures |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal, as on the last four levels. **New: the Gamma Ray's glow is 0.5 of normal on this level** (section 6, rule 4) |

## 1. The map (sketch)

Picture: [docs/W8-L2-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift, black wedge = null glass, tan = the road). Data: `tools/power-plan/step9w8l2/map.json`.

- **One rift** on the north edge at (0.30, 0.09). **One road,** 2,389 px long.
- **The road's path:** straight down to (0.30, 0.26), a long slant down and right to (0.64, 0.56), a short drop, the south road back to the left along v 0.68, a short climb, then a long slant up and right to (0.64, 0.26), which passes over the first slant. From there it runs right and comes down to the **Rift Anchor** at (0.82, 0.48).
- **The crossing** is at (0.47, 0.41). Every creature walks through that one spot twice.
- **The null glass,** a black wedge above the crossing, takes no tower. Message when tapped: "No tower can stand on the null glass". Neither does the open rift along the top edge and in the bottom-left corner: "No tower can stand over the rift".
- **Coverage score 1.02** (band 0.9 to 1.1). About 1,786 tower spots. The longest straight run is a quarter of the road.
- **The strongest ground is inside the loop,** around (0.47, 0.52). A medium tower there sees 43% of the road in three separate passes. Good ground sits between the arms of the X on its west side, around (0.34, 0.41), and its east side, around (0.60, 0.41): 28% to 31% of the road in two passes.
- **This level's map idea:** a road that crosses itself. Two roads have crossed each other before (W5-L1 and W7-L2), and that made a student choose a road. Here there is one road, and the question is where one tower can hit the same creature two or three times. That is also where a chain of light does its best work: creatures going down the first slant and creatures coming up the second are close enough at the crossing for the Photon Spire's light to jump between them.
- **The Lab can already run this.** A creature moves by distance along the road, so a road that passes over itself needs no new rule. **Stage 2 must check two things in the game:** that a road trap laid at the crossing counts creatures on both passes, and that the road is drawn cleanly where it overlaps. The map picture carries the road, so the second one is mostly the painter's job.
- Tries: `m1.json` (14 shapes: square loops 0.82 to 1.33, loops on the north side 0.87 to 1.25, three figure eights 0.76 to 1.02, two spirals 0.50 and 0.61) and `m2.json` (seven more figure eights, 0.92 to 1.05). X3 is the pick: it scores 1.02, its camp is well clear of the loop, and it leaves room for the null glass.

## 1b. Stage 1b: the traced map (Dec 26, Claude, Opus)

Mr. Scott painted the map and synced it (Studio 19af795, art only: one picture, 1400 x 782, 146 KB; lint and build pass). **Where this section and the sketch numbers in sections 1 and 5 to 9 differ, this section is the one to build.**

- **The painting follows the sketch; no redo.** One rift, one road, a flat crossing in the middle, a closed loop of open rock below it, the null glass above it, and the lamp at the end. The crossing is at (0.47, 0.41), the same as the sketch.
- **1,617 tower spots, all on open rock** ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-traced.jpg)). No tower on the open rift (north edge and south-west corner), the null glass, the swirl, the four crystal clusters, the lamp or the two crates. Heat cracks and loose stones are rock. Trace tools: `tools/placement/w8l2/`.
- **Measured centre line (painting px):** rift x 421, down to y 204, first slant to (899, 443), down to y 534, south road back to x 418, up to y 441, second slant to (890, 204), right to x 1065, down to the lamp at (1148, 382). Worst turn 56 degrees in 20 px (limit 180). Warden (0.88, 0.56), open rock.
- **Coverage score 1.15, a little over the band (0.9 to 1.1; sketch 1.02).** The painted road is 2,189 px, 8% shorter than the sketch, so a tower sees more of it: a medium tower inside the loop sees up to 48% of the road. The health numbers below answer that. A repaint is not worth it.
- **The south-west rift climbs to 0.62 of the height** (sketch 0.80). That ground was far from the road.
- **Dark creatures will show.** The rock's average brightness is 112 of 255 (Rift Edge 119) and the road is about 180. Nothing a creature walks on is black.
- **Plans on the painting:** A moved two towers, B one, C two, E three.

### One change to the waves

**One Shadow Twin fewer in Waves 3, 5 and 7** (mix v6). In their place: 4 Tomb Swarm in Wave 3, 4 more in Wave 5 and 2 more Null Swarm in Wave 7. The Intel cards plan lost Hard to Shadow Twins. At Hard 0.48 this took it from 4 wins of 8 to 7. It hardly helps a strong plan (the same plan has headroom 1.64 on the old list and 1.68 on this one). The scout reports never name a Shadow Twin, and all six stay true.

### Health on the real map

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.16** (as drafted), half the creatures | 90.8% (4 seeds) | 85 to 95 |
| Normal | **0.40** (draft 0.36) | 65.2% (4 seeds) | 60 to 70 |
| Hard | **0.52** (draft 0.46) | 27.1% (8 seeds) | set by the headroom check, not the robot |
| Expert | **0.56** (draft 0.52), 10% more creatures | plans A, C, E win 36, 26 and 21 of 40 | set by smart plans |

**Hard is settled at 0.52 (Claude).**
- The best plan (A, improved on the painting) has headroom 1.68 at 0.48, 1.61 at 0.50, **1.56 at 0.52** and 1.50 at 0.54. The rule is 1.35 to 1.55, and one step of noise is about 0.02. C and E sit at 1.36 and 1.35. All three win 40 of 40 with the 80% reader.
- **The robot wins 27%, under its old band of 40 to 50, and that is accepted.** Six seeds average 35. The other two (101 and 707) fall from 32 and 37 at 0.46 on the draft waves to 1 and 4 here, and they pull the average down. At 0.48 it won 40.5%, but there a player who plans well would have had more room than on Rift Edge Hard before it was raised, which Mr. Scott found too easy.
- **A student who only follows the Intel cards now wins Hard about half the time** (4 of 8; on the sketch 0 of 8).
- Mr. Scott's play (stage 8) is the final check. If Hard feels too hard, 0.48 is the next number down.

**Normal neighbors:** 0.38 gives 67.2%, 0.42 gives 63.2%. **Easy neighbor:** 0.20 gives 90.8%, the same as 0.16.

**Expert, 40 fresh rolls with a 95% reader** (A, C, E): at 0.52, 38, 34, 35; at 0.54, 38, 32, 27; **at 0.56, 36, 26, 21**; at 0.58, 36, 15, 9. It can still be won without the Photon Spire (C) and without the Gamma Ray (E). Rift Edge Expert, which Mr. Scott called tough and about right, reads 27, 9 and 25.

### The checks

- **Rule 3 (Hard 0.52, limit 15 under control): passes for every tower.** On eight seeds (control 27.1%): Plasma 0.5 under, Gamma Ray 0.5 over, Arc Lance 1.6 over, Photon Spire 5.4 over. On four seeds: Mortar 3.2 under, Poison Fog 2.0 under. The other 28 towers on two seeds with a high control (41.5%), so a fail could show: the lowest are Radar 8.0 under and Tesla 7.5 under. The sketch's two doubts (Arc Lance 11.2 under, and 27 rows on a weak seed) are settled.
- **Ground-hold check (Expert 0.56): passes.** All 30 walls lose 10 of 10. `search.mts` tried 1,000 versions of each of four walls and none wins. Plan A wins 8 of 8 and its top tower, the Gamma Ray, deals 28% (limit 60). Top road trap share 30% (Poison Fog) (limit 35).
- **Smart plans** (`smart/*_traced.json`): A, C and E each win 8 of 8 on Easy, Normal and Hard with the Anchor at 14.8 or more. Careless plan B: Easy 8 of 8, Normal and Hard 0 of 8, Expert 0 of 40.
- **Test Plans.** Intel cards: Easy 8 of 8, Normal 8 of 8, Hard 4 of 8. One of each: 8, 8 and 0. Random plans: Easy 38 of 40, Normal 10 of 40, Hard 0 of 40. Every other plan loses Hard.
- **Zap towers alone** still lose on every difficulty to the Null Swarm, as planned.
- **Final waves and health:** `tools/power-plan/step9w8l2/waves_traced.json`. Raw output: `results/traced/`.
- **Not done:** the Test Plans alarms list (stage 6). Nothing was played in a browser: the picture is not wired into a level. How a road trap at the crossing counts creatures on both passes is a stage 2 check. The tower ground was checked by eye; stage 2 runs `spot_check.py` and `engine_grid.py`. The Arc Lance, Drone Bay and Shock Trap still waste shots on the Null Swarm; every number here was run that way.

## 1c. Stage 2: the code and the prompts (Dec 26, Claude, Opus)

Built and tested on a scratch copy of Studio 9656c90. Prompts S-465 to S-473 are on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md); every check is in [Test 210](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Health did not change.** The built level gives the same answer as the level the health was set on in 64 of 64 battles.
- **ch says k:** the checker has the key. technology and biochemist are in the pool, and the card ships (a card only, never a lock).
- **A road trap at the crossing** hurts creatures on both passes (twice the harm of a trap on the flat road). The game refused most of the crossing, because the first pass is too close to the rift for traps. S-470 gives such a trap to the second pass. No other level changes.
- **The road at the crossing** is part of the painting and reads clean. The game draws nothing over it.
- **Easy's own wave list** works as built.
- **Photon Arc's jump is 3.4.** The table in section 3 said 4.5, but every Lab run used 3.4 (the Lab's own default), so 3.4 is what the health was set on.
- **Scout reports open only before Waves 2, 4 and 6** on a level with seven waves; battle orders open before Waves 3, 5 and 7. The two weakness reports a student needs most (darts and the knight, beams and the knight) and the chain report sit on 2, 4 and 6. The same is true on Rift Edge and older levels: their reports for Waves 3, 5 and 7 never open.
- **The Arc Lance, Drone Bay and Shock Trap still aim at a Null Swarm** and waste the shot, as in every run. Left alone.
- **One "No effect" mark for a pack** every 1.6 seconds, so a swarm does not fill the screen with marks.
- **Tower ground:** 0 of 42 Lab spots refused. The game and the ground map differ on 2 points of the grid, both a rounding at the road's edge.
- **The mic** on robot voices: 304 of 377 right readings pass, 61 open the Sound check, 12 miss. Another real word passes 3 times in 560.

## 2. How the waves come in

One rift, one road, one line. Each group follows the one before it. The Null Swarm walks close together (half a second apart), so a whole pack is on the crossing at once. Mirror Knights come 1.8 seconds apart.

## 3. The Photon Spire

The plan's numbers, kept as they are:

| | Cost | Damage | Reach | Shots a second | Creatures in one chain | Jump length |
|---|---|---|---|---|---|---|
| Built | 270 | 16.2 | 10 | 1.2 | 4 | 4.5 |
| Upgrade 1 | 180 | 23.3 | 10 | 1.2 | 4 | 4.5 |
| Upgrade 2 | 270 | 32.3 | 10 | 1.2 | 4 | 4.5 |
| Photon Web (specialty, 350) | | 33.3 | 10.5 | 1.25 | 6 | 5.0 |
| Photon Arc (specialty, 350) | | 50.8 | 11 | 1.3 | 2 | 3.4 |

- **Its damage is "true" damage,** like the Photon Cannon's: armor and shields take nothing off it, and it hurts wraiths.
- **It works like a Tesla Tower made of light:** one shot jumps along a chain of creatures. It hits ground and air.
- **Good at:** packs. The Null Swarm cannot be zapped and the Mirror Knight cannot be burned by a beam, and the Photon Spire hurts both. With the Photon Web it reaches six creatures a shot.
- **Bad at:** one big creature alone (a chain with nothing to jump to), and it costs 720 crystals fully upgraded, about twice a Mortar.
- **What it is worth.** Alone on the strong ground on Normal, a fully upgraded Photon Spire deals 3.5 harm per crystal and 3.9 with the Photon Web. The Gamma Ray with Gamma Burst deals 3.6 (with this level's glow rule), a Tesla with its chain specialty 3.5, a Flamethrower 3.3. The other seven towers tried (Mortar, Plasma, Phase Sniper, Arc Lance, Prism Tower, Photon Cannon, Ion Beam) sit between 1.2 and 2.0. So it is one of the four best buys on the level and not the only one. No change to the planned numbers.
- **How much it matters.** It deals 11% of plan A's damage on Expert. Take the two Photon Spires out of plan A and it falls from 36 wins of 40 to 28. A different plan with none (plan C) wins 27 of 40. On Hard the robot wins as often without it (Rule 3, section 8). It earns its price and nobody is forced to buy it.
- No reward path: both specialties open with it.
- The chain is a thin line of white gold light that fades. No flash, no shake.

## 4. The Null Swarm and the Mirror Knight

| | Health | Speed | Anchor damage | Crystals | Notes |
|---|---|---|---|---|---|
| Null Swarm | 120 | 2.3 | 1 | 2 | Zaps cannot hurt it (the Jelly Drifter rule). Small, fast, in packs of 8 to 16 |
| Mirror Knight | 700 | 0.9 | 4 | 14 | Beams of light cannot hurt it (the Mirror Crab rule). Armor 0.4, and a shield (the Obsidian Knight rule) |

- **The pair is the lesson of the level.** The swarm switches off the zap towers (Tesla, Arc Lance, Drone Bay, Shock Trap). The knight switches off the beam towers (Laser, Prism Tower, Orbital, Ion Beam). The best answer to the knight is a zap, because a zap goes through its shield. The best answers to the swarm are blasts, flame and the Photon Spire. A student needs more than one kind of tower, or the Photon Spire, which hurts both.
- **Zap towers are not a trap on Easy (checked, section 8).** A plan made of zap towers and nothing else loses on every difficulty, Easy included: 20 Null Swarms walk through. That is the lesson working. A plan that mixes zap towers with anything else is fine: the careless plan B (two Teslas, a Laser, a Drone Bay and four others) wins 7 of 8 on Easy, and a plan of only zap and beam towers wins 8 of 8.
- Both rules are already in the game, so a student has met each one before on an earlier level. What is new is meeting both in the same wave.

## 5. The waves (draft)

**Changed at stage 1b:** one Shadow Twin fewer in Waves 3, 5 and 7, with small creatures in their place. The final list is `tools/power-plan/step9w8l2/waves_traced.json` (section 1b).

Normal, Hard and Expert list (Expert sends 10% more of each). `tools/power-plan/step9w8l2/waves_draft.json`.

| Wave | Creatures, in order |
|---|---|
| 1 | 8 Tomb Swarm, 2 Vault Guardians, then **1 Null Swarm alone** |
| 2 | 4 Jet Troopers, 3 Crystal Spiders, 2 Shadow Twins, then **1 Mirror Knight alone** |
| 3 | 8 Null Swarm, 1 Mirror Knight, 2 Shadow Twins, 4 Hornet Drones, 1 Rune Golem |
| 4 | 2 Mirror Knights, 10 Null Swarm, 3 Crystal Spiders, 1 Void Hulk, 6 Tomb Swarm |
| 5 | 12 Null Swarm, 3 Mirror Knights, 3 Shadow Twins, 8 Tomb Swarm, 1 Rune Golem |
| 6 | 1 Void Hulk, 3 Mirror Knights, 14 Null Swarm, 1 Rift Wraith, 4 Crystal Spiders, 5 Hornet Drones |
| 7 (Final Wave) | 4 Mirror Knights, 16 Null Swarm, 2 Rune Golems, 2 Rift Wraiths, 1 Void Hulk, 4 Shadow Twins, 3 Crystal Spiders, 5 Jet Troopers |

- **Easy:** half of every count; the two lone scouts stay. Easy has **one Rift Wraith, in Wave 7 only** (none in Wave 6). Hidden creatures are plainly visible on Easy, as in World 7.
- Share of all creature health: Mirror Knights 22%, Null Swarm 17%, Crystal Spiders 14%, Shadow Twins 13%, Void Hulks 11%, Rune Golems 7%, fliers 8%, Rift Wraiths 3%. Total 89,910 at health 1 (Rift Edge 83,244).
- **Five mixes were tried** (`tries/`). The first had Rift Wraiths in most waves, and Hard fell to 1%: every lost plan lost to wraiths. The level's subject is the swarm and the knight, so the wraiths moved to the last two waves. A later mix with more fliers made the Gamma Ray the only good answer to them, so the Jet Troopers and Hornet Drones were cut back as well.

## 6. Rules that are new

1. **None for the creatures.** Zap proof (Jelly Drifter), beam proof (Mirror Crab, Crystal Spider) and the shield (Obsidian Knight) are all built, with their "no effect" marks. Stage 2 confirms that both creatures are data only.
2. **The Photon Spire needs its own code and its own drawing.** The game picks a tower's shot by the tower's name, so a new tower with the Tesla's chain does not come for free. **One rule must be written with care:** the built chain skips any creature a zap cannot hurt. The Photon Spire's chain must aim at and jump to every creature, the Null Swarm included. The Lab copy in `studio-code` will carry this (the scratch change is in `patch_scratch.sh`).
3. **A choice for stage 2: the Arc Lance, Drone Bay and Shock Trap still aim at a creature that zaps cannot hurt** and waste the shot. Only the Tesla knows to skip it. That is how the game and the Lab stand today, and every number here was run that way (the harder case). Teaching those three to skip a zap proof creature would be kinder; it would also need a new health run.
4. **New level-only setting: the Gamma Ray's glow is 0.5 of normal here** (`trapPower.gammaray`, written like the Chrono row; new code for the game and the Lab). Why: at full power the Gamma Ray carried the level. It dealt 36% to 41% of the best plan's damage, the robot on Hard without it was 15.5 to 23 points under control in five trials (Rule 3 fails at 15), and no plan without it won on Expert (0 of 40 for the best one found). Changing the creatures did not fix it (a wider swarm, a knight with no shield, fewer fliers). With the glow at half, Rule 3 passes and a plan with no Gamma Ray wins Expert (plan E, 31 of 40).
5. **Two test plan lines.** The Test Plans need an entry for each new creature. Run here with Null Swarm: Photon Spire, Prism Tower, Chrono Tower; Mirror Knight: Photon Spire, Arc Lance, Phase Sniper.
6. **Easy has its own wave list** (one wraith, in Wave 7). The waves file carries it as `wavesEasy`; stage 2 checks how the built game takes an Easy list that is more than "half of each".
7. **A road that crosses itself** (section 1): road traps at the crossing, and how the road is drawn there.

## 7. Health (draft, on the sketch)

**Replaced by section 1b.** Kept to show how the draft was reached.

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.16**, half the creatures | 89.5% | 85 to 95 |
| Normal | **0.36** | 65.8% | 60 to 70 |
| Hard | **0.46** | **24.1% (under the band; set by the headroom check)** | 40 to 50 |
| Expert | **0.52**, 10% more creatures | set by the smart plans | |

- Four seeds each for Easy and Normal, eight for Hard. The robot is noisy on this map: single seeds ran 79 to 99 on Easy, 52 to 93 on Normal and 5 to 38 on Hard.
- **Easy neighbors:** 0.24 gives 89.0%. Easy hardly moves with health because nearly every lost plan loses to the one Rift Wraith (it has no tower that can hurt a wraith). With no wraith at all Easy stayed at 95% or more up to health 0.40 (one seed each) and was still 93.8% at 0.50 (four seeds), which would have made each Easy creature tougher than a Normal one. One wraith in the last wave was the cleaner way.
- **Normal neighbors:** 0.34 gives 67.5%, 0.38 gives 63.5%.
- **Hard: the robot and the headroom check disagree.** The robot puts the low end of its band near 0.42: 45.2% at 0.40 (four seeds), 37.5% at 0.42 (eight seeds), 33.8% at 0.44 (four seeds). At 0.42 the best plans have headroom 1.57 to 1.63, above the 1.55 limit, and the workflow says to raise Hard. At 0.46 headroom is 1.45 to 1.50 and the plans win 39 or 40 of 40 with the 80% reader. So Hard is 0.46 and the robot wins 24.1% there. Stage 1b should look at this again on the painted map.
- **Expert, 40 fresh rolls with a 95% reader** (wins of 40 for plans A, C and E): at 0.48, 40, 37, 40; at 0.50, 37, 33, 38; **at 0.52, 36, 27, 31**; at 0.54, 25, 22, 27; at 0.56, 18, 12, 17.
- Expert can be won without the new tower (C) and without the Gamma Ray (E).

## 8. Rule 3, the ground-hold check, headroom and the Test Plans

- **Rule 3 (Hard 0.46, no tower more than 15 under control): passes, with one close row.** Control 24.1% on eight seeds. Without the **Arc Lance 11.2 under** (four seeds; it is the best answer to the Mirror Knight). Without the Gamma Ray 2.0 over, without the Photon Spire 2.0 over (four seeds each). Photon Cannon 2.0 under, Tesla 2.0 under, Phase Sniper 1.5 under, Mortar 7.5 over (two seeds each). The other 27 towers were run on one seed where control was only 5%, so those rows cannot show a fail and say little: the lowest were Acid, Chrono and Cryo at 0%. At Hard 0.42 (the first run, stopped early): Arc Lance 9.5 under (two seeds), Photon Spire 4.5 under, Gamma Ray 2.0 under (four seeds each).
- **Ground-hold check (Expert 0.52): passes.** All 30 wall plans lose 10 of 10 (four shooters first, traps after). The top road trap share is 26% (Poison Fog; limit 35%). Plan A wins 8 of 8 and its top tower is the Gamma Ray at 30% (limit 60%). The search tool was run for 1,000 tries on four walls (Photon Spire, Gamma Ray, Chrono with Photon Spire, Photon Spire with Arc Lance): it found a better version of three, and all three still lose 10 of 10.
- **Hard headroom: passes at 0.46.** Plan A wins 39 of 40 with the 80% reader, headroom 1.50. Plan C 39 of 40, 1.45. Plan E 40 of 40, 1.49. (At 0.42: 1.59, 1.57 and 1.63, which is why Hard was raised.)
- **Test Plans, with the two new Intel lines in.** Easy 0.16: Intel cards 8 of 8, One of each 8 of 8, random plans 39 of 40, every other plan 6 to 8 of 8 except Build only (1 of 8). Normal 0.36: Intel cards 7 of 8, One of each 8 of 8, the others 0 to 3, random plans 7 of 40. **Hard 0.46: every plan 0 of 8, Intel cards included.**
- **The Intel cards plan loses on Hard to Shadow Twins** (6 through per battle), and the two new creatures are handled (no Null Swarm through, 0 to 1 Mirror Knight). It also loses at 0.42. It wins 5 of 8 at Hard 0.36 and 7 of 8 at 0.30 in one of its two build orders. So on this sketch a student who only follows the cards wins Easy and Normal and loses Hard, where Rift Edge gave 6 of 8. The headroom rule and the Intel cards pull Hard in opposite ways here. Stage 1b should check it on the painted map, and can try fewer Shadow Twins.
- **Is a zap tower a trap for a careless student on Easy?** No. The robot's 400 random Easy plans let no Null Swarm through at all (0.00 a battle), with or without zap towers. Plans with two or more zap towers won 70% (66 plans) against 86% for plans with one or none; their losses came from the Rift Wraith. A plan of zap towers only is the one case that loses to the swarm (0 of 8, 20 Null Swarms through).

## 9. The smart plans

All in `tools/power-plan/step9w8l2/smart/`. A, C and E each win 8 of 8 on Easy, Normal and Hard (Anchor left 12.5 to 20).

| Plan | What it is | Expert 0.52, wins of 40 |
|---|---|---|
| A (`A_draft.json`) | The best found, improved by search. 34 pieces: 2 Photon Spires (the first on the strong ground before Wave 3), 2 Gamma Rays, 5 Mortars, 4 Plasma, 2 Teslas, 2 Ion Beams, 2 Radars, Photon Cannon, Chrono, Phase Sniper and cheap late towers | 36 |
| C (`C_draft.json`) | 25 pieces, **no Photon Spire**: 3 Gamma Rays, 2 Mortars, Flamethrower, Tesla, 2 Chronos, Radar, Photon Cannon, Ion Beam and cheap late towers | 27 |
| E (`E_draft.json`) | 31 pieces, **no Gamma Ray**: 2 Photon Spires, 2 Mortars, 2 Plasma, 3 Acid, 3 Ion Beams, Prism Tower, Tesla, Photon Cannon, Phase Sniper, 2 Chronos, Radar and cheap late towers | 31 |
| B (`B_draft.json`) | The careless plan: 2 Teslas, Laser, Shock Trap, Drone Bay, Ion Beam, Prism Tower, Flamethrower; few upgrades, no Radar, no Photon Spire | Easy 7 of 8 (Anchor 17.5), Normal 0 of 8, Hard 0 of 8, Expert 0 of 40 |

- Plan A with its Photon Spires taken out: 28 of 40. With its Gamma Rays taken out: 0 of 40 (the plan is built around them; plan E shows a plan made without them wins).
- Damage in plan A on Expert: Gamma Ray 30%, Mortar 16%, Tesla 13%, Photon Spire 11%, Plasma 10%. In plan E: Mortar 25%, Prism Tower 15%, Tesla 15%, Photon Spire 13%, Plasma 13%.
- Three hand plans for the zap question: `zap_only.json` (0 of 8 everywhere), `beam_only.json` (0 of 8 everywhere; Crystal Spiders and Mirror Knights walk through), `zap_beam.json` (Easy 8 of 8, Normal and Hard 0 of 8).

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 39)

**Lesson:** Greek word parts, and the Greek spelling ph for the sound f.

**Locks (4), two Greek parts each:** tele- and auto-; photo- and micro-; bio- and geo- (with two -ology words); graph and -meter.

**The pool** (`docs/word-plan.json`, written by `tools/word_plan/w8l2_mkpool.py`; `tools/word_plan/w8l2_wordcheck.py` 0 flags). 64 real words, 16 for each lock, and 12 made-up words (share 0.15).

- **tele- and auto-:** telephone telegraph telescope telegram telephoto teleport telecast telepathic, auto automatic autograph autopilot automate automation automotive autobiography
- **photo- and micro-:** photo photon photograph photocopy photographic photogenic photography photoelectric, microscope microphone microwave microchip microbe microfilm microscopic microbiology
- **bio- and geo-:** biology biography biologist biomass bionic biometric biodiversity, geology geography geometry geologist geothermal geometric geographic, and for -ology: ecology zoology
- **graph and -meter:** graph graphic graphics graphite graphing phonograph polygraph infographic, meter thermometer speedometer kilometer centimeter millimeter diameter perimeter
- **Made-up words (tap only):** teleflimp autoblap televump, photoshog microplish photozump, bioclug geoflimp biovump, blapgraph clugmeter zumpgraph. Each is a real Greek part with a made-up base whose clip already works. No base has ch in it.
- **Middle school words: 47 of 64, about three quarters** (Rift Edge had 42). The 17 everyday words: telephone, telecast, teleport, auto, autograph, autopilot, photo, photograph, photocopy, photogenic, microphone, microwave, microchip, graphic, graphics, meter, speedometer.
- **ph says f in 21 pool words** (every photo, graph and phone word), so the ph card has plenty to ride on.

**Left out on purpose**
- **Every word where ch says k:** technology, biotech, biochemist, chronometer (and chemist, mechanic, echo, anchor). The checker has no "ch says k" key, so it refuses all of them. **Decided (Claude):** stage 2 adds a "ch says k" key to the checker and swaps in technology and one or two more (biochemist, biotech) if they pass. If that is not small work, the card moves to W8-L3. microchip stays in the pool; there ch says ch, as it always has.
- **A part the sequence has not taught, so the checker finds no way to read the word:** television (the short i before -sion), automobile (-ile says "eel"), biosphere (sphere), paragraph (par says "pair"), barometer.
- **Not in the pronouncing dictionary, or too rare for the checker:** autofocus, autocorrect, photocell, photoshoot, biofuel, geode, pictograph, digraph, microgram.
- **Not classroom-safe:** none of the starting words failed this check.
- **Added in their place:** telepathic; auto, automotive, autobiography; photography, photoelectric; microbiology; biologist, bionic, biometric, biodiversity; geographic; zoology; graphing, polygraph, infographic; meter, millimeter.

**Decisions**
1. **A word belongs to the lock of its first Greek part.** telegraph is a tele- word, photograph a photo- word, autobiography an auto- word. No graph or -meter word starts with a part from locks 1 to 3.
2. **The Greek part is its own tile.** It is the first tile in locks 1 to 3 (tele | scope, bio | mass) and the graph or meter tile in lock 4 (pol | y | graph, cen | ti | meter, graph | ite). A one-beat rest is one tile; a longer rest is split into its beats (auto | pi | lot). A second taught part is one tile too: tele | photo, micro | bio | lo | gy, auto | bio | gra | phy, photo | graph | ic.
3. **Four words show beats instead,** because the part runs into the rest of the word: pho | ton and mi | crobe (first beat is the target), and ec | ology and zo | ology, which show -ology as the last tile. biology and geology show bio and geo first (bio | lo | gy), since a tile cannot be both.
4. **The strong beat moves in 16 words, and a part changes its sound.** The pool marks each one (`stressShift`).
   - bio says "BY-oh" in biomass, biometric and biodiversity, and "by-OL" or "by-OG" in biology, biologist, biography, bionic, autobiography and microbiology.
   - geo says "JEE-oh" in geothermal, geometric and geographic, and "jee-OL", "jee-OG", "jee-OM" in geology, geologist, geography and geometry.
   - photo says "FOH-toh" in photograph and photographic, and "fuh-TOG" in photography.
   - -meter says "MEE-ter" in meter, centimeter and millimeter, and "muh-ter" after a strong beat in thermometer, speedometer, diameter and perimeter.
   - kilometer has two accepted readings: "kih-LOM-uh-ter" and "KIL-uh-mee-ter".
5. **How tiles and the mic should treat the shift (proposal; stage 2 writes the code).**
   - A tap on a part tile always plays the part's clear form ("BY-oh", "MEE-ter"). That is the form the rule card teaches and the meaning hangs on.
   - A tap on the whole word plays it the way it is said. The 16 words get a small mark on the strong beat, and one card says "The strong beat can move in a long word: photograph, photography." This is the World 6 flex again: try it one way, then the other, and keep the one that is a word.
   - The game already has a way to play a part "as said in the word" (`PART_SOUNDS` in the Studio's `src/lib/audio.ts`, used for an | i | mal). Stage 2 can use it for the second tap on a tile if the clear form alone confuses students.
   - **Mic:** the word as it is said is right. A part-by-part read with every part in its clear form ("BY-oh-LOH-jee") opens the Sound check and never counts as a miss by itself, like the base read with no prefix on Rift Edge. Both readings of kilometer are right. A different part (geology for biology) is a miss.
6. **Each part card gives the meaning in one line,** with a Spanish note. Every part is the same or nearly the same in Spanish (tele, auto, foto, micro, bio, geo, -logía, -grafo and -grafía, -metro), so this is another strong level for emergent bilingual students. One caution on the ph card: Spanish spells this sound with f (foto, teléfono, gráfico), and the note says so.
7. **The meaning is only claimed where the parts add up.** telescope (far, look), microscope, thermometer and biology do. The cards do not use automotive or graphite to teach a meaning.
8. **Tap choices keep one part and change the other,** the World 7 rule: telescope with microscope and telegraph; biology with geology and biography; thermometer with speedometer and thermal. Real words get real words. Written at stage 2.
9. **Phrase cards go on at about 1 Forge card in 4,** at 3 to 5 words, the same as Rift Edge (Mr. Scott, Dec 26; the draft had 4 to 6 and was cut back). 16 phrases, four for each lock. Each holds a pool word. Each wrong choice changes exactly one word: the first changes a word near the start, the second changes the last word, so the whole phrase has to be read. No pair that the mic cannot split (no last and lost). Rules as on Rift Edge: two reads, pays for two words, counts toward the lock of its pool word, no timer.
10. **Scout reports keep inference questions** (3 to 4 sentences, one thing left unsaid). They come before Waves 1, 3, 4, 5, 6 and 7 and are true on every difficulty's draft waves.
11. **No new heart words and no Rift Seal** on this level.

**Rule cards (draft text, checked at stage 2).** One card for each lock, plus three that are never locks.
- **tele- and auto-:** "tele- means far: telephone, telescope. auto- means self: automatic, autograph." Spanish note: son iguales en español: teléfono, telescopio, automático, autógrafo.
- **photo- and micro-:** "photo- means light: photograph, photon. micro- means tiny: microscope, microchip." Spanish note: en español foto- se escribe con f: fotografía, fotón, microscopio.
- **bio- and geo-:** "bio- means life: biology, biography. geo- means earth: geology, geography." Spanish note: biología, biografía, geología, geografía.
- **-ology (card only):** "-ology means the study of: biology, ecology." Spanish note: en español es -logía: biología, ecología.
- **graph and -meter:** "graph means write or draw: telegraph, photograph. -meter means measure: thermometer, speedometer." Spanish note: -grafo, -grafía y -metro: telégrafo, fotografía, termómetro, kilómetro.
- **ph says f (card only):** "ph says f: photo, graph, phone." Spanish note: en inglés ph suena como la f de foto y teléfono. En español se escribe con f.
- **The strong beat moves (card only, new):** "The strong beat can move in a long word: photograph, photography." Spanish note: pasa igual en español: fotógrafo, fotografía.
- **Read a phrase (built on Rift Edge, unchanged):** "Read the words in one group, the way you would say them."
- **ch can say k (stage 2 decides):** "ch can say k in Greek words: technology, chemist." Spanish note: en español se escribe con c o qu: tecnología, químico. It ships only if stage 2 gets these words through the checker.
- Checked with `check_passages.py`: every content word in the lines above passes except technology and chemist. The checker also stops on the part names and letter names themselves (ology, ph, f, ch, k), on "says" and on "group"; those are in rule cards the game already shows.

**Cards a student reads** ([docs/W8-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-ORDERS.md); `check_passages.py` 0 flags, 295 distinct words; order tool `tools/battle-orders/w8l2_orders.py`, 48 orders and 16 phrases ok)
- 48 battle orders, 12 for each lock. The key of every order is a pool word of that lock (the tool checks it). All three choices fit the words next to the blank, and "a" or "an" never gives the answer away (the tool checks it).
- 16 phrase cards, 3 to 5 words.
- 6 scout reports with inference questions, placed against the draft waves (section 5): placed at stage 2 before Waves 2 to 7 (section 1c; a report can never open before Wave 1). They say only what is certain about the two new creatures and the Photon Spire, so they stay true if a count changes at stage 1b.
- Intel and tower card text for the Null Swarm, the Mirror Knight, the Photon Spire and its two specialties.
- **Names on the cards:** "the photon mast", "a photon", "the photon chain", "the photon cannon" (it was "the light cannon" on Rift Edge), "the null swarm", "the glass knight", "plates", "the shell", "a beam", "zap", "the shock trap", "the null zone", "the camp".
- **Words the checker refuses, and what the cards say instead:** spire: "mast". mirror: "glass". shield: "shell". field: "zone". armor: "plates". laser: "beam". small: "tiny". arc: the Photon Arc card leaves the word out. six: no card gives the number. nothing: "can not hurt it". as, speck, memory, walk, odd and group also fail and are not used. photon, null, knight, swarm, chain, web and lens pass.
- **What the card text says about the game (stage 2 checks each against the built numbers):** zap can not hurt a null swarm (electricResist 1); a beam can not hurt a glass knight (laserResist 1: the Laser Turret, Prism Tower, Orbital Laser and Ion Beam); the knight's plates and shell make shots weak; a photon goes through the plates and is not bounced back (the planned Photon Spire does "true" damage). The cards give no chain numbers.

**Clips stage 2 will need** (counted against both sound manifests in the Studio at 7c82bbf, `words` and `words2`)

| Kind | Count | New clips |
|---|---|---|
| Real words | 64 | 63 (telescope has one) |
| Made-up words | 12 | 12 |
| Word parts (tiles) | 81 different tiles | 30 new: auto, bio, cen, ec, film, geo, gist, gra, graph, ics, ite, ki, mate, meter, mi, micro, mil, nic, ology, pho, phone, photo, phy, pol, ric, scop, tele, ther, y, zo. 34 tiles already have a part clip. 17 more have only a whole-word clip (cast, chip, mass, mat, me, path, port, speed, wave, crobe and the seven made-up bases); stage 2 decides if those serve. |
| Tap choices | 128 (2 for each real word) | Not written yet (stage 2). If every choice is a pool word or a word with a clip, 0. |
| Card words (orders, their choices, Intel, scout reports) | 295 different words | 27 that are not pool words: ask, away, beat, bounce, could, darts, give, glance, knights, lens, masts, moves, null, parked, photons, photos, plays, record, rest, rocks, runner, said, shows, spent, study, sums, wants |
| Phrases | 16, with 32 wrong choices | 48 |
| **Total** |  | **about 180, plus any new tap choices** |

**Decided by Claude on the points the draft left open**
- **The strong beat card stays.** It is the flex move students learned in World 6, used on longer words.
- **The Mirror Knight's shield is the built one** (the Obsidian Knight rule: it halves shots for the whole fight; zaps, beams, blasts and true damage are not halved). The card text is true for it.
- **The six-beat words stay in the pool** (autobiography, microbiology, biodiversity) unless Mr. Scott says to hold them (question 5). Every beat is taught.
- **The Rift Scan's World 8 group and fourth story** ([docs/RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)) are not written here. They move to stage 2 of this level.

## 11. Art

[docs/ART-LIST-W8.md, Level 2](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md): W8-L2-A the map (first, then sync so Claude can trace it), W8-L2-B Photon Spire, W8-L2-C Null Swarm, W8-L2-D Mirror Knight. Each has a request ready to paste.

The map request asks for one road that plainly passes over itself, middle grey brown rock (never black), and the null glass as the one black shape, so a student can see where towers cannot go.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch. Stage 1b repeats them on the painted map.
- **Hard is under its robot band** (24.1% against 40 to 50) because the headroom check sets it, and **the Intel cards plan loses on Hard.** Both are open for stage 1b.
- The robot is noisy on this map. Rule 3 has four seeds for three towers, two for four more and one seed for the rest, and that one seed had a control of 5%, so 27 rows are weak. Stage 1b should run them on a better seed.
- The road crossing itself was run in the Lab only. How the game draws it and how a road trap at the crossing behaves were not checked.
- The Gamma Ray glow setting exists only in the scratch copy. So does the Photon Spire's chain rule.
- The Arc Lance, Drone Bay and Shock Trap aiming at the Null Swarm was left as built. The kinder rule was not run.
- The Intel lines for the two new creatures are a first pick. Others were not compared.
- A plan with the tower limits changed was never run.
- The Test Plans alarms list needs the built level (stage 6).
- The reading pay with this level's cards was not run; the Lab used the World 8 pay as built for Rift Edge, phrase cards on.

## 13. Questions for Mr. Scott (answered Dec 26)

**His answers:** 1 yes, the road that crosses itself. 2 yes, "the photon mast" and "the glass knight" on the reading cards. 3 yes to both looks. 4 keep phrases at 3 to 5 words. 5 the six-beat words are fine here. 6 his students range from 9th to 12th grade and meet all of these subjects, so no word is put first.

One message with six short answers is all this needs. "Yes to all" works.

1. **The map.** One road that crosses over itself in the middle of the field, with a wedge of black "null glass" above the crossing where no tower can stand ([sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-sketch.png)). Every creature walks through the crossing twice. Good for this level?
2. **Names on the reading cards.** The tower button says Photon Spire and the creature card says Mirror Knight. The cards a student reads say "the photon mast" and "the glass knight", because spire and mirror cannot be read with the patterns taught. Fine?
3. **The looks.** The Null Swarm: a tight cloud of small dark shards with a pale glow, moving as one. The Mirror Knight: a knight in plates that shine like mirrors. No skulls, no bones. Fine for your students?
4. **Longer phrases.** Phrase cards stay at about 1 Forge card in 4 and grow from 3 to 5 words to 4 to 6 words. Right step, or keep them at 3 to 5?
5. **Six-beat words.** autobiography, microbiology and biodiversity are the longest words in the game so far. Keep them here, or hold them for the boss?
6. **Optional.** Which of these do your students meet in their other classes this year: biology, geology, geography, geometry, ecology, perimeter, diameter, thermometer? Those go on the phrase cards first.

**Settled at stage 1b (Hard 0.52, section 1b).** As written at stage 1: Hard is a draft at 0.46 and will be looked at again on your painted map. On the sketch the robot wins less often than its usual range there, and a student who only follows the Intel cards loses Hard. The Gamma Ray's glow is half strength on this level only; at full strength it carried the level by itself.
