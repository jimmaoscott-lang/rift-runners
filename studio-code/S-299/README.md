# S-299: The Rift Seal tap path asks every check, not one

Written and tested by Claude (Dec 19, 2026) on a scratch copy of Studio d645685. Nothing was pushed to the Studio.

## What it changes
Logic only. The tap path used to ask one question picked at random, so a blind guess earned a full read one time in three (World 3: 60 crystals against 18). Each Seal passage already has 3 checks (short and normal) or 4 (long). These three small functions let the screen ask all of them, in reading order, and count how many were right on the first pick.

- `sealCheckSet(seal, length)`: the checks of that length, in reading order.
- `sealTapNeeded(total)`: first picks needed for a full read: 2 of 3, 3 of 4 (1 of 1).
- `sealTapSetResult(right, total)`: 'full' or 'help'. The pay does not change (`sealPay`, `sealTapResult` and `pickSealCheck` stay as they are).
- A blind guesser now earns a full read about 26% of the time on 3 questions and 11% on 4, against 33% before. A reader who misses one of three still gets the full pay.

## Files (copy exactly; the FIND appears once)
| File | What to do |
|---|---|
| `riftSeal.ts.edits.txt` | src/data/riftSeal.ts, 1 block (after `sealTapResult`) |

The screen (src/components/RiftSealScreen.tsx) is AI Studio's: the prompt says what it must show.

## Tests (scratch copy)
- Lint passes; the edit file applied to d645685 gives the tested file.
- `tools/studio-tests/s299.test.mts`: 6 of 6 (3 seals, every length has 3 or 4 checks in reading order; each key is in its sentence and the wrong choices are not; needed 1/2/2/3; results; a 20,000-read blind guesser lands on 26% and 11%; old functions unchanged).
