# Level brief: W4-L2 The Mirror Shoals (World 4: The Drowned Coast, Level 2)

Written December 11, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at c5ed3b8 (Saltglass Shore closed). Tools and raw results: `tools/power-plan/step8w4l2/` (README there). Map picture: `docs/W4-L2-map-sketch.png`.

**Stage 2 done (Dec 11):** prompts S-166 to S-170 in `docs/STUDIO-PROMPTS.md`, code in `studio-code/S-166`, `S-167`, `S-169`, `S-170`, art list `docs/ART-LIST-W4.md`.

## Where the level stands

| Part | State |
|---|---|
| Words, runes, clips | Pool ready in `docs/WORD-PLAN.md` (59 words, 22 runes; rechecked today, 0 flags). Locks igh, oa, ow (snow and cow), ou. New vowelSound key `ow_cow`. Tap choices come with the word-list prompt |
| Art | Not banked. Needed: map painting, Laser Turret, Mirror Crab, Deep Lurker, laser beam (section 10) |
| Map | Sketched and scored below. Two rifts again, shaped differently from Saltglass Shore |
| Tower and creatures | Locked planned numbers, unchanged. One new rule: a laser never aims at a creature it cannot hurt (section 3) |
| Waves and balance | Draft below, designed on the robot. Reef Crabs trimmed so no tower carries the level |
| Battle orders | Own bank of 48, 0 flags (`docs/W4-L2-ORDERS.md`) |

## 1. Map: the Mirror Pool

Glassy shallows at low tide: sandbars, tide pools that shine like mirrors, wrecked posts. Both rifts from Saltglass Shore are open: the west one in a sea cave, the east one over the shallows. Each road winds across the sandbars from its own rift. They meet at the top of a round, still tide pool (the Mirror Pool), split to run down its two sides (west road on the west shore, east road on the east shore), meet again at the bottom, and run together to the Rift Anchor, an old tide-gauge tower on a rock to the south-east.

- Road A (fractions of width and height): (0.04, 0.50) rift A, (0.10, 0.34), (0.20, 0.24), (0.30, 0.34), (0.24, 0.46), (0.32, 0.54), (0.42, 0.36), join (0.50, 0.40), (0.50, 0.46), west shore (0.42, 0.54), (0.42, 0.70), (0.46, 0.78), join (0.50, 0.80), (0.60, 0.84), Anchor (0.72, 0.80).
- Road B is road A mirrored left to right up to the second join: (0.96, 0.50) rift B, (0.90, 0.34), (0.80, 0.24), (0.70, 0.34), (0.76, 0.46), (0.68, 0.54), (0.58, 0.36), join (0.50, 0.40), (0.50, 0.46), east shore (0.58, 0.54), (0.58, 0.70), (0.54, 0.78), join (0.50, 0.80), then the same road to the Anchor.
- Buildable: the sand everywhere, and the flat glass island in the middle of the pool (question 2). No-build: the usual Locks bar corner and the Anchor rock.
- **Coverage score 0.93** (target 0.9 to 1.1, scored as the average over both roads). Roads 1,849 and 1,855 px at 1400 wide (equal, so both rifts arrive together). Shared road 20% of each (Saltglass Shore 42%). **Longest straight run 12% and 11%.**
- **Why this shape.** On Saltglass Shore Mr. Scott and the robot both found one answer: a kill box at the junction, where 42% of both roads run together. Here the roads share only 20%, in two short pieces with the pool between them. The best spots sit on the pool's upper rim and the island (about 0.53, 0.60), where a tower reaches the first join and both shores. That is still one strong area (every two-road sketch I scored had one), but it is smaller and earlier on the road than Saltglass Shore's junction, and the second join near the Anchor is a second place where both roads meet.
- Tries: 138 sketches in eight sets (`m1.json` to `m8.json`). Late joins with no shared road scored 0.51 to 0.65 (towers reach half the creatures at most); long shared roads scored well but put everything back in one junction.

## 2. How the openings come in

Both rifts from Wave 1, each group alternating rift A and rift B (question 3). Students met the second rift on Saltglass Shore. New creatures still come alone first: one Mirror Crab at the end of Wave 1, one Deep Lurker at the end of Wave 2.

## 3. New tower: Laser Turret

From `plannedDefs.ts` (locked): cost 140, upgrades 95 and 140. Damage 10.2 / 14.7 / 20.4, range 9.0, 1.5 hits a second, damage type laser. It locks a beam on one creature and each hit on the same creature adds 40% (up to 7 steps, 3.8 times). Specialty B **Focus Laser** (200): damage 23.5, range 9.8, rate 1.6, adds 65% a step. Specialty A **Twin Laser** (200) is locked: "Opens in World 5" (reward rule).

**Its job:** the tank melter. Locked on a slow Deep Lurker it heats up to 3.8 times its damage. In the robot's best plans it does 7 to 18% of the damage on Hard and Expert and shows in about half of them; it is never a must-have.

**New rule (Claude's call):** a laser never aims at a creature it cannot hurt. Mirror Crabs reflect lasers (laser resist 1, planned), and the planned Lab let a laser lock onto one and do nothing until the crab walked out of range. The scratch Lab now skips them (`patch_laser.py`); stage 2 puts the same rule in the game.

- Card text: "Laser Turret. Locks a beam on one creature. The longer it holds, the harder it burns. Mirror Crabs reflect it." Focus Laser: "A tighter beam that heats up faster." Twin Laser: "Splits the beam onto a second creature. Opens in World 5."

## 4. New creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| Mirror Crab | 280 | 1.0 | ground, armor 0.35, lasers do nothing | 3 / 7 / 18 | 1.2 |
| Deep Lurker | 1,100 | 0.55 | ground, armor 0.2, slow resist 0.4, gravity resist 0.8 | 6 / 20 / 18 | 1.2 |

Both are the locked planned numbers, unchanged. I tested giving the Deep Lurker fire resist so the Laser would matter more; the Laser's share barely moved and the level got harder, so no change.
- Intel cards: Mirror Crab "A crab with a shell like a mirror. Lasers bounce off it, so a Laser will not aim at it. Use flame, acid or Tesla." Deep Lurker "A huge, slow beast from the deep. Frost and gravity barely slow it. Lock a Laser on it."
- Reading cards (battle orders) call the Mirror Crab "the glass beast" ("crab" fails the school-word check, as on Saltglass Shore) and the Deep Lurker "the big beast" or "the big one" (lurk has ur, not taught yet).

## 5. Waves (draft, `tools/power-plan/step8w4l2/waves_final.json`)

Seven waves, wave health 1.12 to 2.55 (the planned numbers). Every group alternates rift A and rift B. Fliers are 7% of creature health (Saltglass Shore 18%): this is the shell and tank level.

| Wave | Label | Health | Creatures (in order) |
|---|---|---|---|
| 1 | intro | 1.12 | 4 Reef Crabs, 4 Gull Swarms, then 1 Mirror Crab alone |
| 2 | intro | 1.30 | 4 Reef Crabs, 3 Mirror Crabs, 5 Gale Wraiths, then 1 Deep Lurker alone |
| 3 | normal | 1.50 | 5 Mirror Crabs, 8 Gull Swarms, 3 Shellbacks, 1 Deep Lurker |
| 4 | test | 1.74 | 6 Mirror Crabs, 4 Reef Crabs, 4 Wyverns, 2 Deep Lurkers, 4 Rime Hounds |
| 5 | normal | 2.00 | 7 Mirror Crabs, 10 Gull Swarms, 4 Reef Crabs, 2 Deep Lurkers, 6 Rime Hounds, 4 Crag Trolls |
| 6 | spike | 2.28 | 8 Mirror Crabs, 4 Ice Gargoyles, 5 Reef Crabs, 3 Deep Lurkers, 3 Crag Trolls |
| 7 | spike | 2.55 | 9 Mirror Crabs, 12 Gull Swarms, 5 Reef Crabs, 4 Deep Lurkers, 5 Crag Trolls |

No boss and no breather (locked plan). Gaps and delays are in the file.

**Changed from the planned waves:** fewer Reef Crabs in Waves 4 to 7 (5, 6, 7, 7 down to 4, 4, 5, 5), with Rime Hounds and Crag Trolls added. The planned waves were 88% armored health, and on Hard a so-so plan without a Tesla won 20% of rolls (control 80): the Tesla's armor-piercing beam carried the level. A first trim to Gale Wraiths and Rime Hounds moved the problem to the Flamethrower (without it 50 against a control of 90). Crag Trolls (light armor, regenerate) sit between the two.

**Closest call** (furthest share of the road any creature reached, best plan, at Hard 0.305 and Expert 0.32): on Hard the tightest wave is Wave 2, the first Deep Lurker (up to 99.9% on one seed); on Expert Wave 4 (99.9%) and Wave 6 (94%).

## 6. Rules already in the game

Saltglass Shore put in every World 4 rule this level needs: two roads, reading pay x1.15, kill cap 46 a wave, Overcharge pierces armor, Storm Flak and Firestorm open, the Harpoon. New here: the Laser Turret behavior (beam lock, ramp, laser damage type), laser resist on creatures, the skip rule, the Mirror Crab and Deep Lurker. Start 580 crystals, Anchor 20, 7 waves, rune share 0.28.

## 7. Health (draft, on the sketched roads, 2 Lab seeds)

Two yardsticks, both against Saltglass Shore at its final health on the same code (c5ed3b8): the robot's mix score (as every brief) and the Lab's 16 Test Plans (fixed plans, closer to how a student builds). They disagree on this level, so the draft sits between them.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.25** | **0.33** | **0.285** | **0.30** |
| Power Plan starting health | 0.19 | 0.35 | 0.301 | 0.333 |
| Saltglass Shore final health | 0.11 | 0.245 | 0.285 | 0.265 |
| Mix score at the draft (Saltglass Shore) | 1.69 (1.57) | 1.45 (1.30) | 0.97 (0.73) | 0.69 (0.57) |
| Random plans win (Saltglass Shore) | 72% (57) | 46 (32) | 12 (6) | 4 (5) |
| Good plan win / Anchor | 100 / 95 | 100 / 99 | 100 / 70 | 100 / 30 |
| Best plan win / Anchor | 100 / 100 | 100 / 99 | 100 / 87 | 100 / 92 |

- **Robot alone** matches Saltglass Shore at Easy 0.30, Normal 0.36, Hard 0.305, Expert 0.32 (mix 1.52, 1.36, 0.71, 0.48 to 0.80). At those numbers the Test Plans lose far more than on Saltglass Shore: Golem trap 4/8, 1/8, 0/8, 0/8 (Saltglass Shore 8/8, 8/8, 5/8, 6/8), Intel cards 0/8 on Hard (7/8), Last stand 0/8 on Expert (7/8).
- **Test Plans alone** match Saltglass Shore near Easy 0.22, Normal 0.30, Hard 0.26, Expert 0.27, but there a Harpoon-only plan wins Hard and Expert 8/8 (the "too strong alone" alarm).
- **The draft** (table above): the robot finds it a little easier than Saltglass Shore, the Test Plans a little harder (Last stand 5/8 and 5/8, Golem trap 0/8 on Hard), and no tower wins alone. Part of the Test Plan gap is the Intel cards plan, which skips both new creatures until their Intel entries exist (stage 2 adds them).
- Easy goes up the most (0.11 to 0.25) because almost nothing here flies: on Saltglass Shore Easy random plans lost to gulls, and here the slow crabs walk into whatever a student builds.
- Stage 6 sets final health on the traced roads; Mr. Scott's play check decides between the two yardsticks.

Watch:
- **Tesla and Flamethrower lead** (together 60 to 80% of the best plans' damage). Neither carries the level (section 8).
- **Laser** 7 to 18% of best-plan damage on Hard and Expert, in about half the best plans. The Harpoon 5 to 32% (it pins Wyverns and Gargoyles).
- Test Plans: Spike Pit, Rift Crystal Launcher and Sentinel Lens unused (no camo creatures here, so the Lens has no job; expected).

## 8. Rule 3 (no tower carries the level)

2 seeds each on the final waves at Hard 0.30 and Expert 0.31 (a little above the draft health, so the draft is no stricter; `results/b5_*`). 16 seeds come at stage 6 on the traced roads.

| | All towers | Control (no Archer) | No Flamethrower | No Tesla | No Rail | No Laser |
|---|---|---|---|---|---|---|
| Hard, good plan wins | 90 | 80 | 70 (gap 10, pass) | 80 (gap 0, pass) | 70 (gap 10, pass) | 90 (planned waves; pass) |
| Expert, best plan win / Anchor | 100 / 94 | | 100 / 92 (pass) | 100 / 87 (pass) | 100 / 99 (planned waves; pass) | 100 / 100 (planned waves; pass) |

The No Laser and Expert No Rail cells were run on the earlier wave versions (fewer trolls); the Laser was never close to a must-have.

**Golem kill box (Mr. Scott, Dec 9 and Dec 11; World 4 level 2 of 5).** The Lab's Kill box test plan (Golem plus Tesla, Ember and Flamethrower at the choke) wins Easy 8/8 and Normal 8/8 and loses Hard 0/8 and Expert 0/8 at every health tried, the same as Saltglass Shore. Mr. Scott's fully upgraded version beat Saltglass Shore Expert, which the robot's version cannot. His play check here is the real test. At the draft the Test Plans raise "required tower" alarms for Tesla and Acid on Hard (Saltglass Shore: Tesla on Hard) because few fixed plans win Hard; the robot's own rule 3 above passes.

## 9. Reading

- **Words:** the `docs/WORD-PLAN.md` pool as written: igh (13), oa (15), ow (15: 8 say o as in snow, 7 say ow as in cow), ou (16) real words; 22 runes (8 igh, 7 oa, 7 ou). No ow runes, since a made-up ow word has no right answer between snow and cow. Rune share 0.28. Rechecked today with `tools/check_decodable.py --plan`: 0 flags.
- **ow has two sounds.** This is the first lock where one spelling has two sounds. Each ow word carries its sound (vowelSound `ow_cow` for how, now, down, town, brown, crown, crowd; the long o for the rest). The rule card teaches "try one sound; if it is not a word you know, try the other." Speech checking wants the word's own sound. Slow blend plays the word's own sound.
- **Speech:** igh, oa and ow (snow) want a long vowel, like Saltglass Shore's teams. ou and ow (cow) want /ow/, a new vowel for the checker. Stage 2 checks the saved mic tries and Azure's guesses for /ow/ before writing the rule.
- **Spanish:** the swap sets in the word plan (sh/ch: coach, show, shout; b/v: bright, boat, bowl, brown). Spanish has the /ow/ sound (as in "causa"), so ou and ow (cow) are a strength to point out.
- **Battle orders:** own bank of 48 in `docs/W4-L2-ORDERS.md`, 0 flags (115 distinct words). Four cards a battle. 12 new clips beyond the word list: all, be, come, crow, flock, glass, hound, I, or, shine, soak, they (the clip list may shrink if the Studio already has some under another key).
- No Rift Seal (boss levels only) and no scout reports.

## 10. Art (bank before the World sitting)

1. Map painting: the shallows above, both rifts (west sea cave, east over the shallows), both roads clear on the sandbars, the round Mirror Pool with its flat glass island, the tide-gauge tower Anchor on its rock.
2. Laser Turret: a squat sea-salvage tower with a lens on top (brass and glass), clearly different from the Tesla.
3. Mirror Crab: a crab with a shiny, mirror-like shell, drawn about 1.2 times a Gale Wraith.
4. Deep Lurker: a huge, slow, dark sea beast with glowing eyes (no tentacles near the face, nothing gory), drawn about 1.2 times a Gale Wraith or a little larger.
5. Laser beam effect: a thin bright beam that gets thicker and brighter as it heats up; a short flash when a beam touches a Mirror Crab is not needed, since lasers skip them.

## 11. Prompts (stage 2 writes them; three AI Studio sittings)

1. **Words:** W4-L2 words, runes, tiles, tap choices and the `ow_cow` sound key (prewritten). Order bank and clips (list clips plus the 12 order clips). Sync.
2. **World:** map (paint, trace both roads; Sync now). Laser Turret (beam, ramp, laser damage type, the skip rule), laser resist, Mirror Crab, Deep Lurker, Lab lists and Intel for both creatures (prewritten logic; AI Studio draws). Draft waves and health. Sync.
3. **Fixes and balance:** final health on the traced roads, 16-seed rule 3, the kill box check.

## 12. Questions for Mr. Scott

1. **Mirror Crabs and the Laser.** Mirror Crabs reflect lasers. My pick: the Laser never aims at a Mirror Crab (it picks another target, so it never wastes time). The other way: the beam hits the crab and flashes off, doing nothing, so students see why. Which?
2. **The island in the Mirror Pool.** My pick: towers can go on the flat glass island in the middle of the pool (the best spot on the map, a reward for finding it). The other way: it is water, no towers, so the best spots move to the pool's rim. Which?
3. **Both rifts from Wave 1.** My pick: yes, both rifts open from the start (students met both on Saltglass Shore). The other way: Wave 1 from the west rift only, Wave 2 from the east, like Saltglass Shore. Which?

Decided without asking (reading and balance are Claude's call): the map and its two roads, the waves and the Reef Crab trim, health, no change to the planned creatures, the order bank, the ow rule card ("try the other sound").

**Mr. Scott's answers (Dec 11):**
1. The Laser never aims at a Mirror Crab. The Mirror Crab's intel card explains why (lasers bounce off its mirror shell, so a Laser will not aim at it). Card text in section 4.
2. Towers can be built on the island in the Mirror Pool.
3. Both rifts open from Wave 1.
