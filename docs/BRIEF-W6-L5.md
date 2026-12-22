# Level brief: W6-L5 Overlord Spire (World 6 boss level)

Written December 21, 2026 (Claude, Opus). Stage 1 of [docs/LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md). Storm Gantry was closed on play before this session. Studio checked at 98a714c, read only. Tools and raw results: `tools/power-plan/step9w6l5/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w6l5/README.md)). Map picture: [docs/W6-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L5-map-sketch.png). Orders, scout reports, Intel text and the Seal: [docs/W6-L5-ORDERS-AND-SEAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L5-ORDERS-AND-SEAL.md). Art: [docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 5.

## Where the level stands

| Part | State |
|---|---|
| Level number | **W6-L5 is the World 6 boss level** (`plannedLevels.ts`: Overlord Spire, the Orbital Laser, the Skyport Overlord, the Escort Gunship). The Studio already lists w6-l5 as a Rift Seal level (`readingExtras.ts`). |
| Words, runes | Pool in `docs/word-plan.json` (entry `w6-boss`): 64 real words and 12 runes, every one from W6-L1 to W6-L4, 4 Spanish swap sets, 0 flags in both checkers. Locks: the four ways to split, grouped (section 10). |
| Map | **Painted and traced (section 1b, Dec 22).** Health is set on the real map. |
| Tower and creatures | Orbital Laser at its planned numbers, with "aim at the strong one" as its default. Escort Gunship at its planned numbers. **The Overlord at 3,600 health** (planned 6,200), with a new boss rule, Escort Call (section 4). |
| Waves and balance | Draft waves with the Overlord near the end of the Final Wave and a pack of jets right behind it (**Mr. Scott's idea**, section 5). **Health on the traced map: Easy 0.20, Normal 0.42, Hard 0.38, Expert 0.38** (section 1b; the sketch draft was 0.20, 0.38, 0.33, 0.33). |
| Checks | On the traced map: rule 3 passes on Hard (worst tower 5 under, limit 15). Ground-hold check passes at full trap power. |
| Reading text | 48 orders, 6 scout reports (two texts for Wave 7), Intel and tower card text, the Rift Seal in three lengths: 0 flags. |
| Prompts | **Written Dec 22 (stage 2): S-359 to S-366** (section 12). |

Nothing was built or played in a browser this session. Every number is a Lab run on the sketch, on a scratch copy. Escort Call and the Orbital Laser's laser damage are new code that exists only on that scratch copy. Not tested: audio, the real mic, a Chromebook.

## 1. Map: down from the spire

The Skyport Overlord's spire stands at the top middle of a floating sky fortress. The rift opens in the spire's gate, and one road comes down four terraces as switchbacks to the Rift Anchor, a signal beacon, at the foot. Open sky on both flanks and beside the spire.

- Road (fractions of width and height): rift (0.50, 0.10), south to (0.50, 0.20), west to (0.30, 0.20), south to (0.30, 0.36), east to (0.70, 0.36), south to (0.70, 0.52), west to (0.30, 0.52), south to (0.30, 0.68), east to (0.50, 0.68), south to the Anchor (0.50, 0.78). Warden at (0.60, 0.80).
- **No tower of any kind:** the spire's base (0.42 to 0.58 wide, from the top to 0.08); open sky west of the spire (from the left edge to 0.42 wide, from the top to 0.14) and down the west flank (to 0.12 wide, from 0.14 to 0.80); the same, mirrored, on the east. Same message as the other World 6 levels: "No tower can stand in open sky".
- **Coverage score 1.02** (target 0.9 to 1.1). Road 2,429 px. Longest straight run 26%. About 1,350 legal spots on the sketch grid.
- **Strong area:** the middle terraces around (0.40, 0.48), where a tower reaches three switchbacks.
- **This level's map idea:** a march down from the boss's own door. Every creature passes the same middle ground three times, so the student learns to build in the middle and let the road come to the towers.
- **A finding that shaped the level:** a boss walks a fixed share of its road each second, so it crosses any road in about 37 seconds on Normal, long or short. A longer road buys no time against the Overlord. What decides the fight is how hard the towers hit it on the way (sections 4 and 7).
- Tries (`m1.json` to `m3.json`, scores in the `.out` files): 66 full-width terrace sketches ran long (3,300 to 4,700 px) and scored 0.42 to 0.81. 54 narrower ones scored 0.56 to 1.39; above 1.1 one spot reached nearly the whole road. The chosen one is a four-terrace sketch from `m2` with open sky added on the flanks (`m3`, saved as `map.json`, score 1.02).

## 1b. Stage 1b: the traced map (Dec 22, Claude, Opus)

Mr. Scott painted the map and banked the three sprites (Studio d98aaf4, art only: the map 1400 x 782, 161 KB; Orbital Laser, Escort Gunship and the Skyport Overlord at 512 x 512, 28 to 46 KB). Lint and build pass. The sprites match their art requests: a dish facing up with a thin beam, a heavy wedge ship with two turbines and a purple fin, and a tall crowned robot with a cape and a glowing ring.

- **The painting follows the sketch; no redo.** Every run and leg of the road is within 0.01 of its sketched place.
- **One difference, the last short leg.** The sketch ended with a turn south to (0.50, 0.78). In the painting the road stops at the beacon's lamp (0.50, 0.68), and the beacon's mast and base stand where the last leg would be. **Claude's call: the Rift Anchor sits at the lamp, where the painted road ends**, so no creature walks down over the beacon. The road is about 7% shorter for it.
- **Traced road** (painting px): rift (700, 88); runs at y 154, 281, 407 and 534.5; west legs near x 420 and 417, east leg x 977 to 985; Anchor (700, 534.5). 2,347 world px (the sketch's corners add up to 2,532), worst turn 45 degrees in 20 px (limit 180).
- **No tower:** both open sky flanks with their broken rims and low parapets ("No tower can stand in open sky"), the spire, and the beacon. Three terrace edges and ten prop spots (crates, bollards, vents, cables) are cut from the tower ground.
- **The railings.** They are drawn standing up, so the floor runs to the foot of the posts. A tower may stand right behind a railing and will cover a piece of it. Cutting the whole railing drawing left almost no ground on the middle terraces, the level's best spot.
- **650 tower spots, all on floor** (picture: [docs/W6-L5-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L5-map-traced.jpg)). Storm Gantry has 1,363: the terrace edges make each middle terrace a strip one or two towers deep. The plans below, with about 30 buys, all fit. Warden at (0.59, 0.77).
- **Coverage score 1.15** (sketch 1.02; target 0.9 to 1.1), a little over: the good ground sits close around the west side of the middle terraces, near (0.41, 0.40). That made the level easier than the sketch, so health goes up.

**Health on the real map: Easy 0.20, Normal 0.42, Hard 0.38, Expert 0.38** (sketch 0.20, 0.38, 0.33, 0.33). The Overlord stays at 3,600. Raw results: `tools/power-plan/step9w6l5/results/traced/`.

| | Easy 0.20 | Normal 0.42 | Hard 0.38 | Expert 0.38 |
|---|---|---|---|---|
| Plan A (`smart/A_traced.json`, one Orbital) | 8 / 8, Anchor 20 | 8 / 8, Anchor 18.5 | 8 / 8, Anchor 20 | **8 / 8, Anchor 20; fresh seeds 8 / 8, 19.8** (0.40: 8 / 8 twice; 0.42: 7 / 8 twice; 0.44: 5 / 8 and 7 / 8) |
| Four-Orbital plan (`smart/A4orbital_traced.json`) | | | | 8 / 8, Anchor 18.8; fresh 7 / 8 |
| Plan with no Orbital (`smart/N_noorbital_traced.json`) | | | | 8 / 8, Anchor 18.9; fresh 7 / 8 |
| Sketch plan A, moved to legal ground (`smart/A_moved.json`) | | | | 4 / 8 (at the old 0.33: 8 / 8, Anchor 19.6) |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 20; fresh 7 / 8 (0.22: 8 / 8 and 6 / 8; 0.26: 5 / 8) | 0 / 8 | | |
| Robot: winning plans | 99% | 75% (0.38: 84, 0.46: 68, 0.50: 62) | 43% (0.33: 54, 0.36: 48, 0.40: 38) | 30% (0.33: 45, 0.35: 40, 0.40: 27) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Easy 0.20 stays:** at 0.22 the careless plan starts to lose on fresh seeds.
- **Normal 0.42:** the robot reads 5 points over its band. Same call as on the sketch: a boss level should not be harsher on Normal than the levels before it. **0.46 is the tested next step** if Mr. Scott finds Normal easy (robot 68%).
- **Hard 0.38 and Expert 0.38:** the robot is in both bands. **Expert 0.40 is the tested next step** (plan A 8 of 8 on both seed sets).
- **The Orbital Laser helps and is not required.** Plan A gets 11% of its damage from one. A plan built without any wins Expert too.
- **Rule 3 on Hard 0.38** (2 seeds): control 43%. Without the Harpoon Gun 38, Plasma Cannon 40, Radar Tower 43, Orbital Laser 44, Rocket Launcher 45, Sonic Cannon 45, Tesla Spire 46, Missile Silo 48, Prism 48. Worst 5 under (limit 15). **Passes.**
- **Ground-hold check at full trap power** (Expert 0.38): all eight walls (moved to legal ground) lose 10 of 10 with the Anchor at 0; biggest trap share 15% (Fog, limit 35); plan A 8 of 8, Anchor 20, top tower Missile Silo 24% (limit 60). **Passes. No trap power setting.**
- **Test Plans at the final health** (`tp.out`; `tp_nocamo.out` with the rays in sight): every fixed plan wins Easy except Ground heavy (6 of 8) and Build only (4 of 8); random plans win 36 of 40 on Easy and 6 of 40 on Normal. With the rays hidden, Intel cards (6 of 8) and Frost ambush (5 of 8) win Normal; the rest meet the camo gate, as on the other World 6 levels. With the rays in sight, Frost ambush 8, Intel cards 7, Air heavy 6, Gravity cluster, Last stand and Rift max 5 of 8 win Normal, about the share the sketch showed at 0.36, so Normal 0.42 is fair apart from the gate. No fixed plan wins Expert.
- **Watch at stage 6, "too strong alone":** a plan of only Rocket Launchers wins Hard 6 of 8, and so does one of only Plasma Cannons; neither wins 6 of 8 on Expert. Storm Gantry raised the same Plasma alarm. Rule 3 shows no tower is needed, so no change now. The "required tower" and "unused tower" alarms come from the fixed plans (they never buy an Orbital); the two "no Intel entry" warnings go away at stage 2.

**For stage 2:** the lamp is where creatures arrive, so the Anchor badge must not cover it; check that the badge and the boss bar stay clear of the spire's gate at the top. **For Mr. Scott's eye once it is built:** towers behind a railing cover a piece of it, and the middle terraces are narrow.

**Next:** stage 2 (the Words and World batches) on this map. Nothing was built or played this session. Not tested: audio, the real mic, a Chromebook.

## 2. How the waves come in

One rift, one road. The first Escort Gunship comes alone at the end of Wave 1 (a new problem appears alone first). The Overlord comes once, in the Final Wave (the wave after the Rift Seal), **fifth of six groups**, with a pack of Jet Troopers right behind it (section 5). If the locks are not full by Wave 7, Wave 7 plays without the Overlord and the waves go on, as with the Leviathan and the Ashfall Titan; it never comes in an extra or bonus wave.

## 3. New tower: the Orbital Laser

| | Cost | Damage a second | Reach | Beam grows |
|---|---|---|---|---|
| Level 1 | 230 | 11.9 | the whole map (30) | +50% a second on the same target |
| Level 2 | +155 | 17.1 | the whole map | same |
| Level 3 | +230 | 23.7 | the whole map | same |
| Specialty A **Sweeping Orbit** | 300 | 23.7 | the whole map | the beam jumps to 3 targets close together (4.5) |
| Specialty B **Focused Orbit** | 300 | 31.6 | the whole map | +80% a second |

- **What it does:** a beam from the sky onto one target anywhere on the map. The beam stays on that target until it dies and grows stronger each second it stays. Planned numbers, unchanged.
- **Two things decided here (Claude's call):**
  - **Its beam is laser damage**, as its plan says. A laser passes the shell (the shell halves every other hit except zaps, true damage and a Level 3 splash). The Studio's beam code gives every beam zap damage today; stage 2 gives the Orbital its own type so the two can differ later (the Storm Mech resists zaps).
  - **It aims at the strong one by default.** With "first" as its aim it spends its growing beam on Sky Gliders; with "strong" it locks onto the Overlord and an Airship. In plan A it does 12% of all damage and **21 to 24% of the damage on the Overlord**.
- **It is a helper that a winning plan leans on, and no tower is required.** Plan A without its one Orbital wins Expert 6 of 8 (Anchor 8.8) against 8 of 8 (Anchor 20). Rule 3: without the Orbital the robot's Hard plans win 46%, the same as with it.
- The robot never buys it (it scores towers by kills), so rule 3 and the robot's numbers say little about it. Smart plans and Mr. Scott's play are the check.
- Card text (checked): "A beam from up high. It can hit a target at the far end of the map. Keep the beam on one target, and it will burn more and more. Aim it at the strong one to hit the overlord." Sweeping Orbit: "The beam can jump to the next target." Focused Orbit: "One strong beam. It can melt the overlord."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Escort Gunship** | 600 | 1.0 | flies, metal coat (40% off every hit) | 4 / 14 / 18 | 1.0 |
| **The Skyport Overlord** (boss) | **3,600** (planned 6,200) | 0.45 | ground, metal coat 0.4, shell, slow resist 0.6, gravity resist 0.95, a Golem cannot hold it, **Escort Call** | 18 / 130 / 18 | 1.6 |

- **Escort Call (new boss rule, Claude's draft):** when the Overlord is hurt to two thirds and to one third of its health, 2 Escort Gunships fly out of it. Same code as the Leviathan's Deep Call and the Titan's Eruption summon, with a flier. It ties the boss to the level's lesson: the boss brings its own air cover, so a plan needs air defense at the end of the road, too.
  - Cost to the player: with Escort Call switched off, plan A wins Expert 0.37 8 of 8 against 7 of 8 with it. A nudge.
  - Another way (not tested, question 2): a shell pulse, where the Overlord also shields the creatures close to it for a few seconds. The Lab has it written as a switch (`OVL_SHIELD_S`); it was not run in the balance.
- **The Overlord's health, 3,600 (Claude's call, question 3):** at 6,200 every plan lost the boss. On Expert (0.30 to 0.33) the boss has about 6,000 health once difficulty is applied, and the best plans dealt it 1,000 to 2,300 before it reached the beacon. The boss walks the road in about 37 seconds whatever the road length (section 1), so the map cannot buy time. Tried at 3,000, 3,600 and 4,200 on fresh seeds: the best plan wins 8 of 8 at all three; other good plans win 7 or 8 of 8 at 3,600. **3,600** keeps the boss a real fight and a beatable one. The Ashfall Titan was 4,600 on a slower, coiled road with more tower time.
- **Names on the cards:** the Overlord is "the overlord", the Gunship "the escort", the Orbital Laser "the sky beam", the beacon "the beacon". Cards avoid "gun", "spire" and "laser" (section 10).
- Intel cards (checked; World 6 keeps intel audio off, the teacher read-aloud setting still works):
  - Overlord: "The robot in charge of the fortress. It is huge and slow, with a metal coat and a shell. A beam can pass the shell. No one can hold it in place. Hurt it, and it will send an escort to fly next to it."
  - Gunship: "A big ship that can fly. It has a metal coat. It will protect the overlord."

## 5. Waves (draft, `tools/power-plan/step9w6l5/waves_draft.json`)

Seven waves, the boss review of World 6: every World 6 creature comes back. Start 820 crystals (planned), Anchor 20. No wave starts with the same creature as the wave before.

| Wave | Creatures (in order) |
|---|---|
| 1 | 6 Sky Gliders, 4 Hover Bots, then 1 Escort Gunship alone |
| 2 | 4 Jet Troopers, 2 Riot Mechs, 2 Escort Gunships, 4 Cloud Rays |
| 3 | 3 Storm Mechs, 4 Hornet Drones, 2 Escort Gunships, 4 Hover Bots |
| 4 | 4 Cloud Rays, 1 Airship, 3 Riot Mechs, 5 Jet Troopers |
| 5 | 3 Escort Gunships, 3 Storm Mechs, 5 Hornet Drones, 7 Sky Gliders |
| 6 | 2 Airships, 4 Cloud Rays, 3 Riot Mechs, 5 Hornet Drones, 4 Hover Bots |
| 7 (Final) | 3 Escort Gunships, 3 Storm Mechs, 1 Airship, 5 Hornet Drones, **the Skyport Overlord** (Final Wave only), 5 Jet Troopers right behind it |

**Easy has its own list:** every count times 0.6 (the lone scout and the Overlord stay), as on the other World 6 levels.

**Where the Overlord comes (Mr. Scott, Dec 21):** Mr. Scott asked whether the boss should come later in the wave, when it is crowded, and then "maybe not last but towards the end with a big wave so he is not alone". The draft does exactly that: fifth of six groups, 10.8 seconds into the wave, with 5 Jet Troopers 2 seconds behind it. What the Lab showed at 3,000 health on Expert:
- Boss first in the wave (the old way): the towers are fresh and all aim at it, and still a plan without an Orbital dealt it 1,330 to 1,565 and lost; the best Orbital plan lost 2 of 3.
- Boss last: the best Orbital plan won 3 of 3, and the boss walked alone at the end, the thing Mr. Scott wanted to avoid.
- **Mr. Scott's order:** the boss arrives while the towers are busy with the wave, and the jets behind it pull fire away, so it is a real fight. With the plans retuned for it (section 9) the best plan wins 8 of 8. It also gives the scout report its best line: "The overlord will rise up, and the jet will zoom in right behind it."

**Mix:** fliers carry 57% of the level's creature health, Escort Gunships 14%, the Overlord 18%, Airships with their jets 19%. Hornet Drones keep their jam; Cloud Rays come in three waves, so the Radar Tower still matters.

## 6. Rules already in the game, and what is new

In the game: one road, open sky no-build shapes with their message, hidden creatures with the Radar Tower and Sentinel Lens, metal coats, the shell rule, the zap-proof Storm Mech, the Airship's split, the Hornet Drone's jam, boss bars, Final Wave only groups, boss summons (Deep Call, Eruption), the Rift Seal (w6-l5 is already in `SEAL_LEVEL_IDS`), scout reports with their own questions and the hide-the-report bonus, World 6 pay and kill cap, syllable tiles, tap-only runes.

New for stage 2:
- **Orbital Laser:** a beam tower with whole-map reach and a growing beam (the Tesla beam code with its own numbers), laser damage that passes the shell, "strong" as its first aim. Its look: a line down from the top of the screen.
- **Escort Gunship,** its Intel and Spanish.
- **The Skyport Overlord and Escort Call** (prewritten at stage 2 from the scratch version in `tools/power-plan/step9w6l5/patch_overlord.py`), its Intel, Spanish and boss bar.
- **The boss near the end of the Final Wave,** with a group right behind it. Final Wave only groups exist; stage 2 checks the boss bar and the "boss is coming" sign still show when the boss is not first.
- **Locks with groups:** World 6 split its patterns finer than the boss needs, so a boss lock can count more than one pattern (section 10). The lock code reads a level's lock groups (S-276 added them for World 5's boss), so this is word data only.
- **Boss victory video:** Mr. Scott makes it when convenient, as for the other bosses; no flashes.

## 7. Health (draft, on the sketched road; replaced by section 1b)

Set by the smart plans and the fixed Test Plans (sections 8 and 9); the robot is the floor alarm. 2 Lab seeds for sweeps, 8 rolls for plans. Expert judged with a 95% reader. Overlord at 3,600.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.20** (Easy list) | **0.38** | **0.33** | **0.33** |
| Smart plan A (`smart/A_draft.json`) | wins | 8 / 8, Anchor 18.8 (at 0.42) | 8 / 8, Anchor 19.3 (0.36: same) | **8 / 8, Anchor 20** (report and fresh seeds). 0.35: 8 / 8, 19.3; 0.37: 7 / 8, 16; 0.39: 5 / 8, 5.8 |
| Plan A without its Orbital (`smart/A_noorbital.json`) | | | | 6 / 8, Anchor 8.8 |
| Careless plan B (`smart/B_draft.json`) | 8 / 8, Anchor 17.8 (0.14 and 0.18: 20; 0.22: 7 / 8; 0.26: 2 / 8) | 0 / 8 at 0.42, lost in Wave 3 | | |
| Robot: winning plans | 100% (0.24: 98, 0.28: 97, 0.34: 91) | 73% (0.32: 84, 0.36: 75, 0.40: 69, 0.44: 62) | 46% (0.26: 69, 0.30: 56, 0.36: 38) | 27% (0.30: 39, 0.35: 23, 0.37: 21) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Easy 0.20:** the careless plan wins 8 of 8 with most of the Anchor; one step up (0.22) it starts to lose. The robot reads 100%, above its band, as on the other World 6 levels: the careless plan sets the number.
- **Normal 0.38:** the robot reads 73%, 3 points over its band. Chosen with the Test Plans (section 8): with the rays in sight, fixed plans win about half their games at 0.36 and fewer at 0.42, and a boss level should not be harsher on Normal than the levels before it. 0.40 (robot 69%) is the step if Mr. Scott finds Normal easy.
- **Hard 0.33:** the robot is in band (46%), and plan A wins with almost all of the Anchor.
- **Expert 0.33:** the robot is in band (27%) and plan A wins 8 of 8 with a full Anchor. **0.35 is the tested next step** (plan A still 8 of 8); 0.37 is near the edge.
- Planned numbers were 0.25, 0.40, 0.30 and 0.325. The draft is close to them; Easy is lower because the Easy list still brings the Overlord.
- These numbers are on the sketch. Stage 1b sets them again on the traced map.

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3 on Hard 0.33** (2 seeds, `results/r3/`): control 46%. Without the Harpoon Gun 37, Plasma Cannon 38, Rocket Launcher 38, Radar Tower 41, Orbital Laser 46, Sonic Cannon 46, Missile Silo 47, Tesla Spire 48, Prism 49. No tower is more than 9 points under (limit 15). **Passes.**

**Ground-hold check at full trap power** (Expert 0.33, `results/gh/gh_full.txt`): eight walls (every road trap at its limit with its best specialty, plus Teslas, Prisms, Flamethrowers or Rockets, with and without a Lens) all lose 10 of 10 with the Anchor at 0. Biggest trap share: the Fog at 12% (limit 35). Plan A wins 8 of 8 and its top tower is the Missile Silo at 24% (limit 60). **Decision: Overlord Spire gets no trap power setting** (full power). More than half of the level flies over every trap, and no trap can hold the Overlord.

**Test Plans** (`results/tp.out` at Normal 0.42 with the rays hidden, `tp_nocamo.out` with them in sight, `tp_nocamo_n036.out` at Normal 0.36):
- With the rays hidden, every fixed plan wins Easy except Ground heavy (2 of 8) and Build only (4 of 8). Random plans: Easy 35 of 40, Normal 3 of 40, Hard 1 of 40. That is the camo gate: a plan with no Radar Tower and no Lens lets the rays through.
- With the rays in sight at 0.42: Intel cards wins Hard 7 of 8; random plans win Normal 7 of 40. At 0.36: Frost ambush 7 of 8, Air heavy 5 of 8, Intel cards 5 of 8, One of each 5 of 8, Rift max 5 of 8; random plans 14 of 40. **Normal 0.38 sits between them** (Claude's call); stage 1b runs the Test Plans at the final Normal number on the traced map.
- Alarms "required tower: Rocket, Plasma, Sonic, Missile Silo on Normal; Radar on Hard": the rule 3 run above is the real test, and it passes. "Unused towers, Orbital Laser among them": the fixed plans never buy it, as with the robot. The two "no Intel entry" warnings go away when stage 2 adds the Gunship's and the Overlord's Intel.

## 9. Smart plans (`tools/power-plan/step9w6l5/smart/`)

- **Plan A (best style, `A_draft.json`):** found by a search that starts from the robot's best plans and keeps every change that wins more games on 8 seeds (`planopt.mts`). About 18 towers: one Orbital Laser bought first and raised to Level 2 (aim strong), three Missile Silos, two Rocket Launchers, two Harpoon Guns, two Radar Towers, two Cryo, two Spike Pits, an Acid, a Plasma Cannon, a Sonic Cannon and a Frost Totem. Damage: Silo 24%, Rocket 21%, Harpoon 19%, Plasma 13%, Orbital 12%. Damage on the Overlord: Silo 35 to 44%, Orbital 21 to 24%, Rocket 16 to 21%.
- **Plan B (careless, `B_draft.json`):** Archers, Flamethrowers and Ember Cannons beside the top of the road, a Rail and a Golem by the beacon, few upgrades, no Radar, no Lens, no Orbital. Wins Easy, loses Normal in Wave 3 to the Cloud Rays.
- The robot's own Expert plans (`robot_x030_*.json`) never buy an Orbital and lose the Overlord at 6,200; at 3,600 they win some games.

## 10. Reading

**The boss review: every way to split a word.** World 6 taught one split per level: two consonants between vowels (bas | ket, and the two-part words), one consonant (ro | bot, and the flex when the vowel is short: lev | el), consonant-le (can | dle), and long words with V/V (fan | tas | tic, li | on). The boss mixes them.

**Locks (Claude's call), four, each a way to split:**
1. **VC/CV**: two consonants between vowels, with two-part words and VCCCV words counted toward it (target, magnet, takeoff, hundred).
2. **Open and the flex**: one consonant between vowels, open or closed (robot, pilot; metal, level).
3. **Consonant-le** (battle, temple, eagle).
4. **Long words and V/V** (fantastic, helicopter, riot, lion).

World 6 split its patterns finer than this, so the boss uses lock groups: the compound and VCCCV patterns count toward lock 1, the flex toward lock 2, V/V toward lock 4 (the same tool World 5's boss uses, S-276). Four locks, like the other bosses.

**Pool (checked, 0 flags in `check_decodable.py --plan` and `tools/power-plan/step9w6l5/wordcheck_w6l5.py`):**
- VC/CV (16): target, signal, magnet, helmet, cannon, rescue, attack, impact, airship, lookout, takeoff, spaceship, monster, fortress, explode, hundred.
- Open and flex (16): robot, pilot, hero, zero, final, secret, broken, bonus, radar, program, protect, planet, comet, metal, level, finish.
- Consonant-le (14): battle, puzzle, simple, single, handle, temple, jungle, struggle, shuttle, throttle, table, cable, noble, eagle.
- Long words and V/V (14): fantastic, gigantic, magnetic, electric, satellite, helicopter, altitude, hurricane, volcano, enemy, giant, lion, riot, fuel.
- y as a vowel, review with no lock (4): sky, fly, happy, heavy.
- Runes (12, tap only): hupjen, vumfom, natfop, prufeg, smojod, frodib, blupple, pruggle, fluddle, blinfatep, zinkodeb, voem. Runes may repeat from the World 6 levels on the boss (`reuseRunes`), as the World 5 boss did.
- Swap sets (4): spaceship, broken, finish, battle.
- Every word and rune is already in a built or planned World 6 level, so **each has its clip, tiles and speech rule**. No new rule card: the four World 6 cards come back as they are.
- **Left out for now:** sandstorm, shelter, collect, solid (their prompts, S-357 and S-358, are not built yet) and glider (an old checker flag reads it as glide plus -er).
- **Tool change:** `tools/check_decodable.py` now counts a level's lock groups as locks and skips the repeated-rune flag for a level marked `reuseRunes`. The plan check gives the same 7 flags as before the change, all older ones.

**Battle orders:** 48 cards, 5 a battle, 0 flags ([docs/W6-L5-ORDERS-AND-SEAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L5-ORDERS-AND-SEAL.md)). Names on the cards: "the overlord", "the escort", "the sky beam" or "the beam", "the beacon", "the fortress", "a shell". "spire" and "laser" fail the checker (laser reads as las plus -er). No card says "gun", "tower", "mech", "missile", "drone" or "orbital".

**Scout reports:** six reports (Waves 2 to 7), World 6 question kinds, different kinds on the cards a student sees. Wave 7 has two texts (with and without the Overlord) sharing one question, "What will the airship follow?", so it is right whichever text the student saw. Answer words: tank, jet, hornet, brute.

**Rift Seal: "The Fortress Went Dark."** Short 40 words, Normal 78, Long 111; 0 flags. Tap checks written for each length. The battle pauses for it.

**New clips:** the orders and Seal use 9 words outside the pool: alone, behind, buzz, escort, hornet, overlord, silo, until, zigzag. buzz, hornet, silo and until should already be in from Storm Gantry; stage 2 counts them against the Studio.

## 11. Art ([docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), Level 5)

1. **W6-L5-A map,** painted first (stage 1b): a floating sky fortress, the dark base of the spire at the top middle with the rift in its gate, four terraces down to a signal beacon, open sky on both flanks. 1400 x 782, under 300 KB.
2. W6-L5-B Orbital Laser. 3. W6-L5-C Escort Gunship. 4. W6-L5-D the Skyport Overlord (tall, crowned, caped, so it never looks like a Riot or Storm Mech).
5. Effects in code: the beam from the top of the screen that grows wider while it stays on one target, the shell ring, gunships flying out of the boss (no flash).
6. **Boss victory video,** as for the other bosses: Mr. Scott makes it when convenient; no flashes.

## 12. Prompts (stage 2, Dec 22, Claude, Opus)

All in [STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), newest at the top.

1. **Words:** S-359 (level, words, locks), S-360 (orders and Seal), S-361 (five clips: alone, behind, escort, overlord, zigzag). Sync.
2. **World:** S-362 (Orbital Laser, Escort Gunship, the Overlord), S-363 (map, waves, health), S-364 (scout reports), sync; S-365 (looks, AI Studio's own drawing), sync; S-366 (punctuation stays with its word, every level), sync.
3. **Fixes and balance** from stage 6, and the victory video when it is ready.

**Tested on a scratch copy of d98aaf4:** the edit files rebuild the tested code exactly. Unit tests 8 of 9 and 6 of 6 (the ninth waits for the five clips). Browser 36 of 36 at 1366 x 768 and at 1093 x 614, console clean. Storm Gantry (31 of 31) and Titan Forge (28 of 28) play as before; Golden plans for W6-L2 to W6-L4 and W5-L5: 0 moved.

**Lab on the built code, same as section 1b:** plan A Expert 8 of 8 (Anchor 20), Hard 8 of 8 (20), Normal 8 of 8 (18.5), Easy 8 of 8 (20); no Orbital Laser, Expert 8 of 8 (18.9); the careless plan wins Easy and loses Normal. Ground-hold passes. Rule 3 was run again on Hard for the Orbital Laser, Missile Silo and Rocket Launcher only (47, 49 and 49 against 48): passes.

**Changed from the draft while testing:**
- One Seal tap check had "dark" as a wrong choice in a sentence that also says "dark". The choices are now cold and clear.
- The Rift Anchor badge sits below the lamp. The "The Rift" label moved to the right of the gate, because it covered the Overlord's name bar on the second terrace.
- The white gaps between the Orbital Laser's struts are cleared.
- A full stop could drop alone to the next line in the Seal at the small window size. S-366 fixes it on all reading cards.

**Not tested:** audio, the real mic, a Chromebook, S-365 and S-366 (AI Studio builds those). **Watch at stage 6:** the gunships overlap the boss and each other at Escort Call until S-365 spreads them.

## 13. Questions for Mr. Scott

**Answered Dec 21: yes to all three.** The map as sketched, Escort Call with 2 Escort Gunships at two thirds and one third (no shell pulse), and the Overlord at 3,600 health. He paints the map on Dec 22; the level is on hold until then.

1. **The map.** My pick: keep it as sketched ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L5-map-sketch.png)), one road down four terraces from the boss's gate, with the best ground in the middle. The other way: two rifts like Storm Gantry. A boss level reads better with one road and one door.
2. **Escort Call.** My pick: at two thirds and one third of its health, the Overlord sends out 2 Escort Gunships. The other way: it also puts a shell on the creatures close to it for a few seconds (harder, and not tested yet).
3. **The Overlord's health: 3,600** (a little more than half its planned 6,200). At 6,200 no plan I tried beat it, because a boss crosses any road in the same time. My pick: 3,600, and your Expert play is the final check.
4. **Paint the map** when you have AI Studio time (the request is in the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md), W6-L5-A). The three sprites can come in the same sitting or later.

Decided without asking (reading and balance are Claude's call): the level is the World 6 boss; the boss near the end of the Final Wave with jets behind it (Mr. Scott's idea, Dec 21); the Orbital Laser's laser damage and "strong" aim; every World 6 creature back in the waves; an Easy wave list at 0.6; four locks by way of splitting, with lock groups; the pool from the World 6 levels; the names on the cards; the draft health; no trap power setting.
