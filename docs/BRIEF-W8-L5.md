# W8-L5 Heart of the Rift: last level brief (stage 1)

Written December 28, 2026 (Claude, Opus). Studio eabd3b4, read only. All numbers come from the Balance Lab on a scratch copy with the planned tower, creature and boss added. The map here is a sketch; stage 1b (section 1b) repeats the health runs on Mr. Scott's painted map, and its numbers are the ones to build. Lab tools: `tools/power-plan/step9w8l5/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w8l5/README.md)).

Heart of the Rift is the fifth level of World 8 and the last level of the game (41 of 41). It is the World 8 boss. Two rifts feed one road that winds round a deep pit, and the last boss comes up out of the pit. The words review every way the game teaches to read a long word, the Forge tells one story in eight parts, and the last Rift Seal ends it.

## Where the level stands

| | |
|---|---|
| Level | W8-L5 Heart of the Rift, World 8: The Rift Core (last boss) |
| Reading lesson | Story cards: "The Road So Far", eight parts, one question about meaning after each. Words: four locks, one for each way to read a long word. No new word |
| Map | Own map, painted and traced ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-traced.jpg), section 1b; [sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-sketch.png), section 1). **Two rifts, one last road, and a pit in the middle that takes no tower** |
| New tower | Photon Fortress (reaches the whole map, slow, one wide blast) |
| New creature | Rift Champion (armor and a shell) |
| Boss | The Heart of the Rift. At two thirds and at one third of its health it calls a champion out of each side rift |
| Waves | 7. **Waves 1 to 5 come from one rift each, and the scout report says which** |
| Start | 940 crystals (the plan's number) |
| Health (on the painted map, section 1b) | Easy 0.22 with half the creatures, Normal 0.32, Hard 0.42, Expert 0.45 with 10% more creatures (sketch: 0.22, 0.32, 0.36, 0.39) |
| Boss health | 6,000 (the plan said 12,000; the Vault Keeper has 4,400) |
| Level-only settings | Chrono Tower harm 0.4 and Gamma Ray glow 0.5, as on the last three levels. Road traps at full power. No Net Boat (no deep water) |

## 1. The map (sketch)

Picture: [docs/W8-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift and the pit, tan = the roads, small arrows = the way creatures walk). Data: `tools/power-plan/step9w8l5/map.json`.

- **This level's map idea: which side is next?** The west rift at (0.21, 0.09) and the east rift at (0.79, 0.09) each have a short road of their own. The two roads meet at the top middle, "the intersection", and become the last road. A student can build on a way in (early hits, on one side only) or on the last road (every creature, later). The scout report tells which rift is next, so a student who reads it can build on the right side in time.
- **The last road:** south to (0.50, 0.33), west to (0.31, 0.33), south to (0.31, 0.61), east under the pit to (0.69, 0.61), south to (0.69, 0.81), west to the **Rift Anchor** at (0.45, 0.81). It is 74% of each road. Warden at (0.51, 0.87).
- **The pit** (centre 0.49, 0.48) sits inside the road's first bend, on the spot that would see the most road. Message when tapped: "No tower can stand on the pit". The Heart comes up its north side and joins the last road.
- **Coverage score 0.91** (band 0.9 to 1.1). Roads 2,253 and 2,238 px. About 1,640 tower spots. **Two strong places, far apart:** around (0.38, 0.41), between the pit and the west bend, and around (0.59, 0.71), between the last two legs. A medium tower sees 39% of the road from the best spot. The best Starfall Array spot sees 59% (limit 60).
- **The game can already do this.** Three roads, and wave groups that name their road, are in the game since Gilded Crypt. The pit is a no-build shape.
- **Tries** (`results/m1.txt` to `m3.txt`): 24 sketches with three rifts in a row and no pit. A Starfall Array saw 61 to 85% of the road, too strong. Putting the pit on the best spot fixed it (48 and 54 sizes). Moving both rifts to the north edge brought the score into the band.

## 1b. Stage 1b: the traced map (Dec 28, Claude)

Mr. Scott painted the map and synced it with the Photon Fortress picture (Studio c1281ae, art only; the map is 1400 x 782, 173 KB; lint and build pass). **Where this section and the sketch numbers in sections 1, 3 and 5 to 9 differ, this section is the one to build.**

- **The painting follows the sketch; no redo.** Two rifts, two short roads that meet at the top middle, one last road, and the pit inside its first bend with the broken steps on the north rim. The road stands out from the rock.
- **1,477 tower spots by the Lab's count** ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-traced.jpg)). No tower on the open rift, the two swirls, the pit, the three crystal clusters, the lamp or the crates. **The painting has two wide open cracks that the sketch did not (west and east). They take no tower either,** because a tower on one would look like it hangs in the air. Thin cracks and loose stones are ground. Trace tools: `tools/placement/w8l5/`.
- **Roads (painting px):** west rift at x 294 and east rift at x 1106, both down to y 164 and in to x 700; then the last road down to y 258, west to x 433, down to y 477, east to x 966, down to y 633, west to the lamp at (630, 633). Each is 2,033 px long, and 76% of it is the last road. The Heart starts at the foot of the steps (692, 335), climbs them and joins the last road: 1,515 px. Worst turn 55 degrees in 20 px (limit 180). Anchor (0.45, 0.809), Warden (0.51, 0.866).
- **Coverage score 0.98** (band 0.9 to 1.1; sketch 0.91). The two strong places are where the sketch had them: west of the pit around (0.38, 0.39), and between the last two legs around (0.58, 0.71). The best Starfall Array spot sees 62% of the road (Claude's own limit is 60). It stays, because the Starfall deals 12% of the best plan's damage, and leaving it out costs the robot nothing that counts (Rule 3 below).

### Health on the real map

| | Health | What set it | Band |
|---|---|---|---|
| Easy | **0.22** (as drafted), half the creatures | Careless plan B wins 114 of 120, the same share as on the sketch. Robot 95.0% (4 seeds) | 32 to 36 of 40; robot 85 to 95 |
| Normal | **0.32** (as drafted) | Robot 67.1% (8 seeds) | 60 to 70 |
| Hard | **0.42** (draft 0.36) | Plan A with an 80% reader: 120 of 120, headroom 1.53 | 37 of 40; 1.35 to 1.55 |
| Expert | **0.45** (draft 0.39), 10% more creatures | Plan A wins 114 of 120 (38 of 40) with a 95% reader | best plan 36 to 38 |

- **Hard and Expert went up because Claude found better plans,** more than because the painting is easier. The sketch plan A moved to the painting wins 36 of 40 at the old Expert number (38 on the sketch). The new searches ran on 16 word rolls in place of 8, because many plans that won 8 of 8 won only 25 to 32 of 40 fresh rolls.
- **Easy** stays a little over its band for the reason in section 7: the last level should be winnable by a student who plans least. At 0.24 plan B wins 110 of 120 and the robot 94.8%.
- **Hard neighbors:** at 0.40 the best plans read 1.56 and 1.57, just over the band. The robot wins no Hard battle at 0.40 (8 seeds; Blackout Hollow 0.5%): **unplanned play does not win Hard here.** If Mr. Scott's play finds Hard too hard, 0.40 is the next number down, then 0.38.
- **Expert neighbors, plan A on 120 rolls:** 117 at 0.42, 115 at 0.44, 114 at 0.45, 109 at 0.46, 99 at 0.48.
- **The Heart** has about 8,800 health on Expert and falls 53 to 93% of the way down the road, after 30 to 48 seconds. On Hard it falls 41 to 54% of the way. **On Normal the best plan drops it after 17 seconds, a fifth of the way down.** That is a very good plan; most students will see more of it. Mr. Scott's Normal game is the check on whether the last boss feels big enough.

### No tower is a must-have

Wins of 120 fresh rolls. Expert 0.45 with a 95% reader, Hard 0.42 with an 80% reader.

| Plan | What it is | Expert | Hard |
|---|---|---|---|
| A (`A_traced.json`) | 16 pieces, one Photon Fortress: 2 Chrono Towers, 2 Nova Bombs, 2 Orbital Lasers, 2 Missile Silos, Phase Sniper, Starfall Array and six more | 114 | 120 (headroom 1.53) |
| F3 | 21 pieces, **three Photon Fortresses** | 112 | 120 (1.50) |
| E | 20 pieces, **no Photon Fortress** | 107 | 120 (1.50) |
| C | 18 pieces, **no Nova Bomb** | 85 | 40 of 40 at 0.40 (1.42) |
| X | 18 pieces, **no Chrono Tower**, two Frost Totems | 79 | 120 (1.35) |
| B | The careless plan | 0 | 0 of 40 at 0.40 |

- **No limit on the Photon Fortress: confirmed on the painting.** Three win no more than one. Four in a far corner with one Chrono Tower win Easy 39 of 40, Normal 1 and Hard 0. The walls with three and with four Fortresses lose every battle.
- **Expert no longer leans on the Chrono Tower.** The best plan without one wins about two times in three (none at the draft number on the sketch).
- **Hard still asks for a slow ring.** Two Frost Totems do it as well as a Chrono Tower. With a search built round each of the other slow towers alone, wins of 40 at 0.40: Fire Foam 25 to 27, Sonic Cannon 16, Cryo Cannon 1, no slow tower 13. At 0.42 Fire Foam alone wins 70 of 120. So the slow line stays first on the champion's card (section 8).

### The checks

- **Ground-hold check (Expert 0.45): passes.** All 68 walls lose 10 of 10. Top road trap share 20% (Poison Fog; limit 35). Plan A wins 8 of 8, top tower the Nova Bomb at 39% (limit 60). 400 more versions of each of four walls: none wins.
- **Rule 3 (limit 15 under the control):** passes for all 15 towers, with no limit on the Photon Fortress. Run at Hard 0.26, as on the sketch, because the robot wins nothing at the real Hard number (control 25.5%, four seeds). Lowest: Arc Lance 6.0 under, Cryo Cannon 2.5 (two seeds), Chrono Tower 2.2. The Photon Fortress is 1.0 under. The Nova Bomb, Phase Sniper and Starfall Array are over the control.
- **Test Plans:** Easy 0.22: Intel cards, One of each and six more win 8 of 8, Build only 0, random plans 31 of 40. Normal 0.32: **Intel cards 8 of 8,** Last stand 8, Gravity cluster 4, One of each 4, random plans 5 of 40. Hard 0.42: every plan 0, as on the last three levels.
- **One word changed in the Rift Seal** (Normal and Long). "A pit so deep that no light could reach the bottom" is now "no rope could reach the bottom", because the painted pit has a pale light at its bottom, as the art list asked. No question uses the line. 0 flags.
- **The Photon Fortress picture passes** its art list check (512 x 512, 28 KB, a small round castle with a lamp).
- **Final waves and health:** `tools/power-plan/step9w8l5/waves_traced.json` (the drafted waves, new health). Raw output: `results/traced/`.
- **Not done:** nothing was played in a browser, because the picture is not wired into a level. The robot's Easy number has four seeds. Stage 2 runs `spot_check.py` and `engine_grid.py`. The Heart's 6,000 and the champions' call were not varied again on the painting.

## 1c. Stage 2: the code and the prompts (Dec 29, Claude, Opus)

Built and tested on a scratch copy of Studio 95635ad ([pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-preview.jpg)). Prompts S-522 to S-530 are on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md); every check is in [Test 246](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). **Where this section and an older one differ, this one is right.**

- **Health and waves did not change.** The Lab patch of stages 1 and 1b sent the Heart's helpers out of the east rift and the pit (roads 1 and 2). The game sends them out of the west rift and the east rift (roads 0 and 1), as the card says. Measured again: plan A wins Expert 112 of 120 (114 before) and Hard 118 (120 before); headroom 1.53; robot on Normal 67.1%.
- **The Photon Fortress does not reach the whole map from any spot.** Reach 30 is 780 pixels: from near the middle it covers the whole road. Sections "Where the level stands", 3 and 14 say more than that. The numbers and the card text are right.
- **The Heart's 6,000 stays.** At 9,000 the robot wins Normal 46% (67% at 6,000), and careless plan B on Easy falls from 112 to 43 of 120.
- **The rifts:** before a wave both are dim and look the same. In the wave the open one glows, and one label between them says "The west rift is open", "The east rift is open" or "Both rifts are open". The light in the pit swells slowly.
- **The champion's card:** "A slow ring gives each tower more time to hit it" now opens the "what beats it" half of the card.
- **Story card, settled on the way:** a part counts as four words and a right first answer as a fifth, in crystals, in the word count to the next wave and toward the lock, so crystals a word stay the same. After one wrong answer the story opens with the clue sentence lit; after two the answer is given. The finished card shows the clue. By tap a wrong first answer counts as one missed read toward the lock. "Hear the last part" is free, so a student who comes back another day can catch up. A part never comes with two to five words left before a wave. About 5.5 parts a battle.
- **The Seal screen** is fixed for every Seal (Test 246, problem 1).
- **Clips: 45,** as section 10 counted: 35 words (words3) and 10 for ui.
- **Not prewritten:** S-529, the looks.
- **The boss has a new look (Mr. Scott, Dec 29): the Rift Behemoth.** The first picture followed Claude's request and came out like "a big black egg with a crack". The new one is a colossal four-legged beast of black crystal with horns, a mane of blades and one crack from brow to chest ([art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), piece W8-L5-E). It must look different from the Rock Charger and the Void Hulk. It is drawn 184 tall (156 before) with a heavy four-legged walk. Name, health, call, cards and Seal stay; "completely dark, with one bright crack down the middle" and "broke like glass" still fit. Drawing only: the battles are the same.

## 2. How the waves come in

| Wave | Rift | The scout report before it |
|---|---|---|
| 1 | west | none |
| 2 | east | opens |
| 3 | west | kept for a longer battle |
| 4 | east | opens |
| 5 | west | kept |
| 6 | both | opens |
| 7 (Final Wave) | both, and the Heart out of the pit | kept, two texts |

- **The rift that is open glows brighter from the moment its wave starts** (drawn by code). Before that, only the report tells. A student who hides the report for the bonus can still win: the two ways in are a quarter of the road.
- Each group starts 2.2 seconds after the one before it, as on Blackout Hollow.

## 3. The Photon Fortress

| | Cost | Damage | Reach | Shots a second | Blast |
|---|---|---|---|---|---|
| Built | 360 | 159 | 30 (the whole map) | 0.12 | 6 |
| Upgrade 1 | 240 | 229 | 30 | 0.12 | 6 |
| Upgrade 2 | 360 | 318 | 30 | 0.12 | 6 |
| Dawn Fortress (specialty, 450) | | 339 | 30 | 0.13 | 8 |
| Final Light (specialty, 450) | | 583 | 30 | 0.12 | **5** (the plan said 4) |

- **One wide blast about every eight seconds, anywhere on the map,** ground and air. It goes through armor and shells. In the Lab it is the Nova Bomb's code with a longer reach.
- **No limit on how many (changed Dec 28 after Mr. Scott's answer).** The draft held it to one, on Claude's judgment and with no test. Mr. Scott's answer was yes "if that is what the balance shows". The test shows no need for it (`results/fortress_limit.txt`), so the limit is off:

  | Plan | Wins of 40 |
  |---|---|
  | Best plan with one Fortress, Expert 0.39 | 38 |
  | Best plan found with two, Expert 0.39 | 34 |
  | Best plan found with three, Expert 0.39 | 37 |
  | Three Fortresses, a Chrono Tower and every road trap, Expert 0.39 | 0 |
  | Four Fortresses in a far corner and one Chrono Tower | Easy 37, Normal 0, Hard 0 |

  More Fortresses do not win more, because one shot every eight seconds cannot stop a swarm. On Easy a stack of them does win from anywhere, as most plans do there. The robot and Rule 3 runs in this brief had the limit of one on; stage 1b repeats them without it, and a limit comes back only if a stack wins on the painted map.
- **Final Light needed a fix.** With the plan's 4 wide blast it did less harm than the tower it is built on (4,680 against 6,873, one tower alone). With 5 it does 6,286, and it hits the Heart nearly twice as hard. It is the boss specialty; Dawn Fortress is the swarm one.
- **What it is worth, one tower alone on Normal** (`results/solo_south.txt`): harm per crystal 7.2, level with the Arc Lance (7.4) and the Gamma Ray (7.0) on the south ground. On the west ground, where short towers see more road, it is an average buy.
- **It helps and is never needed.** It deals 11% of plan A's damage on Expert. The best plan without one does just as well (section 9). That is right for a tower that arrives on the last level.
- No reward path: both specialties open with it.
- The old plan had a flash across the whole screen. **Dropped: no flashes.** Its lamp grows brighter while it loads, then one soft pale gold ring opens on the road.

## 4. The Rift Champion and the Heart

| | Health | Speed | Anchor damage | Crystals | Notes |
|---|---|---|---|---|---|
| Rift Champion | 900 | 1.1 | 5 | 18 | Armor 0.45 and a shell (half damage from shots that are not electric, light or true) |
| The Heart of the Rift | **6,000** (plan 12,000) | 0.38 | 25 (ends the battle) | 200 | Drawn 1.6 times. Armor 0.5 and a shell. Hard to slow (0.7) and to pull (0.95). No tower can hold it |

- **The boss rule, the call (Decided, Claude; question 2).** When the Heart falls under two thirds and again under one third of its health, one champion steps out of the west rift and one out of the east rift. It uses the map: the student has to look up from the boss at both sides again. It is the Overlord's call with a new address, so it is little new code.
- **How much the call matters:** plan A wins Expert 39 of 40 with no call, 38 with one champion a side and 38 with two. The call is a scene more than a hurdle, which is what I want with four locks and a story already in play.
- **Why 6,000.** With plan A, on Expert the Heart has about 7,600 health and falls 62 to 94% of the way down the road, after 34 to 48 seconds. On Hard it falls about half way, after 32. At 5,000 it fell before the half way mark. At 8,000 an earlier Hard plan dropped from 40 wins to 26, and at 10,000 to none. The ramp of the last three bosses is 3,600, 4,400, 6,000.
- **Best against a champion, per crystal** (`champ.mts`): Gamma Ray, Arc Lance, Nova Bomb, Cryo Cannon, Phase Sniper.

## 5. The waves (draft)

Normal, Hard and Expert list (Expert sends 10% more of each). `tools/power-plan/step9w8l5/waves_draft.json` (mix H2).

| Wave | From | Creatures, in order |
|---|---|---|
| 1 | west | 10 Tomb Swarm, 4 Null Swarm, 2 Jet Troopers |
| 2 | east | 4 Gloom Moths, 3 Jet Troopers, 4 Null Swarm, then **1 Rift Champion alone** |
| 3 | west | 2 Prism Drakes, 1 Rift Hydra, 1 Rift Champion, 4 Gloom Moths, 3 Hornet Drones |
| 4 | east | 2 Rift Champions, 2 Shade Lords, 2 Prism Drakes, 1 Mirror Knight, 6 Null Swarm |
| 5 | west | 5 Gloom Moths, 2 Rift Champions, 1 Rift Hydra, 3 Prism Drakes, 1 Mirror Knight, 4 Jet Troopers |
| 6 | both | West: 2 Rift Champions, 5 Gloom Moths, 1 Rift Hydra, 3 Hornet Drones. East: 1 Void Hulk, 3 Shade Lords, 3 Prism Drakes, 8 Null Swarm |
| 7 (Final Wave) | both and the pit | West: 5 Gloom Moths, 1 Rift Hydra, 1 Rift Champion, 2 Shade Lords. East: 2 Mirror Knights, 3 Prism Drakes, 1 Rift Champion, 8 Null Swarm, 4 Jet Troopers. **Pit: the Heart** |

- **Easy:** half of every count; the lone champion and the Heart stay. The full list is `wavesEasy` in the file.
- **Every World 8 creature comes back except the Rift Wraith,** which stays out as on the last two levels. Share of all creature health: champions 16%, moths 16%, the Heart 14%, Prism Drakes 14%, hydras 10%, Shade Lords 8%. Total 108,678 at health 1 (Blackout Hollow 102,827). At most 31 kills a wave before the call (cap 80).
- **The first mix was too heavy early** (a champion in Wave 1). In the second it comes alone at the end of Wave 2, when a board stands. Only these two were tried.

## 6. Rules that are new

1. **Wave groups that name one rift.** Data only (`path` 0, 1 or 2).
2. **The Heart's call** out of the two side rifts. Small new code in the game and the Lab. Lab version: `patch_heart.py`.
3. **The open rift glows, the pit's light beats.** Drawing only.
4. (Dropped Dec 28: the limit of one Photon Fortress.)
5. **The pit** is a no-build shape with its own message.
6. **Story cards** (section 10).
7. **words3** (section 11).
8. Boss bar, Final Wave only group, Rift Seal: the code of the last bosses. `SEAL_LEVEL_IDS` already lists w8-l5. The title screen's boss list needs it added.

## 7. Health (draft, on the sketch; section 1b has the numbers to build)

| | Health | What set it | Band |
|---|---|---|---|
| Easy | **0.22**, half the creatures | Careless plan B wins 38 of 40; robot 92% (4 seeds) | 32 to 36 of 40; robot 85 to 95 |
| Normal | **0.32** | Robot 67.8% (8 seeds) | 60 to 70 |
| Hard | **0.36** | Plan A with an 80% reader: 40 of 40, headroom 1.46 | 37 of 40; 1.35 to 1.55 |
| Expert | **0.39**, 10% more creatures | Plans A and E each win 38 of 40 with a 95% reader | best plan 36 to 38 |

- **Neighbors.** Easy: plan B wins 39 at 0.20, 37 at 0.23 and 28 at 0.24. The last level should be winnable by a student who plans least, so 0.22 stands a little over the band. Normal: 0.34 gives 62.2%. Expert, plan A: 40 at 0.38, 34 at 0.40, 30 at 0.42.
- **The numbers are lower than Blackout Hollow's** (0.30 / 0.40 / 0.56 / 0.58) because creatures come from two sides and the Heart is on the road. It does not mean the level is easier.
- **Unplanned play almost never wins Hard:** the robot wins 1.8% at 0.34 (Blackout Hollow 2.5% at its number). Headroom decides Hard, as there.

## 8. Which slow towers can win Hard

Blackout Hollow asked for a slow tower, and Mr. Scott lost Hard five times before he built one. The note for this brief was to check it early.

Hard 0.36, 80% reader, wins of 40 (`results/slow_needed.txt`):

| Plan | Wins |
|---|---|
| Plan A as it is (Chrono Tower, Frost Totem, Cryo Cannon) | 40 |
| Plan A with the Chrono Tower as its one slow tower | 40 |
| Plan A with a Frost Totem in the Chrono's place, and no other slow tower | 25 |
| A plan searched with no Chrono Tower at all, one Frost Totem (`H_nochrono`) | 39 |
| Plan A with a Cryo Cannon, a Fire Foam Tower or a Sonic Cannon in the Chrono's place | 0 each |
| A plan searched with no slow tower of any kind (`H_noslow`) | 6 |

- **A Chrono Tower or a Frost Totem wins Hard. Without one of the two it is a long shot.** The other three were only swapped in; no plan was searched around them. So Hard does not hinge on one tower, and it does ask for a slow ring.
- **Expert leans on the Chrono Tower.** The best plan found without one wins 26 of 40 at 0.34 and none at 0.39. Mr. Scott's rule of Nov 30 allows an Expert that hinges on one key tower. It has been in the student's hands since World 7. Stage 1b searches this again on the painted map.
- **So the slow line comes first on the champion's card, right after what it is:** "A slow ring gives each tower more time to hit it." The champion is the first new card a student reads here (Wave 2).

## 9. The checks and the smart plans

- **Rule 3 (limit 15 under control): passes for all 15 towers run** (`results/r3.txt`). Run at Hard 0.26, where the robot wins 30.8% (4 seeds), because at 0.36 it wins too seldom for a missing tower to show. Worst rows: Arc Lance 5.0 under and Chrono Tower 3.8 under (4 seeds), Mortar 1.5 under (2 seeds). Every other row is level or over: Gamma Ray, Photon Fortress, Nova Bomb, Phase Sniper, Starfall Array (4 seeds); Radar, Frost Totem, Golem, Cryo, Photon Cannon, Tesla, Orbital Laser (2 seeds; Orbital 1.0 under).
- **Ground-hold check (Expert 0.39): passes.** All 60 walls lose 10 of 10 (30 beside the pit, 30 on the south ground). Top road trap share 19% (Poison Fog; limit 35). Plan A wins 8 of 8 and its top tower is the Nova Bomb at 24% (limit 60). The wall search tried 400 versions of each of four walls; none wins.
- **Which towers a win needs.** Without a Photon Fortress: 38 of 40 on Expert. Without a Nova Bomb: 40 of 40 on Hard, 20 of 40 on Expert. Without a Chrono Tower: 39 of 40 on Hard, none on Expert (section 8). No tower is a must-have below Expert.
- **Test Plans.** Easy 0.22: ten plans win 7 or 8 of 8, Build only 0, random plans 32 of 40. Normal 0.32: **Intel cards 7 of 8,** Gravity cluster 7, Last stand 7, Strong and weak pairs 6, One of each 5, random plans 2 of 40. Hard 0.36: every plan 0, as on the last two levels.

All plans are in `tools/power-plan/step9w8l5/smart/`. A, E and C win 8 of 8 on Easy, Normal and Hard.

| Plan | What it is | Expert 0.39, wins of 40 |
|---|---|---|
| A (`A_draft.json`) | 19 pieces with one Photon Fortress: 3 Phase Snipers, 3 Starfall Arrays, 2 Orbital Lasers, 2 Missile Silos, Nova Bomb, Cryo, Chrono, Frost, Photon Cannon, Harpoon, Prism, Shock Trap | 38 |
| E (`E_draft.json`) | 21 pieces, **no Photon Fortress:** 2 Phase Snipers, 2 Starfalls, 2 Novas, 2 Photon Cannons, 2 Mortars, Chrono, Frost, Cryo and one each of seven more | 38 |
| C (`C_draft.json`) | 22 pieces, **no Nova Bomb** | 20 |
| B (`B_draft.json`) | The careless plan, the same eight towers as on Blackout Hollow, no Radar, few upgrades | Easy 38 of 40; Normal, Hard and Expert 0 |

Damage in plan A on Expert: Nova Bomb 25%, Phase Sniper 19%, Starfall 17%, Fortress 11%, Cryo 9%, Photon Cannon 8%. No tower carries it.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 43)

**Lesson:** read a story for its meaning. World 8 has moved from phrases to sentences to a passage read three times. The last step is new text each time, held together by a story, with a question about what it means.

**Locks (4), 16 words each, one for each way the game teaches to read a long word:**
- **Words in beats** (World 6): fortress monster rescue battle struggle remember understand volcano planet thunderstorm giant final secret sunrise starlight energy
- **Endings and prefixes** (World 7): powerful fearless darkness suddenly completely strongest protected stopped exploding unexpected unbroken reconnect disappear explosion adventure invisible
- **Latin parts** (World 8): connect construct command combine communicate incomplete impossible inspect impact expand explore submerge interrupt intersection transmit transform
- **Greek parts** (World 8): telescope telegraph teleport automatic automated photon photograph microscope microphone biology biologist geology geography graphic speedometer thermometer
- **Made-up words (8, share 0.10, tap only):** zinkodeb pruggle unzump flimption conflimp transblap televump microplish

`tools/word_plan/w8l5_mkpool.py`, `w8l5_wordcheck.py`: 0 flags. 46 of 64 are middle school words.

**Decisions**
1. **The last boss reviews three worlds.** World 8's Levels 3 and 4 taught no new part, so a lock for each World 8 level would test the same parts twice. The four locks are the whole tool kit for an unknown long word: split it into beats, take off the endings and prefixes, look for a part you know.
2. **Every word comes back from the level that taught it,** with its tiles, choices, clip, card and mic rule. A boss teaches no new word. The Dec 6 draft (one lock called "story") is replaced.
3. **Story cards: "The Road So Far",** one story in eight parts, one part for each world of the game. Each part is four sentences and 35 to 48 words. Students lived this story, so what they already know carries the harder text. Part 8 stops at the pit with a beat that is getting faster, and the Rift Seal finishes it.
4. **A part is read once.** The last level taught reading the same text again. This one asks for new text.
5. **One question after each part, the same on the mic and on the tap path.** Four ask what the student can work out from the clues, two ask why, one asks for the main idea, one for what a word means here. One-word answers, three choices. The answer word is never in the part. "Look back" is free.
6. **Pay:** four words for the part and one more for a right first answer. Wrong answers cost nothing. Never tied to speed.
7. **Same share as the passage cards:** 2 to 4 word cards between two parts. A battle holds about five to seven parts.
8. **The parts come in order and the place is kept on the device.** The next battle goes on with the next part. After Part 8 the story starts over on the "Read it again" card from S-521.
9. **On the mic:** one sentence at a time, with the passage card's rules. "Hear it" plays the recorded part; nothing plays unasked.
10. **One rule card, never a lock:** "The road so far" (A story has parts. Think back to the last part before you begin the next one.)
11. **The last Rift Seal, "The Last Rift":** 61, 107 and 149 words, with three, four and five questions. World 7's was 51, 93 and 127.
12. **No new heart words.** victory, legend and journey are on the World 8 plan's list but no level taught them, so no card uses them.

**Two of the eight parts**

> **Part 1. The first rift.** Do you remember the first rift? It opened in the thorn woods on a quiet night, and a monster with a crown of thorns came out. We had a map, a lamp and four towers. It was the first battle for each one of us.
> What can you tell about the runners? They were **new** (famous, late).

> **Part 4. The drowned coast.** At the coast, whole towns had sunk under the sea. The biologist watched the waves with a telescope each morning. One day a wave came up and did not go back down. Then it blinked.
> What did the biologist see? It was not a wave. It was a **beast** (boat, storm).

**All the reading text** is in [docs/W8-L5-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-ORDERS.md): 48 battle orders, the eight story parts, 7 scout report texts, card text, the Seal. `check_passages.py`: 0 flags, 448 distinct words. Built by `tools/battle-orders/w8l5_text.py`.

**Names on the cards:** "the heart", "the champion", "the photon fortress", "the pit", "the west rift", "the east rift", "the last road", "the intersection".

**For stage 2 to check:** that a World 6 or World 7 word follows its own mic rule and card on this level; the report before Wave 4 says the radar sees shapes the scout cannot, and on Easy a Shade Lord is plainly visible.

**Clips stage 2 will need** (counted against words, words2 and ui in the Studio at eabd3b4)

| Kind | New clips |
|---|---|
| Real words, made-up words, tap choices of the pool | 0 |
| Card and story words | 35 |
| Story parts read whole ("Hear it"), ui pack | 8 |
| Rule card and help line, ui pack | 2 |
| **Total** | **45** (Blackout Hollow: 99) |

The 35: aimed, alive, asleep, began, blinked, boots, break, champion, champions, clouds, counts, crossed, dragon, drowned, famous, fights, glowed, hummed, hums, inland, jagged, lands, learn, morning, picked, rifts, runners, slept, story, stroll, sunk, switched, tonight, towns, watched.

## 11. The third word sound file (words3)

- **Why:** words2 is at 19.09 MB and the game's own check stops it at 20. This level needs only 35 word clips (about 0.4 MB), and they would just fit. **words3 is still the right move now,** because the Rift Scan's new words and any later re-records come after it, and a file that runs over mid-batch costs a whole sitting.
- **How it works:** the game already reads a list of sound files, and a clip in a later file wins. words3 is one more name on that list. words2 is closed at 20,016,237 bytes and never changes again. Every new word clip and every word recorded again goes in words3.
- **Written and tested (Claude, Dec 28):** [studio-code/S-525](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-525), two small edits. `tools/studio-tests/w8l5/words3_test.py` 10 of 10 on a scratch copy with a stand-in file: every older word keeps its file, new words play from words3, a word recorded again wins, a missing words3 is skipped, and the check refuses any change to words2.
- **One rule for stage 2:** the two edits and the first 35 clips go in the same prompt. The check fails if words3 is on the list and the file is not there.
- The story parts and rule lines go in the ui file as before (13.1 MB).

## 12. Art

[docs/ART-LIST-W8.md, Level 5](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md): W8-L5-A the map (first, then sync so Claude can trace it), W8-L5-B Photon Fortress, W8-L5-C Rift Champion, W8-L5-D The Heart of the Rift. Each has a request ready to paste. The boss win video comes later, from Mr. Scott's clips.

## 13. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number outside section 1b is on the sketch.
- The Lab does not know whether a student read the scout report. Every plan here is fixed before the battle, so the numbers say the level can be won without the report. They cannot say how much reading it helps.
- The story card exists nowhere yet. Stage 2 writes and tests it. The reading pay with story cards was not run in the Lab.
- Only two wave mixes were tried. The robot's Easy number has four seeds.
- The Expert search without a Chrono Tower was short (two starts, 250 steps each).
- The Test Plans alarms list needs the built level (stage 6).
- The mic was not run on anything new. The words are all built; the eight parts need the robot voice test before the Words batch.
- **After this level:** the end Rift Scan comes after this boss. Its World 5, 6 and 7 word groups and the unpracticed words for groups 1 to 12 are still to be written, and the whole scan must be in before the first tracked student ([docs/RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). geomagnetic and autoshog are kept out of this level.

## 14. Questions for Mr. Scott

**Mr. Scott answered Dec 28.** The map: ok. The boss rule: the helpers are good. Story cards: ok. One Photon Fortress: only if the balance shows it, and it does not, so there is no limit (section 3). The looks: yes. The questions below are as he was asked them.

1. **The map.** Two rifts at the top, one road that winds round a deep pit, and the last boss coming up out of the pit ([sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-sketch.png)). Waves 1 to 5 each come from one side, and the scout report says which side is next. Good for the last level?
2. **The boss rule.** My pick: when the Heart is hurt to two thirds and to one third, a champion steps out of each side rift to help it. The other way: no call, just the Heart, bigger and slower. Which one?
3. **Story cards.** The passage cards become one story in eight parts, "The Road So Far", which retells the student's own trip through the eight worlds (35 to 48 words a part). Each part is read once and has one question about what it means. The story picks up where it stopped in the next battle. Right for your students?
4. **One Photon Fortress to a map.** It reaches the whole road from any spot. I hold it to one so where a student builds still matters. Fine?
5. **The looks.** The Heart: a huge walking mass of black crystal with one bright crack down the middle, no face, and nothing that looks like a real heart. The Rift Champion: a broad fighter in dark violet plates with a plain crowned helm and a round shield. The Photon Fortress: a little round castle with a lighthouse lamp. Fine for your students?

**For you to know, no answer needed.** The Heart has 6,000 health, against 4,400 for the Vault Keeper, and on Expert it falls near the end of the road. Hard asks for a slow ring again (a Chrono Tower or a Frost Totem), and this time the first new card a student reads says so.
