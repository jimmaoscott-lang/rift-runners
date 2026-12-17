# S-262: the baseline Rift Scan in three parts, screen and wiring

Written and tested by Claude (December 17, 2026) on a scratch copy of the Studio at 409fc2f with S-261 in. Nothing was pushed to the Studio. A tested starting point: the look stays AI Studio's.

## Edits
| File | Edits | What changes |
|---|---|---|
| `src/components/RiftScanScreen.tsx` | 12 | Takes a `battlesPlayed` prop. Builds the scan with `createScanFor(reason)` (2 places). Passes the date and battles to `finishRiftScan`. A baseline part shows its own intro (`SCAN_TEXT.partIntro`, clip `scan.part1` to `scan.part3`). Parts 1 and 2 end on "Part 1 of 3 done" with `partDoneLine` (clip `scan.partDone`); the last part ends on "Gear calibrated" as before. Every part's done screen shows the cogs line (clip `scan.cogs`); the done speaker reads the done line, then the cogs line. |
| `src/App.tsx` | 4 | `scanDue` gets the battles played (`progress.wins + progress.losses`), also in the effect's dependency list. The scan screen gets `battlesPlayed`. **Next level** on the results screen goes to the title screen with the next level picked when a scan is due, so the part runs there. |
| `src/components/SettingsModal.tsx` | 5 | Teacher rows: "Rift Scan due:" shows `scanDueLabel` (for example "Baseline part 2 of 3"); a new row "Baseline parts done: 1 of 3". |

## Tests (scratch build of 409fc2f plus S-261 and S-262)
- Lint and build pass.
- Browser, `tools/studio-tests/s261.py`, tap path, wins set in saved progress: 74 of 74 at 1093 x 614 and at 1366 x 768. No scan before a win and Level 1 can start; part 1 after W1-L1 (intro and Spanish line, first word cab, 16 words, the dock story, two questions, "Part 1 of 3 done", the next part line, the cogs line in both languages, no score, no sideways scroll, Continue on screen); no record and 10 cogs after part 1; no part 2 until W1-L2 is won; teacher rows "Rift Scan due: No" and "Baseline parts done: 1 of 3"; part 2 starts at notch (20 cogs); part 3 starts at steam and ends on "Gear calibrated"; one record with three parts after W1-L1, L2, L3 and battles 1, 2, 3; 30 cogs; no re-scan after W1-L5; the whole re-scan after W2-L5; console clean.
- Not tested in the browser: Next level going to the title screen (it needs a real battle win), the new clips (S-263 records them), a real mic.
