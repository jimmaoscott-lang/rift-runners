# W7-L2 Rune Hall: level brief (stage 1)

Written December 22, 2026 (Claude, Opus). Studio f7ab2cb, read only (lint and build pass; no browser test, no game code changed since Test 167). All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w7l2/` (README there).

Rune Hall is the second level of World 7, The Sunken Vault. Its words grow at the end again: -er, -est, -ly, -ful, -less, -ness and -ment.

## Where the level stands

| | |
|---|---|
| Level | W7-L2 Rune Hall, World 7: The Sunken Vault |
| Reading lesson | The endings -er and -est, -ly, -ful and -less, -ness and -ment, with change y to i (happy, happiness) |
| Map | **Painted and traced (section 1b).** Own map, sketch below. **Two doors, and the two roads cross once.** The first crossing in the game. |
| New tower | Arc Lance (a long-reach bolt of sparks; a zap) |
| New creatures | Rune Golem (a rune shield only a zap can break), Glyph Wisp (small, very fast, hidden) |
| Waves | 7, creatures take turns at the west door and the north door |
| Start | 760 crystals |
| Health | **On the traced map (section 1b): Easy 0.22, Normal 0.26, Hard 0.30, Expert 0.40 with 10% more creatures** (sketch draft: the same, Expert 0.36) |
| Level-only settings | None. Full trap power |
| Compact Expert plan | **Settled at stage 1b:** more Hornet Drones in Waves 5 and 6, and Expert 0.40 |

## 1. The map (sketch)

Picture: [docs/W7-L2-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L2-map-sketch.png) (grey = stone floor for towers, dark grey = the north wall, bronze squares = rune stones, dark teal = sunken floor, tan = road). Data: `tools/power-plan/step9w7l2/map.json`.

- **The west door** is in the left wall at (0.03, 0.34). **The north door** is in the top wall at (0.42, 0.07). Each has a rift inside it.
- **West road:** east to (0.20, 0.34), north to (0.20, 0.26), east to (0.58, 0.26), south to (0.58, 0.44), east to (0.74, 0.44), south to (0.74, 0.60), west to the join.
- **North road:** straight south to (0.42, 0.42), west to (0.26, 0.42), south to (0.26, 0.60), east to the join.
- **The crossing** at (0.42, 0.26): the north road walks straight across the west road. Every creature passes this one spot early, from two directions.
- **The join** at (0.58, 0.60). One last road runs south to (0.58, 0.74), east to (0.78, 0.74), south to (0.78, 0.88) and west to the **Rift Anchor** at (0.60, 0.88).
- **Seven rune stones** (tall carved pillars). No tower can stand on one. Message when tapped: "No tower can stand on a rune stone". Two of them sit inside the loops the roads make, on ground that would otherwise be the best on the map.
- **Sunken floor** fills the corner under the Rift Locks bar ("No tower can stand on the sunken floor", the Vault Gate message).
- **Coverage score 1.02** (band 0.9 to 1.1). Roads 2,451 px (west) and 1,944 px (north); 31% of the west road is the shared last road. Longest straight 0.20 and 0.24 of a road. About 1,470 tower spots on the sketch grid. The strongest ground is around (0.68, 0.72), beside the last road.
- **This level's map idea:** the crossing is the only place before the join where one tower sees every creature, and they pass it fast. A student chooses: guard the crossing early, or wait at the last road. The north road is a fifth shorter, so creatures from the north door arrive first.
- **Each creature takes one road.** Groups take turns: first creature west, next north. Two scouts come alone so the student sees which door is which (Wave 1: one Rune Golem from the west door; Wave 2: five Glyph Wisps from the north door).
- Tries: 128 sketches of a first family with no shared last road scored 0.65 to 0.72 (too little cover); 8 and then 6 hand sketches with a shared last road scored 0.88 to 1.02. The chosen one is candidate N.
- **For stage 2 to confirm:** the game has never drawn two roads that cross. The Lab accepts it as is. Stage 2 checks how the game draws the roads, and that a road trap on the crossing works for both roads.

## 1b. Stage 1b: the traced map (Dec 22, Claude, Opus)

Mr. Scott painted the map and synced it (Studio 0c465c4, art only: one picture, 1400 x 782, 143 KB). Lint and build pass. The three sprites are not banked yet; they are needed only for the World sitting.

- **The painting follows the sketch; no redo.** Every road corner is within 0.01 of its sketched place. Roads 2,209 px (west) and 1,763 px (north) by the Lab, a tenth shorter than the sketch, whose curves swung wide at the corners. Coverage score **1.06** (sketch 1.02; band 0.9 to 1.1). The strongest ground is around (0.69, 0.67), between the join and the last road.
- **1,234 tower spots, all on dry floor** (picture: [docs/W7-L2-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L2-map-traced.jpg), drawn on a slightly shifted grid). The Lab's own rule and the trace agree on every spot.
- **No tower:** the sunken floor (water, the dark hole and the loose slabs beside it), the seven rune stones, the wall, both doors, four torches, the crates and the lighthouse. The faint floor carvings and moss are floor.
- **Seven rune stones stay.** The numbers did not ask for more or fewer.
- **Three small differences from the sketch, all kept:** the broken edge of the sunken floor climbs higher (to 0.67 of the height), the rune stones are drawn taller, and the lighthouse lantern stands in front of the last road's first corner. **For stage 2 to look at:** creatures will walk across the front of the lantern there, and the west swirl sits a little below the spot where the road leaves the door.

### The compact Expert plan is settled

On the painted map the compact plan (two Chronos, two Arc Lances, a Lens and every trap) won Expert 0.36 **10 of 10** with the draft waves. Two changes fix it, the first and third on the brief's list. The second (a slower Decay Field on this level only) was not needed, so the Chrono Tower works here exactly as on Vault Gate.

1. **More Hornet Drones.** Wave 5: the 12 Jet Troopers become 11 Hornet Drones. Wave 6: the 2 Vault Guardians become 6 more Hornet Drones (14 to 20). Total creature health stays within half a percent. Hornets jam a tower for 2 seconds, which hurts a plan with only a few towers most.
2. **Expert 0.40** (draft 0.36), still with 10% more creatures.

The compact plan and versions of it searched for better spots, against the smart plans, 40 fresh rolls each with a 95% reader:

| Wins of 40 | Expert 0.36 | 0.38 | **0.40** |
|---|---|---|---|
| Plan A | 40 | 40 | **40** |
| Plan C (no Arc Lance) | 40 | 40 | **40** |
| Compact plan from the brief, two versions | 24 and 29 | 2 and 9 | **0 and 4** |
| Compact plan, five searched versions | 28 to 37 | 16 to 26 | **3 to 12** |

The best searched version wins 12 of 40, right at the limit of 3 in 10, with about 1 of 20 Anchor left. No student will find those exact spots first.

### Health on the real map

Raw results: `tools/power-plan/step9w7l2/results/traced/`.

| | Easy 0.22 | Normal 0.26 | Hard 0.30 | Expert 0.40, 10% more |
|---|---|---|---|---|
| Plan A | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | **8 / 8, Anchor 14; second set of 8 rolls 7 / 8** |
| Plan C (no Arc Lance) | | | | 8 / 8, Anchor 19.3; second set 8 / 8 |
| Careless plan B | 8 / 8, Anchor 20 | 3 / 8 (wisps and a golem) | 0 / 8 | |
| Robot: winning plans (2 seeds) | 91% | 66% | 44% | 0% (0.36 on the draft waves: 0) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | set by the smart plans |

- **Easy, Normal and Hard keep the draft health**, and all three are now in band (Normal was a point under on the sketch).
- **Expert is above the robot** (it wins 7% on Vault Gate's final Expert and none here, so this Expert may play a step harder). It is set by two different plans that each win 40 of 40.

**Ground-hold check: passes.** 22 walls: the 15 from the rule, the brief's compact plan and its searched versions. The best wins 2 of 10. Top trap share 17% (limit 35). Plan A 8 of 8, top tower 35% (limit 60).

**Rule 3** (Hard 0.30): **passes with room.** On four seeds the control wins 44; without the Arc Lance 40, without the Chrono 40, without the Tesla 43 (it was 13 under on the sketch). On two seeds, control 44: Radar 37 (**7 under, the worst**; limit 15), Rocket 40, Flamethrower 42, Prism 42, Sonic 43, Shock Trap 44, Plasma 44, Laser 44, Cryo 46, Fog 47, Missile 48, Lens 50.

**Test Plans** (8 rolls each). Easy: every fixed plan wins 5 to 8 of 8, random plans 30 of 40. Normal: Kill box, Gravity cluster, Last stand, Intel cards and One of each win 8 of 8, Golem trap 3, Frost ambush 2, the rest lose, mostly for want of a Lens or Radar; random plans 9 of 40. Hard: Last stand 4 of 8, Gravity cluster 1, the rest lose. Expert: none. The alarms list from the brief's run holds only "no Intel entry" for the two new creatures (stage 2 adds them).

**Smart plans.** `smart/A_traced.json` (two Arc Lances, two Chronos, a Tesla, a Prism, a Fog, then a spread of late towers; 16 pieces) and `smart/C_traced.json` (no Arc Lance: Plasma, Teslas, two Chronos, a Sonic Cannon and Rockets; 16 pieces). Two different styles, so Expert has more than one answer. Plan B is the brief's careless plan on legal ground.

**Scout reports** follow the new waves (`docs/W7-L2-ORDERS.md`, 0 flags). Two older lines were also wrong and are fixed: three golems in Waves 4 and 6 are more than "a golem or two", and Easy has one stone giant in Wave 4.

**Waves 5 and 6 now:** 5: 8 Glyph Wisps, 3 Storm Mechs, 3 Rune Golems, 11 Hornet Drones, 3 Hover Bots. 6: 3 Rune Golems, 12 Tomb Swarm, 8 Glyph Wisps, 20 Hornet Drones. All waves: `tools/power-plan/step9w7l2/waves_traced.json`.

**Not tested:** nothing is built, so no browser, audio, mic or Chromebook check. The Lab cannot say how Expert feels; Mr. Scott's play decides. If it is too hard, 0.38 is the tested step down (the compact plan then wins 1 in 4, up to 6 in 10 with its best spots).

## 2. Openings

- Start 760 crystals buys about four towers before Wave 1 (the Arc Lance costs 190).
- Wave 1 ends with one Rune Golem alone. A first buy with no zap in it barely scratches the golem, and the student sees why on the first scout card and on the Intel card.
- Wave 2 ends with five Glyph Wisps. A plan with no Sentinel Lens and no Radar Tower lets them walk through on Normal and above. On Easy the wisps are plainly visible (Mr. Scott's Dec 20 rule for hidden creatures).

## 2b. Stage 2: the built level (Dec 23, Claude, Opus)

Code S-381, S-382, S-386, S-387 and S-388, tested on a scratch copy of Studio 0c465c4. Prompts: [STUDIO-PROMPTS-ARCHIVE.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

- **Expert is a step harder than stage 1b said.** The stage 1b scratch level still used Vault Gate's three Rift Locks. Rune Hall has four, so its locks fill later and some battles run an extra wave. Every battle number is the same. Wins of 40 fresh rolls on the built level, Expert with a 95% reader:

| Health | Plan A | Plan C | Best of five compact plans |
|---|---|---|---|
| **0.40 (kept)** | 32 | 38 | 4 |
| 0.38 | 34 | 40 | 23 |
| 0.36 | 35 | 40 | 25 |
| 0.34 | 38 | 40 | 35 |

- **Expert stays 0.40.** At 0.38 a small cluster of towers already wins more than half its games, and the limit is 12 of 40. Two different full plans win at 0.40. If Mr. Scott finds Expert unfair, the first thing to change is the wave list, before the health.
- **Report seeds:** plan A 8 of 8 on Easy, Normal and Hard (Anchor 20) and 6 of 8 on Expert; plan C 8 of 8 on Expert (Anchor 19). The careless plan loses Normal 6 of 8.
- **Robot, winning plans, built level:** Normal 82, 59 and 75 on three seed sets (average 72, target 60 to 70); Hard 33, 50 and 37 (average 40, target 40 to 50); Easy 92 (one set); Expert 6 and 0. One set swings by 20, so read averages. The robot is only a floor alarm here, so health stays.
- **Rule 3 again, on the built level with four locks (Dec 23, Hard 0.30, seeds 101, 202, 303 and 404): passes with room.** Control 41% (33, 50, 37, 45). The most missed towers are the Tesla (36, **5 under, the worst; limit 15**), the Chrono (36.5, 5 under), the Arc Lance (38, 3 under) and the Plasma (39, 2.5 under). The other ten towers score at or above the control. The robot never builds a Shock Trap here, so its row equals the control and proves nothing by itself; plans A and C hold no Shock Trap, and plan A wins Hard 8 of 8. One seed alone swings (the Tesla is 13 under on seed 202), so read the four together. Results: `tools/power-plan/step9w7l2/results/built/r3/`.
- **The crossing:** a road trap just beside it works on both roads. Its exact center counts as too close to the north rift.
- **The west rift** sits at the wall, so its purple swirl shows as a glow at the left edge on a Chromebook screen, as in Worlds 4 to 6. Creatures pass beside the lighthouse lantern and stay easy to see.
- **The Arc Lance and Storm Mechs:** set to "first" it will fire at a Storm Mech with no effect. That is the lesson of the level (Battle Order: "A zap will not hurt a storm brute"), and the student can change its target.

## 3. The Arc Lance

| | Cost | Reach | Damage | Bolts a second | Special |
|---|---|---|---|---|---|
| Level 1 | 190 | 12.0 | 38.7 | 1.0 | One bolt of sparks at one creature. A zap |
| Level 2 | +130 | 12.0 | 55.8 | 1.0 | |
| Level 3 | +190 | 12.0 | 77.4 | 1.0 | |
| Arc Spear | 260 | 12.5 | 84.4 | 1.0 | The bolt goes on in a straight line through up to 4 creatures. **Locked on this level** (the plan opens it at W8-L1) |
| Breaker Lance | 260 | 12.5 | 126.6 | 0.9 | Also strips armor for 4 seconds |

- In code it behaves like the Rail Turret (one straight shot) with zap damage. It hits ground and air. A Storm Mech ignores it, as it ignores every zap. It does hurt a Vault Guardian (the stone rule is about arrows and Rail slugs).
- **Changed from the plan: one bolt a second** (planned 0.7; Breaker Lance 0.9, planned 0.65). At the plan's rate the Tesla Spire was a must-have on Hard: plans without it won 20 points less often (limit 15), because nothing else kept the rune shields down. Three stronger versions were tried too; one with a bolt that always goes through three creatures made the Arc Lance itself the must-have (16 under).
- Its job: a long reach zap. One Arc Lance set well back keeps the shields of the golems in its reach down while other towers do the damage.
- Card name for students: "the lance".

## 4. The creatures

| | Health | Speed | Anchor damage | Notes |
|---|---|---|---|---|
| **Rune Golem** | 700 | 0.8 (slow) | 5 | Drawn 1.2 times normal. Armor 0.3. **The rune shield** (section 6). Card name: "the rune golem" or "the golem"; its shield is "the rune shell". |
| **Glyph Wisp** | 140 | 2.6 (the fastest in the level) | 1 | Hidden: towers can aim at it only inside the ring of a Sentinel Lens or a Radar Tower. Plainly visible on Easy. Card name: "the wisp". |

- Carried over: Vault Guardian and Tomb Swarm from Vault Gate; Jet Trooper, Hornet Drone, Storm Mech and Hover Bot from World 6. Six old faces and two new ones, as on Vault Gate. No Cloud Ray, Riot Mech, Airship or Gunship.
- The Storm Mech is in on purpose. A zap is the answer to the golem and useless on the Storm Mech beside it, so a plan of nothing but zaps fails.

## 5. The waves (draft; Waves 5 and 6 changed at stage 1b, see section 1b)

`tools/power-plan/step9w7l2/waves_draft.json`. Total creature health equals the locked Power Plan's W7-L2 waves (95,745 at health 1). By health: fliers 34%, Rune Golems 25%, Storm Mechs and Hover Bots 13%, Vault Guardians 11%, Glyph Wisps 10%, Tomb Swarm 7%. Easy runs the same waves at 0.6 of the counts. Expert sends 10% more creatures, as on Vault Gate.

| Wave | Creatures |
|---|---|
| 1 | 4 Hover Bots, 8 Jet Troopers, then 1 Rune Golem alone from the west door |
| 2 | 8 Tomb Swarm, 2 Vault Guardians, 8 Hornet Drones, then 5 Glyph Wisps alone from the north door |
| 3 | 2 Rune Golems, 5 Glyph Wisps, 3 Storm Mechs, 9 Jet Troopers |
| 4 | 2 Vault Guardians, 10 Tomb Swarm, 3 Rune Golems, 11 Hornet Drones |
| 5 | 8 Glyph Wisps, 3 Storm Mechs, 3 Rune Golems, 12 Jet Troopers, 3 Hover Bots |
| 6 | 3 Rune Golems, 12 Tomb Swarm, 2 Vault Guardians, 8 Glyph Wisps, 14 Hornet Drones |
| 7 | 12 Jet Troopers, 5 Rune Golems, 8 Glyph Wisps, 4 Storm Mechs, 10 Hornet Drones, 3 Vault Guardians, 12 Tomb Swarm |

- **Why a third of the health flies.** The first draft had 17% fliers. On it, a small plan bunched beside the last road won Expert with a full Anchor (section 8). Slow, heavy creatures sit in a Chrono ring for a long time; fast fliers and Hornet Drones, which jam a tower for 2 seconds, are what a bunched plan cannot hold. Five wave drafts are in the tools folder (`waves_v1` to `v5`).

## 6. Rules that are new

1. **The crossing.** Two roads cross once. Nothing new for a student to learn beyond what they see.
2. **The rune shield (`runeShield`).** While a Rune Golem's shield is up, every hit that is not a zap does a third of its harm. Light, fire and blasts are cut too, which is the difference from the Riot Mech's shell. A zap does its full harm and breaks the shield for 4 seconds; then it grows back. Zaps come from the Tesla Spire, the Shock Trap and the Arc Lance.
   - **Changed from the plan.** The plan said "a shield that regrows" and gave no rule. A first try at a quarter made the Tesla a must-have on Hard (15 under, at the limit); at a third no tower is more than 13 under (section 8). "A third" is also easy to say.
   - This is the second half of a pair with Vault Gate. There the stone giant asked for light, fire or a zap. Here light and fire are cut and only the zap opens the golem, while the Storm Mech refuses the zap.
3. **Rune stones.** A no-build shape with its own message.

## 7. Health (draft, on the sketch)

Robot sweeps, 2 seeds (`results/draft/c`, `c2`; Hard at 0.30 also 4 seeds). "Winning plans" is the share of the robot's plans that win.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.22** | **0.26** | **0.30** | **0.36, 10% more creatures** |
| Robot: winning plans | 90% (0.26: 86) | 59% (0.28: 56, 0.30: 55) | 44%, 43% on 4 seeds (0.28: 50, 0.33: 40) | 2% (0.28: 21, 0.34: 0 to 1, 0.38: 0) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | set by the smart plans |
| Smart plan A | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | **8 / 8, Anchor 20; fresh seeds 8 / 8, Anchor 14.8** |
| Plan C (no Arc Lance) | | | | 8 / 8, Anchor 18.3; fresh seeds 6 / 8 |
| Careless plan B | 8 / 8, Anchor 20 | 2 / 8, the wisps walk through | | |

- **Expert is set by the smart plans, and sits high for the robot.** Mr. Scott found Vault Gate's first Expert (the robot's band) a little easy, and its final Expert is a place where the robot wins 7% (measured this session on the built level). Here the robot wins 2% at 0.36. Plan A wins 16 of 16 there; at 0.38 it wins 15 of 16 and plan C 14 of 16, so 0.38 is the tested step up. The step down, if he finds it too hard, is 0.34 (plan A 16 of 16, plan C 15 of 16).
- **Normal 0.26** is a point under the band. The robot's Normal number barely moves with health (55 to 59 from 0.30 to 0.26) because the hidden wisps decide it: a random plan with no Lens and no Radar loses at any health. The same gate as Obsidian Hall and Cloud Deck.
- **Easy 0.22, Hard 0.30:** in band.
- Stage 1b sets all four again on the real map.

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3** (Hard 0.30). Control 43% on four seeds. Without the Tesla 30 (**13 under, limit 15**), without the Chrono 35 (8 under), without the Arc Lance 36 (7 under); `results/tries/pass33/`. Two seeds, control 44 (`results/draft/r3/`): Missile 39, Radar 39, Rocket 42, Sonic 42, Cryo 43, Lens 44, Prism 44, Shock Trap 44, Flamethrower 46, Fog 46, Plasma 46, Laser 48. **Passes.** The Tesla is the one to watch at stage 1b.

**Ground-hold check** (Expert 0.36, 95% reader, full trap power; `results/gh/gh_draft.txt`).
- **The 15 walls the rule describes all lose 10 of 10:** every road trap at its limit with four Arc Lances, Teslas, Prisms, Flamethrowers or Rockets, or two Chronos, with and without a Lens, shooters bought first. Biggest trap share 17% (limit 35). Plan A 8 of 8 with its top tower at 34% (limit 60).
- **One mixed plan fails the spirit of the check, and it is open.** Two Chronos (Decay Field), two Arc Lances, a Lens and all six road traps, bunched beside the last road, win Expert 9 of 10 at 0.36 with half the Anchor. After a short search for better spots it also wins 9 of 10 at 0.38, 7 of 10 at 0.40 and 0 of 10 at 0.42. Eleven pieces, the whole budget.
  - **The traps are not the cause.** At half trap power it wins as often. Without any trap it loses 10 of 10, because nothing else there hurts a Storm Mech.
  - **The two Chronos are.** They deal half of that plan's damage. The same eleven pieces on the built Vault Gate lose 10 of 10 at its final Expert, so it is this level's slow heavy creatures and its tight last road.
  - **What already helped:** raising the fliers from 17% to 34% and adding Hornet Drones to the Final Wave took it from 10 of 10 with a full Anchor at 0.42 to 0 of 10 there.
  - **Claude's call: left open for stage 1b.** Health on a sketch is a draft, and the painted map moves these numbers every time. On the real map the check runs again with this plan in the list. If it still wins more than 3 of 10, the fixes in order: more Hornet Drones in Waves 5 and 6, then a slower Decay Field on this level only, then Expert health.

**Test Plans** (`tp_one.mts`, 8 rolls each).
- Easy 0.22: every fixed plan wins 6 to 8 of 8; random plans 31 of 40.
- Normal 0.26: Kill box, Golem trap, Gravity cluster, Last stand, Intel cards and One of each win 8 of 8, Frost ambush 7, Two lines 4. Rail sniper, Air heavy, Ground heavy, Counter plan and Build only lose every roll; random plans 5 of 40.
- Hard 0.30: only Kill box wins (6 of 8). Expert: none.
- A Rail sniper should lose here (stone giants and shielded golems). The alarms list was not produced this session (`tp.mts` wrote an empty file; stage 1b runs it again).

## 9. The smart plans

- **Plan A** (`smart/A_draft.json`; the robot's best Expert plan on seed 202, then improved with `planopt.mts`): before Wave 1 a Prism, two Arc Lances, a Tesla, a Chrono (Decay Field) and a Poison Fog; a Rift Crystal Launcher in Wave 3; an Ember Cannon, a Flak Cannon and a Harpoon in Wave 5; a second Chrono and a Plasma Cannon in Wave 7. Twelve pieces. Damage: Chrono 34%, Fog 20%, Arc Lance 19%, Prism 11%, Tesla 9%.
- **Plan C** (`smart/C_draft.json`, no Arc Lance): Plasma, two Teslas, a Chrono and a Flamethrower first; a Fog and a Sonic Cannon in Wave 2; a second Chrono in Wave 4; a Rocket, Cryo, Mortar and more Flamethrowers late. Fifteen pieces. It shows the level can be won without the new tower.
- **Plan B** (`smart/B_draft.json`, careless): the Vault Gate careless plan on legal ground. Two Teslas, an Ember Cannon, a Flamethrower and Missile Silos, a Golem by the Anchor, an Archer, a Rail, few upgrades, no Lens, no Arc Lance, no Chrono. Wins Easy with a full Anchor. Loses Normal 6 of 8 to the wisps.
- Mr. Scott's own winning plan becomes the saved best plan after stage 8, as always.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 34)

**Locks (4):** -er and -est; -ly; -ful and -less; -ness and -ment. Change y to i is taught on a rule card and has no lock; it shows up inside the other locks (happier, easily, emptiness). Doubling and drop e carry on from Vault Gate (bigger, safer).

**The pool** (`docs/word-plan.json`, written by `tools/power-plan/step9w7l2/mkpool.py`; `wordcheck_w7l2.py` 0 flags; `check_decodable.py --plan` passes). 64 real words, 16 for each lock, and 12 made-up words (share 0.15).

- **-er and -est (16):** faster strongest harder bigger biggest deeper longest safer darker happier easiest teacher leader defender explorer invader
- **-ly (16):** quickly clearly nearly sadly deeply safely happily easily slowly lately suddenly completely exactly directly instantly perfectly
- **-ful and -less (16):** careful helpful hopeful useful thankful painful endless helpless careless fearless harmless powerful respectful successful powerless regardless
- **-ness and -ment (16):** darkness kindness sickness weakness sadness happiness payment shipment statement treatment agreement punishment settlement amendment development emptiness
- **Made-up words (12, tap only):** zumpest flimper cluggest, shogly zockly craimly, vumpful snoadless blapful, chibness ploonment spoitment (three swapped Dec 23, S-392). Every base is a Vault Gate made-up base whose clip already works (the S-378 lesson).
- **Middle school words: 21 of 64, one third** (DESIGN section 33): defender explorer invader, suddenly completely exactly directly instantly perfectly, powerful respectful successful powerless regardless, statement agreement punishment settlement amendment development emptiness.
- **Left the Dec 6 draft** to make room: fastest, stronger, farmer, speaker, mainly, slightly, badly, freely, openly, firmly, faithful, homeless, restless, goodness and a few more. effortless failed the checker; regardless took its place. The stars on treatment and amendment in the old draft were Spanish cognate marks, and both words pass.

**Decisions**
1. **-er has two jobs in one lock:** "more" (faster) and "one who does it" (teacher, defender). Same spelling, same sound; the rule card says both.
2. **One ending for each pool word.** No words like carefully in the pool. The checker can read them on cards; none are used yet.
3. **Tiles are word parts**, as on Vault Gate: base, then ending (dark | ness). The changed i sits with the base (happi | ness) and that tile plays "happy". A doubled letter sits with the base (bigg | er); a dropped e is gone (saf | er).
4. **Tap choices keep the base and change the ending.** Choice 1 is the same base with another ending, a real word where there is one. Choice 2 is the base alone, a rule misread, or -ly read as "lie". Choices are heard, so each must sound different: a spelling slip like "happyly" cannot be a choice.

   | Word | Choice 1 | Choice 2 |
   |---|---|---|
   | darkness | darkest | dark |
   | faster | fastest | fast |
   | safer | safest | "saffer" |
   | happily | happiness | "happy-lie" |
   | quickly | quicker | "quick-lie" |
   | careful | careless | care |
   | defender | defended | defend |

5. **The mic:** a base-only read (dark for darkness) opens the two-choice Sound check and never counts as a miss by itself, as on Vault Gate. For stage 2: accept both weak vowels in -est, -less, -ness and -ment, accept "full" for -ful, and send a dropped final t in -est to the Sound check when the Spanish voice fit is on. **As built (Dec 23):** a soft or dropped last t passes for everyone, and "fastest" for faster opens the Sound check (DESIGN.md section 34).
6. **Spanish supports** carry on; each rule card gets a one-line Spanish note.

**Rule cards (draft text, checked at stage 2)**
- **-er and -est:** "Add -er for more, -est for most: fast, faster, fastest. -er can also name one who does it: teach, teacher." Spanish note: más rápido, el más rápido.
- **-ly:** "The ending -ly tells how. It adds a beat: quick, quickly." Spanish note: -mente.
- **-ful and -less:** "-ful means full of, -less means with none: careful, careless. Each adds a beat." Spanish note: -oso, sin.
- **-ness and -ment:** "They turn a word into a thing you can name: dark, darkness; pay, payment." Spanish note: -dad or -eza, -miento.
- **Change y to i:** "If the base ends in a consonant and y, change the y to i, then add the ending: happy, happier, happily, happiness." Spanish note: feliz, felices also changes a letter.

**Cards a student reads** ([docs/W7-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L2-ORDERS.md); `check_passages.py` 0 flags, 231 distinct words; order tool `tools/battle-orders/w7l2_orders.py`, 48 orders ok)
- 48 battle orders, 5 a battle. They now compare (slower, fastest), tell how (quickly, safely) and use the longer words (useless, darkness).
- 6 scout reports, cause and effect, four kinds of question, Hide for bonus (the World 7 rules). They follow the draft waves above and say "a rune golem or two", so they are true on Easy.
- **Names on the cards:** "the lance", "the rune golem" or "the golem", "the rune shell", "the wisp", "the rune stones", "the vault", "the west door", "the north door", "the crossing", "a ring of light", "the camp". The checker cannot read hall, pillar, shield, armor, glyph, breaker, straight or quarter with the patterns taught so far, so no card uses them. The level's title, Rune Hall, is a name on the map screen, as every level title is.
- Intel and tower cards (no audio in World 7; the teacher read-aloud setting still works):
  - Rune Golem: "A slow, strong golem with a glowing shell of runes. While the shell is up, most hits do little harm. A zap cracks the shell for a moment. Then it grows back, so zap it again."
  - Glyph Wisp: "A little, pale wisp, and the fastest beast in the vault. It is hidden in the darkness. You can not hit it until it is inside a ring of light."
  - Arc Lance: "It shoots a bolt of sparks far down the road. The bolt is a zap, so it cracks a rune shell. It hits one beast at a time, so aim it at the strongest beast."
  - Arc Spear: "The bolt goes through up to four beasts in a line." Breaker Lance: "A much harder bolt. It strips the metal coat from a beast, too."
- `check_passages.py` learned -ful, -less, -ness, -ment and y to i (it already read -er, -est and -ly as endings to wait for). From W7-L2 it also accepts a taught ending on a heart word (doors) and on a made name (golems, wisps). Five older order files give the same counts as before, 0 flags.
- **Clips (estimate, from both sound manifests):** 63 pool words, 12 made-up words, 13 base words (agree amend develop direct easy exact invade power punish regard respect success sudden), 4 ending sounds (est, ful, less, ness; er, ly and ment exist as syllable clips and need a listen), about 43 card words, and about 90 tap choices still to write. Near 225 in all. Stage 2 counts exactly and writes the audio prompts.
- No Rift Seal on this level (the passage belongs to the World 7 boss).

## 11. Art

[docs/ART-LIST-W7.md, Level 2](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md): W7-L2-A the map (first, then sync so Claude can trace it), W7-L2-B Arc Lance, W7-L2-C Rune Golem, W7-L2-D Glyph Wisp. Effects are drawn by code: the bolt, the ring of runes round a golem that fades when a zap breaks it, the faint wisp. No flash, no blink.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch. The open ground-hold item (section 8) waits for the real map.
- The Test Plans alarms list arrived after this brief was written: only "no Intel entry" for the two new creatures, which stage 2 adds.
- The crossing has never been drawn by the game (stage 2).
- Tap choices are designed (the rule and seven sample rows) but not all written.

## 13. Questions for Mr. Scott

1. **The crossing.** Two doors, one in the west wall and one in the north wall, and the two roads walk across each other once before they join. Good for this map, or would you keep the roads apart?
2. **The rune shield.** While a golem's shield is up, every hit that is not a zap does a third of its harm. A zap (Tesla, Shock Trap or the new Arc Lance) breaks the shield for 4 seconds, then it grows back. Fair, or should light still pass the shield as it does on a Riot Mech?
3. **Expert sends 10% more creatures here too**, the way you set Vault Gate with your dials. Keep that for the rest of World 7, or only where you ask for it?
4. **Rune stones.** Seven tall carved pillars where no tower can stand, two of them on the best ground. Fine, or fewer?

**Answers (Mr. Scott, Dec 22):** 1. The crossing map is good. 2. Only a zap breaks the rune shield; light is cut too. 3. Claude's call: every World 7 Expert starts with 10% more creatures, and Mr. Scott turns a level up with his dials after he plays it if it feels easy. 4. Claude's call: seven rune stones stay in the painting request; stage 1b may add or remove stones if the numbers on the real map ask for it.
