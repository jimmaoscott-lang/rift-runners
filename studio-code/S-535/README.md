**CANCELLED by Mr. Scott, December 29, 2026. Never copy this folder. The scan is [S-554](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-554).**

# S-535: the grown Rift Scan (64 real words, four stories, four parts)

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio e979713. S-533 and S-534 change only `CanvasBattleEngine.ts`, so this fits before or after them. Design and words: [RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md).

## What it does
- **Words:** 16 groups of 4 real words the game uses nowhere else. No made-up words. Each word carries its own tap choices and mic rule, so no level list is read. A group is "right of 4".
- **Stories:** a fourth, longer story (`scan-trench`) with its own words a minute, kept out of `wcpmMiddle`. It is skipped when the words stopped in groups 1 to 8, or when story 1 read aloud had fewer than 10 words right.
- **Four parts** after W1-L1 to W1-L4, 10 cogs each. Saved parts of the older 48-word scan are dropped.
- **End scan** after the first win on W8-L5 (`SCAN_AFTER_BOSSES`).
- **An unsure mic answer** (a pass with a doubtful sound) shows the three sound buttons for that word.
- **Screen:** the made-up note is gone; part lines say "of 4" and name the cogs; Teacher settings say "of 4".
- **Mic tables:** one row each for scrubbed, spotless, unload, donation, conform, transpose, microfiber and geomagnetic, so their endings and prefixes are checked by the rules of Worlds 7 and 8.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `riftScan.ts` | copy whole to `src/lib/riftScan.ts`, in place of the old file |
| `teacherReport.ts.edits.txt` | `src/lib/teacherReport.ts`, 6 blocks |
| `RiftScanScreen.tsx.edits.txt` | `src/components/RiftScanScreen.tsx`, 3 blocks |
| `SettingsModal.tsx.edits.txt` | `src/components/SettingsModal.tsx`, 2 blocks |
| `endingWords.ts.edits.txt` | `src/data/endingWords.ts`, 1 block |
| `prefixWords.ts.edits.txt` | `src/data/prefixWords.ts`, 2 blocks |
| `partWords.ts.edits.txt` | `src/data/partWords.ts`, 2 blocks |
| `latinWords.ts.edits.txt` | `src/data/latinWords.ts`, 3 blocks |
| `greekWords.ts.edits.txt` | `src/data/greekWords.ts`, 2 blocks |

Do not copy `s535.test.mts` or `make_scan_records.mts`.

## Tests (scratch copy)
- Type check and build pass. The edit files give exactly the tested files.
- `s535.test.mts`: 85 of 85 (`CLIPS=1` adds the clip check, for after S-537).
- Headless Chrome, `tools/studio-tests/s535.py`: 69 of 69 at 1366 x 768 and at 1093 x 614. All four parts on the tap path, the end scan, the teacher rows, and the mic path with a stand-in checker for a sure and an unsure answer.
- `tools/robot-voice-test/rift-scan/`: right readings 321 of 384 pass; wrong readings 479 of 512 refused, 8 unsure.
- Sheet script with records from this code: 25 of 25 (`tools/apps-script/report/gs_test.cjs`).
- Not tested: clips (S-536 and S-537 record them; until then the computer voice says the new words), a real mic, a real Google Sheet, a Chromebook, a student.
