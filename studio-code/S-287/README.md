# S-287: Skyport Docks words and syllable tiles

Written and tested by Claude (Dec 18, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio fe5bebc.

## What it adds
- World 6, Skyport Zero, and its first level W6-L1 Skyport Docks: 64 real words (29 compound words, 35 VC/CV words) and 12 runes (VC/CV), two locks (Compound words, VC/CV), three caption-only cutscenes, Spanish meanings for all 64 words. It borrows Charger Ridge's map, build ground, towers and waves until the World batch.
- Syllable tiles. Each word shows two tiles (sun | set, bas | ket). A thin split mark sits between them on the rule card and in the Rune Forge.
- Tile sounds. A compound part plays its own `syl:` clip if there is one, else its word clip (sun, set). A VC/CV part and a rune part play only their own `syl:` clip (bas, ket). If a clip is missing the game speaks the part with the device voice.
- Slow blend for two-part words: part, 320 ms gap, part, then the whole word.
- Rule cards for the two patterns, with no vowel steps and no Key word row. The VC/CV line tells students to say the word the way they know it if the parts do not sound quite right.
- Speech scoring for two-part words: each part must be heard, so "bas" alone for "basket" is a miss ("second part missing").
- Runes are tap only (no mic), as in every World 6 rune.
- The level tabs on the title screen wrap to two rows so six worlds fit at 1093 x 614.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 7 FIND and REPLACE blocks |
| `audio.ts.edits.txt` | src/lib/audio.ts, 7 blocks |
| `speech.ts.edits.txt` | src/lib/speech.ts, 3 blocks |
| `SoundRuleModal.tsx.edits.txt` | src/components/SoundRuleModal.tsx, 10 blocks |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 5 blocks |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 2 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 3 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-287.patch`, `w6l1-words.ts` or `s287.test.mts`. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. Every edits file applies cleanly to fe5bebc and gives exactly the tested files (`tools/studio-tests/apply_edits_check.py`).
- `s287.test.mts`: 10 of 10 (level data, tiles, choices, locks, cutscenes, part and syl sound keys, Slow blend order, speech scorer, older levels' 1469 words unchanged, Spanish).
- Saved mic tries (4 fixtures, 517 tries, plain, grace and Spanish): no score changed on any older word.
- Browser (`tools/studio-tests/w6l1/s287_skyport.py`): 13 of 13 at 1366 x 768 and at 1093 x 614. Titan Forge play test (`w5l5_play.py`): 28 of 28.
- Word checks: decodable and classroom safe, 0 flags, including every tap choice and every syllable.
