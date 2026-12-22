# W7-L1 Vault Gate: level brief (stage 1)

Written December 22, 2026 (Claude, Opus). Studio cfc7afe, read only. All numbers come from the Balance Lab on a scratch copy with the planned tower and creatures added. The map here is a sketch; stage 1b repeats the health runs on Mr. Scott's painted map. Lab tools: `tools/power-plan/step9w7l1/` (README there).

Vault Gate opens World 7, The Sunken Vault. It is the first level where words carry endings: -s, -es, -ed and -ing.

## The World 7 gate (LEVEL-WORKFLOW rule 8)

| Gate item | Result |
|---|---|
| Power Plan numbers for World 7 | **Locked as planned** (Dec 9 plan, [docs/POWER-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/POWER-PLAN.md)). Kill cap 70 crystals a wave, reading pay 1.15 times World 6's, cards worth 6 and the Rift Seal 9, start 760 crystals at W7-L1. The planned Chrono Tower, Vault Guardian and Tomb Swarm numbers were tested in this brief and stay, with one new rule (the stone rule, section 6). Health is set per level by the workflow, as in Worlds 5 and 6. |
| Word plan | **Checked.** W7-L1 pool rewritten and checked, 0 flags (section 10). The made-up word share for World 7 is 0.15, the World 6 number. The later World 7 pools still carry their Dec 6 drafts; each is rewritten at its own brief. Two notes for later briefs: the boss pool lists traded and rights, which left W7-L1; a few later-level tiles need new splits. |
| Art list | **Started:** [docs/ART-LIST-W7.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md), with the World 7 look, the map style lock and the four W7-L1 pieces. |
| Reward specialties that open at W7-L1 | Drone Swarm (the only one still locked in the built levels), Cluster Missiles, Sweeping Orbit. The Chrono Tower has no reward path: both of its specialties open with it. |

## Where the level stands

| | |
|---|---|
| Level | W7-L1 Vault Gate, World 7: The Sunken Vault |
| Reading lesson | The endings -s, -es, -ed (three sounds) and -ing, with doubling (stop, stopped) and drop e (hope, hoping) |
| Map | **Painted and traced (section 1b).** Own map, sketch below. **One rift, and the road forks around a sunken floor and joins again.** The first fork in the game. |
| New tower | Chrono Tower (slows everything in its ring, ground and air) |
| New creatures | Vault Guardian (stone giant; arrows and Rail slugs do nothing), Tomb Swarm (packs of small fast bugs) |
| Waves | 7, creatures alternate west road and east road |
| Start | 760 crystals |
| Health | **Final (Mr. Scott's play, S-380): Expert 0.384 with 10% more creatures.** On the traced map (section 1b): Easy 0.20, Normal 0.30, Hard 0.36, Expert 0.32 (sketch draft 0.20, 0.30, 0.33, 0.32) |
| Level-only settings | None. The sketch's Shock Trap at 0.7 is dropped (section 1b) |

## 1. The map (sketch)

Picture: [docs/W7-L1-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L1-map-sketch.png) (grey = stone floor for towers, dark teal = sunken floor, dark grey = the gate wall, tan = road). Data: `tools/power-plan/step9w7l1/map.json`.

- **The vault gate** stands in the middle of the north wall. The rift glows inside it at (0.50, 0.07). Creatures walk out of the gate.
- **The fork** at (0.50, 0.26). The west road runs to (0.22, 0.26), south to (0.22, 0.60) and back east. The east road mirrors it at x 0.78. They **join** at (0.50, 0.60).
- **The one road** runs from the join south to (0.50, 0.72), east to (0.76, 0.72), south to (0.76, 0.86) and west to the **Rift Anchor** at (0.50, 0.86).
- **The sunken floor:** a flooded court between the two roads (0.27 to 0.73 wide, 0.35 to 0.51 high). No tower of any kind can stand on it. Message when tapped: "No tower can stand on the sunken floor". A second pool fills the corner under the Rift Locks bar.
- **Coverage score 0.99** (band 0.9 to 1.1). Roads 2,262 and 2,280 world px. The two roads share 44% of their length (the gate run and everything after the join). Longest straight 0.17 of the road. The strongest ground is around (0.64, 0.77), inside the last bend.
- **This level's map idea:** a tower by the west road cannot reach the east road, so one strong corner no longer covers everything before the join. A student has three honest choices: split the defense, guard the short run at the gate, or build after the join. The Chrono Tower's wide ring (9.0) is the tool that pays most at the gate and at the join, where every creature passes.
- **Each creature takes one road.** Groups alternate: first creature west, next east. Two scouts take one road alone so the student sees which road is which (Wave 1: a lone Vault Guardian west; Wave 2: a pack of six Tomb Swarm east).
- Tries: 40 sketches (`m1.json`, `m2.json`): fork at 0.20 to 0.30, court 0.18 to 0.26 from the edge, three tail shapes. Scores 0.94 to 1.14. The chosen one keeps the court wide enough to matter and the tail short.
- **For stage 2 to confirm:** the built game has run two roads only from two rifts. The Lab accepts two roads from one rift as is. Stage 2 checks the game's drawing of the road and the rift, and prewrites what is missing.

## 1b. Stage 1b: the traced map (Dec 22, Claude, Opus)

Mr. Scott painted the map and banked the three sprites (Studio 8f84675, art only: the map 1400 x 782, 201 KB; Chrono Tower, Vault Guardian and Tomb Swarm at 512 x 512, 33 to 58 KB). Lint and build pass. The sprites match their art requests: a bronze clock with gears and an hourglass and no numbers on its face, a mossy stone giant with purple eyes and a bronze collar, and a dark bronze beetle with a purple line down its shell.

- **The painting follows the sketch; no redo.** Every corner of both roads is within 0.01 of its sketched place.
- **One difference, the gate wall.** The sketch took it down to 0.09 of the height; the painting takes it to 0.20, with the purple swirl at 0.13. The road starts lower, so both roads are about 12% shorter (2,285 and 2,283 world px), and no tower fits between the wall and the first run of road. A student guards the gate from the strip north of the water.
- **No tower:** the water in the court and the corner pool ("No tower can stand on the sunken floor"), the wall, the gate, the lighthouse and its crates, the torches, fallen blocks and chains. **The puddles are cut too (Claude's call):** one rule for a student, water is never tower ground. The flat slab tops round the pools are floor.
- **738 tower spots, all on dry floor** (picture: [docs/W7-L1-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L1-map-traced.jpg)). The Lab's own placement rule gives the same 738. Rift (0.50, 0.13), Rift Anchor (0.50, 0.86) at the lighthouse, Warden (0.42, 0.90). Worst turn 44 degrees in 20 px (limit 180).
- **Coverage score 1.11** (sketch 0.99; target 0.9 to 1.1), a hair over, from the shorter road. The strongest ground is around (0.63, 0.78), inside the last bend, as sketched.

**Health on the real map: Easy 0.20, Normal 0.30, Hard 0.36, Expert 0.32** (sketch 0.20, 0.30, 0.33, 0.32). Raw results: `tools/power-plan/step9w7l1/results/traced/`.

| | Easy 0.20 | Normal 0.30 | Hard 0.36 | Expert 0.32 |
|---|---|---|---|---|
| Plan A (`smart/A_traced.json`, two Chronos) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | **8 / 8, Anchor 19.5; fresh seeds 8 / 8, 20** (0.34 and 0.36: 8 / 8 on both sets) |
| Plan with no Chrono (`smart/N_nochrono_traced.json`) | | | | 8 / 8, Anchor 13.6 |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 20; fresh 8 / 8 | 0 / 8 (0.28: 1 / 8), lost in the last wave | | |
| Robot: winning plans | 88% | 70% (0.34: 65) | 45% (0.38 not run on the final rules) | 30% (0.34: 22, 0.36: 18) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

### The Chrono Tower was too strong, and changed

- **A wall of Chronos held Expert alone.** The brief's walls bought their traps first and died in Wave 1 or 2, so they never tested much. Bought the smart way, shooters first, four Chronos with the road traps won Expert 9 of 10 at 0.36, and three won 10 of 10 after a short search of tower spots. Time Lock won as well as Decay Field, so the slow is the cause. Cutting Decay Field from 30 to 20 damage did not fix it (10 of 10 with better spots).
- **Fix 1: at most 2 Chrono Towers on the field**, the limit the Sonic Cannon, Poison Fog and Shock Trap have. Two Chronos with every road trap lose 10 of 10, also after about 200 to 300 more search tries from each start.
- **Fix 2: the slow is 50%** (planned 55), Time Lock 55% (60), Decay Field 45% (50). At the planned slow, plans without the Chrono on Hard won 19 to 20 points less often (limit 15, four seeds). "Half speed" is also easy to say to a student. Cost, reach and damage stay as planned.
- The limit is still needed with the gentler slow: four Chronos would win 10 of 10.

### Checks on the final rules

- **Rule 3 on Hard 0.36:** control 44% (four seeds). Without the Chrono 32 (**12 under, limit 15**; four seeds). Two seeds each: Fog 39, Rocket 42, Tesla 42, Prism 43, Missile 44, Ember 46, Laser 46, Flamethrower 47. **Passes.**
- **Ground-hold check at full trap power** (Expert 0.32): 13 walls, each loses 10 of 10; biggest trap share 27% (Fog, limit 35); plan A 8 of 8, top tower the Chrono at 36% (limit 60). **Passes. The sketch's Shock Trap 0.7 setting is dropped:** on the sketch one Poison Fog had no legal spot, which made the Shock Trap's share look too big.
- **Test Plans** (`tp.out`; `tp_nocamo_normal.out` with the Cloud Rays in sight; Expert at 0.32 in `tp_expert_032.out`): every fixed plan wins Easy except Build only (5 of 8); random plans win 33 of 40 on Easy and 5 of 40 on Normal. On Normal only Intel cards wins (8 of 8), with One of each 2 of 8. No fixed plan wins Expert.
- **Kill box still loses Normal, and health is not the reason.** The brief said to lower Normal if it did. It also loses 0 of 8 at 0.26, and so do most of the others (a try before the slow changed). With the hidden Cloud Rays in sight at 0.30, Gravity cluster, Last stand and Intel cards win 8 of 8, One of each 7 of 8, and Kill box 1 of 8. The fixed plans own no Sentinel Lens for the rays, and they do not know the stone rule or the Chrono. **Claude's call: Normal stays at 0.30**, where the robot is in band. **Stage 2 gives the plans a Lens and the Chrono and runs them again; if Kill box still loses, Normal goes to 0.26 or 0.28 before the level ships.** Normal is the difficulty to watch in Mr. Scott's play.
- **Expert next steps** if he finds it easy: 0.34, then 0.36 (plan A wins both).
- Alarms: "required tower: Chrono Tower on Hard" (rule 3 says 12 under) and unused towers in the fixed plans. The two "no Intel entry" warnings go away at stage 2.

**For stage 2:** (1) The game treats the second road as a second rift: it draws the swirl twice at the gate and plays a "new rift" burst with a screen shake when the east road opens. Both must be off on this level. (2) The painting already has a swirl in the gate, so check how the drawn rift sits on it. (3) `chrono: 2` goes into `DEFENDER_FIELD_LIMITS`, which the game, the Lab and the Test Plans all read. (4) A Lens hint for the rays belongs in the Intel or an order early in the level.

**Next:** stage 2 (the Words and World batches) on this map. Nothing was built or played this session. Not tested: audio, the real mic, a Chromebook.

## 2. Openings

- Start 760 crystals buys about five towers before Wave 1 (the plan's number; kept).
- Wave 1 is fliers, bots and one stone giant, so a first buy of only Archers and Rails fails fast and the Wave 1 scout shows why. The Intel card and battle orders 3 and 4 say it before the battle.

## 3. The Chrono Tower

**Changed at stage 1b: at most 2 on the field, and a slow of 50% (Time Lock 55%, Decay Field 45%). Costs, reach and damage stay.** The table shows the plan's numbers; its "slow" is how much speed is taken away.

Planned numbers:

| | Cost | Ring | Slow | Damage a second | Special |
|---|---|---|---|---|---|
| Level 1 | 150 | 9.0 | 55% speed | 6 | Slows ground and air |
| Level 2 | +100 | 9.0 | 55% | 8.6 | |
| Level 3 | +150 | 9.0 | 55% | 12 | |
| Time Lock | 215 | 9.5 | 60% | 12 | Every 5 s each creature in the ring is frozen for 1.6 s |
| Decay Field | 215 | 9.5 | 50% | 30 | A ring that hurts everything in it |

- In code it behaves like the Frost tower (a ring that slows) with physical damage, and it slows fliers.
- **What the Lab says:** the robot puts a Chrono in every best plan. In plan A the two Chronos do 34% of the damage (limit for one tower type in the ground-hold check: 60%). Rule 3 on Hard: plans without the Chrono win 30% against 42% with it, 12 under (limit 15). It passes and is the strongest tower on the level, which fits a new tower in its first level. **Watch item for stage 1b:** if the traced map pushes it past 15, Decay Field's damage comes down from 30 first.
- Card name for students: "the clock". The ring is drawn by code: a slow turning clock hand and a faint ring; the Time Lock freeze shows as a still, pale tint on the creature. No flash. Calm motion: no turning, a plain ring.

## 4. The creatures

| | Health | Speed | Anchor damage | Notes |
|---|---|---|---|---|
| **Vault Guardian** | 620 | 0.9 (slow) | 4 | Drawn 1.2 times normal. Armor 0.3. Arrows do nothing (the Obsidian Knight rule; the Harpoon still hurts). **A Rail slug does nothing** (new, section 6). Light, fire, zaps and blasts all work. Card name: "the stone giant". |
| **Tomb Swarm** | 80 | 2.2 (fast) | 1 | Comes in packs of 15 to 29. Card name: "the swarm". |

- Carried over from World 6: Hover Bot, Jet Trooper, Hornet Drone, Cloud Ray, Storm Mech, Riot Mech. The planned waves used Airships and Escort Gunships; they are out so the level has six old faces and two new ones.
- The Lab's leak list on Expert is mostly Jet Troopers and Hover Bots. The swarm almost never leaks against any plan with a blast or a slow in it; its job is to punish a plan of single-target shooters and to feed the Chrono lesson.

## 5. The waves (draft)

`tools/power-plan/step9w7l1/waves_draft.json`. Total health as the plan (92,548 at health 1). Fliers 32%, stone giants 28%, swarm 20%, mechs and bots 20%. Easy runs the same waves at 0.6 of the counts.

| Wave | Creatures |
|---|---|
| 1 | 7 Hover Bots, 6 Jet Troopers, then 1 Vault Guardian alone on the west road |
| 2 | 3 Storm Mechs, 6 Hornet Drones, 2 Vault Guardians, then 6 Tomb Swarm alone on the east road |
| 3 | 15 Tomb Swarm, 2 Vault Guardians, 4 Cloud Rays, 2 Riot Mechs |
| 4 | 3 Vault Guardians, 8 Jet Troopers, 18 Tomb Swarm, 3 Storm Mechs |
| 5 | 7 Hornet Drones, 22 Tomb Swarm, 3 Vault Guardians, 3 Riot Mechs |
| 6 | 7 Cloud Rays, 4 Vault Guardians, 24 Tomb Swarm, 3 Storm Mechs, 8 Jet Troopers |
| 7 | 29 Tomb Swarm, 6 Vault Guardians, 8 Hornet Drones, 3 Riot Mechs, 6 Cloud Rays, 7 Jet Troopers |

## 6. Rules that are new

1. **The fork.** One rift, two roads, creatures alternate. No new student rule to learn beyond what they see.
2. **The stone rule (`railProof`).** A Rail slug does nothing to a Vault Guardian, the same way arrows do nothing. Reason: the plan gave the Guardian "Pierce does nothing" ([docs/ARSENAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ARSENAL.md)); arrows alone left the Rail Turret as the easy answer to every heavy creature since World 3. With the rule, the level asks for light, fire, zaps or blasts. The Intel card says it in one sentence. Prewritten for game and Lab at stage 2 (the Lab line is in `patch_stone.py`).
3. **The sunken floor.** A no-build shape with its own message, as open sky in World 6.
4. **(Dropped at stage 1b; the traced map passes at full power.)** **Shock Trap at 0.7 on this level** (`trapPower`, the S-284 setting). After the join every creature walks one road, so two Shock Traps there did 40 to 42% of a wall's damage (limit 35%). At 0.7 the largest share is 34%.

## 7. Health

Robot sweeps, 2 seeds, on the sketch (`results/c1`, `c2`, `c3`). "Winning plans" is the share of the robot's plans that win.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.20** | **0.30** | **0.33** | **0.32** |
| Robot: winning plans | 90% (0.16: 93, 0.24: 86) | 67% (0.33: 61, 0.36: 58) | 42% (0.30: 48, 0.36: 36) | 24 to 27% (0.28: 36, 0.34: 19) |
| Target | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Smart plan A | | 8 / 8, Anchor 20 (at 0.33) | 8 / 8, Anchor 20 | **8 / 8, Anchor 19.5** (95% reader; fresh seeds 8 / 8, 19.5) |
| Careless plan B | 8 / 8, Anchor 20 | 0 / 8 at 0.33, lost in Wave 7 | 0 / 8, lost in Wave 2 | |

- **Expert 0.32.** Plan A wins 8 of 8 from 0.30 to 0.38 and still 8 of 8 at 0.42 with half the Anchor; it loses at 0.46. The robot is in band at 0.32. **0.34 and 0.36 are the tested next steps** if Mr. Scott finds Expert easy (plan A 8 of 8, Anchor 19).
- **Normal 0.30** (the sweep's first pick was 0.33). At 0.33 the robot read 61%, the careless plan lost every run in the last wave, and most Test Plans lost (section 8). 0.30 is the kind end of the band. Stage 1b runs plan B at 0.30 and 0.28 on the real map.
- **Easy 0.20, Hard 0.33:** in band.

## 8. Rule 3, the ground-hold check and the Test Plans

**Rule 3** (Hard 0.33, 2 seeds, `results/r3/`): control 42%. Without the Chrono 30 (12 under), Missile 37, Prism 40, Ember 43, Rocket 43, Fog 44, Tesla 45, Laser 46, Flamethrower 47. No tower is more than 15 under. The best plan wins without each of them.

**Ground-hold check** (`results/gh/gh1.txt`, `gh2.txt`): eight hand walls (two Shock Traps, two Fogs and two Spike Pits on the one road after the join, with four Prisms, Teslas, Flamethrowers or Chronos, each with and without a Lens) all lose 10 of 10. Trap share failed at full power (Shock Trap 40 and 42% in the Prism and Tesla walls) and **passes at Shock Trap 0.7** (34% at most). Plan A 8 of 8 with its top tower at 34%.

**Test Plans** (`results/tp1.txt` at Normal 0.33, `tp_n28.txt` at Normal 0.28):
- Every named plan wins Easy except Ground heavy (3 of 8), Counter plan (5 of 8) and Build only (5 of 8).
- Normal: Intel cards wins 6 of 8 at 0.33 and 8 of 8 at 0.28; One of each 2 of 8 and 8 of 8. Kill box, Golem trap, Frost ambush, Gravity cluster and Rail sniper lose Normal at both. **Open item for stage 1b and stage 2:** these plans were written for one road and do not know the Chrono, the fork or the stone rule (a Rail sniper and a Golem trap should lose here). After the World batch adds the Chrono to their lists and the map is traced, they run again. If Kill box still loses Normal, Normal health comes down before the level ships.
- Alarms: "required tower: Chrono Tower on Hard" (the usual new-tower alarm; rule 3 says 12 under), unused Golem, Rail, Flak, Harpoon, Laser, Orbital. The Golem and Rail are expected (the stone rule, the fork). The others are noise from few winning fixed plans on Hard.

## 9. The two smart plans

- **Plan A** (`smart/A_draft.json`, the robot's best Expert plan, seed 404): before Wave 1 a Prism, a Laser, a Missile tower and two Chronos (one becomes a Decay Field); a Lens before Wave 3; then a Fog, a second Prism, a Cryo and two Rockets by Wave 7. Damage: Chrono 34%, Prism 27%, Laser 17%, Missile 11%. Three other robot plans win 7 or 8 of 8 at 0.32.
- **Plan B** (`smart/B_draft.json`, careless): two Teslas, an Ember Cannon, a Flamethrower and a Missile tower by the gate, a second Missile and a Laser after the join, a Golem by the Anchor, a Prism far out on the west side, an Archer, a Rail and more Flamethrowers late; few upgrades, no Lens, no Chrono. Wins Easy with a full Anchor. Reaches Wave 7 on Normal 0.33 and loses to Cloud Rays. Loses Hard in Wave 2. Four earlier tries that leaned on Archers and Rails lost Normal in Wave 2, which is the stone rule working. Plan B is a little under the standard (about half of Normal); the 0.30 Normal health and stage 1b cover it.
- Mr. Scott's own winning plan becomes the saved best plan after stage 8, as always.

## 10. Reading design (Claude's call; recorded in [docs/DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 32)

**Locks:** -s and -es, -ed, -ing. Doubling and drop e are taught on rule cards and have no lock of their own; they show up inside the -ed and -ing locks.

**The pool** (`docs/word-plan.json`, written by `tools/power-plan/step9w7l1/mkpool.py`; `wordcheck_w7l1.py` 0 flags). 64 real words and 12 made-up words (share 0.15).

- **-s and -es (20):** days things games hands points plans rules songs steps stones locks boxes classes wishes churches matches branches taxes torches flashes
- **-ed (22):** says /id/: started wanted landed voted blasted printed melted. Says /t/: helped jumped stopped dropped hoped marched fixed locked attacked. Says /d/: played turned named planned saved opened
- **-ing (22):** making taking using writing getting sitting running stopping hoping playing sleeping thinking standing saving driving voting planning landing marching attacking jumping blasting
- **Made-up words (12, tap only):** jomps zunds plishes flotches vumped jeshed chibbed frinted shogging thopping flimping plending. Changed Dec 22 (S-378, the voice could not say them): zumps clugs spoited blapping zocking replace jomps zunds frinted thopping plending
- Every base word uses only patterns from Worlds 1 to 6. Pairs that carry the lesson are in on purpose: hoped and hoping against stopped and stopping, planned and planning, saved and saving.
- Changed from the Dec 6 draft: rights, facts, asked, traded, raised, trading and spending left (hard final clusters for Spanish speakers, or a base not yet taught); eleven words that fit the level's story came in (stones, locks, torches, attacked, opened and others). The made-up words were rewritten so that no base is a real or unsafe word.

**How a word looks and sounds in World 7:**
1. **Tiles are word parts:** base, then ending (jump | ing). Tapping the base tile plays the base word, tapping the ending plays the ending's sound in that word (/t/, /d/ or /id/ for -ed). A doubled letter sits with the base (stopp | ed) and a dropped e is just gone (hop | ing); the rule card explains both. Tapping the base tile of hoping plays hope.
2. **Made-up words** are a made-up closed base plus a real ending. Tap only, as in World 6. The three choices for an -ed word can be its three sounds, so the student has to pick /t/, /d/ or /id/.
3. **Tap choices for real words:** one choice with the wrong -ed sound or the ending left off, one choice with another ending. Contrasts like hoping and hopping are allowed and wanted.
4. **The mic:** the whole word is checked as before. **New:** when the mic hears only the base (jump for jumped), the game shows the existing two-choice Sound check (the word against its base) in place of a plain miss. Final -ed and -s are quiet sounds, many dialects drop them, and Spanish has no final consonant clusters like /mpt/; a dropped ending is often speech, not reading. The Sound check lets the student show they read the ending. No timer, and tap mode is always there.
5. **Spanish supports** carry on. The ending cards get a one-line Spanish note at stage 2 (for example that -ed marks the past, as -ó and -aba do).

**Rule cards (draft text, checked at stage 2):**
- **-s and -es:** "Add -s for more than one, or for what he or she does: plan, plans. If the base ends in s, x, z, ch or sh, add -es. It adds a beat: box, boxes."
- **-ed:** "The ending -ed means it has happened. It has three sounds. After t or d it says /id/ and adds a beat: landed. After a quiet sound like p, k, s, ch, sh or x it says /t/: jumped. After the rest it says /d/: played."
- **-ing:** "The ending -ing means it is going on now. It adds a beat: jumping."
- **Doubling:** "One beat, one short vowel, one last letter: double that letter, then add -ed or -ing. Stop, stopped, stopping. The twin letters keep the vowel short."
- **Drop e:** "If the base ends in a silent e, drop the e, then add -ed or -ing. Hope, hoped, hoping. One p: the o stays long."

**Cards a student reads** ([docs/W7-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L1-ORDERS.md); `check_passages.py` 0 flags, 224 distinct words; order tool `tools/battle-orders/w7l1_orders.py`, 48 orders ok):
- 48 battle orders, 5 a battle. They now use plurals and past and -ing verbs, the level's own lesson.
- **Scout reports: cause and effect.** World 7 reports are 3 to 4 sentences and ask one of four kinds of question: why, what will happen, which one, so what. No two in a row are the same kind; the three reports a student sees ask three kinds. Hide for bonus works as in World 6. Six drafts are in the orders file.
- Intel and tower cards (no audio in World 7 by the approved fade; the teacher read-aloud setting still works):
  - Vault Guardian: "A giant made of stone. It is slow and strong. A shot from a bow or a rail just bounces off it. Use light, flames or a zap."
  - Tomb Swarm: "A swarm of little, fast bugs from the vault. Each bug is weak, but lots of them come at once. Slow them down, then blast them."
  - Chrono Tower: "It slows time inside the ring. Beasts on the road and in the air all slow down. It does little harm, so set cannons next to it."
  - Time Lock: "It stops time. Each beast in the ring is frozen for a moment." Decay Field: "Time speeds up for the beasts in the ring. They rust and crack."
- `check_passages.py` learned endings for World 7 and later (a word passes when its base passes and its ending is taught). Older levels read as before.
- **Clips:** 35 card words outside the pool have no clip yet, plus the pool words, the made-up words and any base word not recorded in Worlds 1 to 6. Stage 2 counts exactly and writes the audio prompt.

## 11. Art

[docs/ART-LIST-W7.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md): W7-L1-A the map (first, then sync so Claude can trace it), W7-L1-B Chrono Tower, W7-L1-C Vault Guardian, W7-L1-D Tomb Swarm. Effects are drawn by code.

## 12. Stage 2: the prewritten code and the prompts (Dec 22, Claude, Opus)

Nine prompts are ready at the top of [docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Five are prewritten and tested on a scratch copy of Studio 8f84675 (studio-code S-368, S-369, S-373, S-374, S-375).

- **Words batch:** S-368 (ending tiles, five rule cards, the ending Sound check), S-369 (the level, words, locks, 48 orders), S-370 (77 clips and 5 rule lines), S-371 (87 tap choices), S-372 (36 card words).
- **World batch:** S-373 (tower and creatures), S-374 (map, waves, health), S-375 (scout reports), S-376 (looks, by AI Studio).

**What changed from the plan above**
- **Words:** 12 of the 64 real words are now middle school words (DESIGN section 33).
- **Stone rule:** plain blasts do only 28% to a Vault Guardian. Its card says to use light, flames or a zap.
- **Scout reports:** Waves 2, 3, 5 and 7 were rewritten so they are true on Easy, which sends fewer creatures. Wave 7 now asks why the jets pass the giants.
- **No Rift Seal** in this level. The passage belongs to the World 7 boss.
- **The Chrono ring** never makes a creature blink. Its plain clock face gets its finished look in S-376.

**Checks (scratch copy)**
- Words play 15 of 15 and world play 29 of 29, at 1366 x 768 and 1093 x 614, console clean. Unit tests pass. The mic replay changed 0 of 1,551 saved lines.
- The Lab on the built level equals stage 1b: plan A 8 of 8 on every difficulty (Expert Anchor 19.5), no-Chrono plan 8 of 8 on Expert. All 13 ground-hold walls lose 10 of 10. The rule 3 result is from stage 1b, on the same rules; it was not run again.
- Test Plans on Normal 0.30, now with a Lens and a Chrono Tower: Kill box wins 8 of 8, so the open item is closed and Normal stays 0.30. One of each wins 2 of 8, Random 6 of 40, the others 0 of 8. On Easy every fixed plan wins 8 of 8 except Build only (5 of 8). On Hard and Expert every fixed plan loses, as in stage 1b (Expert).
- Older levels: golden plans for Overlord Spire, Storm Gantry, Cloud Deck and Titan Forge 0 moved; Overlord Spire and Storm Gantry browser plays pass.
- Not tested: a real mic, the recorded clips, a Chromebook.

## 13. Questions for Mr. Scott

**Mr. Scott answered, Dec 22: yes to all.** The fork stays on this map. Arrows and Rail shots both bounce off the stone giant. Creatures walk out of the vault gate. The Chrono ring: "just make it look cool" (Claude's design at stage 2: the clock hand and ring, with no flash and a plain ring in calm motion).

1. **The fork.** One gate, and the road splits around a flooded floor and joins again; creatures take turns going west and east. Good for the first World 7 map, or would you keep one plain road here and save the fork for a later level?
2. **The stone giant.** Arrows and Rail shots both bounce off it, so students need light, fire, zaps or blasts. Is that fair for the first level of the world, or should the Rail still hurt it?
3. **Creatures walk out of the vault gate** (the purple rift glows inside the doorway). Fine, or do you want the usual open rift swirl on the floor?
4. **The Chrono ring:** a slow turning clock hand and a faint ring, creatures inside move slower, no flash. Anything you want it to look like?
