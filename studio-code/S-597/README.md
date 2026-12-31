# S-597: Spanish corrections

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at a97bf68. Nothing was pushed to the Studio. Words and two small rules only: no look, battle number, English word or sound changes.

| File | Edits | What it does |
|---|---|---|
| `ellSpanish.ts.edits.txt` | 35 | 15 word meanings, 5 missing meaning lines (bed, leg, set, beg, let), 10 tower lines, the "air" sound tip, the cognate mark |
| `cutsceneScripts.ts.edits.txt` | 24 | 23 cutscene lines, and both Spanish lines show in the 11 scenes that have no English caption |
| `scoutReports.ts.edits.txt` | 14 | "ola" becomes "oleada" in 14 questions |
| `intel.ts.edits.txt` | 8 | 9 creature card lines |
| `RiftSealScreen.tsx.edits.txt` | 5 | The Spanish names the button that is on the screen |
| `tutorial.ts.edits.txt` | 3 | 3 tutorial lines |
| `ScoutReportCard.tsx.edits.txt` | 2 | The Ready button, and "oleada" |
| `App.tsx.edits.txt`, `BattleOrderCard.tsx.edits.txt`, `phrases.ts.edits.txt` | 1 each | One line each |

Every old line, new line and reason: [fixes-s597.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/spanish-review/fixes-s597.json).

**The two rules.** (1) `getWordGloss` now counts the word list's cognate mark. The glossary line hid it, so 54 words showed "(cognate)" and 423 should. A mark typed in the glossary, true or false, wins; 11 words are set to false because the Spanish shown looks nothing like the English. (2) `getScriptSpanishCaption` gives a scene with no English captions its whole Spanish text.

**Checked:** `apply_edits_check.py` OK for all ten files; lint and build with S-597 alone; `s597.test.mts` 511 of 511 (143 of the same checks fail on a97bf68); `s597_game.py` 42 of 42 in the real game with S-598 also in.
