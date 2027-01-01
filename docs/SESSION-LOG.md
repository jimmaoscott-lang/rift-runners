# Session Log

Newest entry at the top. Each session adds one entry.

---

## Jan 1, 2027: when something goes wrong, S-604 to S-607 (Opus)

Studio 842830c, read only. Four small prompts, one sync.

- **S-604** a message and a button in place of a blank page. **S-605** a warning when the browser cannot save. **S-606** the keyboard stays inside an open window, and the sliders have names. **S-607** the browser tab says Rift Runners.
- **Found:** with storage blocked the game already opened and played; it only never told anyone.
- **Tested on a copy:** `s604_play.py` 27 of 27 at 1366 x 768, 1093 x 614 and 1093 x 500; `s602_play.py` fits 16 of 16, forge 3 of 3; `s599_ready.py` 7 of 7 twice; `s600_play.py` 19 of 19 when run alone (one miss with six tests running at once, the same one as before).
- **Cannot be tested here:** a Chromebook that erases everything at sign-out, and a real screen reader.

- **Synced and pass** (Studio 677882d, [Test 284](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).

- **Spanish pages:** 11 new lines are in (7 from this batch, 4 from S-599 that were missed; 0 missing now). The short list has a part 5 with the 8 new ones, 239 lines in all.
- **Mr. Scott asked why towers need the keyboard.** He decided to leave it alone unless the district asks or a student needs it. The plan is on the checklist.

**Start here next (Opus):** the audit's small fixes are done. Mr. Scott's own list is next: his full play, the Spanish teacher, technology. Claude's next prompt is the release prompt, after his play.

---

## Jan 1, 2027: voice fit rules, S-601 to S-603 (Opus)

Studio e997567, read only. Three prompts are waiting: S-601, S-602, S-603, one sync, after the Sheet script (version 4).

- **Mr. Scott decided (Dec 31):** students keep the voice fit, but it can never teach the game a wrong word or a cuss word. The rules are in [studio-code/S-602](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-602) and AI-STUDIO.md.
- **What he saw:** he said "goonblastic" and the screen said it heard "fantastic". The checker had scored the first part 0, a right miss; it repeats the word it is told to expect. The new screen names the part that was off.
- **Claude's calls:** 30 close swaps, no short vowel mix-ups (those levels teach them; the Spanish voice fit still covers its own), three readings in a row, one fit to a reading. The test found that two fits together could turn a game word into a rude one, so only one counts.
- **Tested with made-up checker answers:** `s602.test.mts` 26 of 26, `s602_play.py` fits 16 of 16 at three sizes, slow 3 of 3, forge 3 of 3. Sheet script version 4: 54 of 60, the same 6 old sample-data failures as versions 2 and 3; `page_test.cjs` 59 of 59.
- **Not tested:** real voices, real accents, the real Sheet.
- **Synced and pass** (Studio 842830c, [Test 283](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Mr. Scott said "chimpanzee" for chip and it was refused with the right part named. The privacy page, the meeting notes and the approval request name the voice settings.
- **His idea for the end (not decided):** notes to his Google Drive, only the running parts left here, a paid plan and private repos. On the checklist, with what must stay.

**Start here next (Opus):** "ship" for chip three times brought the Save button with his own voice. It showed in his Voice fits tab, "ship" then passed and "shop" did not. Turn off, turn back on and Remove all work in his real Sheet. Voice fits are done. Then the audit fixes he picks (ask him for the report).

---

## Dec 31, 2026: first pass of the full audit (Opus)

Studio 70e13b2, read only. Mr. Scott asked for the [audit](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RELEASE-AUDIT.md) early, before his technology meeting. All 8 parts had a first pass. **The report is with Mr. Scott in chat and stays out of this repo;** ask him for it. The full audit still runs last, after the release prompt.

- Lint and build pass. No game code changed and no prompt was written.
- The session environment can now open the official law and vendor sites (Texas statutes, TEA, eCFR, Cornell, FTC, Federal Register, Education Department privacy, ADA, Google AI, Microsoft Learn, Cloudflare docs). Mr. Scott allowed them. Look the rules up again on the day of the final audit.

- **Showcase page taken down (Mr. Scott, Dec 31).** It described an early build. The files stay in `showcase/` as an archive; nothing links to them and `deploy.yml` no longer publishes them.
- **Mic and Cloudflare wording corrected (Mr. Scott, Dec 31)** on the [privacy page](https://jimmaoscott-lang.github.io/rift-runners/privacy.html), the [parent letter](https://jimmaoscott-lang.github.io/rift-runners/parent-letter.html) (English and Spanish) and the [meeting notes](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TECH-MEETING.md). The letter's new Spanish lines are Claude's and are on the [short list](https://jimmaoscott-lang.github.io/rift-runners/spanish-short-list.html) for the Spanish teacher. The "Get ready" change is on the checklist.
- **[Parent letter](https://jimmaoscott-lang.github.io/rift-runners/parent-letter.html) covers the whole game (Dec 31):** three boxes (game and mic, tapping only, no game), a signed slip before any play, and a line for the date records are deleted. The Spanish short list is rebuilt with it, still 231 lines.
- **Request for approval drafted** as a [private document](https://claude.ai/artifact/1JfiUxU2h7Jeoqef5bTLx3) with a form for the district to sign. Mr. Scott fills in the brackets.
- **S-599 and S-600 are written and tested (Mr. Scott: "Write both now").** S-599: no card opens the mic; the tap does, with Get ready until it is on (`s599_ready.py` 7 of 7 on five screens; the build before fails). S-600: the mic is off until the Mic on box beside the code is ticked in the Sheet (`s600.test.mts` 29 of 29, `s600_play.py` 19 of 19 at three sizes). Sheet script version 3: 41 of 47; the same 6 checks fail with the script and test from before, because the test's sample scan now comes from the newer 48-word scan. `page_test.cjs` 59 of 59.
- **Test tools:** after S-600 a level opened with no code has no mic. `w3l2_open.py` now allows it for tests. `s510_scan_play.py` and two checks of `s463_mic.test.mts` test the old early opening.
- **Not tested:** the real Sheet, a real mic, how long a Chromebook takes to open the mic.
- **Synced and pass** (Studio e997567, [Test 282](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Sheet script version 3 is in Mr. Scott's Sheet. The final mic wording is on the privacy page, the parent letter (English and Spanish) and the meeting notes, and the Spanish pages are rebuilt from e997567.
- **Found on the way, older than today:** a slow first answer from the speech checker takes the mic away until a reload. On the checklist for the next batch.

**Start here next (Opus):** the next AI Studio batch: ask the speech checker again when it is slow, and the audit fixes Mr. Scott picks (ask him for the report). If the Spanish teacher's answers are back, they go in too.

---

## Dec 31, 2026: S-597 and S-598 pass (Opus)

Studio 70e13b2, read only. [Test 281](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). No prompt is waiting; both are in the archive.

- The synced code is the tested code. The three Spanish pages are rebuilt from it. The audio test has one Play button a line now, since the game has the fix. The teacher's [short list](https://jimmaoscott-lang.github.io/rift-runners/spanish-short-list.html) has the same 231 lines, and marks already made are kept.
- **Mr. Scott's phone check:** about a third of the words, "very good". Google writes "and" for the pause between two meanings, and heard "lock" as "luck"; both are fine. Do not ask him to finish it.
- **Why 40 of 52 recorded clips never play** (he asked): 36 are lines of the old game that the Studio says in English only, and 4 are meanings reworded later (fan, gas, zip, fit). Nothing to fix now. If a student Chromebook has no good Spanish voice, record the meanings and tips after the teacher's answers, price first.

- **For his technology meeting:** [one page of notes](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TECH-MEETING.md), checked against the code. The [privacy page](https://jimmaoscott-lang.github.io/rift-runners/privacy.html) is corrected: the game has no nickname, and the page now lists everything a record holds.

**Start here next (Sonnet):** the Spanish teacher's answers, in one corrections prompt. If they are not back: the release prompt, which waits for the student Chromebook test.

---

## Dec 31, 2026: every Spanish line checked, three Spanish pages, S-597 and S-598 (Opus)

Studio a97bf68, read only. [Test 280](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Two prompts are waiting: S-597, then S-598, one sync.

- **Mr. Scott decided:** the Spanish teacher reads a short list only (doubtful lines, all sound tips, the parent letter, about 50 random lines). If several of the 50 are wrong, the teacher reads more from that group. In DESIGN.md section 8, AI-STUDIO.md, CHECKLIST.md and his list. He checks the voice with the Google Translate phone app, no Azure.
- **Pages:** [page with every line](https://jimmaoscott-lang.github.io/rift-runners/spanish-review.html), [short list](https://jimmaoscott-lang.github.io/rift-runners/spanish-short-list.html), [Spanish audio test](https://jimmaoscott-lang.github.io/rift-runners/spanish-audio-test.html). All on his [test links](https://jimmaoscott-lang.github.io/rift-runners/test-links.html). How to rebuild: [tools/spanish-review/README.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/spanish-review/README.md).
- **Checked:** 2,597 lines. 72 corrections with reasons in [fixes-s597.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/spanish-review/fixes-s597.json); 33 doubtful lines are part 1 of the short list.
- **Found on the way:** the "(cognate)" note was hidden on 370 words, 11 scenes showed half their Spanish, and 40 of 52 recorded Spanish clips never play.
- The cutscene source (`tools/cutscenes`) has the same corrections, and [the scripts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md) is rebuilt. `tools/cutscenes/build.py` also rewrites `studio-code/S-558/cutsceneScripts.ts`; it was put back, since S-558 is finished.
- S-132 (Spanish under the Forge's miss lines) was cancelled Dec 29, so those lines are in no list. AI-STUDIO.md now says so.
- The pages show corrected Spanish before the game has it. They match the game once S-597 is synced.

**Start here next (Sonnet):** when S-597 and S-598 are synced: `apply_edits_check.py`, `s597.test.mts`, `s598.test.mts`, `s597_game.py`, `s598_cards.py`, then rebuild the three pages. Then the teacher's answers and his audio list, in one corrections prompt.

---

## Dec 31, 2026: the teacher page is built in the Sheet script (Opus)

Studio a97bf68, read only, no change since Test 279. No prompt is waiting.

- **Built to the approved mockup** (version 1798741536-f196): class page, five flags, levels grid, student page, note to copy, all from the Data column. [How it works and what differs from the mockup](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md), "Built". [Picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-PAGE-looks.jpg) with made-up students.
- **It opens in a window inside the Sheet**, because the script's web address is open to anyone. Mr. Scott pastes and saves; no new deployment, so the game's sending is not touched.
- **Tested:** 59 of 59 on made-up students played through the game's own record code, plus small cases with known answers and damaged rows; 25 of 25 on the receiving part, same as before; in Chrome at 1180, 1000 and 560 wide, light and dark, no errors.
- **In his real Sheet (Dec 31):** it opens and shows his playtest rows. His notes "testing code" already count as playtest codes. He looked for the difficulty buttons on the student page; they are on the class page grid, which stays empty until a student plays.
- **Not checked yet:** the copy button in the real Sheet, and his numbers against the mockup.

**Mr. Scott: the teacher page looks good.**

**Start here next (Sonnet):** rebuild the Spanish review page with every Spanish line in the game. Its tool (`tools/spanish-review/`) reads words, tips and captions only; cutscenes, the scan and the video captions must be added.

---

## Dec 31, 2026: S-584, S-585 and S-574 pass; the cutscene pictures are finished

Studio 2f897c5, read only. [Test 274](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). The three prompts are in the archive. No prompt is waiting.

- The four pictures follow the seven rules and the Warden's cheek is clean in all four. The [World 8 picture sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-cutscenes-looks.jpg) now shows all ten.
- S-574 is byte for byte the prewritten code; 19 of 19 and 9 of 9 at both sizes.
- CLAUDE.md, Dec 31 (Mr. Scott): the next-session block is given only at a session switch or when he asks.
- **Skins in batches (Mr. Scott):** S-588 and S-589 paint Batch 1, four skins each, with the art list's own requests. Art only; the shop prompt comes after the sync.
- **S-588 synced and passes** (Studio d05a867, [Test 275](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): four skins, outlines 0.99 to 1.00. New tool `tools/skins-sheet/build.py <Studio folder>` rebuilds the [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg) side by side and prints the outline check. S-589 is still to run. **Mr. Scott: all four skins stay, Black Ice included.**
- **S-589 synced and passes** (Studio 750a431, [Test 276](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). **S-590** is prewritten (`studio-code/S-590`): Batch 1 in the shop and a white gap list for skin pictures (`tools/skins-sheet/gaps.py` finds the spots; `s590_shop.py` 29 of 29). **S-591, S-592** paint Batch 2.
- **S-590 to S-592 synced and pass** (Studio b03f8cb, [Test 277](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). **S-593** is prewritten (`studio-code/S-593`, `s593_shop.py` 36 of 36): Batch 2 in the shop, more white gaps. **S-594, S-595** paint Batch 3. The Rift Crystal Launcher's short name in the code is `foam`.
- **S-593 to S-595 synced and pass** (Studio 0488033, [Test 278](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Mr. Scott: the skins all stay. **S-596** is prewritten (`studio-code/S-596`, `s596_shop.py` 35 of 35): Batch 3 in the shop; 30 skins, 27 for sale, 1,640 cogs.
- **S-596 synced and passes** (Studio a97bf68, [Test 279](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). The skins are finished. `shop_all.py W H` checks the whole shop at any size.
- **Mockup:** Mr. Scott asked what the report looks like for a student who plays straight through in a week. Added made-up student RR-5MZR to the [mockup](https://claude.ai/artifact/18poCkADnn4BKUAqM3ztV7) (edited in place, not viewed in a browser afterward). **He said yes to two new class page flags** (a whole world over the goal; 10 or more levels in 7 days); rules are in TEACHER-REPORT.md and shown in the mockup. **He approved the mockup.**
- The Spanish review page is not rebuilt yet. Its tool (`tools/spanish-review/`) reads words, tips and captions only; cutscenes, the scan and the video captions must be added.

**Start here next (Opus):** build the teacher page in the Sheet script to match the approved [mockup](https://claude.ai/artifact/18poCkADnn4BKUAqM3ztV7) (read it with the artifact tools) and the [plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md): class page, five flags, the levels grid, the student page, all read from the Data column; older records show "not saved yet". The script is in `tools/apps-script/`. Then give Mr. Scott numbered steps to put it in his Sheet. Any time (Sonnet): the Spanish review page.

---

## Dec 30, 2026: S-586 and S-587 pass; S-584 cut to the two pictures still missing

Studio 64e6f7c, read only. [Test 273](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). S-586 and S-587 are in the archive.

- Clips and the cue table are byte for byte; captions land on their times in Worlds 4, 7 and 8 with the real sound.
- **The sync carried three S-584 pictures** made before his quota ran out (Hydra Pools victory, Blackout Hollow opening, Heart of the Rift opening). All three pass. S-584 never finished, so its Studio log line is missing.
- **S-584 is written again** for the two left (Blackout Hollow victory, the defeat). Its mood reference is now the new boss opening, which has round rifts.
- **S-585 has a second picture:** the Blackout Hollow opening has scratch lines on the Warden's cheek. Both new prompts state the clean cheek rule in their own words.
- Running six browsers at once made one `cutscenes_world.py` run stop on a slow button; run it alone.

**Start here next (Sonnet):** when S-584 and S-585 are synced: the four pictures against the seven rules, her cheek up close, `cutscenes_world.py` with W=8 PICS=1, `cutscene_crop.py`, then rebuild the [World 8 picture sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-cutscenes-looks.jpg).

---

## Dec 30, 2026: 35 more pictures pass; silent clips and caption timing fixed in S-586 and S-587 (Opus)

Studio 34a8f9a, read only. [Test 272](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). S-577 to S-583 are in the archive. S-584 never ran (his picture quota), so five World 8 scenes wait; he thought it was two.

- **His report was right, and it was the victory scenes:** Rune Hall's two victory clips and Gilded Crypt's first start with 2.8 to 3.9 s of faint hiss (about -45 dB). `silencedetect` at -38 dB missed it because each clip opens with a tiny click. Measure speech as "within 25 dB of the clip's loud level" instead.
- **S-586** (prewritten files): four clips trimmed with whole-frame cuts, no re-encoding.
- **S-587** (prewritten code): a table of 179 caption times and `captionIndexAt`. The player used to switch at 50% of the clip. The table is ignored when the playing clip's length does not match, so another voice or a new recording falls back to the old way.
- **If a cutscene clip is ever recorded again:** rerun `tools/cutscenes/caption_cues.py` and send a new table.
- **S-585:** one picture, the Rift Edge opening, for red marks on the Warden's cheek.
- No speech reader could be installed here (its download host is blocked), so 38 caption times rest on pause position alone.
- Tools: `s587_cues.py` reads the clip's own clock in the browser by wrapping `Audio`.

**Start here next (Sonnet):** when S-586 and S-587 are synced: files byte for byte, `apply_edits_check.py`, `s587.test.mts`, `s587_cues.py` on Worlds 4, 7 and 8. When S-584 and S-585 are synced: the six pictures against the seven rules, `cutscenes_world.py` with W=8 PICS=1, `cutscene_crop.py`.

---

## Dec 30, 2026: the World 4 pictures in the new look pass (Opus)

Studio adfdf61, read only. [Test 271](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [the ten pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W4-cutscenes-looks.jpg). S-575 and S-576 are in the archive. All seven rules hold in all ten pictures, so the eight prompts for Worlds 5 to 8 stay as written.

- AI Studio read the look page and followed it on the first try. No paint-again prompt was needed.
- `cutscenes_world.py` and `cutscene_crop.py` run with W=4 (the clips list has every world).
- Big close people crop well: at most 6.3% is cut at the top on short screens. Things low in the picture (the smashed lamp, the Net Boat) are half cut at 1093 x 500.

**Start here next (Sonnet):** after each synced world, the same check: the ten pictures against the seven rules and their scene words, `cutscenes_world.py` with PICS=1 at 1366 x 768 and 1093 x 500, `cutscene_crop.py` at 1093 x 500 and 1366 x 650. World 6 is the one to look at hardest (a dark evening sky was Claude's call).

---

## Dec 30, 2026: trials C-1 and C-2 recorded; ten prompts paint Worlds 4 to 8 again (Opus)

Studio 68c9eb9, read only. [Test 270](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). The two trial prompts were written in another chat and were never in this repo; they are recorded on the prompts page and in Test 270 from the Studio's commits.

- **Mr. Scott's decision:** every World 4 to 8 cutscene picture is painted again in the World 1 to 3 look: Runner as tall as the Warden and all black, eye level camera, the Warden's face shown, action defeats, one bright color through the dark, round swirling rifts, big close threats. World 4 stays stormy like his December 15 pictures (the `_v3` files) with the cyan lighthouse light on the clouds. Maps stay. The bright C-2 picture is replaced.
- **New page:** [CUTSCENE-LOOK.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md) holds the rules once. S-575 to S-584 send AI Studio there first and repeat the seven rules in one line each.
- **Claude's calls, his to change:** the bright color of Worlds 5 to 8 (orange, gold, orange gold, violet); World 6 is painted under a dark evening sky; each defeat shows one named creature smashing the camp's light; both C-1 pictures are painted again (flame rifts, no action).
- **Dropped from the old picture rules:** "creatures inside the middle band" (it made them small). Heads, tower tops, rifts and lamps still stay out of the top eighth and bottom third.
- The prompts were made by a script so the ten match; picture names and scene ids were checked against the Studio.
- Not tested: a Chromebook; the new look on a short screen (check `cutscene_crop.py` on the first synced world, because big close people put more of the picture near the edges).

**Start here next (Sonnet):** when World 4 is synced, look at all ten pictures against the seven rules and the scene words, run `cutscene_crop.py` at 1093 x 500 and 1366 x 650, and write a paint-again prompt for any picture that misses.

---

## Dec 30, 2026: Batch 3 passes, the cutscenes are finished; S-574 is ready (Opus)

Studio 1edd2d5, read only. [Test 269](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). World 8's voice and pictures and S-571 to S-573 are in. The prompts are in the archive.

- **S-574** (prewritten): unfinished battles, what got past and towers, missed words now read right, Battle Orders. The Sheet needs no change: the Data column already keeps the whole record, so **the teacher page should read the Data column**, not the other columns.
- **Tools:** new `s574_record.py`. A Battle Order card can take 7 seconds to show on this machine; `s234_orders.py` waits for it now.

**Start here next (Opus):** build the teacher page in the Sheet script from the [mockup](https://claude.ai/artifact/18poCkADnn4BKUAqM3ztV7) and the plan in [TEACHER-REPORT.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md). Then rebuild the Spanish review page (Sonnet). When S-574 is synced, run its tests.

---

## Dec 29, 2026: his full play is done; S-573 and a teacher page mockup (Opus)

Studio d1d4f74, read only. [Test 268](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). He sent the three tabs with Worlds 7 and 8 and the end scan.

- **S-573** (prewritten): the first spoken word of a scan part gets one free redo.
- **Teacher page mockup** ([private to him](https://claude.ai/artifact/18poCkADnn4BKUAqM3ztV7)): one student with his own numbers, and a class of six made-up students. Claude first advised only the one-student page.
- **Later: he decided on both pages.** The class page comes first and opens each student's page. His first test will be five students with a wide range of reading levels. The mockup is changed to match, and the plan is in TEACHER-REPORT.md.
- **He also wants tries per level, to balance the lower levels.** It is on the mockup (a grid for the class, a list for each student). Found: a battle quit before the end makes no record (`cancelBattleLog` aside, a new start just replaces it), so tries would be too low. Plan in TEACHER-REPORT.md.
- **He said yes to eight more pieces of data.** Four are saved already and four need the game to add them. The list, the field names and what is left out on purpose are in TEACHER-REPORT.md. The mockup shows all eight.
- His own tries: 36 of 40 Hard levels on the first try; W8-L4 took 6, W3-L5 and W5-L2 took 3, W2-L5 took 2; W8-L3 on Expert took 9.
- **Learned from the mockup:** percent by pattern misleads when one word is behind it (5 of 7 ai misses were praif). Any page must list the missed words.
- New test script `s573_first_word.py`.

**Start here next (Sonnet):** test Batch 3 (S-571 to S-573, then World 8 as in Test 266). When he has said what to change on the mockup, Opus builds the page.

---

## Dec 29, 2026: his play data through World 6 double checked; S-572 is ready (Opus)

Studio d1d4f74, read only. [Test 267](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Every fix his data asked for is in the game but two tiny ones: S-571 (three words off the mic) and S-572 (minutes stop when the tab is hidden, prewritten).

- The data sits in the session "Recent playtesting data" (Dec 29, 04:12 UTC), not in the repo.
- **He is playing Worlds 7 and 8 now** and sends the rest after. Then mock up a teacher page; he is not sure he needs one, so show it before building anything.
- Look at the "scan-mine" score in his next scan read aloud.
- S-511's edit file has a blank line after each block, so a strict text search says it is missing. It is in.

**Start here next (Opus):** when he attaches the three tabs, write up the new records only (58 and later), check them against Test 267, then the mockup.

---

## Dec 29, 2026: the to-do lists are cut down, and S-571 is ready (Opus)

Studio d1d4f74, read only. Mr. Scott asked for a cleanup. Claude checked every open item against the game code, and he decided keep or drop on fourteen. Both old lists are saved whole in the archive ([his](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/MR-SCOTT-LIST-2026-12-29.md), [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/CHECKLIST-2026-12-29.md)).

- **His decisions:** keep the Spanish review, the skins (he starts tomorrow), a full audit at the very end, and the progress pages now, from his six worlds of play. Dropped: see the bottom of the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md).
- **He was right about the music:** the hum was replaced by real calm and battle music on Dec 14. S-118 is cancelled.
- **Still in the code:** whum, glooch and praif used the mic, and students could read "Azure sound scoring" under the Forge. **S-571** (prewritten, lint, build and edit check pass) fixes both.
- **Assumed, he can correct it:** his six worlds are the student play of F5, so Worlds 7 and 8 are left.
- **Files packed (he said yes):** 6,044 raw balance run files are now five zip files ([where they are](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/packed/README.md)). The repo went from about 13,550 files to about 7,500. Plans, maps, waves and scripts stayed in place, because the docs point to them.

**Start here next (Sonnet):** the World 8 test steps are in the entry below. For S-571 run `apply_edits_check.py`.

---

## Dec 29, 2026: Batch 2 passes, the World 7 cutscenes; S-570 is cancelled (Opus)

Studio d1d4f74, read only. [Test 266](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). All ten World 7 pictures looked at ([one sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-cutscenes-looks.jpg)): eight match their words and Claude flagged two. The five prompts are in the archive and Batch 3 is released.

- **Mr. Scott, Dec 29: both pictures stay and S-570 is cancelled.** The open door is the last door she names in scene 2 ("Only one door is left"), and the gray figure is a statue. Do not flag them again.
- **World 8 prompts changed:** a closed rift is gone from the picture, no purple glow in the Hydra Pools water, no creatures in a victory picture, a pixel band for creatures, each picture its own place, no mark on the Warden's cheek, and how to say "wraiths".
- **Tools:** new `cutscene_hear.py` (one world's voice clips through the speech checker, 20 seconds). Do not run more than about four browsers at once; six made a click time out.
- **Azure bill: $18.47 (Mr. Scott), and his budget alert went off about Dec 27.** About $14 of it is Claude's robot tests (22,485 saved answers since Dec 24; estimate). Robot tests are paused, and the ask-first rule is much tighter ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/robot-voice-test/README.md)). The class cost in DESIGN is corrected to about $28 a month.
- AI Studio reached its limit partway through S-565. The prompt now says to keep finished clips and record only the missing ones. No World 8 clip is synced yet.
- "Sand Wraiths" in the Shifting Sands opening (w7-l04-open-v2-1): Mr. Scott listened (Dec 29): he hears it only because it was pointed out, so the clip stays. Do not flag it again.
- Not tested: the voice by ear, a Chromebook.

**Start here next (Sonnet):** when Batch 3 is synced: World 8 the same way as Test 266 (`cutscene_clip_check.py` and `cutscene_hear.py` with w8, `s558.test.mts` with CLIPS and WORLDS=w8, `W=8 PICS=1 cutscenes_world.py`, `cutscene_crop.py`, each picture against its words).

---

## Dec 29, 2026: S-558 to S-561 pass, the World 6 cutscenes; S-568 and S-569 are ready (Opus)

Studio ae48b69, read only. [Test 265](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). All ten pictures looked at ([one sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-cutscenes-looks.jpg)): the look is right, so Batch 2 is released. The four prompts are in the archive.

- **S-568** (prewritten, one line): short screens cut cutscene pictures at the bottom first. The problem is as old as the cutscene player; World 6 made it easy to see.
- **S-569**: the Hangar Nine victory picture again, with both doors shut, because the words say so.
- **Batch 2 and 3 prompts changed:** loudness numbers for the voice, a safe area for pictures, creatures keep their body shape, shut doors are painted shut, the scar is old and pale.
- **Tools:** new `cutscene_crop.py` (how much of a cutscene picture is cut, and no gaps while it moves). `cutscenes_world.py` runs in half the time as two runs side by side, levels 1,2,3 and 4,5.
- Not tested: the voice by ear, a Chromebook.

**Start here next (Sonnet):** when Batch 2 is synced: `apply_edits_check.py` for S-568, `cutscene_crop.py` at four sizes, look at the S-569 picture, then World 7 the same way as Test 265 (clip check w7, `s558.test.mts` with WORLDS=w7, `W=7 PICS=1 cutscenes_world.py`, each picture against its words). If it passes, release Batch 3.

---

## Dec 29, 2026: S-557 passes; the World 6 to 8 cutscenes are written, S-558 to S-567 (Opus)

Studio 6325804, read only. [Test 263](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): the captions are in and live, and Mr. Scott says they match her voice. **Mr. Scott's request:** complete the missing cutscenes of Worlds 6 to 8. [Test 264](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): the words are written and tested on a scratch copy.

- **69 scenes** in the same shape as World 5 ([cutscene scripts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md), from W6-L1 down), 23 a world. The three boss levels keep their videos and have no victory scene.
- **Ten prompts in three batches** ([prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)): S-558 all the words; World 6 S-559 (voice), S-560 and S-561 (ten pictures); World 7 S-562 to S-564; World 8 S-565 to S-567.
- **Claude's calls:** word parts are taught with whole words (jumped, unlock, telescope), because a voice reads -ed, re- and pre- badly alone. Scenes stay near 50 words or fewer. A victory line never says which tower the student used.
- **Tools:** `cutscenes_world.py` (W=5 to 8) replaces `s496_w5_cutscenes.py`; the build tool now writes `studio-code/S-558/`.

**Start here next (Sonnet):** when Batch 1 is synced, check that the file equals studio-code/S-558, run `s558.test.mts` with CLIPS and WORLDS=w6, `cutscene_clip_check.py <studio> w6`, `W=6 PICS=1 cutscenes_world.py` at both sizes, and look at each of the ten pictures. If the look is right, tell him to run Batch 2.

---

## Dec 29, 2026: captions for the World 8 boss video, S-557; the Sheet is on version 2 (Opus)

Studio c2a1040, read only. [Test 262](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Mr. Scott sent the Rift Warden's words; S-557 is prewritten and tested.

- **His answers:** the three scan lines are good and "cogs" is clear. The Sheet's web address shows version 2, and the Scans tab has its two new columns. "Passage 4 (longer)" stays empty: it was for the cancelled 64-word scan and does no harm.
- **Decided:** "Runner" fades out with the picture at the end of the video. He can hear it and is fine with it. The video stays as it is.
- **His full play as a student** (F5) will take three to four days. The mine story reading and the first real end scan come from it.
- New tool `tools/studio-tests/video_captions.py`. The Spanish lines are Claude's; the Spanish teacher has not read them.

**Start here next (Sonnet):** when S-557 is synced, run `apply_edits_check.py` and `video_captions.py` at both sizes. When he sends the three Sheet files, write up the records and look at the "scan-mine" score.

---

## Dec 29, 2026: S-554, S-555 and S-556 pass (Opus)

Studio c2a1040, read only. [Test 261](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). The end scan and the World 8 boss video are in and live; the three prompts are in the archive and no prompt is ready. Mr. Scott was sent the three part lines as one sound file; he listens for "cogs". Still waiting on him: the Rift Warden's exact words (for captions), and the Sheet script.

- **Tool note:** `range_server.py` takes FOLDER then PORT.
- "scan-mine" was not settled here: it needs a scan read aloud after S-510.

**Start here next (Sonnet):** if he sent the Warden's words, write the captions prompt. If skins are synced, check the pictures and prewrite the shop prompt.

---

## Dec 29, 2026: the World 8 boss victory video, S-556 (Opus)

Studio 00ff49b, read only. Mr. Scott's three clips (15 s each, 31.3 MB) joined into `studio-code/S-556/w8-boss-victory.mp4`: 43.8 s, 8,873,119 bytes, short dissolves at the two joins, the third clip 5 dB louder so the Warden's voice carries, no flashes. Details are in the [folder](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-556). [Test 260](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 14 of 14 at both sizes on a scratch copy, 3 of 3 with no Skip. New tool `tools/boss-video/join.sh` (clips to one file); `boss_video_end.py` now waits up to 65 seconds.

- **The Rift Warden stays in this one.** She was taken off Worlds 2 to 5 (S-553); Mr. Scott made this clip with her as the end of the game.
- **She speaks, for about 10 seconds (about 31 to 41 s in), and the video player has no captions.** A small offline listener caught "you did it", "safe" and "became a stronger", not the full line. Mr. Scott is asked for her exact words; then Claude can make captions.
- S-554 and S-555 are still not in the Studio.

**Start here next (Sonnet):** when S-556 is synced, compare the file byte for byte, then run `boss_video.py` (LEVELS=7-5,8-5) at both sizes and `boss_video_end.py` (LEVELS=8-5). If he sent the Warden's words, write a small captions prompt.

---

## Dec 29, 2026: the Rift Scan is decided; S-554 and S-555 are ready (Opus)

Studio 00ff49b, read only. **Mr. Scott's decision:** keep the World 1 scan, repeat the same test at the end, between levels, finished before the final boss. He turned down new words in World 1 because students would stop trying. He will give a fluency test at school after the game and compare it with the start of the year.

- **Claude's call:** the three parts come after W8-L1, L2 and L3, the mirror of World 1, with 10 cogs a part.
- **Found:** the game had no automatic end scan at all (`SCAN_AFTER_BOSSES` was empty), and the code could run it only in one sitting.
- **S-554** is prewritten ([folder](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-554)): unit check 40 of 40, browser 78 of 78 at both sizes, both records land in the Sheet script. It also carries his held note about cogs, which S-535 was going to cover. **S-555** records the three lines.
- **Cancelled:** S-535 to S-537. The [64-word plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/RIFT-SCAN-64-WORDS-CANCELLED-2026-12-29.md) and its prompts are in the archive.
- Not tested: the new clips, a real mic, a real Sheet, a Chromebook.

**Start here next (Sonnet):** when S-555 is synced, run `apply_edits_check.py`, `s554.test.mts`, `s554.py` with CLIPS at both sizes, and `clip_scan.py --hear` on the three lines.

---

## Dec 29, 2026: his listening is all clear, and the boss videos are good

Mr. Scott: all clear on the sound-alike rows (gly, fradmulesh) and the learning card page's gauge lines, and the scenes are good. He had reported the listening before and no session wrote it down, so he was asked twice. **Write his answers into the lists in the same session he gives them.** F4 is closed; the New tags are off the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html). He confirmed it covers **every learning card, as far as he knows**, so the batch check and the older card lines on the checklist are closed. Do not ask again; if he later hears a wrong one, fix that card.

**Start here next (Sonnet):** follow his message. If skins are synced, check the pictures and prewrite the shop prompt. Do not push him on the Rift Scan.

---

## Dec 29, 2026: S-553 passes, the four trimmed boss videos (Opus)

Studio 00ff49b, read only. [Test 259](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). All four files match in the Studio and on the published site; 28 of 28 at both sizes. New `tools/studio-tests/boss_video_end.py` lets each video play out with no Skip: the results follow by themselves in all four. S-553 is in the archive. No prompt is ready; only S-535 to S-537 (on hold) are left on the prompts page. Sound not heard by Claude.

**Start here next (Sonnet):** take his notes on the two sound-alike rows and the three gauge lines. If skins are synced, check the pictures and prewrite the shop prompt. Do not push him on the Rift Scan.

---

## Dec 29, 2026: four boss videos lose the Rift Warden ending, S-553; S-552 passes (Opus)

Studio 2b9f9c3, read only. [Test 258](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). **Mr. Scott's decision: no more remakes. He keeps the videos he has, without the Rift Warden at the end, and with a fade to black.** This replaces the "remaking all" decision in the entry below. Claude trimmed Worlds 2 to 5 from the Studio's own files (`tools/boss-video/trim_end.py`); Worlds 4 and 5 push in slowly so she stays out of the picture while the ending plays. World 3 stops before the last light burst and the flying dragon, because she fades in with them. World 1 keeps its new video, which never had her; the old one is in the Studio's history (760af1b) if he wants it back. Sound not heard by Claude.

**Start here next (Sonnet):** when S-553 is synced, compare the four files byte for byte and run `boss_video.py` for the four levels at both sizes.

---

## Dec 29, 2026: the new World 1 boss victory video, S-552; S-551 passes (Opus)

Studio f202ccb, read only. [Test 257](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). **Mr. Scott's decision: all the boss win videos are being remade.** His new Thornking clip (15 s, 17.1 MB) made into `studio-code/S-552/w1-boss-victory.mp4`: nothing cut, 4,153,411 bytes, no flashes. It keeps the old file name, so no code changes. Claude counts today's Worlds 6 and 7 videos as part of the new set. S-551 is in: file and line match, 14 of 14 at both sizes; its prompt is in the archive. New tools for the rest of the set: `tools/boss-video/finish.sh` (clip to finished file) and `tools/studio-tests/boss_video.py` (any boss levels). Sound not heard by Claude.

**Start here next (Sonnet):** for each new clip: `finish.sh`, `flash_check.py`, `boss_video.py` on a scratch copy, one prompt like S-552. World 8 also needs its line in `BOSS_VICTORY_VIDEOS` (as in S-551); check first how the Heart of the Rift end card and the video follow each other.

---

## Dec 29, 2026: World 7 boss victory video, S-551; S-550 passes (Opus)

Studio 34151d8, read only. [Test 256](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Mr. Scott's one Vault Keeper clip (15 s, 1280 x 720, 10.5 MB) made into `studio-code/S-551/w7-boss-victory.mp4` with the World 6 settings: nothing cut, 0.6 s fade out, -15.5 LUFS, 3,332,136 bytes, no flashes. New `tools/boss-video/flash_check.py` keeps the flash check for the next video. S-550 was already synced: file and line match, 14 of 14 at both sizes; its prompt is in the archive. Sound not heard by Claude.

**Start here next (Sonnet):** when S-551 is synced, compare the file byte for byte, then run `s551_w7_video.py` at both sizes. The World 8 boss video still waits for his clip.

---

## Dec 29, 2026: World 6 boss victory video, S-550 (Opus)

Mr. Scott's one clip (15 s, 1280 x 720, 11.9 MB) made into `studio-code/S-550/w6-boss-victory.mp4`: nothing cut, two-pass H.264 1650k with AAC 128k 44.1 kHz, loudnorm I=-15.5 (result -15.8 LUFS, same as World 5), 0.6 s fade out, 3,334,983 bytes. Largest full-frame brightness jump 3.5 of 255 (limit 51). Counted per spot on the screen, more than 3 flashes in a second covers 7 percent at most (World 5 video 11, World 4 video 10). Scratch copy of Studio 412fd10 with the file and one line in App.tsx: lint, build, new `tools/studio-tests/s550_w6_video.py` 14 of 14 at 1366 x 768 and 1093 x 614. Sound not heard by Claude. The number skips to S-550 because another session was writing S-538 to S-541. Next: Mr. Scott runs [S-550](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md) and syncs; Claude tests.

---

## Dec 29, 2026: S-538 to S-541 pass; three sound pages rebuilt (Opus)

Studio 3cea847, read only. [Test 255](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Prompts moved to the archive.

- **All four pass.** `src/` equals the tested copy; lights within 0.06 seconds on all 122 cards; the gauge tip waits its turn with its real clips.
- **Our miss, fixed:** gradmulesh was not in `docs/word-ipa.json`, so AI Studio's audio check flagged it. When a prompt records a new word, add it to that list before the prompt goes out.
- **Learning card page:** a new last section, Battle messages, holds the three gauge lines (`dump_rules.mts`, `build.py`). The tip shows once per device, so this is the easy place to hear it.
- **Listening page** built with NEW_AS_CHANGED=1 and all 35 extras: x09 to x01, x00a, x00, x00b, x000, x0000, then each longer name: plain, a, b. That is x00000 before x00000a, and x00000000000000 last.
- **Tools:** the stand-in clip is out of `s540_tip.py` and `s540_mic.py`. `apply_edits_inplace.py` takes the Studio copy first and the folders after; the wrong order changes nothing and says nothing.
- **The Rift Scan:** Mr. Scott is still thinking. S-535 to S-537 stay on hold. Do not push him.
- Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Sonnet):** take his notes on the two sound-alike rows and the three gauge lines. If he has answered about the scan, follow it. If skins are synced, check the pictures and prewrite the shop prompt.

---

## Dec 29, 2026: four prompts for his held notes: the gauge tip, the learning card light, gly and fradmulesh (Opus)

Studio 412fd10, read only, no new commit. [Test 254](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **S-538** records four clips (three gauge lines, gradmulesh). **S-539** (prewritten): the learning card's light follows the voice. **S-540** (prewritten): the gauge tip waits its turn. **S-541** (prewritten): gly gets sly, fradmulesh gets gradmulesh.
- **Claude's calls:** the tip's words changed and name no number, because the cap differs by world (40 to 80) and one recording must fit all. A tap on the gauge says "Kill crystals" and leaves the numbers to the eye. The tip follows the battle order rule of S-492.
- **Found while testing:** the first version of the tip never opened for a reader who forges a word every 2 seconds. Fixed before shipping; `s540_steady.py` guards it.
- **Trap:** too many browser pages at once make the light test read wrong. Keep `PAR` at 11 or less and use the nearest sound, as the saved script does.
- **Clip counts moved** in the scan prompts on hold: S-536 now expects 36 and 215 before, S-537 100 before. The S-535 edit blocks still fit after this batch.
- **The Rift Scan:** asked again; no answer yet when this was written.
- Not tested: the new clips, audio by ear, a real mic, a Chromebook.

**Start here next (Sonnet):** `git ls-remote` on the Studio. If S-538 to S-541 are in: `apply_edits_check.py` for the three folders, `clip_scan.py --hear` on the four clips, `s539_cards.py` and `s539_taps.py`, `s540_tip.py`, `s540_steady.py` and `s540_mic.py`, then rebuild the listening page, the learning card page and the sound-alike page (`tools/sound-alike-check/new-2026-12-29.json` tags the two rows). If he picked a choice for the Rift Scan, follow it.

---

## Dec 29, 2026: S-533 and S-534 pass, Heart of the Rift is closed (Opus)

Studio 412fd10, read only. [Test 253](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-S534-looks.jpg). **All 41 levels are closed.**

- **Both prompts pass** with `looks_all.sh` at both sizes. The end card waits 2.7 seconds when the Heart falls last, and still 1.5 seconds in the two other cases tested. The fall has 0 holes and the crack is jagged.
- **Trap:** part g (the ring's contrast) fails at 1093 x 614 unless `DSF=1.25` is set, on this build and the last. The README now says so.
- **Golden plans saved:** `golden_412fd10_w8l5`, with smart plans A, E, F3, H, C and B. New tool `golden_smart.ts` adds smart plans to a golden set.
- **His Expert board** was run in the Lab: 0 wins in 160 buying orders, 10 of 16 with 3,000 more start crystals. He answered the same day: playtest buttons used only as a fluent reader would read between waves, difficulty untouched. That is a fair win, so **Expert 0.45 is played and locked.** The gap is most likely his buying order, which the picture does not show.
- **A fix to an earlier entry:** two gold dots over a tower mean Level 2. On his board one Orbital Laser and one Photon Fortress are Level 2; the entry below calls them Level 3.
- S-530 is cancelled. The three prompts are in the archive.
- **Reminders given to him:** the learning card batch, the robot voice mic test, the Rift Scan decision of Dec 30.
- Not tested: audio by ear, a real mic, a Chromebook, a student.

**Start here next (Sonnet):** ask what he decided about the scan. Then one batch of prompts: the crystal speedometer voice (robot voice, talks over other speech), the learning card timing (start with soft c), and new wrong choices for gly (W6-L2) and fradmulesh (W6-L4). All are on the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md).

---

## Dec 29, 2026: 24 skin art requests in three batches (Opus)

Mr. Scott asked for many more skins, liked the list and asked for all three batches. Studio e979713, read only. No game change and no prompt sent.

- **[Skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md) rewritten:** SKIN-7 to SKIN-30, eight to a batch, each with its request, price, file name and check. The [picture sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg) shows the old tower beside each number. The starter six are marked done.
- **[Shop design](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SHOP-DESIGN.md), section 10:** why the shop needs more, prices, the cog math, what the shop prompt must do, four later rare skins.
- **Changed from the list he saw:** the Tesla Spire skin is Storm Cell (Brass Works looked too much like the standard tower, which already has copper and brass).
- **Every request says** no letters, logos or real-world symbols, and swaps small carved marks for diamonds and lines, so a picture tool cannot turn a hooked rune into something unfit for school.
- **Found:** skins are cut out with no gap list, so white shows through closed gaps. Six towers in these batches need spots, and ten standard towers have the same small flaw today ([checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md)). Measured on the pictures with a copy of the game's rule, not seen in a battle.
- S-534 must be finished and synced before any skins, because a sync carries its half-done changes too.

**Start here next for skins (Sonnet):** when he says a batch is synced, check each picture (size, outline against the old tower, no letters, 64 pixels high), tick the boxes, then prewrite the shop prompt. The game's own next step is in the entry below.

---

## Dec 29, 2026: the Rift Scan words, code and prompts, and Sheet script version 2 (Opus; finish list F2 and F3)

Studio e979713, read only, still no commit after S-532. [Test 252](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md) (rewritten; the old page is in the archive), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **64 real words the game never uses,** 4 in each of 16 groups, with tap choices. `tools/rift-scan/scan_words.py` holds the list and every check. Eight first picks were dropped because the checker refused correct readings.
- **S-535** (prewritten): the words, story 4, four parts after W1-L1 to W1-L4, the end scan after W8-L5, "of 4" on the screens. **S-536 and S-537** record 109 clips.
- **Claude's calls:** story 4 is skipped when the words stop in groups 1 to 8; an unsure mic answer goes to the sound buttons; saved parts of the old scan are dropped; oy has no unused word, so group 11 tests oi twice.
- **One of his held notes is in it:** each part's opening line says it earns 10 cogs. Those lines had to be recorded again anyway.
- **Sheet script version 2:** right of 4, story 4 column, words right, the real Seal tap score, text stays text, room past about 1,000 missed words. Old rows are left alone. The game's records fit both the old and the new script, so he can paste it any day.
- **Levels:** nothing changed.
- Not tested: clips, a real mic, the real Google Sheet, a Chromebook.
- **Then, from Mr. Scott: he won Heart of the Rift on Expert,** 4 of 20 on the Anchor when the main waves ended (Bonus 1 not sent yet), played in AI Studio in Builder Mode ([his board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-winning-plan-expert.jpg)). Read off the picture, 17 towers: three Tesla Spires, two Chrono Towers and a Flak Cannon with a specialty each, five Orbital Lasers (one with a specialty, one Level 3, three Level 1), three Photon Fortresses (one Level 3), two that look like Arc Lances, and a Radar Tower. No Nova Bomb. His board was not run in the Lab. Expert stays 0.45. Do that with the golden plans when the level closes. Still open: the sync of S-533 and S-534, Normal, and his two feel questions (R8).
- **S-535 to S-537 are on hold.** He asked if the World 1 scan changes too; he had only the final scan in mind. It does, because the two scans are the same test. He is thinking about it tonight and decides tomorrow, Dec 30 ([the three choices](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). Do nothing on the scan before his answer. The Sheet script does not depend on it.

**Start here next (Sonnet):** `git ls-remote` on the Studio. If S-533 and S-534 are in, follow "Start here next" of the fourth session of Dec 29 below. If S-535 to S-537 are in: `apply_edits_check.py`, `s535.test.mts` (CLIPS=1), `s535.py` at both sizes, `clip_scan.py --hear`, then the listening page with a Rift Scan section, and read "scan-mine" to the checker ([checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md)).

---

## Dec 29, 2026: S-533 and S-534 are not on GitHub, so nothing was tested (Opus)

Mr. Scott reported both synced and is still playing Heart of the Rift. No game change and no test run.

- **Checked:** the Studio repo has one branch, `main`, and it ends at e979713 (S-532). `beginVictoryHold` still says 1.5 and the live site's code says the same. No S-533 or S-534 entry in the Studio log or `BUILD.md`.
- **What this means for his play:** on the published site he is playing the version without the two repairs. The words, waves and health are the same, so his notes on those still count.
- **W8-L5 stays open.** Closing needs three things: the sync, `looks_all.sh` passing at both sizes, and his play result. S-530 (Hard 0.40) also waits on his play, so the golden plans are saved after it.

- **Then, from Mr. Scott:** S-533 is built but was never synced, and S-534 stopped partway when he reached his AI Studio limit. He finishes S-534 and syncs both on his next AI Studio day. S-534 was started twice, so check its two places for leftovers.
- **His play so far:** two tries at Heart of the Rift inside AI Studio, with S-533 in. Both lost, the second nearly won: "it is beatable for sure". He did not say which difficulty. S-530 stays on hold.
- **He asked about the final scan.** The Dec 17 and Dec 22 decisions stand ([RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). No 9th grade scan was ever decided: 9th grade was his goal on Dec 22, and the fourth story is about 6th grade.

- **Decided (his idea):** every Rift Scan word is a real word the game never uses, 4 in each of 16 groups, with no made-up words in the scan ([RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md), "Decided Dec 29"). Words not chosen yet.

- **Decided (Mr. Scott):** the 41 levels are the whole game and their words stay as they are; only balance may still move. The two wide made-up word jobs on STATUS are parked. The two sound-alike tap choices he found himself (gly, fradmulesh) are still open.

- **He asked what is left.** The answer is the new "finish list" at the top of [his list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md), F1 to F7. The [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md) still has about 170 open boxes and many look old: clean it up in a quiet session.

**Start here next (Sonnet):** first run `git ls-remote` on the Studio and look for a commit after e979713. Then follow "Start here next" of the fourth session of Dec 29 below.

---

## Dec 29, 2026: his Sheet data read; three fixes put on the lists

No game change, no build, no test run. He attached his three Sheet files (they are not in the repo).

- **New in the Sheet:** records 39 to 57 (World 5, World 6 and Blackout Hollow). The full test report waits for his newest files after more playtesting.
- **Put on the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md):** the Sheet shows "tap check right" for any Seal tap score above 0; gly and gry sound alike; fradmulesh and fradnulesh sound alike.
- **For the next balance look, no change now:** on Hard, Lava Steps (W5-L2) took him three tries and ended with 6 on the Anchor, and Skyport Docks (W6-L1) ended with 2.

**Start here next (Sonnet):** when his newest Sheet files arrive, write the report and do the three fixes.

---

## Dec 29, 2026 (fourth session): S-532 passes, Heart of the Rift stage 6 (Opus)

Studio e979713, read only. [Test 251](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-S529-looks.jpg).

- **S-532 passes,** in the version tag test and on the live site.
- **S-526 to S-529 pass.** Three small repairs: the end card comes before the Heart's fall is over (S-533, one line, tried on a scratch copy), and holes and plain bars in the Heart's fall and crack (S-534, look only; the two hole numbers were tried on a scratch copy).
- **Rule 3 and the Test Plans** were run again after the call fix: the same answers. Results in `tools/power-plan/step9w8l5/results/stage6/`.
- **New test:** `tools/studio-tests/w8l5/looks_all.sh` and `s529_looks.py` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w8l5/README.md)). Parts w and f fail until S-533 and S-534 are in.
- **Two traps for the next tester:** make the Lab copy for `built_vs_draft.mts` from Studio 95635ad (a later one has a stand-in tower ground); a crowd walking out of a rift reads as flicker on every level.
- `realgame.py` can now fight Expert (it opens Hard and switches, because Expert opens only after a win on Hard).
- Not tested: audio by ear, a real mic, a Chromebook, a student.

**Start here next (Sonnet, when S-533 and S-534 are synced):** check that only those places changed, run `looks_all.sh` at both sizes, look at the pictures of the crack and the fall, then stage 9 with his play result: save the golden plans (Studio copy with `allEvaluated`, four `DIFFS` runs, plus smart plans A, E and F3) and close W8-L5. After that the game has all 41 levels: remind him of the World 5 learning cards, the robot voice mic test and the Rift Scan groups (checklist).

---

## Dec 29, 2026 (third session): the soft computer voice, S-532 (Opus)

Studio a417283, read only. [Test 250](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Cause:** `fetchRangeRetry` used the browser's HTTP cache. Chrome adds If-Range with the saved ETag; a changed ETag gives a 200, `loadSpriteClip` throws "no range", and `speakWord` falls to the browser's voice (S-464). S-532 adds `cache: 'no-store'`, one line.
- **New test:** `tools/studio-tests/s532/stale_tap.py DIST` (its server honors If-Range). FAIL on a417283, PASS with the fix.
- **Seen, not tested:** S-526 to S-529 are synced (Studio 58a433c). Their status lines say built.

**Start here next (Opus):** W8-L5 stage 6, as the entry below says, and S-532 if it is synced.

---

## Dec 29, 2026 (second session): the Rift Behemoth and Batch A pass; Batch B is ready (Opus)

Studio c9ece64, read only. [Test 248](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **The picture passes.** One white gap between the legs is cleared in S-526 (`SPRITE_HOLES`, heartrift); the two other pale spots are the crack. HEART_PIC is set in `s526_patch.py`; S-526 to S-528 and S-530 are packed again on c9ece64 (`pack.sh` now has that commit as its default). The WAIT note is gone.
- **S-522 to S-525 equal the tested code** and moved to the [prompts archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **"sunk" is missing** (failed AI Studio's check five times). S-531 cuts it from story.w8r04.v1 in the ui pack; tried on a scratch copy.
- **Stage 4 done:** listening page (new section, `w8l5/cardwords.mts`, extras `x00000000000000.json`, last in the order; built with NEW_AS_CHANGED=1), learning card page (`dump_rules.mts` and `build.py` now know story parts; NEED = the ten new lines) and mic test page.
- Not tested: audio by ear, a real mic, a Chromebook, a student.

- **Then: S-531 synced and passes, and his listening lists are clean ([Test 249](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** Studio a417283. Nothing to record again, so Batch C starts empty.

**Start here next (Opus, when S-529 is synced):** W8-L5 stage 6. Compare with studio-code (S-526 to S-528), `built_vs_draft.mts`, `engine_grid.py`, `world_all.sh` at both sizes, `realgame.py`, the looks of S-529, Rule 3 and the Test Plans. Then Batch C, if anything needs it.

---

## Dec 29, 2026: Heart of the Rift stage 2, the code and the three batches (Opus)

Studio 95635ad (art only), read only. [Test 246](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts S-522 to S-530](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md) section 1c, [pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-preview.jpg).

- **Written and tested:** S-522 (story cards), S-523 (words, locks, story), S-524 (orders, the last Seal, the Seal screen), S-525 (words3 edits; the 45 clips are AI Studio's), S-526 (Photon Fortress, Rift Champion, the Heart and its call), S-527 (map, waves, health, rifts that take turns), S-528 (scout reports), S-530 (Hard 0.40, on hold). Not prewritten: S-529 (looks).
- **Our mistake, fixed:** `patch_heart.py` sent the helpers out of the east rift and the pit. The game and the Lab now use the west and the east rift (`HEART_RULES`). Expert, Hard, headroom, robot, Easy plan B and the 68 walls were run again; health stays.
- **Found in the game:** a long Rift Seal hides its first sentences on the read aloud path (rank 2; today World 7 at the long setting). S-524 fixes every Seal.
- **Tried and dropped:** a bigger Heart. At 1.5 times its health the robot wins Normal 46%, not 67%.
- **Tools:** `tools/studio-tests/w8l5/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w8l5/README.md)), `tools/robot-voice-test/w8l5/`, `heart_time.mts`, `buylog.mts` and `realgame.py` in `step9w8l5/`. The listening page, the sound-alike page, `clip_scan.py`, `clip_hear.py` and `clip_check.py` now read words3.
- **Golden battles** of W7-L5, W6-L5 and W4-L5 have moved since they were saved, the same on the untouched Studio. On the checklist.
- Not tested: audio by ear, a real mic, a Chromebook, a student. Rule 3 and the Test Plans wait for stage 6.

- **Then: he won Blackout Hollow on Expert ([Test 247](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)),** Anchor 1 of 20. Expert locked at 0.58. His board in the Lab wins at most 15 of 40; Frost Totems, the Golem and the Novas are each needed. The same stack wins nothing on Heart of the Rift.

- **Then: the last boss gets a new look, the Rift Behemoth** (Mr. Scott picked it from four ideas). Art request W8-L5-E; S-526 draws the boss 184 tall with a four-legged walk; S-529 items 1 and 3 rewritten. Tested with the Void Hulk's picture as a stand-in: 1366 x 768 and 1093 x 500 pass. **S-526 to S-529 wait:** when the picture is synced, set HEART_PIC in `s526_patch.py`, check for closed gaps, pack 526 to 530 again (keep the WAIT note out of the S-526 README), and turn the Status lines to ready.

**Start here next (Sonnet, when S-525 is synced):** W8-L5 stage 4. `clip_scan.py`, `clip_hear.py`, `s522_524.test.mts` with CLIPS=1, then rebuild the listening page (extras for the card words of docs/W8-L5-ORDERS.md; the eight parts and two lines are in the ui pack, so they go on the learning card page), the mic test page and the learning card page. If S-529 is synced too, stage 6 is Opus.

---

## Dec 28, 2026 (nineteenth session): Heart of the Rift stage 1b, the map traced and health set (Opus)

Studio c1281ae (art only), read only. [Test 245](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md) section 1b.

- **The painting follows the sketch; no redo.** 1,477 tower spots, coverage 0.98. Two wide open cracks that the sketch did not have take no tower. [Picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-traced.jpg).
- **Health:** 0.22 / 0.32 / 0.42 / 0.45 (sketch 0.22 / 0.32 / 0.36 / 0.39). Hard and Expert rose mostly because the plan searches got better.
- **No must-have tower.** Three Photon Fortresses win no more than one, so no limit. Expert can be won two times in three without a Chrono Tower. Hard still asks for a slow ring (Chrono or Frost).
- **Checks:** 68 walls lose, Rule 3 passes, Intel cards win Normal 8 of 8.
- **Text:** one word in the Rift Seal (light to rope), 0 flags.
- **For later levels' tools:** search plans on 16 rolls (`chain_traced2b.sh`), not 8, and judge on 120 fresh ones (`p120.sh`). Plans that won 8 of 8 often won only 25 to 32 of 40.
- Not done: a browser, audio, the mic; the Heart's 6,000 and its call were not varied on the painting.

**Start here next (Opus):** stage 2. Map fields in `tools/power-plan/step9w8l5/map_traced.json`, tower ground in `tools/placement/w8l5/buildGround_w8l5.ts`, waves and health in `waves_traced.json`, the call in `patch_heart.py`, words3 in `studio-code/W8-L5-words3`. Run `spot_check.py` and `engine_grid.py`. Watch the Heart on Normal (Test 245).

---

## Dec 28, 2026 (eighteenth session): the brief for the last level, Heart of the Rift (Opus)

Studio eabd3b4, read only, unchanged since Test 244, so no build test this session. [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md).

- **Map idea:** two rifts, one last road round a pit that takes no tower. Waves 1 to 5 come from one rift each and the scout report says which. Score 0.91. [Sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-sketch.png).
- **Balance on the sketch:** Easy 0.22, Normal 0.32, Hard 0.36, Expert 0.39. The Heart 6,000 (plan 12,000), and it calls a champion out of each side rift twice. Final Light's blast 5 wide (the plan's 4 made it weaker than the tower it is built on).
- **Slow towers checked early, as asked:** Hard needs a Chrono Tower or a Frost Totem. Expert leans on the Chrono Tower.
- **Checks:** 60 walls lose, Rule 3 passes for 15 towers (at Hard 0.26), Intel cards win Normal 7 of 8.
- **Reading:** four locks, one for each way to read a long word (World 6 beats, World 7 endings and prefixes, World 8 Latin and Greek parts), 64 returning words and 8 made-up. Story cards "The Road So Far", eight parts with one meaning question each. 48 orders, 7 reports, the last Seal (61, 107, 149 words). [Text](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-ORDERS.md), 0 flags. DESIGN section 43.
- **words3:** two edits written and tested (10 of 10). The level needs only 35 word clips and 10 ui clips.
- **Art list:** four pieces with requests.
- Not done: a browser, audio, the mic; the story card's code (stage 2); an Expert search without a Chrono Tower beyond a short one.

- **His answers (same day):** yes to the map, the helpers, the story cards and the looks. One Photon Fortress "if that is what the balance shows": tested, and it does not (two or three win no more than one, stacks lose from Normal up), so the limit is off and the tower card's last line changed.

**Start here next (Opus):** stage 1b on the painted map (trace tools from `tools/placement/w8l4/`, Lab tools in `tools/power-plan/step9w8l5/`).

---

## Dec 28, 2026 (seventeenth session): S-518 and S-519 pass; S-520 for "photocopies"; Blackout Hollow waits for his play

Studio 7ab8eef, read only. [Test 240](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **S-518 and S-519 pass.** Both moved to the [prompts archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **His lists:** 18 learning card lines OK (the two fast passages too), five vowel sounds OK, one wrong clip of 74: "photocopies", whose f is missing.
- **S-520 written and tested on a scratch copy:** joins the photocopy and photocopies clips in the silence before the k. No voice credits.
- **Golden set saved:** `golden_7ab8eef_w8l4`, with smart plans.
- **Not closed:** Expert is not reported yet.
- **Pages:** listening page and learning card page rebuilt. The mic test page did not need it (no speech code changed).
- Not tested: audio by ear, a real mic, a Chromebook, a student.

- **Then his play note ([Test 241](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)):** he twice clicked past a second or third read by accident. S-521 is prewritten and tested: "Read it again" before reads 2 and 3, and a 0.9 second guard against leftover taps. Decision in DESIGN 41.

- **Then: he lost Hard in the last wave about five times ([Test 242](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).** A 12-tower plan is drawn for him ([the plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-hard-plan.jpg)); it wins 4 of 4 in the real game. Then he won Hard with 20 on the Anchor: he had been playing with no slow tower ([Test 243](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Hard is locked at 0.56, S-509 is cancelled, and a Frost Totem can stand in for the Chrono Tower.

- **S-520 and S-521 pass, and Blackout Hollow is closed ([Test 244](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), Studio eabd3b4).** Mr. Scott closed it before finishing Expert. The slow tip on the Gloom Moth card stays as it is (his decision).

**Start here next (Opus):** the W8-L5 brief, stage 1, the last level. Read the W8-BOSS row of WORD-PLAN.md, DESIGN sections 7, 38 and 41, the W7-L5 brief (the last boss brief), and RIFT-SCAN.md (the end scan comes after this boss). The brief must settle: words3 (words2 is closed at 19.09 MB), the story cards, the last Rift Seal at 150 words, which slow towers can win Hard, and the made-up word share of 0.10, tap only.

---

## Dec 28, 2026 (sixteenth session): Blackout Hollow stage 4 and stage 6

Studio a7ee3c8, read only. [Test 239](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **S-505 to S-508 pass.** S-505 to S-507 equal the tested code byte for byte; S-508 is drawing only. Health unchanged (0.30 / 0.40 / 0.56 / 0.58).
- **His sound-alike list: all sounds pass.** Tags cleared from the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html). One old pair, fradmulesh and fradnulesh, was not among the tagged rows and stays open.
- **Prompts:** S-518 (prewritten; the Nova Bomb's loading could not be seen, and the calm ring was thin) and S-519 (`syl:thy`, cut from telepathy). Both tested on scratch copies. S-503 to S-517 moved to the [prompts archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Pages:** listening (74 clips under Changed only), learning card (12 lines; the passages are there because they are in the ui file), mic test.
- **Tools:** `w8l4/s508_looks.py` (parts n, j, m, d, g, c; S518=1 after S-518), `w8l4/cardwords.mts`, `step9w8l4/intel_built.mts`. `rule-card-check/dump_rules.mts` now adds passages. `built_vs_draft.mts` needs a Lab copy without the line `BUILD_GROUND['w8-l4'] = BUILD_GROUND['w8-l3'];` (a stand-in from S-502), or every battle differs.
- `docs/word-ipa.json` has the 27 S-516 choices.
- Not done: `docs/word-plan.json` for the World 5 to 7 word changes.

**Start here next (Sonnet):** when S-518 and S-519 are synced and his lists are in, check both, write the re-records, save the golden plans and close W8-L4. Listening page rebuild: the extras order of `tools/studio-tests/w8l2/README.md`, with x00000 before x00000a, then x000000000000, its a, its b, x0000000000000, its a; CHANGED_SINCE is the merged a7ee3c8 manifests.

---

## Dec 28, 2026 (fifteenth session, checks during his build day)

Studio dc02442, read only. Tests [235 to 238](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **In and checked:** S-503 (38 of 39, `syl:thy` left), S-504 (60 of 60), S-516 (29 of 31; mistivun and fridmulesh failed), S-510, S-511, S-515, S-517 (all equal the tested code).
- S-517 was changed to 29 choices so it did not wait for the two failed clips.
- Sound-alike page rebuilt on dc02442 with "new" tags (`tools/sound-alike-check/new-2026-12-28.json`).
- words2 is at 19.07 of 20 MB.
- Not done: stage 4 pages (listening, mic test, learning card), a mic-on play of World 5, `docs/word-plan.json` and `docs/word-ipa.json` for the World 5 to 7 changes.

**Start here next (Opus if Batch B is synced, for stage 6; else Sonnet):** stage 4 pages, then stage 6 of Blackout Hollow. Then the leftovers in Test 238.

---

## Dec 28, 2026 (fifteenth session, later): S-516 and S-517, new wrong choices for Worlds 6 and 7

- His bad-sound list: 10. [Test 234](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).
- **S-515** now removes 20 World 5 words (4 more with bad recordings) and flags 69 tap only.
- **S-516:** 31 clips (`docs/drafts/w6w7-choice-ipa.json`). **S-517** (prewritten): 31 choices in 24 words.
- Not done: the new choices are not voice-checked by machine; his ear is the check.

**Start here next (Sonnet):** check what is synced (S-515, S-510, S-511, S-503, S-504, S-516, S-517). After S-517: rebuild the sound-alike page with `python3 -I tools/sound-alike-check/build.py <Studio folder>` and give him the 24 rows. After S-515: play World 5 with the mic on.

---

## Dec 28, 2026 (fifteenth session): his sound-alike list; S-515 chosen

Studio b586a85, read only. [Test 233](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Decided (Mr. Scott):** from World 5 on, made-up words are tap only. S-515 is the fix. S-512 to S-514 are cancelled.
- **His list:** 49 pairs sound alike. S-515 now removes the 15 World 5 words on it (and shairt). Worlds 6 and 7: 31 pairs in 23 words, open.
- **Page:** Bad sound button; Copy my list names bad sounds and rows with no mark.
- **Rule (Claude):** how a tap choice of a made-up word must differ, DESIGN 42.

**Start here next (Sonnet, or Opus for the choice design):** with his bad-sound list, write the new wrong choices for the 31 pairs by the DESIGN 42 rule, voice-check them with computer voices, then one voice prompt (new choices and new takes) and one prewritten data prompt. Check S-515 if synced.

---

## Dec 28, 2026 (fourteenth session, end): S-515, World 5 made-up words tap only

- Mr. Scott's idea. [Test 232](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): the checker accepts a wrong choice as the right word on 48 of 89 World 5 made-up words, so the mic was no check. **S-515** (prewritten) flags 88 words tap only and removes shairt. S-512 to S-514 are on hold; he picks.
- The sound-alike page now holds Worlds 5 to 8 (232 words).
- Open: the same r-vowel weakness on World 5 real words (not tested).

**Start here next (Sonnet):** see which World 5 prompt he ran. If S-515: check it, play World 5 with the mic on, move S-512 to S-514 to the archive or rebuild S-514 on S-515 if he wants the real words. Then his sound-alike list.

---

## Dec 28, 2026 (fourteenth session, last part): the made-up words of Worlds 6 to 8 listed; tap choices checked by machine

- Mr. Scott will say the 144 made-up words of Worlds 6 to 8 himself (all are tap only). List given in chat.
- [Test 231](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): the game's own clips of each word and its wrong choices went to the speech checker. 15 pairs for him to listen to. Tool: `tools/robot-voice-test/2026-12-28-choice-clips/` (`cut_send.py`, `score.mts`).
- New page for him: the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html), built by `tools/sound-alike-check/build.py`, on the bookmark page and in the deploy list.
- No prompt written. Next: his list from that page, then new words or choices and their clips in one batch.

---

## Dec 27, 2026 (fourteenth session, later): World 5 made-up words too hard to say; S-512, S-513, S-514

Studio b586a85, read only. [Test 230](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [DESIGN 42](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md).

- **Mr. Scott's play of World 5:** the made-up words are too hard to say, and the mic took mumbles on some. He removed everything on Claude's hard list (46) and 19 more, and asked for real words with academic value.
- **S-512** (prewritten): 65 made-up words out, 24 stay, made-up share 0.15 on the five levels, Hard and Expert health 5% lower. **S-513:** 36 clips. **S-514** (prewritten): 24 real words and their meanings.
- **Balance:** a helper session ran the Lab before and after (smart plan A, 64 rolls; robot searches). Mic readers lose 2 to 4% of crystals, tap readers 4 to 12%. Results in `tools/studio-tests/s512/balance/`.
- **Decided (Claude):** the easy-to-say rule for made-up words; 15% made-up words in World 5; the 5% health cut; the 24 words.
- **Tools:** `tools/studio-tests/s512/mk_edits.py` writes a FIND and REPLACE edit file from two versions of a file and proves it gives the new one. Voice answers for the new words are in `tools/robot-voice-test/2026-12-27-w4-sheet/`.
- **Not done:** `docs/word-plan.json`, `docs/WORD-PLAN.md` and `docs/word-ipa.json` still list the old World 5 words; update them when S-514 is synced. The browser play. The mumble problem. The other worlds are not screened.

**Start here next (Sonnet):** check whichever of S-510, S-511, S-512, S-503, S-504 are synced; play the five World 5 levels in the browser if S-512 is in; then Blackout Hollow stage 4.

---

## Dec 27, 2026 (fourteenth session, night): his World 4 play; five made-up words the checker misreads (S-511)

Studio b586a85, unchanged, read only; no build or browser run. [Test 229](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **His Sheet:** five World 4 wins on Hard, 262 of 285 first try, Seal 61 of 61. No balance change. The waiting prompts (S-510 and Blackout Hollow) fix none of his misses.
- **Found:** the checker reads the spelling of houn, thoab, doip, plaip and grob wrong. **S-511** is prewritten (five `azureRef` values) and tested with nine voices.
- **Sweep:** every made-up word, three voices, for the sounds the checker expects. 53 words differ; the World 5 single-syllable ones are a job for a later session. The sweep's pass counts are not to be trusted (clips without stress).
- **Open:** praif (refused 5 of 6 for him, passes for 7 of 9 voices) and glooch. His readings on the mic test page are asked for (M2a on his list).
- **Tools:** `tools/robot-voice-test/2026-12-27-w4-sheet/`. About 2,650 clips, about $1.50.
- Not tested: a real mic, a student, a Chromebook, audio by ear.

**Start here next (Sonnet):** as the entry below says, and also check the Studio equals studio-code/S-511 once it is synced, then rebuild the mic test page.

---

## Dec 27, 2026 (thirteenth session, Opus): new Sheet data, the Seal and Scan mic fix (S-510), S-498 to S-502 pass

Studio b586a85, read only. [Test 228](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Pass:** S-498 and S-499 (World 5 pictures), S-500, S-501 and S-502 (Blackout Hollow words and passage cards).
- **S-503 is not done:** the voice time ran out and no clip was packed. S-503 and S-504 are rewritten to save every 6 clips and to run again safely.
- **Found in his Sheet:** the Rift Seal and Rift Scan lose the first and last words of a sentence. **S-510** is prewritten and tested. It also goes ahead of passage cards, which use the same reader.
- **Mic after S-488:** 4 right words refused of 485 spoken (39 of 826 before).
- **Voice from Claude's side:** Google still refuses the saved Gemini key, so Claude cannot record clips.
- **Tools:** `tools/studio-tests/s510/`. The old Scan browser test `s219_221.py` stopped working at S-261; use `s510_scan_play.py`.
- Not tested: a real mic, a student, a Chromebook, audio by ear.

**Start here next (Sonnet):** when S-510 and S-503 are synced, check that the Studio equals studio-code/S-510 and which clips are in. When S-504 is synced too, W8-L4 stage 4 as the entry below says. If Batch B is synced, stage 6 is Opus.

---

## Dec 27, 2026 (twelfth session, Opus): Blackout Hollow stage 2, the passage cards, the Nova Bomb and three batches; S-496 and S-497 pass

Studio 0f2983e, read only. [Test 227](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [brief section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md).

- **Pass:** S-496 (words) and S-497 (23 voice clips). S-498 and S-499 are not run. The three W8-L4 pictures are synced and match the art list.
- **Written and tested:** S-500 (word parts), S-501 (passage cards), S-502 (words, orders, passages), S-505 (tower, creatures), S-506 (map, waves, health), S-507 (scout reports), S-509 (Hard 0.54, on hold). Not prewritten: S-503 and S-504 (87 word clips, 8 passages, 4 card lines) and S-508 (looks).
- **Decided (Claude):** the six points under "Decided while building" in Test 227, also in [DESIGN](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 41. Passage ids are w8h01 to w8h08. Passage clips live in the ui pack (`passage.w8h01.v1`), because words2 is nearly full.
- **99 new clips, 9 more than the brief said at most:** it had not counted new tap choices, bases and the card lines.
- **Mic:** the robot voice test ran on the new words and passages (`tools/robot-voice-test/w8l4/`). Natural voices came from piper; flite and pico came from apt.
- **Tools:** `tools/studio-tests/w8l4/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w8l4/README.md)). `words_all.sh` and `world_all.sh` run the browser parts side by side in one to two minutes.
- Not tested: audio by ear, a real mic, a Chromebook, a student.

**Start here next (Sonnet, when Batch A is synced):** W8-L4 stage 4: check the clips and rebuild the listening page (it must play the eight passages from the ui pack), the mic test page and the learning card page (Read it again and the three read lines are new; set NEED). If S-498 and S-499 are synced, check them too. If Batch B is synced, stage 6 is Opus; the looks test for S-508 has to be written.

---

## Dec 27, 2026 (eleventh session, Opus): W8-L4 stage 1b, the traced map; the World 5 cutscenes

Studio d9b1085, read only. [Test 226](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Map:** follows the sketch, no redo. Traced from its own colors (`tools/placement/w8l4/`). Coverage 0.99, 849 spots. The painted slope is wider than the sketch, so the rim sees less road and is still safe from moths.
- **Health on the painting:** Easy 0.30, Normal 0.40, Hard 0.56 (draft 0.58, headroom 1.44), Expert 0.58 (draft 0.60, plan A 38 of 40). Waves unchanged: lighter Waves 2 and 3 looked better on 8 rolls and were no better on 40.
- **Nova Bomb keeps its numbers.** Expert needs it (0 of 40 without). Trimming it 15% or 25% only lowers the best plan.
- **Watch:** the robot wins Hard only 2.5% and the Intel cards plan loses it; headroom and the planned 80% reader (120 of 120) say 0.56 is fair. His Hard play decides; 0.54 is next. Rule 3 passes for eight towers (at Hard 0.42, control 32%). The ground-hold check passes.
- **World 5 cutscenes (Mr. Scott, Dec 27):** "same style as the other worlds, I will provide the boss win scene later". 23 beats written and tested (`studio-code/S-496/`; the source and build tool now write there, S-228 is history). Prompts S-496 (words), S-497 (voice), S-498 and S-499 (ten pictures) in the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). The Dec 18 Titan Forge video stays until his new one comes.
- **Not done:** the wall search on the painting; Nova Shell; a browser look at the new map (stage 2). Worlds 6 to 8 still have caption-only stand-in scenes.
- **Next:** stage 2 of W8-L4 (Opus): the passage card, the Nova Bomb, three batches.

## Dec 27, 2026 (tenth session, later): W8-L4 is renamed Blackout Hollow; the Rift Leech is the Gloom Moth

- **Mr. Scott's answers to the five questions:** yes to all. One change: no leeches ("gross"). Of four choices he picked Blackout Hollow, with the Gloom Moth.
- **Renamed:** the [Blackout Hollow brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md), the [cards](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-ORDERS.md) (about 25 orders, 3 passages, 3 scout reports, the Intel card; "a moth swarm"), the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md) (new creature request, new map file name), the word plan, DESIGN section 41, AI-STUDIO.md decisions. Checkers: 0 flags.
- **Not renamed:** the Lab tools and results (`riftleech`), and the entry below. No number changed and nothing was run again in the Lab.
- **Next:** he paints the map (W8-L4-A). Then stage 1b (Sonnet).

## Dec 27, 2026 (tenth session): the W8-L4 brief, Leech Hollow; S-495 passes

Studio 9f75816, read only. [Leech Hollow brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md), [Test 225](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Two helper sessions ran the Lab and wrote the reading text; Claude set the map idea and the reading design.

- **S-495 passes** (files only): just the `syl:bal` clip changed.
- **Map idea:** a sunken hollow. One road in an S on the floor; a ring of slope that takes no tower; the rim outside. Coverage 1.02, road 2,130 px ([sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-sketch.png)).
- **Rift Leech:** data only, the Hornet Drone's `jam` rule at reach 4.5, every 4 seconds, 2 seconds. At those numbers a floor-only plan and a rim-only plan tie on Normal (23 of 40 each). **Prism Drake:** data only. **Nova Bomb:** plan numbers kept; it needs its own code and drawing.
- **Draft health:** Easy 0.30, Normal 0.40, Hard 0.58, Expert 0.60 with 10% more creatures. Expert: plans A, E, C win 38, 37, 17 of 40.
- **Reading (Claude's call, [DESIGN](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) section 41):** passage cards, three sentences read three times, in place of sentence cards. Four locks, each a Latin pair with a Greek pair; 10 returning and 6 new words a lock. 8 passages, 24 tap questions, 48 orders, 6 scout reports, one rule card ([cards](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-ORDERS.md)); all checkers 0 flags. About 88 to 90 new clips.
- **Watch at stage 1b:** Expert without the Nova wins 17 of 40; Hard needs a Chrono (the leech card now says to slow the pack); the Intel cards plan wins Normal 5 of 8 and loses in Wave 2; Rule 3 and the Test Plans ran at Hard 0.52, before Hard moved to 0.58.
- **Not tested:** nothing was built or played; no audio, mic or Chromebook; every number is on the sketch; the passage card exists nowhere yet.
- **Lab tools:** `tools/power-plan/step9w8l4/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w8l4/README.md)).
- **Next:** Mr. Scott answers the five questions and paints the map (art list W8-L4-A). Then stage 1b (Sonnet).

---

## Dec 27, 2026 (ninth session): S-491 to S-494 pass; Hydra Pools (W8-L3) is closed

Studio 331c3d0, read only. [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Pass:** S-491, S-492 and S-493 are the prewritten code exactly. S-494: five of six clips are new and right.
- **Open, rank 3:** syl:bal was not recorded (8 tries). **S-495** makes it from bag and pal with one command. He then accepted "bal" as it is (it sounds a little like "bow"); do not raise it again.
- **Expert 0.56 is locked:** Mr. Scott won it with 10 on the Anchor, "tough but it is still beatable" ([his board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-winning-plan-expert.jpg)).
- **Golden sets saved:** `golden_331c3d0_w8l3` and `golden_331c3d0_w8l2` (Null Field had none), both with smart plans.
- **Pages rebuilt:** mic test page and listening page. S-491 to S-494 moved to the prompt archive.
- **Decided (Claude):** when the voice can not say a word part in 8 tries, build it from two clips, joined inside the vowel where their pitch meets, and score it with the speech checker (own word 90 or better).
- Not tested: audio by ear, a real mic, a Chromebook, a student.

**Start here next (Opus):** the W8-L4 brief. Read the two W8-L4 notes on the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md) first (no Net Boat without deep water; "method" is never split meth | od). If S-495 is synced, only check that no other clip changed.

---

## Dec 27, 2026 (eighth session): Hydra Pools stage 6 passes (W8-L3); one fix prompt, S-491

Studio a655d2b, read only. [Test 221](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Pass:** S-483 to S-486, S-489 (four clips) and S-490 (the Net Boat). Health and waves unchanged. No rank 1 or 2 problem.
- **Written and tested: S-491** (prewritten, 5 blocks in 5 files). A fallen hydra's three small beasts covered each other and read as one; they now walk one behind the other. The Hydra card says to slow them. White gaps in the hydra's picture are cut out.
- **The Hard doubt is answered.** The Intel cards plan has no slow tower. With a Frost Totem and a Stone Golem an ordinary plan wins 33 of 40. Hard stays 0.56; S-487 stays on hold for his play.
- **The Net Boat** helps weaker plans (Normal 28 to 40 of 40) and strong plans do not need it.
- **Decided (Claude):** when a level needs slowing, one creature card must say so.
- **Then his play notes** ([Test 222](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): S-492 written and tested. autonomy with a light first sound passes on the mic; a slow sentence clip can not play over a later word; a battle order waits for the word on screen. 
- **Then his listening list and play** ([Test 223](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): Hard 0.56 locked, S-487 cancelled. S-493 (no read back, prewritten and tested) and S-494 (six clips recorded again) written. The learning card page opens on only the cards in NEED (`build.py`); always set NEED to the new or re-recorded cards. He marked the five mark lines OK; the filler example word is gone from the phrase and sentence cards on that page.
- Not tested: audio by ear, a real mic, a Chromebook, a student.

**Start here next (Sonnet):** after S-491 to S-494 are synced and he has played: check S-491, take his listening list and play report, save the golden plans, close the level. Then Opus for the W8-L4 brief.

---

## Dec 27, 2026 (seventh session): the Net Boat comes back in Hydra Pools (S-490)

Studio 174e909, read only. [Test 220](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Asked by Mr. Scott:** what happened to the Net Boat, and were other towers dropped? Only the boat was. World 5 left it off and later levels copied that list.
- **Written and tested: S-490** (prewritten, 3 blocks in 2 files). The pool is deep water, the boat joins this level only, and two lines of text change. Health unchanged.
- **S-NET** is the same change as one pasted prompt, given to him in chat before this was pushed. If the Studio has "S-NET" in `level1.ts`, S-490 is done; only the tag in two comments differs.
- Synced and not yet tested: the World batch (S-483 to S-486) and S-489.

**Start here next (Opus):** W8-L3 stage 6 with the boat in, and the S-489 clip checks.

---

## Dec 27, 2026 (sixth session): S-488 and the Hydra Pools Words batch pass; three sound pages rebuilt (W8-L3 stage 4)

Studio 337aab9, read only. [Test 219](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **Pass:** S-488, S-478 to S-482, the three pictures. Code identical; 144 of 148 clips in, none older changed.
- **Written: S-489** for the four missing clips (imflotch, transclug, syl:bal, syl:ance). Three are cut from older clips with exact commands, tested on a copy.
- **Decided (Claude):** a z sound at the end of trans- is fine in a recorded clip (transclug). Both are standard.
- **New check:** the new clips went to the game's own speech checker (`/check` for words, `/passage` for sentences; about 280 clips, about $0.20). It is a much better listener than pocketsphinx. Tools: `tools/studio-tests/clip_hear.py`.
- **Pages:** the listening page can show a clip's marks (`shown` in an extras file). The learning card page has the mark lines. Listening page order: the w8l2 README order, then x000000000000, its a, its b. After listening, rebuild with CHANGED_SINCE set to the merged 337aab9 manifests.
- **Scripts:** `w8l3_words_play.py` keeps crystals low and waits for the recorded sentence; `s488_e2e.py` takes SIZES, so sizes can run side by side.
- Not tested: audio by ear, a real mic, a Chromebook, map edges, balance.

**Start here next (Opus):** after the World batch (S-483 to S-486) is synced, W8-L3 stage 6. Look hard at Hard and the Intel cards plan. Take his listening list too.

---

## Dec 27, 2026 (fifth session): Mr. Scott's Sheet data; the blend rule on the mic (S-488)

Studio 7ba812d, read only. [Test 218](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

- **His data:** three Sheet tabs and a mic test list. Only the Dec 26 night sitting counts (he missed on purpose before it). The mic refused 39 of 826 right words; bl words lead.
- **Cause found:** the blend rule refuses a short first sound when the checker's first guess for it is another sound. He had to stress the b of blast and blend.
- **Written and tested: S-488** (prewritten, `speech.ts`, 4 blocks). Such a reading passes and opens one Sound check. 7 of 7 rule tests on 15,246 saved replies; browser 60 of 60. The limits (40, 84, 85) were set before the replay.
- **Decided (Claude):** a natural reading is never refused for a short first sound alone; the Sound check is the check ([DESIGN](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md), "The blend rule and a short first sound").
- **Mr. Scott said (Dec 27):** his own data, under a code, may go in the repo. The Sheet files were still left out; his marked mic tries are in `tools/studio-tests/mic-fixtures/2026-12-27b.json` (one unmarked try that held other people's words was dropped).
- **Open:** whum (refused 4 in 5), the scan-mine passage, the minutes clock, battle noise. All on the checklist.
- **For the next test of older words on the mic:** after S-488 is built, blend words differ from 7ba812d by design.
- Robot voices: 318 clips, about $0.18. Tools: `tools/studio-tests/w1w5-mic/s488_patch.py`, `s488_e2e.py`; `tools/robot-voice-test/2026-12-27-sheet-misses/`.
- Not tested: a student voice, a Chromebook, audio by ear, battle noise.

**Start here next (Sonnet):** W8-L3 stage 4 as planned. If S-488 is synced, also run its "Claude tests after" list and rebuild the mic test page.

---

## Dec 27, 2026 (fourth session, Opus): Hydra Pools stage 2, the code and three prompt batches

Studio 7ba812d, read only. [Test 217](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [brief section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md).

- **Written and tested:** S-478 (word parts, lock names), S-479 (sentence cards), S-480 (words, orders, sentences), S-483 (tower and creatures), S-484 (map, waves, health), S-485 (scout reports), S-487 (Hard 0.52, on hold). Prompts only: S-481 and S-482 (148 clips, 5 mark lines), S-486 (looks).
- **Batch C** holds one prompt on hold. The rest of it can only be written after his listening list and the stage 6 test.
- **Decided (Claude):** locks by lockGroups with their own names; question sentences are yes or no questions; no "read" in a sentence; the comma card shows two lines; method | ology; the hydra's small ones side by side ([DESIGN section 40](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)).
- **Word check:** "meth" is blocked. The W8-L4 draft pool splits "method" as meth | od: fix it in that brief.
- **Robot voices:** 1,272 word readings and 160 sentence readings, about $0.80.
- **S-483 needs the three pictures.** The code stands in three older ones, and the prompt stops if one is missing.
- Tools: `tools/studio-tests/w8l3/` and `tools/robot-voice-test/w8l3/`, each with a README. Four older news lines moved from STATUS to its archive.
- Not tested: audio by ear, a real mic, a Chromebook, the new pictures.

**Start here next (Sonnet):** W8-L3 stage 4, after Mr. Scott syncs S-482: test the Words batch with CLIPS=1 and rebuild the three sound pages.

---

## Dec 27, 2026 (third session, later): Hydra Pools stage 1b, the traced map

- Mr. Scott answered the brief's five questions (yes to all) and synced the painted map (Studio 7ba812d). It follows the sketch; no redo.
- A helper traced the road and tower ground and reran the Lab on the painting. Claude checked the picture and the raw results and made the calls: Easy 0.28, Normal 0.42, Hard 0.56, Expert 0.56; waves unchanged. Written up in the [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md) and [Test 216](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).
- Open doubt: the Intel cards plan loses Hard. Stage 6 and his play look again.
- Three playtest notes from his play as a student are parked on the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md) until the build is complete (speedometer voice, the cogs line before the scans, Sound Rule card timing).
- Next: stage 2 (Sonnet): the code and the three batches.

## Dec 27, 2026 (third session): S-476 and S-477 pass; the Hydra Pools brief (W8-L3 stage 1)

[Test 215](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Studio 7abc826, read only.

- **S-476 and S-477:** both equal studio-code; `word_gate.mts` passes both rules; chain contrast 2.4 to 2.6. Moved to the prompt archive.
- **[Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md):** two helper sessions (Lab runs; card text). Map "the hook", a road round a pool, coverage 0.96. Starfall Array, Rift Hydra and Shade Lord at their planned numbers. Draft health 0.32 / 0.42 / 0.52 / 0.54.
- **Reading (DESIGN.md 40):** no new part; four mixed locks; 32 returning and 32 new words; sentence cards with marks, taught and never scored. Pool `tools/word_plan/w8l3_mkpool.py`, text [docs/W8-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-ORDERS.md), both 0 flags.
- **Claude's calls against the helpers:** Easy 0.32 (band says 0.36; the careless plan decides), Hard 0.52 (the lowest the headroom rule allows), "the star tower" in place of "the star dish" (the Radar Tower is a dish).
- **Weak spots for stage 1b:** Hard (robot 13% to 24%, Intel cards plan loses), Rule 3 on a weak control and run at 0.54.
- **Tool notes:** `EXCLUDE` in `planopt.mts` does not strip a tower from the start plan. Quote `solo.mts` numbers only with `ANCHOR` set.
- Not tested: anything in a browser for this level, audio, a real mic, a Chromebook.

**Start here next (Opus):** after his answers and the synced map, W8-L3 stage 1b.

---

## Dec 27, 2026 (Opus, second session, later): Null Field closed; long words in the preview (S-477)

[Test 214](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Studio 770787c (S-473 in, S-476 not).

- **Mr. Scott:** no wrong sounds; his son won Expert with 19 on the Anchor. Expert 0.56 locked. Null Field closed.
- **"photoelectric", nine tries, "worker 400":** the preview's `server.ts` still had the 12 letter limit Test 194 raised in the live checker. S-477 raises it to 20.
- **New check, run it after every Words batch:** `tools/studio-tests/word_gate.mts` (every game word against both limits).

**Start here next (Opus):** check S-476 and S-477, then write the W8-L3 brief.

---

## Dec 27, 2026 (Opus, second session): Null Field stage 6 passes; Build C written

[Test 213](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Studio 2cacff6, everything through S-472, S-474 and S-475.

- **Pass:** all six prompts. The World code equals studio-code, older levels did not move, balance is the stage 1b balance. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Found:** the Photon Spire's pale gold light is nearly the color of the road (contrast 1.5). S-476 gives it a dark edge (2.4 to 2.6). Prewritten and tested with S-473 on.
- **Listening page rebuilt** with CHANGED_SINCE a6ea232: Changed only shows the seven clips. The mic test page and learning card page did not need it (no word, card or speech change).
- **A mistake caught:** a trial copy of the Studio made without its git clone has no pictures, and a contrast measured there is measured on a green stand-in. Make trial copies with `git clone`.
- **Robot on this level is noisy:** use eight seeds for Normal too (four gave 74.5, eight 66.8).
- Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Sonnet):** after he has listened, run S-473 and S-476, synced and played Normal and Expert: check Build C, take in his notes, close Null Field. Then the W8-L3 brief (Opus).

---

## Dec 27, 2026 (Opus): his Null Field listening and mic sample; the learning card page fixed

[Test 212](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Studio a6ea232, nothing new synced.

- **Mr. Scott:** only "biovump" is wrong; the cards are good; the blend sounds stay as they are (decided). His mic sample: 12 of 14 right readings accepted, 5 of 5 wrong ones caught.
- **Written:** S-475 (biovump again), to run with S-474 under one sync.
- **Fixed:** `tools/rule-card-check/page.html`: marking all the sounds on a card marks the card.

**Start here next (Sonnet):** W8-L2 stage 6, after S-474, S-475 and S-469 to S-472 are synced.

---

## Dec 26, 2026 (fifth session, Opus): Null Field Words batch passes; three sound pages rebuilt (W8-L2 stages 3 and 4)

Studio a6ea232, read only. [Test 211](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-465 to S-468, the same as the prewritten code. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). 174 of 180 clips and all 8 rule lines are in.
- **Written:** S-474 for the six missing clips: four parts cut from grub, kid, third and lub, two made-up words recorded again with an easier check. The cuts pass check:audio on a scratch copy.
- **Pages rebuilt:** listening, mic test, learning cards. `dump_rules.mts` now places the four Greek second cards.
- **Tools:** `tools/studio-tests/w8l2/cardwords.mts`, `tools/mic-test/check_cases_w8l2.mts`. Extras order for `word-sound-check/build.py` is in `tools/studio-tests/w8l2/README.md`.
- Gemini still refuses Claude's sessions (the saved key is blocked for that service), so nothing could transcribe the clips; the offline listener judged the phrases.
- Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Sonnet):** after S-474, his listening list and S-469 to S-472, W8-L2 stage 6 (check S-474 first).

---

## Dec 26, 2026 (fourth session, Opus): Null Field stage 2, the code and nine prompts

Studio 9656c90, read only. [Test 210](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [brief section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md).

- **Written and tested:** S-465 (Greek word parts), S-466 (words, orders, phrases), S-469 (tower and creatures), S-470 (map, waves, health), S-471 (scout reports), S-473 (Start fresh button). Prompts only: S-467 and S-468 (180 clips, 8 rule lines), S-472 (looks).
- **Checker:** a `ch_k` key in `tools/phonics.py`; technology and biochemist joined the pool.
- **Decided (Claude):** the mic rule for Greek words; the second card order; report placement on Waves 2, 4 and 6; a road trap on the crossing belongs to the second pass; one "No effect" mark for a pack ([DESIGN section 39](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)).
- **Corrected:** Photon Arc's jump is 3.4 (the brief said 4.5; every Lab run used 3.4).
- **Rift Scan:** the World 8 group and the fourth story are written ([RIFT-SCAN](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). No prompt yet: groups 13 to 15 and the unpracticed words come first.
- **Robot voices:** 2,744 word readings and 128 phrase readings, about $1.60.
- Tools: `tools/studio-tests/w8l2/` and `tools/robot-voice-test/w8l2/`, each with a README.
- **Not done:** golden plans for Worlds 4 to 7 (robot v3.3). Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Sonnet):** W8-L2 stage 4, after Mr. Scott syncs S-468.

---

## Dec 26, 2026 (third session, Opus): Null Field stage 1b, the traced map and Hard

Studio 19af795, read only (art only; lint and build pass). [Test 209](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [brief section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md).

- **Mr. Scott:** painted and synced the Null Field map. It follows the sketch; no redo.
- **Traced:** 1,617 tower spots ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-traced.jpg)); tools in `tools/placement/w8l2/`. Coverage 1.15, a little over the band, answered with health.
- **Decided (Claude):** health 0.16 / 0.40 / 0.52 / 0.56. One Shadow Twin fewer in Waves 3, 5 and 7. Hard is set by the headroom check (1.56) and the robot's 27% is accepted. The headroom rule now says to improve the plan on the real map first ([LEVEL-WORKFLOW](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md)).
- **Settled from the brief:** Intel cards win Hard 4 of 8 (0 of 8 on the sketch); Rule 3 passes for every tower on good seeds; the ground-hold check passes.
- **Open for stage 2:** a road trap at the crossing, the road drawn at the crossing, the Easy wave list, the aim of the Arc Lance, Drone Bay and Shock Trap at a Null Swarm, `spot_check.py` and `engine_grid.py`.
- **Not done:** golden plans for Worlds 4 to 7 (robot v3.3). Not tested: a browser, audio, a real mic, a Chromebook.
- Lab scratch: `patch_scratch.sh`, then `ground.py`, then `source env.sh` in `tools/power-plan/step9w8l2/`.

**Start here next (Sonnet):** W8-L2 stage 2.

---

## Dec 26, 2026 (second session, Opus then Fable): mic and sound fixes, Rift Edge closed, the Null Field brief

Studio 7c82bbf, then e6c1ffb, read only. [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [Test 208](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Written and tested:** S-463 (phrase reads: first word kept, the Forge's mic shared, quiet judged by the reader's voice, the 10 second alarm) and S-464 (a failed clip download tried again, a backup voice, scout report clips fetched early). Code in `studio-code/S-463` and `S-464`; tools in `tools/studio-tests/s463_464/`.
- **Found:** "phrase: no-mic" was the 10 second mic alarm firing when the checker answered late after a finished read. Test 206 had this wrong.
- **The speech checker can be reached from the cloud session** with curl and with node fetch (Origin header set). 192 robot readings, about 11 cents. flite and espeak-ng install with apt after `apt-get update`.
- **Mr. Scott:** ran S-462 to S-464, synced, listen test passes. Claude's test of the sync passes.
- **Closed:** Rift Edge (stage 9). Golden set `golden_7c82bbf_w8l1.json`, the first with robot v3.3.
- **Written:** the [Null Field brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md), [W8-L2 orders](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-ORDERS.md), the pool (`tools/word_plan/w8l2_mkpool.py`), DESIGN section 39, the art list's Level 2. Two helper sessions did the Lab runs and the reading text.
- **Decided (Claude):** the four Greek locks; ph on a card; ch says k if the checker key is small work at stage 2; the strong beat card; a backup voice after three failed downloads; draft Hard 0.46 by the headroom rule; the Gamma Ray's glow at half on Null Field (draft).
- **Open for stage 1b:** Hard under the robot band (24%); the Intel cards plan loses Hard to Shadow Twins; 27 Rule 3 rows ran on a weak seed; the Arc Lance, Drone Bay and Shock Trap waste shots on the Null Swarm.
- **Not done:** golden plans for Worlds 4 to 7 (v3.3); the Rift Scan's World 8 group; Test 206 problems 6 and 12. Not tested: audio by ear, a real mic, a Chromebook; the brief's numbers are on a sketch.
- Lab scratch for the brief: `/home/claude/w8l2/scratch` (gone when the session ends; `tools/power-plan/step9w8l2/patch_scratch.sh` rebuilds it).

**Start here next (Opus):** Mr. Scott's answers to the six questions, then stage 1b when the map is synced.

---

## Dec 26, 2026 (Opus): Mr. Scott's Hard win; Hard has drifted easy, Expert has not; the Lab's Mega Forge pay

Studio 0aa880a, read only. [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Lab work only; nothing played in a browser.

- **Mr. Scott:** won Rift Edge on Hard with a full Anchor; "the levels are beginning to drift back towards too easy again, or at least this one was."
- **Pass:** S-458 (one new clip, none moved). Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Found:** Hard gives a good build more room each world (headroom 1.5 in World 5, 1.8 in World 7). The robot's share hid it. Expert is steady.
- **Found:** the Lab scaled the Mega Forge bonus by the world (231 in World 8); the game pays 115. The Lab's Expert was too kind in Worlds 7 and 8.
- **Found, no change:** words read during a wave all pay; the Lab reads none then. It matters for the Playtest button, hardly for a student on the mic (waves last 20 to 30 seconds).
- **Decided (Claude):** Rift Edge Hard 0.40 (S-459). The Lab is changed to match the game, and the game's pay stays (S-460, code in `studio-code/S-460`). No Expert number moves until he plays. Hard gets a headroom check from W8-L2 on ([LEVEL-WORKFLOW](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md)).
- **Asked Mr. Scott:** whether he presses Playtest during waves; whether to raise Hard on eight closed levels in Worlds 6 and 7.
- **Later (Mr. Scott):** won Expert with the Anchor at 2 of 20, tough and about right: Expert 0.38 locked. He may have read during the wave on the Hard win. He asked for the dial numbers to try first (Hard, Creature health 111%) and for the Loadout in groups (S-461, group list in `studio-code/S-461`, test in `tools/studio-tests/s461/`).
- **Latest (Mr. Scott):** Hard at 111% on the dials, no reading during waves: won with the Anchor at 1 of 20, "perfect". Hard 0.40 locked. Claude's advice on the eight older levels changed to leave them alone for now.
- **Asked for (Mr. Scott):** a button on the Builder screen to clear the game's saved data, for a full play-through as a student with a code after the last level; it goes in with the W8-L2 batch. He reported Edge sound trouble (music stops, weapon sounds wrong); open, not tested. He was told how to stand in for a Normal reader with the Playtest buttons (three 1st try, one 2 misses).
- **Later still ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), Studio 7c82bbf):** S-459 to S-461 synced and pass; moved to the prompt archive. His Normal play on the published site: one phrase read ended "no-mic" (the mic did not open in 10 seconds), the first tap on "Jets" was silent, Hear is slow (75 words a minute, word by word), and the question screen has no hear hint. Not reproduced: the first two (Claude suspects a wireless headset). Written: S-462. Asked him: headset, and recorded Hear clips for 93 reports. Golden plans for robot v3.3 are still to save.
- **Decided (Mr. Scott):** the scout report's Hear button stays word by word; no recorded clips.
- **Found late ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problems 5 to 7):** his phrase reads go amber on the first word of the phrase every time (three phrases). Likely cause in `sealReading.ts`: the 0.5 second room noise step after the mic opens discards what is said in it. Not proven; the speech checker cannot be reached from here. Headset is wired. Slow internet ruled out by the code. "invent" on the word mic is open.
- **Reproduced ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 8):** a failed clip download drops the word in silence, with no retry. One in four failing: Hear plays 31 of 38 words. Explains his dropped "faster" and "last" and the silent "Jets". Fix is for the next session.
- **Seen again ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 9):** "phrase: no-mic" on a first press, wired mic; the next press passed with the first word clean after he waited for the prompt.
- **Confirmed by hand ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 5):** waiting for the prompt gives clean first words; speaking at the press gives "a (skipped)". New, rank 3 (problem 10): TV noise keeps a phrase read from sending itself.
- **Played (Mr. Scott, [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)):** Rift Edge Normal, a win, Anchor 20 of 20, 81% first try on the mic. Normal stays 0.30 (Claude). Stage 8 is done. Open question: when he heard "Final wave".
- **Decided (Claude):** the eight Loadout groups and their members; the Gamma Ray sits under Acid because its glow does not count as light in the game's rules.
- **Tools:** `tools/difficulty/headroom/` (README), `tools/studio-tests/s460/`, `tools/power-plan/step9w8l1/` (`planopt_types.mts`, `plan_cr.mts`, `smart/six_towers_*.json`, `results/hard040/`).
- **Scratch-only edits to `src/balance/sim.ts` used here:** `getWordsPerWave` adds `max(0, floor(lastWaveDur / SECW) - base)` words when env SECW is set; `pay += FORGE_CONFIG.mega / payMult` when env FLATMEGA is set (the same result as S-460).
- Not tested: a browser, audio by ear, a real mic, a Chromebook. His exact buy order is not known.

**Start here next (Opus):** after S-459 and S-460 are synced, test both, save golden plans for Worlds 4 to 8, test S-461, close Rift Edge, then the W8-L2 brief.

---

## Dec 25, 2026 (thirty-seventh part, Opus): Rift Edge stage 7 passes; one sound tile left (S-458)

Studio 0fd7bfc, read only. [Test 204](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- The sync reached GitHub a minute after the first look, so the first check showed the old commit.
- **Pass:** S-457, the same as the prewritten code. S-456 for dispute, insult, tents and transblap. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Left out by AI Studio:** syl:ma. S-458 cuts it from the "mub" clip.
- **Decided (Claude):** the missing tile does not hold up stage 8. It is one tile in one word.
- `s452_454.test.mts` needs BASE=833e47f (after the Words batch), not the build before S-447.
- Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Opus):** close Rift Edge after Mr. Scott's play (stage 9), check S-458 if it is synced, then the W8-L2 brief.

---

## Dec 25, 2026 (thirty-sixth part, Opus): Rift Edge stage 6 passes; Build C is one prompt; S-455 and S-456 not synced

Studio 25f4324, read only. [Test 202](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-452, S-453, S-454, the same as the prewritten code. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). No health change.
- **Not there:** S-455 (looks) and S-456 (clips) are not on GitHub or the live site.
- **Listening list:** only "dispute" is wrong. That is the old clip; S-456 already fixes it.
- **Build C (S-457, Claude):** the Rift label moves off the first road, and Worlds 6, 7 and 8 get their own edge color. Code in `studio-code/S-457`.
- **Tools:** `w8l1/s457_patch.py`, `w8l1/s457_look.py`; `w8l1_words_play.py` keeps the scout report closed in its tap part.
- Not tested: S-455, S-456, audio by ear, a real mic, a Chromebook.

- **Later the same session:** S-455 synced (Studio 788dbb5) and passes, [Test 203](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Mr. Scott has not run S-456 or S-457 yet. S-457 fits on top of S-455.

**Start here next (Sonnet):** after S-456 and S-457 are synced, stage 7: check the two, then hand Mr. Scott stage 8 (play Normal and Expert, 10 words and 5 phrases on the mic).

---

## Dec 25, 2026 (thirty-fifth part, Opus): Rift Edge Words batch passes; three sound pages rebuilt (W8-L1 stages 3 and 4)

Studio 833e47f, read only. [Test 201](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-447, S-448, S-449, the same as the prewritten code. S-450 and S-451 are in with 167 of 171 clips and all 7 rule lines. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Found:** the "dispute" clip is six seconds of the voice saying it cannot fulfill the request. S-456 records it again, with the four clips left out.
- **Decided (Claude):** insult may be loud on either part, tents may sound like "tense", transblap may have a z, and the tile "ma" is "muh". New clips get a length check (BUILD.md line in S-456).
- **Pages rebuilt:** listening, mic test, learning cards. `dump_rules.mts` now places the im- for not, n to m and phrase lines.
- **Tools:** `tools/studio-tests/clip_scan.py`, `tools/studio-tests/w8l1/cardwords.mts`, `tools/mic-test/check_cases_w8l1.mts`.
- Not tested: audio by ear, a real mic, a Chromebook. The offline listener is weak on single words.

**Start here next (Opus):** after S-456 and S-452 to S-455, the stage 6 test, then Build C with his listening list.

---

## Dec 25, 2026 (thirty-fourth part, Opus): Rift Edge stage 2, the code and nine prompts

Studio 02faa1d, read only (the three Rift Edge sprites are in; all three match the art list and have no white gaps).

- **S-447 to S-455 are written** ([docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)); code in `studio-code/S-447` to `S-449` and `S-452` to `S-454`. Results: [brief, section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md).
- **New in the game:** Latin prefix tiles and mic rule, phrase cards, World 8, the Photon Cannon, the Rift Wraith, the Void Hulk.
- **Decided (Claude, DESIGN section 38):** six rule cards that match the locks; the base read with no prefix opens the Sound check and a wrong prefix is a miss; little words in a phrase miss only when left out; no phrase with two words left before a wave.
- **Balance:** health stays 0.12 / 0.30 / 0.36 / 0.38 on the built level. One Test Plans alarm (Photon Cannon on Hard) is answered by smart plan C, which wins without it.
- **Mic:** robot voices only, 2,696 readings, about $1.50. Older words unchanged on 12,483 saved readings.
- The saved Gemini key is refused by Google in Claude's sessions, so free computer voices were used in its place.
- Tools: `tools/studio-tests/w8l1/`, `tools/robot-voice-test/w8l1/`, `tools/studio-tests/w8l1_list.py` (READMEs there).
- Not tested: audio, a real mic, a Chromebook.

**Start here next (Sonnet):** after Mr. Scott's Words batch, stage 4: check the clips and rebuild the listening, mic test and learning card pages.

---

## Dec 25, 2026 (thirty-third part, Opus): Rift Edge map traced (stage 1b)

Studio e877b5f, read only (one new picture; lint and build pass).

- **The painting follows the sketch; no redo.** Traced: two roads, 1,394 tower spots, coverage 1.06. [Brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md); [picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-map-traced.jpg); tools in `tools/placement/w8l1/`.
- **Health on the real map (Claude):** Easy 0.12, Normal 0.30, Hard 0.36, Expert 0.38. The painted map is a little kinder than the sketch, so Normal, Hard and Expert went up. The waves stay as drafted.
- Plans A and E were improved on the real map. Expert, 40 rolls: A 39, C 36, E 38.
- Rule 3 passes for every tower (Ion Beam 9.8 under on eight seeds). The ground-hold check passes.
- **Worth knowing:** the Intel cards plan wins Hard only 2 of 8 at 0.36 (6 of 8 on the sketch at 0.32). Easy 8 of 8 and Normal 7 of 8.
- Not tested: nothing was played in a browser (the picture is not in a level yet); the tower ground was checked by eye.

**Start here next (Sonnet):** Rift Edge stage 2 on the traced map.

---

## Dec 25, 2026 (thirty-second part, Opus): Keeper Throne closed; World 8 gate and the Rift Edge brief

Studio 41341d5, read only, unchanged since Test 199.

- **W7-L5 is closed** ([Test 200](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): Mr. Scott played Normal and Expert and read 10 words on the mic, no problems. World 7 is complete.
- **World 8 gate open:** the Power Plan numbers stay locked, the W8-L1 pool is rewritten and checked, [docs/ART-LIST-W8.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md) exists.
- **W8-L1 stage 1:** [docs/BRIEF-W8-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md), [docs/W8-L1-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-ORDERS.md), [the map sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-map-sketch.png), DESIGN section 38. Tools in `tools/power-plan/step9w8l1/`.
- **Decided (Claude):** four locks of two prefixes; made-up share 0.15, tap only, for World 8; phrase cards for about 1 Forge card in 4; inference scout questions; "the light cannon" on the cards.
- **Balance on the sketch:** 0.12 / 0.28 / 0.32 / 0.36. Expert can be won with no Photon Cannon and with no Ion Beam. Rule 3 and the ground-hold check pass.
- Not tested: nothing was built or played; phrase cards are new code and new to students; the Ion Beam row of Rule 3 is noisy.

- **Mr. Scott answered all four questions yes (Dec 25):** the map, phrase cards at about 1 in 4, "the light cannon", both looks.

**Start here next (Opus):** stage 1b on the painted map.

---

## Dec 25, 2026 (thirty-first part, Opus): S-446 and Build C pass; mic page rebuilt

Studio 41341d5, read only. [Test 199](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- S-441 to S-446 equal the tested code. S-446 changes only wrong readings, except the one right "pin" already known.
- `mic-test.html` is rebuilt from 41341d5 and checked in a browser at two sizes. New tool: `tools/mic-test/check_page.py`.
- Build C passes at all four window sizes. No new problems and no new prompts.
- Golden set saved with the smart plans in it: `golden_41341d5_w7l5`. Save it again if his play changes the health.
- S-441 to S-446 are moved to the prompt archive.
- Not tested: -ed endings on the mic, students, accents, a Chromebook.

**Start here next (Opus):** read his Keeper Throne play notes. If nothing is wrong, close W7-L5 (stage 9), then the World 8 gate (Power Plan numbers, word plan, art list) and the W8-L1 brief.

---

## Dec 25, 2026 (thirtieth part, Opus): short e, o and u read; S-446 written

Studio c9fefcf, read only. [Test 198](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- Mr. Scott sent a second real voice reading 12 words (`tools/studio-tests/mic-fixtures/2026-12-25b.json`, scores only). The page was one build old; the saved answers were run through the newest code, so nothing is redone.
- **Decided (Claude):** a clear long e before n or m is a miss, or one Sound check when a short vowel is close behind. "Net" heard as "nut" stays as it is.
- Robot voice run: 500 answers, about 28 cents, in `tools/robot-voice-test/2026-12-25-long-e/`. Three clips at a time worked with no errors on the Standard plan.
- The parked mic list is untouched; S-446 is a separate reading rule.
- Not tested: Build C, -ed endings, students, accents.

**Start here next (Sonnet):** compare the Studio with studio-code/S-446, rebuild the mic test page, then test Build C (S-441 to S-443).

---

## Dec 25, 2026 (twenty-ninth part): AI Studio's mic ideas judged and parked

Studio c9fefcf, read only. [Test 197](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- Mr. Scott pasted AI Studio's mic suggestions. Claude checked each against the code. Verdict: [Parked Mic Fixes](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MIC-PARKED-FIXES.md).
- **Decided (Mr. Scott):** record it, change nothing. If he reports student voice trouble after the site is unblocked, remind him of that page.
- Checked again: speech.ts equals studio-code/S-444 plus S-445 applied to a5b1dcb.
- The short e, o and u file still has not arrived.

**Start here next:** the short e, o and u file when it arrives. Then test Build C (Sonnet).

---

## Dec 25, 2026 (twenty-eighth part, Opus): S-444 and S-445 pass; mic page rebuilt

Studio c9fefcf, read only. [Test 196](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- speech.ts equals the tested code. Only wrong readings change on the saved answers.
- `mic-test.html` is rebuilt from c9fefcf and checked in a browser.
- **Mr. Scott's short e, o and u file was not attached** (the upload folder was empty). Nothing about those vowels is decided.
- Build C (S-441 to S-443) is still not tested by Claude.

**Start here next:** read the short e, o and u file when it arrives (compare right and long vowel readings with `cmp.mts` and add the tries to `tools/studio-tests/mic-fixtures/`). Then test Build C (Sonnet).

---

## Dec 25, 2026 (twenty-seventh part, Opus): long vowels on the mic, S-444 and S-445

Studio a5b1dcb, read only. [Test 195](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Decided:** a clear long e in an -es ending is a Sound check (Mr. Scott: "matchees" is a different word). A clear long a before n or m is a miss. ng and nk words stay as they are.
- **Robot voice run:** 720 answers, about 40 cents in all, saved in `tools/robot-voice-test/2026-12-25-long-vowels/` (`cmp.mts` there compares two copies of speech.ts). Mr. Scott's tries are in `tools/studio-tests/mic-fixtures/2026-12-25.json`.
- S-441 to S-443 are in the Studio. Build C is still not tested by Claude.
- Not tested: short e, o, u; -ed endings; students; accents.

**Start here next:** read his short e, o and u file and compare the Studio with studio-code/S-444 and S-445. Then test Build C (Sonnet).

---

## Dec 25, 2026 (twenty-sixth part, Opus): misunderstand works on the mic; S-443 for explorer

Studio 4c4a225, read only. [Test 194](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **misunderstand:** the speech checker refused words over 12 letters. The limit is 20 now, deployed and checked live. No Studio change.
- **explorer read "explainer":** Mr. Scott said fix both. S-443 makes it a miss; 11,489 older saved answers do not change.
- **Robot voice run:** 105 answers, about 6 cents, saved in `tools/robot-voice-test/2026-12-25-long-words/`.
- **Mic test page** ([page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html)), his request: rebuilt from Studio a5b1dcb with all 36 levels (it stopped at World 7 Level 1). It has a Find a word box, opens on the newest level, and shows SOUND CHECK when the game would open one. Rebuild it with `node tools/mic-test/build.mjs <Studio>` after every sync that adds a level or changes speech.ts.
- **"I think you said" on the mic test page** (his idea): the same recording goes a second time to the worker's new `/hear`, which is not told the word. He confirms, picks a choice or types it, and the page marks the game right or wrong. The report has "I really said" and "page guessed" columns: use them to find wrong readings that pass. In 75 robot voice clips of real words the guess was exact 57 times ("explainer" 8 of 10, "misunderstand" 10 of 10). It is weak on explore against explorer: a right "explorer" came back exact only 4 times in 10, most often as "explore". A made-up word comes back as a real one ("explaner" as explainer, 5 of 5). The game never calls `/hear`, so its scoring is unchanged. Each try on the page now costs two checks, about a ninth of a cent.
- S-443 is in the Studio (a5b1dcb) and speech.ts equals the tested file. The rest of Build C is not tested yet.
- Not tested: a real mic.

**Start here next (Sonnet):** compare the Studio with studio-code/S-441, S-442 and S-443, run their "Claude tests after" lines, save the golden set, and close the level once he has played. The W8-L1 brief is an Opus session.

## Dec 25, 2026 (twenty-fifth part, Opus): Keeper Throne passes stage 6; Build C written

Studio 4c4a225, read only. [Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-437 to S-440. The code is the prewritten code; S-440 is drawing only. Older levels: 1,120 battles, 0 different. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **His listening list:** no wrong sounds, so no re-records.
- **Balance:** health stays 0.20 / 0.32 / 0.36 / 0.38. Expert plans 40, 40 and 33 of 40. Ground-hold passes. Alarms list empty.
- **Corrected:** the brief said the Intel cards plan wins on every difficulty. On the built level it wins Normal about 3 in 4 and Hard about 1 in 12. Lower health does little, so no change; his Normal play decides.
- **Build C:** [S-441 and S-442](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). White gaps in the three pictures, and the Keeper's name bar hidden behind the top bar for 12 seconds or more on a short screen.
- **Tools:** `s440_looks.py`, `s441_holes.py`, `s442_namebar.py`, `intelplan.mts`, `tp.mts`.
- Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Sonnet):** after his sync, compare the Studio with studio-code/S-441 and S-442, run their "Claude tests after" lines, save the golden set, and close the level once he has played. The W8-L1 brief is an Opus session.

## Dec 25, 2026 (twenty-fourth part, Opus): the Keeper Throne Words batch passes; listening page rebuilt (W7-L5 stages 3 and 4)

Studio 1a02511, read only. [Test 192](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-434, S-435, S-436. Code the same as the prewritten code, unit test 9 of 9, browser 75 of 75 at both sizes, 26 of 26 clips, no older clip changed. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Listening page:** rebuilt with a Keeper Throne section; Changed only shows the 26 new clips. The learning card page needed nothing.
- **Rank 4:** oldest, dent, tried and beats start late. His ear decides.
- **The three sprites are in the Studio** (a627dd6) and match the art list. Their white spots are measured in Test 192 for Build C.
- **Tools:** `tools/studio-tests/w7l5/cardwords.mts`, `tools/word-sound-check/extras/x000000000.json`.
- Not tested: audio by ear, a real mic, a Chromebook.

**Start here next (Opus):** once Mr. Scott has synced S-437 to S-440, the stage 6 test, then Build C with his listening list.

## Dec 25, 2026 (twenty-third part, Opus): W7-L5 Keeper Throne stage 2, the prewrite and the prompts

Studio 28b7d43, read only. No test report: nothing in the Studio changed.

- **Written:** [prompts S-434 to S-440](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Words batch: S-434 words, S-435 orders and Seal, S-436 26 card clips. World batch: S-437 tower and creatures, S-438 map, waves and health, S-439 scout reports, S-440 looks. Code in studio-code/S-434, S-435, S-437, S-438, S-439.
- **Build C is an outline only.** It holds what the stage 6 test finds, so it is written after that test.
- **No robot voice test:** no new words, cards or mic rules. The World 7 mic rules are kept by word, so they work here with no change.
- **Tests, all pass:** unit 8 of 8 and 8 of 8; the edit files give exactly the tested files; the built level against the Lab draft, 64 battles, 0 different; 704 saved-plan battles on older levels, 0 different; browser 46 of 46 and every word check at 1366 x 768 and 1093 x 614; map and cards also at 1366 x 650 and 1093 x 500; lint and build.
- **Robot on the built level:** Easy 96%, Normal 72%, Hard 37%. Expert (40 rolls): plans A, C, E win 40, 40, 33.
- **Fixed:** plan E had two towers on spots the game refuses, and the Lab had left both out. Moved; its wins did not change. The sniper card said no shell can stop its shot, which is false for a Rune Golem, so it now says no coat of metal or gold. The long Seal is 127 words, not 129.
- **Added:** a limit of 3 Phase Snipers in the code. The brief said the other World 7 towers have one; they do not.
- **To look at in stage 6:** on a short screen the Keeper's name bar is under the top bar while it stands on the throne steps.
- Not tested: audio by ear, a real mic, a Chromebook, the three real sprites (stand-ins used).

**Start here next (Sonnet):** once Mr. Scott has synced S-434 to S-436, test the Words batch and rebuild the listening page (stages 3 and 4).

## Dec 24, 2026 (twenty-second part, Opus): the W7-L5 Keeper Throne boss brief (stage 1)

Studio ae3b413, read only (lint and build pass). No test report: nothing in the Studio changed.

- **Written:** [docs/BRIEF-W7-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L5.md), [docs/W7-L5-ORDERS-AND-SEAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-ORDERS-AND-SEAL.md) (48 orders, 6 scout reports, card text, the Rift Seal "The Last Throne"), the sketch, [art list Level 5](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md), DESIGN.md section 37, the boss pool in `docs/word-plan.json`, `tools/battle-orders/w7l5_orders.py`, Lab tools in `tools/power-plan/step9w7l5/`.
- **Map:** sketch M of sixteen. One door behind the throne, one road, one long stretch. Coverage 0.92.
- **Boss:** the Vault Keeper, 4,400 health (plan 8,200: no plan wins). Sand Form: sand for 3 seconds at two thirds and one third health. The other way (calls two drakes) was tested and works.
- **Health (sketch):** Easy 0.20 (robot 91.5%), Normal 0.36 with its own list (61%), Hard 0.34 (45%), Expert 0.38 with 10% more (plans A, C, E win 38, 40, 34 of 40).
- **Rule 3:** passes by a hair. Without the Ion Beam 14.8 under (limit 15). It took a second creature mix, Vault Drake health 300 (plan 420) and 3 seconds of sand (6 failed).
- **Phase Sniper:** helps, never needed (plan A without it wins 39 of 40).
- **Reading:** four locks, one for each World 7 level (-ed, -ly, re-, -tion and -sion). 64 real and 12 made-up words, all from W7-L1 to L4 as built. No new cards or mic rules. All text passes the checkers.
- **Mr. Scott's Shifting Sands Expert win** (a screenshot): saved as a note in `tools/power-plan/step9w7l4/smart/MR-SCOTT-WIN.md`. The Stone Golem did the most damage; the Ion Beam almost none.
- **Open for stage 1b:** the Ion Beam's Rule 3 margin; simple plans lose on Normal and Hard (Intel cards plan wins); alarms list and `search.mts` not run.
- **Not done:** the Rift Scan's World 7 group (moved in the checklist to sit with the World 5 and 6 groups).
- Not tested: nothing was built or played in a browser; audio, a real mic, a Chromebook.
- **Asked Mr. Scott:** the map, the boss rule, the Keeper's health, the name Phase Sniper, the looks.

**After his answer (same session): yes to all five, and the map was painted (Studio 28b7d43, one picture).** Stage 1b done, [brief section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L5.md).

- **Trace:** `tools/placement/w7l5/`. Coverage 1.02, road 2,011 px, 1,672 tower spots, no redo. Picture: [W7-L5-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-map-traced.jpg).
- **Rule 3 failed on the painted map with the draft waves** (Ion Beam 16.2 under). Fix: one Vault Drake fewer in Waves 5 to 7. Now 12.8 under at Hard 0.36; every other tower 6.8 under or better.
- **Health:** Easy 0.20 (95.0%), Normal 0.32 (64.8%), Hard 0.36 (45.8%), Expert 0.38 (A, C, E win 40, 40, 33 of 40).
- **Ground-hold check passes** (28 walls, 8 wide searches of 1,000). Test Plans: the Intel cards plan wins on every difficulty; plans with no light lose on Normal and Hard (left to his play).
- Decision added to AI-STUDIO.md. Not run: the alarms list (stage 6). Nothing played in a browser.

**Start here next (Opus):** W7-L5 stage 2, the prewrite and the three build batches ([LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md)).

## Dec 24, 2026 (twenty-first part, Opus): S-424, S-425 and S-431 to S-433 pass; the look-alike mic trial is a no-go

Studio ae3b413, read only. [Test 190](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-424, S-425, S-431, S-432, S-433. Code the same as the prewritten code; browser, unit and older-word tests all pass. No prompt is waiting.
- **The trial (numbers set in the Dec 24 chat):** no-go. Right readings refused 25 of 245 (today 9). Caught 21 of the 80 wrong readings that still pass (40 needed). Re-tuning reaches the numbers only by asking a Sound check on 58 of 245 right readings.
- **Correction:** the chat's 100 of 120 came from lists that held the test's own mistakes. The word's tap choices do not hold vowel look-alikes on this level.
- **Robot voice run:** 2,324 checker calls, about $1.29. Saved in [look-alike-trial](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/look-alike-trial).
- **Pages:** listening page and learning card page rebuilt from ae3b413. The learning card page passes its test at both sizes (68 checks).
- **Moved to the archive:** S-406, S-411, S-424, S-425, S-431 to S-433.
- **Asked Mr. Scott:** (a) leave the mic, Claude's pick, (b) a Sound check after every spoken root word, (c) a slightly stricter doubt rule.
- Not tested: a real mic, a student voice, a Chromebook, audio by ear.

**After his answer:** he chose (a), leave the mic as it is, and closed Shifting Sands ([Test 191](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Golden set saved: `golden_ae3b413_w7l4`. His play results were not reported.

**Start here next (Opus):** the W7-L5 boss brief, stage 1 ([LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md)).

## Dec 24, 2026 (twentieth part): Mr. Scott's mic testing of S-430, three fixes (S-431 to S-433)

Studio 80d5231, read only. [Test 189](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Mr. Scott's testing:** S-430 works when the mic refuses a word. His voice was accepted on expert, predaction, district, preform and idventure. "auction" and "frocture" lit no tile. A lit tile stayed on. The mic check opened after three misread words. A Battle Order covered a word mid-try.
- **Rank 2, open in part:** the mic accepts a changed vowel. S-425 and S-431 catch what the checker's scores show; the rest it cannot hear.
- **Written and tested:** [S-431](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md) the vowel with r, S-432 the missed tile, S-433 the Battle Order waits. Prewritten in studio-code/S-431 to S-433.
- **Robot voice run:** 175 clips, about 10 cents.
- **Tools:** `tools/studio-tests/w7l4/s431_patch.py` to `s433_patch.py`, `s432_433_e2e.py`; `tools/robot-voice-test/w7l4-r-vowel/`. `w7l4_words_play.py` finishes its missed word before it looks for the order.
- **Asked Mr. Scott:** leave the uncatchable vowel slips to tap mode, or add a Sound check after spoken root words.
- Not tested: a real mic, a student voice, a Chromebook, audio by ear. S-424 and S-425 are in the Studio and still need their own test.

## Dec 24, 2026 (nineteenth part, Opus): Shifting Sands stage 6, S-430 tested, Build C written

Studio b196000, read only. [Test 188](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **S-430:** in the Studio, exactly the tested code, all checks pass. His by-ear check is still open.
- **Stage 6:** Shifting Sands passes. Health stays 0.20 / 0.28 / 0.38 / 0.40. Smart plans on Expert 38, 40 and 38 of 40. Older levels 0 different. The looks do not flash. No rank 1 or 2.
- **His picks:** sl1, sm1, sn2, fl2, sk1 (also sc), dr2, tr2, zh1, fr1, ni3, fm2. Packaged as [S-424](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md): frame files and one script in [studio-code/S-424](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-424).
- **Decided (Claude, reading instruction):** the mic checks a Shifting Sands word's loud vowel ([S-425](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [DESIGN.md section 36](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)). Right readings do not change; "constriction" no longer passes.
- **No prompt for:** the Ion Beam's white hit blink (rank 4, the same as the skipped S-405) and the late start on 8 clips (he marked none).
- **Moved to the archive:** S-430 and S-420 to S-423.
- **Tools:** `tools/blend-pick/append.py`, `tools/studio-tests/w7l4/s423_looks.py`, `s425_patch.py`.
- Not tested: audio by ear, a real mic, a student voice, a Chromebook.

**Start here next (Sonnet):** after his sync, compare the Studio with studio-code/S-424 (`s424-data.json` has the SHA-256) and S-425, run the "Claude tests after" lines, rebuild both pages (`tools/word-sound-check/build.py`, `tools/rule-card-check/build.py`), and close the level once he has played.

## Dec 24, 2026 (eighteenth part): the miss before the ending, S-430

Scratch copy of Studio 45606ff, read only. [Test 187](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Another session was working on word card sounds at the same time; this one held its push until Mr. Scott said go.

- **Mr. Scott's report:** "espansion" for expansion was refused, but the Forge opened the -tion and -sion card, which he had read right.
- **Decided (Claude, reading instruction):** in Shifting Sands, a miss that sits before a heard ending leaves the ending's card closed. The Forge says the ending was right and lights the missed tile. [DESIGN.md section 36](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md).
- **Written and tested:** [S-430](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten in [studio-code/S-430](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-430). Unit tests 7 of 7, browser 84 of 84.
- **Robot voice run:** 260 clips, about 14 cents. 66 right tiles, 1 wrong, 28 with the line and no tile.
- **New open point (rank 3):** a changed vowel before the ending often passes on robot voices. For Build C.
- **Tools:** `tools/studio-tests/w7l4/s430_patch.py`, `s430_e2e.py`; `tools/robot-voice-test/w7l4/locate.mts`; `tools/robot-voice-test/w7l4-first-part/`.
- Not tested: a real mic, a student voice, a Chromebook, audio by ear.

## Dec 24, 2026 (seventeenth part, Opus): Mr. Scott's listening results, replacement sounds to pick

- **His results:** Shifting Sands clips fine except the parts zhun and frac. 81 learning cards OK. The two-letter blend card (rule.blend.v2) has sounds clipped short. S-406 and S-411 pass with a headset, and "lock" for unlock opens the Sound check.
- **What the clips measure:** dr, tr, sl, sm, sn, sk, sc and fl hold only 0.14 to 0.26 s of sound. All 21 blends do have a clip; no cause was found for "no sounds to go with them", and the shortest ones may simply go unheard.
- **Pick page:** [blend sound pick page](https://jimmaoscott-lang.github.io/rift-runners/blend-sound-pick.html), 24 choices for 11 sounds, cut and joined from Leda clips already in the game (`tools/blend-pick/`). No recording. It covers the two missing clips too (ni, flimption). Claude cannot hear them: levels, joins and lengths are measured only.
- **Learning card page:** every sound has its own Sound, OK and Bad buttons, and Copy my list names them. A mark clears when that sound changes. Tested at both sizes, all pass.
- **Kept as they are:** thr and the short o, since he marked their cards OK.
- **Next:** package his picks as S-424, then the W7-L4 stage 6 test.

---

## Dec 24, 2026 (sixteenth part, Opus): Words batch and the waiting prompts tested, both pages rebuilt (W7-L4 stage 4)

Studio 8670174, then 45606ff, read only. [Test 186](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Pass:** S-404, S-407 (in part), S-408 to S-410, S-412 to S-418. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
- **Left over, rank 3:** flimption and syl:ni have no clip; 10 blend and vowel sounds kept their old short clips. Planned for Build C.
- **World batch came in during the test:** S-420 to S-423. First look passes; the full stage 6 test is next.
- **Pages:** listening page and learning card page rebuilt from 45606ff.
- **Tools:** new `tools/studio-tests/settings_behavior.py`; `clip_check.py` reads words2; `dump_rules.mts` places the four root cards; `cardwords.mts` for Shifting Sands reads the scout reports; `settings_check.py` no longer trips on group labels shown in capitals.
- Not tested: audio by ear, a real mic, a Chromebook.

---

## Dec 24, 2026 (fifteenth part, Opus): real speech costs from the Azure bill

Documents only. Mr. Scott sent his Azure bill and usage chart.

- **Measured:** $1.00 per billed audio hour, and Azure rounds each clip up to a whole second. Robot runs cost $1 per 1,800 clips. Rule in the [robot voice README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/robot-voice-test/README.md).
- **Correction:** the Worlds 1 and 5 run (3,870 clips) cost about $2.07, not the $1.25 reported in the tenth part and Test 181.
- **Students (estimate):** 10 students about $12 to $18 a month, 25 students about $30 to $45, at 100 mic checks a day. This replaces $7 to $8 and $18 to $20. Details in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md), "Speech costs, measured".
- Not known: the final December invoice (January 9), and how many checks a real student makes.

---

## Dec 24, 2026 (fourteenth part, Opus): Shifting Sands traced and prewritten (stages 1b and 2)

Studio c5ff105 (map), then 1e670fa, read only. [Test 185](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Stage 1b:** the painted map follows the sketch, no redo. Traced: 1,201 tower spots. Health stays 0.20 / 0.28 / 0.38 / 0.40 with 10% more creatures on Expert; Normal sends one Sand Wraith fewer in Waves 3 to 7. The brief's three open points are settled ([brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L4.md), section 1b).
- **Stage 2:** five code folders (S-415, S-416, S-420, S-421, S-422) and eight [prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Tested alone and with the waiting prompts.
- **Claude's calls (reading instruction):** root words show a "what a root is" card first; another ending is a miss; "shun" and "zhun" count as one sound. In [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md), section 36.
- **Checked in the Studio:** S-406 and S-411 are exactly the tested code. Nothing newer was synced when this session ended.
- **One order rule:** S-413 runs before S-416.
- Not tested: audio by ear, a real mic, a Chromebook, the three real sprites.

---

## Dec 24, 2026 (office tidy): finished items moved to the archive

Documents only. No game code, no prompts, no decisions.

- Moved word for word: finished prompts, test reports before Test 175, log entries before Dec 23, older balance runs and checked-off checklist items ([CHECKLIST-DONE-2026-12.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/CHECKLIST-DONE-2026-12.md)).
- [STATUS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STATUS.md) is one page; the old page is saved as [STATUS-2026-12-24.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STATUS-2026-12-24.md).
- Added to [CHECKLIST.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md): open problems from Tests 68, 71 and 174, the paused Leda clip trial and the held Rift Seal items. Added to [Mr. Scott's list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md): three hand checks (8a to 8c).
- Links to moved items now point to the archive.

## Dec 24, 2026 (thirteenth part, Opus): Rift Seal questions and reading the passage

Mr. Scott asked for the Rift Seal questions to be checked the way the battle orders were, with the fixes as a prompt. Studio dfa11ff, read only. [Test 184](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Found:** a blind reader guessed 33 of 40 with no passage, and the title on screen gives 7 answers.
- **Claude's calls (reading instruction):** the Seal gets a stricter rule than battle orders. All three choices fit the whole sentence, and the answer is never in the title or an earlier question. Recorded in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md).
- **Prompt [S-414](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)** is ready, prewritten, no new clips. The tap check tables in the four ORDERS-AND-SEAL docs hold the new questions.
- **Left open:** the World 7 and 8 Seals are not written yet; use the same rule and the same blind test.
- Not tested: audio by ear, a Chromebook, students.

---

## Dec 24, 2026 (twelfth part, Opus): battle orders and reading the whole sentence

Mr. Scott asked whether any battle order can be answered without reading the whole sentence, with the fixes as a prompt. Studio dfa11ff, read only. [Test 183](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Found:** yes, mostly in Worlds 6 and 7, where wrong choices were sound-alikes that do not fit the sentence.
- **Claude's calls (reading instruction):** every choice must fit the words next to the blank. This replaces "sound-alikes where possible" from Dec 10. Recorded in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) and stage 1 of [LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md).
- **Prompt [S-413](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)** is ready, prewritten: 173 orders, no new clips. The key lists in `tools/battle-orders/` hold the new choices, except six World 3 boss and Saltglass Shore orders that have no key list there. Shifting Sands: 16 orders fixed at the source.
- **Left open:** the Rift Seal checks have not been looked at this way.
- Not tested: audio by ear, a Chromebook, students.

---

## Dec 24, 2026 (eleventh part, Opus): scout report questions and wording

Mr. Scott asked for the scout report questions to stop all asking "What will come first?", and for the older wording to be fixed. Studio dfa11ff, read only. [Test 182](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Found:** the "What will come first?" fix was already in the game (S-292, S-297). Left over: four World 6 levels with the same three questions in the same order, "close it out" in 13 reports, and a Vault Gate report that is false on Easy.
- **Claude's calls (reading instruction):** each World 6 level now has its own order of question kinds; Vault Gate Wave 6 asks what the clock does to the swarm. Recorded in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) sections 27 and 32.
- **Prompt [S-412](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)** is ready, prewritten ([studio-code/S-412](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-412)). It can run before or after the others. The word sources in docs/ already hold the new text.
- **Left open:** check the battle orders the same way (can one be answered from a word's place without reading?).
- Not tested: audio by ear, a real mic, a Chromebook.

---

## Dec 24, 2026 (tenth part, Opus): the mic rule for Worlds 1 to 5

Mr. Scott asked what could move with no AI Studio time, then said to fix the open mic rules. Studio dfa11ff, read only. [Test 181](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **New robot voice run:** 236 new words, 3,870 clips, 74.5 minutes of Azure audio (about $1.25), 0 failed answers. Saved answers: [tools/robot-voice-test/2026-12-24-w1-w5](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-24-w1-w5).
- **Found:** wrong readings pass 17% of the time in World 1, 21% in World 5, and 36% for a wrong vowel after j, ch, sh or y.
- **Claude's call (reading instruction):** no new miss rule. A doubtful vowel opens the one-tap Sound check, as in S-406, because a few right readings look the same to the checker. Prompt [S-411](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten ([studio-code/S-411](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-411)); it needs S-406 built first.
- **Result:** held-back words 81 of 396 to 39; about 4 in 100 right robot readings get the tap, about 3 in 460 of Mr. Scott's own. `s411.test.mts` 8 of 8; browser check passes at three sizes.
- **Left open (rank 2, mic only):** sh for ch and v for b in World 5. Azure's answer does not show them; trial rules cost more taps than they caught.
- **Next:** when AI Studio time opens: S-406, then S-411, sync; Claude tests the synced code (Sonnet). Other no-Studio jobs offered: scout report questions (Opus), Spanish review page rebuild, office tidy.
- Not tested: a student voice, a Chromebook, audio by ear.

---

## Dec 24, 2026 (ninth part): a look at the Settings screen

Mr. Scott asked how to organize the Settings screen better, mostly the part students see; he finds it confusing and some parts are no longer used. Studio dfa11ff, read only: code read, lint and build pass, screen opened as a new student at both sizes. [Test 180](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/settings-student-2026-12-24.jpg).

- **Found:** almost three screens of scrolling at Chromebook size; the voice picker is dead (only Leda has recorded lines); the mic tester lets a student save a wrong reading as right with no lock (rank 2); three teacher or developer rows on the student screen; out-of-date help lines.
- **Claude's calls (reading instruction):** Speak First Tries, Spoken Runes, the mic tester and Reset All Voice Fits go behind the teacher lock.
- **Mr. Scott said yes.** Prompts [S-408, S-409, S-410](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md) are written (no prewritten code: all three change what a student sees). New check: `tools/studio-tests/settings_check.py W H`; it fails 12 lines on today's build, as it should. The decision is in AI-STUDIO.md.
- **Claude's calls:** students see "(Voice fit on)" in place of the three developer tags; all student text 14 px or larger; a saved non-Leda voice loads as Leda.
- **Next:** after the sync, run the check at both sizes and the Claude tests lines of the three prompts (Sonnet).
- Not tested: audio by ear, a real mic, a Chromebook.

---

## Dec 24, 2026 (eighth part): the S-404 robot voice test

Mr. Scott asked for the test (after asking whether the Fable session had covered it: it had not; no prefix words in any saved answer). [Test 179](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 240 clips, 5.3 minutes, all answered. Studio dfa11ff, read only; scratch copies for S-404.

- **Result:** S-404 marked ready. Older answers unchanged; unit test 12 of 12.
- **Claude's call:** accept that "thislike" passes for dislike (the checker hears right readings the same way). The decision line in the prompt now says "Another prefix the checker can hear".
- **Weak:** "relock" opens the Sound check without the browser's text; raystart passes 3 of 5, as today.
- Not tested: a real mic, the browser's speech text, a Chromebook.
- **Next:** Mr. Scott runs S-404, S-406, S-407 when AI Studio time opens.

---

## Dec 24, 2026 (seventh part): the card check and the clip prompt S-407

Mr. Scott pasted his learning card list: 71 OK; redo rule.cvc (O ending rushed), rule.blend.v2 (most sounds clipped short or missing) and rule.blend3.v1 (str clipped). Studio dfa11ff, read only.

- **Measured:** the later blend sounds hold 0.12 to 0.3 s of sound (bl and gr hold 0.38). The audio really is that short in the sprite; the manifest does not cut it off. snd:o holds 0.28 s.
- **Claude's call:** record the sounds again, not the three rule lines. thr is included (0.12 s, same fault), though no card he marked plays it.
- **Prompt S-407** written: 18 sounds and glad, crab, snap, twin, into words2. The four words are added to `docs/word-ipa.json` (check:audio reads it).
- Read "O ending" as the o example's sound, "as in on". If he meant something else, he should say.
- Not tested: audio by ear. No browser run (audio only).
- **Next:** Mr. Scott runs S-406 and S-407 when AI Studio time opens; then a Sonnet session tests and rebuilds the learning card page.

---

## Dec 24, 2026 (sixth part): the learning card page, End and Word buttons (Opus)

Mr. Scott put S-406 on the wait list (no AI Studio time). He is going through the learning cards and found the word after "as in" missing on many World 6 and 7 cards. He asked for a way to hear the ending alone.

- **Cause, the page and not the game:** the page loaded only `words`; since S-337 the game has two packs, and 18 example words (fantastic, lion, 16 in World 7) are in `words2`. The page also played "as in" on word-part cards (World 6 and 7), where the game plays the rule line and then the student's own word part by part.
- **Fixed in `tools/rule-card-check`:** the page loads every pack the game lists; each example has "all", End and Word buttons; word-part cards say how the game plays them; an example word with no recording gets a red "no clip" tag. Page test: all pass at both sizes (58 checks).
- **Real gap:** glad, crab, snap and twin (World 2 blend cards) have no recording in the game. On the checklist for the next clip prompt.
- S-406 Status line now says "ready, on the wait list".
- Not tested: audio by ear.

---

## Dec 24, 2026 (fifth part): the World 6 mic rule, second pass (Opus)

Mr. Scott asked for the second pass on the World 6 mic rule from Test 177, tested on the saved answers, and the prompt.

- **Finding:** in Azure's answers about half of the passing wrong readings cannot be told from right readings. A stricter miss rule would refuse about 1 good reading in 20.
- **Decision (Claude):** a doubtful sound opens the Sound check that already exists (the word's own three choices). It is never a miss by itself. Recorded in DESIGN.md section 18b.
- **Method:** half of the Dec 24 words were held back by a hash of the word before any limit was set. Limits were set on the rest, then checked once on the held-back half.
- **Result (Test 178):** held-back words 11 of 28 wrong readings fall to 6; 8 of 201 right readings get a tap. Mr. Scott's 62 real-voice tries: 0 taps. Pass and miss change nowhere. Browser test 42 of 42 at three sizes.
- **Prompt S-406** is ready, with prewritten code in studio-code/S-406. It runs alone, any time. S-404 fits before or after it.
- Still open: 20 of 92 wrong readings pass with no check (Azure's limit), rank 2 for the mic only.
- Not done: the mic test page was not rebuilt (it shows pass or miss, which did not change). No Studio change yet.
- **Next:** Mr. Scott runs S-406 and syncs; then a Sonnet session tests the synced code. Shifting Sands still waits for its map.

---

## Dec 24, 2026 (fourth part): the speech checker answers again

Mr. Scott pasted Microsoft's Azure Speech quotas page and asked whether it helps. Then he showed the game scoring the rune gloof with Azure.

- **The checker works.** One clip of "map" from Claude got a full Azure answer. Claude's first clip got azure-400 because of its file header (ffmpeg's default); the same sound saved with `-c:a pcm_s16le -bitexact` passed. Claude first told him Azure was still down; that was wrong.
- **Not known:** why every clip was refused on Dec 23. The chart then read 17,600 of 18,000 seconds, so the free limit may still be close.
- **From the quotas page:** Free limits cannot be raised; Standard has no monthly stop and allows 100 checks at a time; the switch can take several hours; a second resource in the same region adds nothing. Advice given: switch to Standard a day before class use (already his Dec 7 decision).
- No Studio change, no prompt. Checklist and status corrected.
- **Then (Test 177):** his 10 Rune Hall mic words had no problems; his 60 real-voice words were all accepted; Claude ran the 635 waiting World 6 robot clips (0 refused checks). Right readings 98% credited; 29 of 53 wrong readings still pass, so the World 6 rule needs a second pass (Opus). Answers saved in tools/robot-voice-test/2026-12-24.
- **Later the same session: Mr. Scott switched Azure Speech to Standard.** Check: 8 of 8 single clips answered (both file headers, so the header guess above was wrong); 6 at once gave 5 answers and 1 azure-400; 3 at once gave 2 and 1. The stray azure-400 is a watch item. Robot voice free-hours rule retired.

---

## Dec 24, 2026 (third part): the Shifting Sands brief, W7-L4 stage 1 (Opus)

Studio dfa11ff, read only (lint and build pass; nothing played in a browser). Brief: [docs/BRIEF-W7-L4.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L4.md). Orders: [docs/W7-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-ORDERS.md). Sketch: [docs/W7-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-map-sketch.png). S-404 was not run.

- **Words:** 64 real and 12 made-up, 0 flags. graph, ph, transport and transform are out. Other prefixes with the roots (con-, in-, ex-, sub-, inter-) stay as plain syllables until W8-L1 teaches what they mean.
- **Map:** one door, one shared road, then the road splits in two round a sand pit and stays split. Score 0.92.
- **New rule:** only light hurts a Sand Wraith; an Ion Beam hit makes it solid for 3 seconds. The game has no code for it yet.
- **Waves:** the first mix was too many weak creatures (Easy stuck near 78%, the Ion Beam useless in the best plans). The draft has 60% of those counts and health like Gilded Crypt's.
- **The compact two-Chrono plan won Expert again** (7 to 9 of 10). Chrono harm 0.4 on this level settles it, as on Gilded Crypt.
- **Checker:** `check_passages.py` now knows the word wraith. Four older order pages still give 0 flags.
- **Tools:** `tools/power-plan/step9w7l4/` (README there). `docs/word-plan.json` has the new pool; **do not run `tools/word_plan/build.py`.**

**Mr. Scott answered the same day: yes to all four questions** (recorded in the brief, AI-STUDIO.md and DESIGN section 36). He ran out of AI Studio time before painting the map.

**Start here once the map is synced (Opus, stage 1b).**
- The first stage 2 prompt tells AI Studio to add his four answers to the decisions section of its `BUILD.md`.
- Trace the map (`tools/placement/README.md`; copy `tools/placement/w7l3/`). Scratch copy: add the traced ground, run `patch_phase.py`, set `MAP=./map_traced.json`.
- Repeat on the traced map: robot sweeps, plans A, C and E on 40 rolls, Rule 3 on four seeds, the 26 walls plus `search.mts`, Test Plans.
- Settle the three open items in the brief, section 12, in the order given there.
- If a scout report stops being true after a wave change, fix it and run `check_passages.py` again.

## Dec 24, 2026 (second part): Gilded Crypt closed (Opus)

Studio dfa11ff, read only. [Test 176](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). His listening and play passed. Golden set saved. His Expert plan is saved as one way to win; the Lab does not repeat it with a guessed buying order. He will do all the learning cards in one batch later.

**Start here for the W7-L4 Shifting Sands brief (Opus, stage 1).** Copy the shape of [BRIEF-W7-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md); Lab tools are in `tools/power-plan/step9w7l3/` (README there; `BUILT=1` runs a built level).
- **Lesson:** -tion and -sion, -ture, -able and -ible, and eight Latin roots (port, struct, ject, rupt, spect, dict, tract, form). About half middle school words ([DESIGN section 33](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)). Made-up word share 0.15, as in World 7 so far (the old draft says 0.32).
- **Pool draft:** [WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md), W7-L4. Fix in it: graph, photograph and "ph says f" move to W8-L2; transport and transform use trans-, which waits for W8-L1; machine splits ignore the ending or the prefix (rea-dab-le, ag-re-eab-le, tran-sport, res-pect). Decide which prefixes with roots (con-, in-, ex-, sub-, inter-) can stay before W8-L1 teaches them.
- **Do not run `tools/word_plan/build.py`:** it wipes the pools the briefs wrote.
- **Tower:** the plan's newest tower is the Ion Beam (a laser that ignores shields). **Creatures:** Sand Wraith (phases) and Shadow Twin (hidden, splits). Check the numbers in the Studio's `src/balance/planned/` and [POWER-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/POWER-PLAN.md): this level was once unwinnable (phasing, hidden and laser-proof creatures together) and was cut in fix round 3.
- **Lesson from W7-L2 and L3:** the locked plan's waves were too heavy and had no fliers. Weigh them on the sketch first. Look for a small bunched plan that wins Expert too easily.
- **Keep:** Arc Spear and Gamma Burst stay locked (`lockedSpecs`); the Anchor badge clear of the Rift Locks bar at 1366 x 650 and 1093 x 500; no flashing in any look.
- **Also open:** the new roots need a robot voice test of their mic rules once the free hours are back (about Jan 1), with S-404.

## Dec 24, 2026: the Gilded Crypt clips, W7-L3 stage 4 (Opus)

Studio dfa11ff, read only. [Test 175](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 140 clips and 5 rule lines in, nothing older moved, both listening pages rebuilt. Mr. Scott keeps the white hit blink on the other towers. S-405 is skipped (Mr. Scott: the looks are fine).

- **Tools:** `tools/studio-tests/w7l3/cardwords.mts`; `dump_rules.mts` now knows the "What a prefix is" card.

**Start here once he pastes his listening list (Sonnet).** Fix or swap the clips he marked wrong, then close the level (golden set, stage 9). Do not re-flag the Test 174 look problems.

## Dec 23, 2026 (ninth session): Gilded Crypt tested, W7-L3 stage 6 without the clips (Opus)

Studio bd431ac, read only. Full report: [Test 174](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md).

- **S-395, S-396 and S-400 to S-403 pass.** Five equal my code byte for byte; S-403 is drawing only.
- **No rank 1 or 2 problem.** Three rank 3 look problems, all in one function, are fixed in [S-405](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). Two of them came from my S-400 code.
- **Flashing:** measured on real pixels. The new looks stay under the limit.
- **Older levels:** 1,056 battles replayed on the old and new builds, 0 different. This replay does not depend on how old a saved plan set is, so it also covers World 4, whose sets are stale.
- **Test mistakes caught:** the first Wave 7 run was stopped by a tip card and measured nothing; the ring check counted after the ring had faded; the crowd check first used a cutoff I had picked myself, and now uses the web safety limit.

**Start here once S-397, S-398 and S-405 are synced (Sonnet, stage 4).**
- S-405: `apply_edits_check.py` against bd431ac; `s403_looks.py` parts r and s; `w7l3_play.py` part b.
- Clips: `s396.test.mts` with WORLD=1 CLIPS=1, `w7l3_words_play.py` with CLIPS=1, check:audio (words2 should be 893).
- Rebuild the listening page and the learning card page. Swap any clip the voice could not say.
- At stage 9: save a golden set, close the level, then the W7-L4 brief (Opus).

## Dec 23, 2026 (eighth session): Gilded Crypt prewritten and tested, W7-L3 stage 2 (Opus)

Studio ea4c66b (the three sprites, art only), read only. Full story: [brief, section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md).

- **Prompts S-395 to S-398 (Words) and S-400 to S-403 (World) are ready**, in [STUDIO-PROMPTS-ARCHIVE.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). There is no S-399. S-404 (the prefix mic rule) waits for the robot voice test.
- **A change from the plan:** the robot voice test was meant to come before the Words batch. The mic rule is now its own prompt, so the words and the world do not wait for January.
- **Balance** on the built level matches stage 1b. No health or wave changed.
- **Found and fixed before any prompt was run:** Wave 4 report count, a blink from the glow damage, the Rift Anchor badge in short windows.
- **Housekeeping:** finished Vault Gate and Overlord Spire prompts moved to `docs/archive/STUDIO-PROMPTS-ARCHIVE.md`; Dec 19 to 22 news moved to `docs/archive/STATUS-news-2026-12-23.md`.
- Not tested: a real mic, audio by ear, a Chromebook.

**Start here once S-395 to S-398 are synced (Sonnet, stage 4).**
- Compare the Studio's `src` with the packages (`tools/studio-tests/apply_edits_check.py`), then `s395.test.mts`, `s396.test.mts`, lint, build, check:audio (words2 should be 893).
- `CLIPS=1` with `w7l3_words_play.py`. Rebuild the listening page and the learning card page. Swap any clip the voice could not say.
- If the World batch is in too: `s400_402.test.mts`, `w7l3_play.py`, `anchor_badge_all.py`, `s396.test.mts` with WORLD=1, then save a golden set at stage 9.

**Start here about Jan 1 (Opus):** the [robot voice test](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/robot-voice-test/w7l3/README.md) for S-404.

## Dec 23, 2026 (seventh session): the Gilded Crypt map traced, W7-L3 stage 1b (Opus)

Studio 88eb4c1, read only: lint and build pass. No browser test (the sync is one picture and a log line; no game code changed since Test 173). Full story: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md).

- **Trace:** no redo. Three roads, 957 tower spots, score 0.96 ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-map-traced.jpg)). Tools in `tools/placement/w7l3/`. The Lab and the trace agree on every spot.
- **Compact plan settled:** more Hornet Drones did not separate it from the full plans. Chrono Tower harm 0.4 on this level only does: 0 of 40, against 39 of 40 before. Full plans keep 35 to 40 of 40.
- **Health:** 0.14 / 0.28 / 0.30 / 0.38. Hard moved from 0.32. Waves are the draft waves, so the scout reports hold.
- **Normal stays 0.28:** the fixed plans that lose there lose at 0.20 too.
- **Found:** Kill box and Golem trap lose Easy now, because the Lab builds them at the first join and the east road never passes it. Kept; it is the map's idea.
- **Tool fix:** `planopt.mts` no longer lets a plan buy a locked specialty (the Lab quietly swaps it for the other one, so older saved plans show an "a" that was played as "b").
- Not done: the Test Plans alarms list. The three sprites are not banked.

**Start here for W7-L3 stage 2 (Opus).** Read the brief, sections 1b, 6, 10 and 12.
- Scratch copy: the Studio plus `tools/placement/w7l3/buildGround_w7l3.ts`, then `patch_rad.py`, then `patch_chrono.py` (`step9w7l3` README).
- Prewrite the Chrono harm rule (`trapPower.chrono`, read by the ring in the game and the Lab), the glow in game, Lab and robot, and three rifts with groups on road 2 (path 2). Prove the older levels do not move.
- Write the tap choices for 76 words, count the clips, check the rule cards.
- The robot voice test waits for the Azure hours (about Jan 1). It comes before the Words batch.
- Look at: creatures crossing the lighthouse lantern, the west and east swirls below their roads, the Anchor badge at 1366 x 650, `sprite_holes.py` on the three sprites once banked.

---

## Dec 23, 2026 (sixth session): the Gilded Crypt brief, W7-L3 stage 1 (Opus)

Studio e17936f, read only: lint and build pass. No browser test (no game code changed since Test 173). Wrote [docs/BRIEF-W7-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md), [docs/W7-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-ORDERS.md), the pool in `docs/word-plan.json`, the Level 3 part of [ART-LIST-W7.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md), [DESIGN section 35](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md). Lab tools: `tools/power-plan/step9w7l3/` (README).

- **Reading:** four locks (un-; re-; pre-; dis- and mis-), 64 real words and 12 made-up words at 0.15 (the start notes said 0.30; World 7 has used 0.15 since Vault Gate), 33 middle school words, every word split at the prefix. 48 orders and 6 scout reports, 0 flags. `check_passages.py` now reads prefixes and allows a level's own pool words; four older order files give the same counts.
- **Tower:** Gamma Ray (the radiation beam). Glow 5 seconds, one at a time, no armor stops it. Changed from the plan: it hits fliers too (ground only it was a weak buy). The robot must be taught to count the glow or it never buys the ray.
- **Map sketch:** three doors, two joins, score 0.93. Waves 40% lighter than the locked plan (which was unwinnable on three roads), a quarter fliers.
- **Draft health on the sketch:** Easy 0.14 at half counts, Normal 0.28, Hard 0.32, Expert 0.38 with 10% more creatures. Rule 3 passes (worst: Chrono 9 under).
- **A mistake caught:** `tools/word_plan/build.py` rebuilds the word plan from the Dec 6 sources and wipes the pools the level briefs wrote. It was run once, the two files were restored with git, and the pool was written again and rechecked. Never run it; the step9w7l3 README says so.
- Not done: no commit touched the Studio; tap choices, clip count, the alarms list, a search for the best compact plan.

**Start here for W7-L3 stage 1b (Opus), once the painted map is in the Studio repo.**
- Mr. Scott answered yes to all four questions (Dec 23); recorded in the brief, DESIGN section 35 and `AI-STUDIO.md`. The first Gilded Crypt prompt tells AI Studio to add them to its `BUILD.md` decisions.
- Trace the map as on Rune Hall (`tools/placement/w7l2/` is the model), three roads this time.
- **The open item:** two Chronos (Decay Field) with two Arc Lances or two Gamma Rays, a Lens and all six road traps, bunched by the last road, win Expert 0.38 10 of 10 and 9 of 10 on the sketch. Fix order: a middle amount of Hornet Drones in Waves 4 to 6, then a slower Decay Field on this level only, then Expert health. Search the plan with `search.mts` and use 40 rolls to compare.
- Find a plan A that wins 8 of 8 (the draft wins 7).
- **Normal:** the robot's plans win 66% at 0.28 but most fixed Test Plans lose and random plans win 1 of 40. Decide between 0.28 and 0.24, or thin the wisps.
- For stage 2: the game has never drawn three rifts or a group on road 2; the glow needs prewritten sim and robot code (`patch_rad.py` is the tested model); tap choices for 76 words; count the clips; `sprite_holes.py` on the three sprites; the Anchor badge at 1366 x 650.
- Waits for Jan 1: the robot voice test of the prefix mic rules.

## Dec 23, 2026 (fifth session, fifth part): Rune Hall closed (Opus)

Studio e17936f, read only. [Test 173](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md). S-393 and S-394 pass. Mr. Scott said to close the level. Still his, not holding it: the seven new cards, and 10 words on the mic after Jan 1. Golden set saved on a scratch copy (bot.ts returning allEvaluated).

**Start here for the W7-L3 Gilded Crypt brief (Opus, stage 1).** Copy the shape of [BRIEF-W7-L2.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md); Lab tools are in `tools/power-plan/step9w7l2/`.
- **Lesson:** the prefixes un-, re-, pre-, dis- and mis-; runes 0.30; about half middle school words ([DESIGN section 33](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)). Pool draft: [WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md), W7-L3.
- **Fix in that draft:** some machine splits ignore the prefix (res-tart, rew-rite, rep-lay, ret-reat, di-strust, di-splace, mi-suse, u-na-ble). Split at the prefix. Some words have re-, pre- or dis- with no base a student can use (repeat, prefix, prepare, disgrace); decide which stay.
- **Tower:** the Power Plan's Nanite Hive became the radiation beam (Mr. Scott's idea, Dec 12; [ARSENAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ARSENAL.md)). The Lab must count damage that goes on after the tower. Nanite Cloud (W8-L1) needs its new name too.
- **Creatures:** Gilded Beetle (heavy metal coat) and Crystal Spider (lasers do nothing; splits in three). The plan calls for three openings on the map.
- **Keep from Rune Hall:** Arc Spear stays locked (`lockedSpecs`); the Anchor badge clear of the bar at 1366 x 650; check sprites with `sprite_holes.py`; count four locks from the start.
- **Waits for Jan 1:** the robot voice test of the new mic rules.

## Dec 23, 2026 (fifth session, fourth part): Rune Hall stage 6 finished, S-393 and S-394 written (Opus)

Studio 012d996, read only. [Test 172](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md).

- **Mr. Scott:** all Rune Hall words passed; cards not heard yet; play not finished, good so far. He found the covered Anchor badge and asked if Arc Spear's "four beasts" stays true. It does.
- **New rule for tests:** also check 1366 x 650 and 1093 x 500 (a Chromebook with the browser bars showing). Added to CLAUDE.md, step 3. New tools: `anchor_badge_all.py`, `sprite_holes.py`, `w7l2/s389_looks.py`.
- **For the W7-L3, L4 and L5 briefs:** keep Arc Spear locked (`lockedSpecs`), and place the Anchor badge clear of the bar at 1366 x 650 in stage 2.
- **Next:** he runs S-393 and S-394, checks the cards and finishes his play. The W7-L3 brief can start after S-393 is synced (a rank 2 is open until then).

## Dec 23, 2026 (fifth session, third part): World batch first tests, and a one-page list for Mr. Scott (Opus)

He said he was lost in the back and forth. Studio a62c8f1, read only. Test 171: S-386 to S-389 pass the code, unit and browser checks; S-391 and S-392 were skipped and still fit.

- **New: [docs/MR-SCOTT-LIST.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md)**, his to-do list on one page. Update it at the end of every session (added to CLAUDE.md, step 7).
- **Checklist:** 16 stale items closed from the Studio log and his Dec 22 word that every earlier clip passed.
- **Next:** the rest of stage 6 (listed in Test 171), then the W7-L3 brief (Opus).

## Dec 23, 2026 (fifth session, second part): Rune Hall Words batch checked, both pages rebuilt, S-391 and S-392 written (Opus)

Studio e39e063, read only. Test 170.

- **Checked:** code byte for byte, 187 of 191 clips, 7 rule lines, nothing older moved; unit and browser pass apart from the 4 missing clips.
- **Reading call:** craimly, snoadless and ploonment replace plishly, jeshless and flotchment; zockly's choice is zocking. Changed in w7l2_list.py, mkpool.py, word-plan.json, word-ipa.json, DESIGN section 34; 0 flags. The mic test page still lists the old three (tap only words); rebuild it with the next mic change.
- **Listening page:** built from the swapped word list, so the six new clips show up by themselves after S-391. New extras x000000 (card words) and x000000a (four endings); pass them last. build.py's check updated for the Dec 22 page edit.
- **Next:** he listens, runs S-391, S-392 and the World batch; then stage 6 (Sonnet).

## Dec 23, 2026 (fifth session): does the Azure limit stop the build? (Opus)

Mr. Scott asked where the build is while the last Rune Hall sprite was being made. Read only on the Studio (still 0c465c4: no sprite and no Rune Hall prompt synced).

- **Answer:** no. S-381 to S-390 need no Azure. Only mic checks wait until about Jan 1: 10 words of stage 8, the 60 real-voice words, the W7-L3 robot voice test, the fair check of S-390.
- **Claude's call:** the outage is ranked 1 in Test 169, but it is a monthly limit and not a fault in a level, so the W7-L3 brief may start while Rune Hall is being built. Rune Hall can finish everything except its mic words.
- **Corrected:** Test 169 said real words fall back to Chrome. The Chrome backup is off by default (S-339), so the student gets the tap choices after two tries, and no miss is counted. Read in the code, not played.
- **Next:** Mr. Scott syncs the sprites, then runs the Words batch and the World batch. Claude: stage 4 and stage 6 (Sonnet), or the W7-L3 brief (Opus).

## Dec 23, 2026 (fourth session): the World 6 mic rule and the 60 real-voice words (Opus)

Studio 0c465c4 read only; nothing there changed.

- **Rule (S-390):** `clearSoundSwap` in speech.ts reads the checker's first guess for each sound of a World 6 word. Built on the saved answers of Test 168. 220 more robot clips (25 new words, 20 wrong readings) showed the first version refused 13 of 119 right readings, so it was loosened. Final: 39 to 11 of 40 wrong readings pass, 169 to 163 of 171 right readings credited ([Test 169](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md)).
- **Checks:** s390 7 of 7, s381 20 of 20, lint and build, 1,551 mic lines and Worlds 1 to 5 with 0 changed, edits fit after S-381 and before S-382. s382 was run without WORLD=1 on a copy that has the World batch in, so its stand-in map check fails there with or without S-390.
- **Speech checker down:** azure-400 for every clip after about 220. 635 clips of the new set were not sent. Mr. Scott's Azure chart shows why: December's free hours are used up, about a third of them by the Dec 22 and 23 robot voice tests. New limits on test audio are in tools/robot-voice-test/README.md.
- **Real-voice set:** 60 words picked ([list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/REAL-VOICE-SET.md)); the mic test page is rebuilt from the scratch copy (S-381, S-382, S-390) and opens on them. Page checked at both sizes; no real mic.
- **Next:** Mr. Scott runs the Words batch and looks at the Azure use. Claude: stage 4 after S-385 (Sonnet), or the 60-word results and World 5 r vowels (Opus).

## Dec 23, 2026 (third session): spot check of the Rune Hall code and a robot voice test of every world

Mr. Scott asked for a spot check of the Rune Hall code written earlier in the day, with no pushes until the other session was done. Studio 0c465c4 read only; nothing there changed.

- **Spot check:** the 68 edits fit and give the tested files; lint, build and tests pass; the reading text is decodable and true. Found: the -er mic rule passed "fastest" for faster (made-up cases, then confirmed with 300 real clips), a "flying" wisp in the S-386 note, order 19 about a locked tower, a Wave 2 report untrue on Easy, rule 3 not rerun on four locks. The second session fixed these (a912ec2, 6709925); my 300 clips now give 3 of 180 wrong passes.
- **All worlds:** 2,010 robot voice clips, 134 words, 40 Azure minutes ([Test 168](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md)). World 6 is the weak spot (36 of 40 wrong readings pass), then World 5 (17) and World 1 (14).
- **Saved:** scripts, the checker's raw answers and the verdicts in tools/robot-voice-test/2026-12-23/, so later mic rule changes replay for free.
- **Not done:** no mic rule was changed. No real mic, audio or Chromebook check. The Balance Lab counts and browser play of Rune Hall were not rerun.
- **Next:** Opus, the World 6 mic rule fix. Mr. Scott decides on the proposed plan changes (checklist, robot voice item).

---

## Dec 23, 2026 (second session, follow-up): the S-381 mic rule against real checker replies (Opus)

Mr. Scott passed on a 300-clip robot voice test of S-381 with three findings. Its replies are not in this repo, so about 400 new clips were made and sent to the speech worker (Leda splices, espeak-ng, five Piper LibriTTS voices). The Studio is still 0c465c4 and S-381 has not been run, so it was corrected in place.

- **"Fastest" for faster and "happy" for happier:** already stopped by the correction pushed earlier today (a912ec2), and confirmed on the new clips. New: "happy" now offers happy and happier in the Sound check, where it had offered happiest.
- **"Quick-lie" for quickly:** confirmed, 24 of 49 Piper "lie" readings passed and the long e scored up to 79. The rule now uses the checker's long i guess and ignores the score. No right -ly reading in the set has a long i guess.
- **Found on the way:** "explore" passed for explorer, and "big" and "safe" could pass for bigger and safer in the easier mic modes. Fixed.
- **Tests on the scratch copy:** s381 20 of 20 (the earlier code fails four of the real-reply tests), s382 5 of 5, s386_388 6 of 6, lint and build, mic replay 1,551 lines with 0 changed, words play 19 of 19 at both sizes. The edit files applied in order give exactly the tested build. World play and scout report play were not rerun (only speech.ts changed).
- **Known limits:** one Piper voice's "explore" gets the same reply as explorer, so it passes. Two right "explorer" readings (one British, one Piper) get the Sound check, no miss counted. Right "leader" is refused for all five Piper voices because they say "lay-der"; the espeak "leader" clips pass the same vowel check. espeak "exactly" is refused as unclear for three voices; all Piper readings of it pass.
- **Test fix:** the words play now waits for the first sound file (6 MB) before it checks the ending tile.

## Dec 23, 2026 (second session): Rune Hall corrections before the Words batch (Opus)

Studio still 0c465c4, read only. No prompt had been run, so S-381, S-382 and S-388 were corrected in place.

- **Mic (S-381):** the -er check took any weak vowel, so "fastest" passed for faster. Sent about 60 short robot voice and Leda clips to the speech worker (about 1.5 minutes of the free Azure time). It writes "faster" for both and scores the last sound up to 63 for "biggest", so neither the transcript nor the score can tell them apart. Its guesses can: `erHeard()` in speech.ts. -est evidence is a Sound check with the -est word as a choice, never a pass and never a counted miss. 19 of 19 wrong readings stopped, 25 of 25 real -er last sounds pass, in all four modes (each put on the end of a clear "faster"). A Spanish clear e in -er now gets the Sound check with the fit on (it passed before); the checker cannot tell it from -est. The other six endings already told each other apart on real replies.
- **Text:** order 19 promised a bolt through four beasts (Arc Spear, locked until World 8). The Wave 2 report and question said the wisp is hidden, false on Easy. Both reworded, 0 flags, clip lists still 79, 74 and 38.
- **Notes:** a dropped last t in -est passes (the notes said Sound check). The Glyph Wisp walks on the ground (the S-386 note said flying).
- **Rule 3 on the built level:** passes, Tesla worst at 5 under ([brief, section 2b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md)). The robot never builds a Shock Trap here.
- **Tests on the scratch copy:** lint and build; s381 17 of 17, s382 5 of 5, s386_388 6 of 6; mic replay 1,551 lines, 0 changed; words play 19 of 19 and scout report play 5 of 5 at both sizes; the edit files in order give exactly the tested build. World play parts a and b were not rerun (no change to the map, waves, towers or creatures).
- **Added to the checklist:** the stale W4-L1 to L3 plan sets, and Vault Gate's Wave 6 report, false on Easy in the same way.
- **Left as they are:** order 8 and the wisp's Intel card say the wisps are hidden in the darkness, and the wave banner says hidden Glyph Wisps, on Easy too. "Payments" for payment would still pass. Robot voices are clean adult voices; a real student's -er still needs the real mic.

Next: Mr. Scott runs S-381 to S-385. Claude: stage 4 after S-385, Sonnet.

## Dec 23, 2026: W7-L2 Rune Hall stage 2, the code and nine prompts (Opus)

Studio 0c465c4 read only; nothing there changed. Prewritten and tested on a scratch copy: S-381 (seven endings, seven rule cards, Sound check), S-382 (level, words, four locks, 48 orders), S-386 (Arc Lance, Rune Golem, Glyph Wisp, game and Lab), S-387 (map, waves, health), S-388 (six scout reports). Audio prompts S-383 to S-385: 191 clips (79, 74, 38) and 7 rule lines; words2 goes from 560 to 751. S-389 is the looks prompt. The three sprites are not made yet, so S-386 carries stand-in pictures and its prompt has AI Studio point three lines at the real files.

Tests: unit 13, 5 and 6, all pass; mic replay of 1,551 lines, 0 changed; words play 15 of 15 and world play 37 of 37 at both sizes; golden plans of 13 older levels, 0 moved (W4-L1 to L3 sets are stale and move on the untouched Studio too). The edit files applied in order give exactly the tested build. A first export of S-387 used the wrong starting commit; the apply check caught it and it was redone.

Finding: the built level's Expert is harder than stage 1b measured (four Rift Locks, not three). Plan A 32 of 40, plan C 38 of 40, best compact plan 4 of 40. Expert stays 0.40, since 0.38 lets a compact plan win 23 of 40 ([brief, section 2b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md)).

Not tested: real mic, audio by ear, a Chromebook, the real sprites. Found and left for later: older scout reports say "close it out", while the clip for close is the "near" one.

Next: Mr. Scott runs S-381 to S-385 and makes the three sprites; then S-386 to S-389. Claude: stage 4 (listening page) after S-385, Sonnet.

