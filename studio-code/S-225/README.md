# S-225: Teacher Mode can pause sending records

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 4026d4c (S-222 and S-223 synced). Nothing was pushed to the Studio.

## What it does
`teacherReport.ts` (copy whole to `src/lib/teacherReport.ts`; it replaces the file) is the Studio's current file plus a per-device pause:
- `setReportPaused(on)` and `isReportPaused()`; the flag `paused` is saved in the report store (`rift_runners_report_v1`), so it survives a reload. A store from before S-225 loads as not paused.
- While paused, finished levels, Rift Seals and Rift Scans still make records and the records wait on the device (same 300 cap, scans never dropped). Nothing is posted: not by the timer, not on coming back online, not by "Send now".
- Pausing is not a failure: no "Last problem" text, no retry count. `sendPending()` answers `{ sent: 0, left, error: PAUSED_MESSAGE }` ("Sending is paused. Records wait on this device.").
- Resume sends what is waiting within 1.5 seconds.
- `reportStatus().paused` is new. "Copy my report" still works and its first line says "sending paused".
- Changing the student code or taking a scan does not clear the pause.

The screen change (a Pause and Resume button, a status line) is in the S-225 prompt and is AI Studio's to design.

## Tests (scratch copy of 4026d4c)
- Lint passes.
- `s225.test.mts`: 15 of 15 (starts not paused; queue while paused; nothing posted; no failure marks; copy text; reload keeps it; code change keeps it; Resume sends both; 300 cap; old and damaged stores).
- `s221.test.mts` 10 of 10, `s222.test.mts` 20 of 20, `s219.test.mts` 69 of 69. `s217.test.mts` 49 of 50 (the expected no-address case, as after S-221).
- Not tested here: the screen, and a real send to script.google.com.
