# Rift Runners Build Checklist

Mr. Scott's master plan. Open items only. The full list with finished work, as of December 2, 2026, is in `docs/archive/CHECKLIST-2026-12-02.md`.

Open each chat with: "Read CLAUDE.md and docs/STATUS.md, then do the next unchecked step."

**How a prompt step works:**
1. Claude writes the prompt in `docs/STUDIO-PROMPTS.md` and gives it to you in chat.
2. You paste it into AI Studio and let it build.
3. You play the change for a minute. Sync AI Studio to GitHub after the last prompt in the batch, or right away when a prompt says "Sync now".
4. Start a new Claude chat. Claude tests it, checks the box, and writes the next prompt.

Settled decisions are listed in `AI-STUDIO.md`. The difficulty dials are Mr. Scott's builder tool only.

## Do next

- [x] S-298 to S-301 (Seal private result, stronger tap check, Skyport Docks Anchor badge, voice check ending) run, synced and tested (Test 139, Studio c77e4ae, Dec 19)

**Restart "Final Wave" bug (Mr. Scott, Dec 13): reproduced Dec 15 (Test 110), rank 2, fix is S-232 (prewritten).** Cause: the wave banner effect in App.tsx reads the last attempt's snapshot on Play again.
- [x] Reproduce and rank the restart wave label bug (Test 110)
- [x] S-232 run, synced and tested (Test 111, Studio 5a8080d): 15 of 15 at both sizes
- [x] Mr. Scott checked by hand (Dec 15): Play again no longer shows FINAL WAVE
- [x] Mr. Scott runs S-231 tomorrow (Dec 16; AI Studio's voice was unavailable) and syncs; Claude re-runs `cutscene_clip_check.py` (98 good) (done Dec 16: 98 good)

**Balance note (Mr. Scott, Dec 12):** after playing The Mirror Shoals he thinks every level is a tiny bit easy. No change now (his earlier call: balance may move across the board once students play). Bring it up when World 4 is complete.

**Reminder (Mr. Scott, Dec 12): when World 5 is complete, remind him to test the learning cards as a batch again.** Rebuild the learning card page first (`tools/rule-card-check/build.py`), so every World 4 and World 5 rule card is on it and the S-178 to S-181 fixes show as re-recorded. Until then, no learning card check unless he asks.

**Do soon (Mr. Scott, Dec 11): after The Mirror Shoals (W4-L2) World sitting is synced and tested, so the prewritten W4-L2 code still fits.**
- [x] Difficulty button fix (Test 84 problem 1, rank 2): written Dec 11 as S-172 (prewritten, studio-code/S-172, 14 of 14 browser checks) and S-173 (looks)
- [x] Mr. Scott runs S-172 and S-173 (after S-171), syncs; Claude tests them (Test 86, Studio ff8e643, Dec 11)
- [x] Expert lock, per level: written with the button fix in S-172 and S-173 (Dec 11)
- [x] Scout report bonus (Mr. Scott, Dec 19): hide the report for bonus crystals, from W6-L2 forward. Written into the W6-L2 brief with the Lab run for its pay (Dec 19, docs/BRIEF-W6-L2.md section 11; built at W6-L2 stage 2). Plan: docs/DESIGN.md, "Scout report bonus from W6-L2"
- [x] Rift Seal (talk with Mr. Scott, Dec 19): private result after an aloud read (S-298) and the stronger tap check (S-299), built and tested (Test 139, Studio c77e4ae). No tap fluency score. Plan: docs/DESIGN.md, "Rift Seal: practice, privacy and the tap path".
  - [ ] Mr. Scott tests a headset mic with a low voice when he can, and reports whether the 3 or 4 question tap read feels too long
- [ ] Skins for towers and the Rift Anchor (his son's idea). Looks only. Plan, in order:
  - [x] Claude: one-page design, done Dec 12: docs/SHOP-DESIGN.md (credit amounts by difficulty and by share of words read right; shop screen; saved inventory on the device; which rare skins and their feats, such as every World 4 level won on Expert)
  - [ ] Mr. Scott and his son: list skin ideas; start small (starter art list written Dec 11: docs/ART-LIST-SKINS.md, six tower pieces; Anchor art waits for the design) (two or three Anchor skins, one each for the three most-used towers); bank the art in spare AI Studio time
  - [x] Mr. Scott (Dec 12): the six starter tower skins are banked in the Studio (f1bfa47, src/assets/images/skin_*). Not wired in; they wait for the shop prompts
  - [x] Prompts after World 4 is complete: S-213 (prewritten logic), S-214 (shop screen), S-215 (skins in battle, cog line, banner) written Dec 13; AI Studio designs the look (Mr. Scott)
  - [x] S-213 to S-215 synced (Studio f69237a) and passed (Test 103, Dec 13)
  - [x] S-216: Teacher Mode Try any skin never saves (Test 103 problem 1); synced (454297f), passed Test 104
  - [ ] Later: Anchor glow skins (40 cogs each, Royal Gold 80), and art for Warden's Iron and Runeforged
  - Decided: a shop where every skin and price shows, plus rare skins earned by hard feats. No loot crates, no random draws. Credits are separate from crystals

- [x] Mr. Scott runs S-43 and syncs; Claude tests it (passed Dec 2)
- [ ] Mr. Scott emails IT (Dec 2): unblock the four addresses above, a student login, and a student Chromebook for testing
  - The four addresses: `jimmaoscott-lang.github.io`, `rift-runners-speech.jimmaoscott.workers.dev`, `fonts.googleapis.com`, `fonts.gstatic.com`
- [ ] Mr. Scott (Dec 7): give the Spanish teacher `docs/spanish-review/Spanish review sheet.xlsx`; attach the filled sheet to a Claude session when it comes back
- [ ] Mr. Scott (Dec 7): when the Chromebook arrives, turn on Español, tap a Spanish meaning, and tell Claude whether a Spanish voice plays
- [x] Opus (Dec 7): tap check prompt with prewritten code (S-128, studio-code/S-128/), then the first-launch language question prompt (S-129, studio-code/S-129/)
- [x] Mr. Scott: run S-128 in AI Studio and sync now; then run S-129 and sync now. Claude tests both (Studio 99008d0 and c679c9e, Test 66: passed)
- [x] Teacher note prompt (Opus, Dec 7): S-130 (teacher note behind Teacher Mode, neutral names, sound check and Spanish voice fit counts, caution line; studio-code/S-130/) and S-131 (Forge score readout Teacher Mode only, +18 during a sound check; studio-code/S-131/). Test 67
- [x] Mr. Scott: run S-130 in AI Studio, then S-131, then sync once. Claude tests both (Studio 08c2f1a, Test 68: passed)
- [ ] ON HOLD (Mr. Scott, Dec 7): S-132, S-133 and S-93. Do not run until he asks
- [ ] Mr. Scott: listen to the two new Leda lines (the tap check line, and "Want Spanish help?" on a fresh device)
- [ ] Mr. Scott, after S-128 syncs, on the real mic with Spanish voice fit on: ship said as "chip" and chop as "shop" (W2-L1), thin as "tin" (W2-L2), rip as "rep" and peg as "pig" (W1-L3). Each should show the two-sound Sound check
  - Dec 7: ship said as "chip" and chop said as "shop" on the real mic both showed the Sound check (2 sound buttons), as designed. The rest (thin as "tin", rip as "rep", peg as "pig") is put off until later; Mr. Scott does not want a full level playthrough for it now

## Level workflow (approved Dec 7, docs/LEVEL-WORKFLOW.md)

- [x] Mr. Scott approved: nine stages, three sittings per level, art bank, play check on Normal and Expert
- [x] Mr. Scott approved (Dec 13): map first from W5-L1 (stage 1b, four sittings per level); health set with smart plans, robot as floor alarm only
- [x] World 3 art list written (docs/ART-LIST-W3.md): all 9 sprites can be made now; maps wait for each level brief
- [x] Mr. Scott: bank World 3 art (all 8 Level 5 and 6 pieces synced Dec 7, Studio 877f2f2 to c80c494; Claude has not spec-checked the Level 5 and 6 pieces yet). Maps wait for each level brief
- [x] World 3 boss decided (Mr. Scott, Dec 7): The Frostfang Wyrm, with Frost Witch helpers
- [x] Fix round 3 run and written (Dec 7, Sonnet): report docs/balance-sweeps/2026-12-07-fix-round-3.md, prewritten code studio-code/S-127/, prompt S-127
- [x] Mr. Scott runs S-127 (Lab only), syncs; Claude tests it (Studio f9aa406, Test 64: passed)
- [x] Fix round 4: Hard rule 3 on W8-L3, W5-L2, W4-L4 (W8-L4 on the line). Then game-feel decisions and the Power Plan lock (done Dec 9: S-139 to S-141 built and tested; plan locked)
  - FIRST ITEM (Test 69, Dec 7): the Rail stack. Mr. Scott and his son won Mistveil Gorge Expert with three Rails, a Lens and a Frost Totem, no Anchor lost. Add their two layouts to the Lab as fixed test plans (a "human Rail plan"); Mr. Scott chose (Dec 7): make the Rail hit less hard (not a limit or a price change). Test Rail damage cuts (for example x0.85, x0.8, x0.7, base and upgrades and specialties) on every level with the Rail (World 3 on), in the game and the Lab stand-ins; retune level health only where needed. Evidence: his win had Rail 267 kills, Tesla 69, Acid 22, Archer 11, Ember 2. Goal: the three-Rail plan lands near the ramp while plans without Rails do not move
  - [x] Setup and pilot (Dec 7 and 8, Opus): tools/power-plan/round4/ (rail_patch.py, run_world.sh, rail_stack.mts, README). Mr. Scott (Dec 8): try the Rail damage cut alone, no change to the Lab targets. Pilot: W4-L4 Hard passes the no-Rail check at x0.8; Mistveil Gorge Expert three-Rail plans fall from Anchor 84-89 to 32-73 at x0.85
  - [x] Helpers done (Dec 8, Sonnet, one per world, branches claude/round4-w4 to w8): factors 1.0, 0.9, 0.85, 0.8, results in tools/power-plan/round4/results/w#/SUMMARY.md
  - [x] RANK 1, closed Dec 9 by Test 71 (Test 70, Dec 8; fixed by S-139 and S-140, built and tested on Studio b21e770): the real game has no kill cap, so a student can stop reading and coast on kill crystals (son reached Wave 13 on Mistveil Gorge Normal with 7 words read). Mr. Scott (Dec 8): do the kill cap (40 a wave, Dec 4 decision) and the Rail cut together, with one Worlds 1 to 3 health retune for both. Check reading share of crystals at every difficulty in the Lab
  - Decided (Mr. Scott, Dec 8): option 1, the cap stops kill pay for the rest of the wave, shown by a speedometer-style gauge on the left side ("Kill crystals 32/40", full: "Read to earn more!"), plus a one-time tutorial tip the first time it fills. Gauge and tip are AI Studio's (student screen); Claude prewrites the engine numbers it reads
  - [x] Opus: collected, Rail x0.85, cap 40 a wave (by world after World 3), 64 cells retuned once, studio-code/S-139, prompts S-139 and S-140 (report docs/balance-sweeps/2026-12-08-fix-round-4.md)
  - [x] Mr. Scott runs S-139, then S-140 (Sync now); Claude tests both (Studio b21e770, Test 71: passed)
  - [x] Opus (Dec 9): Power Plan starting health for Worlds 4 to 8 at Rail x0.85 and the leftovers (W4-L5 thin was the missing Sentinel Lens in World 4; W5-L2 Lava Drake x0.6; W7-L1 Gunship x0.5; W8-L4 Prism Drake x0.35; W6-L2 passes on 16 seeds). studio-code/S-141, prompt S-141, report docs/balance-sweeps/2026-12-09-power-plan-after-round4.md
  - [x] Mr. Scott runs S-141 (Lab only) after S-139 and S-140; Claude checks the files and two Lab hashes (Studio b21e770, Test 71: passed)
  - [x] Claude in Chrome: dropped (Mr. Scott, Dec 9). The first trial connected, but Mr. Scott still has to start each side and play each change, so it saves no time. Keep saying "Run S-##" in AI Studio by hand. Do not raise it again unless a session can run AI Studio with no one at the computer
  - Plan (Mr. Scott, Dec 7): run it split across 4 or 5 Sonnet cloud sessions, one per world (Worlds 4 to 8), each on its own computer. Each copies the Studio, runs its world's cells and pushes results to its own branch (`claude/round4-w#`); the main Opus session collects them, decides fixes and is the only one that writes to main. Start after Mistveil Gorge is playable. Try a small run first to check setup cost
- [x] Power Plan tab note "4-seed tune" to "8-seed tune": written as S-133 (Dec 7) so it rides in the batch

## Balance and playtests

- [ ] Lab speed (Fable review 2, checked in Test 54): same numbers, faster Lab. Do before fix round 3
  - [x] Batch A: S-108, S-109, S-110 synced (Studio 9e5f352); Claude reran the same-numbers checks, all identical (Test 57, Dec 6)
  - [x] S-111 synced (Studio 82d82d1) and passed (Test 60, Dec 6)
  - [x] Batch B: S-112 and S-113 synced (Studio 56466e2) and passed; files match studio-code byte for byte, same numbers, 2.0x to 3.2x faster on 4 cores (Test 62, Dec 7)
  - [ ] Mr. Scott times one Tune to ramp (W8-L1 Hard) on his computer and checks the screen stays on during a long run

- [x] Wave redesign (Opus): done Dec 2 (S-46 to S-51). start from docs/balance-sweeps/2026-12-02-full-run-after-S-43.md. One level at a time; Claude tests each wave list on the Lab robot (8 rolls) before writing its prompt. Each level gets its own list for that one difficulty, so its other difficulties do not move.
  - [x] S-46 (a level can have its own wave list for one difficulty) and S-47 (W1-L4 Hard waves, 0.66): passed Dec 2
  - [x] S-48 (W1-L2 Hard waves, 0.63; BUILD.md sync rule): passed Dec 2
  - [x] S-49 (W1-L3 Expert 0.72): passed Dec 2
  - [x] S-50 and S-51 (Expert W1-L5, W2-L1 health; W2-L2 to W2-L5 Expert Wave 1 lists): passed Dec 2
  - W3-L1 Expert moved to the hero power item: random wins already on target (23 to 25%); only its Anchor is too high (90 to 97%)
- [ ] Lab fix: give the 200 random plans different word rolls, so one Lab run shows the true average instead of one lucky or unlucky roll. Mr. Scott approved Dec 2
  - [x] Claude tested it on the robot (Test 30) and wrote S-52 (Dec 2)
  - [x] Mr. Scott ran S-52 and synced; Claude ran the full Lab on seeds 101 and 202 (passed Dec 2, Test 31)
  - [x] Retune the 8 cells 10+ points off random plans win: Claude tested on 8 rolls and wrote S-53 (Dec 2, Test 32)
  - [x] Mr. Scott ran S-53 and synced; full Lab run passed and borderline cells left as they are (Dec 2, Test 34)
- [x] Wave design rules written in BALANCE-RESULTS.md (Dec 2), so new levels start on target
- [ ] ON HOLD (Mr. Scott, Dec 2): do not start until he asks. Expert needs a hero power (Mr. Scott, Nov 29): Lab prompt to compare the best Expert plan with powers off and on, then tune Expert so powers-off falls short and powers-on wins (Opus, after the ramp rebalance)
- [ ] Play 2 or 3 levels on Normal, then decide Normal difficulty
- [ ] Golem killbox (Mr. Scott, Dec 9): Golem, Spike Pit and Rail wins World 3 Expert with two Rails and Anchor 20 of 20. Leave it alone until World 4 is built, then test whether it wins every level (Lab plus Mr. Scott's play). If yes: weaker Stone Golem, maybe no regeneration. Remind Mr. Scott if he asks again
  - Dec 13 (Barnacle Wreck, Test 98): with two Golems Mr. Scott won Expert first try, "nobody even got close"; without them he lost to the last creature and would win next time. Lab: Golem trap wins Expert 8 of 8 even at health 0.36; Golem at 60% health, no regrowth or holding fewer creatures change nothing. First answer (Mr. Scott, Dec 13, already decided Dec 12 in docs/ARSENAL.md): the Eel Strike leaps Golems and Spike Pits from W4-L5 on, and the new map types (roads that never meet, bridges with no trail towers) stop one fold from holding everything. The W4-L5 brief tests the Golem trap with Eel Strikes in the waves; only if it still wins Expert do we weaken the Golem. Levels before W4-L5 keep the trap (Expert may hinge on one key tower, Nov 30)
- [ ] Tool in reserve (Mr. Scott's idea, Nov 30): higher tower and upgrade prices on Hard and Expert. Lab says not needed now (Test 25b); recheck when Worlds 4 and up are built
- [ ] Before release: remove Builder Mode and the dials (one prompt)

## Tutorial

- [x] Mr. Scott runs S-54 (tutorial ends with "keep reading" instead of forcing Wave 1; reported Dec 2) and syncs now; Claude tests it (passed Dec 2, Test 35)

## Victory finish

- [x] S-55 victory finish: passed (Dec 2, Test 36)

## New levels and towers

Plan: `docs/WORLD3-PLAN.md` (Dec 2). Every level gets its own map (Mr. Scott, Dec 2).

- [ ] World 4: design maps with multiple rift openings. Multiple rift openings (more than one creature entrance) are fine, saved for World 4 (Mr. Scott, Dec 2). Worlds 1 to 3, including the new W3-L2 map, keep one rift opening.
- [x] Mr. Scott approved the plan (Dec 2), plus a Flamethrower for the World 3 boss level
- [ ] Stonewatch Pass rebuild (W3-L2), Expert stays at the old reference
  - [x] S-56 new map and S-56b (Lab robot spots): passed Dec 2, Test 37
  - [x] S-57 Acid Sprayer: passed Dec 2, Test 37 (button picture missing; S-60)
  - [x] S-58 Crag Troll (Regen) and Granite Shellback: passed Dec 2, Test 37
  - [x] S-59 waves and balance designed on the robot over 8 rolls (Dec 2)
  - [x] S-59, S-60, S-61: passed Dec 3, Test 38
  - [x] S-62 (Loadout and Intel on screen) and S-63 (Anchor label): passed Dec 3, Test 40
  - [x] Mr. Scott plays Stonewatch Pass once on Normal (Dec 10: covered by later play): does the map feel different, and do the troll and Shellback feel fair
- [ ] Level Report idea: the Sentinel Lens always shows 0 kills because its job is the ring. Later, credit it with a "Revealed" count (Stalkers it uncovered), like Frost's "Slow"
- [ ] Stutter in bonus waves (Test 69, Dec 7, seen on a desktop): cause found (creature tint redrawn every frame; docs/perf/2026-12-07-bonus-wave-stutter.md). S-138 written and tested (bonus 3 p95 183 ms to 17 ms). Mr. Scott runs S-138 and syncs. Then on a Chromebook: if still choppy, the second-tier fixes (arcs, particles) and a Low graphics setting
- [ ] Chromebook speed check (when the student Chromebook arrives): play Stonewatch Pass Expert into Wave 6 or 7 and watch for choppy movement or slow word taps; if choppy, try Reduced Motion; if still choppy, Claude writes a Low graphics teacher setting (turns off creature tints and extra effects)
- [ ] W3-L3 Skyreach Bridge: u_e and e_e, Fire Foam Tower, Rime Hound, Spire Wyvern
  - [x] Claude wrote and checked the word list (Dec 3, 0 flags) and wrote S-64 (code for u_e and e_e) and S-65 (words, clips, level on the borrowed map)
  - [x] Mr. Scott ran S-64 to S-67; all passed (Test 41, Dec 3)
  - [x] S-68: speak mode checks the long u in cube, cute, use (passed Dec 3, Test 42)
  - [x] Claude wrote S-69 (map), S-70 (Fire Foam Tower), S-71 (Rime Hound, Spire Wyvern) (Dec 3)
  - [x] Mr. Scott ran S-69, S-70, S-71; all passed (Test 42, Dec 3)
  - [x] Claude designed W3-L3 waves on the robot over 8 rolls (Dec 3) and wrote S-72 (robot fast-pack fix) and S-73 (waves and balance)
  - [x] Mr. Scott ran S-72 and S-73 and synced; both passed (Test 43, Dec 3)
  - [x] Claude tested the Rail stack on the robot and wrote S-74, S-75, S-76 (Dec 3, Test 44)
  - [x] S-74 and S-75 cancelled (replaced by S-78); S-76 cancelled (replaced by S-79) (Dec 3 and 4)
  - [x] Fable review of the battle simulator in and checked (docs/FABLE-RECOMMENDATIONS.md, docs/FABLE-CHECK.md, Dec 3)
  - [x] Claude wrote the robot fix plan (docs/BOT-FIX-PLAN.md) and step 1 as S-79, Rail field limit 3 (Dec 4)
  - [x] S-77, S-78 and S-79 run, synced and passed (Test 45)
  - [x] Mr. Scott and his son play Skyreach Bridge Expert after S-79 (Dec 10: covered by later play)
  - [x] Step 2 prototyped on scratch; S-80 and S-81 written; golden plans saved (Dec 4)
  - [x] S-80 and S-81 passed; golden plans 0 moved (Test 46)
  - [x] Claude drafted the test plans and wrote S-82 and S-83 (step 3, Dec 4)
  - [x] Mr. Scott ran S-82 and S-83 and synced; Claude tested both (Test 47, Dec 4)
  - [x] Claude tested step 4 on a scratch copy and wrote S-84, Rail openings out of the random plans (Dec 4)
  - [x] Mr. Scott runs S-84 and syncs; Claude tests it (passed, Test 48)
  - [x] Claude tested step 5 habits on a scratch copy and wrote S-85, S-86 and S-87 (Dec 4)
  - [x] Mr. Scott runs S-85, S-86 and S-87, then syncs once; Claude tests them (passed, Test 49)
  - [x] Robot fix plan step 6 tested on scratch and written as S-88 (creature health spread, Dec 4)
  - [x] Mr. Scott runs S-88 and syncs; Claude tests it (passed Dec 4, Test 50)
  - [x] Mr. Scott plays one level per world on the new build (Expert, Dec 4)
  - [x] Robot fix plan step 7, first part: World 3 Expert, S-89 written (Dec 4)
  - [x] Mr. Scott runs S-89, syncs, plays World 3 Expert (all three first try, Dec 4)
  - [ ] Robot fix plan steps 7 (rest) and 8: replaced by the Power Plan below
- [ ] **Power Plan (docs/POWER-PLAN.md, approved Dec 4). Do this before any new level or retune.**
  - [x] Step 1: power sheet for all 8 worlds (Opus, Sheets artifact, Dec 5): https://claude.ai/artifact/4nC1j7Xto4nPVeztX3Jn6R
  - [x] Economy decided (Mr. Scott, Dec 4): reading 60%+ of crystals everywhere, kill cap 40 a wave, reading pay x1.15 a world from World 4
  - [x] Step 1b: map coverage score for every built map (Dec 5, Maps tab)
  - [x] Step 2: robot test of the plan on a scratch copy, world by world (Opus; closed Dec 9 after fix round 4, every Hard cell passes rule 3 and every Expert cell 100)
    - [x] World 4 first pass (Dec 5): ramp reachable; Rails carry, Fog must-have on L4, Net unused
    - [x] Test range fixes (Dec 5): damage matched to time in reach (fix D) wins; price and Piercing Rail lock do not (docs/balance-sweeps/2026-12-05-step2-range-fixes.md)
    - [x] Mr. Scott: decision A (approve fix D) (approved Dec 5)
    - [x] Apply D to the sheet; resize planned Harpoon, Flak, Mortar; second armor plus flier answer for W2-L5 and W4-L1 (Dec 5: Overcharge Beam and Anchor Harpoon pierce armor; Grounding Nets; yardstick 15.5)
    - [x] Rerun World 4 after the fix (Dec 5): Overcharge pierce and Grounding Nets modeled, Flamethrower in the alarm (not a must-have). Rails still the easy answer on W4-L1 and W4-L4; Mortar, Flak, Harpoon, Net nearly unused (docs/balance-sweeps/2026-12-05-step2-w4-rerun.md)
    - [x] Size check planned towers against built ones under D (Dec 5): Flak damage x2.1, Mortar x1.8, Net price x0.88; Harpoon level (docs/balance-sweeps/2026-12-05-step2-size-check.md)
    - [x] Rail Turret limit 2 and Barnacle Brute armor 0.4 tested (Dec 5): neither helps, both dropped. World 4 Hard and Expert rerun on 4 seeds: no-Rail rule passes 8 of 10 (fails W4-L1 and W4-L4 Expert only)
    - [x] Rule 3 on Expert decided (Mr. Scott, Dec 5): Expert passes when a well-planned defense wins without the tower; Hard keeps the strict rule. Lab confirmed Claude's W4-L1 Expert numbers (100/87, without Rails 60/50)
    - [x] S-94 to S-97 built (Studio d263322, Dec 5)
    - [x] Handoff (Dec 5, saves Claude credits): Mr. Scott runs the Lab tabs from S-94 to S-97 in AI Studio (Lab Size Check, planned towers, World 4 and Worlds 5 to 8 Power Plan tabs), then pastes Copy results to a short Sonnet chat
    - [x] Claude reviewed the Worlds 5 to 8 Lab run and wrote S-98 and S-99 (Dec 5, docs/balance-sweeps/2026-12-05-lab-w5-8.md)
    - [x] Mr. Scott runs S-98 (sync now), then S-99 (sync); checked Dec 5, Deep Lurker Size Check passes
    - [x] Worlds 5 to 8 rerun after S-98, run by Claude (Dec 5)
    - [x] Opus: second fix round decided and tested on scratch (Dec 5, docs/balance-sweeps/2026-12-05-fix-round-2.md); prompt S-100
    - [x] Mr. Scott runs S-100 (sync now); Sonnet checks it and reruns all Worlds 5 to 8 with the control rule (done Dec 6, docs/balance-sweeps/2026-12-06-lab-w5-8-s100-review.md)
    - [x] Round 3 (Dec 7): Tune on 8 seeds; Ion Beam Phase Break; Jet Trooper speed 2.0; W7-L4, W8-L3, W8-L4 wave cuts; W7-L1 Chrono, W8-L1, W8-L2, W7-L4 now pass on Hard; Expert passes 25 of 25; World 4 rerun done (prompt S-127)
    - [x] Round 4 leftovers (Hard rule 3): closed by fix round 4 and S-141 (Dec 9)
    - [x] (Folded into fix round 4, Dec 9) Round 4 inputs from the second pass of round 3 (docs/archive/fix-round-3-second-pass/REPORT.md, tested on 8eddb92, not built): the robot counts a laser tower as its air answer against laser-proof fliers (fix: the air answer must do at least half damage to each flier); Drone Bay x1.6 damage to fliers as its job; Nova Bomb x0.8 and Starfall x0.95; a "Without Plasma" alarm run (Plasma does 33 to 41% of damage on four World 6 and 7 levels); with Phase Break in, check W7-L4 and W6-L3 Rail on Hard after S-127 is built
    - [x] Mr. Scott reruns Size Check and Power Plan Worlds 5 to 8 (replaced: Claude ran them headless in fix rounds 3 and 4)
    - [x] Paper splash credit: dropped (the Lab replaced the paper model, Dec 9). Harpoon's job moves to the W4-L1 brief
    - [x] Worlds 5 to 8 on the robot: pass after fix round 4 (Dec 9)
    - [ ] Add the closest-call number (furthest creature reach per wave) and wave labels (intro, normal, test, spike, boss; no breather) to the robot (Gemini gaps 2 and 3). Prewritten in S-161 (closest call per wave, Lab row) and S-164 (W4-L1 labels); ticks when S-161 is tested
  - [x] Step 3: Mr. Scott decided game feel (Dec 9): Piercing Rail stays open from W2-L2; reward upgrades as planned (specialty A opens at the next world's Level 1); no breather waves
  - [x] Step 4: plan locked (Dec 9, POWER-PLAN.md "Locked plan"; Locked tab in docs/power-plan.xlsx). Numbers: Studio Lab planned data at b21e770
  - [x] Step 5: retune Worlds 1 to 3 once, to the plan
    - [x] Claude (Opus, Dec 9): fix D and Piercing Rail pierce 3 in the game data, 64 cells retuned on 4 seeds, studio-code/S-142, prompt S-142 (docs/balance-sweeps/2026-12-09-step5-retune.md)
    - [x] Mr. Scott: run S-142 in AI Studio and sync (Studio e7e0fa2)
    - [x] Claude: test S-142 against its list (Test 72, passed Dec 9)
    - [x] Mr. Scott plays one Expert level per world (Dec 9): W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good. Health stays
  - [ ] Step 6: build the rest of World 3, then Worlds 4 to 8 from the plan
    - [x] World 4: W4-L1 Waves 1 and 2 use one opening each (old, then new), then both (Claude, Dec 9). Tested on the robot in the W4-L1 brief (Dec 10): two roads are not harder than one, so no power cut
    - [x] W4-L1 Saltglass Shore brief (Opus, stage 1, Dec 10, docs/BRIEF-W4-L1.md): two-rift map S1 (coverage 0.94, roads 1,935 and 1,954 px, join at 42%), Harpoon job (fliers first, pin 1.5 s; robot air-bonus fix), Reef Crab, Gull Swarm, seven waves (18% fliers, labeled), draft health Easy 0.11, Normal 0.23, Hard 0.265, Expert 0.265, rule 3 passes on 2 seeds, World 4 rules, order bank of 48 (0 flags). Tools tools/power-plan/step8w4/
    - [x] Mr. Scott answered (Dec 10): keep Reef Crab; keep the Harpoon pin; keep the rift B warning in a recorded voice, no computer voice
    - [x] AI Studio fixed the Balance Lab issues (Studio bc558cd); Claude tested it (Test 82). Left for S-163: Reef Crab and Gull Swarm INTEL, the missing-INTEL warning, the Harpoon in the AIR and DMG lists
    - [x] W4-L1 art banked (Studio e11ea87, Dec 10): map painting with both rifts and the lighthouse, Harpoon Gun, Reef Crab, Gull Swarm. The harpoon line effect is drawn in code in S-163
    - [x] W4-L1 stage 2 prewrite (Opus, Dec 10): S-159 to S-164 written and tested on a scratch copy of Studio e11ea87 (studio-code/S-159, S-160, S-161, S-163, S-164; S-162 is AI Studio's trace). Test 82 Lab leftovers folded into S-163. Expert draft health rebased to 0.25
    - [x] Mr. Scott, Words sitting: run S-159, S-160, sync (done Dec 10)
    - [x] Mr. Scott: the listening page for Saltglass Shore (stage 4): done Dec 11, no changes needed
    - [x] Mr. Scott, World sitting: run S-161, S-162, S-163, S-164, sync (done Dec 10). Claude tested all six (Test 83, Studio 65171d5: passed)
    - [x] Mr. Scott: S-165 synced (Studio c5ed3b8) and Saltglass Shore played (stage 8, Dec 11): "everything felt good"
    - [x] Workflow review decided (Mr. Scott, Dec 11): no sync trial and no direct delivery; the time saved is not worth the risk. The prompt workflow stays
    - [x] Claude (stage 6, Test 83): World sitting tested, traced roads scored 0.96, final health set (S-165). Stage 9 closed Dec 11 (golden plans saved). 16-seed rule 3 and Golem killbox check not run; left for after student play
    - [x] W4-L2 The Mirror Shoals brief (Opus, stage 1, Dec 11, docs/BRIEF-W4-L2.md): Mirror Pool map (coverage 0.93, roads 1,850 px, shared 20%), Laser Turret with the skip rule, Mirror Crab, Deep Lurker, seven waves (Reef Crabs trimmed for rule 3), draft health Easy 0.25, Normal 0.33, Hard 0.285, Expert 0.30, Kill box test plan checked, order bank of 48 (0 flags). Tools tools/power-plan/step8w4l2/
    - [x] Mr. Scott answered (Dec 11): Laser never aims at a Mirror Crab, intel card says why; towers on the pool island; both rifts from Wave 1
    - [x] Claude (Opus, stage 2, Dec 11): W4-L2 prewrite on Studio c5ed3b8 (S-166 to S-170; studio-code/S-166, S-167, S-169, S-170; S-168 is AI Studio's trace) and the W4-L2 art list (docs/ART-LIST-W4.md)
    - [x] Mr. Scott: bank the four W4-L2 art pieces (synced with the World sitting, Studio eff4008)
    - [x] Mr. Scott (stage 3, Words): run S-166, then S-167 (Studio fb4d3eb)
    - [x] Claude rebuilt the listening page (Dec 11, 210 clips under Changed only; Saltglass Shore's level section added, Test 85 problem 2)
    - [x] Stage 4 (Listen, Dec 11): four wrong, all ou runes (bround, clouch, houn, snoun); re-record S-174 written
    - [x] Mr. Scott (stage 5, World): run S-168, S-169, S-170, sync (Studio eff4008)
    - [x] Claude (stage 6, Test 85): all five passed; roads score 0.91; final health Expert 0.29 (S-171); rule 3 on 4 seeds passes on Hard (16 seeds not run: rougher balance until students play); Kill box 8, 8, 3, 0 of 8; golden plans saved
    - [x] Mr. Scott (stage 7, Dec 11): ran S-171, S-172, S-173, S-174, synced once (Studio ff8e643); the four re-recorded runes passed his listening check
    - [x] Mr. Scott (stage 8, Dec 12): played fine, "maybe a tiny bit easy", and he thinks every level is a tiny bit easy (see the balance note under Do soon). No mic words reported
    - [x] Claude: tested S-171 to S-174 (Test 86, all passed)
    - [x] Claude (stage 9, Dec 12): W4-L2 The Mirror Shoals closed. Health stays as is
    - [x] W4-L3 Siren Reef brief (Opus, stage 1, Dec 11, docs/BRIEF-W4-L3.md): braided reef map (coverage 0.86, two equal strong areas, shared 21%), Mortar, Siren (heals like the Weaver), Tide Runner, planned waves with one Tide Runner alone first, draft health Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285, rule 3 passes (Hard 6 seeds), Kill box 8, 8, 2, 0 of 8, words 0 flags (moist dropped, six runes swapped), order bank of 48 (0 flags). Tools tools/power-plan/step8w4l3/
    - [x] Mr. Scott answered (Dec 12): Tide Mortar; roads cross; Siren heal is a teal ring and teal flash, no sound
    - [x] Claude (Opus, stage 2, Dec 12): Words sitting prewritten on Studio f1bfa47: S-175 (studio-code/S-175) and S-176 (studio-code/S-176 plus clips). docs/word-ipa.json now has the 409 World 4 clips of W4-L1 and W4-L2
    - [ ] Mr. Scott (stage 3, Words): run S-175 (done Dec 12), then S-176 (running Dec 12), sync
    - [x] Claude: S-175 and S-176 tested (Test 88, Studio ae16243): all passed; 233 Siren Reef keys added to docs/word-ipa.json; listening page and learning card page rebuilt
    - [x] Mr. Scott (stage 4): listening check of Siren Reef done Dec 12, no wrong sounds marked
    - [x] S-177 (tested, Test 90): split nt and nch tiles in point, joint, haunt, taunt, launch; run with the World batch
    - [x] Claude (Opus, stage 2, World, Dec 12): art list (docs/ART-LIST-W4.md, Level 3), S-182 map trace, S-183 Tide Mortar, healer rule, Siren, Tide Runner (studio-code/S-183), S-184 waves and draft health (studio-code/S-184); unit 6 of 6, browser 10 of 10 at both sizes, golden plans 0 moved
    - [x] Mr. Scott (stage 5, World): banked the four W4-L3 pictures, ran S-182, S-183, S-184, synced (Studio 2ad4266, 19b5501)
    - [x] Claude (stage 6, Dec 12, Test 91): all three passed; traced roads score 0.87; final health stays Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285; rule 3 passes; kill box (World 4 level 3 of 5) wins Easy 8, Normal 8, Hard 6, Expert 4 of 8 (the Mortar joins it; without it 8, 8, 4, 0); golden plans saved, 0 moved. No Build C needed
    - [x] Mr. Scott (stage 8, Play, Dec 12): "the play was good"; the map art was a little too cartoon (drifted that way before). No mic words or kill box result reported
    - [x] Claude (stage 9, Dec 12): W4-L3 Siren Reef closed. Health stays Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285 (golden plans saved in Test 91). World 4 map style lock written (docs/ART-LIST-W4.md, AI-STUDIO.md decisions)
    - [ ] Optional, spare AI Studio time: bank the Siren Reef repaint (docs/ART-LIST-W4.md, W4-L3-A2), then run S-185 and sync; Claude checks the roads on the new picture
    - [x] W4-L4 Barnacle Wreck brief (Opus, stage 1, Dec 12, docs/BRIEF-W4-L4.md): early-merge fold road past a wreck (coverage 0.90, roads 1,950 px, shared 86%, two strong areas), Poison Fog (damage x0.7: at the planned numbers it carried Hard, gap 30), Barnacle Brute, Jelly Drifter, Mist Stalkers back (question 1), one Jelly Drifter alone first, draft health Easy 0.16, Normal 0.21, Hard 0.28, Expert 0.285, rule 3 passes (Hard 6 seeds), Golem trap wins Expert 8 of 8 (question 3), words 0 flags (four runes swapped), order bank of 48 (0 flags, 14 new clips). Tools tools/power-plan/step8w4l4/
    - [x] Mr. Scott answered (Dec 12): Mist Stalkers stay as drafted; bright yellow-green fog with bubbles; he tests the Golem trap at his play check. Water: open deep water is no-build on new maps from W4-L4 on (closed levels stay as tuned)
    - [x] Claude (stage 2, Words, Dec 12): S-186 (oo two sounds, ew, ue, ea as in head; 60 words, 24 runes, 0 flags; 7 of 7; mic fixtures unchanged; browser 5 of 5 at both sizes) and S-188 (48 orders, 0 flags, 5 of 5; 203 word clips, 18 order clips, snd:oo_book, 4 rule clips) prewritten in studio-code/. W4-L4 art list with the style lock in docs/ART-LIST-W4.md (open sea only on two thin edges)
    - [x] Mr. Scott (stage 3): ran S-186, S-187, S-188 and synced (Studio 6bd9bff, da28daf). Still to do in spare AI Studio time: bank the four W4-L4 pieces (docs/ART-LIST-W4.md, Level 4)
    - [x] Claude (Test 92, Dec 12): S-186 to S-188 passed; listening page (226 changed) and learning card page rebuilt
    - [x] Mr. Scott (stage 4): listening page done Dec 12: twow and wole wrong
    - [x] Mr. Scott: run S-188B (re-record twow and wole), sync; Claude checks only those two clips moved (Test 94: passed; Mr. Scott's ear: no wrong sounds)
    - [x] Claude (Opus, stage 2, World, Dec 13): S-197 map trace (AI Studio), S-198 Poison Fog, Barnacle Brute, Jelly Drifter, zap rule (studio-code/S-198), S-199 waves and draft health Easy 0.16, Normal 0.25, Hard 0.28, Expert 0.285 (studio-code/S-199); 6 of 6, browser 14 of 14 at both sizes, rule 3 passes
    - [x] Mr. Scott (stage 5, World): banked the four W4-L4 pictures, ran S-197 to S-199, synced (Studio 359f602, d56f7c4). Reported towers can be built on the mast, crates and rocks
    - [x] Claude (stage 6, Opus, Dec 13, Test 98): all three passed (code equals the tested copy; browser 14 of 14 at both sizes); roads shared 83 to 88% (sketch 86%); Barnacle Wreck ground traced (618 spots, game equals the rule); final health Easy 0.16, Normal 0.30, Hard 0.28, Expert 0.30; rule 3 passes (no Fog 45 to 35). S-200 prewritten (studio-code/S-200). Golem trap left to Mr. Scott's play
    - [x] Mr. Scott (stage 7, Build C): ran S-200, synced (Studio 7722e98)
    - [x] Mr. Scott (stage 8, Play): Barnacle Wreck on Normal, 10 words on the mic, three lines back. Expert done Dec 13 (Golem trap: easy first try; no Golem: lost to the last creature, would win next time)
    - [x] Claude (stage 9, Dec 13, Test 99): S-200 passed (code equals studio-code; ground 618 and 618, 0 differences; 14 of 14 at both sizes; health 91, 67, 45, 29 on the live build); golden plans saved; W4-L4 closed. Mr. Scott on Normal (about a 60% reader): easy with the Golem trap; lost twice with no Golem and no Fog on the last wave. No change
    - [ ] **Tower placement fix (Mr. Scott, Dec 12), after the S-188 sync and before the W4-L4 World prompts:** docs/PLACEMENT-FIX-PLAN.md
      - [x] Claude (Opus, Dec 12, Test 92): audit of all 20 maps (placement-check.html); S-189 (one ground rule, Basic Training, W1, W2) and S-190 (W3, W4, old colour test removed) prewritten in studio-code/ and tested (game equals the Python rule, Lab spots all legal)
      - [x] Mr. Scott: run S-189, then S-190, then sync (Studio 68420c7); placement check on the live site (Dec 12: W2-L3, W2-L5, W1-L4, W3-L1, W3-L4 notes)
      - [x] Claude (Test 93): S-189 and S-190 passed; Lab run on the new ground, 76 cells, saved in tools/placement/retune/ (health not shipped: ground fixes first)
      - [x] Claude (Opus, Dec 12): prewrite S-191, retraced ground for W2-L3 (rift ledge, Anchor rock), W1-L4 (strip by the ruin wall), W3-L1 (inside the bends, top grass; check the traced road), W3-L4 (ledge up to the cliff foot); pictures for Mr. Scott (studio-code/S-191, placement-check.html S-191 section; 84 of 84, game equals rule)
      - [x] Mr. Scott: run S-191, sync (done Dec 12, Studio f293026; Claude's Test 94 passed)
      - [ ] Mr. Scott: tap around the five spots from Dec 12 on the live site
      - [x] Claude (Sonnet, Dec 12): reran the Lab after side on Studio db7252d (76 cells, tools/placement/retune/retune_db7252d.jsonl); wrote S-192 (studio-code/S-192: 16 health lines, 39 of 76 cells move). W4-L2 decided: keep the water closed, cut health (Easy 0.25 to 0.114, Normal 0.33 to 0.218)
      - [x] Fable difficulty review done and merged (docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md, Dec 13). S-192 cancelled. Mr. Scott played Furnace Core Normal, Easy, Mirror Shoals Normal, Easy and Dawnbreak Expert (Section 6)
      - [x] Mr. Scott: run S-193 (Furnace Core Normal 0.27, Mirror Shoals Easy 0.22, bonus waves on W1-L5 and W2-L5), then S-194 (Lab robot spot repair), sync once
      - [x] Claude: test S-193 and S-194; rerun the four calibration cells on the synced build (Test 95, Studio 95f5103, Dec 13: passed, all four cells equal)
      - [x] Mr. Scott: one play of Mirror Shoals Easy at 0.22 to confirm (Dec 15: easy, as it should be)
      - [ ] Mr. Scott, if time: Siren Reef Normal (Fable play order 6)
      - [x] **Rift Locks on Easy and Normal (Claude, Opus, before any more health work):** locks keep asking for accuracy; the Forge focuses Easy words on the open locks from the first word (most recent misses first), missed words come back soon, and the Easy bar may drop a little. Target: an Easy level under 15 minutes for the weakest readers. At about 15 minutes with a lock still open, the student keeps playing (Mr. Scott, Dec 13). Prewrite as S-195 (docs/DESIGN.md 5.1)
        - Written Dec 13 (Opus): studio-code/S-195, Easy 5 of 7, focus 85% Easy and 75% Normal from the first word, missed word back after 3 words; 129 of 129, browser 12 of 12, Hard and Expert Lab identical
      - [x] Mr. Scott: run S-195, sync now (Studio 83e5000). Played Mistveil Gorge Easy at about half right: 63 words, 52%, every lock closed. His call: length does not matter, "until they get it"
      - [x] Claude: test S-195 (Test 96: code matches) and write S-196 (Easy locks 80% of the level's window)
      - [x] Mr. Scott: run S-196, sync now; check Mistveil Easy counters read 0/8
      - [x] Claude (Sonnet): test S-196 (Test 97: passed, Studio 8993f1e)
      - [ ] Claude (after S-194 and S-195): rerun Expert on all levels with the repaired robot (8 seeds) and step Hard, Normal and Easy down from Expert (Fable Section 3); Mr. Scott plays only cells outside their range
      - [ ] Later, Mr. Scott's idea to confirm: bonus waves pay from kills (Fable Section 6)
      - [ ] Later (World 2 revisit): retrace W2-L5's road so it stops crossing the rune pads (Test 92 problem 3)
    - [ ] Claude (stage 2, World, after the placement fix): W4-L4 map prompt (trace both roads; open sea no-build), Poison Fog, Barnacle Brute, Jelly Drifter, Mist Stalkers in the waves, draft waves and health (prewritten); after the S-188 sync
    - [x] W4-L5 brief (Dec 13, docs/BRIEF-W4-L5.md): W4-L5 is the World 4 boss level (Leviathan Deep); roads that never meet, Anchor in the middle, two deep bays; Net Boat, Eel Strike, Leviathan 1,600, wraiths east road only. Golem trap 0 of 8 on Expert on this map. Draft health Easy 0.06, Normal 0.10, Hard 0.09, Expert 0.11
    - [x] Mr. Scott answered the W4-L5 questions (Dec 13): wraiths visible on Easy only, Net Boat anchored, Leviathan on the east road
    - [x] W4-L5 stage 2 Words prompts (Dec 13, Sonnet): S-201 words and S-202 orders, Seal and clips written and tested, ready for Mr. Scott
    - [x] W4-L5 stage 3 Build A (Dec 13): Mr. Scott ran S-201 and S-202, synced (Studio ae13bf5); Test 100 passed both
    - [x] W4-L5 stage 4 listening page rebuilt (Dec 13): Changed only shows the 114 new clips
    - [ ] Mr. Scott: listen to the 114 new clips (Changed only, Play changed, Copy my list) and paste the list to Claude. Batched (Dec 15): he listens to several levels' clips in one sitting
    - [x] W4-L5 stage 2 (Sonnet, Dec 13): World prompts written and tested on scratch copies: S-204 creatures, S-205 Net Boat and deep water, S-203 map (AI Studio traces), S-206 waves, draft health and two-road robot (studio-code/S-204 to S-206); W4-L5 art list (A map, B Net Boat, C Eel Strike, D Pirate Wraith, E Leviathan) in docs/ART-LIST-W4.md
    - [x] W4-L5 stage 5 Build B (Dec 13): pictures banked, S-204, S-205, S-203, S-206 run, synced (Studio c231533)
    - [x] W4-L5 stage 6 Test (Dec 13, Test 101): passed; S-207 (tower ground, final health) written
    - [x] W4-L5 stage 7 Build C (Mr. Scott): ran S-207, synced (Studio 46316dc)
    - [x] Fable answer and Mr. Scott's dial tests (Dec 13, docs/fable-w4l5-expert/ANSWER.md): Expert 0.115 too easy; decision 0.20
    - [x] Claude (Dec 13): S-208 Expert 0.20, S-209 Lab Harpoon aim, S-210 his Expert win as the Lab's saved plan plus one east Lens for the robot, S-211 Lens kills on the end screen; prewritten and tested together on 46316dc
    - [x] Claude (Test 102, Dec 13): S-208 to S-212 passed on Studio 34ea773, Lens row on the end screen checked in the browser, golden plans saved for W4-L4 and W4-L5
    - [x] Smart-plan trial (Dec 13, Opus, docs/STUDIO-TESTS.md): two helper plans beat his Expert win (best about 10% more health); Expert 0.20 stands
    - [x] Mr. Scott (Dec 13): W4-L5 Normal 0.16, Hard 0.14 approved
    - [x] Mr. Scott (Dec 13): Expert is judged with a 95% reader. W4-L5 Lab at 95%: his plan reaches half the Anchor near 0.17 to 0.18 (engine estimate)
    - [x] Mr. Scott (Dec 13): W4-L5 Expert 0.18, Lab Expert reads 95%. Claude prewrote and tested S-212 (studio-code/S-212)
    - [x] Mr. Scott: ran S-208 to S-212, synced (Studio 34ea773); Normal play won at 77%, felt good, all three powers in the Final Wave
    - [x] Mr. Scott (Dec 13): W4-L5 Normal with a learning reader (50% early, fluent by the end, about 70%) felt right; Expert counted from his 0.20 dial win. He reports only problems from now on (no three lines)
    - [x] W4-L5 closed (stage 9, Test 102). World 4 complete
    - [ ] Claude, a quiet session (long background job): fresh golden sets for W2-L2 to W4-L3 on the current ground (W1-L1 to W2-L1, W4-L4, W4-L5 saved Dec 13) (about 20 minutes per World 4 cell)
    - [ ] W4-L5 stage 4 listening (Mr. Scott, parked Dec 13): Changed only list of the 114 new clips, whenever he is ready
    - [ ] W4-L5 stage 6 leftovers: Golem trap and Frost-ambush checks with Lenses; robot water spots for the Net Boat (health assumes no boat)
    - [ ] Later briefs: on maps where roads join, give leaping creatures a bigger share or use a Dec 12 map type; weaken the Golem only if a joined-road trap still wins 8 of 8. Later: pond-bridge crossings, radiation beam at W7-L3. Anchor healer dropped
    - [x] Claude (look prompt, Dec 12): S-187 makes the laser (4 to 9.6 px with a glow), the Flamethrower (a flickering cone of fire) and Flak shots (dark shell, bright trail, smoke puff) easy to see; look only. Claude read the drawing code for these three; screenshots of every tower firing come with the S-187 test
    - [ ] Mr. Scott, when convenient: listen to the Saltglass Shore section on the listening page (never on the page before Dec 11)
    - [x] W3-L5 and W3-L6 World batches: Storm Flak and Firestorm show locked, "Opens in World 4" (reward upgrades, Dec 9; Tests 75 and 80)
    - [x] W3-L5 brief (Opus, Dec 9, docs/BRIEF-W3-L5.md): map sketched and scored (coverage 0.95, 2,153 px), Flak, Storm Hawk and Ice Gargoyle numbers from the locked plan, seven waves designed on the robot (49% fliers), draft health, rule 3 passes on 16 seeds. Tools tools/power-plan/step6/
    - [x] Mr. Scott answered (Dec 9): keep the Wave 7 hawk finale; build battle orders with W3-L5 as written (48 orders)
    - [x] Mr. Scott: run S-143 (map; also fixes Stormspire Keep's picture, Test 73 problem 1) and sync (Studio 5f7a76a)
    - [x] Claude (Dec 10): prewrite S-144 (Flak air-only rule, Storm Flak lock, Storm Hawk, Ice Gargoyle, sprites, intel, Lab lockedSpecs on real levels): studio-code/S-144, Test 74
    - [x] Claude (Dec 10): prewrite S-145 (waves, health, rule 3) on the sketched road: studio-code/S-145. On hold for the trace
    - [x] Claude (Dec 10, Test 75): trace checked (coverage 0.99); S-145 rechecked on the traced road, Hard 0.27 to 0.275, rule 3 passes on 16 seeds
    - [x] Claude (Dec 10): prewrite S-146 battle orders (48 orders, tap the missing word, 3 a battle, Lab pay; 8 new clips): studio-code/S-146
    - [x] Mr. Scott: run S-144, then S-146, sync (Studio 4a2a72c); Claude tested them (Test 75, passed)
    - [x] Mr. Scott: run S-145 and sync (Studio 169eaa7)
    - [x] Claude: test S-145 (Test 76, passed; golden plans saved)
    - [x] Mr. Scott played The Silver Crown (Dec 10): felt ok, Flak helped, battle order cards fine. Mic words fine (every miss was his own reading); "scrape" has no click
    - [x] Close W3-L5 (stage 9, Test 76).
    - [x] Claude (Dec 10): S-147 prewritten (mic end-of-speech line follows room noise; Mr. Scott's TV test found 3 to 5 second waits): studio-code/S-147
    - [x] Mr. Scott: run S-147 and sync (Studio c5b1b93). Claude tested it (Test 77, passed)
    - [x] Mr. Scott: S-147 by hand (Dec 10: mic check ok): TV on, 5 mic words after the first; TV off, same
    - [x] Mr. Scott's decision (Dec 10): crystal limit of 1,000. Claude: Lab check on all 64 cells (Normal to Expert under 1,000; Easy best plans pass it late, numbers unchanged with the limit on), S-148 prewritten (studio-code/S-148)
    - [x] Mr. Scott: ran S-148 and synced (Studio 7f01bb1). Claude tested it (Test 78, passed)
    - [x] W3-L6 Stormspire Keep brief (Opus, stage 1, Dec 10, docs/BRIEF-W3-L6.md): map K5 (coverage 0.94), Flamethrower, Frost Witch, Frostfang Wyrm (1,400, torn wing), seven waves (16% fliers), draft health, rule 3 on 8 seeds, Rift Seal plan, order bank of 47. Tools tools/power-plan/step7/
    - [x] Mr. Scott answered (Dec 10): boss once, Iron Warden unchanged; students see WCPM with baseline and progress
    - [x] Mr. Scott (Dec 10): keep Frost Breath
    - [x] Claude (stage 2, Dec 10): S-149 to S-154 prewritten and tested (the tower and boss prompt split into S-152 and S-152B)
    - [x] Mr. Scott ran S-149 to S-154 and synced (Studio c2dbbf3). Seal read aloud said "The checker is not answering" (Test 79): the preview's relay had no sentence route
    - [x] Mr. Scott: ran S-155 and synced (Studio da2a8ca); the Seal read aloud worked
    - [x] Claude (stage 6, Dec 10, Test 80): all eight prompts passed; traced road 0.99; health final as drafted (Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22); 16-seed rule 3 passes (Rail gap 10 on Hard, on the line); listening page rebuilt
    - [x] Mr. Scott (stage 8, Dec 10: passed; "good for now, may change across the board once kids play it"): play Stormspire Keep on Normal and Expert, Seal aloud and Tap only, 10 mic words, listening page "Changed only" (20 words); three lines back
    - [x] Mr. Scott: run S-156 (housekeeping) and sync (Studio 91ffe26); Claude checked it (passed, Dec 10)
    - [x] Mr. Scott: run S-157 (new Frostfang Wyrm sprite, a four-legged ice dragon, drawn 144 tall, title FROSTFANG WYRM) and S-158 (World 3 creature drawn heights), then sync (Studio a0c78c9). The first sprite looked like a seahorse and the bar said THORNKING (Mr. Scott, Dec 10)
    - [x] Claude: test S-157 and S-158; close W3-L6 (stage 9). Done Dec 10, Test 81: both passed; golden plans saved
    - [ ] Watch in play: is the Flamethrower worth buying (random plans do better without it in the Lab; best plans lean on it)
    - [ ] Small, for a later cosmetic pass: the Seal offer line uses the computer voice; "Words right" and "First read" lines are in a small fixed-width font
    - [ ] Spanish teacher: new lines in `docs/spanish-review/New lines Dec 10.md` (Flamethrower, Frost Witch, Wyrm, Rift Seal)
  - [x] Mr. Scott plays Skyreach Bridge once on Normal (Dec 10: covered by later play): do the hounds and wyverns feel fair, and does the foam feel useful
  - [ ] Cosmetic (Mr. Scott to AI Studio directly): Loadout button covers the end of the Fire Foam Tower card at 1366 wide
- [x] W3-L4 Mistveil Gorge (closed Dec 10, Test 81): contrast pairs, Sentinel Lens, Mist Stalker (camo), Avalanche Ram
  - [x] Mr. Scott chose Option A (Dec 7): build it now with Power Plan numbers to playtest the new balance before the plan locks
  - [x] Mr. Scott: run S-135 (map) and sync now (Studio ff62a62; Claude checked the road and no-build zones)
  - [x] Claude: S-134 (game code), S-136 (Lab camo) and S-137 (waves and balance, designed on the robot over 4 rolls) prewritten and tested (Dec 7)
  - [x] Mr. Scott: run S-134, S-136, S-137; sync (Studio eee5484, one commit; every file equals studio-code). Played Expert (Dec 7): lost twice, close to winning, "pretty close to where I want it"; nothing unfair
  - [x] Full test at both screen sizes, golden plans and close the level (stage 9): closed Dec 10, Test 81 (listening page check done by Mr. Scott)
- [x] W3-L5 The Silver Crown (closed Dec 10, Test 76): mixed silent e with soft c and g and skipped blends, Flak Cannon, Storm Hawk, Ice Gargoyle
- [x] W3-L6 Stormspire Keep, World 3 boss (closed Dec 10, Test 81): Flamethrower defender (Mr. Scott, Dec 2); boss creature and map planned after Level 5
  - [x] Word list and prompts written with prewritten code (Dec 6): S-119 (code), S-120 (61 words, 23 runes, 115 clips; draft name Stormspire Keep, id w3-l6)
  - [x] Name confirmed: Stormspire Keep (Mr. Scott, Dec 6)
  - [x] Mr. Scott ran S-123, S-119 and S-120 and synced (Studio c36f203, Dec 7); quick check passed (list matches word for word, 115 clips present, tile keys right)
  - [x] Claude runs the full browser test of S-123, S-119 and S-120 (passed, Test 63, Dec 7)

- [x] Fire foam tower placed in W3-L3 (plan, Dec 2); final numbers set on the robot before its prompt
- [x] Claude picks the reading skills for World 3 Levels 4 and 5 and Worlds 4 to 8 and writes checked candidate pools (Opus, Dec 6, docs/WORD-PLAN.md). Each level's final list and tap choices still come with its word-list prompt
- [x] Plan the World 2 patterns the Studio build skipped (Dec 6): ng, nk, tch, floss and end blends in W3-L4; three-letter blends and the other start blends in W3-L5

## Features still to come

- [ ] **Robot voice mic test: run it when every level's words are built** (Mr. Scott, Dec 17). Remind Mr. Scott as soon as the last world's words are synced. The Dec 17 pilot worked (tools/robot-voice-test/README.md): the mic accepts some wrong readings (job for jab, flarth for flerth) and refuses some right ones (th, ng and tch endings, clipped first sounds; his 48-row mic list of Dec 17). Steps then: count the risky words, tell him whether the free Azure plan covers it, run the test, fix the mic rules in one batch of prompts. No mic rule prompts before that run.

- [x] S-67 win badges by difficulty on the title page level cards (passed, Test 41)
- [ ] Level report (Mr. Scott, Dec 5; full plan in docs/LEVEL-REPORT.md): after every win or loss, before the cutscene, a short report with kills per weapon ("Kills", "Slow", "Stop") and what got past; Hide report button (default on, saved) and Show level report button; weapon Totals in the side panel; tap a tower for its kills. Mockups approved Dec 5 (Design canvas "Rift Runners Wave Report Mockups"). Display only, no balance change
  - [x] S-90, S-91, S-92 tested and passed (Test 60, Dec 6)
  - [x] Mr. Scott runs S-123 (Next, Map and Play again pinned to the bottom of the report; passed, Test 63)
  - [x] Slow and Stop rows stay ranked with Kills as built (Mr. Scott, Dec 6)
- [ ] Save check (Mr. Scott, Dec 5): run S-93 (AI Studio reports where and how progress is saved, no changes). Then, with the student Chromebook login: play one level, sign out, sign back in, and confirm progress and weapon totals are still there. If progress is lost, plan a cloud save (also needed for progress across devices)
- [ ] Later, maybe: painted world map per world (mockups/World-map-mockup.png), reading the same save data as S-67; needs one Gemini map painting per world

- [ ] Spanish supports review (Dec 7; report in `reports/Emergent bilingual supports review.md`; decisions in DESIGN.md section 8). Mr. Scott decided Dec 7: the student controls the supports; students are a blend of all three kinds; the school is in Texas.
  - [ ] Mr. Scott: give the Spanish teacher `docs/spanish-review/Spanish review sheet.xlsx` and attach the filled sheet to a Claude session when it comes back
  - [x] Opus: tap check prompt with prewritten code: S-128 written Dec 7 (taught sh, ch, tch, th; short a/o and i/e anywhere, not before m or n)
  - [x] First-launch language question, neutral preset name, each switch separate: S-129 written Dec 7; S-128 and S-129 synced and passed (Test 66)
  - [x] (S-130, written Dec 7) Teacher note prompt: tap check counts (already kept in the Forge stats), "emergent bilingual" wording, counts worded for LPAC and ARD; put the results screen's Teacher / IEP Note box and the Settings Teacher Progress section behind the teacher lock; rename the support list items (no "Spanish L1"); Forge button +18 during a first-try tap check (Test 65 problem 1, Test 66 problems 1, 2 and 4)
  - [x] Small prompt: show the Forge speech score detail line only in Teacher Mode (Test 65, problem 2): S-131, written Dec 7
  - [x] Add the S-129 Spanish lines (question, buttons, "Ayuda en español") to the Spanish teacher's review (Dec 7: `docs/spanish-review/New lines Dec 7.md`, with the S-132 lines)
  - [ ] Mr. Scott: give the Spanish teacher `docs/spanish-review/New lines Dec 7.md` with the sheet (15 short lines)
  - [ ] Later, maybe: name which sound the Spanish voice fit accepted in the teacher note (review report, "Teacher note counts")
  - [x] Spanish line under miss coaching and neutral miss wording: S-132 written (Dec 7, studio-code/S-132). Tap after two spoken tries at full pay not built (decision in DESIGN.md section 8)
  - [ ] After the review comes back: corrections prompt (meanings, cognate tags, one Spanish name per game term, remove the "Load MP4" line), then record Spanish meanings and tips
  - [ ] When the Chromebook arrives: turn on Español, tap a Spanish meaning, and report whether a Spanish voice plays
  - [ ] Pictures for concrete words (Mr. Scott makes the art in AI Studio or Gemini)
  - [ ] Voice fit: cover dropped final consonants; count Spanish fits apart from personal voice profiles in the teacher note
- [ ] Mic lessons from the old build (warm mic, pin and pen, runes Azure cannot judge, such as "baf" and "pid")
- [x] IT Stage 1 prompts written with prewritten code (Dec 6; S-121 and S-122 run, synced and passed, Test 63, Dec 7): S-121 (Tap only mode, no microphone) and S-122 (safer teacher code change). Mr. Scott confirmed the decisions Dec 6 (tap only OFF by default, changed later Dec 6: the mic stays on and a teacher turns it off if IT asks; no in-game code reset; Builder code off once a custom code is set). Run S-121 first, then S-122. Address check done: today's only extra address is one /health call to the speech worker at page load
- [ ] IT proposal (docs/IT-PROPOSAL.md, Dec 6): before it goes to IT, a teacher-locked Stage 1 setting (speak buttons hidden, no speech worker check), a changeable teacher lock code, Mr. Scott's call on the Chrome backup engine, and a live browser check of the addresses
  - [x] Stage 1 setting, changeable teacher code and the address check done (S-121, S-122, Test 63: with Tap only on, the game reaches only its own address and Google Fonts). Left: Mr. Scott's call on the Chrome backup engine
- [ ] Dashboards (plan in docs/IT-PROPOSAL.md, Dec 6): on-device teacher report first, then Google Sheet reports and an admin totals sheet once the district approves
  - [x] Teacher report brainstorm (Dec 13, docs/TEACHER-REPORT.md): Mr. Scott goes ahead now; mic on at home, codes only, 3 to 5 students first; his work account offers "Anyone" for Apps Script
  - [x] Opus (Dec 13): record format, Rift Scan design and text (docs/RIFT-SCAN.md), Sheet script and setup steps, sheet-check.html, S-217 prewritten and tested (studio-code/S-217), S-218 written
  - [x] Mr. Scott (Dec 13): work account Sheet check works signed in to the district; Error 404 from incognito and his personal account (outsiders blocked)
  - [x] Mr. Scott (Dec 13): work account Sheet "Rift Runners Teacher Data" set to Anyone takes records from an incognito window (both send paths). "Anyone" proven
  - [x] S-216 to S-218 synced (Studio f879013) and passed (Test 104, Dec 13)
  - [x] Next batch written (Dec 13): S-219 (Rift Scan logic prewritten, 69 of 69, plus 12 word clips), S-220 (Rift Scan screen, 10 voice lines), S-221 (work Sheet address, prewritten, 10 of 10). Signed-in send not needed: Anyone works
  - [x] Mr. Scott runs S-219, S-220, S-221; Claude tests the batch (Test 105, Studio 119cc20: one rank 2, the first S-219 file was copied)
  - [x] Listening page rebuild after S-219 syncs (the 12 scan clips, Dec 13)
  - [x] Batch 3 written (Dec 13): S-222 (prewritten: first scan per student code, End scan takes back a teacher scan; 20 of 20, browser 106 of 106) and S-223 (story screen fits 1093 x 614, punctuation on its word)
  - [x] Mr. Scott ran S-222 and S-223, synced (Studio 4026d4c); Claude tested them (Test 106, Dec 13): 106 of 106 and layout 160 of 160, no rank 1 or 2 problem
  - [x] S-224 written (Dec 13): scroll cue for the story box (Test 106 problem 1, rank 3)
  - [x] S-225 written (Dec 13, Mr. Scott asked): Teacher Mode Pause sending / Resume sending, per device (prewritten studio-code/S-225, 15 of 15)
  - [x] Mr. Scott ran S-224 and S-225, synced (Studio 95d4557); Claude tested them (Test 107, Dec 13): s224_225 82 of 82 and 103 of 103, no rank 1 or 2
  - [x] S-226 written (Dec 13): visible scrollbar and larger More below (Test 107 problem 1, rank 3)
  - [x] Mr. Scott runs S-226 (sync now); passed, Test 108 (Studio 7dd3418, bar 10 px at 13.4 to 1, cue 14 px)
  - [ ] The first 3 to 5 students start
  - [x] W5-L1 brief (stage 1, Opus, Dec 15): docs/BRIEF-W5-L1.md, orders, World 5 art list
  - [x] Mr. Scott answered the three W5-L1 questions (Dec 15: yes to all three)
  - [x] Mr. Scott paints the W5-L1 map (1b); Claude traces it and reruns the numbers (Dec 15: traced, new draft health 0.08, 0.17, 0.24, 0.28; brief section 1b)
  - [x] W5-L1 stage 2 prewrite (Dec 15): rule 3 on the Tesla fixed in the waves (11 to 13 points under, was 22); health 0.08, 0.17, 0.26, 0.29 from the smart plans; three batches written and prewritten (S-233 to S-239; brief section 1c)
  - [x] W5-L1 stage 3: Mr. Scott ran the Words batch (S-233, S-234), synced (Studio 1f0bd4c); Claude checked (Test 112): files equal studio-code, s233 7 of 7, s234 8 of 8 with CLIPS=1
  - [x] W5-L1 stage 4a: Claude rebuilt the listening page (242 under Changed only) and the learning card page (37 lines, 5 worlds; test_page ALL PASS at both sizes)
  - [x] W5-L1 stage 4b: Mr. Scott listened (Dec 15): 15 clips wrong across older levels; S-240 re-records them
  - [x] W5-L1 stage 5: Mr. Scott ran the World batch (S-235 to S-238), synced (Studio 6a510fe)
  - [x] W5-L1 stage 6 (Test 113, Dec 15): files equal studio-code (engine: looks only), 9 of 9, browser 14 and 22 at both sizes, smart plans unchanged, rule 3 Tesla 14 under, too strong alone kept, placement section added
  - [x] W5-L1 stage 7: Mr. Scott ran S-240, S-241, S-239 and synced; Claude checked (Test 114, Studio d5863cc)
  - [x] Upgrade looks (Test 113b): S-242 to S-245 ran (Studio d5863cc); Mr. Scott checked the looks by hand ("looked great"; Claude took no screenshots)
  - [x] W5-L1 stage 8: Mr. Scott's play check (Dec 15): nothing wrong
  - [x] W5-L1 stage 9 closed (Dec 15, Test 115): golden set saved on Studio a10568b; World 4 map repaint moved 0 golden plans
  - [x] W5-L2 brief (stage 1, Opus, Dec 15): docs/BRIEF-W5-L2.md, orders and scout reports (docs/W5-L2-ORDERS.md), art list Level 2, DESIGN.md 23
  - [x] Mr. Scott answered the three W5-L2 questions (Dec 15): one road; rename to Spark Mite; words only on the scout report
  - [x] Mr. Scott paints the W5-L2 map (1b, art W5-L2-A) and syncs; Claude traces it and reruns the numbers (Dec 15, Opus: brief section 1b; health 0.16, 0.22, 0.34, 0.34)
  - [x] W5-L2 stage 2 (Dec 15, Sonnet): code prewritten and tested on the traced map (S-246 to S-251); Fixes batch waits for the stage 6 test
  - [x] W5-L2 stage 3: Mr. Scott ran S-246 to S-251 and S-247B; Claude checked (Dec 16, Test 116)
  - [x] W5-L2 stage 4: listening list in (Dec 16: grirn wrong, re-recorded in S-259)
  - [x] W5-L2 stage 7: S-252 (scout card button) plus re-records (S-259: grirn, war); in and tested, Test 121 (Dec 17); Mr. Scott still listens to the two clips
  - [x] W5-L2 stages 8 and 9: play passed (Dec 16); **closed Dec 17** at Mr. Scott's word; golden set tools/studio-tests/golden_409fc2f_w5l2.json
- [x] W5-L3 brief (stage 1, Opus, Dec 16): docs/BRIEF-W5-L3.md, orders and scout reports (docs/W5-L3-ORDERS.md), art list Level 3, DESIGN.md 24
  - [x] Mr. Scott answered the three W5-L3 questions (Dec 16): two roads into one; rename to Smoke Shade; camo on Normal
  - [x] Mr. Scott paints the W5-L3 map (1b, art W5-L3-A) and syncs; Claude traces it and reruns the numbers (Dec 16, Opus: brief section 1b; health 0.12, 0.22, 0.25, 0.27)
  - [x] W5-L3 sprites banked (W5-L3-B to D) (Dec 16, Studio d79e5bf; checked against the art list)
  - [x] W5-L3 stage 2 (Sonnet): prewrite and test the code on the traced map (Words, World batches) (Dec 16: S-253 to S-257)
  - [x] W5-L3 stage 3 (Build A): Mr. Scott runs S-253, then S-254 (clips), syncs (Dec 16)
  - [x] W5-L3 stage 4: listening list in (Dec 16: war wrong, re-recorded in S-259)
  - [x] W5-L3 stage 5 (Build B): S-255, S-256, S-257, sync after S-257 (Dec 16)
  - [x] W5-L3 stages 6 to 9: tested (Test 118), fixes in (Test 121), **closed Dec 17** at Mr. Scott's word; golden set tools/studio-tests/golden_409fc2f_w5l3.json
  - [ ] Christmas break, Mr. Scott, at his own pace: the mic test page (rebuilt Dec 17 from Studio 409fc2f, World 5 levels in); grirn and war by ear on the listening page; the six new rule cards on the learning card page
  - [x] Rift Scan placement decided (Mr. Scott, Dec 17): three short pieces, one after each of World 1 Levels 1, 2 and 3 (docs/RIFT-SCAN.md)
  - [x] Rift Scan in three pieces: logic and screen prewritten and tested (Dec 17, studio-code/S-261, S-262; 79 of 79 unit, 74 of 74 browser at both sizes); prompts S-261 to S-263 written
  - [x] Mr. Scott ran S-261, S-262, S-263 and synced (Studio e9dde1c); Test 122 passed (74 of 74 at both sizes)
  - [x] Decided (Mr. Scott, Dec 17): only two scans, the baseline and one end scan, the same test; fluency in between from the Rift Seals
  - [x] Mr. Scott ran S-264 and S-265 and synced (Studio c44eb54); Test 123 passed
  - [ ] Later: the final world's boss goes in SCAN_AFTER_BOSSES when it is built (the end scan); until then the teacher gives it
  - [x] W5-L4 brief (stage 1, Opus, Dec 17): reading, tower, creatures, map sketch (approved), charge rule in the Lab, waves, draft health 0.06 / 0.07 / 0.10 / 0.11, smart plans, rule 3, 48 orders, six scout reports, card text, art list
  - [x] W5-L4 question 1 answered (Mr. Scott, Dec 17): no first-battle tip
  - [x] W5-L4 stage 1b (Dec 17, Opus): map synced (Studio 0ae08ce), S-shaped roads kept, traced (1,299 spots); health Easy 0.06, Normal 0.09, Hard 0.12, Expert 0.13; plan A 8 of 8 on Expert (Anchor 18); rule 3 passes
  - [x] W5-L4 sprites banked: Shock Trap, Rock Charger, Ember Hound (Dec 17)
  - [x] W5-L4 stage 2 (Sonnet, Dec 17): code prewritten and tested (studio-code/S-266, S-268 to S-271), prompts S-266 to S-271 written
  - [x] W5-L4 stage 3 (Mr. Scott): S-266 and S-267 run and synced; Test 124 passed
  - [ ] W5-L4 stage 4 (Mr. Scott): listening page, Changed only
  - [x] W5-L4 stage 5 (Mr. Scott): S-268, S-270, S-271 run and synced
  - [x] W5-L4 stage 6 (Sonnet, Dec 17): Test 125 passed
  - [x] W5-L4 stage 7 (Mr. Scott): run S-272 (Anchor count badge), sync; Test 126 passed (Studio 3540788, Dec 17)
  - [x] W5-L4 stage 8 (Mr. Scott; played again Dec 18 after S-284, "not bad", no problems): play Normal and Expert, 10 words on the mic. Expert played Dec 17: too easy, 130% health felt right; Shock Trap did not stop the charge; trap stun looked like ice (Test 127)
  - [x] W5-L4 fixes (Mr. Scott ran S-273 to S-275; passed Test 128, Dec 17)
  - [x] Trap retune (Opus, Dec 18, Test 132): road traps held Charger Ridge alone (his layout 10 of 10 on Expert, Shock Trap 69% of damage). Prewritten S-284 (hounds leap traps, Shock Trap damage 18%, trap power 0.5 for Spike Pit and Fog on W5-L4 and W5-L5, Expert 0.14 and 0.20) and S-285 (the hop, look only). Ground-hold check added to docs/LEVEL-WORKFLOW.md and passes on both levels
  - [x] Mr. Scott: ran S-283, S-284 and S-285 and synced (Studio fe5bebc); all pass (Test 133, Dec 18); he played both levels and they feel good
  - [x] W5-L4 and W5-L5 closed (Dec 18, Test 133); golden sets saved on fe5bebc. World 5 complete
  - [ ] Mr. Scott: run S-286 with the next batch (one old line in the Studio BUILD.md)
  - [ ] After World 5: remind Mr. Scott to test the learning cards as a batch (rebuild the learning card page first)
  - [ ] Claude after the sync: test S-284 and S-285 (their CLAUDE TESTS AFTER lists)
  - [x] W5-L5 brief (stage 1, Opus, Dec 17): docs/BRIEF-W5-L5.md. Spiral map out of the forge (coverage 1.06), Plasma Cannon as a blast, Fire Elemental, the Ashfall Titan with Eruption, waves, draft health 0.11 / 0.19 / 0.19 / 0.19, smart plan A 8 of 8 on Expert, locks by sound, pool from W5-L1 to L4 (0 flags), 40 orders, scout reports, Seal (0 flags), art list
  - [x] W5-L5 questions answered (Mr. Scott, Dec 17): rift in the middle is fine; the slam also freezes nearby towers for 2 s. Expert draft 0.18 (plan A 8 of 8, Anchor 15.5)
  - [x] W5-L5 stage 1b: map banked and synced (Dec 17, Studio 60ffa0c); traced (1,297 spots), health 0.11 / 0.23 / 0.19 / 0.19, plan A 8 of 8 on Expert (Anchor 14.6), plan B written (BRIEF-W5-L5 section 1b)
  - [x] W5-L5 stage 2 (Sonnet, Dec 17): code prewritten and tested (studio-code/S-276, S-277, S-279, S-280), prompts S-276 to S-281 written
  - [x] W5-L5 stage 3 (Mr. Scott, Dec 17): S-276 to S-278 run and synced, passed (Test 129, Studio c0b7be1)
  - [ ] W5-L5 stage 4 (Mr. Scott): listening page, Changed only
  - [x] W5-L5 stage 5 (Mr. Scott, Dec 17): S-279 to S-281 run and synced
  - [x] W5-L5 stage 6 (Sonnet, Dec 17): Test 130 passed (Studio 2124dab)
  - [x] W5-L5 stage 7 (Mr. Scott, Dec 17): S-282 run and synced, passed (Test 131, Studio b6c337d); look once for the white patch
  - [x] World 6 gate (Opus, Dec 17): Power Plan locked (Dec 9); W6-L1 pool rewritten at made-up word share 0.15 and checked (0 flags); World 6 art list started (docs/ART-LIST-W6.md)
  - [x] W6-L1 brief (stage 1, Opus, Dec 17): docs/BRIEF-W6-L1.md. Floating docks in open sky (coverage 1.05), Drone Bay (drones zap), Sky Glider, Hover Bot, waves with an Easy list, draft health 0.12 / 0.19 / 0.24 / 0.22, plan A 8 of 8 on Expert (Anchor 16.5), rule 3 passes, Golem trap loses Hard and Expert, syllable tiles designed, 48 orders, six scout reports (sequence), card text (0 flags)
  - [x] W6-L1 questions answered (Mr. Scott, Dec 18): yes to both picks, visible drones and a map that is mostly open sky
  - [x] W6-L1 map painted and synced (Studio c21d8d8, Dec 18)
  - [x] W6-L1 stage 1b (Opus, Dec 18): map traced (BRIEF-W6-L1 section 1b). Painting follows the sketch, 131 tower spots on the docks, health 0.12 / 0.20 / 0.24 / 0.22 (only Normal moved), plan A Expert 8 of 8 (Anchor 17.1), rule 3 passes, Golem trap and "One of each" lose Hard and Expert
  - [x] W6-L1 stage 2, Words batch (Opus, Dec 18): S-287 (prewritten: World 6, words, syllable tiles, split mark, Slow blend, rule cards, two-part speech, runes tap only), S-288 and S-289 (316 clips, 2 rule lines). Unit 10 of 10, browser 13 of 13 at both sizes, mic replay no change, 0 word flags
    - [x] Re-run W6-L1 health with the new Shock Trap (Dec 18): health unchanged 0.12 / 0.20 / 0.24 / 0.22, new plan A (smart/A_s2.json) Expert 8 of 8 Anchor 19.4, ground-hold check passes at full power (no trapPower), rule 3 passes (Golem 11.5 under, watch)
  - [x] Mr. Scott runs S-286 to S-289 and syncs (Studio 0d272ff, Dec 18); Claude tested them (Test 135): pass, one rank 2 fixed by S-290
  - [x] W6-L1 stage 2, World batch (Opus, Dec 18, Test 134): S-290 (Drone Bay, Sky Glider, Hover Bot, contact choice fix), S-291 (map, ground, waves, health), S-292 (orders, scout reports with their own questions) prewritten and tested; S-293 (clips bot, crash, blow) and S-294 (looks) written. Unit 7 of 7, browser 29 of 29 at both sizes, Lab on the built level equals stage 2
  - [x] Mr. Scott ran S-290 to S-294 and synced (Studio e88f2d6, Dec 18)
  - [x] W6-L1 stage 6 (Claude, Dec 18, Test 136): passes; watch the edge rifts, Drone Bay use, Golem rule 3
  - [x] Rocket Launcher: Swarm Rockets sent one rocket (Mr. Scott, Dec 18); fix prewritten and tested: S-296
  - [x] Mr. Scott ran S-295 and S-296 and synced (Studio 43f93f1); Claude tested them (Test 137, Dec 18) and rebuilt the listening page (jorth under Changed only)
  - [ ] Mr. Scott: listen to jorth on the listening page (Changed only), if not done yet
  - [x] W6-L1 stage 8 and 9: Mr. Scott closed Skyport Docks (Dec 19). Golden set saved (tools/studio-tests/golden_c77e4ae_w6l1.json)
  - [x] W6-L2 brief (stage 1, Opus, Dec 19): docs/BRIEF-W6-L2.md. Hangar floor with three open pits and one runway (coverage 1.05), Sonic Cannon (road defender, slow and push), Jet Trooper, Riot Mech, pool rewritten at made-up word share 0.15 (64 words, 12 runes, 0 flags), draft health 0.20 / 0.26 / 0.42 / 0.42, rule 3 and ground-hold pass, 48 orders and 6 scout reports (0 flags), scout report bonus pay set, art list Level 2 written
  - [x] W6-L2 questions answered (Mr. Scott, Dec 19): yes to all three (map as sketched, Sonic Cannon on the road with rings of sound, two scout report counts in the record)
  - [x] Mr. Scott: paint map W6-L2-A (docs/ART-LIST-W6.md), then sync (Studio a0a78ae, Dec 19)
  - [x] W6-L2 stage 1b (Claude, Opus, Dec 19): map follows the sketch, traced (998 legal spots, docs/W6-L2-map-traced.jpg); health unchanged 0.20 / 0.26 / 0.42 / 0.42; rule 3 passes (Sonic Cannon 3 under, watch closed); ground-hold passes; new watch: Tesla alone wins Hard 6 of 8 (kept, as on W5-L1). docs/BRIEF-W6-L2.md section 1b
  - [x] Mr. Scott, spare AI Studio time: bank the three W6-L2 sprites (Sonic Cannon, Jet Trooper, Riot Mech) (Studio a0a78ae, all match)
  - [x] W6-L2 stage 2 (Claude, Opus, Dec 19): S-302 to S-310 in docs/STUDIO-PROMPTS.md; studio-code/S-302, S-303, S-306, S-307, S-308 tested on a scratch copy of a0a78ae (browser 42 of 42 at both sizes, Lab on the built level plan A Expert 8 of 8, older levels unchanged). docs/BRIEF-W6-L2.md section 13b
  - [x] Mr. Scott: run S-302 (sync); S-303, S-304 (sync), S-305 (sync) (Studio 19f5337, Dec 19)
  - [x] W6-L2 stage 4, Claude's part (Dec 19, Test 140): Words batch passes, IPA drafts merged, listening page and learning card page rebuilt
  - [ ] Mr. Scott: listen (listening page, Changed only, now 329 with the 12 S-309 clips) and check the four new learning cards
  - [x] Mr. Scott: run S-306, S-307, S-308, S-309 (sync), S-310 (sync) (Studio 157c4c2, Dec 19)
  - [x] W6-L2 stage 6 (Claude, Dec 19, Test 141): World batch passes (code equals studio-code, browser 42 of 42 at both sizes, Lab plan A Expert 8 of 8, older levels unchanged); listening page rebuilt (329 under Changed only); one rank 2: Anchor badge under the Locks bar, S-311 prewritten
  - [x] Mr. Scott: run S-311, sync (stage 7) (Studio 6ead68e, Dec 19; Test 142 passes)
  - [x] W6-L2 stage 8: Mr. Scott played Hangar Nine on Hard and Expert, "play was good" (Dec 19)
  - [x] W6-L2 stage 9 (Claude, Dec 19, Test 142): closed; golden set saved (golden_6ead68e_w6l2.json); Skyport Docks and Titan Forge golden 0 moved
  - [x] W6-L3 Cloud Deck brief (stage 1, Claude, Opus, Dec 19): docs/BRIEF-W6-L3.md. Ring map sketched (0.92); Radar Tower, Cloud Ray, Storm Mech at planned numbers; pool 64 words and 12 runes, 0 flags; 48 orders and 6 scout reports, 0 flags; draft health 0.20 / 0.30 / 0.32 / 0.30; rule 3 and ground-hold pass; art list Level 3 written
  - [x] Mr. Scott: answer the three Cloud Deck questions (brief, section 13): yes to all three (Dec 20; brief section 14)
  - [x] Mr. Scott: paint the Cloud Deck map (docs/ART-LIST-W6.md, W6-L3-A) and sync; the three sprites (W6-L3-B to D) banked in the same sync (Studio db307c4)
  - [x] W6-L3 stage 1b (Claude, Opus, Dec 20): map traced (follows the sketch, no redo, 1,100 spots, docs/W6-L3-map-traced.jpg); health unchanged 0.20 / 0.30 / 0.32 / 0.30, robot in band on all four; plan A Expert 8 of 8 Anchor 20; second style plan C (Tesla, Cryo, Flak) Expert 7 of 8, Hard 8 of 8; rule 3 passes (worst 4 under); ground-hold passes at full trap power; Test Plans at Normal 0.30 run (camo gate holds). Brief section 1b
  - [x] W6-L3 stage 2 (Claude, Opus, Dec 20): nine prompts S-312 to S-320; S-312, S-313, S-316, S-317, S-318 prewritten (studio-code); humble replaces rumble; browser 32 of 32 at both sizes; Lab on the built level equals stage 1b; golden plans 0 moved. Brief section 13b
  - [x] Mr. Scott: run the Code batch S-312, Sync now (Studio 9b88231)
  - [x] Mr. Scott: run the Words batch S-313, S-314 (Sync now), S-315 (Sync now); tell Claude (Studio c5eee7d)
  - [x] W6-L3 stage 4 (Claude, Dec 20, Test 143): Words batch passes; listening page (Cloud Deck section and parts section) and learning card page rebuilt
  - [x] Mr. Scott: learning card check (Dec 20): 54 OK, rule.ear.v1 Fix timing (S-321 trims its silent end)
  - [x] Mr. Scott: run S-321 (one number), synced with S-322 and S-323 (Studio ee5a73d)
  - [x] Mr. Scott: listen (Changed only, 547 clips with Hangar Nine's) and send Copy my list (Dec 20: 31 wrong, 22 Hangar Nine and 9 Cloud Deck; Test 144)
  - [x] Mr. Scott: run the World batch S-316, S-317, S-318, S-319 (Sync now), S-320 (Sync now); tell Claude (Studio 0989016, 331ad25)
  - [x] W6-L3 stage 6 (Claude, Dec 20, Test 144): World batch passes (code match, browser 32 of 32, looks 10 of 10, Lab equals stage 2, golden 0 moved); two rank 2: S-319's five clips are not in the sound file, and 31 clips from the listening list (embty replaced by emply)
  - [x] Mr. Scott: run the Fixes batch S-322, S-323 (Sync now), S-324 (Sync now); tell Claude (Studio ee5a73d, 08937e4)
  - [x] W6-L3 stage 7 check (Claude, Dec 20, Test 145): exactly the 36 clips moved, the sound file changed and holds every clip, S-322 equals studio-code, browser 32 of 32; listening page rebuilt with the 36 under Changed only
  - [x] Mr. Scott: listen to the 36 (Changed only) and the ear card (Dec 20: ear card OK; 6 still wrong: twentigh, dirtigh, sixtigh, windigh, fiftigh and the empty row)
  - [x] W6-L3 stage 8 (Mr. Scott, Dec 20): played Normal and Expert with the mic; the game test passed
  - [x] W6-L3 stage 9 (Claude, Dec 20, Test 146): closed on play; golden set saved (golden_08937e4_w6l3.json); w6-l2 and w6-l1 golden 0 moved; S-325 written (6 clips from hint spellings)
  - [x] Mr. Scott: run S-325, Sync now (Studio 2465d63)
  - [x] Claude: check S-325 and rebuild the listening page (Test 147: 6 under Changed only, the "igh" takes end in "eye")
  - [ ] Mr. Scott: listen to the 6 (Changed only); send Copy my list only if something is still wrong
  - [x] Mr. Scott: listened to the 6 S-325 clips (Dec 20): they sound right
  - [x] W6-L4 stage 1 (Claude, Opus, Dec 20): brief written (docs/BRIEF-W6-L4.md); pool 64 words and 12 runes, 0 flags; 48 orders and 6 scout reports, 0 flags; draft health 0.22 / 0.36 / 0.34 / 0.29 on the sketch; rule 3 and ground-hold pass
  - [x] Mr. Scott (Dec 20): yes to all three questions (shared cross beam, 2 second jam, the name Hornet Drone)
  - [x] Mr. Scott (Dec 20): Storm Gantry map and three sprites banked (Studio 8e2a4af)
  - [x] W6-L4 stage 1b (Claude, Opus, Dec 20): map traced (1,363 spots), health unchanged 0.22 / 0.36 / 0.34 / 0.29, rule 3 and ground-hold pass, Test Plans run at Normal 0.36
  - [ ] W6-L4 stage 2 (Claude): prewrite and three batches (code, words, world); settle the one-beat readings of fuel, cruel, duel, poem on the mic
  - [x] W6-L1 stage 4: his list (Dec 18) had one wrong clip, jorth (S-295). Merge and rebuilds done (Test 135, 136). He listened: [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only (316 clips), mark Wrong, Copy my list, paste to Claude. Also glance at the [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) for the two new cards
  - [x] W6-L1 sprites banked (Studio 006d90b, Dec 18): Drone Bay, Sky Glider, Hover Bot, all match the art list
- [ ] Scout report questions all ask the same thing (Mr. Scott, Dec 18, from his testing): every report asks "What will come first?", and most reports open with "First up is...", so after a minute a student just hunts for the word after "first" and stops reading the rest. Change them up. Claude's plan (reading-instruction call, record it in docs/DESIGN.md):
  - [x] (World 6 kinds, Dec 18: last, what follows X, what X follows, not in this wave; DESIGN.md section 27) Write a bank of question types that each need the whole report: what comes last, what comes after the X, what comes before the X, which one is new, which one is not in this wave, how many kinds
  - [x] Rewrite the report text so the answer is never next to a cue word ("First up is", "first", "last"), and vary where the answer sits in the sentence (W6-L1 in S-292; World 5 in S-297, Dec 19)
  - [x] Each report carries its own question and answer; a level never asks the same type twice in a row (code in S-292, Dec 18; W6-L1 done, DESIGN.md section 27)
  - [x] Retrofit W5-L2 to W5-L5 reports with their own questions (detail kinds for World 5) and rewrite their texts: prewritten and tested Dec 19 (studio-code/S-297, docs/W5-SCOUT-QUESTIONS.md; unit 6 of 6, browser 24 of 24 at both sizes)
  - [x] Mr. Scott runs S-297 and syncs; Claude tests it (Test 138, Dec 19, Studio d645685: passes)
  - [ ] Check the battle orders the same way: can any be answered from one word's place without reading the sentence?
  - [x] Run every new question, answer and wrong choice through the reading check (0 flags), prewrite the code and data, and apply it to W5-L2 to W5-L5 and the W6-L1 draft (six sequence reports there) (W6-L1 Dec 18; World 5 Dec 19: 0 flags, no new clips)
- [ ] Idea parked (Mr. Scott, Dec 17): a point-target aiming weapon. Claude's note: for the Plasma Cannon, a tap-to-aim override on top of automatic fire keeps the Lab results valid (assume about half the shots land on a better point). Revisit when a later weapon fits, then write the Lab rule first and the prompt after.
  - [x] W5-L5 stage 8 (Mr. Scott, Dec 18): played, "Titan is great", no problems
  - [ ] Rank 3 (Test 117): Laser Turret "Twin Laser" only draws its second beam; it does no damage (opens in World 5, so it can be bought now). S-258 built and checked (Dec 16)
- [x] Test 120: 6th weapon cut off on the bottom bar. S-260 in and tested with S-259 and S-252 (Test 121, Studio 409fc2f, Dec 17)
- [x] Test 119: Mountain Golem rebuild time and Firestorm burn stay as they are (Mr. Scott, Dec 16). Do not re-flag
  - [x] W5-L2 sprites banked (W5-L2-B to D) (Dec 15, Studio ddc9d71; checked on the map)
  - [x] Rank 3 (Test 115): re-save the ten World 4 cutscene pictures and five maps smaller (done on Studio 8364dbc, 135 to 200 KB each)
  - [ ] W5-L1, W5-L2 and W5-L3 cutscene scripts (opening, victory, defeat) in tools/cutscenes/scripts_source.py; S-233, S-246 and S-253 ship caption-only stand-ins
  - [x] Cutscene scripts checked, missing ones written, boss victory scenes removed (Dec 13; docs/CUTSCENE-SCRIPTS.md); prompts S-227 to S-230 written
  - [ ] Mr. Scott reads docs/CUTSCENE-SCRIPTS.md and says what to change (Claude edits tools/cutscenes/scripts_source.py and rebuilds; anything changed after S-228 needs its clip re-recorded)
  - [x] Mr. Scott runs S-227, S-228, S-229 (sync now), S-230 (sync now); Claude tests the batch (Test 109, Studio 022bd2e: 85 of 98 clips, 22 of 22 browser)
  - [x] Mr. Scott runs S-231 (13 missing clips, 2 re-records, sync now); Claude checks with cutscene_clip_check.py (98 good) (done Dec 16: 98 good)
  - [ ] Boss victory videos: W1-L5, W2-L5, W3-L6 in (Test 109, 0 flashes); W4-L5 still to make
  - [ ] Later: the short animated scene after a boss win (all four boss levels; design not started)
  - [ ] Mr. Scott by hand: the S-221 Sheet steps (Scans row "Baseline", Levels row), the 12 scan words on the listening page, one mic scan on a Chromebook
  - [ ] Spanish teacher: the S-218 Spanish lines (code question)
  - [ ] Hub tabs in the Sheet, designed with Mr. Scott once real rows arrive
  - [ ] Mr. Scott: confirm the free Azure plan's monthly audio limit on his Azure page
- [ ] Teacher report with a simple progress graph (Copy Teacher Note already exists; check it against the IEP note format)
- [ ] Creature intel cards that fade audio by world (ARSENAL.md). Mr. Scott asked Dec 1 for an Intel button beside Loadout with a card per creature: prompts S-34 (button and cards) and S-35 (teacher read-aloud setting) built and synced Dec 1 (543f682, feddb6c). S-34 passed Mr. Scott's check (Dec 2). S-35 setting works, but Read all used the robot voice: no recorded clips. S-37 written to record the 13 card lines in Leda.
- [ ] Still to come: scout-then-card pop-up after a new creature's first wave, Bestiary in the pause menu, tools/check_intel.py
- [ ] Mic test of later levels (blends, digraphs, long vowels) as they are built
- [ ] Level card story paragraph gets a speaker: moved to the final static story pass, since its audio and text are redone then

## Code cleanup (one prompt at a time, game must play the same after each)

- [ ] C-1: Speech scoring rule table. Today `scoreAzureWord` in `src/lib/speech.ts` is one 750-line function with a hand-written block per sound family. Turn it into one shared checker plus a table of rules, so new sounds (Worlds 4 to 8) are new table rows (Opus designs the table)
- [ ] C-2: Word lists out of `src/data/level1.ts` (4,300 lines) into one file per world, so Claude can run the decodability checker on them directly
- [ ] C-3: Defender recipe format. Each defender's behavior is special-cased in about 26 places in `src/game/CanvasBattleEngine.ts` (4,860 lines); move to one recipe per defender
- [ ] C-4: Small leftovers (World 1 names typed into save loading and fallbacks). Low priority
- [ ] Rule added to BUILD.md with C-1: new sounds, defenders and levels use the shared formats; no new special-case blocks

## Check whether still needed (older items never checked off)

- [ ] Present it as "designed to supplement reading instruction." No claims that it works yet.
- [ ] Mr. Scott runs S-14, S-15, S-16, S-17 in order (sync after each; S-17: words read during a wave count toward the next wave, decided Nov 28 after his son won Expert easily by reading during waves), runs the Lab on World 2, pastes the results to Claude, and plays W2-L1 and W2-L4 on Hard with Fluent
- [ ] Expert too easy for a fast perfect reader (W2-L4): Golem and Spike limits (S-18), Lab models extra words, retune Expert (Opus)
- [ ] Optional: W2-L4 Normal Fluent check
- [ ] Rerun All levels, save to docs/BALANCE-RESULTS.md; Claude writes one prompt setting startCrystals and balance for every level
- [ ] Mr. Scott playtests 2 or 3 rebalanced levels; then the Lab check becomes a required step for every new level
- [ ] Mr. Scott runs S-23 and syncs (moved up to before Dec 2 by Mr. Scott, Nov 29; Lab only), checks the game still plays normally, runs the Lab on World 3 and pastes the results
- [ ] Claude tests S-23, then sets the Lab's Expert ceiling from W3-L2 (S-23 step 6b) and decides whether World 3 Hard is too hard (Test 19 problem 2: Hard at 80% won 0 of 500 played his way; Normal won 47%)
- [ ] Claude tests S-20, then writes the Stonewatch Pass map and new creatures/defender prompt and the W3-L2 balance prompt (Sonnet for the test, Opus for creature and balance design)

## Fluency and comprehension checks (Mr. Scott's decisions, Dec 6)
- [x] Battle orders start at W3-L5 (verbs must be decodable in that world; "Freeze" and "Slow" wait for World 4)
- [x] Rift Seal starts at the W3 boss level; an optional short Seal may be retrofitted into World 1 and 2 later
- [x] Scout reports (from W5-L2) list the creature types coming in the next wave. No tower hint, so students work out the defense themselves. Same on every difficulty
- [x] Battle order reward (Mr. Scott, Dec 6): crystals plus cosmetics. Crystals are counted as word-equivalents in the Lab; order patches and skins change nothing in battle. No battlefield button, so the balance models stay as they are
- [x] Rift Seal length (Mr. Scott, Dec 6): grows by world, about W3 40, W4 60, W5 80, W6 100, W7 120, W8 150 words
- [x] Rift Seal is the boss level's final read (Mr. Scott, Dec 6): it opens when the locks are full and the minimum waves are done; the battle freezes while it is read; it pays crystals equal to a fixed number of words; finishing it makes the next wave the last one. No Mega blast or other battle effect. Accuracy and words correct per minute go to the results screen and personal best only
- [x] Rift Seal Teacher setting (Mr. Scott, Dec 6): Seal length short, normal or long (short is about half the words)
- [x] Scout report length (Mr. Scott, Dec 6): grows by world, W5 1 to 2 sentences, W6 2 to 3, W7 and W8 3 to 4
- [x] Scout report question (Mr. Scott, Dec 6): one question, type rotates by world (W5 detail, W6 sequence, W7 cause and effect, W8 inference). Pays crystals as word-equivalents, never changes the battle
- [x] Opus: word plan for W3-L4 to W8-L5 (Dec 6): docs/WORD-PLAN.md and docs/word-plan.json. Every pool 0 flags in check_decodable.py --plan and word_check.py. Includes heart words and verb and noun banks per world
- [x] Balance Lab rule for battle orders, Seals and scout reports decided and tested on scratch (Opus, Dec 6, docs/LAB-READING-EXTRAS.md): order 1.5 word reads, scout report 2 to 3 plus a 1 word question, Seal 5 to 10
- [x] Mr. Scott runs S-124 before fix round 3 (passed, Test 63, Dec 7; W3-L5 Lab numbers moved as planned; new golden set golden_8eddb92.json)
- [x] Reading cards between waves start at 3 a level in World 3 and ramp up: World 4: 4, World 5: 5, Worlds 6 to 8 every gap (Mr. Scott, Dec 6); S-124 retested with this schedule
- [x] Sonnet: W3-L4 word-list prompt from docs/WORD-PLAN.md (Dec 6): S-101 (rules, speech, Spanish for the new endings) and S-102 (words, clips, level), list checked by tools/studio-tests/w3l4_list.py
- [x] Mr. Scott runs S-101 (any time), then S-102 once the Power Plan allows new levels; a Sonnet chat tests both (both run Dec 6; Opus tested them in Test 51: passed, three follow-ups)
- [x] Mr. Scott runs S-104 (Forge hint names) and S-105 (drop length), then syncs once (Studio 74bf4c4; both passed, Test 52)
- [x] S-103 stopped at step 2 (Dec 6): Opus wrote a new S-103 from the full benchmark table (Test 52: 58 of 60 correct readings pass, 0 of 32 dropped-letter readings pass on Claude's copy)
- [x] Mr. Scott runs the new S-103 (start blends) and syncs; Claude tests it (passed Dec 6, Test 53, Studio 7c7dc69)
- [x] Mr. Scott's real mic check after S-103 (Dec 6): played all of Mistveil Gorge on Expert; misreads were all caught; only the rune grong was marked wrong when read right
- [x] grong on the mic test page (Mr. Scott, Dec 6): passed 4 of 5 read right. No change
- [x] Mr. Scott's mic test of 82d82d1 (Dec 6, 294 tries): Claude found every wrong call and its cause (Test 61)
- [x] S-125 (speech fixes: first sound limit 45, tch own sound, x needs its k, veng and freng tap only): passed, Test 63, Dec 7
- [ ] Mr. Scott says peg, bike, jetch and next, then "nest" for next, on the mic test page (rebuilt from 8eddb92 Dec 7)
- [x] Azure busy (429) for over a minute at about 5 tries a minute (Test 61 problem 5): check the Azure plan and its limits before a full class uses speak mode (Opus or Sonnet session with whoever set up Azure)
  - Found Dec 7: the Free (F0) plan allows 1 speech check at a time, and Microsoft does not let that be raised. Standard (S0) allows 100 at a time. Notes: DESIGN.md (Speech checker, Azure limits)
- [ ] Before a full class uses speak mode: Mr. Scott decides whether to move the Speech resource (reading-fluency-speech, East US) to Standard S0 with a budget alert, and whether the district pays. Until then, plan on speak mode for one or two students at a time. For 8 to 10 students at once: about $7 to $8 a month on S0; Claude recommends S0 with a $15 budget alert
- [ ] Mr. Scott on the mic test page: 5 correct tries each of jut, jab, jog, chop, shut and shop, plus 2 vowel misreads of each, so Claude can decide the vowel-after-j rule (Test 61 problem 6)
- [ ] Watch (Test 61): grip (g swallowed into r, 50), moth (th heard as t, 49), chib, chot, thab, one try each
- [x] Mr. Scott runs S-126 (re-record shash, juff, fraf, daf and jaze): synced Dec 7 (aba460f); only those five clips changed (Test 63)
- [ ] Mr. Scott listens again: listening page, "Changed only", then "Play changed"
- [ ] Watch: grong. If students read it right and miss often, attach a mic test download and Claude checks the Azure numbers or makes it tap only
- [ ] Watch: the 92 limit for a first letter heard as l or r has thin room (correct blank 92 to 97, dropped-letter readings up to 89 over two Azure runs); decide from real mic tries (Test 53 problem 1)
- [ ] Watch: grace mode passes a swapped first letter (plack, vrog) at 84 or more; check real mic tries before changing (Test 52 problem 3)
- [x] Sonnet: W3-L5 word-list prompts written (S-106 code, S-107 words), Dec 6
- [x] Mr. Scott ran S-106 and S-107 and synced (Studio e34f25e); Sonnet tested both (Test 56, Dec 6): list and clips match, three follow-ups found
- [x] S-115 and S-116 run and passed (Test 58); S-114 music made the buzz worse
- [x] S-117 (long vowel speech check) run and passed (Test 59, Studio 1ebcb62)
- [ ] Music tracks (Mr. Scott, Dec 12): generated by Gemini, so the license is fine. AI Studio banked music_calm.mp3 and music_battle.mp3 in public/assets/audio/music (Studio ae16243, Dec 12), not played yet. Plan: Claude writes one prompt; Mr. Scott uploads the files into AI Studio with it; AI Studio packs a small looping track for Chromebooks, keeps a volume slider, and the music stays silent until then (Test 87).
- [x] Learning card page built (Dec 12, `learning-card-check.html`, on the test links page; rebuild with `tools/rule-card-check/build.py` after a sync that adds rule cards). Mr. Scott: listen and mark each card, then paste the list to Claude for a re-record prompt.
  - [x] Mr. Scott checked every line (Dec 12): 15 OK, 11 Fix timing. Fixes written: S-178 card pauses, S-179 nine rule lines, S-180 sung vowel sounds (Test 89).
  - [x] S-180 replaced (Dec 12): AI Studio got stuck twice; Claude cut spoken candidates; Mr. Scott picked a1, o2, ae2, oe2; cleanup run, nothing had changed
  - [x] S-180 (synced and tested, Test 90): AI Studio appends four ready-made frame files and sets four manifest values (studio-code/S-180), sync
  - [x] S-181 (synced and tested, Test 90): the silent k and w card gets kn /n/ knot or wr /r/ wrap by the word (Mr. Scott found it, Dec 12)
  - [x] S-177 to S-181 synced (Studio 54f782c) and checked (Test 90); Mr. Scott re-checks the changed boxes by hand. Claude checked them with `tools/rule-card-check/clip_check.py`; Mr. Scott re-checks the changed boxes.
  - Was: Learning card page (Mr. Scott, Dec 12): a page on the test links page that shows every learning card (rule card) with its text and plays its recorded line, so he can check each one. Many will need the audio redone and the timing checked; the page should let him mark Redo and copy a list, like the listening page.
- [ ] ON HOLD (Mr. Scott, Dec 6): background music. S-114 made the hum worse; S-118 (turn the drone off, hide the slider) is written but not to be run until he asks. Real music is on AI Studio's backlog (its docs/DESIGN.md). Until then the hum stays; a student who finds it hard can set Ambient Music to 0 in Settings.
- [x] Opus: World 3 battle orders (48 for W3-L5, 33 for the boss) and three Rift Seal candidates in three lengths written and checked, 0 flags (Dec 6, docs/W3-ORDERS-AND-SEAL.md)
- [x] World 3 Rift Seal passage: B, "The Rift Froze" (Mr. Scott, Dec 6)
- [ ] Opus, later: battle orders, scout reports and Seal passages for Worlds 4 to 8

## On hold
- Phone layout and progress that follows a student between devices
- Cut scenes and story scripts: paused until the end, then redone as static files
- Unreal Engine move

## Old build

The old Claude build stays live at https://jimmaoscott-lang.github.io/rift-runners/ as a backup. No new work goes into it. Its unfinished steps (painted battlefield 3c to 3g, art work orders, Boot Camp, difficulty dials) are replaced by the Studio build, which already has those features.

- [ ] Rift Seal (Dec 19 talk, DESIGN.md "Rift Seal: practice, privacy and the tap path")
  - [x] Write S-298 (private result) and S-299 (tap path asks every check; studio-code/S-299)
  - [ ] Mr. Scott runs S-298 then S-299 and syncs; Claude tests them
  - [ ] By hand: a headset mic with a low voice on a Chromebook (the "too quiet" fallback may need tuning)
  - [x] Write S-300 (Skyport Docks Rift Anchor badge hidden under the Locks bar, Mr. Scott's playtest Dec 19; studio-code/S-300)
  - [ ] Check the Anchor badge on every new map in its brief (S-272 Charger Ridge, S-300 Skyport Docks)
  - [x] Write S-301 (Quick Voice Check ends with a clear done message in the Forge, Mr. Scott's playtest Dec 19)
