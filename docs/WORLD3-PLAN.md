# World 3 Plan: Levels 2 to 5 (The Silver Spires)

Written December 2, 2026 (Claude, Opus). Status: **approved by Mr. Scott (Dec 2)** as written, plus a flamethrower defender for the World 3 boss level. Reading content is Claude's call (DESIGN.md) and is final once the word lists pass `word_check.py`.

## What Mr. Scott asked for (Dec 2)

- A new map for World 3 Level 2, Stonewatch Pass. Today it reuses the Dawnbreak Terrace map, waves and creatures from Level 1, and he does not like the repeat.
- Two new creatures and one new defender in Stonewatch Pass.
- The old W3-L2 Expert numbers stay the Expert reference.
- A plan for World 3 Levels 3 to 5.

## Rules every level here follows

- One new defender and two new creatures per level (ARSENAL.md). Each new creature scouts alone in Wave 1 or 2, then comes in packs later. Every new creature has a counter the student already owns.
- One new game mechanic per level at most, so AI Studio changes one system at a time. Every mechanic goes into both the game (`CanvasBattleEngine.ts`) and the Balance Lab copy (`src/balance/sim.ts`, `bot.ts`), or the Lab numbers stop meaning anything.
- New map for every level. No reused maps from here on.
- Intel cards: World 3 is tap-a-word audio only, grade 4, 3 or 4 sentences, "because" and "but" sentences allowed.
- Waves follow the wave design rules in BALANCE-RESULTS.md: no fast packs early, weight in Waves 5 and 6, a rush of the level's signature creature to close.
- Balance targets for each level come from the ramp in the Lab (tries to win first, Anchor second). Claude tests every wave list on the robot over 8 rolls before writing its prompt.

## The Expert reference (kept)

The old Stonewatch Pass on Expert (Dawnbreak map and waves, balance 0.43) is the top of the Expert scale:

| Measure | Old W3-L2 Expert |
|---|---|
| Random plans win (8 rolls; seeds 101 and 202) | about 20% (22% and 19%) |
| Best plan wins | 100% |
| Anchor kept (Lab) | 78% |
| Mr. Scott's tries to a first win | 10 to 12 |

These numbers live in the Lab as fixed values (`EXPERT_CEILING` in `labTypes.ts`: 100% win, 78% Anchor), so they survive the new map. Every prompt that touches Stonewatch Pass says to leave them alone. The new Stonewatch Pass Expert must land in the same place: random plans win 19 to 25%, best plan wins at least 90%, Anchor 70 to 85%.

---

## World 3 Level 2: Stonewatch Pass

**Reading (unchanged):** new lock o_e, review locks a_e and i_e, 14 o_e words, 6 review words, 8 runes. Word list stays as approved Nov 28.

### New map: switchbacks down the pass

Dawnbreak Terrace is one S-curve. Stonewatch Pass becomes a mountain road that zigzags down the cliff:

1. The rift swirls inside a ruined watchtower gate at the **upper right**.
2. The road runs **left** along a cliff ledge, makes a tight **hairpin** on the left side,
3. runs back **right** across a wide grassy terrace, makes a second **hairpin** on the right,
4. then turns left and down through a **narrow gorge** between two tall carved stone watchtowers,
5. crosses a short **stone arch bridge** over a misty chasm,
6. and ends at the Rift Anchor at the **lower center**.

Why it plays differently: a tower placed inside a hairpin can reach two legs of the road, so placement matters more than on Level 1. The gorge walls cannot hold towers, so only trail defenders fit there. The bottom-left corner stays plain cliff and grass so the Rift Locks bar stays clear.

### New defender: Acid Sprayer

| | |
|---|---|
| Kind | Tower, ground creatures only |
| What it does | Short-range spray that splashes a few creatures. Low damage, but sprayed creatures are **corroded** for a few seconds: their armor is stripped (the same armor crack as Rail Shatter Coil) and they cannot heal. |
| Why now | Both new creatures need it or a costly answer. It is the first defender that helps other towers instead of just doing damage. |
| Starting numbers (Claude tunes on the robot) | Cost 115. Damage 6, range 5.0, rate 1.2, splash 1.6, corrode 2.5 s. Upgrades 80 and 120. |
| Specialty A: Caustic Cloud | A wide burst that corrodes a whole pack. |
| Specialty B: Melt Jet | One target, longer corrode (5 s), more damage. For the big armored ones. |

Engine note: the Studio game already has `armorShred` (Rail Shatter Coil, Gravity Singularity Well). Corrode reuses it and adds "stops healing".

### New creatures

| Creature | Trait | Starting numbers | What beats it |
|---|---|---|---|
| **Crag Troll** | Regen (new mechanic): heals 6% of its health each second unless it was hit by fire or acid in the last 2 seconds | Health 210, speed 1.0, Anchor 3, armor 0.15 | Acid Sprayer or Ember Cannon to stop the healing, then anything |
| **Granite Shellback** | Heavy armor 0.6, fire resist 0.4, shock resist 0.3, slow resist 0.3 | Health 240, speed 0.85, Anchor 3 | Acid Sprayer (halves the armor) or Rail Turret (ignores armor) |

Scouts: one Crag Troll alone in Wave 1, one Granite Shellback alone in Wave 2. Final wave closes with a Crag Troll rush (5 to 6, gap 1.0 to 1.2, delay about 20). Level 1 creatures stay in the mix but lighter: fewer Gale Wraiths and Cinder Imps.

Intel card drafts (grade 4, tap-a-word audio):

> **Crag Troll:** The Crag Troll heals itself very fast. If you only hit it a little, it will be fine again in a few seconds. Fire and acid stop the healing, so spray it or burn it first.

> **Granite Shellback:** This creature wears a thick stone shell. Arrows and fire barely scratch it, but acid melts the shell. A Rail Turret can also punch right through it.

### Build order for Stonewatch Pass (prompts)

| Prompt | Job | Sync |
|---|---|---|
| S-56 | New map art, road path and no-build areas. Waves and creatures unchanged for now. | Sync now (art) |
| S-57 | Acid Sprayer: game, Lab sim, Lab robot, sprite, defender card. Added to W3-L2 only. | Sync now (art) |
| S-58 | Crag Troll (Regen) and Granite Shellback: game, Lab sim, sprites, intel cards. Not placed in any wave yet. | Sync now (art) |
| S-59 | W3-L2 waves and the four balance numbers (Claude designs them on the robot after S-56 to S-58 are synced). | Batch sync |

S-56, S-57 and S-58 are written and ready. S-59 gets written after Claude runs the robot on the synced build.

---

## World 3 Level 3: Skyreach Bridge

**Reading (Claude's call):** new locks u_e and e_e. u_e words: cube, cute, mule, tube, tune, rude, rule, dune, fume, fuse, mute, use. e_e has only a few safe real words (these, theme, eve), so its lock leans on runes (teme, zede, bede, kete; checked before shipping). a_e, i_e, o_e words appear as review but get no lock. Rune share 0.30. Draft only: `word_check.py` and Leda clips come before the prompt.

**Map:** long rope-and-plank bridges between three stone spires above the clouds. The road crosses two bridges; bridges are trail-only (no towers), spire tops are open ground.

**New defender: Fire Foam Tower** (Mr. Scott's design, Nov 29). Sprays sticky foam on ground creatures. Foam slows by about 45% and keeps working for 2.5 seconds after the creature walks away (Frost Totem only slows inside its ring). Hits up to 3. Upgrades make foam last longer. Specialty A **Wildfire Foam**: foam catches fire, burns, and stops Regen. Specialty B **Mega Splatter**: one shot coats up to 12 creatures.

**New creatures:**
- **Rime Hound** (packs, fast 2.4, frostproof: Frost Totem and Freeze do not slow it). Mechanic: frostproof flag. Counter: Fire Foam, Golem block, Tesla chains.
- **Spire Wyvern** (flying, armor 0.3, health 150). Counter: Archer, Tesla, Rail. Foam and trail defenders cannot touch it, so the student has to mix.

Signature rush: Rime Hounds.

## World 3 Level 4: Mistveil Gorge

**Reading:** contrast pairs, short vowel versus silent e: hop/hope, cap/cape, kit/kite, cub/cube, not/note, tap/tape, rob/robe, cut/cute, rid/ride, mad/made. Locks a_e, i_e, o_e, u_e. The tap choice for a silent-e word is always its short partner, so hearing the rule is the whole job. Engine check before the prompt: short-vowel words in a level whose locks are all silent e must not jam the locks.

**Map:** a deep gorge full of drifting mist; the road winds along the bottom past a waterfall. Mist patches on the map are where camo creatures fade from view.

**New defender: Sentinel Lens** (detector tower). Light arrow damage, but every creature inside its ring can be seen and hit by all defenders. Specialty A **Beacon Lens** (bigger ring); Specialty B **Hunter Lens** (strong long-range shots at camo targets).

**New creatures:**
- **Mist Stalker** (camo, new mechanic: only targetable inside a Sentinel Lens ring; splash still hurts it). Health 120, speed 1.5. Scouts alone in Wave 2.
- **Avalanche Ram** (fast and armored: speed 1.9, armor 0.45, resists Gravity pulls and slows). Counter: Golem block plus Acid or Rail.

Signature rush: Mist Stalkers.

## World 3 Level 5: The Silver Crown

**Reading:** all five silent-e patterns mixed, plus soft c and g (ice, rice, face, race, page, cage, age, huge) and the l, r and s blends World 2 skipped: br, cr, dr, tr, pr, gl, pl, sl, sm, sn, sw (brave, crime, drive, trade, prize, globe, plate, slide, smile, snake, swipe). This also clears the open checklist item about skipped World 2 blends (ng, nk, tch and floss still need a home, likely World 4 review). Locks a_e, i_e, o_e, u_e. Rune share 0.33.

**Map:** the summit fortress, a crown of silver towers. The longest road in the world, with fliers coming over the walls.

**New defender: Flak Cannon.** Anti-air only. Big splash against fliers, cannot hit ground creatures.

**New creatures:**
- **Storm Hawk** (flying, fast 2.8, low health, flocks of 8 to 10). Counter: Flak, Tesla.
- **Ice Gargoyle** (flying, armor 0.5, health 260). Counter: Flak or Rail (Acid sprays the ground only). No new mechanic.

Signature rush: Storm Hawk flock. This is the last regular level of World 3.

## World 3 Boss level

**New defender: Flamethrower** (Mr. Scott, Dec 2). Short-range cone of fire that burns packs and stops Regen. The boss creature and its map get planned after Level 5 is built.

---

## Totals and art per level

Each level needs: 1 map (1400 x 782 JPG, under 300 KB), 1 defender sprite set, 2 creature sprites (1:1, white background, `flipX` checked), 2 or 3 intel cards, and about 30 to 40 new word clips in Leda's voice (Levels 3 to 5). Art is made by AI Studio or Mr. Scott in Gemini. Prompts that add art say Sync now.

By Level 5 the student owns 12 defenders. The Loadout already handles more than 6 (Nov 28 decision), so nothing new is needed there.

## Mr. Scott's answers (Dec 2)

1. Acid Sprayer for Stonewatch Pass: yes.
2. Fire Foam Tower in Level 3: yes.
3. Camo creatures and the Sentinel Lens in Level 4: yes.
4. Flamethrower ("flame guy") as the new defender in the World 3 boss level.
