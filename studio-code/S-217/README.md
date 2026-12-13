# S-217: teacher report logic (student code, records, queue, sender)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at f69237a. Nothing was pushed to the Studio. Plan and record format: `docs/TEACHER-REPORT.md`. Students see no change from this prompt; S-218 adds the screens.

## What it does
- `src/lib/teacherReport.ts` (new file): the student code (check character, so a typo is caught), the device store (`rift_runners_report_v1`, apart from progress), the battle log (each forged word's pattern, first try or not, which checker scored it, wrong choices tapped, heard first), the level record at every battle end, the scan record (used by S-219), the queue (300 records, scans kept), the sender (plain-text POST to the teacher's Apps Script, only acknowledged ids leave the queue, retries after 1, 2, 5 and 15 minutes and when the device comes back online), the status for the teacher panel, and "Copy my report" text.
- A device with no student code keeps and sends nothing. Mr. Scott's teacher tag is RR; his Sheet address is empty until S-221 (records wait on the device, or a teacher sets a test address in S-218's panel).
- `src/App.tsx` (4 edits): start the sender when the game loads; start the battle log when a level starts (Basic Training clears it); make the level record at battle end, after the S-213 shop block.
- `src/components/RuneForgePanel.tsx` (8 edits): log each forged word with its checker; log wrong taps and wrong sound check picks; log "heard first" on the speaker and Slow Blend; remember which checker scored the last read aloud.
- `src/components/RiftSealScreen.tsx` (3 edits): log the Seal read (aloud or tap) into the level record.

Not changed: progress save, words, speech checking, Spanish supports, the battle, the Lab, the shop, anything a student sees.

## Files
| File | What to do |
|---|---|
| `teacherReport.ts` | copy whole to `src/lib/teacherReport.ts` |
| `App.tsx.edits.txt` | 4 edits to `src/App.tsx` |
| `RuneForgePanel.tsx.edits.txt` | 8 edits to `src/components/RuneForgePanel.tsx` |
| `RiftSealScreen.tsx.edits.txt` | 3 edits to `src/components/RiftSealScreen.tsx` |
| `S-217.patch` | reference diff (scratch copy against f69237a) |
| `edits.py`, `apply.py` | Claude's tool: `python3 apply.py <studio copy> edits.py` applies the edits (each FIND must match once) |
| `s217.test.mts` | unit check: from the Studio folder, `NEW=<studio copy> node_modules/.bin/tsx s217.test.mts` |
| `make_game_records.mts`, `gs_test.cjs` | Sheet script check: make records with the game code, then `node gs_test.cjs ../../tools/apps-script/report/Code.gs <records.json>` |
| `s217_browser.py` | browser check (serve dist under /rift-runners-studio/ on port 8765; argument: a valid RR code) |

## Tests (scratch copy of f69237a)
- Lint (`tsc --noEmit`) and build pass.
- `s217.test.mts`: 50 of 50 (2,000 codes valid; every single-character typo in 200 codes caught, 20,000 tries; unknown tags and vowels refused; no code keeps nothing; the code question flag; a full battle log with patterns, misses, wrong picks, heard, checker counts, supports and the Seal; only format fields in a record; scan record and the middle score; addresses; sending with no address, offline failure, partial acknowledgement, a sign-in page instead of the script, full send; Copy my report lines; queue cap; damaged store).
- `gs_test.cjs` (the Sheet script in a fake Sheet with records made by the game code): 25 of 25 (tabs, codes the game accepts, rows and cells, resend skipped, Baseline moves to an earlier scan sent late, unknown code to Holding, bad records dropped, junk refused, test record, formula guard, pasted reports, the signed-in send and a bad callback name).
- Browser at 1366 x 768 and 1093 x 614: a forced W2-L1 battle end posts one level record with the code to a faked script address, the queue empties and the sent log has it. No console errors apart from the speech server, which Claude's computer cannot reach.
- Not tested: a real Google Apps Script (Claude's computer cannot reach script.google.com). Mr. Scott's Sheet check covers it.
