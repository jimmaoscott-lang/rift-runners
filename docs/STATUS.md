# Where We Are Now

Updated December 6, 2026 (Lab speed Batch A S-108 to S-110 tested and passed; S-106 and S-107 tested, fixes S-115 to S-117 written; Lab speed prompts S-108 to S-113 waiting; fix round 3 after Dec 9). Keep this to one page. Replace old facts instead of adding to them.

## The game
- Main build: AI Studio version (`rift-runners-studio`). Play: https://jimmaoscott-lang.github.io/rift-runners-studio/
- Built so far: World 1 (Level 1 is a spotlight tutorial), World 2, and World 3 Levels 1 to 3. Stonewatch Pass (W3-L2) has its own map, the Acid Sprayer, the Crag Troll and the Granite Shellback. Skyreach Bridge (W3-L3) has its words, clips, its own three-spire map, the Fire Foam Tower, the Rime Hound and the Spire Wyvern; it still borrows the Stonewatch Pass waves until S-73.
- The title page shows wins by difficulty (E N H EX badges).

## Latest news
- Dec 6 (Test 57): Lab speed Batch A (S-108 to S-110) synced as Studio 9e5f352 and passed. All 60 built Lab cells at seeds 101 and 202, the golden plans and two Tune to ramp cells give the same numbers as the old code; the Lab runs about 1.7 times faster. S-114 to S-117 are not synced yet (Studio has no change for them).
- Dec 6 (Test 55): Mr. Scott heard a buzz in the background music. Cause: the music is a drone of very low tones led by a 73 Hz triangle wave, which Chromebook speakers rattle on. Fix prompt S-114 is ready (one function pair in audio.ts; can run any time).
- Dec 6 (Test 56): S-106 and S-107 synced (Studio e34f25e). The Silver Crown (W3-L5) is playable and its list matches Claude's word for word (60 words, 25 runes, 0 flags). Three problems found, all from Claude's S-106 design: the Sound Rule card shows the wrong rule for soft c, soft g and long vowels (kind shows the silent e rule), tile taps and Slow blend play the wrong sounds (place says s for the vowel and k for the c; kind says short i), and "odd" can pass for "old" on one voice. Fix prompts S-115 (rule card and hint), S-116 (tile sounds), S-117 (one line in speech.ts, tested on scratch). Run them in that order, then S-114.
- Dec 6 (earlier): W3-L5 The Silver Crown prompts written (docs/STUDIO-PROMPTS.md). S-106 (code only) teaches soft c, soft g, three-letter blends, long vowels with no e and the other start blends; S-107 adds the 60 words, 25 runes, 199 clips and the level on the borrowed W3-L4 map (Sync now). List checked: 0 flags. Run S-106 first, then S-107.
- Dec 6 (Test 54): Claude repeated Fable's Lab speed checks. Every built Lab cell at seeds 101 and 202, the golden plans, two Tune to ramp cells and an 8-seed alarm give identical numbers with the faster code; about 1.9 times faster from the battle step changes alone, and 3 to 3.5 times on a 4-core computer with the worker pool. Prompts S-108 to S-113 written.
- Dec 6 (later): Mr. Scott played all of Mistveil Gorge on Expert with a real mic after S-103. It felt good; every misread he tried was caught; the only word the mic got wrong was the rune grong (read right, marked wrong). Claude rebuilt the mic test page from Studio 7c7dc69 (now includes Mistveil Gorge) so he can record grong and send the download.
- Dec 6 (Test 53): the new S-103 synced (Studio 7c7dc69) and passed. The code matches the prompt line for line; 58 of 60 correct start-blend readings pass in AI Studio's fresh Azure run (was 51) and all 32 dropped-letter readings miss, in plain, grace and Spanish modes; Mr. Scott's 150 saved mic readings score the same. Watch item: the fresh Azure run moved scores a few points, so the room around the 92 limit is thin (correct blank as low as 92, lank for blank as high as 89). No change until real mic tries are in.
- Dec 6 (Test 52): S-104 and S-105 synced (Studio 74bf4c4) and passed: the Forge hint now says "ll", "ff", "ss", "sk" and "st"; length is gone (Mistveil Gorge has 62 words, 0 flags). The first S-103 stopped itself, rightly: its rule would have let "lack" pass for "black". Claude wrote a new S-103 from AI Studio's 92-reading table: on Claude's copy 58 of 60 correct readings pass (was 51) and every dropped-letter reading still misses. It also closes a grace-mode gap where "lack" passes for "black" today.
- Dec 6 (Test 51): S-101 and S-102 were run and synced (Studio 280360f) and passed: Mistveil Gorge (W3-L4) is playable on the borrowed Skyreach Bridge map, and its list matches Claude's word for word. Three follow-ups written: S-103 (blank and blink fail when read right; start-blend speech fix), S-104 (Forge hint says "floss" and "sk_end"), S-105 (drop length; Azure accepts lenth). S-102 was marked on hold for the Power Plan; Mr. Scott's son is checking with Mr. Scott.
- Dec 6: W3-L4 Mistveil Gorge word-list prompts written (docs/STUDIO-PROMPTS.md): S-101 teaches the game ng, nk, tch, double letters and the end blends (code only, can run any time); S-102 adds the words, 163 clips and the level on the borrowed Skyreach Bridge map (on hold until the Power Plan allows new levels). Word list checked: 0 flags.
- Dec 6: Word plan done for W3-L4 to W8-L5 (docs/WORD-PLAN.md): locks, rune share, pool sizes, about 60 real words and 18 to 25 runes per level, Spanish swap tap sets, heart words and verb and noun banks per world. Every pool shows 0 flags in check_decodable.py --plan and word_check.py (both checkers now read Worlds 4 to 8 patterns). Leftover World 2 patterns placed in W3-L4 and W3-L5.
- Dec 6: Mr. Scott decided the fluency and comprehension checks: battle orders pay crystals plus cosmetics; the Rift Seal is the boss level's final read, grows from about 40 to 150 words, has no battle effect and a Teacher length setting; scout reports grow from 1 to 4 sentences with one question whose type rotates by world. None of them change the battle, so balance models stay as they are.
- Dec 5: Mr. Scott synced the kill tracking work (Studio 0b59a4f and dccbb86). Lint and build pass; Claude has not yet tested it against the S-90 to S-92 Done when lists. Not yet in the robot; his report screenshots will be compared with the robot's best plans (rule 7).
- Dec 5: Level Report planned and mockups approved (docs/LEVEL-REPORT.md). S-90, S-91 and S-92 are built and live (Studio 0b59a4f, dccbb86). S-93 (save report, look only) is ready. Display only, runs alongside the Power Plan.
- December 2 meeting went well. IT had a conflict and did not attend. Mr. Scott is moving forward.
- A first student playtest (December 1) was short and very encouraging.
- Guest login test (November 30): everything worked at school.
- Wave redesign done (S-46 to S-51). Lab fix S-52 passed: random plans win now averages over 200 word rolls.
- Victory finish (S-55) passed (Test 36).
- S-56, S-56b, S-57, S-58 passed (Test 37). The new map made W3-L2 harder; S-59 to S-61 passed (Test 38); Stonewatch Pass numbers are on target.
- Dec 3: S-62 and S-63 passed (Test 40). S-66 written: removes leftover "Free Placement unlocked" wording.
- Dec 3: S-64 to S-67 passed (Test 41): u_e and e_e speech, Skyreach Bridge words and clips, Free Placement wording, win badges.
- Dec 3: S-68 to S-71 passed (Test 42): cub no longer passes for cube; Skyreach Bridge map; Fire Foam Tower; Rime Hound and Spire Wyvern.
- Dec 3: S-72 and S-73 passed (Test 43).
- Dec 3 (Test 44): Rail wall tested on the robot; wrote S-74 (foam coat look), S-75 (Mega Splatter splat, Wildfire lights after 2 seconds) and S-76 (Rail trial on Skyreach Bridge Expert).
- Dec 3: the S-71 robot rule shifted older Lab numbers (Claude's wording). Fix: S-72. W3-L3 waves designed on the robot: S-73.

## Do next
000. **Any time: Mr. Scott runs S-114 (background music buzz fix) and syncs, then listens on a Chromebook with Music at 10.**
00. **Mr. Scott runs S-115, S-116, S-117, then S-114 (music buzz), and syncs once; next Claude session (Sonnet) tests them (Test 56 lists what to check).** S-106 and S-107 passed with follow-ups. S-103's real mic check is done and passed. grong passed 4 of 5 on the mic test page (Mr. Scott, Dec 6), so it stays as it is; watch item only.
0a. **Lab speed Batch A is done and passed (Test 57). Mr. Scott runs Batch B (S-111, S-112, S-113) after S-115 to S-117 and S-114, then syncs;** the next Claude session (Sonnet) checks the numbers again (tools/lab-speed/README.md). Do both before fix round 3, so its 8-seed runs are fast. Fix round 3 prompts must be written against the new sim.ts.
0. **Now (Dec 5):** Fix round 2 decided and tested on scratch (docs/balance-sweeps/2026-12-05-fix-round-2.md): Rail takes the physical resist, Flamethrower x0.8, Nova back, Photon Spire x0.8, Starfall x0.857, W8-L3 wave cut, control run and 8 seeds for the Hard alarm. Fixed W7-L1 Rail, W7-L3 Flame, W8-L3 ramp and Starfall, W8-L5 Rail; W8-L2 borderline; W7-L1 Chrono still open. **Mr. Scott runs S-100 (sync now).** S-100 synced and checked; Sonnet reviewed the full run (Dec 6, docs/balance-sweeps/2026-12-06-lab-w5-8-s100-review.md): ramp 18 of 20 green on Hard and Expert (misses are noisy tuning), rule 3 Hard fails W8-L1 Photon Cannon, W8-L4 Nova, W7-L1 Chrono, W8-L2 Photon Spire (on the line), Expert passes 20 of 20. **Next: Opus, fix round 3** (8-seed tune, second answers for the World 8 true damage towers, Chrono, then rerun Worlds 5 to 8 and World 4). Dec 6: Opus verdict: Expert and ramp are close enough; must fix W8-L1 Photon Cannon (33 gap), W8-L4 Nova (23 gap) and the 4-seed tuner; W8-L2 Spire and W7-L1 Chrono are watch items (recheck after the tuner fix). Mr. Scott chose to wait on fix round 3 until after his credit reset (Wed Dec 9). It only touches World 7 and 8 towers and the robot, so lower-level Studio work can go ahead.
1. Done: Mr. Scott played Expert after S-88 (notes in docs/BOT-FIX-PLAN.md): W3 won first try twice with 3 Rails; W2 and W1 about 3 tries.
2. Done: S-89 synced (c997ad9). Mr. Scott still won all three World 3 Expert levels first try (20/20, 20/20, 18/20), all with 3 Rails. Robot test: Piercing Rail carries every Rail-era Expert level (docs/balance-sweeps/2026-12-04-step8-rail.md). Step 8 (Rail) now comes before the rest of step 7. Waiting on Mr. Scott: when Piercing Rail unlocks.
2c. Power Plan (docs/POWER-PLAN.md, Progress section). Step 1 sheet done: https://claude.ai/artifact/4nC1j7Xto4nPVeztX3Jn6R. Economy decided (reading 60%+, kill cap 40 a wave, reading pay x1.15 a world from World 4). Step 1b map scores done: range and trail length matter a lot. Step 2 World 4 first pass: Rails still carry. Range fixes tested (docs/balance-sweeps/2026-12-05-step2-range-fixes.md): long-range towers hitting softer by their extra time in reach (fix D) works; price and a Piercing Rail lock do not. Decision A approved (Dec 5). D is on the sheet, with second answers (Overcharge Beam and Anchor Harpoon pierce armor; Grounding Nets give the Net Launcher a job) and planned towers resized (the range-fix run had cut them twice). World 4 rerun done (docs/balance-sweeps/2026-12-05-step2-w4-rerun.md): ramp reachable everywhere; Flamethrower not a must-have; Rails still the easy answer on W4-L1 and W4-L4; Mortar, Flak, Harpoon and Net nearly unused. Size check done (docs/balance-sweeps/2026-12-05-step2-size-check.md): Flak and Mortar were half strength in battle (shell splash), resized x2.1 and x1.8; Net price x0.88. World 4 rerun on 4 seeds: Mortar, Flak, Net now used; no-Rail rule passes 8 of 10 (fails only W4-L1 and W4-L4 Expert, where a so-so plan needs Rails). Rail limit 2 dropped. **Waiting on Mr. Scott: rule 3 on Expert (best plan wins without the tower = pass?).** Next Claude session (Opus): fix paper splash credit for shells, size check Worlds 5 to 8 shell towers, Harpoon job, then Worlds 5 to 8. New levels, retunes and the Rail prompt still wait. Handoff (Dec 5): S-94 to S-97 built (Studio d263322); quick check passed. Lab matched Claude's W4-L1 numbers exactly. Rule 3 on Expert decided (best plan wins without the tower = pass). First Run all Worlds 5 to 8 was lost when AI Studio paused its preview; run the Lab on the live play link in a normal Chrome tab. Next: Mr. Scott runs the Lab Size Check (all maps, planned towers on) and the Power Plan tab (W4-L1 Expert first, then Run all Worlds 5 to 8), and pastes Copy results into a Sonnet chat. Sonnet first checks W4-L1 Expert against Claude's numbers (about 100/87 all towers, 60/50 without Rails).
2b. (old) Mr. Scott runs S-89 (World 3 Expert harder: Stonewatch Pass 0.31, Skyreach Bridge 0.38) and syncs. Then plays Stonewatch Pass and Skyreach Bridge Expert (tries to a first win, Anchor left) and Dawnbreak Terrace Expert once (Anchor left).
3. Next Claude session (Sonnet): test S-89, golden check. Then rest of step 7 (Opus): re-pick any-plan targets, retune Easy, Normal, Hard; Dawnbreak Terrace Expert from his Anchor.
4. The Expert hero power item is on hold (Mr. Scott, Dec 2).
4b. Level Report (docs/LEVEL-REPORT.md): Mr. Scott runs S-91, then S-92 (S-90 already run), syncs; next Claude session (Sonnet) tests S-90 to S-92. S-93 (save report, no code changes) any time.
5. Mr. Scott emails IT (if not sent yet): the four addresses in `CHECKLIST.md`, a student login, a student Chromebook.

## World 3
- Plan approved (Dec 2), with a Flamethrower for the World 3 boss level.
- S-72 and S-73 passed (Test 43). Skyreach Bridge has its own waves and balance. Mr. Scott still to play it once on Normal.
- Small cosmetic items: Loadout covers the Fire Foam Tower card at 1093 wide with Spanish on; the placement hint text is now hidden below 1536 wide.
- Dec 3 playtest: foam look disappointing; Rail piercing too strong on Expert (notes at the top of STUDIO-TESTS.md). Son plays tonight.
- Dec 3: Mr. Scott is asking his son to run Claude Fable on an outside review of the battle simulator (directions in docs/FABLE-REVIEW.md; results come back as docs/FABLE-RECOMMENDATIONS.md). No more balancing until Claude reads it.
- Dec 3: Fire Foam look read as a hat; Mr. Scott chose to retheme it as the Rift Crystal Launcher (S-78, same numbers). S-74 and S-75 cancelled. S-77 written (playtest row: 1st try, 2nd try, 2 misses).
- Dec 3: Fable review is in (docs/FABLE-RECOMMENDATIONS.md) and Claude checked it (docs/FABLE-CHECK.md). Top two findings confirmed on the Lab. Claude recommends dropping S-76 and limiting Rail Turrets to 3 on the field instead. Waiting on Mr. Scott's decisions (listed in FABLE-CHECK.md) before any new prompt.
- Dec 3: robot fix plan written (docs/BOT-FIX-PLAN.md, with docs/TEST-PLANS.md). Order: Rail limit, Lab reporting, test plans, remove Rail openings, robot habits, health spread, then one retune of every level.
- Dec 4: Mr. Scott chose the Rail limit. S-76 cancelled; S-79 written (Rail Turrets limited to 3 on the field, step 1 of the robot fix plan). Last prompt run and synced: S-73 (Studio 7204e09).
- Dec 4: S-77, S-78 and S-79 passed (Test 45). Mr. Scott and his son play Skyreach Bridge Expert next. Then robot fix plan step 2 (Lab reports). Level retune waits for step 7.
- Dec 4 (later): Mr. Scott won Skyreach Bridge Expert first try with 17 of 20 Anchor after the Rail limit; still easy (retune at step 7). His "Won't launch wave" label fix works in AI Studio and syncs with the next batch. Step 2 written: S-80 then S-81 (Lab only). Golden plans saved for b046104.
- Later: W3-L4 Mistveil Gorge (Opus). Its camo creatures cannot be seen by Rails without a Sentinel Lens, a natural check on Rail walls.

- Dec 4: S-80 and S-81 passed (Test 46, Studio cb9f99c); golden plans unchanged. Step 3 written: S-82 and S-83 (Lab only).
- Dec 4: S-82 and S-83 passed (Test 47, Studio 3098c5c); golden plans 104 same, 0 moved. Step 3 done. Skyreach Bridge alarms: Rail Turret required on Hard; Spike Pit and Rift Crystal Launcher unused.
- Dec 4 (late): step 5 tested on scratch and written as S-85 (counters from the damage numbers), S-86 (kill zone first, reserve towers for leftovers) and S-87 (search tries specialties, targeting and the test plans; Best without Rail line). Seeds agree better (2.0 points apart on average, was 3.1), unspent crystals halved, best plans a bit stronger. Random plans win moves -22 to +29 points per cell; expected, fixed at step 7. Dropped: finish one tower first, slows ahead, 100 spots.
- Dec 4 (night): S-85, S-86 and S-87 passed (Test 49, Studio f257463, robot v2.7). All 104 Lab cells on seeds 101 and 202 match the step 5 scratch run exactly; golden plans 104 same, 0 moved. Step 5 done. Best without Rail line works; no plan without a Rail wins any Expert level except W2-L2 (evidence for step 8).
- Dec 4: step 4 tested on scratch and written as S-84. Random plans win drops 10 to 37 points on Rail levels (Skyreach Bridge Expert 24% to 2%); the Lab will show most Rail levels as too hard. Expected; no level changes until step 7, and the any-plan targets get re-picked first.
- Dec 4 (night, last): S-88 passed (Test 50, Studio 9fe0712, robot v2.8). All 104 Lab cells match the scratch run; golden plans moved exactly the 21 predicted lines; new golden set saved. Step 6 done.
- Dec 4 (night, later): step 6 tested on scratch and written as S-88 (creature health varies 8% either way; bosses and split children excluded; robot v2.8). Lab random plans win moves 0.8 points on average; 21 of 104 golden plans move a little. It softens one-hit kill lines (37 to 20 Anchor points in the worst 1% step on a 3-Rail Skyreach Bridge plan). No level changes until step 7.
- Mr. Scott playtest, Dec 4 night (before S-88): every Expert level in Worlds 1 and 2 felt good. World 3 Expert: still won every level on the first play, but needed three Rail Turrets (the field limit) each time. Used at step 7 (W1 and W2 Expert stay, W3 Expert gets harder) and step 8 (Rail question).

- Dec 4 (step 7, first part): World 3 Expert tuned on the robot's best plan (fresh rolls) plus Mr. Scott's feel; S-89 written (two numbers). Dawnbreak Terrace Expert stays 0.40 (robot already wins only 86% there). Random plans win reads 0 to 4% on all World 3 Expert cells and cannot grade them. Rail question (step 8) waits until after the S-89 playtest. Data: docs/balance-sweeps/2026-12-04-step7-w3-expert.md.

## Coming up
- Word-list prompts level by level from docs/WORD-PLAN.md (Sonnet). W3-L4 (S-101, S-102) and W3-L5 (S-106, S-107, tested) are built; the World 3 boss level is next. Lesson from Test 56: a prompt that adds a pattern must also say what the Sound Rule card and tile taps do for it, and Claude tests them in the browser, and battle orders wait for the Lab rule. The Lab needs a rule that counts battle orders, Seals and scout reports as word reads before W3-L5 is balanced.
- Expert hero power work (on hold).
- Multiple rift openings (more than one creature entrance) are fine, saved for World 4 (Mr. Scott, Dec 2). Worlds 1 to 3, including the new W3-L2 map, keep one rift opening.
- World 3 Levels 3 to 5 (plan in `docs/WORLD3-PLAN.md`), then Worlds 4 to 8.

## Separate project
- The district asked for an ELL compliance tracker. It does not belong in this repo.

## Where things are
- Level Report plan: `docs/LEVEL-REPORT.md`
| Need | File |
|---|---|
| Rules | `CLAUDE.md` |
| Open tasks | `CHECKLIST.md` |
| Open prompts | `docs/STUDIO-PROMPTS.md` |
| Recent tests | `docs/STUDIO-TESTS.md` |
| Recent sessions | `docs/SESSION-LOG.md` |
| Balance targets and recent runs | `docs/BALANCE-RESULTS.md` |
| World 3 plan (Levels 2 to 5) | `docs/WORLD3-PLAN.md` |
| Anything older | `docs/archive/` |
