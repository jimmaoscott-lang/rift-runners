# Level brief: W4-L4 Barnacle Wreck (World 4: The Drowned Coast, Level 4)

Written December 12, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at 19b5501 (Siren Reef built, tested and closed). Tools and raw results: `tools/power-plan/step8w4l4/` (README there). Map picture: `docs/W4-L4-map-sketch.png`.

## Where the level stands

| Part | State |
|---|---|
| Words, runes, clips | Pool in `docs/WORD-PLAN.md`, changed today: four runes swapped (section 9). 60 words, 24 runes, 0 flags. Locks oo (both sounds), ew, ue; ea as in head taught with no lock |
| Art | Not banked. Needed: map painting, Poison Fog, Barnacle Brute, Jelly Drifter (section 10). New World 4 style lock first (Mr. Scott, Dec 12: Siren Reef's map drifted cartoon) |
| Map | Sketched and scored below. The two rift roads meet early; one shared road folds past the wreck |
| Tower and creatures | Planned numbers, with one change: Poison Fog damage x0.7 (rule 3, section 8) |
| Waves and balance | Draft below, designed on the robot and the Test Plans |
| Battle orders | Own bank of 48, 0 flags (`docs/W4-L4-ORDERS.md`) |

## 1. Map: the wreck road

A rocky cove at low tide. A big wrecked sailing ship lies broken on the sand in the east, barnacles on its hull. A sea cave in the west cliff has two mouths: rift A (upper) and rift B (lower). The two roads meet just past the cave, then one road folds up and down three times across the sand flats, past broken masts, ribs and crates, and ends at the Rift Anchor: the ship's old bell on a post, with a cyan glow, on a rock in front of the wreck's bow.

- Road A (fractions of width and height): (0.04, 0.26) rift A, (0.15, 0.36), join (0.20, 0.46).
- Road B: (0.04, 0.70) rift B, (0.15, 0.58), join (0.20, 0.46).
- Shared road: (0.20, 0.46), (0.305, 0.22), (0.38, 0.22), (0.455, 0.66), (0.53, 0.66), (0.605, 0.22), (0.68, 0.22), Anchor (0.775, 0.54).
- Buildable: the sand everywhere. No-build: the Locks bar corner, the Anchor rock and the wreck itself (east of x 0.80).
- **Coverage score 0.90** (target 0.9 to 1.1). Roads 1,945 and 1,955 px at 1400 wide (Siren Reef 1,865). Shared road 86% (Saltglass Shore 42%, The Mirror Shoals 20%, Siren Reef 21%). Longest straight run 21%.
- **Two strong areas**, inside the two folds: (0.49, 0.48) and (0.65, 0.40). The first is bigger.
- **This level's map idea:** the first three World 4 maps taught covering two roads. This one gives one long shared road again, so the new tower (Poison Fog, which sits on the road) has full value, and so students meet the Fog without also juggling two roads.
- Tries: 239 sketches in six sets (`m1.json` to `m6.json`): roads that wrap the wreck top and bottom (0.7 to 0.84, one strong area at the junction), rifts north and south (up to 1.16 but roads only 1,150 to 1,500 px and one strong area), roads that spiral in to an Anchor on the wreck (0.42 to 0.57), roads that cross once (0.70 to 0.81), and the early-merge fold road (chosen; `m4` `F9_m0.14_d0.15_t0.22_b0.66_n3` moved right 0.06).

## 2. How the openings come in

Both rifts from Wave 1, every group alternating rift A and rift B, as on The Mirror Shoals and Siren Reef. New creatures come alone first: one Barnacle Brute at the end of Wave 1, one Jelly Drifter at the end of Wave 2.

## 3. New tower: Poison Fog

A trail tower: it sits on the road like the Spike Pit, and a low cloud of fog hangs over that stretch. Anything walking through takes acid damage, cannot regrow health while it is in the fog, and loses its armor for 3 seconds (Corrosive Fog: 5). Ground only (fliers pass over it). At most 2 on the field.

| | Cost | Damage a second | Radius | Armor off |
|---|---|---|---|---|
| Level 1 | 110 | 23.9 | 3.0 | 3 s |
| Level 2 | +75 | 34.4 | 3.0 | 3 s |
| Level 3 | +115 | 47.7 | 3.0 | 3 s |
| Specialty A **Dense Fog** | 175 | 53.7 | 3.8 | 3 s |
| Specialty B **Corrosive Fog** | 175 | 75.5 | 3.0 | 5 s |

- **Changed from the planned numbers:** damage x0.7 (planned 34.1, 49.1, 68.2, 76.7, 107.9). At the planned numbers the Fog carried the level (section 8). Cost, radius, armor and the field limit are unchanged. Both specialties open with the tower (the Power Plan's list of towers with no reward path).
- **Its job:** the answer to the Barnacle Brute, whose shell and regrowth shrug off most towers. It also helps every tower nearby, because armor drops inside the fog. In the robot's best plans it does 10 to 22% of the damage at the draft health.
- Card text: "Poison Fog. Sits on the road. Creatures in the fog take damage, lose their armor and cannot heal. At most 2." Dense Fog: "A wider cloud." Corrosive Fog: "Eats armor longer and hits harder."
- This changes the Power Plan's Fog for later levels too (W4-L5 onward). Each later brief re-checks its health with the weaker Fog.

## 4. New creatures, and one coming back

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| Barnacle Brute | 360 | 0.85 | ground, armor 0.5, regrows 5% of its health a second | 4 / 10 / 18 | 1.2 |
| Jelly Drifter | 140 | 1.3 | flies, zap does nothing (Tesla and every shock) | 2 / 4 / 10 | 1.0 |
| Mist Stalker (back from World 3) | 120 | 1.5 | ground, camo: only a Sentinel Lens can reveal it | 2 / 5 / 10 | 1.0 |

The two new creatures are the locked planned numbers, unchanged.

- **Regrowth** is already in the game (the Crag Troll): burning stops it, and so does acid. The Fog and the Acid Sprayer stop it; so does the Flamethrower.
- **The Jelly Drifter** is the first flier that Tesla cannot touch. On Siren Reef the Tesla did 29 to 46% of the best plans' damage; here students need a second air answer (Flak, Harpoon, archers, the Rail).
- **The Mist Stalker** is question 1. It last came in Stormspire Keep (World 3). The World 4 boss brings Pirate Wraiths, which are camo and fly, so without a reminder students meet flying camo four levels after they last needed a Lens.
- Intel cards: Barnacle Brute "A thick shell, and it heals itself fast. Fire, acid or Poison Fog stop the healing. Fog also takes off its shell." Jelly Drifter "It floats over the road. Zap does nothing to it. Use Flak, a Harpoon or arrows." The Mist Stalker keeps its World 3 card.
- Battle orders call the Brute "the brute" (u_e, taught in World 3), the Jelly Drifter "the float beast" and the Mist Stalker "the mist beast".

## 5. Waves (draft, `tools/power-plan/step8w4l4/waves_draft.json`)

Seven waves, wave health 1.12 to 2.55 (the planned numbers). Every group alternates rift A and rift B. Fliers are 15% of creature health (Siren Reef 6%).

| Wave | Label | Health | Creatures (in order) |
|---|---|---|---|
| 1 | intro | 1.12 | 4 Tide Runners, 2 Sirens, then 1 Barnacle Brute alone |
| 2 | intro | 1.30 | 5 Reef Crabs, 2 Brutes, 4 Tide Runners, then 1 Jelly Drifter alone |
| 3 | normal | 1.50 | 4 Brutes, 7 Jelly Drifters, 3 Sirens, 4 Mirror Crabs, then 1 Mist Stalker alone |
| 4 | test | 1.74 | 5 Brutes, 10 Gull Swarms, 3 Sirens, 6 Jelly Drifters, 1 Deep Lurker |
| 5 | normal | 2.00 | 6 Brutes, 7 Jelly Drifters, 10 Tide Runners, 6 Mirror Crabs, 2 Deep Lurkers, 3 Mist Stalkers |
| 6 | spike | 2.28 | 7 Brutes, 4 Sirens, 8 Jelly Drifters, 7 Reef Crabs, 2 Deep Lurkers, 3 Mist Stalkers |
| 7 | spike | 2.55 | 8 Jelly Drifters, 5 Sirens, 2 Deep Lurkers, 10 Brutes |

No boss and no breather (locked plan). Gaps and delays are in the file.

**Changed from the planned waves:** the planned Wave 2 sent 3 Jelly Drifters at once; now 1 comes alone and the other 2 join Wave 3 (5 to 7). The Mist Stalkers (1 in Wave 3, 3 in Wave 5, 3 in Wave 6) are question 1; without them the level is easier at the same health (section 7).

**Closest call** (furthest share of the road any creature reached, best plan, 2 seeds): Hard 0.54 to 0.68 on one seed and 0.82 to 0.98 on the other; Expert 0.43 to 0.60 on one seed and 0.80 to 0.92 on the other. The good plan lets something reach the Anchor in about three of seven waves on both.

## 6. Rules already in the game

Saltglass Shore to Siren Reef put in every World 4 rule this level needs: two roads, reading pay x1.15, kill cap 46 a wave, the Harpoon, Laser and Tide Mortar, the healer rule, camo and the Sentinel Lens (World 3), regrowth (the Crag Troll), electric resistance (the Gale Wraith has half). New here: the Poison Fog (a trail tower with acid damage that stops regrowth and takes armor off; stage 2 checks the game's trail code can do this, the Lab already does), the Barnacle Brute, the Jelly Drifter, and Lab lists and Intel for all three. Start 580 crystals, Anchor 20, 7 waves, rune share 0.32.

## 7. Health (draft, on the sketched roads)

Same yardsticks as Siren Reef: the robot's mix score (2 seeds) and the Lab's 16 Test Plans, against Siren Reef at its final health on the traced roads (Test 91). World 4 level 4 should play a little harder than level 3.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.16** | **0.21** | **0.28** | **0.285** |
| Power Plan starting health | 0.30 | 0.41 | 0.28 | 0.289 |
| Siren Reef health | 0.24 | 0.32 | 0.285 | 0.285 |
| Mix score at the draft (Siren Reef) | 1.71 (1.90) | 1.55 (1.58) | 0.82 (0.82) | 0.60 (0.65) |
| Random plans win | 73% | 60 | 8 | 2 |
| Good plan win / Anchor | 100 / 96 | 100 / 90 | 90 / 59 | 90 / 25 |
| Best plan win / Anchor | 100 / 100 | 100 / 98 | 100 / 88 | 100 / 100 |
| Mix without the Mist Stalkers | 1.80 | 1.68 | 0.99 | 0.74 |

- **Why Easy and Normal are so much lower than the Power Plan:** random plans have no answer to the Barnacle Brute (shell plus regrowth), so at the Power Plan health Easy scored 1.30 and Normal 1.14, far harder than Siren Reef. Hard and Expert at the Power Plan health were a little easier than Siren Reef (1.11, 0.82) before the Fog was cut.
- **Test Plans at the draft:** Easy and Normal nearly all win (Kill box, Golem trap, Frost ambush, Gravity cluster, Counter plan, Intel cards 8 of 8; Random 34 and 25 of 40). Hard: Golem trap 7 of 8, Frost ambush and Gravity cluster 5 of 8, most others 0. Expert: **Golem trap 8 of 8** (flagged "easy"; question 3), everything else 0 or 1 of 8. The Intel cards plan skips both new creatures until their Intel entries exist (stage 2 adds them).
- If Mr. Scott says no Mist Stalkers, stage 2 raises health about 0.02 on Hard and Expert and 0.01 on Easy and Normal, then rechecks.
- Stage 6 sets final health on the traced roads; Mr. Scott's play check decides.

Watch:
- **The Flamethrower leads** on Hard (30 to 49% of best-plan damage), then the Fog, the Mortar and the Harpoon. The Tesla falls to 4 to 15% (the Jelly Drifters).
- **Golem trap on Expert** (question 3).

## 8. Rule 3 (no tower carries the level)

**At the planned Fog numbers it failed.** Hard, good plan, 6 seeds, at 0.31: control 77, without Fog 47 (gap 30; the line is 15). What was tried, each on 6 seeds:

| Try | Without Fog against control | Verdict |
|---|---|---|
| Barnacle Brute armor 0.5 to 0.4 | 47 against 80 | no change |
| Brute regrowth 5% to 3% | 30 against 70 | no change |
| Fewer Brutes (1, 2, 3, 4, 4, 5, 6 a wave; health moved to other creatures) | 37 against 70 | worse |
| A map with separate roads (rifts north and south), health matched | 70 against 93 (gap 23) | the map is not the cause |
| Fog damage x0.75 | 47 against 70 (gap 23) | no |
| **Fog damage x0.7, health matched** | **80 against 93 at 0.26; 73 against 67 at 0.28** | **pass** |
| Fog damage x0.6 | 47 against 57 | passes, but guts the tower |

Without the Fog the good plan leaks Jelly Drifters and Deep Lurkers, not Brutes: two Fog pools on the shared road were so cheap for their damage that they freed money for everything else.

At the draft (Fog x0.7):

| | Control (no Archer) | No Fog | No Flamethrower | No Mortar |
|---|---|---|---|---|
| Hard, good plan wins (6 seeds) | 67 | 73 (pass) | 97 (pass) | 90 (pass) |
| Expert, best plan win / Anchor (2 seeds) | 100 / 100 | 100 / 97 (pass) | 100 / 97 (pass) | 100 / 100 (pass) |

**Golem kill box (Mr. Scott, Dec 9 and Dec 11; World 4 level 4 of 5).** The Lab's Kill box test plan wins Easy 8/8 and Normal 8/8 and loses Hard and Expert (0/8), like the first three levels. The **Golem trap** plan (two Golems, a Gravity Snare and two Spike Pits on a fold, damage towers around them) wins Hard 7/8 and **Expert 8/8**: every creature walks the shared road, so one fold holds them all. Siren Reef's kill box won Expert 4 of 8. See question 3.

## 9. Reading

- **Words:** the `docs/WORD-PLAN.md` pool: oo with both sounds (28: 13 say the book sound), ew (13), ue (7), plus 12 review words where ea says short e (head, bread, spread, thread, breath, health, wealth, sweat, meant, threat, deaf, dread). 24 runes. Rune share 0.32. `tools/check_decodable.py --plan`: 0 flags.
- **Changes today (Claude's call):**
  - Swapped the rune "praid" (it sounds exactly like "prayed"; the checker misses sound-alikes made with an ending) for **praif**.
  - The pool had only 2 runes for the ew and ue locks and 7 for review oi. Moved three oi review runes (soip, thoik, boist) to the locks: **twew**, **smue**, **strue**. Runes now: oo 7, ew 2, ue 3, review oa 4, ai 4, oi 4.
- **Rule cards** (structured literacy order: one spelling, two sounds, then the flexing strategy):
  - oo: "oo can say oo, like in moon, or oo, like in book. Try one sound. If it is not a word you know, try the other." (The same flexing card as ow.)
  - ew and ue: "ew and ue say oo, like in new and true. ew comes at the end of a word. Sometimes they say yoo, like in few and cue."
  - ea as in head: "ea can also say e, like in head. Try one sound. If it is not a word you know, try the other."
- **Each word carries its own sound,** as ow did: book-sound words set vowelSound `oo_book` (good, look, took, book, foot, wood, cook, stood, hood, wool, shook); the rest say moon. few, cue and hue set a new key `ew_yoo` (the tile and Slow blend play /yoo/). Runes with oo use the moon sound (DESIGN, World 4 rule).
- **Speech (Claude's call):** for oo words the checker accepts either oo sound, because many students say roof, room and broom with the book sound, Azure tells the two apart poorly, and Spanish has no book sound (book said as "boohk" is an accent). It does not accept a long o or short o (book read as "bock" or "boke" is a real decoding slip). ew and ue accept /oo/ or /yoo/ (new and due are said both ways). ea-short words want short e; long e ("heed" for head) is a miss and shows the ea card. Stage 2 checks the saved mic tries before writing the rule.
- **Tap choices:** never pair two oo choices that differ only in which oo sound (the spelling is the same). Choices for ea-short words keep the ea and change a consonant, or swap in ee (head: heed).
- **Spanish:** Spanish has the moon sound (u in luna), so moon words and ew and ue are a strength to point out. No book sound in Spanish: accepted (above). Cognates: none strong in this pool (fruit-style words wait). Swap sets: sh/ch (chew), b/v (book, boot, bloom, booth, blew).
- **Battle orders:** own bank of 48 in `docs/W4-L4-ORDERS.md`, 0 flags (135 distinct words). Four cards a battle. 14 new clips beyond the word list: an, bell, by, crack, drag, eye, glow, has, hook, hull, kept, melt, shift, what. No tower names but "fog" and "flame" on the cards; "keep an eye on it" stands in for the Sentinel Lens. No "gun".
- Clips for the Words sitting: 60 words, 24 runes, the 14 order words, 3 rule clips, and the book-sound oo and /yoo/ sound clips for Slow blend and the tiles.
- No Rift Seal (boss levels only) and no scout reports.

## 10. Art (bank before the World sitting)

**First: the World 4 style lock** (added to `docs/ART-LIST-W4.md` today; every map request from now on includes it). Mr. Scott, Dec 12: Siren Reef's map came out too cartoon, and it has drifted that way more than once. Saltglass Shore is the reference.

1. Map painting: a rocky cove at low tide, sand flats with ripples and wet patches, tide pools, dark rocks; the two rift mouths in the west cliff cave; the shared road folding up and down three times; broken masts, ship ribs and crates half sunk in the sand between the folds; the big wrecked ship lying in the east third, barnacles on the hull; the Anchor is the ship's old bell on a post with a cyan glow, on a rock in front of the bow.
2. Poison Fog: a trail piece that sits on the road, like the Spike Pit: a cracked iron vent or a broken sea-salvage barrel with green-gray fog seeping out. The fog cloud itself is drawn in code.
3. Barnacle Brute: a hulking crab-like or turtle-like brute covered in barnacles and shell plates, slow and heavy (size 1.2).
4. Jelly Drifter: a floating jellyfish-like creature, translucent blue-violet bell, trailing tendrils, glowing faintly. Not cute.
5. Effects drawn in code: the fog cloud (a bright yellow-green toxic cloud with slow bubbles on the road, creatures inside tinted yellow-green, no sound; Mr. Scott, Dec 12) and the Brute's regrowth (a small green plus rising, as the Crag Troll shows).

## 11. Prompts (stage 2 writes them; three AI Studio sittings)

1. **Words:** W4-L4 words, runes, tiles, tap choices, rule cards, the oo and ew_yoo sounds and the speech rule (prewritten). Order bank and clips. Sync.
2. **World:** map (paint, trace both roads; Sync now). Poison Fog (trail tower, acid, stops regrowth, armor off, field limit 2), Barnacle Brute, Jelly Drifter, Mist Stalkers in the waves, Lab lists and Intel (prewritten logic; AI Studio draws). Draft waves and health. Sync.
3. **Fixes and balance:** final health on the traced roads, rule 3, the kill box check.

## 12. Questions for Mr. Scott

1. **Mist Stalkers in this level.** You asked if we are done with the invisible creatures. Not quite: the World 4 boss brings Pirate Wraiths, which are invisible and fly. My pick: bring a few Mist Stalkers back here (1 alone in Wave 3, then 3 in Waves 5 and 6), so the Lens is fresh before the boss. The other way: no invisible creatures until the boss.
2. **What the fog looks like.** My pick: a low, slow-drifting green-gray haze on the road, creatures inside get a faint green tint, no sound. The other way: a brighter yellow-green "toxic" cloud with bubbles.
3. **The Golem trap on Expert.** On this map one Golem trap at a fold wins Expert 8 of 8 in the Lab (Siren Reef: 4 of 8), because every creature walks the same road. You said on Dec 11 to hold off on the Golem until World 4 is built. My pick: leave Expert as drafted and let your play check decide; the Golem check runs after the World 4 boss as planned. The other way: raise Expert now (about 0.31) so the trap loses; the robot then finds Expert harder than Siren Reef.

**Answers (Mr. Scott, Dec 12):** 1. **Mist Stalkers stay as drafted** (no rebalance; the draft health already includes them). 2. **The brighter fog:** a yellow-green toxic cloud with slow bubbles on the road; creatures inside get a yellow-green tint; no sound. 3. **He tests the Golem trap himself** at his play check; Expert stays at 0.285 until then. 4. (He asked) **Towers on water:** the game and the Lab use the same no-build areas, and open water has counted as buildable on every World 4 map, so the balance runs match what students can do. Measured Dec 12: water is 25% of the buildable spots on Saltglass Shore, 43% on The Mirror Shoals, 8% on Siren Reef; blocking it would lower the coverage score only on The Mirror Shoals (0.90 to 0.84; 19 of its 40 best spots are in water). Claude's call for new maps from W4-L4 on: open deep water is no-build (shallows, sand bars and islands stay buildable); the three closed levels stay as tuned unless Mr. Scott wants them changed. Barnacle Wreck's sketch is a sand cove, so its score does not change; stage 2 checks the trace.
Also raised (Dec 12): some weapons are hard to see (the laser beam is very thin, the Flamethrower looks a little like a laser, the Flak Cannon's shots cannot be seen). A look prompt for weapon effects is on the list for stage 2.

Decided without asking (reading and balance are Claude's call): the map, both rifts from Wave 1, the Jelly Drifter coming alone first, Fog damage x0.7, health between the two yardsticks, the rune swaps, the rule cards, accepting both oo sounds and both ew sounds, the order bank, the World 4 style lock.

**Stage 2 (Claude, Dec 12):** Words sitting prewritten (S-186, S-188) and the weapon look prompt (S-187). One change from section 9: no new key ew_yoo. few, cue and hue use the existing yoo clip (vowelSound u_e, as cube does), moon-sound words the existing moon clip (u_e_oo), so the only new sound clip is the book sound (snd:oo_book). Tap choices and the speech rule are recorded in docs/DESIGN.md. Art list: docs/ART-LIST-W4.md, Level 4.

**Stage 2, World (Claude, Dec 13):** S-197 (map trace, AI Studio), S-198 (Fog, Brute, Jelly; studio-code/S-198) and S-199 (waves and draft health; studio-code/S-199). Two rule changes from this brief, both Claude's call: (1) zap does nothing to the Jelly Drifter in the game and the Lab, and a Tesla never aims or chains to it (the Lab used to let a Tesla do 22% through the 0.22 damage floor); (2) the Fog's armor stays off for its armor time (3 s, Corrosive 5 s) after a creature leaves, in the game and the Lab, as the card says (the Lab used 1 s). The mix score is retired (Fable review), so draft health was reset with winning plans on the sketched roads: Easy 0.16 (87%), Normal 0.25 (73%; 0.21 gave 79%), Hard 0.28 (43%), Expert 0.285 (30%), against Siren Reef's 86, 74, 37, 36. Rule 3 on Hard: control 43, no Fog 31, no Flamethrower 43, no Mortar 39, no Tesla 42 (pass). Runs: `tools/power-plan/step8w4l4/results/world/`.
