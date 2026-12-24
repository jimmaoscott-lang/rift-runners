# S-432: the missed tile, three fixes from Mr. Scott's mic testing

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 80d5231 with S-431.

## Why (Mr. Scott's testing of S-430, Dec 24)
1. "auction" for action and "frocture" for fracture showed "Check the first part" and lit nothing. Those words have one tile before the ending, so the miss can only be there.
2. After "inspocation" lit the spec tile, the next try was a Sound check and the spec tile was still lit.
3. The mic check ("Quick Sound Check") opened after three misread words, though the mic had heard each misreading correctly.

## What it changes
- `speech.ts`, `missedPartTile`: a word with one tile before the ending always names that tile. For longer words, when no sound was plainly missed, a second look counts one sound under 60 whose clear first guess (95 or more) is another sound.
- `RuneForgePanel.tsx`: the lit tile goes off when the mic opens for the next try.
- `RuneForgePanel.tsx`: a miss the mic placed before a heard ending (the S-430 mark) is a reading slip. It no longer counts toward the three misses that open the mic check or show the "Mic trouble" button. Other misses count as before.
- Pass and miss do not change for any reply.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 2 blocks |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 2 blocks |

Do not copy `S-432.patch` or `s432.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files (`tools/studio-tests/w7l4/s432_patch.py`).
- `s432.test.mts`: 4 of 4. On 8,195 saved answers in four modes, pass, miss, the kind and the Sound check are the same as before; a tile is never moved or taken away; 140 lines gained one.
- Robot voices, misses with a slip before the ending (three runs): the right tile 170 times (it was 124), the line with no tile 17 (it was 63), a wrong tile 3 (it was 2). "auction": 5 of 5 light ac. "frocture": 4 light frac, 1 Sound check.
- Browser (`tools/studio-tests/w7l4/s432_433_e2e.py`, fake mic, saved replies): all pass at 1366 x 768, 1093 x 614 and 1093 x 500. `s430_e2e.py` still 84 of 84.
- Not tested: a real mic, a student voice, a Chromebook, audio by ear.
