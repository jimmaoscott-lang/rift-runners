# Teacher Report Plan

Started December 13, 2026 (brainstorm with Mr. Scott). This is the working plan for the student code, the records sent to the teacher's Google Sheet, the baseline (the Rift Scan) and the teacher hub. It replaces the phase order in `docs/IT-PROPOSAL.md` ("Dashboard plan") where they differ. Prompts start at S-217.

## Decisions (Mr. Scott, Dec 13)

1. **Going ahead now.** The build continues.
2. **Accounts.** The game is built on his personal Google account. The report Sheet lives in his work Google Drive (the district).
3. **Students start from home**, most likely on their school Chromebooks, until he can meet with technology. Each gets a code and the website address.
4. **Mic on at home.**
5. **Codes only in the Sheet.** No names. His code-to-name list stays with him, outside the Sheet, the game and both repos.
6. **First group: a small group of students.** He will warn them that two students on the mic at once can collide on the free speech plan, and that this is not a glitch.
7. **A new computer means game progress starts over.** Accepted.
8. **Other teachers may use it this year.**
9. **The baseline is read at the very start**, before any level, so later comparisons are honest. **Changed Dec 17 (Mr. Scott):** the student plays Level 1 first; the baseline is read in three short pieces, one after each of World 1 Levels 1, 2 and 3 (docs/RIFT-SCAN.md). Built (S-261 to S-263, Studio e9dde1c). **Also Dec 17:** only one more scan, at the end, the same test, compared with the baseline; no re-scans after boss levels; fluency in between from the Rift Seals (S-264, S-265).

Rule change that follows from these: "progress stays on the student's device" now has one exception. Records with a student code and no name go to the teacher's own district Google Sheet. `CLAUDE.md` and `AI-STUDIO.md` say so. The first teacher report prompt tells AI Studio to add it to the Studio `BUILD.md` decisions.

## Checked so far

- His work account's Apps Script "Who has access" menu offers: Only myself, Anyone within the district, Anyone with Google account, Anyone (his screenshots, Dec 13). His separate game hub project runs on "Anyone within the district" and works on the district network with a Google login. Leave that project alone.
- **Proven Dec 13:** a script set to "Anyone" on his work account takes a record from a device with no sign-in (fourth check below).
- Why "Anyone": the game sends in the background from GitHub Pages and cannot show a Google sign-in page, so a district-only script may refuse it even at school.
- **Sheet check result (Mr. Scott, Dec 13):** the work account script worked from his district sign-in, and gave Error 404 in an incognito window and from his personal Google account. Most likely the district lets only its own accounts use a script even when it is set to "Anyone" (404 is what Google shows outsiders then). Still to rule out: the deploy setting itself.
- **Third check (Mr. Scott, Dec 13, screenshots):** the script he tested runs as his personal Google account (set to Anyone). From an incognito window, Send a test record worked and reached the Checks tab. So the whole path (game page, POST, Sheet row, answer) is proven on a personal account. The work account is still unproven: its first check gave Error 404 outside the district. The signed-in send failed, most likely because the deployment still ran the old code (no new version); not needed if the work account passes.
- **Fourth check, the answer (Mr. Scott, Dec 13, screenshots):** the work account Sheet ("Rift Runners Teacher Data", new deployment, Anyone) took both Send a test record and the signed-in send from an incognito window; both rows are on its Checks tab. Mr. Scott confirmed the Sheet is in his work Google Drive. "Anyone" works on the work account. Plan A stands: the game posts to this Sheet. The signed-in send stays in the script as a spare. Next: S-221 puts this address in the game (Mr. Scott pastes the full address to Claude at the start of that session).
- **Plan B (Claude, Dec 13): the signed-in send.** Students use school Chromebooks signed in to their district accounts, at school and at home. The script is set to "Anyone within the district" (like his game hub), and the game sends through a script tag that carries the student's own district sign-in (`doGet` with `callback` and `d`, added to `tools/apps-script/report/Code.gs`; test button "Send as a signed-in student" on `sheet-check.html`). The script never reads who is signed in; records still carry only the code. A personal device sends nothing and uses "Copy my report". Unproven: a managed Chromebook may block it; his Chromebook test answers that. If it works, the game's sender gets this path in a prewritten prompt (S-221). If it fails, the choices are a Sheet on his personal account (codes only, outside the district, his call) or "Copy my report" only.

## How it works (Claude's design)

1. **Student code.** Random, such as `RR-7K4M`. No initials, ID numbers or class period. The first part of the code picks the teacher, so each teacher has their own Sheet and adding a teacher is one small prompt. The game asks for the code once on first launch and keeps it on the device.
2. **Records.** At the end of each level (and after a Rift Scan or Seal) the game sends one small record: code, date, level, counts, missed words from our own word lists, supports used, and which checker scored reading aloud. Never names, nicknames, audio or free text. Offline records wait on the device and send later.
3. **Receiver.** An Apps Script attached to the Sheet, set to run as the teacher with access "Anyone". It only adds rows. No record can be read back through it. Since version 3 (Dec 31) it answers one question: is the mic on for this code.
4. **The receiving address is in the game's public code.** Students at home cannot have a teacher type it into settings. The risk is junk rows; the Sheet ignores any code missing from its roster tab.
5. **The hub is the Sheet.** Report tabs sit behind the teacher's district login. No public page ever shows a student's numbers.
6. **Fallback if "Anyone" is blocked:** a "Copy my report" button; the student pastes the text into Google Classroom.

## Record format, version 1 (Claude, Dec 13; code `studio-code/S-217/teacherReport.ts`)

The game posts `{"format": 1, "records": [...]}` as plain text to the teacher's Sheet script, up to 25 records a post. The script answers `{"ok": true, "got": [ids]}`; only the ids it names leave the device, so a record is never lost and a resend is skipped. Waiting records stay on the device (up to 300; scans are never dropped) and go out when the device is online.

**Student code:** two-letter teacher tag, a dash, three random characters and a check character (`RR-7K4M`). Characters: 2 to 9 and consonants without L, S or Y, so no word can form and no character looks like another. Every single wrong character is caught when the student types it. Mr. Scott's tag is RR. The Sheet makes the codes (menu Rift Runners, Make 5 student codes). A device with no code keeps and sends nothing.

**Every record:** `v` (1), `id` (device tag, count, 3 random characters), `code`, `dev` (random 6-character device tag; a new tag means a new device), `kind` (`level` or `scan`), `at` (device time), `tz` (minutes from UTC).

**Level record** (one at every level end, win or loss; never Basic Training):

| Field | What it is |
|---|---|
| level, diff | Level id; the difficulty the result counts for (the lowest used, S-172) |
| win, stars, waves, anchor | Result |
| minutes | Battle start to end, pauses included |
| words, firstTry, madeUp, madeUpFirstTry | Words forged and right on the first try, all and made-up only |
| heard | Words where the student tapped to hear the word first |
| patterns | Each pattern: [right on the first try, words] |
| missed | Up to 40 words not right on the first try: word, pattern, made-up or not, `said` or `tap`, the wrong choices tapped first (up to 3), heard first |
| checker | Words scored by the speech worker (`azure`), Chrome's checker (`chrome`), or a tap (`tap`) |
| supports | Spanish helps and reading supports on, and "Voice fits: N" |
| use | Slow Blend, Spanish meanings, voice fit and Spanish fit matches, sound checks and how many right |
| seal | On a boss level: passage, length, `aloud` or `tap`, words right and total (tap: 1 or 0 of 1), words correct per minute (null on tap) |

**Scan record** (one per finished Rift Scan; `docs/RIFT-SCAN.md`): `scanNo` (on this device), `reason` (`start`, `end`, `teacher`), `minutes`, `groups` (each group: `real` and `made`, right of 2 each), `stoppedAfter`, `missed`, `passages` (each: `aloud` or `tap`, words right and total, words a minute, two questions with type `detail` or `inference` and right or not), `wcpmMiddle` (the middle of the three stories), `checker`. The start and end scans also carry `pieces`, one entry for each of their three parts.

**Never in a record:** names, nicknames, initials, student IDs, typed text, audio, or what the speech checker heard. Every word in a record comes from the game's own word lists or passages.

**The Sheet** (`tools/apps-script/report/Code.gs`): tabs Roster (codes, a note column, no names), Levels, Missed words, Scans (Baseline or Re-scan by date across devices), Holding (records for codes not on the Roster, at most 500), Checks (test records from `sheet-check.html`), Paste (for "Copy my report" text), and a hidden Ids tab. It only adds rows; nothing can be read back through the address. Setup steps: `docs/TEACHER-SHEET-SETUP.md`.

**Sheet script version 2 (Claude, Dec 29, 2026).** Scan groups as "right of 4", a column for the longer story and one for all words right, the real Rift Seal tap score ("tap check 1 of 3"), text cells kept as text ("true" stays true, "5 of 6" is never a date), and room for more than 1,000 missed words (the old script would most likely have failed there, and the game would have sent the same records again and again). New columns go at the right end, so old rows still line up. Old rows are left as they are: they are Mr. Scott's own test play, and their Data column holds the real scores. Test: `tools/apps-script/report/gs_test.cjs`.

## Baseline: the Rift Scan (Claude's call)

Mr. Scott proposed the first Rift Seal, moved to the start. Changed for one reason: students reread "The Rift Froze" many times at the World 3 boss level, so later scores on it would rise from practice alone.

- **When:** before the first level. Framed as calibrating gear. No name or wording that points at a reading deficit.
- **Changed Dec 29 (Mr. Scott):** the test stays at 48 words and three stories, and the end scan repeats it in three parts after World 8 Levels 1, 2 and 3 (S-554). The current plan is `docs/RIFT-SCAN.md`; the lines below are the first version.
- **Pattern check:** 12 groups of 2 real and 2 made-up words, World 1 to World 4, with a stop rule. Its own screen; Basic Training (the Studio placement) stays as it is and still opens levels. Full design and words: `docs/RIFT-SCAN.md` (Dec 13).
- **Cold reads:** three matched passages decodable through World 3 that appear nowhere else in the game, each with a detail and an inference question. The middle score is kept (`docs/RIFT-SCAN.md`, 0 flags).
- **Re-scan:** the same passages at set points (for example after each boss). Same text, no practice between.
- **New device:** the Sheet keeps the earliest scan as the baseline and labels later ones re-scans, so starting over cannot overwrite the true starting point.
- **Limits:** tap-mode students get no words-per-minute number. This is the game's own measure and does not line up with district benchmark norms.

## What the Studio build saves today (first look, Studio f69237a, Dec 13)

| The hub needs | Saved on the device today? |
|---|---|
| Each level played: date, win or loss, words, first-try count | Yes (`BattleRecord`) |
| First-try accuracy by pattern | Yes (`patterns`, `levelPatterns`) |
| Supports used (Spanish help, audio, sound checks, voice fits) | Yes (`AccommodationSnapshot`) |
| Placement result | Yes (`PlacementReport`) |
| Rift Seal words per minute | Partly; check `sealReading.ts` |
| Which words were missed | No |
| Which wrong choice was tapped | No |
| Comprehension answers by question type | No |
| Minutes played | No |
| Student code, sending, Rift Scan | No |

The first batch therefore saves the missing items on the device, then sends them.

## The free speech plan

- On a "too busy" answer (429) the code hands the word to Chrome's checker (read in `speech.ts`, not tested live).
- The monthly limit is the bigger risk. Claude recalls about 5 hours of audio a month on the free Azure plan; Mr. Scott should confirm on his Azure page. That is roughly 6,000 to 9,000 word reads, or 15 to 25 levels each for five students.
- When Azure runs out, reads fall to Chrome, which scores more loosely. Every record carries the checker, and the hub never mixes the two silently.

## The teacher page (Mr. Scott, December 29, 2026; replaces the hub list below where they differ)

**Approved December 31 (Mr. Scott: "that is good").** Build the page to match the mockup as it stands, version 1798741536-f196.

Class page first; picking a student opens that student's page. [Mockup](https://claude.ai/artifact/18poCkADnn4BKUAqM3ztV7) (private to him; five made-up students and his own playtest).

- **A student who plays straight through in one week (Mr. Scott asked, Dec 31):** the mockup has one, RR-5MZR, made up, reached from the link at the bottom of the class page. What changes: habits are shown day by day, growth world by world, the tries table lists all 41 levels, and the scan carries a caution because first and end scan are days apart. RR-5MZR is also a row on the class page now.
- **Class page:** code, a flag, the level now, words this week, first-try percent, what to teach next, and one line each for planning. Flags: the same level lost four times or more, made-up words far below real words, no play for 7 days. **Two more (Mr. Scott, Dec 31):** tries over the goal on more than half the levels of one world, with at least three of its levels played ("Over the goal in World 6"); and 10 or more levels won for the first time in 7 days ("12 levels in 7 days"). The numbers are Claude's and can be tuned once real rows arrive. A student can carry more than one flag. Flagged students come first.
- **Which levels are too hard (Mr. Scott, Dec 29, to balance the lower levels):** a grid on the class page, levels down and students across, with the tries each student needed for the first win, one difficulty at a time. A plus means still trying. Goals: Easy 1 to 2 tries, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12. A level is flagged when at least three students have tried it and more than half are over the goal. The first-try reading percent sits beside it: tries over the goal with good reading points at the level, and with weak reading points at the words. The student page lists each level with its tries, the waves lost in and the reading percent.
- **Balance rule (Claude):** one student never changes a number. A flagged level goes to the Lab first, then one prompt.
- **Eight more pieces of data (Mr. Scott said yes to all, Dec 29), on the student page only.**
  - Already in the records: sound mix-ups (`missed[].picks`, tapped words only); supports used (`heard`, `use`, `supports`, `checker`); the scan by skill, first and end (`groups`); play habits (days, minutes, words, from `at`, `minutes`, `words`).
  - The game must add them, in one Studio prompt, format version 1 with new optional fields so old records still work: (1) unfinished battles for this level since the last record; (2) what got past most, and towers built (the Level Report already has `leakedByCreature` and `killsByWeapon`; towers built needs a count); (3) words missed before and read right on the first try now, kept as a list on the device; (4) Battle Orders right on the first pick, and how many.
  - Built and tested as S-574 (Dec 31, Test 274): `left`, `past`, `towers`, `fixed`, `orders`, all optional. The Sheet needs no new columns: script version 2 keeps the whole record in the Data column. **Build the page from the Data column.** Older records lack the new fields; show "not saved yet".
  - Left out on purpose: seconds per word (no timers on reading), recordings, what the mic heard, names, grades, reading levels.
- **Gap to close first:** a battle that is quit, restarted or closed before the end makes no record today, so tries come out too low for a student who gives up. The game should count unfinished battles per level (only after the first word is forged) and send the count with the next record. Studio prompt plus one Sheet column.
- **Student page:** four totals; tries on each level; the lowest patterns with at least 10 words, each with its missed words; real and made-up words week by week; first scan and end scan; passages read aloud; report questions; a note to copy.
- **Never on the page:** a name, a reading level, a grade level, or a ranking of students against each other. Each student is measured against their own first scan.
- **Always list the missed words under a pattern.** In his data five of seven ai misses were one made-up word the mic refused.
- **Where:** inside his district Sheet. If it is a web page from the Sheet's script, only his own sign-in may open it.
- **Before the first five students:** the audit and the district's yes. Check that the weakest reader knows letter sounds, because World 1 starts at short vowel words.

### Built (Claude, December 31, 2026)

The page is in the Sheet script: menu **Rift Runners**, **Open the teacher page** ([picture with made-up students](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-PAGE-looks.jpg), [steps for Mr. Scott](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-SHEET-SETUP.md), part G).

- **It opens inside the Sheet, never at a web address.** The script's address is open to anyone, so the page is not on it. No function that returns student numbers can be called from outside; a test checks this.
- **It only reads.** It reads the Roster and the Data column of Levels and Scans, and writes nothing.
- **Playtest codes:** a Note on the Roster with the word "test" or "teacher" keeps that code off the class page and the grid. Its own page opens from a link at the bottom.
- **Codes with no battles yet** are listed under the class table.
- **The numbers behind the flags** are in one list, `RULES`, in `src/page-data.gs`: 4 losses on a level not won yet; made-up words 20 points below real words and under 70%, with 20 of each in the last four weeks of play; 7 days without play (a student who has won all 41 levels is left out); over the goal on more than half of the levels played in a world, at least 3 played, dropped 14 days after the last battle in that world; 10 first wins in 7 days.
- **Tries** count finished battles up to the first win. Quit battles show beside them.
- **Patterns, the made-up gap and "teach next"** look at the last four weeks of play, so old trouble fades. The first-try percent and the four totals cover all play.
- **Chart:** world by world when all play fits in ten days, then week by week, then month by month after 12 weeks.
- **Four changes from the mockup:** the levels grid has a button for each difficulty in use; the scan skills name only the sounds the scan really tests; scout report questions start to count in World 6, Level 2, because that is where the game saves them; a tip says when one word makes up most of a pattern's misses.
- **Files** (`tools/apps-script/report/`): change `src/receiver.gs`, `src/page-data.gs` or `src/page.html`, then run `node tools/apps-script/report/build.mjs`, which writes `Code.gs`. Never edit `Code.gs`. If level, pattern, tower or creature names change in the Studio, run `names.mts` first. Tests: `make_class_records.mts` plays made-up students through the game's own record code, `page_test.cjs` checks the page (59 checks), `gs_test.cjs` checks the receiving part (25 checks).

## Hub contents (to design with Mr. Scott once real rows arrive)

Class board (last played, minutes this week, level, flags for 7 days idle or stuck on one pattern); baseline against now; pattern map with real and made-up words apart; trouble words and mix-ups; comprehension by question type; fluency with the scoring note; supports used; small groups by shared need; an IEP-style progress note to copy.

## Build order

1. Done (Opus, Dec 13): the record format (above), the Rift Scan design and text (`docs/RIFT-SCAN.md`), the Sheet script, the Sheet check page, and the first batch: S-217 (the report logic, prewritten) and S-218 (the code question and the report settings).
2. Mr. Scott, before or beside the batch: set up a test Sheet on his personal account and send a test record from `sheet-check.html` (`docs/TEACHER-SHEET-SETUP.md`). Then the same on the work account, including the check from a device with no district sign-in. That answers the "Anyone" question.
3. Next batch (written Dec 13, Test 104): S-219 (Rift Scan logic and data, prewritten, plus its 12 word clips), S-220 (the Rift Scan screen and 10 voice lines), S-221 (Mr. Scott's work Sheet address in the game, prewritten). Claude's calls in this batch: while a scan is due no level starts; no right or wrong shown during the scan; a teacher can start, skip or end a scan in Teacher Mode.
4. Students do not start until the code entry, sending and Rift Scan are in, or their baseline is lost.
5. Hub tabs, designed with Mr. Scott once real rows arrive.

## Claude's cautions (said once, his call)

- Records with codes going to a district Sheet is the low-risk part.
- Voice clips from home go through his personal Cloudflare and Azure accounts. He chose mic on.
