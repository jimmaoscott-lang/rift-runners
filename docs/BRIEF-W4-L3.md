# Level brief: W4-L3 Siren Reef (World 4: The Drowned Coast, Level 3)

Written December 11, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at eff4008 (The Mirror Shoals built and tested; S-171 to S-174 not synced yet, and none of them touches what this level needs). Tools and raw results: `tools/power-plan/step8w4l3/` (README there). Map picture: `docs/W4-L3-map-sketch.png`. Stage 2 (prewrite) waits until S-171 to S-174 are synced, so the code is tested against the build students will get.

## Where the level stands

| Part | State |
|---|---|
| Words, runes, clips | Pool in `docs/WORD-PLAN.md`, changed today: one word dropped and six runes swapped (section 9). 59 words, 23 runes, 0 flags. Locks oi, oy, aw, au; silent k and w taught with no lock |
| Art | Not banked. Needed: map painting, the new Mortar, Siren, Tide Runner (section 10) |
| Map | Sketched and scored below. Two rifts again; the roads braid instead of joining |
| Tower and creatures | Locked planned numbers, unchanged. The Siren heals like the Forge Weaver (section 4) |
| Waves and balance | Draft below, designed on the robot and the Test Plans |
| Battle orders | Own bank of 48, 0 flags (`docs/W4-L3-ORDERS.md`) |

## 1. Map: the braided reef

A coral reef at low tide: two sand channels wind east through pink and teal coral. One sea cave in the west reef wall has two mouths, one above the other: rift A (upper) and rift B (lower). The two channels braid: each zigzags across the other, so they cross four times in the middle of the map. Between the crossings sit diamond-shaped coral islands. After the last crossing the channels meet and run together south-east to the Rift Anchor, a coral-crusted bell buoy on a rock.

- Road A (fractions of width and height): (0.04, 0.43) rift A, (0.16, 0.29), (0.28, 0.57), (0.40, 0.29), (0.52, 0.57), (0.64, 0.29), join (0.72, 0.50), (0.78, 0.66), Anchor (0.86, 0.80).
- Road B: (0.04, 0.57) rift B, (0.16, 0.71), (0.28, 0.43), (0.40, 0.71), (0.52, 0.43), (0.64, 0.71), join (0.72, 0.50), then the same road to the Anchor.
- Crossings at (0.25, 0.50), (0.31, 0.50), (0.49, 0.50) and (0.55, 0.50) (corrected Dec 12 from the road points; the first draft said 0.22, 0.34, 0.46, 0.58). A crossing is a plain X: creatures walk straight through, each staying on its own road.
- Buildable: the sand and the coral islands. No-build: the usual Locks bar corner and the Anchor rock.
- **Coverage score 0.86** (target 0.9 to 1.1; 4% under, by choice, see below). Roads 1,864 and 1,869 px at 1400 wide (equal, so both rifts arrive together). Shared road 21% (Saltglass Shore 42%, The Mirror Shoals 20%). Longest straight run 26% on road A (the last run to the Anchor) and 15% on road B.
- **Two equal strong areas** (the coral islands around (0.40, 0.50) and (0.64, 0.51)). Saltglass Shore and The Mirror Shoals each had one. Mr. Scott and the robot both found the one junction kill box on Saltglass Shore; here no single spot reaches much more of the road than the next best.
- **Why 0.86.** Every sketch that scored 0.9 or more had a long or bent shared road at the end, and that put the one strong area back at the junction (best 0.94, one strong area). The braid trades a little coverage for two strong areas. The health in section 7 is set on this map, so the lower score is already paid for.
- Tries: 258 sketches in five sets (`m1.json` to `m5.json`): braids crossing at the middle, two lanes side by side (two to three strong areas but only 0.67 to 0.78), one road crossing the other once (one strong area), and the chosen braid moved down to use the whole map.

## 2. How the openings come in

Both rifts from Wave 1, every group alternating rift A and rift B, as on The Mirror Shoals (Mr. Scott's choice there). New creatures come alone first: one Siren at the end of Wave 1, one Tide Runner at the end of Wave 2.

## 3. New tower: the Mortar (name: question 1)

From `plannedDefs.ts` (locked): cost 135, upgrades 95 and 140. Damage 42.5 / 61.1 / 84.9, range 12.5 (the longest in the game), 0.45 shots a second, splash 3.0, physical damage, **ground only**. It lobs a heavy shell in an arc, like the Ember Cannon, and the shell hits everything near where it lands. Specialty B **Siege Mortar** (200): damage 161, range 13.5, rate 0.4, splash 2.3 (one huge shell). Specialty A **Cluster Mortar** (200) is locked: "Opens in World 5" (reward rule).

**Its job:** the long-range group breaker. Sirens walk inside groups and heal them; a shell that lands on the group hits the Siren and everything it heals. In the robot's best plans it does 4 to 34% of the damage (most on Normal and Hard) and is never a must-have (section 8).

- No short-range blind spot. The old ARSENAL idea ("cannot hit close") was never in the planned numbers, and the robot sized the Mortar without one.
- Card text: "Mortar. Lobs a heavy shell a long way. The blast hits a whole group. Cannot hit fliers." Siege Mortar: "One huge shell. Slower, but it hits very hard." Cluster Mortar: "Splits into small shells. Opens in World 5."

## 4. New creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| Siren | 170 | 1.2 | ground, heals | 2 / 6 / 18 | 1.0 |
| Tide Runner | 100 | 2.6 | ground, slow resist 0.5 | 1 / 3 / 10 | 1.0 |

Both are the locked planned numbers, unchanged.

- **The Siren heals the way the Forge Weaver does** (World 2): every 3.4 seconds it heals the 3 most hurt creatures within 2.9 of it by 14% of their health and shields them for 3 seconds. The Balance Lab has always run the Siren this way (it treats any healer like the Weaver), so the Power Plan numbers already assume it. Stage 2 makes the game do the same for the Siren (today the game heals only for the Weaver by name). The old ARSENAL idea (camo, slows towers) is dropped: the Sentinel Lens has no job until W4-L5's Pirate Wraiths, and a creature that slows towers would be a second new rule in one level.
- **The Tide Runner** is the fastest ground creature in World 4 (Gull Swarms fly at the same speed). Frost slows it only half as much.
- Intel cards: Siren "Its song heals the creatures near it and shields them for a moment. Hit it first, or hit the whole group with a Mortar." Tide Runner "Very fast. Frost slows it only half as much. Catch it with Tesla, flame or a wide blast."
- Battle orders call the Siren "the song beast" and the Tide Runner "the quick beast" (siren and runner are not decodable yet).
- Siren look: question 3.

## 5. Waves (draft, `tools/power-plan/step8w4l3/waves_draft.json`)

Seven waves, wave health 1.12 to 2.55 (the planned numbers). Every group alternates rift A and rift B. Fliers are 6% of creature health (The Mirror Shoals 7%).

| Wave | Label | Health | Creatures (in order) |
|---|---|---|---|
| 1 | intro | 1.12 | 4 Reef Crabs, 3 Mirror Crabs, then 1 Siren alone |
| 2 | intro | 1.30 | 4 Mirror Crabs, 6 Gull Swarms, 2 Sirens, then 1 Tide Runner alone |
| 3 | normal | 1.50 | 5 Reef Crabs, 3 Sirens, 8 Tide Runners, 3 Wyverns |
| 4 | test | 1.74 | 6 Mirror Crabs, 3 Sirens, 1 Deep Lurker, 8 Tide Runners, 8 Gull Swarms |
| 5 | normal | 2.00 | 7 Reef Crabs, 4 Sirens, 3 Ice Gargoyles, 10 Tide Runners, 2 Deep Lurkers |
| 6 | spike | 2.28 | 8 Mirror Crabs, 5 Sirens, 12 Gull Swarms, 10 Tide Runners, 2 Deep Lurkers |
| 7 | spike | 2.55 | 8 Reef Crabs, 6 Sirens, 2 Deep Lurkers, 6 Mirror Crabs, 14 Tide Runners |

No boss and no breather (locked plan). Gaps and delays are in the file.

**Changed from the planned waves:** only Wave 2's Tide Runners. The plan sent 3 at once; now 1 comes alone (so students meet it first) and the other 2 join Wave 3 (6 to 8). Unlike The Mirror Shoals, no trim was needed: rule 3 passes on the planned mix.

**Closest call** (furthest share of the road any creature reached, best plan): on Hard the first wave reaches 93 to 98% on every seed (little money yet, Mirror Crabs shrug off the first towers) and Wave 3 (8 Tide Runners) reaches 92 to 100%; on Expert the best plan holds most waves under 90% and the good plan lets something reach the Anchor in most waves.

## 6. Rules already in the game

Saltglass Shore and The Mirror Shoals put in every World 4 rule this level needs: two roads, reading pay x1.15, kill cap 46 a wave, Overcharge pierces armor, Storm Flak and Firestorm open, the Harpoon, the Laser and its skip rule. New here: the Mortar (a ground-only lobbed shell with physical splash), the Siren's heal in the game (the Lab has it), the Tide Runner, and the Lab lists and Intel for all three. Start 580 crystals, Anchor 20, 7 waves, rune share 0.30.

## 7. Health (draft, on the sketched roads)

The same two yardsticks as The Mirror Shoals, against The Mirror Shoals at its tested health on the same code (eff4008, Expert 0.29 as S-171 sets): the robot's mix score and the Lab's 16 Test Plans. They disagree again on Easy and Normal, so the draft sits between them. World 4 level 3 should play a little harder than level 2.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.24** | **0.32** | **0.285** | **0.285** |
| Power Plan starting health | 0.27 | 0.38 | 0.282 | 0.296 |
| The Mirror Shoals health | 0.25 | 0.33 | 0.285 | 0.29 |
| Mix score at the draft (The Mirror Shoals) | 1.82 (1.62) | 1.57 (1.35) | 0.82 (0.90) | 0.73 (0.78) |
| Random plans win | 86% | 57 | 13 | 7 |
| Good plan win / Anchor | 100 / 92 | 100 / 100 | 85 / 52 | 95 / 36 |
| Best plan win / Anchor | 93 / 93 | 100 / 86 | 95 / 88 | 100 / 96 |

Easy and Normal on 3 seeds, Hard and Expert on 4 (Hard was run at 0.29; 0.285 is a hair easier).

- **Robot alone** at the Power Plan health (0.27, 0.38, 0.282, 0.296) already lands near The Mirror Shoals: mix 1.83, 1.27, 0.97, 0.71.
- **Test Plans at the Power Plan's Easy and Normal** (tried at 0.30 and 0.36): far too hard. Rail sniper, One of each, Strong and weak pairs and Rift max stack lost 0 of 8 on Easy, and 1 of 40 random fixed plans won (The Mirror Shoals at its health: most of these 8 of 8). Tide Runners slip past plans with no slow or splash, and Sirens keep groups alive.
- **Test Plans at Easy 0.18, Normal 0.28:** they look like The Mirror Shoals (Easy nearly all 8 of 8, random 29 of 40), but the robot then finds Easy and Normal much easier (mix 1.94 and 1.65).
- **The draft** (0.24, 0.32): the robot finds Easy and Normal a little easier than The Mirror Shoals, Hard and Expert a little harder. The Test Plans: Easy Kill box, Golem trap, Frost ambush, Gravity cluster, Last stand and Intel cards win 8 of 8; Rail sniper 2 of 8 and One of each 4 of 8 (the Tide Runners). Normal: most good plans 6 to 8 of 8. Part of the gap is the Intel cards and Counter plans, which skip both new creatures until their Intel entries exist (stage 2 adds them).
- Stage 6 sets final health on the traced roads; Mr. Scott's play check decides between the two yardsticks, as on The Mirror Shoals.

Watch:
- **Tesla leads** (29 to 46% of best-plan damage), then the Flamethrower and the Mortar. The Test Plans raise "required tower: Tesla on Hard", the same alarm as Saltglass Shore and The Mirror Shoals; the robot's rule 3 passes (section 8).
- **Mortar** 4 to 34% of best-plan damage, in most best plans. The Laser is rarely picked here (few Deep Lurkers).
- Sentinel Lens unused (no camo creatures; expected until W4-L5).

## 8. Rule 3 (no tower carries the level)

Hard strict (the good plan), Expert the best plan, at Hard 0.285 and Expert 0.285. Hard on 6 seeds (2 plus 4), Expert on 2. 16 seeds come at stage 6 on the traced roads if Mr. Scott wants them (the last two levels were closed on 4 seeds, "rougher balance until students play").

| | Control (no Archer) | No Tesla | No Flamethrower | No Mortar |
|---|---|---|---|---|
| Hard, good plan wins (6 seeds) | 80 | 73 (gap 7, pass) | 77 (gap 3, pass) | 77 (gap 3, pass) |
| Expert, best plan win / Anchor (2 seeds) | 100 / 79 | 100 / 62 (pass) | 100 / 91 (pass) | 100 / 95 (pass) |

On the first 2 seeds alone every cell read gap 20 (100 against 80); the next 4 seeds read 70 against 70 to 75. Two-seed gaps are this rough; the 6-seed numbers are the ones above. Without the Tesla the mix score drops the most (0.57 to 0.68 against 0.74 to 1.0), so the Tesla is the strongest tower here but not a must-have.

**Golem kill box (Mr. Scott, Dec 9 and Dec 11; World 4 level 3 of 5).** The Lab's Kill box test plan wins Easy 8/8 and Normal 8/8 and loses Hard (2/8) and Expert (0/8) at the draft, the same pattern as the first two World 4 levels. With two equal strong areas there is no single junction to stack, so Mr. Scott's play check is the real test of whether his kill box still wins here.

## 9. Reading

- **Words:** the `docs/WORD-PLAN.md` pool with today's changes: oi (14), oy (6), aw (17), au (11) real words, plus 11 review words with silent k and w (know, knot, knock, knee, kneel, knight, wrap, wreck, write, wrong, wrist). 23 runes (6 oi, 6 oy, 6 aw, 5 au). Rune share 0.30. `tools/check_decodable.py --plan`: 0 flags.
- **Changes today (Claude's call):**
  - Dropped "moist" (a word many teens react to; the pool still has 59 for the 49 reads it needs).
  - Swapped six runes that a student could say as a real word: tawl (sounds like tall), maum (mom, where caught and cot sound alike), clawn (the same merger turns it into a hate-group name), bawk (a chicken noise, and balk), loil (how many people say loyal), croin (one letter from a body word). New: drawk, glaut, glawp, plawk, spoit, ploin. Each passes the rune checks (not a real word, not common, does not sound like one).
- **Rule cards** (positional rules, structured literacy order):
  - oi and oy: "oi and oy both say /oy/, as in coin and boy. oy comes at the end of a word. oi comes in the middle."
  - aw and au: "aw and au both say /aw/, as in saw and haul. aw comes at the end, or before n, l or k. au comes in the middle."
  - Silent k and w: "In kn, the k is silent: knot. In wr, the w is silent: wrap."
- **Speech:** oi and oy want /oy/. aw and au want /aw/, and the checker also accepts the vowel in "cot" (/ah/), because for many students caught and cot sound the same; that is how they talk, not a decoding slip. It does not accept a long o (law said as low is a real decoding slip). Silent k and w: the checker wants no k or w sound. Stage 2 checks the saved mic tries and Azure's guesses before writing the rule, as for /ow/.
- **Tap choices:** never pair an aw or au choice with a short o choice (the word plan's rule). Choices for kn and wr words keep the silent letter and change the vowel.
- **Spanish:** Spanish has /oy/ (hoy, voy, soy), so oi and oy are a strength to point out. Spanish has no /aw/; a Spanish speaker may say it as /a/ (accepted, the same as cot) or as /o/ (not accepted; with the Spanish voice fit on, the Forge's two-sound tap check from S-128 can sort accent from decoding). Cognates: cause (causa), fault (falta), fraud (fraude), pause (pausa). Swap sets: sh/ch (choice, shawl), b/v (boil, boy, vault), short i/short e (wreck, wrist), short a/short o (knot, knock), long e/short i (knee, kneel).
- **Battle orders:** own bank of 48 in `docs/W4-L3-ORDERS.md`, 0 flags (122 distinct words). Four cards a battle. 12 new clips beyond the word list: bunch, came, flag, from, go, hunt, lob, many, my, once, quick, weak (the list may shrink if the Studio has some under another key). No "gun" in reading text (Claude's call for a school game): orders say "lob a shell".
- Clips for the Words sitting: 59 words, 23 runes, the 12 order words, 3 rule clips, and the /oy/ and /aw/ sound clips for Slow blend and the tiles.
- No Rift Seal (boss levels only) and no scout reports.

## 10. Art (bank before the World sitting)

1. Map painting: a coral reef at low tide, warm sand channels through pink and teal coral, the west reef wall with one sea cave and two rift mouths (upper and lower), the two channels braiding across each other four times with diamond coral islands between them, the shared channel south-east to a coral-crusted bell buoy Anchor on a rock. Both roads clear and the same width as Saltglass Shore's; the crossings read as plain X crossings.
2. Mortar: a squat, heavy sea-salvage mortar on a round base, barrel pointing up, iron and barnacles, clearly different from the Ember Cannon (no fire).
3. Siren: a sleek sea creature with a long fin crest and a glowing throat, standing on the reef (teen-appropriate: no mermaid, nothing human-looking), drawn about the size of a Gale Wraith.
4. Tide Runner: a low, fast, streamlined sea creature (part eel, part lizard), drawn a little smaller than a Gale Wraith.
5. Effects drawn in code (no art file): the Mortar shell (a dark round shell on the Ember Cannon's arc, a gray splash ring where it lands) and the Siren's heal (question 3).

## 11. Prompts (stage 2 writes them; three AI Studio sittings)

1. **Words:** W4-L3 words, runes, tiles, tap choices, rule cards and the speech rule for /oy/ and /aw/ (prewritten). Order bank and clips (list clips plus the 12 order clips). Sync.
2. **World:** map (paint, trace both roads; Sync now). Mortar (lobbed shell, ground only, splash), the Siren heal in the game (the Weaver's pulse for any creature marked healer), Tide Runner, Lab lists and Intel for all three (prewritten logic; AI Studio draws). Draft waves and health. Sync.
3. **Fixes and balance:** final health on the traced roads, rule 3, the kill box check.

## 12. Questions for Mr. Scott

1. **The new tower's name.** The Ember Cannon already has a specialty called Inferno Mortar, so a tower named just "Mortar" could confuse students. My pick: **Tide Mortar** (its specialties stay Siege Mortar and Cluster Mortar). The other ways: keep plain "Mortar", or call it "Shell Launcher". Which?
2. **Roads that cross.** The two channels braid and cross four times; creatures from both rifts walk straight through each other at the crossings. My pick: yes (it is this level's new idea, and it gives two equal strong spots instead of one kill box). The other way: two channels side by side that never touch until the end (simpler to read on screen, but towers reach less road and the Lab would need a new health). Which?
3. **What students see and hear when a Siren heals.** My pick: a soft teal ring pulses out from the Siren and the healed creatures flash teal, with no sound (the battle already has a lot of sound, and the classroom too). The other way: the same ring plus a short, quiet hum. Which?

**Answers (Mr. Scott, Dec 12):** 1. **Tide Mortar** (card text "Tide Mortar. Lobs a heavy shell..."; specialties stay Siege Mortar and Cluster Mortar). 2. **Roads cross: yes.** 3. **Claude's pick:** a soft teal ring pulse, healed creatures flash teal, no sound.

**Stage 2 (Dec 12):** Words sitting prewritten and tested: S-175 (studio-code/S-175) and S-176 (studio-code/S-176, plus the clips). The World sitting (map, Tide Mortar, Siren heal, Tide Runner, waves) is written after the listening check.

Decided without asking (reading and balance are Claude's call): the map shape and its 0.86 score, both rifts from Wave 1, the Siren healing like the Forge Weaver (camo and tower slowing dropped), the Tide Runner coming alone first, health between the two yardsticks, the word and rune changes, the rule cards, accepting the cot vowel for aw and au, no "gun" in reading text, the order bank.
