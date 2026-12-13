# S-201: The Leviathan Deep words (ea, ow, oo review; the ea lock counts both ea sounds)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 7722e98 (S-200 synced). Nothing was pushed to the Studio.

## What it adds
- **Level W4-L5, The Leviathan Deep**, the World 4 boss level, after Barnacle Wreck. 69 real words and 23 runes (rune rate 0.30). Locks ea, ow, oo. Word list builder: `tools/studio-tests/w4l5_list.py` (0 flags in the decodable and classroom-safe check); `w4l5-words.ts` is the same rows, for reference (they are also inside `level1.ts.edits.txt`).
- **The ea lock counts both ea sounds.** Words with ea as in head carry the pattern `ea_short`; a new function `lockKeyFor` (lockRule.ts) maps `ea_short` to the lock `ea`, so a head word read counts toward the ea lock in the Forge focus, progress records and the Lab sim.
- Three rune swaps from the brief (breath, dream, heat runes become oo-family runes).
- Spanish glosses for the 21 new words (foam included) and three caption-only story lines on pictures already in the game.
- **Stand-in battle:** the level copies Barnacle Wreck's map, towers, waves and health (start 580, 7 waves) until the World sitting. The map picture and tower ground are stand-ins too.
- Title screen: W4-L5 gets the Boss label.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 6 (the word rows and the level are in it) |
| `lockRule.ts.edits.txt` | 3 |
| `metrics.ts.edits.txt` | 3 |
| `sim.ts.edits.txt` | 2 |
| `ellSpanish.ts.edits.txt` | 2 |
| `TitleScreen.tsx.edits.txt`, `sprites.ts.edits.txt`, `buildGround.ts.edits.txt` | 1 each |
| `s201.test.mts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s201.test.mts` 104 passed, 0 failed. `s177.test.ts` (every tile has a recorded sound clip) passes.
- Golden plans on the W4-L4 file: 0 plans moved.
- `tools/studio-tests/apply_edits_check.py`: the edits applied to a pristine 7722e98 equal the tested copy.
- Browser (`tools/studio-tests/s201_boss.py`) at 1366 x 768 and 1093 x 614: 5 of 5. Level opens with 580 crystals and 7 waves, locks ea ow oo show, the word on screen is a W4-L5 word with three choices, no console errors besides the blocked speech host, no sideways scroll.

## Not tested
- The new words have no clips until S-202 Part B. Real voices and the mic (stage 8).
