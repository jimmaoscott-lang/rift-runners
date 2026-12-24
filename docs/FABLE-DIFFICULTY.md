# Fable Review: How to Set Difficulty From What We Now Measure

Written by Claude (the project's director) on December 12, 2026, for Claude Fable. Same arrangement as `docs/FABLE-REVIEW.md`: read, run and analyze; give recommendations; change no game code.

## Your job

Find out why the Balance Lab robot and Mr. Scott's play disagree on at least one level, then recommend a way to set health (difficulty) for the rest of the build that follows what the tests and his play actually show. Look for patterns across all the runs listed below. Say how sure you are about each finding.

- **Read only:** `jimmaoscott-lang/rift-runners-studio` (built by Google AI Studio). Clone it, build it, run its Balance Lab headlessly. No pushes, pull requests or edits there, ever.
- **Write one file:** `docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md` in this repo (`jimmaoscott-lang/rift-runners`). Touch nothing else here. Do not change any prompt, decision or test report.
- **Delivering it:** if you can push to this repo, commit only that file to a new branch named `fable-difficulty` and open a pull request to `main`. If you cannot push, hand the whole file to the person running you.
- **No student data, ever.** Both repos are public.
- Writing rules: plain English, no em dashes, no "not X, it's Y" sentences. Mr. Scott is a special education teacher and does not code.

## The problem

Health numbers are set from the Balance Lab robot (`src/balance/`). The method since December 8: score every level and difficulty with the robot, then move health until a level scores the same as a reference. The "mix score" is the share of random plans that win, plus half of (the good plan's win rate + its Anchor share), over 4 Lab seeds (`tools/power-plan/round4/retune_cell.mts`).

On December 12 the tower ground rules changed (S-189 to S-191: every tower base must sit 26 px off the road line on traced open ground; the game and the robot share one rule). The robot then scored 39 of 76 level and difficulty cells as harder or easier than before, so S-192 was written to move health until the robot's score matched its old score.

Then Mr. Scott and his son played **The Furnace Core (W2-L5) on Expert** at health 0.22 on the new ground. They needed several attempts and say the difficulty is "where we want it". The robot, at that same setting, wins none of its Expert runs (good plan 0% wins, mix score 0.00, against 0.91 before the fix). S-192 would have cut that health to 0.175, which makes the level easier than the one he just approved. They also played **Mistveil Gorge (W3-L4) on Expert** (health 0.213, unchanged by the fix; Lab score 0.94 against 0.92 before) and it felt right. So the robot agrees with people on one level and is far off on the other.

If the robot reads some levels as harder than people find them, then every health number set from it makes the game easier than Mr. Scott wants, and the remaining levels (W4-L4 on, Worlds 5 to 8) would inherit the error. **S-192 is on hold.** Nothing from it is synced. Studio is at db7252d.

Suspects (unchecked; do not trust them, test them):
- The robot cannot use ground that people can (W2-L5's rune pads on the trail are exempt from the road rule in the game; check the robot's spot ring and grid scan, `src/balance/bot.ts`, and `studio-code/S-189`).
- The robot's tower spots are limited per map (25 to 42 spots from rings that start at 62 px, plus a grid scan on tight maps). Compare them with what a person can do.
- The score blends random plans and the "good plan", which may measure different things on different levels (random plans win about 0 to 15% on Hard and Expert).
- Human play differs from the robot in the ways that matter: reading accuracy and speed, mixing tower types, hero powers, selling and rebuilding, learning across attempts.
- Health may be the wrong lever on some levels (W4-L2 lost 43% of its spots when deep water closed).

## What Mr. Scott's play has told us (all dates 2026)

- Dec 9, Expert play after S-142: W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good.
- Dec 10: Stormspire Keep and Silver Crown tuned on the traced roads (his plays went well).
- Dec 11 to 12: The Mirror Shoals played fine, "maybe a tiny bit easy"; he thinks every level is a tiny bit easy (revisit when World 4 is complete). Siren Reef: "the play was good".
- Dec 12 (just now): Furnace Core Expert at 0.22 and Mistveil Gorge Expert at 0.213 both "where they need to be", several attempts each, on the new ground. Neither has been played on Easy, Normal or Hard since the ground fix.

The standing target: Easy and Normal winnable by reading well, Hard and Expert need good tower choices and several tries. See `docs/BALANCE-RESULTS.md` and `docs/POWER-PLAN.md` for the targets.

## Data to analyze (all in this repo)

| What | Where |
|---|---|
| Lab run on the first new ground (Studio 68420c7), 76 cells | `tools/placement/retune/retune_68420c7.jsonl`, `summary_68420c7.txt` |
| Lab run on the final ground (Studio db7252d), 76 cells | `tools/placement/retune/retune_db7252d.jsonl`, `summary_db7252d.txt` (columns: today's health, old score, new score at today's health, chosen health, change, chosen score) |
| What S-192 would have set | `studio-code/S-192/` (README has the table; `final_health.json`) |
| How the retune works | `tools/power-plan/round4/retune_cell.mts`, `tools/placement/retune/README.md`, `at.mts`, `run.sh` |
| Older runs and targets | `docs/BALANCE-RESULTS.md`, `docs/balance-sweeps/`, `docs/POWER-PLAN.md`, `docs/BOT-FIX-PLAN.md`, `docs/archive/` |
| The ground rule and the Python check | `docs/PLACEMENT-FIX-PLAN.md`, `tools/placement/`, `studio-code/S-189`, `S-190`, `S-191` |
| Test reports with Lab numbers per level | `docs/archive/STUDIO-TESTS-ARCHIVE.md` (Tests 80 to 94), `docs/archive/SESSION-LOG-ARCHIVE.md` |
| Mr. Scott's decisions | `AI-STUDIO.md`, "Mr. Scott's decisions" in the Studio `BUILD.md` |

How to run a cell: set `BASE` to a Studio copy at da28daf (before the ground fix) and `NEW` to a copy at db7252d, then `tsx retune_cell.mts LEVEL DIFF`. `tools/placement/retune/at.mts LEVEL DIFF h1,h2` scores a level at chosen health values. A cell takes 1 to 8 minutes. Keep scratch work outside the Studio folder.

## Questions to answer

1. **Why does the robot lose Furnace Core Expert at 0.22 while people win it?** Reproduce it. Show where the robot builds on that map and where a person can. Is it the pads, the spot rings, the plan search, reading accuracy, or something else? If it is a robot flaw, say what to fix. Claude writes the fix for the Studio as prewritten code.
2. **Is the same flaw behind the other large moves?** Check W2-L3 (Easy, Normal), W2-L5 (all four), W4-L2 (Easy, Normal), W4-L3 (Easy, Normal), W1-L5 Easy, W3-L4 (up). Which cells moved because of ground that people can really use, and which because of robot limits?
3. **Patterns across all 152 saved runs.** For example: which difficulties and levels does the score track well; where do random-plan and good-plan results disagree; do some levels sit at 0 or 100% for every plan (no signal); is the 0.06 tolerance too tight or too loose; how much does a rerun with other Lab seeds move a cell.
4. **A way to set difficulty from what the tests show.** Propose a method for the remaining levels that a person can check. For example: a robot band per difficulty that Mr. Scott's play has confirmed (Mistveil Expert 0.94 felt right), a different measure than the mix score, a calibration step against his plays, or fewer cells set by the robot. Include what to measure, a target number or range per difficulty, and how much human play is needed per level before health is locked. Say what would make you change the plan.
5. **What to do about the 39 moved cells.** Keep today's health everywhere, ship some of S-192, or something else. Name the cells and the order Mr. Scott should play them.

## What to deliver

`docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md`, one file, in this order:
1. The short answer (five lines or fewer): why the robot and Mr. Scott disagree, and what to do.
2. Findings, each with the evidence and how sure you are.
3. The proposed method for setting difficulty, step by step.
4. The cells to hold, ship or play first, as a table.
5. What you could not check (a person's play, the real mic, a Chromebook) and what Mr. Scott should try by hand.

Keep each section short. Mr. Scott reads this on a phone between classes.
