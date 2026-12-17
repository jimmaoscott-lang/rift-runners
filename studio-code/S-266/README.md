# S-266: Charger Ridge words

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 0ae08ce with every earlier W5-L4 prompt applied (0ae08ce). Nothing was pushed to the Studio.

## What it adds
- the air, are, ear and eer rule cards, 58 real words and 24 runes (W5_L4_REAL_WORDS, W5_L4_RUNES), the level W5-L4 itself (it borrows Obsidian Hall's map, waves and towers until S-270), three cutscene captions, the speech rules for /ɛr/ and /ɪr/ (Azure r-colored vowels, the rune guard, the Spanish voice fit, the tap check partners) and the Spanish glosses.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | 1 FIND and REPLACE block |
| `QuickVoiceCheckModal.tsx.edits.txt` | 1 FIND and REPLACE block |
| `SoundRuleModal.tsx.edits.txt` | 1 FIND and REPLACE block |
| `audio.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE block |
| `ellSpanish.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `level1.ts.edits.txt` | 8 FIND and REPLACE blocks |
| `speech.ts.edits.txt` | 11 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE block |
| `tapCheck.ts.edits.txt` | 2 FIND and REPLACE blocks |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass.
- `s266.test.mts` 11 of 11 (run it from the Studio root with `WORDS_TS=<words file>`; it needs the scratch words file, so it stays in this repo).
- `tools/check_decodable.py` and the classroom-safe word check on all 207 words, choices and partners: 0 flags.
