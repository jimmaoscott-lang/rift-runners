# W7-L4 Shifting Sands: level brief (stage 1)

Written December 24, 2026 (Claude, Opus). Studio dfa11ff, read only (no game code changed since Test 176; lint and build pass). All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w7l4/` (README there).

Shifting Sands is the fourth level of World 7, The Sunken Vault, and the last one before the boss. Its words grow at the end and in the middle: -tion and -sion, -ture, -able and -ible, and eight Latin roots.

## Where the level stands

| | |
|---|---|
| Level | W7-L4 Shifting Sands, World 7: The Sunken Vault |
| Reading lesson | -tion and -sion, -ture, -able and -ible, and the roots port, struct, ject, rupt, spect, dict, tract, form |
| Map | Own map, sketch below. **One door, one shared road, then the road splits in two round a sand pit.** The first map whose road splits and stays split |
| New tower | Ion Beam (a beam of light that makes a Sand Wraith solid) |
| New creatures | Sand Wraith (shots pass through it; light hurts it), Shadow Twin (hidden; splits into two Glyph Wisps) |
| Waves | 7, creatures take turns at the fork: one west, the next east |
| Start | 760 crystals |
| Draft health (on the sketch) | Easy 0.20 with half the creatures, Normal 0.28, Hard 0.38, Expert 0.40 with 10% more creatures |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal here, as on Gilded Crypt (it still slows by half). Full road trap power |
| Open for stage 1b | Settled Dec 24, section 1b: health unchanged, a plan without the Prism wins Expert, and Normal sends one Sand Wraith fewer in Waves 3 to 7 |

## 1. The map (sketch)

Picture: [docs/W7-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-map-sketch.png) (grey = stone floor for towers, dark grey = the north wall, sand yellow = the sand pit, dark teal = sunken floor, tan = road). Data: `tools/power-plan/step9w7l4/map.json`.

- **One door, with a rift inside,** in the north wall at (0.20, 0.07).
- **The shared road:** south to (0.20, 0.30), east to (0.40, 0.30), north to (0.40, 0.16), east to (0.62, 0.16), south to the fork.
- **The fork** at (0.62, 0.46). The road splits in two.
- **West road:** west to (0.42, 0.46), south to (0.42, 0.74), east to (0.50, 0.74), south to (0.50, 0.88), east to the **Rift Anchor** at (0.62, 0.88).
- **East road:** east to (0.84, 0.46), south to (0.84, 0.88), west to the Rift Anchor.
- **The sand pit** lies between the two roads. No tower can stand on it. Message when tapped: "No tower can stand on the sand pit".
- **Sunken floor** fills the corner under the Rift Locks bar ("No tower can stand on the sunken floor", the Vault Gate message).
- **Coverage score 0.92** (band 0.9 to 1.1). Roads 2,091 px (by the west road) and 2,141 px (by the east road); the shared road is 48% of each. Longest straight 0.13 of a road. About 1,530 tower spots on the sketch grid. The strongest ground is around (0.52, 0.30), inside the bend of the shared road.
- **This level's map idea:** on every World 7 map so far the roads came together, so the last road was the safe place to build. Here it is the other way round. Every creature walks the shared road, and after the fork each one takes its own road to the camp. A student chooses: build early on the shared road, where every tower sees every creature, or build by the camp and cover two roads. A Sand Wraith that an Ion Beam hits stays solid for only 3 seconds, so the other towers must stand near the beam.
- **Creatures take turns at the fork:** the first goes west, the next east. Wave 1 ends with one Sand Wraith alone on the west road. Wave 2 ends with two Shadow Twins alone on the east road.
- The Anchor sits at 0.88 of the height, as on Rune Hall and Gilded Crypt, so the Anchor badge fix carries over. Stage 2 checks it again at 1366 x 650 and 1093 x 500.
- **The game can already draw this.** Vault Gate has one rift and two roads (`sharesFirstRift`). New here: the two roads do not join again before the Anchor.
- Tries: six hand sketches (`m1.json`). A scored 0.92 and is the pick. C scored 0.94 but has a long straight (0.23 of the road). E scored 0.96 but its two ends are very unequal (1,808 and 2,715 px). B, D and F scored 0.79 to 0.87 (too little cover).

## 1b. Stage 1b: the traced map (Dec 24, Claude, Opus)

Mr. Scott painted the map and synced it (Studio c5ff105, art only: one picture, 1400 x 782, 162 KB).

- **The painting follows the sketch; no redo.** Coverage score **0.98** (sketch 0.92; band 0.9 to 1.1). Roads 1,913 px (west) and 1,982 px (east) by the Lab; the shared road is 56% of each. Longest straight 0.14. The strongest ground is around (0.51, 0.33), inside the bend of the shared road.
- **1,201 tower spots, all on open floor** (picture: [docs/W7-L4-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-map-traced.jpg)). The Lab's own rule and the trace agree on every spot.
- **No tower:** the sunken floor, the sand pit with the loose slabs round it, the wall and door, the fallen sand in the corner, the lamp, the crates and two torches.
- **One oddity, kept:** two supply crates stand on the last bit of the west road, so creatures cross them just before the camp.

### Health on the real map

| | Easy 0.20, half the creatures | Normal 0.28 | Hard 0.38 | Expert 0.40, 10% more |
|---|---|---|---|---|
| Plan A (one Ion Beam) | 8 / 8, Anchor 20 | 8 / 8, Anchor 17 | 8 / 8, Anchor 18.5 | **8 / 8, Anchor 16.5; 40 fresh rolls: 38** |
| Plan C (no Ion Beam) | | 8 / 8, Anchor 19 | 8 / 8 | 40 fresh rolls: 40 |
| Plan E (no Prism Tower) | | | | 40 fresh rolls: 40 |
| Careless plan B | 6 / 8 | 0 / 8 | 0 / 8 | |
| Robot: winning plans | 90.5% (2 seeds) | 69% (4 seeds) | 48.5% (4 seeds) | 0% (2 seeds; best plan 80%) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | set by the smart plans |

Health is unchanged from the draft. All three robot bands are met.

### The three open points

1. **The Ion Beam on Hard: settled.** Rule 3 passes: without the Ion Beam 13.2 points under the control on four seeds (**the worst; limit 15**), Chrono 4.5, Prism 2.5, Radar, Gamma Ray and Laser about 2. It is the tower the level teaches, so it should matter, and plan C wins every difficulty tried without it.
2. **The Prism Tower: settled.** Plan E holds no Prism and wins Expert 40 of 40 (Arc Lance 35% of the damage, Ion Beam 21%). The solid time stays 3 seconds.
3. **Normal for simple plans: eased.** Normal now sends **one Sand Wraith fewer in Waves 3 to 7** (it gets its own wave list). Gravity cluster goes from 0 to 5 of 8 and One of each from 2 to 4 of 8; the other fixed plans still lose, because they hold no ring of light for the twins and stand in one spot. Tried and dropped: wraith Anchor damage 2 instead of 3 (no gain) and Normal health down to 0.20 (little gain, and the robot leaves its band). If Mr. Scott finds Normal too hard, fewer Shadow Twins is the next fix.

**Ground-hold check: passes.** All 26 walls lose 10 of 10. `search.mts` tried 150 versions of each of the six compact walls and none wins a battle. Top trap share 27% (Poison Fog; limit 35). Plan A's top tower, the Prism, deals 52% (limit 60).

**Test Plans** (8 rolls each). Easy: ten fixed plans win 6 to 8 of 8; Kill box, Golem trap, Two lines and Intel cards lose; random plans 21 of 40. Normal: above; random plans 1 of 40. Hard: none. Stage 2 runs them again once the new Intel cards exist.

## 1c. Stage 2: the prewrite (Dec 24, Claude, Opus)

The code is written and tested. [Prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md): S-415 to S-418 (Words), S-420 to S-423 (World). Results: [Test 185](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **The built level equals the draft.** 64 battles, none different, so every number in section 1b holds.
- **Clips:** 89 for words, made-up words and word parts, 8 rule lines, 63 for tap choices and card words. Lists: `docs/drafts/w7l4-word-ipa.json`, `w7l4-choice-ipa.json`, `w7l4-card-ipa.json`.
- **The robot voice test is done** (Azure is on the Standard plan), so the mic rule goes in with the words.
- **Root words show two cards the first time:** what a root is, then the card for the word's own root.
- **prediction has two tiles,** predic | tion. The first plays the whole base word, predict, and the second plays shun.
- **The pictures of the tower and the two creatures are stand-ins** until Mr. Scott makes W7-L4-B, C and D ([art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md)).
- Not tested: audio by ear, a real mic, a Chromebook.

## 2. Openings

- Start 760 crystals buys three or four towers before Wave 1 (the Ion Beam costs 210).
- Wave 1 ends with one Sand Wraith alone on the west road. A first buy with no light does nothing to it, and the student sees why on the first scout card and on the Intel card.
- Wave 2 ends with two Shadow Twins alone on the east road. A plan with no ring of light cannot hit them (on Easy they are plainly visible, Mr. Scott's Dec 20 rule), and each one leaves two wisps.

## 3. The Ion Beam

| | Cost | Reach | Hit | Shots a second | Special |
|---|---|---|---|---|---|
| Level 1 | 210 | 10.0 | 14.1 | 1.4 | Each hit on the same creature adds 0.45 of the hit, up to 7 steps |
| Level 2 | +140 | 10.0 | 20.3 | 1.4 | The same |
| Level 3 | +210 | 10.0 | 28.1 | 1.4 | The same |
| Ion Storm | 280 | 10.5 | 28.1 | 1.4 | The beam jumps on to two more creatures within 4.5. **Locked on this level** (opens at W8-L1, as the plan says) |
| Ion Spear | 280 | 11.0 | 36.3 | 1.5 | One creature; each hit adds 0.75 |

- Numbers are the locked Power Plan's, unchanged. It hits ground and air.
- **The job:** it is a beam of light, so it hurts a Sand Wraith, and a wraith it hits **turns solid for 3 seconds.** While the wraith is solid, every tower can hit it. One beam opens a wraith for the whole defense near it.
- It holds one creature and burns harder the longer it stays, like the Laser Turret. It is strongest against one tough creature and weak against a crowd.
- It is light, so it does nothing to a Crystal Spider.
- Card name for students: "the ion beam". A wraith it hits is "solid".

## 4. The creatures

| | Health | Speed | Anchor damage | Notes |
|---|---|---|---|---|
| **Sand Wraith** | 300 | 1.4 (fast) | 3 | Drawn 1.2 times normal. Shots, blasts, zaps, fire and traps pass through it. Only light hurts it (Laser Turret, Prism Tower, Orbital Laser, Ion Beam). After an Ion Beam hit it is solid for 3 seconds. Card name: "the sand wraith" or "the wraith". |
| **Shadow Twin** | 280 | 1.5 (fast) | 2 | Drawn 1.2 times normal. Hidden, like the Glyph Wisp: no tower can aim at it until it is inside a Sentinel Lens or Radar Tower ring. Plainly visible on Easy. When beaten it splits into 2 Glyph Wisps (140 health each, hidden too). Card name: "the shadow twin" or "the twin". |

- Numbers are the locked Power Plan's, unchanged.
- Carried over: Gilded Beetle and Crystal Spider from Gilded Crypt; Rune Golem, Glyph Wisp and Tomb Swarm from World 7; Jet Trooper and Hornet Drone from World 6. Seven old faces and two new ones.
- **The pair to notice:** light does nothing to a glass spider, and only light hurts a sand wraith. A plan of all light or of no light loses. There are only a few spiders (2 in Wave 5 and 2 in Wave 7), enough to make the point.
- **What a wraith asks for:** any light, or an Ion Beam with other towers close to it.
- **What a twin asks for:** a ring of light, and something quick for the two wisps.

## 5. The waves (draft)

`tools/power-plan/step9w7l4/waves_draft.json`. Total creature health 60,186 at health 1, counting the wisps inside the twins. By health: twins 26%, fliers 23%, wraiths 17%, beetles 13%, spiders 8%, golems 7%, loose swarm 4%, loose wisps 2%. Easy runs the same waves at half the counts (lone scouts unchanged). Expert sends 10% more creatures (Mr. Scott's World 7 rule, Dec 22).

| Wave | Creatures |
|---|---|
| 1 | 5 Tomb Swarm, 3 Jet Troopers, then 1 Sand Wraith alone on the west road |
| 2 | 1 Gilded Beetle, 3 Hornet Drones, 2 Glyph Wisps, then 2 Shadow Twins alone on the east road |
| 3 | 2 Sand Wraiths, 1 Rune Golem, 4 Jet Troopers, 1 Shadow Twin |
| 4 | 2 Shadow Twins, 2 Sand Wraiths, 2 Gilded Beetles, 4 Hornet Drones |
| 5 | 3 Sand Wraiths, 6 Tomb Swarm, 2 Crystal Spiders, 1 Rune Golem, 5 Jet Troopers, 2 Shadow Twins |
| 6 | 3 Shadow Twins, 4 Sand Wraiths, 2 Gilded Beetles, 2 Glyph Wisps, 6 Hornet Drones |
| 7 | 5 Sand Wraiths, 4 Shadow Twins, 2 Crystal Spiders, 1 Rune Golem, 2 Gilded Beetles, 5 Jet Troopers, 4 Hornet Drones, 6 Tomb Swarm |

- **Changed from the plan: fliers added, and fewer, tougher creatures.** The locked plan's waves carry 72,642 health and no flier. The draft carries 60,186 with almost a quarter flying (the Rune Hall and Gilded Crypt lesson).
- **Why fewer and tougher.** A first mix with two thirds more creatures (98,249 health, `waves_v1.json`) needed very low health (Hard 0.24, Expert 0.30). With creatures that weak, a tower that hits a crowd was worth far more than one that holds a single target, the Ion Beam dealt 4% of the best plan's damage, and Easy stuck at 77 to 80% whatever its health. With 60% of the counts, Easy is in its band and health sits where Gilded Crypt's does.
- A mix with no spiders (`waves_v2.json`) gave the same robot numbers, so the spiders stay for the lesson.

## 6. Rules that are new

1. **The road splits and stays split.** Nothing new for the student to learn beyond what they see.
2. **Sand (`phase`).** Only light hurts a Sand Wraith. A tower that cannot hurt it does not aim at it, so no shot is wasted (the Mirror Crab rule for lasers, turned round). The Gamma Ray passes through it and leaves no glow. The Lab's Power Plan mode already had the first half of this rule; the game has none of it. Stage 2 prewrites it for both (`patch_phase.py` is the draft).
3. **Solid (`breaksPhase: 3`).** An Ion Beam hit makes a wraith solid for 3 seconds. Every tower can aim at it and hurt it for that time, and a Gamma Ray hit leaves its glow.
4. **The sand pit.** A no-build shape with its own message.

The twin's two rules (hidden; splits) already exist in the game for other creatures.

## 7. Health (draft, on the sketch)

Robot sweeps, 2 seeds (`results/c_k06`, `results/draft`; Hard on 4 seeds in `results/r3_k06`). "Winning plans" is the share of the robot's plans that win.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.20, half the creatures** | **0.28** | **0.38** | **0.40, 10% more creatures** |
| Robot: winning plans | 88% (0.14: 90, 0.28: 86) | 61% (0.24: 63, 0.38: 53) | 44.5% on 4 seeds (0.32: 55, 0.48: 22) | 0% (best plan wins 90%) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | set by the smart plans |
| Smart plan A (one Ion Beam) | 8 / 8, Anchor 20 | 8 / 8, Anchor 17 | 8 / 8, Anchor 18.5 | 8 / 8, Anchor 16; **40 fresh rolls: 38** |
| Plan C (no Ion Beam) | | | | 8 / 8, Anchor 19.6; **40 fresh rolls: 40** |
| Plan E (no Prism Tower) | | | | 7 / 8, Anchor 7.6; **40 fresh rolls: 25** |
| Careless plan B | 5 / 8, Anchor 4 (wraiths) | 0 / 8 (twins, wraiths) | 0 / 8 | |

- **Expert 0.40** is where the two best plans win 38 and 40 of 40. At 0.38 they win 39 and 40; at 0.44, 31 and 36.
- **All three robot bands are met.** Easy is in its band here, which it was not on Rune Hall or Gilded Crypt.
- These numbers are on the sketch. Stage 1b sets them on the painted map.

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3** (Hard 0.38). Control 44.5% on four seeds. Without the Ion Beam 30.5 (**14 under, the worst; limit 15**), without the Chrono Tower 35 (10 under), without the Prism Tower 40 (4.5 under). Two seeds, control 47.5: Gamma Ray 42.5, Laser 44, Radar 44.5, Tesla 46, Arc Lance 46.5, Plasma 46.5, Missile 47, Orbital 47.5, Lens 49.5, Sonic 50.5. **Passes, by one point.** One of the four seeds was far lower than the others for every row (control 31, no Ion Beam 11, no Chrono 4), so the gap is noisy. On the first, heavier mix the Ion Beam row was 5 under. Stage 1b runs it again on the painted map.

**Ground-hold check** (Expert 0.40, 95% reader, full road trap power; `results/gh/gh_draft.txt`).
- **All 26 walls lose 10 of 10:** every road trap at its limit with four Ion Beams, Prisms, Lasers, Arc Lances, Gamma Rays, Teslas or Flamethrowers, or two Chronos, and the compact plans (two Chronos with two Prisms, two Ion Beams or two Arc Lances; two Prisms with two Ion Beams or two Arc Lances), each with and without a Lens, shooters bought first, all on the shared road.
- Biggest trap share 25% (Poison Fog; limit 35). Plan A wins 8 of 8 and its top tower, the Prism, deals 49% (limit 60).
- **The compact two-Chrono plan was a problem here too, and the Gilded Crypt fix settles it.** With the Chrono Tower at full harm (on the heavier first mix), two Chronos with two Ion Beams won Expert 8 and 9 of 10, and with two Prisms 7 and 8 of 10; the Chronos dealt half the damage. At 0.4 of its harm, all four win 0 of 10. So this level carries `trapPower: { chrono: 0.4 }`, the setting Gilded Crypt already has. The tower still slows by half.
- `search.mts` was not run; stage 1b runs it on the traced map, as its rule says.

**Test Plans** (`tp_one.mts`, 8 rolls each; `results/tp/`).
- Easy 0.20: Frost ambush, Rail sniper, Last stand, Air heavy, Ground heavy, One of each and two more win 8 of 8; Counter plan 7. Kill box, Golem trap, Gravity cluster, Two lines and Intel cards lose every roll. Random plans 22 of 40.
- Normal 0.28: One of each wins 2 of 8; every other fixed plan loses every roll; random plans 3 of 40. Hard 0.38: none.
- **This disagrees with the robot on Normal** (its plans win 61%), more than on Gilded Crypt. The fixed plans lose to the two new creatures, 3 to 4 wraiths and 2 to 5 twins a battle (`tp_plan.mts`), because they are set in one spot with too little light and no ring of light. Health hardly helps: at Normal 0.16 most still lose. The Test Plans were written before the sand rule existed and do not plan for it; the robot does.
- **Claude's call: left open for stage 1b.** On the painted map, look at which is right for a real student. The fixes to try, in order: the wraith's Anchor damage from 3 to 2; one wraith fewer in Waves 3 to 5 on Normal; then Normal health.
- The alarms list was not run. It will hold "no Intel entry" for the two new creatures until stage 2.

## 9. The smart plans

- **Plan A** (`smart/A_draft.json`; improved with `planopt.mts`, must hold an Ion Beam): before Wave 1 an Arc Lance, a Prism, a Frost Totem and an Ion Beam, all on the shared road; an Ember Cannon, a second Prism and a Radar in Wave 2; then Acid, a third Prism, more Arc Lances and late towers by both roads. 22 pieces. Damage on Expert: Prism 49%, Arc Lance 22%, Ember 6%, Mortar 5%, Ion Beam 4%.
- **Plan C** (`smart/C_draft.json`, no Ion Beam): three Prisms, three Arc Lances, a Frost Totem, a Radar, Plasma, Lasers and an Orbital Laser. 19 pieces. Prism 51%. It shows the level can be won without the new tower.
- **Plan E** (`smart/E_draft.json`, no Prism Tower): two Ion Beams, two Arc Lances, two Lasers, two Radars, Ember, Tesla, Plasma and late towers. 18 pieces. Arc Lance 36%, Ion Beam 27%. It shows the level can be won without the Prism, less surely (25 of 40).
- **Plan B** (`smart/B_draft.json`, careless): the Gilded Crypt careless plan moved to this map's ground. Teslas, an Ember Cannon, Missile Silos, one Laser, one Prism, a Golem, no Lens, no Radar, no Ion Beam. Wins Easy 5 of 8 with a low Anchor. Loses Normal and Hard every roll.
- Mr. Scott's own winning plan becomes the saved best plan after stage 8, as always.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 36)

**Locks (4):** -tion and -sion; -ture; -able and -ible; roots.

**The pool** (`docs/word-plan.json`, written by `tools/power-plan/step9w7l4/mkpool.py`; `wordcheck_w7l4.py` 0 flags; `check_decodable.py --plan` gives the same 15 older flags as before and none on this level). 64 real words, 16 for each lock, and 12 made-up words (share 0.15).

- **-tion and -sion (16):** action station motion direction protection inspection construction prediction eruption information, tension expansion extension invasion explosion version
- **-ture (16):** picture future nature capture mixture creature adventure structure texture fracture culture feature lecture moisture departure furniture
- **-able and -ible (16):** readable washable enjoyable fixable portable predictable affordable remarkable dependable reasonable, visible possible invisible flexible sensible incredible
- **Roots (16, two for each root):** report export, construct instruct, reject inject, erupt interrupt, inspect respect, predict contradict, subtract distract, inform perform
- **Made-up words (12, tap only):** zumption flimption blaption, zockture vumpture shogture, zumpable zockable plishible, prestruct misrupt unject. The first nine are an older made-up base, whose clip already works, with a new ending. The last three are a real prefix on a real root, joined into a word that does not exist.
- **Middle school words: 39 of 64, a little over half** (DESIGN section 33): protection inspection construction prediction eruption information tension expansion extension invasion explosion, structure texture fracture culture lecture moisture departure, portable predictable affordable remarkable dependable reasonable invisible flexible sensible incredible, export construct instruct inject erupt interrupt inspect predict contradict subtract distract.
- **The roots show up in the other locks too,** so a student meets each one more than once: inspect and inspection, construct and construction and structure, predict and prediction and predictable, erupt and eruption, inform and information, portable.

**The fixes the start notes asked for**
1. **graph, photograph and "ph says f" are out.** They wait for W8-L2 (DESIGN section 33).
2. **transport and transform are out.** trans- waits for W8-L1.
3. **Every word is split at its word parts.** read | able, en | joy | able, port | able, re | spect, re | port, con | struct. The machine splits (rea-dab-le, ag-re-eab-le, tran-sport, res-pect) are gone.
4. **Which prefixes can stay before W8-L1 teaches them.** con-, in-, ex-, sub-, per-, inter-, e- and contra- stay as plain syllables. Each is a closed, open or r syllable a student has read since World 6, and Gilded Crypt already used them (reconnect, reinvent, unexpected, misinform). On this level they are read by sound only; the cards teach what the root means. W8-L1 teaches what the prefixes mean and reuses these words. Roots with a prefix from Gilded Crypt show the meaning best, so each of those has a place: report, reject, respect, predict, distract.

**Decisions**
1. **An ending is one tile.** -tion, -sion, -ture, -able and -ible each sit on one tile, and the tile plays the ending ("shun", "cher", "uh-bul"). The part before it is split into its beats: ac | tion, in | spec | tion, struc | ture, pre | dict | able. With -ible the base keeps its letters: vis | ible, poss | ible, flex | ible, sens | ible, in | cred | ible.
2. **A root is one tile.** re | port, con | struct, in | ter | rupt, con | tra | dict. The root tile plays the root.
3. **-sion has two sounds:** "shun" after n (tension, expansion, extension) and "zhun" after a vowel or r (invasion, explosion, version). The card says so, and the tile plays the sound its word uses. No pool word has a short i before the ending (vision, decision, position), so the rule "the vowel before -tion and -sion is long when it ends its beat" holds for every word here: sta-tion, mo-tion, in-va-sion, ex-plo-sion.
4. **-ture says "cher".** Tap choices never offer "toor" spelled another way, since choices are heard.
5. **-able or -ible.** The card gives the useful half of the rule: when the base is a word you know, the ending is most often -able (read, readable); when it is not, it is most often -ible (vis, visible). No tap choice asks a student to choose between the two spellings, because they sound the same.
6. **Each root card gives the meaning in one line,** with one known word and a Spanish note: port carry (portar), struct build (construir), ject throw (inyectar), rupt break (romper, interrumpir), spect look (inspeccionar), dict say (decir, predecir), tract pull (traer, extraer), form shape (formar). Two roots a card, four root cards.
7. **Tap choices keep one part and change the other,** the Gilded Crypt rule. Ending words: choice 1 is the same base with another ending or none (inspection: inspect; readable: reader), choice 2 is the same ending on another base (station: action). Root words: choice 1 is the same prefix on another root (inspect: inject), choice 2 is the same root with another prefix (inspect: respect). For a real word every choice is a real word; made-up words get made-up choices. All 152 are written at stage 2.
8. **The mic:** a read with the ending left off (inspect for inspection) opens the two-choice Sound check and never counts as a miss by itself, the World 7 rule. A read with the wrong ending is a miss if the checker can tell. For stage 2 and the robot voice test (after Jan 1, with S-404): -tion against -sion ("shun" and "zhun"), -ture read as "toor" or "chur", the weak vowel in -able and -ible, stress moving in words like predict and prediction, and the Spanish voice fit reading -tion as "see-on" (the Spanish -ción).
9. **Spanish supports** carry on, and this level is rich in close partners, which the cards use: -tion is -ción (acción, estación, dirección), -sion is -sión (tensión, invasión, explosión), -ture is -tura (estructura, cultura, textura, aventura), -able and -ible are the same letters (lavable, razonable, visible, posible, flexible, increíble).
10. **No new heart words and no Rift Seal** on this level (the passage belongs to the World 7 boss).

**Rule cards (draft text, checked at stage 2)**
- **-tion and -sion:** "-tion says shun: action, station. -sion says shun or zhun: tension, invasion." Spanish note: -ción, -sión: acción, invasión.
- **-ture:** "-ture says cher: picture, future." Spanish note: -tura: cultura, aventura.
- **-able and -ible:** "-able and -ible mean can be: read, readable. You can see it, so it is visible." Spanish note: -able, -ible: posible.
- **port and struct:** "port means carry: a report carries news back. struct means build: construct." Spanish note: portar, construir.
- **ject and rupt:** "ject means throw: reject, throw back. rupt means break: erupt, break out." Spanish note: inyectar, romper.
- **spect and dict:** "spect means look: inspect, look into. dict means say: predict, say before." Spanish note: inspeccionar, predecir.
- **tract and form:** "tract means pull: subtract, pull away. form means shape: inform." Spanish note: extraer, formar.
- **A root:** "A root is the main part of a word. Find the root, then read the parts round it." Spanish note: la raíz es la parte principal.

**Cards a student reads** ([docs/W7-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-ORDERS.md); `check_passages.py` 0 flags, 237 distinct words; order tool `tools/battle-orders/w7l4_orders.py`, 48 orders ok)
- 48 battle orders, 5 a battle, 12 for each lock. Every pool word is a key or a tap choice, except perform (dropped as a choice Dec 24, Test 183, because it never fit a sentence).
- 6 scout reports, cause and effect, four kinds of question, Hide for bonus (the World 7 rules). They follow the draft waves and say "a sand wraith or two" where Easy sends one.
- **Names on the cards:** "the ion beam", "the sand wraith" or "the wraith", "solid", "the shadow twin" or "the twin", "two wisps", "the fork", "the west road", "the east road", "the sand pit", "the vault", "the camp", "a ring of light". No card says laser, prism, phase or crystal. The level's title, Shifting Sands, is a name on the map screen, as every level title is.
- Intel and tower cards (no audio in World 7; the teacher read-aloud setting still works):
  - Sand Wraith: "A fast wraith made of sand. Shots and blasts go right past it. Light can hurt it. The ion beam makes it solid for a moment, and then each cannon can hit it."
  - Shadow Twin: "A fast shadow that is hidden in the darkness. You can not hit it until it is inside a ring of light. When it breaks, it splits into two wisps."
  - Ion Beam: "It locks a beam of light on one beast. The beam gets stronger the longer it stays on that beast. A sand wraith it hits turns solid for a moment. It can hit a jet, too."
  - Ion Storm: "The beam jumps on to two more beasts." Ion Spear: "A much stronger beam with a longer reach."
- `check_passages.py` learned one thing, and four older order files give the same counts as before (0 flags): the word wraith. The pronouncing dictionary does not list it, so the checker now carries its sounds (wr from W4-L3, ai from W4-L1, th) and checks it like any other word.
- Three first tries failed the checks and were reworded: both (the o is long with no rule), correct (no split the checker can read) and put (sounds like a blocked word). terrible left the pool for invisible (the er in terrible does not say er).
- **Clips:** not counted yet. Stage 2 counts them from both sound manifests: 64 pool words, 12 made-up words, the ending and root sounds, the card words and the tap choices.

## 11. Art

[docs/ART-LIST-W7.md, Level 4](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md): W7-L4-A the map (first, then sync so Claude can trace it), W7-L4-B Ion Beam, W7-L4-C Sand Wraith, W7-L4-D Shadow Twin. Effects are drawn by code: the steady violet-white beam, the wraith drawn a little see-through and then solid, the puff of sand where a shot passes it, the twin's split. No flash, no blink: the wraith changes with a slow fade. The requests say nothing grim: the wraith has no face, no skull and no bones.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch.
- **Open 1: the Ion Beam on Hard.** Rule 3 passes by one point (14 under, limit 15), on noisy seeds. If it fails on the painted map: one wraith fewer in Waves 5 to 7, or the Laser Turret's hit on a wraith raised.
- **Open 2: the Prism Tower.** It deals half the damage of plans A and C. It is no must-have (Rule 3: 4.5 under; plan E wins Expert without it 25 of 40), but it is the best answer by a wide margin, because it is light that hits a crowd. Stage 1b looks for a second full plan without it that wins 35 of 40 or more. If there is none: a longer solid time for the Ion Beam (3 to 5 seconds) first, which helps every tower that is not light.
- **Open 3: Normal for simple plans** (section 8).
- The Test Plans alarms list was not run. The best compact plan was not searched for with `search.mts`.
- The sand rule is new game code (stage 2), and so is a road that splits and does not join again before the Anchor.
- Tap choices are designed (the rule and sample rows) but not all written. Clips are not counted. The eight rule card texts are drafts and were not run through the passage checker.
- The robot voice test of the new mic rules waits for the Azure hours (about Jan 1).

## 13. Questions for Mr. Scott

**Mr. Scott answered Dec 24: yes to all four.** The map idea, the Sand Wraith rule, the name Ion Beam and both looks are approved.

1. **The map.** One door. Every beast walks one shared road, then the road splits in two round a sand pit, and the two roads reach the camp from the left and the right. Good for this map?
2. **The Sand Wraith rule.** Shots and blasts pass through it. Only light hurts it (Laser Turret, Prism Tower, Orbital Laser, Ion Beam), and an Ion Beam hit makes it solid for 3 seconds so every tower can hit it. Is that a rule your students will get from the scout card, and does it sound fun?
3. **The name Ion Beam.** It is the plan's name. Keep it, or would you call it something else?
4. **The look of the wraith.** A tall hooded shape of blowing sand with two purple eyes, no face, no skull. And the Shadow Twin: two dark figures joined like a runner and its shadow. Fine for your students?
