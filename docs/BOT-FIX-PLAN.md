# Plan to fix the Lab robot (battle bot)

Written December 3, 2026 by Claude (director). Sources: `docs/FABLE-RECOMMENDATIONS.md` (R2, R5, R7), Fable's battle bot ideas note (66 ideas, given in chat by Mr. Scott), `docs/FABLE-CHECK.md`, and `docs/TEST-PLANS.md` (our 21 test plans, which replace Fable's 5 to 6 named plans).

Goal (Mr. Scott): stop retuning every level. The robot sets every level's numbers, so the robot gets fixed first, then every level is retuned once.

## Progress

- Step 1: done (S-79, Test 45).
- Step 2: done (S-80 and S-81 passed, Test 46, Studio cb9f99c); golden plans tool (idea 48) done. Idea 47 (game vs Lab side by side) still needs a script in tools/studio-tests; Fable's harness is not in the repo.
- Step 3: done (S-82 and S-83, Test 47, Studio 3098c5c).
- Step 4: done (S-84, Test 48, Studio 1326f08). Written Dec 4. Tested on scratch first (docs/balance-sweeps/2026-12-04-step4-openings.md). Openings leave the random pool but stay in the search as 60 starting plans, because removing them from the search collapsed the best plan on W3-L1 Expert. Every random plan still buys a Rail through the armor counter rule; step 5 fixes that.
- Step 5: done (S-85 to S-87, Test 49, Studio f257463; all 104 cells match the scratch run). Written Dec 4 as S-85 (counters from the damage numbers, ideas 21 and 22), S-86 (kill zone first, idea 20, and reserve towers for leftovers) and S-87 (search tries specialties and targeting, starts from the test plans, Best without Rail line; ideas 23, 24, 33, 34). Tested first on scratch (docs/balance-sweeps/2026-12-04-step5-habits.md). Dropped after testing: finish one tower first (18, plans got weaker), slows ahead of damage (19, no steady gain), about 100 spots (31, no steady gain). Not tried this step: 26 (plan with real income), 30 (game's map check for spots), 44 (second-try pay), 3 and 15.
- Step 5 result on scratch: random plans with no Rail now exist on W2-L3, W3-L2 and W3-L3; W2-L2, W2-L4, W2-L5 and W3-L1 still buy a Rail in every or almost every random plan because the damage numbers rank it first. No plan without a Rail wins any Expert level except W2-L2 (1 of 5 rolls). Seeds now agree within 2.0 points on average (was 3.1). Step 8 should use the Best without Rail line.
- Step 6: written Dec 4 as S-88 (8% health spread, bosses and split children excluded, Lab on its own random stream, robot v2.8). Tested on scratch first (docs/balance-sweeps/2026-12-04-step6-health-spread.md): Lab random plans win moves 0.8 points on average (largest 2.5), seeds agree as before, 21 of 104 golden plans move (average Anchor -1.4). On a 3-Rail Skyreach Bridge Expert plan the biggest 1% health step drops from 37 Anchor points to 20. Small help today; the big cliff was the Rail wall that S-79 ended.
- Mr. Scott playtest, Dec 4 night (before S-88): every Expert level in Worlds 1 and 2 felt good. World 3 Expert: still won every level on the first play, but needed three Rail Turrets (the field limit) each time. Step 7: keep World 1 and 2 Expert where they play now (his feel overrides the robot target where they disagree, for example W1-L2 Expert reads 56% against a 27% target); make World 3 Expert harder. Step 8: matches the Lab (no plan without a Rail wins any World 3 Expert level), so the Rail question is real.
- Step 6: done (S-88 passed, Test 50, Studio 9fe0712).
- Mr. Scott playtest, Dec 4, 10 pm (after S-88): World 3 Expert, two levels played, both won on the first try with three Rail Turrets (Piercing Rail) plus other towers. World 2 Expert, won in about three tries with two Golems surrounded by Ember Cannons. World 1 Expert, won in three tries. Level numbers not given. For step 7: World 3 Expert is still too easy; compare World 1 and 2 against his Expert tries table (8 to 12) and his earlier 'felt good' before changing them.
- Step 7, first part (Dec 4, Opus): World 3 Expert only, as Mr. Scott asked. S-89: Stonewatch Pass Expert 0.30 to 0.31, Skyreach Bridge Expert 0.35 to 0.38; Dawnbreak Terrace stays 0.40. Data and calls: docs/balance-sweeps/2026-12-04-step7-w3-expert.md. Step 8 waits for the S-89 playtest. Still to do in step 7: re-pick the any-plan targets, retune Easy, Normal and Hard, Dawnbreak Terrace Expert from his next Anchor.
- Dec 4 (after S-89): Mr. Scott won all three World 3 Expert levels first try with 3 Rails. Robot: locking Piercing Rail makes W2-L4, W2-L5 and W3-L1 Expert unwinnable at today's health; it carries the Rail-era tuning. Step 8 moves ahead of the rest of step 7 so levels are retuned once. Data: docs/balance-sweeps/2026-12-04-step8-rail.md.
- Step 7 note: re-pick the any-plan targets for the clean random pool before retuning (they were set when 65% of random plans were Mr. Scott's openings).

- Found Dec 4 (unspent_check.ts, Skyreach Bridge): the robot only spends leftovers on upgrades for towers already in its plan. Once those are maxed it stops spending (Easy best plan: 1,337 then 2,190 crystals piling up in the last two waves). Add to step 5: when every planned tower is maxed, buy the next tower the counter rules pick (done in S-86 as 3 reserve towers). Crystals earned in the final wave cannot be spent and are expected (Expert: 393 of its 488).

## Rules for this work

- Robot changes and game changes go in separate prompts and separate syncs, so any number that moves has one cause (lesson of Test 42).
- Claude tests each robot idea in a scratch copy before writing its prompt.
- Every Lab report carries a robot version stamp, so numbers from different robots are never compared.
- Mr. Scott's decisions in the Studio `BUILD.md` stand. No student data anywhere.

## The plan, in order

| Step | What | Type | Who checks by hand |
|---|---|---|---|
| 1 | Rail limit of 3 on the field (replaces S-76) | Game, 1 prompt | Mr. Scott and son play Skyreach Bridge Expert |
| 2 | Lab reports the truth: version stamp, break-even health, Anchor lost per wave, unspent crystals, kill share, error bars with extra seeds near a band edge, fresh rolls for best and good plans, a better good plan, fluent-reader and tap-pay rows, waves needed to finish | Lab only, 2 prompts | Mr. Scott opens the Lab and says whether the report is readable |
| 3 | Our 21 test plans and their pass or fail checks (`docs/TEST-PLANS.md`), plus the monoculture, dead tower and must-have alarms | Lab only, 2 prompts | Mr. Scott reads one level's pass or fail list |
| 4 | Take the three scripted Rail openings out of the random plans; report them as their own row | Lab only, 1 prompt | None |
| 5 | Better robot habits, tested first in scratch: counters worked out from the game's own damage code (drop the hand lists and the Rail and Acid bonus), finish one tower before the next, slows just ahead of damage, kill zone first, search picks specialties and targeting, about 100 placement spots, search starts from the test plans, keep the best plan of each style | Lab only, 2 to 3 prompts | None |
| 6 | Small random spread in creature health (about 8% either way), game and Lab together | Game, 1 prompt | Play one level per world |
| 7 | One retune pass on every level with the fixed robot | Game numbers | Mr. Scott plays the levels that moved most |
| 8 | Bigger Rail question (Rails cannot hit fliers?) judged on the fixed robot | Decision, then maybe 1 prompt | Mr. Scott decides |
| Before World 4 | Robot runs on the real game engine with drawing off; Gear Up loadout choice; traits read from data; multiple rift openings | Lab, bigger | None |

Claude-side tools (no AI Studio prompt, no sync): the side-by-side game vs Lab check after every sync (idea 47) and golden plans (idea 48) get added to `tools/studio-tests` during step 2.

Rough cost: steps 1 to 5 are about 8 to 9 small prompts over 3 or 4 sessions (Opus for steps 4 and 5, Sonnet for the rest). Step 7 is one Opus session.

## How we know the robot is fixed

- It tries plans without Rails, and some of them win at some health.
- When a rule changes, its ordinary plans adapt.
- Its best plan is at least as strong as the best hand-built plan on every level.
- Two runs with different seeds agree within about 2 points.
- A robot change with no game change moves no tuned number by more than its noise.
- The Intel-card plan wins Normal on every level.

## All 66 ideas, sorted

Piles: **Now** (in steps 1 to 4), **Test first** (step 5 or 6, scratch test before any prompt), **Later**, **Skip**.

| # | Idea | Pile | Reason |
|---|---|---|---|
| 1 | Plan ladder | Skip | Replaced by our 21 test plans; the best known plan is plan 21 |
| 2 | Student personas | Skip | Covered by our test plans (build only, tall, one tower, newest only) |
| 3 | Tries to a first win | Test first | Useful, but the learner needs its own rules; try in scratch |
| 4 | Break-even health as main number | Now | Moves smoothly where win or lose jumps |
| 5 | Anchor lost per wave, wave of death | Now | Cheap, shows where plans break |
| 6 | Single-tower check | Now | Test plan 17 |
| 7 | Leave-one-out check | Now | Test plan 18 |
| 8 | Monoculture alarm | Now | Would have flagged the Rail at once |
| 9 | Dead tower alarm | Now | Cheap, flags towers nobody needs |
| 10 | Kill share | Now | Keeps the kill pay question visible |
| 11 | Unspent crystals and build width | Now | Part of our spend-everything rule |
| 12 | Error bars, auto extra seeds | Now | One run can be off 5 to 7 points |
| 13 | Fresh rolls for best and good plans | Now | Best plan reads 1 to 4 points high today |
| 14 | Better good plan | Now | Today it mostly measures refined copies |
| 15 | Expert trade-off curve | Test first | Only needed for the Skyreach Bridge and W3-L1 Expert decision |
| 16 | Robot version stamp | Now | Stops mixing numbers from different robots |
| 17 | Remove scripted Rail openings | Now | Confirmed: they make the random number |
| 18 | Finish one tower before the next | Test first | Also a test plan setting; check it as a habit |
| 19 | Slows ahead of damage, second line | Test first | Frost is undervalued today |
| 20 | Kill zone first | Test first | Matches how Mr. Scott plays |
| 21 | Counters from the game's damage code | Test first | Biggest fix; new towers need no robot edits |
| 22 | Remove the Rail and Acid armor bonus | Test first | Goes with 21 |
| 23 | Search picks specialties | Test first | Shatter Coil is never tried today |
| 24 | Search picks targeting | Test first | Also a test plan setting |
| 25 | Sell and move towers | Later | Students rarely do it; adds search cost |
| 26 | Plan with real income per wave | Test first | Buying is guessed today |
| 27 | React to leaks during a level | Later | Big change; test plans cover most of it |
| 28 | Sloppiness | Later | Useful after the basics hold |
| 29 | No-powers and powers-at-once players | Skip | Test plan setting already runs powers off |
| 30 | Game's map check for spots | Test first | Fable's count is an estimate; confirm in the game |
| 31 | About 100 placement spots | Test first | Helped Skyreach Bridge, not W3-L2 |
| 32 | Nudge towers after the search | Later | Small gain |
| 33 | Start search from the test plans | Test first | Cheap way to find stronger plans |
| 34 | Best plan of each style | Test first | Shows the best plan without Rails |
| 35 | Constrained searches as rows | Skip | Covered by test plans 17 to 20 |
| 36 | Screen on one roll first | Later | Speed only |
| 37 | Same word rolls across plans | Later | Noise cut; do with 58 |
| 38 | More refine rounds, mixing plans | Later | Costs run time |
| 39 | Fluent-reader row | Now | Mr. Scott tests with fluent income |
| 40 | Reading during waves | Later | Needs the Mega blast in the Lab first |
| 41 | Tap and speak pay rows | Now | Tap readers earn less |
| 42 | Per-pattern accuracy | Later | Real, but a bigger reading model |
| 43 | Reading speed | Later | Same |
| 44 | Second-try and help pay exact | Test first | Check how far the Lab differs today |
| 45 | Waves needed to finish | Now | Flags levels a weak reader may never finish |
| 46 | Robot on the real game engine | Later (before World 4) | Ends drift between game and Lab |
| 47 | Side-by-side check after each sync | Now (Claude tool) | Cheap, Fable's harness exists |
| 48 | Golden plans | Now (Claude tool) | Flags surprise changes after a sync |
| 49 | Recorder in Builder Mode | Later | Nice for Mr. Scott's own games |
| 50 | Load a robot plan into Builder Mode | Later | Same |
| 51 | Model reading timers and Mega blast in the Lab | Later | Goes away with 46 |
| 52 | Health finder | Later | Claude does this by hand today |
| 53 | Add-one test report | Later | Use it for the Crystal Launcher decision |
| 54 | Sensitivity report | Later | Nice to have |
| 55 | Threat report | Later | Partly in step 2 (Anchor per wave) |
| 56 | Built-in what-if switches | Later | Scratch patches work for now |
| 57 | Creature health spread | Test first | Game change, step 6 |
| 58 | Speed and caching | Later | Needed once runs get long |
| 59 | Nightly sweep | Skip | Nothing runs nightly; Claude runs the Lab per session |
| 60 | Plain English report card | Later | After the numbers can be trusted |
| 61 | Picture of the best layout | Later | Same |
| 62 | Why-did-it-lose trace | Later | Same |
| 63 | Gear Up loadout choice | Later (before World 4) | Not needed until loadouts matter |
| 64 | Traits from data | Later (before World 4) | Goes with 21 |
| 65 | More than one rift opening | Later (before World 4) | Saved for World 4 |
| 66 | Must-have alarm for new towers | Now | Same check as leave-one-out, aimed at new towers |
