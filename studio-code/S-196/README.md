# S-196: Easy locks ask for 80%

Written and tested by Claude on Studio commit 83e5000 (S-195 synced), December 13, 2026.

## Why

Mr. Scott played Mistveil Gorge on Easy after S-195 at about half right (63 words, 52% first try). Every lock closed at 5 of 7, and the Level Report showed a green check beside "Now 50%" and "Now 60%". His call: "I don't really care about how long, until they get it." Level length is no longer the target; the lock should show the student has the sound.

## The rule

On Easy a lock needs 80% of the level's own window, rounded up, and never more than the level's own rule:

| Level rule (Normal and up) | Easy rule |
|---|---|
| 9 of 10 (most of Worlds 3 and 4, Thornwood Edge) | 8 of 10 |
| 10 of 11 (Bramble Crossing, Hollow Bridge, Ashgate Outpost) | 9 of 11 |
| 7 of 8, 6 of 7, 5 of 6 (short windows) | unchanged |

Why 80% of the level's window rather than a flat 8 of 10: a flat 8 of 10 made Easy slower than Normal on the three short-window levels (Sunless Ruins, Thornking's Heart, The Furnace Core). With the window at 10, a lock closes only when the Level Report's "Now" (the last 10 reads) is at least 80%, so the check and the number agree.

Word focus and the missed-word comeback from S-195 stay as they are.

## Files

| File | What |
|---|---|
| `lockRule.ts` | The whole new `src/lib/lockRule.ts` |
| `lockRule.ts.edits.txt` | 3 edits (the same change as edits) |
| `sim.ts.edits.txt` | 1 edit (a comment) |
| `labTypes.ts.edits.txt` | 1 edit: robot v3.1 |
| `S-196.patch` | The same change as one git patch |

## Tests (Studio 83e5000 plus S-196)

- S-195 sync check: the five files at 83e5000 equal studio-code/S-195 byte for byte.
- Lint and build pass. `studio-code/S-195/s195.test.mts` (updated for the new Easy rule): 129 of 129, including Hard and Expert picking exactly as before on all 20 levels. s189.test 63 of 63.
- Browser (`tools/studio-tests/s196_play.py`), both screen sizes: Mistveil Gorge Easy x/8, Normal x/9; The Furnace Core Easy and Normal x/6; no console errors. 16 of 16.

## Words to close every Easy lock (flat reader, real word lists, median / 90th)

| Level | 50% right | 60% right | 70% right |
|---|---|---|---|
| Mistveil Gorge | 270 / 400+ | 118 / 195 | 70 / 104 |
| The Mirror Shoals | 274 / 400+ | 119 / 200 | 72 / 105 |
| The Furnace Core | 238 / 395 | 119 / 189 | 71 / 107 |
| Thornwood Edge | 124 / 252 | 52 / 109 | 31 / 60 |

A reader at about half right keeps playing with focused words on the missing sound. In a real class that student is learning while practicing, so it runs shorter than this flat model.
