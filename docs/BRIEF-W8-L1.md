# W8-L1 Rift Edge: level brief (stage 1)

Written December 25, 2026 (Claude, Opus). Studio 41341d5, read only (lint and build pass). All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w8l1/` (README there).

Rift Edge opens World 8, The Rift Core, the last world. It teaches what the Latin prefixes mean, and it is the first level where a student reads short phrases in the Forge.

## The World 8 gate (LEVEL-WORKFLOW rule 8): open

| Gate item | Result |
|---|---|
| Power Plan numbers for World 8 | **Locked as planned** (Dec 9 plan, [docs/POWER-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/POWER-PLAN.md)). Kill cap 80 crystals a wave, reading pay 1.15 times World 7's, start 820 crystals at W8-L1. The planned Photon Cannon, Rift Wraith and Void Hulk numbers were tested in this brief and stay as they are. Health is set per level by the workflow, as in Worlds 5 to 7 |
| Word plan | **Checked for W8-L1.** The pool is rewritten, 0 flags (section 10). World 8 rules are set: made-up word share 0.15, made-up words tap only, both as in World 7. The later World 8 pools still carry their Dec 6 drafts; each is rewritten at its own brief |
| Art list | **Started:** [docs/ART-LIST-W8.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), with the World 8 look, the map style lock and the four W8-L1 pieces |
| Reward specialties that open at W8-L1 | Arc Spear, Gamma Burst (it took Nanite Cloud's place), Ion Storm and Ghost Round. Nothing stays locked on this level. The Photon Cannon has no reward path: both of its specialties open with it |

## Where the level stands

| | |
|---|---|
| Level | W8-L1 Rift Edge, World 8: The Rift Core |
| Reading lesson | Latin prefixes: con- and com-, in- and im-, ex- and sub-, inter- and trans-. New: phrase cards |
| Map | Own map, sketch below. **Two rifts and two roads that run side by side to the camp, with a glowing crack between them** |
| New tower | Photon Cannon (slow, wide blast; goes through armor, shields and wraiths) |
| New creatures | Rift Wraith (fast; shots pass through it), Void Hulk (huge, armored, very slow, hard to slow further) |
| Waves | 7 |
| Start | 820 crystals |
| Health | **Replaced by section 1b (the painted map):** Easy 0.12 with half the creatures, Normal 0.30, Hard 0.36, Expert 0.38 with 10% more creatures. The waves stay as drafted |
| Level-only settings | The Chrono Tower's harm is 0.4 of normal, as on the last three levels |

## 1. The map (sketch)

**The painted map is traced: see section 1b for the real numbers.**

Picture: [docs/W8-L1-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift, tan = the two roads, thin violet line = the crack). Data: `tools/power-plan/step9w8l1/map.json`.

- **Two rifts:** one on the north edge at (0.24, 0.09), one on the west edge at (0.03, 0.34).
- **Outside road:** from the north rift, three bends, 1,873 px.
- **Inside road:** from the west rift, the same three bends one lane further in, 1,747 px.
- The roads run side by side about 74 px apart and meet only at the **Rift Anchor** (0.52, 0.82).
- **The crack** between them takes no tower. Neither does the open rift along the top edge and in the bottom-left corner. Message when tapped: "No tower can stand over the rift".
- **Coverage score 0.97** (band 0.9 to 1.1). About 1,609 tower spots. The strongest ground is the pocket inside the last bend, around (0.68, 0.70). Good ground: (0.48, 0.44) and (0.66, 0.43), on the two sides of the first long drop.
- **This level's map idea:** a road with two lanes. Every map so far with two roads made a student choose which road to guard. Here one good spot sees both, and the question changes to "which tower can hit both lanes at once?" That is the Photon Cannon's job: its blast is 78 px wide from the middle, so a shot at one lane reaches the other.
- **The game can already draw this:** two rifts and two roads are built (Rune Hall). The two swirls are real here, so nothing has to be switched off.
- Tries: `m1.json` (single roads far apart, 0.66 to 0.81) and `m2.json` (six pairs of lanes, 0.83 to 1.02). E is the pick because its two roads are the closest in length, so neither lane is the easy one. D (0.99) and F (1.02) scored a little higher with roads 20% apart.

## 1b. Stage 1b: the traced map (Dec 25, Claude, Opus)

Mr. Scott painted the map and synced it (Studio e877b5f, art only: one picture, 1400 x 782, 162 KB; lint and build pass).

- **The painting follows the sketch; no redo.** Two rifts, two lanes side by side with the violet crack between them, three bends each, and they meet only at the lamp. Coverage score **1.06** (sketch 0.97; band 0.9 to 1.1). Roads by the Lab: outside 1,719 px, inside 1,671 px, 3% apart. The strongest ground is the pocket inside the last bend, around (0.68, 0.69): the same place as on the sketch.
- **1,394 tower spots, all on open rock** (picture: [docs/W8-L1-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-map-traced.jpg)). No tower on the open rift (north edge and south-west corner), the crack, the two swirls, the four crystal clusters, the lamp or the two crates. Heat cracks and loose stones are rock. Trace tools: `tools/placement/w8l1/`.
- **Measured centre lines (painting px):** outside road from the north rift at x 340, y 204, x 815, y 408, x 1118, y 672, then the lamp. Inside road from the west rift at y 267, x 758, y 468, x 1068, y 614, then the lamp. Camp (0.526, 0.822). Worst turn 85 degrees in 20 px (limit 180).
- **Three small differences from the sketch, none a problem.** The lanes are about 63 px apart (sketch 74), so the Photon Cannon's blast reaches across more easily. The south-west rift climbs to 0.60 of the height (sketch 0.80); that ground was far from both roads. The Warden moved to (0.47, 0.885), left of the lamp; the sketch spot was on the crates.
- **Dark creatures will show.** The rock is a middle grey brown (average brightness 119 of 255; Keeper Throne's floor is 131) and the roads are much paler (about 200). Nothing is black.
- **Plans on the painting:** plan A needed no tower moved, B and C two each, E four.

### Health on the real map

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.12** (as drafted), half the creatures | 88.2% (4 seeds) | 85 to 95 |
| Normal | **0.30** (draft 0.28) | 65.8% (4 seeds) | 60 to 70 |
| Hard | **0.36** (draft 0.32) | 47.2% (8 seeds) | 40 to 50 |
| Expert | **0.38** (draft 0.36), 10% more creatures | plans A, C, E win 39, 36 and 38 of 40 | set by smart plans |

- The painted map is a little kinder than the sketch (coverage 1.06 against 0.97), so three numbers went up.
- Neighbors: Normal 0.28 gives 67.8%. Hard 0.32 gives 56.2%, 0.34 gives 53.2% and 0.38 gives 41.9% (8 seeds).
- **Expert, 40 fresh rolls with a 95% reader.** The sketch plans moved onto the painting won 37, 36 and 38 at 0.36 and 30, 36 and 35 at 0.38. Plans A and E were then improved on the real map (150 search steps each at 0.38). With those (A, C, E): at 0.36, 40, 36, 39; **at 0.38, 39, 36, 38**; at 0.40, 36, 30, 33. Expert still wins without the Photon Cannon (C) and without the Ion Beam (E).

### The checks

- **Rule 3 (Hard 0.36): passes for every tower.** Control 47.2% on eight seeds; without the Ion Beam 37.5%, **9.8 under** (limit 15). This was the noisy row in the brief and it is settled now. Every other tower on two seeds (control 48 on those two): Photon Cannon 4 under, Radar 1.5 under, and Chrono, Orbital, Phase Sniper, Prism, Arc Lance, Lens, Tesla, Flak, Laser, Cryo, Gamma Ray, Missile and Plasma within 1 under or above.
- **Ground-hold check (Expert 0.38): passes.** All 30 walls lose 10 of 10. `search.mts` tried 2,000 versions of each of eight compact walls and none wins a battle. Top road trap share 20% (Poison Fog; limit 35). Plan A wins 8 of 8 with the Anchor at 19.5; its top tower, the Photon Cannon, deals 29% (limit 60).
- **Smart plans** (`smart/*_traced.json`): A, C and E each win 8 of 8 on Easy, Normal and Hard with the Anchor at 18.8 or more. Careless plan B: Easy 8 of 8 (Anchor 14.4), Normal 0 of 8, Hard 0 of 8.
- **Test Plans** (with the two new Intel lines). Easy: ten plans win 8 of 8, random plans 31 of 40. Normal: Intel cards 7 of 8, One of each 6 of 8, the rest 0; random plans 8 of 40. Hard: Intel cards 2 of 8, the rest 0. **This is lower than on the sketch** (Hard was 6 of 8 at 0.32). A student who follows the cards wins on Easy and Normal; Hard takes more than the cards, as on Keeper Throne. Left to Mr. Scott's play (stage 8).
- **Final waves and health:** `tools/power-plan/step9w8l1/waves_traced.json` (the draft waves, unchanged). Raw output: `results/traced/`.
- **Not done:** the Test Plans alarms list (it needs the built level; stage 6). Nothing was played in a browser: the picture is not wired into a level yet. The tower ground was checked by eye on the picture; stage 2 runs `spot_check.py` and `engine_grid.py`.

## 1c. Stage 2: the code (Dec 25, Claude, Opus)

Everything is written and tested on a scratch copy of Studio 02faa1d. The Studio itself was not changed. Nine prompts are ready, S-447 to S-455: [docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Words batch:** S-447 (prefix tiles, six rule cards, the mic rule), S-448 (World 8, words, locks, 48 battle orders), S-449 (phrase cards), S-450 and S-451 (**171 new clips** and 7 rule lines). The 171: 47 real words, 12 made-up words, 18 word parts, 22 tap choices, 24 card words, 48 phrases.
- **World batch:** S-452 (Photon Cannon, Rift Wraith, Void Hulk), S-453 (map, waves, health), S-454 (scout reports), S-455 (looks, AI Studio's job).
- **Changed from the plan:** six rule cards that match the locks, in place of one card for each prefix. The phrase card has its own one-line rule.

### The mic on Latin prefix words (robot voices only)

| Reading | Forges | Sound check | Miss |
|---|---|---|---|
| Right, 550 readings | 511 | 32 | 7 |
| Prefix left off (port for import), 233 | 1 | 194 | 38 |
| Another wrong reading, 1,475 | 252 | 449 | 774 |

- Most of the 252 wrong readings that forge dropped only a soft last sound. The game forgives that, as it does for World 7 endings.
- Older words: 12,483 saved readings, three mic settings each, old code against new: 0 different.
- **Phrases:** 56 of 64 right readings pass, and 56 of 64 wrong ones are caught with the wrong word named. The mic can not split "last" from "lost".
- **No student or real adult voice has tried either one.** Mr. Scott's mic check matters more than usual on this level.
- Robot voice cost so far: 2,696 readings, about $1.50.

### The built level

- Built level against the Lab draft: 64 battles, 0 different. The game, the Lab and the map tool allow the same **1,381 tower spots** (stage 1b counted 1,394 before the crystals and crates were checked in the game).
- Robot on the built level: Easy 86.5% (2 seeds), Normal 65.3% (6 seeds), Hard 45.5% (2 seeds). All in band, so health stays at 0.12 / 0.30 / 0.36 / 0.38.
- Expert, 40 rolls: A 39, C 36, E 38. Careless plan B wins Normal 1 of 40. The ground-hold check passes.
- **Test Plans alarms: one,** "required tower: Photon Cannon on Hard". Smart plan C has no Photon Cannon and still wins Hard 4 of 4 and Expert 36 of 40, so no change was made. Intel cards still win Hard only 2 of 8.
- Headless Chrome at 1366 x 768 and 1093 x 614: words 45 of 45, world 40 of 40. Both map labels are clear at all four window sizes. Saved plans for the two levels before this one: 0 moved.
- **Not tested:** audio (the clips are not recorded), a real mic, a Chromebook.

## 1d. Stage 6 (Dec 25, Claude, Opus)

The built level passes ([Test 202](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Every balance number matches section 1c. The label "The Rift" moves to the left of the first rift (S-457).

## 1e. Hard after Mr. Scott's play (Dec 26, Claude, Opus)

Mr. Scott won Hard with the Anchor at 20 of 20. **Hard is 0.40 (S-459), was 0.36.** Robot 38.2% on four seeds; plans A, C, E win 40, 39, 39 of 40; Rule 3 holds (Ion Beam 12.2 under). The Lab's Mega Forge pay was too high (S-460): with the game's pay a 95% reader wins Expert 0.38 27, 9 and 25 times in 40 with plans A, C and E, and a reader who never misses 37, 30 and 39. Mr. Scott then won Expert with the Anchor at 2 of 20 and called it tough and about right, so Expert 0.38 is locked. He played Hard at 0.40 on his dials with no reading during waves and won with the Anchor at 1 of 20 ("perfect"), so Hard 0.40 is locked too. Full story: [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## 2. How the waves come in

Most groups take turns: one creature on the outside road, the next on the inside road. A single big creature takes one road, and the two roads take turns at that too. Both rifts are open from Wave 1.

## 3. The Photon Cannon

The plan's numbers, kept as they are:

| | Cost | Damage | Reach | Seconds between shots | Blast |
|---|---|---|---|---|---|
| Built | 260 | 47 | 11 | about 2.2 | 3.0 |
| Upgrade 1 | 175 | 67.7 | 11 | about 2.2 | 3.0 |
| Upgrade 2 | 260 | 94 | 11 | about 2.2 | 3.0 |
| Photon Burst (specialty, 340) | | 94 | 11.5 | about 2.1 | 4.0 |
| Photon Lance (specialty, 340) | | 188.1 | 12 | about 2.4 | 1.8 |

- **Its damage is "true" damage,** like the Phase Sniper's: armor and shields take nothing off it, and it hurts wraiths.
- **It hits ground and air.**
- **How much it matters.** It deals 20% of plan A's damage on Expert. Take the two Photon Cannons out of plan A and it falls from 37 wins of 40 to 8. A different plan with none (plan C) wins 34 of 40. On Hard the robot wins as often without it (Rule 3, section 8). It earns its price and nobody is forced to buy it.
- **On the cards it is "the light cannon".** ph says f waits for Null Field (W8-L2), so "photon" is a name on the tower button only.
- The blast is a soft ring that opens and fades. No flash, no shake.

## 4. The Rift Wraith and the Void Hulk

| | Health | Speed | Anchor damage | Crystals | Notes |
|---|---|---|---|---|---|
| Rift Wraith | 420 | 1.4 | 3 | 9 | The Sand Wraith rule with a new face: only light and true damage hurt it, and an Ion Beam hit makes it solid for 3 seconds |
| Void Hulk | 1,500 | 0.6 | 6 | 26 | Armor 0.55. Slows work half as well on it. The biggest regular creature in the game |

- A student already knows the wraith rule from Shifting Sands, so the new problem on this level is the hulk: it soaks up shots while faster creatures run past it.
- The hulk is the slowest regular creature here, so it is on the road long after the fast ones have passed. That is the warning on its card: "Start to hit it early and do not stop."

## 5. The waves (draft)

Normal, Hard and Expert list (Expert sends 10% more of each). `tools/power-plan/step9w8l1/waves_draft.json`.

| Wave | Creatures, in order |
|---|---|
| 1 | 8 Tomb Swarm, 2 Vault Guardians, then **1 Rift Wraith alone** on the outside road |
| 2 | 5 Jet Troopers, 2 Gilded Beetles, 2 Sand Wraiths, then **1 Void Hulk alone** on the inside road |
| 3 | 2 Rift Wraiths, 1 Rune Golem, 2 Shadow Twins, 5 Hornet Drones, 1 Gilded Beetle |
| 4 | 1 Void Hulk, 3 Crystal Spiders, 2 Rift Wraiths, 1 Vault Drake, 2 Gilded Beetles |
| 5 | 3 Rift Wraiths, 10 Tomb Swarm, 2 Shadow Twins, 1 Void Hulk, 6 Jet Troopers |
| 6 | 2 Void Hulks, 2 Sand Wraiths, 3 Crystal Spiders, 2 Vault Guardians, 3 Shadow Twins, 6 Hornet Drones |
| 7 (Final Wave) | 2 Rune Golems, 4 Rift Wraiths, 3 Crystal Spiders, 2 Void Hulks, 3 Shadow Twins, 2 Vault Drakes, 6 Jet Troopers |

- **Easy:** half of every count; the two lone scouts stay. Hidden creatures are plainly visible on Easy, as in World 7.
- Share of all creature health: Void Hulks 26%, Shadow Twins 14%, Rift Wraiths 12%, Crystal Spiders 12%, fliers 16%. Creatures made of sand or mist 17%. Total 83,244 at health 1 (Keeper Throne 72,287).
- The first mix had one more wraith and one more drake in most waves. Weak plans without light lost at every health number, so Easy could not pass 80%. Fewer wraiths fixed it.

## 6. Rules that are new

1. **None for the creatures.** The wraith rule, armor and slow resistance are built. Stage 2 confirms that both creatures are data only.
2. **The Photon Cannon** needs its own drawing and its own shot (the Lab fights it with the Ember Cannon's shot).
3. **Two test plan lines:** the Test Plans need an entry for each new creature (Rift Wraith: Ion Beam, Photon, Prism; Void Hulk: Photon, Phase Sniper, Ion Beam). Section 8 shows why it matters.
4. **Phrase cards** (section 10) are the biggest new code on this level.
5. World 8 has no level yet, so stage 2 also checks the world map button, the world name on the level screen, the World 8 save slot, the reading pay (`readingPayScale`) and the kill cap for world 8.

## 7. Health (draft, on the sketch)

**Replaced by section 1b:** 0.12 / 0.30 / 0.36 / 0.38.

| | Health | Robot wins | Band |
|---|---|---|---|
| Easy | **0.12**, half the creatures | 88% | 85 to 95 |
| Normal | **0.28** | 63% | 60 to 70 |
| Hard | **0.32** | 46.5% | 40 to 50 |
| Expert | **0.36**, 10% more creatures | set by the smart plans | |

- Four seeds each. Hard 0.30 gives 50%.
- **Expert, 40 fresh rolls with a 95% reader** (wins of 40 for plans A, C and E): at 0.34, 39, 37, 39; **at 0.36, 37, 34, 36**; at 0.38, 33, 30, 28; at 0.40, 29, 26, 18.
- So Expert can be won without the new tower (C) and without the Ion Beam (E). A plan with neither the Ion Beam nor the Prism Tower lost at 0.36 in the tries made: a student needs one good light tower.

## 8. Rule 3, the ground-hold check and the Test Plans

- **Rule 3 (Hard, no tower more than 15 under control): passes.** Control 46.5% on four seeds. Without the Ion Beam 35.2%, which is **11.2 under** (single seeds ran from 22 to 43, so stage 1b runs it again). Arc Lance 2 under, Photon Cannon even, Phase Sniper even, Gamma Ray 3.5 over (two seeds each). Chrono 3 under, Flak 2, Tesla 1, and Prism, Laser, Orbital, Radar, Missile, Plasma, Lens and Cryo at or above control (one seed each).
- **Ground-hold check (Expert): passes.** All 30 wall plans lose 10 of 10. The top road trap share is 19% (Poison Fog; limit 35%). Plan A wins 8 of 8 and its top tower is the Ion Beam at 34% (limit 60%).
- **Test Plans.** As the Lab stands today: Easy ten plans win 8 of 8 (random plans 32 of 40), Normal Intel cards 3 of 8, Hard Intel cards 1 of 8, others 0. With the two new Intel lines in: **Intel cards win Easy 8 of 8, Normal 8 of 8 and Hard 6 of 8.** A student who follows the cards wins on every difficulty below Expert.
- A plan with no light and no ring of light loses on Normal and Hard, as on Shifting Sands and Keeper Throne.

## 9. The smart plans

All in `tools/power-plan/step9w8l1/smart/`. A, C and E each win 8 of 8 on Easy, Normal and Hard with the Anchor at 20.

| Plan | What it is | Expert 0.36, wins of 40 |
|---|---|---|
| A (`A_draft.json`) | 14 pieces: 2 Photon Cannons, 2 Ion Beams (one Ion Storm), Arc Lance, Chrono, 2 Radars, 2 Phase Snipers, Gamma Ray, Sonic Cannon, Drone, Archer | 37 |
| C (`C_draft.json`) | 8 pieces, **no Photon Cannon**: 2 Ion Beams, 2 Arc Lances (one Arc Spear), Gamma Ray, Phase Sniper, Chrono, Radar | 34 |
| E (`E_draft.json`) | 20 pieces, **no Ion Beam**: 3 Prism Towers, 2 Arc Lances, 2 Gamma Rays, 2 Photon Cannons, Laser, Chrono, Radar, Phase Sniper and cheap late towers | 36 |
| B (`B_draft.json`) | The careless plan: Teslas, Ember, Flamethrowers, Missiles, few upgrades, no Radar, no Ion Beam | Easy 8 of 8 (Anchor 14), Normal 0 of 8, Hard 0 of 8 |

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 38)

**Locks (4), two prefixes each:** con- and com-; in- and im-; ex- and sub-; inter- and trans-.

**The pool** (`docs/word-plan.json`, written by `mkpool.py`; `wordcheck_w8l1.py` 0 flags). 64 real words, eight for each prefix, and 12 made-up words (share 0.15).

- **con- and com-:** connect conclude consult confuse convince condense concrete contain, combine compare complete compete compute command commit complain
- **in- and im-:** include invent inflate inhale inspect inactive indirect invisible, import impress impossible imperfect impolite impact impose impulse
- **ex- and sub-:** exhale expand extend explode exclude exclaim export expel, submarine submerge subtract subway submit subzero subset subtitle
- **inter- and trans-:** interact intersect interlock internet intercept interstate interrupt interject, transport transform transmit translate transfer transplant transaction transit
- **Made-up words (tap only):** conflimp comblap convump, inshog implish inchib, exclug subflotch exvump, interzump transblap interflimp. Each is a real prefix on a made-up base whose clip already works.
- **Middle school words: 42 of 64, about two thirds.** World 7 ended at a little over half.
- **Left out on purpose:** contract, conduct, contest, compact, compress, extract, subject and object change their sound with their job in the sentence; international, impatient and interfere have a part the sequence has not taught.

**Decisions**
1. **The prefix is always the first tile,** and inter- is one tile here (Shifting Sands split it in two, because it had not been taught). A one-beat base is one tile: trans | port. A longer base is split into its beats: sub | ma | rine.
2. **Each prefix card gives the meaning in one line,** with a Spanish note. All eight prefixes are the same or nearly the same in Spanish, so this level is a strong one for emergent bilingual students.
3. **in- and im- have two meanings,** in and not, and a student has to choose. They get two cards.
4. **One spelling rule ties four of them together:** before p, b or m the n turns to m. con becomes com (compare, combine, commit) and in becomes im (import, impossible).
5. **The meaning does not always add up.** connect and transport do; concrete and command do not. The cards use only words where the parts explain the word, and one card says so.
6. **Tap choices keep one part and change the other,** the World 7 rule. transport: transform and import. Real words get real words. Written at stage 2.
7. **The mic:** a read with the prefix left off (port for transport) opens the Sound check and never counts as a miss by itself. The weak first vowel in connect, complete and command is right, however light it is. ex- says "eks" in every pool word (no exam, no exact).
8. **Phrase cards (new).** About 1 Forge card in 4 is a phrase of 3 to 5 words, such as "intercept the last wraith". It always holds a pool word.
   - 16 phrases, four for each lock ([docs/W8-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-ORDERS.md)).
   - **Mic:** the student reads the phrase aloud. It uses the Rift Seal's check, so the speech worker does not change. A missed word turns amber and can be tapped.
   - **Tap:** the student reads the phrase, hears three recorded phrases and picks the match. Each wrong one changes a single word, sometimes the first and sometimes the last, so the whole phrase has to be read.
   - A phrase counts as two reads and pays for two words, because it takes about twice as long. It counts toward the lock of the pool word it holds.
   - Every word can be tapped to hear, as always (it counts as help). **No timer.** No words-per-minute number on these.
   - Why phrases: reading words in groups is the step between single words and smooth reading aloud, and the World 8 Seal is a longer, harder text.
   - 48 new clips (16 phrases and their 32 wrong choices).
9. **Scout reports ask inference questions.** Each report leaves one thing unsaid and the question asks the student to work it out: "That scout ran back to camp without one hit. Why?"
10. **No new heart words and no Rift Seal** on this level (the passage belongs to the last boss).

**Rule cards (draft text, checked at stage 2)**
- **con- and com-:** "con- and com- mean together: connect, combine." Spanish note: conectar, combinar.
- **in- and im-, in:** "in- and im- can mean in: inhale, import." Spanish note: inhalar, importar.
- **in- and im-, not:** "in- and im- can mean not: inactive, impossible." Spanish note: inactivo, imposible.
- **ex-:** "ex- means out: exhale, export." Spanish note: exhalar, exportar.
- **sub-:** "sub- means under: submarine, subway." Spanish note: submarino.
- **inter-:** "inter- means between: intersect, interrupt." Spanish note: interrumpir.
- **trans-:** "trans- means across: transport, transfer." Spanish note: transportar, transferir.
- **n turns to m:** "Before p, b or m, the n turns to m: import, combine." Spanish note: importar, combinar.
- **Read a phrase:** "Read the words in one group, the way you would say them." Spanish note: lee las palabras juntas, como al hablar.

**Cards a student reads** ([docs/W8-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-ORDERS.md); `check_passages.py` 0 flags, 275 distinct words; order tool `tools/battle-orders/w8l1_orders.py`, 48 orders and 16 phrases ok)
- 48 battle orders, 12 for each lock. All three choices fit the words next to the blank, so the order has to be read. "a" or "an" never gives the answer away (the tool checks it).
- 6 scout reports, true on every difficulty's draft waves.
- Intel and tower card text for the two creatures, the Photon Cannon and its two specialties.
- **Names on the cards:** "the light cannon", "the rift wraith", "the void hulk" or "the hulk", "the outside road", "the inside road", "the crack", "the rift edge", "the camp".
- armor, covered, narrow and danger cannot be read with the patterns taught, so the cards say "thick plates", "tight" and "trouble".
- **Clips:** not counted yet. Stage 2 counts them from both sound manifests.

## 11. Art

[docs/ART-LIST-W8.md, Level 1](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md): W8-L1-A the map (first, then sync so Claude can trace it), W8-L1-B Photon Cannon, W8-L1-C Rift Wraith, W8-L1-D Void Hulk. Each has a request ready to paste.

The world is dark, so the art request asks for middle grey brown rock, never black. Stage 1b checks that dark creatures show up on it.

## 12. What was not done or not tested

- Nothing was built or played in a browser. Not tested: audio, the real mic, a Chromebook.
- Every number is on the sketch.
- Phrase cards have never been tried with students. How the robot's pay changes with 1 phrase in 4 was not run; at two reads for twice the time it should be even. Stage 2 adds it to the Lab.
- The Ion Beam row of Rule 3 is noisy (22 to 43 by seed). Stage 1b runs it on more seeds.
- The Test Plans alarms list needs the built level (stage 6).
- The planned World 8 groups for the Rift Scan come with the W8-L2 brief ([checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md)); the World 5, 6 and 7 groups are still open.

## 13. Questions for Mr. Scott

**Mr. Scott answered Dec 25: yes to all four.** The map idea, phrase cards at about 1 Forge card in 4 (paying for two words), "the light cannon" on the reading cards, and both creature looks are approved.

1. **The map.** Two roads side by side, like the two lanes of a highway, with a glowing crack between them. They meet only at the camp. Good for the first World 8 map?
2. **Phrase cards.** About 1 Forge card in 4 is a short phrase instead of a word. It pays for two words. Mic: read it aloud. Tap: hear three phrases and pick the match. No timer. Good, or would you want more or fewer than 1 in 4 for your students?
3. **The name on the cards.** The tower button says Photon Cannon. The reading cards say "the light cannon", because ph is taught on the next level. Fine?
4. **The looks.** The Rift Wraith: a tall, thin shape of black and violet mist with a line of pale light down its chest. The Void Hulk: a huge black plated beast on four legs. No skulls, no bones. Fine for your students?
