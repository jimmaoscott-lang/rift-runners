# Level brief: W6-L3 Cloud Deck (World 6, level 3)

Written December 19, 2026 (Claude, Opus). Stage 1 of [docs/LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md). Hangar Nine was closed the same day ([Test 142](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md)). Studio checked at 6ead68e, read only. Tools and raw results: `tools/power-plan/step9w6l3/` (README there). Map picture: [docs/W6-L3-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L3-map-sketch.png). Orders, scout reports and Intel text: [docs/W6-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L3-ORDERS.md). Art: [docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 3.

## Where the level stands

| Part | State |
|---|---|
| Words, runes | Pool in `docs/word-plan.json` (W6-L3) rewritten at made-up word share 0.15: 64 real words (36 consonant-le, 28 with three middle consonants), 12 runes (all tap only), 4 Spanish swap sets, 0 flags in both checkers. Locks: consonant-le, three middle consonants. |
| Map | Painted by Mr. Scott and traced (section 1b, Dec 20): follows the sketch, no redo. 1,100 tower spots. |
| Tower and creatures | Radar Tower, Cloud Ray and Storm Mech at their planned numbers (sections 3 and 4). |
| Waves and balance | Draft waves; health on the traced map: Easy 0.20, Normal 0.30, Hard 0.32, Expert 0.30 (unchanged from the sketch, section 1b). |
| Checks | On the traced map: rule 3 passes on Hard (worst tower 4 under, limit 15). Ground-hold check passes at full trap power. The camo gate holds on Normal and up (section 1b). |
| Reading text | 48 orders, 6 scout reports, Intel and tower card text: 0 flags. 5 new clip words outside the pool. |
| Prompts | Next: stage 2 (Claude, Opus). |

Nothing was built or played in a browser at stage 1 or 1b. Sections 7 to 9 are Lab runs on the sketch; section 1b has the numbers on the traced map. Not tested: audio, the real mic, a Chromebook.

## 1. Map: a ring of deck around an open well

Cloud Deck is the open top deck of the skyport, out in the air. A big well in the middle drops to the clouds. Both rifts open on the west edge. Road A runs round the north and east sides of the well. Road B runs round the west and south sides. They meet at the south-east corner of the ring, and one road runs east, south and back west to the Rift Anchor, a beacon.

- Road A (fractions of width and height): rift (0.03, 0.17), (0.24, 0.17), (0.24, 0.10), (0.67, 0.10), the join (0.67, 0.69).
- Road B: rift (0.03, 0.40), (0.27, 0.40), (0.27, 0.76), (0.52, 0.76), (0.52, 0.69), the join (0.67, 0.69).
- The one road: (0.67, 0.69), east to (0.88, 0.69), south to (0.88, 0.90), west to the Anchor (0.66, 0.90). Warden at (0.58, 0.94).
- **Open sky (no tower of any kind), three areas:** the well, from 0.34 to 0.60 wide and 0.26 to 0.60 high; the broken north-east corner, from 0.76 wide to the right edge and from the top to 0.36 high; the low south-west corner under the Rift Locks bar, from the left edge to 0.34 wide and from 0.80 high to the bottom. Same message as the other World 6 levels: "No tower can stand in open sky".
- **No bridges.** A road defender can sit anywhere on the road.
- **Coverage score 0.92** (target 0.9 to 1.1). Roads 2,303 and 2,081 px, the longest in World 6 so far; 25% is the shared road after the join. Longest straight run 23%. About 1,200 legal spots on the sketch grid.
- **One strong area:** inside the last loop, around (0.78, 0.78), where a tower reaches the join and both runs of the one road.
- **This level's map idea:** Skyport Docks was almost all sky and Hangar Nine was one runway. Cloud Deck is a ring. The two roads stay far apart for three quarters of their length, with the well between them, so no single spot sees both. A Radar Tower's ring covers about one side of the well. The student has to choose: one Radar by the join where every creature passes late, or one on each side to catch the rays early.
- Tries: 48 sketches (`m1.json`) with the well at three widths and two heights, the roads close to it or further out, and two tails; they scored 0.69 to 1.01, but the north run was one straight line of over 40% of road A. 24 more (`m2.json`) added a jog to each road and the two open corners; they scored 0.92 to 0.99 with straights of 22 to 27%. The chosen one is try 19 of `m2.json`.

## 1b. Stage 1b: the traced map (Dec 20, Claude, Opus)

**The painting follows the sketch.** Mr. Scott synced it with the three sprites on Studio db307c4 (art only, no code change since 6ead68e). Every road corner sits within 0.01 of the sketch: road A runs at y 0.171, turns north at x 0.240, runs along the top at y 0.099 and comes down at x 0.670; road B runs at y 0.400, turns south at x 0.270, along the bottom at y 0.761 and back up at x 0.520; the join is at y 0.691, the last loop at x 0.880 and y 0.902. The road ends at the beacon's east side, 0.024 east of the sketch's Anchor. The three sky holes sit within 0.02 of the sketch. **No redo needed.** What the painting adds:
- **The beacon** stands at the end of the road, a steel and brass mast with an amber lamp, on a steel plate.
- **Broken plank rims and fallen beams** around each hole. The no-build shape takes in the beams seen through the hole and the broken plank stubs on its rim.
- **Steel plates** crossing the deck, and **white cloud wisps** drifting over it in three places. Both count as deck: a tower may stand on them.
- **Crates, sacks, barrels, rope, rails and hooks** along the edges (thirteen small spots). All no-build.

**What was traced** (`tools/placement/w6l3/`, README there):
- **Roads:** two roads from their rifts, measured as centre lines of the pale plank road with brightness profiles. Road A 2,381 world px and road B 2,175 (sketch 2,303 and 2,081). They share the road from the join on. Worst turn 69 degrees in 20 px (limit 180).
- **Rifts** (0.0321, 0.1707) and (0.0321, 0.4003). **Anchor** (0.6843, 0.9015) at the beacon. **Warden** (0.59, 0.88): moved from the sketch's (0.58, 0.94), where a painted sack now sits, to open deck west of the beacon.
- **No-build shapes** (game and Lab): the well, the broken corner and the low corner, labelled with the World 6 message "No tower can stand in open sky", and the beacon. No bridges, as planned.
- **Tower ground** (`tools/placement/areas.json` `w6-l3`, rows in `tools/placement/w6l3/buildGround_w6l3.ts`): the whole deck minus the three holes, the beacon and the thirteen prop spots. **1,100 legal spots** on a 20 px grid (about 1,200 on the sketch). Picture: [docs/W6-L3-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L3-map-traced.jpg).
- **The strong ground** is where the sketch put it: the deck inside the last loop, which reaches the join and both runs of the one road.
- The painted-road colour test is off for this map, as on Skyport Docks and Hangar Nine (plank road on plank deck). The game's own rule keeps every point of a tower base 26 px from the road's centre line.
- **Sprites** (all match the art list): Radar Tower (a slim brass and steel mast on a round iron base with one purple gem, an open-frame dish tilted to one side, one pale green arc), Cloud Ray (a wide flat steel ray with brass ribs, a long thin tail, a purple eye, cloud wisps off the wing tips, facing right), Storm Mech (a tall blue-gray walker with copper coils, two copper rods holding a white-blue spark, one purple eye, heavy fists, no shield). 512 x 512, white background, 39, 50 and 54 KB.

**Health on the traced map** (`tools/power-plan/step9w6l3/waves_traced.json`, same waves as `waves_draft.json`):

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Health** | **0.20** (same) | **0.30** (same) | **0.32** (same) | **0.30** (same) |
| Robot: winning plans | 93% (0.16: 94, 0.25: 91) | 70% (0.36: 66) | 49% (0.36: 38) | 29% (0.34: 10) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Smart plan A (`smart/A_traced.json`) | | 8 / 8, Anchor 20 (0.36 and 0.44: same) | 8 / 8, Anchor 20 (0.36: 19; 0.40: 17.8; 0.44: 7 / 8) | **8 / 8, Anchor 20** (95% reader; 0.32: 20; 0.34: 17.5; 0.36: 15.5; 0.38: 7 / 8). Fresh seeds 8 / 8 from 0.30 to 0.36, Anchor 19.5 to 16.5 |
| Plan C, second style (`smart/C_traced.json`) | | | 8 / 8, Anchor 16.8 | 7 / 8, Anchor 13.8 (0.26: 8 / 8, 18.8) |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 16.8 (0.16: 19.5; 0.25: 7 / 8, 9.4) | 0 / 8 at 0.24, 0.30 and 0.36 | | |

- **No health changes.** The robot now sits inside its band on all four difficulties (on the sketch it read 71% on Normal and 22% on Expert).
- **Plan A is stronger on the real deck:** on the sketch it kept 17.5 of the Anchor on Expert and dropped a game at 0.32; here it keeps all 20 and wins every game up to 0.36. Six of its 19 buys moved by 0.01 to 0.02 to legal deck (Radar, Rocket, Frost, Prism, Flamethrower, one Plasma). I kept Expert at 0.30 anyway: the robot drops to 10% at 0.34, and the second style below wins only 7 of 8 at 0.30. **0.32 stays the tested next step** if Mr. Scott finds Expert easy in play (plan A 8 of 8, Anchor 20 on both seed sets).
- **A second winning style** (stage 1b asked for one): the robot's seed 404 plan, now plan C. It leans on a Tesla Spire, two Cryo Cannons and a Flak Cannon, with one Radar Tower and only one Plasma Cannon. Damage: Rocket 26%, Tesla 21%, Cryo 15%, Harpoon 11%. It wins Hard 8 of 8 and Expert 7 of 8 (on the sketch: 5 of 8). Seed 101 (a Sentinel Lens in place of the Radar, led by Rockets and Plasma, `smart/C2_traced.json`) and seed 303 also win Expert 7 of 8. So three different builds win Expert most of the time, and plan A wins it every time.

**Rule 3 on Hard 0.32** (2 Lab seeds, `results/traced/r3.txt`): control 49. Without the Radar Tower 45, Plasma 47, Sonic Cannon 47, Rocket 48, Tesla 48, Frost 49, Harpoon 50, Prism 52, Sentinel Lens 53. No tower is more than 4 points under (limit 15). **Passes.** Without the Radar Tower and the Lens together: 34 (15 under; 25 under on the sketch). The camo gate is softer for the robot on Hard on the real deck. It still holds where it matters: every fixed plan with no detector loses Normal (below).

**Ground-hold check at full trap power** (Expert 0.30, `results/traced/gh/gh_full.txt`, the twelve walls moved to legal deck): all twelve lose 10 of 10 with the Anchor at 0. Biggest trap share: the Fog at 16% in the Flamethrower walls (limit 35). Plan A wins 8 of 8, top tower Plasma Cannon 35% (limit 60). **Passes; Cloud Deck keeps full trap power.**

**Test Plans at Normal 0.30** (`results/traced/tp.out`):
- **The camo gate holds.** Every fixed plan wins Easy except Rift max stack (5 of 8; 8 of 8 on the sketch, watch) and loses Normal 0 of 8, except One of each (7 of 8), the only one with a Sentinel Lens in it. Random plans 31 of 40 on Easy, 1 of 40 on Normal. Every fixed plan loses Hard and Expert.
- Build only wins Easy 8 of 8, as on the sketch and on Skyport Docks. The tool marks it, since it wants Build only to lose; on Easy, with the gentle wave list, a full field of towers is enough. Not changed (Claude's call).
- **With the rays in sight** (`results/traced/tp_nocamo.out`, to judge Normal apart from the gate): Golem trap, Last stand, One of each, Strong and weak pairs 8 of 8; Kill box, Gravity cluster 7 of 8; Air heavy, Intel cards, Build only 6 of 8; Counter plan 4 of 8; Rail sniper 3 of 8; Frost ambush, Two lines, Ground heavy, Rift max stack 0 of 8; random plans 11 of 40. That lands between the sketch's runs at 0.36 (6 of 40) and 0.28 (13 of 40), as planned. **Normal 0.30 stays.**
- Alarms "required tower: Sentinel Lens on Normal; Frost Totem and Radar Tower on Hard": the same kind as on the sketch and the last two levels (few fixed plans win, so the check leans on a short robot run). The rule 3 run above is the real test, and it passes. The two "no Intel entry" warnings go away when stage 2 adds the Cloud Ray's and the Storm Mech's Intel.

**For stage 2:** use `tools/power-plan/step9w6l3/map_traced.json` and `waves_traced.json` (health 0.20, 0.30, 0.32, 0.30), smart plans `smart/A_traced.json`, `smart/B_traced.json` and `smart/C_traced.json`, and the `w6-l3` rows in `tools/placement/w6l3/buildGround_w6l3.ts`.

## 2. How the openings come in

Both rifts from Wave 1; groups split between rift A and rift B. The first Cloud Ray comes alone at the end of Wave 1 from rift A. The first Storm Mech comes alone at the end of Wave 2 from rift B (a new problem appears alone first).

## 3. New tower: the Radar Tower

| | Cost | Damage a hit | Reach | Shots a second |
|---|---|---|---|---|
| Level 1 | 120 | 9 | 11 | 1.0 |
| Level 2 | +80 | 13 | 11 | 1.0 |
| Level 3 | +120 | 18 | 11 | 1.0 |
| Specialty A **Wide Radar** | 180 | 18 | 14 | 1.0 |
| Specialty B **Target Lock** | 180 | 60 | 12 | 0.9 |

- **What it does:** every tower can aim at a hidden creature while that creature is inside the Radar Tower's ring. It also fires a small bolt of its own at ground and air. Both specialties open with the tower. No limit on the field.
- **Its ring is big:** reach 11 against the Sentinel Lens's 8, so its ring covers almost twice the ground, and the Wide Radar (14) three times. That is its job on this map.
- **It is a helper, by design.** In plan A it deals 3 to 4% of the damage. In the Lab, Hard without it drops 2 points, because the Sentinel Lens can still do the seeing. Hard without both drops 25 points.
- The planned numbers are unchanged. The Lab already fights it (the Lens's seeing rule on a tower that shoots); the game needs the tower and its look.
- Card text (checked): "Set it by the road. If a ray is in the ring, you can see it and hit it. The radar can hit, too." Wide Radar: "A wide ring. It can see far." Target Lock: "A hard hit on a single target."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Cloud Ray** | 240 | 1.5 | flies, hidden (camo): towers can aim at it only inside a Radar Tower's or a Sentinel Lens's ring | 2 / 6 / 18 | 1.0 |
| **Storm Mech** | 480 | 1.0 | ground, metal coat (35% off every hit), a zap does nothing to it | 4 / 11 / 18 | 1.2 |

- Planned numbers, unchanged.
- **The Cloud Ray is plainly visible on Easy** (Claude's draft call, question 2), the same rule the Pirate Wraith and the Smoke Phantom use. On Normal and up it is hidden. Blasts, fog and pools that pick no target still hurt it.
- **The Storm Mech** is the zap-proof machine promised in the Hangar Nine brief. The zap towers (Tesla Spire, Shock Trap, the Drone Bay's drones) do nothing to it. Frost, fire, blasts and acid work, and acid or a Resonator takes the metal coat off for a few seconds.
- **The problem this level teaches:** two kinds of hard target at once. The ray cannot be aimed at until something sees it; the Storm Mech ignores the zap towers that carried the jets on Hangar Nine.
- Cloud Rays are 26% of the level's creature health, Storm Mechs 24%, Riot Mechs 13%. All fliers together are 50%.
- Intel cards (checked; World 6 keeps intel audio off, the teacher read-aloud setting still works):
  - Cloud Ray: "A robot that can fly and hide in a cloud. No one can aim at it until a radar can see it. A big blast can still harm it."
  - Storm Mech: "A robot tank with a metal coat. It can soak up a zap, so a zap will not harm it. Hit it with frost, a flame or a blast."

## 5. Waves (draft, `tools/power-plan/step9w6l3/waves_draft.json`)

Seven waves at the locked wave health (1.0 to 2.6), counts scaled so the seven waves carry the same total creature health as the locked plan. Start 700 crystals (planned), Anchor 20. No wave starts with the same creature as the wave before. Only World 6 machines come: the Ember Hounds and Fire Elementals from Hangar Nine stay out, as in the locked plan.

| Wave | Creatures (in order) |
|---|---|
| 1 | 8 Sky Gliders, 4 Hover Bots, then 1 Cloud Ray alone (rift A) |
| 2 | 4 Jet Troopers, 3 Hover Bots, 4 Cloud Rays, then 1 Storm Mech alone (rift B) |
| 3 | 2 Storm Mechs, 5 Cloud Rays, 6 Sky Gliders, 1 Riot Mech |
| 4 | 6 Cloud Rays, 5 Jet Troopers, 3 Storm Mechs, 3 Hover Bots |
| 5 | 2 Riot Mechs, 3 Storm Mechs, 7 Cloud Rays, 7 Sky Gliders |
| 6 | 4 Hover Bots, 8 Cloud Rays, 4 Storm Mechs, 6 Jet Troopers, 2 Riot Mechs |
| 7 | 5 Storm Mechs, 8 Sky Gliders, 9 Cloud Rays, 3 Riot Mechs, 7 Jet Troopers, 4 Hover Bots |

**Easy has its own list:** every count times 0.6 (the lone scouts stay), as on Skyport Docks and Hangar Nine.

**Changed from the planned waves:** the plan put every creature kind in every wave from Wave 3. The draft uses four kinds in Waves 2 to 5, so a scout report is short enough to hold in mind with the report hidden. Same total creature health.

## 6. Rules already in the game, and what is new

In the game: two roads that join, open sky no-build shapes with their message, hidden creatures and the Sentinel Lens (World 3), the Easy rule for hidden creatures, the shell rule, metal coats, scout reports with their own questions and the hide-the-report bonus, World 6 pay and kill cap, syllable tiles, tap-only runes.

New for stage 2:
- **Radar Tower:** a tower that sees hidden creatures in its ring and shoots. The seeing rule exists; the tower, its look and its card are new.
- **Cloud Ray, Storm Mech,** their Intel and Spanish. "A zap does nothing" is a full resistance to zap damage, which the Lab already reads.
- **Reading code:** the consonant-le part as a tile with its own clip (ble, dle, gle, ple, tle, zle, cle, kle), two rule cards, and speech checks for words that end in a consonant and le.

## 7. Health (draft, on the sketched roads)

Set by the smart plans and the fixed Test Plans (sections 8 and 9); the robot is the floor alarm. 2 Lab seeds for sweeps, 8 rolls for plans. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.20** (Easy list) | **0.30** | **0.32** | **0.30** |
| Smart plan A (`smart/A_draft.json`) | wins | 8 / 8, Anchor 20 (0.36 and 0.44) | 8 / 8, Anchor 20 at 0.30 and 19.5 at 0.34 (0.38: 7 / 8; 0.42: 7 / 8) | **8 / 8, Anchor 17.5** (0.28: 8 / 8, 18; 0.32: 7 / 8, 15.8; 0.34: 7 / 8, 13; 0.36: 7 / 8, 7.3). Fresh seeds: 8 / 8 at 0.30, 0.32 and 0.34 |
| Careless plan B (`smart/B_fix.json`) | 8 / 8, Anchor 17.3 (0.25: 4 / 8; 0.30: 3 / 8) | 0 / 8 at 0.26, 0.30 and 0.36 | | |
| Robot: winning plans | 94% (0.25: 92, 0.30: 88) | 71% (0.36: 64, 0.42: 58) | 42% (0.28: 52, 0.34: 38, 0.40: 23) | 22% (0.24: 46, 0.36: 6) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Easy 0.20:** the careless plan wins 8 of 8 with most of the Anchor. At 0.25 it wins 4 of 8.
- **Normal 0.30** is set with the fixed Test Plans in place of plan B (section 8). Plan B loses Normal at every health, even with a Radar Tower added: arrows and fire lose most of their bite on shells and metal coats. The robot reads 71%, one point above its band. At 0.36 the plain plans with the rays in sight won about half their games or fewer; at 0.28 most of them won.
- **Hard 0.32:** the robot is in band (42%) and plan A wins with the Anchor full or close to it.
- **Expert 0.30:** plan A wins every game with most of the Anchor left; 0.32 is the first health where it drops a game on the report seeds. **0.32 is the next step** if Mr. Scott finds Expert easy in play. The robot reads 22%, a little under its band; its best plans still win.
- Hard and Expert are close, as on Hangar Nine. Expert's other dials (fewer crystals, a stronger reader target) make it harder at a lower number.
- The numbers are lower than Hangar Nine's (0.42 on Hard and Expert) because half of this level's creature health flies, a quarter of it is hidden, and another quarter ignores zaps. The difficulty is the same: the robot's shares sit in the same bands.
- These numbers are on the sketch. Stage 1b sets them again on the traced map.

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3 on Hard 0.32** (2 seeds, `results/r3.txt`): control 42%. Without the Plasma Cannon 35, Rocket Launcher 37, Frost Totem 40, Radar Tower 40, Sonic Cannon 40, Harpoon Gun 42, Prism 42, Tesla Spire 43, Sentinel Lens 48. No tower is more than 7 points under (limit 15). **Passes.** Without the Radar Tower and the Sentinel Lens together: 17. That is the camo gate (below), and two different towers open it, so no single tower carries the level.

**Ground-hold check at full trap power** (Expert 0.30, `results/gh/gh_full.txt`): twelve walls (every road trap at its limit with its best specialty on the shared road, plus four Teslas, Prisms or Flamethrowers, with and without a Lens, a Radar Tower and two Sonic Cannons) all lose 10 of 10 with the Anchor at 0. Biggest trap share: the Fog at 14% in the Flamethrower walls (limit 35). Plan A wins 8 of 8 and its top tower is the Plasma Cannon at 36% (limit 60). **Decision: Cloud Deck gets no trap power setting** (full power). Half the level flies over every trap.

**The camo gate** (`results/v1/tp.out`): at the draft health every fixed Test Plan wins Easy (Ground heavy 6 of 8, random plans 34 of 40) and loses Normal 0 of 8, because none of them places a Radar Tower or a Lens and the rays walk past. This is the same gate Obsidian Hall has for the Smoke Phantom (Mr. Scott's Dec 16 call: hidden on Normal). The Intel cards plan skips the ray only because the Lab has no Intel entry for it yet; stage 2 adds it.

**Test Plans with the rays in sight** (`results/v1/tp_nocamo.out` at Normal 0.36, `tp_nocamo_n028.out` at Normal 0.28), to judge Normal apart from the gate:
- Normal 0.36: Last stand 7 of 8; Gravity cluster, Intel cards, Build only, Strong and weak pairs 6 of 8; Kill box and Golem trap 5 of 8; Air heavy and One of each 2 of 8; Frost ambush, Rail sniper, Two lines, Ground heavy, Counter plan and Rift max stack 0 of 8; random plans 6 of 40.
- Normal 0.28: eight plans win 8 of 8 or 6 of 8, Two lines 5 of 8, random plans 13 of 40; Frost ambush, Ground heavy and Rift max stack still lose.
- **Normal 0.30 sits between them** (Claude's call). It was not run on its own; stage 1b runs the Test Plans at the final Normal number on the traced map.
- Every fixed plan loses Hard and Expert, as on Hangar Nine and Skyport Docks.
- Alarms "required tower: Sentinel Lens and Plasma Cannon on Normal; Frost Totem, Tesla Spire and Radar Tower on Hard": the same kind of alarm as on the last two levels. Few fixed plans win, so that check leans on a short robot run. The rule 3 run above is the real test, and it passes.

## 9. Smart plans (`tools/power-plan/step9w6l3/smart/`)

- **Plan A (best style, `A_draft.json`):** the robot's best Expert plan of four seeds (seed 202). Two Harpoon Guns, one Radar Tower, two Rocket Launchers, four Plasma Cannons, a Prism, two Fogs, a Frost Totem, a Stone Golem, a Flamethrower, a Gravity Snare, a Tesla Spire, an Ember Cannon and a Cryo Cannon. Damage: Plasma 36%, Rocket 18%, Harpoon 11%, Fog 10%, Prism 10%, Radar 3%. Big blasts pass shells and do not care about the zap rule.
- The other three seeds' best plans (two with a Radar Tower, one with a Sentinel Lens in its place) won Expert 0.30 only 5 of 8 with a 95% reader, and 7 of 8 at 0.26. Stage 1b looks for a second winning style on the traced map.
- **Plan B (careless, `B_fix.json`):** Archers, Flamethrowers and Ember Cannons near the two rifts, a Rail and a Golem by the Anchor, few upgrades, no Radar, no Lens, no blast. Wins Easy, loses Normal and up. With one or two Radar Towers added (`B_radar.json`, `B_radar2.json`) it still loses Normal 0 of 8.

## 10. Reading

**Locks: consonant-le (can-dle), three middle consonants (hun-dred).**

**The teaching order (Claude's call, standard structured literacy practice):**
1. A consonant and le at the end of a word are their own part. Count back three letters from the end and split there: can | dle, ta | ble.
2. Look at the first part. If it ends in a consonant, the vowel is short (can | dle, lit | tle). If it ends in a vowel, the vowel is long (ta | ble, ti | tle). This is the open and closed rule from Hangar Nine, used again. A first part with r or a vowel team keeps the sound the student knows (mar | ble, ea | gle).
3. Three consonants in the middle: two of them stay together as a blend or a team. Split so the blend stays whole: hun | dred, mon | ster, emp | ty, sand | wich.

**Pool (checked, 0 flags in `check_decodable.py --plan` and the planned-level `word_check`):**
- Consonant-le, closed first part (21): little, middle, battle, bottle, settle, puzzle, simple, single, handle, candle, jungle, temple, angle, tumble, rumble, scramble, struggle, shuttle, throttle, topple, huddle.
- Consonant-le, open first part (7): table, cable, stable, noble, title, able, idle.
- Consonant-le, r or a vowel team in the first part (8): marble, circle, purple, startle, sparkle, eagle, needle, beetle.
- Three middle consonants (28): hundred, children, monster, complete, complex, district, extra, address, explain, conflict, extreme, empty, instant, contrast, hungry, angry, explore, explode, inspect, fortress, sentry, entry, transmit, instruct, construct, partner, surprise, sandwich.
- Runes (12, tap only): blupple, pruggle, plapple, fluddle, blibble, fladle, smible (the last two have an open first part); temfrop, snindrid, trilstot, crunblen, minplim.
- **Changed from the Dec 6 draft:** made-up word share 0.15 (DESIGN.md, Dec 17), so the pool is 64 real words and 12 runes (it was 60 and 23). Splits fixed: the draft had eag-le and need-le; the rule gives ea-gle and nee-dle. Dropped: apple, uncle, gentle, cattle, humble, bundle (to trim), contract, constant, congress, entrance (the ending says "ence"), central (soft c and a relaxed second part), pumpkin, lobster, instinct, spectrum, pilgrim, complain, concrete. Added game and sky words: rumble, tumble, scramble, struggle, shuttle, throttle, topple, huddle, startle, sparkle, purple, able, idle, beetle, sentry, entry, transmit, instruct, construct, partner, surprise, explode. empty and angry come in here, as planned at Hangar Nine.
- Left out on purpose: words with -ckle (tackle, pickle: the split falls after the ck, which breaks the count-back rule) and -stle (castle, whistle: silent t). They can come later as a note on a card.
- Runes with a real word inside were dropped (haddle, sleddle, rottle, poddle, spolstab, donspeb, banbrib, shinplup).
- Cognates (marked * in the word plan): battle, bottle, simple, temple, angle, jungle, cable, stable, noble, title, circle, eagle, monster, complete, complex, district, extra, conflict, extreme, instant, contrast, explore, explode, inspect, fortress, entry, transmit, instruct, construct, surprise.

**Tiles and sounds (for stage 2):**
- Two tiles with the split mark, as on the last two levels: can | dle, ta | ble, hun | dred. The game always shows the right split.
- The le part is the target tile for consonant-le words. It plays its own `syl:` clip, said the way it sounds in a word ("bul", "dul"). Eight clips cover the pool: ble, dle, gle, ple, tle, zle, cle, kle.
- An open first part (ta, ca, sta, no, ti, a, i) plays its `syl:` clip with the long sound, as on Hangar Nine.
- In single, jungle and angle the n says the "ng" sound before g. The Skyport Docks line covers it ("If it does not sound quite right, say it the way you know it"); the first-part clips for sin, jun and an are said the plain way.
- **Rule cards (two new, drafts):**
  - Consonant-le: "A consonant and le at the end? Count back three letters and split there. If the first part ends in a vowel, the vowel is long: ta, ble, table. If it ends in a consonant, the vowel is short: can, dle, candle."
  - Three consonants: "Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred."

**Speech:** the S-287 rule holds (both parts must be heard; relaxed vowels pass) with the S-302 rule for words that end in a vowel (empty, angry, hungry, sentry, entry). Stage 2 tests the scorer on the le ending, where the last sound is an l with almost no vowel: "can" alone must miss for candle, and a plain "candl" must pass. It also runs the saved mic tries from every older level. Runes stay tap only.

**Tap choices** (stage 2 writes the lists and runs `word_check.py`): for a consonant-le word, one choice swaps the long and short reading of the first part (table, tabble) and the other changes the consonant in the le part. For a word with three middle consonants, one choice changes a vowel and the other a consonant in the blend. The Skyport Docks rules still apply. The 4 Spanish swap sets are kept (children, sandwich; battle, bottle).

**Spanish:** Spanish has no ending like -le, so students may say "leh" for the last part; the le clips and Slow blend carry the model. The blends in the second group (dr, tr, pl, str) are familiar. 30 of the 64 words are cognates.

**Battle orders:** 48 cards, 5 a battle, 0 flags ([docs/W6-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L3-ORDERS.md); keys in `tools/battle-orders/w6l3_orders.py`). Names on the cards: the Cloud Ray is "the ray", the Storm Mech "the storm brute" (mech has ch that says k), the Radar Tower "the radar", the Rift Anchor "the beacon", the well "the open well". The level itself is "the base" on every card: the sentence checker flags "deck" as sounding too close to a word on the blocked list, and every card word can be tapped and heard alone (question 3).

**Scout reports:** six reports, World 6 question kinds, three different kinds on the cards a student sees (before Waves 2, 4 and 6), each short enough for the hide-the-report bonus. Answer words: wing, bot, jet, tank, ray, brute.

**No Rift Seal** (boss levels only).

**New clips:** the pool's words and parts (stage 2 counts them against the Studio), the 12 runes and their parts, two rule card lines, and 5 words outside the pool: beacon, check, drift, until, seek (seek is a tap choice).

## 11. Art ([docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 3)

1. **W6-L3-A map,** painted first (stage 1b): the open top deck, two rifts on the west edge, the well and two open corners showing clouds far below, and a beacon as the Anchor. 1400 x 782, under 300 KB.
2. W6-L3-B Radar Tower. 3. W6-L3-C Cloud Ray. 4. W6-L3-D Storm Mech.
5. Effects in code: the Radar Tower's ring and a slow sweep line, the faint look of a hidden ray (the Smoke Phantom's), a spark that fades when a zap hits a Storm Mech.

## 12. Prompts (written at stage 2)

1. **Code first (its own sync):** consonant-le tiles and their clips' keys, two rule cards, the speech checks above. Prewritten and tested on a scratch copy, with every built level's words checked to show no change.
2. **Words:** the pool, runes, tap choices, swap sets, Spanish meanings, clips (words, parts, choices, rule lines). Sync.
3. **World:** the traced map with its open sky, Radar Tower, Cloud Ray, Storm Mech, waves and health, Intel and Spanish, orders and scout reports. Sync.
4. **Fixes and balance** from stage 6.

## 13b. Stage 2 (Dec 20, Claude, Opus): the code, Words and World batches

**Nine prompts are ready** in [docs/archive/STUDIO-PROMPTS-ARCHIVE.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md): Code S-312 (sync), Words S-313 to S-315 (S-314 and S-315 sync), World S-316 to S-320 (S-319 and S-320 sync). Five are prewritten and tested on a scratch copy of Studio db307c4 (`studio-code/S-312`, `S-313`, `S-316`, `S-317`, `S-318`); the edit files applied in order to db307c4 give exactly the tested copy.

**Code (S-312):** `cle` and `vcccv` syllable tiles, two rule cards (lines as in section 10), lock colors and Spanish tips (drafts for the Spanish teacher review).
- **Speech, new rule:** a consonant-le word splits before the consonant of the le part, and that part counts only as well as its final l is heard. Without it "lit" passed for little (the t is shared by both parts). "can" alone misses for candle; a plain "candl" passes; the le part's weak vowel is relaxed. `vcccv` words that end in a vowel (empty, angry, entry) use the S-302 rule. Every built level's words score the same, and 1,551 replayed mic lines (4 fixture sets, plain, grace and Spanish) are unchanged. No saved le tries exist yet, so the le rule is untested on a real mic.

**Words (S-313 to S-315):** the 64 words and 12 runes from section 10, made by `tools/studio-tests/w6l3_list.py`. **One change: humble replaces rumble** in the pool (tiles hum | ble, cognate humilde), because the part "rum" is caught by the classroom-safe check; rumble stays as a whole word on one order card and gets its own clip (S-319). The same swap is made in `docs/word-plan.json` and `docs/WORD-PLAN.md`. Planned-level word check 0 flags; `check_decodable.py --plan` passes; tap choice check 0 flags (152 choices, 102 parts). Clips: 163 words, runes and parts and 2 rule lines (S-314); 152 choices (S-315). Until S-317 the level borrows Hangar Nine's map.

**World (S-316 to S-320):** the Radar Tower, Cloud Ray and Storm Mech (planned numbers), the traced map with the beacon no-build, 1,100 tower spots, the waves and health from `waves_traced.json`, 48 orders and 6 scout reports, 5 new clips, and the looks.
- **The Radar Tower in the game** runs the Archer Tower's code (as the Sentinel Lens does) with `detects: true`, so the game's seeing rule and the Lab's are the same code path. Its bolt does plain damage.
- **The Anchor badge** goes above the crystal in S-317 (the beacon sits low, as on Hangar Nine before S-311).
- **Card clips:** beacon, check, drift, rumble and seek (S-319). until is no longer on any card.
- **Answer list note:** "brute" in the shared scout answer list still names the World 4 Barnacle Brute; nothing reads that list (the pictures come from each report's own list), so it is left alone and "ray" is added.
- **Lab on the built level** (`BUILT=1`, `tools/power-plan/step9w6l3/results/built/`): plan A Expert 8 of 8 with a 95% reader (Anchor 20), Hard 8 of 8 (Anchor 20), Normal 8 of 8; plan B Easy 8 of 8 (Anchor 16.8), Normal 0 of 8; plan C Expert 7 of 8 (Anchor 13.8). Every number equals stage 1b.
- **Browser** (`tools/studio-tests/w6l3/w6l3_play.py`): 32 of 32 at 1366 x 768 and 1093 x 614 (map, holes, beacon, plan A spots, the ray hidden on Normal and seen inside a Radar ring, the Radar hits it alone, the ray seen on Easy, the zap-proof Storm Mech, waves 1 and 2 on Normal and Easy, the bonus card path and its pay, a Battle Order). The low sky corner sits under the Rift Locks bar, so the game refuses it with "Keep HUD clear" first. `s316_318.test.mts` 6 of 6.
- **Older levels:** golden plans for Hangar Nine, Skyport Docks and Titan Forge: 0 plans moved.

Not tested: audio, the real mic, the speech worker (blocked from Claude's computer), a Chromebook. The ground-hold check was not rerun (stage 1b passed it on the same map, waves and health).

## 13. Questions for Mr. Scott

**Answered Dec 20: yes to all three** (section 14).

1. **The map.** My pick: keep it as sketched, a ring of deck around one big open well, with the two roads on opposite sides until they join near the end. The puzzle is where the Radar Tower's ring falls. The other way: move the roads closer so one Radar Tower covers both, which makes the level simpler and the new tower less of a choice.
2. **Hidden rays on Easy.** My pick: the Cloud Ray is plainly visible on Easy and hidden on Normal and up, the same rule as the Pirate Wraith and the Smoke Phantom. The other way: hidden on every difficulty, so Easy also needs a Radar Tower.
3. **The word "deck".** The checker flags "deck" as sounding too close to a blocked word, so no card says it; cards call the level "the base". The level's title is still Cloud Deck. My pick: keep the title, since a title is never a tap choice and the word itself is plain. The other way: rename the level (for example Cloud Terrace is not readable yet; "Cloud Top" or "Sky Ring" are). Your call, since you know how your students would take it.
4. **Paint the map** when you have AI Studio time (the request is in the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), W6-L3-A). Nothing else waits on you.

Decided without asking (reading and balance are Claude's call): the pool and its changes; the count-back-three rule and the ea-gle and nee-dle splits; no -ckle or -stle words; two rule cards; runes tap only; the names on the cards ("the ray", "the storm brute", "the beacon", "the base"); the Radar Tower as a helper that also shoots; the ray and the Storm Mech alone first; only World 6 machines in the waves; four creature kinds in Waves 2 to 5; an Easy wave list at 0.6; the draft health; no trap power setting.

## 14. Mr. Scott's answers (Dec 20)

Yes to all three, and the map is painted and synced (Studio db307c4).
1. **The map** stays as sketched: a ring of deck around one open well, the two roads on opposite sides until they join near the end.
2. **The Cloud Ray** is plainly visible on Easy and hidden on Normal and up (as the Pirate Wraith and the Smoke Phantom).
3. **The title** stays Cloud Deck. Cards still say "the base", never "deck".

The World prompt at stage 2 tells AI Studio to add these to the "Mr. Scott's decisions" section of its BUILD.md.
