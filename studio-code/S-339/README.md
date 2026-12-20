# S-339: Chrome backup checker switch

Tested Dec 20 on a scratch copy of Studio cc62619 (with S-338 not applied): the 7 edits apply, each FIND once; `npm run lint` and `npm run build` pass.

- `edits.txt`: the 7 edits for AI Studio, in order (metrics.ts 3, speech.ts 1, App.tsx 2, SettingsModal.tsx 1).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: adds a setting `chromeBackup` (default false). `speech.getSpeechRecCtor()` returns null unless it is on, so Chrome's speech engine never starts unless a teacher turns it on. A teacher-locked switch in Settings, "Chrome backup checker", sits under Voice Verification beside Tap only mode.

Not tested: the switch in a browser with a real mic.
