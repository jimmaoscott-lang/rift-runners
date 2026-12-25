# W7-L5 Keeper Throne: boss level brief (stage 1)

Written December 24, 2026 (Claude, Opus). Studio ae3b413, read only (lint and build pass; no game code changed since Test 191). All numbers come from the Balance Lab on a scratch copy with the planned tower, creature and boss added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w7l5/` (README there).

Keeper Throne is the fifth and last level of World 7, The Sunken Vault. It is the boss level. Its words review every word part World 7 taught, and it ends with the World 7 Rift Seal.

## Where the level stands

| | |
|---|---|
| Level | W7-L5 Keeper Throne, World 7: The Sunken Vault (boss) |
| Reading lesson | Review of World 7: endings (-s, -es, -ed, -ing; -er, -est, -ly, -ful, -less, -ness, -ment), prefixes (un-, re-, pre-, dis-, mis-), -tion and -sion, -ture, -able and -ible, and the Latin roots. No new pattern |
| Map | Own map, sketch below. **One door behind the throne, one road, and one long stretch straight across the throne room** |
| New tower | Phase Sniper (slow, very long reach, its shot goes through armor and shields, and it sees hidden creatures by itself) |
| New creature | Vault Drake (a fast flier made of sand: shots pass through it, light hurts it) |
| Boss | The Vault Keeper. It turns to sand for 3 seconds at two thirds and at one third of its health |
| Waves | 7. The Keeper walks in Wave 7 with four Vault Drakes right behind it |
| Start | 880 crystals (the plan's number) |
| Draft health (on the sketch) | Easy 0.20 with 0.6 of the creatures, Normal 0.36 with one Vault Drake fewer in Waves 3 to 7, Hard 0.34, Expert 0.38 with 10% more creatures |
| Boss health | 4,400 (the plan said 8,200; no plan wins against that) |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal, as on Gilded Crypt and Shifting Sands. Vault Drake health 300 (the plan said 420) |
| Draft health and waves | **Replaced by section 1b (the painted map):** Easy 0.20, Normal 0.32, Hard 0.36, Expert 0.38 with 10% more creatures, and one Vault Drake fewer in Waves 5 to 7 |
| Open for stage 1b | Settled Dec 24, section 1b: Rule 3 passes for every tower after the drake cut; the Intel cards plan wins on every difficulty |

## 1. The map (sketch)

Picture: [docs/W7-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-map-sketch.png) (grey = stone floor for towers, dark grey = the north wall, gold = the throne steps, dark teal = sunken floor, tan = road). Data: `tools/power-plan/step9w7l5/map.json`.

- **One door, with a rift inside,** in the north wall behind the throne, at (0.50, 0.09).
- **One road:** south down the throne steps to (0.50, 0.24), west to (0.26, 0.24), south to (0.26, 0.46), **east along the long stretch to (0.74, 0.46)**, south to (0.74, 0.68), west to (0.56, 0.68), south to (0.56, 0.88), east to the **Rift Anchor** at (0.68, 0.88).
- **The throne steps** (0.40 to 0.60 across, 0.08 to 0.18 down) take no tower. Message when tapped: "No tower can stand on the throne steps".
- **Sunken floor** fills the corner under the Rift Locks bar ("No tower can stand on the sunken floor", the Vault Gate message).
- **Coverage score 0.92** (band 0.9 to 1.1). Road 2,197 px. About 1,873 tower spots on the sketch grid. Strong ground is around (0.66, 0.57), under the east end of the long stretch, and around (0.34, 0.36), inside the first bend.
- **This level's map idea:** World 7's maps so far had two or three roads that joined or split. The boss map is the plain one: one door, one road, nowhere to hide. Its mark is the long stretch, 0.29 of the whole road in one straight line across the room. A tower with a long reach or a shot that goes through a row of creatures (the Phase Sniper, the Arc Lance) earns the most there. A student chooses: build along the stretch, or build in the two bends where short towers see the road twice.
- The Anchor sits at 0.88 of the height, as on the last three maps, so the Anchor badge fix carries over. Stage 2 checks it again at 1366 x 650 and 1093 x 500.
- **The game can already draw this.** One rift and one road is the oldest map shape in the game.
- Tries: sixteen hand sketches (`m1.json`, `m2.json`). The first eight (A to H) scored 0.63 to 0.83: roads too spread out. Of the tighter set, M scored 0.92 and is the pick. K scored 0.94 and N 0.99 but neither has a long straight; I, J, L, O and P scored 0.83 to 0.91.

## 1b. Stage 1b: the traced map (Dec 24, Claude, Opus)

Mr. Scott painted the map and synced it (Studio 28b7d43, art only: one picture, 1400 x 782, 144 KB). Lint and build were not rerun: no code changed.

- **The painting follows the sketch; no redo.** Coverage score **1.02** (sketch 0.92; band 0.9 to 1.1). Road 2,011 px by the Lab. The long stretch is 0.31 of the road. Strong ground is around (0.62, 0.59), under the east end of the long stretch, and around (0.39, 0.33), inside the first bend: the same two places as on the sketch.
- **1,672 tower spots, all on open floor** (picture: [docs/W7-L5-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-map-traced.jpg)). No tower on the north wall, the throne steps with their two torches, the sunken floor, the camp lamp or the two crates. Trace tools: `tools/placement/w7l5/`.
- **Measured centre lines (painting px):** door x 700 (the purple carpet down the steps), y 190, x 364, y 360 (the long stretch), x 1037, y 533, x 783, y 687, the camp lamp at x 950. Worst turn 89 degrees in 20 px (limit 180). The Warden moved to (0.615, 0.953); the sketch spot was on a crate.
- **Every draft plan is legal on the painting as drawn** (0 towers moved for A, C and E; one moved for B).

### Health on the real map

| | Health | Robot wins (4 seeds) | Band |
|---|---|---|---|
| Easy | **0.20** (as drafted) | 95.0% | 85 to 95 |
| Normal | **0.32** (draft 0.36) | 64.8% | 60 to 70 |
| Hard | **0.36** (draft 0.34), with the drake cut | 45.8% | 40 to 50 |
| Expert | **0.38** (as drafted), 10% more creatures | plans A, C, E win 40, 40 and 33 of 40 | set by smart plans |

- Neighbors: Easy 0.21 gives 93.2% and 0.22 gives 92.5%. Normal 0.34 gives 60.5% and 0.36 gives 57.0%. Hard 0.34 gives 49.0%.
- Easy sits at the top of its band on purpose: the careless plan wins 8 of 8 at 0.20, 7 at 0.21 and 6 at 0.22, and a boss should be winnable on Easy by a student who buys what is offered.
- Expert on 40 fresh rolls with a 95% reader (A, C, E): at 0.38, 40, 40, 33; at 0.40, 37, 40, 13; at 0.42, 35, 40, 1. 0.38 stays.

### The two open points

- **Open 1, the Ion Beam on Hard: fixed.** On the painted map with the draft waves, Rule 3 failed by a little: control 42.2%, without the Ion Beam 26.0%, 16.2 under (limit 15). A lighter drake did not settle it (260 health: 18.8 under; 230: 13.0 under, on noisy seeds). **The fix: one Vault Drake fewer in Waves 5, 6 and 7** (3, 3, 4 become 2, 2, 3) on the Hard and Expert list. Then at Hard 0.36: control 45.8%, without the Ion Beam 33.0%, **12.8 under**. Every other tower on two seeds: Gamma Ray 6.8 under, Radar 6.2, Arc Lance 2.8, Tesla 1.2, Prism 0.8, Plasma 0.2, and Missile, Orbital, Laser, Chrono and Phase Sniper at or above control. Rule 3 passes for every tower.
- **The Normal list** was one drake fewer than Hard in Waves 3 to 7. After the cut it differs from Hard only in Waves 3 and 4 (1 drake each; Hard has 2).
- **Open 2, simple plans.** Test Plans at Normal 0.32: Intel cards 8 of 8, One of each 6 of 8, the rest 0; random plans 5 of 40. Hard 0.36: Intel cards 6 of 8, the rest 0. Easy (run at 0.22): six plans win 7 or 8 of 8, Ground heavy 5, Air heavy 4; random plans 20 of 40. A student who follows the Intel cards wins on every difficulty. **(Corrected Dec 25, [Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): with the Vault Drake card in, on the built level, the card plan wins Easy 8 of 8, Normal about 3 in 4 and Hard about 1 in 12.)** A plan with no light still loses on Normal and Hard, as on Shifting Sands. Left to Mr. Scott's play (stage 8).

### The other checks

- **Ground-hold check (Expert 0.38): passes.** All 28 walls lose 10 of 10. `search.mts` tried 1,000 versions of each of eight compact walls and none wins a battle. Top road trap share 17% (Poison Fog; limit 35). Plan A wins 8 of 8 with the Anchor at 20; its top tower, the Arc Lance, deals 28% (limit 60).
- **Smart plans** (`smart/*_traced.json`): A, C and E each win 8 of 8 on Easy, Normal and Hard with the Anchor at 19.3 or more. Careless plan B: Easy 8 of 8 (Anchor 14), Normal 0 of 8, Hard 0 of 8.
- **Final waves:** `tools/power-plan/step9w7l5/waves_traced.json`. Raw output: `results/traced/`.
- **Not done:** the Test Plans alarms list (it needs the built level; stage 6). Nothing was played in a browser.

## 2. How the waves come in

One door. Every creature walks the same road, so every scout report is true for the whole map. The Vault Drakes fly, and fliers in this game follow the road, so they pass the same towers.

## 3. The Phase Sniper

The plan's numbers, kept as they are:

| | Cost | Damage | Reach | Seconds between shots |
|---|---|---|---|---|
| Built | 220 | 41 | 14 | about 1.8 |
| Upgrade 1 | 150 | 59 | 14 | about 1.8 |
| Upgrade 2 | 220 | 83 | 14 | about 1.8 |
| Void Round (specialty, 290) | | 154 | 15 | 2.0 |
| Ghost Round (specialty, 290) | | 88, goes through 3 creatures | 15 | about 1.8 |

- **Its damage is "true" damage:** armor and shields take nothing off it, and it hurts a creature of sand (the Sand Wraith rule lets light and true damage through).
- **It hits fliers.**
- **It sees hidden creatures by itself** (the plan's `detects`). My call: it does not light them up for other towers, so the Radar Tower keeps its job. The Lab ran it both ways and the results were the same.
- **Ghost Round is locked until W8-L1,** as the plan says. Void Round is open here.
- **How much it matters:** it deals 6% of plan A's damage and 14% of plan E's. Plan A without its snipers wins Expert 39 of 40. The robot never buys it (its Rule 3 row equals control). It helps and is never needed, which is right for a tower that arrives on a boss level.
- At most 3 on the map. (Stage 2 check, Dec 25: the other World 7 towers have no such limit in the code. The limit is kept here because of the very long reach; no plan wants more than 3.)

## 4. The Vault Drake and the Vault Keeper

| | Health | Speed | Anchor damage | Crystals | Notes |
|---|---|---|---|---|---|
| Vault Drake | **300** (plan 420) | 1.3 | 3 | 10 | Flies. Made of sand: shots pass through it; light and the Phase Sniper hurt it; an Ion Beam hit makes it solid for 3 seconds |
| The Vault Keeper | **4,400** (plan 8,200) | 0.42 | 20 (ends the battle) | 150 | Drawn 1.6 times a normal creature. Armor 0.55. Shielded (half damage from shots that are not electric, light or true). Hard to slow (0.65) and hard to pull (0.95). No tower can hold it |

- **The boss rule, Sand Form (my pick).** When the Keeper's health falls under two thirds, and again under one third, it turns to sand for 3 seconds. While it is sand it obeys the Sand Wraith rule a student learned on Shifting Sands: only light and the Phase Sniper hurt it, and an Ion Beam hit makes it solid at once. It reviews the last level's rule on the boss, the way the Rift Seal reviews the world's words. The change is a slow fade, never a flash.
- **Why 3 seconds.** At 6 seconds Rule 3 failed and a plan with no Ion Beam won Expert 3 of 40. At 3 seconds that plan wins 34 of 40 (38 with Sand Form off). The two plans with an Ion Beam did not change.
- **The other way (tested):** no Sand Form; the Keeper calls two Vault Drakes each time instead. Expert wins of 40: plan A 32, plan C 39, plan E 37. It works, and it is the fallback if Sand Form is not wanted.
- **Why 4,400.** Against 8,200 no plan wins; at 6,000 the best plan still loses. Expert wins of 40 for plans A, C and E: at 3,600, 40, 40 and 39; **at 4,400, 38, 40 and 34**; at 5,200, 29, 36 and 13. The Overlord of World 6 has 3,600, so the Keeper is tougher than the last boss and still fair.
- **The fight:** on Expert the Keeper has 5,434 health. Plans A and C beat it at about 55% of the road in 25 seconds. Plan E (no Ion Beam) beats it at 84 to 89% of the road in 36 to 38 seconds. Damage on the boss: Ion Beam 32 to 47%, Arc Lance 27 to 40%, Phase Sniper 6 to 13%.
- **Why the drake has 300 health.** At 420 the level leaned too hard on the Ion Beam (section 8).

## 5. The waves (draft)

Hard and Expert list (Expert sends 10% more of each). `tools/power-plan/step9w7l5/waves_draft.json`.

| Wave | Creatures, in order |
|---|---|
| 1 | 6 Tomb Swarm, 2 Vault Guardians, then **1 Vault Drake alone** |
| 2 | 2 Sand Wraiths, 4 Jet Troopers, 2 Glyph Wisps, 1 Gilded Beetle |
| 3 | 1 Rune Golem, 2 Shadow Twins, 2 Vault Drakes, 2 Gilded Beetles |
| 4 | 2 Sand Wraiths, 2 Crystal Spiders, 5 Hornet Drones, 2 Vault Guardians, 2 Vault Drakes |
| 5 | 3 Vault Drakes, 2 Shadow Twins, 2 Gilded Beetles, 8 Tomb Swarm, 1 Rune Golem, 4 Jet Troopers |
| 6 | 3 Sand Wraiths, 3 Shadow Twins, 2 Crystal Spiders, 3 Vault Drakes, 2 Vault Guardians, 5 Hornet Drones |
| 7 (Final Wave) | 3 Gilded Beetles, 3 Sand Wraiths, 1 Rune Golem, 3 Shadow Twins, **the Vault Keeper**, 4 Vault Drakes right behind it, 4 Jet Troopers |

- **Easy:** 0.6 of every count; the lone Wave 1 drake and the Keeper stay.
- **Normal:** its own list, one Vault Drake fewer in Waves 3 to 7 (the Shifting Sands way).
- **Every World 7 creature comes back,** which fits a review level. Share of all creature health: the Keeper 16%, fliers 25% (drakes 12%), Shadow Twins 16%, Gilded Beetles 12%, Sand Wraiths 8%, Vault Guardians 8%, Rune Golems 6%, Crystal Spiders 5%, Tomb Swarm 2%. Total 72,287 at health 1.
- The first drake comes alone at the end of Wave 1, so a student meets it with time to read its card.
- The first mix had more drakes and wraiths and failed Rule 3. This is the second mix: Jet Troopers and Hornet Drones fill the sky in their place.

## 6. Rules that are new

1. **A flier made of sand.** The Sand Wraith rule on a flier. The rule code from Shifting Sands already keys on the creature, so this should be data only; stage 2 confirms it.
2. **Sand Form on the boss.** New code: two health marks, 3 seconds of sand each, an Ion Beam hit ends it. Lab version: `tools/power-plan/step9w7l5/patch_keeper.py`.
3. **A tower that sees hidden creatures only for itself.** New code, small. Lab version in the same patch.
4. The boss, the Final Wave label and the Rift Seal use the boss level code that Overlord Spire uses. `SEAL_LEVEL_IDS` already lists w7-l5.

## 7. Health (draft, on the sketch)

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.20** | 91.5% | 85 to 95 |
| Normal | **0.36** (its own list) | 61% | 60 to 70 |
| Hard | **0.34** | 45% | 40 to 50 |
| Expert | **0.38**, 10% more creatures | 1% (best plan up to 100%) | set by smart plans |

- Neighbors: Easy 0.22 gives 89.5% and 0.28 gives 79%. Normal 0.40 gives 48%. Hard 0.38 gives 36%. Two seeds each; stage 1b runs four on the real map.
- Normal's number sits above Hard's because Normal has its own, lighter list. Overlord Spire has the same shape (0.42 and 0.38).
- **Expert, 40 fresh rolls with a 95% reader** (wins of 40 for plans A, C, E): at 0.36, 39, 40, 37; **at 0.38, 38, 40, 34**; at 0.40, 32, 38, 28; at 0.44, 28, 33, 9; at 0.48, 11, 5, 0. 0.38 is the highest number where all three plans still win most of the time.

## 8. Rule 3, the ground-hold check and the Test Plans

- **Rule 3 (Hard, no tower more than 15 under control): passes, narrowly.** Control 42.5% on four seeds; without the Ion Beam 27.8%, which is **14.8 under**. On two seeds with control 45: Arc Lance and Gamma Ray 8.5 under, Prism Tower 7.5, Tesla 7, Missile 5.5, Chrono 4.5, Plasma 3.5, Radar 2, and Laser, Orbital and Phase Sniper 0.
- **How it got there.** With the first mix, drakes at 420 health and 6 seconds of sand, the Ion Beam row was 31 under. Fewer drakes alone did not move it. The fix was three things together: the second mix, drakes at 300, and 3 seconds of sand.
- **Ground-hold check (Expert): passes.** All 28 wall plans along the long stretch lose 10 of 10. The top road trap share is 14% (Poison Fog; limit 35%). Plan A wins 8 of 8 with the Anchor at 19.9, and its top tower is the Arc Lance at 29% (limit 60%).
- **Test Plans.** Easy 0.20: five plans win 8 of 8 (Last stand, Intel cards, One of each, Strong and weak pairs, Rift max stack), Gravity cluster 7, Rail sniper 4, Air heavy 3, Build only 1, six plans 0; random plans 24 of 40. Normal 0.36: Intel cards 6 of 8, every other plan 0; random plans 6 of 40. Hard 0.34: Intel cards 5 of 8, others 0.
- **What that means.** A student who follows the Intel cards wins on Normal and Hard. A plan with no light loses to the drakes and wraiths: about 5 drakes and 2 wraiths get through. I tried drake Anchor damage 2 (no gain) and Normal 0.30 (One of each rose to 5 of 8). Shifting Sands had the same pattern and Mr. Scott's play was the judge there. Left open for stage 1b.

## 9. The smart plans

All in `tools/power-plan/step9w7l5/smart/`. Each wins 8 of 8 on Easy, Normal and Hard with the Anchor at 19.3 or more.

| Plan | What it is | Expert 0.38, wins of 40 |
|---|---|---|
| A (`A_draft.json`) | 20 pieces, with the Phase Sniper and the Ion Beam | 38 |
| C (`C_draft.json`) | 15 pieces, no Phase Sniper | 40 |
| E (`E_draft.json`) | 13 pieces, **no Ion Beam**: 3 Prism Towers, 3 Arc Lances, 2 Gamma Rays, Chrono, Radar, Phase Sniper, Orbital Laser, Cryo | 34 |
| B (`B_draft.json`) | The careless plan: towers bought as they unlock, no upgrades planned | Easy 8 of 8 (Anchor 13.3), Normal 0 of 8, Hard 0 of 8 |

**Mr. Scott's Shifting Sands win (Dec 24).** He sent a screenshot of his Expert win in the bonus waves, Anchor 14 of 20. His towers stood inside the bend of the shared road, which is the ground the Lab called strongest. The Stone Golem did the most damage by far (4,387), then the Sonic Cannon (1,540) and the Prism Tower (1,523); the Ion Beam did 55. So a student can win Shifting Sands on Expert almost without the Ion Beam. That supports keeping the Ion Beam helpful and never required here too. A screenshot cannot be replayed, so it is saved as a note (`tools/power-plan/step9w7l4/smart/MR-SCOTT-WIN.md`).

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 37)

- **Four locks, one for each World 7 level:** -ed (Vault Gate's endings), -ly (Rune Hall's), re- (Gilded Crypt's prefixes), -tion and -sion (Shifting Sands). Each lock's words mix the whole level it stands for: the -ed lock also holds -s, -es and -ing words; the -ly lock holds -er, -est, -ful, -less, -ness and -ment; the re- lock holds un-, pre-, dis- and mis-; the -tion lock holds -ture, -able, -ible and the roots.
- **Pool:** 64 real words, 16 for each lock, and 12 made-up words (share 0.15, the World 7 number). Every word comes from W7-L1 to L4 as built, so each already has its tiles, its two tap choices, its clip and its mic rules. A boss reviews; it teaches no new word.
- **The 64:** matches branches signals limits establishes collected protected stopped finished attacked planned planning hoping exploding connecting expanding; strongest happier defender explorer suddenly completely exactly instantly powerful successful fearless regardless darkness happiness agreement development; unexpected unfinished unlimited unstable reconnect reconstruct reappear recharge prevent prepare prehistoric prepayment disappear disconnect mislead misunderstand; protection construction explosion expansion structure adventure creature fracture predictable remarkable invisible flexible inspect interrupt contradict distract.
- **Made-up:** plishes spoited flimping zumpest zockly vumpful unzump rechib misplish flimption zockture prestruct.
- **Checks:** `wordcheck_w7l5.py` 0 flags. The plan check shows the same 15 older flags as before this brief and none from this pool.
- **No new rule cards.** A missed word opens the card of the level it came from.
- **No new mic rules.** Stage 2 must make sure the rules that are keyed to a level (S-425 the loud vowel, S-431 the vowel with r) also run on these words in w7-l5.
- **Reading text:** [docs/W7-L5-ORDERS-AND-SEAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-ORDERS-AND-SEAL.md). 48 battle orders (12 for each lock), 6 scout reports, the Intel and tower card text, and the World 7 Rift Seal, "The Last Throne", in three lengths (51, 93 and 127 words) with its questions. All of it passes the passage checker at the boss level with 0 flags.
- **Names on the cards:** "the keeper", "the vault drake" or "the drake", "the sniper", "turns to sand", "the long stretch", "the throne room", "the camp".
- **The skill table** in DESIGN.md said "-ed, -tion/-sion, re-, roots" for this boss. It now says -ed, -ly, re-, -tion and -sion, so that Rune Hall has a lock of its own.

## 11. Art

[docs/ART-LIST-W7.md, Level 5](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md): W7-L5-A the map (first, then sync so Claude can trace it), W7-L5-B Phase Sniper, W7-L5-C Vault Drake, W7-L5-D The Vault Keeper. Effects are drawn by code: the Keeper's slow fade to sand and back, the sniper's thin shot line. No flash. Nothing grim: the Keeper is a giant gold statue that has stood up, with no skull and no bones. After the level is built, the boss win video is made from Mr. Scott's clips, as for the other bosses.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch.
- **Open 1: the Ion Beam on Hard.** Rule 3 passes by 0.2 of a point on noisy seeds. If it fails on the painted map: one drake fewer in Waves 5 to 7 on Hard, or the Laser Turret's hit on sand raised.
- **Open 2: simple plans on Normal and Hard** (section 8).
- The Test Plans alarms list was not run. The best compact plan was not searched for with `search.mts`. The ground-hold check ran on the draft before the Normal list was made; it is an Expert check, so the Normal list does not touch it.
- Sand Form and the sniper's own sight are new game code (stage 2).
- Clips for the new card words are not counted (stage 2 counts from both manifests; the checker lists about 48 words to look at).
- **The Rift Scan's World 7 word group** was due with this brief ([checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md)). It is not written. It belongs with the World 5 and 6 groups, which are also still open, so the three are written together in one quiet session.
- The first W7-L5 prompt must add to the Studio BUILD.md decisions: the Shifting Sands mic stays as it is; the vowel slips it cannot hear are left to tap mode (Mr. Scott, Dec 24).

## 13. Questions for Mr. Scott

**Mr. Scott answered Dec 24: yes to all five.** The map, Sand Form, Keeper health 4,400, the name Phase Sniper and both looks are approved. He painted the map the same day.

1. **The map.** One door behind the throne. One road that turns down the throne steps, crosses the whole room in one long straight stretch, and bends twice to the camp. Good for the boss map?
2. **The boss rule.** My pick: when the Keeper is hurt to two thirds and to one third of its health, it turns to sand for 3 seconds. Only light and the sniper hurt it then, and an Ion Beam hit makes it solid, the rule from Shifting Sands. The other way: no sand, and the Keeper calls two Vault Drakes each time. Which one?
3. **The Keeper's health, 4,400.** The plan said 8,200 and no plan can beat that. 4,400 is tougher than the Overlord (3,600) and the three smart plans still win Expert. Fine to start there? Your play is the final check.
4. **The name Phase Sniper** ("the sniper" on the cards). It is the plan's name. Keep it, or would you call it something else for your students?
5. **The looks.** The Keeper: a giant gold statue of a keeper that has stood up from the throne. No skull, no bones. The Vault Drake: a small winged drake made of blowing sand with two purple eyes. Fine for your students?
