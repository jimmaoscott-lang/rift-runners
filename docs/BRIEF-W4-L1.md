# Level brief: W4-L1 Saltglass Shore (World 4: The Drowned Coast, Level 1)

Written December 10, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`, Power Plan step 6. Studio checked at a0c78c9. Tools and raw results: `tools/power-plan/step8w4/` (README there). Map picture: `docs/W4-L1-map-sketch.png`.

## Where the level stands

| Part | State |
|---|---|
| Words, runes, clips | Pool ready in `docs/WORD-PLAN.md` (60 words, 20 runes, 0 flags). Locks ee, ea, ai, ay. Tap choices come with the word-list prompt |
| Art | Not banked. Needed: Harpoon Gun, Reef Crab, Gull Swarm, map painting with two rifts (section 9) |
| Map | Sketched and scored below. First map with two rift openings |
| Tower and creatures | Locked planned numbers. The Harpoon gets two rules so it has a job (section 3) |
| Waves and balance | Draft below, designed on the robot |
| Battle orders | Own bank of 48, 0 flags (`docs/W4-L1-ORDERS.md`) |
| World 4 itself | Not in the game: world name, title page cards, World 4 rules (section 6) |

## 1. Map: two rift openings

A pale shore of salt flats and glassy tide pools. The old rift (A) opens in a sea cave in the west cliffs. A new rift (B) tears open out over the shallows in the north-east, and its road runs along a sandbar to the beach. The two roads join in the middle of the beach, and one road climbs to the Rift Anchor on a rocky point (an old lighthouse).

- Road A (fractions of width and height): (0.05, 0.30) rift A, (0.14, 0.44), (0.24, 0.50), (0.30, 0.38), (0.28, 0.24), (0.40, 0.18), (0.46, 0.30), (0.44, 0.44), join (0.50, 0.58).
- Road B: (0.95, 0.18) rift B, (0.86, 0.30), (0.88, 0.44), (0.78, 0.50), (0.70, 0.40), (0.66, 0.24), (0.56, 0.22), (0.54, 0.40), join (0.50, 0.58).
- Shared road: (0.50, 0.58), (0.40, 0.66), (0.44, 0.80), (0.58, 0.82), (0.66, 0.72), Anchor (0.78, 0.74).
- No-build: a reef around rift B (0.91 to 0.97 wide, 0.11 to 0.25 high), the usual Locks bar corner, the Anchor platform. Open sand between the loops.
- **Coverage score 0.94** (target 0.9 to 1.1; scored as the average over both roads, since half the creatures take each). Road A 1,935 px and road B 1,954 px at 1400 wide (equal, so both openings arrive together). The shared road is 42% of each. **Longest straight run 12% and 11%**, the lowest yet, so the Rail gets no long lane. The best tower spots sit just below the join (about 0.53, 0.62).
- Tries: 24 sketches (`s1.json`, `s2.json`). Early joins (trunk 50 to 60%) scored 1.04 to 1.20: one killbox at the join covered everything and the second rift stopped mattering.

**Did the second opening need a power cut?** No. At the same health, the same waves on one road (everything from rift A) were not easier than on two roads (Normal mix 0.07 against 0.16), and random plans lost to the same creatures in the same wave either way. So health is set by the usual targets, with no extra 20 to 30% cut (POWER-PLAN.md locked plan item 4).

## 2. How the openings come in

- Wave 1: rift A only (the old one, like World 3).
- Wave 2: rift B only. A new problem comes alone first, the same rule as scout-first creatures.
- Waves 3 to 7: both. Each group alternates, one creature from A, the next from B.
- When rift B first opens (start of Wave 2), the screen gives a short warning: the rift flashes, and a voice line says "A second rift is open!" (question 3).

## 3. New tower: Harpoon Gun

From `plannedDefs.ts` (locked): cost 130, upgrades 90 and 135. Damage 15.9 / 22.9 / 31.9, range 10.5, rate 0.9. Damage type arrow. Hits fliers 1.6 times as hard. Specialty B **Anchor Harpoon** (195): damage 60.8, range 11.0, rate 0.72, pierces armor. Specialty A **Chain Harpoon** (195) is locked: "Opens in World 5" (reward rule).

**Its job (Claude's call; the Power Plan left it open):** the Harpoon overlapped the Rail, and the robot never once tried it. Part of that was a robot bug: the robot ignored air bonuses when it chose towers against fliers (fixed in the Lab, section 7). The Harpoon also gets two rules of its own:
1. **Fliers first.** It aims at fliers in range before ground creatures.
2. **Pin.** A Harpoon hit holds a flier (not a boss) in place for 1.5 seconds. The same creature can be pinned again after 4 seconds.

With these, the Harpoon is the flier hunter (Storm Hawks, Wyverns, Ice Gargoyles), Storm Flak handles the gull flocks, and the Rail stays the armor answer. In the robot's best plans it does 2 to 8% of the damage on Hard and Expert and shows up in some of them; it is never a must-have.
- Card text: "Harpoon Gun. Long range. Spears fliers first and pins them in place for a moment." Anchor Harpoon: "A heavy harpoon that punches through armor." Chain Harpoon: "Hits up to 3 in a line. Opens in World 5."

## 4. New creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| Reef Crab | 300 | 0.95 | ground, armor 0.5, fire resist 0.3 | 3 / 7 / 18 | 1.2 |
| Gull Swarm | 40 | 2.6 | flying, fast flock | 1 / 1 / 10 | 1.0 |

Both are the locked planned numbers, unchanged. The crab comes alone at the end of Wave 1 (scout first); the gulls first come as a flock of 3 in Wave 2.
- Intel cards: Reef Crab "A crab with a shell like stone. Fire and arrows bounce off. Use Rail, Acid or Overcharge." Gull Swarm "A fast flock of rift gulls. Small, but many. Flak breaks the flock."

## 5. Waves (draft, `tools/power-plan/step8w4/waves_final.json`)

Seven waves, wave health 1.12 to 2.55 (the planned waves with the flocks trimmed). The planned waves had 24% fliers, and almost every random plan lost in Wave 4 to the gull flocks and Wyverns, on one road or two. Trimmed to 18% (Stormspire Keep 16%, The Silver Crown 49%).

| Wave | Label | Opening | Health | Creatures (in order) |
|---|---|---|---|---|
| 1 | intro | A | 1.12 | 5 Gale Wraiths, 2 Shellbacks, then 1 Reef Crab alone |
| 2 | intro | B | 1.30 | 6 Gale Wraiths, 2 Wyverns, 2 Reef Crabs, 3 Gull Swarms |
| 3 | normal | both | 1.50 | 4 Reef Crabs, 3 Storm Hawks, 6 Gale Wraiths, 5 Gull Swarms |
| 4 | test | both | 1.74 | 5 Reef Crabs, 3 Shellbacks, 2 Wyverns, 6 Gull Swarms, 5 Rime Hounds |
| 5 | normal | both | 2.00 | 6 Reef Crabs, 2 Ice Gargoyles, 8 Gale Wraiths, 8 Gull Swarms, 3 Crag Trolls |
| 6 | spike | both | 2.28 | 7 Reef Crabs, 4 Shellbacks, 4 Wyverns, 10 Gull Swarms, 8 Rime Hounds |
| 7 | spike | both | 2.55 | 8 Reef Crabs, 3 Ice Gargoyles, 10 Gale Wraiths, 5 Shellbacks, 12 Gull Swarms |

No boss and no breather (locked plan). Group gaps and delays are in the file.

**Closest call** (new robot number, furthest share of the road any creature reached, per wave): on Expert the best plan's tightest waves are Wave 2 (97%, the first wave from the new rift) and Wave 7 (98.5%); on Hard no wave gets past 90%.

## 6. World 4 rules in the real game

The Lab's World 4 numbers assume rules the real game does not have yet. They switch on for World 4 levels only, so Worlds 1 to 3 do not change:
- Reading pay x1.15 (words, lock bonus). Kill cap 46 a wave (already in the game by world).
- Overcharge Beam (Tesla specialty B) pierces armor (the second armor answer, Dec 5).
- Storm Flak and Firestorm open (reward rule, Dec 9): W4-L1 has no locked Flak or Flamethrower path.
- Start 580 crystals, Anchor 20, minimum 7 waves, rune share 0.25, Free Placement.

## 7. Health (draft, on the sketched roads, 2 Lab seeds)

Targets are Stormspire Keep's measured scores on the same code (the ramp has one target per difficulty).

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| Health | 0.11 | 0.23 | 0.265 | 0.265 |
| Power Plan starting health | 0.28 | 0.46 | 0.287 | 0.287 |
| Mix score (target) | 1.46 (1.74) | 1.22 (1.19) | 0.64 to 0.79 (0.66) | 0.74 to 0.87 (0.79) |
| Random plans win (Stormspire Keep) | 46% (77) | 23 (47) | 2 to 4 (9) | 2 to 3 (18) |
| Good plan win / Anchor | 100 / 100 | 100 / 99 | 80 to 90 / 45 to 62 | 100 / 45 to 69 |
| Best plan win / Anchor | 100 / 100 | 100 / 100 | 100 / 91 to 100 | 100 / 99 to 100 |

**Stage 2 rebase (Dec 10):** on the Lab after the Studio's Dec 10 fix (bc558cd), Expert at 0.265 scored 0.46; the draft is now Expert 0.25 (mix 0.84, random 5%, good 100/59, best 100/100). Easy, Normal and Hard hold. Hard and Expert sit between runs at 0.26 and 0.27. Health is lower than the Power Plan's starting numbers, most on Easy and Normal, because the mix score counts random plans and random plans here skip air defense. Two things to watch:
- **Easy random plans win only 46%** even at 0.11: a student who builds nothing for fliers loses to the gulls. Good plans win every time. Check in play before changing.
- **Normal leans on the Rail:** 75 to 86% of best-plan damage. Hard and Expert do not (23 to 42%). Rule 3 is not checked on Normal.

## 8. Rule 3 (no tower carries the level)

2 seeds at 0.27 (`results/r3_*`). 16 seeds come at stage 6 on the traced roads, as in World 3.

| | All towers | Control (no Archer) | Without Rail | Without Harpoon |
|---|---|---|---|---|
| Hard, good plan wins | 60 | 80 | 80 (gap 0, pass) | 80 (gap 0, pass) |
| Expert, best plan win / Anchor | 100 / 99 | | 100 / 99 (pass) | 100 / 93 (pass) |

On Expert a so-so plan needs the Rail (good plan without it: 0 wins); that passes under the Expert rule (Mr. Scott, Dec 5). The Hard all-towers 60 under the control's 80 is 2-seed noise.

**Golem killbox (Mr. Scott, Dec 9):** World 4 is now being built. Check at stage 6 whether the Golem, Spike Pit and Rail killbox wins W4-L1 (Lab plus his play).

## 9. Reading

- **Words:** the `docs/WORD-PLAN.md` pool as written: ee (15), ea (15), ai (15), ay (15) real words; 20 runes (11 ee, 9 ai); rune share 0.25. Long e against short i is the Spanish contrast (sheep, ship); the Spanish swap tap sets are in the plan. Every tap set follows the existing rules.
- **Battle orders:** own bank of 48 in `docs/W4-L1-ORDERS.md`, 0 flags. Four cards a battle (World 4 schedule). "crab" fails the classroom-safe check, so orders say "the beast"; the rifts are named east and west. 28 new clips beyond the word list.
- No Rift Seal (boss levels only) and no scout reports (from about W5-L2).

## 10. Art (bank before the World sitting)

1. Map painting: the shore above, two rifts (the west sea cave and the one over the shallows), both roads clear, the join, the lighthouse Anchor.
2. Harpoon Gun: a mounted harpoon launcher with a coiled line (sea-salvage look).
3. Reef Crab: a large crab with a stony, barnacled shell, drawn about 1.2 times a Gale Wraith.
4. Gull Swarm: a small tight flock of rift gulls (one sprite for the flock), drawn at normal size.
5. Harpoon effect: a spear with a line; a pinned flier shows the line holding it for the pin time.

## 11. Prompts (stage 2 writes them; three AI Studio sittings)

1. **Words:** S-159 W4-L1 words, runes, tiles, tap choices (prewritten). S-160 order bank and clips (list clips plus 28 order clips). Sync.
2. **World:** S-161 two roads in the engine and the Lab (`extraPathsUv`, each wave group's opening, both rifts, placement against the nearest road, closest call and wave labels in the Lab; prewritten). S-162 map (paint, trace both roads; Sync now). S-163 World 4 rules, Harpoon Gun (pin, fliers first), Reef Crab, Gull Swarm, the robot air-bonus fix, World 4 on the title page (prewritten logic; AI Studio draws). S-164 draft waves and health. Sync.
3. **Fixes and balance:** final health on the traced roads, 16-seed rule 3, the killbox check.

S-161 is the biggest prompt so far that touches the engine; it may split in two (engine, then Lab) the way S-152 did.

## 12. Questions for Mr. Scott

1. **The crab's name.** "crab" fails the school-word check (slang), so the reading cards call it "the beast". Keep the name "Reef Crab" on its intel card and health bar, or rename it (my pick: **Reef Claw**)?
2. **The Harpoon's pin.** A Harpoon hit holds a flier in place for 1.5 seconds, and the Harpoon aims at fliers first. Keep it (my pick: it gives the Harpoon its own job and looks good), or plain damage only?
3. **The new rift opening.** When rift B first opens (Wave 2), a short warning: the rift flashes and a voice says "A second rift is open!" Keep that (my pick), or let students find out on their own?

**Mr. Scott's answers (Dec 10):**
1. Keep the name Reef Crab (intel card and health bar). Battle orders still say "the beast".
2. Keep the Harpoon pin and fliers-first aim as written.
3. Keep the rift B warning line, spoken by a recorded human-sounding voice (no computer voice).

Decided without asking (reading and balance are Claude's call): the map and its two roads, how the openings come in, no extra power cut, the flier trim, the waves and health, the World 4 rules, the order bank.
