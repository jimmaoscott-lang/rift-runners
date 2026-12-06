# S-121: Tap only mode (no microphone), prewritten and tested code

Written and tested by Claude on Studio commit 82d82d1 (December 6, 2026), in a private copy. Reworked the same day after Mr. Scott decided the setting is OFF by default (the mic stays on as today; a teacher turns Tap only mode on per device if IT asks for no microphone). Prompt S-121 tells AI Studio to copy the logic exactly. AI Studio keeps the look: layout, colors and spacing of the new Settings row and note.

## What is in this folder

Every `*.edits.txt` file is a list of small edits for one Studio file. Each edit says: find this exact text (it appears once), replace it with this exact text. Apply them in order. Claude checked by script that applying all of a file's edits to the 82d82d1 version gives exactly the file Claude tested, byte for byte. If a FIND text is not in the file, stop and tell Mr. Scott.

| File here | Goes to | Kind | What it does |
|---|---|---|---|
| `metrics.ts.edits.txt` (4 edits) | `src/lib/metrics.ts` | LOGIC, copy exactly | `tapOnlyMode` in `GameSettings`, `false` in `DEFAULT_SETTINGS`, the `loadProgress` line that makes a missing value mean OFF (only an explicit `true` turns it on), the "Tap only mode (no microphone)" line in `readingSupports` |
| `speech.ts.edits.txt` (4 edits) | `src/lib/speech.ts` | LOGIC, copy exactly | `private tapOnly = true`, `setTapOnly()`, `isTapOnly()`, the guard at the top of `ensureWarmPipeline()`, `initAzure()` and `engine()` |
| `App.tsx.edits.txt` (4 edits) | `src/App.tsx` | LOGIC, copy exactly | `azureStatus` starts as 'off' only when the saved setting is on (otherwise 'checking', as today), the startup effect, the new second effect, the `tapOnly` prop to the tutorial |
| `tutorial.ts.edits.txt` (2 edits) | `src/data/tutorial.ts` | LOGIC, copy exactly | `tapOnlyEn` and `tapOnlyEs` on the step type and on step 6 |
| `SpotlightTutorial.tsx.edits.txt` (7 edits) | `src/components/SpotlightTutorial.tsx` | LOGIC, copy exactly | the `tapOnly` prop, the silent step 6 (no clip, no computer voice), the swapped text |
| `RuneForgePanel.tsx.edits.txt` (7 edits) | `src/components/RuneForgePanel.tsx` | LOGIC for the state and guards, look is AI Studio's | tap only texts, hides the "Voice check" line, clears leftover mic text if a teacher turns the setting on mid-level |
| `SettingsModal.tsx.edits.txt` (5 edits) | `src/components/SettingsModal.tsx` | ON-SCREEN, tested starting point | the toggle row, the hidden section, the note line, the running mic test guard |
| `EllSupportModal.tsx.edits.txt` (1 edit) | `src/components/EllSupportModal.tsx` | ON-SCREEN, tested starting point | the grey Spanish note |
| `S-121.patch` | all of the above | reference only | The whole change as one unified diff on a clean 82d82d1 (`git apply` works). Use the edits files first. |
| `s121_check.py`, `stage1_network_check.py`, `s121_speech_unit.mts`, `s121_default_compare.py` | not for the Studio | Claude's tests | See below |

On-screen parts: AI Studio may change classes, spacing and icons. The exact words and the behavior must stay.

## What Claude tested (private copy of 82d82d1 plus this change)

All run against the built `dist` served under `/rift-runners-studio/`.

- `npm run lint`: pass. `npm run build` with `VITE_BASE_PATH=/rift-runners-studio/`: pass.
- Default OFF behaves like the unpatched build: `s121_default_compare.py` loads the patched build and the unpatched 82d82d1 build in fresh browsers. Both make the same two `/health` requests (local `/api/speech/health` and the speech worker) at the same time (within 0.8 s), and the title screen's voice label goes through the same texts: "Checking..." then "Browser Mic Ready". Both show the Voice Verification section in Settings. PASS.
- `stage1_network_check.py --expect-mic` (fresh browser, default OFF): PASS. The `/health` request is made (the container proxy refuses it, so the game falls back to the Chrome engine, as expected here) and SAY IT is there.
- `stage1_network_check.py --expect-tap-only`: PASS. It turns the setting ON through the teacher lock, reloads in the same browser profile and counts only the reloaded page: only the game's own address, `fonts.googleapis.com` and `fonts.gstatic.com`, no speech or Azure request, no mic text on the title screen, in Settings or in the level.
- `s121_check.py` at 1366 x 768 and at 1093 x 614: 41 of 41 checks pass at both sizes. It hooks `getUserMedia`, `SpeechRecognition`, `rec.start`, `speechSynthesis`, audio playback, fetch and XHR.
  - Fresh browser (default OFF): one `/health` request on load, no "Tap Mode Ready" flash, a student sees the Voice Verification section and no tap only toggle, step 6 shows the original text, SAY IT and the Voice check line are in the level, Level 1 played by tapping (9 words), and a positive control with a fake microphone shows SAY IT really reaches `getUserMedia`.
  - Teacher turns it ON in the middle of the level (no reload): SAY IT, the Voice check line and any stale mic text vanish, the live microphone stream ends, no new speech request. Turned OFF again: one more `/health` request and SAY IT is back.
  - Teacher turns it ON, then reloads in the same browser: ZERO speech requests after the reload (worker, Azure, local path), no mic text on the title (also while loading), no Voice Verification section for a student, step 6 shows the tap only text with no clip and no computer voice (also when "Hear this step again" is pressed), the M key does nothing, `getUserMedia`, `SpeechRecognition` and `rec.start` are never called, Level 1 played by tapping, console clean, the Progress Note lists "Tap only mode (no microphone)". Turned OFF and reloaded: the health check runs again.
  - Old save with no `tapOnlyMode`: loads with the toggle Off, health request made, Voice Verification controls shown, Progress Note does not list it.
  - Turning it ON while the Settings microphone tester is listening: the microphone is released, the tester resets and no stale result appears when it is turned Off again.
- `s121_speech_unit.mts` (no browser): 13 of 13 checks pass. With the safe start flag, `engine()` is 'off', `initAzure()` returns false with zero fetches, `listen()` returns outcome 'down', calling the private `ensureWarmPipeline()` directly throws `Tap only mode` and never reaches `getUserMedia`, and that error does not set `micBlockedReason`. After `setTapOnly(false)` (what App does at startup with the setting off) the health request is made; after `setTapOnly(true)` `engine()` is 'off' again at once.
- Scoring code is untouched. The diff to `speech.ts` has four hunks, all inside `class SpeechVerifier`, and removes no line. Everything before the class (all scoring, voice profiles, Spanish L1, grace, calibration and WAV code) is byte for byte the same (same md5).
- Same results with the setting Off as on the unpatched copy: `mic_replay.mts` on the three fixtures in `tools/studio-tests/mic-fixtures/` in plain, grace and Spanish modes, `s103_table.mts` (all 92 rows, three modes) and `s117_long_closed.mts` give identical output files from the patched and the unpatched `speech.ts` (`diff -r` shows no difference).
- S-122 on top: its patch and edits apply cleanly after this change, `teacher_code_rule_test.mts` (62 of 62) and `s122_check.py` (63 of 63 at both sizes) pass.

## What Claude could not test

- Hearing audio, a real microphone, or the real speech worker (blocked from this computer). Mr. Scott should check by hand on his own device that nothing changed with the default (SAY IT and the mic test work), that turning the setting On removes them, and on a school-like Chromebook with the setting On that a fresh load shows no speak button.
- The only console messages that appear in the test setup come from the test machine, not the game: no favicon on the local server, the local-only `/api/speech/health` path (it does not exist on GitHub Pages), and the container refusing the speech worker.

## What Claude changed from the first draft of the prompt, and why

0. The default is OFF (Mr. Scott, Dec 6). Everywhere the first draft treated "not explicitly false" as on, the code now reads `=== true`: `loadProgress`, App (startup, second effect, the tutorial prop, the starting `azureStatus`), `SettingsModal`, `RuneForgePanel` and `EllSupportModal`. The safe start inside `speech.ts` (the flag starts true) is kept: App sets it from the saved setting in the startup effect, right before the same `initAzure()` call as before, so with the setting OFF startup is unchanged (tested against the unpatched build), and with it ON a reload makes no speech request.

1. A new public method `isTapOnly()` on the speech object. App uses it so a slow health answer that arrives after a teacher turned tap only back on cannot flip the status to "azure". `setTapOnly(true)` also sets `azureOnline = false` so a stale "online" is never reused.
2. In `App.tsx` the second effect compares with the last value instead of "skip its first run". It is safe in React's double-run development mode and does nothing on the first run. The `azureStatus` state starts as 'off' only when the saved setting is on, so a device with it on never flashes "Checking..."; with the default OFF it starts as 'checking', exactly as before.
3. In `SettingsModal.tsx` the toggle does not call `speech.stop()` itself (the first draft said it should). App already stops the microphone the moment the setting changes. Calling it earlier made the running test report a result after the reset. The toggle clears the test state, and `runMicTest` drops its result if tap only is on by the time it returns.
4. `RuneForgePanel.tsx`: if a teacher turns the setting on in the middle of a level, a result that arrives late is dropped and the text goes back to "Read the word. Tap the sound that matches it, then press Forge." Without this, "Press SAY IT" and "azure: cancelled" stayed on screen.
5. In `SpotlightTutorial.tsx` the small Spanish speaker button on step 6 is also silent in tap only mode (it uses the computer voice, and the prompt says no computer voice for that step).
6. Settings for a teacher: the section heading "Voice Verification" stays with the toggle and the line "Engine: Tap Mode Only (no microphone)". The engine line is a small addition so the heading never says "Azure" or "Browser Speech" while tap only is on.
7. The title screen keeps its existing "Voice Verification: Tap Mode Ready" label (TitleScreen.tsx is left alone). It is not microphone text. The prompt's Done when now says so.
8. The "Teacher Note" is on the end-of-level screen. The Settings button is "Copy Progress Note". Both are built from the same `readingSupports` list, so the new line shows in both. Claude tested the Progress Note.
9. `stage1_network_check.py` had a false alarm: the Settings voice picker says "your recorded Azure voice library". That is the game's own recorded clips, not the speech service. The script now ignores that phrase. The script also now fails `--expect-mic` if any host other than the speech worker shows up.

Line numbers in the prompt were right (about 686 and 970 for the Voice Verification section, about 680 and 1247 in `RuneForgePanel.tsx`).

## How to re-run Claude's tests (not needed by AI Studio)

Serve the built `dist` under `/rift-runners-studio/` on a port above 9000, then:

```
python3 -I s121_default_compare.py http://localhost:PORT/rift-runners-studio/ http://localhost:OLDPORT/rift-runners-studio/
python3 -I s121_check.py http://localhost:PORT/rift-runners-studio/ 1366 768
python3 -I s121_check.py http://localhost:PORT/rift-runners-studio/ 1093 614
python3 -I stage1_network_check.py http://localhost:PORT/rift-runners-studio/ --expect-tap-only
python3 -I stage1_network_check.py http://localhost:PORT/rift-runners-studio/ --expect-mic
<studio>/node_modules/.bin/tsx s121_speech_unit.mts <studio>/src/lib/speech.ts
```
