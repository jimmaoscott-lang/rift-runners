# Lab rule for battle orders, scout reports and Rift Seals

Written December 6, 2026 by Claude (Opus, director). Closes the CHECKLIST item "Balance Lab rule for battle orders, Seals and scout reports before W3-L5 is balanced: count each as a fixed number of word reads (crystals only)".

Updated December 6, 2026 (later): card schedule from Mr. Scott (3 cards a level in World 3, ramping to every gap by World 6), retested.

Studio code read: commit 82d82d1 (S-111 is in; S-112 and S-113 are not). Scratch copies, scripts and raw results: `tools/lab-extras/` (README there).

## 1. The rule in plain language (for Mr. Scott)

Every extra read pays crystals like a set number of Forge words. One "word" here means one clean real word: 18 crystals when read aloud, 12 when tapped, times the world's reading pay scale (x1.15 a world from World 4). Nothing here touches the battle: no Mega Forge streak, no Rift Lock progress, no hero power charge, and it does not count toward the words that bring the next wave.

| Extra read | Starts | When it comes | Counts as | Crystals, World 3 (read aloud / tapped) |
|---|---|---|---|---|
| Battle order (one sentence, then pick the action) | W3-L5 | In the card slots between waves (see the schedule below). Levels without scout reports: every slot | 1.5 words | 27 / 18 (missed: 5) |
| Scout report (reading part) | W5-L2 | Card slots take turns: scout report, battle order, scout report, starting with a scout report | 2 words (Worlds 5 and 6), 3 words (Worlds 7 and 8) | starts in World 5 |
| Scout report question | W5-L2 | Right after the report | 1 word if right the first time, else the help share | starts in World 5 |
| Rift Seal | World 3 boss level | Once, when the locks are full and the minimum waves are done, before the last wave | 5, 6, 7, 8, 9, 10 words (Worlds 3 to 8) | 90 / 60 |

Card schedule (Mr. Scott, Dec 6: start with 3 cards a level and ramp up through the worlds). "Cards" means battle orders and scout reports together. At most one card comes between two waves, never before Wave 1, and the early gaps stay free first. The Seal comes once, on top of the cards.

| World | Cards a level | Card slots on a 7-wave level (before Wave ...) | Cards on a scout report level |
|---|---|---|---|
| 3 (from W3-L5) | 3 | 3, 5, 7 | none (no scout reports yet) |
| 4 | 4 | 3, 4, 6, 7 | none |
| 5 | 5 | 3, 4, 5, 6, 7 | W5-L2 on: scout, order, scout, order, scout |
| 6 to 8 | every gap (6) | 2 to 7 | scout, order, scout, order, scout, order |

How the slots are picked: with G gaps (before Waves 2 to the last planned wave) and N cards, gap number g gets a card when floor(g x N / G) is more than floor((g - 1) x N / G). A level with more or fewer waves spreads the same way (N is never more than G). Waves past the planned count (a level that runs long while the locks fill) bring no more cards, so the count a level stays fixed.

Crystals the game should pay (round to the nearest whole crystal; Worlds 4 to 8 include the planned x1.15 a world reading pay):

| World | Battle order: aloud / tapped / missed / Expert 2nd try | Scout report reading: aloud / tapped | Scout question: right / missed / Expert 2nd try | Rift Seal: aloud / tapped |
|---|---|---|---|---|
| 3 | 27 / 18 / 5 / 9 | none | none | 90 / 60 |
| 4 | 31 / 21 / 6 / 10 | none | none | 124 / 83 |
| 5 | 36 / 24 / 7 / 12 | 48 / 32 | 24 / 5 / 8 | 167 / 111 |
| 6 | 41 / 27 / 8 / 14 | 55 / 37 | 27 / 5 / 9 | 219 / 146 |
| 7 | 47 / 31 / 9 / 16 | 94 / 63 | 31 / 6 / 10 | 283 / 189 |
| 8 | 54 / 36 / 11 / 18 | 109 / 72 | 36 / 7 / 12 | 362 / 241 |

Rules that go with the table:
- The Seal pays the same at every Teacher length (short, normal, long). Read it again pays nothing more. The Lab assumes normal, which pays the same anyway.
- The scout question pays the same in both modes (it is answered by tapping).
- A battle order read right the first time pays the full amount. A miss pays the help share (30% of the tapped word value), and on Expert a right second try pays half, exactly as Forge words do. The Lab, like its Forge model, only uses first try or miss.
- The scout report reading part and the Seal pay in full once they are finished, at any accuracy (Mr. Scott: Seal accuracy and words per minute go to the results screen only).

Most a level can pay from extras (read aloud, every card right the first time):

| World | Regular level | Boss level (with the Seal) |
|---|---|---|
| 3 | 81 (3 orders) | 171 |
| 4 | 124 (4 orders) | 248 |
| 5 | 180 at W5-L1 (5 orders); 288 from W5-L2 (3 scout reports, 2 orders) | 455 |
| 6 | 369 (3 scout reports, 3 orders) | 588 |
| 7 | 516 | 799 |
| 8 | 597 | 959 |

## 2. What the Lab does today and what changes

How the robot earns reading crystals now (`src/balance/sim.ts`, `runPreWaveReading`): before every wave it reads `waveEvery` words (7 in World 3 and in every Power Plan stand-in). Each word is a rune at the level's `runeRate`, clean at the reader's accuracy (Easy 40%, Normal 60%, Hard 80%, Expert 100%, plus 5% a wave up to 95%). A clean word pays 18 (speak) or 25 (rune), a miss pays 30% of 12 or 25, and every 8 clean words in a row add a Mega Forge (+115). Under Power Plan rules every pay is multiplied by 1.15 a world from World 4 (`payMult`) and kill crystals stop at 40 x payMult a wave. There is no clock: the robot's reading is a count of words per wave gap, and battle time does not depend on reading time. The robot plans its buys from `estimateCumulativeBudgetAtWave` in bot.ts, then spends leftovers before each wave.

The new rule adds one step at the end of `runPreWaveReading`, after the gap's words and lock checks, before the robot buys for the next wave:
1. If this gap is a card slot, its battle order or scout report pays (one random roll at the current accuracy for the order and for the question, from its own random stream, so the word rolls do not move). The slots come from the level's planned wave count for the difficulty being run: the larger of its wave list (`getLevelWaves`, so `wavesByDifficulty` counts) and `minWaves`, worked out once when the battle starts.
2. On a boss level, if the locks are full and the coming wave would be the last (`locksReady` and next wave at or past `minWaves`, the same test `startNextWave` uses), the Seal pays once.
3. The pay goes into crystals and into the wave's `crystalsFromReading` (so every reading share and kill share the Lab shows counts it as reading). Levels with extras also get `crystalsFromExtras` on each wave snapshot.

Left as they are, on purpose: the word count per gap, lock filling, the Mega streak, hero power charge, the robot's budget estimate in bot.ts (it does not include the Power Plan pay scale either; the robot's leftover spending uses the extra crystals), the Bonus Surge (no extras there), every game file.

## 3. Why these numbers (reading time)

The robot reads a count of words, so a fair exchange rate has to come from time. The goal is that a minute spent on a sentence, a scout report or the Seal earns about what a minute of Forge words earns, so no kind of reading is a better crystal farm than another, and the Forge stays the main income.

Assumptions (Claude's call, from the Session 15 reader model in DESIGN.md: a card every 9 seconds for a strong reader, 13 for a typical one):
- A Forge word card takes about 10 seconds (see it, read it, answer, feedback).
- Connected decodable text runs about 60 words correct a minute in World 3 (end of first grade patterns), rising 8 a world to 100 in World 8. These are planning numbers for teens reading at their decoding level, below grade-level norms.
- Opening and finishing any passage or sentence card: about 5 seconds. Picking the action for an order: about 4 seconds. A comprehension question (read it, read 2 to 3 choices, answer): about 10 seconds.

| Read | Time | Words (time / 10 s) | Rule |
|---|---|---|---|
| Battle order, 6 words, W3 | 6 + 5 + 4 = 15 s | 1.5 | 1.5 |
| Battle order, 8 words, W8 | 4.8 + 5 + 4 = 14 s | 1.4 | 1.5 |
| Scout report reading, W5 (about 15 words) | 12 + 5 = 17 s | 1.7 | 2 |
| Scout report reading, W6 (about 25 words) | 18 + 5 = 23 s | 2.3 | 2 |
| Scout report reading, W7 (about 40 words) | 26 + 5 = 31 s | 3.1 | 3 |
| Scout report reading, W8 (about 45 words) | 27 + 5 = 32 s | 3.2 | 3 |
| Scout question | 10 s | 1 | 1 |
| Seal W3, 40 words at 60 a minute | 40 + 5 = 45 s | 4.5 | 5 |
| Seal W4, 60 at 68 | 53 + 5 = 58 s | 5.8 | 6 |
| Seal W5, 80 at 76 | 63 + 5 = 68 s | 6.8 | 7 |
| Seal W6, 100 at 84 | 71 + 5 = 76 s | 7.6 | 8 |
| Seal W7, 120 at 92 | 78 + 5 = 83 s | 8.3 | 9 (rounded up to keep even steps) |
| Seal W8, 150 at 100 | 90 + 5 = 95 s | 9.5 | 10 |

A word-equivalent pays a clean real word (18) with no rune premium and no Mega share, so a strong reader earns a little less a minute from extras than from the Forge, and a 60 to 80% reader about the same. That keeps decoding practice, the core skill, as the best-paid reading.

Why the cards ramp up (Mr. Scott, Dec 6): students meet connected text a little at a time and get more of it as they become more proficient. Three short sentences a level in World 3 is a gentle start; by World 6 every gap has a card. Why one card a gap at most: a scout report and a battle order together in one gap would add about 45 seconds to a 70-second gap, mostly connected text, so the Forge (decoding practice) stays the bulk of the reading. Why the early gaps stay free first: wave design rule 2 (openings must hold on base reading income), and the first waves are where students are still building. Why a fixed count: the number of cards a level is the same for every reader, so a slower reader whose level runs extra waves does not get extra cards.

Why the Seal pays the same at every length: the short Seal is an IEP accommodation, and an accommodation should never cost a student crystals in the boss wave. Read it again pays nothing more, so it stays a fluency choice and cannot be farmed.

## 4. Scratch results

Method: copies of Studio 82d82d1: unchanged, patched with `extras_patch.py` (current rule, card ramp), and the first test's patch (one card every gap from Wave 2, called "old schedule" below). Same robot settings as the Lab. Lab cells: `lab_extras_cells.mts`, Lab seeds 101 and 202, target reader per difficulty; "same plan" replays the unchanged copy's best plan on the same 20 fresh rolls in the patched copy (crystal effect without search noise). Power Plan cells: `pp_extras.mts`, seeds 101 and 202 together, mode all at today's health, then Tune to ramp. Reading share = reading plus lock crystals over all crystals, for the best plans. Numbers are percent; Lab W / A is the Lab's grade line (wins / Anchor left). Raw files: `tools/lab-extras/results/` (old schedule in `old-schedule/`).

### W3-L5 The Silver Crown (3 battle orders, before Waves 3, 5, 7), seed 101 / seed 202, unchanged to patched

| Difficulty (ramp A) | Random plans win | Best plan W / A | Lab W / A | Same plan on 20 fresh rolls (unchanged plan's own result) | Reading share | Extras a battle (old schedule) |
|---|---|---|---|---|---|---|
| Easy (95) | 73 to 74 / 66.5 to 70.5 | 100/100 to 100/100 / 60/60 to 60/60 | 100/100 to 100/88 / 60/50 to 60/54.5 | 100/100 (100/100) / 50/48 (50/48) | 30.4 to 31.0 / 30.8 to 31.2 | 59 / 52 (270 / 275) |
| Normal (92) | 18.5 to 22 / 15 to 20.5 | 100/100 to 100/100 / 80/78 to 80/78 | 100/100 to 100/100 / 90/72 to 90/89 | 80/79.5 (80/79.5) / 90/85.5 (90/85.5) | 46.2 to 46.5 / 48.1 to 49.0 | 69 / 69 (207 / 197) |
| Hard (83) | 9 to 11.5 / 9 to 12 | 100/100 to 100/100 / 100/98 to 100/100 | 100/100 to 100/100 / 100/95.5 to 100/100 | 100/100 (100/99.5) / 95/93.5 (95/93.5) | 49.8 to 50.8 / 51.9 to 52.8 | 78 / 79 (179 / 166) |
| Expert (77) | 0.5 to 1.5 / 0 to 0 | 100/100 to 100/96 / 100/88 to 100/87 | 100/98 to 100/91 / 100/76 to 100/77 | 100/100 (100/98) / 95/90 (100/90.8) | 55.3 to 56.3 / 54.8 to 55.8 | 81 / 81 (162 / 167) |

Read: three battle orders add 52 to 81 crystals a battle, 0.7 to 2.1% of all crystals (the old schedule added 160 to 275, 3.5 to 4.7%). Random plans win rises 0 to 5 points (old schedule: up to 13 on Normal). Reading share rises about 1 point. The same plan moves 0 to 2 Anchor points, and on Expert seed 202 it lost one roll in 20 with the extra crystals: the leftover spending buys upgrades at different moments, which can shift a close roll either way. Best plan and Lab W / A moves are the robot finding different plans. Easy now earns the least from orders (missed orders pay the help share and the count is fixed); under the old schedule it earned the most because its long levels kept getting cards. W3-L5 still borrows the Skyreach Bridge waves and is far off target either way (Normal random plans win about 20, target about 61; Expert best plan Anchor 87 to 96, target 77), so its balance work should start from the patched Lab.

Found, unrelated to the extras: built levels run without the Power Plan economy rules, so W3-L5 reading share is 30 to 56% (Easy 31%, from about 5,000 kill crystals a battle). The 60% rule only holds once Worlds 1 to 3 are retuned under the Power Plan (step 5).

### Power Plan cells at today's health (seeds 101 and 202), unchanged to patched

| Cell (extras) | Ramp A | Random plans win | Best plan W / A | Lab W / A | Reading share | Extras a battle, share of crystals (old schedule) |
|---|---|---|---|---|---|---|
| W4-L1 Expert (4 orders) | 81.5 | 0.8 to 1.8 | 100/99.5 to 100/100 | 95/67.5 to 100/88.5 | 79.2 to 80.1 | 124, 4.3% (186, 6.4%) |
| W4-L5 Hard (4 orders, Seal) | 81.5 | 17.5 to 21.5 | 100/100 to 100/78 | 90/69.3 to 100/84.5 | 80.1 to 81.8 | 246, 8.7% (303, 10.5%) |
| W4-L5 Expert (4 orders, Seal) | 75.5 | 12 to 14.3 | 100/99 to 100/100 | 100/90.5 to 100/95.5 | 83.0 to 84.3 | 248, 7.5% (310, 9.2%) |
| W5-L2 Hard (3 scouts, 2 orders) | 84.5 | 29.5 to 37.8 | 100/97.5 to 100/98.5 | 100/90 to 100/98.3 | 76.5 to 78.8 | 284, 9.8% (320, 10.9%) |
| W5-L2 Expert (3 scouts, 2 orders) | 78.5 | 4.5 to 7.8 | 100/95.5 to 100/95.5 | 90/68.3 to 100/82.5 | 80.1 to 81.8 | 288, 8.5% (324, 9.5%) |
| W5-L5 Hard (3 scouts, 2 orders, Seal) | 80 | 26.3 to 34.8 | 100/100 to 100/100 | 95/80 to 100/100 | 79.4 to 82.1 | 450, 13.1% (481, 13.9%) |
| W8-L5 Hard (6 cards, Seal) | 75.5 | 2.5 to 7 | 100/98.5 to 100/89.5 | 55/54.3 to 100/88 | 83.2 to 86.2 | 949, 17.4% (same) |
| W8-L5 Expert (6 cards, Seal) | 70 | 5.7 to 9 | 100/100 to 100/100 | 100/85 to 100/100 | 85.3 to 87.6 | 959, 15.7% (same) |

Worlds 6 to 8 have a card in every gap from Wave 2, which is exactly the old schedule there, so their results and hashes are the same as the first test (W8-L5 checked: identical hashes).

Seal alone (first test, Seal switched off, old schedule cards on): W8-L5 Hard random 4.5, Lab 80/69.5, extras 587. That split holds for the current rule, since World 8 did not change. On W8-L5 Hard the Seal (362 crystals just before the boss wave) is about half of the move.

### Tune to ramp (seeds 101 and 202), health chosen, unchanged to patched

| Cell | Health | Change (old schedule) |
|---|---|---|
| W4-L5 Hard | 0.256 to 0.277 | +8% (+8%) |
| W4-L5 Expert | 0.276 to 0.292 | +6% (+8%) |
| W5-L2 Hard | 0.337 to 0.370 | +10% (+13%) |
| W5-L2 Expert | 0.334 to 0.350 | +5% (+5%) |
| W8-L5 Expert | 0.275 to 0.314 | +14% (same rule in World 8) |
| W8-L5 Hard | 0.167 to 0.281 | not a fair number: the unchanged copy sits on a cliff at 0.27 (Lab 55/54) and 2 seeds tune it to 0.167 |

Two seeds are noisy (the Power Plan tunes on 4, alarms on 8), and the tuner stops at the first try inside the target, so small changes can read the same. Take these as sizes: about +5 to +10% health in Worlds 4 and 5, up to about +14% on World 8 boss levels.

### Same-numbers check

With the switch `LAB_READING_EXTRAS_ON` set to false, every cell tested gives the identical `lab_cells.mts` hash to the unchanged code (W1-L1, W3-L4 and W3-L5, all four difficulties, seed 101) and the identical Power Plan hash (W4-L5 Expert, mode all, seeds 101 and 202: 4d3658c74181ba33). With the switch on, W1-L1 and W3-L4 stay identical; only W3-L5 changes. `npm run lint` (tsc) passes on the patched copy. `'w3-l6'` is in `SEAL_LEVEL_IDS` but does not exist on 82d82d1, so no cell tested it.

### What this means for the economy and the ramp

- Reading share goes up about 1 point on W3-L5 and 1 to 3 points on Power Plan cells; under Power Plan rules it stays 76 to 88%. The 60% rule gets easier to meet, never harder.
- The extras now ramp with the worlds: about 1 to 2% of crystals on W3-L5, about 4% on World 4 levels, about 9 to 10% on World 5 scout levels, 8 to 9% on the World 4 boss, 13% on the World 5 boss and 16 to 17% on the World 8 boss. At today's health every Power Plan cell gets easier. The ramp is graded per cell and each cell has its own health, so one Tune to ramp per cell puts it back. The rule moves starting health and keeps the target shape.
- Inside a boss level the Seal lands right before the last wave, so the boss wave gets relatively easier than the waves before it once health is retuned. Claude's call: keep the Seal at its time-based size (it is the fluency centerpiece and students should feel it), and when boss levels are tuned, grade the final wave with the closest-call measure (boss wave target 0.65 to 0.85) and raise that level's finalBoost if the boss wave turns into a walkover.
- Fixed pay narrows the gap between readers a little (Easy earns as much from the Seal as Expert). That is fine: each difficulty has its own health.

## 5. Order of work

Every Power Plan stand-in level has battle orders (all are World 4 or later), so every Power Plan number moves once S-124 is in. Run S-124 after Lab speed Batch B (S-112, S-113) and before fix round 3 starts its 8-seed tuning, so fix round 3 tunes with the real economy and nothing is tuned twice. The game prompts that add battle orders, scout reports and the Seal must use the crystal table in section 1.

## 6. Decided by Claude, and what is Mr. Scott's call

Decided (reading instruction and balance):
- Word-equivalents and crystal amounts in section 1, from reading time.
- At most one order or scout card a gap; none before Wave 1; cards spread evenly with the early gaps free first; a fixed count a level; scout reports and orders take turns once scout reports start, scout report first.
- Missed order or question pays the help share, like the Forge. Seal and scout reading pay in full when finished.
- Same Seal pay at every Teacher length; Read it again pays nothing more.
- Extras never touch the Mega streak, locks, hero power charge or the wave word count.
- The Lab change sits in sim.ts plus one new file; the robot's budget estimate stays as it is.

Decided by Mr. Scott:
- How often the cards come (Mr. Scott, Dec 6: start with 3 cards a level and ramp up through the worlds): 3 in World 3, 4 in World 4, 5 in World 5, every gap from Wave 2 in Worlds 6 to 8.

Still Mr. Scott's call (game feel), not blocking S-124:
1. How the pay shows on screen (for example "+27 Battle order" in the Forge's recent list, like words).

## 7. Prompt

The prompt is S-124 in `docs/STUDIO-PROMPTS.md`; its code is in `studio-code/S-124/`.

## 8. Paragraph for docs/DESIGN.md (section 5, after the Fluency and comprehension checks list) or BALANCE-RESULTS.md

**Balance Lab rule for reading extras (Claude, Dec 6, 2026; prompt S-124).** Battle orders, scout reports and the Rift Seal pay crystals counted as word reads, sized by reading time (a Forge word card about 10 seconds; connected decodable text about 60 words a minute in World 3, rising 8 a world to 100 in World 8). One word read pays a clean real word: 18 read aloud, 12 tapped, times the world reading pay scale. Battle order: 1.5 words, starting W3-L5. Scout report: 2 words (Worlds 5 and 6) or 3 (Worlds 7 and 8) for the reading, plus 1 word for a question right on the first try, starting W5-L2. Cards (orders and scout reports together) a level, Mr. Scott, Dec 6: 3 in World 3, 4 in World 4, 5 in World 5, every gap from Wave 2 in Worlds 6 to 8; at most one a gap, none before Wave 1, spread evenly with the early gaps free first; once scout reports start the cards take turns, scout report first. Rift Seal: 5, 6, 7, 8, 9, 10 words in Worlds 3 to 8, once, before the last wave, the same at every Teacher length; Read it again pays nothing more. Misses pay the Forge help share. None of them touch the battle, the Mega streak, the locks, hero power charge or the wave word count. Measured on the robot (Studio 82d82d1, seeds 101 and 202): extras are 1 to 2% of crystals on W3-L5, about 4% on World 4 levels, about 9 to 10% on World 5 scout levels and 8 to 17% on boss levels; reading share rises 1 to 3 points; Tune to ramp raises health about 5 to 10% in Worlds 4 and 5 and up to 14% on World 8 boss levels. Boss final waves are graded with the closest-call measure once the Seal is in, and finalBoost is raised if the boss wave becomes a walkover.
