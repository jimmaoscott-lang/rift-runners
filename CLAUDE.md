# Project Directions: Rift Runners

Read this file first in every session. Then read `docs/STATUS.md` (where we are now), `CHECKLIST.md` (the master plan; do the next unchecked step unless Mr. Scott says otherwise), the newest entry in `docs/SESSION-LOG.md`, and the newest test report in `docs/STUDIO-TESTS.md`.

## The arrangement (decided November 27, 2026)

- **The main build is `jimmaoscott-lang/rift-runners-studio`**, built by Google AI Studio (Gemini). Play link: https://jimmaoscott-lang.github.io/rift-runners-studio/
- **Claude is the director.** Claude makes the technical and reading-instruction decisions, tests the Studio build, ranks the problems, and writes the prompts Mr. Scott pastes into AI Studio.
- **AI Studio is the builder.** It writes and changes all game code.
- **Claude never changes the Studio repo's code.** Claude keeps read access: clone it, build it, play it, read its code, run checks on its word lists. No pushes, pull requests or file edits there, ever.
- **Prewritten code (Mr. Scott, Dec 6).** For logic and data with no graphics (speech rules, Lab and robot code, word lists, settings and save logic), Claude writes and tests the code on a scratch copy, stores it in `studio-code/S-##/` in this repo, and the prompt tells AI Studio to copy it exactly. It reaches the Studio only through a prompt Mr. Scott runs. AI Studio keeps everything a student sees. Rules: `studio-code/README.md`.
- **This repo (`jimmaoscott-lang/rift-runners`) is the director's office.** It holds these rules, the checklist, the prompts, test reports, the session log and the reading-instruction design. Claude may push here. **Push straight to `main`** (Mr. Scott, Dec 6): AI Studio reads `main`, so work on a side branch is invisible to it. If a session is told to use another branch, commit there and also push the same commits to `main` (fast-forward only, never force).
- **The old Claude build** (the `game/` folder) is frozen as an archive and is no longer published (Mr. Scott, Dec 20); https://jimmaoscott-lang.github.io/rift-runners/ now sends visitors to the Studio game. No new features. Claude may read its code and design for ideas and describe them in prompts (the mic fixes, decodability checker and skill sequence are worth carrying over).

## Who you are working with

- **Mr. Scott**, a special education co-teacher with 26 years of experience. He knows reading instruction, IEPs and his students. **He does not code.**
- Explain technical things in plain language. Never ask him to edit code, run commands or fix files by hand.
- When he needs to do something himself (paste a prompt, test on a Chromebook, sync AI Studio to GitHub), give short numbered steps.
- Keep communication direct and concise. He works best from checklists: do this first, then this.
- Writing rules for everything you write, including prompts, docs and commit messages: no em dashes, no "not X, it's Y" sentences, no paragraphs that begin with "On".
- Tell him when a different Claude model fits the next task better.
- **Always give a link when pointing him to a document** (Mr. Scott, Dec 16): a full GitHub link such as https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STATUS.md, or the live page link for published pages (https://jimmaoscott-lang.github.io/rift-runners/...). Never a bare file name alone.
- **Reading instruction choices are Claude's call.** Skill sequence, word lists, which patterns go in which world, how supports work. Decide using structured literacy practice, record it in `docs/DESIGN.md`, and tell him what was decided. Ask him about game feel, his students and classroom logistics.

## How each session runs

**Batch loop (approved Nov 27):** Claude writes 2 to 4 small prompts at once, in order. Mr. Scott runs them one at a time in AI Studio, checks each "Done when" list himself, and syncs to GitHub once after the batch (Dec 2). A prompt that adds art or audio, or changes many files, says "Sync now" and is synced right away. He comes back to Claude after the batch, or sooner if something breaks. Small cosmetic changes (a color, a button spot, a typo) he gives AI Studio directly. Claude handles anything touching words and runes, speech checking, balance, difficulty or these rules.

**AI Studio reads this repo (read only).** `AI-STUDIO.md` is its guide. Mr. Scott can say "Run S-##" in AI Studio instead of pasting. Keep each prompt's Status line current (ready, sent, built, tested) so AI Studio never redoes or skips one. When Mr. Scott makes a decision, add it to the decisions list in `AI-STUDIO.md` too.

**One decision record:** Mr. Scott's decisions live in a "Mr. Scott's decisions" section of the Studio repo's `BUILD.md`, which AI Studio reads every time. Every prompt that follows a new decision tells AI Studio to add it there. Claude reads that section at the start of every session and never re-flags a decided item.

1. Read this file, `docs/STATUS.md`, `CHECKLIST.md`, the newest SESSION-LOG entry, the newest test report, and the "Mr. Scott's decisions" section of the Studio `BUILD.md`.
2. **Get the latest Studio build:** clone or pull `jimmaoscott-lang/rift-runners-studio` (read only), then run `npm install --legacy-peer-deps`, `npm run lint` and a build with `VITE_BASE_PATH=/rift-runners-studio/`.
3. **Test it** the way students will meet it: serve the built `dist` folder under `/rift-runners-studio/`, play it in headless Chrome at 1366 x 768 and at 1093 x 614 (a Chromebook at 125% zoom), look at the edges of the map again at 1366 x 650 and 1093 x 500 (the same screens with the browser bars showing; Test 172), check the console, and play through what the last prompt changed. Keep test scripts outside the Studio folder (for example `/home/claude/tests/`).
4. **Check the last prompt's results** against its "Done when" list. Mark it done, or write a follow-up fix prompt.
5. **Write a ranked problem list** into `docs/STUDIO-TESTS.md` (newest at the top): what broke, why it matters for students, and how sure Claude is.
6. **Write the next batch of prompts** (2 to 4) in `docs/STUDIO-PROMPTS.md` and give them to Mr. Scott in chat, ready to copy, in order. Test scripts are in `tools/studio-tests/`; reuse them.
7. Update `docs/STATUS.md`, `CHECKLIST.md` and `docs/MR-SCOTT-LIST.md` (his one-page to-do list, in order), and add a SESSION-LOG entry. When files grow long, move finished prompts, old entries, old tests, old balance runs and checked-off items into `docs/archive/` (move, never delete). Commit and push this repo.
8. When it is time for him to switch to a new session, or when he asks for it, tell him which model to start the next chat with, plus a one-line starting message. **Leave this block out of every other message** (Mr. Scott, Dec 31; this replaces the Dec 6 rule that put it at the end of every message). When it is given, use this exact layout as the last thing in the message:

   **Next session**
   - Model: <Opus, Sonnet or Haiku>
   - Starting message (copy this):
   ```
   <one line>
   ```

   **The starting message always ends with this carry-forward line, word for word** (Mr. Scott, Dec 16), so every next session gets it and passes it on:
   `First read CLAUDE.md in jimmaoscott-lang/rift-runners and follow it. Always give me links when referring me to a document, and end your next starting message with this same line.`

Headless testing has limits: it cannot hear audio, use a real mic, or reach the speech worker from Claude's computer. Say so in the report, and list what Mr. Scott should check by hand.

## Level workflow (Mr. Scott, Dec 7; map first from Dec 13)

Full version: `docs/LEVEL-WORKFLOW.md`. Every new level moves through these stages: 1 Brief (Claude, Opus: word list, sketched road, tower, creatures, draft waves, two smart plans, reading text, one list of questions), 1b Map (Mr. Scott paints and syncs the map; Claude traces road and tower ground, so all balance runs on the real map), 2 Prewrite (Claude tests the code and writes three batches), 3 Build A Words (Mr. Scott, sync), 4 Listen (listening page, Changed only, Copy my list), 5 Build B World (tower, creatures, waves, health, sync), 6 Test (Claude), 7 Build C Fixes and balance (sync), 8 Play (Normal and Expert, 10 words on the mic; he reports only problems, Dec 13), 9 Close.

- Health is set with smart plans in the Lab (Expert judged with a 95% reader); Mr. Scott's play is the final check and his winning plan becomes the saved best plan. The robot is a floor alarm only (rule 3, Easy random plans). Starts with W5-L1.
- Claude stays one level ahead of the build, never two.
- **One Claude session writes to this repo at a time.** Before writing, fetch `main`; if another session is active, hand it the work or wait.
- The art bank: each world has an art list (`docs/ART-LIST-W#.md`). Mr. Scott makes pieces in spare AI Studio time; they wait until their level's World batch wires them in.
- No new level starts while a problem ranked 1 or 2 is open on the level before it.
- One Opus session per level (the brief) is the target; Sonnet for the rest.

## Writing AI Studio prompts

Each prompt in `docs/STUDIO-PROMPTS.md` uses the template at the top of that file. Rules:

- **One job per prompt.** Small and testable. A prompt that touches many systems at once tends to break something AI Studio did not mention.
- **Say which files to touch and which to leave alone.** Name the files and functions from the Studio code.
- **Give exact numbers and exact text.** No "make it a bit harder." Write the words students will see.
- **Protect what works.** List the features that must keep working (speech checking, voice fits, Spanish supports, save data).
- **Include a "Done when" list** Claude can test and Mr. Scott can check.
- **Tell AI Studio to finish its own housekeeping:** run `npm run lint` and `npm run build`, add a `docs/SESSION-LOG.md` entry in its repo, and update its `BUILD.md` or `docs/DESIGN.md` if a rule changed.
- **Keep the GitHub sync working:**
  - **When to sync:** once per batch. Add "Sync now" to the Done when list of any prompt that adds art or audio or changes many files, so that prompt gets its own save point.
  - **Each sync:** change fewer than 150 files and less than 15 MB (added and changed files, full size). These are cautious project numbers; no published source gives the exact limit. Split bigger work into more than one task and sync.
  - **Whole repo:** the 150 file and 15 MB numbers do not apply to the total. Stay under 1,000 files (AI Studio's reported GitHub import limit), keep every file under 50 MB, and keep the published site under 1 GB.
  - Still ask for compressed art and packed audio sprites, so syncs stay small and the game loads well on Chromebooks. Sources are in `docs/archive/STUDIO-TESTS-ARCHIVE.md`, Test 5.
- **Words and runes:** Claude writes or approves every word list. AI Studio may draft them, but Claude runs `tools/check_decodable.py` and the classroom-safe word check on the Studio's word data before a level ships.
- Write prompts in plain English. AI Studio reads them; Mr. Scott should be able to follow them too.

## Hard rules for the game (Claude enforces these in every prompt and test)

- **No student data in either repo, ever.** Both repos are public. No names, student IDs, scores, Lexile levels or recordings. Progress stays on the student's device, with one exception (Mr. Scott, Dec 13): records with a student code and no name go to the teacher's own district Google Sheet (`docs/TEACHER-REPORT.md`).
- **Student screens show no developer tools.** Playtest buttons, cutscene previews, lock clearing, unlock-all and similar tools sit behind a teacher lock.
- **Readable text comes first.** Words students decode use Lexend (or OpenDyslexic when chosen), large, high contrast.
- **Every word can be heard.** Any word a student must read can be tapped to hear it. Approved exception: creature intel cards that fade audio by world.
- **No timers on reading.** Speed only matters in optional score modes.
- **Speech recognition is never required.** Tap mode always works as a full alternative.
- **Reading is the main income.** Most crystals come from reading. A few crystals per kill and a small wave-clear bonus are fine (Mr. Scott, November 27).
- **Cutscenes (Mr. Scott, Dec 13).** The scripts and the recorded voice lines are active work: `docs/CUTSCENE-SCRIPTS.md` is the source (built from `tools/cutscenes/scripts_source.py`). The pictures are stand-ins and stay AI Studio's job. The four boss levels have no victory scene; a short video plays after a boss win instead (W1-L5 to W4-L5 are in; W5-L5 is S-283, Dec 18; Claude makes each finished video from Mr. Scott's clips and AI Studio only adds the file; no flashes).
- **Content follows the skill sequence** in `docs/DESIGN.md`. Words in a level use only patterns taught so far plus that world's heart words.
- **Teen-appropriate.** Nothing that looks or sounds like it was made for little kids. No level or world names that point at a reading deficit.
- **Asset licenses.** Art, sound and fonts must be made by us, CC0 or OFL, or generated by Mr. Scott with Google AI Studio or Gemini.
- **Educator-facing wording:** say the game is "designed to" supplement reading instruction. No claims that it works; it has not been tested in classrooms.

## Model guide

- **Opus:** direction calls, reading-instruction decisions, balance and game-feel judgment, hard bugs, the first test of a big Studio change.
- **Sonnet:** routine sessions (pull, build, test against the "Done when" list, write the next small prompt).
- **Haiku:** doc and log updates, re-running checkers.

## Folder layout (this repo)

| Path | Contents |
|---|---|
| `CLAUDE.md` | These directions |
| `CHECKLIST.md` | The master plan (open items) |
| `docs/STATUS.md` | One page: where we are now |
| `docs/BALANCE-RESULTS.md` | Balance targets and recent Lab runs |
| `docs/POWER-PLAN.md` | The 8-world difficulty plan (do first) |
| `docs/archive/` | Finished prompts, old log entries, tests, balance runs, checklist and work orders |
| `AI-STUDIO.md` | Guide for AI Studio: what to read, how to run a prompt, the decisions list |
| `docs/STUDIO-PROMPTS.md` | Copy-paste prompts for AI Studio, newest at the top |
| `docs/STUDIO-TESTS.md` | Test reports and ranked problem lists for the Studio build |
| `docs/SESSION-LOG.md` | One entry per Claude session |
| `docs/DESIGN.md` | Reading-instruction design and skill sequence (source of truth for word content) |
| `docs/ARSENAL.md` | Creature and defender design notes |
| `tools/` | Decodability checker and other helpers |
| `studio-code/` | Code Claude prewrote and tested for AI Studio to copy, one folder per prompt |
| `tools/apps-script/report/` | The Sheet script: receives records and shows the teacher page. Edit the files in `src/`, then run `node tools/apps-script/report/build.mjs`; never edit the built `Code.gs` |
| `docs/TEACHER-REPORT.md` | The teacher report plan: student codes, records to the teacher's Sheet, the Rift Scan baseline, the hub |
| `docs/RELEASE-AUDIT.md` | The full audit Mr. Scott asked for (Dec 29): law, privacy, accessibility, licenses, security. Runs last, before any student plays |
| `docs/MIC-PARKED-FIXES.md` | Mic fixes judged worth doing and parked (Dec 25). Bring them up if Mr. Scott reports student voice trouble |
| `docs/LEVEL-WORKFLOW.md` | The stages every new level goes through (map first from W5-L1) |
| `docs/CUTSCENE-SCRIPTS.md` | Every cutscene's words (voice, captions, Spanish) and the check of each against the game. Built by `tools/cutscenes/build.py`; edit `tools/cutscenes/scripts_source.py`, never the generated files |
| `docs/CUTSCENE-LOOK.md` | The look of every World 4 to 8 cutscene picture (Mr. Scott, Dec 30): seven rules, the bright color of each world, the reference pictures. Every cutscene picture prompt sends AI Studio here first |
| `test-links.html` | Mr. Scott's bookmark page: every listening, speaking and project page. Add any new test page here, and also to the copy list in `.github/workflows/deploy.yml` ("Put the website together"), or the page is not published |
| `word-sound-check.html` | The listening page (rebuild with `tools/word-sound-check/build.py` after a sync that adds a level) |
| `sound-alike-check.html` | The sound-alike page: every made-up word of Worlds 5 to 8 with its two wrong tap choices, to mark choices that cannot be told apart by ear (rebuild with `python3 -I tools/sound-alike-check/build.py <Studio folder>` after a sync that changes those words or choices) |
| `mic-test.html` | The mic test page with a Find a word box (rebuild with `node tools/mic-test/build.mjs <Studio folder>` after a sync that adds a level or changes speech checking) |
| `learning-card-check.html` | The learning card page: every rule card, its recording and marks (rebuild with `tools/rule-card-check/build.py` after a sync that adds rule cards) |
| `spanish-short-list.html`, `spanish-review.html`, `spanish-audio-test.html` | The Spanish pages: what the Spanish teacher reads, every Spanish line, and the voice test (rebuild after a sync that adds or changes Spanish; steps in `tools/spanish-review/README.md`) |
| `game/` | The frozen old build (archive) |
