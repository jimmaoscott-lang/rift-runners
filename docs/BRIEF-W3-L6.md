# Level brief: W3-L6 Stormspire Keep (World 3 boss level)

Written December 10, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`, Power Plan step 6. Studio checked at c5b1b93. Tools and raw results: `tools/power-plan/step7/` (README there).

## Where the level stands

| Part | State |
|---|---|
| Words, runes, clips | Built (S-119, S-120; 61 words, 23 runes, 0 flags). Locks a_e, i_e, o_e, u_e |
| Art | Banked (Dec 7): Flamethrower, Frostfang Wyrm, Frost Witch, scenery plate (`docs/ART-LIST-W3.md` W3-L6-A to D) |
| Map | Borrowed from Mistveil Gorge (picture and road match since S-143). Its own road is sketched below |
| Tower and creatures | Not built. Numbers below start from the locked planned data; the boss changes, with the reason |
| Waves and balance | Borrowed (Skyreach Bridge's waves). Draft below, designed on the robot |
| Battle orders | In the game since S-146, reviewing the W3-L5 bank. Its own bank below |
| Rift Seal | Not in the game. The Lab already pays it (S-124: 5 words, once, before the last wave). Text chosen Dec 6, one word changed below |

## 1. Map (AI Studio paints, Claude checks the trace)

A ruined keep on a storm-struck spire. A storm has torn a breach in the north-east wall; the rift opens in that breach. The road runs west along the upper battlements, drops through the keep in two switchbacks and ends at the Rift Anchor in the inner courtyard.

- Road points (fractions of width and height): (0.96, 0.16) rift in the breach, (0.78, 0.14), (0.62, 0.20), (0.62, 0.32), (0.76, 0.38), (0.80, 0.50), (0.66, 0.56), (0.50, 0.48), (0.36, 0.40), (0.24, 0.46), (0.24, 0.60), (0.38, 0.66), Anchor (0.52, 0.70).
- No-build: battlements along the top edge, the breach wall around the rift, a broken spire at about (0.40, 0.24), a tall spire at about (0.88, 0.70), the Anchor platform. Open courtyard ground between the switchbacks, so a tower there reaches two legs of road. The bottom-left corner stays plain ground (the Locks bar and the plate both leave it clear).
- The breach is where the Wyrm arrives: open sky over the north-east corner, no tower spots inside the breach wall.
- **Coverage score 0.94** (target 0.9 to 1.1). Trail 2,268 px at 1400 wide (The Silver Crown's traced road is 2,365; traced roads come out a little longer than sketches). **Longest straight run 19%**, the lowest in World 3 (Mistveil 19%, Silver Crown 25%), so the Rail gets no long lane.
- Tries: 11 sketches (`k1.json` to `k3.json`). Wider loops near 2,600 to 3,000 px scored 0.69 to 0.75; tighter three-leg versions scored 0.98 to 0.99 but had a 23 to 25% straight run.

## 2. New tower: Flamethrower

From `plannedDefs.ts` (locked): cost 125, upgrades 85 and 130. Levels: damage 12.0 / 17.3 / 24.0, range 4.2 (the shortest in the game), rate 3.0, splash 2.0. **Ground only.** Damage type fire.
- **Fire rules already in the game stay:** a fire hit stops troll healing for 2 seconds. **New:** a fire hit melts a Frost Ward at once (section 3).
- Specialty A **Firestorm** (185): damage 25.8, range 4.6, splash 2.8, burn 17.1 a second. **Locked until World 4** (reward rule, Dec 9). Its button shows "Opens in World 4".
- Specialty B **Blue Flame** (185): damage 37.8, range 4.4, rate 3.2, splash 1.6.
- How it hits (Claude's call, so the game and the Lab agree): each shot hits its target and every ground creature within 2.0 of it. AI Studio draws it as a short stream of fire from the nozzle; the drawing does not change who gets hit.
- Card text: "Flamethrower. Ground only. A short blast of fire that burns packs, stops troll healing and melts Frost Ward." Blue Flame: "A hotter, narrower flame that hits harder." Firestorm: "A wider fire that keeps burning. Opens in World 4."

## 3. New creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| Frost Witch | 180 | 1.1 | ground, slow resist 0.4, Frost Ward | 3 / 8 / 18 | 1.0 |
| The Frostfang Wyrm (boss) | **1,400** (plan 2,200) | 0.6 | flying, armor 0.4, slow resist 0.6, gravity resist 0.95, Frost Breath, torn wing, Witch call | 12 / 80 / 18 | 1.6 |

**Frost Ward (the Witch).** Every 4 seconds she wards up to 3 creatures within 3.0 of her, the Wyrm first, then the toughest: a shell of ice for 3.5 seconds that adds 0.25 armor (armor still tops out at 0.65). She cannot ward herself or another Witch. Any fire hit melts the ward. Her job is to make the Flamethrower the answer to warded packs.

**The Frostfang Wyrm.** It comes once, in the final wave (the wave after the Rift Seal). Three rules:
1. **Frost Breath.** When a tower is within 4.0, every 9 seconds it breathes on the closest one (not traps): that tower stops for 2.5 seconds, and the Wyrm **swoops to the ground for 3 seconds**, where ground towers can hit it.
2. **Torn wing.** At three quarters of its health it crashes down and walks the rest of the road as a ground creature. Air towers open the fight; every tower, the Flamethrower first, finishes it.
3. **Witch call.** At two thirds and at one third of its health it calls 2 Frost Witches beside it.
- If the student's locks are not full by Wave 7, Wave 7 plays without the Wyrm and the waves go on; the Wyrm comes in the wave after the Seal. It never comes in an extra wave or a bonus wave.

**Why the boss changed (robot evidence, `tools/power-plan/step7/`):**
- At the planned 2,200 health, staying in the air the whole fight, the level could not be tuned: health had to drop to a third of The Silver Crown's before plans won, the boss leaked in nearly every loss, and the Rail did up to 80% of the damage on Normal.
- At 1,400 in the air the whole fight, rule 3 failed badly for the Rail: on Hard the typical plan never won without a Rail (0 against 100 with one). With the Wyrm taken out of the waves, plans won as often without a Rail as with one, so the boss alone caused it.
- Lower armor (0.2), no ward on the boss, a longer swoop, or 900 to 1,000 health each helped little. Landing at half health brought the gap to 45; landing at three quarters brought it to 5 (a pass). Taking the swoop away after that brought it back to 20, so the swoop stays.
- Intel cards: Frost Witch "Shields nearby creatures with ice. Fire melts the shield. Stop her first." The Frostfang Wyrm "A frost serpent the size of a bridge. Its breath freezes a tower for a moment, and it swoops low when it breathes. Wound it and it falls to the ground. It calls Frost Witches to help."

## 4. Waves (draft, `tools/power-plan/step7/waves_v5.json`)

Seven waves, wave health 1.15 to 2.6. This is a ground level with one flying boss: fliers are 16% of creature health (The Silver Crown is 49%). The Silver Crown's flier load beat almost every plan here once the Flamethrower took part of the budget, so the flocks were cut until the regular waves stopped deciding the level.

| Wave | Health | Creatures (in order) |
|---|---|---|
| 1 | 1.15 | 4 Shieldbearers, 3 Crag Trolls, 4 Gale Wraiths, 4 Rime Hounds (no fliers; the Flamethrower's first job is trolls) |
| 2 | 1.33 | 5 Gale Wraiths, 3 Crag Trolls, 2 Spire Wyverns, 10 Cinder Imps, then **one Frost Witch alone** (scout first) |
| 3 | 1.55 | 5 Shieldbearers with 2 Frost Witches, 4 Storm Hawks, 4 Crag Trolls, 2 Avalanche Rams, 1 Ice Gargoyle |
| 4 | 1.80 | 6 Gale Wraiths with 3 Witches, 3 Shellbacks, 10 Rime Hounds, 1 Wyvern, 4 Storm Hawks, 2 Crag Trolls |
| 5 | 2.05 | 6 Shieldbearers with 3 Witches, 5 Crag Trolls, 1 Ice Gargoyle, 16 Cinder Imps |
| 6 | 2.32 | 7 Gale Wraiths with 4 Witches, 3 Shellbacks, 3 Rams, 2 Wyverns, 12 Rime Hounds, 4 Storm Hawks, 3 Mist Stalkers |
| 7 (final) | 2.60 | 7 Shieldbearers, **The Frostfang Wyrm** with 4 Witches, 6 Crag Trolls, 1 Ice Gargoyle, 12 Rime Hounds, 4 Storm Hawks |

The Rift Seal comes before the final wave. Group gaps and delays are in the file.

## 5. Health (draft, on the sketched road)

Set with Mr. Scott's crystal limit in place (S-148): Stormspire Keep never comes near it (the most any plan holds is 646 crystals), so the limit changes none of these numbers.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| Health | 0.156 | 0.30 | 0.247 | 0.22 |
| The Silver Crown now | 0.235 | 0.41 | 0.275 | 0.265 |
| Random plans win (Silver Crown) | 72% (79) | 39 (42) | 8 (12) | 10 (13) |
| Good plan win / Anchor | 100 / 90 | 80 / 77 | 90 / 56 | 100 / 66 |
| Best plan win / Anchor | 100 / 100 | 90 / 74 | 100 / 77 | 100 / 100 |

Set so the first-try measure sits just under The Silver Crown, the ramp's next step. Health numbers look low next to The Silver Crown because the boss is a large share of the level's creature health; the measured difficulty is what matches. Normal was first tuned to 0.322 on 2 seeds, where its best plan won only 60 to 70%; 0.30 on 4 seeds brings it to 90. These get set again on the traced road (S-154). Damage in the best plans is spread: Flamethrower 30 to 43%, Tesla 20 to 33%, Rail 20 to 28%.

## 6. Rule 3 (no tower carries the level)

8 seeds, crystal limit on (`rule3_final_*.json`):

| | Control (no Archer) | Without Flamethrower | Without Rail |
|---|---|---|---|
| Hard 0.247, good plan wins | 85 | 85 (gap 0, pass) | 75 (gap 10, on the line) |
| Expert 0.22, best plan wins | 100 | 100 (pass) | 100 (pass) |

The Rail gap of 10 on Hard sits on the line (The Silver Crown passed at 8.5 on 16 seeds; on the 4-seed measure used here it reads 20). S-154 reruns this on 16 seeds on the traced road. If it fails there, the first fix is the Wyrm landing a little sooner (at 80% health), not a Rail change.

## 7. Rift Seal (first one in the game)

The rules were decided Dec 6 (DESIGN.md section 7). What this brief adds:
- **Text:** "The Rift Froze" (chosen Dec 6) with one change: "The last troll fell **at the gate**" (was "at the bridge"; this map has a gate and no bridge). Short 19 words, normal 40, long 59. Rechecked: 0 flags, silent e 25 to 42% of the words.
- **When:** the Forge offers it once the locks are full and 6 waves are done. The battle freezes while it is open. Finishing it makes the next wave the final one, and the Wyrm comes in that wave.
- **Reading it, mic on (Claude's reading call):** the student reads the passage aloud, one sentence at a time (the old build's way, which used the speech worker's `/passage` check, still on the worker). Every word can be tapped to hear first. Afterward: words right, words correct per minute and the personal best (see question 3), and **Read it again**, which pays nothing more. Missed words go to Words to practice.
- **Reading it, Tap only or no mic:** the student reads the passage (every word can be tapped to hear), taps **Done**, and one sentence from it comes back with a word missing and three choices, the way battle orders work. Right first try is a full read. This keeps Tap only a full path and still asks for the reading.
- **Pay:** 5 words, once (90 crystals read aloud, 60 tapped, as the Lab counts it). A Seal read under 75% right, or a wrong tap answer, pays the help share. Never changes the fight.
- **Teacher setting:** Seal length short, normal or long (an IEP accommodation), default normal, behind the teacher lock.
- No picture needed; it is a reading screen made of text.

## 8. Battle orders (own bank)

Stormspire Keep gets its own bank of 47: the 33 boss orders from `docs/W3-ORDERS-AND-SEAL.md` section 2 with two changed for this map, one new, and the 13 best W3-L5 orders listed there.
- Order 18 "Take the bridge. Hold the ledge." becomes "Take the gate. Hold the ledge."
- Order 20 "Cut the rope on the bridge." becomes "Use flame on the witch."
- New order 34: "Strike the witch, then the boss."
- "boss" stays in the orders: "Frostfang" is two syllables (World 6) and "Wyrm" does not decode yet.
- Checked with `check_passages.py`: 0 flags. Three cards a battle, as in World 3. Keys and wrong choices are written in prewrite.

**New clips** (orders and Seal together): boss, pass, ran, shrank, was, we, went, where, white, witch (10).

## 9. Prompts (stage 2 writes them; three AI Studio sittings plus the Seal)

S-148 (the crystal limit, Mr. Scott Dec 10) runs first, on its own; these follow it.

1. **Words sitting:** S-149 code (Stormspire Keep's order bank, the Seal text in three lengths, the Seal rule: when it opens, pay, final wave), prewritten. S-150 the 10 clips. Sync.
2. **World sitting:** S-151 map (paint the road above, trace it; Sync now). S-152 Flamethrower, Frost Witch and the Wyrm in the engine and the Lab (Frost Ward, fire melts it, Frost Breath and swoop, torn wing, Witch call, final-wave-only boss, Firestorm lock), sprites from the bank, intel cards in English and Spanish, prewritten. Sync.
3. **Seal sitting:** S-153 the Rift Seal screen. AI Studio makes everything a student sees; the passage check, the tap check and the Teacher length setting are prewritten. Sync.
4. **Fixes and balance:** S-154 waves and health set again on the traced road, with the 16-seed rule 3 check. Sync.

Prewrite notes: the Lab's sim has none of the boss rules today (the planned Frost Witch's `shieldsOthers` is never read). `tools/power-plan/step7/patch_sim.py` holds the Lab version of every rule used here; S-152 puts the same rules into both `CanvasBattleEngine.ts` and `sim.ts`. W3-L6 copies W3-L5 (`...W3_LEVEL5`), so S-152 and S-154 pin everything W3-L6 needs. `minWaves` 7 stays; the Seal check in `readingExtras.ts` already uses it.

## 10. Questions for Mr. Scott

1. **How often does the boss come?** My pick: once, in the final wave right after the Rift Seal, so the Seal leads straight into the boss fight. The other way is twice, like the Iron Warden (a first visit in Wave 5).
2. **Frost Breath freezes a tower for 2.5 seconds.** It happens every 9 seconds while the Wyrm is near a tower, and the Wyrm swoops to the ground when it breathes, so ground towers get a turn. Keep it (my pick: it makes the boss feel like a boss), or no tower freezing?
3. **Reading speed on the results screen.** After a student reads the Seal aloud, the plan shows words right, words correct per minute and "New personal best!" when it goes up. Show the words-per-minute number to students (my pick: watching your own number climb on a repeated read is a proven motivator), or only in Teacher Mode?

**Mr. Scott's answers (Dec 10):**
1. One boss visit: the Wyrm comes once, in the final wave after the Rift Seal. The Iron Warden (W2-L5) stays as it is; he may change it at the end.
2. Frost Breath: keep it (answered at the start of the prewrite session, Dec 10).
3. Show students their reading speed: the first Seal read is the baseline, and every later read shows the new number next to it, so they see their progress each time.

Decided without asking (reading and balance are Claude's call): the map, the Flamethrower's hit rule, the Witch's ward and the fire melt, the Wyrm's health and its three rules, the flier share, the waves and health, the Seal's tap path and pay, the order bank.

## 11. Changes made in prewrite (Dec 10, stage 2)

- **S-152 was split in two.** S-152 is the Flamethrower (34 edits). S-152B is the Frost Witch and the Wyrm (30 edits). One prompt with 61 edits was too much to copy exactly.
- **The Seal gate moved from S-149 to S-153.** S-149 is data only. The engine starts waiting for the Seal in the same prompt that builds the Seal screen, so the game can never wait for a screen that does not exist.
- **Two reused battle orders swapped.** Silver Crown orders 34 and 41 name a bridge; 27 and 38 took their place.
- **S-154 runs with the World sitting, with draft numbers.** The boss can then be seen and tested on the new map. Final health is a later prompt, set on the traced road with the 16-seed rule 3 check.
- **The Lab on the real code agrees with the brief's model** (sketched road, 4 seeds): Easy 72% random wins, Normal 39%, Hard 7%, Expert 10%.
- Sittings: Words (S-149, S-150), World (S-151, S-152, S-152B, S-154), Seal (S-153).
