# S-246: Lava Steps words

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at ddc9d71. Nothing was pushed to the Studio.

## What it adds
- **Level (level1.ts):** `w5-l2` Lava Steps: 58 words (er, ir, ur), 22 runes, rune share 0.28, three locks and three rule cards. It follows Cinder Gate. Until the World batch it uses Cinder Gate's map, towers and waves. Cutscenes are captions only.
- **Speech (speech.ts, tapCheck.ts):** er, ir and ur all ask for the er of her. ar or or is a miss. With the Spanish voice fit on, a clear vowel before r gets the two sound tap check.
- **Small files:** tile sounds, rule card list, lock colors, voice fit words, Spanish lines, map and tower ground stand-ins.
- **herb became perm:** American "herb" drops the h, so students can not decode it.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | 1 FIND and REPLACE blocks |
| `QuickVoiceCheckModal.tsx.edits.txt` | 1 FIND and REPLACE blocks |
| `SoundRuleModal.tsx.edits.txt` | 1 FIND and REPLACE blocks |
| `audio.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `ellSpanish.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `level1.ts.edits.txt` | 7 FIND and REPLACE blocks |
| `speech.ts.edits.txt` | 9 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `tapCheck.ts.edits.txt` | 5 FIND and REPLACE blocks |
| `w5l2-words.ts` | Reference only, do not copy: these word rows are already inside the level1.ts edit blocks |

## Tests (scratch copy)
- Lint passes. `s246.test.mts` 8 of 8.
