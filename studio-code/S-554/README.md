# S-554: the end scan in three parts

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 00ff49b. Plan: [RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md).

## What it does
- **End scan:** the same 48 words, three stories and stop rules as the first scan, in the same three parts, after the first wins on W8-L1, W8-L2 and W8-L3 (`END_PART_AFTER`). One battle at least between two parts. One record after the last part, reason `end`, with its three parts in `pieces`.
- **Saved apart from the first scan** (`endParts`, `endDoneCodes` in the scan's own save). Saves from before S-554 still work.
- **Teacher:** the label says "End scan part 1 of 3". Skip ends the rest of the end scan. A whole teacher scan taken after a win on W8-L1 counts as the end scan.
- **Never two scans in a row:** a first scan finished on a device that has already won W8-L1 closes the end scan.
- **Part lines** say what the part earns, English and Spanish, for both scans. New clip names `scan.part1of3` to `scan.part3of3` (recorded in S-555).

## Files
| File | What to do |
|---|---|
| `riftScan.ts` | copy whole to `src/lib/riftScan.ts`, in place of the old file |
| `RiftScanScreen.tsx.edits.txt` | `src/components/RiftScanScreen.tsx`, 1 block |

Do not copy `s554.test.mts`.

## Tests (scratch copy)
- Type check and build pass. The edit file gives exactly the tested file.
- `s554.test.mts`: 40 of 40.
- Headless Chrome, `tools/studio-tests/s554.py`: 78 of 78 at 1366 x 768 and at 1093 x 614. All six parts read through on the tap path.
- Sheet script version 2 takes both records: Baseline (start) and Re-scan (end).
- Not tested: the new clips (S-555 records them), a real mic, a real Google Sheet, a Chromebook, a student.
