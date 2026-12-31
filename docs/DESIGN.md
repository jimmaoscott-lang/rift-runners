# Game Design Document

**Title:** Rift Runners (chosen November 21, 2026). Tagline: "The worlds are breaking. Run."
**Status:** Draft 2, November 21, 2026 (gameplay redesigned as Hold the Rift; M3 built)
**Owner:** Mr. Scott

---

## 1. Vision

A retro adventure game where reading is the player's power. High school students who read far below grade level play through 8 worlds. Each world quietly teaches one stage of decoding. Students who finish the game should be able to decode multisyllable words and read connected text with accuracy and fluency.

Students should experience it as a game they want to beat. The reading instruction is hidden inside the game's mechanics.

### Design pillars

1. **Reading is the weapon.** Every attack, unlock and score comes from reading. No question gates in front of the "real" game.
2. **Respect the player.** Looks and plays like a real teen game. Never babyish.
3. **No one gets stuck in shame.** Turn-based play, unlimited hints, read-aloud help on every word, no public failure.
4. **Built-in support.** Emergent bilingual (EB) and accessibility features are part of the core design, not add-ons.
5. **Replay is practice.** Systems reward replaying content, because repeated reading builds fluency.

---

## 2. Players

- High school students reading several grade levels below their grade, many with IEPs or 504 plans
- Many are emergent bilingual students whose first language is Spanish
- They have years of reading failure behind them and will drop anything that feels like a remedial program
- Devices: school Chromebooks in Chrome, often with shared headsets, in noisy classrooms
- Session length: designed for 15 to 20 minute play sessions

---

## 3. Game style (redesigned Nov 21: Hold the Rift)

**Why the redesign:** Mr. Scott played the M2 turn-based battle and called it: no action, students would quit in 2 minutes. His students stay with games where every answer pays out right away and the answers power an action layer (Huddle Up, Studio '68, The Exiled Crown / Hold the Keep). Rift Runners now follows that pattern.

**Core idea:** a 3D tower defense. Rift creatures pour out of a glowing tear in the world and march down a trail toward your camp's Rift Anchor crystal. Reading words in the **Rune Forge** makes crystals. Crystals build and upgrade defenders. The defenders fight in real time.

| Inspiration | What we take from it |
|---|---|
| Hold the Keep / The Exiled Crown | Answers become resources; resources become an army; low-poly 3D world; missions that build on each other |
| Kingdom Rush and other tower defense games | Paths, waves, placing and upgrading defenders, hero powers, stars per level |
| Studio '68 | Spend earnings on unlocks you choose; a reward you can see and play with |
| Huddle Up | A good read makes the action stronger; streaks matter |
| Super Mario Bros. 3 | A big world map with every level visible, each one locked until the one before it is beaten |

**Look (changed November 27): painted 2D battlefield.** After the Step 2 graphics test (`game/graphics-test.html`), Mr. Scott chose a full painted rebuild like his Studio (Gemini) version: one painted map picture per level, painted pictures for every creature and defender that bob, lean, squash and flash, drawn on a flat canvas. The world map and level cards are painted too. The Studio art he made in Gemini is brought in first (allowed under the asset rule); AI Studio work orders fill the gaps, including walk frames so characters move. Rebuild steps: CHECKLIST Step 3. Rebuild plan (how the code, art and level data change): section 13.1. Everything below about 3D describes the build before this change.

**Earlier look (Nov 21 to Nov 27):** low-poly 3D built with three.js (the same engine as The Exiled Crown, already proven on school Chromebooks), with a darker magic palette: glowing rift light, spell effects, particles. All models are original, built from simple shapes in code. Mockups: `mockups/hold-the-rift.html` (`?view=battle`, `?view=map`) and the screenshots beside it.

---

## 4. Structure

### 4.1 World map

- One big 3D map per world. Every level of the world sits on it as a stone on a trail, all visible from the start.
- Beaten levels turn gold and show 1 to 3 stars. The next level glows. Later levels are chained and locked until the one before is beaten. The next world sits under fog in the distance with its own rift.
- Each world: 5 levels plus a boss level (6 total); Worlds 4 and 7 have 7 levels plus the boss. 8 worlds, 52 levels.
- Level card on the map: name, waves, new enemy, which word patterns, and the reward for winning. Every line has a speaker.

**Built in M4 (Session 9):** `game/src/map.js` draws the World 1 map in 3D (Thornwood open, the Dunes and Frostfang under fog). Six stones: Levels 1 to 5 and the Thorn King. States come from the progress record on the device (`game/src/unlocks.js`): a stone opens when the stone before it has been won; beaten stones turn gold with the best stars; the stepping stones between beaten levels turn gold; the Rift Warden stands at the stone the student is up to. Tap a stone or its name to open its card on the right, then Play. Stones whose level is not built yet say they open in a coming update. Stone places live in `levels-w1.json` under `map.stones`. Title screen Play now opens the map. The star count shows total stars out of 18.

### 4.1A Naming rule

No name the student sees may point at reading or at a reading problem. The game, worlds, levels, abilities and rewards are named for the adventure, like a movie title (example: "Escape from Witch Mountain"). Words like read, word, letter, spell, phonics, level or fluency stay out of names. Reading is the power inside the game, never what the game is called. ("Level" appears only as a small label, like "Level 3", never as a name.)

World names: World 1 "Escape the Thornwood" (forest), World 2 "Dunes of the Dead Sun" (desert), World 3 "Frostfang Pass" (ice), World 4 "The Drowned Coast" (ocean), World 5 "Ashfall" (volcano), World 6 "Skyport Zero" (sky city), World 7 "The Sunken Vault" (ruins), World 8 "The Rift Core" (final fortress). World 1 level names: Thornwood Edge, Bramble Crossing, The Hollow Trail, Wisp Hollow, Old Watch Ruins, boss: The Thorn King.

### 4.2 Core loop (one level, about 8 to 12 minutes)

1. **Build phase:** start crystals plus the Forge. Place the first defenders. The first wave comes after 10 finished words (or cards), or sooner if the student presses Start wave (no timer).
2. **Waves:** creatures march. Defenders fight on their own. The student keeps forging crystals, builds more, upgrades, and fires hero powers.
3. **Between waves:** forge, build, upgrade. The next wave comes when the student has finished 10 more words (or cards). Waves come from reading, never from a clock (section 6).
4. **Waves keep coming until mastery or defeat (Mr. Scott, Session 6).** The first waves follow the level file; after that they keep coming, bigger and tougher each time. Each level shows **rift locks**, one per vowel pattern it teaches. When every lock is full (mastery, section 5.1), the next wave after the level's minimum (3 waves in Level 1) is the **final wave**. Surviving it closes the rift and wins. Stars: 3 = Anchor untouched, 2 = Anchor above half, 1 = survived. If the Anchor falls first, the level is lost, but lock progress is kept.
5. **Rewards:** the next level unlocks, often a new defender or upgrade, skins for 3 stars, crystals carried to the upgrade bank.
6. **Level Clear screen** with growth (section 12A).

### 4.3 Level 1 tutorial (built Session 18)

Runs automatically the first time a student opens Level 1. It does not run on later plays of Level 1, or for a student whose record already has a finished battle. **Settings, Replay tutorial** opens Level 1 with the tutorial again; only replays show a **Skip tutorial** button.

- Five steps, about 2 minutes. Each step has a narrator line, a short text card (shown even with Battle captions off, every line has its own speaker), and a green glow with a bouncing arrow on the right spot. **The rest of the screen is greyed out** (Mr. Scott, v0.14.1): only the card and clear windows around the parts used in that step stay bright, and taps on the grey part do nothing. Build spots get round windows.
- The battle holds still in every step until the student does the action. No timers.
- **Step 1, read to earn:** read one word in the Forge (tap the sounds, pick, Forge). If the mic works, a second line points out Say it. If a teacher set Speak first, the line asks the student to press Say it instead. Tutorial words are real words, no runes.
- **Step 2, build:** arrow to the Archer Tower card, then to an open tower pad. Only the Archer Tower can be built here.
- **Step 3, reading brings waves:** the Next wave counter and Start wave glow. The student reads 2 more words (the card counts them), or presses Start wave.
- **Step 4, first wave:** no grey-out, and every unlocked defender can be built (Mr. Scott: the student needs to defend). The card shrinks to a thin strip at the top so the battlefield stays clear. A small tutorial wave (6 wisps, 1 thornback, weaker than wave 1). It counts as wave 1; the level's wave 1 comes next. When a creature reaches the Rift Anchor, the narrator says that creatures that get through hurt it.
- **Step 5, rift locks:** the locks glow. "Read words right on the first try to fill these locks. Fill them all, survive the final wave, and the rift closes." **Let's go** ends the tutorial and starts normal play.
- Tutorial words count toward the rift locks and the progress record like any other read (Mr. Scott). The finished tutorial is saved in the progress record on the device (`tutorial.done`); clearing progress in Teacher settings brings it back.
- Upgrades, hero powers and later defenders are taught by one-time tips the first time each matters (like the new creature lines), not by tutorial steps.

---

### 4.4 Cut scenes (planned, Mr. Scott approved the Level 1 outline, November 22; format changed to video, November 22)

Each level has three short video clips (MP4, about 5 to 6 MB each, made with Google Gemini): a start clip, a win clip and a loss clip. The start clip plays when the level opens, and the win or loss clip plays at the end of the level. Rules: 10 to 15 seconds (loss about 8), skippable after the first viewing, voice first with small optional captions (every word tappable). The voice is baked into each clip (made in Gemini), so the Warden must sound the same in every clip. Clips load only when their level opens, so the game never downloads every level at once. The first time a student opens Level 1, the start clip plays, then the tutorial (4.3) begins. The scene scripts below are the content for each clip. The production rules (file format, character bible, prompt template and the full clip matrix) are in `docs/CUTSCENE-SPEC.md` (the original Word file is `docs/cutscene-spec.docx`). Read that spec before making or writing any new clip.

**Characters**
- **The Rift Warden:** a veteran guardian in her 30s who has held rifts closed for years. Striking and heroic: long dark-teal coat with leather straps, armored shoulder plates, hood usually down, hair pulled back, a scar over one eyebrow, and a tall staff topped with a cyan crystal that glows brighter when the player reads well. Stands like a soldier, speaks plainly, treats the Runner as a capable recruit. Her appeal is confidence, skill and attitude; she is never drawn or posed to be sexualized (teen-appropriate rule). Voice: one of Azure's female voices, picked by Mr. Scott from samples.
- **The Runner (the student):** seen only from behind or in silhouette (hooded jacket, backpack, a glowing rune band on one wrist), so every student can be the Runner. Runes light up on the band when the student reads.
- **Creatures:** Rift Wisps (fast violet light balls in packs), Thornbacks (slow four-legged beasts with crystal spikes), and a glimpse of the Thorn King (crystal thorn antlers, glowing eyes) to set up the World 1 boss.

**Setting, Thornwood Edge:** old pine forest at dusk, a dirt trail from deep woods to a small camp (tents, campfire, wooden barricades) and the Rift Anchor (stone pillar with a blue glowing core). The rift is a jagged purple tear in the air deep in the trees, with crystal shards growing from the ground.

**Level 1 start (about 15 s):** camera glides over the treetops at dusk; the rift cracks open and crystals burst from the ground; Wisps zip out, a Thornback roars. Camp: the Warden turns from the fire, staff flickering. "The rift is open, and the Thornwood is falling. I can't hold this line alone. The runes are the only thing that can power our defenses." Over the shoulder, the Runner steps in and the wrist band glows. "Read them, and the towers fight. Ready, Runner? Here they come." Camera drops into the battle view.

**Level 1 win (about 12 s):** last creature bursts into sparks; the rift pulls inward, flashes white and snaps shut; crystals crumble. Quiet, birds return, first stars. The Warden lowers her staff and nods. "You held it. First rift sealed. Not bad for your first fight." Far off in the trees, two glowing eyes and a crown of thorn antlers. Quieter: "But that was the edge of the forest. Something bigger is pushing through from the inside. Rest up. We move at first light." Then the Level Clear growth screen.

**Level 1 loss (about 8 s):** a Thornback slams the Anchor and its core goes dark. The Warden steps in front and slams her staff down; a shockwave pushes the creatures back. Steady, not angry: "They broke through, but we're not done. Every rune you read made us stronger. Back to the line." The core flickers back; Try again appears. The loss scene always reads as regrouping together, never failure.

**Build:** after the mic fix and Arsenal steps. Mr. Scott makes the clips in Gemini from the scripts below, one clip at a time. Claude adds the video player and per-level loading (Sonnet job), and checks each clip's size and playback on a Chromebook before it is committed. Later worlds get their own story thread toward the Rift Core.

## 5. Skill sequence

A structured literacy sequence built for older readers. Each world adds to everything before it.

| World | Pattern | Example words | Ability unlocked (ideas) |
|---|---|---|---|
| 1 | Short vowels, closed syllables (CVC) | map, sit, mud, hop, jet | Dash |
| 2 | Consonant blends and digraphs (sh, ch, th, wh, ck, ng) | ship, chest, thump, crash, string | Grapple hook |
| 3 | Silent e (VCe) | make, ride, stone, cube | Swim |
| 4 | Vowel teams (ai, ay, ee, ea, oa, ow, oi, oy, ou) | rain, steam, float, coin, cloud | Glide |
| 5 | R-controlled vowels (ar, er, ir, or, ur) | storm, shark, burst, thirst | Fire breath |
| 6 | Syllable division and open syllables, consonant-le (VC/CV, V/CV, -ble, -tle) | basket, robot, tiger, candle, puzzle | Wall climb |
| 7 | Prefixes, suffixes and roots (un-, re-, pre-, -tion, -ment, -ful; port, struct, ject) | unlock, rebuild, motion, transport, construction | Teleport |
| 8 | Fluent reading of full passages; prosody and expression | Mixed text using all patterns | Final form |

**World 1 level ramp (decided by Claude, Nov 21):** Level 1 short a and i only (two vowels far apart in sound). Level 2 adds short o (a/o is a hard pair for Spanish speakers). Level 3 adds short e (i/e is the hardest pair). Level 4 adds short u. Level 5 mixes all five with more runes. Boss: short phrases and a short passage made only of World 1 words and heart words. Every later world follows the same shape: introduce the new pattern in small steps, then mix it with everything before.

**Level ramp for every world (decided by Claude, Session 12; Mr. Scott agreed):** Levels bring in the new pattern a little at a time, the last regular level mixes it with everything before, and the boss is a fluency check on connected text. Rune share grows from about a quarter to about a third inside each world. Worlds 4 and 7 carry the most patterns, so they get 7 levels plus the boss instead of 5 (52 levels in all). Eight worlds stay: two longer worlds reuse their map, creatures and defenders, while a ninth world would cost several build sessions.

| World | L1 | L2 | L3 | L4 | L5 | L6 | L7 | Boss |
|---|---|---|---|---|---|---|---|---|
| 1 Short vowels | a, i | + o | + e | + u | all mixed | | | Phrases, short passage |
| 2 Blends and digraphs | sh, ch, th | wh, ck, ng, nk | l and r blends (flag, crab) | s blends, final blends (spin, best) | 3-letter blends, tch, floss ff ll ss, mixed | | | Sentences |
| 3 Silent e | a_e, i_e | o_e | u_e, e_e | pairs: hop/hope, cap/cape | with blends, soft c and g (ice, page), mixed | | | Short paragraph |
| 4 Vowel teams | ee, ea | ai, ay | oa, ow (snow) | oi, oy | ou, ow (cow) | oo (moon, book), ew | aw, au, all mixed | Paragraph |
| 5 R-controlled | ar | or, ore | er, ir, ur | air, are, ear (bear) | all mixed | | | Longer paragraph |
| 6 Syllables | compound words | VC/CV (basket) | open V/CV (robot) and flexing (camel) | consonant-le (candle) | long words with teams and r-control, 3 syllables | | | Story passage with questions |
| 7 Word parts | -s, -es, -ed (3 sounds), -ing | doubling and drop e (hopping, baking) | -er, -est, -ly, -ful, -less, -ness | un-, re-, pre-, dis-, mis- | -tion, -sion | -ment, -able | roots port, struct, ject, rupt, spect | Passage with vocabulary questions |
| 8 Fluency | phrase reading | punctuation | dialogue and expression | short timed passages | longer passages with questions | | | Final boss |

**Levels 4 and 5 (built Session 17, Claude's call):** Level 4 (Wisp Hollow) brings in short u with all five vowel locks, rune share 30%. Level 5 (Old Watch Ruins) mixes all five with runes at 35% and a longer trail. To keep words fresh across five levels, World 1 gained hug, jug, tub and gum (short u) and four runes: baf, jat (short a), fep (short e), kib (short i). Every rift lock still needs 9 of the last 10 reads; a student's earlier reads of a, i, o and e carry in from Levels 1 to 3.

**World 1 word rules (built in M2):** three letters, consonant + short vowel + consonant. No final r, w or y (they change the vowel), no c or g before e or i (soft sounds), and final blends like "bend" wait for World 2. Words live in `game/data/world1.json`.

**Heart words:** each world allows a small list of high-frequency irregular words (for example: the, was, said, of, to, you, they, were). Heart words are taught directly and stored in `game/data/heart-words.json`.

**Studio build word rules (Claude, Nov 27, Test 9):** the AI Studio build is now the main build, and its word lists live in `src/data/level1.ts`. Its World 1 order is Level 1 a and i, Level 2 o and u, Level 3 e and i, Levels 4 and 5 all five mixed. Claude keeps that order (it plays, and each vowel still gets its own lock). Its World 2 covers sh, ch, th, wh, ck and the blends bl, cl, fr, gr, sp, st, nd, mp; ng, nk, tch, floss and the other blends are still to be placed (CHECKLIST Step 8). Rules for every level:
- Tap choices are heard, not read. A choice never sounds like its word (sun and son), never sounds like a crude or hurtful word, and never pairs short i with short e before m or n (pin and pen sound alike in the Gulf Coast pin-pen merger).
- In the level that teaches e versus i, target words avoid e before m or n, so the contrast is fair for merged speakers. Later mixed levels may use them (pen, ten) with choices that are not i.
- Runes follow real spelling: no single v at the end.
- New words and choices use words that already have a clip in the Studio word sprite, or get one recorded in Leda's voice.
- Check: `tools/studio-tests/word_check.py` (see its README) must show 0 flags before a level ships.

**World 3 Level 2: Stonewatch Pass (Claude, Nov 28, prompt S-20):** new lock o_e (long o with silent e); a_e and i_e from Level 1 come back as review locks, following the plan's "+ o_e" step. Rune share 0.28 (Level 1 was 0.25). Correction (Nov 29): the Studio build keeps lock progress per level, so a_e and i_e start at 0/9 in Level 2 and must be shown again. Kept on purpose: it makes Level 2 a real review, and 7 minimum waves of about 7 words each leave room for all three locks.
- 14 o_e words: home, hope, note, rope, robe, code, zone, joke, vote, pole, stone, spoke, froze, chose. 3 a_e review: gate, name, tape. 3 i_e review: time, kite, ride.
- 6 o_e runes: zote, vope, fobe, jome, dobe, tobe. Review runes: bape, zime.
- Choices: where possible one choice is the short o word without the e (hop for hope, not for note, rob for robe, cod for code), so the silent e rule is what the student has to hear; the other choice changes the vowel.
- Consonants used: only what the Studio taught (single consonants, sh, ch, th, wh, ck, bl, cl, fr, gr, sp, st). No sm, br, dr, gl, sl, thr or qu yet.
- Left out on purpose: o_e words that break the rule (come, some, done, gone, none, love, dove, shove, move, lose, whose); close (two pronunciations); shone (says it two ways); hose (sounds like a crude word); bone, hole, dope, coke, woke (slang); vape as a choice.
- Check: word_check.py on the dump plus this list showed 0 flags (Nov 28). 33 new clips (14 words, 4 short o choices, 6 runes, 9 rune choices) plus snd:o_e, recorded in Leda's voice from IPA given in S-20.

**World 3 Level 3: Skyreach Bridge (Claude, Dec 3, prompts S-64 and S-65):** new locks u_e and e_e. a_e, i_e and o_e come back as six review words with no lock, so the two new sounds get most of the reads. Rune share 0.30.
- Long u has two sounds and both are taught here, because real words need both: /yoo/ after b, c, f, h, m, p, v and at the start (cube, cute, mule, mute, fuse, fume, use) and /oo/ after t, d, r (tube, tune, dune, rude, rule, dude). One spelling, one lock. Each /oo/ word sets vowelSound 'u_e_oo', so its vowel tile, Slow blend and rule card play /oo/ with key word "rule"; /yoo/ words play /yoo/ with key word "cube". The rule card for /oo/ says: "With a silent e at the end, u can also say oo, like in rule." Speech checking accepts the vowel u for both.
- Long e (e_e) is rare in one-syllable words (most e_e words have two syllables: compete, delete, which wait for World 6). Real words: these, theme. The lock leans on runes on purpose: zede, kete, vede, zeme, tepe. Reading a made-up e_e word is the same decoding job, and e_e reads land at about 23% of words, close to u_e's share once u_e is sealed and the Forge focuses on open locks.
- 13 u_e words, 2 e_e words, 6 review (cake, bike, gate, time, hope, stone). Runes: pume, vune, hube (/yoo/), rupe (/oo/), and the five e_e runes.
- Choices: one choice is the short vowel partner when it is a word or a fair sound (cub for cube, cut for cute, tub for tube, them for theme, zed for zede); the other changes the vowel, often to another silent e sound (tone for tune, role for rule, those for these, ripe for rupe).
- Left out on purpose: eve (vowel start plus no fair choice), Pete and Steve (names), here and were (r after the vowel), scene and gene (soft c and g wait for Level 5), flute, prune, brute and plume (fl, pr, br, pl not taught yet), June and Luke (names), cure (r-controlled), huge (soft g), lube and nuke (classroom safety), dupe and nube-like runes that sound like slang. Runes that sound like real words were dropped: teme (team), bede (bead), dume (doom), lume (loom).
- Code needed first (S-64): silent e checking now includes e and vowel-first words (use), never counts r, w or y as the consonant before the final e, catches "them" for "theme", and plays each word's own vowel sound.
- Check: word_check.py on the dump plus this list shows 0 flags (Dec 3, tools/studio-tests/w3l3_list.py). 47 new clips (14 words, 8 choices, 9 runes, 13 rune choices, 3 sounds) plus one rule line; sounds in docs/word-ipa.json.

**Decodability checker:** `tools/check_decodable.py` checks every word and passage against the patterns taught so far plus allowed heart words, and flags anything that does not fit. All new content must pass it.

**Word plan for W3-L4 to W8-L5 (Claude, Dec 6, 2026; full plan in `docs/WORD-PLAN.md`, data in `docs/word-plan.json`):**
- Worlds 4 to 8 have 4 levels plus a boss (Power Plan, `plannedLevels.ts`), so the 7-level rows for Worlds 4 and 7 in the table above are packed into 4 levels. Nothing is dropped. The plan replaces the table rows for every unbuilt level:

| Level | Locks | Taught with no lock | Rune share |
|---|---|---|---|
| W3-L4 Mistveil Gorge | ng, nk, tch, floss (ff ll ss zz) | end blends nt ft lt lk lp lf ld pt ct sk xt | 0.32 |
| W3-L5 The Silver Crown | soft c, soft g (incl. dge), three-letter blends, long vowel with no e (kind, old) | br cr dr tr pr gl pl sl sm sn sw sk sc fl tw qu; e after another sound (voice, large) | 0.33 |
| W3 boss | a_e, i_e, o_e, u_e | | 0.30 |
| W4-L1 Saltglass Shore | ee, ea, ai, ay | | 0.25 |
| W4-L2 The Mirror Shoals | igh, oa, ow (snow and cow), ou | | 0.28 |
| W4-L3 Siren Reef | oi, oy, aw, au | kn, wr | 0.30 |
| W4-L4 Barnacle Wreck | oo (moon and book), ew, ue | ea says short e (head) | 0.32 |
| W4 boss The Leviathan Deep | ea, ow, oo (the two-sound teams) | | 0.30 |
| W5-L1 Cinder Gate | ar, or | | 0.25 |
| W5-L2 Lava Steps | er, ir, ur | | 0.28 |
| W5-L3 Obsidian Hall | ore, oar, w rule (want, war, word) | | 0.30 |
| W5-L4 Charger Ridge | air, are, ear (near), eer | | 0.32 |
| W5 boss Titan Forge | ar, or, er, air | | 0.30 |
| W6-L1 Skyport Docks | compound words, VC/CV | two-syllable words | 0.25 |
| W6-L2 Hangar Nine | open V/CV, flex VC/V, y says long i, y says long e | | 0.15 |
| W6-L3 Cloud Deck | consonant-le, three middle consonants (hun-dred) | | 0.15 |
| W6-L4 Storm Gantry | three or more syllables, V/V (li-on) | | 0.32 |
| W6 boss Overlord Spire | VC/CV, open, consonant-le, three syllables | | 0.30 |
| W7-L1 Vault Gate | -s/-es, -ed (three sounds), -ing | doubling, drop e | 0.25 |
| W7-L2 Rune Hall | -er/-est, -ly, -ful/-less, -ness/-ment | y to i | 0.15 (section 34; the Dec 6 draft had 0.28) |
| W7-L3 Gilded Crypt | un-, re-, pre-, dis-/mis- | | 0.30 |
| W7-L4 Shifting Sands | -tion/-sion, -ture, -able/-ible, Latin roots (port, struct, ject, rupt, spect, dict, tract, form); graph and ph moved to W8-L2 (section 33); pool and tiles in section 36 | | 0.15 |
| W7 boss Keeper Throne | review: -ed, -ly, re-, -tion/-sion (one lock for each World 7 level) | | 0.15 |
| W8-L1 | Latin prefixes con-/com-, in-/im-, ex-/sub-, inter-/trans- (section 38); phrase cards | all patterns | 0.15 |
| W8-L2 | Greek parts bio, geo, tele, photo, micro, auto, graph, -ology, -meter; ph; ch says k (section 33); phrase reading | all patterns | 0.15 |
| W8-L3 Hydra Pools | sentence cards: whole sentences with their marks (period, comma, question mark, exclamation mark, quotation marks); four locks that mix the W8-L1 and L2 word parts (section 40) | all patterns | 0.15 |
| W8-L4 | passage cards (three sentences, read three times); four locks, each a Latin pair with a Greek pair: con-, com-, tele-, auto- / in-, im-, photo-, micro- / ex-, sub-, bio-, geo- / inter-, trans-, graph, -meter (section 41) | all patterns | 0.15 |

**Made-up word share for Worlds 6 and 7 (Claude, Dec 17, 2026; replaces the Rune share column above for those two worlds):** about 0.15 in every W6 and W7 level and boss. Worlds 1 to 5 keep their shares. Reasons: (1) runes earn their place where real words may be known by sight, which is true of short one-syllable words and much less true of multisyllable and prefix or suffix words for these students; (2) real words build meaning and spelling memory, which matters most for emergent bilingual students; (3) made-up words with several syllables or word parts have no single right reading, so neither the mic nor a tap choice can judge them fairly. Mr. Scott's Dec 17 mic test and the robot voice pilot showed the mic is weakest on runes. Any rune the mic cannot judge becomes tap-only or is replaced, decided after the robot voice run. `docs/word-plan.json` and the pool size rule (runes needed = 49 x rune share x 1.4) follow this at each level's brief.
| W8 boss Heart of the Rift | four locks, one for each way to read a long word: beats (World 6), endings and prefixes (World 7), Latin parts, Greek parts (World 8); story cards and the last Seal (section 43) | all patterns | 0.10 |

- **Leftover World 2 patterns (CHECKLIST Step 8):** W3-L4 takes ng, nk, tch and floss as locks plus the other end blends; W3-L5 takes three-letter blends as a lock plus the other start blends. Both live on short-vowel or silent e words, so W3-L4 becomes a short-versus-long level: silent e words return as review with no lock, and their tap choice is the short partner (hope: hop). This replaces the WORLD3-PLAN.md draft locks for W3-L4 and W3-L5.
- **W3-L4 Mistveil Gorge word list (Claude, Dec 6, S-101 and S-102):** 62 real words (12 ng, 12 nk, 12 tch, 14 ff ll ss, 5 other end blends, mist, and 6 silent e review words) and 24 runes. length was dropped after testing (Dec 6, S-105): Azure accepts "lenth" for it, and many students say it that way, so neither speak mode nor the lenth tap choice could judge it fairly. Locks: ng, nk, tch and floss. Every silent e review word keeps its short partner as the first tap choice, so the short-versus-long contrast is heard. The 18 Spanish swap sets are all used. Tools: tools/studio-tests/w3l4_list.py.
- **W6-L1 Skyport Docks and syllable tiles (Claude, Dec 17, 2026, W6-L1 brief section 10):** the first two-syllable words. Locks compound and VC/CV; pool of 64 real words and 12 runes at made-up word share 0.15 (`tools/power-plan/step9w6l1/mkpool.py`, 0 flags). Decisions:
  - **Tiles are syllables** from World 6 on. Tapping a tile plays the syllable (read alone with its short vowel); Slow blend reads syllable, syllable, word (scoop and blend). The target is the split, marked between the tiles.
  - **Flexing:** students read each syllable with a short vowel, then say the word the way they know it (button, common). The VC/CV rule card says so.
  - **Speech:** a two-syllable real word is checked as the whole word; the relaxed second vowel and natural stress are accepted; reading only the first syllable is a miss.
  - **Runes in World 6 are closed + closed and tap only** (noSpeak). This settles the Dec 17 "tap only or replaced" question for World 6: a made-up two-syllable word has no dictionary pronunciation for the speech service. World 7 decides its own at its brief.
  - **Tap choices for two-syllable words:** one choice changes the stressed syllable's vowel, the other a consonant at the split; never a choice that differs only in the relaxed vowel.
  - Dropped from the Dec 6 draft: mountain, captain, success, respect, effect (first or second syllable not a clear closed short vowel), rainbow (bow says two ways) and others to trim; playground split play-ground.
- **Also placed** (missing from the table): long vowels with no e (kind, wild, old, most, troll) in W3-L5, igh in W4-L2, kn and wr in W4-L3, y as a vowel in W6-L2, ph in W7-L4, and the w rule in W5-L3.
- **W4-L4 Barnacle Wreck word list (Claude, Dec 12, S-186 and S-188):** 60 real words (oo 28: 17 moon sound, 11 book sound; ew 13; ue 7; ea as in head 12, taught with no lock) and 24 runes (oo 7, ew 2, ue 3, review oa 4, ai 4, oi 4). Locks oo, ew, ue. Rune share 0.32. Tools: tools/studio-tests/w4l4_list.py, 0 flags.
  - **Sounds reuse World 3's long u clips.** Each word's vowelSound names the clip its team tile plays: u_e_oo (the moon sound, as in rule) for moon-sound oo words, most ew and ue words and every oo rune; u_e (yoo, as in cube) for few, cue and hue; a new key oo_book (clip snd:oo_book) for the book sound; e (short e) for the ea words. This replaces the brief's new key ew_yoo: the yoo clip already exists, so one new sound clip is enough.
  - **Rule cards:** oo teaches both sounds and "try one sound; if it is not a word you know, try the other" (like ow). ew and ue each say oo, sometimes yoo, and where the spelling goes (ew usually at the end, ue at the end). ea_short is its own card ("ea can also say short e, like in head", then the same flexing line); the long ea card is unchanged.
  - **Speech:** oo accepts either oo sound (the brief's reasons: students' own speech, Azure's weak split of the two, and Spanish has no book sound); long o and short o miss. ew and ue accept oo or yoo. ea_short wants short e; long e misses. Before m or n (meant), the existing pin/pen allowance also lets a raised vowel pass, as for every short e word.
  - **Tap choices:** near choice is the long o reading in the same frame (oa, o_e, ow or oe spellings: moon/mon is short o; few/fow, new/now say ow), far choice another vowel; never a second oo spelling, except the required b/v swaps (vook, voot, vloom, vooth). ea words: near is the ee spelling (head/heed), far a short a or i. Swapped during the check: hue/hoe (blocked word), took/toke and cook/coak (drug slang sound-alikes), moon/moan, wood/weed, meant/meent (sounds like mint, the pin/pen merger).
  - **Tiles:** health, wealth (l | th) and meant (n | t) split so every tile has a clip (the S-177 rule).
  - **Battle orders:** 48 (docs/W4-L4-ORDERS.md); keys and choices in tools/battle-orders/w4l4_orders.py, 0 flags; deck (sounds like a blocked word) and sign (not decodable yet) were swapped out of the choices.
- **Pool size:** every stand-in map uses 7 words a wave and at least 7 waves, so a level is at least 49 reads. Real words needed = 49 x (1 - rune share) x 1.4 and runes needed = 49 x rune share x 1.4 (40 percent spare for replays). That asks for 18 to 23 runes in Worlds 3 to 7, so each pool has at least that many. Each pool holds about 60 real words.
- **New tap rule:** no aw or au choice is paired with short o (cot and caught sound alike for many students), the same idea as the pin/pen rule.
- **Runes** never sound like a common real word (team for teme) and never hold a crude syllable. Runes with oo use the moon sound; there are no ow or ea runes, since those spellings have two sounds.
- **Heart words** per world are in `tools/word_plan/levels.py` and the plan. A heart word that is already decodable when its world starts is a pattern word instead (the checker flags it).
- **No timer:** the old W8 "short timed passages" row is repeated reading of short passages with words correct per minute shown, never a countdown.
- **Check:** `tools/check_decodable.py --plan docs/word-plan.json` (shared analyzer `tools/phonics.py` with the CMU Pronouncing Dictionary, so the vowel and consonant sounds must match the spelling rule) and `tools/studio-tests/word_check.py` on the Studio dump plus the plan. Both show 0 flags (Dec 6). Each level's final list, tap choices and clips come with its word-list prompt.

### 5.1 Mastery

**Rift locks (built in Session 6, decided by Claude):** a lock fills from the student's last 10 reads of that pattern, counting only reads that are right on the first try with no speaker help. 9 of the last 10 fills it (90%). Runes count toward their vowel's lock, since they are pure decoding. The count uses the student's whole history on the device, so a lost level still moves the locks forward, and a pattern mastered in one level stays mastered in the next unless new misses pull it down. Settings per level: `mastery`, `minWaves`, `endless` and `finalBoost` in `game/data/levels-w1.json`. Simulated players: 90% readers close the rift in about 4 to 9 waves; a reader who never reaches 90% falls around wave 13 (about 15 minutes), which ends the session with a summary of what to practice.

**Final wave message (Session 9, Mr. Scott):** each level keeps its minimum waves (3, 3, 4) even when every lock is full. When the locks fill, or are already full at the start, the game says which wave will be the final one ("Hold out until the final wave: wave 3"), and the wave counter reads "Wave 1 of 3". When the next wave is the final one, it says so.

**Locks hold once full (Session 9, decided by Claude):** during one try at a level, a lock that has filled stays full even if a later miss drops the last 10 below 9. The student showed mastery; the end screen still shows the real last 10 reads, and the next try starts from the real record. Without this, a strong reader had to hold 3 or 4 patterns at 9 of 10 at the same moment, and Level 3 ran past 20 minutes. Simulated 90% readers with locks that hold: Level 2 wins in 6 to 11 minutes, Level 3 in 7 to 11 minutes. 80% readers usually win Level 2 and fall around wave 15 on Level 3, which ends with a practice summary.

**Lock rule and level length on Easy and Normal (Claude, Dec 13: finding; rule set in S-195):** in the Studio build every level uses one lock rule on every difficulty: the last 6 to 11 first tries of a pattern, with 83 to 91% right (`mastery` in `src/data/level1.ts`). Locks also start empty at every start (Nov 30), so the Session 6 safety net ("a lost level still moves the locks forward") is gone. Rough model (`tools/difficulty/lock_length.py`, flat reader, 5 locks): with 6 of 7, a reader at 4 in 10 right needs about 1,200 words to close every lock, at 6 in 10 about 200, at 8 in 10 about 70; with 9 of 10, 6 in 10 needs about 700. Mr. Scott's Easy plays (61% and 69% right) ran 98 and 112 words. The Lab hides this because its reader gains 5 points every wave (40% at Wave 1, 90% by Wave 11).

Decided (Claude with Mr. Scott, Dec 13, replaces the count-based idea from earlier the same day): locks keep asking for accuracy on every difficulty, because a lock that fills on effort alone pushes a student past a sound they have not learned. On Easy (and, more lightly, Normal) the Forge gives the student more practice on what is missing:
- From the first word of the level, most words come from open locks, weighted toward the lock with the most recent misses. Today the Forge does this for only 75% of words, and only after at least one lock has closed (RuneForgePanel.tsx, the "focus 75% of words" block).
- A missed word comes back within a few words, after the support (sound tiles, slow blend, rule card).
- The Easy accuracy bar may drop a little from today's 83 to 91% so it is reachable for a student who is learning the sound. It still asks for clear accuracy, never a count of tries.
- Target (Mr. Scott): an Easy level takes his weakest readers under 15 minutes. S-195 sets the focus share and the Easy bar with the Lab (a flat reader, no gain across waves), Mr. Scott (Dec 13): at about 15 minutes with a lock still open, the student keeps playing; the level goes on with focused words until they win or the Anchor falls. No cutoff and no timer on reading.
The 90% mastery record in the progress data and the teacher view does not change.

**Numbers set (Claude, Dec 13, S-195, studio-code/S-195):**
- Easy lock (changed by S-196, Dec 13, after Mr. Scott's play): 80% of the level's own window, rounded up (8 of 10, 9 of 11), never more than the level's own rule, so short-window levels (5 of 6, 6 of 7, 7 of 8) keep their rule. S-195 first set 5 of 7; Mr. Scott then read Mistveil Gorge Easy at 52% and closed every lock by lucky runs. He decided length is not a target ("until they get it"), so the bar went up. With a window of 10 the lock and the report's "Now" (last 10 reads) agree. Normal, Hard and Expert keep each level's own rule. Comeback reads count like any read.
- Word focus: Easy 85% of words from the open locks, Normal 75%, both from the first word, picking the open lock with weight 1 plus its misses in the current window. Hard and Expert unchanged (75%, after a lock closes).
- Missed word (wrong first try, or read after help): comes back after 3 other words, at most twice per battle, on Easy and Normal. Hard and Expert keep the old practice queue.
- Why the S-195 numbers (5 of 7, now replaced): with the real word lists and a flat reader, a 60% reader closes every Easy lock in at most 60 words median (84 at the 90th percentile) on every level; a 50% reader in at most 94 median. At about 9 seconds a word, 15 minutes is about 100 words, and the minimum waves already take 35 to 50 words. A 6 of 8 bar (75%) put the 90th percentile over 100 words on five-lock levels. Model: tools/difficulty/easy_focus.py and studio-code/S-195/s195.test.mts (LENGTH=1).
- The Lab robot uses the same code (src/lib/lockRule.ts), robot v3.0; Hard and Expert Lab numbers are unchanged seed by seed.

- A pattern is mastered when the student reads pattern words with about 90% accuracy across at least two separate play sessions.
- Missed words come back more often (spaced review). Mastered words still appear occasionally so skills stay sharp.
- Earlier patterns keep appearing in later worlds as review.

### 5.2 Placement

The opening mission doubles as a placement check. It quickly samples each world's pattern with real words and runes, then opens the worlds the student has already mastered. The student sees it as a tutorial mission, never a test.

**Boot Camp (designed by Claude, November 26; Mr. Scott approved. His Gemini version has a similar boot camp; this design adds to it, so build from this one):** a level before Level 1 that finds each student's starting world in 8 to 12 minutes without feeling like a test.

- **One short drill per world, in skill order.** Each drill is 4 real words and 2 runes for that world's pattern (section 5 table). Runes carry the most weight because they show real decoding; a real word can be known by sight.
- **Climb until they slip, then stop.** Start with World 1 (mixed short vowels). Passing a drill means 5 of 6 right on the first try, including at least one rune. Pass and the next world's drill begins. The first world not passed is the starting world. Two misses in a row ends a drill early (standard discontinue rule), so a struggling reader is done in about 3 minutes and never sees words far above their level.
- **Place lower when in doubt.** A bare pass (exactly 5 of 6, or a pass made in tap mode) starts the student at that world's last level as review instead of skipping it. Placing a little low costs a few easy minutes; placing too high costs a frustrated student who quits.
- **Guessing control.** Boot Camp uses 4 tap choices (3 elsewhere) and counts first tries only. Speak mode is used when the mic and checker are up.
- **Hearing counts as help.** The speaker works on every word (hard rule), but a word read after tapping the speaker does not count toward passing.
- **No timers.** Speed is never scored.
- **Feel:** the Rift Warden's training range. Each drill is a firing lane; every correct read fires at a target or a rift creature. Every answer, even a miss, earns crystals and rank progress (Recruit, Runner, Veteran). No fail screen. It ends with a rank and an assignment ("Report to the Sunken Foundry"), never a level number or grade.
- **What it sets:** the starting world (earlier worlds open as bonus missions); rift locks for passed patterns start partly filled (about 6 of 10), so mastery is still shown in play.
- **Self-correcting:** if a student is under 70% first try across the first two levels of the placed world, the game quietly offers a supply run back one world.
- **Teacher control:** Teacher settings can override the starting world or rerun Boot Camp. The result (each drill's score, the starting world and the date) feeds the teacher note and the Starting level line in reports (12.2).
- **Content:** drill words follow the decodability checker like any level. AI Studio may draft drill word lists through a work order; Claude checks and picks the final set.

### 5.3 Comprehension strand (added Nov 21)

Decoding and fluency are needed for comprehension but do not finish the job (the Simple View of Reading: decoding times language comprehension). So meaning runs alongside the decoding sequence, always using only words the student can already decode plus heart words:

| Worlds | Comprehension work | Where it shows up in the game |
|---|---|---|
| 1 to 3 | Word meaning: match a word to a picture or a short meaning; Spanish meanings and cognates | Forge "meaning runes" that pay a bonus |
| 3 to 5 | Sentence meaning: read a short sentence, pick the picture or action it describes; who did what | Battle orders (from W3-L5): a decodable order read in the Forge pays crystals plus a cosmetic |
| 5 to 7 | Short paragraphs: main idea, sequence, cause and effect, inference | Scout reports between waves warn what is coming; reading them right tells you which defenders to build |
| 6 to 8 | Longer story passages with questions on why and how | Rift Seal passages carry the story; 2 or 3 questions after the seal give a power bonus |
| 8 | Mixed connected text near the student's goal level, with vocabulary from roots and affixes | Final world story and boss seals |

The story itself (lore scrolls, character messages, boss taunts) is written in decodable text for each world, so reading pays off in the plot, too. Comprehension accuracy is recorded by question type (main idea, inference, sequence) for teacher reports.

**Fluency and comprehension checks (Mr. Scott's decisions, Dec 6, 2026):** none of these change the battle, so the balance models stay as they are. Each pays crystals that the Lab counts as a fixed number of word reads.
- **Battle orders** start at W3-L5. The sentence uses only patterns taught by then plus heart words ("Freeze" waits for W4-L1, "Slow" for W4-L2; verb and noun banks are in `docs/WORD-PLAN.md`). Reward: crystals plus cosmetics (order patches and skins). No battlefield effect and no banked button.
- **Battle order check (Claude, Dec 10, S-146).** The student reads the order (every word can be tapped to hear), taps Ready, and the order comes back with one word hidden and three choices. The hidden word is the place, the target or a lock-pattern word; the wrong choices are the same kind of word, sound-alikes where possible (bridge, ridge, ledge), all taken from the same bank so they decode and have clips. Right first try pays 1.5 words (27 with the mic on, 18 in Tap only); a miss pays the help share (5); Expert gets a second try (9). No timer. The Rift Seal and boss orders come with the boss level's brief; until then Stormspire Keep reviews the W3-L5 bank.
- **Battle order choices (Claude, Dec 24, S-413; replaces "sound-alikes where possible").** All three choices must fit the words next to the blank (same kind of word, plain sense), so a student has to read the order. The answer appears once on the card, "a" or "an" never rules a choice out, and a stock line ("Short on cash?") hides a different word in different levels. A sound-alike is welcome only when it fits. Check a new bank by covering all but two words on each side of the blank.
- **Rift Seal questions (Claude, Dec 24, S-414).** The tap path has to show that the passage was read, so its rule is stricter than for battle orders: all three choices fit the whole sentence, and at least one wrong choice is as natural as the answer. The answer is never in the title (it stays on screen) or in an earlier question's sentence, shows once in its own, and is never decided by "a" or "an". A wrong choice is never a near synonym of the answer (steel for metal). Check a new Seal by giving a blind reader the sentences without the passage: about 1 in 3 right is the goal.
- **Scout reports** start at W5-L2. They list the creature types in the next wave, give no tower hint, and are the same on every difficulty. Length grows by world: W5 1 to 2 sentences, W6 2 to 3, W7 and W8 3 to 4. One question follows; its type rotates by world: W5 detail (which creature comes first), W6 sequence, W7 cause and effect, W8 inference.
- **Rift Seal reading paths (Claude, Dec 10, W3-L6 brief).** Mic on: the passage is read aloud one sentence at a time and scored with the speech worker's `/passage` check (words right, WCPM, personal best; Read it again pays nothing more). Tap only or no mic: the student reads the passage (every word can be tapped), taps Done, and one sentence returns with a word missing and three choices, the battle order check; right first try counts as a full read. Pay 5 words once in World 3; under 75% right or a wrong tap pays the help share. The W3 Seal text says "at the gate" (the boss map has no bridge). Stormspire Keep's order bank: 33 boss orders (two changed for the map: "Take the gate. Hold the ledge." and "Use flame on the witch."), one new ("Strike the witch, then the boss."), and the 13 best W3-L5 orders; "boss" stays because "Frostfang" (two syllables) and "Wyrm" do not decode in World 3. Prewrite (Dec 10, S-149, S-153): the reused W3-L5 orders are 2, 3, 9, 11, 13, 14, 20, 26, 27, 28, 36, 38, 44 (two that named a bridge were swapped out). The result shows the first read aloud as the baseline with each later read beside it (Mr. Scott, Dec 10), plus "New personal best!". Missed words show in amber, never red, and go to Words to practice. The Mega blast for a first read at 90% (section 7) is not built in S-153.
- **Seal reading speed shown to students (Mr. Scott, Dec 10).** Words correct per minute shows on the student's screen after a Seal read aloud: the first read is the baseline and every later read (Read it again, and later Seals) shows beside it, with the change.
- **Rift Seals** start at the W3 boss level (a short Seal may be added to Worlds 1 and 2 later). See section 7 for length, timing and the Teacher setting.

---

## 6. The Rune Forge (where the reading happens)

Always on screen in a level, on the right side.

1. A word appears, big, in Lexend. Gold-edged **runes** are made-up words and pay double.
2. **Speak mode (the main way to play where the mic works):** the student just reads the word out loud. No choices to pick from, so no guessing, and saying the word is the real skill. It pays the most crystals. **Tap mode (always available):** three speaker buttons each say a word: the real one and two with a different vowel (sit, set, sat). The student picks the one that matches and presses Forge. Tap mode covers noisy rooms, shared headsets, shy students, no district mic approval, and anything the mic cannot check.
   - **Tap mode sound choices (Session 7, decided by Claude after Mr. Scott's playtest):** computer voices saying one short word blur close vowels, and on the Gulf Coast "pin" and "pen" sound the same (short i and short e merge before m and n). So the two wrong choices use vowels that sound far apart: for short a, i then u; for short i, a then u; for short e, o then u; for short o, i then e; for short u, i then e (o or a when a c or g start rules one out). Short i and short e are never paired before m or n; the checker enforces it. Close pairs (a/o, i/e) that DESIGN 5 targets for Spanish speakers get practiced in speak mode (M5), where the student says the word instead of telling two voices apart. Forge words are voiced at 25% slower with a short lead-in pause.
   - **Speak first setting (requested by Mr. Scott, Session 9; build in M5):** a setting "Speak first: 0, 1, 2 or 3 tries." At 1 to 3, each real word starts with only the mic button; the three tap choices stay hidden until the student has made that many voice attempts on that word, then they come back on their own. At 0, choices show right away (today's behavior). Rules, decided by Claude:
     - **Any real try counts,** right or wrong, and even if Chrome heard nothing it could match. A student with an accent or a quiet voice is never stuck behind the mic; the goal is to make them try to read it first, so the choices stop being a shortcut to guess.
     - **Runes skip it** (Chrome cannot check made-up words), so runes always show choices.
     - **Never required when the mic cannot work.** If the mic is blocked, missing, offline, or fails, choices show at once and the setting waits until the mic works again. This keeps the hard rule that tap mode always works.
     - **Student sets it; a teacher can lock it.** In Settings the student can change it unless a teacher has locked it. Teacher lock: a 4-digit teacher PIN set on the device (no student data, nothing leaves the device). A locked setting shows a lock icon and the student can still see the value. When teacher reports arrive (M10), a teacher can set it per student code from the Google Sheet.
     - Speaking first counts as a first-try read when the word is matched, for crystals and rift locks. If the student moves on to the choices after the speak tries, the read counts as a second try (half crystals, no lock credit), the same as a tap miss.
   - **Built in M5 (Session 10, decided by Claude):** a green **Say it** button (mic icon, M key) sits under the word for real words. One press listens for up to 5 seconds and stops as soon as the word is caught. Chrome's guesses (up to 5) are checked for the word on its own. Speak pays +15 on a clean first try (tap pays +10), half after a miss or the speaker. Speak misses work like tap misses: first miss breaks the word into letter tiles ("Say each sound, then say the word"); second miss plays "Listen, then say it" plus the word and lights the right tap choice. Game sound drops low while listening so it does not leak into the mic. If the mic is blocked, missing or offline, speak mode turns off for that visit, the choices show and the reason is said once; a passing mic test in Settings turns it back on. Nothing is recorded or saved: only whether the word matched.
   - **Same-sound spellings (Session 10 fix):** Chrome may type a word another way that sounds the same: "10" for ten, "when" for win, "son" for sun. Each word in `game/data/world1.json` can list these in `sayAlso`, and they count as a match. Add to it whenever a word that was read right keeps failing (Test mode shows what Chrome heard). Only true same-sound spellings go there, never a different vowel.
   - **Speak mode word rule (Session 10, decided by Claude after Mr. Scott's mic test):** words with short i or short e right before m or n (pin, pen, ten, win, him, hem) are tap only, like runes. Chrome heard the voice on these but returned no word, and in Gulf Coast speech the two vowels sound the same there, so no checker could fairly score them. A word can also be marked `"noSpeak": true` in the word list if Chrome keeps failing on it. Tap mode still teaches these words, and its wrong choices already avoid the i/e pair. When the Azure check is up (M5b, below) these words can be spoken again; the rule applies only when Chrome is the checker.
   - **Azure pronunciation check (M5b, Session 11, decided by Claude):** speak mode now uses Azure Pronunciation Assessment by default. The game records only the stretch where the student is talking (it stops 0.7 seconds after the voice stops, at most 5 seconds), sends it to the speech checker (a small Cloudflare Worker that holds the Azure key, `worker/`), and Azure scores each sound of the word. Chrome's recognizer listens at the same time as a backup. If the checker is blocked, offline, out of free hours, busy or slower than 4 seconds, the game uses what Chrome heard, so the student never has to say the word again. A busy or out-of-hours answer pauses Azure for 2 minutes; two other failures in a row turn it off for that visit. With Azure up, pin, pen, ten, win and the other short i or short e before m or n words can be spoken again. Runes can be spoken too (`spokenRunes` on in `game/data/speech.json`, Session 11): in Mr. Scott's test every rune passed when read right except "pid," which Azure reads as the abbreviation P-I-D. A rune like that is marked `"noSpeak": true` in `game/data/world1.json` and stays tap only. Watch for this when new runes are added: skip any rune that is also a common abbreviation or code. Chrome alone cannot check runes, so they go back to tap only whenever Azure is off. **Turned off in Session 17 (Mr. Scott):** runes are tap only again (`spokenRunes` false). Made-up words kept failing correct reads (fim, sut), and a rune now shows just the three sound buttons and Forge. **Teacher setting added (v0.16.2, Mr. Scott, Nov 22):** "Say it for runes" in Teacher settings, off by default, turns spoken runes back on for that device (Azure only). The fim and sut failures may have been the mic start-up clip found on Nov 22 (speaking right after Say it cuts the first sound). Nothing is saved: the recording is thrown away after the check.
   - **Azure scoring (Claude's reading call):** the vowel is the skill being checked, so it gets the strict check and the consonants get a lenient one, so an accent never fails a correct read. A word matches when (1) the vowel scores 60 or more and Azure does not hear a different short vowel instead (unless the vowel scores 80 or more), or Azure says the sound was closest to an accepted version of the right vowel; (2) the other sounds average 40 or more with none under 15; and (3) the word scores 45 or more (skipped when the vowel was an accepted version). Accepted versions: short i also takes /i/ (Spanish speakers say "ship" close to "sheep"; that is accent, not decoding), short u also takes the schwa, short o also takes /ɔ/ (cot/caught), and before m or n short i and short e count for each other (Gulf Coast pin/pen). Short a and short o, and short i and short e elsewhere, stay apart: those are the close pairs DESIGN 5 targets. **Spelling sets the vowel (Session 16):** for made-up runes Azure guesses a pronunciation and sometimes guesses a long vowel (Mr. Scott found "fim" failing about half the time on a correct read). The check now always uses the short vowel the spelling asks for; when Azure expected a different vowel, only what the vowel sounded most like counts. This also stops a wrong long-vowel read from passing on a rune Azure misguessed. All numbers live in `game/data/speech.json` and get tuned from Test mode readouts, which show each sound's score and what it sounded most like.
   - **Warm mic and free redo (Session 22, bug B2, Claude's call):** the mic took about half a second to start, so a student who read the instant Say it was pressed lost the first sound, and Azure then misjudged the whole word ("pin" read right scored first sound 30, vowel 21). Now the mic opens once and stays open between words. While no one is reading it keeps only the last third of a second (the pre-roll) and throws the rest away; nothing is recorded or sent until Say it is pressed. The clip sent to Azure starts a moment before the voice, reaching into the pre-roll when the student starts talking right away. The mic opens ahead of time only when the browser already has permission (no surprise prompt), and closes at level end, when the tab is hidden, and after 90 seconds with no reading. When it is not open yet, the button shows **Wait** (amber) until it is really recording, then **Listening** (red); a warm mic goes straight to Listening. **Free redo:** a miss where the first sound and the vowel both score low (under 45 and 60) is a timing collapse, which a clipped start causes and a real misread rarely does (students say the first sound clearly when they misread the vowel). The student gets "The checker missed that one. Say it again." once per word: no try counted, no rule card, streak and crystals kept. A second collapse on the same word counts as a normal try. Test mode shows "timing collapse" and "(free redo)" in the readout, and the "heard" line now shows Chrome's guess, since Azure scores sounds and never writes down words. Settings: `warmMic`, `warmIdleMs`, `score.collapseFirstMax`, `score.collapseVowelMax` in `game/data/speech.json`.
   - **Checker trouble is never the student's fault:** if the checker fails and nothing can judge the word, the game says "The checker missed that one" (say it again) or "Speak mode cannot check this word right now" (use the choices), and neither counts as a try.
   - **Pin/pen rule for speak mode:** before m or n, the short i and short e spellings both count as a match (say "pen," Chrome hears "pin"). That is Gulf Coast dialect, not a decoding error.
   - **Teacher settings (built in M5):** Settings has a **Teacher** button behind a 4-digit PIN made on first use (typed twice, kept on the device as a scrambled code). Inside: Speak first (0 to 3), Lock Speak first, Test mode, Change PIN, and Clear progress on this device (tap twice; clears levels, stars, locks and reading history, turns Test mode off, keeps settings and the PIN; added Session 15). A forgotten PIN can only be cleared by clearing the site's data on that device, which also clears progress (open question).
   - **Test mode (teacher settings, for Mr. Scott's testing):** opens every level and defender on the map so any level can be played. Plays still count toward the device's progress record. The map shows an orange "Test mode" tag while it is on.
   - **Limit:** Chrome's speech recognizer turns sounds into real words, so it cannot judge made-up runes and may hear "set" as "sit." Runes stay in tap mode until a pronunciation checker (Azure Pronunciation Assessment or an on-device model) is tested in M5.
3. **Every forge pays right away:** crystals fly from the Forge into the crystal counter with a sound.
   - Real word, first try: +10. Rune, first try: +20.
   - Hearing the word first (speaker on the word) or second try: 30% (real word 3, rune 6). Lowered from half in Session 15 so first-try accuracy matters more now that waves come from reading.
   - After the answer is shown: 2, so the student is never stuck.
4. **Streak meter:** first-try reads in a row fill 8 pips. A full meter is a **Mega Forge**: +100 crystals and a burst of light over the battlefield that hits every creature for 25 damage (built in M3, so a strong read streak is felt on the field).
5. **Hero charge:** forging also charges the hero's powers.
6. **Misses:** no lost crystals. Letter tiles with the vowel in gold, "Let's break it up," then try again. The word comes back sooner next time.
   - **Sound rule card (Session 17, Mr. Scott's request; content is Claude's call):** after the first miss on a word (tap or speak; not when the mic heard nothing, and not during an overheat cooldown), a card covers the screen and the battle holds still. It cannot be closed until the voice finishes; then **Got it** (or Enter) closes it and **Hear it again** replays it. Full card the first time a vowel is missed in a level: the rule ("One vowel, closed in by a consonant, says its short sound."), the key word row, then the word blended sound by sound with each letter lighting up, then the whole word. **Key word row (v0.16.0, November 22 plan item 2):** the old line "a says /ă/ like ax" read as one confusing sentence. Now it is three boxes: the vowel in a gold tile, its sound (/ă/), and a box labeled KEY WORD with the key word in letter tiles and its vowel lit gold. Spoken as "/ă/, as in at." **Short card:** later misses of that vowel in the same level show only the word as letter tiles, each sound, then the whole word ("f, o, g, fog"), about 3 to 4 seconds. A **Show the rule** button on the short card opens the full card at any time (counted as `ruleShow`). Time limit from Mr. Scott: 7 or 8 seconds for the full card; the clips are trimmed of Azure's silence and preloaded. Key words are closed syllables the student can decode, chosen so the vowel sound is easy to hear: at, jet, it, on, up (`rules` in `world1.json`, checked by the decodability checker). "at" and "on" replaced "ax" and "ox" in v0.16.0: they start with the vowel and every student knows them. Letter sounds are voiced from IPA as `snd:` clips; if a clip is missing the game stays silent for that letter rather than saying its name. The second miss still lights the right choice. Each card is counted (`rule-a` and so on) for teacher reports. Later worlds add their own `rules` block (silent e, vowel teams) with no new code. Planned upgrade: in speak mode, name the vowel the student actually said.
7. **Recent forges list:** the last few words with what each one earned, so students see the reward and the words again.

**No timers on reading, even in battle.** The battle never waits on a timer to read a word, and Pause is always one tap away; the Forge stays open while paused. Students with extended time (and anyone who turns on Focus in Settings) get slow motion. **Built in M3:** Focus in Settings runs the whole battle at half speed (a word is always up in the Forge).

**Guessing (same rule as Mr. Scott's other games):** 3 wrong in a row that are each very fast, or 3 wrong in a row on the same button position. The Forge cools down for 5 seconds the first time and 10 seconds after that ("The forge is overheating. Read each one."). Correct answers are never flagged.

**Keyboard (built in M3):** 1, 2, 3 pick a sound; Enter or F forges; H hears the word; S starts the next wave; P or Esc pauses; after picking a defender, arrow keys move between glowing spots and Enter builds.

**Waves from reading (decided by Mr. Scott, Nov 21; built in Session 15):** waves come from reading instead of the Start wave button, so a student cannot stockpile crystals by forging as long as they like between waves.
- A wave comes every 10 finished words (World 1) or 10 finished cards (World 8), set per level as `waveEvery` in `game/data/levels-w1.json`. Only finished items count (a word forged or a card answered, after any number of tries), so guessing never brings waves faster.
- Items finished during a wave count toward the next one. If the count fills during a wave, that wave is banked and comes as soon as the field is clear, after a 3 second breath (Claude's call: waves line up one after another instead of piling on top of each other, so reading fast is never punished, and every student faces the same waves for the same reading). If the count fills between waves, the wave comes after 1.5 seconds (first wave) or 3 seconds. The breath runs on game time, so Pause and Focus stretch it.
- **Start wave** stays as an early call. It brings the wave the student was reading toward, so the count starts over at 0. It shows only between waves while no wave is already on its way.
- **Counter:** the top bar shows "Next wave in 7 words" (or cards) beside Start wave; tap it to hear it. When a wave is earned it says "Next wave coming!", or "Wave 3 comes next" during a wave. The Pause button is icon only so the bar fits beside the Forge. Pause also stops the music (Mr. Scott, Session 15).
- Still untimed: a student who stops reading is never attacked. Waves come from reading, never from a clock.
- Story levels: finishing the Rift Seal brings the final wave right away (the Seal is the level's big read). World 1 levels: once every lock is full and the minimum waves are done, the next earned (or called) wave is the final one.

**Income balance:** crystals come only from the Forge. Defeated creatures drop shards, but since Session 16 shards are never spent during a level: they go to a bank for the Armory between levels. Mr. Scott found that kill income let a player max two defenders, then press Start wave and build for 5 waves without reading a word. Later levels cost more, so students forge steadily all level. Target: 6 to 10 words a minute during play.

**Level 1 balance (tested with a simulated player):** 100 starting crystals (one Archer Tower plus one Spike Pit), creatures drop 1 or 2 shards. A player who never reads loses in wave 3. With waves until mastery (Session 6), accurate readers win in 4 to 9 waves and inaccurate ones lose later with progress saved. Pausing to forge always helps, and Focus halves the speed. Numbers live in `game/data/units.json` and `game/data/levels-w1.json`.

**Balance with waves from reading (Session 15, `tools/sim_balance.py`):** the simulated player plays the real battle code with a steady builder and three readers: strong (95% first try, speak mode, a word every 4 seconds or a card every 9), typical (80%, tap, 6 or 13 seconds) and struggling (50%, tap, 8.5 or 18 seconds). Targets from Mr. Scott: typical barely holds, struggling loses around wave 4 or 5 with progress saved, strong wins. Results, 10 runs each:

| Level | Strong | Typical | Struggling |
|---|---|---|---|
| 1 | wins all, 3 to 4 waves | wins 9 of 10 (3 with Anchor damage), 3 to 8 waves | loses at wave 4 or 5 |
| 2 | wins all, 3 to 4 waves | wins all (2 with damage), 4 to 10 waves (Session 16, with specialties) | loses at wave 4 to 7 |
| 3 | wins all, 4 to 8 waves | wins 9 of 10 (5 with damage), 7 to 15 waves; one loss at wave 15 (Session 16, with specialties) | loses at wave 4 |
| Final | wins all in 3 waves | wins all in 3 waves (2 with damage) | loses at wave 4 to 6 in 7 of 10; 3 win when the Story lock fills by luck |

Crystals per 10 items: World 1 about 80 (struggling), 145 (typical), 245 (strong, Mega Forges included); final level about 225, 300 and 380. Wave strength (`hp` per wave, `endless` steps) was raised in the middle waves and the endless steps set per level; World 1 starting crystals are unchanged (100, 100, 120) and the final level starts with 400. Numbers live in `game/data/levels-w1.json` and `game/data/units.json`. Run `python3 tools/sim_balance.py` after any change to waves, defenders or pay.

**Levels 4 and 5 (Session 17, kill income off, hero powers on):** these runs use `--history 20`, so the simulated student arrives with 20 earlier reads of each vowel from the levels before, as a real student would. Level 3 under the same setup, for comparison: typical wins 4 of 10, struggling loses at wave 3 or 4.

| Level | Strong | Typical | Struggling |
|---|---|---|---|
| 4 | wins all, 4 to 7 waves, no damage | wins 3 of 10, losses at wave 8 to 12 | loses at wave 4 to 6 |
| 5 | wins all, 4 waves, no damage | wins 4 of 10 (all with damage), losses at wave 8 to 11 | loses at wave 4 to 6 |

Both start with 150 crystals. The simulated builder does not adjust to bats (it still builds pits, golems and cannons), so real students who switch to Archer Towers and Lightning Spires should do a little better. Mr. Scott playtests before any retune.

---

## 6A. Defenders

**November 22 proposal:** `docs/ARSENAL.md` plans one new defender and two new creatures every level, damage types and traits that force matching, camo creatures, Rift Intel cards and prices in words of reading. Approved November 22; it replaces the unlock order below.

Placed on build spots beside the trail (towers) or on the trail itself (blockers and traps). Each has 3 levels, and a third upgrade picks one of two tier 3 specialties.

| Defender | Role | Unlocks |
|---|---|---|
| Archer Tower | Steady single-target damage, hits fliers | Start |
| Spike Pit | Trap on the trail, damages everything that walks over | Start |
| Stone Golem | Blocks the trail and holds creatures in place | Start |
| Frost Totem | Slows everything in its ring; tier 3 can freeze | Start |
| Ember Cannon | Splash damage on groups; breaks shields | Level 1 win |
| Lightning Spire | Chains between creatures; breaks shields | Level 2 win |
| Vine Snare | Roots creatures in place for a few seconds | Level 3 win |
| Ballista | Long range, extra damage to fliers and big creatures | Level 4 win |
| Healing Shrine | Repairs golems and barricades; slowly heals the Anchor | Level 4 win |
| Barricade | Cheap wall that blocks or reroutes on open maps | Level 5 win |
| Rift Mine (World 2+) | One-time blast on the trail | World 2 |
| Hawk Nest (World 2+) | Hawks hunt fliers anywhere on the map | World 2 |

**Built in M3:** Archer Tower, Spike Pit, Stone Golem and Frost Totem, each with 3 levels (upgrade adds a gold band; tier 3 specialties come in M6). The Golem holds up to 3 creatures (4 at level 3). Session 6: Mr. Scott found it felt unbreakable, so its health dropped (150, 210, 290 by level), Thornbacks and Wisps hit it harder, it barely heals, and it rebuilds 14 seconds after it falls. Selling returns 60% of what was spent. Build two ways: pick a card in the build bar and tap a glowing spot, or tap an empty spot and pick from the menu. Level 1 offers all four for the demo; the unlock order above takes over with the map in M4. Locked defenders show in the bar with the level that opens them.

**Unlock order revised in M4 (Session 9, Claude):** Golem and Frost Totem stay open from the start because Level 1 balance was playtested with all four. Ember Cannon opens after Level 1 (it answers the Bramble Swarms in Level 2) and Lightning Spire after Level 2, so both shield breakers are in hand before Shield Brutes arrive in Level 3. Unlocks are worked out from the wins saved on the device (`unlockBy` in `units.json`). Every defender shows in the build bar; locked ones say which level opens them, and ones not built yet say "Coming soon" once their level is won.

**Built in M4:** Ember Cannon (lobbed shell, splash on landing, cost 120) and Lightning Spire (zaps the creature furthest along, then jumps to 2, 3 or 4 more with less damage each jump, cost 150). Both break shields.

**M6 plan (Session 12, Claude as build manager):** M6 runs in four sessions. (1) Vine Snare, Ballista, Healing Shrine and Barricade. (2) Tier 3 specialties for all ten defenders. (3) Rift Warden hero powers. (4) Armory with banked crystals. Each session ends playable.

**Built in M6 part 1 (Session 12):** the last four World 1 defenders. Numbers live in `units.json`.

| Defender | Spot | Cost (upgrades) | How it works |
|---|---|---|---|
| Vine Snare | Trail | 70 (55, 85) | When a ground creature steps in its ring, vines root up to 2, 3 or 4 creatures for 1.6, 2.0 or 2.5 seconds and squeeze them for a little damage. Then it regrows for 6, 5 or 4 seconds. Shield Brutes break free twice as fast. Wisps float over it. |
| Ballista | Tower | 110 (80, 120) | Very long reach. Fires one heavy bolt about every 2 seconds at the toughest creature in range. Bolts do 1.5 times damage to big creatures (Thornbacks, Shield Brutes, and fliers when Rift Bats arrive). It does not break shields, so cannons and spires keep that job. |
| Healing Shrine | Tower | 90 (65, 95) | Repairs Stone Golems and Barricades in its ring. During a wave it also mends the Rift Anchor by 1 every 30, 24 or 18 seconds, never above full. |
| Barricade | Trail | 30 (25, 40) | A cheap wall that holds creatures in place like a golem but never hits back. When it breaks it is gone, and the spot opens again. |

Fliers (Session 17): Ember Cannons cannot hit Rift Bats, and trail defenders (pits, golems, snares, barricades) do nothing to them. See 6B.

Choice (Claude): World 1 trails are fixed, so the Barricade only blocks there. Rerouting waits for the open maps of later worlds. Ballista, Shrine and Barricade unlock on Level 4 and 5 wins; until those levels are built, Test mode opens them for trying.

**Built in M6 part 2 (Session 16): tier 3 specialties.** Claude's call: the specialty is a third upgrade, from level 3 to level 4, so the level 1 to 3 numbers students have already played stay the same. Tap a level 3 defender and the popup shows both choices, each with a speaker, a one-line description and its price. Picking one is final (sell to change). The specialty's numbers replace level 3's (`spec` in `units.json`). A gem above the defender shows the choice: orange for the first, blue for the second.

| Defender | Cost | First choice (orange) | Second choice (blue) |
|---|---|---|---|
| Archer Tower | 145 | Sharpshooter Tower: 46 damage, long reach, slower | Volley Tower: 3 arrows at once at 3 creatures |
| Spike Pit | 110 | Blade Pit: 44 damage a second | Tar Pit: 20 damage a second and slows to half |
| Stone Golem | 195 | Mountain Golem: 470 health, holds 6, rebuilds in 9 seconds | Quake Golem: every slam hits everything it holds |
| Frost Totem | 160 | Glacier Totem: freezes its ring every 6 seconds for 1.6 seconds (Brutes half) | Blizzard Totem: wider, colder ring that hurts 7 a second |
| Ember Cannon | 230 | Doom Mortar: 115 damage, huge blast, slow | Inferno Cannon: faster shells that leave fire on the ground for 3.5 seconds |
| Lightning Spire | 250 | Storm Spire: jumps to 6 more creatures | Thunder Spire: one 125 bolt that stuns for 0.9 seconds |
| Vine Snare | 150 | Thorn Snare: thorny vines squeeze for 28 a second | Deep Roots: wide ring, holds 7 for 3.6 seconds |
| Ballista | 210 | Siege Ballista: 165 bolts, double damage to big creatures, breaks shields | Repeater Ballista: fires about 3 times as fast |
| Healing Shrine | 170 | Life Shrine: big healing, mends the Anchor every 12 seconds, golems in its ring rebuild twice as fast | War Shrine: defenders in its ring fire 30% faster |
| Barricade | 75 | Stone Wall: 560 health, holds 8 | Thorn Wall: thorns hurt everything it holds |

Each pair trades power on one target against power on many, or damage against control, so the choice depends on the trail and the creatures. Balance: the first prices tried (about 1.4 times the level 3 upgrade) let the typical reader win every World 1 run without damage, so prices went to about 1.8 times, Storm Spire went from 7 jumps to 6, and the endless wave growth on Levels 2 and 3 went up (`hpStep` 0.18 to 0.22 and 0.15 to 0.2). `sim_balance.py` now buys specialties.

**Hero:** one Rift Warden on the map, with 3 powers charged by forging: **Meteor** (big area blast), **Time Freeze** (stops a wave for a few seconds), **Rally** (defenders fire faster for a short time). More heroes unlock later, each with a different power set (like the rulers in Hold the Keep).

**Built in M6 part 3 (Session 16):** the Rift Warden stands in the camp with a glowing staff. Three power buttons sit under the top bar, each with a charge bar. Every finished word adds 1 charge to all three (a story card adds 2). Powers fire only during a wave; tapping one that is not ready says what it does and how many words are left. Numbers live in `units.json` (`hero`).

| Power | Charge | Effect |
|---|---|---|
| Rally | 15 words | Every defender fires 25% faster for 5 seconds |
| Meteor | 20 words | 60 damage in a 3.5 ring on the biggest group; breaks shields |
| Time Freeze | 25 words | Freezes every creature and stops the rift for 2.5 seconds |

Balance (Claude's call): Mr. Scott liked the difficulty after kill income was removed, so the powers stay small. A first version (8, 10 and 12 words, stronger effects) raised the simulated typical reader from 3 to 8 wins in 10 on Level 2. At these numbers: Level 2 goes from 3 to 5, Level 3 stays at 5. `sim_balance.py` fires each power when charged during a crowded wave (`--no-powers` turns that off).

**Armory: dropped (Mr. Scott, Session 16).** Levels are easy enough without permanent upgrades. Kill shards are still counted and saved with each battle (purple numbers on kills) but buy nothing.

---

## 6B. Rift creatures

| Creature | Trait | First seen |
|---|---|---|
| Thornback | Tough, slow (built in M3) | World 1, Level 1 |
| Rift Wisp | Fast and fragile, comes in packs (built in M3) | Level 1 |
| Bramble Swarm | Many tiny creatures at once | Level 2 |
| Shield Brute | Shield blocks most damage until lightning or a cannon breaks it | Level 3 |
| Rift Bat | Flies over traps and blockers | Level 4 |
| Splitter | Splits in two when defeated | Level 5 |
| The Thorn King | World 1 boss: summons thorns, roots defenders | Boss |

**Built in Session 17:** Rift Bat (hp 26, fast, flies at treetop height; `air` in `units.json`) and Splitter (hp 80, slow; when a defender kills it, two Splitlings run on from the same spot, hp 24 each and fast; a Splitter that reaches the camp does not split). Rules for fliers (Claude's call): bats pass over Spike Pits, Tar Pits, Stone Golems, Barricades, Vine Snares and burning ground, and Ember Cannon shells cannot hit them. Archer Towers, Lightning Spires, Frost Totems (slow and freeze), Ballistas (1.5 times damage), hero powers and the Mega Forge all hit them. Splitters count as big creatures for the Ballista. Defender descriptions say who hits fliers.

**Built in M4:** Bramble Swarm (hp 9, fast, tight packs) and Shield Brute (hp 140, slow; its shield cuts archer, spike and golem damage by 80% until an Ember Cannon, a Lightning Spire or a Mega Forge breaks it). The first time a new creature appears in a battle, a short line says what beats it.

Every later world adds its own creatures with new tricks (burrowers, healers, invisible stalkers, armored sky ships).

## 6C. How levels get harder

- **Creatures:** more waves, more creatures per wave, a new creature type every level, mixed types that need different defenders, stronger bosses.
- **Reading:** new patterns step by step (section 5), more runes, and later worlds use longer words and short phrases in the Forge.
- **Economy:** defenders cost more in later worlds, so steady forging matters.
- **Stars and replays:** 3 stars needs a clean defense. Replaying a level is extra reading practice.
- A level stays winnable for a student who reads steadily, even slowly. Speed of play is never required: Pause is always available.

---

## 7. Boss levels and the Rift Seal (fluency)

**Final level preview (Sessions 13 and 14, Mr. Scott's request for the December 2 meeting):** built ahead of the order so the meeting can see where students start (Thornwood, Level 1) and where they finish. "Heart of the Rift" is the last level of World 8, The Rift Core.

- Map look: dark basalt ground, glowing crystal spires instead of trees, a lava channel instead of the river, red and purple sky. Creatures are the World 1 types made much tougher (World 8 creatures arrive with M9).
- Reading (decided by Claude): the Forge shows **story cards** from `game/data/world8.json`, one or two sentences each, read in order so the story builds. Every word can be tapped to hear (counts as help). After reading, one question with three answers (detail, sequence, cause, vocabulary, main idea, inference). Right on the first try with no help pays 30 crystals; otherwise 15. Wrong answers never cost crystals; the card stays until it is answered.
- One rift lock, **Story**: 8 of the last 10 cards right on the first try (80%, a normal comprehension bar).
- **Rift Seal:** once the lock is full and the minimum waves are done, the Forge shows the Seal passage (about 70 words) and two questions. Finishing it makes the next wave the final one; surviving it closes the rift and wins.
- **Read aloud (built in Session 14).** Each story card and the Seal has a green **Read it aloud** button when a microphone works. Tap mode stays a full path; reading aloud is never required, and the time a student takes never lowers a reward.
  - The text is read one sentence at a time. The lit sentence is outlined, the others dim, and words Chrome hears turn green as the student reads. A sentence moves on by itself after a short pause once its last words are heard, after a 5 second pause, or when the student presses **Next line** (or N or Enter). The X button (or Esc) stops without a score.
  - Scoring, decided by Claude from standard oral reading fluency practice: each sentence's recording goes to the speech checker (Azure Pronunciation Assessment with miscue detection, `/passage` in the Worker). A word is right when Azure says it was read, or read with an accent (word score 50 or higher, `speech.json` passage.wordMin), so a mild accent is not a miss. Repeats, self-corrections and extra words never count against the student. **Tightened in Session 15** after Mr. Scott mangled words and still got credit: the accent bar went from 35 to 50, and Chrome no longer rescues a word Azure called skipped (Chrome fills in words from the sentence around them, so it hands back mangled words as right; `passage.chromeRescue` turns it back on). Test mode's orange line now lists every word Azure scored under 75, to tune the bar with real students. In Test mode each word also shows its own score on the word after a read (green right, red missed, "skip" for no word heard, "C" for scored by Chrome); students never see the tags. **Vowel check (Session 15, after Mr. Scott's test where "if" read as "eyef" scored 94):** the checker sends each sound's score for passages too, and a word misses when any vowel sounded most like a different vowel (unless it still scored 80 or more) or scored under 35. Accent variants are allowed: short i and long e, unstressed vowels as schwa, cot/caught, Gulf Coast long i as "ah", and pin/pen. Short a heard as short o stays a miss, the same close pair World 1 checks. When Azure is blocked, Chrome alone scores the read, and that stays loose for the same reason. When Azure cannot be used, Chrome's follow-along is the score. Dropped endings (-s, -ed) count as right: past World 7, a dropped ending is usually an accent pattern, not a decoding error.
  - Reading time runs from the first voice to the last voice, pauses included. Words correct per minute (WCPM) = right words / minutes.
  - Missed words turn gold with an underline; tapping one plays it. They also appear in Words to practice on the results screen.
  - **Cards:** bonus crystals by accuracy, on top of the answer pay: 90% or more right pays +15, 75% or more pays +8, below that pays nothing extra with a "Nice try" line. Reading aloud never counts as help, so the answer still pays the full 30.
  - **Rift Seal:** the battle holds completely still while the Seal is read aloud, so the WCPM is fair. The result shows words right, WCPM and the personal best ("New personal best!"). **Read it again** is always offered (repeated reading builds fluency); the best read is kept. A first read with 90% or more right also fires a Mega blast.
  - **Results screen:** a Reading aloud box with the Seal WCPM, words right, first read vs best read this visit, and a small bar line of every Seal read on this device (gold bar = best). Cards read aloud show count, percent of words right and card WCPM. The final level's win title is "The rift is sealed!"
  - **Saved on the device:** one record per passage read aloud (passage id, words right, total, time, WCPM, which checker) in the progress record, for the WCPM line in teacher reports (M10). No audio is ever kept.
  - Free Azure hours: the 70-word Seal uses about 1 to 2 minutes of audio per read, a card about 10 seconds.
- Reached from the World 1 map with Test mode on (teacher button "Final level preview").
- Balance for the preview (Session 13, Claude; retuned in Session 15 for waves from reading): 400 start crystals, a wave every 10 cards, waves 1.9, 2.8 and 3.6 times tougher than World 1 creatures, then 40% tougher each wave after that. A typical reader (80%, a card every 13 seconds) wins in about 8 minutes; a struggling reader (50%) usually falls in waves 4 to 6. Finishing the Rift Seal brings the final wave right away. Real World 8 balance comes with M9.
- The decodability checker accepts any plain English word in World 8 (all patterns are taught by then) and still blocks unsafe words.


- The last level of each world is a boss: a big creature with special attacks, plus regular waves.
- To win, the boss must be beaten **and the rift sealed**. The **Rift Seal** is a short passage that scrolls karaoke style to a beat. The student reads along aloud (speak mode) or taps on the beat as each phrase lights up (tap mode). A good seal also blasts the boss.
- The student can always pick a slower tempo. Replays for higher ranks are repeated readings of the same passage.
- The game records words correct per minute (WCPM) on Rift Seal passages and shows the student their personal best rising over time.

**Rift Seal rules for the Studio build (Mr. Scott's decisions, Dec 6, 2026):** these replace the older karaoke and Mega blast notes above wherever they differ.
- Starts at the World 3 boss level. Every Seal passage uses only that world's patterns plus heart words and passes the decodability check.
- Length grows by world: about W3 40 words, W4 60, W5 80, W6 100, W7 120, W8 150.
- The Seal is the boss level's final read. It opens when the locks are full and the minimum waves are done. The battle freezes completely while it is read. Finishing it makes the next wave the last one.
- Scoring never changes the fight: the Seal pays crystals equal to a fixed number of word reads (so the Balance Lab counts it like words), and there is no Mega blast or other battle effect. Accuracy and words correct per minute go to the results screen and the personal best only. Read it again stays available.
- Teacher setting: Seal length short, normal or long (short is about half the words), an IEP accommodation.

## 8. Emergent bilingual (EB) supports

- **Spanish toggle** for instructions, menus, story text and the word glossary (default set by the student at first launch, changeable anytime)
- **Every word can be heard** in English. Glossary entries can also be heard in Spanish.
- **Picture support** for concrete words where possible
- **Cognate highlights:** Spanish-English cognates are marked (example: nación / nation, motor / motor) with a short "you already know this one" moment
- **Built in M2:** with Spanish on, every hit shows the word's Spanish meaning with its own speaker, and cognates (map / mapa, bus / autobús) get the "you already know this one" line
- **Targeted sound practice** for English sounds that are hard for Spanish speakers: short vowels (especially short i vs. short e, short a vs. short o), sh vs. ch, v vs. b, word-ending clusters (-sts, -mps), and silent e
- **Forgiving speech recognition:** accented pronunciation must not count as a miss. Matching is lenient, and tap mode is always available.
- Oral vocabulary support: short meanings for words the student may be able to decode but not know

### 8.1 ELL additions from the Gemini build (designed by Claude, November 26; Mr. Scott approved; build after the mic fix, about 2 Sonnet sessions)

- **Spanish L1 voice fit.** Lenient on the sounds Spanish speakers commonly swap: sh/ch, v/b, th (heard as t, s, f or d), and an added e before s-blends ("estop" for stop). Every other sound in the word is still checked strictly. Turns on automatically when the student picks Spanish; a Teacher setting turns it off. Uses of the fit are logged apart from decoding scores.
- **Tap check on the sound being taught (Claude's reading call).** When the target sound of the level is the one a Spanish swap touches (sh and ch in World 2), speech that shows the swap is neither a miss nor an automatic pass. The game shows two tap choices (ship / chip). Tapping the right one counts as a first-try read: the student showed the decoding, and only the accent got in the way. Tapping the wrong one is a normal miss. Outside the target sound, the fit simply accepts the swap.
- **Bilingual sound tips.** Each sound rule card gets a "Puente en español" part: mouth placement and the closest Spanish sound, with Spanish audio.
- **Spanish captions everywhere** a student reads instructions: the Level 1 tutorial, defender and creature cards, hero powers, placement hints and upgrade popups.
- **One-tap ELL preset** in Settings that turns on every Spanish support at once.
- **Teacher note** lists which Spanish help supports were on and how often each was used (Spanish meanings, Spanish voice fit words, personal voice fit words, sound checks, Slow Blend).
- **Slow Blend** (for every reader): a Slow button beside the word speaker plays each sound while its letter lights up, then the whole word.
- **Decisions from the Dec 7 review (report: `reports/Emergent bilingual supports review.md`):**
  - **Who turns supports on (Mr. Scott):** the student. No teacher lock. Claude's call on how: every student sees one short language question at first launch ("Want Spanish help? You can change this any time."), each of the five switches stays separate, and no student screen says "ELL". The preset gets a neutral name ("Spanish help" / "Ayuda en español").
  - **Student mix (Mr. Scott):** a blend of all three kinds: students who read Spanish and are new to English, students who speak Spanish and read little in any language, and students raised in U.S. schools with fluent spoken English. Claude's call: no single support is the default for everyone. Spanish meanings must be heard as well as read, the English meaning gets audio, and pictures for concrete words are added, since pictures serve all three groups.
  - **Texas (Mr. Scott):** the school is in Texas. Use "emergent bilingual" in teacher-facing text. The teacher note's support counts are worded for LPAC and ARD use.
  - **Tap check comes first (Claude):** the unbuilt tap check above is the first prompt. It also covers short a/o and short i/e misses when the Spanish voice fit is on: the student gets two tap choices in place of a miss, since those vowel pairs are known Spanish patterns and the speech check cannot tell accent from decoding.
  - **Tap check details (Claude, Dec 7; prompt S-128, code in `studio-code/S-128/`):** it applies only with the Spanish voice fit on and only on Azure results. (1) The taught sound: when the level has a lock for sh, ch, tch or th, the word uses that sound, and the fit was the only reason it passed (Azure heard ch for sh, sh for ch, or t, s, f, d or z for th). th is included because it is the other taught sound the fit touches; v/b and the s-blend extra e are never a level's taught sound, so the fit keeps accepting them. (2) Any level: a miss only on short a/o or short i/e. Never before m or n (pin and pen), never for silent e words or vowel teams. The second choice is the word with the heard sound swapped in, heard and never shown, and used only when it is on Claude's checked list of 134 words with Leda clips (classroom safe, not a sound-alike); otherwise the word's own three choices show. A right tap counts as that try read aloud (first try pays like a spoken first-try read); a wrong tap is a normal miss. Replaying 517 saved mic tries: 16 become tap checks, all on the intended pairs. Not yet in the teacher note (counts kept for that prompt).
  - **First-launch question details (Claude, Dec 7; prompt S-129, code in `studio-code/S-129/`):** asked once per device, including devices with older progress. "Want Spanish help? You can change this any time." / "¿Quieres ayuda en español? Puedes cambiarlo cuando quieras." Yes turns on all five switches (the preset); No or closing changes nothing, so a switch a teacher turned on stays on. The preset and panel are called "Spanish help / Ayuda en español"; "ELL" and "L1" come off student screens. Teacher Tools and the teacher note keep their wording until the teacher note prompt (emergent bilingual, LPAC and ARD counts). The new Spanish lines join the Spanish teacher's review.
  - **Miss wording and the Spanish miss line (Claude, Dec 7; prompt S-132, code in `studio-code/S-132/`):** after a spoken miss the Forge says "The mic heard something different. Check the (sound), then read it again." This is true whether the student misread or the mic misheard, and it still names the sound to check. "Read it clearly" is gone. With Spanish captions on, eleven Forge coaching lines get a Spanish line under them; the Spanish says "the marked part of the word" so no sound name is translated. Button names stay in English as they appear. Review item 5's "tap after two spoken tries with the same reward" is not built: the three sound choices already show from the start in speak mode (Speak First 0), the sound check already gives full pay where an accent and a slip sound alike, and full pay after two misses would pay for misses. The new lines are in `docs/spanish-review/New lines Dec 7.md` for the Spanish teacher.
  - **Teacher note details (Claude, Dec 7; prompts S-130 and S-131, code in `studio-code/S-130/` and `S-131/`):** the results support box and the Settings progress snapshot sit behind Teacher Mode; a student sees only a "Teacher note" button that opens Settings for the code. Names in teacher views: Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions, under "Spanish help on (emergent bilingual supports)". A word counts as a Spanish voice fit word only when the same Azure reply misses with the fit off (or the s-blend extra e), so the count shows what the fit changed; other voice fit words count as personal. Sound checks are counted as asked and right. Every note ends: "Caution: speech checking can mishear accents. Use these counts with other classroom evidence." Reason: the counts go into LPAC and ARD records, and a support count must not read as a deficit score. The Forge score readout is Teacher Mode only.
  - **First review sheet (Dec 7):** `docs/spanish-review/Spanish review sheet.xlsx`, 313 meanings, 51 sound tips, 115 captions from Studio 82d82d1. Replaced December 31 by the [short list](https://jimmaoscott-lang.github.io/rift-runners/spanish-short-list.html).
- **Spanish review rule (Mr. Scott, Dec 31, 2026; replaces the rule that a Spanish speaker reviews the Spanish lines before students see them).** Mr. Scott does not speak Spanish, and AI-drafted Spanish can be off. Two checks take its place:
  - **Claude checks every line:** the Spanish is put back into English and compared with the English line, and each word's Spanish is compared with the meaning students see. First run December 31, 2,597 lines, 72 corrections ([Test 280](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Claude repeats it for every new or changed Spanish line.
  - **The Spanish teacher reads a [short list](https://jimmaoscott-lang.github.io/rift-runners/spanish-short-list.html) only:** the doubtful lines, every sound tip, the parent letter, and 50 other lines picked at random. If several of the 50 are wrong, the teacher reads more from that group on the [page with every line](https://jimmaoscott-lang.github.io/rift-runners/spanish-review.html). Claude's number for "several": 2 or more in one group.
- **Rules for Spanish text (Claude, Dec 31):**
  - The Spanish of a word fits the first meaning on the card. A second meaning is optional and must be one the card gives.
  - The cognate mark means the Spanish on the screen looks like the English word and means the same. Marks come from the word list; `cognate: false` in the glossary takes one off (pin and alfiler, chance and oportunidad).
  - One name for each thing: rift is grieta, Rift Lock is candado, Rift Seal is Sello de la Grieta, wave is oleada, Runner is Corredor. Lente is feminine.
  - A button is called by the name on the screen. When the button is in English, the Spanish says the English name.
  - The Spanish voice never reads an English example word. Each one plays its own English clip (S-598), and marks such as a slash never reach the voice.

---

## 9. Accessibility and IEP-friendly features

- Reading font: **Lexend** (OFL license), large and high contrast. Optional **OpenDyslexic** toggle.
- Read-aloud on any word, sentence or menu
- Adjustable text size and line spacing
- No time limits on learning content; speed only matters in optional score modes
- Hints are unlimited and never cost the player progress
- Reduced motion option and volume controls
- Full keyboard play: arrow keys and Tab move, Enter or Space picks, Left and Right change a setting, Esc goes back
- Read-aloud in menus: every line and button has its own speaker button. Picking an option in Settings also reads it aloud. Tapping single words inside a line arrives with the battle words in M2.
- **Battle captions (Session 17, Mr. Scott):** battle messages from the narrator are voice only by default so they never cover the fight. Settings, Battle captions On shows them in a small box beside the hero power buttons (for students who are hard of hearing or have no headphones; worth noting in an IEP).
- Settings save on the device right away: language, text size (Normal, Large, Extra large), font (Lexend or OpenDyslexic), volume, motion (Full or Reduced), and Focus (battles at half speed, added in M3). Motion starts at Reduced if the Chromebook's own reduced motion setting is on.
- Short sessions with a natural stopping point every few minutes
- Works with keyboard, mouse or touch

---

## 10. Speech and audio

- **Battle sound and music (Session 9, Mr. Scott approved the samples):** every sound and the music are made in code with the Web Audio API (`game/src/audio.js`), so there are no sound files, nothing to license and nothing added to the offline file. Each defender, creature, shield break, Anchor hit, wave start, wave clear, Mega Forge and rift close has its own sound. Fast towers are spaced out and only 7 sounds play at once, so a busy wave stays clear. Battle music is one D minor track with two moods: calm while building, between waves and while paused; attack (drums, bass, lead) during waves. Music stops on the map and menus. While a line is read aloud, music and effects drop a little; while a word to decode is read, they drop low so the vowel is clear. Settings has three volumes: Voice, Music and Effects (0 to 10). The battle top bar also has a **Sound** button (speaker icon, v0.16.0): one tap opens the same three as sliders, the battle keeps running, and a tap anywhere else closes them. Changes save right away and match Settings. Samples: `sound-samples.html`.
- **Speech recognition finding (Nov 21 mic tests):** Chrome's built-in recognizer catches single short words like "sun" right away, at low volume, a foot or two from a laptop mic, and also catches longer phrases. An early test failed only because the game opened a second copy of the mic with Chrome's audio cleanup turned on, which spoiled the sound the recognizer got. Rule for speak mode (M5): when it is listening, any other use of the mic (like a sound meter) must turn off echo cancellation, noise suppression and auto gain. Azure Pronunciation Assessment stays a later option if Chrome's matching proves too loose for checking decoding.
- **Speech checker (M5b, Session 11):** `worker/speech-worker.js` runs free on Cloudflare at `rift-runners-speech.jimmaoscott.workers.dev`. GitHub puts it online (`.github/workflows/speech-worker.yml`) and copies the Azure key from the GitHub Secret into Cloudflare, so the key is never in the repo or the game. It needs one GitHub Secret, `CLOUDFLARE_API_TOKEN`. It only accepts a lowercase word of 20 letters or fewer (12 until Dec 25; misunderstand has 13) and under 6 seconds of audio, answers only this game's pages (and the offline file), and stores nothing. Cost: Azure Free F0 gives 5 audio hours a month at no charge; the game sends only the spoken part (about 1 second a word), so roughly 15,000 checks a month. When the hours run out or too many students talk at once, Azure says busy and the game uses Chrome until it frees up. Moving the Speech resource to Standard S0 with a spending cap is the option if class use needs more. Audio goes to Microsoft for the check (and to Google through Chrome's backup), so district approval covers both.
- **Azure limits (checked Dec 7, 2026, after Test 61's busy answers):** Microsoft's quotas page says a Free (F0) Speech resource handles **1 real-time speech check at a time** (speech to text and translation combined, Speech SDK and short-audio REST alike), and F0 limits **cannot be raised**. Standard (S0) handles 100 at a time by default and can be raised on request. Changing F0 to S0 can take several hours to apply. Any check that arrives while another is running gets 429 (busy). So on F0, two students who speak within about a second of each other collide, and a class of 25 would get busy answers on most tries; the game then falls back to Chrome (real words) or tap (runes). Cost on S0, from third-party price lists (Microsoft's price page could not be opened from Claude's computer, so Mr. Scott should confirm in the Azure portal): real-time speech to text about $1.00 an audio hour, plus about $0.30 an hour for pronunciation assessment, East US. Rough class estimate: 25 students x 100 spoken checks a day x 20 school days, at about 1 second each, is about 14 audio hours a month, about $18 to $20 a month (passages add more). Test 61's 429s at about 5 tries a minute are more than F0's one-at-a-time limit alone explains, unless a check overlapped a slow one; the free 5 hours could also have run out. The Azure portal's Metrics page for the resource shows which. Decision for Claude: no game change needed; the fallback already works. Speak mode for a full class needs S0. **Group of 8 to 10 (Mr. Scott, Dec 7):** at 2 to 3 spoken checks a student a minute and about 1.5 seconds per check, 8 to 10 students on F0 would collide on roughly 30 to 45 percent of checks (one-at-a-time math), and each busy answer pauses Azure for that student for 2 minutes, so in practice more than half of speech checks would fall back. On S0 the same group never collides, and about 10 students x 100 checks a day x 20 days is about 5.5 audio hours, about $7 to $8 a month (S0 pays from the first hour; the 5 free hours are F0 only). Claude's recommendation: S0 with a $15 monthly budget alert.
- **Class cost, corrected (Claude, Dec 29, 2026).** The class estimate in the line above used 1 second a check. Azure bills whole seconds, and a word check bills about 2. So 25 students x 100 checks a day x 20 school days is about 28 billed hours, about $28 a month, and passages add more. A group of 10 is about $11 a month. Bill on Dec 29: $18.47, of which Claude's robot tests are about $14 (estimated from the saved answers).
- **Speech costs, measured (Claude, Dec 24, 2026; replaces the cost guesses in the line above).** From Mr. Scott's Azure bill and usage chart after the first day on Standard: 10,460 billed seconds and a bill that matches **$1.00 per billed audio hour**. The extra $0.30 for pronunciation scoring does not show on the bill so far; check the final December invoice (January 9).
  - **Each check rounds up to a whole second.** The day's 5,230 robot clips held about 6,240 seconds of sound. Rebuilt and measured from a 800-clip sample, they come to about 10,170 seconds when each is rounded up. Mr. Scott's own mic tries that night plausibly cover the rest.
  - **One student word check bills 2 to 3 seconds** (the word, the 0.65 second quiet wait and 0.44 seconds of padding, rounded up; estimated from the code, not measured on students). That is 1,200 to 1,800 checks per dollar. A check can bill 5 seconds at most.
  - **One level all on the mic:** about 60 checks (49 words plus retries), 3 to 5 cents. A Rift Seal read aloud adds about 2 cents.
  - **One student, 100 checks a day, 20 school days:** about $1.10 to $1.70 a month, plus about 10 cents for a Seal a week. **10 students: about $12 to $18 a month. 25 students: about $30 to $45.** Tap reads cost nothing.
  - Replace the 100 checks a day guess with real counts once students play.
- **No Chrome-first hybrid (Mr. Scott, Dec 7, 2026):** using Chrome as the first check and Azure only when Chrome is unsure or says wrong was looked at and turned down. Chrome turns sounds into real words, so it passes some wrong vowels, cannot check runes, and often returns nothing on short words; the saving would be about half of an $18 to $20 monthly bill at best. Azure stays the judge with Chrome as backup. At go-live the Speech resource moves to Standard and Mr. Scott or the district pays.
- **Speech recognition:** browser Web Speech API in Chrome to start. It sends audio to Google's servers, so district approval is needed before classroom use (see Open Questions). Possible later option: an on-device speech model so no audio leaves the Chromebook.
- **Read-aloud voice: pre-made audio files.** Every word, sentence, passage and menu line is turned into an audio file ahead of time with a high-quality neural voice (Azure AI Speech, free tier), and the game plays those files. The Chromebook's built-in voice is used only as a last-resort backup if a file is missing.
  - Why pre-made: better sound, instant playback, works offline, no API key inside the game, and no ongoing cost. All game text is known ahead of time, so live voice generation is unnecessary.
  - **Menu and story lines** live in `game/data/strings.json` (English and Spanish). On every push, `tools/voice_lines.py` voices any new or changed line with the narrator voice and lists the files in `assets/audio/ui/manifest.json`. A line keeps its file until its words or voice change.
  - **How files get made:** a GitHub Action (an automatic job that runs on GitHub's servers) reads the content JSON files, sends any new text to Azure, and saves the audio into `assets/audio/`. The Azure key is stored as an encrypted GitHub Secret, so it never appears in the public repo. New content gets voiced automatically when it is pushed.
  - **Voice variety, with consistency where it teaches:**
    - **Story and characters:** each character (narrator, guide, shopkeepers, rivals, bosses) has its own Azure voice, and game lines vary voice by character. Encouragement lines rotate among several voices so they stay fresh.
    - **Word help and single sounds:** one steady "reading guide" voice, so students hear sounds and words the same way every time while they are learning them. In settings, the student can pick their guide from 3 or 4 approved voices.
    - **Spanish:** the same approach with the Spanish voices.
    - Character-to-voice assignments live in `game/data/voices.json`, so voices can be swapped without changing code.
    - Candidate voices from the first samples: English Andrew, Brian, Guy, Davis, Ava, Emma, Jenny, Aria; Spanish Dalia, Jorge, Alonso, Paloma. Mr. Scott approves the final cast.
    - **Reading guide (Forge words):** English Andrew, picked by Mr. Scott on the sound-check page (Session 8). Guy blurred short a.
    - **Chosen so far:** narrator is English Guy (picked by Mr. Scott) and Spanish Jorge, Mexico (picked to match: a male narrator voice in the Spanish variety most common among local EB students). A Spanish-speaking colleague or student should give the Spanish voices a quick listen before launch.
  - Free tier is 0.5 million characters per month, far more than the game's full text. Free tier usage is throttled rather than billed when the limit is reached.
  - Backup option with no account: an open-source voice (Kokoro or Piper) run by the same GitHub Action.
- **Battle words (built in M2):** every battle word, answer option and rune is voiced by `tools/voice_lines.py` into `assets/audio/words/`. Short words are sent to Azure spelled as sounds (IPA), so made-up runes and options are said exactly as written. Mr. Scott should spot-check a few runes by ear. Spanish meanings are voiced with the Spanish narrator.
- **Phoneme sounds:** single sounds (like /b/ or short /i/) are generated with Azure's pronunciation tags and checked by ear. Any that sound wrong get recorded clips instead.
- Music and sound effects: chiptune style, CC0 or original.

---

## 11. Saving and privacy

- No accounts and no student names anywhere in the game or this repo.
- Progress saves in the browser on the student's device first, so the game works even with no internet.
- **Student code:** the teacher gives each student a short code (example: `SCOTT-07`). The game knows students only by this code. The list that matches codes to real names stays with the teacher, outside the game and outside this repo.
- **Save code:** the game can show a short code to restore progress if browser data is cleared or the student changes Chromebooks.
- Students pick a nickname inside the game. Nicknames never leave the device.
- Progress data for teacher reports is sent only to the teacher's own Google Sheet (section 12). It contains the student code and game metrics, never names.

---

## 12. Teacher reports

**Studio build (Dec 13, 2026):** the current plan is `docs/TEACHER-REPORT.md`. Mr. Scott's decisions: mic on at home, codes only in the Sheet, 3 to 5 students first, other teachers later. Claude's decisions: the receiving address is built into the game (students start at home, so no teacher can type it in) and the Sheet ignores codes missing from its roster; the baseline is a Rift Scan before the first level (pattern check plus two or three cold passages used nowhere else, reread at set points), in place of reusing a Rift Seal that students practise. The sections below are the older design and stand where the plan is silent.

### 12.1 How data reaches the teacher

1. The game saves progress on the device during play.
2. At the end of each level, and when the student quits, the game sends a small progress record to a **Google Sheet owned by the teacher's district Google account**. A Google Apps Script attached to that sheet receives it.
3. If the device is offline, records wait on the device and send the next time it connects.
4. A **Reports** tab in the sheet (built by the script) turns the raw records into readable reports.

Why this approach: the data stays inside the district's Google account, which the district already manages. There is no outside database or company account to approve, and nothing about students is stored in this public repo. The web address for the Apps Script is entered on the game's teacher settings screen, so it is not stored in the code either.

Fallback: a teacher screen on the device itself (opened with a teacher PIN) can show and download that student's report, for use without the sheet.

### 12.2 Metrics collected

| Metric | What it shows |
|---|---|
| Starting level | Placement results for each pattern, the world the student started in, and the date |
| Play frequency | Dates played, number of sessions, minutes per session, minutes per week |
| Progress | Current world and area, patterns mastered with date of mastery |
| Accuracy by pattern | Percent of words read correctly for each pattern, over time |
| Fluency | Words correct per minute (WCPM) on boss passages, every attempt, with personal best |
| How fluency was scored | Shown beside every WCPM number so the report is never misleading (Mr. Scott, Session 15). Each read aloud saves which checker scored it and the rules in force: **Azure** (pronunciation checked sound by sound, strictest), **Azure + Chrome** (part of the read fell back to Chrome) or **Chrome only** (Azure blocked or offline; Chrome fills in words from context, so the count can run high). Also saved: the accent bar (`wordMin`) and whether Chrome rescue was on. Reads saved before Session 15 have no rules field and were scored under the looser first rules (accent bar 35, Chrome rescue on); the report marks them "early scoring, may run high." The report counts Azure reads in the WCPM trend line and shows Chrome-only reads as separate, lighter points with a note. |
| Words read | Total words read, per session and overall |
| Trouble words | The words and patterns missed most often |
| Nonsense word accuracy | True decoding skill, separate from words the student may have memorized |
| Support use | Hints, read-aloud taps, Spanish toggle use, speak mode vs. tap mode |
| Replays | Which levels and bosses the student replayed (repeated reading practice) |

### 12.3 Reports

- **Copy teacher note (built v0.17.0, idea from the Gemini build):** a small "Teacher: copy progress note" button at the bottom of every end screen copies a plain summary to paste into IEP, ELL or progress logs: world and level, date, minutes played, result, words decoded and first-try rate, first-try counts by pattern with mastered locks, made-up words, words to practice, how many answers were read aloud or tapped, audio help, and which checker scored reading aloud. Story levels list cards, read-aloud accuracy and best Rift Seal WCPM instead. No names: the teacher adds them. Works on one device until shared teacher reports exist.
- **Student report:** one page per student code with starting level vs. current level, a WCPM line graph, an accuracy-by-pattern chart, play frequency and trouble words. Includes a plain-language progress summary the teacher can adapt for IEP progress reports (example: "Since placement on 9/2, he has mastered 3 of 8 patterns. WCPM on boss passages rose from 48 to 71, scored by pronunciation check.").
- **Class overview:** every student code on one table, with current world, minutes played this week, last played date and a flag for students who have not played in 7 days or are stuck on one pattern.
- **Date range filter** for grading periods and progress report windows.
- **Scoring note on every fluency number:** each WCPM figure says how it was scored (Azure, Azure + Chrome, Chrome only, early scoring), with a one-line plain explanation at the bottom of the report, so a teacher never quotes a loosely scored number in an IEP progress report without knowing it.

---

## 12A. Encouragement and showing growth to students

### 12A.1 Encouragement

- **Frequent and specific.** Praise names what the student did: "You read 'construction' on the first try," "12 words in a row," "That's the fastest you've read this passage."
- **Effort and growth, never ability labels.** Praise practice and improvement. The game never says a student is "smart," "low" or "behind."
- **Teen tone.** Short, confident lines in the voice of the game's characters. No baby talk, no gold stars.
- **Compare only to themselves.** No reading-level leaderboards. Any leaderboards cover game things only (creatures caught, boss ranks).
- **Missed words get calm support:** "Let's break it up" plus a replay, never a failure sound.
- **Streaks and milestones:** play-day streaks, words-read milestones (100, 500, 1,000 and more), and first-try badges.

### 12A.2 Growth screen between levels

After every level, the student sees a short **Level Clear** screen:

- One big headline number and one simple graph. No clutter.
- **Then vs. Now bars:** the student's first try on this world's words compared with today
- **Fluency line:** WCPM across boss attempts, with personal bests marked
- An arrow and short line when something improved: "+14 words per minute since your first try"
- Large Lexend text, and every label can be read aloud. A Spanish label option is available.

**Built in Session 6 (win or lose):** headline, stars or a tip, each rift lock with its last 10 reads as colored blocks and this try's first-try count, runes on their own line (true decoding), "Words to practice" (every word missed or helped this try, tap to hear), words forged, first-try percent, waves survived, and first-try percent compared with the last try of the same level. Every line has a speaker. The full Then vs. Now graph comes with M4.

**Built in M4 (Session 9), decided by Claude:** a "Then and now" box on the end screen, one row per pattern in the level. Then = first-try rate on the student's first 10 reads of that pattern ever; Now = the last 10. A pattern needs 15 reads before Then and Now are shown apart, so the two windows mostly do not overlap; before that it shows Now only with "New this level." The headline is the biggest gain ("short a: up 50 points since your first tries"). If nothing has gone up, the headline is "Holding strong" with total words forged all time, so the student always leaves with a reason to keep going. A first win also shows an Unlocked box (next stone, new defender with its picture). Win buttons: Continue (back to the map on the next stone) and Play again. Lose buttons: Try again and World map. The WCPM fluency line arrives with M7.

If a number drops (common when a new world brings harder words), the screen shows something that did improve instead, such as accuracy on earlier patterns or words read this week. Students should leave every Level Clear screen with a reason to keep going.

---

## 13. Technology

- **Engine change (November 27):** the battlefield and world map move to a painted 2D canvas (CHECKLIST Step 3). The plan is section 13.1. The notes after it describe the 3D build until Step 3f removes it.
- **Engine (until the rebuild):** three.js r128 for the 3D map and battles (same as The Exiled Crown), with menus and the Forge as regular web page parts on top. Plain JavaScript, static files. Phaser 3 ran M1 and M2 and was removed in M3.
- **Speed on Chromebooks (M3):** all still scenery (trees, rocks, camp) is merged into a few big meshes, so a battle draws in about 125 calls. On machines with 4 or fewer cores the game also uses smaller shadows, fewer trees and no antialiasing. Add `?low` or `?high` to the address to force either mode.
- **Code files (M3):** `game/src/models.js` (3D models), `level.js` (map), `battle.js` (tower defense), `forge.js` (Rune Forge), `screens.js` (menus), `dom.js` (page helpers), `app.js` (start-up and frame loop), `core.js` (data, settings, voice), `metrics.js` (progress record).
- **Hosting:** GitHub Pages from this repo
- **Target:** Chrome on school Chromebooks, at 1366 x 768 and smaller
- **Content as data:** word banks, passages, creatures and world layouts in JSON under `game/data/`
- **Maps:** level layouts (trail points, build spots, waves) in JSON under `game/data/`
- **Performance:** must run smoothly on low-end Chromebooks; keep assets small
- **Portable to Google Apps Script:** the district may block github.io. Every build must also produce a single self-contained HTML file (code, art and audio packed inside) that can run as a Google Apps Script web app on a district Google account. Rules that keep this possible:
  - No server code and no build tools the game depends on at runtime
  - No loading files from other websites while playing (fonts and libraries are stored in the repo)
  - Small assets: pixel art, and short mono audio at a low bitrate
  - A GitHub Action (`.github/workflows/deploy.yml`) builds both versions on every push: the website and the all-in-one file. The all-in-one file is published at `dist/rift-runners-offline.html` on the website (download it for the offline backup) and as `dist/apps-script/index.html` with a small `Code.gs` for Apps Script. The builder is `tools/build_single.py`.
  - Speak mode must be tested inside Apps Script early, because the microphone may be blocked inside Google's frame. Tap mode always works as the fallback.
  - **Size limit (Nov 21):** the all-in-one file was 8 MB after M2, mostly voice files, and the full game will be far bigger. It stays a backup for the December 2 demo only. The long-term home is the website. If the district keeps github.io blocked, the plan is an Apps Script version that loads the art and audio as separate files (for example from Google Drive) instead of packing everything into one file. The file is built by GitHub for free on each push; Claude only tests it right before December 2.

### 13.1 Painted battlefield rebuild plan (Step 3a, Session 24)

**Goal:** the Studio version's look inside the main build. Only the drawing changes. Everything the student reads, hears or earns stays as it is.

**What carries over untouched:** the Rune Forge (`forge.js`), speech and the mic (`speech.js`), audio and voices, waves earned by reading, mastery and rift locks, metrics and the teacher note, settings, the Level Clear growth screen, hero powers, defender stats and upgrade paths in `units.json`, and every word list.

**What changes:**

| Part | Now (3D) | After the rebuild |
|---|---|---|
| Battlefield | three.js scene built from code models (`level.js`, `models.js`) | One painted map picture drawn on a flat canvas |
| Creatures and defenders | Code-built 3D models | Painted pictures that bob, lean, squash, flash and pop |
| Building | Fixed stone pads and trail spots | Free placement anywhere open, with a ghost preview, range ring and a red reason ("On road", "Too close", "Blocked") |
| Effects | 3D sparks and shots | Canvas shots, sparks, embers, lightning arcs, frost rings |
| World map | 3D island (`map.js`) | Painted world map with level stones and level cards |

**How the code fits.** The battle logic in `battle.js` already works in plain map units (x and z), separate from the camera. The rebuild splits it in two:

1. `battle.js` keeps the rules: spawning, movement along the trail, targeting, damage, waves, crystals. Every three.js call comes out.
2. A new `paint.js` draws each frame from that state: map, shadows, creatures, defenders, shots, health bars, floating numbers. It also turns a screen tap into a map point and a map point into a screen point (`screenOf`, which the tutorial already uses, keeps its name and job).
3. A new `art.js` loads the pictures listed in `game/data/art.json` (one entry per creature, defender, hero and map, with draw size, foot point and optional walk frames).

**As built (Step 3c, v0.18.0).** The old 3D drawing moved into `view3d.js`. `paint.js` and `view3d.js` answer the same calls, so `battle.js` holds rules only and picks one: painted when the level has `"painted": true` and the address has no `?3d`. A new `field.js` holds the painted map geometry and the placement rules (road width 3 units, towers 3.2 apart, trail defenders 3.4 apart and 5 from the rift and the anchor; taps within 2.8 of the road center snap trail defenders onto it). Only Level 1 is painted so far.

- Each painted level keeps a set of suggested spots (made from the old pad lists). Arrow keys step through them, and the balance simulator builds on them.
- Tapping open ground with nothing picked opens the same build menu the pads did.
- The rift and anchor name labels sit below their spots so the top buttons never cover them.
- Health bar word tags (such as SLOWED) show once per crowded patch so they do not stack on each other.
- Vine Snare, Healing Shrine and Barricade are drawn by code until their pictures arrive.
- Address switches: `?zones` shows where building is allowed, `?fps` shows the speed meter, `?3d` shows the old battlefield.

**Map units stay the same size,** so no balance number changes. The painted map is 1600 x 900 picture points and covers 64 x 36 map units (25 picture points per unit). Defender ranges and creature speeds keep their numbers. Trail length was checked (Session 24): Level 1's painted trail is the same length as today's (84 units against 87), but Levels 2 to 5 and the final level are 22 to 41% shorter, so creatures would reach the anchor sooner. Each level therefore gets a `trailTime` setting that scales creature speed so the walk from rift to anchor takes as long as it does now. Level 1 is set to 0.95 (Session 26): in 30 simulated games for a typical reader, 1.0 won 21, the old 3D field won 27 and 0.95 won 26. The Normal difficulty decision (Step 5) is then only about feel.

**Level data.** Each level in `levels-w1.json` gains:
- `map`: which painted map to show
- `pathUv`: the trail as points from 0 to 1 across the picture (the Studio levels already have these, traced on the same pictures)
- `riftUv` and `anchorUv`: where creatures appear and where the Rift Anchor stands
- `noBuild`: circles and outlines where nothing can be placed (rivers, cliffs, thick forest, the HUD corners)
- `trailTime`: speed scale so the walk down a shorter painted trail takes as long as before (0.95 for Level 1)
- `hintSpots`: two or three good open spots the tutorial arrow can point to

`towerPads` and `trailPads` retire once every level runs on the painted battlefield (Step 3e). Waves, words, rune rate and mastery settings do not change.

**Data as imported (Step 3b).** `noBuild` holds `circles` (`u`, `v`, `r`, where `r` is a share of map width), `polys` (outlines; keep 12 picture points clear of each edge) and `river` (a line; keep 46 picture points clear; empty when the map has none). `trailTime` multiplies creature speed (below 1 is slower). Boot Camp's data sits in `bootCamp` until Step 7. `hintSpots` and the corners covered by our own screen buttons are added in 3c and 3e. The Studio also blocks water and lava by checking picture colors; that was not copied, so 3c checks each map and adds outlines where the lava or water is still open.

**Which map goes with which level (Claude's call from looking at the pictures):**

| Level | Painted map (Studio) | Trail data from |
|---|---|---|
| Level 1 Thornwood Edge (and the tutorial) | Thornwood Edge | Studio w1-l1 |
| Level 2 Bramble Crossing | Bramble Crossing | Studio w1-l2 |
| Level 3 The Hollow Trail | Hollow Bridge | Studio w1-l3 |
| Level 4 Wisp Hollow | Thornking Heart (dark hollow, glowing crystals) | Studio w1-l5 |
| Level 5 Old Watch Ruins | Sunless Ruins | Studio w1-l4 |
| Final level, Heart of the Rift | Furnace Core, as a stand-in until a World 8 map is made | Studio w2-l5 |
| Boot Camp (Step 7) | Basic Training | Studio placement level |
| Thorn King boss (M7) | New map from an AI Studio work order | Traced when it arrives |

Level names stay as they are. The pictures fit them well enough.

**Art we have and art we need.**

| Ours | Studio picture | Status |
|---|---|---|
| Thornback, Rift Wisp, Bramble, Shield Brute, Rift Bat, Splitter | thornback, rift wisp, bramble stalker, ironbark brute, rift bat, rift splitter | Ready |
| Splitling | rift splitter, drawn small with a lighter tint | Ready |
| Archer Tower, Spike Pit, Stone Golem, Frost Totem, Ember Cannon | same names | Ready |
| Lightning Spire | tesla spire | Ready |
| Ballista | rail turret | Stand-in (looks like a machine); work order for a wooden ballista |
| Warden (hero) | rift warden | Ready |
| Vine Snare, Healing Shrine, Barricade | none | Work order (Step 4) |
| Thorn King | thornking boss | Ready for M7 |
| Later worlds | cinder imp, gale wraith, shieldbearer, rift shrieker, forge weaver, iron warden, gravity snare | Kept for their worlds |
| World map | none | Work order (Step 4) |
| Level cards | the Studio opening cut scene stills | Ready (a cut scene still per level makes a good card picture) |
| Walk frames | none | Work order (Step 4). The engine works without them and uses them when they arrive |

New creatures from the Arsenal plan (Bark Beetle, Moss Mender, Iron Boar, Shade Stalker, Dart Runner) and the Sniper Nest get work orders when Arsenal step 4 comes up.

**Getting the pictures ready (Step 3b, done once on import, never while playing):**
1. Cut the white background away with an edge flood fill (the same method the Studio uses while playing, done ahead of time here so Chromebooks skip the work), keeping white highlights inside the outline.
2. Trim to the picture, save as WebP with see-through edges at 256 points across (creatures and defenders) and 1600 x 900 (maps), about 20 KB and 150 to 250 KB each.
3. Record each one in `assets/CREDITS.md` as made by Mr. Scott in Gemini for this project.
4. A contact sheet of every cut-out picture on a dark background goes in the session log so halos or chewed edges get caught.

**How characters move without walk frames** (the Studio's tricks, which read as alive): a bounce in step with walking speed, a lean toward the direction of travel, flip to face left or right, a squash and a white flash on each hit, a short slow-down and shake on big hits, a pop and fade when defeated, a swirl from the rift on spawn. Fliers ride higher with a shadow on the ground below and a gentle sway. Defenders recoil when they fire and glow when upgraded. Each tier (1 to 3) draws the defender a little larger with a colored base ring, and specialties add a badge.

**Free placement rules:**
- Tower defenders (archer, frost, ember, lightning, ballista, shrine) go on open ground at least a trail width from the trail's center, outside `noBuild`, and not overlapping another defender.
- Trail defenders (spike, golem, vine, barricade) snap to the nearest point on the trail and need space from other trail defenders, the rift and the anchor.
- While a defender is picked, open ground glows faintly and the ghost follows the finger or mouse with its range ring. Green ghost means it can go there; red shows the reason.
- Touch: tap to show the ghost, tap the same spot again (or Build) to place. Mouse: click to place. Both keep the Esc and tap-away cancel that exist now.

**Speed on Chromebooks:**
- The map is drawn once to a hidden background layer; each frame copies it in one step.
- Each picture is shrunk once to the size it is drawn at, so frames never draw a 256-point picture smaller.
- Sharpness capped at normal on low-power machines (the `?low` check stays), with a soft cap on sparks and floating numbers.
- Target: smooth (50 or more frames a second) with 80 creatures on a school Chromebook. The speed meter from the graphics test comes over as `?fps`.

**Damage types and badges (Step 3d).** The Studio shows five resistances with colored badges. Our own plan for the same idea is ARSENAL.md section 1 (damage types and traits, approved November 22, not built yet). Step 3d builds the ARSENAL version (Arsenal build step 1) and borrows the Studio's look: a small colored badge on each creature's health bar for each trait (orange Fireproof, blue Frostproof, yellow Grounded, gray Armored, white Shielded), and a short floating "RESISTS" tag the first time a defender's hit is cut down. Tower targeting comes in the same step: First (default), Last and Strong, picked in the defender popup and saved per defender. Ballista starts on Strong.

**Removing the 3D build (end of Step 3f):** `models.js`, `level.js`, the 3D parts of `map.js`, `game/lib/three.min.js` and `game/graphics-test.html` are deleted once the painted battlefield and world map both work, which also makes the all-in-one file smaller. Until then a `?3d` address switch keeps the old battlefield for side-by-side checks.

**Build order inside Step 3:**
1. 3b: import and cut out the art (Sonnet).
2. 3c: `art.js`, `paint.js`, Level 1 on the painted map with free placement, all World 1 defenders and creatures drawn (Sonnet builds over two sessions, Opus reviews the look and the feel).
3. 3d: damage types, traits, badges, targeting (Sonnet, Opus checks against ARSENAL).
4. 3e: Levels 2 to 5, the final level and the tutorial moved over; pads retired (Sonnet).
5. 3f: painted world map and level cards; 3D code removed (Sonnet).
6. 3g: Mr. Scott plays Level 1 on a Chromebook.

---

## 14. Milestones

Each milestone is a playable, testable step.

**December 2 demo target (updated Nov 21 for the redesign):** M3 plus a first slice of M4: one playable Thornwood level of Hold the Rift with the Rune Forge in tap mode, Spanish supports and read-aloud, and the World 1 map showing the locked levels. Speak mode only if time allows. Runs as the website, with the offline file as backup.

**Build note:** every feature records the metrics in section 12.2 from the first forge onward, saved on the device, so the reports in M10 have real history to show. The Level Clear growth screen (section 12A.2) arrives with M4 and gains the fluency line at M7.

| # | Milestone | Playable result |
|---|---|---|
| M0 | Project docs | CLAUDE.md, this design doc, session log (done) |
| M1 | Game skeleton | Title screen, Lexend font, settings menu (done) |
| M2 | First reading check | Turn-based tap battle with World 1 words (done, replaced by the redesign; its words, voices, checker and record carry over) |
| M3 | Hold the Rift core | 3D Thornwood map, trail, waves, Rune Forge, 4 defenders, 2 creatures, one playable level (done Nov 21) |
| M4 | World map and Level 1 to 3 | World 1 map with locked levels, stars, Level Clear growth screen (done Nov 21) |
| M5 | Speak mode (built Session 10) | Forge words read aloud for a bonus; Speak first setting (0 to 3 voice tries before choices show) with teacher PIN lock; test mode |
| M5b | Azure pronunciation check (built Session 11) | Speak mode scored sound by sound through the speech checker, Chrome as the backup; pin, pen, ten, win speakable again; spoken runes in Test mode |
| M6 | Full arsenal | All World 1 defenders, tier 3 specialties, hero powers (done Session 16; Armory dropped) |
| M6w | World 1 Levels 4 and 5 | Rift Bats and Splitters, short u, all five vowels mixed (done Session 17) |
| M6p | Painted battlefield rebuild | Painted map and creature art like the Studio version, World 1 on the new battlefield, painted world map (CHECKLIST Step 3) |
| M7 | Boss and Rift Seal | Thorn King, Rift Seal fluency passage with WCPM (read aloud, WCPM and personal best built in Session 14 for the final level; the karaoke beat and tempo choice come with the Thorn King) |
| M8 | Placement mission | Opening mission that places students |
| M9 | Worlds 2 to 8 | Content, maps, creatures and defenders for the rest |
| M10 | Teacher reports | Google Sheet + Apps Script reports, class overview, on-device teacher screen |
| M11 | Polish | Story, music, balance and classroom testing |
| M12 | Phone layout | Sideways (landscape) phone layout with bigger buttons and tap targets, a "turn your phone" screen when held upright. Built after the full game is set up (Mr. Scott, Session 6) |


---

## 15. Open questions

0. **Moving between devices (raised Session 6).** Progress is saved only in the browser on each device. Options: (A) sync through a Google Sheet on Mr. Scott's district account with a student code and PIN, shared with teacher reports (M10), recommended; (B) a save code typed on the other device. Waiting on Mr. Scott's choice. Phone play itself is decided: M12, after the full game is set up.

1. ~~Final game title~~ Decided: Rift Runners
2. Story and setting: who is the player, and what are they fighting? Starting idea from the title: rifts are tearing the worlds apart and the player runs through each world to seal its rift.
3. District approval for speech recognition in Chrome on student Chromebooks (and for Azure Pronunciation Assessment if M5 picks it)
4. Azure Speech account setup and voice choice (English and Spanish); confirm Azure terms allow the generated audio in a public classroom game; source for any phoneme clips that need recording
5. Art source: CC0 pixel art packs (for example Kenney or OpenGameArt), AI-generated art, or a mix
6. District approval to send student-code progress data to a teacher-owned Google Sheet
7. Mastery threshold and how many words per battle
8. Fluency goal on boss passages (use published oral reading fluency norms to set it)
9. ~~Hearing a word before casting~~ Decided Nov 21: counts as help, smaller hit.
10. ~~Final consonant blends~~ Decided Nov 21: they wait for World 2 with the other blends. Mr. Scott handed reading instruction decisions to Claude; they are recorded in this file as they are made.

## 16. World 3 boss level (decided December 6, 2026, Claude)

- **The World 3 boss is the silent e capstone, with no new pattern.** Locks a_e, i_e, o_e and u_e together, 25 a_e, 16 i_e, 15 o_e and 5 u_e real words (61), and 6, 6, 6 and 5 runes (23, rune share 0.30). e_e is left out of the locks (it has only these and theme at W3-L3). Because nothing new is taught, the level has no new rule card, sound or rule clip; the new code is only the hint wording and the voiced s fix.
- **Every World 2 and 3 consonant pattern appears inside silent e words**, not as separate locks: start blends br, bl, cl, cr, dr, fl, fr, gl, gr, pl, pr, sc, sk, sl, sm, sn, sp, st, tr, the three-letter blend thr (throne), and the digraphs sh and ch (shape, chose). No end blends, endings, soft c or soft g are in the list, so the level tests the silent e rule and not a second skill. Words that carry a blend are still locked as the silent e vowel.
- **Mixed on purpose.** The four vowels are mixed in one pool (the plan's table is the pool). The student must choose the long vowel from the first letter pattern, not from the level's lock order. The tap choices keep that honest: the first choice for most words is the short-vowel partner (hope: hop), as in W3-L4's review words.
- **Spanish swap sets are the choices for five words** (chose, vote, broke, brave, blaze). That removes the short-versus-long contrast for those five words only; the other 56 keep it. A student on Spanish L1 mode passes bote for vote in speak mode by design (b and v count as the same there), and the tap choice is where the swap shows.
- **u_e says two sounds.** yoo in use, cube, cute and the rune mume; plain oo in rule and tune and in the runes fluze, trute, lufe and sluze (u after l or r says oo in English). This follows S-64. The oo rune count is high (4 of 5) on purpose: it gives the oo rule card practice that the five real words cannot.
- **The s before a final silent e.** Say z in use, fuse, these, chose, rise and rose, and s in base. The game now plays z for the s tile in those words (S-119). The speech checker still treats s and z as the same sound (older rule), so a student saying "rice" for "rise" is not caught by speak mode; the tap choices (rid, ride) catch the vowel only.
- **No heart words in this level.** The World 3 heart words (do, does, one, two, who, what, where, there, here, come, some, from, your, are, have, give, he, she, we, me, be, go, no, so, my, by, all, for, or, put, push, pull, full, into, onto, want) are saved for the Rift Seal and scout reports at the boss level and later.
- **use is the verb /juz/** (the clip already says it) and its Spanish gloss is "usar".
- **throne is an o_e word here** (target tile o), though it is a three-letter blend word in The Silver Crown. Same clip, two entries.

## 17. Balance Lab rule for reading extras (decided December 6, 2026, Claude; card schedule Mr. Scott)

**Balance Lab rule for reading extras (Claude, Dec 6, 2026; prompt S-124).** Battle orders, scout reports and the Rift Seal pay crystals counted as word reads, sized by reading time (a Forge word card about 10 seconds; connected decodable text about 60 words a minute in World 3, rising 8 a world to 100 in World 8). One word read pays a clean real word: 18 read aloud, 12 tapped, times the world reading pay scale. Battle order: 1.5 words, starting W3-L5. Scout report: 2 words (Worlds 5 and 6) or 3 (Worlds 7 and 8) for the reading, plus 1 word for a question right on the first try, starting W5-L2. Cards (orders and scout reports together) a level, Mr. Scott, Dec 6: 3 in World 3, 4 in World 4, 5 in World 5, every gap from Wave 2 in Worlds 6 to 8; at most one a gap, none before Wave 1, spread evenly with the early gaps free first; once scout reports start the cards take turns, scout report first. Rift Seal: 5, 6, 7, 8, 9, 10 words in Worlds 3 to 8, once, before the last wave, the same at every Teacher length; Read it again pays nothing more. Misses pay the Forge help share. None of them touch the battle, the Mega streak, the locks, hero power charge or the wave word count. Measured on the robot (Studio 82d82d1, seeds 101 and 202): extras are 1 to 2% of crystals on W3-L5, about 4% on World 4 levels, about 9 to 10% on World 5 scout levels and 8 to 17% on boss levels; reading share rises 1 to 3 points; Tune to ramp raises health about 5 to 10% in Worlds 4 and 5 and up to 14% on World 8 boss levels. Boss final waves are graded with the closest-call measure once the Seal is in, and finalBoost is raised if the boss wave becomes a walkover.

Full table and scratch results: `docs/LAB-READING-EXTRAS.md`.

## 18. Speech rules from Mr. Scott's Dec 6 mic test (decided December 6, 2026, Claude; prompt S-125)

- **First sound of a word: swap only under 45.** The mic often clips the start of a word, so Azure scores the first consonant low and guesses a neighbor (peg 50, bike 54, vodge 55, all read right). Real first-sound misreads in every saved test scored 0 to 3, and many real first-sound swaps score high anyway (fit for pit 64, fed for bed 64), so the old 60 limit caught nothing that 45 misses. Last sounds keep 60 (net heard as nep, red heard as ret are real misreads at 30 and 41).
- **ch, sh and tch: trust Azure's own first guess.** When Azure's first guess is the right sound at 90 or more and the sound scored 40 or more, it passes (jetch tch 66 and 46 with tch first at 92 to 100). A swap to the other sound still misses because Azure's first guess is then the other sound.
- **x needs its k.** x is two sounds. A k under 70 that Azure did not guess as k or g at all is a consonant miss ("nest" for next). It does not count toward Voice Check, like other consonant misses.
- **Short e before ng is tap only in runes** (veng, freng, theng). Azure hears the ng as n there (veng ng 22 and 3 read right), and in Gulf Coast speech short e before ng moves toward short i, the same reason as the pin and pen rule. Spoken ng runes stay: sping, grong, frung. Real words with short e before ng are already out (length was dropped from W3-L4).
- **Not changed, with reasons.** The vowel after j, ch, sh and y stays exempt from the vowel swap check (Nov 30): it lets "job" pass for jab and will let "jitch" pass for jetch, but it also saves correct "jut", and the data is three tries to one. More tries asked of Mr. Scott. s and z stay the same sound (recorded decision), so "sess" passes for zess.



### 18b. World 6 words on the mic: miss, doubt or pass (decided December 24, 2026, Claude; prompts S-390 and S-406)

- A long word is checked in three steps. Every part must be heard. A sound that is clearly another sound is a miss (S-390). A sound the checker is unsure about is a doubt (S-406).
- **A doubt is never a miss.** The Forge asks one Sound check with the word's own three choices. A right tap pays as a spoken read. A wrong tap is a normal miss.
- Why: on saved answers, about half of the wrong readings that pass look the same as right readings. Calling them a miss would refuse about 1 good reading in 20, which costs a struggling reader more than a tap does. The tap is also the firmer check: the student must match print to sound.
- The limits come from saved checker answers, with half of the newest words held back as a fair check ([Test 178](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). About 1 right reading in 30 gets the tap.
- Known limit: some wrong readings (quite for quiet, hondred for hundred) leave no trace in the checker's answer and still pass. Tap mode and the Rift Scan stay the firm checks.

## 19. W4-L2 The Mirror Shoals reading (decided December 11, 2026, Claude; brief `docs/BRIEF-W4-L2.md`)

- **Locks igh, oa, ow (snow and cow), ou**, the word plan's pool as written: 59 real words, 22 runes (8 igh, 7 oa, 7 ou), rune share 0.28. Rechecked Dec 11: 0 flags.
- **ow is the first lock with two sounds for one spelling.** Each ow word carries its own sound: vowelSound `ow_cow` (new key) for how, now, down, town, brown, crown, crowd; the long o for show, low, grow, slow, throw, snow, bowl, own. The vowel tile, Slow blend and speech checking use the word's own sound. The rule card teaches flexing: "ow can say o, like in snow, or ow, like in cow. Try one sound. If it is not a word you know, try the other." There are no ow runes, since a made-up ow word has no right answer.
- **ou says /ow/** (out, cloud) in every pool word. ou words that say other sounds (soup, touch, could) stay out until later worlds or are heart words.
- **Speech:** igh, oa and ow (snow) want the long vowel from the pattern, the same as the Saltglass Shore teams. ou and ow (cow) want /ow/; stage 2 checks the saved mic tries and Azure's guesses for /ow/ before writing that rule.
- **Battle orders** call the Mirror Crab "the glass beast" (crab fails the school-word check) and the Deep Lurker "the big beast" or "the big one" (lurk has ur, taught in World 5). Bank of 48 in `docs/W4-L2-ORDERS.md`, 0 flags.

## 20. Sound clips and the learning card (decided December 12, 2026, Claude; prompts S-178 to S-180)

From Mr. Scott's learning card check (`learning-card-check.html`) and Claude's measurements on Studio ae16243.
- **Single sounds are spoken, never sung.** A sound clip (`snd:`) is one short spoken sound at the voice's normal speaking pitch, falling a little at the end like a spoken word. A clip held on one flat note sounds sung and teaches a sound that is not in the word (snd:a, snd:o, snd:a_e and snd:o_e held one pitch for 0.44 to 0.60 s).
- **Short vowels are clipped:** 0.20 to 0.30 s of sound. Long vowels say the letter's name: 0.35 to 0.50 s. If the voice holds or sings a bare sound, the vowel is cut from a spoken carrier word (at, on, ape, oak).
- **Rule lines have quiet at both ends:** 0.10 to 0.20 s before the first word and 0.25 to 0.40 s after the last, never cut into a sound, no pause inside longer than 0.8 s.
- **A card that covers two spellings gives each its own key word row**, picked by the word: long_closed (kind, old), ow (snow, down), kn_wr (kn /n/ knot, wr /r/ wrap; S-181). Never a row whose sound has no clip.
- **The full card breathes:** 700 ms after the rule line, 350 ms after the sound, 200 ms after "as in", then the key word. The parts must not run together; a student needs to hear where the sound ends before "as in".

## 21. The Rift Scan baseline (decided December 13, 2026, Claude; `docs/RIFT-SCAN.md`)

**Changed December 29, 2026 (Mr. Scott):** the scan keeps its 48 words and three stories. The end scan is the same test in the same three parts, after World 8 Levels 1, 2 and 3, finished before the final boss. The plan for 64 new words is cancelled: more testing in World 1 would make students stop trying. Growth in reading is checked with a fluency test at school after the game. The words and rules are in [RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md). Where the text below differs, that page wins.

- **Changed Dec 17 (Mr. Scott):** the baseline comes in three parts after World 1 Levels 1, 2 and 3 (S-261 to S-263), and there is only one more scan, at the end, the same test (S-264). No re-scans after boss levels. Fluency between the two comes from Rift Seal records, which keep the cold first read (S-265). The lines below are the Dec 13 plan.
- A calm screen before the first level, after the student code is entered: a word check (12 groups of 2 real and 2 made-up words, World 1 to 4, stop after two groups in a row with 1 or 0 right) and three matched cold reads decodable through World 3, each with a detail and an inference question.
- Same words and passages at every re-scan (after each first boss win, or when a teacher starts one). The passages appear nowhere else in the game, so practice cannot inflate them.
- Hearing a word is always allowed and counts as not right. No timer on screen; reading time is measured quietly (the Rift Seal method). Tap path: no words a minute.
- Kept number: the middle words-correct-per-minute of the passages read aloud. Stop rule: under 10 words right on passage 1 skips passages 2 and 3.
- Basic Training (placement) stays as it is and still opens levels; the Rift Scan opens nothing.

## 22. W5-L1 Cinder Gate (decided December 15, 2026, Claude; brief `docs/BRIEF-W5-L1.md`)

- **Locks ar and or,** the first r-controlled vowels. Pool 60 real words (30 a side), 20 runes, rune share 0.25.
- **Speech:** ar wants /ar/, or wants /or/; saying one for the other is a miss and shows the card. for, or and four sound the same: tap choices never put for against four or or against oar.
- **Tile sounds:** the ar and or tiles play their r-controlled sound; a final se after or says /s/ (horse, as in house); final ce says /s/ (force) and final ge says /j/ (large, charge, forge).
- **Spanish:** ar against or carries the short a and short o contrast (farm and form both in the pool). Swap sets sh/ch and b/v.
- **Two rule cards,** one per pattern (stage 2 change: one lock, one card). ar: "When r comes after a, the two letters make one sound: ar, like in car. You do not hear short a." or: the same with o and corn. Key words car and corn.
- **Orders:** 48 cards, 5 a battle; scout reports start at W5-L2. Intel cards have no audio from World 5 (teacher read-aloud still works) and are written to the grade level, meaning first.

**Stage 2 additions (Dec 15, with the Words batch, `studio-code/S-233`):**
- **Each word's checked vowel is its pattern.** Before, an ar or or word could pass on the whole-word score alone. Now "for" said for "far" is a miss, and so is "fur". Only ar and or words use this path; saved mic tries from older levels score the same as before (1,551 of 1,551).
- **Tap choices:** the near choice swaps ar and or (farm, form); the far choice uses ur or another known pattern. Six of the word plan's seven swap sets are used.
- **Classroom-safe choices:** chart no longer has "shart" as a choice (it uses chort and churt). No choice is dork, fart, fark, furk or harse.
- **Tile sounds added:** a final ve says /v/ (carve).
- **for and or** were World 3 heart words. In this level they are pattern words and count toward the or lock.
- **Voice fit pair:** farm and form.
- **World name:** "World 5: The Ashfall Caldera" (the Studio's planned name; section 5 says Ashfall for short).
- **Battle order 35** reads "Short on cash? Read a rune." The draft said gold; the game's money is crystals, and crystals, gems and funds do not pass the word check.

## 23. W5-L2 Lava Steps and scout reports (decided December 15, 2026, Claude; brief `docs/BRIEF-W5-L2.md`)

- **Locks er, ir, ur:** one sound, three spellings. Pool 58 real words (17 er, 19 ir, 22 ur), 22 runes, rune share 0.28. Two runes changed from the word plan because they were also Spanish swap choices: virth became pirth, shirp became flirb (0 flags).
- **Speech:** all three want the same r-controlled vowel (/ɝ/, as in her). The mic cannot tell the spelling, so speech checks the sound only; the spelling is taught by the three locks, the runes and the tap choices. Saying /ar/ or /or/ for an er, ir or ur word is a miss and shows the card (the S-233 checked-vowel rule). With the Spanish voice fit on, a clear vowel before a tapped r (/ɛɾ/, /iɾ/, /uɾ/, the Spanish way to say it) gets the S-128 two-sound tap check, with the word and its ar or or near choice, never a plain miss.
- **Tap choices are heard, so a choice never sounds like its word.** For this level that rules out every other spelling of the same sound (bird: burd, berd) and every homophone in the pool (herd and heard, fur and fir, turn and tern, surf and serf, per and purr, whirl and whorl). The near choice swaps the vowel for ar or or in the same frame (turn: torn, tarn); the far choice uses another known pattern. Classroom-safe check on every choice (no shart, no farst).
- **Tile sounds:** the er, ir and ur tiles all play the one r-controlled sound (one clip, three keys). Final se after r says /s/ (nurse, purse, verse), final ve says /v/ (serve, nerve, curve), final ge says /j/ (merge, urge, surge), as already built.
- **Three rule cards,** one per lock, each ending with the same line. er: "When r comes after e, the two letters make one sound: er, like in her." ir: "...after i... ir, like in bird." ur: "...after u... ur, like in turn." Shared last line: "er, ir and ur all say the same sound." Key words her, bird, turn.
- **Heart words with this sound** (World 5): heard, learn, earth, early, search (ear says /ɝ/). They stay heart words. The w rule words (word, work, world) wait for W5-L3.
- **Spanish:** Spanish has no /ɝ/, which is why the voice fit gets the tap check above. Swap sets sh/ch (perch, shirt, birch, chirp, church) and b/v (verse, verb, birth, bird, birch). Voice fit pair: burn and barn (barn's clip is from W5-L1). Cognates: term, serve, nerve, verse, verb, germ, firm, curve, urge (marked * in the word plan).

**Scout reports (from W5-L2; Mr. Scott's Dec 6 rules, details Claude's call):**
- **What it is.** A card between waves, built like the battle order card (S-146). It names the creature types in the next wave in the order they come, in 1 to 2 decodable sentences (World 5), with no tower hint. Every word can be tapped to hear. The student taps Ready, then answers one question: "What will come first?" with three word choices (each can be heard): the right creature, one that comes later in the same wave, and one more from the same wave. Right on the first try pays 1 word; a miss pays the help share (Expert gets a second try, as with orders). The reading pays 2 words (Worlds 5 and 6). The Lab already counts this (S-124, `readingExtras.ts`).
- **When.** The card schedule already built: in World 5, five cards a level, taking turns scout report then battle order, so scout reports come before Waves 3, 5 and 7. Reports for Waves 2, 4 and 6 are written too, so a later schedule change needs no new text.
- **Text is written per level and checked in code.** Each level carries its reports (wave number, text, right answer, two wrong answers). A unit test at stage 2 checks every report against the level's waves: every type named is in the wave, in the order of first appearance, nothing missing, and the right answer is the first group's creature. Easy's wave list keeps the same types in the same order (smaller flocks), so one report fits every difficulty.
- **Pictures (Mr. Scott, Dec 15):** words only on the report; the creature pictures show after the student answers.
- **Names.** No plural or -s endings before World 7, so types are named in the singular: "the drake", "the mite herd", "the imp flock", "the quick beast" (Tide Runner), "the float beast" (Jelly Drifter). The waves are built so each one leads with a different creature; otherwise the question would always have the same answer.
- **Teacher report.** Scout questions are the first "detail" comprehension items. Stage 2 adds a count (asked, right first try) to the record only if record format version 1 has room for it without a format change; otherwise it waits for the report work.
- **Stage 2 decisions (Claude, Dec 15).** herb left the pool for perm (American "herb" drops the h, so it does not decode). Two new sound clips: squ (squirm) and nt (burnt). During the scout question the report stays on screen and can be reread (this is finding a detail in text, the same as keeping the order's sentence up). The card closes 3 seconds after a right answer, or on Got it, so the creature pictures can be seen. Bunker Buster's armor crack now counts in the Lab as well as the game. Known limit: with the Spanish voice fit on, a clear short vowel with no r (bid for bird) also goes to the two sound tap check.

## 24. W5-L3 Obsidian Hall (decided December 16, 2026, Claude; brief `docs/BRIEF-W5-L3.md`)

- **Locks ore, oar and the w rule.** Pool 57 real words (15 ore, 7 oar, 27 w rule, review 5 ar and 3 or), 23 runes (10 ore, 13 oar), rune share 0.30. 0 flags.
- **ore and oar** say /ɔr/, the same sound as or (W5-L1). Speech checks the sound; the spelling is taught by the locks, the runes and the tap choices, as with er, ir and ur. Saying /ar/ is a miss with the card.
- **The w rule is one lock with three sounds.** wa says /ɑ/ (want, watch, wash, swap, swamp, swan, wand, wasp, squad, squash, squat, swab); war says /ɔr/ (war, warm, warn, ward, warp, wart, swarm); wor says /ɝ/ (word, work, world, worth, worst, worse, worm). wall follows the war sound before ll (/ɔl/). Each w-rule word's checked vowel is its rule sound (the S-233 checked-vowel path): want said with the short a of "ant" is a miss with the card. qu counts as /kw/, so squad, squash and squat follow the rule.
- **No w-rule runes.** A made-up word like "wab" does not tell the student which of the three sounds is meant, so the rune would test guessing. The w-rule lock fills from real words only (27 in the pool, enough for the lock).
- **Tile sounds.** In a w-rule word the vowel tile plays its rule sound: the a tile after w plays /ɑ/, the ar tile after w plays /ɔr/, the or tile after w plays /ɝ/. Every one of these plays a clip already recorded (snd:or, snd:o, snd:er, snd:aw), so no new sound clips (stage 2). The ore and oar tiles play the or clip.
- **Tap choices.** Never another spelling of the same sound (store: stoar, stor) and never a homophone: ore, oar and or; bore and boar; sore and soar; hoard and horde; wore and war; core and corps. For a w-rule word the near choice swaps the w for another consonant so the plain sound comes back: war and jar, warm and farm, word and cord, worm and form, want and pant, wash and cash, watch and match. The far choice uses another known pattern. Classroom-safe check on every choice.
- **Rule cards (three).** ore: "When o, r and e come together, they make one sound: ore, like in more. The e is silent." oar: "When o, a and r come together, they make one sound: oar, like in roar." Both end: "or, ore and oar all say the same sound." w rule: "A w can change the vowel after it. a after w says /o/, as in want. ar after w says or, as in war. or after w says er, as in word." Key words more, roar, war.
- **Heart words.** word, work and world are no longer heart words from this level (the w rule reads them; they count toward the lock). four, pour, door and floor stay heart words (oor and our).
- **Spanish.** Swap sets sh/ch (shore, chore, watch, squash, harsh) and b/v (bore, board, boar), from the word plan. Spanish has no /ɑ/ against /æ/ contrast, so the voice fit pair is wash and cash. Spanish speakers often say a clear /a/ for wa words; with the voice fit on, that gets the S-128 two-sound tap check (wash and cash), never a plain miss.
- **Cards.** Names in the singular: "the knight" (Obsidian Knight), "the shade" (the Smoke Shade, code id `smokephantom`; named by Mr. Scott, Dec 16), "the beam" (the Prism's shot), "an eye" for the Sentinel Lens ("Keep an eye on the road", as on Barnacle Wreck), "the throne" for the Anchor. "hall" and "fall" fail the check (all says /awl/), so no card says hall; "lens" reads as len plus s.
- **Fight rules (Claude, stage 2, Dec 16).** A Harpoon is not an arrow, so it hurts the Obsidian Knight. The shield's blast exception means a tower whose Level 3 bursts (splash), and damage over time is not a blast. Solar Prism draws two beams on one creature and counts one damage.

## 25. W5-L4 Charger Ridge (decided December 17, 2026, Claude; brief `docs/BRIEF-W5-L4.md`)

- **Locks air, are, ear (near), eer.** air and are say /ɛr/ (chair, care); ear and eer say /ɪr/ (near, deer). Pool 59 real words, 24 runes (air, are, eer; no ear runes, because a made-up ear word could be read three ways), rune share 0.32. 0 flags. rear leaves the pool at stage 2 (teen classroom), leaving 58.
- **Speech checks the sound only;** homophones in the pool (stair and stare, flair and flare, hair and hare, fair and fare, dear and deer, shear and sheer) are all accepted. /ɪr/ for an air or are word, or /ɛr/ for an ear or eer word, is a miss with the card (S-233 checked-vowel rule).
- **Tap choices:** never the other spelling of the same sound and never a homophone (also bare and bear, pair and pear, peer and pier). The near choice swaps /ɛr/ and /ɪr/ in the same frame (chair and cheer, stair and steer, spare and spear); a made-up one where no real word fits (care: keer). Classroom-safe check on every choice.
- **Tiles:** two new sound clips, snd:air and snd:ear. air and are tiles play snd:air; ear and eer tiles play snd:ear. The are tile's e is silent.
- **Rule cards (four),** key words chair, care, near, deer. air and are end "air and are say the same sound"; ear and eer end "ear and eer say the same sound". The ear card says "often", because bear, pear and wear (/ɛr/) and earth, learn, heard, early and search (/ɝ/) stay World 5 heart words.
- **Spanish:** both vowels exist in Spanish; the American r is the hard part, so a clear vowel before a tapped r gets the S-128 two-sound tap check with the voice fit on. Voice fit pair chair and cheer. Swap sets from the word plan.
- **Cards:** "the rock beast" (Rock Charger), "the hound" (Ember Hound), "the shock trap", "the flare" for the Rift Anchor (a beacon fire; beacon has two syllables), "the west ridge" and "the east ridge". No card says "guard" (gu fails the check). Orders and scout reports: `docs/W5-L4-ORDERS.md` (0 flags).

## 26. W5-L5 Titan Forge, the World 5 boss (decided December 17, 2026, Claude; brief `docs/BRIEF-W5-L5.md`)

- **Locks by sound, four:** ar; or (or, ore, oar); er (er, ir, ur); air (air, are). Each lock counts every spelling of its sound, as World 4's ea lock counts both ea sounds. It needs a per-level lock list in the code (the global lockKeyFor rule would change Lava Steps, Obsidian Hall and Charger Ridge). ear, eer and the w rule are review with no lock.
- **Pool:** 60 real words, 22 runes, rune share 0.30, 13 swap sets, 0 flags (`docs/word-plan.json`). Every word and rune is taken from W5-L1 to W5-L4 with its tiles, tap choices, speech rule and clip, so nothing new is recorded for the pool. No new rule card.
- **Cards:** "the forge lord" (the Ashfall Titan), "the blaze" (Fire Elemental), "the sun torch" (Plasma Cannon), "the flare" (Rift Anchor). No "fire", "gun", "lava" or "golem" (two syllables). 40 orders, scout reports for Waves 2 to 7 (two Wave 7 texts), Intel and the Seal "The Forge Went Dark" in `docs/W5-L5-ORDERS-AND-SEAL.md`, 0 flags; one new clip, heart.
- **In the code (stage 2, Dec 17):** the per-level lock list is `lockGroups` on the level (ore, oar count for or; ir, ur for er; are for air). The progress record for each spelling is unchanged; only the level's lock groups them.

## 27. W6-L1 Skyport Docks, the first two-part words (decided December 18, 2026, Claude; brief `docs/BRIEF-W6-L1.md`, stage 2)

- **Syllable tiles.** Each World 6 word shows two tiles (sun | set, bas | ket) with a thin split mark between them on the rule card and in the Rune Forge. The split is the target (targetTileIdx 1).
- **Tile sounds.** A compound part plays its `syl:` clip if recorded, else its own word clip (`part:` key). A VC/CV part or rune part plays only its own `syl:` clip (`syl:` key), said the way it is spelled, so "ton" in button is never the word ton. Slow blend: part, 320 ms, part, then the whole word.
- **VC/CV rule line:** "Two consonants in the middle? Split the word between them. Read each part, then put them together: bas, ket, basket. If it does not sound quite right, say it the way you know it." The brief's "Each part has a short vowel" is dropped: mar, per, for, cape, cue and low in the pool break it.
- **Compound rule line:** "Two small words can join to make one big word. Find the two words. Read each one, then put them together: sun, set, sunset."
- **Speech:** a two-part word counts as read only when both parts are heard. The scorer splits the sounds between the first two vowels and checks each part's consonants and the whole word, so relaxed vowels (butn, comun) pass and "bas" alone is a miss. Runes are tap only in World 6.
- **Tap choices:** one choice changes the vowel of a part, the other a consonant at the split; none changes only a relaxed vowel; no t and d swap (they blur in the middle of a word); no c before i, e or y unless the word has it; no choice whose sounds run together into the word's sound when said (t then sh sounds like ch). Each choice clip says the shared part the way the real word says it and the changed part in full.
- **Health and traps:** 0.12, 0.20, 0.24, 0.22 with the S-284 Shock Trap; full trap power (the ground-hold check passes at full power).
- **World batch (Dec 18, Claude, S-290 to S-294):** the Drone Bay's drones zap; the Hover Bot is a shielded ground creature; contact's choice is cantact (S-287 had cintact, which the clip list never had).
- **Scout report questions from World 6 (Mr. Scott, Dec 18: every report asked "What will come first?" and students hunted for the word after "first"; questions Claude's call).** Each report carries its own question. World 6 asks sequence questions of four kinds: what comes last; what follows a named creature ("What will follow the bot?"); what a named creature follows ("What will the shade follow?"); and which one will not come in this wave (the wrong choices are both in the wave). "before" and "after" wait for open syllables and endings, so "follow" carries both directions. No two reports in a row ask the same kind. The report text never says "first" or "last", never opens with the answer, and puts the creatures out of time order in some reports ("The wing will come at the back of this wave. The shade will slip out to start it."), so the order has to be built from the whole report. Every word of the question can be tapped. A miss shows "Answer:".
- **World 5 scout questions (Dec 19, Claude, S-297; text in `docs/W5-SCOUT-QUESTIONS.md`).** World 5 asks detail questions of four kinds: what comes first, what comes last, which one will not come in this wave, and which one does an action named in the report ("What will charge out?"). The same text rules as World 6. No two reports in a row ask the same kind, and the three cards a student sees in one battle (before Waves 3, 5 and 7) ask three different kinds. "start", "lead", "at the back" and "at the end" appear in reports of every kind, so no single cue word gives the answer. A "not in this wave" answer may be any World 5 creature the student has met, as long as its word has a clip. "follow", "before" and "after" stay out of World 5 (two syllables or not taught yet).
- **Question order (Claude, Dec 24, S-412).** Each World 6 level asks its three shown kinds (before Waves 2, 4 and 6) in its own order, so the level before does not give away what will be asked. Later worlds follow the same rule: check a new level's order against the levels before it. No report says "close it out" (the clip for close is the "near" word).
- **Scout report bonus from W6-L2 (Mr. Scott's idea and decisions, Dec 19; details Claude's call; pay and final wording set in the W6-L2 brief, section 28 below; prompt at W6-L2 stage 2).**
  - **Why.** Answering from memory builds stronger learning than answering with the text in view. Trying alone first and getting the text back as help is a least-to-most prompt order, and paying more for the unhelped answer keeps students from leaning on the help. The student chooses the harder path, so it is a dare and never a surprise test.
  - **The flow.** The student reads the report and taps Ready. The question stays hidden. Two buttons show: answer with the report showing, or hide the report for a bonus (the bonus amount is on the button). The question must stay hidden until the pick, or the student finds the answer and then hides the report.
  - **Report showing.** Works as today: the question and three choices under the report.
  - **Report hidden.** Only the question and the three choices show. Right on the first pick pays the bonus. A miss pays nothing yet: the report comes back in a new color with a short label ("Look back"), the wrong pick is crossed out, and the card says "You get one more chance" (changed in the brief: "another" has no split a student at this level can read). Right on the second pick pays a little under a normal right first pick, so a blind guess is never a free shot. A second miss pays the same as a miss today. The floor never drops below today's miss pay.
  - **No pointing.** The returned report does not mark where the answer is. The "Answer: ..." line (S-292) shows only after the final miss.
  - **Color is never the only signal.** The new color comes with the label.
  - **No timer and no wait** on any step. No mic and no typing, so Tap only students have the full feature.
  - **Proof of reading.** Today the reading pay is handed over at the Ready tap with no check (World 5 Tap only: 32 at Ready, 16 for a right answer, 5 for a miss, so skip and guess earns about 41 of 48). From W6-L2 most of the pay sits on the question (starting point for the Lab: about a quarter at Ready), with the total for a careful reader about the same and the bonus above the mic pay for a right first pick. The smaller Ready pay is not announced.
  - **Starts at W6-L2 and carries forward (Mr. Scott).** A student who reaches World 6 is reading connected text. World 5 and Skyport Docks keep their pay and their card as built, hole included, so no closed level is reopened.
  - **Framed as a reward (Mr. Scott).** One message, shown once on the first W6-L2 scout report, is also the directions clip, and a speaker button replays it on every card. Draft: "You made it this far, so you have earned a new challenge. Hide the report before you answer and win bonus crystals. If you miss, the report comes back and you get another chance." Spanish caption for students who use that support. Claude checks the words against the clip and school-word rules in the brief.
  - **Bonus size.** Reports name six or seven creatures, some out of time order, and questions such as "What will not come in this wave?" need the whole report held in memory. The Lab sets the bonus with that in mind; many students will miss at first.
  - **Battle orders do not change.** An order is one short sentence whose check is a blank, so hiding it leaves no question to ask.
  - **Later, not in this batch:** reading the report aloud on the mic, scored like the Rift Seal, as stronger proof of reading. The Rift Seal tap path has the same guess hole (one pick decides 60 against 18 in World 3); Mr. Scott wants to talk about the Rift Seal next.
- **Rift Seal: practice, privacy and the tap path (talk with Mr. Scott, Dec 19; Claude's plan, no prompt yet).**
  - **The question.** The Seal is meant to show reading fluency, and reading aloud is never required. Mr. Scott asked for a middle ground and how far a tap fluency number could be trusted.
  - **No tap fluency score.** Fluency is accuracy, rate and expression, and only reading aloud shows accuracy. A tap path can time silent reading, but it cannot tell reading from skipping, a 40 word passage is too short a sample, the pay rewards a fast Done tap, and one pick among three is right by luck a third of the time. Published silent measures (maze) need a strict clock, which breaks the no timers rule. A tap number is never labeled words correct per minute and never goes in an IEP note.
  - **The rule stays.** Reading aloud is never required to play or to earn. The Seal offers a fluency score on the mic and takes nothing from students who tap. The student already chooses at every Seal, and the record already stores words per minute for a mic read and nothing for a tap read.
  - **The Seal is fluency practice; the Rift Scan is the test.** Students reread a Seal many times, so its scores rise from practice. Repeated reading with a personal best is a sound fluency method. The fluency number for a teacher's records comes from a Rift Scan the teacher starts with one student.
  - **Why students tap (Mr. Scott).** Mostly because they will not read aloud in front of others, far more than mic trouble or speech differences. His trial students did not mind, but they were strong readers or one on one with him, so that is not a fair sample. Most play will be at home or in spare time at school, so most Seals already come up in private. The aloud or tap split in the records will show the real picture.
  - **To build, in order.** (1) Private result: after an aloud read show a plain "Seal closed" and let the student tap to see the words per minute and missed words (small, one prompt). (2) Stronger tap check: two or three questions in place of one pick, which closes the guess hole (World 3: one pick decides 60 against 18, so a blind guess averages about 32); needs new questions for the three passages.
  - **Held back.** A "read again" list with a one-time bonus for a first aloud read in private: only if the records show many tap reads at school. A quiet silent-rate record under its own name, teacher view only: optional, low value. A teacher scoring screen (student reads to the teacher, teacher taps missed words): later, for students the speech checker scores badly.
  - **Not to do.** No wider pay gap between aloud and tap. No timer or visible clock.
  - **For Mr. Scott to test by hand:** a headset mic with a low voice on a Chromebook. The Seal's "too quiet" fallback may send soft readers to the tap path and may need tuning.

## 28. W6-L2 Hangar Nine: open syllables, the flex and y as a vowel (decided December 19, 2026, Claude; brief `docs/BRIEF-W6-L2.md`)

- **Locks:** open syllable (ro-bot), flex (cab-in), y says long i (fly), y says long e (happy).
- **Teaching order.** One consonant between two vowels: split before it first, so the first part ends in a vowel and the vowel is long (ro | bot). If that does not make a word the student knows, flex: split after the consonant and try the short sound (cab | in). y at the end of a short word says long i; at the end of a longer word it says long e. The game always shows the right split; the flex is taught by its rule card and by Slow blend.
- **Pool:** made-up word share 0.15 (the Dec 17 rule for two-part words), 64 real words (28 open, 16 flex, 8 y long i, 12 y long e) and 12 runes, all tap only (8 two-part with an open first part, 4 one-part ending in y). 0 flags. Dropped from the Dec 6 draft: climate (its second part says "mit"), crisis, item, lucky, city, study, modern, novel, panel. Added game and sky words (defend, begin, bonus, moment, silent, radar, glider, sonic) and y words (sunny, sixty, funny, windy, fifty). empty and angry wait for W6-L3 (three consonants in the middle). foggy was dropped: its "gy" part alone reads like the start of gym. Runes with a real word inside are not used.
- **Tiles.** Two-part words keep syllable tiles with the split mark (ro | bot, cab | in, hap | py). One-part y words use sound tiles (fl | y), and the y tile plays long i. A part that is one vowel (o in open) or that ends the word in a vowel (ro in hero) has its own clip with the long sound.
- **Four rule cards:** open, flex, y long i, y long e (drafts in the brief, section 10).
- **my and by** have been heart words since World 3. From this level they follow a taught rule.
- **Tap choices.** Open word: one choice is the short reading of the first part. Flex word: one choice is the long reading. y word: one choice swaps the two y sounds. The Skyport Docks rules still apply.
- **Names in the reading text:** the Jet Trooper is "the jet", the Riot Mech is "the tank" (mech has ch that says k), the Rift Anchor is "the radar post", the hangar is "the base", the straight road is "the runway".
- **Scout reports are short enough to hold in mind:** four to six creatures, two to four sentences, and Waves 2 to 5 carry four creature kinds each, because the bonus asks the student to answer with the report hidden.
- **Scout report bonus, final pay and wording (from W6-L2 forward).** In Forge words: Ready 0.75, right with the report showing 2.25, right with the report hidden 3.25, right on the second chance 1.5, a miss pays the help share, and Expert's second try with the report showing pays as today. In World 6 crystals (mic on / Tap only): 21 / 14, 62 / 41, 89 / 59, 41 / 27, 5, 9. A careful reader who keeps the report earns what they earn today (83 against 82). The bonus on the button is exactly one Forge word. Skip and guess with the report showing drops from 67 of 82 to about 45 of 83. The second chance pays two thirds of a normal right answer: at the next step up, hiding, guessing and reading the returned report would pay the same on average as answering with the report showing, so the guess would be free. Buttons: "Keep the report" and "Hide the report: +27 bonus" (the real number for that student). Message, also the directions clip: "You made it this far, so you get a new dare. Hide the report, then answer, and win a bonus. If you miss, the report will come back and you get one more chance." ("challenge", "earned" and "another" came out: not readable yet.) The Lab run in the brief (section 11) shows the bonus moves no win, so health does not change for it.
- **What the bonus does not fix:** a student who never reads, always hides and guesses twice earns about 66 of 83. The guard is two counts in the level record (cards answered with the report hidden, and how many of those were right on the first pick), if Mr. Scott approves them.
- **Game calls made with the reading in mind (Claude):** the Sonic Cannon is a road defender whose damage a shell halves, and Ember Hounds do not leap it; the first Jet Trooper and the first Riot Mech each come alone; no trap power setting (the ground-hold check passes at full power).

- **Stage 2 decisions (Dec 19, Claude).** For a two-part word that ends in a vowel (hero, happy), the second part counts only as well as its last vowel is heard (else "hap" passes for happy). local's tap choice is loccal (lockal sounds the same). The part six (sixty) was reviewed and kept. The Resonator cracks the metal coat; the shell stays. The Lab's scout reader keeps the report and answers at its own rate, and Tap only questions pay the Tap only rate. damp, frozen, pull and who get clips (order choices).

## 29. W6-L3 Cloud Deck: consonant-le and three middle consonants (decided December 19, 2026, Claude; brief `docs/BRIEF-W6-L3.md`)

- **Locks:** consonant-le (can-dle), three middle consonants (hun-dred).
- **Teaching order.** A consonant and le at the end of a word are their own part: count back three letters and split there (can | dle, ta | ble). Then use the Hangar Nine rule on the first part: it ends in a consonant, so the vowel is short (can | dle), or it ends in a vowel, so the vowel is long (ta | ble). A first part with r or a vowel team keeps the sound the student knows (mar | ble, ea | gle). Three consonants in the middle: two of them stay together as a blend or a team, and the split keeps them whole (hun | dred, mon | ster, emp | ty, sand | wich).
- **Pool:** made-up word share 0.15, 64 real words (36 consonant-le: 21 closed, 7 open, 8 with r or a team in the first part; 28 with three middle consonants) and 12 runes, all tap only. 0 flags. The Dec 6 draft's eag-le and need-le splits are fixed to ea-gle and nee-dle. Words with -ckle (the split falls after ck) and -stle (silent t) stay out. empty and angry come in here. Runes with a real word inside are not used.
- **Tiles.** Two tiles with the split mark. The le part is the target tile and plays its own clip, said the way it sounds in a word; eight clips cover the pool (ble, dle, gle, ple, tle, zle, cle, kle). An open first part plays its long-sound clip.
- **n before g** (single, jungle, angle) says "ng". The Skyport Docks line covers it ("say it the way you know it"); no new rule is taught.
- **Two rule cards:** consonant-le and three consonants (drafts in the brief, section 10).
- **Tap choices.** Consonant-le word: one choice swaps the long and short reading of the first part, the other changes the consonant in the le part. Three middle consonants: one choice changes a vowel, the other a consonant in the blend.
- **Speech.** The S-287 and S-302 rules hold. Stage 2 tests the le ending (an l with almost no vowel): the first part alone must miss, and the plain ending must pass.
- **Names in the reading text:** the Cloud Ray is "the ray", the Storm Mech "the storm brute", the Radar Tower "the radar", the Rift Anchor "the beacon", the well "the open well". **No card says "deck":** the sentence checker flags it as sounding too close to a word on the blocked list, and every card word can be tapped and heard alone. Cards call the level "the base". The title Cloud Deck stays unless Mr. Scott renames it (brief, question 3).
- **Stage 2 change (Dec 20):** humble replaces rumble in the pool (hum | ble), because the part "rum" is caught by the classroom-safe check. rumble stays as a whole word on one order card. Speech: a consonant-le word's le part counts only as well as its final l is heard (S-312).
- **Game calls made with the reading in mind (Claude):** the Cloud Ray is plainly visible on Easy (draft, question 2); the first ray and the first Storm Mech each come alone; only World 6 machines come, four kinds in Waves 2 to 5, so a scout report can be held in mind with the report hidden; no trap power setting.
- **Stage 7 change (Dec 20, S-322):** empty's tap choice "embty" becomes "emply". Between m and t the p (or b) is barely spoken, so embty and empty cannot be heard apart. **New choice rule:** a tap choice never changes only voicing (p and b, t and d, k and g) between two consonants; Claude scans for it (`tools/studio-tests/w6l3/choice_check.py` and the stage 7 scan in Test 144). Voicing swaps next to a vowel (tumble and tumple, cable and caple) stay: they are real sound differences, like rumble and rumple.

## 30. W6-L4 Storm Gantry: long words and two vowels that split (decided December 20, 2026, Claude; brief `docs/BRIEF-W6-L4.md`)

- **Locks:** three or more syllables (fan-tas-tic), V/V (li-on).
- **Teaching order.** A long word is more parts, read the same way: find the vowels, split with the rules already taught one split at a time, read each part, put them together. Then say it the way you know it: a vowel alone in the middle is soft and quick (an | i | mal). Two vowels side by side that are not a team split between them, and the first is long (li | on). In a long word, i before a vowel can say "ee" (ra | di | o, stu | di | o, au | di | o), which matches Spanish.
- **Pool:** made-up word share 0.15, 64 real words (43 long words, 14 two-part words with two vowels that split, 7 long words with a vowel split inside) and 12 runes, all tap only. 0 flags. 52 cognates (53 before stage 2).
- **Left out on purpose:** a known word plus -er (defender, invader, commander, computer), because endings wait for World 7 and the sentence checker holds them; months and names (capitals); words whose endings say "ij", "iv" or "ence" (average, positive, evidence); trial and dial (the analyzer cannot fit them, and many say them in one beat); create (the word plan tool files it under the flex).
- **hospital** is split hos | pit | al (the flex).
- **Tiles.** Three tiles with split marks, four for helicopter. A part is said the way it sounds in the word when it is a vowel alone in the middle or the "ee" i; every other part as spelled. For a two-vowel word the target is the split between the vowels.
- **Two rule cards:** long words, and two vowels (drafts in the brief, section 10).
- **Tap choices.** Long word: one choice changes a vowel in one part, the other a consonant at a split. Two vowels that split: one choice reads the pair as a team or drops a vowel (quiet: quite), the other changes a consonant.
- **Speech.** Every part must be heard, now for three and four parts ("fantas" must miss for fantastic; a natural "animal" must pass). Open for stage 2: fuel, cruel, duel and poem are often said in one beat, which is a correct reading; the mic must accept it or the four become tap only or leave the pool.
- **Names in the reading text:** the Airship is "the airship", the Gun Drone "the hornet", the Missile Silo "the silo", the Rift Anchor "the storm rod", the level "the gantry" or "the base". No card says "gun", "tower", "mech", "missile" or "drone". riot is now a pool word, so the Riot Mech's name can be read; cards still say "the tank".
- **Game calls made with the reading in mind (Claude):** the first Gun Drone and the first Airship each come alone; only World 6 machines come, four kinds in Waves 2 to 5, so a scout report can be held in mind with the report hidden; an Easy wave list at 0.6; no trap power setting. The Missile Silo fights as a blast with whole-map reach and has no field limit (ten alone lose every game). The Gun Drone jams the nearest tower beside the road for 2 seconds every 6 and never a road defender (draft; Mr. Scott's call on feel).
- **Stage 1b (Dec 20):** Mr. Scott said yes to the shared cross beam, the 2 second jam and the name **Hornet Drone** for the creature (cards still say "the hornet"). Health is unchanged on the traced map.
- **Stage 2 (Dec 20):** fuel, cruel, duel and poem stay speakable: a one-beat reading passes, "few" for fuel still misses. Soft clips play only for a vowel alone in the middle of a long word and for the "ee" i; every other part plays as spelled, and the student flexes (the ri in hurricane, the ti in altitude). telescope and thunderstorm replace asteroid and disaster (the part "as" said alone is caught by the classroom-safe sound check); the rune druen replaces bruen. 52 cognates. Every long word's target is its second part.

- **Stage 7 (Dec 21):** the voice could not say two made-up words, so they are swapped. The rune cruntifesp becomes crundofesp (crun | do | fesp; choices crandofesp, crunlofesp): the voice kept saying "tee" for the open part ti, and an open o says its name in every voice. crun, do and fesp already have part clips. The energy choice anergy becomes onergy: the voice read anergy as energy, and onergy still changes the strong first part. mostivun and skentivap keep ti; they passed his ear. Also (Dec 21, his full listening check): the Skyport Docks rune kagteb's choice kagdeb becomes kagleb. After g, t and d blur, so kag|teb and kag|deb cannot be heard apart. **Choice rule, added:** no voicing-only swap at a split right after a consonant. 18 older voicing-only choices after a consonant (sink and sing, mind and mint, tumble and tumple) passed his ear and stay.
- **New tap choices (Claude, Dec 21, Test 159, S-357 and S-358):** the voice kept reading four choices as the real word, even with the live voice and coaching. sandstorm: sangstorm becomes sankstorm; shelter: chelter becomes shelper (consonant at the split; choices now sholter, shelper); collect: collact becomes colluct; solid (Hangar Nine): soalid becomes sohlid (the long reading, spelled so the voice says it). shelter leaves the sh/ch Spanish swap sets in Skyport Docks and in the World 6 boss plan; spaceship, shipwreck and chapter keep the pair. prottect and skyscroper passed his ear on the Dec 21 recheck and stay. **Choice rule, added:** a near choice must not be one vowel letter from the real word in a spot where the voice smooths it back (an unstressed or reduced vowel, or a spelling the voice knows as the real word); pick a vowel or consonant that lands on no real word.
- **World 6 runes stay tap only (Dec 21):** sending the game's own rune clips through the speech checker passed every correct reading but also every misread (15 runes tested, kogteb passed as kagteb). Spoken runes in World 6 are judged again in the robot voice mic test (CHECKLIST), with every word.

## 31. W6-L5 Overlord Spire: the boss review of every way to split (decided December 21, 2026, Claude; brief `docs/BRIEF-W6-L5.md`)

- **Locks, four, each a way to split:** VC/CV (with two-part words and VCCCV counted toward it), open and the flex (ro-bot, lev-el), consonant-le (can-dle), long words and V/V (fan-tas-tic, li-on). World 6 split its patterns finer than the boss needs, so the boss uses lock groups (as the World 5 boss did, S-276).
- **Pool:** 64 real words and 12 runes, every one from W6-L1 to W6-L4, so each has its clip, tiles and speech rule already. Runes may repeat from earlier World 6 levels (`reuseRunes`). y as a vowel (sky, fly, happy, heavy) is review with no lock. 4 Spanish swap sets. No new rule card. Left out until S-357 and S-358 are in: sandstorm, shelter, collect, solid; glider is left out (an old checker flag reads glide plus -er).
- **Checker:** `tools/check_decodable.py` counts lock groups as locks and skips the repeated-rune flag for a level marked `reuseRunes`. The plan check gives the same 7 older flags as before.
- **Names in the reading text:** the Skyport Overlord is "the overlord", the Escort Gunship "the escort", the Orbital Laser "the sky beam" or "the beam", the Rift Anchor "the beacon", the level "the fortress", the boss's shield "a shell". spire and laser fail the checker (laser reads as las plus -er). No card says "gun", "tower", "mech", "missile", "drone" or "orbital".
- **Scout reports:** Wave 7 has two texts (with and without the Overlord, who comes only when the locks are full), sharing one question and answer.
- **Rift Seal: "The Fortress Went Dark"** in three lengths (40, 78, 111 words), 0 flags.
- **Game calls made with the reading and the balance in mind (Claude):** the Overlord comes near the end of the Final Wave with Jet Troopers right behind it (**Mr. Scott's idea, Dec 21**: "not last but towards the end with a big wave so he is not alone"); Overlord health 3,600 (planned 6,200), because a boss crosses any road in the same time and no plan beat 6,200; Escort Call (2 Escort Gunships at two thirds and one third) as the boss rule; the Orbital Laser does laser damage, which passes the shell, and aims at the strong one by default; an Easy wave list at 0.6; no trap power setting.
- **Mr. Scott, Dec 21: yes to all three questions:** the map as sketched, Escort Call with Gunships only (no shell pulse), the Overlord at 3,600.
- **Stage 1b (Dec 22, Claude):** the Rift Anchor sits at the beacon's lamp, where the painted road ends (no last leg south). Health on the traced map: Easy 0.20, Normal 0.42, Hard 0.38, Expert 0.38. A tower may stand right behind a terrace railing; terrace edges and steps are no tower ground.

## 32. W7-L1 Vault Gate: the first endings, and how World 7 words work (decided December 22, 2026, Claude; brief `docs/BRIEF-W7-L1.md`)

- **Locks:** -s and -es, -ed (three sounds), -ing. Doubling (stop, stopped) and drop e (hope, hoping) are taught on rule cards and have no lock; they live inside the -ed and -ing words.
- **Made-up word share for World 7: 0.15** (the World 6 number; the Dec 6 draft had 0.25 to 0.32). Pool: 64 real words, 12 made-up words.
- **Tiles are word parts from World 7 on:** base, then ending (jump | ing). The base tile plays the base word (hope for hoping), the ending tile plays the ending's sound in that word (/t/, /d/ or /id/). A doubled letter sits with the base (stopp | ed); a dropped e is simply gone (hop | ing).
- **Made-up words** are a made-up closed base plus a real ending, tap only. No base may be a real or unsafe word. Choices for an -ed word can be its three sounds.
- **Tap choices for real words:** one with the wrong -ed sound or the ending left off, one with another ending. Pairs like hoping and hopping are wanted.
- **The mic:** when it hears only the base (jump for jumped), the game shows the two-choice Sound check (the word against its base) in place of a plain miss. Final -ed and -s are quiet, many dialects drop them, and Spanish has no final clusters like /mpt/. The student still has to show they read the ending.
- **Rule cards:** five (-s and -es, -ed, -ing, doubling, drop e). Draft text in the brief, section 10.
- **Words that left the Dec 6 draft:** rights, facts, asked, traded, raised, trading, spending (hard final clusters or an untaught base).
- **The passage checker** (`tools/word_plan/check_passages.py`) reads endings from World 7: a word passes when its base passes and its ending is taught. So cards may now say giants, marched, running. Still waiting: -er, -est, -ly (Rune Hall), prefixes (Gilded Crypt).
- **World 7 scout reports ask cause and effect:** 3 to 4 sentences, four kinds of question (why, what will happen, which one, so what), no kind twice in a row, three kinds on the three cards a student sees. Hide for bonus as in World 6. Vault Gate Wave 6 asks what the clock does to the swarm (S-412, Dec 24); no report may say a ray hides as a flat fact, since rays are visible on Easy.
- **Names in the reading text:** Vault Guardian "the stone giant", Tomb Swarm "the swarm", Chrono Tower "the clock", Rift Anchor "the camp", the level "the gate" or "the vault", "the fork", "the west road", "the east road", "the sunken floor". No card says gun, tower, mech, missile, drone, arrow, guard, half, its or lens.
- **World 7 heart words:** special, ancient, women, question, machine, science, government, colonel, measure, treasure, soldier.
- **Game calls made with the reading and the balance in mind (Claude):** one rift whose road forks and joins (the first fork); the stone rule (arrows and Rail slugs do nothing to a Vault Guardian); full trap power (stage 1b dropped the sketch's Shock Trap 0.7); the Chrono Tower at most 2 on the field, with a 50% slow (stage 1b); six World 6 creatures carried over (no Airship, no Escort Gunship); health on the traced map Easy 0.20, Normal 0.30, Hard 0.36, Expert 0.32. **Mr. Scott, Dec 22: yes to the fork, the stone rule and the gate; the Chrono ring should "look cool".**

- **Settled at stage 2 (Claude, Dec 22; S-368, S-369, S-375):**
  - Both tap choices of a real Vault Gate word change its ending or its vowel rule (jumped: jumpid; hoped: hopped). The base stays the same, so the student has to read to the end of the word. Two rows change the vowel of the base (stopped: stepped; stones: stains), since the voice could not say stoped or stoniz (S-378).
  - Made-up words after S-378 (Claude, Dec 22): zumps clugs plishes flotches vumped jeshed chibbed spoited shogging blapping flimping zocking. New made-up words with endings are best built on older made-up words whose clips already work.
  - A dropped ending on the mic opens the Sound check and never counts as a miss by itself.
  - The upward stretch is in: 12 of the 64 real words have bases of two or more beats (collected, invented, protected, establishes, expanding, finishing and others).
  - Scout reports are true on every difficulty, so they say "a stone giant or two" and "a tank or two" where Easy sends fewer.

## 33. The upward stretch: Worlds 7 and 8 reach toward middle school words (decided December 22, 2026, Claude; Mr. Scott approved)

**Why.** Mr. Scott's goal is a 9th grade reading level. The skill sequence ends with the decoding taught through about 5th grade, so the game alone tops out near a 4th to 5th grade level of word reading. Reading growth from 6th to 9th grade comes mostly from vocabulary, background knowledge and time spent in real text, which a decoding game does not teach. What the game can aim for: a student who finishes World 8 can decode the long words in 9th grade text. With the three changes below the estimate is word reading near a 6th grade level. These are estimates; nothing has been tested with students, and the game has no norms. Educator-facing wording stays "designed to".

**1. World 7 word pools reach up.** Each level keeps its patterns from the table above. The share of middle school words (grades 4 to 8 academic and content words built only from taught patterns) grows by level:

| Level | Share of the real words | Examples |
|---|---|---|
| W7-L1 Vault Gate | about 12 of 64, bases of two syllables from World 6 | collected, invented, protected, expanding, finishing, establishes |
| W7-L2 Rune Hall | about one third | suddenly, harmless, settlement, darkness |
| W7-L3 Gilded Crypt | about half | reconstruct, disrupt, misjudge, prevent, unexpected |
| W7-L4 Shifting Sands and the boss | about half | inspection, contradict, structure, erupted, predictable (transport waits for trans- in W8-L1) |

W7-L1 stays light on purpose: the three sounds of -ed and the doubling and drop e rules are heard most clearly on short bases. The W7-L1 swap is made at stage 2 with `mkpool.py`, and the battle orders are checked again after it. The examples are a direction; every final word passes `check_decodable.py --plan` and the classroom-safe check at its level's brief.

**2. Greek and Latin word parts, with no new maps.** Each world keeps 4 levels and a boss, so the maps, the art lists and the locked Power Plan are unchanged.
- W7-L4 was overloaded. It keeps -tion/-sion, -ture, -able/-ible and eight Latin roots (port, struct, ject, rupt, spect, dict, tract, form).
- W8-L1 gains word locks for Latin prefixes: inter-, trans-, sub-, con-/com-, ex-, in-/im-.
- W8-L2 gains word locks for Greek parts: bio, geo, tele, photo, micro, auto, graph, -ology, -meter, with ph and ch says k (chemist).
- W8-L3 and L4 stay phrase and passage levels and reuse these words. The boss is unchanged.
- Tiles stay word parts (section 32). Each part's meaning goes on its rule card in one line (tele: far), with a Spanish note; most of these parts are close cognates in Spanish, which helps emergent bilingual students.
- The made-up word share and the tap only rule for World 8 were decided at the W8-L1 brief: 0.15, tap only (section 38).

**3. World 8 passages reach up.** Rift Seals stay at Mr. Scott's 150 words (Dec 6). The text is written at about a 5th to 6th grade level: longer sentences, academic words from Worlds 7 and 8, and still fully decodable (`check_passages.py`, 0 flags). Scout reports keep inference questions.

**Difficulty and grade level.** Easy, Normal, Hard and Expert use the same words. The Lab tunes them for a reader who gets about 40%, 60%, 80% and 95 to 100% of a level's words right on the first try. As a rough guide, Hard fits a student at the world's level, Normal about half a grade below, Easy a grade or more below, and Expert a grade or more above. The world sets the grade level of the words: World 1 kindergarten to early 1st, World 2 1st, World 3 late 1st to early 2nd, Worlds 4 and 5 2nd, World 6 late 2nd to 3rd, Worlds 7 and 8 3rd to 6th with this section.

**The end test.** Growing the Rift Scan to Worlds 5 to 8 was planned here and cancelled (Mr. Scott, Dec 29). The end scan repeats the World 1 scan: [RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md).

## 34. W7-L2 Rune Hall: endings that build longer words (decided December 22, 2026, Claude; brief `docs/BRIEF-W7-L2.md`)

- **Locks (4):** -er and -est; -ly; -ful and -less; -ness and -ment. Change y to i (happy, happier, happily, happiness) is taught on a rule card and has no lock. Doubling and drop e carry on from Vault Gate (bigger, safer).
- **Pool:** 64 real words, 16 for each lock, and 12 made-up words (share 0.15). 21 of the 64 are middle school words, the one third section 33 asks for (defender, completely, successful, regardless, development, emptiness and others).
- **-er has two jobs in one lock:** "more" (faster) and "one who does it" (teacher, defender). Same spelling and sound; the rule card says both.
- **One ending for each pool word.** Words with two endings (carefully) wait; the passage checker can read them, and no card uses one yet.
- **Tiles:** base, then ending (dark | ness). The changed i sits with the base (happi | ness) and that tile plays "happy".
- **Made-up words** are Vault Gate made-up bases, whose clips already work, with the new endings: zumpest flimper cluggest shogly zockly craimly vumpful snoadless blapful chibness ploonment spoitment. Tap only. (S-392, Claude, Dec 23: craimly, snoadless and ploonment replaced plishly, jeshless and flotchment, which the voice could not say; their bases are World 4 made-up words.)
- **Tap choices keep the base and change the ending.** Choice 1 is the same base with another ending, a real word where there is one (darkness: darkest). Choice 2 is the base alone, a rule misread (safer: "saffer") or -ly read as "lie". Choices are heard, so each must sound different; a spelling slip that sounds the same (happyly) cannot be a choice.
- **The mic:** a base-only read opens the Sound check and never counts as a miss by itself (the Vault Gate rule). For stage 2: accept both weak vowels in -est, -less, -ness and -ment, "full" for -ful, and send a dropped final t in -est to the Sound check when the Spanish voice fit is on.
- **Rule cards:** five (-er and -est, -ly, -ful and -less, -ness and -ment, change y to i), each with a one-line Spanish note (-mente, -miento, más and el más, sin, feliz and felices). Draft text in the brief, section 10.
- **Built at stage 2 (Dec 23), changes to the plan above:** seven rule cards in place of five (doubling and drop e get their own cards for -er and -est, with a line on keeping the e before -ly, -ful and -less). For real words every tap choice is a real word (the "saffer" and "lie" ideas are dropped); made-up words get made-up choices. A soft or dropped final t in -est ("bigges" for biggest) passes for every student, because it is common in speech. (An earlier note here said it opens the Sound check. The tested code never did that.) **-er against -est (Dec 23):** "fastest" said for faster does not pass; the Sound check offers faster and fastest and counts no miss. The speech checker writes "faster" for both, so the game judges the last sound: an r vowel or a plain "uh" is -er, a front vowel or an s is -est. A Spanish speaker's clear e in -er sounds like -est to the checker, so it also gets the Sound check, with or without the Spanish voice fit. -ly read as "lie" is a plain miss, judged by the checker's long i guess, because it can score the long e up to 79 there. A base read never passes for -er: "happy" for happier offers happy, and "explore" for explorer needs the er vowel itself. The word "useful" has a quiet s (yoos), but its base tile plays the recorded word "use" with the buzzing z (yooz, the action). That small mismatch is accepted: the tile still names the base word.
- **The passage checker** reads -er, -est, -ly, -ful, -less, -ness, -ment and y to i from W7-L2. From this level it also accepts a taught ending on a heart word (doors) and on a made name (golems, wisps). Still waiting: prefixes (Gilded Crypt).
- **Names in the reading text:** Arc Lance "the lance", Rune Golem "the rune golem" or "the golem", its shield "the rune shell", Glyph Wisp "the wisp", the pillars "the rune stones", the level "the vault", "the west door", "the north door", "the crossing", a Lens or Radar ring "a ring of light", Rift Anchor "the camp". No card says hall, pillar, shield, armor, glyph, breaker, straight or quarter.
- **Left the Dec 6 draft:** fastest, stronger, farmer, speaker, mainly, slightly, badly, freely, openly, firmly, faithful, homeless, restless, goodness and a few more, to make room for the middle school words.
- **Game calls made with the reading and the balance in mind (Claude):** two doors whose roads cross once (the first crossing); the rune shield (a hit that is not a zap does a third of its harm; a zap breaks the shield for 4 seconds), which pairs with Vault Gate's stone rule; the Arc Lance at one bolt a second (planned 0.7) so the Tesla is no must-have; Arc Spear locked until W8-L1 as planned; the wisp plainly visible on Easy (Mr. Scott's Dec 20 rule); a third of the wave health flies; Expert sends 10% more creatures as on Vault Gate; draft health on the sketch Easy 0.22, Normal 0.26, Hard 0.30, Expert 0.36. Four questions are with Mr. Scott (brief, section 13).

## 35. W7-L3 Gilded Crypt: prefixes (decided December 23, 2026, Claude; brief `docs/BRIEF-W7-L3.md`)

- **Locks (4):** un-; re-; pre-; dis- and mis-.
- **Pool:** 64 real words, 16 for each lock, and 12 made-up words (share 0.15, the World 7 number; the Dec 6 draft had 0.30). 33 of the 64 are middle school words, the half section 33 asks for (unexpected, reconstruct, prehistoric, misunderstand and others).
- **Every word is split at the prefix** (un-lock, re-start, dis-trust), never where a machine would split it (res-tart, di-strust).
- **Tiles:** the prefix is always the first tile. A one-beat base is one tile (un | lock); a longer base is split into its beats (un | ex | pect | ed). The prefix tile plays the prefix; a one-tile base plays the base word.
- **A base is not always a word a student knows.** prefix, prevent and prepare stay, since fix, vent and pare are real words with a sound and pre- still means before; the pre- rule card says so. Out: repeat, retreat, pretend, present, preserve, disgrace. predict waits for the roots in W7-L4.
- **Each prefix card gives its meaning in one line**, with a Spanish note: un- not or the other way (in-, des-); re- again or back (re-); pre- before (pre-); dis- not or apart (des-); mis- wrong (mal-). Five cards with the "what a prefix is" card. Draft text in the brief, section 10.
- **re- and pre- have two sounds** (restart and return; preset and prevent). The tile plays the clear long e; the mic accepts both in every word.
- **misspell keeps both s** (mis + spell).
- **Made-up words** are a real prefix on an older made-up base whose clip already works: unzump unshog unblap, reflimp rezock rechib, prevump precraim preploon, disclug misplish disflotch. Tap only.
- **Tap choices keep one part and change the other.** Choice 1 is the same base with another prefix or none (preset: reset; unlock: lock); choice 2 is the same prefix on another base (unlock: unpack). For a real word every choice is a real word; made-up words get made-up choices.
- **The mic:** a read with the prefix left off (lock for unlock) opens the Sound check and never counts as a miss by itself (the World 7 rule). This is S-404, which waits for the robot voice test (about Jan 1, 2027). Until it is in, that read earns nothing and the student tries again. Another prefix (mislike for dislike), or re- read as "rye", is a miss.
- **Rule card text is final** (stage 2, in S-397). The prefix card ends "then put them together", since "put them back" could be read as taking the word apart.
- **The passage checker** reads un-, re-, pre-, dis- and mis- from W7-L3: a taught prefix on a word the dictionary does not list passes when the rest passes. A card may also use a word from its own level's pool or an earlier World 7 pool even when the word is rare. The classroom-safe check still applies to all of them.
- **Names in the reading text:** Gamma Ray "the ray", its lasting damage "the glow", Gilded Beetle "the gold beetle" or "the beetle", its armor "the coat of gold", Crystal Spider "the glass spider" or "the spider", the three Tomb Swarm it leaves "a little swarm", the level "the vault", "the west door", "the north door", "the east door", Rift Anchor "the camp". No card says crypt, crystal, statue, acid, mirror or tomb.
- **Left the Dec 6 draft**, besides the six above: unknown, unlike, unpaid, unreal, unlucky, untold, unable, unload, unwrap, reset, remake, regain, renew, recount, discount, displace, disloyal, misuse, mismatch, misfit.
- **No new heart words and no Rift Seal** on this level.
- **Game calls made with the reading and the balance in mind (Claude):** three doors (west, north, east) with two joins, no crossing and one last road; five gold statues where no tower can stand; the radiation beam is named the Gamma Ray and takes the Nanite Hive's place (its specialties Gamma Burst, locked until W8-L1, and Core Ray take the places of Nanite Cloud and Devourer Hive); the ray hits ground and air, no armor stops it, it strips none, and a creature it hits glows for 5 seconds (one glow at a time); the waves carry 40% less health than the locked plan and a quarter of it flies; Easy sends half the creatures; draft health on the sketch Easy 0.14, Normal 0.28, Hard 0.32, Expert 0.38 with 10% more creatures. Open for stage 1b: a compact plan of two Chronos wins Expert too easily. **Settled at stages 1b and 2:** Hard is 0.30, and the Chrono Tower does 0.4 of its harm on this level. **Mr. Scott, Dec 23: yes to the three doors, the name Gamma Ray, the crystal spider and the gold statues.**

## 36. W7-L4 Shifting Sands: endings and Latin roots (decided December 24, 2026, Claude; brief `docs/BRIEF-W7-L4.md`)

- **Mr. Scott approved (Dec 24):** the map idea, the Sand Wraith rule, the name Ion Beam and both looks.
- **Locks (4):** -tion and -sion; -ture; -able and -ible; roots (port, struct, ject, rupt, spect, dict, tract, form).
- **Pool:** 64 real words, 16 for each lock (two for each root), and 12 made-up words (share 0.15, the World 7 number; the Dec 6 draft had 0.32). 39 of the 64 are middle school words, a little over the half section 33 asks for (inspection, construction, predictable, contradict and others).
- **Out, as section 33 says:** graph, photograph and "ph says f" (W8-L2); transport and transform (trans- waits for W8-L1).
- **Prefixes with the roots.** con-, in-, ex-, sub-, per-, inter-, e- and contra- stay as plain syllables a student has read since World 6. On this level they are read by sound only and the cards teach the root. W8-L1 teaches what they mean and reuses the words. Each root that takes a Gilded Crypt prefix has one such word (report, reject, respect, predict, distract).
- **Every word is split at its word parts,** never where a machine would split it (rea-dab-le, tran-sport, res-pect).
- **Tiles:** an ending is one tile (-tion, -sion, -ture, -able, -ible) and plays the ending; a root is one tile and plays the root. The rest is split into beats: in | spec | tion, struc | ture, pre | dict | able, con | struct, in | ter | rupt. With -ible the base keeps its letters (poss | ible).
- **-sion has two sounds,** "shun" (tension) and "zhun" (invasion, version); the tile plays the one its word uses. No pool word has a short i before the ending (vision, decision), so the vowel before -tion and -sion is long whenever it ends its beat (sta-tion, in-va-sion).
- **-able or -ible:** the card gives the useful half of the rule (a base you know most often takes -able). No tap choice asks for the spelling, since the two sound the same.
- **Root cards give the meaning in one line,** with a Spanish note: port carry, struct build, ject throw, rupt break, spect look, dict say, tract pull, form shape. Eight cards in all: three for the endings, four for the roots (two roots a card) and one "what a root is" card. Draft text in the brief, section 10.
- **Roots repeat across the locks** (inspect, inspection; construct, construction, structure; predict, prediction, predictable), so each root is met more than once.
- **Made-up words:** nine are an older made-up base with a new ending (zumption flimption blaption, zockture vumpture shogture, zumpable zockable plishible); three are a real prefix on a real root that make no word (prestruct misrupt unject). Tap only.
- **Tap choices keep one part and change the other** (the Gilded Crypt rule). For a real word every choice is a real word.
- **The mic:** a read with the ending left off (inspect for inspection) opens the Sound check and never counts as a miss by itself (the World 7 rule). The new rules passed the robot voice test on Dec 24.
- **Help goes to the part that was missed (Dec 24, S-430, [Test 187](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** Mr. Scott read "espansion" and was shown the -tion and -sion card, which he had read right. When the mic hears the ending and the slip sits in an earlier tile, the ending's card stays closed: the Forge says "You got the ending. Check this part, then read the word again." and the missed tile lights up and plays its sound. Feedback that names the right part is the structured literacy practice; a card for a part read correctly teaches nothing and can make a student doubt what they know. The mic names a tile only when every missed sound sits in that tile; otherwise the line says "the first part". Pass and miss never depend on it. Older levels keep their cards for now.
- **Spanish partners** are close on this level and the cards use them: -ción, -sión, -tura, -able, -ible.
- **Settled in the prewrite (Dec 24, S-415 and S-416, [Test 185](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)):** a root word shows the "what a root is" card once, then its own root card. An ending the mic hears as another ending (reader for readable, fraction for fracture) is a miss. "Shun" and "zhun" count as the same sound, since many good readers mix them (version). The weak vowels in the endings are never judged. The robot voice test is done, so the mic rule goes in with the words.
- **The passage checker** reads the word wraith from W7-L4 (the pronouncing dictionary does not list it; the checker carries its sounds).
- **Names in the reading text:** Ion Beam "the ion beam", Sand Wraith "the sand wraith" or "the wraith", what the beam does to it "solid", Shadow Twin "the shadow twin" or "the twin", "the fork", "the west road", "the east road", "the sand pit", the level "the vault", Rift Anchor "the camp". No card says laser, prism, phase or crystal.
- **Left the Dec 6 draft:** nation, section, mention, fiction, option, election, attention, vacation, agreeable, teachable, import, contract, extract, subject and a few more, to make room for the root families and the middle school words. terrible is out (its er does not say er); invisible is in.
- **No new heart words and no Rift Seal** on this level.
- **Game calls made with the reading and the balance in mind (Claude):** one door; one shared road that splits in two round a sand pit and stays split to the camp; the Sand Wraith rule (only light hurts it; a tower that cannot hurt it does not aim at it; an Ion Beam hit makes it solid for 3 seconds); the Shadow Twin hidden and plainly visible on Easy; Ion Storm locked until W8-L1 as planned; a few Crystal Spiders stay so that a plan of all light loses too; the waves carry fewer, tougher creatures than the locked plan and almost a quarter of the health flies; the Chrono Tower does 0.4 of its harm here, as on Gilded Crypt; Easy sends half the creatures; draft health on the sketch Easy 0.20, Normal 0.28, Hard 0.38, Expert 0.40 with 10% more creatures. Open for stage 1b: the Ion Beam is 14 under on Rule 3 (limit 15), the Prism Tower does half the damage of the best plans, and simple fixed plans lose Normal. Four questions are with Mr. Scott (brief, section 13).

**The look-alike mic check was tried and dropped (Claude, December 24, [Test 190](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** Asking the checker to choose between the word and its look-alikes refused more right readings and caught about a quarter of the slips that still pass. The rule behind the decision: refusing a word a student read right does more harm than paying for one read wrong. Tap mode stays the firm check.

**The blend rule and a short first sound (Claude, December 27, S-488, [Test 218](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** The first sound of an l or r blend (the b of blast) is very short in normal speech. Mr. Scott's right readings of blast and blend were refused 5 times in 13 unless he stressed the b, and his planned "last" passed with the same scores, so the checker's first guess for that sound cannot tell the two apart. A student is never asked to over-stress a word. When the first sound scored 40 or more, the l or r is clean (84 or more), the whole word scored 85 or more and the checker did not write the word without a sound, the word passes and opens one Sound check with its own three choices (blast, last, fast). The tap is the check for a dropped first sound. A first sound under 40, or a weak or swapped l or r, is still a miss.

**Long vowels in weak spots (Claude, December 25, S-444 and S-445, [Test 195](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** "Matchees" is a different word from matches, so a clear long e in an -es ending opens one Sound check; "iz" and "uhz" are both right, and the Spanish voice fit leaves it alone. A clear long a before n or m (haind for hand) is a miss. Words with ng and nk (hang, bank) are left alone, because many right readers say them with a sound near long a.

**Long e before n or m (Claude, December 25, S-446, [Test 198](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** Before n and m, short e and short i sound alike for many speakers, so "pin" for pen is accepted. A long e ("peen", "feen") is another vowel and a real decoding error, so it is a miss. When the checker also hears a short e or short i close behind, the word gets one Sound check, because one right reader looked like that. ng and nk words do not change, and the Spanish voice fit keeps its long e for short i.

**The vowel with r, and three fixes to the missed tile (Claude, December 24, S-431 to S-433, [Test 189](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** Mr. Scott's voice was accepted on "expert" for export. The mic now checks the vowel with r in ten words: a first guess from another family (er for or) with a very low score is a miss, a middling score is one Sound check. A word with one tile before its ending always lights that tile. A miss the mic placed before a heard ending is a reading slip and does not count toward the mic check. A Battle Order or scout report waits for the word in the Forge. Limit: where the checker scores a wrong vowel high ("perfarm", "predaction"), the mic cannot catch it; tap mode stays the firm check.

**The loud vowel on the mic (Claude, December 24, S-425, [Test 188](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** In a long word the loud (stressed) vowel carries the word: construction and "constriction" differ only there. The mic's older rules treat a short first guess (ih, uh, eh) after the first beat as a weak vowel and let it pass. For the 55 Shifting Sands words whose loud vowel is a plain vowel, the mic now knows where that vowel is. When the checker's first guess there is another vowel, not a near one, at 95 or more: a score under 50 is a miss, and 50 to 84 is one Sound check. The Spanish voice fit keeps its near vowels. Right readings in the robot voice runs do not change. Most vowel slips still cannot be seen in the checker's answer, so tap mode stays the firm check.

## 37. W7-L5 Keeper Throne: the World 7 boss review (decided December 24, 2026, Claude; brief `docs/BRIEF-W7-L5.md`)

- **Mr. Scott approved (Dec 24):** the map idea, the boss rule (Sand Form), Keeper health 4,400, the name Phase Sniper and both looks.
- **Locks (4), one for each World 7 level:** -ed (Vault Gate), -ly (Rune Hall), re- (Gilded Crypt), -tion and -sion (Shifting Sands). The older table had -ed, -tion/-sion, re- and roots, which gave Shifting Sands two locks and Rune Hall none.
- **Each lock carries its whole level.** The -ed lock also holds -s, -es and -ing words; -ly holds -er, -est, -ful, -less, -ness and -ment; re- holds un-, pre-, dis- and mis-; -tion and -sion holds -ture, -able, -ible and the roots. A lock opens on any word of its level, so a student who has the -ly words but not the -ful words still sees the gap in the lock's count.
- **Pool:** 64 real words, 16 for each lock, and 12 made-up words (share 0.15). Every one is a word from W7-L1 to L4 as built, with its own tiles, tap choices, clip and mic rules. A boss level is cumulative review: no new word, no new card, no new mic rule. The older stand-in pool (55 words, share 0.30) is replaced.
- **A missed word opens the card of the level it came from.**
- **Level-keyed mic rules** (the loud vowel, the vowel with r) must also run on these words here; stage 2 checks it.
- **The Rift Seal, "The Last Throne",** in three lengths (51, 93, 127 words), with battle orders, scout reports and card text in [docs/W7-L5-ORDERS-AND-SEAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-ORDERS-AND-SEAL.md). All pass the passage checker at `w7-boss`.
- **Names in the reading text:** "the keeper", "the vault drake" or "the drake", "the sniper", "turns to sand", "the long stretch", "the throne room", "the camp". The checker cannot read aisle, hall, walk, statue, armor, pillar, column, guardian, ghost, pierce or mission with the patterns taught so far, so no card uses them.
- **Game calls made with the reading and the balance in mind (Claude):** one door and one road with one long stretch; the boss reviews the Shifting Sands rule (it turns to sand for 3 seconds at two thirds and one third health); the Phase Sniper sees hidden creatures only for itself, so the Radar Tower keeps its job; Keeper health 4,400 and Vault Drake health 300, both under the plan, so that no single tower is a must-have. Stage 1b (the painted map): one Vault Drake fewer in Waves 5 to 7, for the same reason; health Easy 0.20, Normal 0.32, Hard 0.36, Expert 0.38.

## 38. W8-L1 Rift Edge: Latin prefixes and phrase cards (decided December 25, 2026, Claude; brief `docs/BRIEF-W8-L1.md`)

- **World 8 rules (section 33 left them to this brief):** made-up word share 0.15 (the last boss keeps 0.10), and made-up words are tap only (noSpeak), both as in World 7. Tiles stay word parts.
- **Locks (4), two prefixes each:** con- and com- (together), in- and im- (in, or not), ex- (out) and sub- (under), inter- (between) and trans- (across).
- **Pool:** 64 real words, eight a prefix, and 12 made-up words. 42 of 64 are middle school words. The list is in the brief, section 10.
- **Left out:** words that change their sound with their job (contract, conduct, contest, compact, compress, extract, subject, object); international, impatient and interfere (a part not taught).
- **The prefix is the first tile, and inter- is one tile** from this level on.
- **Rule cards (final, stage 2, Dec 25):** six cards, one for each lock pair (con- and com-; in- and im- meaning in; ex- and sub-; inter- and trans-), one for in- and im- meaning not, one for the spelling rule (n turns to m before p, b or m). ex- and sub- share a card, and so do inter- and trans-, so each card matches its lock. The phrase card shows its own one-line rule.
- **Mic rule for Latin prefix words (stage 2, S-447):** the base read with no prefix (port for import) opens the Sound check. A different prefix (export for import) is a miss. A soft or missing last sound is forgiven, as for World 7 endings.
- **Phrase card rules (stage 2, S-449):** 2 to 4 words between two phrases (1 card in 4 on average). Little words (a, the, of, at) never cause a miss unless they are left out. A missed word turns amber and the student tries again. No phrase comes when only two words are left before a wave.
- **Notes on the cards:** Every meaning has a Spanish note; all eight prefixes are the same or nearly the same in Spanish.
- **Meanings are only claimed where they add up.** The cards use connect, transport and submarine. No card says that concrete or command means "together".
- **Phrase cards (new, World 8).** About 1 Forge card in 4 is a phrase of 3 to 5 words that holds a pool word. Mic: read it aloud (the Rift Seal's check). Tap: read it, hear three recorded phrases that differ by one word, pick the match. It counts as two reads and pays for two words, toward the lock of its pool word. Every word can be tapped to hear. No timer and no words-per-minute number.
- **Scout reports in World 8 ask inference questions.** Each report leaves one thing unsaid; the question asks the student to work it out from the clues. 3 to 4 sentences.
- **Names in the reading text:** Photon Cannon "the light cannon" (ph waits for W8-L2), "the rift wraith", "the void hulk" or "the hulk", "the outside road", "the inside road", "the crack", "the rift edge", "the camp". The checker cannot read armor, danger, covered or narrow with the patterns taught, so no card uses them.
- **Reading text:** [docs/W8-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-ORDERS.md): 48 battle orders, 16 phrases, 6 scout reports, card text. 0 flags.
- **Game calls made with the reading and the balance in mind (Claude):** two roads side by side with a crack between them, so one wide blast can reach both; the planned Photon Cannon, Rift Wraith and Void Hulk numbers kept; one Rift Wraith and one Vault Drake fewer in most waves than the first mix, so a plan with little light still has a chance on Easy. Mr. Scott approved the map idea, the phrase share, the card name and both looks (Dec 25).


## 39. W8-L2 Null Field: Greek word parts (decided December 26, 2026, Claude; brief `docs/BRIEF-W8-L2.md`)

- **Locks (4), 16 real words each:** tele- and auto-; photo- and micro-; bio- and geo- (with two -ology words); graph and -meter. 12 made-up words, share 0.15, tap only. Pool: `tools/word_plan/w8l2_mkpool.py`, 0 flags. 47 of 64 are middle school words.
- **A word belongs to the lock of its first Greek part.** The Greek part is its own tile: the first tile in locks 1 to 3, the graph or meter tile in lock 4.
- **ph says f** is taught here (21 pool words) on a card that is never a lock. From this level on, cards may say "photon".
- **ch says k:** the checker has a `ch_k` key (stage 2, Dec 26). technology and biochemist are in the pool. It is a card, never a lock. microchip stays as the word where ch says ch.
- **The strong beat moves** in 16 words (biology, photography, thermometer), and the part changes its sound. A tap on a part tile plays its clear form; a tap on the word plays it as said. One card teaches it: "The strong beat can move in a long word: photograph, photography." It is the World 6 flex again: try it one way, then the other, and keep the one that is a word. On the mic the word as said is right; a part-by-part read in clear forms opens the Sound check and is never a miss by itself; kilometer has two right readings.
- **Rule cards:** one for each lock with the meanings (far, self, light, tiny, life, earth, write or draw, measure) and a Spanish note; -ology, ph and the strong beat as cards only. Every part is a close cognate in Spanish; the ph card says Spanish spells the sound with f.
- **Phrase cards** stay at about 1 Forge card in 4 and at 3 to 5 words (Mr. Scott, Dec 26: keep 3 to 5). 16 phrases.
- The six-beat words stay (Mr. Scott, Dec 26). His students are in grades 9 to 12 and meet every subject in the pool, so no word is put first.
- **Names in the reading text:** "the photon mast" (spire can not be read), "the null swarm", "the glass knight" (mirror can not be read), "the shell" (shield), "plates" (armor), "a beam" (laser), "the null zone" (field), "tiny" (small).
- **The mic on Greek words (stage 2, Dec 26, S-465).** The word as said is right. Every part read in its clear form with the strong beat not moved (by-oh-LOH-jee) opens the Sound check, because that student has decoded the word and needs the last step. The first part not heard (scope for telescope) opens the Sound check. Another part (geology for biology) or a missing last part is a miss. One sound half off in a long clear word opens the Sound check. kilometer is right both ways.
- **A word can have a second card beside its lock's card.** When more than one fits, the order is ch says k, -ology, the strong beat, ph says f.
- **No mark for the strong beat is drawn on the word.** The card and the tap on the whole word teach it.
- **The Rift Scan's World 8 group and fourth story** were written (Dec 26) and cancelled (Mr. Scott, Dec 29).
- No new heart words and no Rift Seal. Scout reports keep inference questions.

## 40. W8-L3 Hydra Pools: sentences and their marks (decided December 27, 2026, Claude; brief `docs/BRIEF-W8-L3.md`)

- **No new word part.** World 8's decoding was taught on Rift Edge and Null Field. This level mixes it and moves the reading up from a phrase to a whole sentence.
- **Locks (4), 16 real words each, every one a mix of two older locks:** con-, com-, in-, im-; ex-, sub-, inter-, trans-; tele-, auto-, photo-, micro-; bio-, geo-, -ology, graph, -meter. A lock is still won on words the checker can judge. 12 made-up words, share 0.15, tap only. Pool: `tools/word_plan/w8l3_mkpool.py`, 0 flags. 49 of 64 are middle school words.
- **Half of each lock comes back, half is new.** 32 words return from Rift Edge and Null Field as they are built (tiles, clips, mic rules). 32 are new words made of the same parts (confirm, extinct, telescopic, geographer), so a student has to carry a part over to a word the game never showed. Mixed review with new words is the check that the part was learned and the word was not memorized.
- **Speech verbs on purpose.** exclaim, explain, complain, command, confirm, confess, insist, inform, interrupt and comment are pool words, because the level's sentences teach dialogue.
- **The Dec 6 draft is replaced.** It had one lock called "dialogue" and a pool of speech verbs with older patterns (shouted, whispered). A lock has to be earned on something the checker can hear, and expression is not that.
- **Sentence cards (new).** The phrase cards of the last two levels become whole sentences of 4 to 6 words with a capital letter and their marks. Same share (about 1 Forge card in 4), same rules: two reads, pays for two words, counts toward the lock of its pool word, every word can be tapped, a tap path always, no timer and no speed number. 16 sentences, four for each lock, one of each kind in every lock: a comma and a period, a question, an exclamation, a quote with a tag.
- **The marks are taught, never scored.** The mic checks the words and ignores the marks. No mic can judge expression fairly, least of all for emergent bilingual students whose English melody is still forming. The model is the recorded sentence: the tap path already plays it, and after a right read on the mic the card plays it once. **Dec 27, after Mr. Scott's play:** the read back after a right read is off (annoying in practice); Hear, the sound choices and a second miss still play it. **Word parts on a tile are read the way they are spelled** (pret, val, ted), not the weak way they sound inside the word.
- **Five mark cards, never locks:** period (stop, the voice drops), comma (a short pause), question mark (the voice goes up at the end), exclamation mark (a strong voice), quotation marks (someone's exact words, read the way that person would say them). The sentence card shows the line for its own mark.
- **Spanish notes on the marks.** Spanish opens a question with ¿ and an exclamation with ¡, so the reader knows from the first word. English marks only the end. The note says to look at the end of the sentence before reading. Spanish often writes dialogue with a dash; English uses quotation marks.
- **Battle orders and scout reports carry the lesson too.** About a third of the orders are dialogue. Every scout report holds one spoken line, and at least three of the six inference questions ask what the speaker means or feels.
- **Words keep their older cards and mic rules.** A Latin word shows its Rift Edge card and follows the Rift Edge mic rule; a Greek word its Null Field card and rule. The strong beat moves in four of the new words (autonomy, photographer, geographer, odometer).
- **Kept out:** geomagnetic and autoshog, the Rift Scan's unpracticed words.
- **Stage 2 decisions (Dec 27, Claude).** Words keep the pattern of their older lock and the level groups two older locks into one (lockGroups), with its own lock names. Every question sentence can be answered yes or no, because the question card teaches a voice that goes up and a who or how question goes down. No sentence uses "read" (the checker expects "red"). A comma card shows the comma line and the period line. methodology splits method | ology. With no recorded clip the card is done at once after a right read, so the computer's voice never stands in as the model.
- **W8-L4 takes "short passages read again".** This level stops at one sentence. Section 41 is how.
- No new heart words and no Rift Seal.

## 41. W8-L4 Blackout Hollow: a passage, read again (decided December 27, 2026, Claude; brief `docs/BRIEF-W8-L4.md`)

- **No new word part.** The lesson is the last step before the boss's story cards: a short passage, read three times. Reading the same text again with feedback is the best supported way to build fluency (accuracy first, then ease and expression), and it is what the old "short timed passages" row was always meant to be. Nothing is timed on screen.
- **Locks (4), 16 real words each, every one a mix across the two families:** con-, com- with tele-, auto-; in-, im- with photo-, micro-; ex-, sub- with bio-, geo-; inter-, trans- with graph, -meter. Rift Edge taught the Latin prefixes, Null Field the Greek parts, Hydra Pools mixed each family with itself. This level puts a Latin pair and a Greek pair in one lock, so a student has to tell them apart on sight. 12 made-up words, share 0.15, tap only.
- **Ten back, six new in each lock.** 40 words return as built. 24 are new words made of the same parts (communicate, photoshoot, biodegradable, intersection), the same carry-over check as on Hydra Pools with a lighter load, because the passages are the new work here.
- **The Dec 6 draft is replaced.** It had one lock called "passage" and a pool of school words with older patterns (cause, effect, fraction). A lock has to be won on something the checker can hear, and the World 8 plan already said this level reuses the World 8 parts.
- **Passage cards (new).** They take the place of the sentence cards, at the same share (2 to 4 word cards between two of them, about 1 Forge card in 4). A passage is three sentences and 18 to 26 words, holds at least three pool words of its lock (Latin and Greek), and keeps the marks of Hydra Pools. Eight passages, two for each lock.
- **Each passage is read three times,** with 2 to 4 word cards between reads, and a new passage starts only when the last one has had its three reads. Three reads is where most of the gain is; after four it flattens. The card names the job of each read: "First read. Get each word." "Second read. Keep the words and follow the marks." "Third read. Make it sound like speaking." ("talking" fails the checker.)
- **A read pays for three words,** toward the lock of the passage. Pay never depends on speed, and the second and third reads pay the same as the first, so going back is never the worse deal.
- **On the mic** the passage is read one sentence at a time, as a Rift Seal is, because the speech checker takes less than 30 seconds of sound and a slow reader needs more than that for 26 words. The words are checked and the marks are not, as on Hydra Pools. A read is right at 9 words in 10; little words never cause a miss unless they are left out. Under that, the missed words turn amber and the read is tried again, as a sentence card is today.
- **The student sees their own gain, and no clock.** After the second and third reads the card shows one line, for example "First read: 19 of 22 words. This read: 22 of 22." Words a minute is measured silently on the mic, as the Seal does, kept on the device, and shown only when the student taps "See my pace" after the third read. It is the student's own three numbers side by side. No goal, no rank, no countdown.
- **The model is one tap away and never plays by itself.** "Hear it" plays the recorded passage, read smoothly with its marks. Mr. Scott found the automatic read back on Hydra Pools annoying, so nothing plays unasked. Every word can still be tapped.
- **The tap path never gets a fluency number** (section "Rift Seal: practice, privacy and the tap path"). The student reads, taps Done, and one sentence comes back with a word missing and three choices. Each of the three reads asks about a different sentence, so each read needs the passage again. The choices follow the Rift Seal question rule: all three fit the sentence, and one wrong choice is as natural as the answer.
- **One rule card, never a lock:** "Read it again". Good readers go back. The Spanish note says that reading again is not starting over.
- **Records.** A passage read aloud is saved like a Seal read (passage id, words right, total, time, which checker). Nothing new is collected.
- **Battle orders and scout reports** stay as they are: 48 orders, 12 for each lock; six reports with inference questions.
- **Kept out:** geomagnetic and autoshog, the Rift Scan's unpracticed words. No "meth" tile: methodology stays out of this pool.
- **Settled while building (Claude, Dec 27, S-501, [Test 227](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** After the second and third reads the card stays with the gain line until the student taps "Next word"; the crystals come at once. The gain line compares the first try of read 1 with the try that passed now. "See my pace" uses the first try of each read. Hearing one or two words does not lower the pay; a third word or the whole passage counts as help. The mic waits 6 seconds of quiet. A whole sentence that was not heard is not a miss. The tap question hides the passage, and "Look back" is free. After two misses on the mic the tap question opens and the read pays the shown rate. One record a battle: the first passage, first try.
- **A repeated read must announce itself (Mr. Scott, Dec 28, S-521, [Test 241](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** He clicked past a second or third read twice by accident. Reads 2 and 3 now open on "Read it again" with the passage put away, and the student starts the read. A big button on a new part of the card waits 0.9 seconds for leftover taps. This is no reading clock: it never measures or hurries the student. Use the same pattern on the story cards of W8-L5 if a text comes back.
- **Blackout Hollow asks for a slow ring (Dec 28, [Test 243](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** Hard can be won with a Chrono Tower or a Frost Totem and not without one of them, so it does not hinge on one tower. For the W8-L5 brief: check early which kinds of slow tower can win Hard, and put the slow line first on the card that carries it.
- **The boss takes the story cards.** This level stops at three sentences.
- No new heart words and no Rift Seal.
- **Eleven first picks failed the checkers and were swapped:** television, autocorrect, incorrect, photosynthesis, photocopier, geologic, transcript, paragraph, barometer, pedometer, submarine gave way to telepathy, autocomplete, imprint, photoshoot, photocopies, geoscience, translucent, topographic, altimeter, graphed, subzero. Eight new words are not in the pronouncing dictionary and pass by a new checker rule: a taught World 8 part plus a rest that passes (auto + focus).
- **Names (Mr. Scott, Dec 27):** the level is Blackout Hollow and its creature the Gloom Moth. They were Leech Hollow and the Rift Leech; he found leeches gross. Cards say "the moth" and "a moth swarm".
- **The game side:** the Gloom Moth jams the closest tower (reach 4.5, every 4 seconds, 2 seconds), and Hard needs a slow tower, so its Intel card says both: stand well back, and slow the pack so the blast can load.

## 42. Made-up words must be easy to say (decided December 27, 2026, Mr. Scott and Claude)

Mr. Scott played World 5 on the mic and could not say many of its made-up words (crurch, prorl, thoarth). Claude's checks had asked whether a made-up word was decodable, unique and not a real or rude word, and never whether a mouth can say it. A made-up word tests decoding only when saying it is easy once it is decoded.

Rules for every new made-up word, from World 5 on (and good practice before it):
- No r before an r-vowel in the same syllable (crurch, grort, trare).
- No l and no th after an r-vowel (prorl, sherl, thorth).
- At most one consonant pair in the word (blorsh and ploarch have two).
- It must not sound like a rude word when said fast (shairt).
- Claude says each one in a sentence frame ("I see a ___") before it goes in a list, and Mr. Scott's play is the final check.

**Changed December 28 (Mr. Scott): from World 5 on, made-up words are tap only**, as in Worlds 6 to 8. Students hear them and pick; the mic never asks for them. The mic could not tell r-vowels apart on these words (Test 232). S-515 does it and S-512 to S-514 are cancelled, so the paragraph below is history.

Rules for the tap choices of a made-up word (Claude, Dec 28, from Mr. Scott's sound-alike list of 49 pairs, Test 233):
- A wrong choice must be easy to tell from the right word by ear. Mr. Scott checks every one on the sound-alike page before a level closes.
- Change the vowel of the loud beat to one far from it: short i against short u or o. Never short a against short o, and never one r-vowel for another when r or l follows.
- Or change the first consonant of the word. Never a consonant inside a cluster or at the seam of two beats (b and d, p and f, sh and ch, m and n).
- Dec 29 (S-541): gly takes sly in place of gry, and fradmulesh takes gradmulesh in place of fradnulesh. He had missed both by ear in play. bly and bry, smy and swy, sny and sty break the cluster rule too; he passed them by ear, so they stay unless someone mixes them up.

World 5 after S-512 (cancelled): 24 made-up words (was 89), drawn 15% of the time, the same rate as Worlds 6 to 8. In their place S-514 adds 24 one-syllable real words that students meet in science, social studies and literature (sparse, verge, purge, hoarse), each with a meaning in the tap-for-meaning table. Longer academic words start in World 6, where syllable division is taught.

## 43. W8-L5 Heart of the Rift: the last boss (decided December 28, 2026, Claude; brief `docs/BRIEF-W8-L5.md`)

- **Four locks, one for each way the game teaches to read a long word:** words in beats (World 6), endings and prefixes (World 7), Latin parts and Greek parts (World 8). World 8's Levels 3 and 4 taught no new part, so a lock for each World 8 level would test the same parts twice. The last boss reaches back two more worlds. This is the whole tool kit a reader needs for an unknown long word: split it into beats, take off the endings and prefixes, look for a part you know.
- **Pool:** 64 real words, 16 a lock, and 8 made-up words (share 0.10, tap only). Every one comes back from the level that taught it, with its tiles, tap choices, clip, card and mic rule. A boss teaches no new word. 46 of 64 are middle school words. The Dec 6 draft (one lock called "story", 65 words with no clip of their own in this world) is replaced: a lock is won on something the checker can hear. `tools/word_plan/w8l5_mkpool.py`, 0 flags.
- **Story cards (new).** "The Road So Far" is one story in eight parts, one part for each world of the game, 4 sentences and 35 to 48 words a part. They take the place of the passage cards at the same share (about 1 Forge card in 4). The steps of World 8 are now phrase, sentence, passage read three times, story.
- **A story part is read once.** The last level taught reading the same text again. This one asks for new text each time and for its meaning, because that is what reading is for.
- **Each part ends with one question about meaning,** the same on the mic and on the tap path: what can you work out from the clues (4), why (2), the main idea (1), what a word means here (1). One-word answers, three choices, every word can be tapped. The answer word is never in the part. "Look back" is free and never lowers the pay.
- **Pay:** a part pays for four words, and a right first answer pays one more. A wrong answer costs nothing; the card stays until it is answered. Never tied to speed.
- **The parts come in order and the place is kept on the device.** The next battle goes on with the next part. After Part 8 the story starts over on the "Read it again" card (the S-521 rule).
- **On the mic** a part is read one sentence at a time, with the passage rules of section 41 (9 words in 10, little words forgiven, amber words, 6 seconds of quiet). Nothing plays unasked; "Hear it" plays the recorded part.
- **Students lived this story.** Each part retells a world they have beaten, so background knowledge carries the harder text. Part 8 stops at the pit with a beat that gets faster, and the Rift Seal finishes it.
- **The scout report now tells which rift the next wave comes from.** Waves 1 to 5 come from one rift each. A student who reads the report can build on the right side before the wave. All roads join early, so a student who hides the report can still win.
- **The last Rift Seal, "The Last Rift":** 61, 107 and 149 words (Mr. Scott's World 8 number is 150). Three, four and five questions.
- **Heart words:** none new. The World 8 heart words in the plan (victory, legend, journey) were never taught in a level, so no card uses them.
- **Reading text:** [docs/W8-L5-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-ORDERS.md), built by `tools/battle-orders/w8l5_text.py`; checked at `w8-boss`, 0 flags.
- **Stage 1b (the painted map, Dec 28, Claude):** health Easy 0.22, Normal 0.32, Hard 0.42, Expert 0.45; no limit on the Photon Fortress; the painting's two wide open cracks take no tower. In the Rift Seal "no light could reach the bottom" became "no rope could reach the bottom", because the pit has a light in it.
- **Stage 2 (the story card is built, Dec 29, Claude; S-522 to S-524):** a part counts as four words and a right first answer as a fifth, in pay, in the word count and toward the lock. A wrong first answer opens the story with the clue sentence lit, because the next thing to teach is where the answer comes from; a second one gives the answer. Every finished card shows its clue. By tap the answer is the only proof of reading, so a wrong first answer is one missed read toward the lock and still pays in full. "Hear the last part" is free, because a story read over several days needs a way back in. The rule line "A story has parts" shows from Part 2 on. The question can be heard word by word at no cost.
- **Names on the cards:** "the heart", "the champion", "the photon fortress" or "the fortress", "the pit", "the west rift", "the east rift", "the last road", "the intersection". The checker cannot read anchor, only, both, around, above, called or climbed, so no card uses them.

## Word clip voices (Dec 21, 2026)

Word clip voices (Mr. Scott, Dec 21; S-353): a word clip may use a voice other than Leda if it sounds good and is easy to understand. Claude's rule for reading: on one word card, the word and its tap choices use the same voice, so a student cannot pick the answer by the voice. A re-take of one choice therefore uses the voice of the word beside it (Leda for every clip recorded so far).

## Cutscenes (Claude, Dec 13, with Mr. Scott's instructions)

- **Shape.** Every level has an opening (two beats; W1-L1 three), a victory (two beats) and a defeat (one beat). One speaker, the Rift Warden (Leda). Each beat is one voice line of about 25 to 50 words with two captions that follow the voice, and one Spanish line per caption. The words are 3rd to 4th grade level, plain, and written for a teenage recruit (no baby talk, no reading-deficit wording).
- **Boss levels have no victory scene.** W1-L5, W2-L5, W3-L6 and W4-L5. A short animated scene will play after a boss win (Mr. Scott, Dec 13; to be designed later). The old W1-L5 and W2-L5 victory words are kept at the bottom of `docs/CUTSCENE-SCRIPTS.md` for that scene.
- **Story spine.** World 1 the Thornking, World 2 the Iron Warden, World 3 the Frostfang Wyrm, World 4 the Leviathan. Each victory points at the next level's place and its one new threat in a single line; each opening names the level's new tower and creatures and says which reading pattern to seal. The first level of each world (W2-L1, W3-L1, W4-L1) welcomes the student to the world, because the boss victory before it is now the animated scene.
- **Accuracy rule.** A script may only say what the game does. Before any script ships, check each tower and creature claim against the Studio code (`hitsAir`, `airOnly`, `groundOnly`, the creature intel text). No map places (hairpins, center pads, islands) unless the map is traced and the place exists. **A defeat line never says the locks are saved**: the game clears a level's locks at the start of every attempt (`clearPatternLocks`). When a tower, creature or rule changes, update `tools/cutscenes/scripts_source.py` and rebuild.
- **Spelling for the voice.** Letters a voice reads badly are spelled with spaces in the voice line (s h, c k, w r, o w) and plain in the captions.
- **World 5 (Dec 27).** The Ashfall Titan is its boss. Same shape: 23 beats, W5-L1 welcomes the student to the caldera, and W5-L5 has no victory scene (its video plays).
- **Worlds 6 to 8 (Dec 29).** The Skyport Overlord, the Vault Keeper and the Heart of the Rift are the bosses. Same shape: 23 beats a world, the first level welcomes the student to the world, and the boss level has no victory scene (its video plays). Word parts are taught with whole words of that level (jumped, unlock, telescope), because a voice reads -ed, re- and pre- badly alone. A victory line never says which tower the student used, because Claude cannot know it.
- **Where it lives.** Source `tools/cutscenes/scripts_source.py`; `tools/cutscenes/build.py` writes `docs/CUTSCENE-SCRIPTS.md` and `studio-code/S-558/` (`cutsceneScripts.ts`, `clips.json`). A beat whose words change gets a new id, so a recorded clip is never played against other words.


### 25b. Stage 2 speech decisions (December 17, 2026, Claude)
- air and are accept the vowels e, eɪ, ɛ and æ; ear and eer accept ɪ and i. The Azure r-colored vowels ɛɹ and ɪɹ map to the bare vowel, as ɑɹ and ɔɹ already do.
- A reading in the other family (ear word read with ɛ, air word read with ɪ) does not pass the rune guard.
- The Spanish voice fit routes a clear vowel of the other sound to the tap check, with the other-sound word as partner (chair with cheer, bare with bier). With the fit off it is a plain miss that names the sound.
