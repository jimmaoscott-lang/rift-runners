# S-313: Cloud Deck words

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio db307c4 with S-312.

## What it adds
- **World 6 Level 3, Cloud Deck** (`w6-l3`), after Hangar Nine. Locks `cle` and `vcccv`, made-up word share 0.15.
- **64 real words and 12 runes** from `tools/studio-tests/w6l3_list.py` in the director's repo (the list is also in `w6l3-words.ts` here, for reading only). 36 consonant-le words, 28 three-consonant words. Runes are tap only. Tap choices and Spanish meanings for every word; the four Spanish swap sets kept (children, sandwich; battle, bottle).
- **One change from the brief:** humble replaces rumble in the word pool, because the part "rum" is caught by the classroom-safe check. rumble stays as a whole word on one battle order.
- Three cutscene captions (English and Spanish) and the Spanish glosses.
- Until S-317 the level borrows Hangar Nine's map, tower ground, towers, waves and health.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-313.patch`, `w6l3-words.ts` or `s313.test.mts`.

## Tests (scratch copy)
- Lint and build pass. S-312 and S-313 edit files applied in order to db307c4 give exactly the tested files.
- `s313.test.mts` 6 of 6 (CLIPS=1 checks the clips after S-314 and S-315).
- `check_decodable.py --plan` passed; the planned-level word check (`w6l3/word_check_run.py`) 0 flags; `w6l3/choice_check.py` 0 flags (152 choices, 102 parts).
- Clip lists for S-314 and S-315: `docs/drafts/w6l3-word-ipa.json` (163) and `docs/drafts/w6l3-choice-ipa.json` (152).
