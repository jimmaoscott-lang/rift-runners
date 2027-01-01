# S-603: voice fits show in the teacher's Sheet

Written and tested by Claude (January 1, 2027) on a scratch copy of the Studio at e997567 with S-601 and S-602 in it. Nothing was pushed to the Studio.

| File | Edits | What it does |
|---|---|---|
| `teacherReport.ts.edits.txt` | 4 | A small record when a fit is saved or removed: the code, the fit in plain words, the game word, the date |
| `voiceFits.ts.edits.txt` | 3 | Sends that record |
| `micPermission.ts.edits.txt` | 3 | The question to the Sheet also names the fits saved on this computer; the answer can turn one off or approve it |

**Needs the Sheet script, version 4** (`tools/apps-script/report/Code.gs`). An older script drops the records, so the script comes first.

**Checked:** `apply_edits_check.py` OK; lint and build; `s602_play.py` fits 16 of 16; `gs_test.cjs` (the 13 new checks pass); `s600.test.mts` 29 of 29. **Not tested:** the real Sheet.
