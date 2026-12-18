# S-292: Skyport Docks battle orders and scout reports

Written and tested by Claude (Dec 18, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio fe5bebc with S-287, S-290 and S-291 applied.

## What it adds
- 48 battle orders (docs/W6-L1-ORDERS.md).
- Six scout reports (Waves 2 to 7; the card shows before Waves 2, 4 and 6). From World 6 each report carries its own question, so students cannot just look for the word after "first" (Mr. Scott, Dec 18). Question kinds: what comes last, what follows a creature, what a creature follows, which one will not come. No two reports in a row ask the same kind. The report text never says "first" or "last" and never opens with the answer.
- The card shows the report's own question, every word of it can be tapped to hear it, the Spanish line comes with the report, and a miss shows "Answer: ..." in place of "First up: ...". World 5 reports keep "What will come first?" as before.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 3 blocks |
| `ScoutReportCard.tsx.edits.txt` | src/components/ScoutReportCard.tsx, 3 blocks |

Do not copy `S-292.patch`. It is for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. `s290_292.test.mts` (in S-290): every answer is right for its own question on the main and Easy waves; no kind twice in a row; cards before Waves 2 to 7. Word check: every report, question, order, key and choice 0 flags (`tools/word_plan/check_passages.py`). New clips: bot, crash, blow (S-293).
- Browser `w6l1_play.py`: the Wave 2 report, its question as four tappable words, choices bot, hound and wing, a miss shows "Answer: bot", the card closes, a Battle Order before Wave 3.
