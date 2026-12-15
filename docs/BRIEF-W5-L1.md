# Level brief: W5-L1 Cinder Gate (World 5, level 1)

Written December 15, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`, the first level on the map-first workflow. Studio checked at 5a8080d. Tools and raw results: `tools/power-plan/step9w5l1/` (README there). Map picture: `docs/W5-L1-map-sketch.png`. Orders: `docs/W5-L1-ORDERS.md`. Art: `docs/ART-LIST-W5.md`.

## Where the level stands

| Part | State |
|---|---|
| World gate | Power Plan numbers locked (yes). World 5 word plan checked: 0 flags over 2,442 words. World 5 art list written today (`docs/ART-LIST-W5.md`) |
| Words, runes, clips | Pool in `docs/WORD-PLAN.md` (W5-L1 Cinder Gate): 60 real words, 20 runes, 7 Spanish swap sets, 0 flags. Locks ar, or |
| Map | **Painted (Studio d8e5568) and traced Dec 15 (stage 1b, section 1b below).** Follows the sketch. Traced map: `tools/power-plan/step9w5l1/map_traced.json`; picture `docs/W5-L1-map-traced.jpg` |
| Tower and creatures | Cryo Cannon (planned numbers), Magma Slug and Ash Imp (planned numbers, two new rules). Prewritten and tested (stage 2): `studio-code/S-235`, `S-236` |
| Waves and balance | **Stage 2 done (section 1c below): new waves, rule 3 passes, health Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29.** Prewritten: `studio-code/S-237`, `S-238` |
| Prompts | Three batches in `docs/STUDIO-PROMPTS.md`: Words S-233, S-234; World S-235 to S-238; Fixes and balance S-239 plus what stage 6 finds |
| Battle orders | 48 written, 0 flags (`docs/W5-L1-ORDERS.md`) |
| Art | All four banked Dec 14 (Studio d8e5568) and checked: map, Cryo Cannon, Magma Slug, Ash Imp (`docs/ART-LIST-W5.md`) |

## 1. Map: two roads that braid over the lava

A gate in the side of a volcano. The Rift Anchor stands in an obsidian arch at the bottom middle (0.50, 0.86). Rift A opens high on the west edge, rift B high on the east edge. Each road runs in along the top, dives toward the middle, crosses the other road on a basalt bridge over a lava pool, loops, crosses again on a second bridge, and comes down to the Anchor from its own side.

- Road A (fractions of width and height): (0.04, 0.30) rift A, (0.16, 0.20), (0.42, 0.25), (0.58, 0.43), (0.68, 0.36), (0.68, 0.58), (0.58, 0.51), (0.42, 0.69), (0.36, 0.76), (0.44, 0.86), Anchor (0.50, 0.86).
- Road B: the mirror image. (0.96, 0.30) rift B, (0.84, 0.20), (0.58, 0.25), (0.42, 0.43), (0.32, 0.36), (0.32, 0.58), (0.42, 0.51), (0.58, 0.69), (0.64, 0.76), (0.56, 0.86), Anchor.
- **Two lava pools** where the roads cross, round, about 150 px across at 1400 wide, centred at (0.50, 0.34) and (0.50, 0.60). No tower on lava. The road crosses each pool on a basalt bridge.
- **No trap on a bridge** (Mr. Scott, Dec 12: bridges with no trail towers): a Stone Golem, Spike Pit, Gravity Snare or Poison Fog cannot be placed on a bridge.
- **Coverage score 0.88** (target for joined roads 0.9 to 1.1; Barnacle Wreck 0.90). Roads 1,912 px each. Shared road 4% (the last step into the Anchor). Longest straight run 18%. One strong area: the eye between the two pools at (0.50, 0.47), where a tower reaches both roads four times.
- **This level's map idea:** the roads cross twice, so the middle is worth a lot and the lava keeps it from being a free win. The crossings break the Golem trap (section 8).
- Tries: 288 sketches in four families (`m1.json` to `m4.json`). One crossing scored 0.47 to 0.57 (long roads, the pool pushed towers away). Braids scored up to 0.88. The pool size barely changes the score (0.87 to 0.88), so Mr. Scott may paint it the size that looks right.

## 1b. Stage 1b: the traced map (Dec 15, Claude, Opus)

**The painting follows the sketch.** Both roads leave their rifts, braid, cross twice on a stone platform in a lava pool, and end at the obsidian gate. The eye between the pools is open ground. The bottom-left corner is clear. Mr. Scott answered the three questions (yes to all) and banked the map and all three sprites on Dec 14.

**What was traced** (`tools/placement/w5l1/`, README there):
- **Roads:** fitted to the painted road's centre, 21 points each, no loop or backtrack. Road A 2,058 px, road B 2,054 px (the sketch had 1,912). Average distance from the painted centre about 7 px.
- **Rifts** (0.04, 0.30) and (0.96, 0.30), as sketched. **Anchor** (0.50, 0.86) in the gate. **Warden** (0.50, 0.72), on the open ground in front of the gate.
- **Lava pools:** in the painting each pool is four small lava pockets around the platform. One no-tower shape per pool covers pockets, platform and bridges.
- **Bridges** (no trail defender): a box around each platform and its four short bridges, out to where the pale road starts again.
- **Tower ground** (`tools/placement/areas.json` `w5-l1`, rows in `tools/placement/w5l1/buildGround_w5l1.ts`): the whole slope minus the two cliffs and rift clefts, the south-east cliff, four rock and tree spots, the lava and the painted road. 1,268 legal spots on a 20 px grid.

**Found while rerunning:** the brief's Lab runs borrowed W4-L5's Anchor spot (0.50, 0.50), which sat in the eye and blocked towers in its middle, and the Easy half-flock list in `waves_draft.json` was not read (the brief's Easy number came from `waves_v4easy.json`, so it stands). Both are fixed for stage 2 (`map_traced.json`, `setup.mts`).

**Health on the traced map (new draft):**

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **New draft** | **0.08** (same) | **0.17** (was 0.21) | **0.24** (same) | **0.28** (was 0.26) |
| Smart plan A (re-placed for the real map, `smart/A_traced.json`) | wins | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 (still 8 / 8 at 0.32) | 8 / 8, Anchor 17; fresh seeds 8 / 8, Anchor 15 |
| Careless plan B | 8 / 8, Anchor 20 | 6 / 8, Anchor 9 | 0 / 8 | |
| Robot: winning plans | 92% (half flocks) | 65% | 40% | 10% |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert 0.28:** plan A wins 8 of 8 at 0.28 on two seed sets, 7 of 8 at 0.29 on fresh seeds. That is the brief's standard (best plan wins every game with about half the Anchor or more left, 95% reader). The open eye and the longer roads make the level easier for a smart player.
- **Normal 0.17:** at 0.21 the careless plan won only 1 of 8 on the real map. At 0.17 it wins 6 of 8 with Anchor 9, the brief's Normal standard; the robot reads 65%.
- **Hard 0.24** stays: robot 40% (floor), plan A wins easily, the careless plan loses.
- **Easy 0.08** stays: 92% with half flocks.

**Test plans at the draft health:** Golem trap still 0 of 8 on Hard and Expert. "Too strong alone" unchanged: Tesla alone 8 / 8, Harpoon alone 7 / 8, Twin Laser alone 8 / 8 on Hard (stage 6 watch, as before).

**Rule 3 fails on the Tesla (open, for stage 2).** Hard 0.24, 8 seeds: plans without the Tesla win 18% against 40% with it, 22 points under (limit 15; the sketch was 11 under). Every other tower passes (Archer 40, Cryo 42, Harpoon 39, Mortar 42, Flamethrower 49, Golem 44). The lost games leak Ash Imps and Gull Swarms: the Tesla's chain is the robot's main answer to flocks. Moving the Warden into the eye changes nothing (41 and 20). **Claude's call for stage 2:** fix it in the waves (smaller Ash Imp flocks on Hard and Expert, or more space between flock groups), then reset health with the smart plans. Do not weaken the Tesla.

## 1c. Stage 2: rule 3 fixed in the waves, health reset (Dec 15, Claude)

Everything here ran on the traced map with the code that ships (`studio-code/S-235` to `S-238`), 8 rolls. Raw output: `tools/power-plan/step9w5l1/results/s2/`.

**Rule 3 on the Tesla.** The draft waves failed: on Hard the robot's winning plans fell from 40% to 18% without the Tesla Spire, because nothing else stops big flocks of fliers. The Tesla was left alone. The flocks were cut instead.

| Waves tried (Hard 0.24) | With Tesla | Without | Gap |
|---|---|---|---|
| Draft (Ash Imps 4, 6, 8, 10, 12, 14; Gull Swarms 9, 6, 9, 9, 12, 12) | 40 | 18 | 22, fail |
| Ash Imps 4, 5, 6, 7, 8, 10 | 47 | 29 | 18, fail |
| Imps spread out (gap 0.9) | 40 | 14 | 26, fail |
| Flocks split in two | 40 | 16 | 24, fail |
| **Ash Imps 4, 5, 6, 7, 8, 10 and Gull Swarms 6, 4, 6, 6, 8, 8 (chosen)** | 52 | 41 | 11, pass |
| Ash Imps 3, 4, 5, 6, 7, 8 and those Gull Swarms | 53 | 48 | 5, pass |

The chosen waves keep more of the new creature than the last row. Easy: Ash Imps 2, 3, 3, 4, 4, 5 and Gull Swarms 3, 3, 3, 3, 4, 4. Everything else is the draft (file `waves_s2.json`). Brutes are now what leaks most.

**One Lab gap closed.** The Lab had never applied the Cryo Cannon's 50% slow. The Power Plan gave the slow and no length. Claude's call: **1 second** (a shot every 1.67 s, so a creature is slowed a little over half the time). The Lab and the game now both do it, and the numbers below include it. The tower card counts kills.

**Final health (smart plans; the robot is a floor alarm only).**

| | Health | Smart plan, 8 rolls | Robot winning plans (floor) |
|---|---|---|---|
| Easy | 0.08 | careless plan 8 of 8, Anchor 20 | 96% (random plans 93%) |
| Normal | 0.17 | careless plan 5 of 8, Anchor 7 (6 of 8 at 0.15, 3 of 8 at 0.18) | 78% |
| Hard | 0.26 | best plan 8 of 8, Anchor 20; careless plan 0 of 8 | 47% (band 40 to 50; 52% at 0.24) |
| Expert | 0.29 | best plan, 95% reader: 8 of 8, Anchor 14 on the report rolls and on eight fresh rolls; 7 of 8 at 0.30; 4 to 6 of 8 at 0.31 | 19% |

**Rule 3 at Hard 0.26 (control 47%).** Without the Tesla 34 (13 under, the closest; passes). Without the Cryo Cannon 43, Harpoon 44, Laser 47, Mortar 47, Archer 48, Golem 49, Flamethrower 54 (flame is useless against most of this level, so plans without it do better). If stage 6 finds the Tesla gap at 15 or more on the synced build, the next step is Hard 0.25 or one fewer Ash Imp in Waves 6 and 7.

**Test plans at the final health** (`results/s2/final_tp.out`). The Golem trap, Frost ambush and Kill box plans win Easy and Normal and lose Hard 0 of 8, as at stage 1b. Three watches for stage 6, none new:
- "Too strong alone": Tesla, Harpoon and Laser alone each win Hard 8 of 8 (W4-L5 raised and closed the same alarm).
- Build only (many towers, no upgrades) wins Normal 8 of 8 and Hard 6 of 8. Mr. Scott decided on Dec 1 that this style should stop working from World 2; it has been a watch since W3-L6.
- The Lab's "Strong and weak pairs" plan (cheapest and dearest tower in pairs) now wins Expert 8 of 8 with 71% of the Anchor, the same as smart plan A. It lost at stage 1b; the Cryo slow and the smaller flocks help it. Expert 0.29 follows the standard (best plan 8 of 8, half the Anchor or more); if Mr. Scott finds Expert easy, 0.30 is the tested step up (7 of 8).

**Older levels.** Saved plans for W4-L4 and W4-L5 replay with the same results on the new code (0 of 16 moved).

**Still Mr. Scott's to judge (stage 8):** Normal. The careless plan wins 5 of 8 with little Anchor left; if Normal feels hard in play, 0.15 is the tested step down.

## 2. How the openings come in

Both rifts from Wave 1. Every group alternates rift A and rift B. The first Magma Slug comes alone at the end of Wave 1 (rift A); the first Ash Imps come at the end of Wave 2 (rift B), after the first Gull Swarms.

## 3. New tower: the Cryo Cannon

| | Cost | Damage | Range | Rate | Splash | Slow |
|---|---|---|---|---|---|---|
| Level 1 | 150 | 40.6 | 9.5 | 0.6 | 2.4 | 50% |
| Level 2 | +100 | 58.4 | | | | |
| Level 3 | +150 | 81.2 | | | | |
| Specialty A **Deep Freeze** | 215 | 87.5 | 10 | | 3.0 | locks a creature in ice 1.2 s every 5th shot. **Opens in World 6** |
| Specialty B **Ice Lance** | 215 | 148.3 | 10.5 | 0.55 | 1.4 | a big shot at one spot |

- Ground only. Frost damage (a creature with slow resist takes less).
- **New rule (Claude's call): a frost hit stops a Magma Slug from healing for 2 s,** as acid already does for every healer. Fire does not stop it (the slug is fireproof).
- **World 5 reward specialties open here:** Chain Harpoon, Twin Laser, Cluster Mortar.
- Card text: "Cryo Cannon. Shoots frost that hurts and slows a ground beast. Frost stops a slug from healing." Ice Lance: "A big frost shot that hits one spot hard." Deep Freeze: "Locks a beast in ice for a moment. Opens in World 6."

## 4. Creatures and the fireproof rule

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Magma Slug** | 380 | 0.8 | ground, fireproof, heals 5% a second | 3 / 9 / 18 | 1.2 |
| **Ash Imp** | 70 | 2.7 | flies, fireproof, comes in a flock | 1 / 2 / 10 | 1.0 |

- **Fireproof means fire does nothing** (Claude's pick, question 1): no damage and no burn from the Flamethrower, Ember Mortar or any fire hit. Today's damage rule lets every hit through at 22% at least, so a "fireproof" slug would still take a sliver of fire. The Lab runs below use zero.
- **The matching pair (Claude's call):** fire stops a Barnacle Brute from regrowing; frost stops a Magma Slug from healing. Both are in this level's waves, so a student needs both kinds of tower.
- **Ash Imp is a new creature,** different from the World 2 Cinder Imp (a red ground imp). Question 2 asks about the name.
- Intel cards (World 5: no audio on intel cards, the teacher read-aloud setting still works; text written to the grade level, Claude checks it at stage 2):
  - Magma Slug: "A slug of hot rock. Flame can not harm it. It heals fast. Frost or fog will stop the heal."
  - Ash Imp: "A small imp with wings of ash. It is quick and comes in a flock. Flame can not harm it."

## 5. Waves (draft, `tools/power-plan/step9w5l1/waves_draft.json`)

Seven waves, wave health 1.0 to 2.6 (the planned numbers). Fliers are 18% of creature health; fireproof creatures 49%.

| Wave | Creatures (in order) |
|---|---|
| 1 | 8 Tide Runners, 3 Barnacle Brutes, then 1 Magma Slug alone (A) |
| 2 | 3 Magma Slugs, 6 Tide Runners, 2 Brutes, 9 Gull Swarms, then 4 Ash Imps (B) |
| 3 | 4 Slugs, 6 Imps, 6 Runners, 3 Brutes, 6 Gulls |
| 4 | 5 Slugs, 8 Imps, 8 Runners, 4 Brutes, 9 Gulls |
| 5 | 6 Slugs, 10 Imps, 9 Runners, 5 Brutes, 9 Gulls |
| 6 | 7 Slugs, 12 Imps, 10 Runners, 6 Brutes, 12 Gulls |
| 7 | 8 Slugs, 14 Imps, 12 Runners, 6 Brutes, 12 Gulls |

**Easy has half-size flocks:** Ash Imps 2, 3, 4, 5, 6, 7 and Gull Swarms 5, 3, 5, 5, 6, 6 (Waves 2 to 7). Everything else is the same.

**Changed from the planned waves (all robot evidence, `results/`):**
- **Pirate Wraiths cut.** The careless plan lost every Normal game to them (9.9 wraiths through a lost game). Camo is W5-L3's lesson; here it only buried the new lesson.
- **Brutes added,** so fire has a job and the matching pair works.
- **Jelly Drifters became Gull Swarms.** With Jellies, Rule 3 failed: without the Chain Harpoon Hard fell 17 points. With Gulls it passes.
- Start 640 crystals (planned), Anchor 20.

## 6. Rules already in the game, and what is new

In the game: two roads, the World 5 pay rule (x1.15 each world after 3, so x1.32), the kill cap (53 a wave in World 5), intel card audio off from World 5 with the teacher read-aloud override, Tide Runners, Brutes, Gull Swarms, every reward specialty.

New for stage 2 (all tried on a scratch copy of the Lab: `tools/power-plan/step9w5l1/patch_lab.py`):
- **Lava pools with bridges:** no tower on lava; no trail defender (Golem, Spike Pit, Gravity Snare, Fog) on a bridge, in the game and in the Lab robot.
- **Fireproof:** fire resist 1.0 means zero fire damage and no burn, in the game and the Lab.
- **Frost stops slug healing** for 2 s (the acid rule, for the Cryo Cannon on a Magma Slug).
- **Easy wave list** with half flocks (a separate Easy list, in the game and the Lab).
- **Cryo Cannon** in the build menu; Deep Freeze locked with "Opens in World 6".
- **Intel and Spanish** for the Magma Slug, Ash Imp and Cryo Cannon.
- World 5 on the title page and world map.

## 7. Health (draft, on the sketched roads; replaced by section 1b)

Set by the smart plans (section 9); the robot's winning plans are the floor alarm. Hard and Expert 8 Lab seeds, Easy and Normal 4. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.08** | **0.21** | **0.24** | **0.26** |
| Smart plan A (best style) | wins | 8 / 8 | 8 / 8, Anchor 19 | 8 / 8, Anchor 12 |
| Careless plan B | 8 / 8 | 6 / 8, Anchor 9 | 0 / 8 | |
| Robot: winning plans | 91% | 58% | 36% | 10% |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert:** plan A wins 8 of 8 up to 0.26 (Anchor 12 of 20 left) and 3 of 8 at 0.28. So 0.26 is close to the edge for a strong plan with a 95% reader. The robot calls Expert harder (10%) than the smart plan does; the robot does not build the Cryo-and-Tesla eye that plan A uses. Mr. Scott's Expert play decides.
- **Hard:** the robot reads 36%, 4 points under the floor. Plan A wins with 19 left and the careless plan loses, which is the Hard we want. Stage 6 rechecks on the traced map.
- **Normal:** the careless plan wins 6 of 8, a little short of the Anchor; the robot is 2 points under the floor.
- **Easy:** 91% with half flocks (full flocks: 70%). The careless plan wins.

## 8. Rule 3 and the Golem trap

**Rule 3, Hard, 8 seeds, at 0.22:** every tower passes (a tower is required only when plans without it fall 15+ points under the control). Without the Tesla is the biggest drop, 11 points. With Jelly Drifters, the Chain Harpoon failed (17 under); the Gulls fixed it.

**The Golem trap: 0 of 8 on Hard and on Expert.** It also loses on the same map with no bridge rule, so the crossings and the waves break it on their own; the bridge rule stays as the Dec 12 decision. The Frost ambush plan loses Hard 0 of 8. Build only wins Hard 4 of 8 (Anchor 15).

**Watch at stage 6 (Check 17, "too strong alone"):** a Tesla alone wins Hard 8 of 8, a Harpoon alone 7 of 8, a Twin Laser alone 8 of 8. The middle is so strong that one good tower there carries Hard. W4-L5 raised the same alarm for the Harpoon and closed it. Stage 6 checks it on the traced map before changing anything.

## 9. Smart plans (`tools/power-plan/step9w5l1/smart/`)

- **Plan A (best style, `A3.json`):** Wave 1: Cryo Cannon and Tesla in the eye between the pools, Fog by the lower bridge, a Chain Harpoon on the last stretch; level them up through Waves 2 to 5. Wave 2: a second Tesla and a Cluster Mortar. Wave 3: a second Cryo and Fog. Wave 5: a second Harpoon on the top road. Damage: Cryo 34%, Tesla 34%. It uses the new tower and the new rule (frost stops the slug's heal).
- **Plan B (careless, `B.json`):** Flamethrower and Ember Mortar at the rifts, Archers along the top, a Golem, a Railgun, a late Cryo far from the eye, few upgrades. Fire wastes half its shots on fireproof creatures. It wins Easy and most of Normal, and loses Hard in Wave 3 or 4.

## 10. Reading

- **Locks: ar, or.** The first r-controlled vowels. Pool 60 real words (30 ar, 30 or), 20 runes (10 a side), rune share 0.25. Checked today: 0 flags.
- **Speech:** ar wants /ar/, or wants /or/. A student who says /or/ for an ar word (or the reverse) gets the miss and the rule card. The words for, or and the heart word four sound the same; in tap choices, for and four, or and oar never appear together as right and wrong answers (stage 2 checks the choice lists).
- **Tile sounds:** each ar or or tile plays its r-controlled sound. The final se in **horse** says /s/ (as in house). The game's tile code has no r-controlled branch yet; stage 2 adds it with this rule, and checks large, charge and forge (final ge says /j/) and force (final ce says /s/).
- **Spanish:** short a against short o is a contrast for Spanish speakers, and ar against or carries it: **farm and form** both sit in the pool so the listening page and the swap sets can show it. Two more swap kinds in the pool: sh/ch (march: marsh) and b/v (bar: var). Cognates: art, form, force, port, sport, fort, norm, north, march (marked * in the word plan).
- **Rule card:** one new card, "ar and or" (stage 2 writes it).
- **World 5 heart words** (four, pour, door, floor, poor, earth, learn, early, heard, search, bear, pear, wear, heart, sure) are available from this level.
- **Battle orders:** 48 cards (`docs/W5-L1-ORDERS.md`), 5 a battle, 0 flags. Scout reports start at W5-L2. No Rift Seal (boss levels only). Names: Magma Slug "the slug", Ash Imp "the imp", Cryo Cannon "frost". No "gun" or "fire" in student text.
- **New clips:** the pool's words that have no clip yet (stage 2 counts them against the Studio), the 20 runes, and about 15 order words (ash, cross, read, rune, slug, bold, cave, crept, flash, hide, lost, peak, pick, sick, skin).

## 11. Art (`docs/ART-LIST-W5.md`)

1. **W5-L1-A map,** painted first (stage 1b): volcano gate, obsidian arch with an amber core at (0.50, 0.86), two lava pools with basalt bridges where the roads cross, ash fields everywhere else. 1400 x 782, under 300 KB.
2. W5-L1-B Cryo Cannon. 3. W5-L1-C Magma Slug. 4. W5-L1-D Ash Imp (must look different from the red Cinder Imp).
5. Effects in code: frost hits, a cooled Magma Slug (question 3), "no harm" puff when fire hits a fireproof creature.

## 12. Prompts (written at stage 2, Dec 15: S-233 to S-239 in `docs/STUDIO-PROMPTS.md`)

1. **Words:** the pool, runes, swap sets, orders, the r-controlled tile sounds (prewritten), the ar and or rule card, clips. Sync.
2. **World:** map (painted, traced; Sync now), lava pools and the bridge rule, Cryo Cannon, Magma Slug, Ash Imp, fireproof and frost rules, Easy wave list, Intel and Spanish, Lab changes (prewritten). Draft waves and health. Sync.
3. **Fixes and balance:** final health on the traced roads, rule 3, the "too strong alone" watch.

## 13. Questions for Mr. Scott

1. **Fireproof.** My pick: fire does nothing at all to a Magma Slug or Ash Imp (no damage, no burn), so a student learns fast that fire is the wrong tool. The other way: fire still does a sliver (about a fifth), so a fire-heavy plan is weak but not useless.
2. **The name "Ash Imp."** World 2 has the Cinder Imp (a red ground imp). My pick: keep "Ash Imp"; it flies and the art will look different. The other way: rename it (for example "Ash Wing").
3. **A cooled slug.** My pick: after a frost hit, the Magma Slug turns dark blue-gray for 2 seconds while it cannot heal, so students see the rule work. The other way: no change in look; the Intel card explains it.

**Answers (Mr. Scott, Dec 15): yes to all three.** 1. Fire does nothing to a Magma Slug or Ash Imp (no damage, no burn). 2. Keep the name Ash Imp (art must look different from the red Cinder Imp). 3. A frost-hit Magma Slug turns dark blue-gray for 2 seconds while it cannot heal.

Decided without asking (reading and balance are Claude's call): the braided map with two lava bridges; the frost rule; Pirate Wraiths cut; Brutes added; Jelly Drifters swapped for Gull Swarms; half flocks on Easy; draft health; Deep Freeze locked until World 6; three reward specialties open; no Net Boat (no deep water); 5 orders a battle; horse's se says /s/.
