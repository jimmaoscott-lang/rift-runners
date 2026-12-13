# S-222: each student code gets its own first Rift Scan; End scan takes back a teacher scan

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 119cc20 (S-219 to S-221 synced). Nothing was pushed to the Studio.

## Why
AI Studio copied the first version of `studio-code/S-219/riftScan.ts`. Claude changed that file in the director's repo a few minutes later (commit 8035fb9, Mr. Scott's question: each student code gets its own first scan on a shared device), after AI Studio had already run S-219. So the Studio still keeps one device-wide "a scan was done" flag: after a teacher's test scan on a Chromebook, a student code saved there later never gets its first scan (no baseline). Test 105 also found that "End scan (teacher)" leaves a teacher-asked scan due, so it comes back as soon as Settings closes or after the next battle.

## What changes
`riftScan.ts` (copy whole to `src/lib/riftScan.ts`) is the 8035fb9 version plus:
- `cancelTeacherScan()`: clears the teacher's request. A scan that is due for another reason (a first scan, a boss win) stays due.
- A one-time carry-over for devices that ran the first S-219 build: the old device-wide flag becomes a list holding the code saved on the device at that moment (done if a scan was made, skipped if the teacher skipped), and the store is saved in the new form right away. Students have not started, so only Mr. Scott's test browsers have the old form.

One line in `src/components/RiftScanScreen.tsx` (the screen prompt gives it): `handleTeacherEndClick` calls `cancelTeacherScan()` first. The import list gets `cancelTeacherScan`.

## Tests (scratch copy of 119cc20)
- Lint and build pass.
- `s222.test.mts`: 20 of 20 (fresh device; A finished then B on the same device gets its own start; skip is per code; End scan takes back a teacher scan only, a first scan or a boss re-scan stays due; old store with a scan: the saved code is not asked again, a new code is; old store skipped; old store teacher ask and bosses kept; damaged store).
- `../S-219/s219.test.mts`: 69 of 69 (its clip check now accepts the state after S-219, when every scan word has a clip).
- Browser, `tools/studio-tests/s219_221.py` on the scratch build: 106 of 106 at 1093 x 614. On the synced 119cc20 build: 104 of 106 at both sizes; the two misses are exactly what this fixes.
