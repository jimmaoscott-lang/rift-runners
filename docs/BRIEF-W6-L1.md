# Level brief: W6-L1 Skyport Docks (World 6, level 1)

Written December 17, 2026 (Claude, Opus). Stage 1 of [docs/LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md), the first level of World 6 and the first level with two-syllable words. Studio checked at b6c337d (S-282 in). Tools and raw results: `tools/power-plan/step9w6l1/` (README there). Map picture: [docs/W6-L1-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L1-map-sketch.png). Orders, scout reports and Intel text: [docs/W6-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L1-ORDERS.md). Art: [docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md).

## Where the level stands

| Part | State |
|---|---|
| World gate | Power Plan numbers locked (yes, Dec 9). World 6 word plan: W6-L1 pool rewritten today at the new made-up word share (0.15) and checked, 0 flags. World 6 art list started today (Level 1). |
| Words, runes, clips | Pool in `docs/word-plan.json` (W6-L1): 64 real words (29 compound, 35 VC/CV), 12 runes (all tap only), 8 Spanish swap sets, 0 flags in both checkers. Locks: compound words, VC/CV. |
| Map | **Painted and traced (Dec 18, section 1b).** Studio c21d8d8. Road, docks, sky, bridges and tower ground traced; health reset on the traced map (Easy 0.12, Normal 0.20, Hard 0.24, Expert 0.22). |
| Tower and creatures | Drone Bay, Sky Glider, Hover Bot at their planned numbers, with one call: drones zap (section 3). |
| Waves and balance | Re-run at stage 2 with the new Shock Trap: health unchanged, full trap power, new plan A (see "Stage 2"). |
| Reading text | 48 orders, 6 scout reports with a sequence question, Intel and tower card text: 0 flags. 3 new clip words outside the pool (bot, crash, blow). |
| The big new code | **Syllable tiles: prewritten and tested (S-287, Dec 18).** Clips in S-288 and S-289. |
| World batch | **Prewritten and tested (S-290 to S-292, Dec 18);** S-293 (clips) and S-294 (looks) are AI Studio's. See "World batch" at the end. |

## 1. Map: floating docks in open sky

Skyport Zero is a city above the clouds. Four docks float in open sky. Rift A opens on the west dock, rift B on the east dock. Each road runs along its dock, then crosses open sky on a long plank bridge to the hub in the middle, where the two roads join. One road crosses a short bridge south to the south dock and zigzags along its edges to the Rift Anchor (the skyport's signal tower).

- Road A (fractions of width and height): rift (0.03, 0.10), (0.15, 0.10), (0.15, 0.36), bridge to (0.41, 0.50), hub (0.50, 0.50).
- Road B: rift (0.97, 0.20), (0.85, 0.20), (0.85, 0.46), bridge to (0.59, 0.50), hub (0.50, 0.50).
- The one road: (0.50, 0.50), short bridge to (0.50, 0.79), (0.64, 0.79), (0.64, 0.87), (0.36, 0.87), (0.36, 0.92), Anchor (0.50, 0.92).
- **Open sky is no-build for every tower** (no tower of any kind). **The three bridges are bridges** (no trail defender: Golem, Spike Pit, Gravity Snare, Fog, Shock Trap), the Cinder Gate rule.
- **Coverage score 1.05** (target 0.9 to 1.1). Roads 2,124 and 2,112 px; 52% of each is the shared road after the hub. Longest straight run 20%. 256 legal spots on the sketch grid (about a fifth of a World 5 map): towers fit only on the docks.
- **One strong area:** the north edge of the south dock, around (0.46, 0.80), where a tower reaches the short bridge and the zigzag.
- **This level's map idea:** the middle of each long bridge is out of reach of a short-range tower on any dock. Long-range towers (the Drone Bay reaches 14, most towers 8 to 11) can still hit creatures out over the sky. The map teaches the Drone Bay's job without making it a must-have.
- Tries: 16 sketches (`m1.json`): hub size 0.10 or 0.13, sky gaps 0.10 or 0.16 wide, one or two zigzags, west dock high or low. Wide sky with one zigzag scored 0.76 to 0.89; two zigzags brought it back into the band. The chosen one has the wide sky (so the bridges matter) and two zigzags.

## 1b. Stage 1b: the traced map (Dec 18, Claude, Opus)

**The painting follows the sketch.** Mr. Scott synced it on Studio c21d8d8; the three sprites came in 006d90b. Every road corner sits within 0.01 of the sketch (road A corners at x 0.150, y 0.097 and 0.364; road B at x 0.850, y 0.199 and 0.463; the zigzag at x 0.640 and 0.361, y 0.790, 0.870 and 0.921). **No redo needed.** Three things the sketch did not have:
- **The Anchor is a lighthouse** standing where the short bridge lands. The road from the bridge runs past its lamp, and the middle run of the zigzag passes behind it, so creatures walk across the lighthouse twice before they reach its door. That is how it is painted; it reads as the road going around the tower. Mr. Scott judges the look when he plays.
- **Rope bridges** with posts, as asked. The west bridge's first posts stand on the west dock, so the bridge rule starts there.
- **Crates, coiled rope and lanterns** on every dock. The crate stacks are no-build; the small lanterns and posts are not.

**What was traced** (`tools/placement/w6l1/`, README there):
- **Roads:** two roads from their rifts, measured as centre lines of the pale planks with brightness profiles and checked on 2x zoomed copies. Road A 2,267 world px and road B 2,240 (sketch 2,124 and 2,112). They share the road from the hub on. Worst turn 147 degrees in 20 px (limit 180).
- **Rifts** (0.0286, 0.0972) and (0.9679, 0.1995). **Anchor** (0.4964, 0.9233) at the lighthouse door. **Warden** (0.58, 0.93), beside the lighthouse below the zigzag, on deck no tower can use. The sketch's spot (0.42, 0.80) would have covered the strong area.
- **No-build shapes** (game and Lab): **open sky**, labelled with the World 6 message "No tower can stand in open sky" (the game shows a no-build shape's label when a tower is refused), and the lighthouse.
- **Bridges** (no trail defender): the west and east rope bridges post to post, and the short south bridge.
- **Tower ground** (`tools/placement/areas.json` `w6-l1`, rows in `tools/placement/w6l1/buildGround_w6l1.ts`): the four dock tops, minus the crate stacks, coiled rope and the lighthouse. **131 legal spots** on a 20 px grid (the sketch's count was 256 by a looser rule: it had no ground map, no crates and square docks). Picture: [docs/W6-L1-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L1-map-traced.jpg). Most of the south dock is road: only about 7 spots fit there, at the strong area between the crates and the lighthouse. The hub has two rows, one each side of its road; each side dock has a block inside its road's bend.
- The painted-road colour test is off for this map (the plank road and plank deck are too close in colour). The game's own rule keeps every point of a tower base 26 px from the road's centre line, which covers the painted road.
- **Sprites:** Drone Bay (barrel base, purple gem, brass launch deck with an open hatch, two four-rotor drones with blue sparks), Sky Glider (gray manta-winged glider, purple eyes), Hover Bot (riveted steel ball, purple eye, folded legs, blue shell and glow beneath). 512 x 512, white background, 35, 28 and 47 KB. All match the art list. **For stage 2:** the Drone Bay picture has its two drones painted on. The code-drawn drones that fly out should start from the two painted ones (or the World prompt hides the painted ones while the code drones are out), so a student never sees four.

**Health on the traced map** (`tools/power-plan/step9w6l1/waves_traced.json`, same waves as `waves_draft2.json`):

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Health** | **0.12** (same) | **0.20** (was 0.19) | **0.24** (same) | **0.22** (same) |
| Robot: winning plans | 85% (0.10: 86, 0.14: 83) | 71% (0.19: 72, 0.21: 69) | 45% (0.26: 41) | 26% (0.23: 22, 0.24: 18) |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |
| Smart plan A (`smart/A_fix2.json`) | | 8 / 8, Anchor 20 (at 0.19) | 8 / 8, Anchor 18.5 (0.26: 16.8) | **8 / 8, Anchor 17.1** (95% reader; fresh seeds 8 / 8, 19.5); 0.23: 8 / 8, 15.4; 0.24: 7 / 8 |
| Careless plan B (`smart/B_traced.json`) | 8 / 8, Anchor 20 | **4 / 8, Anchor 2.4** (0.19: 6 / 8, 7.6; 0.21: 3 / 8) | 0 / 8 | |

- **Normal 0.20 (was 0.19):** on the traced map the careless plan won 6 of 8 at 0.19 with a third of the Anchor left. At 0.20 it wins half with little Anchor left, the W5-L1 standard, and the robot sits at 71% (one point over its band, inside the noise of 2 seeds; 0.21 drops the careless plan to 3 of 8).
- **Easy 0.12 stays:** the robot reads 83 to 86% from 0.10 to 0.14, so health is not the lever on Easy; its losses are random plans that leave a dock bare. The careless plan wins 8 of 8.
- **Hard 0.24 and Expert 0.22 stay:** both in band. Plan A wins Expert 8 of 8 on both seed sets with a 95% reader. **0.23 is the tested next step** if Mr. Scott finds Expert easy in his play (plan A still 8 of 8, Anchor 15.4).
- **Plan A** needed 14 of its 17 buys moved to legal ground (`FIX=1 FIXR=0.3`): the docks are smaller than the sketch's. Its shape holds: Prism and Shock Trap at the south dock, Teslas, Ember Cannon, Drone Bays and Plasma at the hub, the Lens and a Flamethrower on the south side of the hub, one Flamethrower on the east dock. Damage: Tesla 41%, Drone Bay 15%, Plasma 9%, Prism 9%.
- **Plan B** moved to legal ground too. It loses Hard by Wave 3 or 4 (Rock Chargers, Ember Hounds and Sky Gliders through).

**Rule 3 on Hard 0.24** (2 Lab seeds, `results/traced/r3.txt`): control 45. Without the Plasma 38, Prism 38, Golem 39, Tesla 42, Shock Trap 43, Drone Bay 46, Flamethrower 52. No tower more than 7 under (limit 15).

**Test Plans** (`results/traced/tp.out`, at the new health):
- **Golem trap still loses Hard and Expert 0 of 8.**
- **"One of each" no longer wins Hard or Expert** (0 of 8; it won 6 of 8 on the sketch). The brief's watch item is closed: on the real docks one of every tower does not fit where it matters.
- Intel cards: Easy and Normal 8 of 8, Hard 1 of 8. Kill box, Gravity cluster: win Easy and Normal, lose Hard. Build only: wins Easy, 1 of 8 on Normal.
- **New alarm: "required tower: Stone Golem on Hard."** Few fixed plans win Hard, so the Test Plans' check leans on a short robot run. The robot's rule 3 run without the Golem (`results/traced/r3g/`) wins 39% against 45% with it, and its best plan still wins, so the Golem is not required. Same kind of alarm as Saltglass Shore and W5-L2; kept as noise.
- The two "no Intel entry" warnings go away when stage 2 adds the Glider's and the Bot's Intel.

**For stage 2:** use `tools/power-plan/step9w6l1/map_traced.json` and `waves_traced.json` (health 0.12, 0.20, 0.24, 0.22), smart plans `smart/A_fix2.json` and `smart/B_traced.json`, and the `w6-l1` rows in `tools/placement/w6l1/buildGround_w6l1.ts`.

## 2. How the openings come in

Both rifts from Wave 1; groups alternate rift A and rift B. The first Sky Glider comes alone at the end of Wave 1 from rift A; the first Hover Bot comes alone at the end of Wave 2 from rift B (a new problem appears alone first).

## 3. New tower: the Drone Bay

| | Cost | Damage | Drones | Range | Rate |
|---|---|---|---|---|---|
| Level 1 | 170 | 10.9 | 2 | 14.0 | 1.2 |
| Level 2 | +115 | 15.6 | 2 | 14.0 | 1.2 |
| Level 3 | +170 | 21.7 | 2 | 14.0 | 1.2 |
| Specialty A **Drone Swarm** (opens at W7-L1, reward rule) | 240 | 20.5 | 4 | 15.0 | 1.25 |
| Specialty B **Hunter Drones** (opens with the tower) | 240 | 42.2 | 1 | 15.0 | 1.1 |

- Hits ground and air. Two drones each pick a target, so it hits two creatures at once.
- **One change from the plan (Claude's call): drones zap.** The plan had them as plain hits. As zaps they pass the Hover Bot's shell (the shield rule from Obsidian Hall: a shield halves every hit except zaps, beams of light and big blasts). That gives the new tower a clear job against the new creature, uses a rule students already know, and needs no new code for the shell. In World 6 Level 3 the Storm Mech is zap-proof, so the drone's edge ends there by plan.
- The Lab's robot still prefers the Tesla Spire (cheaper, chains through flocks). A Drone Bay alone at the hub does about what a Tesla does (`solo.mts`: 496 and 503 damage in Waves 1 to 3). Smart plan A swaps two Teslas for Drone Bays and does a little better than the robot's own plan (section 9).
- Card text (checked): "It can send a drone a long way, out past the edge of the dock. The drone will zap a beast on the land or in the air." Hunter Drones: "One big drone. It can hit hard." Drone Swarm: "A swarm of drone help." plus "Opens in World 7".

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards / hit | Size |
|---|---|---|---|---|---|
| **Sky Glider** | 160 | 2.2 | flies, fast | 2 / 4 / 18 | 1.0 |
| **Hover Bot** | 300 | 1.3 | ground, shielded (halves hits except zap, light, blasts) | 3 / 7 / 18 | 1.2 |

- Planned numbers, unchanged. The plan also tags the Hover Bot "machine"; no rule reads that tag yet, and none is added here (World 6 Level 2's Riot Mech and Level 3's Storm Mech are the machines that matter).
- The Hover Bot hovers a hand's width above the road. It counts as a ground creature: ground towers and traps hit it.
- Fliers (Sky Gliders) are 28% of the level's creature health; Hover Bots 26%. In the Lab the Gliders leak most in lost games (4.6 a lost random game on Expert); the Bots almost never leak. The Bot's job is to soak up the wrong kind of damage, so a plan of only arrows and fire runs short of crystals and time.
- Intel cards (checked; World 6 keeps intel audio off, the teacher read-aloud setting still works):
  - Sky Glider: "A wing that can glide fast in the air. It is quick and thin. It will dive at the airport."
  - Hover Bot: "A bot with a hard shell. With the shell on, a hit will do less harm. A zap or a big blast will pass the shell."

## 5. Waves (draft, `tools/power-plan/step9w6l1/waves_draft2.json`)

Seven waves at the locked wave health (1.0 to 2.6), counts scaled so the seven waves carry the same total creature health as the locked plan. Start 700 crystals (planned), Anchor 20. Each wave starts with a different creature, so the scout question has a fresh answer.

| Wave | Creatures (in order) |
|---|---|
| 1 | 11 Ember Hounds, 4 Rock Chargers, then 1 Sky Glider alone (rift A) |
| 2 | 8 Sky Gliders, 8 Ember Hounds, 4 Fire Elementals, then 1 Hover Bot alone (rift B) |
| 3 | 5 Hover Bots, 11 Sky Gliders, 11 Ember Hounds, 4 Smoke Shades |
| 4 | 4 Rock Chargers, 13 Sky Gliders, 7 Hover Bots, 5 Fire Elementals |
| 5 | 5 Smoke Shades, 8 Hover Bots, 13 Ember Hounds, 16 Sky Gliders |
| 6 | 7 Fire Elementals, 19 Sky Gliders, 9 Hover Bots, 5 Rock Chargers, 13 Ember Hounds |
| 7 | 21 Sky Gliders, 12 Hover Bots, 7 Smoke Shades, 5 Rock Chargers, 8 Fire Elementals, 16 Ember Hounds |

**Easy has its own list:** every count times 0.6 (the lone scouts stay). With one list for every difficulty the robot won Easy only 76 to 82% at any health; with the Easy list, 86 to 87%.

**Changed from the planned waves:** the plan opened with 8 Smoke Shades in Wave 1 (camo before anything else in a new world). The draft opens with hounds and chargers, brings the Glider and the Bot in alone, and holds the Shades to Wave 3. Same total creature health.

## 6. Rules already in the game, and what is new

In the game: two roads that join, the bridge rule (no trail defender on a bridge, from Cinder Gate), no-build shapes, the shield rule (Obsidian Hall), camo (Smoke Shades), the charge (Rock Chargers), fireproof Fire Elementals, scout reports, kill cap by world, reading pay x1.15 a world.

New for stage 2:
- **Open sky:** no-build shapes that cover most of the map (the code exists; the World 6 message "No tower can stand in open sky" is new).
- **World 6 pay and cap:** World 6 reading pay (x1.52) and kill cap (61 a wave) come from the existing world rule once the level's world is `w6`. The Lab's scout and Seal pay tables need a World 6 row (`readingExtras.ts`).
- **Drone Bay** with the electric damage type, two targets at once, range 14, and a look (small drones flying out and back).
- **Sky Glider, Hover Bot,** their Intel and Spanish.
- **Reward specialties that open here:** Deep Freeze (Cryo), Swarm Rockets (Rocket), Rainbow Prism (Prism), Plasma Storm (Plasma). Drone Swarm shows "Opens in World 7".
- **World 6 on the title page and world map,** and a World 6 intro (cutscene scripts are a separate job).
- **Syllable tiles** (section 10): the reading code, the biggest part of stage 2.

## 7. Health (draft, on the sketched roads)

Set by the smart plans (section 9); the robot is the floor alarm. 2 Lab seeds for sweeps, 8 for plans. Expert judged with a 95% reader.

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.12** (Easy list) | **0.19** | **0.24** | **0.22** |
| Smart plan A (`smart/A_draft.json`) | wins | 8 / 8, Anchor 20 | 8 / 8, Anchor 19.8 | **8 / 8, Anchor 16.5** (0.23: 7 / 8 report seeds, 8 / 8 fresh seeds; 0.24: 7 / 8, Anchor 10.6) |
| Careless plan B (`smart/B_fix.json`) | 8 / 8, Anchor 20 | 4 / 8, Anchor 3.9 (0.18: 5 / 8, Anchor 5.5) | 0 / 8 | |
| Robot: winning plans | 86% (0.10: 87%) | about 71% (0.20) | 45% | 20% at 0.23, 30% at 0.22 |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Expert 0.22:** plan A wins every game on the report seeds with most of the Anchor left. 0.23 is the tested next step if Mr. Scott finds Expert easy in play (he found the Lab's Expert too easy on Charger Ridge).
- **Normal 0.19:** the careless plan wins about half with little Anchor left, the W5-L1 standard. 0.18 is the tested step down.
- **Hard 0.24** sits above Expert 0.22 by number. That is fine: Expert's other dials (fewer crystals, a stronger reader target) make it harder at the same number, as on W5-L5.
- These numbers are on the sketch. Stage 1b reset them on the traced map (section 1b): only Normal moved, to 0.20.

## 8. Rule 3, the Golem trap and the other test plans

**Rule 3 on Hard 0.24** (2 seeds, `results/r3/`): control 45%. Without the Shock Trap 40, Prism 42, Tesla 43, Drone Bay 43, Plasma 44, Flamethrower 50. No tower is more than 5 points under (limit 15). The robot's Tesla does 34 to 57% of the damage in its best plans, but plans without it do as well: it is popular, not required.

**Test Plans** (`results/v1/tp.out`, at the draft health):
- **Golem trap: wins Easy and Normal, loses Hard and Expert 0 of 8.** The bridges keep the Golem off the crossings and the Gliders fly over it.
- Kill box, Gravity cluster, Intel cards, Strong and weak pairs: win Easy and Normal, lose Hard.
- **Watch for stage 6:** "One of each" (one of every tower) wins Hard 6 of 8 (Anchor 31%) and Expert 6 of 8 (Anchor 24%). It loses on most World 5 levels. Spreading towers works here because each dock needs its own defense; if it still wins on the traced map, the first try is a little more Expert health, not a rule.
- Build only (many towers, no upgrades) wins Easy and only 2 of 8 on Normal: it stopped working, as Mr. Scott wanted (Dec 1).
- The Intel cards plan skips the Glider and the Bot until stage 2 adds their Intel (two warnings).

## 9. Smart plans (`tools/power-plan/step9w6l1/smart/`)

- **Plan A (best style, `A_draft.json`):** the robot's best Expert plan with two of its four Teslas swapped for Drone Bays. Wave 1: Prism and Tesla at the top of the south dock, a Shock Trap and Fog at the zigzag, a Tesla and an Ember Cannon at the hub, a Drone Bay at the hub. Wave 2 to 4: a Flamethrower, the Lens, Acid, a Plasma Cannon at the hub. Later: a second Drone Bay at the north edge of the hub, three more Flamethrowers (one on the east dock), a Golem on the south dock. Damage: Tesla 39%, Drone Bay 15%, Plasma 11%, Prism 11%. It beats the robot's all-Tesla plan on Expert (8 of 8 at 0.22 with Anchor 16.5 against 14.9).
- **Plan B (careless, `B_fix.json`):** Archers, Flamethrowers and Ember Cannons on the side docks near the rifts, a Rail and a Golem by the Anchor, few upgrades, no Lens, no zap. It wins Easy, wins about half of Normal and loses Hard in Wave 3 or 4: Rock Chargers and Smoke Shades get through, and fire does nothing to the Fire Elementals.

## 10. Reading

**Locks: compound words and VC/CV.** The first two-syllable words. Two-syllable words in general are taught with no lock.

**Pool (checked, 0 flags in `check_decodable.py --plan` and the planned-level `word_check`):**
- Compound (29): outside, inside, sunset, airport, network, bedroom, railway, railroad, midnight, laptop, highway, background, downtown, classroom, lighthouse, footprint, sunrise, playground, spaceship, shipwreck, sunlight, airship, lookout, takeoff, sandstorm, moonlight, starlight, windmill, sunburn.
- VC/CV (35): public, problem, market, common, perfect, happen, attack, forget, normal, contact, insect, sister, impact, winter, bottom, target, silver, garden, border, chapter, signal, button, pattern, plastic, shelter, basket, magnet, helmet, cannon, contest, rescue, escape, collect, connect, follow.
- Runes (12, closed + closed, short vowels): hupjen, vumfom, rinfup, jundig, bibvig, natfop, kagteb, rigmin, dopshob, leddond, chetchen, fitsheg.
- **Changed from the Dec 6 draft:** made-up word share 0.15 (DESIGN.md, Dec 17), so the pool needs 59 real words and 11 runes. playground split play-ground (the draft had playg-round). Dropped: mountain and captain (the second syllable is not a clear short vowel), success (cc says /ks/), respect and effect (the first syllable is not a closed short vowel), and to trim: meanwhile, feedback, coastline, textbook, landslide, rainbow (bow says two ways), western, expect, subject, traffic, artist, window, tablet, trumpet. Added: the order words basket, magnet, helmet, cannon, contest, rescue, escape, collect, connect, follow, and the compounds airship, lookout, takeoff, sandstorm, moonlight, starlight, windmill, sunburn. Runes with a long vowel or a real word inside were dropped (hotmind, radjind, themmen, shagthag).
- Cognates (marked * in the word plan): airport, public, problem, perfect, normal, contact, insect, impact, target, signal, pattern, plastic, magnet, helmet, cannon, contest, rescue, collect, connect.

**Syllable tiles (Claude's design; stage 2 prewrites the code):**
- **Each tile is a syllable** (sun | set, bas | ket). Tapping a tile plays that syllable. The tiles sit with a small gap and a thin split mark between them.
- **Slow blend reads syllable by syllable:** "sun" ... "set" ... "sunset". This is the scoop-and-blend routine used in structured literacy programs for multisyllable words.
- **The target is the split.** For VC/CV the split mark glows between the two middle consonants; for compounds it glows between the two small words. The rule card plays when the student misses.
- **Flexing:** in many VC/CV words the second syllable is said with a relaxed vowel (but-ton sounds like "butn", com-mon like "comun"). Students read each syllable with its short vowel, then say the word the way they know it. The rule card says so in plain words, and the mic accepts the natural way the word is said.
- **Clips:** one clip per syllable: 128 distinct syllables in the pool (many already exist as word clips: sun, set, air, side, ship, light). Each is recorded the way it reads alone with a short vowel (ton as /tɒn/). Stage 2 counts what is new. Watch: "wind" in windmill must be the short i clip, and every syllable clip is checked against the classroom-safe list on its own.
- **Rule cards (two new):**
  - Compound: "Two small words can join to make one big word. Find the two words. Read each one, then put them together: sun, set, sunset."
  - VC/CV: "Two consonants in the middle? Split the word between them. Each part has a short vowel. Read each part, then say the whole word: bas, ket, basket. If it does not sound quite right, say it the way you know it."
- **Lock counting** stays by pattern (`compound`, `vccv`), as today.

**Speech:** a two-syllable real word must be read as the whole word. The check accepts the natural pronunciation (relaxed second vowel, normal stress) and does not judge each syllable's vowel. A student who reads only the first syllable ("bas") gets the miss, then the syllable tiles and Slow blend. **Runes are tap only** (noSpeak, which the game already has): a made-up two-syllable word has no dictionary pronunciation for the speech service to compare to, and the Dec 17 mic test showed runes are where the mic is weakest. A rune still counts toward its lock when read in tap mode.

**Tap choices** (stage 2 writes the lists and runs `word_check.py`): choices are heard. One choice changes the vowel of the stressed syllable (magnet: mognet); the other changes a consonant at the split (helmet: hedmet). No choice changes only the relaxed second vowel (button: buttin would sound the same). The pin and pen rule and the cot and caught rule still apply. The 8 Spanish swap sets (sh and ch: spaceship, shipwreck, chapter, shelter; b and v: bedroom, background, bottom, border) are kept from the plan.

**Spanish:** Spanish syllables mostly end in a vowel, so closed syllables (bas-ket) are a real contrast for emergent bilingual students; the cognate list gives them meaning support. Spanish meanings for the 64 words come with the words prompt.

**World 6 heart words** (busy, build, built, listen, island, answer, through, though, thought, enough, touch, young, country, cousin, trouble, double, ocean, lose, whose) are available from this level. Orders use "build".

**Battle orders:** 48 cards, 5 a battle, 0 flags ([docs/W6-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L1-ORDERS.md); keys in `tools/battle-orders/w6l1_orders.py`). They use the new words (attack, target, signal, basket, airport, sunset). Names: the Glider is "the wing", the Bot "the bot", the Anchor "the airport", the junction "the hub".

**Scout reports:** World 6 length, 2 to 3 sentences, and the World 6 question type, **sequence**: "What will follow the wing?" Every wrong choice is another creature in that wave.

**No Rift Seal** (boss levels only).

**New clips:** the pool's words and syllables (stage 2 counts them against the Studio), the 12 runes and their syllables, two rule card lines, and 3 order words outside the pool (bot, crash, blow).

## 11. Art ([docs/ART-LIST-W6.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W6.md))

1. **W6-L1-A map,** painted first (stage 1b): four plank docks in open sky above clouds, two long rope bridges to the hub, a short bridge south, the zigzag, and a brass signal tower as the Anchor. 1400 x 782, under 300 KB. The World 6 style lock is written into the request.
2. W6-L1-B Drone Bay. 3. W6-L1-C Sky Glider. 4. W6-L1-D Hover Bot.
5. Effects in code: drones flying out and back, a zap spark, the Hover Bot's shell flicker, the open sky message.

## 12. Prompts (written at stage 2)

1. **Code first (its own sync):** syllable tiles, syllable Slow blend, the split mark, the two rule cards, the speech rule for two-syllable words, tap-only runes in World 6. Prewritten and tested on a scratch copy, with every built level's words checked to show no change.
2. **Words:** the pool, runes, tap choices, swap sets, Spanish meanings, orders, scout reports, clips (words and syllables). Sync.
3. **World:** the traced map with open sky and bridges, Drone Bay, Sky Glider, Hover Bot, waves and health, Intel and Spanish, the World 6 pay rows in the Lab, World 6 on the title page and world map. Sync.
4. **Fixes and balance** from stage 6.

Because the code batch is large, stage 2 should be an Opus session.

## 13. Questions for Mr. Scott

1. **The drones.** My pick: the Drone Bay launches two small drones you can see fly out to a creature, zap it, and fly back. The other way: no drones on screen, just a zap line from the tower (simpler, a little less fun to watch).
2. **A map with very little ground.** Towers can stand only on the four docks; the rest is open sky. My pick: keep it, because it makes long reach matter and every World 6 map can use sky in its own way. The other way: bigger docks, so it plays more like World 5.
3. **When to paint the map.** The map is the next step (stage 1b). Paint it when you have AI Studio time; it does not need Titan Forge or Charger Ridge to be closed first.

**Answers (Mr. Scott, Dec 18): yes to both picks.** 1. The Drone Bay launches two small drones you can see fly out, zap and fly back. 2. Keep the map mostly open sky, towers only on the four docks. Question 3 needed no answer: he paints the map when he has AI Studio time.

Decided without asking (reading and balance are Claude's call): the pool and its changes; syllable tiles and the syllable Slow blend; whole-word speech checking with relaxed vowels accepted; runes tap only in World 6; tap choice rules; drones zap; the Glider and Bot alone first; Smoke Shades held to Wave 3; an Easy wave list at 0.6; the draft health; the Anchor called "the airport" in orders.

## Trap retune (Dec 18, Test 132)

Road traps were retuned after this brief: Ember Hounds leap road traps and the Golem, Shock Trap damage is 18% of the numbers above, and Spike Pit and Poison Fog run at trap power 0.5 on Charger Ridge and Titan Forge. Skyport Docks health in this brief was set with the old Shock Trap numbers: stage 2 starts by re-running it, running the ground-hold check and setting the trap power. Details: [Test 132](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md) and [docs/BALANCE-RESULTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BALANCE-RESULTS.md).

## Stage 2: Prewrite (Dec 18, Claude, Opus)

Studio fe5bebc, read only. Tools and raw results: `tools/power-plan/step9w6l1/results/s2/`. Code: [studio-code/S-287](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-287/README.md). Prompts S-287 to S-289 in [docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

**Health with the new Shock Trap (S-284 numbers), full trap power:**

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Health** | **0.12** (same) | **0.20** (same) | **0.24** (same) | **0.22** (same; 0.23 the tested next step) |
| Robot: winning plans (2 seeds) | 87% | 74% | 41% | 14% |
| Smart plan A (new, `smart/A_s2.json`) | | | | **8 / 8, Anchor 19.4** (95% reader; fresh seeds 8 / 8, 19.1); 0.23: 8 / 8, 17.8; 0.24: 7 / 8; 0.25: 6 / 8 |

- **The old plan A leaned on the Shock Trap.** With the new numbers it won Expert 1 of 8 and Hard 3 of 8. The robot searched Expert 0.22 again on four seeds; every seed's best plan won 8 of 8 with a 95% reader. The new plan A is the best of them (seed 404): Railgun, Tesla, Ember Cannon, Prism, Gravity Snare, two Golems, Mortar, Lens, two Fogs, Flamethrower, a second Gravity Snare, Spike Pit, Cryo. Top tower: Tesla, 32% of the damage.
- **The Drone Bay is not in plan A.** Swapping it in made the plan weaker (Railgun swapped for a Drone Bay: 8 / 8, Anchor 12.9; Mortar swapped: 4 / 8). The World batch keeps the Drone Bay at its planned numbers; stage 6 looks at it on the built level.
- **Ground-hold check passes at full trap power** (Expert 0.22, `results/s2/gh_full_*.txt`): all six hand walls of ground defenders (Prism, Tesla, Flamethrower, each with and without the Lens) lose 10 of 10 with Anchor 0. The biggest trap share in plan A is the Fog at 17 to 31%. At trap power 0.5 the walls still lose and the share drops to 10 to 20%. **Decision: Skyport Docks gets no trap power setting** (full power). The bridges already keep trail defenders off a third of the road.
- **Rule 3 on Hard 0.24** (4 seeds, `results/s2/r3.txt` and `r3b.txt`): control 37.5, without the Golem 26 (11.5 under, limit 15: watch at stage 6), without the Tesla 32. The other towers on the first 2 seeds (control 41): without the Plasma 32, Rocket 36, Prism 37, Mortar 38, Drone Bay 41, Shock Trap 41, Flamethrower 42. Passes.

**Words (S-287):**
- The 64 words, 12 runes, tap choices, Spanish meanings and English meanings are built by `tools/studio-tests/w6l1_list.py` from `docs/word-plan.json`. Checks: 0 flags on every word, choice and syllable.
- Choice changes during the check: garden (gorden, garmen), contest (cantest, conbest) and sandstorm (sondstorm, sangstorm) dropped choices where t and d blur; contact's cintact became cantact (c before i says /s/, a second change). Two rune choices sounded like their runes when said aloud: fitsheg's fitcheg became fitseg, chetchen's chetshen became chetjen.
- Real-word choices allowed: cammon, gorden, bitton, connon are names, which is fine.
- **The VC/CV rule line drops "Each part has a short vowel."** Six of the pool's parts break it (mar, per, for, cape, cue, low). The line keeps "If it does not sound quite right, say it the way you know it."
- **Tile sound keys:** a compound part (`part:sun`) plays its `syl:` clip if there is one, else its own word clip. A VC/CV or rune part (`syl:ton`) plays only its own clip, read the way it is spelled, so "ton" is never the word ton. Every compound part already has a word clip except mid, which gets `syl:mid`.
- **Speech:** both parts must be heard. The scorer splits the word's sounds between the first two vowels and checks each part's consonants, so relaxed vowels pass and "bas" alone for basket is a miss ("second part missing"). Saved mic tries on every older level: no change.
- **Stand-in battle:** until the World batch, Skyport Docks borrows Charger Ridge's map, build ground, towers and waves.

**Clips (S-288, S-289):** 316 new: 64 words, 12 runes, 88 syllable clips (`syl:`), 152 choices, plus 2 rule lines. Sound spellings: [docs/drafts/w6l1-word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/drafts/w6l1-word-ipa.json) and [docs/drafts/w6l1-choice-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/drafts/w6l1-choice-ipa.json) (`tools/studio-tests/w6l1_clips.py`). Each choice keeps the part it shares with the word as the word says it, and says the changed part in full, so it differs from the word in one part. Split in two prompts to keep each sync small.

**Moved to the World batch (next session):** battle orders and scout reports, with their three new clips (bot, crash, blow), join the map, Drone Bay, Sky Glider, Hover Bot, waves, health and Intel. Numbers for it: health 0.12 / 0.20 / 0.24 / 0.22, no trap power, plan A `smart/A_s2.json`, plan B `smart/B_traced.json`, map `map_traced.json`, waves `waves_traced.json`, build ground in `tools/placement/w6l1/buildGround_w6l1.ts`.

**Tests on the scratch copy:** lint and build pass; `s287.test.mts` 10 of 10; browser `s287_skyport.py` 13 of 13 at 1366 x 768 and 1093 x 614 (six world tabs wrap to two rows; no sideways scroll); Titan Forge play test 28 of 28. Not tested: audio, the real mic, the speech worker.

## World batch: prewrite (Dec 18, Claude, Opus; Test 134)

The Words batch (S-286 to S-289) was not on GitHub yet (Studio still fe5bebc), so the World batch was written on a scratch copy of fe5bebc with S-287 applied. Code: [studio-code/S-290](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-290/README.md), [S-291](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-291/README.md), [S-292](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-292/README.md). Prompts S-290 to S-294.

- **S-290:** Drone Bay (behavior archer with two targets, zap damage, planned numbers), Sky Glider, Hover Bot (shielded ground creature), Intel and Spanish, pictures, Test Plans lists. The drone's shot carries `look: 'drone'` for S-294. Fix: contact's choice cintact becomes cantact, the clip S-289 recorded.
- **S-291:** map, no-build open sky (seven shapes) and lighthouse, three bridges, tower ground, waves and Easy list, health 0.12 / 0.20 / 0.24 / 0.22, 700 crystals, towers (Titan Forge's plus the Drone Bay), locked specialty Drone Swarm only. Written by `tools/studio-tests/w6l1/s291_patch.py` from the Lab files; `tools/power-plan/step9w6l1/dumplevel.mts` finds no field that differs from the Lab's level.
- **S-292:** 48 orders; six scout reports, each with its own question (DESIGN.md section 27; [docs/W6-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L1-ORDERS.md)). The card shows the report's question as tappable words, the Spanish line from the report, and "Answer:" on a miss.
- **S-293:** clips bot, crash, blow. **S-294:** looks (a drone-less Drone Bay picture for the map, two code-drawn drones that fly out and back, the Hover Bot's float and shimmer, the Glider's tilt).
- **Lab on the built level (`plan.mts` with `BUILT=1`):** plan A Expert 8 / 8 (95% reader, Anchor 19.4), Hard 8 / 8, Normal 8 / 8; plan B Easy 8 / 8, Normal 4 / 8 (Anchor 2.4), Hard 0 / 8.
- **Tests:** lint, build, chain of edit files identical, `s290_292.test.mts` 7 of 7, `w6l1_play.py` 29 of 29 at both sizes, older levels unchanged (Titan Forge 28, Charger Ridge 24, S-287 13 at both sizes, `s287.test.mts` 10).
- **For stage 6:** rifts sit just off screen at the painting's edges (like Obsidian Hall); the Drone Bay is not in plan A; Golem rule 3 at 11.5 under.
