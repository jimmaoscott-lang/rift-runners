# Level brief: W6-L4 Storm Gantry (World 6, level 4)

Written December 20, 2026 (Claude, Opus). Stage 1 of [docs/LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md). Cloud Deck was closed on play the same day ([Test 146](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md)) and Mr. Scott said the 6 S-325 clips sound right. Studio checked at 2465d63, read only. Tools and raw results: `tools/power-plan/step9w6l4/` (README there). Map picture: [docs/W6-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-map-sketch.png). Orders, scout reports and Intel text: [docs/W6-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-ORDERS.md). Art: [docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 4.

## Where the level stands

| Part | State |
|---|---|
| Words, runes | Pool in `docs/word-plan.json` (W6-L4) rewritten at made-up word share 0.15: 64 real words (43 long words, 14 two-part words with two vowels that split, 7 long words with a vowel split inside), 12 runes (all tap only), 4 Spanish swap sets, 0 flags in both checkers. Locks: three or more syllables, V/V. |
| Map | **Painted and traced (section 1b, Dec 20).** Health unchanged on the real map. |
| Tower and creatures | Missile Silo and Airship at their planned numbers. Gun Drone at its planned numbers, with its "shoots defenders" rule written for the first time (sections 3 and 4). |
| Waves and balance | Draft waves; draft health on the sketch: Easy 0.22, Normal 0.36, Hard 0.34, Expert 0.29. |
| Checks | On the sketch: rule 3 passes on Hard (worst tower 9 under, limit 15). Ground-hold check passes at full trap power. A field of Missile Silos alone loses every game. |
| Reading text | 48 orders, 6 scout reports, Intel and tower card text: 0 flags. 8 new clip words outside the pool. |
| Prompts | Stage 2, after the map is painted and traced. |

Nothing was built or played in a browser this session. Every number is a Lab run on the sketch, on a scratch copy. The Gun Drone's rule is new code that exists only on that scratch copy. Not tested: audio, the real mic, a Chromebook.

## 1. Map: a steel frame with one cross beam

Storm Gantry is the top of a great steel crane frame, high in a storm sky. Both rifts open at the top edge. Road A comes down the west side of the frame and road B down the east side. Then both roads walk the same cross beam in the middle, in opposite directions: creatures from rift A walk it west to east, creatures from rift B east to west, passing each other. Each road then comes down the far leg, and the two meet at the foot of the frame. One road runs from the foot round a last loop to the Rift Anchor, a storm rod.

- Road A (fractions of width and height): rift (0.36, 0.03), south to (0.36, 0.36), east along the cross beam to (0.64, 0.36), south to (0.64, 0.66), west to the join (0.50, 0.66).
- Road B: rift (0.64, 0.03), south to (0.64, 0.36), west along the cross beam to (0.36, 0.36), south to (0.36, 0.66), east to the join (0.50, 0.66).
- The one road: (0.50, 0.66), south to (0.50, 0.78), east to (0.82, 0.78), south to (0.82, 0.91), west to the Anchor (0.60, 0.91). Warden at (0.50, 0.95).
- **Open sky (no tower of any kind), three areas:** the north-west corner, from the left edge to 0.24 wide and from the top to 0.26 high; the north-east corner, from 0.76 wide to the right edge and from the top to 0.26 high; the low south-west corner under the Rift Locks bar, from the left edge to 0.30 wide and from 0.80 high to the bottom. Same message as the other World 6 levels: "No tower can stand in open sky".
- **No bridges.** A road defender can sit anywhere on the road.
- **Coverage score 0.91** (target 0.9 to 1.1). Roads 2,167 and 2,154 px, about the same as Cloud Deck. 44% of each is the one road after the foot; the cross beam is another 18% that every creature walks. Longest straight run 20%. About 1,570 legal spots on the sketch grid.
- **Two strong areas:** inside the last loop, around (0.69, 0.81), and the floor inside the frame just above the foot, around (0.56, 0.57), where a tower reaches the cross beam and both legs.
- **This level's map idea:** it is the first map where the two roads meet, part and meet again. Every creature crosses the beam, so the floor inside the frame is the best ground on the map. It is also where every Gun Drone flies past. The student has to choose: build close to the beam and get jammed, build a step back with longer reach, or put a Missile Silo on the far floor to the west or east, where no drone comes.
- **Rifts at the top** are new for World 6 (Skyport Docks had them west and east, Hangar Nine and Cloud Deck on the west).
- Tries (`m1.json` to `m4.json`, scores in the `.out` files): 48 sketches with the two legs running apart all the way to the Anchor scored 0.59 to 0.81, because no tower could see both. 36 with the legs closer scored up to 0.91, but the roads were short (1,450 to 1,600 px) with one straight run of over a third. 32 with the legs joining at a foot and the rifts on the sides scored 0.72 to 0.80 with roads of 2,450 to 2,800 px. 32 with the rifts at the top scored 0.74 to 1.10. The chosen one is try 6 of `m4.json` with the two open top corners added (`map.json`, score 0.91).

## 1b. Stage 1b: the traced map (Dec 20, Claude, Opus)

Mr. Scott answered **yes to all three questions** (section 13): the map as sketched with the shared cross beam, the 2 second jam, and the creature's name is now **Hornet Drone**. He painted the map and banked the three sprites (Studio 8e2a4af, art only: the map 1400 x 782, 179 KB; Missile Silo, Airship and the hornet at 512 x 512). The sprites match their art requests; the hornet reads as a machine and looks nothing like the player's drones.

- **The painting follows the sketch; no redo.** Same shape and the same order of turns. The legs stand a little wider (0.33 and 0.67 of the width; sketch 0.36 and 0.64) and the cross beam sits higher (0.275 of the height; sketch 0.36). The foot, the stem, the lower run and the last loop are within 0.01. The road ends at the storm rod's base, at 0.686 of the width (sketch 0.60).
- **Traced roads** (painting px): rifts (460, 42) and (938, 42); cross beam y 215; legs x 460 and 938; foot run y 516; stem x 700; lower run y 611; east down x 1148; bottom run y 713; Anchor (960, 713). Both roads 2,237 px, worst turn 78 degrees in 20 px (limit 180).
- **Open sky:** the three corners as painted (north-west to x 362 and y 277, north-east from x 1058 and to y 287, the low corner to x 484 from y 624). The storm rod's base and mast are a no-build shape. Ten prop spots (hook rails, rope coils, crates, bollards, the winch, rails) are cut from the tower ground.
- **1,363 tower spots, all on deck** (picture: [docs/W6-L4-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-map-traced.jpg)). Warden at (0.56, 0.93), west of the rod.
- **Coverage score 0.87** (sketch 0.91; target 0.9 to 1.1). The wider frame means a tower inside it sees a little less of both legs. It is just under the target and every plan below still holds, so the map stays.
- **One look for Mr. Scott's eye in the game:** the storm rod's mast is painted across the lower road run, so creatures on that run will walk over the mast. If that looks wrong once the level is built, the fix is a small repaint (a shorter mast). Nothing in the balance depends on it.

**Health on the real map is unchanged: Easy 0.22, Normal 0.36, Hard 0.34, Expert 0.29.** Raw results: `tools/power-plan/step9w6l4/results/traced/`.

| | Easy 0.22 | Normal 0.36 | Hard 0.34 | Expert 0.29 |
|---|---|---|---|---|
| Plan A (`smart/A_traced.json`, no buy had to move) | 8 / 8, Anchor 20 | 8 / 8, Anchor 15.8 | 8 / 8, Anchor 19.3 | **8 / 8, Anchor 20** (0.31 and 0.33: 20; 0.37: 8 / 8, 19.3) |
| Plan C, no Silo (`smart/C_traced.json`) | | | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 (0.33: 6 / 8) |
| Third style (four Plasma Cannons, one Silo) | | | | 8 / 8, Anchor 20 (0.33: 8 / 8, 19) |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 15.8 (0.20: 16.8; 0.25: 6 / 8; 0.30: 3 / 8) | 0 / 8 (0.30: 0 / 8) | | |
| Robot: winning plans | 99% | 61% (0.34: 63) | 40% | 30% (0.31: 22) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- The robot is in its band on Normal, Hard and Expert. Easy stays above the band, as on the sketch and on Skyport Docks; the careless plan sets Easy.
- **Expert 0.33 is still the tested next step** if Expert plays easy (plan A 8 of 8 with a full Anchor).
- **Ten Silos alone** lose Expert 0 of 8, with or without a Radar Tower. No field limit.
- **Rule 3 on Hard 0.34** (2 seeds): control 40%. Without the Plasma Cannon 30, Sonic Cannon 37, Frost Totem 40, Rocket Launcher 40, Missile Silo 41, Harpoon Gun 42, Radar Tower 43, Tesla Spire 43; Radar and Lens both out 30. Worst 10 under (limit 15). **Passes.** The Plasma Cannon stays on the watch list for stage 6.
- **Ground-hold check at full trap power:** all 12 walls (moved to legal deck) lose 10 of 10 with the Anchor at 0; biggest trap share 16% (Shock Trap, limit 35); plan A 8 of 8, Anchor 20, top tower Missile Silo 33% (limit 60). **Passes. No trap power setting.**
- **Test Plans at Normal 0.36** (the run stage 1 did not have): every fixed plan wins Easy except Kill box (1 of 8) and loses Normal, except Intel cards (8 of 8 on Normal, 1 of 8 on Hard, 3 of 8 on Expert). Random plans 35 of 40 on Easy, 3 of 40 on Normal. The Normal losses are the camo gate, as on Cloud Deck: a plan with no Radar Tower and no Lens lets the rays through. With the rays in sight at the same health, Frost ambush, Gravity cluster, Intel cards and Rift max stack win Normal 8 of 8, Build only 7 of 8, Last stand 6 of 8, and random plans win 12 of 40, so Normal 0.36 is fair apart from the gate. Alarms: "required tower: Frost Totem on Hard" (rule 3 shows 0 under), the unused-tower list, and the two "no Intel entry" warnings that stage 2 removes.

**Next:** stage 2 (the code, Words and World batches) on this map.

## 2. How the openings come in

Both rifts from Wave 1; groups split between rift A and rift B. The first Gun Drone comes alone at the end of Wave 1 from rift A. The first Airship comes alone at the end of Wave 2 from rift B (a new problem appears alone first).

## 3. New tower: the Missile Silo

| | Cost | Damage a hit | Reach | Shots a second | Blast |
|---|---|---|---|---|---|
| Level 1 | 200 | 72 | the whole map | 0.3 | 2.4 |
| Level 2 | +135 | 104 | the whole map | 0.3 | 2.4 |
| Level 3 | +200 | 144 | the whole map | 0.3 | 2.4 |
| Specialty A **Cluster Missiles** | 270 | 144 | the whole map | 0.3 | 3.6 |
| Specialty B **Bunker Missiles** | 270 | 271 | the whole map | 0.27 | 1.8 |

- **What it does:** it can stand anywhere on the floor and hit a creature anywhere on the map, ground or air, with a blast that also hurts everything close to the target. It fires about once every three seconds, the slowest tower in the game. Both specialties open with the tower. No limit on the field.
- **Its blast is plain damage** (Claude's call): a metal coat cuts it, and a blast passes a shell, as for the Rocket Launcher and the Plasma Cannon. It cannot aim at a hidden Cloud Ray until a Radar Tower or a Sentinel Lens sees it.
- **The planned numbers are unchanged. One thing is decided here:** the locked plan's Lab fought the Silo as a one-target shot and ignored its blast number. With the blast, as the tower is described, a Lab run on Hard gives 54% winning plans against 51% without it (2 seeds), so the level's difficulty is the same either way. The brief uses the blast, which is what the two specialties are named for.
- **It is a helper that a whole plan can lean on, and no plan needs it.** In plan A five Silos deal 29% of the damage. A plan with no Silo at all also wins Expert 8 of 8 (section 9). Ten Silos with nothing else lose Expert 0 of 8 by Wave 3, and still lose with a Radar Tower added: the Silo is too slow to stop a pack alone.
- **Why it belongs on this level:** it reaches an Airship while the ship is still far from the storm rod, and no Gun Drone can reach a Silo that stands back from the road.
- Card text (checked): "Set it far from the road. It can hit a target at the far end of the map. It is slow, but the blast is big." Cluster Missiles: "A wide blast. It can hit a whole pack." Bunker Missiles: "A huge blast for a giant target."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Airship** | 1,300 | 0.6 | flies, slow, metal coat (30% off every hit); when it is shot down, 3 Jet Troopers drop out where it was | 6 / 25 / 18 | 1.2 |
| **Gun Drone** | 220 | 1.6 | flies, quick; jams the nearest tower beside the road | 2 / 6 / 18 | 1.0 |

- Planned numbers, unchanged. The game already has a creature that splits when it dies, so the Airship needs no new rule.
- **The Gun Drone's rule (new, Claude's draft):** every 6 seconds a Gun Drone jams the closest tower within 3.5 of it (a little less than an Archer Tower's reach). A jammed tower does nothing for 2 seconds. It never jams a road defender (Spike Pit, Fog, Shock Trap, Golem, Gravity Snare, Sonic Cannon), and it skips a tower that is already jammed. The Lab already has this kind of stop: the Frostfang Wyrm's Frost Breath freezes a tower the same way.
- **How much it costs the player:** with the jam switched off, Hard goes from 54% winning plans to 59% (2 seeds). It is a nudge toward setting towers back, and the Lab shows it does not decide a game alone. The feel is Mr. Scott's call (question 2).
- **The problem this level teaches:** where a tower stands. The Airship is slow and tough, and the three Jet Troopers inside it are fast, so a ship that is shot down beside the storm rod is three jets at the door. A ship shot down at the cross beam leaves them a long road to run. The Gun Drone punishes a tower that hugs the road.
- Airships and the jets they carry are 32% of the level's creature health, Gun Drones 18%, Cloud Rays 8%, Storm Mechs 15%, Riot Mechs 14%. All fliers together are 63% (Cloud Deck: 50%).
- **Names on the cards:** the Airship is "the airship". The Gun Drone is "the hornet": cards avoid the word "gun", and "drone" would be mixed up with the player's own Drone Bay (question 3).
- Intel cards (checked; World 6 keeps intel audio off, the teacher read-aloud setting still works):
  - Airship: "A giant ship that can fly. It is slow and has a metal coat. Shoot it down, and each jet in it will drop to the road. Hit it far from the base."
  - Gun Drone: "A little robot that can fly fast. It will sting a cannon near the road and jam it for a moment. It can not jam a trap on the road."

## 5. Waves (draft, `tools/power-plan/step9w6l4/waves_draft.json`)

Seven waves at the locked wave health (1.0 to 2.6), counts scaled so the seven waves carry the same total creature health as the locked plan (an Airship counted with its three jets). Start 700 crystals (planned), Anchor 20. No wave starts with the same creature as the wave before. Only World 6 machines come.

| Wave | Creatures (in order) |
|---|---|
| 1 | 7 Sky Gliders, 4 Hover Bots, then 1 Gun Drone alone (rift A) |
| 2 | 4 Jet Troopers, 3 Gun Drones, 2 Storm Mechs, then 1 Airship alone (rift B) |
| 3 | 1 Airship, 5 Gun Drones, 4 Cloud Rays, 2 Riot Mechs |
| 4 | 6 Gun Drones, 3 Storm Mechs, 1 Airship, 5 Hover Bots |
| 5 | 3 Riot Mechs, 1 Airship, 6 Cloud Rays, 7 Gun Drones |
| 6 | 4 Storm Mechs, 2 Airships, 8 Gun Drones, 5 Jet Troopers, 3 Riot Mechs |
| 7 | 2 Airships, 9 Gun Drones, 6 Cloud Rays, 5 Storm Mechs, 5 Hover Bots, 4 Riot Mechs |

**Easy has its own list:** every count times 0.6 (the lone scouts stay), as on the other World 6 levels.

**Changed from the planned waves:** the plan put six creature kinds in every wave from Wave 3 and made fliers 78% of the health once the jets inside the Airships are counted. The draft uses four kinds in Waves 2 to 5, so a scout report is short enough to hold in mind with the report hidden, and it trades some Airships for Storm Mechs and Riot Mechs, so road defenders still have work. Same total creature health. Cloud Rays stay in three waves, so the Radar Tower from Cloud Deck still matters.

## 6. Rules already in the game, and what is new

In the game: two roads that join, open sky no-build shapes with their message, hidden creatures with the Radar Tower and Sentinel Lens, metal coats, the shell rule, the zap-proof Storm Mech, a creature that splits when it dies, scout reports with their own questions and the hide-the-report bonus, World 6 pay and kill cap, syllable tiles, tap-only runes.

New for stage 2:
- **Missile Silo:** a tower with whole-map reach, a slow shot and a blast. The Lab fights it with the Rocket Launcher's code and its own numbers; the game needs the tower, the missile's flight and its look.
- **Airship,** its Intel and Spanish. The split rule exists.
- **Gun Drone and the jam:** new rule in the game and the Lab (prewritten at stage 2 from the scratch version in `tools/power-plan/step9w6l4/simpatch.py`), plus a clear sign on a jammed tower: dimmed, with a small badge and the word "Jam", so color is never the only signal.
- **Two roads on one beam in opposite directions:** the Lab runs it today (each road is its own path). Stage 1b checks the game draws creatures passing each other cleanly on the painted beam.
- **Reading code:** three and four syllable tiles with split marks, part clips, two rule cards, the speech check for words with three or more parts and for two vowels that split.

## 7. Health (draft, on the sketched roads)

Set by the smart plans and the fixed Test Plans (sections 8 and 9); the robot is the floor alarm. 2 Lab seeds for sweeps, 8 rolls for plans. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.22** (Easy list) | **0.36** | **0.34** | **0.29** |
| Smart plan A (`smart/A_draft.json`) | wins | 8 / 8, Anchor 15 (0.38 and 0.44: same) | 8 / 8, Anchor 19.5 (0.38: 19.3) | **8 / 8, Anchor 20** (0.31 and 0.33: 20; 0.37: 19; 0.41: 7 / 8, 14.3). Fresh seeds: 8 / 8, Anchor 20 at 0.29 and 0.33 |
| Plan C, no Silo (`smart/C_draft.json`) | | | 8 / 8, Anchor 18 | 8 / 8, Anchor 20 (0.31: same; 0.33: 7 / 8, 16.5) |
| Careless plan B (`smart/B_draft.json`) | 8 / 8, Anchor 18.5 (0.20: 19.3; 0.25: 17.3; 0.30: 5 / 8; 0.40: 1 / 8) | 0 / 8 at 0.30, 0.36 and 0.38 | | |
| Robot: winning plans | 100% (0.30: 99, 0.40: 96) | 66% (0.26: 94, 0.34: 79, 0.38: 64, 0.44: 52) | 46% (0.32: 53, 0.36: 41, 0.40: 23) | 29% (0.28: 32, 0.31: 20, 0.34: 11) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Easy 0.22:** the careless plan wins 8 of 8 with most of the Anchor. At 0.30 it wins 5 of 8. The robot reads 100%, above its band, and stays at 96% even at 0.40, so health is not the lever on Easy here (the same thing Skyport Docks showed). The careless plan sets the number.
- **Normal 0.36** is set with the fixed Test Plans (section 8) and the robot (66%, in band). Plan B loses Normal at every health: arrows and fire lose most of their bite on shells and metal coats, and it has nothing that sees a Cloud Ray.
- **Hard 0.34:** the robot is in band (46%) and plan A wins with almost all of the Anchor.
- **Expert 0.29:** the robot is at the top of its band (29%), and three different plans win 8 of 8. Plan A keeps winning up to 0.37, so **0.33 is the tested next step** if Mr. Scott finds Expert easy in play (plan A 8 of 8 with a full Anchor on both seed sets; the plan with no Silo wins 7 of 8 there).
- The numbers fall from Normal to Expert, as in the locked plan (0.40, 0.37, 0.35): Hard and Expert are made harder by their other dials (fewer crystals, a stronger reader target).
- These numbers are on the sketch. Stage 1b sets them again on the traced map.

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3 on Hard 0.34** (2 seeds, `results/r3.txt`): control 46%. Without the Plasma Cannon 37, Missile Silo 41, Rocket Launcher 41, Frost Totem 42, Sonic Cannon 44, Prism 45, Radar Tower 45, Sentinel Lens 46, Harpoon Gun 47, Tesla Spire 48. No tower is more than 9 points under (limit 15). **Passes.** Without the Radar Tower and the Sentinel Lens together: 37 (9 under). The Cloud Rays are a small share here, so the camo gate is soft on Hard for the robot.

**Ground-hold check at full trap power** (Expert 0.29, `results/gh/gh_full.txt`): twelve walls (every road trap at its limit with its best specialty on the one road, plus four Teslas, Prisms or Flamethrowers, with and without a Lens, a Radar Tower and two Sonic Cannons) all lose 10 of 10 with the Anchor at 0. Biggest trap share: the Fog at 15% in the Flamethrower walls (limit 35). Plan A wins 8 of 8 and its top tower is the Missile Silo at 29% (limit 60). **Decision: Storm Gantry gets no trap power setting** (full power). Almost two thirds of the level flies over every trap.

**A field of Silos** (`smart/S_silos.json`, `S_silos_radar.json`): ten Missile Silos on the far west floor, bought and raised as crystals allow, lose Expert 0 of 8 by Wave 3 or 4 and Hard 0 of 8, with or without a Radar Tower. So the whole-map tower cannot hold the level alone, and it needs no limit on the field.

**Test Plans** (`results/tp.out` at Normal 0.38, `tp_nocamo.out`, `tp_n030.out`, `tp_nocamo_n030.out`):
- With the rays hidden, at Normal 0.38 every fixed plan wins Easy (Ground heavy 0 of 8: two thirds of the level flies) and loses Normal 0 of 8, except Intel cards (8 of 8). Random plans 30 of 40 on Easy, 3 of 40 on Normal. That is the camo gate again: a plan with no Radar Tower and no Lens lets the rays through.
- **With the rays in sight, to judge Normal apart from the gate:** at 0.38 five plans win 7 or 8 of 8 and random plans win 8 of 40; at 0.30 thirteen of fifteen plans win 6 of 8 or more and random plans win 16 of 40. **Normal 0.36 sits between them** (Claude's call), where the robot reads 66%. It was not run with the Test Plans on its own; stage 1b runs them at the final Normal number on the traced map.
- Every fixed plan loses Hard and Expert (Intel cards 1 of 8 on Hard), as on the other World 6 levels.
- Build only wins Easy 8 of 8, as on Cloud Deck and Skyport Docks; the tool marks it. Not changed (Claude's call).
- Alarms "too strong alone: Plasma Cannon on Hard (6 of 8)" and "required tower: Frost Totem, Rocket Launcher and Radar Tower on Hard": the rule 3 run above is the real test and it passes (Plasma 9 under, the others 5 or fewer). Watch the Plasma Cannon at stage 1b. The two "no Intel entry" warnings go away when stage 2 adds the Airship's and the Gun Drone's Intel.

## 9. Smart plans (`tools/power-plan/step9w6l4/smart/`)

- **Plan A (best style, `A_draft.json`):** the robot's best Expert plan of four seeds (seed 202). Five Missile Silos, three Rocket Launchers, two Tesla Spires, two Plasma Cannons, two Sonic Cannons, a Frost Totem, a Harpoon Gun, a Radar Tower, a Stone Golem and a Fog. Damage: Silo 29%, Rocket 23%, Tesla 20%, Plasma 12%, Harpoon 7%.
- **Plan C (second style, no Silo, `C_draft.json`):** the robot's seed 101 plan. Four Rocket Launchers, two Plasma Cannons, a Frost Totem, a Sentinel Lens, a Flamethrower and a Prism. Damage: Rocket 45%, Plasma 42%. Wins Expert 8 of 8.
- A third style (seed 404: four Plasma Cannons with one Silo) wins Expert 8 of 8 at 0.29 and at 0.33. Seed 303's plan (five Rockets, two Harpoons) wins 4 of 8.
- **Plan B (careless, `B_draft.json`):** Archers, Flamethrowers and Ember Cannons right beside the roads from the rifts to the beam, a Rail and a Golem by the storm rod, few upgrades, no Radar, no Lens, no blast tower. Wins Easy, loses Normal and up.

## 10. Reading

**Locks: three or more syllables (fan-tas-tic), V/V (li-on).**

**The teaching order (Claude's call, standard structured literacy practice):**
1. A long word is more parts, read the same way. Find the vowels. Split with the rules already taught, one split at a time from the left: two consonants between vowels (fan | tas | tic), one consonant (vol | ca | no), consonant-le (ex | am | ple). Read each part, then put them together.
2. Say it the way you know it. In a long word one part is said strongly and the others go soft and quick, so an | i | mal read part by part sounds stiff. The Skyport Docks line already teaches the fix ("If it does not sound quite right, say it the way you know it"), and this level leans on it. A vowel alone in the middle (an | i | mal, en | e | my) is said soft and quick.
3. Two vowels side by side that are not a team: split between them, and the first one is long (li | on, di | et, po | em, cru | el). The student already knows the teams (ai, ea, oa, oi, ou and the rest); pairs such as io, ia, ie in quiet, ue in fuel, eo and ea in video and idea are the ones to split.
4. In a long word, i before another vowel can say "ee" (ra | di | o, stu | di | o, au | di | o). Three words carry this note. Spanish reads these the same way, so it is a bridge for Spanish speakers.

**Pool (checked, 0 flags in `check_decodable.py --plan` and the planned-level `word_check`):**
- Long words, closed and r parts (18): fantastic, magnetic, electric, intercept, interrupt, internet, disaster, establish, different, difficult, important, understand, underground, remember, propeller, afternoon, asteroid, helicopter.
- Long words with an open part (17): gigantic, robotic, volcano, tornado, skyscraper, overload, overhead, animal, enemy, family, energy, president, document, benefit, capital, hospital, generate.
- Long words that end in silent e, a team or r (7): satellite, altitude, hurricane, navigate, calculate, engineer, volunteer. With consonant-le (1): example.
- Two vowels that split, two parts (14): lion, diet, quiet, giant, poem, poet, cruel, fuel, duel, neon, riot, ruin, fluid, react.
- Two vowels that split inside a long word (7): video, idea, violin, pioneer; radio, studio, audio (the "ee" note).
- Runes (12, tap only): blinfatep, mostivun, fradmulesh, zinkodeb, trelbazom, cruntifesp, skentivap, plomperist; voem, fliad, griom, bruen.
- **Changed from the Dec 6 draft:** made-up word share 0.15 (DESIGN.md, Dec 17), so the pool is 64 real words and 12 runes (it was 61 and 24). Dropped: the four month names (they need capitals), however, together, several, general, federal, personal, industry, average and positive (the endings say "ij" and "iv"), medical, evidence and conference (the ending says "ence"), committee, property, strategy, significant, consider, develop, element, festival, media, patriot, museum, stadium, piano, client, trial, create. Added sky and game words: gigantic, magnetic, electric, robotic, intercept, interrupt, internet, disaster, remember, propeller, skyscraper, helicopter, satellite, asteroid, altitude, hurricane, tornado, volcano, underground, overload, overhead, navigate, calculate, generate, engineer, volunteer, pioneer, poet, duel, neon, riot, ruin, fluid, react, audio.
- **Left out on purpose:** words that are a known word plus -er (defender, invader, commander, computer). The sentence checker holds endings for World 7, and these would teach -er as a guess. propeller and skyscraper stay: neither splits into a word the student knows plus -er by the rules taught. trial and dial are out: the analyzer cannot fit "ial" to its sound, and many people say them in one beat. create is out of the pool only because the word plan tool files it under the flex.
- hospital is split hos | pit | al (the flex from Hangar Nine: the i is short, so the part closes).
- No rune has a real word as one of its parts.
- Cognates: 53 of the 64 (marked * in [docs/WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md)).
- **riot** is in the pool, so the Riot Mech's name is now a word the student can read. Cards still call it "the tank".

**Tiles and sounds (for stage 2):**
- Three tiles with split marks (fan | tas | tic), four for helicopter (hel | i | cop | ter). The game always shows the right splits.
- Each part plays its own `syl:` clip. A part is said the way it sounds in the word when it is a vowel alone in the middle (the i in animal, the e in enemy) or the "ee" i in radio; every other part is said as it is spelled, as on Skyport Docks. Slow blend: part, part, part, then the whole word.
- For a two-vowel word the target is the split between the vowels (li | on).
- **Rule cards (two new, drafts):**
  - Long words: "A long word? Find the vowels. Split the word into parts with the rules you know. Read each part, then put them together: fan, tas, tic, fantastic. A vowel alone in the middle can be soft and quick: an, i, mal, animal."
  - Two vowels: "Two vowels side by side that are not a team? Split between them. The first vowel is long: li, on, lion. In a long word, i before a vowel can say ee: ra, di, o, radio."

**Speech:** the S-287 rule (every part must be heard; relaxed vowels pass) is extended at stage 2 from two parts to three and four. Stage 2 tests that "fantas" alone misses for fantastic and that a plain, natural "animal" passes. For two vowels that split it tests that "line" misses for lion and "quite" misses for quiet. **One thing to settle at stage 2:** many people say fuel, cruel, duel and poem in one beat ("fyool", "pome"). That is a correct reading, so the mic must accept it; if the scorer cannot, those four become tap only or leave the pool. No saved mic tries exist for any of these words. Runes stay tap only.

**Tap choices** (stage 2 writes the lists and runs `word_check.py` and `choice_check.py`): for a long word, one choice changes a vowel in one part and the other changes a consonant at a split. For two vowels that split, one choice reads the pair as a team or drops a vowel (quiet: quite) and the other changes a consonant. The Skyport Docks and Cloud Deck rules still apply (no choice that changes only a relaxed vowel, no voicing-only change between consonants). The 4 Spanish swap sets are kept (establish; benefit, video, violin).

**Spanish:** 53 cognates, the most of any level so far, and most keep their Spanish shape (animal, hospital, capital, radio, video, idea). Two things differ. Spanish says io and ia in one beat (ra-dio), where English splits them; the tiles show the split. And English moves the strong beat (AN-i-mal against a-ni-MAL), so the whole-word clip after Slow blend carries the model.

**Battle orders:** 48 cards, 5 a battle, 0 flags ([docs/W6-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-ORDERS.md); keys in `tools/battle-orders/w6l4_orders.py`, keys and choices 0 flags). Names on the cards: "the airship", "the hornet", "the silo", "the storm rod" or "the rod", "the gantry" or "the base", "the cross beam". No card says "gun", "tower", "mech", "missile" or "drone".

**Scout reports:** six reports, World 6 question kinds, three different kinds on the cards a student sees (before Waves 2, 4 and 6), each short enough for the hide-the-report bonus. Answer words: jet, bot, tank, ray, brute, airship, hornet.

**No Rift Seal** (boss levels only).

**New clips:** the pool's words and parts (stage 2 counts them against the Studio), the 12 runes and their parts, two rule card lines, and 8 words outside the pool: hornet, silo, gantry, buzz, fix, until, whole, lose. The words sound pack was 32.6 MB of the 50 MB file limit at Test 143; stage 2 measures it again before this level's clips go in.

## 11. Art ([docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 4)

1. **W6-L4-A map,** painted first (stage 1b): the top of a steel gantry frame in a storm sky, two rifts on the top edge, three open corners showing storm clouds far below, and a storm rod as the Anchor. 1400 x 782, under 300 KB.
2. W6-L4-B Missile Silo. 3. W6-L4-C Airship. 4. W6-L4-D Gun Drone (drawn as a machine shaped like a hornet, so it never looks like the player's own drones).
5. Effects in code: the missile's arc and burst ring (no flash), the jam mark on a tower (dimmed, badge and the word "Jam"), an Airship that sinks and lets three jets out.

## 12. Prompts (written at stage 2)

1. **Code first (its own sync):** three and four part tiles and their clips' keys, two rule cards, the speech checks above. Prewritten and tested on a scratch copy, with every built level's words checked to show no change.
2. **Words:** the pool, runes, tap choices, swap sets, Spanish meanings, clips (words, parts, choices, rule lines). Sync.
3. **World:** the traced map with its open sky, Missile Silo, Airship, Gun Drone and the jam, waves and health, Intel and Spanish, orders and scout reports. Sync.
4. **Fixes and balance** from stage 6.

## 13b. Stage 2 (Dec 20, Claude, Opus): the code, Words and World batches

**Nine prompts are ready** in [docs/archive/STUDIO-PROMPTS-ARCHIVE.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md): Code S-326 (sync), Words S-327 to S-329 (S-328 and S-329 sync), World S-330 to S-334 (S-333 and S-334 sync). Five are prewritten and tested on a scratch copy of Studio 8e2a4af (`studio-code/S-326`, `S-327`, `S-330`, `S-331`, `S-332`); the edit files applied in order to 8e2a4af give exactly the tested copy.

**Code (S-326):** `multi3` and `v_v` syllable tiles with a split mark before every part of a long word, two rule cards (lines as in section 10), lock colors and Spanish tips (drafts for the Spanish teacher review).
- **Part clips:** a vowel alone in the middle of a long word plays a soft clip (`syl:i_soft` in animal, capital, family, president, navigate, helicopter; `syl:e_soft` in enemy, benefit, telescope; `syl:u_soft` in document; `syl:o_soft` in violin, pioneer; `syl:a_soft` at the end of idea), and the "ee" i plays `syl:di_ee` (radio, studio, audio). Every other part plays as spelled, so a part like the ri in hurricane or the ti in altitude says its long sound and the student flexes to the word they know (section 28 of DESIGN.md).
- **Speech:** the S-287 two-part check now takes any number of parts. Every part must be heard; a final vowel that is not relaxed must be heard; relaxed vowels inside are not judged. For two vowels that split, the second vowel must be heard ("line" misses for lion, "quite" for quiet). **The open question from stage 1 is settled:** fuel, cruel, duel and poem pass when read in one beat ("fyool", "pome"), and "few" for fuel still misses, so all four stay speakable. `s326.test.mts` 9 of 9; every built level's 1,697 words score and sound the same; 1,551 replayed mic lines (4 fixture sets, plain, grace and Spanish) unchanged. No saved tries of these words exist, so the real mic is untested.

**Words (S-327 to S-329):** 64 words and 12 runes, made by `tools/studio-tests/w6l4_list.py`. **Three changes from section 10:** telescope (tel | e | scope, a cognate) replaces asteroid, and thunderstorm (thun | der | storm) replaces disaster, because the part "as" said alone is caught by the classroom-safe sound check; the rune druen replaces bruen, which the checker holds as a real word. Cognates are now 52. The same changes are in `docs/word-plan.json` (by `tools/power-plan/step9w6l4/mkpool.py`) and [docs/WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md); the two orders that used asteroid now use telescope. Decodable check, planned-level word check, the word check on the built words and the tap choice check: 0 flags (152 choices, 157 parts). Clips: 185 words, runes and parts and 2 rule lines (S-328); 151 choices (S-329; "rot" is already recorded). Until S-331 the level borrows Cloud Deck's map.

**World (S-330 to S-334):** the Missile Silo, Airship and Hornet Drone (planned numbers), the traced map, 1,363 tower spots, the waves and health from `waves_traced.json`, 48 orders and 6 scout reports, 9 new clips, and the looks.
- **The Missile Silo in the game** fires the Rocket Launcher's code with its own numbers (reach 30, a higher arc); the Lab fights it as an Ember Cannon shot, as it does the Rocket Launcher. A Silo 755 px away hit two flying jets with one blast in the browser.
- **The jam** is one typed rule on the creature (`jam: { range 3.5, every 6, seconds 2 }`), written the same way in the game and the Lab, from the scratch draft `simpatch.py`. A jammed tower is dimmed and wears a small badge with the word "Jam".
- **The Anchor badge** goes above the crystal in S-331 (the storm rod sits low, as on Cloud Deck).
- **Card clips:** buzz, disaster, fix, gantry, hornet, lose, silo, until, whole (S-333). disaster stays as a whole word on one order card.
- **Lab on the built level** (`BUILT=1`, `tools/power-plan/step9w6l4/results/built/`): plan A Expert 0.29 and 0.33 8 of 8 with a 95% reader (Anchor 20), Hard 8 of 8 (19.3), Normal 8 of 8 (15.8), Easy 8 of 8 (20); plan C Expert and Hard 8 of 8 (20); plan B Easy 8 of 8 (15.8), Normal 0 of 8. Every line equals stage 1b.
- **Browser** (`tools/studio-tests/w6l4/w6l4_play.py`): 31 of 31 at 1366 x 768 and 1093 x 614 (map, corners, storm rod, plan A spots, the Silo's reach and blast, the Airship's coat and its three jets, the jam on the tower beside the road and never on the Spike Pit or the far Rocket Launcher, the tower firing again after 2 seconds, Waves 1 and 2 on Normal and Easy, the bonus scout card, a Battle Order, console clean). `s330_332.test.mts` 7 of 7.
- **Older levels:** golden plans for Cloud Deck, Hangar Nine, Skyport Docks and Titan Forge: 0 plans moved.

Not tested: audio, the real mic, the speech worker (blocked from Claude's computer), a Chromebook. The ground-hold check was not rerun (stage 1b passed it on the same map, waves and health).

## 13. Questions for Mr. Scott

**Answered Dec 20: yes to all three.** The map keeps the shared cross beam, the jam is 2 seconds every 6, and the creature is named Hornet Drone (Intel card, Level Report and scout reports; cards still say "the hornet"). The map is painted (section 1b).

1. **The map.** My pick: keep it as sketched ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-map-sketch.png)), with both roads walking one cross beam in opposite directions before they join. Creatures will pass each other on that beam. The other way: each road gets its own beam, which is easier to read at a glance and loses the one spot every creature crosses.
2. **The jam.** A Gun Drone stops the nearest tower beside the road for 2 seconds, once every 6 seconds, and the tower shows a "Jam" badge while it is stopped. My pick: keep it at 2 seconds. In the Lab it costs about 5 points of winning plans on Hard, enough to notice and too little to lose a game alone. The other ways: a longer jam (3 seconds, more bite), or no jam at all, with the drone as a plain quick flier. You know how your students take a tower that stops working for a moment.
3. **The name.** Cards call the Gun Drone "the hornet", because cards do not say "gun" and "drone" is the player's own Drone Bay. My pick: rename the creature itself to **Hornet Drone** on its Intel card and in the Level Report, so the title and the cards match. The other way: keep the title Gun Drone and only the cards say "the hornet".
4. **Paint the map** when you have AI Studio time (the request is in the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), W6-L4-A). Nothing else waits on you.

Decided without asking (reading and balance are Claude's call): the pool and its changes; the four-step teaching order and the "ee" note; no known word plus -er; two rule cards; runes tap only; the names on the cards; the Silo's blast and no limit on the field; the Gun Drone never jams a road defender; the first Gun Drone and the first Airship each come alone; only World 6 machines in the waves; four creature kinds in Waves 2 to 5; an Easy wave list at 0.6; the draft health; no trap power setting.
