# S-600: the mic follows the teacher's Sheet

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at 70e13b2 with S-599 in it. Nothing was pushed to the Studio.

| File | What it does |
|---|---|
| `micPermission.ts` | New file, goes to `src/lib/micPermission.ts`. The rule, the memory on the device, and the question to the Sheet |
| `App.tsx.edits.txt` | 13 edits: no mic when Tap only mode is on or the Sheet has not said yes for the code |
| `SettingsModal.tsx.edits.txt` | 9 edits: a Teacher Mode row, "Microphone for RR-XXXX", with Check the Sheet now and Allow the mic on this computer |
| `EllSupportModal.tsx.edits.txt` | 2 edits: the "Needs the microphone" line follows the same rule |

**The rule (Mr. Scott, Dec 31).** The mic is off until the box beside the student's code is ticked on the Roster tab. The answer is kept on the device by code. The Sheet wins every time it answers. A teacher can allow the mic on one computer that cannot reach the Sheet or has no code. Tap only mode still beats everything.

**Needs the Sheet script, version 3** (`tools/apps-script/report/Code.gs`). With an older script the Sheet gives no answer, and the mic stays off on a new computer.

**Checked:** `apply_edits_check.py` OK; lint and build; `s600.test.mts` 29 of 29; `s600_play.py` 19 of 19 at 1366 x 768, 1093 x 614 and 1093 x 500; `s599_ready.py` 7 of 7 on all five cards with both in. **Not tested:** the real Sheet, a Chromebook.
