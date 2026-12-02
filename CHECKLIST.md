# Rift Runners Build Checklist

Mr. Scott's master plan. Rewritten November 27, 2026, when the AI Studio version became the main build.

One chat per step. Open each chat with:
"Read CLAUDE.md and CHECKLIST.md, then do the next unchecked step."
Use the model listed for the step. When a step is done, check it off here and add a SESSION-LOG entry.

**How a prompt step works:**
1. Claude writes the prompt in `docs/STUDIO-PROMPTS.md` and gives it to you in chat.
2. You paste it into AI Studio and let it build.
3. You play the change for a minute. If it looks right, sync AI Studio to GitHub.
4. Start a new Claude chat. Claude pulls the Studio build, tests it, checks the box, and writes the next prompt.

---

## Decisions

- [x] **Main build:** the AI Studio version (`rift-runners-studio`). Claude directs, tests and writes prompts; AI Studio builds; Claude never changes Studio code. The old Claude build is frozen as an archive. Nov 27
- [x] **Level 1 on Hard and Expert:** spot on (Mr. Scott played it, Nov 27). Keep those numbers.
- [x] **Easy and Normal:** replaced later on Nov 27 by Mr. Scott's dial settings (built by S-07, Step 2).
- [x] **Difficulty dials:** builder-only tool for Mr. Scott while building future levels. Teachers and students never see them. Good values get written into the game, and the dials come out before release. Nov 27
- [x] **Kill rewards:** a few crystals per kill is fine (Mr. Scott, Nov 27). Replaces the Nov 21 reading-only rule.
- [x] **Walkthrough skip:** students may skip it (Mr. Scott, Nov 27).
- [x] **Lock counts:** a miss lowering a lock count is fine (Mr. Scott, Nov 27).
- [x] **GitHub sync:** sync after every AI Studio build. The old size trouble came from one huge first sync. Nov 27
- [x] **Cutscenes paused:** AI Studio makes no new cutscenes until the rest of the build is done. Redoing all story scripts and cutscenes as static files is the last step; the look is still undecided. Nov 27
- [x] **Expert grace:** approved (Nov 27). A word read right on the second try earns half crystals, and misses never end the level. Meaning (Mr. Scott, Nov 27): one miss never ends a level; missing many words can, and that is intended motivation. Prompt S-09 written (Step 4b); S-10 cancelled.

- [x] **Expert target:** every level on Expert should be about as hard as W3-L2 Expert is now (the robot reading every word right wins with about 78% Anchor left). The Lab aims every Expert level at that: wins 90 to 100%, Anchor left 70 to 85%. Clarified by Mr. Scott Nov 29; replaces "do not make Expert harder than this."

## Dec 2 meeting

- [ ] Show the Studio version: https://jimmaoscott-lang.github.io/rift-runners-studio/
- [x] Prompt S-01 (teacher lock) is built first, so the audience never sees the test buttons.
- [ ] Ask IT to unblock all four addresses. Speak mode needs the second one; the game looks wrong without the last two.
  1. `jimmaoscott-lang.github.io`
  2. `rift-runners-speech.jimmaoscott.workers.dev`
  3. `fonts.googleapis.com`
  4. `fonts.gstatic.com`
- [x] Guest login test Nov 30 (everything works at school): open the play link, Speak mode, fonts and aistudio.google.com on a school guest login; send Cameron Clark anything blocked
- [ ] Present it as "designed to supplement reading instruction." No claims that it works yet.
- [x] Meeting held Dec 2: went well. IT had a conflict and did not attend. Mr. Scott is moving forward with Rift Runners either way. The district asked him to build an ELL compliance tracker (a smaller SpEd Log Pro); that is a separate project.
- [ ] Mr. Scott emails IT (Dec 2): unblock the four addresses above, a student login, and a student Chromebook for testing

## Done

- [x] Studio build tested by Claude: Test 1 in `docs/STUDIO-TESTS.md` (Nov 27)
- [x] Project rules rewritten for the new arrangement (`CLAUDE.md`, this checklist) (Nov 27)

---

## Build order (AI Studio builds every step from Claude's prompts)

### Step 0. Connect AI Studio to this repo
- [x] Mr. Scott gives AI Studio the setup prompt; it copies the decisions into its BUILD.md (done Nov 27; it can read this repo)

### Step 1. Classroom-safe screens (before Dec 2)
- [x] S-01: Teacher lock. Hide the Playtest buttons, scene previews, lock Clear button, Unlock All Levels and Reset Placement behind a teacher code. (Prompt ready)
- [x] Claude tests S-01: passed (Test 2, Nov 27)

### Step 2. Builder-only difficulty dials
- [x] S-02 prompt written: Builder Mode (code `runner-build`) with dials for Easy, Normal, Hard and Expert; nothing saved; game unchanged at default (Nov 27)
- [x] Mr. Scott runs S-02 and syncs (Nov 27)
- [x] Claude tests S-02: passed (Test 3, Nov 27)
- [x] Mr. Scott found the sweet spot with the dials; all levels base off it (Nov 27)
- [x] S-07: build those numbers into the standard difficulties (Nov 27)
- [x] Claude tests S-07: passed (Test 5, Nov 27)
- [ ] Before release: remove Builder Mode and the dials (one prompt)

### Step 3. Keep the GitHub sync working
- [x] Mr. Scott syncs after every build (no prompt needed)
- [x] Claude checks GitHub limits: 150 files and 15 MB now apply to each sync, not the whole repo (Test 5, Nov 27)
- [x] S-08: AI Studio corrects the sync rule in its BUILD.md (Mr. Scott ran and pushed it, Nov 27)
- [x] Claude tests S-08: passed (Test 6, Nov 27)

### Step 4. Reading rules the Studio build is missing
- [ ] Level card story paragraph gets a speaker: moved to the final static story pass, since its audio and text are redone then
- [x] S-04: hero powers (Rally, Meteor, Time Freeze) use the recorded clips; passed (Test 4, Nov 27)
- [x] S-05: walkthrough steps get a recorded voice; passed (Test 5, Nov 27)
- [x] S-06: level names and the silent e rule get recorded voices; passed (Test 5, Nov 27)
- [x] Claude tests S-05 and S-06 (Test 5, Nov 27)
- [x] Mr. Scott listens to the new clips, starting with walkthrough steps 1 and 5 and the silent e rule: passed (Nov 27)
- [x] Claude checks every Studio word list with the decodability checker and the classroom-safe word check (Test 9, Nov 27; fixes picked)
- [x] Mr. Scott runs S-11 (word list fixes) and syncs (Nov 27)
- [x] Claude tests S-11: passed, word check shows 0 flags (Test 10, Nov 27)
- [x] Mr. Scott listens through word-sound-check.html (made Nov 29: every word, choice and sound tile from the live game, Wrong buttons, Copy my list) and pastes his list; Claude writes the re-record prompt. Found so far: zime rune says something like "zoom" (W3-L1 and W3-L2), and its choices did not match. Closed Nov 29: Mr. Scott called the voice check good
- [x] Word session (Opus): Mr. Scott lists the words that sound wrong and Claude gets all the words correct, including the quiet clips in Test 10. Closed Nov 29: Mr. Scott called the voice check good

### Step 4b. Expert grace
- [x] Claude checks how the Studio build handles misses (Test 7, Nov 27)
- [x] Mr. Scott runs S-09 (half crystals on a second try, Expert) and syncs (Nov 27)
- [x] S-10 cancelled: growing extra waves stay (Mr. Scott, Nov 27)
- [x] Claude tests S-09: passed (Test 8, Nov 27)

### Step 5. Small fixes from Test 1
- [x] S-03: top bar fits small Chromebook screens; passed (Test 3, Nov 27)

### Step 5c. Code cleanup (after Dec 2, one prompt at a time, game must play the same after each)
- [ ] C-1: Speech scoring rule table. Today `scoreAzureWord` in `src/lib/speech.ts` is one 750-line function with a hand-written block per sound family. Turn it into one shared checker plus a table of rules, so new sounds (Worlds 4 to 8) are new table rows (Opus designs the table)
- [ ] C-2: Word lists out of `src/data/level1.ts` (4,300 lines) into one file per world, so Claude can run the decodability checker on them directly
- [ ] C-3: Defender recipe format. Each defender's behavior is special-cased in about 26 places in `src/game/CanvasBattleEngine.ts` (4,860 lines); move to one recipe per defender
- [ ] C-4: Small leftovers (World 1 names typed into save loading and fallbacks). Low priority
- [ ] Rule added to BUILD.md with C-1: new sounds, defenders and levels use the shared formats; no new special-case blocks

### Step 5b. Balance Lab (AI Studio builds, Claude reads results)
Studio repo: src/balance/sim.ts (headless sim), bot.ts (robot player), labWorker.ts, BalanceLabScreen.tsx (Builder Mode only). Results: docs/BALANCE-RESULTS.md.
Pairing: Easy starts at 40% reading, Normal 60%, Hard 80%, Expert 100%; reading rises 5% per wave (cap 95%). Green = within 10 points of W1-L1 (Mr. Scott says W1-L1 Hard and Expert feel right).
Rules learned Nov 28: each new world needs its own balance pass (World 2 sat at 1.0 when World 1 needed 0.40); "most leaked" points at the most numerous creature, so test before blaming it; start crystals must buy the counters wave 1 needs; wave 1 needs only one counter type (W3-L1 wave 1 needed armor + swarm counters at once).
Test values in the game now (not final): W3-L1 startCrystals 520, wave 1 cinderimp 4, balance E 0.58 / N 0.54 / H 0.49 / X 0.43.
- [x] Prompts 1 to 5: sim, bot, Lab screen, calibration (real W3-L1 runs matched within 2 Anchor), learning reading model
- [x] Prompt 6 (synced Nov 28, 11:35): hero powers (Rally, Meteor, Freeze) in sim and bot; counter-aware bot (air, armor, swarm, resists); more runs per cell. First Lab run had none of these, so W2-L4 and W2-L5 lost even at 100% reading. Do NOT apply Lab suggestions until this is done
- [x] Mr. Scott sanity check (Nov 28): W1-L3 Hard with Fluent button, lost twice on wave 4 (best run Anchor 20, 20, 14, 8, then fell; bats leaked; Rally and Meteor sat unused). Lab predicted Hard @ 100% = 50%W / 18%A, so the Lab is close to real play. Third run using Rally, Meteor and Freeze: barely won, 1 star. That matches the Lab, so the Lab's numbers are trusted
- [x] Mr. Scott ran the Lab and pasted the results (Nov 28; saved as Run 1 in this repo's docs/BALANCE-RESULTS.md)
- [x] Claude reviewed Run 1 and wrote S-12 (World 1 balance, docs/STUDIO-PROMPTS.md)
- [x] Mr. Scott runs S-12, reruns the Lab, playtests W1-L3 Hard with Fluent (Nov 28: felt great). Not synced: GitHub account was down. Results saved as Run 2
- [x] Claude checked the Run 2 results: W1-L3 green, W1-L4 fine. Found W1-L5 starts with 520 crystals in real play (Lab uses 440), and Mr. Scott found W1-L5 too easy. Wrote S-13 (start crystals bug, W1-L2 Normal 0.80)
- [x] S-12 synced (Nov 28, 18:13); Claude checked the diff: only the World 1 values changed, and no code gives W1-L5 520 crystals. The 520 was most likely 440 plus crystals from words read before wave 1
- [x] Mr. Scott played W1-L5 Hard with Fluent (Nov 28): won, 100% first try, 6 waves, Anchor 19/20, one creature slipped through early, final push reached his last golem by the rift. "Pretty good." W1-L5 values stay
- [x] Mr. Scott ran S-13 (Nov 28): AI Studio audited every start path and found no bug; set W1-L2 Normal 0.80; lint and build pass. Sync pending
- [x] Claude checked the S-13 sync (Nov 28: only the w1-l2 line and the session log). Then tested the Cinder Imp idea in the real Lab code (Test 11, Run 3): Cinder Imps were not the cause. World 2 health was never tuned (1.0 against World 1's 0.40). Honest resists, balance 0.25 and 440 start crystals on W2-L4 and W2-L5 make every World 2 target cell green or yellow. Wrote S-14, S-15, S-16
- [ ] Mr. Scott runs S-14, S-15, S-16, S-17 in order (sync after each; S-17: words read during a wave count toward the next wave, decided Nov 28 after his son won Expert easily by reading during waves), runs the Lab on World 2, pastes the results to Claude, and plays W2-L1 and W2-L4 on Hard with Fluent
- [x] Claude checked S-14 and S-15 syncs and the pasted Lab run (Test 12, Run 4, Nov 28): both passed; World 2 matches Run 3 exactly
- [x] S-16 synced and checked (Studio commit 6f95025, Nov 28)
- [x] S-17 synced; Claude read the code, lint and build pass (a6f92b9, Nov 28)
- [ ] Expert too easy for a fast perfect reader (W2-L4): Golem and Spike limits (S-18), Lab models extra words, retune Expert (Opus)
- [x] Decision (Mr. Scott, Nov 28): balance is good enough for now, even if his son (a hardcore gamer who still found it fun) keeps winning. S-18 parked, S-19 on hold, kill box fix and Expert retune set aside. Next: Step 8, new levels. This replaces the open Expert item above and the remaining Step 5b items
- [ ] Optional: W2-L4 Normal Fluent check
- [ ] Rerun All levels, save to docs/BALANCE-RESULTS.md; Claude writes one prompt setting startCrystals and balance for every level
- [ ] Mr. Scott playtests 2 or 3 rebalanced levels; then the Lab check becomes a required step for every new level

### Step 5d. Victory finish (Mr. Scott, Nov 30)
- [ ] Today a win cuts away at once, before the player sees every creature defeated. Wanted: the battle plays until the last enemy is defeated, then a congratulations moment with a visual reward such as a star rating, then a smooth transition into the cutscene. Claude checks the Studio win code and existing star rating, then writes the prompt (the cutscene pause still applies: no new cutscene art or narration)

### Step 5e. Speak mode catches wrong consonants (Mr. Scott's mic test, Nov 30; Test 22)
- [x] Mr. Scott runs S-29 (consonant swap rule, glitch redo), syncs, checks its Done when list (Test 23: works)
- [x] Mr. Scott runs S-30 (word voice fits cannot accept everything), syncs, checks its Done when list
- [x] Mr. Scott runs S-31 (sure wrong vowel check), syncs, checks its Done when list
- [x] Claude replays both fixtures on the new code (Nov 30: exact match)
- [x] Mr. Scott reruns the mic test page on Level 3 (planted errors plus a clean pass) and attaches the download (Test 24)
- [x] Second voice: Mr. Scott's wife reads Levels 1 to 3 correctly on the mic test page (Test 24: 40 of 40 real words pass)
- [ ] Mic test of later levels (blends, digraphs, long vowels) as they are built

### Step 5f. Rift Locks reset on every level start (Mr. Scott, Nov 30)
- [x] Claude confirms the cause in the Studio code and writes prompt S-32 (Nov 30)
- [x] Mr. Scott runs S-32, checks its Done when list, and syncs (2a13cec, Nov 30)
- [x] Claude checks S-32 (Dec 2, code read): only App.tsx, BUILD.md and the session log changed; locks clear for the started level only; the reset runs only when a battle starts (scene, battle or level change), so pausing, Settings and overlays cannot clear locks

### Step 5g. Level 1 spotlight tutorial, Basic Training out (Mr. Scott, Dec 1, after his first student playtest)
- [x] Claude writes prompt S-36 (Dec 1): dimmed screen with one spotlighted spot, Leda voice paired with the card text, 15 steps, Basic Training removed, Teacher Mode starting level
- [x] Mr. Scott ran and synced S-36 (093f807, Dec 2)
- [x] Claude tests S-36: works at both screen sizes; one trap at step 8 (Test 26)
- [x] Mr. Scott runs S-38 (step 8 trap fix) and syncs (e473e54); Claude tests passed (Test 27)

### Step 6. Playtest (Mr. Scott)
- [ ] Play 2 or 3 levels on Normal, then decide Normal difficulty

### Step 7. Bring over the best of the old build (Claude describes, AI Studio builds)
- [ ] Mic lessons from the old build (warm mic, pin and pen, runes Azure cannot judge, such as "baf" and "pid")
- [ ] Teacher report with a simple progress graph (Copy Teacher Note already exists; check it against the IEP note format)
- [ ] Creature intel cards that fade audio by world (ARSENAL.md). Mr. Scott asked Dec 1 for an Intel button beside Loadout with a card per creature: prompts S-34 (button and cards) and S-35 (teacher read-aloud setting) built and synced Dec 1 (543f682, feddb6c). S-34 passed Mr. Scott's check (Dec 2). S-35 setting works, but Read all used the robot voice: no recorded clips. S-37 written to record the 13 card lines in Leda.
- [x] Mr. Scott ran and synced S-37 (c7a3868); Claude tests passed (Test 26)
- [x] Mr. Scott runs S-39 (record intel card words) and syncs (84852ed); Claude tests passed, IPA added for check:audio (Test 27)
- [ ] Still to come: scout-then-card pop-up after a new creature's first wave, Bestiary in the pause menu, tools/check_intel.py

### Step 8. More worlds  (NEXT, Mr. Scott Nov 28; start with World 3 Level 2, Opus)
- [x] W3-L2 Stonewatch Pass: o_e new, a_e and i_e review; word list checked (0 flags); prompt S-20 written (Nov 28)
- [x] Mr. Scott ran and synced S-20 (8335f7d, Nov 29). Claude checked: word list matches exactly, 0 flags, all 34 new clips present and loud enough, Azure benchmark 80/80 in the Studio log
- [x] Mr. Scott ran the Lab on W3-L2 and won Expert by hand on his second try, very close (Nov 29). Lab robot loses every World 3 Hard and Expert cell, W3-L1 included, so World 3 Lab numbers are not trusted until S-23 (Tests 13, 19). W3-L2 keeps W3-L1 numbers
- [x] Opus: found why the Lab robot cannot win World 3 (Test 19, corrected Nov 29). The Lab fights like the real game (checked side by side). The robot never buys during waves, never opens with several Rails, and stops spending. Copying Mr. Scott's method, the Lab wins W3-L2 Expert rarely, like his 10 to 12 tries. Fix prompt S-23 written (Lab only)
- [ ] Mr. Scott runs S-23 and syncs (moved up to before Dec 2 by Mr. Scott, Nov 29; Lab only), checks the game still plays normally, runs the Lab on World 3 and pastes the results
- [ ] Claude tests S-23, then sets the Lab's Expert ceiling from W3-L2 (S-23 step 6b) and decides whether World 3 Hard is too hard (Test 19 problem 2: Hard at 80% won 0 of 500 played his way; Normal won 47%)
- [x] Ramp and "any plan wins" OK'd by Mr. Scott; Lab prompt S-26 written (Nov 29)
- [x] Mr. Scott ran and synced S-25 (c4fc193) and S-26 (db8d5a7), Nov 30; Claude checked both diffs
- [x] Mr. Scott ran the Lab on All levels with Ramp grading (Nov 30; saved in BALANCE-RESULTS.md)
- [x] Claude checked S-26 grades, calibrated any-plan targets from Mr. Scott's games, swept balance on every graded cell, and wrote S-27 (balance numbers) and S-28 (Lab targets) (Nov 30)
- [x] Mr. Scott ran and synced S-27 (fa2ca86) and S-28 (abb7e51) and pasted the Lab run (Nov 30)
- [x] Mr. Scott played the three checks (W1-L1 Easy, W3-L1 Hard, W2-L5 Expert): the worlds he tested played as expected (Nov 30)
- [x] Claude compared that run with the sweep: 46 of 48 match, S-27 and S-28 pass (Test 21, Nov 30)
- [x] Test 25b (Dec 1, Opus): ran Mr. Scott's build-only plan in the Lab. His wins were World 1, not World 2 (his correction); World 2 already stops that line at Wave 2. Any price raise drops most Hard cells below target for the 80% reader and breaks the W3-L2 Expert ceiling. Claude's call: no price change; tool stays in reserve
- [x] Mr. Scott decided (Dec 1): World 1 Hard stays an easier warm-up for fluent readers; he only wanted to be sure build-only does not win all the way through (it does not past World 2 Wave 2)
- [ ] Tool in reserve (Mr. Scott's idea, Nov 30): higher tower and upgrade prices on Hard and Expert. Lab says not needed now (Test 25b); recheck when Worlds 4 and up are built
- [x] W1-L4 Hard still too easy after S-27 (Mr. Scott flawless, no powers, Nov 30); health alone cannot fix it, needs a wave change. Claude tested wave changes in the Lab: fewer, tougher creatures on Hard (Test 27)
- [x] S-33 cancelled (Nov 30): he undid it in AI Studio before syncing. Real request: show the level on screen so screenshots say which level they are from
- [x] Opus picks numbers for the six cells still off, using eight Lab rolls (Test 27, Dec 2): prompts S-40 (countScale setting) and S-41 (numbers)
- [x] Mr. Scott ran and synced S-40 and S-41 (Dec 2)
- [x] Mr. Scott played W1-L4 Hard (Dec 2): spam build with Fluent won 19/20 but needed Rally; Fluent and Steady alternating lost once (no early Golem), then won 16/20 with Rally. Keep S-41
- [x] Claude tests S-40 and S-41 code (Test 28, Dec 2): game passes; Lab bot estimate misses countScale, fix S-42
- [x] Mr. Scott plays one changed Normal level (W3-L2, two wins, Dec 2; BALANCE-RESULTS.md)
- [ ] Mr. Scott runs S-42 and syncs; Claude tests it and rechecks W2-L4 Normal on eight rolls (Sonnet)
- [x] (S-27 sets W3-L1 Hard to 0.30; check in his playtest) W3-L1 Hard is too hard: Mr. Scott lost in Wave 2 twice (Gale Wraiths in Wave 1), then in the Final Wave with a Rail-heavy layout (Anchor 18/20 before it), then about four more losses (7 in all, no win); the Lab agrees. In the rebalance prompt, soften Wave 1 and the Final Wave on Hard and keep the rest (Opus)
- [ ] Expert needs a hero power (Mr. Scott, Nov 29): Lab prompt to compare the best Expert plan with powers off and on, then tune Expert so powers-off falls short and powers-on wins (Opus, after the ramp rebalance)
- [x] Mr. Scott listened through every clip (Nov 29); Claude measured start delay, cut-off ends and loudness on all 512 and wrote docs/word-ipa.json
- [x] S-21: rebuild the whole word sound file from word-ipa.json (synced fe623a7; Test 14 passed the technical checks, Nov 29)
- [x] Mr. Scott ran and synced S-22 (031949b). He called the voice check good: still a little off to his ear, but more re-records did not seem to be helping (Nov 29)
- [ ] Claude tests S-20, then writes the Stonewatch Pass map and new creatures/defender prompt and the W3-L2 balance prompt (Sonnet for the test, Opus for creature and balance design)
- [ ] Design the fire foam tower and pick its debut level, World 3 Level 3 or later; the Golem stays and built levels do not change (Mr. Scott, Nov 29; notes in ARSENAL.md) (Opus)
- [ ] Claude picks the reading skills for World 3 Levels 2 to 5 and Worlds 4 to 8 from DESIGN.md, writes the word lists, and checks them before AI Studio builds each level (Opus)
- [ ] Plan the World 2 patterns the Studio build skipped (ng, nk, tch, floss ff ll ss, three-letter blends, other l and r blends): extra World 2 levels or review in World 3 (Opus; Test 9 problem 6)

---

## On hold
- Phone layout and progress that follows a student between devices
- Cut scenes and story scripts: paused until the end, then redone as static files
- Unreal Engine move

## Archive
The old Claude build stays live at https://jimmaoscott-lang.github.io/rift-runners/ as a backup. No new work goes into it. Its unfinished steps (painted battlefield 3c to 3g, art work orders, Boot Camp, difficulty dials) are replaced by the Studio build, which already has those features.
