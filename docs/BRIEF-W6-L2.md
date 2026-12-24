# Level brief: W6-L2 Hangar Nine (World 6, level 2)

Written December 19, 2026 (Claude, Opus). Stage 1 of [docs/LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md). Skyport Docks was closed by Mr. Scott the same day. Studio checked at c77e4ae (S-301 in), read only. Tools and raw results: `tools/power-plan/step9w6l2/` (README there). Map picture: [docs/W6-L2-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L2-map-sketch.png). Orders, scout reports, bonus text and Intel text: [docs/W6-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L2-ORDERS.md). Art: [docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 2.

## Where the level stands

| Part | State |
|---|---|
| Words, runes | Pool in `docs/word-plan.json` (W6-L2) rewritten at made-up word share 0.15: 64 real words (28 open, 16 flex, 8 y says long i, 12 y says long e), 12 runes (all tap only), 4 Spanish swap sets, 0 flags in both checkers. Locks: open syllable, flex, y long i, y long e. |
| Map | Painted and synced (Studio a0a78ae), follows the sketch, traced Dec 19 (section 1b): 998 legal spots. |
| Tower and creatures | Sonic Cannon, Jet Trooper and Riot Mech at their planned numbers (sections 3 and 4). |
| Waves and balance | Draft waves; health Easy 0.20, Normal 0.26, Hard 0.42, Expert 0.42, checked on the traced map at stage 1b (no change). |
| Checks | On the traced map: rule 3 passes on Hard (Sonic Cannon now 3 under, was 14). Ground-hold check passes at full trap power. Watch: Tesla alone wins Hard 6 of 8 (section 1b). |
| Reading text | 48 orders, 6 scout reports, bonus text, Intel and tower card text: 0 flags. 12 new clip words outside the pool (S-309). |
| Scout report bonus | Designed and paid (section 11); the Lab run shows it moves no win. Prewritten and tested at stage 2 (S-302). |
| Prompts | Stage 2 done (section 13b): S-302 to S-310, all built and tested (Test 140 and [Test 141](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md), Studio 157c4c2). Stage 6 done Dec 19; S-311 (Anchor badge above the crystal) is the stage 7 fix. |

## 1. Map: a hangar floor with open pits

Hangar Nine is the skyport's biggest hangar, a wide steel and plank floor. Rift A opens in the west hangar door, rift B in the east door. Each road runs in along the north wall, turns south, and the two meet at the head of the runway. The runway is one straight road south. At its end the road bends east, south and back west to the Rift Anchor, the radar post.

- Road A (fractions of width and height): rift (0.03, 0.14), (0.32, 0.14), (0.32, 0.48), the join (0.50, 0.48).
- Road B: rift (0.97, 0.22), (0.68, 0.22), (0.68, 0.48), the join (0.50, 0.48).
- The one road: (0.50, 0.48), the runway south to (0.50, 0.74), east to (0.70, 0.74), south to (0.70, 0.90), west to the Anchor (0.52, 0.90).
- **Open sky (no tower of any kind), three pits in the floor:** the hangar mouth, from 0.39 to 0.61 wide and from the top to 0.38 high; the west launch shaft, 0.06 to 0.25 wide and 0.23 to 0.58 high; the east launch shaft, 0.75 to 0.94 wide and 0.31 to 0.58 high. Same message as Skyport Docks: "No tower can stand in open sky".
- **No bridges.** Every road defender can sit anywhere on the road. That is on purpose: the new tower is a road defender.
- **Coverage score 1.05** (target 0.9 to 1.1). Roads 1,850 and 1,794 px; 41% is the shared road after the join. Longest straight run 21%. About 1,100 legal spots on the sketch grid: this map has four times the tower ground of Skyport Docks.
- **One strong area:** east of the runway's foot, around (0.59, 0.73), where a tower reaches the runway and both bends.
- **This level's map idea:** Skyport Docks was almost all sky. Hangar Nine is almost all floor, with one runway every creature must walk. A Sonic Cannon on the runway pushes creatures back up it, so the towers beside it get a second turn.
- Tries: 48 sketches (`m1.json`): where the roads turn, where they join, one or two bends after the runway, pits in the mouth, the bends or both, the east door level or lower. All scored 0.88 to 1.06; the pits barely change the score because the best ground is by the runway. The chosen one has all three pits (so the hangar reads as part of a sky city), a join at 0.48 and two bends.

## 1b. Stage 1b: the traced map (Dec 19, Claude, Opus)

**The painting follows the sketch.** Mr. Scott synced it with the three sprites on Studio a0a78ae. Every road corner sits within 0.01 of the sketch (road A turns at x 0.319, y 0.141 and 0.482; road B at x 0.681, y 0.219 and 0.482; the runway at x 0.500 down to y 0.742; the loop at x 0.700 and y 0.902). The road ends at the radar post's east side, 0.016 east of the sketch's Anchor. The three pits sit within 0.02 of the sketch. **No redo needed.** What the painting adds:
- **The radar post** stands where the loop's last run ends, its dish leaning over the runway's last corner. Creatures walk the loop and stop at the post's side.
- **Broken plank rims and beams** around each pit, as asked. The no-build shape takes in the beams seen through the hole and the broken plank stubs on the rim: no tower stands on a broken plank over the sky.
- **Steel plates** set into the plank floor. Both count as floor.
- **Crates, barrels, rope and a tool rack** along both walls (six stacks). All no-build.

**What was traced** (`tools/placement/w6l2/`, README there):
- **Roads:** two roads from their doors, measured as centre lines between the dark edge lines of the plank road with brightness profiles. Road A 1,960 world px and road B 1,897 (sketch 1,850 and 1,794). They share the road from the runway head on. Worst turn 91 degrees in 20 px (limit 180).
- **Rifts** (0.0321, 0.1407) and (0.9679, 0.2187). **Anchor** (0.5357, 0.9015) at the radar post. **Warden** (0.44, 0.94), as sketched, on open floor west of the post.
- **No-build shapes** (game and Lab): the three pits, labelled with the World 6 message "No tower can stand in open sky", and the radar post. No bridges, as planned: a Sonic Cannon may sit anywhere on the road.
- **Tower ground** (`tools/placement/areas.json` `w6-l2`, rows in `tools/placement/w6l2/buildGround_w6l2.ts`): the whole floor minus the pits, the post and the six stacks. **998 legal spots** on a 20 px grid (about 1,100 on the sketch). Picture: [docs/W6-L2-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L2-map-traced.jpg). The Lab refuses a tower in each pit with the open sky message, and on the crates.
- **The strong ground moved a little.** The sketch's spot (0.59, 0.73) is now too close to the loop's top run. The floor inside the loop (two short rows) and the floor beside the runway's foot do the same job: a tower there reaches the runway and both arms of the loop.
- The painted-road colour test is off for this map, as on Skyport Docks (plank road on plank floor). The game's own rule keeps every point of a tower base 26 px from the road's centre line.
- **Sprites** (all match the art list): Sonic Cannon (a brass horn on a round iron and brass base with one purple gem, three pale blue rings rising from it), Jet Trooper (a steel and brass robot flying forward on a two-tube jet pack, purple visor slit, small blue flames), Riot Mech (a wide steel machine on thick legs behind a tall riot shield, one purple eye, a pale blue shell around it). 512 x 512, white background, 51, 44 and 61 KB.

**Health on the traced map** (`tools/power-plan/step9w6l2/waves_traced.json`, same waves as `waves_draft.json`):

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Health** | **0.20** (same) | **0.26** (same) | **0.42** (same) | **0.42** (same) |
| Robot: winning plans | 87% (0.16: 90, 0.24: 84) | 82% (0.22: 85, 0.30: 79) | 48% (0.38: 55, 0.46: 41) | 12% (0.38: 27) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Smart plan A (`smart/A_traced.json`) | | 8 / 8, Anchor 20 (0.34: same) | 8 / 8, Anchor 20 (0.46: same; 0.50: 8 / 8, 19.5) | **8 / 8, Anchor 19.5** (95% reader; fresh seeds 8 / 8, 19.5); fresh seeds 0.44: 7 / 8, 15.5 |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 18 (0.16: 20; 0.24: 3 / 8) | 0 / 8 (0.20: 0 / 8) | | |

- **No health changes.** Every number lands where it did on the sketch. Only 2 of plan A's 13 buys had to move (both Frost Totems, by a hair), and 2 of plan B's 11.
- **Plan A is a little stronger on the real floor:** on the report seeds it wins Expert 8 of 8 up to 0.50 (sketch: 7 of 8 at 0.46). On fresh seeds 0.44 drops a game, so **0.44 stays the tested next step** if Mr. Scott finds Expert easy in play.
- **Normal 0.26 stays.** The plain Test Plans still split about evenly on Normal (random plans 21 of 40, sketch 20), and the robot reads above its band, as on the sketch.

**Rule 3 on Hard 0.42** (2 Lab seeds, `results/traced/r3.txt`): control 48. Without the Plasma 41, Frost 44, Rocket 45, Sonic Cannon 45, Tesla 46. No tower more than 7 under (limit 15). **The watch item is closed:** the Sonic Cannon is 3 under (14 on the sketch). It still matters to the best plans: without it the robot's best plans win 70 and 62% of their games, against 100% with it.

**Ground-hold check at full trap power** (Expert 0.42, `results/traced/gh/gh_full.txt`, walls moved to legal ground): all eight walls lose 10 of 10 with the Anchor at 0. Biggest trap share: the Fog at 33% in the Flamethrower wall (limit 35). Plan A wins 8 of 8, top tower Rocket Launcher 47% (limit 60). **Passes; Hangar Nine keeps full trap power.**

**Test Plans** (`results/traced/tp.out`, at the health above):
- Win Easy and Normal, lose Hard: Gravity cluster, Intel cards, Strong and weak pairs, One of each. Kill box now wins Normal 6 of 8 (sketch 3), Last stand 7 of 8 (5), Frost ambush 4 of 8 (0).
- **Golem trap now loses Normal** (0 of 8; it won 8 of 8 on the sketch), and Rail sniper loses Normal 0 of 8 (4). A wall of Golems by one road no longer holds both roads on the real floor.
- Build only: Easy 5 of 8, Normal 2 of 8 (same).
- **New alarm: "too strong alone: Tesla Spire on Hard (6/8)".** A plan of only Tesla Spires wins Hard 6 of 8. It does not fire on Expert. Mistveil Gorge, The Silver Crown and Cinder Gate raised the same Tesla alarm on Hard and kept it as a watch, and the ground-hold Tesla walls lose Expert 10 of 10 here. **Kept as a watch (Claude's call); no health change.** At stage 8, Mr. Scott can try one Hard game with Teslas only and say if it felt like a cheat; Hard health goes up then.
- The three "required tower" alarms (Frost Totem, Plasma Cannon, Sonic Cannon on Hard) are the same kind as on the sketch and on Skyport Docks: few fixed plans win Hard, so that check leans on a short robot run. The rule 3 run above is the real test, and it passes. The Tesla Spire "required" alarm from the sketch is gone.
- The two "no Intel entry" warnings go away when stage 2 adds the Jet Trooper's and the Riot Mech's Intel.

**For stage 2:** use `tools/power-plan/step9w6l2/map_traced.json` and `waves_traced.json` (health 0.20, 0.26, 0.42, 0.42), smart plans `smart/A_traced.json` and `smart/B_traced.json`, and the `w6-l2` rows in `tools/placement/w6l2/buildGround_w6l2.ts`.

## 2. How the openings come in

Both rifts from Wave 1; groups split between rift A and rift B. The first Jet Trooper comes alone at the end of Wave 1 from rift A. The first Riot Mech comes alone at the end of Wave 2 from rift B (a new problem appears alone first).

## 3. New tower: the Sonic Cannon

| | Cost | Damage a second | Ring | Slow | Push |
|---|---|---|---|---|---|
| Level 1 | 160 | 15 | 3.0 | 50% | every 2.4 s, 3% of the road |
| Level 2 | +110 | 21.6 | 3.0 | 50% | same |
| Level 3 | +160 | 30 | 3.0 | 50% | same |
| Specialty A **Shockwave** | 230 | 34 | 3.6 | 50% | every 2.0 s, 3.5% of the road |
| Specialty B **Resonator** | 230 | 50 | 3.0 | 45% | every 2.6 s, 3%; takes the metal coat and shell off for 3 s |

- **A road defender,** like the Gravity Snare: it sits on the road and works on everything inside its ring, ground and air. Limit 2 on the field. Both specialties open with the tower.
- **The push:** every 2.4 seconds each creature in the ring is knocked back about 55 px along its road, then cannot be pushed again for 5.5 seconds. Bosses are pushed less. The Riot Mech has no resistance to it.
- **Its damage is plain** (Claude's call): a shell halves it and a metal coat cuts it. Its job is the slow and the push. The Resonator is the one that opens up a Riot Mech for the other towers.
- **Ember Hounds do not leap it** (Claude's call for stage 2): it is a ring of sound, the same kind of thing as the Gravity Snare, which they do not leap.
- The planned numbers are unchanged. In the Lab it is the tower the level leans on most: Hard without it drops 14 points (section 8).
- Card text (checked): "Set it on the road. The blast will slow a robot and push it back up the road. It can reach up in the air, too." Shockwave: "A big blast. It can push hard and reach far." Resonator: "A sharp blast. It can crack a metal coat."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Jet Trooper** | 200 | 2.0 | flies, fast, metal coat (25% off every hit) | 2 / 5 / 18 | 1.0 |
| **Riot Mech** | 520 | 0.9 | ground, slow, metal coat (40% off), shell (halves hits except zap, light, blasts) | 4 / 12 / 18 | 1.2 |

- Planned numbers, unchanged. Acid and a Resonator take the metal coat off for a few seconds, as for every armored creature.
- The Riot Mech uses the Hover Bot's shell rule, so nothing new is needed for it. A zap still passes the shell here; the zap-proof machine is the Storm Mech in Level 3.
- Jet Troopers are 27% of the level's creature health and Riot Mechs 26% (all fliers 39%). In lost random games on Expert the jets leak most (5.4 a game); the mechs rarely leak, but they soak up arrows and fire.
- Intel cards (checked; World 6 keeps intel audio off, the teacher read-aloud setting still works):
  - Jet Trooper: "A robot with a jet pack. It can fly fast. The metal coat will block part of a hit."
  - Riot Mech: "A heavy robot with a metal coat and a hard shell. It is slow, but it can take a big hit and keep on. A zap or a big blast will pass the shell."

## 5. Waves (draft, `tools/power-plan/step9w6l2/waves_draft.json`)

Seven waves at the locked wave health (1.0 to 2.6), counts scaled so the seven waves carry the same total creature health as the locked plan. Start 700 crystals (planned), Anchor 20. No wave starts with the same creature as the wave before.

| Wave | Creatures (in order) |
|---|---|
| 1 | 11 Ember Hounds, 4 Fire Elementals, then 1 Jet Trooper alone (rift A) |
| 2 | 5 Sky Gliders, 3 Hover Bots, 6 Jet Troopers, then 1 Riot Mech alone (rift B) |
| 3 | 2 Riot Mechs, 6 Jet Troopers, 9 Ember Hounds, 3 Fire Elementals |
| 4 | 9 Jet Troopers, 4 Hover Bots, 3 Riot Mechs, 6 Sky Gliders |
| 5 | 4 Fire Elementals, 4 Riot Mechs, 11 Jet Troopers, 11 Ember Hounds |
| 6 | 5 Hover Bots, 12 Jet Troopers, 5 Riot Mechs, 9 Sky Gliders, 11 Ember Hounds |
| 7 | 6 Riot Mechs, 11 Sky Gliders, 6 Fire Elementals, 14 Jet Troopers, 6 Hover Bots, 13 Ember Hounds |

**Easy has its own list:** every count times 0.6 (the lone scouts stay), as on Skyport Docks.

**Changed from the planned waves:** the plan put every creature kind in every wave from Wave 3. The draft uses four kinds in Waves 2 to 5, so a scout report is short enough to hold in mind with the report hidden (section 11). Same total creature health.

## 6. Rules already in the game, and what is new

In the game: two roads that join, open sky no-build shapes with their message, the shell rule, metal coats (armor), fireproof Fire Elementals, Ember Hounds that leap road traps, scout reports with their own questions, World 6 pay and kill cap, syllable tiles, tap-only runes.

New for stage 2:
- **Sonic Cannon:** a road defender with a ring, a slow and a push. The Lab already fights it (the Gravity Snare's code with its own numbers); the game needs the tower and its look.
- **Jet Trooper, Riot Mech,** their Intel and Spanish.
- **Reading code:** open syllable tiles (ro | bot, o | pen), the flex rule card, y as a vowel (two sounds, two rule cards), and the speech rule for words whose first part is one vowel (open, even) or ends the word in a vowel (hero, zero).
- **The scout report bonus** (section 11): card logic, pay, one message clip, two counts in the level record.

## 7. Health (draft, on the sketched roads)

Set by the smart plans and the fixed Test Plans (sections 8 and 9); the robot is the floor alarm. 2 Lab seeds for sweeps, 8 rolls for plans. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.20** (Easy list) | **0.26** | **0.42** | **0.42** |
| Smart plan A (`smart/A_draft.json`) | wins | 8 / 8, Anchor 20 (at 0.40 and 0.44) | 8 / 8, Anchor 20 (0.46: 8 / 8, 19.5; 0.50: 8 / 8, 17) | **8 / 8, Anchor 18** (0.38: 8 / 8, 19; 0.46: 7 / 8, 17.5; 0.50: 6 / 8; 0.55: 4 / 8) |
| Careless plan B (`smart/B_fix.json`) | 8 / 8, Anchor 17.3 (0.16: 20; 0.24: 5 / 8; 0.28: 0 / 8) | 0 / 8 at every health from 0.20 up | 0 / 8 | |
| Robot: winning plans | about 94% (0.16: 97, 0.24: 92) | 87% (0.18: 95, 0.36: 75, 0.48: 60) | 47% | about 10% (0.38: 16, 0.28: 50) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **This level splits good plans from careless ones far more than Skyport Docks did.** Plan A wins Expert up to 0.42 and Hard up to 0.50. Plan B (arrows, fire and Ember Cannons by the doors) loses Normal at every health tried: the jets fly past it, fire does nothing to the Fire Elementals, and arrows lose most of their bite on a metal coat and a shell.
- **Normal 0.26** is set with the fixed Test Plans in place of plan B (section 8): the plain plans a student is likely to try win there (Golem trap, Gravity cluster, Intel cards, Strong and weak pairs, One of each), and the weakest ones win about half (Rail sniper 4 / 8, Kill box 3 / 8, random plans 20 / 40). At 0.34 almost every plain plan lost. The robot reads 87%, above its band; the robot is not the judge on Normal here.
- **Easy 0.20:** the careless plan wins 8 of 8 with most of the Anchor. At 0.24 it wins 5 of 8.
- **Hard 0.42:** the robot is in band (47%) and plan A wins with the Anchor full.
- **Expert 0.42:** plan A wins every game with most of the Anchor left; 0.46 is the first health where it drops a game. **0.44 is the next step** if Mr. Scott finds Expert easy in play. The robot's share is low (about 10%) because few random plans hold the jets; its best plans still win.
- Hard and Expert share a number. Expert's other dials (fewer crystals, a stronger reader target) make it harder at the same number, as on Skyport Docks and Titan Forge.
- These numbers are on the sketch. Stage 1b checked them on the traced map: no change (section 1b).

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3 on Hard 0.42** (2 seeds, `results/r3.txt`): control 47%. Without the Sonic Cannon 33, Frost Totem 35, Plasma Cannon 37, Rocket Launcher 41, Tesla Spire 43. No tower is more than 14 points under (limit 15). **Watch at stage 1b and stage 6: the Sonic Cannon sits one point inside the limit.** (Stage 1b, traced map: 3 under. Closed.) A new tower that matters is the goal; a new tower the level cannot be won without is a fail.

**Ground-hold check at full trap power** (Expert 0.42, `results/gh/gh_full.txt`): eight walls (every road trap at its limit with its best specialty, plus four Teslas, Prisms or Flamethrowers, with and without a Lens and two Sonic Cannons) all lose 10 of 10 with the Anchor at 0. Biggest trap share: the Fog at 35% in the Flamethrower wall (the limit is 35), 13 to 15% in the others. Plan A wins 8 of 8 and its top tower is the Rocket Launcher at 44% (limit 60). **Decision: Hangar Nine gets no trap power setting** (full power). The jets fly over every trap and the hounds leap them.

**Test Plans** (`results/v1/tp2.out`, at the draft health):
- Win Easy and Normal, lose Hard: Golem trap, Gravity cluster, Strong and weak pairs, One of each.
- Intel cards: Easy and Normal 8 of 8, Hard 3 of 8.
- About half on Normal: Rail sniper 4 / 8, Rift max stack 4 / 8, Kill box 3 / 8, Air heavy 5 / 8, Last stand 5 / 8.
- Lose Normal: Frost ambush, Two lines, Ground heavy, Counter plan.
- Build only (many towers, no upgrades): Easy 5 of 8, Normal 2 of 8.
- Alarms "required tower: Frost Totem, Tesla Spire, Plasma Cannon, Sonic Cannon on Hard": the same kind of alarm as on Skyport Docks. Few fixed plans win Hard, so the check leans on a short robot run. The rule 3 run above is the real test, and it passes.
- The two "no Intel entry" warnings go away when stage 2 adds the Jet Trooper's and the Riot Mech's Intel.

## 9. Smart plans (`tools/power-plan/step9w6l2/smart/`)

- **Plan A (best style, `A_draft.json`):** the robot's best Expert plan of four seeds (seed 404). Wave 1: a Harpoon Gun, a Plasma Cannon, a Frost Totem, two Rocket Launchers and a Stone Golem around the join and the runway. Wave 3: a second Frost Totem by the last bend and a Gravity Snare at the foot of the runway. Later: two more Plasma Cannons, a Foam tower, a Mortar and a Fog. Damage: Rocket 44%, Plasma 39%, Harpoon 12%. Big blasts pass the shell, and rockets reach the jets.
- **The Sonic Cannon is not in plan A,** like the Drone Bay on Skyport Docks. Three of the robot's four best plans do use one (1 to 16% of the damage, on top of its push). Stage 2 tries a plan A with it on the traced map.
- Two other winning styles the robot found: three Tesla Spires with a Sonic Cannon and a Rocket Launcher (Tesla 60% of the damage; wins Expert 0.34 8 of 8 and 0.38 6 of 8), and Rockets, Plasma and a Prism (wins 0.42 8 of 8). More than one style wins.
- **Plan B (careless, `B_fix.json`):** Archers, Flamethrowers and Ember Cannons near the two doors, a Rail and a Golem by the Anchor, few upgrades, no Lens, no zap, no blast. Wins Easy, loses Normal and up. A second careless plan with two Flak Cannons (`B2_fix.json`) did no better: the Riot Mechs walked through it.

## 10. Reading

**Locks: open syllable (ro-bot), flex (cab-in), y says long i (fly), y says long e (happy).**

**The teaching order (Claude's call, standard structured literacy practice):**
1. One consonant between two vowels: split before it first. The first part ends in a vowel, so the vowel is long: ro | bot.
2. If that does not make a word you know, flex: split after the consonant and try the short sound: cab | in.
3. y at the end of a short word says long i (fly). y at the end of a longer word says long e (happy).

**Pool (checked, 0 flags in `check_decodable.py --plan` and the planned-level `word_check`):**
- Open (28): music, human, open, final, local, basic, robot, tiger, pilot, hero, zero, focus, student, secret, protect, defend, begin, broken, bonus, moment, silent, radar, glider, program, tiny, navy, duty, crazy.
- Flex (16): never, second, level, seven, river, visit, model, travel, solid, finish, limit, planet, cabin, comet, metal, sonic.
- y says long i (8): try, fly, dry, sky, cry, shy, spy, why.
- y says long e (12): happy, party, army, plenty, twenty, heavy, dirty, sunny, sixty, funny, windy, fifty.
- Runes (12, tap only): open first part with the split shown: prufeg, glachab, smojod, plirimp, lichib, vidramp, zumep, frodib. One part with y: gly, sny, bly, smy.
- **Changed from the Dec 6 draft:** made-up word share 0.15 (DESIGN.md, Dec 17), so the pool needs 59 real words and 11 runes. Dropped: climate (the second part says "mit"), crisis, item, lucky, city, study, modern, novel, panel (to trim). Added game and sky words: defend, begin, bonus, moment, silent, radar, glider, sonic; and y words: sunny, sixty, funny, windy, fifty. empty and angry wait for Level 3 (three consonants in the middle). foggy was tried and dropped: its "gy" tile alone would read like the start of gym.
- Runes with a real word inside were dropped (trashon, rustup, bispamp, sisog, and any that start with to, be, ma, pa, la).
- Cognates (marked * in the word plan): music, human, final, local, basic, robot, tiger, pilot, hero, zero, student, secret, protect, defend, bonus, moment, silent, radar, program, second, visit, model, solid, limit, planet, cabin, comet, metal, sonic.
- my and by have been heart words since World 3. From this level they follow a taught rule.

**Tiles and sounds (for stage 2):**
- Two-part words keep syllable tiles with the split mark: ro | bot, cab | in, hap | py. The game always shows the right split. The flex is taught by the rule card and by Slow blend, which reads the parts as split.
- One-part y words use sound tiles as before World 6 (fl | y); the y tile plays long i.
- A part that is one vowel (o in open) or ends the word in a vowel (ro in hero) gets its own `syl:` clip, said with the long sound.
- **Rule cards (four new, drafts):**
  - Open: "One consonant in the middle? Split the word in front of it. The first part ends in a vowel, so the vowel is long: ro, bot, robot."
  - Flex: "If the long sound does not make a word you know, flex it. Split after the consonant and try the short sound: cab, in, cabin."
  - y long i: "At the end of a short word, y says long i, like in fly."
  - y long e: "At the end of a longer word, y says long e, like in happy."

**Speech:** the S-287 rule holds (both parts must be heard; relaxed vowels pass). Stage 2 tests the scorer on words whose first part has no consonant (open) and words that end in a vowel (hero, zero, happy), and on saved mic tries from every older level. Runes stay tap only.

**Tap choices** (stage 2 writes the lists and runs `word_check.py`): for an open word, one choice is the short reading of the first part and the other changes a consonant; for a flex word, one choice is the long reading; for y words, one choice swaps the two y sounds. The Skyport Docks rules still apply (no choice that differs only in a relaxed vowel, no t and d swap). The 4 Spanish swap sets are kept (finish; basic, broken, visit).

**Spanish:** Spanish has open syllables everywhere, so ro-bot and pi-lot will feel familiar; the long English vowel names are the new part. 29 of the 64 words are cognates.

**Battle orders:** 48 cards, 5 a battle, 0 flags ([docs/W6-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L2-ORDERS.md); keys in `tools/battle-orders/w6l2_orders.py`). Names on the cards: the Jet Trooper is "the jet", the Riot Mech "the tank" (mech has ch that says k), the Sonic Cannon "the sonic cannon", the hangar "the base", the Rift Anchor "the radar post", the straight road "the runway".

**Scout reports:** six reports, World 6 question kinds, three different kinds on the cards a student sees (before Waves 2, 4 and 6). Answer words: wing, bot, hound, blaze, jet, tank.

**No Rift Seal** (boss levels only).

**New clips:** the pool's words and parts (stage 2 counts them against the Studio), the 12 runes and their parts, four rule card lines, the bonus message, and 8 words outside the pool: answer, door, hid, push, report, runway, so, zoom.

## 11. The scout report bonus (Mr. Scott's idea, Dec 19; pay and details Claude's call)

Plan: [DESIGN.md, "Scout report bonus from W6-L2"](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md). Starts on this level and carries forward. World 5 and Skyport Docks keep their card and pay.

**The card, step by step:**
1. The student reads the report and taps Ready. The question is still hidden.
2. Two buttons: **"Keep the report"** and **"Hide the report: +27 bonus"** (the number is the real bonus for that student: 27 with the mic on, 18 in Tap only, in World 6).
3. Keep: the question and three choices show under the report, as today.
4. Hide: the report goes away. Only the question and three choices show.
   - Right on the first pick: the bonus pay.
   - A miss: nothing yet. The report comes back in a new color with the label "Look back", the wrong pick is crossed out, and the card says "You get one more chance". Right now pays the second chance pay. A second miss pays the same as a miss today and shows "Answer: ...".
5. No timer, no wait, no mic, no typing. Nothing on the returned report points at the answer. The speaker button replays the directions on every card.

**Pay, in Forge words** (one Forge word in World 6 is 27 crystals with the mic on, 18 in Tap only):

| Step | Forge words | Mic on | Tap only | Today (mic / tap) |
|---|---|---|---|---|
| Ready | 0.75 | 21 | 14 | 55 / 37 |
| Right, report showing | 2.25 | 62 | 41 | 27 / 18 |
| Right, report hidden (first pick) | 3.25 | 89 | 59 | none |
| Right on the second chance | 1.5 | 41 | 27 | none |
| Miss (either way) | help share | 5 | 5 | 5 |
| Expert's second try, report showing | as today | 9 | 9 | 9 |

- **A careful reader who keeps the report earns what they earn today:** 83 with the mic on (82 today), 55 in Tap only (55 today).
- **Right with the report hidden: 110 and 73,** a third more. The bonus on the button is exactly one Forge word.
- **Skip and guess with the report showing drops from 67 of 82 to about 45 of 83.** This is the "proof of reading" change: a quarter of the pay at Ready, the rest on the question. The smaller Ready pay is not announced.
- **The second chance pays two thirds of a normal right answer (41 against 62).** The Dec 19 note said "a little under". At 48 (the next step up) a student who hides, guesses, and then reads the returned report would earn the same on average as a student who answers with the report showing, so the guess would be free. At 41 hiding pays off only for a student who thinks they have a better than 4 in 10 chance of remembering. That makes it a real dare.
- **What the bonus does not fix:** a student who never reads, always hides and guesses twice earns about 66 of 83, close to today's skip and guess (67 of 82). Three choices make a lucky first pick pay. It costs the game nothing (see the Lab run), so the guard is the record below, where a teacher can see it.
- **Record (needs Mr. Scott's yes, question 3):** two counts in the level record that already goes to the teacher's Sheet: scout cards answered with the report hidden, and how many of those were right on the first pick. A student near 1 in 3 is guessing. No names, no text, as for every record.

**Lab run** (`tools/power-plan/step9w6l2/scout.mts`, results in `results/scout/`; a scratch patch of the Lab's pay rule; three scout cards a level). Each line is one plan fought 8 times under one pay rule and one student habit. "Memory" is the chance of being right from memory, times the reader's accuracy.

| Plan and difficulty | Today | Never hides | Hides, memory 0 | Hides, memory 0.5 | Hides, memory 1 |
|---|---|---|---|---|---|
| Plan A, Expert 0.42, mic on: wins / card crystals | 8 of 8 / 362 | 8 of 8 / 361 | 8 of 8 / 296 | 8 of 8 / 389 | 8 of 8 / 453 |
| Plan A, Expert 0.42, Tap only | 6 of 8 / 268 | 6 of 8 / 239 | 6 of 8 / 192 | 6 of 8 / 257 | 7 of 8 / 300 |
| Plan A, Expert 0.46, mic on | 7 of 8 | 7 of 8 | 7 of 8 | 8 of 8 | 7 of 8 |
| Plan B, Easy 0.20, mic on (a 40% reader) | 8 of 8 / 295 | 8 of 8 / 232 | 8 of 8 / 211 | 8 of 8 / 257 | 8 of 8 / 313 |
| Plan B, Easy 0.20, Tap only | 8 of 8 / 213 | 8 of 8 / 160 | 8 of 8 / 146 | 8 of 8 / 177 | 8 of 8 / 213 |

- **The bonus moves no win.** From worst habit to best the swing is about 160 crystals in a level that pays about 2,570 for reading with the mic on (6%), and the new rule sits within 3% of today's for a student who reads.
- **A weak reader on Easy earns about 60 fewer crystals** than today when they keep the report (232 against 295), because the Ready tap no longer pays everything. Easy still wins 8 of 8. **Health needs no change for the bonus.**
- "Card crystals" covers the three scout cards and the three battle orders. The Lab's Tap only "Today" column is a little high: the Lab has always paid the question at the mic rate in Tap only, and the game pays 18. Stage 2 fixes that with the new rule.

**The message (shown once on the first Hangar Nine scout report; also the directions clip):** "You made it this far, so you get a new dare. Hide the report, then answer, and win a bonus. If you miss, the report will come back and you get one more chance." Checked: every word is classroom-safe and can be tapped; 0 flags. **Changed from the Dec 19 draft:** "challenge" and "earned" came out (not readable yet), and "another chance" became "one more chance" on the card and in the message ("another" has no split a student at this level can read). Spanish caption (draft, for the Spanish teacher's review): "Llegaste hasta aquí, así que tienes un nuevo reto. Oculta el informe, luego responde y gana un bono. Si fallas, el informe regresa y tienes una oportunidad más."

**Reports are written for it:** four to six creatures, two to four sentences, so the report can be held in mind.

**Stage 2 work:** prewritten logic in `src/lib/scoutReport.ts` (the new steps and pay, from W6-L2 on only) and `src/balance/readingExtras.ts` (the Lab's rule); the card's look is AI Studio's; one recorded message; the two record counts if approved. Tests: World 5 and Skyport Docks cards and pay unchanged.

## 12. Art ([docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 2)

1. **W6-L2-A map,** painted first (stage 1b): the hangar floor, two hangar doors with rifts, three open pits showing clouds far below, the runway, and a radar post as the Anchor. 1400 x 782, under 300 KB.
2. W6-L2-B Sonic Cannon. 3. W6-L2-C Jet Trooper. 4. W6-L2-D Riot Mech.
5. Effects in code: rings of sound that spread from the Sonic Cannon, a short knock-back slide, the Riot Mech's shell flicker (the Hover Bot's).

## 13. Prompts (written at stage 2)

1. **Code first (its own sync):** open syllable and y tiles, four rule cards, the speech checks above, and the scout report bonus logic with the Lab rule. Prewritten and tested on a scratch copy, with every built level's words and cards checked to show no change.
2. **Words:** the pool, runes, tap choices, swap sets, Spanish meanings, clips (words, parts, choices, rule lines, the bonus message). Sync.
3. **World:** the traced map with its open sky, Sonic Cannon, Jet Trooper, Riot Mech, waves and health, Intel and Spanish, orders and scout reports, the bonus card's look. Sync.
4. **Fixes and balance** from stage 6.

## 13b. Stage 2 (Dec 19, Claude, Opus): the code, Words and World batches

**Nine prompts are ready** in [docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md): Code S-302 (sync), Words S-303 to S-305 (S-304 and S-305 sync), World S-306 to S-310 (S-309 and S-310 sync). Six are prewritten and tested on a scratch copy of Studio a0a78ae (`studio-code/S-302`, `S-303`, `S-306`, `S-307`, `S-308`); the edit files applied in order to a0a78ae give exactly the tested copy.

**Code (S-302):** open, flex and y_e syllable tiles; y_i sound tile that plays long i; four rule cards; the scout report bonus card, pay, dare clip and the two record counts; the Lab rule for the bonus.
- **Speech, new rule:** for a two-part word that ends in a vowel (hero, happy, zero), the second part counts only as well as its last vowel is heard. Without it "hap" passed for happy (the p is shared by both parts). 517 saved mic tries from older levels score exactly as before.
- **Lab rule:** the Lab reader keeps the report and answers at its own reading rate; the Lab now pays Tap only questions at the Tap only rate (the brief noted it paid the mic rate).
- **Record:** `scout: { cards, hidden, hiddenRight }` in the level record. It reaches the teacher's Sheet in the Data column with no Sheet change; a "Support use" line can wait until a teacher asks for it.

**Words (S-303 to S-305):** the 64 words and 12 runes from section 10, made by `tools/studio-tests/w6l2_list.py`. Planned-level word check 0 flags; `check_decodable.py --plan` passes; tap choice check 0 flags (152 choices, 109 parts). Two changes: local's choice lockal became **loccal** (lockal sounds the same as local); the part **six** (in sixty) sounds like a word on the classroom-safe list's sound check and was reviewed and kept (it is the number). Clips: 175 words, runes and parts, 4 rule lines and the dare (S-304); 142 choices (S-305).

**World (S-306 to S-310):** the Sonic Cannon, Jet Trooper and Riot Mech (planned numbers), the traced map, 998 tower spots, the waves and health from `waves_traced.json`, 48 orders and 6 scout reports, 12 new clips, and the looks.
- **Correction to section 3:** the Resonator cracks the metal coat for 3 seconds; the shell stays (the Lab has always done it this way, and the card says "It can crack a metal coat").
- **Four more clips than planned:** damp, frozen, pull and who are tap choices on orders and had no clip. S-309 records 12.
- **Lab on the built level** (`BUILT=1`, `results/built/`): plan A Expert 8 of 8 with a 95% reader (Anchor 20), Hard 8 of 8 (Anchor 20); plan B Easy 8 of 8 (Anchor 19), Normal 0 of 8. Same as stage 1b.
- **Browser** (`tools/studio-tests/w6l2/w6l2_play.py`): 42 of 42 at 1366 x 768 and 1093 x 614 (map, pits, post, plan A spots, the push, slow, air reach, damage, limit 2, Resonator, waves 1 and 2, the whole bonus card path and its pay). `s306_308.test.mts` 6 of 6.
- **Older levels:** golden plans for Skyport Docks, Titan Forge and Lava Steps: 0 plans moved.
- **Found in the browser test:** at 1093 x 614 the returned "Look back" report pushes the answer buttons below the panel's edge. S-310 asks AI Studio to fix it with the card's look.

Not tested: audio, the real mic, the speech worker (blocked from Claude's computer), a Chromebook.

## 14. Questions for Mr. Scott

**Answered Dec 19 (Mr. Scott): yes to all three.** The map stays as sketched; the Sonic Cannon sits on the road and sends out rings of sound; the level record adds the two scout report counts. Only the map painting (item 4) is left.

1. **The map.** My pick: keep it as sketched, a wide hangar floor with three open pits (the hangar mouth and two launch shafts) and one long runway. It is the opposite of Skyport Docks: lots of ground, and the puzzle is where along the runway to stand. The other way: more sky and less floor, closer to Skyport Docks.
2. **The Sonic Cannon's look.** My pick: it sits on the road like a Gravity Snare and sends out rings of sound you can see; creatures in the ring slide back a short way. The other way: a tower beside the road that fires a cone of sound (new code, and it would no longer be a road defender).
3. **Two new counts for your Sheet.** May the level record add how many scout cards a student answered with the report hidden, and how many of those were right on the first pick? It is the only way to see a student who hides and guesses. My pick: yes.
4. **Paint the map** when you have AI Studio time (the request is in the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), W6-L2-A). Nothing else waits on you.

Decided without asking (reading and balance are Claude's call): the pool and its changes; the teaching order (long sound first, then flex); syllable tiles for two-part words and sound tiles for fly; four rule cards; runes tap only; the names on the cards ("the tank", "the radar post", "the base"); the Sonic Cannon's damage halved by a shell; hounds do not leap it; the jet and the mech alone first; four creature kinds in Waves 2 to 5; an Easy wave list at 0.6; the draft health; no trap power setting; the bonus pay (a quarter at Ready, the second chance at two thirds); "one more chance" in place of "another chance".
