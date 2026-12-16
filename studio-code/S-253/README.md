# S-253: Obsidian Hall words

Written and tested by Claude (December 16, 2026) on a scratch copy of the Studio at d79e5bf. Nothing was pushed to the Studio.

## What it adds
- **Level (level1.ts):** `w5-l3` Obsidian Hall: 57 words (ore, oar, w rule, review), 23 runes, rune share 0.30, three locks and three rule cards. It follows Lava Steps. Until the World batch it uses Lava Steps' map, towers and waves. Cutscenes are captions only.
- **Speech (speech.ts, tapCheck.ts):** ore and oar ask for the or sound. Each w-rule word asks for its own sound (want, war, word, wall). With the Spanish voice fit on, a clear a on a want word gets the two sound tap check.
- **Small files:** tile sounds (all from clips already recorded), rule card list, lock colors, voice fit words, Spanish lines, map and tower ground stand-ins.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 8 FIND and REPLACE blocks |
| `speech.ts.edits.txt` | 9 FIND and REPLACE blocks |
| `tapCheck.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `audio.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `SoundRuleModal.tsx.edits.txt` | 2 FIND and REPLACE blocks |
| `BattleHUD.tsx.edits.txt` | 1 FIND and REPLACE block |
| `QuickVoiceCheckModal.tsx.edits.txt` | 1 FIND and REPLACE block |
| `ellSpanish.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE block |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE block |
| `w5l3-words.ts` | Reference only, do not copy: these rows are already inside the level1.ts edit blocks |

## Tests (scratch copy)
- Lint and build pass. `s253.test.mts` 9 of 9. Word list from `tools/studio-tests/w5l3_list.py`.
- `s246.test.mts` now fails one line because Lava Steps has a next level. That is expected.
