# W8-L4 Blackout Hollow: level brief (stage 1)

**Renamed December 27 (Mr. Scott):** the level was Leech Hollow and the creature the Rift Leech. He found leeches gross. The level is now **Blackout Hollow** and the creature the **Gloom Moth**. Only the names, the look and the card text changed; every number is the same. The plan data and the Lab files still say `riftleech`; the game gets the id `gloommoth` at stage 2.

Written December 27, 2026 (Claude). Two helper sessions did the Lab runs and the reading text; Claude set the map idea and the reading design and made the calls marked "Decided". Studio 9f75816, read only. All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w8l4/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w8l4/README.md)).

Blackout Hollow is the fourth level of World 8, The Rift Core, and the last one before the boss. Its road winds across the floor of a sunken hollow. A new creature shuts off any tower that stands close to the road, so a student has to choose between the floor (close and strong) and the rim (safe and far). In reading, the sentence cards grow into short passages, and each passage is read three times.

## Where the level stands

| | |
|---|---|
| Level | W8-L4 Blackout Hollow, World 8: The Rift Core |
| Reading lesson | Passage cards: three sentences, read three times. No new word part: four locks, each mixing one Latin prefix pair of Rift Edge with one Greek pair of Null Field, 10 returning words and 6 new ones a lock |
| Map | Own map, painted and traced ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-traced.jpg), section 1b; [sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-sketch.png); section 1). **One road in an S across the floor of a hollow. A ring of steep slope round the floor takes no tower** |
| New tower | Nova Bomb (loads slowly, then one blast hits a very wide patch of road; goes through armor and shields) |
| New creatures | Gloom Moth (ground, in swarms; shuts off the closest tower for 2 seconds), Prism Drake (flies, armored; a beam does nothing to it) |
| Waves | 7 |
| Start | 820 crystals |
| Health (on the painted map, section 1b) | Easy 0.30 with half the creatures, Normal 0.40, Hard 0.56, Expert 0.58 with 10% more creatures |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal and the Gamma Ray's glow is 0.5 of normal, as on Null Field and Hydra Pools. Road traps at full power. No Net Boat (no deep water) |

## 1. The map (sketch)

Picture: [docs/W8-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-sketch.png) (light brown = the floor, dark red brown = the slope, grey = the rim, tan = the road, dark violet = the open rift, small arrows = the way creatures walk). Data: `tools/power-plan/step9w8l4/map.json`.

- **This level's map idea: low ground and high ground.** Rift Edge gave a ledge, Null Field a crossing, Hydra Pools water. Here the road lies in a hollow. Tower ground is the floor beside the road or the rim above it, and the slope between them takes nothing. The floor sees the most road and is where the moths reach. The rim is out of their reach and sees much less.
- **One rift** on the north edge at (0.5625, 0.09). **One road,** 2,130 px long. **Rift Anchor** (the camp) at (0.475, 0.633), inside the hollow. Warden at (0.534, 0.661).
- **The road's path:** straight down from the rift through a gap in the slope ("the way in") to (0.5625, 0.19); a bend to the east; east along the top of the floor at 0.256 high to (0.775, 0.256); the east hairpin, out to (0.828, 0.35); back west across the whole floor at 0.444 high (the long middle road) to (0.2375, 0.444); the west hairpin, out to (0.184, 0.539); then east at 0.633 high to the camp.
- **The floor** is the road, 55 px each side of it, and the two pockets between its legs: the **east pocket** around (0.70, 0.356) and the **west pocket** around (0.3125, 0.533). The camp stands in a small yard of floor.
- **The slope** is one band 90 px wide all round the floor, open only where the road comes in. Message when tapped: "No tower can stand on the slope". The north edge is open rift, as before: "No tower can stand over the rift".
- **The rim** is everything outside the slope.
- **Coverage score 1.02** (band 0.9 to 1.1). 1,138 tower spots: 247 on the floor, 891 on the rim. The sharpest turn is 23 degrees in 20 px of road.
- **The floor.** The best spot is in the west pocket: a medium tower sees 44% of the road (target: at least 35%). The east pocket gives 42%. Every floor spot is inside a moth's reach of one stretch of road, and about half the floor is inside reach of two.
- **The rim.** The nearest rim spot is 134 px from the road, and a moth reaches 117 px, so **no rim spot can be shut off.** The best rim spot is north-west, around (0.45, 0.267): a tower with a reach of 9 (the Nova Bomb) sees 22% of the road and a Starfall Array sees 42%. Most rim ground sees less: only 28 of the 891 rim spots give a reach of 9 as much as 15% of the road.
- **The rim costs road, more than reach.** Every tower with a reach of 8 or more can fire from the rim. Only the Flamethrower, the Acid Sprayer and the Rift Crystal Launcher cannot. What a rim tower gives up is how much road it sees.
- **No spot lets a Starfall see nearly the whole road.** The best is 58% (a floor spot between the legs; limit 60).
- **The Lab can already run this.** No new rule is needed for the map: the slope is a no-build shape with its own message, as the pool was.
- **For the painter:** the three kinds of ground must look different at a glance, and the slope must look too steep to stand on.
- **Tries** (`results/m1.txt` to `m4.txt`): 15 hand sizes of four shapes, then 108 and 288 sizes of this one. A tight S let a Starfall see 64 to 73% of the road. A slanted middle road scored 1.28 to 1.42, too strong. The pick spreads the outer legs out, which is what holds the Starfall under 60%. The mirror image scores the same.

## 1b. Stage 1b: the traced map (Dec 27, Claude)

Mr. Scott painted the map and synced it (Studio d9b1085, art only: one picture, 1400 x 782, 190 KB; lint and build pass). **Where this section and the sketch numbers in sections 1 and 5 to 9 differ, this section is the one to build.**

- **The painting follows the sketch; no redo.** One rift, one road in an S, the floor, one ring of steep slope and the rim. The three kinds of ground are easy to tell apart.
- **849 tower spots by the Lab's count: 271 on the floor and 578 on the rim** ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-traced.jpg)). No tower on the slope, the open rift, the swirl, the three crystal clusters, the lamp or the two crates. Cracks and loose stones are ground. The slope is traced from its own color and checked by eye. Trace tools: `tools/placement/w8l4/`.
- **Road (painting px):** down x 784 from the rift, east along y 201, the east hairpin at x 1162, west along y 348, the west hairpin at x 251, east along y 497 to the lamp at (666, 498). 1,987 px long (sketch 2,130). Worst turn 72 degrees in 20 px (limit 180). Rift (0.56, 0.09), Anchor (0.476, 0.637), Warden (0.534, 0.661).
- **Coverage score 0.99** (band 0.9 to 1.1; sketch 1.02).
- **The painted slope is wider than the sketch, so the rim sees less.** A Nova Bomb on the best rim spot sees 15% of the road (sketch 22%), a Starfall Array 34% (sketch 42%). The nearest rim spot is still 134 px from the road and a moth reaches 117, so **the rim is still safe from every moth.**
- **The choice between floor and rim is still real, and it now leans to the floor.** With every tower on one kind of ground, both win Normal 40 of 40. At a much harder Normal (0.60) the floor plan wins 39 and the rim plan 18 (sketch: 23 each). The best plan still uses both: 10 pieces on the floor, 14 on the rim, 3 on the road.

### No change to the waves

Four lighter versions of Waves 2 and 3 were tried for the student who only follows the Intel cards. On 8 rolls one looked better; on 40 rolls none did (the drafted waves win 64 of 80 over two build orders, the others 62 to 69). With the test plan lines of section 6 and the drafted waves, that student wins Normal 37 of 40 in the better build order. The waves stay as drafted.

### Health on the real map

| | Health | What set it | Band |
|---|---|---|---|
| Easy | **0.30** (as drafted), half the creatures | Careless plan B wins 34 of 40. The robot was run at 0.28 (95.8%, 4 seeds) | 32 to 36 of 40 |
| Normal | **0.40** (as drafted) | Robot 61.8% (8 seeds) | 60 to 70 |
| Hard | **0.56** (draft 0.58) | Plan A with an 80% reader: 120 of 120, headroom 1.44 | 37 of 40; 1.35 to 1.55 |
| Expert | **0.58** (draft 0.60), 10% more creatures | Plan A wins 38 of 40 with a 95% reader | best plan 36 to 38 |

- **Hard neighbors** (headroom of plan A, 120 rolls each): 1.50 at 0.54, **1.44 at 0.56,** 1.38 at 0.58, 1.35 at 0.60. The robot wins only 2.5% at 0.56 (8 seeds; Hydra Pools 13.8%, Null Field 27%): **unplanned play almost never wins Hard here.** Headroom decides Hard, so 0.56 stands. If his play finds Hard too hard, 0.54 is the next number down (headroom 1.50).
- **Normal neighbors:** 0.38 gives 64.8%, 0.42 gives 59.4%.
- **Expert, 40 fresh rolls** (A, E): at 0.56, 38 and 37; **at 0.58, 38 and 31;** at 0.60, 34 and 22; at 0.62, 27 and 20. Plan E has no Starfall Array.
- **Expert needs the Nova Bomb.** The best plan found without one wins 37 of 40 at 0.44, 25 at 0.48, 3 at 0.52 and none at 0.58. Two searches from different starts agree. On the sketch it won 17 of 40. The brief's fix (15% off the Nova) was tried and does not help: plan A drops to 32 of 40, and the plan without a Nova stays at none, because its towers are the same. **Decided (Claude): the Nova keeps its numbers.** Mr. Scott's rule of Nov 30 allows an Expert that hinges on one key tower, and this is the level that teaches it. Hard can be won without it (34 of 40).

### The checks

- **Ground-hold check (Expert 0.58): passes.** All 38 walls lose 10 of 10. Top road trap share 31% (Poison Fog; limit 35). Plan A wins 8 of 8 and its top tower, the Nova Bomb, deals 41% (limit 60).
- **Rule 3:** passes for the eight towers that were run (limit 15 under the control). At Hard 0.56 the robot wins too seldom for a missing tower to show, so it ran at Hard 0.42 on three seeds (control 32.0%): Chrono Tower 5.7 under, Frost Totem 4.3, Nova Bomb 2.3, Gamma Ray 1.3; Tesla, Golem, Starfall Array and Mortar at the control or over it. The other towers were not run on the painting.
- **Smart plans** (`smart/*_traced.json`): A, the Hard plan and E win 8 of 8 on Easy, Normal and Hard; C (no Nova) 8, 8 and 7. Careless plan B: Easy 8 of 8, Normal and Hard 0 of 8.
- **Test Plans:** Intel cards: Easy 8 of 8, Normal 7 of 8, Hard 0 of 8. One of each: 8, 2 and 0. Kill box: 8, 6 and 0. Random plans: Easy 40 of 40, Normal 3 of 40, Hard 0 of 40. No Test Plan wins Hard, as on Hydra Pools, so Hard asks for a plan of the student's own.
- **Final waves and health:** `tools/power-plan/step9w8l4/waves_traced.json`. Raw output: `results/traced/`.
- **Not done:** the wall search was not repeated. Nova Shell, the weaker specialty, is still open: plan A never earns enough on Expert to buy either one, so its runs say nothing about it. The Easy robot has four seeds. Nothing was played in a browser: the picture is not wired into a level. Stage 2 runs `spot_check.py` and `engine_grid.py` (the Python rule counts 872 spots, the Lab 849).

> **Dec 29:** Mr. Scott won Expert at 0.58 with 1 of 20 on the Anchor ([Test 247](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [his board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-winning-plan-expert.jpg)). All four health numbers are final.

## 1c. Stage 2: the code and the prompts (Dec 27, Claude, Opus)

Built and tested on a scratch copy of Studio 0f2983e. Prompts S-500 to S-509 are on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md); every check is in [Test 227](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Health and waves did not change.** The built level gives the same answer as the level the health was set on in 64 of 64 battles.
- **The game allows the same 849 tower spots as the trace.** The Python rule's 872 is gone: both now say 849.
- **The Nova Bomb** is the Ember Cannon's shot in the Lab, and a high arc with one wide pale blue ring in the game.
- **Report 4 is true on the map:** the plain blast is 260 px across, and the straight part of the top road between its two bends is about 255 px.
- **The passage card** is built as section 10 says. The small points settled on the way are in Test 227.
- **Clips: 99,** 9 more than section 10 said at most. New: 39 words and word parts, 14 tap choices and bases, 34 card words, 8 passages, 4 card lines. The brief had not counted the tap choices and card lines; some word parts share an older recording.
- **Robot voices:** 63 of 64 right passages pass. The tile "mi" in immigrate plays "muh" and "to" in subtotal plays "toe". Watch subtotal and telepathy on a real mic (Test 227).
- **Scout reports:** 1, 3 and 4 open before Waves 2, 4 and 6, as planned. Reports 2, 5 and 6 sit at Waves 3, 5 and 7 for a longer battle.

## 2. How the waves come in

One rift, one road, one line. Each group starts 2.2 seconds after the one before it. Gloom Mothes come 0.6 seconds apart, Prism Drakes 1.3, Rift Hydras 2.2, Shade Lords 1.4, Null Swarm half a second.

## 3. The Nova Bomb

The plan's numbers, kept as they are:

| | Cost | Damage | Reach | Shots a second | Blast |
|---|---|---|---|---|---|
| Built | 300 | 193.6 | 9 | 0.16 | 5.0 |
| Upgrade 1 | 200 | 278.8 | 9 | 0.16 | 5.0 |
| Upgrade 2 | 300 | 387.2 | 9 | 0.16 | 5.0 |
| Supernova (specialty, 380) | | 424.1 | 9.5 | 0.17 | 6.0 |
| Nova Shell (specialty, 380) | | 645.4 | 9.5 | 0.15 | 3.5 |

- **One blast about every six seconds, on a very wide patch,** ground and air. True damage: it passes armor and shields and hurts a Prism Drake.
- **Good at:** a swarm. A moth swarm crawls close together, and one blast takes all of it.
- **Bad at:** anything alone and quick, and the six seconds between blasts. A moth that shuts it off as it is about to fire costs it a whole swarm.
- **What it is worth, one tower alone on Normal** (`results/solo.txt`; the camp cannot fall in this run). Harm per crystal:
  - North-west rim: Nova 11.9 (Supernova 10.9, Nova Shell 5.7). Gamma Ray 17.3, Tesla 15.4, Arc Lance 13.4, Mortar 13.0, Phase Sniper 12.4, Plasma 12.0, Starfall 11.1.
  - West pocket, on the floor: Nova 6.0. Arc Lance 8.1, Phase Sniper 7.1, Flamethrower 6.7, Tesla 6.7.
  - So alone it is an average buy. Its worth shows in a full plan, against swarms.
- **How much it matters: it decides Expert.** Three Novas deal 42% of plan A's damage on Expert (limit 60). Take them out and plan A wins 12 of 40 at 0.54 and none at 0.62. The best plan built without a Nova (plan C) wins 17 of 40 at the same health. On Hard the no-Nova plan wins 39 of 40, and the robot does about as well without it (Rule 3: 5.1 under control, limit 15).
- **Decided (Claude): the numbers stay for now.** The level's newest tower may be the key to its Expert. If the gap is still this wide on the painted map, stage 1b tries 15% off its damage together with a lower Expert (15% off alone costs plan A up to three wins and cannot lift plan C).
- **Nova Shell is the weaker specialty everywhere** it was tried. Stage 1b looks at it once the map is real.
- No reward path: both specialties open with it.
- The shell flies in a slow arc, and where it lands one wide soft ring opens and fades. No flash, no shake.

## 4. The Gloom Moth and the Prism Drake

| | Health | Speed | Anchor damage | Crystals | Notes |
|---|---|---|---|---|---|
| Gloom Moth | 380 | 1.4 | 2 | 9 | Every 4 seconds it shuts off the closest tower within 4.5 (117 px) for 2 seconds. Never a road trap or a Golem |
| Prism Drake | 560 | 1.3 | 3 | 12 | Flies. Armor 0.3. A laser does nothing to it |

- **The moth is the lesson of the level, and it is data only.** It is a big dark moth that crawls along the road with its wings folded, so it is a ground creature, and it dims the light of any tower it gets near. The rule is built: the Hornet Drone has shut off towers from World 6 on (range 3.5, every 6 seconds, 2 seconds). The moth uses the same rule with its own numbers. A student already knows the dim tower.
- **Decided (Claude): reach 4.5, every 4 seconds, for 2 seconds.** Tried from 5 / 3 / 2.5 down to the Hornet's own numbers (`results/jamgrid.txt`):
  - At 5 / 3 / 2.5 a plan with every tower on the floor wins 15 of 40 on Normal and the robot loses 25 points. The moth alone would decide the level.
  - At the Hornet's numbers the floor plan wins 35 of 40. The moth would hardly matter.
  - **At 4.5 / 4 / 2 a floor-only plan and a rim-only plan each win 23 of 40.** The two kinds of ground are worth the same, so the choice is a real one.
  - A careless plan with every tower on the floor still wins Easy 35 times in 40.
- **What a student sees.** One tower alone beside the road is off 87% of the time a swarm of four is in its reach. Four towers side by side share the jams and are each off 42 to 46% of the time. Over a whole battle, floor towers are off about a tenth of the time. So one tower by the road is a poor buy, and a group does better.
- **The Prism Drake is data only too.** Four towers do nothing to it: the Laser Turret, the Prism Tower, the Orbital Laser and the Ion Beam. Eleven more cannot hit anything that flies. Best against it per crystal: Gamma Ray, Arc Lance, Harpoon, Phase Sniper, Missile Silo.
- **The pair asks for two things at once:** a blast for the swarms, kept out of reach or in a group, and something that hits the sky without a beam.
- **A slow tower is needed on Hard, so the moth card says so** (the rule from Hydra Pools). Plan A with its two Chrono Towers taken out wins 0 of 40 on Hard; with them, 40. The card now ends: "A tower that slows the swarm gives the blast time to load."
- The plan's old `disables` flag on the moth is dropped; `jam` does the job.

## 5. The waves (draft)

Normal, Hard and Expert list (Expert sends 10% more of each). `tools/power-plan/step9w8l4/waves_draft.json` (mix L1).

| Wave | Creatures, in order |
|---|---|
| 1 | 10 Tomb Swarm, then **1 Gloom Moth alone** |
| 2 | 4 Jet Troopers, 4 Gloom Mothes, 4 Null Swarm, then **1 Prism Drake alone** |
| 3 | 5 Gloom Mothes, 2 Prism Drakes, 1 Rift Hydra, 6 Null Swarm, 3 Hornet Drones |
| 4 | 5 Gloom Mothes, 2 Shade Lords, 3 Prism Drakes, 1 Mirror Knight, 1 Rift Hydra |
| 5 | 5 Gloom Mothes, 3 Prism Drakes, 2 Shade Lords, 8 Null Swarm, 1 Mirror Knight, 1 Rift Hydra |
| 6 | 6 Gloom Mothes, 3 Prism Drakes, 2 Rift Hydras, 2 Shade Lords, 2 Mirror Knights, 8 Null Swarm, 4 Hornet Drones |
| 7 (Final Wave) | 6 Gloom Mothes, 4 Prism Drakes, 2 Rift Hydras, 3 Shade Lords, 2 Mirror Knights, 1 Void Hulk, 4 Gloom Mothes, 8 Null Swarm, 4 Jet Troopers |

- **Easy:** half of every count; the two lone scouts stay. Swarms are 2 or 3 moths. The Shade Lord is plainly visible on Easy, as before. The full list is `wavesEasy` in the file.
- **Totals:** 36 Gloom Mothes, 16 Prism Drakes, 7 Rift Hydras, 9 Shade Lords, 6 Mirror Knights, 34 listed Null Swarm, 1 Void Hulk, 8 Jet Troopers, 7 Hornet Drones, 10 Tomb Swarm.
- **Share of all creature health:** Gloom Mothes 26%, Rift Hydras 18% (their Null Swarm counted in), Prism Drakes 17%, Shade Lords 11%, Mirror Knights 9%, Null Swarm 8%, Void Hulk 4%, Jet Troopers 3%, Hornet Drones 3%, Tomb Swarm 1%. The two new creatures are 43%. Fliers 23%. Total 102,827 at health 1 (Hydra Pools 95,277).
- **The lessons of the last two levels are in:** a light Wave 1, each new creature first seen alone, no Rift Wraith anywhere, and at most 40 kills a wave (cap 80).
- **Only this one mix was tried.** A lighter Wave 2 is the first thing stage 1b tries (section 8).

## 6. Rules that are new

1. **None for the creatures.** Both are data only (section 4).
2. **The Nova Bomb needs its own code and drawing in the game.** The game picks a tower's shot by the tower's name. In the Lab it is the Ember Cannon's code with true damage, a slow shot and a wide blast.
3. **The slope** is a no-build shape with the message "No tower can stand on the slope", built the way the pool and the rift edge are.
4. **No Net Boat and no deep water** on this level. Nothing is copied from the Hydra Pools pool.
5. **Chrono harm 0.4 and Gamma Ray glow 0.5: both kept (Decided, Claude),** so both towers behave as they did on the last two levels. Road traps at full power; the ground-hold check passes with them as built.
6. **Two test plan lines (Decided, Claude).** Gloom Moth: Nova Bomb, Chrono Tower, Mortar. Prism Drake: Gamma Ray, Sonic Cannon, Arc Lance. This pair did best of those tried (section 8).
7. **Easy has its own wave list** (`wavesEasy`), as on the last two levels.
8. **Passage cards** (section 10): a new kind of Forge card, three reads, a line after the second and third reads, "Hear it", "See my pace", and one rule card.

## 7. Health (draft, on the sketch)

| | Health | What set it | Band |
|---|---|---|---|
| Easy | **0.30**, half the creatures | Careless plan B wins 35 of 40. Robot 96.0% (4 seeds) | 32 to 36 of 40; robot 85 to 95 |
| Normal | **0.40** | Robot 64.5% (8 seeds) | 60 to 70 |
| Hard | **0.58** | Plan A with an 80% reader: 40 of 40, headroom 1.45 | 37 of 40; 1.35 to 1.55 |
| Expert | **0.60**, 10% more creatures | Plans A, E, C win 38, 37 and 17 of 40 with a 95% reader | best plan 36 to 38 |

- **Easy is 0.30 (Decided, Claude; the robot's band says 0.36 or more).** The careless plan B, every tower on the floor, wins 35 of 40 from 0.24 to 0.30, 34 at 0.32 and 23 at 0.36. Easy is for the student who plans least, so the careless plan gets the say, as on Hydra Pools.
- **Normal neighbors:** 0.38 gives 67.9%, 0.42 gives 61.8%. Single seeds ran 48 to 77.
- **Hard is 0.58 (Decided, Claude).**
  - Headroom of plan A: 1.55 at 0.56, **1.45 at 0.58**, 1.42 at 0.60, 1.43 at 0.62, with 40 of 40 at each. The rule allows 0.56 to 0.62; 0.58 sits in the middle of it.
  - The robot wins 14.2% at 0.52 and 5.6% at 0.58. Planned play beats unplanned play by more here than on any level so far.
  - **Hard moved late.** The first reading came from a weaker plan and gave 0.52. Rule 3 and the Test Plans ran there. Stage 1b repeats both at the final number.
- **Expert, 40 fresh rolls with a 95% reader** (A, E, C): at 0.54, 40, 40, 37; at 0.58, 39, 39, 27; **at 0.60, 38, 37, 17;** at 0.62, 37, 35, 7; at 0.64, 35, 33, 1.
- **Expert can be won without the Starfall** (plan A never buys the one it holds, and plan E has none). Without the Nova it is a long shot (section 3).

## 8. Rule 3, the ground-hold check, headroom and the Test Plans

- **Rule 3 (Hard 0.52, limit 15 under control): passes for every tower that was run, on a weak control** (`results/r3_final.txt`). Eight seeds (control 14.2%): Gamma Ray 5.2 under, Nova Bomb 5.1, Frost Totem 4.6, Starfall Array 2.9. Four seeds (control 20.5%): **Chrono Tower 10.2 under,** Sonic Cannon 5.5, Flamethrower 5.0, Tesla 4.5, Golem 4.0, Mortar 4.0, Radar 3.0. The other towers were not run.
- **Ground-hold check (Expert 0.60): passes.** All 38 walls lose 10 of 10 (four shooters first, traps after; fourteen sets in the west pocket with and without a Radar, and Nova, Starfall, Phase Sniper and Arc Lance sets on the north-west rim). Top road trap share 29% (Poison Fog; limit 35). Plan A wins 8 of 8 and its top tower is the Nova Bomb at 42% (limit 60). The wall search ran 400 tries on four walls; none wins.
- **Hard headroom:** section 7. Plans E and C at 0.58: 40 and 39 of 40, headroom 1.46 and 1.26.
- **Test Plans** (`results/tp.txt`), at Easy 0.30, Normal 0.40, Hard 0.52:
  - Easy: every plan 8 of 8 except Ground heavy and Build only (0 each; neither can hit the sky). Random plans 40 of 40.
  - Normal: Kill box 8 of 8; Intel cards, Golem trap, Gravity cluster and Last stand 5 each; One of each 2; **random plans 2 of 40.**
  - Hard: every plan 0 of 8, Intel cards included, as on Hydra Pools.
- **A student who only follows the Intel cards wins Normal 5 times in 8.** It loses in Wave 2: the four Jet Troopers and the lone Prism Drake get past a board that is still being built. With the test plan lines of section 6 it wins 6 of 8. **Stage 1b tries a lighter Wave 2 first,** before it touches health.

## 9. The smart plans

All in `tools/power-plan/step9w8l4/smart/`. A, C and E win 8 of 8 on Easy, Normal and Hard.

| Plan | What it is | Expert 0.60, wins of 40 |
|---|---|---|
| A (`A_draft.json`) | The best found (about 3,500 search steps). 21 pieces: 7 on the floor, 11 on the rim, 3 on the road. **3 Nova Bombs** (one on the floor between the legs, two on the rim, all bought before Wave 3), 3 Teslas, 2 Chrono Towers, Mortar, Photon Spire, Radar, Sonic Cannon, 2 Plasma, Missile Silo, 2 Ion Beams, Arc Lance, Spike Pit, Golem | 38 |
| E (`E_draft.json`) | Plan A with no Starfall Array, searched 200 steps more. 24 pieces | 37 |
| C (`C_draft.json`) | 22 pieces, **no Nova Bomb:** 2 Teslas, Chrono, Photon Spire, Radar, Mortar, a Starfall on the floor, Cryo, Orbital Laser, 2 Plasma, 2 Rockets, 2 Ion Beams, Missile Silo, Phase Sniper, 2 Golems, Sonic, Spike Pit, Poison Fog | 17 |
| B (`B_draft.json`) | The careless plan, the same eight towers as on Hydra Pools: 2 Teslas, Laser, Flamethrower, Shock Trap, Drone Bay, Mortar, Plasma; 7 on the floor, three upgraded, no Radar, no Nova | Easy 35 of 40; Normal, Hard and Expert 0 |
| `floor_only.json`, `rim_only.json` | 12 floor towers; 19 rim towers. Searched for Normal | Normal 40 of 40 each; Hard and Expert 0 |

- Damage in plan A on Expert: Nova Bomb 42%, Tesla 24%, Mortar 8%, Photon Spire 6%, Sonic 6%, Plasma 5%, Chrono 5%, Missile Silo 2%.
- **The best plan uses both kinds of ground.** A plan that stays on the floor or stays on the rim wins Normal and loses Hard.
- **The Starfall Array is not needed here.** Plan A never buys its one; plan C uses one on the floor.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 41)

**Lesson:** a short passage, read again. Reading the same short text several times, with feedback after each read, is the best supported way to build fluency: the words first, then ease and expression. Hydra Pools stopped at one sentence. This level reads three, three times. The boss takes the story cards.

**Locks (4), each one Latin pair with one Greek pair:**
- con-, com-, tele-, auto-
- in-, im-, photo-, micro-
- ex-, sub-, bio-, geo-
- inter-, trans-, graph, -meter

Rift Edge taught the Latin prefixes, Null Field the Greek parts, and Hydra Pools mixed each family with itself. Here both families sit in one lock, so a student has to tell them apart on sight.

**The pool** (`docs/word-plan.json`, written by `tools/word_plan/w8l4_mkpool.py`; `tools/word_plan/w8l4_wordcheck.py` 0 flags). 64 real words, 16 for each lock, and 12 made-up words (share 0.15). In each lock the first ten come back as built and the last six are new.

- **con-, com-, tele-, auto-:** connect combine compare confirm compose telegraph teleport autopilot telethon automated; construct consider communicate telepathy autofocus autocomplete
- **in-, im-, photo-, micro-:** include invent import impolite incomplete photogenic photography microwave microchip microbes; inhabit imprint immigrate photoshoot photocopies microplastic
- **ex-, sub-, bio-, geo-:** expand extend extinct subzero submit biologist biome zoology geography geothermal; explore expect subtotal biofuel biodegradable geoscience
- **inter-, trans-, graph, -meter:** interact internet interval translate transfer graphics infographic speedometer centimeter odometer; intersection interface translucent topographic altimeter graphed
- **Made-up words (tap only):** comzump teleclug autoflimp, imvump photoclug microzump, exshog subplish geovump, interclug transvump plishmeter.
- **Middle school words: 45 of 64.**

**Decisions**
1. **No new word part and no new kind of lock.** A lock is won on words the checker can hear. The Dec 6 draft (one lock called "passage", a pool of school words with older patterns such as cause and effect) is replaced.
2. **Ten back, six new.** The 40 returning words keep their built tiles, clips and mic rules. The 24 new words are made of the same parts, the same carry-over check as on Hydra Pools with a lighter load, because the passages are the new work here.
3. **Eleven first picks were swapped** because the checkers could not read them (for example photosynthesis, paragraph, television, barometer). Their stand-ins: telepathy, autocomplete, imprint, photoshoot, photocopies, geoscience, translucent, topographic, altimeter, graphed, subzero.
4. **Tiles and cards follow the older rules.** The prefix or Greek part is its own tile: con | struct, com | mu | ni | cate, auto | fo | cus, photo | shoot, micro | plas | tic, bio | de | grad | able, inter | sec | tion, trans | lu | cent, top | o | graph | ic, al | ti | meter. A Latin word shows its Rift Edge card and follows the Rift Edge mic rule; a Greek word its Null Field card and rule. The strong beat moves in seven words: photography, biologist, geography, speedometer, odometer, telepathy, altimeter.
5. **Passage cards take the place of the sentence cards,** at the same share (2 to 4 word cards between two of them, about 1 Forge card in 4). A passage is three sentences and 18 to 26 words, holds at least three pool words of its lock (Latin and Greek), and keeps the marks of Hydra Pools. Eight passages, two for each lock.
6. **Each passage is read three times,** with 2 to 4 word cards between reads. A new passage starts only when the last one has had its three reads. Three reads is where most of the gain is. The card names the job of each read: "First read. Get each word." "Second read. Keep the words and follow the marks." "Third read. Make it sound like speaking."
7. **A read pays for three words,** toward the lock of the passage. Pay never depends on speed, and the second and third reads pay the same as the first, so going back is never the worse deal.
8. **On the mic the passage is read one sentence at a time,** as a Rift Seal is. The speech checker takes less than 30 seconds of sound, and a slow reader needs more than that for 26 words. The words are checked and the marks are not. A read is right at 9 words in 10, and little words never cause a miss unless they are left out. Under that, the missed words turn amber and the read is tried again, as a sentence card is today.
9. **The student sees their own gain, and no clock.** After the second and third reads the card shows one line, for example "First read: 19 of 22 words. This read: 22 of 22." Words a minute is measured silently on the mic, as the Seal does, and kept on the device. It shows only when the student taps "See my pace" after the third read: their own three numbers side by side. No goal, no rank, no countdown (question 3 asks Mr. Scott).
10. **The model is one tap away and never plays by itself.** "Hear it" plays the recorded passage, read smoothly with its marks. Mr. Scott found the automatic read back on Hydra Pools annoying, so nothing plays unasked. Every word can still be tapped.
11. **The tap path never gets a fluency number.** The student reads, taps Done, and one sentence comes back with a word missing and three choices. Each of the three reads asks about a different sentence, so each read needs the passage again. All three choices fit the sentence, so only the passage tells which is right.
12. **One rule card, never a lock:** "Read it again".
13. **Records.** A passage read aloud is saved like a Seal read. Nothing new is collected.
14. **Kept out:** geomagnetic and autoshog, the Rift Scan's unpracticed words, and any "meth" tile.
15. **No new heart words and no Rift Seal.**

**Rule card (checked)**

| Title | Lines | Spanish note |
|---|---|---|
| Read it again | Good readers go back. The first read is for the words. The next read is for the sense and the sound. | Leer otra vez no es empezar de cero. Cada lectura sale mejor. |

**Cards a student reads** ([docs/W8-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-ORDERS.md); `check_passages.py` 0 flags, 357 distinct words; order tool `tools/battle-orders/w8l4_orders.py`, 48 orders, 8 passage cards and 24 questions ok)
- **8 passage cards.** Two of them:
  - A scout sent a plan by telegraph at dawn. Did the captain confirm it? Yes, and the crew will construct a nova by the road.
  - It is subzero in the hollow at night. "Expect moths at dusk," the biologist said. They wake when the floor cools, and they come in swarms.
- Each kind of mark (a comma, a question mark, an exclamation mark, a quote with a tag) shows on four of the eight cards.
- 48 battle orders, 12 for each lock; 13 are dialogue.
- 6 scout reports with inference questions. First pick for the three that open: report 1 before Wave 2 (the tower by the road goes dark and the one on the rim keeps on), report 3 before Wave 4 (three beams do nothing to a glass drake), report 4 before Wave 6 (the nova is slow and its blast is wide).
- Intel and tower card text for the Gloom Moth, the Prism Drake, the Nova Bomb and its two specialties.
- **Names on the cards:** "the nova" or "the nova tower" (bomb cannot be read), "a blast", "the moth", "a moth swarm", "the glass drake" (prism cannot be read; the Mirror Knight was "the glass knight"), "the hollow", "the floor", "the slope", "the rim". A moth will "jam" a tower, the Hornet Drone card's word. The Nova Shell card says "Shell".
- **For stage 2 to check against the built numbers:** report 4 says one blast lit the road "from bend to bend", and the moth card says "a few seconds".
- **Checked by one reader only:** that the wrong choices fit and that only the passage tells the answer. The loosest questions are card 7 read 2, card 2 read 2, card 6 read 1 and card 8 read 3. The loosest orders are 8, 23, 43, 44 and 48.

**Clips stage 2 will need** (counted against both sound manifests in the Studio at 9f75816)

| Kind | New clips |
|---|---|
| Real words | 20 (the 40 returning words and 4 others have one) |
| Made-up words | 12 |
| Word parts (tiles) | 12: cate, cent, ed, ence, grad, grate, hab, ies, lu, pa, sci, thy |
| Card words | 33 |
| Order choice words | 3: intervals, transferred, translated |
| Passages | 8 |
| **Total** | **about 88 to 90** (Hydra Pools: 148) |

The eight passage clips matter most. Each is the model a student hears on "Hear it", so it has to be read smoothly and the way its marks ask. Stage 4 (his listening) is where that is judged.

## 11. Art

[docs/ART-LIST-W8.md, Level 4](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md): W8-L4-A the map (first, then sync so Claude can trace it), W8-L4-B Nova Bomb, W8-L4-C Gloom Moth, W8-L4-D Prism Drake. Each has a request ready to paste.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch. Stage 1b repeats them on the painted map.
- **Rule 3 and the Test Plans on Hard ran at 0.52, and Hard is now 0.58.** At 0.58 only the control was run. Rule 3 has rows for 11 towers; the rest were not run, and seven of the 11 have four seeds.
- **Rule 3's control is weak** (14.2%).
- **Expert without the Nova Bomb wins 17 of 40.** The gap between plans A and C is wider than on Hydra Pools (38 and 30 at this stage).
- **The Chrono Tower matters a great deal on Hard** (plan A without its two wins 0 of 40). No plan was searched for a replacement, so it is not known whether another slow tower can stand in.
- **A student who follows the Intel cards wins Normal 5 or 6 times in 8.** On Hydra Pools it was 8.
- **Easy 0.30 is over the robot's band on purpose** (96.0%).
- Only one wave mix was tried. The careless plan was run on one set of 40 rolls.
- The wall search ran 400 tries on four walls (Hydra Pools: 1,000).
- The Expert counts in `waves_draft.txt` are rounded by the Lab helper's own sum, not by the game.
- The passage card exists nowhere yet. Stage 2 writes and tests it: three reads, the hand-off from sentence to sentence on the mic (the phrase card waits 4 seconds of quiet today), the line after a read, "Hear it", "See my pace", the tap questions and the saved record.
- The mic was not run on the new words or the passages. Stage 2 runs the robot voice test before the Words batch. Two tiles to listen for: "to" in subtotal and "mi" in immigrate.
- Eight new words are not in the pronouncing dictionary (autofocus, autocomplete, photoshoot, microplastic, subtotal, biofuel, geoscience, graphed). They pass by rule: a taught part plus a rest that passes. Same kind as "graphing" on Null Field.
- The Test Plans alarms list needs the built level (stage 6). The reading pay with passage cards was not run.

## 13. Questions for Mr. Scott (answered Dec 27)

**His answers:** the map is fine, the passage cards are fine, "See my pace" stays, the card names are fine, the looks are fine. **One change: no leeches.** He picked Blackout Hollow, with the Gloom Moth as its creature. The questions below are as he was asked them, with the new names.

1. **The map.** One road in an S across the floor of a sunken hollow ([sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-sketch.png)). Towers go on the floor beside the road, where a moth can shut them off, or up on the rim, where they are safe and see less road. Nothing can stand on the slope between. Good for this level?
2. **Passage cards.** The sentence cards become short passages of three sentences (18 to 26 words), and each one is read three times, with a few word cards between reads. A read pays for three words. On the mic it is read one sentence at a time. Is three sentences, three times, right for your students?
3. **"See my pace".** After the third read a student may tap "See my pace" and see their own words a minute for the three reads, side by side. Nothing shows unless they tap, there is no goal and no clock on screen, and the tap path never shows a number. Keep it, or leave words a minute out of the student's view?
4. **Names on the reading cards.** The buttons say Nova Bomb and Prism Drake. The cards a student reads say "the nova tower" and "the glass drake", because bomb and prism cannot be read with the patterns taught. Fine?
5. **The looks.** The Nova Bomb: a steel cradle holding one large shell of dark glass with a pale light inside; no fuse, no cartoon bomb. The creature that jams towers (asked as the Rift Leech, now the Gloom Moth: a big dark moth that crawls with its wings folded, with a faint pale glow on its wing edges). The Prism Drake: a lean flying drake with plates like clear cut crystal. Fine for your students?

**For you to know, no answer needed.** A moth shuts a tower off for 2 seconds, the same dim tower the Hornet Drone has caused from World 6 on; here it happens much more often. Expert leans on the Nova Bomb more than any level has leaned on its new tower, and that is the number most likely to change on your painted map.
