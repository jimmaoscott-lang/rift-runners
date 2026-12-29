# Level Development Workflow

Written December 7, 2026 (Claude) at Mr. Scott's request. Status: **approved by Mr. Scott, December 7, 2026.** Three sittings per level is fine (he gets about 10 hours of AI Studio time the way the work has been going). The art bank is on. The play check is Normal and Expert; he plays other difficulties when he wants to. The short version is in `CLAUDE.md`.

**Updated December 13, 2026 (Mr. Scott approved):** the map is painted and traced right after the brief (stage 1b), so every balance number is set on the real map, and health is set with smart plans instead of the robot. Starts with World 5 Level 1; The Leviathan Deep (W4-L5) finishes on the old order.

## The idea

Three workers, each doing only what it is best at:

| Who | Does | Never does |
|---|---|---|
| **Claude** | Plans the level, writes and tests all logic and data code ahead of time (`studio-code/`), tests every sync, writes fix prompts | Art, audio recording, pushing to the Studio repo |
| **AI Studio** | Copies Claude's code in, makes everything a student sees and hears (maps, towers, creatures, screens, clips) | Inventing word lists, speech rules or balance numbers |
| **Mr. Scott** | Runs prompts, listens, plays, decides game feel | Editing code, hunting bugs, re-explaining decisions |

Mr. Scott's time is the scarce part, so the workflow has him do four things only: **decide, build, listen, play.**

## One level, start to finish

Each level moves through the same stages. A stage is finished only when its gate is met.

| Stage | Who | What happens | Gate to move on |
|---|---|---|---|
| **1. Brief** | Claude (Opus), no AI Studio needed | One page for the level: final word list (checked), a sketch of the road and where towers can go, the new tower and two new creatures with numbers from the Power Plan, draft waves, two smart plans (one best style, one careless), battle orders (all three choices fit the words next to the blank: DESIGN.md, "Battle order choices") and other reading text, and the map's art list entry. Health here is a draft on the sketch, used only to check the level idea works. Ends with one short list of questions for Mr. Scott | Mr. Scott answers the questions in one message |
| **1b. Map** | Mr. Scott in AI Studio, then Claude | Mr. Scott paints the map from the art list (spare AI Studio time is fine) and syncs. Claude checks it follows the sketched road, then traces the road and the tower ground (tools/placement/README.md). If the painting is wrong, it is fixed here, before any balance work | Map synced and traced, and he likes the look |
| **2. Prewrite** | Claude (Sonnet) | Writes and tests the code for every logic and data part on a scratch copy, **on the real traced map**: waves, health from the smart plans in the Lab, and the robot floor check. Writes the prompts in three batches (below). Writes the art list for the tower and creatures. **Runs a small robot voice test of the level's new mic rules and risky words before the Words batch** (Mr. Scott, Dec 23; `tools/robot-voice-test/`) | Every prompt says "Prewritten code: yes" or "look only", and its tests passed on the scratch copy |
| **3. Build A: Words** | Mr. Scott in AI Studio | Code prompt, then words and clips prompt. Sync | Synced |
| **4. Listen** | Mr. Scott, listening page | Tick Changed only, Play changed, mark Wrong, Copy my list, paste to Claude | List pasted (or "all good") |
| **5. Build B: World** | Mr. Scott in AI Studio | New tower, new creatures, waves and health (the map is already in from stage 1b). This is where AI Studio's art time goes. Mr. Scott judges the look himself. Sync | Synced, and he likes the look |
| **6. Test** | Claude (Sonnet; Opus for the first level of a world) | Compares the synced files with `studio-code/`, plays the level at both screen sizes, runs the smart plans in the Lab to confirm the stage 2 health (Expert judged with a 95% reader), runs the robot as a floor alarm only (no single tower carries the level; Easy random plans), writes the ranked problem list and fix prompts, including re-records from stage 4 | Test report written |
| **7. Build C: Fixes and balance** | Mr. Scott in AI Studio | Fix prompts, re-records, and any balance change from the stage 6 test. Sync | Synced |
| **8. Play** | Mr. Scott | Plays the level once on Normal and once on Expert, reads 10 words on the mic. No report needed: he tells Claude only when something is wrong (Mr. Scott, Dec 13). His play is the final check on health. His winning plan replaces Claude's smart plan as the Lab's saved best plan for the level | He has played it, or says it felt right |
| **9. Close** | Claude (Sonnet) | Final check, his winning plan saved in the Lab, golden plans saved, tracker row ticked, any last small fix prompt | Level marked done |

**A level is done when:** its word list matches Claude's word for word, every clip passed the listening check, it has its own map, tower and creatures, the Lab numbers are on the ramp, Mr. Scott has played it on Normal and Expert, and no problem ranked 1 or 2 is open.

## Four sittings per level

Mr. Scott's AI Studio time for one level is four sittings, each ending in a sync:

1. **Map** (stage 1b). One painting and a sync. Short; spare AI Studio time works.
2. **Words** (stage 3). Small, mostly copying. Has the clips, so it is the one that uses the most AI Studio effort.
3. **World** (stage 5). Tower and creature art, waves and health.
4. **Fixes and balance** (stage 7). Short.

Between sittings he does not need Claude unless something breaks. He comes back to Claude three times per level: after the map (for the trace), after the World sitting (for the test) and after playing (to close).

## How health is set (Dec 13)

- **Smart plans set health.** Each brief has two: one built the best way Claude can find, one careless. On boss levels, helper sessions can try to beat the best plan.
- **Mr. Scott's play is the final check.** His winning plan becomes the level's saved best plan in the Lab.
- **Expert is judged with a 95% reader**, not 100%.
- **Hard has a headroom check (Claude, Dec 26, Test 205).** Hard is still placed with the robot, at the low end of its range in World 8. Then the best smart plan is run with `tools/difficulty/headroom/headroom.mts`: with the 80% reader it must win at least 37 of 40 at the level's Hard health, and its headroom (how many times harder the creatures could be before it wins half its rolls) must be between 1.35 and 1.55. Above 1.55, raise Hard. Improve the plan on the final map and waves first (`planopt.mts`, 100 steps or more): on W8-L2 an earlier version of the best plan read 1.55 and the final one 1.68 at the same health. When the robot and the headroom disagree, headroom decides Hard and the robot share is written down (W8-L2: 27%). Run at stages 1b and 6. It was added because the robot's share stayed steady while Hard grew easier for a player who plans well (World 5 about 1.5, World 7 about 1.8).
- **The robot is a floor alarm only:** no single tower carries a level (rule 3), and Easy is checked with random plans.
- **No tower holds the ground alone (Mr. Scott, Dec 18): the ground-hold check.** Rule 3 asks whether the level can be won without a tower. This asks the opposite: whether a few traps can win it with almost nothing else. Run at stage 1b, stage 2 and stage 6 with `tools/power-plan/trap-retune/groundhold.mts`, on Expert at the level's health with a 95% reader. A "wall" is every road trap at its limit with its best specialty plus four of one shooter, with and without Lenses, placed the best way Claude can find. It passes when (1) each wall wins at most 3 of 10, (2) no road trap type deals more than 35% of a wall's damage, and (3) smart plan A wins 8 of 8 with no tower type above 60% of its damage. When it fails, fix it in this order: a creature in the level that leaps traps or flies in numbers, then the level's road trap power (`trapPower`: Spike Pit, Poison Fog, Shock Trap), then health. Started with W5-L4 and W5-L5 (Test 132, S-284). Every brief from W6-L1 on sets the level's trap power and shows the check. **From W7-L1 stage 1b (Dec 22): every wall buys its four shooters first and its traps after, and the best one is improved with `search.mts`.** Walls that bought traps first died in Wave 1 or 2 and hid a Chrono wall that held Expert alone. When the shooter is what holds, fix the shooter (a field limit first), then the list above.

## Stay one level ahead, never two

While Mr. Scott builds level N, Claude prepares the brief and prewritten code for level N+1. That way a batch is always waiting when he has AI Studio time.

Claude stops at one level ahead. Prewritten code is tested against the Studio as it is today, so code written two levels early would be tested against a build that no longer exists.

## The art bank (uses spare AI Studio time)

Art does not depend on balance numbers, so it can run ahead of everything else. For each world Claude writes an **art list**: every map, tower, creature and effect that world needs, with a short description and the size and file rules. Whenever Mr. Scott has free AI Studio time and nothing in the build queue, he makes pieces from the art list. They wait in the Studio until their level's World sitting uses them.

This is the best use of the free graphics time: it never blocks on Claude and never risks the build.

## Rules that keep the build on track

1. **One Claude session writes at a time.** Other chats can answer questions and read, but only one updates the repo. Two writers collided on Dec 7 and made a duplicate test entry.
2. **Run prompts in the listed order, by number.** "Run S-###". The Status line tells AI Studio what is finished.
3. **If AI Studio says prewritten code does not fit, stop.** Bring it to Claude. No improvising.
4. **Decisions once.** Claude asks all of a level's questions together at stage 1. Answers go into the decisions list the same day, and nobody asks again.
5. **Small look changes go straight to AI Studio** (a color, a button spot, a typo). Anything touching words, speech, balance or settings goes through Claude.
6. **Listen before play.** A wrong clip found at stage 4 costs one re-record. Found by a student, it teaches the wrong sound.
7. **No new level starts while a problem ranked 1 or 2 is open** on the level before it.
8. **World gate.** Before the first level of a new world: the Power Plan numbers for that world are locked, the word plan for it is checked, and its art list exists.

## Which Claude model, to save credits

| Job | Model |
|---|---|
| Level brief; first test of a new world; balance and speech judgment | Opus |
| Prewriting code; routine tests; fix prompts | Sonnet |
| Trimming docs, rerunning checkers, rebuilding the listening page | Haiku |

One Opus session per level (the brief) is the target. Everything else should fit in Sonnet.

## Where the build is today, in this workflow

Updated December 26, 2026 (W8-L1 closed; W8-L2 brief written).

| Level | Where it is |
|---|---|
| Worlds 1 to 3 | Built |
| W4-L1 to W4-L4 | Closed |
| W4-L5 The Leviathan Deep (boss) | Closed (Test 102, Studio 34ea773), on the old order. World 4 complete. Its 114 clips still wait for the listening check |
| W5-L1 Cinder Gate | Closed (Dec 15, Test 115, Studio a10568b). Mr. Scott's play check found nothing wrong |
| W5-L2 Lava Steps | **Closed Dec 17.** Built and checked (Tests 116 and 121), play passed (Dec 16), golden set saved on Studio 409fc2f |
| W5-L3 Obsidian Hall | **Closed Dec 17.** Built and checked (Tests 118 and 121). Health 0.12, 0.22, 0.25, 0.27. Golden set saved on Studio 409fc2f |
| W5-L4 Charger Ridge | **Closed Dec 18** (Test 133, Studio fe5bebc). Trap retune S-284 in; Expert 0.14; Mr. Scott's play found nothing wrong. Golden set saved. Listening check still in his batch |
| W5-L5 Titan Forge (boss) | **Closed Dec 18** (Test 133, Studio fe5bebc). Expert 0.20; boss video in (S-283); Mr. Scott: "Titan is great". Golden set saved. World 5 complete. Listening check still in his batch |
| W6-L1 Skyport Docks | **Closed Dec 19** (Mr. Scott; Test 139, Studio c77e4ae). Health 0.12 / 0.20 / 0.24 / 0.22; full trap power; he beat Expert. Golden set saved (tools/studio-tests/golden_c77e4ae_w6l1.json) |
| W6-L2 Hangar Nine | **Closed Dec 19** (Mr. Scott played Hard and Expert, "play was good"; Test 142, Studio 6ead68e). Health 0.20 / 0.26 / 0.42 / 0.42. S-311 Anchor badge in. Golden set saved (tools/studio-tests/golden_6ead68e_w6l2.json). Listening check still in his batch |
| W6-L3 Cloud Deck | **Closed on play Dec 20** (Mr. Scott played Normal and Expert, game test passed; Test 146, Studio 08937e4). Health 0.20 / 0.30 / 0.32 / 0.30. Golden set saved (tools/studio-tests/golden_08937e4_w6l3.json). S-325 (6 tap choice clips) tested Dec 20, Test 147, Studio 2465d63; Mr. Scott heard the 6 and they sound right (Dec 20) |
| W6-L4 Storm Gantry | **Closed Dec 21** (Mr. Scott played and approved; Tests 158 and 159, Studio 98a714c). Health 0.22 / 0.36 / 0.34 / 0.29. Golden set saved (tools/studio-tests/golden_98a714c_w6l4.json); W6-L1 to W6-L3 golden 0 moved. Four Skyport Docks and Hangar Nine tap choices wait for S-357 and S-358 |
| W6-L5 Overlord Spire (boss) | **Closed Dec 22** (Mr. Scott played Normal and Expert; Test 163, Studio cfc7afe). Health 0.20 / 0.42 / 0.38 / 0.38; Overlord 3,600. Golden set saved (tools/studio-tests/golden_cfc7afe_w6l5.json); older sets 0 moved. World 6 complete. Five clips wait for his listening check; the victory video waits for his clips |
| W7-L1 Vault Gate | **Closed Dec 22** (Mr. Scott played Hard and Expert, first-try wins; Test 166, Studio 23d825a). Health 0.20 / 0.30 / 0.36 / 0.384 with 10% more creatures on Expert (S-380, his dials); Chrono Tower at most 2. Golden set saved (tools/studio-tests/golden_s380_w7l1.json); older sets 0 moved. Every clip checked. Next level: W7-L2 |
| W7-L2 Rune Hall | **Closed Dec 23** (Mr. Scott closed it after playing, "seems good so far"; Test 173, Studio e17936f). Health 0.22 / 0.26 / 0.30 / 0.40 with 10% more creatures on Expert. Every word passed his listening. Golden set saved (tools/studio-tests/golden_e17936f_w7l2.json); Vault Gate and Overlord Spire sets 0 moved. Open, not holding it: the seven new cards, and 10 words on the mic after Jan 1. Next level: W7-L3 |
| W7-L3 Gilded Crypt | **Closed Dec 24** (Mr. Scott played it and won Expert on his third try, Anchor 13 of 20; Tests 174 to 176, Studio dfa11ff). Health 0.14 / 0.28 / 0.30 / 0.38 with 10% more creatures on Expert. Every clip passed his listening. S-405 skipped. Golden set saved (tools/studio-tests/golden_dfa11ff_w7l3.json); all 33 older levels unchanged. Open, not holding it: S-404 (the prefix mic rule, about Jan 1), the five prefix cards, and 10 words on the mic after Jan 1. Next level: W7-L4 |
| W7-L4 Shifting Sands | **Closed Dec 24** (Mr. Scott closed it; Tests 185 to 191, Studio ae3b413). Health 0.20 / 0.28 / 0.38 / 0.40 with 10% more creatures on Expert. The mic stays as it is (his decision). [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L4.md) |
| W7-L5 Keeper Throne (boss) | **Closed Dec 25** (Mr. Scott played Normal and Expert and read 10 words on the mic, no problems; Tests 192 to 200, Studio 41341d5). Health 0.20 / 0.32 / 0.36 / 0.38 with 10% more creatures on Expert; Vault Keeper 4,400. Golden set saved (tools/studio-tests/golden_41341d5_w7l5.json). World 7 complete. The victory video waits for his clips. [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L5.md). Next level: W8-L1 |
| W8-L1 Rift Edge | **Closed Dec 26** (Mr. Scott played Normal, Hard and Expert and read words and phrases on the mic; Tests 201 to 207, Studio 7c82bbf). Health 0.12 / 0.30 / 0.40 / 0.38 with 10% more creatures on Expert. Golden set saved (tools/studio-tests/golden_7c82bbf_w8l1.json, robot v3.3). S-462 to S-464 (hearing help, phrase mic and sound fixes) are built and pass (Test 208, Studio e6c1ffb). [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md). Next level: W8-L2 |
| W8-L2 Null Field | **Closed Dec 27** (his son won Expert with 19 on the Anchor; Tests 209 to 215, Studio 7abc826). Health 0.16 / 0.40 / 0.52 / 0.56 with 10% more creatures on Expert. [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md). Next level: W8-L3 |
| W8-L3 Hydra Pools | **Closed Dec 27** (Mr. Scott won Hard and Expert, Expert with 10 of 20 on the Anchor, "tough but it is still beatable"; Tests 216 to 224, Studio 331c3d0). Health 0.28 / 0.42 / 0.56 / 0.56 with 10% more creatures on Expert, Hard and Expert locked. [His Expert board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-winning-plan-expert.jpg). Golden set saved (tools/studio-tests/golden_331c3d0_w8l3.json, robot v3.3, with smart plans). [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md). Next level: W8-L4 |
| W8-L4 Blackout Hollow | **Closed Dec 28** (Mr. Scott won Hard with 20 of 20 on the Anchor and closed the level, then won Expert Dec 29 with 1 of 20; Tests 226 to 244 and 247, Studio eabd3b4). Health 0.30 / 0.40 / 0.56 / 0.58 with 10% more creatures on Expert, Hard and Expert locked. [His Expert board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-winning-plan-expert.jpg). [His Hard board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-winning-plan-hard.jpg). Golden set saved (tools/studio-tests/golden_7ab8eef_w8l4.json, with smart plans). [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md). Next level: W8-L5, the last |
| W8-L5 Heart of the Rift (last boss) | **Closed Dec 29** (Mr. Scott won Expert with 4 of 20 on the Anchor and said "it is good"; Tests 245 to 251 and 253, Studio 412fd10). Health 0.22 / 0.32 / 0.42 / 0.45 with 10% more creatures on Expert, Expert locked; the Heart 6,000. S-530 not run. [His Expert board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-winning-plan-expert.jpg). Golden set saved (tools/studio-tests/golden_412fd10_w8l5.json, with smart plans). [Brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md). World 8 complete, and all 41 levels are closed |

**Scout reports (found Dec 26, W8-L2 stage 2):** a level with seven waves opens a scout report only before Waves 2, 4 and 6; battle orders open before Waves 3, 5 and 7. Briefs put the three reports a student needs most on 2, 4 and 6.

## Proposed order from here

1. Mr. Scott decides what comes next: the W5-L1 brief, the skins shop prompts, or the music prompt (STATUS.md, Do next).
2. Before W5-L1: the World 5 gate (Power Plan numbers, word plan, art list), then the brief.
3. W5-L1 map sitting (1b), then the rest of the stages in order.
