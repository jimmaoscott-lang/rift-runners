# S-327: Storm Gantry words

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio 8e2a4af with S-326.

## What it adds
- **World 6 Level 4, Storm Gantry** (`w6-l4`), after Cloud Deck. Locks `multi3` and `v_v`, made-up word share 0.15.
- **64 real words and 12 runes** from `tools/studio-tests/w6l4_list.py` in the director's repo (the list is also in `w6l4-words.ts` here, for reading only). 50 long words (helicopter has four parts) and 14 two-vowel words. Runes are tap only. Tap choices and Spanish meanings for every word; the four Spanish swap sets kept (establish; benefit, video, violin).
- **Three changes from the brief's pool, made at stage 2:** telescope replaces asteroid and thunderstorm replaces disaster, because the part "as" said alone is caught by the classroom-safe check; the rune druen replaces bruen, which the word lists hold as a family name. The same changes are in `docs/word-plan.json` and `docs/WORD-PLAN.md`.
- Three cutscene captions (English and Spanish) and the Spanish glosses.
- Until S-331 the level borrows Cloud Deck's map, tower ground, towers, waves and health.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 2 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-327.patch`, `w6l4-words.ts` or `s327.test.mts`.

## Tests (scratch copy)
- Lint passes. S-326 and S-327 edit files applied in order to 8e2a4af give exactly the tested files.
- `s327.test.mts` 6 of 6 (CLIPS=1 checks the clips after S-328 and S-329).
- `check_decodable.py --plan`: 0 W6-L4 flags; the planned-level word check (`w6l4/word_check_run.py`, every choice checked as a swap set) 0 flags; `w6l4/choice_check.py` 0 flags (152 choices, 157 parts).
- Clip lists for S-328 and S-329: `docs/drafts/w6l4-word-ipa.json` (185: 64 words, 12 runes, 109 parts) and `docs/drafts/w6l4-choice-ipa.json` (151; "rot" is already recorded).
