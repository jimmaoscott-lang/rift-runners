# W7-L3 Gilded Crypt: level brief (stage 1)

Written December 23, 2026 (Claude, Opus). Studio e17936f, read only (lint and build pass; no browser test, no game code changed since Test 173). All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w7l3/` (README there).

Gilded Crypt is the third level of World 7, The Sunken Vault. Its words grow at the front: un-, re-, pre-, dis- and mis-.

## Where the level stands

| | |
|---|---|
| Level | W7-L3 Gilded Crypt, World 7: The Sunken Vault |
| Reading lesson | The prefixes un-, re-, pre-, dis- and mis- |
| Map | Own map, sketch below. **Three doors, two joins, one last road.** The first level with three rifts |
| New tower | Gamma Ray (the radiation beam, Mr. Scott's Dec 12 idea; it takes the Nanite Hive's place) |
| New creatures | Gilded Beetle (a thick coat of gold), Crystal Spider (light does nothing; splits into three) |
| Waves | 7, creatures dealt round the west, north and east doors in turn |
| Start | 760 crystals |
| Health (set on the painted map, section 1b) | Easy 0.14 with half the creatures, Normal 0.28, Hard 0.30, Expert 0.38 with 10% more creatures |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal here (it still slows by half). Full road trap power |
| Open for stage 1b | Nothing. The compact plan is settled (section 1b) |

## 1. The map (sketch)

Picture: [docs/W7-L3-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-map-sketch.png) (grey = stone floor for towers, dark grey = the north wall, gold squares = gold statues, dark teal = sunken floor, tan = road). Data: `tools/power-plan/step9w7l3/map.json`.

- **Three doors, each with a rift inside:** the west door in the left wall at (0.03, 0.30), the north door in the top wall at (0.48, 0.07), the east door in the right wall at (0.97, 0.30).
- **West road:** east to (0.16, 0.30), north to (0.16, 0.16), east to (0.32, 0.16), south to (0.32, 0.44), west to (0.20, 0.44), south to (0.20, 0.60), east to the first join.
- **North road:** south to (0.48, 0.32), east to (0.60, 0.32), south to (0.60, 0.46), west to (0.44, 0.46), south to the first join.
- **The first join** at (0.44, 0.60). One road goes on south to (0.44, 0.74) and east to the second join.
- **East road:** west to (0.84, 0.30), north to (0.84, 0.16), west to (0.70, 0.16), south to (0.70, 0.46), east to (0.80, 0.46), south to (0.80, 0.60), west to (0.64, 0.60), south to the second join.
- **The second join** at (0.64, 0.74). One last road runs east to (0.84, 0.74), south to (0.84, 0.88) and west to the **Rift Anchor** at (0.62, 0.88).
- **No road crosses another.** Rune Hall had the crossing; this map's idea is the two joins.
- **Five gold statues.** No tower can stand on one. Message when tapped: "No tower can stand on a gold statue". None sits on the strongest ground: a statue there dropped the coverage score to 0.82, under the band.
- **Sunken floor** fills the corner under the Rift Locks bar ("No tower can stand on the sunken floor", the Vault Gate message).
- **Coverage score 0.93** (band 0.9 to 1.1). Roads 2,567 px (west), 1,977 px (north) and 2,112 px (east). Longest straight 0.21, 0.27 and 0.14 of a road. About 1,200 tower spots on the sketch grid. The strongest ground is around (0.74, 0.80), inside the bend of the last road.
- **This level's map idea:** three roads are too many to guard one by one. The west and north roads meet in the middle; the east road stays apart until just before the camp. A student chooses: hold the last road, where every creature passes, or reach forward to the first join and leave the east road for later.
- **Each creature takes one road.** Groups are dealt round the doors in turn. Wave 1 uses the west and north doors only, as on Rune Hall. **The east door opens at the end of Wave 2**, when three Crystal Spiders come through it alone.
- The Anchor sits at 0.88 of the height, as on Rune Hall, so the S-393 Anchor badge fix carries over. Stage 2 checks it again at 1366 x 650.
- Tries: six hand sketches (`m1.json`). Four with two joins scored 0.91 to 0.94 before the last small moves; one where all three roads meet in a single hall scored 0.83 (too little cover); one with a long straight north road scored 1.13 (too much). The chosen one is sketch A.
- **For stage 2 to confirm:** the game and the Lab send a group down two roads with the word "both". A third road needs each group written as three groups, one a road (the Lab's draft waves are written that way and run). Stage 2 checks that the game draws three rifts and three roads, and that the scout cards and the wave bar read right.

## 1b. Stage 1b: the traced map (Dec 23, Claude, Opus)

Mr. Scott painted the map and synced it (Studio 88eb4c1, art only: one picture, 1400 x 782, 168 KB). Lint and build pass. The three sprites are not banked yet; they are needed only for the World sitting.

- **The painting follows the sketch; no redo.** Every road corner is within 0.01 of its sketched place except one: the last road bends at 0.78 of the width (sketch 0.84), so the last road is a little shorter. Roads 2,220 px (west), 1,692 px (north) and 1,781 px (east) by the Lab. Coverage score **0.96** (sketch 0.93; band 0.9 to 1.1). The strongest ground is around (0.69, 0.69), just east of the second join.
- **957 tower spots, all on open floor** (picture: [docs/W7-L3-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-map-traced.jpg), drawn on a slightly shifted grid). The Lab's own rule and the trace agree on every spot.
- **No tower:** the sunken floor (water, dark hole and loose slabs), the five gold statues, the wall, the three doors, six torches, the crates, the lighthouse and three big loose rocks at the edges. Cracks, moss, gold trim and chains are floor.
- **Small differences, all kept:** the broken edge of the sunken floor climbs to 0.67 of the height, the statues are drawn taller, and the west statue stands a little further in.
- **For stage 2 to look at:** the lighthouse lantern stands in front of the road between the two joins, so creatures walk across it; the west and east swirls sit below the spot where their roads leave the doors.

### The compact Expert plan is settled

On the painted map the compact plan (two Chronos, two Arc Lances or two Gamma Rays, a Lens, every trap) was stronger than on the sketch: 39 of 40 at Expert 0.38, and still 33 of 40 at 0.46. The fixes ran in the order section 8 gives.

1. **More Hornet Drones: tried and dropped.** Three wave mixes moved the compact plan and plan C down together (`results/traced/tries/`). They cannot tell the two apart.
2. **The Chrono Tower does 0.4 of its normal harm on this level only. This is the fix.** The two Chronos dealt about half of the compact plan's damage. The tower still slows everything in its ring by half, which is its job, and its card already says "It does little harm". It works on Vault Gate and Rune Hall exactly as before.
3. **Expert health stays 0.38.** Not needed.

40 fresh rolls each, Expert 0.38, 95% reader:

| Wins of 40 | Harm 1 | 0.5 | 0.45 | **0.4** |
|---|---|---|---|---|
| Compact plan, two Arc Lances | 39 | 0 (20 rolls) | | **0** |
| Compact plan, two Gamma Rays | 39 | 0 (20 rolls) | | **0** |
| Best searched version of it | | 24 | 9 | **0** |
| Plan C as it stood (no Gamma Ray) | 37 | 36 | | **34** |

### Health on the real map

Raw results: `tools/power-plan/step9w7l3/results/traced/`.

| | Easy 0.14 | Normal 0.28 | Hard 0.30 | Expert 0.38, 10% more |
|---|---|---|---|---|
| Plan A (one Gamma Ray) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | **8 / 8, Anchor 16.9; 40 fresh rolls: 39** |
| Plan C (no Gamma Ray) | | | 8 / 8, Anchor 18.9 | 8 / 8, Anchor 17.5; 40 fresh rolls: 38 |
| Plan D (no Plasma; Teslas) | | | | 8 / 8, Anchor 17.9; 40 fresh rolls: 40 |
| Plan E (no Arc Lance) | | | | 8 / 8, Anchor 13.6; 40 fresh rolls: 35 |
| Careless plan B | 8 / 8, Anchor 20 | 2 / 8 (wisps and hornets) | 0 / 8 | |
| Robot: winning plans | 82% (4 seeds) | 61% (4 seeds) | 46% (4 seeds) | 0 to 1% (2 seeds) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | set by the smart plans |

- **Hard comes down from 0.32 to 0.30.** At 0.32 the robot wins 41%, right on the edge of its band; at 0.30 it wins 46%.
- **Easy is 3 points under its band,** and the brief already found that health does not move it. Left as is.
- **Expert is above the robot,** as on Rune Hall. Four plans that differ in their main tower win 35 to 40 of 40, so Expert has more than one answer. All four hold the same ground, around the last road, with 26 to 30 pieces and tight timing. Mr. Scott's play decides how it feels. The tested step up is 0.42 (plan A wins 33 of 40, plan C 21).

**Ground-hold check: passes.** 27 walls (the brief's walls, the compact plans, their searched versions, and versions with Time Lock, Teslas, Plasma or Missile Silos): all lose 10 of 10. Top trap share 22% (limit 35). Plan A 8 of 8, top tower 31% (limit 60).

**Rule 3** (Hard): **passes with room.** At 0.32, control 41%: Prism 37 (**4 under, the worst**; limit 15), Sonic 37, Radar 38, Tesla 38, Chrono 39, Plasma 39, Gamma Ray 39, Arc Lance 40; no other tower is under the control. Chrono, Gamma Ray and Arc Lance on four seeds, the rest on two. At the final 0.30, four seeds, control 46%: Gamma Ray 43 (3 under), Chrono 45, Prism 45.

**Test Plans** (8 rolls each). Easy: ten of the twelve fixed plans win 8 of 8, random plans 35 of 40. Normal: Gravity cluster, Last stand and Intel cards win 8 of 8, One of each 7, Air heavy 3; the rest lose; random plans 1 of 40. Hard 0.30: Last stand 7 of 8, Gravity cluster 2; the rest lose. Expert: none.

- **Two plans now lose Easy: Kill box (2 of 8) and Golem trap (0 of 8).** The Chrono change is not the cause; they lose the same way without it. The Lab picks the busiest spot for them, and on the painted map that is the first join. **The east road never passes the first join,** so its creatures walk to the camp. This is the map's idea working, and a student who guards only the middle will learn it on Easy too. The east door opens by itself at the end of Wave 2, and the Wave 2 scout report names it.
- **Normal stays 0.28.** Section 8 asked whether it should come down to 0.24. The plans that lose at 0.28 also lose at 0.20: hidden wisps, fliers and the open east road beat them, and health does not change that. If Mr. Scott finds Normal too hard, fewer wisps is the fix to try first.

**The waves are the draft waves, unchanged** (`waves_traced.json`), so the scout reports in `docs/W7-L3-ORDERS.md` still hold.

**For stage 2 (Chrono harm):** the game and the Lab read a level's road trap power through `trapPowerFor` for road traps only. Both must read it for the Chrono Tower's ring as well (`trapPower: { chrono: 0.4 }`). Older levels set no value, so nothing changes there; the older-level Lab check proves it.

**Not tested:** nothing is built, so no browser, audio, mic or Chromebook check. The Test Plans alarms list was not run.

## 1c. Stage 2: the prewrite (Dec 23, Claude, Opus)

Everything below was built and tested on a scratch copy of Studio ea4c66b. Code: `studio-code/S-395` to `S-404`. Prompts: [STUDIO-PROMPTS-ARCHIVE.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md) (S-404 is still in [STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)).

- **Words:** 64 real words, 12 made-up words, two tap choices each, four locks, five rule cards. 140 clips to record: 64 words, 12 made-up words, 9 word parts, 32 choices and base words, 23 card words. Five rule lines.
- **The mic, in two steps.** S-395 checks a prefix word part by part, so a base alone is not a pass. S-404 adds the Sound check for a base alone and makes another prefix a miss. S-404 waits for the robot voice test (about Jan 1), and [the test is ready to run](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/robot-voice-test/w7l3/README.md). The 1,551 saved mic lines give the same answer with both.
- **The built level plays like stage 1b:**

| Built level | Easy 0.14 | Normal 0.28 | Hard 0.30 | Expert 0.38 |
|---|---|---|---|---|
| Plan A | 8 / 8 | 8 / 8 | 8 / 8 | 38 of 40 |
| Plans C, D, E | | | C 8 / 8 | 35, 40, 35 of 40 |
| Careless plan B | 8 / 8 | 2 / 8 | 0 / 8 | |
| Robot: winning plans | 84% (2 seeds) | 64% (2 seeds) | 46% (2 seeds) | 3% (6 seeds) |

- **Ground-hold:** all 27 walls lose. **Rule 3** (Hard 0.30, two seeds, control 45.5%): Sonic 38.5 (**7 under, the worst**; limit 15), Chrono 39, Gamma Ray 39.5, Radar 40, Tesla 44, Prism and Arc Lance 44.5; Plasma, Missile and Orbital at or near the control.
- **Test Plans** match stage 1b, and no Intel card is missing. One alarm: "required tower: Tesla Spire on Hard". It comes from the fixed plans only. Plan A holds no Tesla and wins Hard 8 of 8, and Rule 3 without the Tesla is 1.5 under, so nothing changes.
- **Older levels:** golden plans of eight levels (Titan Forge to Rune Hall), 0 moved.
- **Three rifts work in the game.** Groups walk the east road, and all three roads end at the Anchor. Creatures cross in front of the lantern's road cleanly.
- **Found and fixed on the way:** the Wave 4 scout report said "a gold beetle or two" while Normal and up send three (now "one or more gold beetles"); the glow set off the white hit flash several times a second (now never); the Rift Anchor badge was under the Rift Locks bar in short windows (now beside the lamp post, clear at 1366 x 650 and 1093 x 500).
- **Browser play:** words 23 of 23, world 35 of 35, at 1366 x 768 and 1093 x 614. With S-404 on top: 24 of 24.
- **Not tested:** a real mic, audio by ear, a Chromebook, the real speech checker on these words.

## 2. Openings

- Start 760 crystals buys about four towers before Wave 1 (the Gamma Ray costs 180).
- Wave 1 ends with one Gilded Beetle alone from the west door. A first buy with nothing that passes its coat barely scratches it, and the student sees why on the first scout card and on the Intel card.
- Wave 2 ends with three Crystal Spiders alone from the east door. A plan built on light (Laser Turret, Prism Tower, Orbital Laser) does nothing to them, and each one leaves a small swarm behind.

## 3. The Gamma Ray

| | Cost | Reach | Hit | Glow | Shots a second | Special |
|---|---|---|---|---|---|---|
| Level 1 | 180 | 8.0 | 16 | 14 a second for 5 seconds | 1.0 | 86 in all on each creature it marks |
| Level 2 | +120 | 8.0 | 23 | 20 a second for 5 seconds | 1.0 | 123 in all |
| Level 3 | +180 | 8.0 | 32 | 28 a second for 5 seconds | 1.0 | 172 in all |
| Gamma Burst | 250 | 8.5 | 32 | 28 a second for 5 seconds | 1.0 | The hit spreads 2.5 wide, and every creature in it glows. **Locked on this level** (opens at W8-L1, in place of the plan's Nanite Cloud) |
| Core Ray | 250 | 8.5 | 52 | 42 a second for 6 seconds | 1.0 | One creature, 304 in all (in place of the plan's Devourer Hive) |

- **The job:** damage that keeps working. A creature the ray hits glows, and the glow goes on hurting it wherever it walks, long after it has left the tower's reach. The Lab now counts that damage (`patch_rad.py`).
- **No armor stops it.** The hit and the glow both pass a metal coat in full. It strips no armor, so it does not open a beetle for other towers.
- **One glow at a time.** A second ray on the same creature does not stack a second glow; it only keeps the strongest one going. The ray aims first at a creature that is not glowing, so it marks one creature after another. Two rays side by side are partly wasted, which is the reason to spread them.
- **Changed from the plan: it hits fliers too.** The Nanite Hive was planned ground only. Built that way the ray was a weak buy: the robot's plans without it won more often than plans with it (48% against 42% on Hard), and the best plans the Lab could find left it out or bought one late. Hitting ground and air, plans with and without it win equally often and it deals about a fifth of the damage in the plans that hold it.
- **Changed from the plan: no splash at Levels 1 to 3.** The glow is the tower's reach across a crowd. Splash is the Gamma Burst reward.
- **The robot had to learn it.** The robot rates a tower from its hit and its rate, so it never bought the ray (0 of 200 plans). The Lab patch teaches it to count the glow. Stage 2 prewrites that for the real Lab.
- Card name for students: "the ray"; the lasting damage is "the glow".

## 4. The creatures

| | Health | Speed | Anchor damage | Notes |
|---|---|---|---|---|
| **Gilded Beetle** | 560 | 0.9 (slow) | 4 | Drawn 1.2 times normal. Armor 0.65, the most the game allows: most hits do about a third of their harm. Card name: "the gold beetle" or "the beetle"; its armor is "the coat of gold". |
| **Crystal Spider** | 260 | 1.6 (fast) | 2 | Drawn 1.2 times normal. Light does nothing to it (Laser Turret, Prism Tower, Orbital Laser), as with the Mirror Crab. When beaten it splits into 3 Tomb Swarm (80 health each). Card name: "the glass spider" or "the spider". |

- Numbers are the locked Power Plan's, unchanged.
- Carried over: Vault Guardian, Tomb Swarm, Rune Golem and Glyph Wisp from World 7; Jet Trooper and Hornet Drone from World 6. Six old faces and two new ones. No Storm Mech or Hover Bot this time.
- **What passes the coat of gold:** the Gamma Ray, the Acid Sprayer, Poison Fog and the Tesla's Overcharge Beam. What strips it for a few seconds: acid, fog and the Breaker Lance. So the beetle has more than one answer, and the ray is the plain one.
- **What a spider asks for:** anything but light, and something for the swarm that spills out (a blast, a Chrono ring, a second ray shot).
- The Tomb Swarm is in the waves by itself too, so its Intel card is already there when the first spider splits.

## 5. The waves (draft)

`tools/power-plan/step9w7l3/waves_draft.json`. Total creature health 96,342 at health 1, counting the swarms inside the spiders. By health: spiders 32%, fliers 24%, beetles 21%, stone giants 7%, rune golems 6%, wisps 5%, loose swarm 4%. Easy runs the same waves at half the counts (lone scouts unchanged). Expert sends 10% more creatures (Mr. Scott's World 7 rule, Dec 22).

| Wave | Creatures |
|---|---|
| 1 | 8 Tomb Swarm, 5 Jet Troopers (west and north doors), then 1 Gilded Beetle alone from the west door |
| 2 | 1 Vault Guardian, 5 Hornet Drones, 3 Glyph Wisps (west and north doors), then 3 Crystal Spiders alone from the east door |
| 3 | 2 Gilded Beetles, 3 Crystal Spiders, 1 Rune Golem, 6 Jet Troopers |
| 4 | 5 Crystal Spiders, 3 Gilded Beetles, 1 Vault Guardian, 7 Hornet Drones, 4 Glyph Wisps |
| 5 | 3 Gilded Beetles, 10 Tomb Swarm, 5 Crystal Spiders, 1 Rune Golem, 8 Jet Troopers |
| 6 | 7 Crystal Spiders, 4 Gilded Beetles, 5 Glyph Wisps, 1 Vault Guardian, 11 Hornet Drones |
| 7 | 5 Gilded Beetles, 8 Crystal Spiders, 2 Rune Golems, 8 Jet Troopers, 7 Hornet Drones, 5 Glyph Wisps, 10 Tomb Swarm, 2 Vault Guardians |

- **Changed from the plan: 40% lighter, and fliers added.** The locked plan's seven waves, as written, carry 159,648 health with the swarms inside the spiders and no flier at all. On three roads that was a wall: the robot won Hard 0% at 0.30 and Easy 65%. The draft carries about what Rune Hall does (95,745). A quarter of it flies, the Rune Hall lesson: slow heavy creatures alone let a small bunched plan hold the last road.
- A heavier Hornet Drone mix (`waves_v4.json`, 29% fliers, nearly all hornets) was tried against the compact plan in section 8. It was too much: robot Hard fell from 46% to 25%, and the Lab found no plan with a ray that won Expert at 0.40.

## 6. Rules that are new

1. **Three doors.** Nothing new for a student to learn beyond what they see. The third door opens alone, at the end of Wave 2.
2. **The glow (`glowDps`, `glowSec`).** Section 3. The glow shows on the creature as a soft, steady outline; it never blinks.
3. **Gold statues.** A no-build shape with its own message.

The beetle's armor and the spider's two rules (light does nothing; splits) already exist in the game for other creatures.

## 7. Health (draft, on the sketch)

Robot sweeps, 2 seeds (`results/c6`, `c7`, `draft/c`; Hard also 4 seeds in `draft/r3`, `r3b`). "Winning plans" is the share of the robot's plans that win.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.14, half the creatures** | **0.28** | **0.32** | **0.38, 10% more creatures** |
| Robot: winning plans | 82% (0.18: 79) | 66% (0.24: 70) | 46%, 44% on 4 seeds (0.36: 38) | 5% (0.36: 7, 0.42: 0) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | set by the smart plans |
| Smart plan A (with the ray) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 7 / 8, Anchor 17 | 7 / 8, Anchor 12; **40 fresh rolls: 32** |
| Plan C (no ray) | | | 8 / 8, Anchor 19 | 8 / 8, Anchor 16; **40 fresh rolls: 38** |
| Careless plan B | 8 / 8, Anchor 20 | 1 / 8 (wisps and hornets) | | |

- **Expert 0.38** is where two different full plans win 32 and 38 of 40. At 0.40 they win 27 and 35; at 0.36, 34 and 39.
- **Easy is 3 points under its band, and health does not move it** (81% at 0.10, 79% at 0.18). The Test Plans say Easy is fine: every fixed plan wins 8 of 8 and random plans win 37 of 40. Left as is; stage 1b measures again.
- **Normal 0.28 and Hard 0.32** are in band for the robot. See the Test Plans note in section 8: simple fixed plans find Normal harder than the robot does. The tested step down is Normal 0.24 (robot 70%).

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3** (Hard 0.32). Control 44% on four seeds. Without the Chrono Tower 35 (**9 under, the worst; limit 15**), without the Gamma Ray 41 (3 under), without the Arc Lance 45. Two seeds, control 46: Plasma 39, Radar 40, Sonic 41, Missile 43, Cryo 44, Tesla 44, Rocket 45, Fog 46, Prism 46, Laser 47, Flamethrower 48, Lens 48. The robot never builds a Shock Trap here, so that row equals the control and proves nothing. **Passes.**

**Ground-hold check** (Expert 0.38, 95% reader, full trap power; `results/gh/gh_draft.txt`).
- **The 14 walls the rule describes all lose 10 of 10:** every road trap at its limit with four Gamma Rays, Arc Lances, Teslas, Prisms, Flamethrowers or Rockets, or two Chronos, with and without a Lens, shooters bought first. Biggest trap share 17% (limit 35).
- **Plan A's top tower deals 18% of its damage** (limit 60), but it wins 7 of 8 on the report seeds, one short of the 8 the check asks for.
- **The compact plan from Rune Hall fails the spirit of the check here too, and it is open.** Two Chronos (Decay Field), two Arc Lances or two Gamma Rays, a Lens and all six road traps, bunched inside the bend of the last road:

| Wins | Expert 0.38 | 0.42 | 0.46 | 0.50 |
|---|---|---|---|---|
| Two Chronos, two Arc Lances | 10 of 10, Anchor 19 | 17 of 20 | 9 of 20 | 3 of 20 |
| Two Chronos, two Gamma Rays | 9 of 10, Anchor 16 | 15 of 20 | 6 of 20 | 0 of 20 |
| Plan A / Plan C (40 rolls) | 32 / 38 | (0.40: 27 / 35) | | |

  - The traps are not the cause (top trap share 9 to 12%). The two Chronos deal about half of that plan's damage, as on Rune Hall.
  - It is a better plan than the two the Lab's search found, so health alone cannot sort it out: any health that stops it stops the full plans first.
  - More Hornet Drones (they jam a tower for 2 seconds) cut it to 13 and 10 of 20 at 0.38, but cost every other plan more (section 5).
  - **Claude's call: left open for stage 1b**, as it was on Rune Hall, where the painted map moved these numbers and two small wave changes settled it. On the real map the check runs again with this plan and searched versions of it in the list. The fixes, in order: a middle amount of Hornet Drones in Waves 4 to 6 (between the draft and `waves_v4`), then a slower Decay Field on this level only, then Expert health. A shorter last road in the painting would help too; Mr. Scott's map decides.

**Test Plans** (`tp_one.mts`, 8 rolls each; `results/draft/tp/`).
- Easy 0.14: every fixed plan wins 8 of 8 (Build only loses, as it should); random plans 37 of 40.
- Normal 0.28: Gravity cluster, Last stand and Intel cards win 8 of 8, One of each 7. Kill box, Frost ambush, Rail sniper, Two lines, Ground heavy and Counter plan lose every roll; random plans 1 of 40.
- Hard 0.32: Gravity cluster and Last stand win 4 of 8; the rest lose. Expert: none.
- **This disagrees with the robot on Normal** (its own plans win 66%). On Rune Hall the Kill box won Normal 8 of 8. Three doors and hidden wisps punish a plan set in one spot with no Lens or Radar. Stage 1b looks at which is right for a real student; if the fixed plans are, Normal comes down to 0.24 or the wisps thin out.
- The alarms list was not run (it needs all four difficulties in one run, over six minutes). It will hold "no Intel entry" for the two new creatures until stage 2.

## 9. The smart plans

- **Plan A** (`smart/A_draft.json`; the robot's best Expert plan, improved with `planopt.mts`, must hold a Gamma Ray): before Wave 1 a Prism, an Arc Lance, a Chrono and a Gamma Ray; a Mortar and a Poison Fog in Wave 3; a Harpoon in Wave 6; a Cryo, a second Mortar and a Lens in Wave 7. Ten pieces. Damage on Expert: Arc Lance 18%, Prism 15%, Gamma Ray 15%, Mortar 13%, Fog 12%, Chrono 11%, Harpoon 10%.
- **Plan C** (`smart/C_draft.json`, no Gamma Ray): Plasma, an Arc Lance, a Missile Silo, a Chrono, a Lens and a Sonic Cannon first; Flamethrower and Fog in Wave 3; then a spread of late towers. 22 pieces. It shows the level can be won without the new tower.
- **Plan B** (`smart/B_draft.json`, careless): the Rune Hall careless plan on this map's ground. Teslas, an Ember Cannon, Flamethrowers, Missile Silos, a Laser and a Prism (both useless on a spider), a Golem by the last road, an Archer, a Rail, few upgrades, no Lens, no ray, no Chrono. Wins Easy with a full Anchor. Loses Normal 7 of 8.
- Plan A is weaker than the compact plan in section 8. Stage 1b finds a plan A that wins 8 of 8 on the real map; the compact plan may turn out to be it.
- Mr. Scott's own winning plan becomes the saved best plan after stage 8, as always.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 35)

**Locks (4):** un-; re-; pre-; dis- and mis-.

**The pool** (`docs/word-plan.json`, written by `tools/power-plan/step9w7l3/mkpool.py`; `wordcheck_w7l3.py` 0 flags; `check_decodable.py --plan` passes). 64 real words, 16 for each lock, and 12 made-up words (share 0.15).

- **un- (16):** unlock unfair unsafe unclear unseen unpack unfold unhappy uncommon unexpected unfinished unprotected unlimited unstable unbroken uneven
- **re- (16):** restart refill rewrite replay reuse repay return rejoin replace recharge reconnect reconsider reconstruct reinvent reappear restore
- **pre- (16):** preset prepaid preteen precook predate prepay predawn presale prewar preseason prefix prevent prepare prejudge prehistoric prepayment
- **dis- and mis- (16):** dislike disagree distrust disarm disorder disconnect disappear disrespect mistake misplace misspell mislead misjudge mistreat misinform misunderstand
- **Made-up words (12, tap only):** unzump unshog unblap, reflimp rezock rechib, prevump precraim preploon, disclug misplish disflotch. Every base is a made-up base whose clip already works (the S-378 lesson).
- **Middle school words: 33 of 64, half** (DESIGN section 33): uncommon unexpected unfinished unprotected unlimited unstable unbroken uneven, replace recharge reconnect reconsider reconstruct reinvent reappear restore, prefix prevent prepare prejudge prehistoric prepayment preseason, distrust disorder disconnect disappear disrespect mislead misjudge mistreat misinform misunderstand.

**The two fixes the start notes asked for**
1. **Every word is split at the prefix.** un-lock, re-start, re-write, re-play, dis-trust, mis-use style splits replace the machine's res-tart, rew-rite, rep-lay, di-strust and u-na-ble. The pool file now carries the split for every word.
2. **Words with no base a student can use.** Out: repeat, retreat, pretend, present (two ways to say it), preserve and disgrace, to make room. In, on purpose: **prefix** (the lesson's own word, and fix is a word), **prevent** and **prepare** (middle school words where pre- still means before). The rule card says the base is not always a word you know. predict waits for the roots in W7-L4, where the plan already has it.
- Also out of the Dec 6 draft, to make room for the middle school words: unknown, unlike, unpaid, unreal, unlucky, untold, unable, unload, unwrap, reset, remake, regain, renew, recount, discount, displace, disloyal, misuse, mismatch, misfit.
- Six first picks failed the word checks and were swapped: reheat, redirect, preheat, pretest, preorder, premade.

**Decisions**
1. **The prefix is always the first tile.** A base of one beat is one tile (un | lock, re | start). A longer base is split into its beats, as Rune Hall's long bases are (un | ex | pect | ed, re | con | struct); 24 of the 64 words. The prefix tile plays the prefix; a one-tile base plays the base word. Every one-beat base in the pool is a real word with a sound of its own (vent, pare, fix, turn, take).
2. **Each prefix card gives its meaning in one line.** un-: not, or the other way. re-: again, or back. pre-: before. dis-: not, or apart. mis-: wrong or badly.
3. **re- and pre- have a quick sound in some words** (return, replace, restore, prevent, prepare) and a clear long e in others (restart, preset). The tile plays the clear one. The mic accepts both in every word.
4. **misspell keeps both s:** mis + spell. A good word for the card.
5. **Tap choices keep one part and change the other.** Choice 1 is the same base with another prefix or with none; choice 2 is the same prefix on another base. For a real word every choice is a real word (the Rune Hall rule as built); made-up words get made-up choices.

   | Word | Choice 1 (prefix changed or gone) | Choice 2 (base changed) |
   |---|---|---|
   | unlock | lock | unpack |
   | restart | start | restore |
   | preset | reset | prepaid |
   | prepaid | repaid | prepay |
   | dislike | unlike | distrust |
   | mislead | lead | mistreat |
   | disagree | agree | disappear |
   | unzump | rezump | unshog |

6. **The mic:** a read with the prefix left off (lock for unlock) opens the two-choice Sound check and never counts as a miss by itself, the World 7 rule. A wrong prefix (relock for unlock, a made-up slip) is a plain miss if the checker can tell the two apart. For stage 2 and the robot voice test (after Jan 1): both vowels in re- and pre-, un- said "on" or "an" with the Spanish voice fit on, and whether the checker hears dis- against this (d and th already count as the same in Spanish mode).
7. **Spanish supports** carry on. Four of the five prefixes have close Spanish partners, which the cards use: re- and pre- are the same in Spanish (rehacer, prevenir), dis- is des- or dis- (desaparecer), un- is in- or des- (infeliz, desbloquear), mis- is mal- (malentender).

**Rule cards (draft text, checked at stage 2)**
- **un-:** "un- means not, or the other way: lock, unlock; fair, unfair." Spanish note: in- o des-: infeliz, desbloquear.
- **re-:** "re- means again or back: start, restart; turn, return." Spanish note: re-: rehacer.
- **pre-:** "pre- means before: paid, prepaid. In some words the base is not a word you know: prevent." Spanish note: pre-: prevenir.
- **dis- and mis-:** "dis- means not or apart: agree, disagree. mis- means wrong: spell, misspell." Spanish note: des-, mal-: desaparecer, malentender.
- **A prefix:** "A prefix is a word part that goes first. Read the prefix, read the base, then put them back." Spanish note: un prefijo va primero.

**Cards a student reads** ([docs/W7-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-ORDERS.md); `check_passages.py` 0 flags, 246 distinct words; order tool `tools/battle-orders/w7l3_orders.py`, 48 orders ok)
- 48 battle orders, 5 a battle, 12 for each lock. Every pool word is a key or a tap choice.
- 6 scout reports, cause and effect, four kinds of question, Hide for bonus (the World 7 rules). They follow the draft waves and say "a gold beetle or two" where Easy sends one.
- **Names on the cards:** "the ray", "the glow", "the gold beetle" or "the beetle", "the coat of gold", "the glass spider" or "the spider", "a little swarm", "the vault", "the west door", "the north door", "the east door", "the camp". The checker cannot read crypt, crystal, statue, acid, mirror or tomb with the patterns taught so far, so no card uses them. The level's title, Gilded Crypt, is a name on the map screen, as every level title is.
- Intel and tower cards (no audio in World 7; the teacher read-aloud setting still works):
  - Gilded Beetle: "A big, slow beetle in a thick coat of gold. The coat stops most of each hit. The ray goes right past the coat."
  - Crystal Spider: "A fast spider made of glass. A beam of light bounces off it and does no harm. When it breaks, it splits into three little beasts."
  - Gamma Ray: "It shoots a ray that no coat can stop. A beast it hits keeps glowing, and the glow keeps hurting the beast while it runs on. A second ray will not make the glow stronger. It can hit a jet, too."
  - Gamma Burst: "The ray bursts. Each beast near the hit starts glowing, too." Core Ray: "A much stronger ray. The glow lasts longer."
- `check_passages.py` learned two things, and four older order files give the same counts as before (0 flags): a taught prefix on a word the dictionary does not list passes when the rest of the word passes; and a card may use a word from its own level's pool or an earlier World 7 pool even when the word is rare (misinform, predawn).
- **Clips:** not counted yet. Stage 2 counts them from both sound manifests: 64 pool words, 12 made-up words, the bases that have no clip, five prefix sounds, the card words, and the tap choices (two for each of 76 words, still to write).
- No Rift Seal on this level (the passage belongs to the World 7 boss).

## 11. Art

[docs/ART-LIST-W7.md, Level 3](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md): W7-L3-A the map (first, then sync so Claude can trace it), W7-L3-B Gamma Ray, W7-L3-C Gilded Beetle, W7-L3-D Crystal Spider. Effects are drawn by code: the ray, the steady yellow-green glow on a marked creature, the glint on the gold coat, the spider's split. No flash, no blink. The map request says nothing grim: no bones, no skulls, no coffins.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch. The compact plan (section 8) waits for the real map, and so does a plan A that wins 8 of 8.
- The robot and the Test Plans disagree about Normal (section 8).
- The Test Plans alarms list was not run. The best compact plan was not searched for with `search.mts` (stage 1b does that on the real map, as its rule says).
- The game has never drawn three rifts (stage 2).
- Tap choices are designed (the rule and eight sample rows) but not all written. Clips are not counted.
- The robot voice test of the new mic rules waits for the Azure hours (about Jan 1).

## 13. Questions for Mr. Scott

**Answered Dec 23: yes to all four.** The three-door map, the name Gamma Ray, the crystal spider, and the gold statues with nothing grim all stand as written.

1. **Three doors.** West, north and east. The west and north roads join in the middle, the east road joins late, and one last road runs to the camp. Good for this map?
2. **The Gamma Ray.** Your radiation beam: a beast it hits keeps glowing yellow-green and keeps losing health for 5 seconds wherever it walks. I let it hit fliers too, because ground only it was a weak buy. Is the name Gamma Ray right, or would you call it something else?
3. **Spiders.** The Crystal Spider is a spider made of clear crystal, drawn eerie but with no hair or fangs. Fine for your students, or should it be another crystal creature (a crystal scorpion or crab does the same job)?
4. **The crypt.** Gold statues of old vault keepers, gold trim, no bones, no skulls, no coffins. Is that the right tone, and are five statues where no tower can stand fine?
