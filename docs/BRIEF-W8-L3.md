# W8-L3 Hydra Pools: level brief (stage 1)

Written December 27, 2026 (Claude). Two helper sessions did the Lab runs and the reading text; Claude set the reading design and made the calls marked "Decided". Studio 7abc826, read only. All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w8l3/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w8l3/README.md)).

Hydra Pools is the third level of World 8, The Rift Core. Its road runs round a wide pool, so the middle of the map is water and only a long reach can fire across it. The new tower has that reach. In reading, the phrase cards grow into whole sentences with their marks.

## Where the level stands

| | |
|---|---|
| Level | W8-L3 Hydra Pools, World 8: The Rift Core |
| Reading lesson | Sentence cards: whole sentences of 4 to 6 words with their marks (period, comma, question mark, exclamation mark, quotation marks). No new word part: four locks mix the Latin prefixes of Rift Edge and the Greek parts of Null Field, half returning words and half new ones |
| Map | Own map, painted and traced ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-traced.jpg); section 1b). **One road that runs three quarters of the way round a long pool, then hooks round and down to the camp. No tower can stand in the pool** |
| New tower | Starfall Array (rains photon bolts on a wide patch of road from very far away; goes through armor and shields) |
| New creatures | Rift Hydra (big and slow; when it falls, three Null Swarm come out), Shade Lord (hidden, fairly quick, shielded) |
| Waves | 7 |
| Start | 820 crystals |
| Health (on the painted map, section 1b) | Easy 0.28 with half the creatures, Normal 0.42, Hard 0.56, Expert 0.56 with 10% more creatures |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal and the Gamma Ray's glow is 0.5 of normal, both as on Null Field. Road traps at full power |

## 1. The map (sketch)

Picture: [docs/W8-L3-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift, deep teal = the pool, tan = the road, small arrows = the way creatures walk). Data: `tools/power-plan/step9w8l3/map.json`.

- **One rift** on the north edge at (0.36, 0.09). **One road,** 2,064 px long. **Rift Anchor** at (0.79, 0.73). Warden at (0.88, 0.83).
- **The road's path:** straight down from the rift to the pool's north-west shore at (0.35, 0.34), west along the shore to the west bend at (0.17, 0.50), back east along the south shore through (0.47, 0.67), round the pool's east end at (0.73, 0.48) and up to (0.69, 0.35), one round bend over the top (0.72 to 0.79 wide, 0.295 high), then south down the outside of the east shore through (0.83, 0.56) to the Anchor.
- **The pool** is a long oval, centre (0.45, 0.50), about 706 px wide and 188 px tall on the 1400 x 782 painting. The water runs to the road's inner edge. Message when tapped: "No tower can stand in the pool". The north edge is open rift, as before: "No tower can stand over the rift".
- **The road goes about three quarters of the way round.** The north shore, between where the road meets the pool and where it leaves, is open rock.
- **Coverage score 0.96** (band 0.9 to 1.1). 1,523 tower spots. The longest straight run is 14% of the road. Only 7% of the ground sees the road in two passes with a medium reach, so this is a one-pass map.
- **The strongest ground is the east band,** the strip of rock between the east shore road and the way out, around (0.78, 0.49). A medium tower there sees 40% of the road. A Starfall Array there sees 45%.
- **The Starfall's own ground.** Its best single spot is (0.71, 0.62), south-east of the pool: 51% of the road. From the north shore, around (0.52, 0.36), a medium tower sees none of the road and a Starfall sees 41% in three separate passes, firing across the water.
- **No spot lets the Starfall see nearly the whole road.** The best is 51% (54% with a specialty's longer reach).
- **This level's map idea:** a road round water. Null Field gave a strong middle (the crossing). Here the middle is water, so a tower on one shore cannot reach the other unless its reach is long. A student has to choose a shore, or buy the reach.
- **The Lab can already run this.** No new rule is needed for the map.
- **For the painter:** the water must reach the road's inner edge all the way round, with no strip of rock between them.
- **Tries** (`results/m*.txt`): 13 plain shapes (a road that only circles the pool scores 0.57 to 0.88: a medium tower sees too little), 213 sizes of three families, 36 hooks with a wide flat pool (0.87 to 1.16), 48 hooks with a round bend (0.81 to 1.04; the pick is one of these). **A rock island in the pool was tried and left out:** on this pool it is weaker ground than the east band, and in a small round pool it let the Starfall see 73% to 82% of the road.

## 1b. Stage 1b: the traced map (Dec 27, Claude)

Mr. Scott painted the map and synced it (Studio 7ba812d, art only: one picture, 1400 x 782, 142 KB; lint and build pass). **Where this section and the sketch numbers in sections 1 and 5 to 9 differ, this section is the one to build.**

- **The painting follows the sketch; no redo.** One rift, one road three quarters of the way round the pool, the hook over the top, and the lamp at the end. The pool is 695 x 193 px with its centre at (0.45, 0.51) (sketch 706 x 188).
- **1,348 tower spots, all on open rock** ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-traced.jpg)). No tower on the open rift along the top, the swirl, the pool and its stone rim, the four crystal clusters, the lamp or the two crates. Cracks and loose stones are rock. Trace tools: `tools/placement/w8l3/`.
- **Measured centre line (painting px):** rift x 505, down to y 213, bend west at (473, 272), along the north-west shore through (326, 305), west bend at (243, 406), east along the south shore through (431, 507), (652, 526) and (878, 499), round the pool's east end at (1019, 380), up to (965, 255), over the top through (1058, 229) and (1115, 236), down the east side through (1166, 385) to the lamp at (1110, 570). Worst turn 53 degrees in 20 px (limit 180). Rift (0.361, 0.09), Anchor (0.793, 0.729), Warden (0.88, 0.83), open rock.
- **Coverage score 0.96, inside the band (0.9 to 1.1; sketch 0.96).** The painted road is 2,054 painting px (sketch 2,064).
- **The pool has a stone rim** 15 to 35 px wide that reaches the road everywhere except the north shore, so no tower fits between road and water. The north shore's legal ground starts about 0.03 further north than the sketch, and the Starfall Array sees 36% of the road from there (sketch 41%). Its best spot is south-east of the pool near (0.71, 0.63), with 51%.
- **Dark creatures will show.** The rock's average brightness is 98 of 255 and the road is about 200.
- **Plans on the painting:** A moved three towers, C two, E one, B none.

### No change to the waves

The waves stay as drafted (mix h5). Four lighter versions of Waves 2 and 3 were tried so that a student who only follows the Intel cards could win Hard. None worked at any Hard number from 0.50 up, and the best of them gave a strong plan more room (headroom up 0.07 to 0.09), which would push Hard higher again. The tries and the reasons are kept in `tools/power-plan/step9w8l3/mkwaves.py`.

### Health on the real map

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.28** (draft 0.32), half the creatures | 98.5% (4 seeds) | 85 to 95; over the band is accepted here (see below) |
| Normal | **0.42** (as drafted) | 65.9% (8 seeds) | 60 to 70 |
| Hard | **0.56** (draft 0.52) | 13.8% (8 seeds) | set by the headroom check |
| Expert | **0.56** (draft 0.54), 10% more creatures | plans A, C, E win 36, 26 and 19 of 40 | set by smart plans |

**Easy is 0.28 (Claude), for the careless plan.** Plan B (a student who builds with little thought) wins 36 and 32 of 40 on two sets of rolls at 0.28, and 31 and 29 at 0.32. Easy is the setting where that student should still win most games. The robot sits over its band (98.5%), and that is accepted.

**Hard is settled at 0.56 (Claude).**
- A plan searched for Hard with the 80% reader (`smart/A_hard_traced.json`: 2 Starfall Arrays, 2 Mortars, 2 Golems, 2 Frost towers, a Photon Cannon) has headroom 1.68 at 0.52, 1.64 at 0.54, **1.56 at 0.56** and 1.51 at 0.58 (120 rolls each). Two later versions of it read 1.58 and 1.59 at 0.56. The rule is 1.35 to 1.55. Null Field was accepted at 1.56, and 0.56 is taken here for the same reason, with the two points below against going higher.
- **The robot wins 13.8%** (Null Field 27%), and 8.9% at 0.58.
- **A student who only follows the Intel cards loses Hard** (0 of 8 at every number from 0.36 up; on Null Field 4 of 8). The plan loses in Waves 2 and 3 to Hornet Drones and Shade Lords. Changing the waves or the two new Intel lines did not fix it. **This is the level's open doubt.** It wins Normal 7 of 8 and Easy 8 of 8.
- The 80% reader wins 39 of 40 with the Hard plan and 40, 39 and 39 with A, C and E, so Hard is fair for a student who plans.
- Mr. Scott's play (stage 8) is the final check. If Hard feels too hard, 0.52 is the next number down.

**Normal neighbors:** 0.40 gives 69.1%, 0.44 gives 63.4%.

**Expert, 40 fresh rolls with a 95% reader** (A, C, E): at 0.52, 38, 34, 35; at 0.54, 38, 28, 26; **at 0.56, 36, 26, 19**; at 0.58, 34, 17, 12. It can still be won without the Starfall Array (C) and without the Gamma Ray (E). Null Field Expert reads 36, 26 and 21. With the same reader the three plans win 40, 40 and 39 on Hard 0.56, so Expert stays the harder setting.

### The checks

- **Rule 3 (Hard 0.56, limit 15 under control): passes for all 35 towers, on a weak control.** Ten towers on eight seeds (control 13.8%): the lowest are Plasma 8.4 under and Radar 5.8 under. The other 25 on the two seeds with the highest control (18.5%): the lowest are Chrono 5.5 under and Frost 4.0 under. A control this low can hardly fall 15, so two more runs back it: Hard 0.54 (control 17.0%, lowest Plasma 10.4 under) and Hard 0.42 (control 45.2%, seven towers, lowest Plasma 3.8 under).
- **Ground-hold check (Expert 0.56): passes.** All 30 walls lose 10 of 10. `search.mts` tried 1,000 versions of each of four walls and none wins. Plan A wins 8 of 8 and its top tower, the Starfall Array, deals 47% (limit 60). Top road trap share 21% (Poison Fog) (limit 35).
- **Two best plans.** Plan A (`smart/A_traced.json`, 18 pieces, 3 Starfall Arrays) is the Expert plan. The Hard plan leans on the Starfall Array too much for Expert (60% of its damage). The saved best plan will be Mr. Scott's winning plan at stage 8, as always.
- **Smart plans** (`smart/*_traced.json`): A, the Hard plan, C and E each win 8 of 8 on Easy, Normal and Hard with the Anchor at 12.0 or more. Careless plan B: Easy 8 of 8, Normal and Hard 0 of 8, Expert 0 of 40.
- **Test Plans.** Intel cards: Easy 8 of 8, Normal 7 of 8, Hard 0 of 8. One of each: 8, 0 and 0. Random plans: Easy 39 of 40, Normal 4 of 40, Hard 0 of 40. Every other plan loses Hard.
- **Final waves and health:** `tools/power-plan/step9w8l3/waves_traced.json`. Raw output: `results/traced/`.
- **Not done:** Rule 3 for the 25 other towers has two seeds each. The Easy robot has four seeds. The search for the Hard plan was still gaining a little when it stopped, so a longer search could read 0.58. The stage 1 side questions (Gamma Ray and Chrono at full power, zap towers alone, the camo and split checks) were not repeated on the painting. The Test Plans alarms list waits for the built level (stage 6). Nothing was played in a browser: the picture is not wired into a level. The tower ground was checked by eye; stage 2 runs `spot_check.py` and `engine_grid.py`, and looks at why the Python rule counts 1,405 spots and the Lab 1,348.

## 1d. The Net Boat on the pool (Mr. Scott, Dec 27)

The pool is deep water and takes the Net Boat, at most 2 (S-490, [Test 220](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Where this brief says no tower can stand in the pool, read: no tower except a Net Boat. The brief left the boat out by mistake. Health does not change.

## 1e. Stage 6: what changed (Dec 27, Claude, Opus)

The built level passes ([Test 221](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Health and waves do not change. S-491 fixes three things: the hydra's three small ones come out one behind the other (side by side, they covered each other), the Hydra card says to slow them, and its picture loses the white gaps.

**The Hard doubt is answered.** The Intel cards plan loses because no card names a slow tower. An ordinary plan with a Frost Totem and a Stone Golem wins Hard 33 of 40 with the 80% reader. For World 8 Level 4: when a level needs slowing, one creature card must say so.

## 1f. His play (Dec 27)

Hard 0.56 is locked. The recorded sentence no longer plays after a right read (S-493). The parts pret, val and ted are read the way they are spelled (S-494). [Test 223](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## 1c. Stage 2: the code and the prompts (Dec 27, Claude, Opus)

Built and tested on a scratch copy of Studio 7ba812d. Prompts S-478 to S-487 are on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md); every check is in [Test 217](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Health did not change.** The built level gives the same answer as the level the health was set on in 64 of 64 battles.
- **The hydra's three small ones now come out side by side.** The game's split rule put the third one exactly on top of the second, so a student would have counted two. Wins are the same on every plan and difficulty tried, also on 40 fresh rolls for six cells.
- **The locks use the boss levels' rule** (lockGroups). Every word keeps the pattern of its own Rift Edge or Null Field lock, so its card, tiles and mic rule are the built ones. Short names on the lock bar: con-, in- / ex-, inter- / tele-, photo- / bio-, -meter.
- **methodology splits method | ology.** The pool had it as meth | od | ology, and a tile that reads "meth" is a drug name. The word check now blocks it.
- **All four question sentences are yes or no questions.** The card says the voice goes up at the end. "Who took that photograph?" and "How long is a kilometer?" go down in natural speech. New: "Did you take that photograph?" and "Did you write a biography?"
- **No sentence uses "read".** The speech checker expects it to sound like "red" and failed every right reading.
- **The comma cards show two lines,** the comma and the period, because each of those sentences ends with a period.
- **The Shade Lord card was wrong about the sniper.** The Phase Sniper hits a hidden creature and shows it to no other tower. The card now says so. The star tower card no longer says it is slow to load.
- **Scout reports:** 1, 3 and 5 sit before Waves 2, 4 and 6, as the brief picked.
- **Tower ground:** the game and the ground map agree on all 1,348 spots. The 1,405 in the trace notes counted ground under the buttons at the screen's edges.
- **The mic on robot voices:** 182 of 217 right readings of the new words pass, 30 open the Sound check, 5 miss. Sentences: 60 of 64 right readings pass, all 64 wrong ones are caught.
- **The three pictures are not in the Studio yet.** The code stands in three older ones; S-483 stops if a new one is missing.

## 2. How the waves come in

One rift, one road, one line. Each group follows the one before it. Rift Hydras come 2.2 seconds apart, Shade Lords 1.4, Null Swarm half a second.

## 3. The Starfall Array

The plan's numbers, kept as they are:

| | Cost | Damage | Reach | Shots a second | Blast |
|---|---|---|---|---|---|
| Built | 290 | 30.6 | 13 | 0.7 | 3.6 |
| Upgrade 1 | 195 | 44.0 | 13 | 0.7 | 3.6 |
| Upgrade 2 | 290 | 61.1 | 13 | 0.7 | 3.6 |
| Meteor Rain (specialty, 370) | | 64.5 | 14 | 0.72 | 4.6 |
| Star Spear (specialty, 370) | | 129.0 | 14 | 0.6 | 2.4 |

- **True damage and a blast,** ground and air. It hurts wraiths and passes armor and shields. Its blast hurts a hidden creature that stands near one it can see, but it cannot aim at a hidden creature.
- **Good at:** the far shore. It is the only strong tower that can stand on the north shore and reach the road.
- **Bad at:** price (775 crystals fully upgraded, 1,145 with a specialty) and anything hidden with nothing visible beside it.
- **What it is worth, one tower alone on Normal** (`results/solo.txt`; the camp cannot fall in this run, so every tower meets all seven waves). Harm per crystal:
  - East band: Starfall 8.0 (Meteor Rain 7.8, Star Spear 6.7). Gamma Ray 9.0, Tesla 8.2, Prism 7.7, Arc Lance 7.5, Photon Spire 7.2, Phase Sniper 7.1, Ion Beam 6.4, Photon Cannon 6.0. Cheap towers do better per crystal: Flamethrower 16.1, Missile Silo 14.4, Mortar 11.9, Plasma 10.3.
  - North shore: Starfall 13.4, Missile Silo 13.5, Phase Sniper 10.2, Photon Cannon 9.9.
  - So it is an average buy on ordinary ground and one of the best on the ground only a long reach can use. No change to the planned numbers.
- **How much it matters.** Two Starfalls deal 47% of plan A's damage on Expert (limit 60). Take them out and plan A falls from 38 wins of 40 to 10. A plan built without one (plan C) wins 30 of 40 at the same health and 39 of 40 on Hard. The robot on Hard wins as often without it. It earns its price and nobody is forced to buy it.
- **If plans A and C should sit closer** (a stage 1b choice, not needed now): 15% off its damage costs plan A about one health step.
- No reward path: both specialties open with it.
- Bolts fall as thin pale gold streaks with a soft ring where they land. No flash, no shake.
- **The old watch item "W8-L3 Hard Flamethrower gap 13.8" is gone.** The robot does better without the Flamethrower here.

## 4. The Rift Hydra and the Shade Lord

| | Health | Speed | Anchor damage | Crystals | Notes |
|---|---|---|---|---|---|
| Rift Hydra | 900 | 0.9 | 4 | 18 | When it falls, 3 Null Swarm come out where it was (zaps cannot hurt them) |
| Shade Lord | 600 | 1.2 | 4 | 14 | Hidden until a Radar Tower or Sentinel Lens shows it (the Phase Sniper sees it alone). A shield (the Obsidian Knight rule) |

- **The pair is the lesson of the level.** The Hydra is two jobs: a big slow target, then three small fast ones that a zap cannot touch. The Shade Lord asks for a way to see it before anything can aim. A student needs something for big targets, a blast or a photon chain for the three small ones, and a Radar, Lens or Phase Sniper.
- **Both are data only.** The split rule is built (Airship, Crystal Spider, Shadow Twin). Hidden and shielded are two separate built rules; no built creature has both, and each reads its own flag. **One flag to add at stage 2:** `camoEasyVisible` on the Shade Lord, so it is plainly visible on Easy as hidden creatures are in World 7.
- **Kills of the three small ones pay and count.** One Rift Hydra is 4 kills and 24 crystals, inside the World 8 kill cap of 80 a wave.
- **A plan of zap towers loses on every difficulty** (0 of 8; 20 Null Swarm walk through on Easy). A mixed plan is fine: the robot's random Easy plans with two or more zap towers win 85%.
- **A careless student with no Radar, Lens or Phase Sniper is not stuck on Easy.** Plan B has none of the three and lets no Shade Lord through on Easy. On Normal the same plan loses to Shade Lords (3.9 through a battle), which is the lesson working.

## 5. The waves (draft)

Normal, Hard and Expert list (Expert sends 10% more of each). `tools/power-plan/step9w8l3/waves_draft.json` (mix h5).

| Wave | Creatures, in order |
|---|---|
| 1 | 10 Tomb Swarm, then **1 Rift Hydra alone** |
| 2 | 4 Jet Troopers, 3 Crystal Spiders, 4 Null Swarm, then **1 Shade Lord alone** |
| 3 | 1 Rift Hydra, 2 Shade Lords, 6 Null Swarm, 4 Hornet Drones, 1 Rune Golem |
| 4 | 2 Rift Hydras, 2 Shade Lords, 1 Mirror Knight, 3 Crystal Spiders, 6 Tomb Swarm |
| 5 | 2 Rift Hydras, 3 Shade Lords, 8 Null Swarm, 1 Mirror Knight, 2 Shadow Twins |
| 6 | 2 Rift Hydras, 3 Shade Lords, 2 Mirror Knights, 2 Rift Wraiths, 8 Null Swarm, 4 Hornet Drones |
| 7 (Final Wave) | 3 Rift Hydras, 4 Shade Lords, 2 Mirror Knights, 2 Shadow Twins, 1 Void Hulk, 10 Null Swarm, 2 Rune Golems, 3 Crystal Spiders, 4 Jet Troopers |

- **Easy:** half of every count; the two lone scouts stay. One Rift Wraith, in Wave 6. The Shade Lord is plainly visible on Easy. The full Easy list is `wavesEasy` in the file.
- **Totals:** 11 Rift Hydras, 15 Shade Lords, 36 listed Null Swarm (plus 33 from Hydras), 6 Mirror Knights, 2 Rift Wraiths, 1 Void Hulk.
- **Share of all creature health:** Rift Hydras 29% (their Null Swarm counted in), Shade Lords 19%, Mirror Knights 10%, Null Swarm 9%, Crystal Spiders 9%, fliers 7%, Shadow Twins 5%, Rune Golems 5%, Void Hulk 4%, Rift Wraiths 2%, Tomb Swarm 2%. Total 95,277 at health 1 (Null Field 89,910).
- **Six mixes were tried.** Two findings shaped the list:
  - **No Rift Wraith in the last wave.** The extra waves (played until the Rift Locks open) repeat the last wave, and a plan with no light then met wraith after wraith: Easy and Normal hardly moved with health. Both wraiths sit in Wave 6.
  - **A light Wave 1.** The lone scout is a 900 health Hydra, so Wave 1 has only 10 Tomb Swarm before it.

## 6. Rules that are new

1. **None for the creatures,** beyond `camoEasyVisible` on the Shade Lord (section 4).
2. **The Starfall Array needs its own code and drawing in the game.** The game picks a tower's shot by the tower's name. In the Lab it is the Photon Cannon's code with a longer reach, a faster shot and a smaller hit.
3. **Chrono harm 0.4 and Gamma Ray glow 0.5: both kept (Decided, Claude), and neither is needed by a check here.** With the glow at full power the Gamma Ray still does not carry the level (Rule 3: 5.0 under control, limit 15; its share of plan A goes from 16% to 20%), and the level gets about one health step easier. Keeping both rows means a tower a student learned on Null Field behaves the same here.
4. **Road traps at full power.** The ground-hold check passes with Spike Pit, Poison Fog and Shock Trap as built.
5. **Two test plan lines.** Rift Hydra: Starfall Array, Mortar, Photon Spire. Shade Lord: Radar Tower, Phase Sniper, Tesla.
6. **Easy has its own wave list** (`wavesEasy`), as on Null Field.
7. **Sentence cards** (section 10): a phrase card whose text has a capital letter and marks, a mark on each card's data, five mark lines, and the recorded sentence played once after a right read on the mic.

## 7. Health (draft, on the sketch)

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.32**, half the creatures | 96.5% (4 seeds) | 85 to 95 |
| Normal | **0.42** | 66.6% (8 seeds) | 60 to 70 |
| Hard | **0.52** | between 24.0% (at 0.50) and 12.8% (at 0.54); set by the headroom check | 40 to 50 |
| Expert | **0.54**, 10% more creatures | plans A, C, E win 38, 30 and 20 of 40 | set by smart plans |

- **Easy is 0.32 (Decided, Claude; the robot's band says 0.36).** At 0.36 the robot wins 93.5%, but the careless plan B wins only 29 of 40. At 0.32 it wins 33 of 40 and at 0.28, 38. Easy is for the student who plans least, so the careless plan gets the say. Every built Easy so far is 0.12 to 0.22, so this is already the toughest Easy in the game. Stage 1b looks again.
- **Normal neighbors:** 0.40 gives 68.8% (8 seeds), 0.44 gives 59.5% (4 seeds). Single seeds ran 52 to 88.
- **Hard is 0.52 (Decided, Claude), and it is the weakest number here.**
  - Headroom of plan A with the 80% reader: 1.64 at 0.50, **1.55 at 0.52**, 1.52 at 0.54 (40 of 40), 1.47 at 0.56. The rule is 1.35 to 1.55. 0.52 is the lowest number the rule allows.
  - The robot wins 43.2% at 0.42, 24.0% at 0.50 and 12.8% at 0.54. Its own band would put Hard near 0.42, where a player who plans well has far too much room (headroom above 1.75).
  - **A student who only follows the Intel cards loses Hard** at 0.54 and at 0.42 (it wins 8 of 8 at 0.30 and 6 of 8 at 0.36). It loses to Tomb Swarm and Jet Troopers in the early waves, so stage 1b tries lighter early waves before it touches health, as Null Field did with its Shadow Twins.
  - Rule 3 below was run at 0.54, one step up. Stage 1b repeats it at the final number.
- **Expert, 40 fresh rolls with a 95% reader** (A, C, E): at 0.50, 39, 39, 37; at 0.52, 38, 36, 34; **at 0.54, 38, 30, 20;** at 0.56, 37, 21, 14; at 0.58, 32, 16, 5. Null Field's final reads 36, 26, 21. At 0.56 plan A wins only 7 of 8 on the report rolls, and the ground-hold check asks for 8 of 8.
- Expert can be won without the Starfall (C) and without the Gamma Ray (E).

## 8. Rule 3, the ground-hold check, headroom and the Test Plans

- **Rule 3 (Hard 0.54, limit 15 under control): passes for every tower, on a weak control** (`results/r3_all.txt`). Eight seeds (control 12.8%): Plasma 6.9 under, Golem 6.5, Tesla 6.4, Radar 4.0, Mortar 3.9, Starfall Array 0.0, Flamethrower 7.5 over; Gamma Ray 2.8 over (four seeds). Four high seeds (control 23.0%): Ember Cannon 10.5 under, Prism 9.8, Frost 9.2, Gravity 8.8, Sentinel Lens 4.8. Two seeds (control 24.0%): the lowest is Cryo, 9.0 under. Four of the eight seeds have a control near zero, so a row cannot fall far there; a small fail could hide. At Hard 0.42 (control 40.5%, two seeds, eight towers) nothing is more than 2.0 under.
- **Ground-hold check (Expert 0.54): passes.** All 30 walls lose 10 of 10 (four shooters first, traps after, with and without a Radar; two walls put four Starfalls on the north shore). Top road trap share 21% (Poison Fog; limit 35). Plan A wins 8 of 8 and its top tower is the Starfall Array at 47% (limit 60). `search.mts` ran 1,000 tries on four walls; none wins.
- **Hard headroom:** section 7. Plans C and E at 0.54: 39 of 40 each, headroom 1.28 and 1.34.
- **Test Plans** (`results/tp.txt`), run at Easy 0.36, Normal 0.42, Hard 0.54:
  - Easy: Intel cards 8 of 8, One of each 8 of 8, random plans 33 of 40 (37 of 40 at 0.28).
  - Normal: Intel cards 8 of 8, Kill box 8, Last stand 8, Golem trap 7. **One of each 0 of 8, random plans 1 of 40.** Spread-out plans lose to Shade Lords: with no strong middle, a Radar's ring covers only part of the road. Plans that bunch their towers win.
  - Hard: every plan 0 of 8, Intel cards included.

## 9. The smart plans

All in `tools/power-plan/step9w8l3/smart/`. A and C win 8 of 8 on Easy, Normal and Hard; E wins 8, 8 and 7 (Anchor left 13.6 to 20).

| Plan | What it is | Expert 0.54, wins of 40 |
|---|---|---|
| A (`A_draft.json`) | The best found (1,250 search steps). 14 pieces: **2 Starfall Arrays** (a Star Spear east of the way out, bought before Wave 1; a Meteor Rain south-east of the pool before Wave 3), 2 Mortars, 2 Gamma Rays, 2 Golems, 2 Frost towers, Missile Silo, Photon Cannon, Ion Beam, and a late Phase Sniper. No Radar | 38 |
| C (`C_draft.json`) | 22 pieces, **no Starfall Array:** Photon Cannon, 2 Missile Silos, 2 Mortars, Gamma Ray, 2 Plasma, 2 Poison Fog, 2 Teslas, 2 Golems and cheap towers. No Radar | 30 |
| E (`E_draft.json`) | 22 pieces, **no Gamma Ray:** 3 Starfall Arrays, 2 Photon Cannons, 3 Mortars, Missile Silo, 2 Golems, 2 Frost and others | 20 |
| B (`B_draft.json`) | The careless plan: 2 Teslas, Laser, Flamethrower, Shock Trap, Drone Bay, Mortar, Plasma; three upgraded; no Radar, Lens, Phase Sniper or Starfall | Easy 33 of 40 at 0.32; Normal 0 of 8, Hard 0 of 8, Expert 0 of 40 |

- Damage in plan A on Expert: Starfall Array 47%, Mortar 21%, Gamma Ray 16%, Photon Cannon 6%, Missile Silo 4%.
- Plan A with its Starfalls taken out: 10 of 40. With its Gamma Rays taken out: 7 of 40. Plans C and E show that a plan made without each one wins.
- **Plans A and C hold no Radar and still win.** Blasts hurt a hidden creature beside a visible one, and 0.3 to 1.0 Shade Lords get through a battle. A strong player can skip the Radar; a student who follows the cards builds one.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 40)

**Lesson:** a sentence and its marks. World 8's word parts were taught on Rift Edge and Null Field. This level mixes them and moves the reading up from a phrase to a whole sentence.

**Locks (4), each a mix of two older locks:**
- con-, com-, in-, im-
- ex-, sub-, inter-, trans-
- tele-, auto-, photo-, micro-
- bio-, geo-, -ology, graph, -meter

**The pool** (`docs/word-plan.json`, written by `tools/word_plan/w8l3_mkpool.py`; `tools/word_plan/w8l3_wordcheck.py` 0 flags). 64 real words, 16 for each lock, and 12 made-up words (share 0.15). In each lock the first eight come back from Rift Edge or Null Field and the last eight are new.

- **con-, com-, in-, im-:** complain command convince conclude inspect invisible impossible impact; confirm confess comment compose insist inform incomplete imbalance
- **ex-, sub-, inter-, trans-:** exclaim explode submerge subtract interrupt intercept transmit transport; explain extinct subside subplot interpret interval translation transatlantic
- **tele-, auto-, photo-, micro-:** telescope telephone automatic autograph photograph photon microscope microphone; telescopic telethon automated autonomy photographer photons microbes microscopes
- **bio-, geo-, -ology, graph, -meter:** biology biography geology geometry graph graphic thermometer kilometer; biome biotech geographic geographer zoology methodology odometer graphical
- **Made-up words (tap only):** conshog imflotch inzump, exflimp subshog transclug, telezump autoclug microvump, geoshog bioplish flimpmeter. Each is a taught part with a made-up base whose clip already works. None was used on the last two levels.
- **Middle school words: 49 of 64** (Null Field 47).

**Decisions**
1. **No new word part and no new kind of lock.** A lock is won on words the checker can hear. Expression is not that, so the marks are taught and never scored. The Dec 6 draft (one lock called "dialogue", a pool of older speech verbs) is replaced.
2. **Half back, half new.** The 32 returning words keep their built tiles, clips and mic rules. The 32 new words are made of the same parts (confirm, extinct, telescopic, geographer), so the student has to carry a part over to a word the game never showed. That is the check that the part was learned and the word was not memorized.
3. **Speech verbs on purpose:** exclaim, explain, complain, command, confirm, confess, insist, inform, interrupt and comment are pool words, because the sentences teach dialogue.
4. **Tiles and cards follow the older rules.** The prefix or Greek part is its own tile. A Latin word shows its Rift Edge card and follows the Rift Edge mic rule; a Greek word its Null Field card and rule. The strong beat moves in four new words: autonomy, photographer, geographer, odometer. Three new words blend the part into the rest and show beats: pho | tons, mi | crobes, bi | ome.
5. **Sentence cards.** The phrase card becomes one whole sentence of 4 to 6 words (all 16 are 4 or 5) with a capital letter and its marks. Same share (about 1 Forge card in 4) and same rules as a phrase card: two reads, pays for two words, counts toward the lock of its pool word, every word can be tapped, a tap path always, no timer and no speed number. 16 sentences, four for each lock. Every lock has one of each kind: a comma and a period, a question, an exclamation, a quote with a tag.
6. **The mic checks the words and ignores the marks.** The built phrase checker already reads only the letters, so marks cost nothing there. No mic can judge expression fairly, least of all for emergent bilingual students.
7. **The recorded sentence is the model.** The tap path already plays it (three sentences that differ by one word; pick the match). **New: after a right read on the mic, the card plays the sentence once,** so the student hears what the mark sounds like right after reading it (question 3 asks Mr. Scott about the feel).
8. **Five mark cards, never locks.** The sentence card shows the line for its own mark in place of the phrase line.
9. **Spanish notes on the marks.** Spanish opens a question with ¿ and an exclamation with ¡, so the reader knows from the first word. English marks only the end, and the note says to look at the end before reading. Spanish often writes dialogue with a dash; English uses quotation marks.
10. **Battle orders and scout reports carry the lesson.** 15 of the 48 orders are dialogue. Every scout report holds one spoken line, and four of the six inference questions ask what the speaker means or feels ("Nice darts," the captain said, and did not smile).
11. **Kept out:** geomagnetic and autoshog, the Rift Scan's unpracticed words.
12. **W8-L4 takes "short passages read again".** This level stops at one sentence.
13. **No new heart words and no Rift Seal.**

**Mark cards (checked; `period` is a mark's name and is not a checked word)**

| Mark | Line | Spanish note |
|---|---|---|
| Period | A period ends a sentence. Stop, and let your voice drop. | Igual que el punto en español. |
| Comma | A comma is a short pause. Do not stop. | Igual que la coma en español. |
| Question mark | A question mark ends a question. Let your voice go up at the end. | En español la pregunta empieza con ¿. En inglés la marca va solo al final, así que mira el final antes de leer. |
| Exclamation mark | An exclamation mark shows a strong feeling. Read it with a strong voice. | En español empieza con ¡. En inglés va solo al final. |
| Quotation marks | Quotation marks hold the exact words that a person said. Read them the way that person would say them. | En español el diálogo se escribe muchas veces con raya. En inglés se usan comillas. |

**Cards a student reads** ([docs/W8-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-ORDERS.md); `check_passages.py` 0 flags, 340 distinct words; order tool `tools/battle-orders/w8l3_orders.py`, 48 orders and 16 sentence cards ok)
- 48 battle orders, 12 for each lock, 12 different keys a lock. The key of every order is a pool word of that lock.
- 16 sentence cards. Examples: "Inspect the road, then build." "Can we intercept the swarm?" "My microscope is wet!" "Explain it," the captain said.
- 6 scout reports. They say only what is certain about the level, so they stay true if a count changes. First pick for the three that open: report 1 before Wave 2 (a radar beeps and no beast is in sight), report 3 before Wave 4 (three tiny beasts and zap), report 5 before Wave 6 (the tower cannot hit what it cannot see).
- Intel and tower card text for the Rift Hydra, the Shade Lord, the Starfall Array and its two specialties.
- **Names on the cards:** "the star tower" (starfall and array cannot be read; Claude changed the helper's "star dish", because the Radar Tower is drawn as a dish), "a bolt" or "a star bolt", "the hydra", "three tiny beasts" (small cannot be read), "the shade lord", "the shell" (shield), "the radar", "the lens", "the sniper", "the pool", "drops" (falls cannot be read). The Meteor Rain card says "Rain" and the Star Spear card "Spear".
- **For stage 2 to check against the built numbers:** the Shade Lord is called "fairly quick" and the Starfall "slow to load". A few orders joke about things the level never shows (a truck carries the star tower, the camp held a telethon to pay for one).
- **Checked by one reader only:** that the wrong choices of each order fit the blank and make no sensible order. The loosest are orders 12, 22 and 37. The sentence pairs were judged by ear for the mic, with no speech run; the closest are transmit and translate, impossible and invisible.

**Clips stage 2 will need** (counted against both sound manifests in the Studio at 7abc826)

| Kind | Count | New clips |
|---|---|---|
| Real words | 64 | 29 (the 32 returning words and 3 others have one) |
| Made-up words | 12 | 12 |
| Word parts (tiles) | 96 different | about 20 to 23: ance, bal, bi, crobes, fess, la, meth, mi, od, ome, pher, pho, phy, plot, pret, scopes, sist, ted, thon, tinct, tons, val, zo (pho, phy and mi may share older recordings, as on Null Field) |
| Card words | 312 different | 27: amazed, asked, beeping, bolts, bored, captain, costly, costs, fairly, finds, groaned, hydra, jobs, joked, laps, looked, needs, rains, reply, scans, shapes, shocked, tells, truck, whispered, would, yelled |
| Sentences | 16, with 32 wrong choices | 48 |
| **Total** | | **about 139, plus any new tap choices** (Null Field: about 180) |

The 48 sentence clips matter most. Each has to be read the way its mark asks, because the clip is the lesson. Stage 4 (his listening) is where that is judged.

## 11. Art

[docs/ART-LIST-W8.md, Level 3](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md): W8-L3-A the map (first, then sync so Claude can trace it), W8-L3-B Starfall Array, W8-L3-C Rift Hydra, W8-L3-D Shade Lord. Each has a request ready to paste.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch. Stage 1b repeats them on the painted map.
- **Hard is far under its robot band and the Intel cards plan loses Hard.** Both gaps are wider than on Null Field. The robot was not run at 0.52 itself, and Rule 3 was run at 0.54.
- **Rule 3's control is weak** (12.8%, four seeds near zero); 21 towers have two seeds.
- **Easy 0.32 is over the robot's band on purpose** (96.5%).
- The Gamma Ray and Chrono at full power were checked on saved plans, walls and four Rule 3 seeds only. No plan was searched for them.
- The Starfall with less damage was run on the saved plan A only.
- No island map was run through the robot.
- The Intel lines for the two new creatures are a first pick.
- The sentence card changes (capital letter and marks on the card, clip names for text with marks, the replay after a right read) exist nowhere yet. Stage 2 writes and tests them.
- The mic was not run on the new words or the sentence pairs. Stage 2 runs the robot voice test before the Words batch.
- The Test Plans alarms list needs the built level (stage 6). The reading pay with this level's cards was not run.

## 13. Questions for Mr. Scott (answered Dec 27)

**His answers:** yes to all five. The map idea, sentence cards of 4 or 5 words, the recorded sentence played once after a right read on the mic, "the star tower" on the reading cards, and both looks.

One message with five short answers is all this needs. "Yes to all" works.

1. **The map.** One road that runs most of the way round a long pool, then hooks round to the camp ([sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-sketch.png)). No tower can stand in the water, so most towers reach only their own shore. Good for this level?
2. **Sentence cards.** The phrase cards become whole sentences of 4 or 5 words with their marks: "Can we intercept the swarm?" and "Explain it," the captain said. You kept phrases at 3 to 5 words on Null Field. Is 4 to 5 words as a full sentence fine here?
3. **Hearing the sentence.** After a student reads a sentence right on the mic, the game plays the recorded sentence once, about two seconds, so they hear what the mark sounds like. Good, or would that slow the game too much?
4. **Names on the reading cards.** The tower button says Starfall Array. The cards a student reads say "the star tower", because starfall and array cannot be read with the patterns taught. Fine?
5. **The looks.** The Rift Hydra: a big three-necked serpent in dark violet scales with a pale glow along the seams where it will split. The Shade Lord: a tall figure in dull black violet plates with a crest, a cape of shadow and a round dark shield, faint until a Radar shows it. No skulls, no bones. Fine for your students?

**For you to know, no answer needed.** Hard is a draft at 0.52 and is the number most likely to move on your painted map. Easy is 0.32, the toughest Easy in the game so far, set so a student who plans carelessly still wins about four tries in five.
