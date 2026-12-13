# S-219: the Rift Scan, logic and data

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at f879013 (S-216 to S-218 synced). Nothing was pushed to the Studio. Design: `docs/RIFT-SCAN.md`. Record format: `docs/TEACHER-REPORT.md`. Students see no change from this prompt; S-220 adds the screen.

## What it does
`src/lib/riftScan.ts` (new file, no other code file changes):
- The 48 words in 12 groups, each looked up in the game's own word lists (clip, tap choices, mic rules stay the game's).
- The three cold read passages (one sentence per line, for the Rift Seal reader) and their six questions (right answer first; the screen shuffles).
- `SCAN_TEXT`: every line the student sees on the scan screen.
- The scan in progress: `createScan`, `currentWord`, `markHeard`, `listenOutcome`, `answerWord` (first try only, heard first counts as not right, the group stop rule), `passageRead` (aloud or tap), `currentQuestion`, `answerQuestion` (the passage 1 stop rule), `scanProgress`.
- When a scan is due: `scanDue(levelDifficultyStars)` gives `start`, `after:<boss level>` or `teacher`, or null (never with no student code). `requestTeacherScan`, `skipDueScan`. Own save key `rift_runners_scan_v1`.
- `finishRiftScan`: builds and queues the scan record through `finishScan` in `src/lib/teacherReport.ts` (S-217) and marks boss wins as done.

The 12 new word clips (did, drone, he, hung, mine, no, raft, sent, shaft, she, slid, were) are recorded by AI Studio in the same prompt. Their IPA is in `docs/word-ipa.json`.

## Files
| File | What to do |
|---|---|
| `riftScan.ts` | copy whole to `src/lib/riftScan.ts` |
| `s219.test.mts` | unit check: from the Studio folder, `NEW=<studio copy> node_modules/.bin/tsx s219.test.mts` (reads `docs/RIFT-SCAN.md` from this repo) |
| `make_scan_records.mts` | makes a level and a scan record with the game code for the Sheet script check: then `node ../S-217/gs_test.cjs ../../tools/apps-script/report/Code.gs <records.json>` |

## Tests (scratch copy of f879013)
- Lint (`tsc --noEmit`) and build pass.
- `s219.test.mts`: 69 of 69. Words and order equal the design table; passages and questions equal the design text; every tappable word has a clip apart from exactly the 12 new ones; tap choices; all right, heard first, tap picks; the stop rule (two weak groups in a row; weak, strong, weak keeps going); mic outcomes; passage 1 aloud under 10 right ends the stories; tap stories have no words a minute; middle score of three, two and one; no code keeps nothing; record fields; when a scan is due (start, boss wins, two bosses at once, teacher ask, teacher skip, a first scan after bosses were already won); a new code on a device where another code already scanned gets its own start scan; damaged store.
- Sheet script with a real scan record from this code: 25 of 25 (Scans row: Baseline, middle 55, three passages, questions 1 of 6, 12 groups).
- Not tested: the screen (S-220), a real mic read, a real Apps Script.
