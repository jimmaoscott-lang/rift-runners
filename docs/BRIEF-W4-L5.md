# Level brief: W4-L5 The Leviathan Deep (World 4 boss level)

Written December 13, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at 7722e98 (Barnacle Wreck closed, Test 99). Tools and raw results: `tools/power-plan/step8w4l5/` (README there). Map picture: `docs/W4-L5-map-sketch.png`. Orders and Seal: `docs/W4-L5-ORDERS-AND-SEAL.md`.

## Where the level stands

| Part | State |
|---|---|
| Level number | **W4-L5 is the World 4 boss level.** The locked Power Plan has five World 4 levels; level 5 is The Leviathan Deep (Net Launcher, the Leviathan, Pirate Wraiths). The Dec 12 notes ("Eel Strike at W4-L5, Net Boat at W4-L6") counted from the old seven-level table in `docs/ARSENAL.md`. Both ideas land here: the Net Boat is this level's tower and the Eel Strike joins its creatures |
| Words, runes, clips | Pool in `docs/WORD-PLAN.md`, changed today (section 9): 69 words, 23 runes, 0 flags. Locks ea, ow, oo (the teams with two sounds) |
| Art | Not banked. Needed: map, Net Boat, the Leviathan, Pirate Wraith, Eel Strike (section 10) |
| Map | Sketched and scored below: the first map whose roads never meet |
| Tower and creatures | Planned numbers, with three changes: Leviathan health halved, Pirate Wraiths halved and on the east road only, the new Eel Strike |
| Waves and balance | Draft below, on the robot (winning plans) |
| Battle orders and Rift Seal | Written, 0 flags (`docs/W4-L5-ORDERS-AND-SEAL.md`) |

## 1. Map: two roads to the drowned shrine

A drowned sea shrine at low tide. The Rift Anchor stands on the shrine's broken altar in the middle of the map. Rift A opens in a sea cave on the west edge, rift B in a wreck-strewn reef on the east edge. Each road zigzags across its half of the tidal flats and reaches the Anchor from its own side. A deep bay cuts in from the top edge and another from the bottom edge, north and south of the Anchor: dark open water where only the Net Boat can go.

- Road A (fractions of width and height): (0.04, 0.30) rift A, (0.10, 0.70), (0.187, 0.22), (0.273, 0.70), (0.36, 0.22), (0.42, 0.50), (0.485, 0.50), Anchor (0.50, 0.50).
- Road B (the same shape turned half a turn): (0.96, 0.70) rift B, (0.90, 0.30), (0.813, 0.78), (0.727, 0.30), (0.64, 0.78), (0.58, 0.50), (0.515, 0.50), Anchor (0.50, 0.50).
- Deep water: north bay (0.42 to 0.58 wide, top edge down to 0.29 at its tip) and south bay (the mirror, up to 0.71). No ordinary tower on deep water; Net Boats only there.
- Buildable: the flats everywhere else. No-build: the Locks bar corner, the Anchor rock, the deep bays.
- **Coverage score 0.71** (Barnacle Wreck 0.90; target for joined roads 0.9 to 1.1). Roads that never meet score lower, as Mr. Scott expected on Dec 12: no tower reaches both roads well, so the best spot covers about 60% of one road and none of the other. Roads 1,906 px each at 1400 wide (Barnacle Wreck 1,950). Shared road 0%. The roads come no closer than 175 px before the Anchor. Longest straight run 20%.
- **Two strong areas,** one per road: inside road A's folds at (0.23, 0.47) and inside road B's at (0.77, 0.53).
- **This level's map idea:** the first World 4 maps taught covering two roads that join. Here the roads never meet, so every plan must split: two halves to defend, one Anchor. A Golem trap on one road leaves the other road open (section 8).
- Tries: 72 sketches (`m1.json`): two, three or four folds a side, flat or pointed folds, rifts high or low, with no water, a small lagoon or a large lagoon round the Anchor (0.45 to 0.71). A deep trench round the Anchor was tried and dropped: it pushed every tower away from the Anchor, so one Sentinel Lens could not watch the last stretch of both roads.

## 2. How the openings come in

Both rifts from Wave 1. Every group alternates rift A and rift B, except the Pirate Wraiths and the Leviathan, which come only from rift B (east): the Leviathan's ghost crew. The first Pirate Wraith comes alone at the end of Wave 1 and the first Eel Strike alone at the end of Wave 2. The Leviathan comes once, in the Final Wave (after the Rift Seal), on the east road.

## 3. New tower: the Net Boat

The Net Launcher becomes the **Net Boat** (Mr. Scott, Dec 12): a small boat anchored in deep water, with a net launcher on its deck. It is placed only on deep water (the two bays) and never moves. Same job and numbers as the planned Net Launcher.

| | Cost | Range | Slow | Nets |
|---|---|---|---|---|
| Level 1 | 88 | 8.0 | 50% | slows ground and air |
| Level 2 | +62 | 8.0 | 50% | |
| Level 3 | +92 | 8.0 | 50% | |
| Specialty A **Grounding Nets** | 145 | 8.5 | 55% | pulls a flier to the ground for 2.5 s, at most once every 5 s per flier |
| Specialty B **Barbed Nets** | 145 | 8.5 | 50% | 10 damage a second to netted creatures |

- Both specialties open with the tower (no reward path, as the Fog). Zap does nothing to it (electric resist 1.0, as planned). Claude's call: at most 2 Net Boats on the field.
- **Its job:** Grounding Nets bring Pirate Wraiths and Jelly Drifters down where ground towers, the Flamethrower and the Fog can hit them. It slows the Leviathan a little (slow resist 0.6).
- From the bays a boat reaches the inner fold of each road and the last stretch before the Anchor.
- Card text: "Net Boat. Goes on deep water. Its nets slow creatures. At most 2." Grounding Nets: "Nets pull fliers down to the ground." Barbed Nets: "Nets that hurt."
- **The Lab cannot build boats yet:** the robot only knows land spots. The draft health assumes no Net Boat, so a student who uses one has an easier time than the numbers say. Stage 2 adds water spots to the robot, and stage 6 tunes with the boat in.

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Eel Strike** (new) | 150 | 2.2 | ground, slow resist 0.3, **leaps Golems and Spike Pits** | 2 / 5 / 10 | 1.0 |
| Pirate Wraith | 190 | 1.6 | flies, camo (only a Sentinel Lens reveals it), arrow resist 0.4 | 2 / 6 / 18 | 1.0 |
| **The Leviathan** (boss) | **1,600** (plan 3,200) | 0.5 | ground, armor 0.5, fire resist 0.3, slow resist 0.6, gravity resist 0.95, a Golem cannot hold it, **Deep Call** | 14 / 90 / 18 | 1.6 |

**The Eel Strike** (Mr. Scott, Dec 12): a fast sea eel that leaps over a Stone Golem (it is never held) and over a Spike Pit (it takes no Spike Pit damage). It does not leap the Poison Fog cloud or a Gravity Snare (Claude's call: those are clouds and fields, not things on the road to jump). Claude's numbers: tougher than a Tide Runner (100) and slower (2.6), so it is a different problem: hit it with damage along the road, not traps. Eel Strikes are 12% of the level's creature health.

**The Pirate Wraith** keeps its planned numbers. Claude's call: half the planned count (18, from 34) and only on the east road. At the planned count on both roads, even plans with two Lenses lost to them on Easy and Hard (section 7).

**The Leviathan.** It comes once, in the Final Wave (the wave after the Rift Seal), on the east road. One rule beyond its numbers:
- **Deep Call:** at two thirds and at one third of its health it calls 3 Eel Strikes beside it. They leap any Golem or Spike Pit near the boss.
- If the student's locks are not full by Wave 7, Wave 7 plays without the Leviathan and the waves go on, as with the Frostfang Wyrm. It never comes in an extra wave or a bonus wave.

**Why the boss changed (robot evidence):** at the planned 3,200 health no plan won Hard at any health from 0.08 to 0.25 (the Leviathan reached the Anchor). Taken out of the waves, Hard won 48% at 0.16. At 1,200, 1,600 and 2,000 the results were close (27, 21, 22% at 0.16, 2 seeds); 1,600 keeps it a real boss. Only towers on the east road can reach it, so half health is the fair cut (the Frostfang Wyrm went from 2,200 to 1,400 for the same reason).

Intel cards (Claude's text; stage 2 checks every word for the card's world rule):
- Eel Strike: "A fast eel. It leaps over a Golem or a Spike Pit. Hit it as it runs."
- Pirate Wraith: "A ghost that flies. You can not see it without a Lens. It comes from the east."
- The Leviathan: "A sea beast as big as a ship. Its shell is thick. Hurt it and it calls eels."

## 5. Waves (draft, `tools/power-plan/step8w4l5/waves_draft.json`)

Seven waves, wave health 1.12 to 2.55 (the planned numbers). (B) = east road only. Fliers are 16% of creature health (Barnacle Wreck 15%).

| Wave | Label | Creatures (in order) |
|---|---|---|
| 1 | intro | 5 Reef Crabs, 6 Gull Swarms, then 1 Pirate Wraith alone (B) |
| 2 | intro | 5 Mirror Crabs, 2 Pirate Wraiths (B), 2 Barnacle Brutes, 4 Tide Runners, then 1 Eel Strike alone (B) |
| 3 | normal | 4 Brutes, 2 Pirate Wraiths (B), 3 Sirens, 5 Jelly Drifters, 4 Eel Strikes |
| 4 | test | 6 Reef Crabs, 2 Deep Lurkers, 2 Pirate Wraiths (B), 8 Eel Strikes |
| 5 | normal | 7 Mirror Crabs, 5 Brutes, 3 Pirate Wraiths (B), 4 Sirens, 12 Gull Swarms, 4 Eel Strikes |
| 6 | spike | 6 Brutes, 8 Jelly Drifters, 2 Deep Lurkers, 4 Pirate Wraiths (B), 6 Tide Runners, 6 Eel Strikes |
| 7 | spike | the Leviathan (B, Final Wave only), 4 Sirens, 6 Brutes, 4 Pirate Wraiths (B), 2 Deep Lurkers, 6 Eel Strikes |

**Changed from the planned waves:** Eel Strikes added (they replace 1 to 4 Tide Runners in Waves 2, 4 and 6 and join the rest); Pirate Wraiths halved and moved to the east road; the Leviathan only in the Final Wave on the east road. No breather (locked plan). Start 700 crystals (planned), Anchor 20.

## 6. Rules already in the game, and what is new

In the game: two roads, World 4 reading pay x1.15, kill cap 46 a wave, camo and the Sentinel Lens, every World 4 tower and creature, the Rift Seal (World 4 pays 6 word reads), boss bars, Final Wave only groups.

New for stage 2:
- **Roads that never meet** (two road lists that share only the Anchor point). The game already draws and runs two roads; stage 2 checks nothing assumes a shared road.
- **Deep water:** a no-build area that only the Net Boat may use (the game's ground rule plus a water list; the Lab the same).
- **The Net Boat** (the Net Launcher's numbers, Grounding Nets already in the Lab), the Eel Strike's leap, the Leviathan's Deep Call and "a Golem cannot hold it", Intel and Spanish for three creatures and the boat.
- **The Lab robot,** four changes (all used for this brief on a scratch copy; `lab_patch_bot.diff`, `lab_patch_sim.diff`): on a map whose roads never meet, the kill box keeps a second centre on the far side and splits towers between them; it owns one Lens per road; each Lens moves to the free spot nearest its air towers (a student who reads the Intel card does this); and (stage 2, not yet written) water spots for the Net Boat. Without the first three the robot built every tower round one road and one Lens in a random place, and lost every plan.

## 7. Health (draft, on the sketched roads)

Winning plans (share of every plan the robot tried that won), the method from `docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md`. Hard and Expert 8 Lab seeds, Easy and Normal 4.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.06** | **0.10** | **0.09** | **0.11** |
| Winning plans | about 70% (0.05: 70%) | 59% | 45% | 23% |
| Random plans win | 45% | 30% | 11% | 2% |
| Best plan wins / Anchor left | 95 / 95 | 100 / 99 | 100 / 100 | 93 / 75 |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Barnacle Wreck health | 0.16 | 0.30 | 0.28 | 0.30 |
| Power Plan starting health | 0.24 | 0.29 | 0.243 | 0.257 |

- **Why the numbers are so much lower than Barnacle Wreck's:** a tower here helps on one road, not two. The health number scales each creature, so the same fight on two separate roads needs weaker creatures. Expected (Dec 12 decision: "lower health to match").
- **Normal, Hard and Expert are on target.** Expert at 0.12 gave 13% (best plan 80 / 61), so 0.11.
- **Easy is 15 points under its target,** and lower health does not fix it (0.05: 70%; 0.10: 57%). Random plans lose to the Pirate Wraiths: a plan with no Lens near the east road lets every wraith through. With the wraiths visible on Easy, Easy is **85%** at 0.06 (random 71%). This is question 1.
- A lighter Easy and Normal wave list (fewer wraiths, half the gulls) changed Easy and Normal by under 5 points, so there is one wave list for every difficulty.
- Stage 6 sets final health on the traced roads with the Net Boat in the Lab; Mr. Scott's play check decides.

## 8. Rule 3 and the Golem trap

**Rule 3 (no tower carries the level), Hard, 8 seeds, at 0.095:** control about 41% (0.09: 45, 0.10: 38).

| Without | Fog | Flamethrower | Laser | Tesla | Mortar |
|---|---|---|---|---|---|
| Winning plans | 46 | 48 | 46 | 44 | 47 |

All pass: no single tower carries the level. With two roads every plan spreads its money, so no one tower is decisive.

**The Golem trap (Mr. Scott, Dec 13; target: the trap no longer wins 8 of 8).** The Lab's Test Plans cannot build a Lens, so these runs turn the wraiths' camo off to see the trap itself.

| Golem trap plan (Test Plans, 8 rolls) | Hard | Expert |
|---|---|---|
| This map, Eel Strikes leap | 1 / 8 | **0 / 8** |
| This map, Eel Strikes do not leap | 1 / 8 | 0 / 8 |
| Barnacle Wreck's road, these waves, leap | 4 / 8 | 6 / 8 |
| Barnacle Wreck's road, these waves, no leap | 4 / 8 | 7 / 8 |

- **The map breaks the trap.** One fold holds only one road, so the other road walks to the Anchor. The eel leap by itself takes the trap on a joined road from 7 to 6 of 8: Eel Strikes are 12% of the creatures, so most creatures are still held. Target met.
- The robot's own plans do better with no Golem at all here (Expert at 0.12: 25% with no Golem, 13 to 15% with Golems, leap or not). No Golem change.
- **Later levels:** on maps where roads join (Worlds 5 to 8), the Eel Strike alone will not stop the trap. Each later brief with a joined road gives leaping creatures a bigger share, or uses a map type from the Dec 12 list (roads that never meet, bridges with no trail towers). Weaken the Golem only if a joined-road level's trap still wins 8 of 8.
- **Watch:** the Frost ambush plan (a Frost Totem at a rift, damage towers round it) wins Expert 6 of 8 with camo off. With camo on it loses (no Lens). Stage 6 checks it with Lenses.

**Mr. Scott's no-Golem win on Barnacle Wreck Expert (Dec 13):** won with the Anchor at 2 of 20, no Golem. That is the Expert feel we want. It confirms Test 98: the Golem trap made Expert easy; without it Expert is right at 0.30.

## 9. Reading

- **Locks: ea, ow, oo,** the three teams with two sounds. **Changed today (Claude's call):** the ea lock counts both ea sounds. The six head words (head, breath, dread, threat, spread, wealth) count toward it, as both ow sounds count toward the ow lock and both oo sounds toward the oo lock. Lock words: ea 13 (7 long, 6 short), ow 12 (6 snow, 6 cow), oo 15 (8 moon, 7 book). The flexing strategy ("try one sound; if it is not a word you know, try the other") is the boss level's skill.
- **Runes, changed today:** all 23 were review (none for the locks). Five review runes (sloik, proist, smoil, stoap, floam) became oo runes with the moon sound: **ploon, sloof, throom, spoom, gloof**. No ea or ow runes (DESIGN rule: those spellings have two sounds, so a made-up word has no right answer). Runes now: oo 5, ee 4, ai 3, oa 4, oi 3, igh 2, ou 1, aw 1.
- **Pool:** 69 real words, 23 runes, rune share 0.30. `tools/check_decodable.py --plan docs/word-plan.json`: 0 flags.
- **Each word carries its own sound** (World 4 rule): ow_cow for owl, growl, howl, frown, crowd, brown; oo_book for hook, crook, shook, brook, stood, wool, hood; e (short e) for the head words; the moon sound for the other oo words and every oo rune.
- **Speech (the World 4 rules, unchanged):** oo accepts either oo sound; long or short o misses. ow wants the word's own sound. ea long wants long e; head words want short e (long e is a miss and shows the ea card). ew and ue review words accept oo or yoo.
- **Rule cards:** the three flexing cards already in the game (ea as in head, ow, oo). No new card.
- **Spanish:** cognates are few; ow as in cow and oo as in book have no Spanish match (both accepted where the World 4 rules say). Swap sets are in the word plan.
- **Battle orders:** 12 new cards for the boss (`docs/W4-L5-ORDERS-AND-SEAL.md`), drawn with the four World 4 banks; at least one boss card a battle; 0 flags. Names: the sea beast, the dead crew, the eel, the net boat.
- **Rift Seal: "The Deep Went Still."** Short 26 words, normal 61, long 89 (the game counts 89); 0 flags. The battle pauses for it (as in Stormspire Keep). Tap checks written for each length.
- **New clips:** 8 for the orders and Seal (boom, dead, foam, gloom, leap, us, and the heart words there, water), plus the five new runes and the pool's words that have no clip yet (stage 2 counts them against the Studio).

## 10. Art (bank before the World sitting; stage 2 writes the full art list with the World 4 style lock)

1. Map painting: a drowned sea shrine at low tide; the Anchor on a broken altar in the middle; two deep bays (top and bottom middle, dark open water); a sea cave on the west edge (rift A) and a reef with a rotting hull on the east edge (rift B); two zigzag roads across wet sand flats, tide pools, broken pillars.
2. Net Boat: a small rowboat or skiff with a net launcher on the bow, floating, seen from above at the game's angle.
3. The Leviathan: a huge armored sea serpent or sea dragon, barnacled shell plates, drawn about as big as the Frostfang Wyrm. Not cute.
4. Pirate Wraith: a ghostly pirate figure that flies, torn coat, faint teal glow. It is drawn with the camo shimmer the Mist Stalkers use.
5. Eel Strike: a long fast eel with short fins, mid-leap. Different from the Tide Runner (a four-legged eel-lizard): no legs.
6. Effects in code: the leap (an Eel Strike arcs over a Golem or Spike Pit), nets from the boat, the Deep Call (a ripple and three eels).

## 11. Prompts (stage 2 writes them; three AI Studio sittings)

1. **Words:** the pool with the rune swaps and the ea lock rule (prewritten), the orders and the Seal, clips. Sync.
2. **World:** map (paint, trace both roads and the bays; Sync now). Net Boat (deep water only, at most 2), Eel Strike leap, Pirate Wraith, the Leviathan and Deep Call, Intel and Spanish, Lab lists and the four robot changes (prewritten). Draft waves and health. Sync.
3. **Fixes and balance:** final health on the traced roads with the Net Boat in the Lab, rule 3, the Golem and Frost ambush checks.

## 12. Questions for Mr. Scott

1. **Pirate Wraiths on Easy.** They are invisible without a Sentinel Lens. On Easy, plans with no Lens on the east road lose to them, so Easy wins about 70% of plans (target 85 to 95%). My pick: on Easy only, the wraiths are visible (a faint shimmer you can still shoot); Easy then wins 85%. Normal and up stay invisible. The other way: keep them invisible on every difficulty and accept a harder Easy for the boss.
2. **The Net Boat.** My plan: you tap a deep bay to place it, it stays anchored, and there can be 2 at most. Does a boat that cannot move feel right, or would you rather it drift slowly back and forth in its bay (a look only; same reach)?
3. **The Leviathan's road.** My pick: it comes up the east road with its ghost crew, so students learn to make the east side strong before the Final Wave. The other way: it comes from whichever rift has fewer towers (harder; punishes a lopsided plan).

**Answers (Mr. Scott, Dec 13):** 1. **Yes:** on Easy only, Pirate Wraiths are visible (a faint shimmer you can shoot); Easy draft stays 0.06 (85% in the Lab with them visible). Normal and up stay invisible. 2. **Anchored:** the Net Boat stays in one spot in its bay. 3. **The east road:** the Leviathan always comes up the east road.

Decided without asking (reading and balance are Claude's call): this is the boss level and holds both Dec 12 ideas; the map with roads that never meet and two deep bays; the Eel Strike's numbers and that it does not leap the Fog or a Gravity Snare; the Leviathan at 1,600 with Deep Call; wraiths halved and on the east road; at most 2 Net Boats; the ea lock counting both sounds; the rune swaps; the orders and the Seal; one wave list for every difficulty; no Golem change.
