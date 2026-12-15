# Level brief: W5-L2 Lava Steps (World 5, level 2)

Written December 15, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at a10568b. Tools and raw results: `tools/power-plan/step9w5l2/` (README there). Map picture: `docs/W5-L2-map-sketch.png`. Orders and scout reports: `docs/W5-L2-ORDERS.md`. Art: `docs/ART-LIST-W5.md` (Level 2). Reading decisions: `docs/DESIGN.md` section 23.

## Where the level stands

| Part | State |
|---|---|
| World gate | Done at W5-L1 (Power Plan locked, World 5 word plan checked, art list) |
| Words, runes | Pool in `docs/WORD-PLAN.md` (W5-L2 Lava Steps): 58 real words, 22 runes, 10 Spanish swap sets. Two runes changed today (virth to pirth, shirp to flirb: both were also swap choices). Checked today: 0 flags. Locks er, ir, ur |
| Map | Painted by Mr. Scott and traced (section 1b, Dec 15). Follows the sketch |
| Tower and creatures | Rocket Launcher, Lava Drake, Cinder Swarm at the locked Power Plan numbers (sections 3 and 4) |
| Waves and health | Draft on the traced map (section 1b): Easy 0.16, Normal 0.22, Hard 0.34, Expert 0.34. Rule 3 passes. Sections 5 and 7 are the sketch drafts |
| Battle orders | 48 written, 0 flags; keys and choices 0 flags (`tools/battle-orders/w5l2_orders.py`) |
| Scout reports | New here. Design in DESIGN.md 23; six reports written, 0 flags (`docs/W5-L2-ORDERS.md`) |
| Art | Four pieces listed: map, Rocket Launcher, Lava Drake, Cinder Swarm (`docs/ART-LIST-W5.md`) |
| Prompts | Written at stage 2, after the map is traced |

## 1. Map: a stair road down the volcano

One rift, one road. Cinder Gate had two rifts and two roads that crossed; Lava Steps is the other kind of map on purpose: everything comes down one road, so the student plans one long defense and sees the whole wave in order (which is what the scout report talks about).

- **Road (fractions of width and height):** rift (0.04, 0.16), then a staircase east in four steps: (0.24, 0.16), (0.24, 0.245), (0.44, 0.245), (0.44, 0.33), (0.64, 0.33), (0.64, 0.415), (0.84, 0.415); a turn south at the east cliff to (0.84, 0.585); then a staircase back west in four steps: (0.755, 0.585), (0.755, 0.67), (0.67, 0.67), (0.67, 0.755), (0.585, 0.755), (0.585, 0.84), (0.50, 0.84), to the shrine (the Rift Anchor) at (0.50, 0.86). Warden (0.42, 0.80).
- **Lava fall** from the top edge (about u 0.52 to 0.56) down to the pool, under one **bridge** on the third step at about (0.57, 0.33). No tower on lava. **No trap on the bridge** (the Dec 12 rule from Cinder Gate: no Golem, Spike Pit, Gravity Snare or Fog).
- **Lava pool** inside the bend, centered (0.68, 0.53), 90 px across at 1600 wide.
- **Coverage score 0.89** (target 0.9 to 1.1; Cinder Gate 0.88). Road 2,272 px. Longest straight 13%. One strong area: **the ledge** between the pool and the cliff road, around (0.75, 0.49), where a tower reaches the fourth step, the turn and the fifth step.
- **Tries** (`m1.json`, `m2.json`, `mfinal.json`): 64 long zigzags scored 0.40 to 0.66 (roads 4,000 to 6,000 px, far too easy to cover a little of). 112 stair maps: two stair roads meeting in a V scored 0.79 to 0.82 (roads too short); one road that steps down and back scored 0.83 to 0.95. The pool decides the strong spot: inside the turn (0.71, 0.50) it scored 0.80 (too stingy), at (0.66, 0.54) 0.95 (the turn wide open), at **(0.68, 0.53) 0.89** (chosen: a narrow ledge left).

## 1b. Stage 1b: the traced map (Dec 15, Claude, Opus)

**The painting follows the sketch.** Mr. Scott synced it on Studio 8364dbc. Every step, the east turn, the bridge over the lava fall, the pool inside the bend and the shrine arch sit where the sketch put them (within about 10 px). Two changes, both fine: the rift sits lower, at (0.04, 0.30), and the first step is a purple ramp climbing from the rift; and every drop between steps is a short diagonal stair, so the road is 2,255 px (sketch 2,272). The painted pool is wider than tall, which leaves the strong ledge east of it a little bigger.

**What was traced** (`tools/placement/w5l2/`, README there):
- **Road:** 18 corners measured by hand on zoomed copies of the painting (the pale-stone finder misses the stairs, the bridge and the warm-lit stone), 34 points, no loop (worst turn 112 degrees in 20 px; the limit is 180).
- **Rift** (0.044, 0.304) at the portal. **Anchor** (0.50, 0.86) in the arch. **Warden** (0.42, 0.80), as sketched.
- **Lava** (no towers): the lava fall from the top edge to the pool, and the pool with its crust. **Bridge** (no trap): a box around the stone bridge.
- **Tower ground** (`tools/placement/areas.json` `w5-l2`, rows in `tools/placement/w5l2/buildGround_w5l2.ts`): the volcano floor minus the west crags and portal, the rock faces under the ramp and under step 2, the crag west of the lava fall, the east cliffs, the east and south-east ash with dead trees and rocks, the shrine arch, four rock and tree spots, the lava and the painted road. 965 legal spots on a 20 px grid. Picture: `docs/W5-L2-map-traced.jpg`.

**Health on the traced map (new draft):**

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **New draft** | **0.16** (was 0.18) | **0.22** (same) | **0.34** (was 0.32) | **0.34** (was 0.30) |
| Smart plan A (re-placed, `smart/A_traced.json`) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 18.5 | 8 / 8, Anchor 14.5; fresh seeds 8 / 8, Anchor 15 |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 20 | 7 / 8, Anchor 11; fresh seeds 5 / 8, Anchor 6.5 | 0 / 8 | |
| Robot: winning plans | 98% | 93% | 46% | 27% |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert 0.34:** re-placed for the real map, plan A won every game at 0.30 with the full Anchor. At 0.34 it wins 8 of 8 on both seed sets with about 15 Anchor left (the brief's standard); 7 of 8 at 0.35. Its first Rocket sits on the ledge (0.76, 0.52), as the sketch planned. The robot reads 27%, inside its band.
- **Hard 0.34:** robot 46% (band 40 to 50); plan A wins easily; the careless plan loses every game by Wave 2.
- **Normal 0.22 stays:** across 16 rolls the careless plan wins 12 with about 9 Anchor left, the same as on the sketch. The robot reads 93%, above its band, as on the sketch and on Cinder Gate.
- **Easy 0.16:** the brief's watch. At 0.18 the Lab's random plans still won only 33 of 40 (82%); at 0.16 they win 36 of 40 (90%) and the kill box passes (6 of 8).

**Rule 3 on Hard 0.34** (4 Lab seeds, control 46): without the Tesla 40 (6 under), Harpoon 38 (8 under), Rocket 44, Twin Laser 47, Cryo 48, Flak 49. Every tower passes; the limit is 15 under.

**Test Plans** (`results/traced/tp.out`, `tp_e16.out`): Golem trap 0 of 8 on Hard and Expert (the sketch had Hard 2 of 8). Build only wins Easy and Normal and loses Hard. Every Test Plan loses Hard at 0.34, so its two "required tower" alarms (Tesla, Harpoon) are noise; the robot's rule 3 above passes. Watch for stage 2: Normal random plans win 21 of 40 (the robot's own random plans read 76%).

## 2. How the waves come in

One road, so every group follows the one before it. Each wave leads with a different creature so the scout report matters (section 10): Wave 3 the Cinder Swarm, Wave 4 the drakes, Wave 5 the slugs, Wave 6 the imps, Wave 7 the drakes. The first Lava Drake comes alone at the end of Wave 1; the first Cinder Swarm (4) at the end of Wave 2, after the scout report says "A new beast is at the back."

## 3. New tower: the Rocket Launcher

| | Cost | Damage | Range | Rate | Blast |
|---|---|---|---|---|---|
| Level 1 | 155 | 31.2 | 11 | 0.6 | 2.2 |
| Level 2 | +105 | 45.0 | | | |
| Level 3 | +155 | 62.5 | | | |
| Specialty A **Swarm Rockets** | 220 | 36.8 x 3 rockets | 11.5 | | 2.2 | **Opens in World 6** |
| Specialty B **Bunker Buster** | 220 | 119.5 | 11.5 | 0.5 | 1.6, takes armor off for 3 s |

- **Hits ground and fliers.** The rocket follows its target and bursts; **the blast hurts every creature in it, ground or air** (Claude's call; it is what the Lab does, and it makes the drakes and the flocks around them one problem).
- Physical damage, so armor counts: a Lava Drake takes 55% of a rocket. Bunker Buster cracks the armor for 3 seconds.
- World 5 reward specialties stay open (Chain Harpoon, Twin Laser, Cluster Mortar). Deep Freeze still opens in World 6.
- Card text: "Rocket Launcher. Fires a rocket that chases its target, on the ground or in the air, and bursts." Bunker Buster: "A heavy rocket that cracks armor for a moment." Swarm Rockets: "Fires three rockets at once. Opens in World 6."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Lava Drake** | 320 | 1.3 | flies, armor 0.45, fire resist 0.6 | 3 / 9 / 18 | 1.2 |
| **Cinder Swarm** (name: question 2) | 60 | 2.2 | ground, fireproof, comes 10 to 19 at a time | 1 / 1 / 10 | 1.0 |

- Fire resist 0.6 means fire does 40% to a drake (it is not fireproof); fireproof (the swarm) means fire does nothing, the Cinder Gate rule.
- **The problem this level teaches:** an armored flier. Arrows and zaps glance off it; the Rocket Launcher, the Chain Harpoon and the Twin Laser are the answers, and the Rocket's blast also catches the swarm and the imps around it.
- Intel cards (World 5: no audio, written to the grade level):
  - Lava Drake: "A drake with plates of cooled lava. It flies, and its thick plates turn aside weak shots. Flame does less harm to it."
  - Cinder Swarm: "Small bugs of hot cinder that rush in by the dozen. Flame can not harm them. Hit the whole pack at once."

## 5. Waves (draft, `tools/power-plan/step9w5l2/waves_draft.json`)

Seven waves, wave health 1.0 to 2.6 (the planned numbers). Start 640 crystals, Anchor 20.

| Wave | Creatures (in order) |
|---|---|
| 1 | 8 Tide Runners, 4 Jelly Drifters, then 1 Lava Drake alone |
| 2 | 2 Magma Slugs, 6 Tide Runners, 6 Ash Imps, 2 Lava Drakes, 2 Barnacle Brutes, then 4 Cinder Swarm |
| 3 | 10 Cinder Swarm, 2 Drakes, 5 Runners, 2 Brutes, 3 Jellies, 6 Imps |
| 4 | 2 Drakes, 2 Slugs, 13 Swarm, 4 Jellies, 6 Runners, 2 Brutes, 7 Imps |
| 5 | 2 Slugs, 3 Brutes, 3 Drakes, 15 Swarm, 5 Jellies, 8 Imps, 7 Runners |
| 6 | 10 Imps, 3 Drakes, 17 Swarm, 6 Jellies, 8 Runners, 3 Brutes, 3 Slugs |
| 7 | 4 Drakes, 19 Swarm, 4 Brutes, 3 Slugs, 7 Jellies, 9 Runners, 12 Imps |

**Easy** halves the Cinder Swarm and Ash Imp groups (the Cinder Gate rule); same types, same order.

**Changed from the planned waves (robot evidence, `results/`):**
- **Pirate Wraiths cut** (camo is W5-L3's lesson; Cinder Gate cut them for the same reason). Their share went to Tide Runners and Barnacle Brutes, so fire still has a job on a map where most creatures shrug it off.
- **The swarm cut to 85%** of the first draft. At full size, rule 3 failed on the Tesla on Hard (plans without it 15 points under); at 85% it is 6 under.
- **Order shuffled** so each wave leads with something different (section 2).

## 6. Rules already in the game, and what is new

In the game: the World 5 pay rule and kill cap, fireproof (fire does nothing), the bridge rule, the Easy wave list, intel cards without audio, Brutes, Slugs, Imps, Jellies, Runners, battle orders, the card schedule.

New at stage 2:
- **Rocket Launcher** in the build menu (homing rocket, blast hits ground and air, Bunker Buster armor crack), Swarm Rockets locked "Opens in World 6".
- **Lava Drake** and **Cinder Swarm**, Intel and Spanish.
- **Scout reports** (section 10 and DESIGN.md 23): the card, the per-level report data, the check against the waves, the pay. Prewritten logic and data; AI Studio builds the card's look from the battle order card.
- **One-road map** with one lava fall, one pool and one bridge (the Cinder Gate polygons, fewer of them).

## 7. Health (draft, on the sketched road)

Set by the smart plans (section 9); the robot's winning plans are the floor alarm. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.18** | **0.22** | **0.32** | **0.30** |
| Smart plan A (best style) | wins | wins | 8 / 8, Anchor 17.5 | 8 / 8, Anchor 16 (fresh rolls 8 / 8, Anchor 16) |
| Careless plan B | 8 / 8, Anchor 20 | 7 / 8, Anchor 8 | 0 / 8 | |
| Robot: winning plans | 98% | 92% | 49% | 32% |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert 0.30:** plan A wins 8 of 8 with 16 of 20 Anchor left on two roll sets; 7 of 8 at 0.32, 6 of 8 at 0.34. Expert has more and faster creatures than Hard, so its health number sits a little under Hard's; the robot still finds it the hardest (32% against Hard's 40s).
- **Hard 0.32:** plan A wins every game (Anchor 17.5; a Brute or two slips through, plan A has no fire); the careless plan loses every game. Robot 49% on 4 Lab seeds (41% at 0.34).
- **Normal 0.22:** the careless plan wins 7 of 8 with 8 Anchor left (4 of 8 at 0.24). The robot reads 92%, high above its band, the same pattern Cinder Gate had (78%). Watch at stage 1b: if the real map makes Normal easier still, 0.23 or 0.24 is the next step.
- **Easy 0.18:** the careless plan wins every game with full Anchor; robot 98%.


## 8. Rule 3 and the Test Plans

**Rule 3 on Hard** (a tower is required when plans without it fall 15+ points under the control):

| Waves | Health | Control | Without Tesla | Rocket | Harpoon | Laser | Cryo | Frost | Others |
|---|---|---|---|---|---|---|---|---|---|
| v1 (first draft) | 0.32 | 50 | 43 | 46 | 41 | 47 | 51 | | Flak 50, Mortar 48, Fog 47, Archer 53 |
| v3 (reordered) | 0.34 | 43 | 28 (fail) | 32 | 32 | | 42 | 40 | |
| v3s (swarm 85%) | 0.34 | 41 | 35 (pass) | | | | | | |
| **Draft (v3s)** | **0.32** | **49** | **39 (10 under, pass)** | **44 (5 under)** | | | | | |

Every tower passes on the draft. The new tower is wanted but not required (5 under), and the Tesla, the natural answer to a swarm, is 10 under.

**Test Plans at the draft health** (`results_tp_final.out`, 8 rolls each):
- **Golem trap:** Easy and Normal win; **Hard 2 of 8 (Anchor 10%), Expert 0 of 8.** One road with square corners is where a kill box could have worked; the swarm runs past a Golem and the drakes fly over it.
- **Build only** (many towers, no upgrades): wins Easy and Normal, **loses Hard 0 of 8** (Cinder Gate: Hard 6 of 8). The Dec 1 decision wanted this style to stop working from World 2; here it does.
- **Kill box** loses 3 of 8 on Easy and 4 of 8 on Normal, and the Lab's random plans on Easy win 33 of 40 (82%; Cinder Gate 93%). **Watch at stage 1b:** if Easy random plans stay under 85% on the traced map, Easy drops to 0.16.
- **Alarms** from the Test Plans' own leave-one-out: Gravity Snare, Harpoon and Poison Fog "required" on Hard. These plans lose Hard almost every time at this health, so the alarm is noisy; the robot's rule 3 above is the measure, and it passes. Stage 1b reruns both on the traced map.
- Intel warnings for the two new creatures are expected (the Intel entries come at stage 2).

## 9. Smart plans (`tools/power-plan/step9w5l2/smart/`)

- **Plan A (best style, `A.json`):** the robot's best Expert plan, then every tower moved to its best legal spot on the sketch (`smartopt.mts`, 95% reader) and four towers swapped to the level's lesson: a Rocket Launcher on the ledge from Wave 1 (Bunker Buster at Wave 5), a Cryo Cannon at the cliff for the slugs, and two late Rockets. Two Teslas, a Gravity Snare and a Harpoon at the turn, a Spike Pit at the fourth step, Fog and Frost Totems on the steps below the turn. Damage: Tesla 26%, Rocket 16%, Cryo 12%, Harpoon 9%, Fog 8%. Everything sits within reach of the bend.
- **Plan B (careless, `B.json`):** Ember Cannons and a Flamethrower at the top of the stairs, Archers along the top steps, a Golem low on the stairs, a Rail Turret, a lone Rocket far from the bend, a late Tesla, almost no upgrades. Fire wastes its shots on fireproof swarms, slugs and imps; arrows bounce off drakes. Ash Imps and Lava Drakes leak. It wins Easy and most of Normal and loses Hard by Wave 2 or 3.

## 10. Reading

- **Locks: er, ir, ur.** One sound, three spellings. Pool 58 real words (17 er, 19 ir, 22 ur), 22 runes (8, 7, 7), rune share 0.28. 0 flags.
- **Speech:** all three want the r-controlled vowel /ɝ/ (as in her). The mic checks the sound; the spelling is taught by the three locks, the runes and the tap choices. Saying /ar/ or /or/ is a miss with the card. With the Spanish voice fit on, a Spanish-style clear vowel before a tapped r gets the two-sound tap check, never a plain miss.
- **Tap choices** never sound like the word: no other spelling of the same sound (burd for bird), no homophones (herd and heard, fur and fir, turn and tern, surf and serf, per and purr, whirl and whorl). Near choice swaps to ar or or (turn: torn), far choice another pattern; classroom-safe check on all of them (stage 2 builds the list).
- **Tile sounds:** er, ir and ur tiles play one sound (three keys, one clip). Final se after r says /s/ (nurse, purse), ve /v/ (serve, curve), ge /j/ (merge, surge): rules already built.
- **Rule cards:** three (er, ir, ur), key words her, bird, turn, each ending "er, ir and ur all say the same sound."
- **Spanish:** swap sets sh/ch and b/v (10); voice fit pair burn and barn; cognates term, serve, nerve, verse, verb, germ, firm, curve, urge.
- **Heart words with this sound:** heard, learn, earth, early, search (World 5). word, work and world wait for W5-L3's w rule.
- **Battle orders:** 48 (`docs/W5-L2-ORDERS.md`), 0 flags, 35 of 361 words use this level's locks. The drake is "the drake", the swarm "the mite herd" (question 2), the Rocket's shot "a burst" (rocket has two syllables), the Anchor "the shrine". No plural -s (endings wait for World 7), no "gun", no "fire", no "lava" or "sky" (two syllables; y as long i is World 6).
- **Scout reports (new):** six written (before Waves 2 to 7; the schedule uses 3, 5 and 7), 0 flags. Example, before Wave 3: "The scout saw the mite herd first. Then come the drake, the quick beast, the brute, the float beast and the imp." Question: "What will come first?" (mite, drake, imp). Design in DESIGN.md 23.
- **New clips** (`check_passages.py`): 20 order, key and scout words with no clip yet (are and here as heart words, bird, churn, creep, dart, dirt, drake, firm, glide, herd, hurl, lurk, mite, shrine, steep, stir, surge, swirl, third); most come with the pool. Stage 2 counts the pool's clips against the Studio.

## 11. Art (`docs/ART-LIST-W5.md`, Level 2)

1. **W5-L2-A map,** painted first (stage 1b): the stair road, the lava fall under one bridge, the pool inside the bend, the Ember Shrine. 1400 x 782, under 300 KB.
2. W5-L2-B Rocket Launcher. 3. W5-L2-C Lava Drake. 4. W5-L2-D Cinder Swarm (one ember mite; the game draws many).
5. Effects in code: the rocket with its curving smoke trail and blast; Bunker Buster's cracked plates.

## 12. Prompts (written at stage 2)

1. **Words:** the pool, runes, swap sets, rule cards, tap choices, orders, scout report data and clips. Sync.
2. **World:** the traced map (from stage 1b), Rocket Launcher, Lava Drake, Cinder Swarm, the scout report card, waves and health. Sync.
3. **Fixes and balance:** whatever stage 6 finds.

## 13. Questions for Mr. Scott

1. **One road.** My pick: this level has one rift and one road that steps down and back (sketch `docs/W5-L2-map-sketch.png`), after two levels of two-road maps. The scout report then reads like the real order of the wave. The other way: two rifts again.
2. **The name "Cinder Swarm."** World 2 has the Cinder Imp, and "swarm" cannot be read until W5-L3, so the cards would need another name anyway. My pick: rename it **Spark Mite** (both words can be read now; the cards say "the mite herd"). The other way: keep Cinder Swarm; the cards say "the small beast".
3. **Pictures on the scout report.** My pick: words only on the report, and the creature pictures show after the student answers (so the reading does the work). The other way: a small picture beside each name.

**Answers (Mr. Scott, Dec 15):** 1. One road is fine. 2. Rename to Spark Mite (code id stays `cinderswarm`, the Power Plan's; cards say "the mite herd"). 3. Words only on the scout report; pictures show after the answer.

Decided without asking (reading and balance are Claude's call): the stair map and the pool spot; the rocket blast hits ground and air; Pirate Wraiths cut, Runners and Brutes added; swarm at 85%; waves reordered for the scout reports; half flocks on Easy; draft health; two runes swapped; tap choice rules for one sound with three spellings; the Spanish tap check for er, ir and ur; singular names on cards; scout reports before Waves 3, 5 and 7 (the built schedule).
