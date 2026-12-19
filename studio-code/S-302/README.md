# S-302: Hangar Nine reading code and the scout report bonus

Written and tested by Claude (Dec 19, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio a0a78ae. Code only: no level uses any of it until S-303 (words) and S-306 to S-308 (the battle).

## What it adds
- **Open syllable and flex tiles.** Two new syllable patterns, `open` (ro | bot) and `flex` (cab | in), plus `y_e` (hap | py), join `compound` and `vccv`: two tiles with the split mark, each part plays its own `syl:` clip.
- **y as a vowel.** Pattern `y_i` (fly): sound tiles, and the y tile plays long i. Speech wants /aɪ/ for it.
- **Four rule cards:** `rule.open.v1`, `rule.flex.v1`, `rule.y_i.v1`, `rule.y_e.v1`, with their lock colors and Spanish tips (draft lines for the Spanish teacher review).
- **Speech:** open, flex and y_e words are two-part words (both parts must be heard, the S-287 rule). New for words that end in a vowel (hero, happy, zero): the second part counts only as well as its final vowel was heard, so "hap" for happy no longer passes.
- **The scout report bonus (W6-L2 on).** After Ready the card offers "Keep the report" and "Hide the report: +N bonus". Hide takes the report away; a miss brings it back as "Look back" with "You get one more chance". Pay in Forge words: Ready 0.75, right with the report showing 2.25, right hidden 3.25, right on the second chance 1.5, a miss the help share, Expert's second try as today. The dare message shows once per device (`rift_runners_scout_dare_v1`), and a speaker button replays it (clip `scout.dare.v1`) on every card. Skyport Docks and World 5 keep their card and pay.
- **Balance Lab rule** for the bonus (`readingExtras.ts`, `sim.ts`): the Lab reader keeps the report and answers at its own reading rate. The Lab also pays Tap only questions at the Tap only rate from here on.
- **Level record:** `scout: { cards, hidden, hiddenRight }` (cards answered, cards answered with the report hidden, and how many of those were right on the first pick). No names, no text. It reaches the teacher's Sheet in the record's Data column with no Sheet change.
- `ScoutReportCard.tsx` holds a tested working version of the new steps. Its look (colors, spacing, sizes) is AI Studio's to restyle in S-310; the test ids must stay.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 2 blocks |
| `speech.ts.edits.txt` | src/lib/speech.ts, 7 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `SoundRuleModal.tsx.edits.txt` | src/components/SoundRuleModal.tsx, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `readingExtras.ts.edits.txt` | src/balance/readingExtras.ts, 3 blocks |
| `sim.ts.edits.txt` | src/balance/sim.ts, 2 blocks |
| `scoutReport.ts.edits.txt` | src/lib/scoutReport.ts, 3 blocks |
| `teacherReport.ts.edits.txt` | src/lib/teacherReport.ts, 5 blocks |
| `ScoutReportCard.tsx.edits.txt` | src/components/ScoutReportCard.tsx, 10 blocks |

Do not copy `S-302.patch` or `s302.test.mts`. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. The edit files applied to a0a78ae give exactly the tested files.
- `s302.test.mts` 13 of 13 (run on the copy with S-302 only): every older level's words, tile sounds and speech keys unchanged; the new tiles, scorer, pay table and card steps.
- Saved mic tries (4 sets, 517 tries, plain, grace and Spanish fits): the same result as before on every one.
- Golden plans (Skyport Docks, Titan Forge, Lava Steps): 0 plans moved.
