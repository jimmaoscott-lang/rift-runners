# Session Log

Newest entry at the top. Each session adds one entry.

---

## December 6, 2026: Day summary for the next session

Mr. Scott ran every session today (Mr. Scott's son also ran some under the same plan; see earlier entries).

**Done today**
- Word and level work: W3-L4 Mistveil Gorge (S-101 to S-105) and W3-L5 The Silver Crown (S-106, S-107) are built and playable on borrowed maps. Word plan for W3-L4 to W8-L5 written (docs/WORD-PLAN.md).
- Speech: S-103 start-blend fix passed and Mr. Scott's real mic check of Mistveil Gorge on Expert felt good (grong passed 4 of 5; watch only). S-117 (long vowels checked as long vowels) passed (Test 59).
- Test 56 found three mistakes in Claude's S-106 design. Fixed by S-115 (Sound Rule cards and miss hints) and S-116 (tile and Slow blend sounds), both passed (Test 58), plus S-117.
- Lab speed Batch A (S-108 to S-110) passed (Test 57): same numbers, about 1.7 times faster.
- Music: S-114 made the hum worse. Mr. Scott put the fix (S-118, music off) on hold. The hum stays; Ambient Music 0 in Settings silences it. Real music is on AI Studio's backlog.
- Decisions: fluency and comprehension checks (battle orders, Rift Seal, scout reports) decided earlier; fix round 3 waits until after Mr. Scott's credit reset on Wed Dec 9.
- IT: proposal written (docs/IT-PROPOSAL.md); email to IT about the four addresses may still need sending.

**Where the Studio is:** 1ebcb62 on GitHub. S-111 was run in AI Studio but NOT synced; Mr. Scott hit his daily AI Studio limit before S-112 and S-113.

**Still to do, in order**
1. Mr. Scott (when his limit resets): in AI Studio, check S-111 finished (lint and build), then run S-112 and S-113, then sync once. If S-111 shows as undone, say "Run S-111".
2. Next Claude session (Sonnet): pull the Studio, test S-111 to S-113 (same Lab numbers as Test 57, then Chrome with workers, keep awake, save warning). Save a new golden plan set before the next retune.
3. After Wed Dec 9: Opus, fix round 3 (8-seed tune, W8-L1 Photon Cannon, W8-L4 Nova, second answers for World 8 true damage towers, Chrono), written against the new sim.ts.
4. Word-list prompts for the next levels from docs/WORD-PLAN.md (Sonnet). The Lab rule that counts battle orders, Seals and scout reports as reads is needed before W3-L5 is balanced. W3-L4 and W3-L5 still borrow maps, waves and creatures; their own maps, Flak Cannon, Storm Hawk and Ice Gargoyle come later.
5. Mr. Scott: hand checks listed in Test 56 (play W3-L5, listen to Slow blend, mic "odd" for "old"); email IT if not sent; Chromebook check.
6. Waiting: S-118 (music) on hold; Expert hero power item on hold; Level Report S-93 any time; before release remove Builder Mode and dials.
7. Watch items: scrape clip 1 dB over the tail limit on Claude's computer; prace and thace runes (thace is tap only); the 92 start-blend limit has thin room.

---

## December 6, 2026 (Sonnet): Test 59, S-117 tested; music on hold

- Mr. Scott ran this session. Pulled the Studio (1ebcb62): S-117 passes (scratch table, 150 saved readings, 92 start-blend readings, AI Studio's 56 of 56 and 28 of 28). Mr. Scott put S-118 (music off) on hold; added to CHECKLIST and marked the prompt on hold. Lab speed Batch B (S-111 to S-113) is next.

---

## December 6, 2026 (Sonnet): Test 58, S-115 and S-116 tested; S-118 written

- Mr. Scott ran this session.
- Pulled the Studio (0a93ae9). S-115 and S-116 pass in Chrome: rule cards and clip keys match the prompts for all 13 words. S-117 was not in the build. S-114 made the music hum worse, so wrote S-118 (drone off, Music slider hidden). Archived S-114, S-115, S-116.
- Another session already tested S-108 to S-110 (Test 57, on main), so Claude stopped its own Lab run and did not repeat it.
- Not done: no audio heard; old-versus-new key comparison only for W3-L1, L2 and sample L4 words.

---

## December 6, 2026 (Sonnet): Test 57, Lab speed Batch A (S-108 to S-110) tested

- Mr. Scott ran this session.
- Pulled the Studio read only (9e5f352, the only new commit; S-114 to S-117 are not in it). Lint and build pass.
- Checked sim.ts against the prompts and the scratch patch, then ran old and new code side by side with `tools/lab-speed/lab_cells.mts` (all 60 cells, seeds 101 and 202), `golden_plans.ts check` and `pp_cell.mts` (W4-L1 Expert and W8-L1 Hard Tune to ramp, 4 seeds). Every output identical. Lab about 1.7 times faster, Tune to ramp about 1.5 times, with 4 jobs sharing 4 cores.
- Two golden plans differ from the saved 9fe0712 file (W3-L2 and W3-L3 Expert); same on old and new code, so from S-89. A new golden set should be saved before the next retune.
- Marked S-108 to S-110 tested. Wrote Test 57.
- Not done: no Lab or Power Plan tab run in the browser; S-111 to S-117 not tested (not built yet).

---

## December 6, 2026 (Sonnet): Test 56, S-106 and S-107 tested; S-115 to S-117 written

- Mr. Scott ran this session.
- Pulled the Studio read only (e34f25e), lint and build pass. Built it and played W3-L5 in Chrome at 1366 x 768 and 1093 x 614. Compared the built level with Claude's list (new `tools/studio-tests/s107_compare.py`): 0 problems; word_check.py 0 flags. Replayed the 150 saved mic readings and the 92 start-blend readings through the old and new speech.ts: all the same.
- Found three problems, all from Claude's S-106 design (it assumed vowelSound would drive the rule card and tile sounds for new patterns; the code only does that for silent e patterns): wrong Sound Rule card and hint text for soft c, soft g and long vowels; wrong tile and Slow blend sounds; and the long vowel speech check trusting Azure's vowel ("odd" passes for "old" on one voice).
- Wrote S-115 (rule card and hint), S-116 (tile sounds, with the exact clip keys expected), S-117 (one line in speech.ts; tested on a scratch copy with `tools/studio-tests/s117_long_closed.mts`). Archived S-106 and S-107.
- Not done: no audio heard, no real mic, no Spanish tips or Voice Check modals checked in the browser, no full play-through, golden plans not rerun (no balance code changed).
- Note for next time: a prompt that adds a pattern must say what the rule card and tile taps do for it, and the test must open a rule card in the browser.

---

## December 6, 2026 (Opus): Background music buzz; S-114 written

- Mr. Scott ran this session.
- Mr. Scott reported a buzz in the background music that fades when the Music slider goes down.
- Read the Studio music code (11e7dcc): the music is a drone of very low tones, led by a 73 Hz triangle wave, with small detunes. Logged as Test 55.
- Wrote S-114: sine waves only, one octave higher, no detune, a rumble filter, fade-outs between moods, ceiling 0.085 to 0.06. One function pair in `src/lib/audio.ts`.
- Not done: no headless listen test (headless Chrome cannot hear audio); no Studio code changed.

---

## December 6, 2026 (Opus): Fable Lab speed review checked; S-108 to S-113 written

- Mr. Scott ran this session. (A duplicate session was started with the same prompt; Mr. Scott stopped that one.)
- Merged Fable's pull request 1 (`docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md`, `tools/lab-speed/`) into main.
- Repeated its same-numbers checks on Studio 7c7dc69 (Test 54): all 56 Lab cells at seeds 101 and 202, golden plans, Tune to ramp on W4-L1 Expert and W8-L1 Hard, and an 8-seed W8-L1 Hard alarm are identical with the faster code, in Node and in Chrome with real workers. 1.9 times faster over all cells from the battle step changes.
- Wrote S-108 to S-110 (Batch A, sim.ts) and S-111 to S-113 (Batch B, Power Plan worker pool, keep awake, save warning). Left out speedup F, the break-even early stop, exact-repeat lookup and splitting one robot search (Claude's call).
- Not done: no Studio code changed; no real Chromebook timing; the main Lab tab's own worker pool is not written.

---

## December 6, 2026 (Sonnet): W3-L5 The Silver Crown word-list prompts (S-106, S-107)

- Mr. Scott ran this session.
- Read CLAUDE.md, STATUS.md and WORD-PLAN.md, pulled the Studio read only (7c7dc69) and dumped its word data.
- Wrote two prompts in `docs/STUDIO-PROMPTS.md`, in the same split as W3-L4. S-106 (code only) teaches the game soft c, soft g, three-letter blends, long vowels with no silent e and the other start blends: rule cards, speech checks, lock colors, voice checks, Spanish tips. S-107 adds the 60 real words, 25 runes, 199 clips, 22 new sounds and the level on the borrowed W3-L4 map. S-107 says "Sync now".
- Chose every tap choice (near miss first: hard sound for a soft one, the word without its first blend letter, short vowel for a long one). Built `tools/studio-tests/w3l5_list.py`. `word_check.py` on the Studio dump plus the list: 0 flags (2787 words, choices included). `prick` was dropped as a choice because the classroom-safe check blocks it; `prim` replaced it.
- Added the IPA for all new clips and sounds to `docs/word-ipa.json` (soft c and dge runes set by hand).
- Left out on purpose: the Spanish swap tap sets in WORD-PLAN.md (the Studio has no place for them yet), the qu blend (no word uses it), battle orders (wait for the Lab rule).
- Not run: nothing was built or played; the prompts are untested until Mr. Scott runs them.

---

## December 6, 2026 (Fable): IT proposal, dashboard plan, school sign-in option

- Mr. Scott ran this session.
- Planned the teacher and admin dashboards from DESIGN.md sections 11 and 12 (the admin view is new; no doc had one).
- Wrote the IT proposal as a Claude doc: https://claude.ai/artifact/FAqd9Pu8RVHYaUwEzhrT2H. Three stages (tap mode, read aloud, reports), FERPA and COPPA sections, open questions for IT.
- Mr. Scott's decisions: offer school Google sign-in to IT as a Stage 3 option; the developer retains all rights to the program.
- Read the Sonnet session's code check and corrected the proposal to match: fonts are Cinzel and JetBrains Mono; speak buttons are offered today; the speech worker is contacted on every load; the teacher lock's starting code is public.
- Filled in `docs/IT-PROPOSAL.md` (proposal summary, dashboard plan, sign-in option, what is owed before Stage 1).
- Not done: no Studio prompts written; no law or vendor terms looked up; nothing tested in a browser.

---

## December 6, 2026 (Sonnet): Studio check against the IT proposal

- Mr. Scott ran this session.
- Pulled the Studio read only (7c7dc69) and read the code. Findings are in `docs/IT-PROPOSAL.md`: mic is off until a speak tap; four addresses on the live site; Copy Teacher Note is present on the results screen and in Settings.
- Open: Chrome's backup speech engine may need a Google address not on the IT list. The text of the proposal, dashboard plan and school sign-in option was not available, so those sections are empty placeholders.
- No Studio files changed. Not played in a browser this session.

---

## December 6, 2026 (Fable): Test 53, S-103 tested

- Mr. Scott ran this session.
- Studio pulled read only (7c7dc69). Lint, build and check:audio pass (878 clips, 0 problem clips).
- S-103 passed: the speech.ts diff matches the prompt line for line; BUILD.md line and session log table are in.
- Both of AI Studio's 92-reading tables (before the fix, and its fresh Azure run after) through the built code: 90 of 92 right, 0 dropped-letter passes, in plain, grace and Spanish modes. s103b_trial.mts 0 problems. Mr. Scott's 150 saved mic readings identical in all three modes. Browser check at both sizes clean.
- Finding: the fresh Azure run moved the same test voices by a few points. Correct blank now ranges 92 to 97 and the highest dropped-letter reading is 89, against a limit of 92. Claude's call (speech checking): leave the limits as they are until real mic tries are in; 91 is the fallback if real students miss on blank.
- S-103 moved to the prompt archive. s103_table.py now takes the log and output paths.
- No new prompts this session. Next: Mr. Scott's real mic check; a Sonnet chat writes the W3-L5 word-list prompt.
- Later the same session: Mr. Scott played all of Mistveil Gorge on Expert with a real mic. It felt good, every misread he tried was caught, and the only problem was the rune grong, marked wrong when read right. AI Studio's test voices passed grong 4 of 4, so the cause needs his real Azure numbers. Rebuilt mic-test.html from Studio 7c7dc69 (15 level choices, Mistveil Gorge included; loads clean).
- Mr. Scott then read grong on the rebuilt mic test page: 4 of 5 passed. Claude's call: no change; watch item.
- Not tested: speech worker.

## December 6, 2026 (Opus): Test 52, S-104 and S-105 tested; new S-103 written

- Mr. Scott ran this session.
- Studio pulled read only (74bf4c4). Lint, build and check:audio pass (878 clips, 0 problem clips).
- S-104 passed: the Forge try-again hint shows ll, ff, ss, sk, st, tch and ng at both sizes; Skyreach Bridge still shows u_e. S-105 passed: length gone, W3-L4 62 real words (12 ng), matches w3l4_list.py, word_check.py 0 flags.
- Read AI Studio's 92-reading start-blend table (first S-103, stopped at step 2). The first rule would have let lack pass for black in three voices and would not have fixed blink, frog or freng.
- Claude's call (speech checking): first letter heard as the l or r needs 92 (was 99) in every mode, which also closes a grace-mode gap where lack passes for black; first letter heard as another sound needs 75 when the l or r is clean (95 or more), with real letter swaps kept at 95; a reading where Azure heard the word without its first letter misses. On a compiled scratch copy: 58 of 60 correct readings pass (was 51), 0 of 32 dropped-letter readings pass, plain, grace and Spanish; Mr. Scott's 150 saved mic readings identical. Written as the new S-103; the first version moved to the archive with S-101, S-102, S-104 and S-105.
- New scripts: s103_table.py, s103_table.mts, s103b_trial.mts, s104_hint.py.
- Not tested: clip sound, real mic, speech worker.

## December 6, 2026 (Opus): Test 51, S-101 and S-102 tested; S-103 to S-105 written

- Mr. Scott's son ran this session and set new session rules: pull first, tell him the next step and wait for his OK, small commits starting with the prompt number, never force push, stop on a conflict. Also set up the personal cloud environment "rift-runners" (setup script installs the test tools and a read-only Studio clone).
- Studio pulled read only (280360f). S-101 and S-102 had both been run and synced, though S-102 was marked on hold for the Power Plan. Mr. Scott's son is checking with Mr. Scott.
- Tested both (Test 51): lint, build, check:audio pass; mic fixtures identical; 32 made-up speech cases right; W3-L4 matches w3l4_list.py word for word; golden plans unchanged by these prompts; browser tiles, Slow blend and rule cards right at both sizes.
- Problems found: blank and blink fail when read right (start-blend lead check, from AI Studio's benchmark); lenth passes for length in Azure; the Forge hint shows "floss", "sk_end" and "st_end".
- Claude's calls (reading instruction): drop length from W3-L4 (many students say "lenth"; Azure accepts it) and remove it from w3l4_list.py and the word plan (all checkers 0 flags). Keep the Spanish-mode ch and sh overlap for tch words, as in World 2. Keep theng, tenk and jonk as tap-only runes.
- Wrote S-103 (measure, then fix the start-blend check), S-104 (hint names) and S-105 (drop length). One sync after S-105.
- New scripts: s101_speech.mts, s102_compare.py, s102_soundkeys.py, s103_trial.mts.
- Not tested: clip sound quality, real mic, speech worker.

## December 6, 2026 (Sonnet): W3-L4 Mistveil Gorge word-list prompts (S-101, S-102)

- Read CLAUDE.md, STATUS and WORD-PLAN; read the Studio code (Studio 37949df) for pattern rules, speech checking, tile sounds and the W3-L3 level as the model. Studio repo only read.
- Wrote two prompts in docs/STUDIO-PROMPTS.md. S-101 (code only): rule cards, speech checks, lock colors, voice check profiles and Spanish tips for ng, nk, tch, double letters (ff, ll, ss) and the end blends lp, ft, xt, sk_end, st_end. S-102 (words, clips, level): the W3-L4 list, 163 new clips plus 6 new sounds and 4 rule clips, the level on the borrowed Skyreach Bridge map. S-102 is on hold until the Power Plan lets new levels start.
- Claude's calls (reading instruction): the 18 swap sets are all kept in the tap choices; pitch carries sh/ch and ditch carries short i/e, since a word has only two choices. length splits into l, e, ng, th tiles (was l, e, ngth) so the Slow blend plays two known sounds. The review words keep their blend as one tile (help h, e, lp). mist uses the key st_end, since st already means the start blend. A doubled ending sets vowelSound to ff, ll or ss, which reuses the S-64 route to the rule card and tile and needs no new clips.
- Tools: tools/studio-tests/w3l4_list.py builds the level into the planned-level dump and runs word_check.py on it, with every word's choices checked too. Result: 0 flags over 2702 words in 41 levels. It also wrote the IPA for the 169 new clips into docs/word-ipa.json (one line each, existing lines untouched).
- Next: Mr. Scott can run S-101 now (nothing visible changes). S-102 waits for the Power Plan. Then a Sonnet chat tests both.

---

## December 6, 2026 (Sonnet): review of the Worlds 5 to 8 Lab run after S-100

- S-100 checked in the Studio code (Studio 37949df): all fixes present, 20 of 20 starting health numbers match. Golden plans not checked (needs the Lab).
- Graded the overnight run with the control rule. Review: docs/balance-sweeps/2026-12-06-lab-w5-8-s100-review.md; raw results in docs/balance-sweeps/r2-raw/lab-w5-8-s100-results.txt.
- Ramp: 18 of 20 green on Hard and on Expert. The four misses (W8-L5 Hard and Expert, W6-L2 Expert, W6-L5 Hard) are too easy, from noisy 4-seed tuning. W8-L5 Hard rule 3 numbers were taken at the wrong health, so that level is untested.
- Rule 3 Hard fails: W8-L1 Photon Cannon (33), W8-L4 Nova (23), W7-L1 Chrono (17), W8-L2 Photon Spire (15, on the line). Expert passes all 20 under the decided rule.
- Next: Opus, fix round 3 (8-seed tune, second answers for the World 8 true damage towers, Chrono on W7-L1), then rerun Worlds 5 to 8 and World 4.
- Studio repo only read.

---

## December 6, 2026 (Opus): word plan for W3-L4 to W8-L5

- Read CLAUDE.md, DESIGN 5, 5.3, 7 and 8, STATUS, CHECKLIST, Studio level1.ts, plannedLevels.ts and BUILD.md decisions. Studio repo only read (Studio 37949df).
- Wrote docs/WORD-PLAN.md and docs/word-plan.json for 28 levels (W3-L4, W3-L5, the W3 boss, Worlds 4 to 8). Worlds 4 to 8 have 4 levels plus a boss in the Power Plan, so the World 4 and 7 rows were packed into 4 levels.
- New tools: tools/phonics.py (shared analyzer: vowel teams, r-control, syllables, word parts, CMU sound check), tools/word_plan/ (levels, pools, builder, candidate finder). check_decodable.py has a --plan mode; word_check.py reads planned levels and checks swap sets, with a new cot/caught tap rule. 42 crude-word fingerprints added to the blocked list for longer words.
- Checks: plan 0 flags in both checkers (2444 and 2702 words); built Studio lists still 0 flags; old build check passes.
- Mr. Scott decided battle order rewards, Rift Seal length, timing, scoring and Teacher setting, and scout report length and question type. Recorded in DESIGN.md, CHECKLIST.md and AI-STUDIO.md.
- Next: Sonnet writes the W3-L4 word-list prompt from the plan when the Power Plan allows new levels; the Lab rule for orders, Seals and scout reports comes first for W3-L5.

---

## December 5, 2026 (Opus): Power Plan fix round 2

- Scratch copy of Studio 989a9fa; Studio repo only read. Tools: tools/power-plan/pp_cell.ts, pp_run.sh, pp_show.py, r2_patch.py.
- Found the Hard alarm partly noise (removing Archer moves the 75th plan as much as removing Rail); added a control run and 8 seeds to the grading.
- Root causes: Rail ignored type resists (Vault Guardian), Flamethrower too strong, Nova cut too deep, true damage carries World 8.
- Fixes tested: W7-L1 Rail, W7-L3 Flame, W8-L3 ramp, W8-L5 Rail pass; W8-L2 borderline; W7-L1 Chrono open. Report: docs/balance-sweeps/2026-12-05-fix-round-2.md. Wrote S-100.

## December 5, 2026 (Sonnet): Worlds 5 to 8 rerun by Claude

- Mr. Scott asked Claude to run the Lab. Ran all 160 Power Plan steps on a copy of Studio 989a9fa.
- Big gains on ramp and unwinnable levels; Hard rule 3 still fails on many cells. Report: docs/balance-sweeps/2026-12-05-lab-w5-8-rerun.md.
- Next: Opus, second fix round.

## December 5, 2026 (Sonnet): S-98 and S-99 check

- S-98 and S-99 synced (Studio 989a9fa); numbers and code match the prompts; type check passes.
- Deep Lurker Size Check (13 maps) passes; table added to docs/balance-sweeps/2026-12-05-lab-w5-8.md.
- Next: Power Plan early checks, then Run all Worlds 5 to 8.

## Session (Power Plan, Worlds 5 to 8 Lab review, December 5, 2026, Sonnet)

- Parsed Mr. Scott's Lab run by script. Ramp 26 pass, 6 near, 8 fail; rule 3 Hard 11/20, Expert 17/20. W4-L1 Expert check matches Claude's numbers.
- Scratch copy of Studio d263322: size check with Fix D and Power Plan rules (the shipped Size Check tab leaves them off); short wave tests for W7-L4, W8-L1, W8-L2. Studio repo only read.
- Report: docs/balance-sweeps/2026-12-05-lab-w5-8.md. Wrote S-98 (resize, waves, starting health) and S-99 (Size Check rules, 6 Tune tries). Updated POWER-PLAN, STATUS, CHECKLIST.

---

## Session (Power Plan step 2, size check of planned towers, December 5, 2026, Opus)

- One-tower size check in the scratch sim (size.ts, net.ts): Flak and Mortar did about half the damage per crystal of built towers in their role (slow shells land less splash than the paper model credits). Resized Flak x2.1, Mortar x1.8; Net Launcher price x0.88 (help per crystal matches Frost). Harpoon, Laser, Flamethrower, Fog already level.
- Rail limit 2, Barnacle Brute 0.4 and Harpoon pierce from Level 1 tested; none helps (0.4 crosses the robot's heavy-armor line, so not trustworthy). All dropped.
- World 4 Hard and Expert rerun on 4 seeds: ramp reachable; Mortar 16, Flak 9, Net 5 of 40 best plans (were 0, 0, 1); no-Rail rule 8 of 10 (fails W4-L1 and W4-L4 Expert, best plan still wins there). Harpoon unused. Data: docs/balance-sweeps/2026-12-05-step2-size-check.md. Sheet tools and docs/power-plan.xlsx updated (Sheets artifact not reimported yet).
- Mr. Scott synced the kill tracking work (Studio dccbb86); lint and build pass, not yet tested against S-90 to S-92. Studio repo only read.
- Waiting on Mr. Scott: rule 3 on Expert. Next (Opus): paper splash fix, Worlds 5 to 8 shell size check, Harpoon job, then Worlds 5 to 8.

---

## Session (Level Report plan, December 5, 2026, Opus)

- Researched how tower defense games show kill counts (Bloons damage count on the tower panel, Dungeon Defenders and The Tower end screens).
- Mr. Scott decided an end-of-level report (win or loss, before the cutscene) with kills per weapon, "Got past" creatures, Hide/Show setting and side panel totals. Mockups approved on the Design canvas. Spec: docs/LEVEL-REPORT.md.
- Wrote S-90 to S-93. Mr. Scott ran S-90. S-93 asks AI Studio how progress is saved (Chromebook sign-out risk).

---

## Session (Power Plan step 2, World 4 rerun, December 5, 2026, Opus)

- Modeled Overcharge Beam armor pierce and Grounding Nets in the scratch sim (second_answers_patch.py; probe: 95 groundings in one battle). Taught the robot to pick them (robot_knows_patch.py, rule 7). Flamethrower added to the alarm.
- Retuned all 20 World 4 cells to the ramp, then the alarm on Hard and Expert (rerun.py, realarm.py). Data: docs/balance-sweeps/2026-12-05-step2-w4-rerun.md.
- Ramp reachable everywhere. Flamethrower popular, not required. Robot's best plan wins every cell without Rails, but the average plan fails without them on W4-L1 and W4-L4. Fog must-have on W4-L4 Expert. Mortar, Flak, Harpoon, Net nearly unused.
- Side tests: lighter crab or gargoyle armor does not free W4-L1 from Rails; Barnacle Brute armor 0.4 frees W4-L4 from Fog.
- Next (Opus): size check of planned towers, Rail limit 2 test, World 4 rerun on 4 seeds, then Worlds 5 to 8. Nothing for Mr. Scott. Studio repo only read.

---

## Session (Power Plan step 2, fix D applied to the sheet, December 5, 2026, Opus)

- Mr. Scott approved decision A (fix D). Applied it to the power sheet: built long-range towers take their D numbers (Rail Turret 29 and 35, Piercing Rail 40, Shatter Coil 58, Sharpshooter 21, Inferno Mortar 36.5, Overcharge Beam 22.7). Carry over 1.35 now only on W1-L2, W1-L3 and W7-L5.
- Found the range-fix robot run applied D twice to planned towers (already sized with time in reach). fix.ts now skips planned stand-ins. Planned yardstick 17 to 15.5 (best built towers dropped 9% under D). New tools/power-plan/tune.py writes scale.json.
- Second answers (Claude's call): Overcharge Beam and Anchor Harpoon pierce armor; Net Launcher specialty A becomes Grounding Nets (netted fliers pulled down 2.5 s every 5). Iron Warden and Barnacle Brute no longer thin on counters.
- Sheet updated in place (same link, new tabs imported, old tabs replaced); copy in docs/power-plan.xlsx. Decision added to AI-STUDIO.md (not built yet).
- Next (Opus): World 4 robot rerun, modeling Overcharge pierce and Grounding Nets first; Flamethrower into the leave-one-out alarm.

---

## Session (Power Plan step 2, range fixes, December 5, 2026, Opus)

- Tested three range fixes on the robot (scratch copy of Studio c997ad9, World 4 stand-in plus World 2 to 3 Expert), each retuned to the ramp before the must-have alarm. Tools: tools/power-plan/fix.ts, fixrun.py, fixrun2.py.
- Damage matched to time in reach (fix D) clears rule 3 on 9 of 10 World 4 cells and 4 of 5 World 2 to 3 Expert levels; Poison Fog no longer a must-have. Price made it worse (6 of 10 still need Rails); Piercing Rail lock alone left 4. Half-strength D left 6 of 10.
- Cost of D: World 2 and 3 Expert health about 40 to 55% lower at the step 5 retune. Leftovers W2-L5 and W4-L1 need a second armor plus flier answer. Data: docs/balance-sweeps/2026-12-05-step2-range-fixes.md.
- Waiting on Mr. Scott: decision A.

## Session (Gemini balance report check, December 5, 2026, Opus)

- Mr. Scott shared a Gemini report on tower defense wave balancing. Claude checked it against POWER-PLAN.md and the Studio code. Most of it was already covered.
- Four gaps added to POWER-PLAN.md and CHECKLIST.md (approved by Mr. Scott): breather waves (Step 3 decision), closest-call number per wave and wave labels (Step 2 robot work), and gentler first waves at World 4's second rift opening (Step 6).
- No code or level numbers changed.

## Session (Power Plan steps 1, 1b, start of 2, December 4-5, 2026, Opus)

- Built the power sheet (Sheets artifact, copy docs/power-plan.xlsx): 41 levels with towers, rewards, creatures, problem and counter, income, pressure, target health, suggested balance, ramp; Defenders, Creatures, Maps, W4 robot test and Targets and notes tabs. Tools in tools/power-plan/.
- Found: Piercing Rail carries W2-L2 to W3-L3 on paper too; reading fell to 37% of income on Expert (20% on Easy). Mr. Scott decided the economy mid-session: reading 60%+, kill cap per wave, reading pay by world. Claude set 40 a wave and x1.15 a world from World 4.
- Step 1b (added by another session mid-way): every trail takes the same time to walk (pathUnitFactor 0.055), so long trails cut time in reach; switchbacks add it. Map scores 0.74 to 1.21. Range is unpriced: long-range towers get about 1.35x the time in reach.
- Step 2 World 4 on stand-in maps, all four difficulties, plus the must-have alarm: ramp reachable; Rails carry 3 levels, Poison Fog must-have on W4-L4, Net Launcher unused. Data: docs/balance-sweeps/2026-12-05-power-plan-w4.md. AI-STUDIO.md decisions list has the economy (marked not built yet).
- Next: Opus tests range fixes and brings decision A.

## Session (Power Plan approved, December 4, 2026, Opus)

- Mr. Scott asked how to stop level-by-level retuning. Plan approved: plan the whole 8-world power curve in a sheet, robot-test it on a scratch copy, lock it, retune Worlds 1 to 3 once, then build from it. Written as docs/POWER-PLAN.md; CHECKLIST and STATUS updated.

## Session (S-89 check and Rail first look, December 4, 2026, Opus)

- S-89 synced as c997ad9; diff is only the two numbers, BUILD.md and the log. Golden check not run (no other change).
- Mr. Scott: all three World 3 Expert levels first try with 3 Rails (20/20, 20/20, 18/20).
- Tested Rail options on a scratch copy (limit 2, no fliers, Piercing Rail locked, pierce 2). Piercing Rail carries the Rail-era Expert tuning. Step 8 now before the rest of step 7. Waiting on his unlock choice.

## Session (robot fix plan step 7, World 3 Expert, December 4, 2026, Opus)

- Studio 9fe0712 read only (no new sync since Test 50). Ran the robot on all three World 3 Expert cells over 8 Lab seeds at several health numbers (w3x.ts, sweep.sh added). Data: docs/balance-sweeps/2026-12-04-step7-w3-expert.md.
- Wrote S-89: Stonewatch Pass Expert 0.31, Skyreach Bridge Expert 0.38. Dawnbreak Terrace Expert stays 0.40 (robot best plan already at 86% wins). W1 and W2 Expert unchanged.
- Rail question (step 8) can wait: Rail is a must-have on World 3 Expert but health still bites through 3 Rails.

## Session (Test 50: S-88, December 4, 2026, Sonnet)

- S-88 passed (Studio 9fe0712, robot v2.8). 104 Lab cells identical to the step 6 scratch run; golden plans moved exactly the 21 predicted lines; health spread, bosses and split children checked in the browser.
- Saved golden_9fe0712.json; added s88_browser.py; archived S-85 to S-87. Studio repo only read.
- Next: Mr. Scott plays one level per world, then step 7 (Opus).

## Session (robot fix plan step 6, December 4, 2026, Opus)

- No new Studio build since Test 49 (f257463), so no Chrome test. Lint passes.
- Tested an 8% creature health spread on a scratch copy (bosses and split children excluded, own random stream): all 52 cells at Lab seeds 101 and 202, golden plans, health curves at 1% steps, and a 3-Rail Skyreach Bridge Expert probe. Data: docs/balance-sweeps/2026-12-04-step6-health-spread.md (raw in step6-raw/).
- Lab numbers move within noise; the worst 1% health step on the 3-Rail plan drops from 37 to 20 Anchor points. Wrote S-88 (game and Lab, robot v2.8).
- Added step6_patch.py, s6cells.ts, s6cmp.py, s6curve.ts, s6fine.ts, s6rail.sh; rail_stack.ts gained plans rail3 and rail3f. Studio repo only read.

## Session (Test 49: S-85 to S-87, December 4, 2026, Opus)

- S-85, S-86 and S-87 passed (Studio f257463, robot v2.7). All 104 target cells on Lab seeds 101 and 202 identical to the step 5 scratch run. Golden plans 104 same, 0 moved. Lab screen fine at both sizes; Best without Rail line shows on Skyreach Bridge, not on Thornwood Edge.
- Added s87_cells.ts (every target cell on the real Studio robot) and s87_screen.py. Raw runs in docs/balance-sweeps/step5-raw/studio_v27_*.txt.
- Step 5 done. Next: step 6 (creature health spread, Opus). Studio repo only read.

## Session (robot fix plan step 5, December 4, 2026, Opus)

- Tested ten robot habits one at a time on a scratch copy of 1326f08 (20 cells), then the kept set on all 52 cells at Lab seeds 101 and 202 against today's robot. Data: docs/balance-sweeps/2026-12-04-step5-habits.md (raw runs in step5-raw/).
- Kept: counters from the damage numbers with a 50% armor line and a softer pick, kill zone first, 3 reserve towers for leftovers, specialty and targeting mutations, search starts from the test plans, Best without Rail row. Dropped: finish one tower first, slows ahead, 100 spots.
- Wrote S-85, S-86, S-87 (robot v2.5 to v2.7). Archived S-82 to S-84.
- Added step5_patch.py, step5.ts, s5run.sh, repatch.sh to tools/studio-tests. No new Studio build, so no Chrome test. Studio repo only read.

## Session (Test 48: S-84, December 4, 2026, Sonnet)

- S-84 passed (Studio 1326f08). Lab numbers match the scratch table; World 1 and W2-L1 unchanged; golden plans 104 same.
- Added s84_cells.ts and s84_screen.py. Studio repo only read.
- Next: robot fix plan step 5 (Opus).

Sessions before December 1, the November 22 bug table and older plans are in `docs/archive/SESSION-LOG-ARCHIVE.md` (including Session 11, speech worker setup).

## Session (robot fix plan step 4, December 4, 2026, Opus)

- Tested step 4 on a scratch copy of 3098c5c: all 24 Rail level cells, today vs openings off, plus each opening alone. Random plans win falls 10 to 37 points on Normal, Hard and Expert. Openings off in the search too collapses the best plan on W3-L1 Expert (100 to 40 wins).
- Design chosen: openings leave the random pool, stay in the search as 60 starting plans on their own random stream, and print as a Rail openings row. Wrote S-84.
- Found: every random plan still buys a Rail through the armor counter rule (step 5). Any-plan targets need re-picking before step 7.
- Added step4_patch.py, step4.ts, step4b.ts. Data: docs/balance-sweeps/2026-12-04-step4-openings.md.
- No new Studio build since Test 47, so no Chrome test this session. Studio repo only read.

## December 4, 2026: S-82 and S-83 tested (Sonnet)

Both passed (Test 47). Golden plans unchanged. Robot fix plan step 3 done. Next: step 4 (Opus).

## Session (Test 46 and step 3 prompts, December 4, 2026)

- S-80 and S-81 passed (Studio cb9f99c). Golden plans: 104 same, 0 moved.
- Drafted test plans 1 to 16 and tower checks 17 to 20 (testPlans_proto.ts), ran them on W1-L1, W2-L3 and W3-L3, and wrote S-82 and S-83.
- Archived S-77 to S-81. Added s81_screen.py and pool_any.ts.
- Studio repo only read.

## Session (robot fix plan step 2 prompts, December 4, 2026, Opus)

- Mr. Scott's label fix seen in his screenshot; not on GitHub yet (syncs with the batch).
- His Skyreach Bridge Expert playtest: won first try, 17 of 20 Anchor; still easy. Logged; retune waits for step 7.
- Prototyped step 2 on a scratch copy: best plan Anchor drops 4 to 26 points on fresh rolls; break-even 1.2 to 1.4x.
- Wrote S-80 (version stamp, fresh-roll measures) and S-81 (error bars, extra seeds, any% everywhere, tap rows, screen).
- Added golden_plans.ts (saved b046104 plans) and proto_step2.ts to tools/studio-tests.
- Studio repo only read.

## Session (Test 45: S-77 to S-79, December 4, 2026, Sonnet)

- S-77, S-78 and S-79 passed (Studio b046104). Saved Lab before and after the Rail limit. Added s77_buttons.py and s78_look.py.
- Cosmetic: "Won't launch wave" label is wrong; Spanish bottom bar still tight at 1093.
- Studio repo only read.

## Session (Robot fix step 1, December 4, 2026, Opus)

- Read docs/BOT-FIX-PLAN.md and docs/FABLE-CHECK.md. Mr. Scott chose the Rail limit: S-76 cancelled.
- Wrote S-79: Rail Turrets limited to 3 on the field (one entry in DEFENDER_FIELD_LIMITS, plus a Rail toast). Checked the Studio code at 7204e09: the engine and the robot already read that list.
- Last prompt run and synced: S-73. S-77 and S-78 are still ready; run order S-78 (sync now), then S-77 and S-79.
- Studio repo only read.

## Session (Test 44: Rail stack and foam look, December 3, 2026, Opus)

- Tested the Rail wall on the Lab robot before changing numbers (rail_stack.ts, allcells_rail.ts, diag2_rail.ts, rail_knobs.py on a scratch copy). Pierce is the trick; cost alone fails; pierce weakening plus a Rail price step works. Game-wide it breaks every Expert level with Rails, so S-76 is a Skyreach Bridge Expert trial.
- Wrote S-74 (foam coat look), S-75 (Mega Splatter splat, Wildfire lights after 2 seconds; Lab unchanged) and S-76. Data: docs/balance-sweeps/2026-12-03-rail-foam.md.
- The local test web server was refused this session, so no Chrome screenshots.
- Studio repo only read.

## Session (Test 42: S-68 to S-71, S-72 and S-73 design, December 3, 2026, Opus)

- S-68, S-69, S-70 and S-71 passed (Studio aaab1bb, 3813bd8, 09af1f4). cub, cab, cut and hub miss in speak mode; saved mic tries unchanged. New map traced well; foam, frostproof and wyvern rules work in game and Lab alike.
- Found: the S-71 robot fast-pack rule (speed 2.0) also fires on Wisps, Bats and Cinder Imps and moved older Lab rows. Full Lab run old robot vs new robot on all 13 levels; with the frostproof-only fix every older row matches exactly. Wrote S-72.
- Designed W3-L3 waves on the robot (8 rolls, health sweeps): hound scout Wave 1, wyvern scout Wave 2, hound rush closes Wave 7. Balance 0.34 / 0.49 / 0.31 / 0.35. Wrote S-73. Data: docs/balance-sweeps/2026-12-03-w3l3-s73.md.
- Added s69_71.py, s70_bar.py, s71_intel.py, rund.py, w3l3_waves_s73.js. Archived S-64 to S-67.
- Studio repo only read.

## Session (Test 41: S-64 to S-67, December 3, 2026, Opus)

- S-64, S-65, S-66 and S-67 passed (Studio 688d063 and 2f30322). W3-L3 words match Claude's list word for word; 0 word flags; every clip present; tiles, Slow blend and rule cards play the right u_e, u_e_oo and e_e sounds.
- Found from the S-65 Azure benchmark and confirmed in code: Azure's combined "ju" sound skips the vowel check, so cub passes for cube. Tried a one-line fix on a scratch copy (no Studio edits) and wrote S-68. Skyreach Bridge map moves to S-69.
- Added s64_speech.mts, s65_ju.mts, s65_compare.py, s65_soundkeys.py, s67_badges.py; w3l2_open.py matches the new difficulty button names.
- Studio repo only read.
- AI Studio Build stalled on S-68 (47 min, then no reply even in a new app; Gemini app fine, Google status green). Told Mr. Scott to skip the S-68 benchmark step and retry in a fresh chat later.
- While waiting, wrote S-69 (Skyreach Bridge three-spire map), S-70 (Fire Foam Tower: foamTimer slow that lingers, Wildfire burn, Mega Splatter) and S-71 (Rime Hound frostproof packs, Spire Wyvern flier). S-72 waves after the robot runs on the synced build.

## Session (Test 40: S-62 and S-63, December 3, 2026, Opus)

- S-62 and S-63 passed (Studio 5474a70). Archived both prompts. Added tools/studio-tests/s62_63.py.
- Mr. Scott found the W3-L1 results screen saying "Free Placement unlocked for World 3"; found five more leftovers and wrote S-66 (plus the 1366 Spanish bar fix). The Skyreach Bridge map moves to S-68.
- Mr. Scott asked about bringing back the world map. Made two mockups (mockups/); he chose win badges by difficulty on today's title page. Wrote S-67 (wins saved by difficulty; older wins count as Easy).
- Mr. Scott is running S-65 (S-64 built).

## Session (Test 39: W3-L3 words, December 3, 2026, Opus)

- S-62 and S-63 are not on GitHub (newest Studio commit still 075aac8). Mr. Scott is re-syncing; not tested.
- Wrote the W3-L3 Skyreach Bridge word list: u_e with both /yoo/ and /oo/, e_e leaning on runes, six review words with no lock. word_check.py: 0 flags. Decisions in DESIGN.md; 47 new sounds in docs/word-ipa.json.
- Wrote S-64 (speech checking, rule cards, blends and tiles for u_e and e_e) and S-65 (words, clips, level on the borrowed Stonewatch Pass map). Added tools/studio-tests/w3l3_list.py; word_check.py allows lockless review words.
- Studio repo only read.
- Next: test S-62 and S-63 once synced, then S-64 and S-65; then the Skyreach Bridge map prompt (S-66).

## Session (Test 38: S-59 to S-61, December 3, 2026, Sonnet)

- S-59, S-60, S-61 passed (Studio 075aac8). Lab numbers match the design.
- Found at 1093 x 614: Loadout and Intel off screen; Rift Anchor label cut off on World 2 Levels 3 to 5. Wrote S-62 and S-63. Added tools/studio-tests/s59_61.py and bar_check.py.
- Studio repo only read.
- Next: Mr. Scott runs S-62 and S-63 and syncs once; Claude tests, then W3-L3 word lists (Opus).

## Session (Test 37: S-56 to S-58, S-59 design, December 2, 2026, Opus)

- S-56, S-56b, S-57, S-58 passed (Studio 07e95c5). Added test scripts (w3l2_open.py helper, s56_58_engine.py, s57_spec.py, s58_sparks.py, overlay.py).
- Problems: Acid Sprayer button has no picture (App.tsx list by hand; S-60), Rift label under the top buttons at 1093 x 614 on this map (S-61).
- The new map made W3-L2 harder (Expert 0% with old waves). Designed new waves on the robot over 8 rolls: troll and Shellback scouts, troll rush, fewer Shriekers and Imps. Balance 0.20 / 0.44 / 0.28 / 0.30. Wrote S-59, S-60, S-61.
- Studio repo only read.
- Next: Mr. Scott runs S-59, S-60, S-61 and syncs once; Claude tests the batch (Sonnet is fine).

## Session (Test 36: S-55, World 3 plan, December 2, 2026, Opus)

- S-55 passed (Studio 17b6b25). Added tools/studio-tests/victory_finish_check.py.
- Mr. Scott does not like Stonewatch Pass reusing the Dawnbreak map. Wrote docs/WORLD3-PLAN.md: new Stonewatch map, Acid Sprayer, Crag Troll, Granite Shellback; Levels 3 to 5 (Fire Foam Tower, Sentinel Lens and camo, Flak Cannon; reading u_e and e_e, contrast pairs, mixed with soft c and g and the skipped blends).
- Old W3-L2 Expert numbers kept as the Expert reference (Lab EXPERT_CEILING stays fixed).
- Wrote S-56 (new Stonewatch map only).
- Studio repo only read.
- Mr. Scott approved the plan, plus a Flamethrower for the World 3 boss level. Wrote S-57 (Acid Sprayer) and S-58 (Crag Troll, Granite Shellback). Added to S-56: the Lab robot's Dawnbreak tower spots apply to W3-L1 only.
- Next: Mr. Scott runs S-56, S-57, S-58, syncing after each; Claude tests all three, runs the Lab, writes S-59.

## Session (Test 35: S-54, December 2, 2026, Sonnet)

- S-54 passed (Studio e5d8abf). Added tools/studio-tests/tutorial_end_check.py.
- Studio repo only read.
- Next: Mr. Scott runs S-55 and syncs; Claude tests it.

## Session (victory finish plan, December 2, 2026, Sonnet)

- Read the Studio win code (e5d8abf): a level ends in the same step the last creature dies.
- Wrote S-55 (victory finish). Claude chose a Continue button with no countdown.
- Studio repo only read.
- Next: after S-54 passes, Mr. Scott runs S-55 and syncs.

## Session 69: December 2, 2026 (Test 34: S-53, Sonnet)

- S-53 passed (Studio 513f20f). Full Lab on seeds 101 and 202; seeds 303 to 808 on ten borderline cells.
- Borderline cells left as they are.
- Studio repo only read.
- Next: Mr. Scott runs S-54 and syncs now; then the next unchecked checklist step.
- Mr. Scott put the Expert hero power item on hold (Dec 2).

## Session 68: December 2, 2026 (retune of 8 cells, Opus)

- Studio still 2c2f9bc; lint passes. Lab robot reproduced Test 31 (W1-L2 Normal seed 101 = 51%).
- Swept the 8 off-target cells on 4 rolls, then 3 values each on 8 rolls. Health alone puts all 8 within 3 points of target; best plan wins 98 to 100%.
- Wrote S-53 (8 numbers) and Test 32. Saved the sweep in docs/balance-sweeps/2026-12-02-retune-8-cells.md. Updated BALANCE-RESULTS, STATUS, CHECKLIST, AI-STUDIO decisions.
- Notes: W2-L5 Hard Anchor stays low (75A, Cinder Imps); seed 101 is an unlucky Anchor roll for W1-L3 Normal.
- Studio repo only read.
- Next: Mr. Scott runs S-53 and syncs; Sonnet chat tests it with a full Lab run.
- Mr. Scott reported the tutorial forces Wave 1 before the student can afford the upgrade it mentions. Confirmed in code (Test 33); wrote S-54.

## Session 67: December 2, 2026 (S-52 check and full Lab run, Opus)

- S-52 synced (2c2f9bc): code identical to the tested copy; lint and build pass.
- Ran the Lab robot on all 48 cells, seeds 101 and 202. Seed 101 matches the prediction exactly; best plan and Anchor unchanged.
- Eight cells are 10+ points off random plans win: 3 too hard (W1-L2 Normal, W1-L3 Hard, W2-L1 Hard), 5 too easy (W1-L3 Normal, W1-L5 Normal, W2-L2 Hard, W2-L3 Normal, W2-L5 Hard). All Expert cells on target.
- Wrote Test 31. Studio repo only read.
- Next: Opus chat retunes the 8 cells.

## Session 66: December 2, 2026 (Lab fix, Opus)

- Found the cause in Studio bot.ts Phase 1: all 200 random plans share one word roll.
- Tested two fixes on a copy of the Studio Lab (d4e3c23). Chose A: each random plan also plays its own roll, and only that counts. W1-L4 Hard per-seed spread 27 to 79 became 38 to 49; best plan and Anchor identical in all 48 cells; Lab about 1.3x slower.
- Wrote S-52 (exact code, tested on a fresh copy) and Test 30. Saved the seed 101 grid in BALANCE-RESULTS.md and tools/studio-tests/allcells.ts.
- Finding: the true random-plan numbers are off target in several Hard and Normal cells. Added a retune step to CHECKLIST.
- Studio repo only read.
- Next: Mr. Scott runs S-52 and syncs; a Sonnet chat tests it; then an Opus chat retunes.

## Session 65: December 2, 2026 (wave redesign begins: W1-L4 Hard, Opus)

- Ran the Studio Lab robot locally (Studio b0f2905); seed 101 matched Mr. Scott's W1-L4 Hard result exactly (58% / 80% / 64%).
- Found why balance alone failed: a Mega Forge before Wave 1 on about 1 roll in 6 doubles early income, and the Lab shares one word roll across all random plans, so random wins swung 11% to 91%. Lab seed 101 is a lucky roll.
- Designed a Hard-only wave list for W1-L4 (light opening, Splitter rush to close the Final Wave), balance 0.66: 8 rolls give random plans 50%, best plan 91% wins, Anchor 78%. Shared waves would have made Expert far too easy.
- Wrote S-46 (wavesByDifficulty) and S-47 (W1-L4 Hard waves). Saved the sweep, new tools (diag2.ts, diag3.ts, runv.py, mk.py), updated CHECKLIST, BALANCE-RESULTS, STATUS, AI-STUDIO decisions.
- Mr. Scott's decision: sync once per batch, or right away when a prompt says "Sync now". Updated CLAUDE.md, AI-STUDIO.md, CHECKLIST.md; S-46 updates the Studio BUILD.md.
- Studio repo only read.
- S-46 and S-47 built in one commit (e9a3378). Lab seed 101 matched the prediction exactly; synced code 8 rolls 49% / 91%W / 78%A. Passed. S-46 missed the BUILD.md sync rule; S-48 carries it.
- W1-L2 Hard: same reading-luck cause. Designed a Hard list (0.63): 8 rolls 51% random, best plan 100%, Lab Anchor 97%. Wrote S-48.
- S-48 passed (Lab seed 101 as predicted; sync rule fixed in BUILD.md, 72b5c31). W1-L3 Expert: health alone works (no reading luck on Expert); 0.72 gives 25% random, 86% Anchor over 8 rolls. Wrote S-49.
- S-49 passed. Mr. Scott asked for more efficiency: Claude tuned all remaining Expert cells in one go. W1-L5 and W2-L1 health only (S-50); W2-L2 to W2-L5 needed a fair Expert Wave 1, since early Cinder Imps leaked before any plan could build (S-51). W3-L1 Expert moved to the hero power item. Wrote the wave design rules into BALANCE-RESULTS.md; added the Lab fix to the checklist.
- S-50 and S-51 passed (d4e3c23): Mr. Scott's W1-L5 Lab and Claude's World 2 seed 101 runs match every prediction. Wave redesign done.
- Next: new Opus chat for the Lab fix, then the Expert hero power item (with W3-L1 Expert).
- Next (old line): Mr. Scott runs S-46 and S-47, syncs once, pastes the W1-L4 Lab results. Then W1-L2 Hard.

## Session 64: December 2, 2026 (S-43 check, S-44 and S-45, Opus)

- S-43 passed in Mr. Scott's full Lab run (W2-L4 Normal 0.51: 91% Anchor, random 73%).
- W1-L4 Hard tried at 0.57 (S-44) and 0.60 (S-45); results swing too much to tune by balance. Mr. Scott left it at 0.60 for the wave redesign.
- Full run and reruns saved to docs/balance-sweeps/2026-12-02-full-run-after-S-43.md; summary in BALANCE-RESULTS.md; wave redesign added to CHECKLIST.md.
- Studio repo only read.
- Next: wave redesign in a fresh Opus chat.

## Session 63: December 2, 2026 (Test 29: S-42, Sonnet)

- S-42 passed. W2-L4 Normal on eight rolls: 69% against a 62% target. Claude's balance call: 0.51. Wrote S-43.
- playtest_level.py now skips the Level 1 tutorial.
- Studio repo only read.
- Next: Mr. Scott runs S-43 and syncs, then a Sonnet chat tests it.

## Session 62: December 2, 2026 (repo cleanup)

- Moved finished prompts, older log entries, tests and balance runs, and WORK-ORDERS into docs/archive/. Nothing deleted.
- CHECKLIST.md trimmed to open items; full copy saved in the archive. Added docs/STATUS.md. Updated README, CLAUDE.md and AI-STUDIO.md.
- Studio repo only read.
- Next: Mr. Scott runs S-42 and syncs, then a Sonnet chat tests it.

## Session 61: December 2, 2026 (Test 28: S-40 and S-41, Sonnet)

- Game passes both. Lab bot crystal estimate ignores countScale; wrote S-42.
- S-41 numbers stay.
- Studio repo only read.
- Next: Mr. Scott runs S-42 and syncs, then a Sonnet chat tests it.

## Session 60: December 2, 2026 (Test 27: S-38, S-39, six balance cells, Opus)

- S-38 passed. S-39 passed; added 145 intel words to docs/word-ipa.json so check:audio shows 0.
- Lab, eight rolls per cell: fewer, tougher creatures fixes W1-L4 Hard and the Normal cells health could not. Wrote S-40 (countScale setting) and S-41 (six cells).
- Studio repo only read.
- Next: Mr. Scott runs S-40, syncs, runs S-41, syncs; then a Sonnet chat tests both.

## Session 59: December 2, 2026 (Test 26: S-37 and S-36)

- S-37 passed. S-36 works; right-click at step 8 traps the student. Tapped intel words mostly use the computer voice.
- Wrote S-38 and S-39. Studio repo only read.
- Next: Mr. Scott runs S-38, then S-39, syncing after each, then a Sonnet chat tests both.

## Session 58: December 2, 2026 (S-32 check)

- S-32 was built and synced Nov 30 (2a13cec). Claude read the diff: matches the prompt, touched only allowed files. Checked off.
- Found S-34 (Intel button and cards) and S-35 (teacher read-aloud) already synced Dec 1; marked built, still need a Claude test.
- Mr. Scott checked S-34: good. S-35 read cards in the robot voice. Cause: Read all asks for clip ids intel-<creature> that were never recorded, so the browser voice fills in. Wrote S-37 (record 13 lines in Leda, no code change).
- Next: Mr. Scott runs S-37 and S-36, syncing after each, then a Sonnet chat tests both.

## Session 57: December 2, 2026 (meeting outcome, checklist update)

- Dec 2 meeting went well. IT had a conflict and did not attend. Mr. Scott is moving forward with Rift Runners regardless.
- Mr. Scott emails IT today for: the four unblocks, a student login, and a student Chromebook for testing.
- The district asked him to build an ELL compliance tracker (separate project, not in this repo).
- Next: Mr. Scott runs S-32 and S-36 in AI Studio and syncs after each, then a Sonnet chat tests both.

## Session 56: December 1, 2026 (S-36 tutorial prompt, Opus)

- Mr. Scott playtested Rift Runners with a student: the student loved it, missed words were caught and corrected, gameplay worked. Short test, very encouraging.
- He asked to drop Basic Training and make Level 1 a full tutorial like Hold the Keep's: screen greyed out, the spot to look at spotlighted, voice paired with the text. Not to run now.
- Wrote S-36 (on hold). Claude's call: everyone starts at W1-L1, Teacher Mode "Starting level" replaces placement, placement code stays unused. Read the Studio code (App.tsx walkthrough, placement.ts, metrics.ts unlocks, audio.ts speakNarration) to place the changes.
- Added Step 5g to CHECKLIST.md and the decision to AI-STUDIO.md. Studio repo only read.

---

## Session (Test 43: S-72 and S-73, December 3, 2026, Sonnet)

- Both passed (Studio 5e00104, 7204e09). 48 older Lab rows identical to the pre-S-71 robot; W3-L3 matches the design over 8 rolls.
- Two cosmetic notes in Test 43. Next: W3-L4 Mistveil Gorge (Opus).
- Studio repo only read.

## Session 55: December 1, 2026 (Test 25b price check, Opus)

- Ran Mr. Scott's build-only Archer and Ember line in the Studio sim and Lab with tower and upgrade prices at x1.0 to x1.25 (scripts in tools/studio-tests/test25/).
- Mr. Scott corrected Test 25: his flawless build-only wins were World 1, and in World 2 the line breaks at Wave 2. The Lab agrees with both.
- Any price raise drops most Hard cells below target for the 80% reader, and Expert cannot rise without breaking the W3-L2 ceiling. Claude's call: no price change, no prompt. Tool stays in reserve.
- Mr. Scott decided: World 1 Hard stays an easier warm-up (added to AI-STUDIO.md). Lab check: today's x1.0 cells match the Nov 30 seed 101 numbers exactly, so the in-game Lab is unchanged since S-27 and S-28.
- Studio repo only read.
- Later the same session: Mr. Scott asked for an Intel button beside Loadout with a card for each creature in the level. Wrote S-34 (button, panel, 13 cards in English and Spanish at the ARSENAL.md reading levels, audio fade by world) and S-35 (teacher setting Read intel cards aloud). Card facts checked against Studio 2a13cec.

---
