# The Rift Scan: how the plan got here (archive)

The full page as it stood on December 29, 2026, before the 64 words were chosen. The current plan is [RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md).

**Newest decisions, Dec 29:** 64 real words the game never uses, 4 in each of 16 groups, no made-up words. Where an older part of this page says otherwise, this wins.

Decided by Claude, December 13, 2026 (reading-instruction call). Plan context: `docs/TEACHER-REPORT.md`. Record format: `scan` records in that file. Prompts: S-219 (logic and data, prewritten) and S-220 (the screen) in the next batch.

## What it is

A calm screen before the first level, framed as calibrating the runner's gear ("Calibrating your rift gear"). No battle, no timer on screen, no score shown as a grade. It has two parts:

1. **Word check:** single words, real and made-up, across the patterns taught so far in the game. This is the starting map of reading problems.
2. **Cold reads:** three short passages that appear nowhere else in the game, each followed by two questions.

The student sees "Gear calibrated" and a thank-you at the end. The numbers go to the teacher's Sheet only. Words-per-minute is not shown to the student on the scan (it is shown on Rift Seals, which are practice).

## When it runs

- **Start:** in three parts after World 1 Levels 1, 2 and 3 (Mr. Scott, Dec 17; see below). This replaced "right after the student enters a code, before any level" (S-261 and S-262).
- **End scan (Mr. Scott, Dec 17: "once during the first world split up, once at the end same test. compare those two"):** one more scan, the same 48 words and three stories in one sitting. It comes after the final world's boss win once that level is built; until then the teacher gives it with Start a Rift Scan. **No re-scans after boss levels** (S-264). Fluency between the two scans comes from the Rift Seals (S-265).
- **Teacher:** Teacher settings can start a scan at any time (reason `teacher`).
- **No code, no scan.** A device with no student code never runs it on its own (public players are not tested).

## Decided: the scan in three short pieces (Mr. Scott, Dec 17: "three short pieces between the levels")

Mr. Scott's worry (Dec 17): a test before any play may turn students off before they have played. **He chose the three pieces below.** Prewritten and tested Dec 17 (studio-code/S-261 and S-262; prompts S-261 to S-263). Until Mr. Scott runs and syncs them, the Studio still runs the whole scan at the very start.

**The plan:**
- The student plays Level 1 first. No scan before the first battle.
- The scan is cut into three pieces of about 3 to 4 minutes, one after each of World 1 Levels 1, 2 and 3. Each piece is four word groups (16 words; the stop rule carries across pieces) and one cold read with its two questions.
- Each finished piece pays a small reward for finishing, never for being right.
- The record says how many levels were played before each piece.
- The teacher can still start a whole scan at any time.

**Why this still counts as a baseline:** World 1 Levels 1 to 3 teach short vowels, which most of these students can already read, so three levels of play change little. Every later word group is still measured long before its pattern is taught. The three cold reads all land in the first week, so their middle score is still a fair starting number.

**The other ideas, and why not:**
- One whole scan between World 1 and World 2: still one long sitting, it comes after five levels of practice, and a student who stops before the World 1 boss never gets a baseline.
- A small piece after every level for many levels: the later pieces would come after weeks of practice, so they would no longer be a starting point.

**How it is built (Claude, Dec 17, S-261 and S-262):**
- Part 1: groups 1 to 4 (short a and i through blends) and the dock story. Part 2: groups 5 to 8 and the mine story. Part 3: groups 9 to 12 and the ledge story.
- A part is due once its level is won (W1-L1, W1-L2, W1-L3). Parts 2 and 3 also need one more battle since the part before, so a student never gets two parts in a row.
- A part closed before it ends starts over. Finished parts are kept on the device for that student code.
- Stop rules carry across parts: two weak groups in a row end the words for good (later parts are a story only); story 1 read aloud under 10 words right ends the stories (later parts are words only). If nothing is left, the record goes at once.
- One scan record after the last part, reason `start`. Its minutes are the parts' minutes added up. A `pieces` list gives, for each part, the level that opened it, battles played and levels won before it, the day, minutes, words answered and the story read. The Sheet keeps it in its data column (no Sheet change).
- Reward: 10 cogs for each finished part (30 in all), the same for any answers.
- Next level on the results screen goes to the title screen when a part is due, so the part is not skipped.

**Only two scans (Mr. Scott, Dec 17, later the same day):** the baseline above and one end scan, the same test, compared with each other. No re-scans after boss levels (S-264 empties the boss list). The end scan runs whole: it is the last thing a student does, so there are no later levels to split it across. Fluency in between: every Rift Seal record now keeps the cold first read, the read count, the best re-read, the missed words and whether it was the first read of that passage (S-265). Seals start at the World 3 boss level.

## Decided Dec 22: the scan grows before any student takes it (Claude, with Mr. Scott)

Mr. Scott asked whether the same test at the end is a fair measure. Claude's answer: fair for growth on early skills, with four limits. (1) The scan stops at World 4 words and World 3 stories, so growth in Worlds 5 to 8 cannot show. (2) All 48 words come from the game's own lists, so a gain shows a student learned what the game drilled. (3) The scan has no norms and gives no grade level. (4) Growth between two scans is not proof the game caused it. Facts that make a fix possible (Mr. Scott, Dec 22): no student has taken the baseline, and no tracked student plays until the game is complete. A student who tries a level with no student code gets no scan and sends no records.

**Decisions:**
- Mr. Scott's Dec 17 decision stands: two scans, the same test at both ends.
- **Four more word groups**, one each for Worlds 5, 6, 7 and 8 (r-controlled vowels; syllable types; endings and prefixes; Greek and Latin parts). The word check goes from 12 groups and 48 words to 16 groups and 64 words.
- **Unpracticed words in every group**, old and new: one of the two real words and one of the two made-up words appear in no level, order, card or passage. This is a change to the 48 words above; the new words need clips and tap choices.
- **A fourth cold read** at about a 5th to 6th grade level, decodable through World 8, with one detail and one inference question. It gives its own words-per-minute number and is kept out of `wcpmMiddle`, which stays the middle of the three matched stories.
- **A fourth piece** after World 1 Level 4 holds groups 13 to 16 and the fourth story, so no piece gets longer. The stop rules carry on: most students will not reach the last groups at the start, and a blank at the start with a score at the end is growth.
- **When:** each new group is written with its world (World 5 and 6 groups can be written now; World 7 and 8 groups at those worlds' briefs). The whole scan must be built, synced and listened to before the first tracked student gets a code. CHECKLIST carries this as a gate.
- **Grade level claims** come only from the school's own reading test, given before and after by the teacher. Those scores never go in either repo.
- The record format does not change (new group ids, one more passage, one more entry in `pieces`).

### Decided Dec 29: every scan word is one the game never uses (Mr. Scott's idea, Claude's call)

Mr. Scott asked whether a better test is words the game has not taught that follow the rules it did teach. Yes. **All 64 words are now unpracticed:** in every group both real words and both made-up words appear in no level, order, card, passage, Seal or tap choice of the game. This replaces "one of the two real words and one of the two made-up words" above.

- **Why:** a gain on these words shows the student learned the rule. The levels already record how a student does on practiced words, so half the scan would repeat what we know. No student has taken the scan, so nothing is lost by changing it.
- **What stays:** 16 groups, 2 real and 2 made-up words each, the same words at both scans, the stop rules, the four stories, the record format. Every word uses only patterns its group's world has taught.
- **Real words** are picked to be less common, so fewer students know them by sight. The made-up words stay the cleanest check of the rule.
- **Group 16 changes:** intercept and transblap (Rift Edge words) are replaced. geomagnetic and autoshog stay.
- **Cost:** new clips for the new words, and tap choices for each.
- **No "never use" list is needed** (Mr. Scott, Dec 29): no more levels are planned, so nothing later can give a word away. The words are checked once against the finished game.
- **First look (Studio e979713):** a short try found unused real words for all 16 groups, such as nab, tusk, vine, fudge, croak, velvet and reprint. These are examples; the final words are not chosen.

### Decided Dec 29, later: real words only, no made-up words (Mr. Scott)

Mr. Scott: made-up words can be said in odd ways, and his students avoid reading, so most real words will be new to them in print anyway. Claude agrees. **All 64 scan words are real words the game never uses, 4 in each group.** This replaces every "2 real, 2 made-up" on this page, and autoshog is dropped.

- **Why it works:** a less common real word the student has not seen in print has to be sounded out, the same job a made-up word did. It has one correct reading, and the mic can check it in every world. Made-up words are tap only from World 5.
- **What we give up:** made-up words are the usual way to rule out sight reading. Some students will know some of these words by sight, or guess from the first letters.
- **How the words are picked to cover that:** less common words; no word with two accepted readings; no word that reads right by the first letters alone when it can be avoided; tap choices that differ from the word only in the pattern being tested. Classroom-safe check as always.
- **Record:** each group is now "right of 4". The scan record and the Sheet script change with it, in the same new Sheet version as the Seal tap score fix, so Mr. Scott pastes the script once.
- **The game's own made-up words (runes) do not change.** This is about the scan only.

### Written Dec 26: the World 8 group and the fourth story (Claude, with Null Field's stage 2)

Text only. Nothing here is built. The prompts wait until groups 13 to 15 and the unpracticed words for groups 1 to 12 are written, because a scan with a gap in the middle would break the stop rule.

**Group 16, `greek-latin-parts`** (World 8's Latin prefixes and Greek parts), in order:

| Word | Kind | Practiced in the game? | Tap choices | Clip |
|---|---|---|---|---|
| intercept | real, Latin | yes, Rift Edge | from the Rift Edge list | exists |
| transblap | made-up, Latin | yes, Rift Edge | from the Rift Edge list | exists |
| geomagnetic | real, Greek | no | geometric, geothermal | new: /dʒioʊmæɡˈnɛtɪk/ |
| autoshog | made-up, Greek | no | photoshog, autoblap | new: /ɔtoʊˈʃɑɡ/, say "aw-toe-SHOG" |

geomagnetic and autoshog must stay out of every level, order, card and passage. geomagnetic is rare enough that few students know it by sight, and every part of it is taught.

**Story 4, `scan-trench`:** 90 words, 5 sentences, about 6th grade on the Flesch-Kincaid formula (6.6). Its own words-per-minute number, kept out of `wcpmMiddle`. One screen line for each sentence, as in the other stories. The third and fourth lines are long; the reader's line length is checked when it is built.

<!-- check: w8-l2 Scan passage 4 (scan-trench) -->
Kit, the one biologist on the submarine, had tracked the same faint pulse for three days. Her microphone picked it up from the bottom of the trench, where no ship had visited in ten years. The pulse began at ten each morning and stopped at exactly ten each night, and no whale is that exact. Kit printed a graph of the pattern and took it to the captain, who inspected it in silence. Then he switched off the lights, stopped the submarine, and instructed the crew to speak in whispers.
<!-- end check -->

<!-- check: w8-l2 Scan questions 4 -->
When did the pulse stop? at ten each night. at ten each morning. at midnight.
What did the captain think made the pulse? a crew that could detect them. a whale in the trench. a broken microphone.
<!-- end check -->

The first question is the detail question, the second is the inference question. The first choice is right in both. Checked with `tools/word_plan/check_passages.py`: 0 flags. New clips: began, captain, detect, faint, inspected, instructed, lights, morning, picked, printed, silence, switched, tracked, trench, visited, whispers, years.

## Rules for both parts (structured literacy practice)

- **Every word can be heard** (hard rule). Tapping a word to hear it is always allowed. A word heard before it was answered counts as not right, and the record says it was heard.
- **No timer** on screen. Reading time is measured quietly for the cold reads only (first voice to last voice, the Rift Seal method).
- **Speech is never required.** With the mic on, words and passages are read aloud and checked by the speech worker. In Tap only mode or with no mic, the word check uses the word's three tap choices and the passages are read silently, then answered; that student gets no words-per-minute number, and the record says `tap`.
- **First try only.** A word is right when it is right on the first try with no help.

## Part 1: the word check

12 groups in skill order, 4 words each (2 real, 2 made-up). Made-up words carry the weight for decoding; a real word can be known by sight. All 48 words are already in the Studio word lists, so each has a clip and its own two tap choices.

| Group id | Patterns | Real | Made-up |
|---|---|---|---|
| short-a-i | short a, short i | cab, mix | baf, kib |
| short-o-u-e | short o, u, e | cob, web | zup, mep |
| digraphs | sh, ch, th, wh, ck | chum, whim | shep, thog |
| blends | start and end blends | clog, bend | frep, spog |
| ng-nk-tch-floss | ng, nk, tch, ff ll ss | notch, blink | freng, zess |
| silent-e-a-i | a_e, i_e | dime, tape | zate, tibe |
| silent-e-o-u | o_e, u_e | robe, mule | fobe, pume |
| soft-c-g-3-blends | soft c and g, three-letter blends | slice, strap | clidge, sprid |
| ee-ea-ai-ay | ee, ea, ai, ay | steam, claim | gleeb, snaist |
| igh-oa-ow-ou | igh, oa, ou | slight, throat | thoach, clouch |
| oi-oy-aw-au | oi, au, aw | hoist, haunt | smoit, trawk |
| oo-ew-ue | oo, ew | groove, crew | troof, snew |

- **Order inside a group:** real, made-up, real, made-up.
- **Stop rule (discontinue):** the word check stops after two groups in a row with 1 or 0 right. This spares a struggling reader 30 words far above their level. The record names the group where it stopped.
- **Group results** go in the record as real right of 2 and made-up right of 2.
- **Later worlds:** groups for World 5 and on are added when their levels' clips exist. The record format does not change (new group ids).

## Part 2: the cold reads

Decodable through the end of World 3 (closed syllables, digraphs, blends, ng, nk, tch, floss, silent e, soft c and g, long vowels with no e) plus World 1 and 3 heart words. One syllable, no endings. Checked with `tools/word_plan/check_passages.py`: 0 flags (Dec 13). The three are matched: 50 to 52 words, silent e 8 to 12%, any World 3 pattern 18 to 22%, heart words 31 to 37%.

Why World 3 text: it is the level these students work toward in their first months, so the baseline is not a floor of zeros for most of them, and it is easy enough later that growth shows as speed and accuracy instead of a ceiling of one hundred percent on day one. The same three passages are used at every scan.

<!-- check: w3-boss Scan passage 1 (scan-dock) -->
The fog was thick on the dock. Kit held up a lamp and spun to the left. A black ship slid past the rock with no lamp lit. She sent a quick note to the base: a ship came in, and it has no lamp. Then she ran to the gate.
<!-- end check -->

<!-- check: w3-boss Scan passage 2 (scan-mine) -->
Max and Dan dug at the end of the mine. The rock was hot, and dust hung like smoke. Then the lamp went dim. Dan felt the rock shake. Max got Dan by the hand, and they ran up the shaft to the top. The mine fell in, but they were safe.
<!-- end check -->

<!-- check: w3-boss Scan passage 3 (scan-ledge) -->
Zed had to get the drone back. It sat on a ledge at the top of the cliff. He held the rope and went up, step by step. The rock was slick with mist. At the ledge, he set the drone in the pack, then slid back to the base.
<!-- end check -->

### Questions

Each passage has one detail question and one inference question. Three choices, tap only, every word can be heard. The first choice listed is right; the screen shuffles them.

<!-- check: w3-boss Scan questions -->
What did Kit hold up? a lamp. a stone. a rope.
What did Kit think of the ship? It was not safe. It was a gift. It was a raft.
What did the dust hang like? smoke. ice. a flag.
What made Max and Dan run? The mine was not safe. The lamp was hot. They had a game.
Where did the drone sit? on a ledge. in a pit. on a ship.
What made Zed go up step by step? The rock was slick. He had a nap. The drone was hot.
<!-- end check -->

| Passage | Detail | Inference |
|---|---|---|
| scan-dock | What did Kit hold up? | What did Kit think of the ship? |
| scan-mine | What did the dust hang like? | What made Max and Dan run? |
| scan-ledge | Where did the drone sit? | What made Zed go up step by step? |

### Reading the passages

- **Mic on:** the Rift Seal reader (`src/lib/sealReading.ts`, one sentence at a time, Next between sentences). Same scoring as the Seal. The questions come after each passage. Passage text is not shown during the questions (they check reading, not finding).
- **Tap path:** the student reads the passage silently, taps Done, then answers. No words-per-minute.
- **Stop rule:** if passage 1 read aloud has fewer than 10 words right, passages 2 and 3 are skipped (standard oral reading fluency practice). The questions for passage 1 are still asked.
- **The kept number:** the middle words-correct-per-minute of the passages read aloud (of three the middle one, of two the lower one, of one that one). `middleScore()` in `src/lib/teacherReport.ts`.
- **A mic failure mid-passage** switches that passage to the tap path; the record says which passages were read aloud.

### New clips

83 of the 95 words already have a clip. 12 need one in Leda's voice before S-220: did, drone, he, hung, mine, no, raft, sent, shaft, she, slid, were. (Names: Kit, Max, Dan and Zed already have clips.)

## Screen rules (Claude, Dec 13, S-219 and S-220)

- While a scan is due, no level or Basic Training starts. The scan has no close button for students; closing the game starts it over next time.
- No right or wrong is shown during the scan, only "Got it." after each answer. No sound checks, rule cards or second tries (they would teach during a test).
- A word read aloud that the checker cannot score (made-up words Chrome cannot check, `noSpeak` words such as baf and freng) uses the three tap sounds for that word.
- "I did not catch that" (nothing heard) is not a try.
- Each student code gets its own first scan, even on a device where another code (such as a teacher's test code) already finished one (Mr. Scott's question, Dec 13).
- Teacher Mode: start a scan on the device, skip the scan that is due (no record), or end a scan with no record.
- Code and data: `studio-code/S-219/riftScan.ts`.

## Limits (said in the hub and the teacher guide)

- Tap-path students get no words-per-minute number.
- This is the game's own measure. It does not line up with district benchmark norms (DIBELS, MAP and similar).
- The speech checker can mishear accents. The record says which checker scored the reads.
- A new device starts its scan count over. The Sheet keeps the earliest scan for a code as the Baseline.
