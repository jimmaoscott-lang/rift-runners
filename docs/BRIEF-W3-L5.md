# Level brief: W3-L5 The Silver Crown

Written December 9, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`, Power Plan step 6. Studio checked at e7e0fa2. Tools and raw results: `tools/power-plan/step6/`.

## Where the level stands

| Part | State |
|---|---|
| Words, runes, clips | Built (S-106, S-107; draft name confirmed). Locks: soft c, soft g, three-letter blends, long vowels with no silent e. Rune share 0.33 |
| Art | Banked (Dec 7): `sprite_flak_cannon_1796658262190.jpg`, `sprite_storm_hawk_1796658353099.jpg`, `sprite_ice_gargoyle_1796658468606.jpg`, `plate_w3_l5_silver_crown_1796658719740.jpg` |
| Map | Borrowed. **Problem found:** it paints Skyreach Bridge while creatures walk Mistveil Gorge's road (Test 73 problem 1). S-143 fixes it |
| Tower and creatures | Not built. Numbers below come from the Lab's planned data (locked Dec 9) |
| Waves and balance | Borrowed from Skyreach Bridge. Draft below, designed on the robot |
| Battle orders | Written (48, 0 flags, `docs/W3-ORDERS-AND-SEAL.md`). Not in the game yet; the Lab already counts 3 order cards on this level (S-124) |

## 1. Map (S-143, AI Studio paints, Claude checks the trace)

The summit fortress. The road enters through a broken outer gate on the left edge and climbs three terraces in a switchback to the Rift Anchor at the bottom right. Slender silver towers ring the summit like a crown; clouds lie below the edges.

- Road points (fractions of width and height): (0.04, 0.24) rift, (0.20, 0.18), (0.38, 0.24), (0.60, 0.20), (0.67, 0.31), (0.60, 0.41), (0.46, 0.37), (0.32, 0.42), (0.26, 0.50), (0.33, 0.59), (0.48, 0.55), (0.62, 0.60), (0.72, 0.71), Anchor (0.84, 0.76).
- Each terrace has a gentle bend in the middle so no straight run is longer than about a quarter of the trail (long straights feed the Rail).
- No-build: battlements along the top, the outer gate wall, three silver towers at about (0.80, 0.24), (0.12, 0.48) and (0.52, 0.80), the east cliff, the Anchor platform. Open grass between the terraces, so a tower there reaches two legs of road.
- **Coverage score 0.95** (target 0.9 to 1.1). Trail 2,153 px at 1400 wide: the longest road in World 3 after Stonewatch Pass (Mistveil Gorge is 1,916), which keeps the plan's "longest road" idea while staying in the coverage band. Longest straight run 23% (Mistveil 19%, Stonewatch 24%).
- Tries that failed: spirals and big loops near 3,000 px scored 0.5 to 0.8 (too stingy); a plain three-leg serpentine scored 0.93 but had a 35% straight run.
- Stormspire Keep stays on Mistveil Gorge's road and gets Mistveil's picture so its picture and road match, until its own World batch.

## 2. New tower: Flak Cannon (S-144, prewritten)

From `plannedDefs.ts` (locked): cost 120, upgrades 85 and 125. Levels: damage 16.3 / 23.5 / 32.7, range 10.0, rate 0.9, splash 2.6. **Hits fliers only**; its splash hurts fliers only. Damage type physical.
- Specialty A **Storm Flak** (180): damage 38.4, range 10.5, rate 0.95, splash 3.4. **Locked until World 4** (reward rule, Dec 9). Its button shows "Opens in World 4".
- Specialty B **Seeker Flak** (180): damage 69.2, range 11.0, rate 0.8, single target.
- Card text (Claude): "Flak Cannon. Air only. Bursts of shrapnel blast flying creatures out of the sky." Seeker Flak: "One heavy shell that tracks a single flier." Storm Flak: "Bigger bursts over a wider sky. Opens in World 4."

## 3. New creatures (S-144, prewritten)

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size | Counter |
|---|---|---|---|---|---|---|
| Storm Hawk | 55 | 2.8 | flying, comes in tight flocks | 1 / 2 / 10 | 1.0 | Flak splash, Tesla chains |
| Ice Gargoyle | 260 | 1.1 | flying, armor 0.4 | 3 / 8 / 18 | 1.2 | Seeker Flak, Rail, Acid does not reach it |

The plan doc said armor 0.5 for the Gargoyle; the locked planned data says 0.4, and that wins. Intel cards: Storm Hawk "Fast fliers in big flocks. One burst can catch the whole flock." Ice Gargoyle "A slow stone flier with thick armor. Ground towers cannot touch it."

## 4. Waves (draft, `tools/power-plan/step6/waves_v2.json`)

Seven waves, wave health 1.12 to 2.55 like Mistveil Gorge. Fliers are 12% of creature health in Wave 1, 32% in Wave 2, then 38 to 61% (49% overall). The first draft had 32% fliers and the robot almost never built a Flak, so fliers were raised until it had a job.
- Wave 2 ends with **one Storm Hawk alone** (scout first).
- Wave 3: first flock of 6; ends with **one Ice Gargoyle alone**.
- Waves 4 to 6: flocks of 8 to 9, Gargoyles 2 to 4, with Wyverns, Shriekers, Avalanche Rams and a few Mist Stalkers (the Lens carries over).
- Wave 7 ends with the signature rush: **a flock of 10 Storm Hawks** after everything else.

## 5. Health (draft, on the sketched path)

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| Health | 0.235 | 0.41 | 0.27 | 0.275 |
| Random plans win (Mistveil now) | about 74% (74) | 37 (39) | 14 (11) | 7 (7) |
| Good plan win / Anchor | 100 / 96 | 95 / 79 | 75 / 48 | 85 / 38 |
| Best plan win / Anchor | 95 / 95 | 95 / 88 | 95 / 95 | 100 / 93 |

Set so the first-try measure sits at or just under Mistveil Gorge, which Mr. Scott played today and said feels good on Expert. These get set again on the traced path after S-143 syncs (S-145).

**Rule 3 (no tower carries the level), Hard at 0.266, 16 seeds:** control (no Archer) 87.5; without Flak 79 (gap 8.5, pass); without Rail 79 (gap 8.5, pass). **Expert at 0.275:** best plan wins 100% without Flak and 100% without Rail (pass). Flak is in 4 of the 8 best plans (both Expert plans) at 3 to 9% of damage: useful, not required.

**Watch:** Tesla does 42 to 63% of the damage here and in Mistveil Gorge. Without Tesla, Hard's typical plan drops to 55 and Expert's best plan to 85. Tesla is not one of rule 3's named checks (newest tower, Rail, Flamethrower), but if Mr. Scott's play shows Tesla-only wins, the answer is a stronger Flak, not a weaker Tesla.

## 6. Prompts (three AI Studio sittings, as the workflow plans)

1. **S-143 map** (ready now; art; Sync now). Also points Stormspire Keep at Mistveil's picture.
2. **S-144 game code** (next session, Sonnet prewrites): Flak Cannon with the air-only rule in the engine and the Lab, the reward lock for Storm Flak (a level's `lockedSpecs`, shown as "Opens in World 4", honored by the Lab on real levels too), Storm Hawk, Ice Gargoyle, sprites, intel cards in English and Spanish, Flak in W3-L5 and W3-L6, test plan line.
3. **S-145 waves and balance** (after S-143 syncs and Claude checks the trace): the waves above and health retuned on the traced road, plus the 16-seed rule 3 check.
4. **Battle orders in the game** (later prompt, see question 2).

Prewrite notes for S-144: W3-L6 copies W3-L5 (`...W3_LEVEL5`), so anything set on W3-L5 flows into Stormspire Keep unless W3-L6 pins it. S-143 pins W3-L6's map fields; S-145 must pin its waves and balance. The Lab's sim applies `lockedSpecs` only with Power Plan rules today; real levels need it too, or the Lab buys Storm Flak in World 3.

## 7. Mr. Scott's answers (Dec 9)

1. **Keep the hawk finale.** Wave 7 ends with the flock of 10 Storm Hawks.
2. **Build battle orders with The Silver Crown,** using the 48 orders written for this level (`docs/W3-ORDERS-AND-SEAL.md` section 1). They become prompt S-146 (Claude prewrites the order data and the pay rule so the game matches the Lab's S-124 rule: 3 order cards between waves in World 3; AI Studio makes the card a student sees). New clips for order words come from section 5 of that file. Test 73 problem 2 closes when S-146 is built.

## Questions asked (for the record)

1. Wave 7 ends with a flock of 10 Storm Hawks after everything else, the way Mistveil Gorge ends with a Stalker rush. Keep that finale, or mix the flock in earlier?
2. Battle orders (short commands students read between waves for bonus crystals) are written for this level and the boss level, and the Lab already counts them. Build them with The Silver Crown (one extra AI Studio sitting), or wait until after Stormspire Keep?

Decided without asking (reading and balance are Claude's call): map path and coverage, flier share, scout-first order, health targets, card wording.
