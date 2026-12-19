# S-297: World 5 scout reports ask their own questions

Written and tested by Claude (Dec 19, 2026) on a scratch copy of Studio 43f93f1. Nothing was pushed to the Studio.

## What it changes
Data only. The 25 World 5 scout reports (Lava Steps, Obsidian Hall, Charger Ridge, Titan Forge) get new text and their own questions, the way World 6 already works (S-292). Mr. Scott found on Dec 18 that every report asked "What will come first?" and most opened with "First up is...", so students hunted for the word after "first" and stopped reading.

- Four kinds of question for World 5: what comes first, what comes last, which one will not come in this wave, and which one does an action named in the report ("What will charge out?").
- No two reports in a row ask the same kind; the three cards a student sees in one battle (before Waves 3, 5 and 7) ask three different kinds.
- The text never says "first" or "last" and never opens with the answer.
- Each report has a Spanish line for its question. A miss shows "Answer: ..." (S-292 code).
- The Wave 2 reports of Lava Steps, Obsidian Hall and Charger Ridge now name their waves as built (they were written for an older wave list; students never saw them).
- Text source: docs/W5-SCOUT-QUESTIONS.md. The card code, pay, schedule and pictures do not change.

## Files (copy exactly; the FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 1 block (the 'w5-l2' to 'w5-l5' entries of SCOUT_REPORTS) |

## Tests (scratch copy)
- Lint and build pass; the edit file applied to 43f93f1 gives exactly the tested file (`tools/studio-tests/apply_edits_check.py`).
- Unit `tools/studio-tests/w5scout/s297.test.mts`: 6 of 6 (25 reports, each with its own question and Spanish line; every list follows its wave on the main and Easy lists; every answer right for its own question; wrong choices in the wave; no cue word, never opens with the answer; no kind twice in a row and three different kinds on the cards a student sees, with and without full Rift Locks; World 6 unchanged).
- Browser `tools/studio-tests/w5scout/w5scout_play.py`: 24 of 24 at 1366 x 768 and 1093 x 614 (the Wave 3 card on all four levels: new text, its own question with every word a button, the right choices, "Answer: ..." on a miss, console clean). Titan Forge `w5l5_play.py` 28 of 28 at both sizes (updated for the new Wave 3 answer and the new forge lord line).
- Reading check: 0 flags, 56 words, all with clips already; no new audio.
