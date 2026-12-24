# Level brief: W5-L5 Titan Forge (World 5 boss level)

Written December 17, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at 3540788 (S-272 in, Charger Ridge built). Tools and raw results: `tools/power-plan/step9w5l5/` (README there). Map picture: [docs/W5-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W5-L5-map-sketch.png). Orders, scout reports, Intel text and the Seal: [docs/W5-L5-ORDERS-AND-SEAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W5-L5-ORDERS-AND-SEAL.md).

## Where the level stands

| Part | State |
|---|---|
| Level number | **W5-L5 is the World 5 boss level** (the locked Power Plan has five World 5 levels; `plannedLevels.ts`: Titan Forge, Plasma Cannon, the Ashfall Titan, the Fire Elemental) |
| Words, runes, clips | Pool written into `docs/word-plan.json` (60 words, 22 runes, 13 swap sets, 0 flags). Every word and rune comes from W5-L1 to W5-L4, so it already has a clip and a speech rule. Orders, scout reports, Intel and the Seal: 0 flags, **one new clip (heart)** |
| Map | **Painted and traced (stage 1b, Dec 17).** Follows the sketch within a few pixels; section 1b |
| Tower and creatures | Planned numbers, with two changes: the Plasma Cannon hits as a blast (fireproof creatures take it), and the Titan has one rule (Eruption) |
| Waves and balance | Draft below, on the sketched road |
| Art | Map, Plasma Cannon, Ashfall Titan and Fire Elemental banked (Studio 60ffa0c). Boss victory video still to make |

## 1. Map: the Titan's forge

The floor of the caldera. In the middle stands the great forge of a giant: an anvil of black iron on a rock dais beside a pool of molten metal. The rift opens at the front of the forge, and one road winds out clockwise around it one and a quarter times, then runs west along the top to the Rift Anchor (the beacon fire, as on Charger Ridge) on a ledge at the upper west edge.

- Road (fractions of width and height): rift (0.51, 0.51), east (0.58, 0.51), south (0.58, 0.64), west (0.44, 0.64), north (0.44, 0.38), east (0.66, 0.38), south (0.66, 0.78), west (0.36, 0.78), north (0.36, 0.21), west (0.09, 0.21), Anchor (0.09, 0.33). Corners cut short. Laps 120 px apart (at 1600 wide).
- No-build: the forge (0.455 to 0.565 wide, 0.40 to 0.485 high), the Locks bar corner.
- **Coverage score 1.06** (target 0.9 to 1.1). Road 2,623 px at 1400 wide: long, because the Titan walks slowly (speed 0.45) and the boss march should feel like a march. Longest straight run 17%.
- **One strong area:** inside the first lap, just below the rift, around (0.50, 0.58). A tower there reaches the first two laps.
- **This level's map idea:** every World 5 map so far brought creatures in from the edge. Here they come out of the middle, and the road coils outward, so a tower near the forge hits the same creature on two laps early, and the last long run along the top is where a plan must still have something left.
- Tries: 36 round spirals (`m1.json`; too small, left the map edges empty) and 12 square spirals (`m2.json`). The chosen one is the square spiral with 120 px laps; 160 px laps scored 0.7 (too little overlap), and round spirals that fit the map scored 1.0 to 1.6 with long empty corners.

## 1b. Stage 1b: the traced map (Dec 17, Claude, Opus)

**The painting follows the sketch.** Mr. Scott synced it on Studio 60ffa0c with the three sprites. The style lock was in the request this time, and it shows: every road corner sits within 0.02 of the sketch (rift (0.513, 0.508); corners at x 0.579, 0.441, 0.659, 0.36 and y 0.644, 0.385, 0.783, 0.216; sketch 0.58, 0.44, 0.66, 0.36 and 0.64, 0.38, 0.78, 0.21). **No redo needed.** Three things the sketch did not have:
- **Three lava pools** (north-east, west, south-east) on open ground away from the road. No towers on them, as on Cinder Gate. They take ground from the plans but sit outside the laps, so the strong area is untouched.
- **A white-hot metal pool** east of the anvil, inside the first lap. It is part of the forge (no towers). One tower of plan A stood there and moved north to the gap between the laps.
- **The beacon sits higher** (0.09, 0.28; sketch 0.33), at the end of the top run. The road drops into it from the north-west corner.

**What was traced** (`tools/placement/w5l5/`, README there):
- **Road:** rift, 9 corners and the Anchor, measured as centre lines of the pale stone and checked on 2x zoomed copies. 20 points, 2,706 world px (sketch 2,998 at the same scale; the painted corners are rounder). Worst turn 92 degrees in 20 px (limit 180).
- **Rift** (0.5129, 0.5077), **Anchor** (0.0893, 0.2839) at the beacon, **Warden** (0.14, 0.40) as sketched.
- **No-build shapes** (in the game and the Lab): the forge (anvil, rock dais and metal pool) and the three lava pools.
- **Tower ground** (`tools/placement/areas.json` `w5-l5`, rows in `tools/placement/w5l5/buildGround_w5l5.ts`): the caldera floor minus the west ash, dead tree and beacon ledge, and the east ash, crags, dead trees and rocks. **1,297 legal spots** on a 20 px grid. Picture: [docs/W5-L5-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W5-L5-map-traced.jpg). Only about 8 spots fit inside the first lap below the rift (the dais and road take the rest), so the "strong area" is small, as a boss level should have it.
- **Sprites:** Plasma Cannon (iron rings round a glowing chamber on a wooden drum; the chamber is orange-hot, not white-hot, which is fine), the Ashfall Titan (basalt and lava giant, purple core, carrying an anvil, smoke behind it) and the Fire Elemental (flame beast round a dark rock core). 512 x 512, white background, 36, 57 and 69 KB. All match the art list.

**Slam freeze in the Lab:** now part of `tools/power-plan/step9w5l5/patch_titan.py` (it was a hand edit before), so the scratch copy can be rebuilt on any Studio. Checked: plan A on Expert 0.20 wins 6 of 8 with the freeze off and 3 of 8 with it on.

**Health on the traced map (new draft)** (`tools/power-plan/step9w5l5/waves_traced.json`, same waves as `waves_v2.json`):

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **New draft** | **0.11** (same) | **0.23** (was 0.19) | **0.19** (same) | **0.19** (was 0.18) |
| Robot: winning plans | 88% (random 79%) | 69% (0.19: 78%, 0.21: 74%) | 48% (0.20: 44%, 0.21: 38%) | 31% (0.18: 42%, 0.20: 26%) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Smart plan A (`smart/A_traced.json`) | 8 / 8, Anchor 20 | 8 / 8, Anchor 19.9 | 8 / 8, Anchor 15.6 (80% reader; fresh seeds 17.3) | **8 / 8, Anchor 14.6** (95% reader; fresh seeds 8 / 8, 14.6); 0.18: 15.1; 0.20: 3 / 8 |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 20 | 0 / 8 | 0 / 8 | |
| Test Plans' random plans | 35 / 40 | 13 / 40 | 0 / 40 | 1 / 40 |

- **Why Normal went up:** on the traced map the robot won Normal 78% at 0.19, over its band. The real road keeps more of the laps inside a tower's reach than the sketch did. 0.23 puts it at 69%. Normal's number is now above Hard's; that is fine, because the Normal dial already cuts creature health to 60%, so a Normal creature is still much weaker than a Hard one.
- **Hard 0.19 stays:** 48%, in its band, and plan A wins with an 80% reader (0.20 drops it to 7 of 8).
- **Expert 0.19 (was 0.18):** the robot won 42% at 0.18, well over its band; 0.19 gives 31%. Plan A still wins 8 of 8 with a 95% reader on both seed sets (Anchor 14.6). 0.20 drops plan A to 3 of 8, so **0.19 is the edge**: one step under the cliff, as on the other boss levels. **Watch:** Mr. Scott found Charger Ridge's Lab-set Expert too easy (130% felt right). His Expert play here (stage 8) is the final check; with the slam cliff at 0.20 a smaller step (0.195) is the first thing to try if it feels easy.
- **Plan A** needed five towers moved to legal ground (`FIX=1`); the Prism that stood in the metal pool moved to the gap between the laps. Its shape is unchanged.
- **Plan B (careless, written now):** Archers, Teslas, Ember Cannons, one Flamethrower, a Rail, a Plasma Cannon bought late, all round the forge, no Lens, no frost, no Harpoon. Wins Easy, loses Normal and Hard: the Smoke Shades walk through unseen (about 10 a game), the camo gate as on Obsidian Hall. An all-fire version (`smart/B_fireonly.json`) loses even Easy by Wave 2 (14 Spark Mites through): fire does nothing in World 5, as the Intel cards say.

**Rule 3 on Hard** (run at 0.20, one step harder than the new Hard; 2 Lab seeds, `results/traced/r3/`): control 44. Without the Plasma 40, Prism 41, Tesla 41, Harpoon 42, Mortar 46, Cryo 48. Every tower passes (none more than 4 under; limit 15).

**Test Plans** (`results/traced/tp.out`, at the new health):
- **The Golem trap now wins Hard 7 of 8, with only 16% of the Anchor left** (it lost 0 of 8 on the sketch). Raising Hard to 0.20 does not change it (`tp_h020.out`), so health is not the lever. It loses Expert 0 of 8. **Claude's call: accept it.** The Golem cannot hold the Titan, the win leaves about 3 Anchor points, and the trap sits on the spot the map is built around (towers that reach two laps). Stage 2 watches it; if Mr. Scott's own Golem kill box wins Hard easily in his play, the fix goes in the waves (more fliers on the top run), not the Golem.
- Kill box loses Normal and Hard. Intel cards win Easy, Normal and Hard 8 of 8 and Expert 7 of 8: reading the cards is still the way through.
- Easy: every named plan wins except Build only (5 of 8, as before); random 35 of 40.
- The two "no Intel entry" warnings go away when stage 2 adds the Titan's and the Fire Elemental's Intel.

**For stage 2:** use `tools/power-plan/step9w5l5/map_traced.json` and `waves_traced.json` (health 0.11, 0.23, 0.19, 0.19), smart plans `smart/A_traced.json` and `smart/B_traced.json`, and the `w5-l5` rows in `tools/placement/w5l5/buildGround_w5l5.ts`. The scratch patches (`patch_titan.py` with the slam, `patch_locks.py`) are still Lab only; stage 2 writes the real code.

## 2. How the waves come in

One rift, one road. The first Fire Elemental comes alone at the end of Wave 1 (a new problem appears alone first). The Titan comes once, first in the Final Wave (the wave after the Rift Seal). If the locks are not full by Wave 7, Wave 7 plays without the Titan and the waves go on, as with the Leviathan; it never comes in an extra or bonus wave.

## 3. New tower: the Plasma Cannon

| | Cost | Range | Damage | Rate | Splash |
|---|---|---|---|---|---|
| Level 1 | 190 | 10.0 | 54.8 | 0.45 | 3.0 |
| Level 2 | +130 | 10.0 | 78.8 | 0.45 | 3.0 |
| Level 3 | +190 | 10.0 | 109.5 | 0.45 | 3.0 |
| Specialty A **Plasma Storm** (opens at W6-L1, reward rule) | 260 | 10.5 | 114.0 | 0.48 | 3.9 |
| Specialty B **Sun Core** (opens with the tower) | 260 | 11.0 | 209.7 | 0.40 | 2.2 |

- **One change from the plan (Claude's call): the plasma blast is a blast, not fire.** Fireproof creatures take its full damage; armor still cuts it as usual. Why: most World 5 creatures are fireproof (Magma Slug, Ash Imp, Spark Mite, Fire Elemental), so a fire Plasma Cannon did nothing to a third of the level. In the Lab the robot's best plans never built it as fire (0% of damage on Easy, Hard and Expert). As a blast it is built and does 10% of the damage on Hard, and Hard wins 47% of plans (42% as fire) at 0.20. It is a strong all-round cannon, not a must-have: rule 3 (section 8).
- Card text (checked): "It will shoot a hot blast that can scorch a big part of the road." Plasma Storm: "A wide blast." Sun Core: "One huge blast. It can hurt the forge lord a lot."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Fire Elemental** (new) | 260 | 1.3 | ground, fireproof (fire does nothing), frost does double | 3 / 7 / 18 | 1.2 |
| **The Ashfall Titan** (boss) | 4,600 | 0.45 | ground, armor 0.55, fire resist 0.5, slow resist 0.6, gravity resist 0.95, a Golem cannot hold it, **Eruption** | 16 / 110 / 18 | 1.6 |

- **The Fire Elemental** keeps its planned numbers. It is the world's lesson made into one creature: fire does nothing, frost does double, so the Cryo Cannon, the Frost Totem and other frost towers earn their place. Fire Elementals are 24% of the level's creature health.
- **Eruption (Mr. Scott, Dec 17):** at two thirds and at one third of its health, the Titan slams the ground: 2 Fire Elementals climb out beside it, and **every tower within 3 range of the Titan freezes for 2 seconds** (traps keep working; Claude's numbers, as "the towers right next to it"). The summon is the Leviathan's Deep Call code with another creature; the freeze uses the tower freeze the Frostfang Wyrm's breath already uses. It ties the boss to the level's lesson (bring frost for the burst) and punishes stacking every tower on one spot of the road.
- **Health 4,600 stays** for the draft. On one road every tower can reach the Titan (the Leviathan and the Frostfang Wyrm were halved because only half the towers could reach them). In the Lab the Titan leaked in under 1 run in 10 on the best plans at the draft health.
- Intel cards (checked, no audio in World 5): Titan: "A huge lord of stone and ash. The hide is hard, and burn will not harm it much. No one can hold it in place. Hurt it, and the blaze will burst out of the forge." Fire Elemental: "A blaze in the shape of a beast. Burn will not harm it at all. Frost will hurt it a lot more."

## 5. Waves (draft, `tools/power-plan/step9w5l5/waves_v2.json`)

Seven waves at the locked wave health (1.0 to 2.6). Counts are scaled so the seven waves carry the same total creature health as the locked plan. Fliers (Ash Imps, Lava Drakes) are 12% of creature health. Start 760 crystals (planned), Anchor 20.

| Wave | Label | Creatures (in order) |
|---|---|---|
| 1 | intro | 5 Obsidian Knights, 14 Spark Mites, then 1 Fire Elemental alone |
| 2 | intro | 5 Magma Slugs, 3 Smoke Shades, 7 Ember Hounds, 2 Fire Elementals, 9 Ash Imps |
| 3 | normal | 3 Rock Chargers, 6 Fire Elementals, 3 Lava Drakes, 9 Ember Hounds, 3 Obsidian Knights |
| 4 | test | 5 Smoke Shades, 9 Fire Elementals, 5 Magma Slugs, 16 Spark Mites |
| 5 | normal | 5 Obsidian Knights, 9 Fire Elementals, 5 Rock Chargers, 14 Ember Hounds, 12 Ash Imps |
| 6 | spike | 5 Lava Drakes, 12 Fire Elementals, 6 Smoke Shades, 5 Magma Slugs, 19 Spark Mites |
| 7 | boss | the Ashfall Titan (Final Wave only), 7 Fire Elementals, 5 Obsidian Knights, 5 Rock Chargers, 12 Ember Hounds, 5 Lava Drakes |

**Changed from the planned waves:** the plan's mix was only five types (Knights, Shades, Chargers, Hounds, Elementals), with Smoke Shades as a third of every wave. The boss level now brings back every World 5 creature (Magma Slugs, Ash Imps, Spark Mites and Lava Drakes return), with fewer Shades, and each wave starts with a different creature so the scout question changes. One wave list for every difficulty for now (Easy waves are checked at stage 1b).

## 6. Rules already in the game, and what is new

In the game: one road, World 5 reading pay, kill cap, camo (Smoke Shades, visible on Easy only), every World 5 tower and creature, the charge, the Rift Seal (World 5 pays 7 word reads; `readingExtras.ts` already lists w5-l5), boss bars, Final Wave only groups, boss summons.

New for stage 2:
- **Locks by sound** (section 9): a per-level list so ore and oar count toward the or lock, ir and ur toward er, and are toward air. Today the lock rule is global (`lockKeyFor`), so this must be a level setting, or it would change Obsidian Hall, Lava Steps and Charger Ridge.
- **The Plasma Cannon** (planned numbers, blast damage), the **Fire Elemental** (fireproof is already in the game; frost double is in the Lab as frostWeak), the **Titan** with "a Golem cannot hold it" (already in the game for the Leviathan) and **Eruption**.
- **A rift in the middle of the map:** the game has always put rifts near an edge. Stage 2 checks the rift label, the "quiet" badge and the first creatures' walk-in look right with the rift in the middle.
- Intel and Spanish for the tower and both creatures, the scout reports, the Seal, the boss victory video (to make, as for the other bosses).

## 7. Health (draft, on the sketched road)

Winning plans (share of every plan the robot tried that won), the method from `docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md`. 2 Lab seeds per cell (draft); stage 1b reruns on the traced map.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.11** | **0.19** | **0.19** | **0.18** |
| Winning plans | **89%** | about 70% (0.20: 68%) | about 50% (0.20: 47%) | about 25% (0.20: 24%) |
| Random plans win | 80% | 32% at 0.20 | 10% at 0.20 | 2% at 0.20 |
| Smart plan A, Expert, 95% reader | | | | **8 of 8, Anchor 15.5** with the slam freeze (0.19: 7 of 8) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Power Plan starting health | 0.25 | 0.40 | 0.387 | 0.371 |

- **Why lower than the plan:** the road is long and coils, so every tower gets more time on each creature; and the boss level's waves now carry slower, tankier World 5 creatures. Same reason, smaller size, as World 4's boss.
- Normal and Hard share one number and Expert is a step under it (the slam freeze lands hardest on Expert's packed plans); the difficulty dials (more creatures, faster on Expert) separate them. Hard falls off fast above 0.20 (0.24: 19%, 0.30: 0%), so the band is narrow, as on other boss levels.
- Easy random plans lose mainly to **Ash Imps** (7 to 8 leaked per lost run): plans with no air cover. A student reads the scout card and the imps' Intel; stage 1b checks Easy again on the traced map.
- **Smart plan A** (`smart/A_draft.json`): the robot's best Expert plan. Mortars and a Prism near the forge, a Cryo Cannon and Poison Fog on the second lap, a Harpoon and a Gravity Snare on the top run for fliers, a Plasma Cannon bought for the Final Wave. With a 95% reader, before the slam freeze: 8 of 8 at 0.19 (Anchor 14.9). **With the slam freeze (Dec 17):** 7 of 8 at 0.19 (Anchor 11), **8 of 8 at 0.18 (Anchor 15.5)**, so Expert is 0.18. A 4-range freeze gave 7 of 8 at 0.19 (Anchor 9). Hard with the freeze: 0.19 wins 49% of plans, 0.18 53%; Hard stays 0.19.
- **Plan B (careless)** is written at stage 1b with the traced map (fire towers only near the forge, no air cover).

## 8. Rule 3 and the Golem trap

**Rule 3 (no tower carries the level), Hard 0.19, 2 Lab seeds** (`results/r3/`): control 51%.

| Without | Plasma | Prism | Harpoon | Tesla | Mortar | Cryo |
|---|---|---|---|---|---|---|
| Winning plans | 46 | 48 | 48 | 49 | 53 | 54 |

All pass (the most any one tower is worth is 5 points; the limit is 15). The best plan still wins 100% without any one of them. The new Plasma Cannon is the most useful single tower and still not required.

**Test Plans** (`results/tp.out`, 8 rolls each, at the draft health):
- **The Golem trap loses:** Hard 0 of 8, Expert 0 of 8 (Normal 6 of 8, Easy 8 of 8). The Titan cannot be held, and the long coiled road leaves no single choke point that holds everything. Target met; no Golem change.
- Kill box: Normal 4 of 8, Hard 0 of 8. Frost ambush: Normal 8 of 8, Hard 0 of 8.
- **Intel cards** (a plan that follows the creature cards) wins Easy, Normal and Hard 8 of 8 and Expert 5 of 8: reading the cards is the way through.
- Easy: random plans 36 of 40, every named plan wins except Build only (5 of 8, as on Charger Ridge).
- Normal random plans win 27 of 40 here (the robot's random plans: 32%); stage 1b looks at Normal again on the traced map.
- The two "no Intel entry" warnings go away when stage 2 adds the Titan's and the Fire Elemental's Intel.

## 9. Reading

- **The boss review: every r sound.** Locks by sound, four of them: **ar** (spark, charge, march...), **or** (or, ore, oar: forge, score, roar...), **er** (er, ir, ur: stern, first, burn...), **air** (air, are: chair, share...). This is the world's big idea, one sound with more than one spelling, read together. ear and eer (near, steer) and the w rule (swarm) are review with no lock.
- **Why locks by sound (Claude's call):** with locks by spelling, the boss would need eight or nine locks. By sound it keeps four, each lock mixes the spellings the student met across the world, and the flexing works like World 4's boss (both ea sounds counted toward one lock).
- **Pool** (`docs/word-plan.json`, w5-l5): 60 real words (ar 13; or 7, ore 4, oar 3; er 5, ir 5, ur 5; air 5, are 7; ear 3, eer 2, w rule 1), 22 runes (ar 5; or 3, ore 2, oar 1; er 3, ir 2, ur 2; air 2, are 2), rune share 0.30, 13 Spanish swap sets. `tools/power-plan/step9w5l5/wordcheck_w5l5.py`: **0 flags.**
- **Every word and rune already in the game,** from W5-L1 to W5-L4: each keeps its tiles, tap choices, speech rule and clip. So the Words sitting has almost no recording: only the one new order word below.
- **Speech:** each word's own World 5 rule, unchanged. **Rule cards:** the World 5 cards already in the game; no new card.
- **Battle orders:** 40 boss cards (`docs/W5-L5-ORDERS-AND-SEAL.md`), 0 flags. Names: the forge lord, the blaze, the sun torch.
- **Scout reports:** Waves 2 to 7, with two Wave 7 texts (with and without the Titan). 0 flags.
- **Rift Seal: "The Forge Went Dark."** Short 32 words, normal 68, long 96; 0 flags. Tap checks written for each length. The battle pauses for it.
- **New clips:** 1 (heart, a World 5 heart word not yet recorded). Stage 2 counts again against the Studio.

## 10. Art (`docs/ART-LIST-W5.md`, Level 5)

1. **Map** (bank first, stage 1b): the caldera floor, the great forge in the middle, the rift at its front, the spiral road, the beacon on the west ledge. The World 5 style lock is written into the request.
2. **Plasma Cannon:** a heavy cannon with a white-hot plasma chamber in iron rings.
3. **The Ashfall Titan:** a towering basalt and lava giant, as impressive as the Leviathan.
4. **Fire Elemental:** a beast shape of living flame around a coal core.
5. Effects in code: the plasma shot and burst, the Eruption, the NO HARM puff on fireproof creatures.
6. **Boss victory video** (as for W1-L5, W2-L5, W3-L6 and W4-L5): Mr. Scott makes it when convenient; no flashes.

## 11. Prompts (stage 2 writes them; three AI Studio sittings)

1. **Words:** the pool (prewritten), locks by sound (prewritten), orders, scout reports and the Seal, one clip. Sync.
2. **World:** Plasma Cannon, Fire Elemental, the Titan and Eruption, Intel and Spanish, waves and health (prewritten). Sync.
3. **Fixes and balance:** after the stage 6 test.

## 12. Questions for Mr. Scott

1. **The map.** The rift opens in the middle, at the front of the Titan's forge, and one road winds out around the forge one and a quarter times to the beacon on the upper west ledge (sketch: https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W5-L5-map-sketch.png). Creatures have always come in from the edge; here they come out of the middle. Is that good, or would you rather the rift sit at an edge and the road spiral in to a beacon at the forge?
2. **The Titan's Eruption.** My pick: when it is hurt to two thirds and to one third, it slams the ground and 2 Fire Elementals climb out beside it (the same idea as the Leviathan's eels, and it rewards bringing frost). The other way: the slam also freezes the towers right next to it for 2 seconds (harder, and it acts on the student's towers, which no boss has done since the Frostfang Wyrm's breath).

**Answers (Mr. Scott, Dec 17):** 1. **The rift in the middle is fine.** 2. **The slam also freezes the towers next to it** (2 seconds, within 3 range; traps keep working). Expert draft health moved to 0.18; the Titan's Intel card and order 11 now say the slam freezes what is near (0 flags).

Decided without asking (reading and balance are Claude's call): the level is the World 5 boss; the spiral map with the rift in the forge; the plasma blast hurts fireproof creatures; Eruption; the Titan at full planned health; every World 5 creature back in the waves; locks by sound; the pool from the built levels; the orders, scout reports and the Seal.

## 13. Stage 2 results (Dec 17, 2026)

Code prewritten and tested on a scratch copy of Studio 60ffa0c: `studio-code/S-276`, `S-277`, `S-279`, `S-280`; prompts S-276 to S-281 in `docs/STUDIO-PROMPTS.md`.

- **Checks:** lint and build pass at each step; `s277.test.mts` 8 of 8, `s280.test.mts` 4 of 4; browser `tools/studio-tests/w5l5/w5l5_play.py` 28 of 28 at 1366 x 768 and 1093 x 614; Charger Ridge 24 of 24 at 1366 x 768.
- **Lab on the built level:** plan A 8 of 8 on all four (Expert 95% reader, Anchor 14.6; 0.195 gives 4 of 8, 0.20 gives 3 of 8). Plan B wins Easy, loses Normal and Hard. Rule 3 on Hard 0.20 (2 Lab seeds): control 42, without Plasma 36, Prism 34, Tesla 40, Harpoon 40, Mortar 37, Cryo 37: passes. Robot winning plans: Easy 86, Normal 71.
- **Expert dial:** 0.195 already drops plan A to 4 of 8, so a "feels easy" report from Mr. Scott should try 0.195 and no higher.
- **Test Plans:** as in stage 1b except Intel cards: Hard 7 of 8, Expert 0 of 8 (was 7 of 8). The difference is the new Intel entries (Fire Elemental points to Cryo and Frost). Cards still win Easy, Normal and Hard. Golem trap Hard 7 of 8, 16% Anchor, as before.
- **Decided in code:** the Eruption freeze skips all three traps (Spike Pit, Poison Fog, Shock Trap). Two rune swap choices for "chart" stay as W5-L1 has them. Wave 7's scout report names the forge lord only when the locks are full as the card opens; if they fill after it, the card was the other one.
- **Seal checks:** three wrong choices were in their own sentence and were changed (Normal 7, Long 2, Long 9).
- **Not tested:** audio, the real mic, the speech worker, the robot voice test, how the effects look to a person. The boss victory video is still to make.


## Trap retune (Dec 18, Test 132)

Road traps were retuned after this brief: Ember Hounds leap road traps and the Golem, Shock Trap damage is 18% of the numbers above, and Spike Pit and Poison Fog run at trap power 0.5 on Charger Ridge and Titan Forge. Titan Forge Expert health is 0.20 and the smart plan is tools/power-plan/step9w5l5/smart/A_s284.json. Details: [Test 132](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md) and [docs/BALANCE-RESULTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BALANCE-RESULTS.md).
