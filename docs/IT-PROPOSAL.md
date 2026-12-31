# IT Proposal, Dashboard Plan and School Sign-in Option

**Going to the meeting? Use the [notes for the technology meeting](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TECH-MEETING.md) (December 31). The addresses below are from December 6 and are out of date.**

Started December 6, 2026. This file holds three things for the school IT conversation: the proposal, the dashboard plan and the school sign-in option.

## Status of the three items

| Item | Where | Notes |
|---|---|---|
| IT proposal | Claude doc: https://claude.ai/artifact/FAqd9Pu8RVHYaUwEzhrT2H | Full text lives in the doc (Mr. Scott edits it there). Summary under "Proposal text" below. Updated Dec 6 with the code check findings from this file. |
| Dashboard plan | This file, "Dashboard plan" | Planned, not built. |
| School sign-in option | This file, "School sign-in option" | Offered to IT as a choice for Stage 3. |

Related open item: CHECKLIST.md, "Mr. Scott emails IT" (the four addresses, a student login, a student Chromebook).

## Studio build check against the proposal (Dec 6, Studio 7c7dc69, code read only)

This is a code read of `jimmaoscott-lang/rift-runners-studio`. It has not been played in a browser for this check, so the mic answer below is from the code, not a live test.

### 1. Is the mic off by default?

Yes, by the code. Nothing asks for the microphone when the game loads.
- The only call to `getUserMedia` is in `ensureWarmPipeline` (`src/lib/speech.ts`), and it is reached only from `listen()`, which runs when a student taps a speak button (Rune Forge, Quick Voice Check, Settings voice test).
- The browser's own permission prompt appears at that first tap. Tap mode always works without it (`speakFirst` defaults to 0, so reading by tapping is never gated behind speaking).
- Default settings (`DEFAULT_SETTINGS`, `src/lib/metrics.ts`): `speakRunes: true` means spoken runes are offered, not that the mic is open.
- Once a student has used a speak button, the page keeps a warm mic stream for faster response in that session (`warmStream`). It is released on `releaseMicStream`. Worth telling IT: the mic light can stay on after a speak tap until the page stops it. To verify in a browser next session.

### 2. What addresses does it call?

On the live GitHub Pages site (`isStaticHosting()` is true on `*.github.io`):

| Address | Why | When |
|---|---|---|
| `jimmaoscott-lang.github.io` | The game, art, audio clips, manifests | Every load |
| `fonts.googleapis.com` and `fonts.gstatic.com` | Cinzel and JetBrains Mono fonts (`index.html`) | Every load |
| `rift-runners-speech.jimmaoscott.workers.dev` | Speech checking: `/health` on every load, `/check` (a short 16 kHz WAV of the student's reading plus the target word) only after a speak tap | Health on load; audio only after a tap |

Not used on GitHub Pages: `/api/speech` and `/api/tts/cutscene` are local server routes (`server.ts`) and are skipped on static hosting. No analytics, trackers or third-party scripts were found in `index.html` or `src`.

**One gap to settle before the IT email goes out.** `src/lib/speech.ts` also starts the browser's own speech engine (`SpeechRecognition` / `webkitSpeechRecognition`, `rec.start()` at lines 2095 and 2348) as a backup. In Chrome that engine sends audio to Google's speech service, so a strict filter may need a Google address that is not on the four-address list. Claude has not confirmed which hostname Chrome uses, and a headless run cannot reach it. Ask IT to test with a student login, or have AI Studio switch the Chrome engine off when Azure is online. This is a decision for Mr. Scott.

**Student recordings.** Audio goes to the Cloudflare worker, which forwards it to Azure Speech for scoring. Neither repo stores recordings. Voice fits and progress stay in the device's localStorage.

### 3. Is Copy Teacher Note there?

Yes.
- Results screen: `Copy Teacher Note` button (`src/components/ResultsScreen.tsx`, lines 139 to 150 and 392 to 407), using `formatBattleTeacherNote` and `formatPlacementTeacherNote` (`src/lib/metrics.ts`).
- Settings: an overall note via `formatOverallTeacherNote` (`src/components/SettingsModal.tsx`, line 141).
- It copies text to the clipboard on the student's device. Nothing is sent anywhere.
- Open item from CHECKLIST.md: check the note against the IEP note format.

### Other things IT may ask about
- The teacher lock code is a default in the public source (`teacherCode: 'rift2026'` in `DEFAULT_SETTINGS`). Anyone reading the repo can see it. Fine for keeping students out of developer tools; not a security control. Consider letting the teacher change it on first use.

## Proposal text

The full proposal is the Claude doc linked above ("Rift Runners: Proposal for IT and Student Data Privacy Review"). Summary:

- **Three stages, approved one at a time.** Stage 1: tap mode, mic off, no student information leaves the Chromebook; IT unblocks `jimmaoscott-lang.github.io` and the two Google Fonts addresses. Stage 2: read aloud (voice clips to Azure through the Cloudflare worker, never kept); needs a privacy review and a parent notice or consent decision. Stage 3: reports to a Google Sheet in the district's Google Workspace.
- **Stated plainly to IT:** the worker and Azure resource are on Mr. Scott's personal free accounts; Chrome's backup engine sends audio to Google; the teacher lock's starting code is public and is not a security control.
- **Rights (Mr. Scott, Dec 6):** the developer retains all rights to the program; district approval transfers none.
- **Limits:** the proposal is a design description, not legal advice. Claude did not look up current FERPA, COPPA, Texas law or vendor audio retention terms; the district privacy officer confirms those.

**Owed before Stage 1 (from the code check above):**
1. A teacher-locked Stage 1 setting: speak buttons hidden and no `/health` call to the speech worker. Prompt written Dec 6: S-121 (waits for Mr. Scott to confirm the default).
2. Teacher can change the teacher lock code. A bare change box already exists in Settings; S-122 (written Dec 6) makes it safe and closes the public Builder code on devices with a custom code.
3. Chrome backup engine: Mr. Scott chose a teacher switch, off by default (Dec 20). Prompt S-339 written.
4. Bundle Cinzel and JetBrains Mono in the game to drop the two font addresses: prompt S-338 written Dec 20.
6. Families: privacy page https://jimmaoscott-lang.github.io/rift-runners/privacy.html and parent letter https://jimmaoscott-lang.github.io/rift-runners/parent-letter.html (Dec 20).
5. A live browser test that only the Stage 1 addresses are contacted. Baseline run Dec 6 (docs/IT-STAGE1-CHECK.md): today the only extra address is one `/health` call to the speech worker at page load. Rerun with `tools/studio-tests/stage1_network_check.py` after S-121.

## Dashboard plan

**Dec 13:** Mr. Scott is going ahead before the district answers. The current plan and order are in `docs/TEACHER-REPORT.md`; the table below is the Dec 6 version.

Based on `docs/DESIGN.md` sections 11 and 12 (written for the old build, never built). No admin view existed in any doc before Dec 6; the admin part is new.

| Phase | What gets built | Data leaves the device? |
|---|---|---|
| 0 | Run S-93. List what the Studio build records today against DESIGN.md section 12.2. | No |
| 1 | Teacher screen on the device, behind the teacher lock: one student's report with a progress graph, the IEP-style summary, print or download. Closes the checklist line "Teacher report with a simple progress graph". | No |
| 2 | Student code entry, and a record sent to the teacher's Google Sheet at level end (Apps Script). Records wait on the device when offline. The sheet's address is typed into teacher settings, never stored in the code. | Yes, to the district's Google account only |
| 3 | Teacher dashboard in the sheet: class overview, flags (7 days without play, stuck on one pattern), student report, date filter, scoring note on every WCPM number. | Same |
| 4 | Admin dashboard: a second sheet with totals only by class (students active, minutes per week, levels finished, patterns mastered). No single-student rows; small groups hidden or combined. | Same |

Blocked until: S-93 save check, IT unblocks the addresses, district approves a Google Sheet for progress records.

Decisions still open for Mr. Scott: who the admin is and what they want to see; totals only (Claude's recommendation) or single students by code; whether other teachers will use the game.

## School sign-in option

Offered to IT in the proposal as a choice for Stage 3 (Mr. Scott, Dec 6). Stage 1 stays without sign-in.

- Students sign in with their district Google account in place of a student code. IT can limit it to the school's students in the Google admin console, and ideally registers the sign-in inside the district's own Google account.
- Gains: progress follows the student across Chromebooks; no code-to-name list; the reports sheet accepts records only from signed-in district accounts.
- Costs: the game then handles a school email (a direct identifier), so "no accounts, no names" holds for Stages 1 and 2 only; IT must approve the sign-in for student accounts; the email may go only to Google and the district sheet, never to the speech worker or either repo.
- If IT picks sign-in, the rule "progress stays on the student's device" changes and goes on Mr. Scott's decisions list.
