# S-261: the baseline Rift Scan in three parts, logic

Written and tested by Claude (December 17, 2026) on a scratch copy of the Studio at 409fc2f. Nothing was pushed to the Studio. Decision: Mr. Scott, Dec 17 ("three short pieces between the levels"). Design: `docs/RIFT-SCAN.md`. Students see one change from this prompt alone: no scan before Level 1 (the screen still runs it whole until S-262).

## What it does
`src/lib/riftScan.ts` (copy whole; it replaces the S-222 version):
- **No scan before the first win.** The first scan (the baseline, reason `start`) comes in three parts: part 1 after a win on W1-L1, part 2 after W1-L2, part 3 after W1-L3.
- **Each part:** four word groups (16 words) and one story with its two questions. Part 1 is groups 1 to 4 and the dock story; part 2 groups 5 to 8 and the mine story; part 3 groups 9 to 12 and the ledge story.
- **Stop rules carry across parts.** Two weak groups in a row end the words for good (a later part is its story only). Story 1 read aloud under 10 words right ends the stories (later parts are words only). If nothing is left, that part is the last.
- **A closed part starts over;** finished parts are kept per student code (`parts` in `rift_runners_scan_v1`).
- **One record** when the last part ends: reason `start`, the usual fields, minutes added up across the parts (days between parts do not count), and a new `pieces` list: for each part, the level that opened it, battles played before it, levels won, the day, minutes, words answered and the story read.
- **One part per battle.** Parts 2 and 3 also need one more battle played since the part before, so a student who already won W1-L1 to W1-L3 still gets one part at a time.
- **10 cogs for each finished part** (`SCAN_PART_COGS`), the same for any answers. Teacher scans and re-scans pay nothing.
- **No re-scan after W1-L5:** the baseline ends two levels before it. The first re-scan is after the World 2 boss (W2-L5). Re-scans and teacher scans still run whole.
- **Teacher:** skipping a due part skips the rest of the baseline for that code. A whole teacher scan finished during the parts counts as the baseline and ends the parts.
- New for the screen (S-262): `createScanFor`, `scanPartInfo`, `baselinePartsDone`, `scanDueLabel`, the `SCAN_TEXT` part lines. `scanDue` and `finishRiftScan` take the battles played as an extra, optional argument.

`src/lib/teacherReport.ts`: `teacherReport.ts.edits.txt` (4 edits): the `ScanPiece` type, an optional `pieces` field on the scan record, and `finishScan` passes it through. The Sheet script needs no change: the full record already lands in its data column.

## Files
| File | What to do |
|---|---|
| `riftScan.ts` | copy whole to `src/lib/riftScan.ts` |
| `teacherReport.ts.edits.txt` | apply to `src/lib/teacherReport.ts` |
| `s261.test.mts` | unit check: from a Studio copy, `NEW=<studio copy> node_modules/.bin/tsx s261.test.mts`. Do not copy into the Studio |
| `make_scan_records.mts` | a level record and a three-part scan record for the Sheet script check: then `node ../S-217/gs_test.cjs ../../tools/apps-script/report/Code.gs <records.json>` |

## Tests (scratch copy of 409fc2f)
- S-261 alone: lint and build pass. With S-262: lint and build pass.
- `s261.test.mts`: 79 of 79 (nothing before Level 1; three parts in order with the right words and stories; a half part is not saved; one record at the end with pieces, battles 1, 2, 3, added-up minutes and middle words a minute; 10, 20, 30 cogs; a second finish call pays nothing; no re-scan after W1-L5, a whole re-scan after W2-L5 with no cogs; both stop rules across parts, including a part with only a story and a part with only words; everything stopped in part 1 sends the record at once; one part per battle for a student who already won Levels 1 to 3; teacher scan, skip and End scan; two codes on one device; damaged and older stores; screen text has no em dashes).
- `../S-219/s219.test.mts` and `../S-222/s222.test.mts`, adjusted for the two planned changes (a start scan now needs a W1-L1 win; the first boss re-scan is W2-L5): 69 of 69 and 20 of 20 (one check in the adjusted copy compared against the old boss name by mistake; the store held the right one).
- Sheet script with a three-part record from this code: 25 of 25 (Scans row: Baseline, start, middle 55, three stories, 12 groups).
- Not tested: a real mic, a real Apps Script, a real Chromebook.
