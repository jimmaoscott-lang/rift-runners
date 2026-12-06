# IT Proposal, Dashboard Plan and School Sign-in Option

Started December 6, 2026. This file holds three things for the school IT conversation: the proposal, the dashboard plan and the school sign-in option.

## Status of the three items

| Item | In this repo? | Notes |
|---|---|---|
| IT proposal | Text not yet logged | The wording was not in the chat or the repo when this was started. Paste it and Claude adds it under "Proposal text" below. |
| Dashboard plan | Text not yet logged | Same. |
| School sign-in option | Text not yet logged | Same. |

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
(Paste here.)

## Dashboard plan
(Paste here.)

## School sign-in option
(Paste here.)
