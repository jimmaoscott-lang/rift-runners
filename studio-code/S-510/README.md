# S-510: the Rift Seal and the Rift Scan keep the first and last words

Written and tested by Claude (Dec 27, 2026) on a scratch copy of Studio b586a85.

## Why
Mr. Scott's first Rift Seal record missed four words of 40, all in "The last troll fell at the gate": the first two and the last two. The game threw away the first half second of sound while it learned the room noise, and it stopped listening the moment Next was tapped.

## What it changes
- The Seal and the Scan read with the Forge's own mic, as sentence cards have since S-463. The mic opens when the passage shows, and nothing said after the press is lost.
- After a tap on Next the mic keeps up to 0.45 seconds more for that sentence. The next sentence is lit at once and gets the same sound. The reading time still stops at the tap, so words a minute do not change because of the wait.
- Sentence cards and passage cards get the same extra sound at the end.
- No scoring rule, limit or word on the screen changes.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `sealReading.ts.edits.txt` | src/lib/sealReading.ts, 7 blocks |
| `RiftSealScreen.tsx.edits.txt` | src/components/RiftSealScreen.tsx, 3 blocks |
| `RiftScanScreen.tsx.edits.txt` | src/components/RiftScanScreen.tsx, 2 blocks |

Do not copy `S-510.patch`.

Test results: Test 228 in `docs/STUDIO-TESTS.md`.
