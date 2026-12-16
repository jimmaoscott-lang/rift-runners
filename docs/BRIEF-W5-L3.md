# Level brief: W5-L3 Obsidian Hall (World 5, level 3)

Written December 16, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at 0ea83e6 (Lava Steps built). Tools and raw results: `tools/power-plan/step9w5l3/` (README there). Map picture: `docs/W5-L3-map-sketch.png`. Orders and scout reports: `docs/W5-L3-ORDERS.md`. Art: `docs/ART-LIST-W5.md` (Level 3). Reading decisions: `docs/DESIGN.md` section 24.

## Where the level stands

| Part | State |
|---|---|
| World gate | Done at W5-L1 |
| Words, runes | Pool in `docs/WORD-PLAN.md` (W5-L3 Obsidian Hall): 57 real words, 23 runes, 8 Spanish swap sets. Checked today: 0 flags. Locks ore, oar, w rule |
| Map | Painted by Mr. Scott and traced (section 1b, Dec 16). Follows the sketch |
| Tower and creatures | Prism Tower, Obsidian Knight, Smoke Phantom at the locked Power Plan numbers, plus two rules (section 4) |
| Waves and health | Draft on the traced map (section 1b): Easy 0.12, Normal 0.22, Hard 0.25, Expert 0.27. Rule 3 passes. Sections 5 and 7 are the sketch drafts |
| Battle orders | 48 written, 0 flags; keys and choices 0 flags (`tools/battle-orders/w5l3_orders.py`) |
| Scout reports | Six written, 0 flags (`docs/W5-L3-ORDERS.md`) |
| Art | All four banked (Studio d79e5bf): map, Prism Tower, Obsidian Knight, Smoke Shade. Checked against `docs/ART-LIST-W5.md` (section 1b) |
| Prompts | Written at stage 2, after the map is traced |

## 1. Map: two galleries and one nave

An old roofless hall cut into the volcano. Two rifts, high on the west and east walls. Each road loops up through its own side gallery and comes back down; the two roads **join** at the head of the nave and become one road that winds down the nave, around black glass pillars, to the Rift Anchor (the Obsidian Throne). Cinder Gate had two roads that crossed; Lava Steps had one road. This is the third kind: two roads that merge. It also fits the camo lesson: one Sentinel Lens on the nave sees every Smoke Phantom from both rifts, while a Lens in one gallery sees only half of them.

- **Road A (fractions of width and height):** rift (0.04, 0.22), (0.18, 0.22), (0.18, 0.10), (0.34, 0.10), (0.34, 0.34), the join (0.50, 0.34). **Road B** is its mirror from the rift at (0.96, 0.22).
- **The nave:** (0.50, 0.34), (0.50, 0.44), (0.35, 0.44), (0.35, 0.64), (0.65, 0.64), (0.65, 0.78), (0.50, 0.78), the throne (0.50, 0.86). Warden (0.42, 0.84).
- **Pillars** (no towers): eight black glass columns, two of them inside the nave's first bend. No lava and no bridge on this map, so no bridge rule.
- **Coverage score 0.96** (target 0.9 to 1.1; Lava Steps 0.89). Roads 2,309 and 2,300 px, 57% shared, longest straight 20%. One strong area: **the nave floor** inside the first bend, around (0.45, 0.52), between the pillars, where a tower reaches both sides of the bend.
- **Tries** (`m1.json`, `mfinal.json`): 54 sketches with three join heights, three gallery shapes and three nave shapes scored 0.55 to 1.20. A straight nave scores 0.55 to 0.78 (too easy to cover a little of); an S nave with long galleries 0.72 to 0.91; the short U gallery with a one-bend nave 1.10 to 1.20 (too stingy). The U gallery with a two-bend nave scored 0.93 to 1.08; the eight final tries (join height, nave width, pillar set) 0.96 to 1.07. **Chosen: join 0.34, nave half-width 0.15, eight pillars, 0.96.**

## 1b. Stage 1b: the traced map (Dec 16, Claude, Opus)

**The painting follows the sketch.** Mr. Scott synced it on Studio d79e5bf with the three sprites. Both galleries, the join at (0.50, 0.34), the nave's two bends and all eight pillars sit where the sketch put them (within about 10 px). Three small changes, all fine: the west rift sits a little lower, at (0.04, 0.29), with a purple ramp climbing to the gallery; the east rift sits a little higher, at (0.96, 0.22), with a flat purple stretch; and the nave's last turn ends at the side of the Obsidian Throne at (0.51, 0.79), so the throne sits higher than the sketch's dais (0.86). The roads are 2,430 and 2,436 px (sketch 2,309 and 2,300). Two fallen pillar pieces lie on the floor (west of the west gallery and south of the east rift).

**What was traced** (`tools/placement/w5l3/`, README there):
- **Roads:** 13 corners each, measured by hand on 2x zoomed copies with a 20 px grid; the last 7 (the nave) are shared. 24 points each, no loop (worst turn 150 degrees in 20 px; the limit is 180). Off the painted stone only at the two rift mouths and the glowing stone by the throne.
- **Rifts** (0.041, 0.286) and (0.964, 0.221). **Anchor** (0.505, 0.79) at the throne. **Warden** (0.42, 0.84), as sketched.
- **Pillars** (no towers): the eight black glass columns, 56 px across on the painting, as no-build shapes in the level and in the tower ground.
- **Tower ground** (`tools/placement/areas.json` `w5-l3`, rows in `tools/placement/w5l3/buildGround_w5l3.ts`): the hall floor minus the west and east crags, rifts and broken walls, the top wall, the throne and dais, the two fallen pillars, the eight pillars, two rock spots and the painted road. 1,240 legal spots on a 20 px grid (Lava Steps 965). Picture: `docs/W5-L3-map-traced.jpg`.
- **Sprites:** Prism Tower (a clear crystal prism in a brass claw on the barrel base, rainbow glint), Obsidian Knight (black glass armor with orange cracks, tall shield, purple helmet slit) and Smoke Shade (hooded smoke, orange eyes, trailing wisps) all match their art list entries; 512 x 512, white background, 22 to 40 KB.

**Health on the traced map (new draft):**

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **New draft** | **0.12** (same) | **0.22** (same) | **0.25** (same) | **0.27** (was 0.25) |
| Smart plan A (re-placed, `smart/A_traced.json`) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 19.4 | 8 / 8, Anchor 16.5; fresh seeds 8 / 8, Anchor 19.5 |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 20 | 0 / 8 (7 / 8 at 0.14) | 0 / 8 | |
| Robot: winning plans | 87% (random plans 77%) | 64% | 39% | 32% at 0.25, 24% at 0.27 |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert 0.27:** re-placed for the real map, plan A won every game at 0.25 with the full Anchor. At 0.27 it wins 8 of 8 with 16.5 Anchor left (19.5 on fresh seeds); at 0.28 it drops to 7 of 8, at 0.29 to 6 of 8. The re-placement moved its Harpoon to the west nave wall (0.35, 0.73), the Prism to the floor just west of the nave's west leg (0.30, 0.51) and the Lens into the nave pocket (0.40, 0.57), where it sees both roads after the join. The robot reads 24%, just under its band (it was 32% at 0.25).
- **Hard 0.25 stays:** robot 39% (band 40 to 50; 41% on the sketch). Plan A wins easily; the careless plan loses by Wave 2.
- **Normal 0.22 stays:** the careless plan still loses every game, as on the sketch, because it never sees the shades (Mr. Scott's Dec 16 call: camo on Normal). It wins 7 of 8 at 0.14. Robot 64%.
- **Easy 0.12 stays:** robot 87%; the Test Plans' random plans win 36 of 40 (90%), the floor check.

**Rule 3 on Hard 0.25** (4 Lab seeds, control 39): without the Prism 38 (1 under), Lens 41, Tesla 32 (7 under), Harpoon 32 (7 under), Rocket 34 (5 under), Poison Fog 36, Cryo 38. Every tower passes; the limit is 15 under.

**Test Plans** (`results/traced/tp.out`): almost the same as the sketch. Easy: every plan wins, random 36 of 40. Normal: Golem trap, Intel cards and One of each win; plans with no Lens lose (the camo gate); random 9 of 40. Hard: every fixed plan loses (Golem trap 1 of 8, Anchor 3%). The "Rocket required on Hard" alarm comes from plans that lose Hard anyway; the robot's rule 3 above passes. The two Intel warnings go away when stage 2 adds the Intel entries.

**For stage 2:** use `tools/power-plan/step9w5l3/map_traced.json` and `waves_traced.json` (the draft waves with Expert 0.27). The scratch patch in the step9w5l3 README (arrows do nothing to the knight; light passes the shield) is still Lab only.

## 2. How the waves come in

Every group alternates between the two rifts (the Cinder Gate rule), so both galleries always see creatures. Each wave leads with a different creature (for the scout question): Wave 1 slugs, Wave 2 imps, Wave 3 phantoms, Wave 4 knights, Wave 5 mites, Wave 6 drakes, Wave 7 knights. The first Obsidian Knight comes alone at the end of Wave 1. Two Smoke Phantoms scout at the very back of Wave 2 (Mr. Scott, Nov 22: the first camo creature scouts alone early, as a warning), after the scout report says "A new beast is at the back."

## 3. New tower: the Prism Tower

| | Cost | Damage | Range | Rate | Beams |
|---|---|---|---|---|---|
| Level 1 | 165 | 13.5 | 9.5 | 1.3 | 3 (jump 4.2) |
| Level 2 | +110 | 19.5 | | | |
| Level 3 | +165 | 27.0 | | | |
| Specialty A **Rainbow Prism** | 230 | 28.7 | 10 | 1.35 | 5 (jump 4.8) | **Opens in World 6** |
| Specialty B **Solar Prism** | 230 | 38.2 | 10.5 | 1.4 | 2, grows hotter on the same target (+40% a hit, as the Laser Turret) |

- **Laser damage.** The beam hits its target and jumps to two more creatures nearby (the Tesla's chain, with laser damage; the Lab already fights it this way). It hits ground and fliers. It never aims at a creature lasers cannot hurt (the Mirror Crab rule).
- **Beams pass through a knight's shield** (section 4). This is what makes the Prism the knight answer.
- World 5 reward specialties stay open. Swarm Rockets and Deep Freeze still open in World 6.
- Card text: "Prism Tower. Fires a beam of light that splits and hits three creatures. Light goes through a knight's shield." Solar Prism: "Two strong beams that grow hotter on the same target." Rainbow Prism: "Splits into five beams. Opens in World 6."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Obsidian Knight** | 420 | 0.95 | ground, armor 0.3, shielded, arrows do nothing | 4 / 10 / 18 | 1.2 |
| **Smoke Phantom** (name: question 2) | 170 | 1.6 | ground, camo, fire resist 0.5 | 2 / 5 / 18 | 1.0 |

- **Arrows do nothing to the knight** (arrowResist 1, the Power Plan's "Pierce does nothing"). It works like fireproof: Archers still shoot it, the shot shows the small NO HARM puff, and the student learns to pick another tower. Only Archer arrows count as arrows; Harpoon, Rail and Flak are not arrows. New in the game at stage 2 (a `arrowCannotHurt` beside `fireCannotHurt`); new in the Lab too (it gave arrows the usual 22% floor).
- **The knight's shield** halves every hit except zaps, blasts and beams of light. The Lab has had this since the Power Plan (shielded: half damage except zap, true damage and level 3 blast towers); **Claude's call: light gets through too** (laser damage: the Prism, the Laser Turret). Without it the Prism did 35% to a knight and the Tesla 100%, so the level would have taught the Tesla again, as Lava Steps did. The game engine has no shield rule yet: stage 2 adds it. Later shielded creatures (Worlds 6 to 8) get the same rule; their briefs recheck.
- **Smoke Phantom: camo** (the S-134 rule, already in the game and the Lab). Towers can aim at it only inside a Sentinel Lens ring. Area damage that picks no target (Poison Fog, acid, spike pits, blast splash) still hurts it, so the Lens is the clean answer but not the only one (rule 3 below). **On Easy it is plainly visible** (Claude's call, the Pirate Wraith rule S-204).
- **The problem this level teaches:** two kinds of hard target at once. The knight shrugs off arrows and halves most hits; the phantom cannot be aimed at until something sees it. The Prism (light through the shield, three beams) and one Lens where the roads join are the answers.
- Intel cards (World 5: no audio, written to the grade level):
  - Obsidian Knight: "A knight in armor of black glass. Arrows do nothing to it, and its shield blocks half of most hits. Zaps, blasts and beams of light get through."
  - Smoke Phantom: "A shape of living smoke. Towers can not aim at it unless a Sentinel Lens can see it. Clouds of poison and blasts still hurt it."

## 5. Waves (draft, `tools/power-plan/step9w5l3/waves_draft.json`)

Seven waves, wave health 1.0 to 2.6 (the planned numbers). Start 640 crystals, Anchor 20.

| Wave | Creatures (in order) |
|---|---|
| 1 | 2 Magma Slugs, 6 Ash Imps, then 1 Obsidian Knight alone |
| 2 | 6 Imps, 2 Lava Drakes, 9 Spark Mites, 2 Knights, then 2 Smoke Phantoms at the back |
| 3 | 6 Phantoms, 2 Knights, 2 Slugs, 9 Imps, 2 Drakes, 10 Mites |
| 4 | 3 Knights, 2 Slugs, 7 Phantoms, 13 Mites, 2 Drakes, 11 Imps |
| 5 | 16 Mites, 4 Knights, 9 Phantoms, 3 Drakes, 3 Slugs, 14 Imps |
| 6 | 3 Drakes, 10 Phantoms, 4 Knights, 16 Imps, 3 Slugs, 18 Mites |
| 7 | 5 Knights, 12 Phantoms, 4 Drakes, 22 Mites, 4 Slugs, 19 Imps |

**Easy** halves the Spark Mite flocks (the Cinder Gate rule) and keeps the Ash Imp flocks to a third; same types, same order.

**Changed from the planned waves (Lab evidence, `results/`):**
- **Order shuffled** so each wave leads with something different (section 2), and the new creatures come alone first.
- **Wave 1 and 2 Ash Imps cut** from 13 and 10 to 6 and 6. Easy's random plans lost to early imp flocks (74% won; target 85 to 90).
- **Easy Ash Imps to a third** (random plans 74% to 86% at 0.12). Imps are fireproof fliers; a random Easy plan often has no anti-air.

## 6. Rules already in the game, and what is new

In the game: camo and the Sentinel Lens (S-134), the Easy camo rule (S-204), fireproof, the World 5 pay rule and kill cap, the Easy wave list, intel cards without audio, scout reports and battle orders, every older creature.

New at stage 2:
- **Prism Tower** in the build menu (three beams, laser damage, Solar Prism; Rainbow Prism locked "Opens in World 6").
- **Obsidian Knight** (arrows do nothing, the shield rule in the game engine) and **Smoke Phantom** (camo, visible on Easy), Intel and Spanish.
- **Two roads that join.** The map shape is already supported (two paths, groups alternate); the nave is shared road.
- **The w rule tiles and speech** (DESIGN.md 24).

## 7. Health (draft, on the sketched roads)

Set by the smart plans (section 9); the robot's winning plans are the floor alarm. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.12** | **0.22** | **0.25** | **0.25** |
| Smart plan A (best style) | | 8 / 8, Anchor 20 | 8 / 8, Anchor 17.9 | 8 / 8, Anchor 14.8 (fresh rolls 8 / 8, Anchor 15.9) |
| Careless plan B | 8 / 8, Anchor 19.6 | 0 / 8 | 0 / 8 | |
| Robot: winning plans | 90% (random plans 83%) | 68% | 41% | about 33% (40% at 0.24, 26% at 0.27) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert 0.25:** plan A wins 8 of 8 on both roll sets with about 15 Anchor left (the brief standard); 7 of 8 at 0.26, 6 of 8 at 0.28. The robot reads a little above its band (it finds stronger plans than plan A). Stage 1b reruns both on the traced map; 0.26 is the next step if the robot stays high.
- **Hard 0.25:** robot 41% (band 40 to 50). Plan A wins every game with 18 Anchor; the careless plan loses by Wave 2.
- **Normal 0.22:** robot 68%. **The careless plan loses every game** (Lava Steps' careless plan won 7 of 8). It has Archers that do nothing to knights, Embers and a Flamethrower that do nothing to imps and mites, and one unupgraded Lens; phantoms and imps leak by Wave 3 or 4. It wins 5 or 6 of 8 at 0.14. The Test Plans (section 8) show the main cause is camo: plans with no Lens lose Normal at any health. That is question 3.
- **Easy 0.12:** robot 90%; the Lab's random plans 83% (86% on the quick check). The careless plan wins every game.
- Lower numbers than Lava Steps (0.16, 0.22, 0.34, 0.34) because knights and phantoms take more than health to beat: many tower picks do little to them.

## 8. Rule 3 and the Test Plans

**Rule 3 on Hard 0.25** (a tower is required when plans without it fall 15 or more points under the control; 4 Lab seeds, `results/r3/`):

| Control | Without Prism | Harpoon | Rocket | Tesla | Lens | Fog | Cryo |
|---|---|---|---|---|---|---|---|
| 40 | 37 (3 under) | 38 | 39 | 40 | 40 | 41 | 43 |

Every tower passes. The Prism is wanted but not required. **The Lens is not required either:** the robot beats phantoms with Poison Fog, acid and blast splash, which hurt camo creatures without aiming. That keeps more than one way to win (the Dec 5 rule) while the Lens stays the clean answer.

**Test Plans** at the draft health (`results_tp_draft.out`, 8 rolls each; `results_tp_nocamo.out` the same with phantoms made visible; `results_tp_n16.out` with Normal at 0.16):
- **Easy:** every plan wins (random plans 37 of 40).
- **Normal: most fixed plans lose, because of the camo.** The Test Plans have no Smoke Phantom counter yet (no Intel entry until stage 2), so almost none places a Lens. Golem trap, Intel cards and One of each win; Kill box, Frost ambush, Gravity cluster, Rail sniper and Counter plan lose 0 of 8; random plans 12 of 40. Lowering Normal to 0.16 does not fix it (the same plans still lose 0 of 8). With the phantoms made visible, the same plans win at 0.22 (Frost ambush 7 of 8, Gravity cluster 8 of 8, Counter plan 8 of 8; random 18 of 40). So on Normal, seeing the phantoms decides the game; health barely moves it. Question 3.
- **Hard 0.25:** every fixed plan loses; random plans 1 of 40. The robot's own plans win 41% (it uses the Lens). The Test Plans' "Tesla required on Hard" alarm comes from plans that lose Hard anyway (the Lava Steps pattern); the robot's rule 3 above passes.
- **Too strong alone,** only with the phantoms made visible: Tesla, Rocket and Prism win Hard alone 8 of 8 (Tesla and Prism Expert too). With camo on, no single tower carries the level. Watch at stage 6 if question 3 changes the camo.
- Intel warnings for the two new creatures are expected (the Intel entries come at stage 2).

## 9. Smart plans (`tools/power-plan/step9w5l3/smart/`)

- **Plan A (best style, `A_draft.json`):** the robot's best Expert plan at 0.24 (`robot_x024.json`), with two late swaps for the drakes and imps: its Golem became a Flak Cannon at Wave 3 and its Spike Pit a Rocket Launcher at Wave 4. A Prism on the nave floor and an Acid Sprayer, Harpoon and Tesla from Wave 1, a Sentinel Lens in the nave at Wave 2 (it sees both roads after the join), a second Tesla and a Flamethrower at Wave 3, Cryo, Frost Totem and Poison Fog at Wave 4. Damage: Tesla 31%, Prism 24%, Cryo 14%, Fog 10%. Not yet moved to best spots (`smartopt.mts` runs on the traced map at stage 1b).
- **Plan B (careless, `B_draft.json`):** Archers at the gallery corners, Ember Cannons at the top of both galleries, a Flamethrower, a Rail Turret, a Golem in the nave, a lone Rocket, a late Tesla, one Lens in the nave at Wave 2, almost no upgrades. Arrows do nothing to knights; fire does nothing to imps and mites.

## 10. Reading

- **Locks: ore, oar, w rule.** Pool 57 real words: 15 ore, 7 oar, 27 w rule, and review 5 ar, 3 or. 23 runes (10 ore, 13 oar), rune share 0.30. 0 flags.
- **The w rule** is one lock with three sounds: wa says /ɑ/ (want, watch, wash, swap, squad), war says /ɔr/ (war, warm, warn, ward, swarm), wor says /ɝ/ (word, work, world, worm, worst). No w-rule runes: a made-up wa word cannot show the student which sound is meant. Details in DESIGN.md 24.
- **Speech:** ore and oar want /ɔr/, the same as or. Each w-rule word wants its rule sound; "want" with the short a of "ant" is a miss with the card.
- **Tap choices** never sound like the word: ore, oar and or never stand for each other (store: stoar), and no homophones (ore and oar, bore and boar, sore and soar, hoard and horde, wore and war, core and corps). For a w-rule word, the near choice swaps the w for another letter, so the plain vowel comes back: war and jar, warm and farm, word and cord, want and pant, wash and cash. That contrast is the rule.
- **Rule cards:** three. ore: "o, r and e make one sound: ore, like in more. The e is silent." oar: "o, a and r make one sound: oar, like in roar." Both end "or, ore and oar all say the same sound." w rule: "A w can change the vowel after it: want, war, word." Key words more, roar, war.
- **Heart words:** word, work and world stop being heart words here (the w rule reads them). four, pour, door, floor stay heart words.
- **Battle orders:** 48 (`docs/W5-L3-ORDERS.md`), 0 flags, 25 of 347 words use this level's locks. The knight is "the knight", the phantom "the shade" (question 2), the Prism's shot "the beam", the Lens "an eye" ("Keep an eye on the road"), the Anchor "the throne". "Hall" fails the check (all says /awl/; only wall passes, by the w rule), so no card says hall.
- **Scout reports:** six (Waves 2 to 7; the schedule uses 3, 5 and 7), 0 flags. Example, before Wave 3: "The scout saw the shade first. Then come the knight, the slug, the imp, the drake and the mite herd."
- **New clips:** 24 order words with no clip yet (more, roar, score, soar, store, war, warn, watch, wall, worm, work, world and others); most come with the pool. floor, move, wear and want are heart or pool words.

## 11. Art (`docs/ART-LIST-W5.md`, Level 3)

1. **W5-L3-A map,** painted first (stage 1b): the hall floor, two galleries, the join, the nave, eight pillars, the Obsidian Throne. 1400 x 782, under 300 KB.
2. W5-L3-B Prism Tower. 3. W5-L3-C Obsidian Knight. 4. W5-L3-D Smoke Phantom.
3. Effects in code: the beam splitting into three; the knight's shield shimmer and the arrow NO HARM puff; the faint phantom outside a Lens ring (already in the game).

## 12. Prompts (written at stage 2)

1. **Words:** pool, runes, swap sets, rule cards, w-rule tiles and speech, tap choices, orders, scout report data and clips. Sync.
2. **World:** the traced map, Prism Tower, Obsidian Knight (arrow and shield rules), Smoke Phantom, waves and health. Sync.
3. **Fixes and balance:** whatever stage 6 finds.

## 13. Questions for Mr. Scott

1. **Two roads that join.** My pick: two rifts whose roads loop through side galleries and merge into one nave (sketch `docs/W5-L3-map-sketch.png`). One Lens where they join sees both. The other way: one road again, like Lava Steps.
2. **The name "Smoke Phantom."** "Phantom" cannot be read until World 7 (ph and two syllables), so the cards need another word anyway. My pick: rename it **Smoke Shade** (both words can be read now; cards say "the shade"). The other way: keep Smoke Phantom on the build bar and Intel, and the cards still say "the shade".
3. **Camo on Normal.** In the Lab, plans with no Sentinel Lens (and little poison or blast) lose Normal at any health, even 0.16, because they never see the phantoms. With the phantoms visible, the same plans win at 0.22. The robot, which uses a Lens, wins 68% of its Normal plans. My pick: camo on Normal, Hard and Expert, visible only on Easy (the Pirate Wraith rule). Normal then teaches the Lens; the intel card, a battle order ("Keep an eye on the road") and the opening scene all point to it. The other way: phantoms visible on Easy and Normal, camo from Hard up (Normal then plays like Lava Steps).

**Answers (Mr. Scott, Dec 16):** 1. Two roads into one is fine. 2. Rename to **Smoke Shade** on every screen (code id stays `smokephantom`, the Power Plan's; cards say "the shade"). 3. Camo on Normal, Hard and Expert; the shade is visible only on Easy. Normal stays 0.22.

Decided without asking (reading and balance are Claude's call): the map shape and pillars; arrows do nothing to the knight (towers still shoot it, the fireproof rule); light passes the shield; the phantom visible on Easy; wave order and the cut Wave 1 and 2 imps; Easy imps to a third; draft health; no w-rule runes; the w-rule near choice (war and jar); singular names on cards; "an eye" for the Lens; "the throne" for the Anchor.
