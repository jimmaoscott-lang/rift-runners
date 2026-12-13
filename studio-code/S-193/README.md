# S-193: two health numbers from Mr. Scott's play, and bonus waves on every level

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at db7252d. Nothing was pushed to the Studio.

## What it changes
Four lines in `src/data/level1.ts`. Nothing else.

| Edit | Level | Change | Why |
|---|---|---|---|
| 1 | Thornking's Heart (W1-L5) | `bonusSurgeWaves` 0 to 3 | Mr. Scott, Dec 12: bonus waves on for every level |
| 2 | The Furnace Core (W2-L5) | `bonusSurgeWaves` 0 to 3 | Same decision |
| 3 | The Furnace Core (W2-L5) | Normal health 0.323 to **0.27** | Mr. Scott lost about 8 times at 0.323 and won on the first try at 0.27 (dial test, Creature health 84%); "challenging" |
| 4 | The Mirror Shoals (W4-L2) | Easy health 0.25 to **0.22** | Mr. Scott lost once and won once at 0.25, reading well above the Easy target reader; Fable's call: a little hard for Easy |

Every other health number stays as it is. S-192 is cancelled (docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md, Section 4: ship none of it).

## Files
| File | What it is |
|---|---|
| `level1.ts.edits.txt` | The 4 FIND and REPLACE blocks for `src/data/level1.ts` |
| `S-193.patch` | The same change as a patch, for reference |

## What Claude tested
- Applying the 4 edits to db7252d gives exactly the tested file. Each FIND appears once.
- Loading every level before and after: exactly 4 values move (the two health numbers and the two bonus wave counts). No other field of any of the 20 levels changes. W4-L3 and W4-L4, which copy W4-L2's settings, keep their own health.
- After the change no level has 0 bonus waves.
- `npm run lint` and `npm run build` pass.
- The Lab simulator plays both boss levels with bonus waves on: 3 bonus waves run on each and the robot clears them on Normal. Bonus waves reuse the last three waves of the level at higher health, so the Thornking and the Iron Warden come back in them, stronger. The win is already saved before bonus waves start, so a loss there costs nothing.
- Repaired robot (S-194 code, 4 Lab seeds): Furnace Core Normal at 0.27 has winning plans 55%, best plan wins 95% with 91% of the Anchor left. At 0.323 it was 39%.
