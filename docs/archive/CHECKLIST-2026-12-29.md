# Rift Runners Build Checklist

Mr. Scott's master plan. Open items only. The full list with finished work, as of December 2, 2026, is in `docs/archive/CHECKLIST-2026-12-02.md`. Items finished after that are in `docs/archive/CHECKLIST-DONE-2026-12.md`.

Open each chat with: "Read CLAUDE.md and docs/STATUS.md, then do the next unchecked step."

**How a prompt step works:**
1. Claude writes the prompt in `docs/STUDIO-PROMPTS.md` and gives it to you in chat.
2. You paste it into AI Studio and let it build.
3. You play the change for a minute. Sync AI Studio to GitHub after the last prompt in the batch, or right away when a prompt says "Sync now".
4. Start a new Claude chat. Claude tests it, checks the box, and writes the next prompt.

Settled decisions are listed in `AI-STUDIO.md`. The difficulty dials are Mr. Scott's builder tool only.

**Mr. Scott's own to-do list is one page: [docs/MR-SCOTT-LIST.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md).**

## Do next

**Restart "Final Wave" bug (Mr. Scott, Dec 13): reproduced Dec 15 (Test 110), rank 2, fix is S-232 (prewritten).** Cause: the wave banner effect in App.tsx reads the last attempt's snapshot on Play again.

**Balance note (Mr. Scott, Dec 12):** after playing The Mirror Shoals he thinks every level is a tiny bit easy. No change now (his earlier call: balance may move across the board once students play). Bring it up when World 4 is complete.

**Reminder (Mr. Scott, Dec 12): when World 5 is complete, remind him to test the learning cards as a batch again.** Rebuild the learning card page first (`tools/rule-card-check/build.py`), so every World 4 and World 5 rule card is on it and the S-178 to S-181 fixes show as re-recorded. Until then, no learning card check unless he asks.

**Do soon (Mr. Scott, Dec 11): after The Mirror Shoals (W4-L2) World sitting is synced and tested, so the prewritten W4-L2 code still fits.**
- [x] Rift Seal (talk with Mr. Scott, Dec 19): private result after an aloud read (S-298) and the stronger tap check (S-299), built and tested (Test 139, Studio c77e4ae). No tap fluency score. Plan: docs/DESIGN.md, "Rift Seal: practice, privacy and the tap path".
  - [ ] Mr. Scott tests a headset mic with a low voice when he can, and reports whether the 3 or 4 question tap read feels too long
- [ ] Skins for towers and the Rift Anchor (his son's idea). Looks only. Plan, in order:
  - [ ] Mr. Scott and his son: list skin ideas; start small (starter art list written Dec 11: docs/ART-LIST-SKINS.md, six tower pieces; Anchor art waits for the design) (two or three Anchor skins, one each for the three most-used towers); bank the art in spare AI Studio time
  - [x] Claude (Dec 29): 24 art requests in three batches, SKIN-7 to SKIN-30, Warden's Iron and Runeforged included ([skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md))
  - [ ] Mr. Scott, spare AI Studio time, ready now: Batch 1 (SKIN-7 to SKIN-14), Batch 2 (SKIN-15 to SKIN-22), Batch 3 (SKIN-23 to SKIN-30). Sync after each batch. His son may add or cross out
  - [ ] Claude, after each batch is synced: check the pictures, then one prewritten prompt that puts them in the shop, with a white gap list for skins ([shop design](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SHOP-DESIGN.md), section 10)
  - [ ] Later: Anchor glow skins (40 cogs each, Royal Gold 80) and four more rare skins (section 10)
  - [ ] Claude, small and optional (rank 3, found Dec 29 by running the game's own background cutout on the pictures, not looked at in a battle): white shows through closed gaps on ten standard towers: Sentinel Lens, Rocket Launcher, Flamethrower and Sonic Cannon most, then Net Boat, Tide Mortar, Acid Sprayer, Radar Tower, Stone Golem and Ion Beam. Fix like S-441, a list of spots in `SPRITE_HOLES`
  - Decided: a shop where every skin and price shows, plus rare skins earned by hard feats. No loot crates, no random draws. Credits are separate from crystals

- [ ] Mr. Scott emails IT (Dec 2): unblock the four addresses above, a student login, and a student Chromebook for testing
  - The four addresses: `jimmaoscott-lang.github.io`, `rift-runners-speech.jimmaoscott.workers.dev`, `fonts.googleapis.com`, `fonts.gstatic.com`
- [ ] Mr. Scott (Dec 7): give the Spanish teacher `docs/spanish-review/Spanish review sheet.xlsx`; attach the filled sheet to a Claude session when it comes back
- [ ] Mr. Scott (Dec 7): when the Chromebook arrives, turn on Español, tap a Spanish meaning, and tell Claude whether a Spanish voice plays
- [ ] ON HOLD (Mr. Scott, Dec 7): S-132, S-133 and S-93. Do not run until he asks
- [ ] Mr. Scott: listen to the two new Leda lines (the tap check line, and "Want Spanish help?" on a fresh device)
- [ ] Mr. Scott, after S-128 syncs, on the real mic with Spanish voice fit on: ship said as "chip" and chop as "shop" (W2-L1), thin as "tin" (W2-L2), rip as "rep" and peg as "pig" (W1-L3). Each should show the two-sound Sound check
  - Dec 7: ship said as "chip" and chop said as "shop" on the real mic both showed the Sound check (2 sound buttons), as designed. The rest (thin as "tin", rip as "rep", peg as "pig") is put off until later; Mr. Scott does not want a full level playthrough for it now

## Level workflow (approved Dec 7, docs/LEVEL-WORKFLOW.md)

## Balance and playtests

- [ ] Lab speed (Fable review 2, checked in Test 54): same numbers, faster Lab. Do before fix round 3
  - [ ] Mr. Scott times one Tune to ramp (W8-L1 Hard) on his computer and checks the screen stays on during a long run

- [ ] Lab fix: give the 200 random plans different word rolls, so one Lab run shows the true average instead of one lucky or unlucky roll. Mr. Scott approved Dec 2
- [ ] ON HOLD (Mr. Scott, Dec 2): do not start until he asks. Expert needs a hero power (Mr. Scott, Nov 29): Lab prompt to compare the best Expert plan with powers off and on, then tune Expert so powers-off falls short and powers-on wins (Opus, after the ramp rebalance)
- [ ] Play 2 or 3 levels on Normal, then decide Normal difficulty
- [ ] Golem killbox (Mr. Scott, Dec 9): Golem, Spike Pit and Rail wins World 3 Expert with two Rails and Anchor 20 of 20. Leave it alone until World 4 is built, then test whether it wins every level (Lab plus Mr. Scott's play). If yes: weaker Stone Golem, maybe no regeneration. Remind Mr. Scott if he asks again
  - Dec 13 (Barnacle Wreck, Test 98): with two Golems Mr. Scott won Expert first try, "nobody even got close"; without them he lost to the last creature and would win next time. Lab: Golem trap wins Expert 8 of 8 even at health 0.36; Golem at 60% health, no regrowth or holding fewer creatures change nothing. First answer (Mr. Scott, Dec 13, already decided Dec 12 in docs/ARSENAL.md): the Eel Strike leaps Golems and Spike Pits from W4-L5 on, and the new map types (roads that never meet, bridges with no trail towers) stop one fold from holding everything. The W4-L5 brief tests the Golem trap with Eel Strikes in the waves; only if it still wins Expert do we weaken the Golem. Levels before W4-L5 keep the trap (Expert may hinge on one key tower, Nov 30)
- [ ] Tool in reserve (Mr. Scott's idea, Nov 30): higher tower and upgrade prices on Hard and Expert. Lab says not needed now (Test 25b); recheck when Worlds 4 and up are built
- [ ] Before release: remove Builder Mode and the dials (one prompt)

## Tutorial

## Victory finish

## New levels and towers

Plan: `docs/WORLD3-PLAN.md` (Dec 2). Every level gets its own map (Mr. Scott, Dec 2).

- [ ] World 4: design maps with multiple rift openings. Multiple rift openings (more than one creature entrance) are fine, saved for World 4 (Mr. Scott, Dec 2). Worlds 1 to 3, including the new W3-L2 map, keep one rift opening.
- [ ] Stonewatch Pass rebuild (W3-L2), Expert stays at the old reference
- [ ] Level Report idea: the Sentinel Lens always shows 0 kills because its job is the ring. Later, credit it with a "Revealed" count (Stalkers it uncovered), like Frost's "Slow"
- [ ] Stutter in bonus waves (Test 69, Dec 7, seen on a desktop): cause found (creature tint redrawn every frame; docs/perf/2026-12-07-bonus-wave-stutter.md). S-138 written and tested (bonus 3 p95 183 ms to 17 ms). Mr. Scott runs S-138 and syncs. Then on a Chromebook: if still choppy, the second-tier fixes (arcs, particles) and a Low graphics setting
- [ ] Chromebook speed check (when the student Chromebook arrives): play Stonewatch Pass Expert into Wave 6 or 7 and watch for choppy movement or slow word taps; if choppy, try Reduced Motion; if still choppy, Claude writes a Low graphics teacher setting (turns off creature tints and extra effects)
- [ ] W3-L3 Skyreach Bridge: u_e and e_e, Fire Foam Tower, Rime Hound, Spire Wyvern
  - [ ] Robot fix plan steps 7 (rest) and 8: replaced by the Power Plan below
- [ ] **Power Plan (docs/POWER-PLAN.md, approved Dec 4). Do this before any new level or retune.**
  - [x] Step 2: robot test of the plan on a scratch copy, world by world (Opus; closed Dec 9 after fix round 4, every Hard cell passes rule 3 and every Expert cell 100)
    - [ ] Add the closest-call number (furthest creature reach per wave) and wave labels (intro, normal, test, spike, boss; no breather) to the robot (Gemini gaps 2 and 3). Prewritten in S-161 (closest call per wave, Lab row) and S-164 (W4-L1 labels); ticks when S-161 is tested
  - [ ] Step 6: build the rest of World 3, then Worlds 4 to 8 from the plan
    - [ ] Optional, spare AI Studio time: bank the Siren Reef repaint (docs/ART-LIST-W4.md, W4-L3-A2), then run S-185 and sync; Claude checks the roads on the new picture
    - [ ] **Tower placement fix (Mr. Scott, Dec 12), after the S-188 sync and before the W4-L4 World prompts:** docs/PLACEMENT-FIX-PLAN.md
      - [ ] Mr. Scott: tap around the five spots from Dec 12 on the live site
      - [ ] Mr. Scott, if time: Siren Reef Normal (Fable play order 6)
      - [ ] Claude (after S-194 and S-195): rerun Expert on all levels with the repaired robot (8 seeds) and step Hard, Normal and Easy down from Expert (Fable Section 3); Mr. Scott plays only cells outside their range
      - [ ] Later, Mr. Scott's idea to confirm: bonus waves pay from kills (Fable Section 6)
      - [ ] Later (World 2 revisit): retrace W2-L5's road so it stops crossing the rune pads (Test 92 problem 3)
    - [ ] Claude (stage 2, World, after the placement fix): W4-L4 map prompt (trace both roads; open sea no-build), Poison Fog, Barnacle Brute, Jelly Drifter, Mist Stalkers in the waves, draft waves and health (prewritten); after the S-188 sync
    - [ ] Claude, a quiet session (long background job): fresh golden sets for W2-L2 to W4-L3 on the current ground (W1-L1 to W2-L1, W4-L4, W4-L5 saved Dec 13) (about 20 minutes per World 4 cell)
    - [ ] W4-L5 stage 6 leftovers: Golem trap and Frost-ambush checks with Lenses; robot water spots for the Net Boat (health assumes no boat)
    - [ ] Later briefs: on maps where roads join, give leaping creatures a bigger share or use a Dec 12 map type; weaken the Golem only if a joined-road trap still wins 8 of 8. Later: pond-bridge crossings, radiation beam at W7-L3 (done in the Dec 23 brief: the Gamma Ray). Anchor healer dropped
    - [ ] Watch in play: is the Flamethrower worth buying (random plans do better without it in the Lab; best plans lean on it)
    - [ ] Small, for a later cosmetic pass: the Seal offer line uses the computer voice; "Words right" and "First read" lines are in a small fixed-width font
    - [ ] Spanish teacher: new lines in `docs/spanish-review/New lines Dec 10.md` (Flamethrower, Frost Witch, Wyrm, Rift Seal)
  - [ ] Cosmetic (Mr. Scott to AI Studio directly): Loadout button covers the end of the Fire Foam Tower card at 1366 wide

## Features still to come

- [ ] **Robot voice mic test: PAUSED Dec 29 for cost (Azure bill $18.47). Most of it was already done in small runs: about 950 of 1,495 real words are in earlier runs. After his full play, test only the words that gave trouble, with his yes and a price first** (Mr. Scott, Dec 17). Remind Mr. Scott as soon as the last world's words are synced. The Dec 17 pilot worked (tools/robot-voice-test/README.md): the mic accepts some wrong readings (job for jab, flarth for flerth) and refuses some right ones (th, ng and tch endings, clipped first sounds; his 48-row mic list of Dec 17). Include World 6 runes (Dec 21, Test 159: tools/studio-tests/rune_speak_check.mts passed misreads as well as right readings, so they stay tap only until this run decides). Steps then: count the risky words, tell him whether the free Azure plan covers it, run the test, fix the mic rules in one batch of prompts. (Changed Dec 23: see the approved plan changes below.)
- [ ] **Quiet session: why did old golden battles move?** Keeper Throne 3, Overlord Spire 5, The Leviathan Deep 1, the same on the untouched Studio 95635ad (Claude, Dec 29, [Test 246](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 4)
- [x] **Start a third sound file, words3, with the W8-L5 Words batch** (Done Dec 29, [Test 248](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); it is prompt S-525, `studio-code/S-525`, tested Dec 29; Claude, Dec 28, [Test 235](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): words2 is at 18.27 of 20 MB and ends near 19.2 MB after S-504 and S-516. `syl:thy` is in (S-519). words2 is at 19.09 MB (Dec 28).
- [ ] **Made-up words: tap only from World 5, and choices a person can hear apart** (Mr. Scott, Dec 28, [Test 233](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [DESIGN 42](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)). S-515 and S-517 are in, and he passed every tagged row by ear (Dec 28, [Test 239](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Left, both missed by ear in his World 6 play on Hard (Dec 28):
  - [x] (Written Dec 29, S-541: sly) Claude: give **gly** (W6-L2) a new wrong choice in place of "gry". He picked gry both times, with the new gly recording in
  - [x] (Written Dec 29, S-538 and S-541: gradmulesh) Claude: give **fradmulesh** (W6-L4) a new wrong choice in place of "fradnulesh". He picked it once
  - [x] (Done Dec 29, [Test 255](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) S-538 to S-541 run, tested, and the page rebuilt
  - [ ] Mr. Scott checks both rows on the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html)
- [ ] **Teacher Sheet: show the Rift Seal tap score** (Claude, Dec 29, from his Sheet; rank 3, sure). `tools/apps-script/report/Code.gs` writes "tap check right" for any score above 0, left over from before the three-question tap check (S-299). His World 5 Seal was 1 of 3 and the Sheet said "right". The game scores it correctly and the Data column holds the real score
  - [x] (Done Dec 29, [Test 252](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: script version 2 writes the score, keeps "true" as text, shows the scan as right of 4 and has room past 1,000 missed words. Rows already in the Sheet stay as they are (his own test play; the Data column holds the real scores)
  - [x] (Done Dec 29, version 2) Mr. Scott: paste the new script into the Sheet and deploy it as a new version ([steps, part F](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-SHEET-SETUP.md)). It is ready
- [ ] Claude (Sonnet): write up Sheet records 39 and later as a test report, when he sends the newest Levels, Missed words and Scans files after his playtesting. His World 6 mic misses in records 54 to 57 were probably his reading and TV noise (his words)
- [ ] **Made-up words the checker reads another way** (Claude, Dec 27, [Test 229](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-511 fixes five (grob, plaip, houn, thoab, doip). Left: the World 5 single-syllable words (blorsh, flirb, smirb, thoarth, joarf, keern, smeerk, pleerb, reerm) need the nine-voice test and new checker spellings; then look at the long words of Worlds 6 to 8 in `tools/robot-voice-test/2026-12-27-w4-sheet/sweep-scored.json`. Also open: praif and glooch, waiting for his readings on the mic test page. For every new level: send one clip per made-up word and read the sounds the checker expects before the Words batch.
  - [ ] Mic rule fixes from the sample run, in this order: World 6 words with beats (done, S-390), World 5 r vowels, sh for ch, World 1 short vowels after j. Test each fix against the saved answers first (free replay), then write the prompts
  - [ ] Watch: one clip in a burst gets azure-400 (3 of 20 on Dec 24; then 0 of 697 sent one at a time, Test 177). Look again when a class first uses the mic; if it stays above about 1 in 20, have the checker try once more before it gives up (Claude prewrites; needs a look at the worker)
  - [x] (Done, Dec 29) Mr. Scott has a $20 a month budget in Azure and watches it himself. He does not want another alert; do not suggest one
  - [x] Mr. Scott: S-411 with a headset (passes, Dec 24)
  - [x] Mr. Scott: S-406 with a headset (passes, Dec 24)
  - [ ] Watch (rank 2, mic only): 20 of 92 wrong readings of World 6 words still pass with no check (quite for quiet, hondred for hundred); Azure's answer does not show them. Revisit only if student records show a need
  - [ ] The mic page and the game say "connected" when the key works but every check fails (found Dec 23). Decide whether the health check should send a tiny real check

- [ ] Level report (Mr. Scott, Dec 5; full plan in docs/LEVEL-REPORT.md): after every win or loss, before the cutscene, a short report with kills per weapon ("Kills", "Slow", "Stop") and what got past; Hide report button (default on, saved) and Show level report button; weapon Totals in the side panel; tap a tower for its kills. Mockups approved Dec 5 (Design canvas "Rift Runners Wave Report Mockups"). Display only, no balance change
- [ ] Save check (Mr. Scott, Dec 5): run S-93 (AI Studio reports where and how progress is saved, no changes). Then, with the student Chromebook login: play one level, sign out, sign back in, and confirm progress and weapon totals are still there. If progress is lost, plan a cloud save (also needed for progress across devices)
- [ ] Later, maybe: painted world map per world (mockups/World-map-mockup.png), reading the same save data as S-67; needs one Gemini map painting per world

- [ ] Spanish supports review (Dec 7; report in `reports/Emergent bilingual supports review.md`; decisions in DESIGN.md section 8). Mr. Scott decided Dec 7: the student controls the supports; students are a blend of all three kinds; the school is in Texas.
  - [ ] Mr. Scott: give the Spanish teacher `docs/spanish-review/Spanish review sheet.xlsx` and attach the filled sheet to a Claude session when it comes back
  - [ ] Mr. Scott: give the Spanish teacher `docs/spanish-review/New lines Dec 7.md` with the sheet (15 short lines)
  - [ ] Later, maybe: name which sound the Spanish voice fit accepted in the teacher note (review report, "Teacher note counts")
  - [ ] After the review comes back: corrections prompt (meanings, cognate tags, one Spanish name per game term, remove the "Load MP4" line), then record Spanish meanings and tips
  - [ ] When the Chromebook arrives: turn on Español, tap a Spanish meaning, and report whether a Spanish voice plays
  - [ ] Pictures for concrete words (Mr. Scott makes the art in AI Studio or Gemini)
  - [ ] Voice fit: cover dropped final consonants; count Spanish fits apart from personal voice profiles in the teacher note
- [ ] Mic lessons from the old build (warm mic, pin and pen, runes Azure cannot judge, such as "baf" and "pid")
- [x] Privacy batch (Dec 20): S-338 (bundle Cinzel and JetBrains Mono) and S-339 (Chrome backup checker switch, off by default), then sync once. Mr. Scott runs both, Claude tests (docs/archive/STUDIO-PROMPTS-ARCHIVE.md) (Test 151, Studio 214a4b3: pass)
  - [ ] Spanish teacher reviews the reworded choice paragraph in the parent letter (Dec 20)
  - [ ] Audit follow-ups (Dec 20, report with Mr. Scott): mic tester and voice-fit saving behind Teacher Mode; start-up save check; art loading; crash screen; speech checker and Sheet hardening (Mr. Scott: not now)
  - [ ] Mr. Scott: have the Spanish teacher read the Spanish page; decide what an unreturned slip means (the letter says tap mode only)
- [ ] IT proposal (docs/IT-PROPOSAL.md, Dec 6): before it goes to IT, a teacher-locked Stage 1 setting (speak buttons hidden, no speech worker check), a changeable teacher lock code, Mr. Scott's call on the Chrome backup engine, and a live browser check of the addresses
- [ ] Dashboards (plan in docs/IT-PROPOSAL.md, Dec 6): on-device teacher report first, then Google Sheet reports and an admin totals sheet once the district approves
  - [ ] Gate before the first tracked student (changed Dec 29): the end scan is in. Same test as World 1, three parts after W8-L1, L2 and L3, done before the final boss ([plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). The 64-word plan is cancelled
    - [x] (Done Dec 29) Claude: prewrite and test S-554, write S-555
    - [x] (Done Dec 29) Mr. Scott: run S-554 and S-555, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
    - [x] (Done Dec 29, all pass, Test 261) Claude: test them (`s554.test.mts`, `s554.py` with CLIPS, `clip_scan.py --hear`)
    - [ ] Mr. Scott, after a student beats the game: a fluency test at school, compared with the start of the year. Those scores stay out of both repos
  - [ ] The first tracked students start only when the game is complete (Mr. Scott, Dec 22). A student may try a level with no student code: no scan, no records
- [x] W5-L3 brief (stage 1, Opus, Dec 16): docs/BRIEF-W5-L3.md, orders and scout reports (docs/W5-L3-ORDERS.md), art list Level 3, DESIGN.md 24
  - [ ] Christmas break, Mr. Scott, at his own pace: the mic test page (rebuilt Dec 17 from Studio 409fc2f, World 5 levels in); grirn and war by ear on the listening page (the rule cards are done: he cleared every learning card, Dec 29)
  - [x] (Changed Dec 29: the end scan comes after W8-L1 to L3 instead, S-554) Later: the final world's boss goes in SCAN_AFTER_BOSSES when it is built
  - [x] (Reminded Dec 29) After World 5: remind Mr. Scott to test the learning cards as a batch (rebuild the learning card page first)
  - [ ] Claude after the sync: test S-284 and S-285 (their CLAUDE TESTS AFTER lists)
  - [x] (Dec 29, Mr. Scott: all clear) Listen (listening page, Changed only, now 329 with the 12 S-309 clips) and check the four new learning cards
  - [ ] Mr. Scott: after S-337 is live, in Storm Gantry tap "Hear the word" and the parts of a long word on the Chromebook
  - [ ] Watch, no change now: Hangar Nine (W6-L2, closed). A wall of 4 Teslas, 2 Sonic Cannons and every road trap, shooters bought first, wins Expert 20 of 30 in the Lab (limit 3 of 10). The other World 6 levels hold. Look at it if students find that wall
  - [ ] Upward stretch at later briefs (DESIGN section 33): W7-L2 one third (done Dec 22, 21 of 64), W7-L3 half (done Dec 23, 33 of 64), W7-L4 half middle school words (done Dec 24, 39 of 64); W7-L4 drops graph and ph (done Dec 24); W8-L1 Latin prefixes (done Dec 25, 42 of 64); W8-L2 Greek parts; World 8 Seals at a 5th to 6th grade level; docs/word-plan.json and docs/WORD-PLAN.md updated level by level
  - [x] Mr. Scott: paint and sync the Shifting Sands map (done Dec 24)
  - [x] W7-L4 stage 1b and stage 2 (Claude, Opus, done Dec 24, [Test 185](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): map traced, health set, code prewritten
  - [x] Mr. Scott: listen to the Shifting Sands clips (stage 4; the page is rebuilt) (done Dec 24)
  - [x] Claude (Opus): W7-L4 stage 6 test (done Dec 24, [Test 188](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): passes, health unchanged
  - [x] S-430 run, synced and tested (Dec 24, [Test 188](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Open: his Done when list by ear
  - [x] Claude, Build C: a changed vowel before the ending (Dec 24): S-425 and S-431 catch what the checker shows
  - [x] S-431, S-432, S-433 run, synced and tested (Dec 24, [Test 190](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Open: his by-ear list
  - [x] Claude: the one-check look-alike mic trial (Dec 24, [Test 190](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): no-go, dropped. Files in `tools/robot-voice-test/look-alike-trial/`
  - [x] The mic accepts some changed vowels in Shifting Sands: Mr. Scott decided Dec 24 to leave the mic as it is ([Test 191](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Tap mode is the firm check
  - [ ] Claude: a wrong tap in the Sound check opens the level card even when the doubt was in an earlier tile (rank 4)
  - [ ] Claude, after Mr. Scott has played S-430: the same pointing for older levels (a consonant slip in a silent e word opens the silent e card)
  - [x] Claude: Build C for W7-L4 written and tested on scratch copies (Dec 24): S-424 (picked sounds) and S-425 (the loud vowel on the mic)
  - [x] S-424 and S-425 run, synced and tested; listening and learning card pages rebuilt (Dec 24, [Test 190](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
  - [x] W7-L4 Shifting Sands closed (stage 9, Dec 24, [Test 191](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
  - [x] Claude (Opus): the W7-L5 boss brief (stage 1), Dec 24: [docs/BRIEF-W7-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L5.md)
  - [x] Mr. Scott: answered the five W7-L5 questions (yes to all, Dec 24) and painted the map (Studio 28b7d43)
  - [x] Claude (Opus): W7-L5 stage 1b on the painted map (Dec 24, brief section 1b): coverage 1.02; health 0.20 / 0.32 / 0.36 / 0.38; one Vault Drake fewer in Waves 5 to 7; Rule 3 and the ground-hold check pass
  - [x] Claude (Opus): W7-L5 stage 2 (Dec 25): code in studio-code/S-434, S-435, S-437, S-438, S-439; prompts S-434 to S-440 in [STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Build C is written after the stage 6 test
  - [x] Mr. Scott: the W7-L5 Words batch, S-434 to S-436, one sync (Dec 25, Studio 1a02511)
  - [x] Claude: test the Words batch (`CLIPS=1`), rebuild the listening page (stage 4) (Dec 25, [Test 192](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): all pass
  - [x] Mr. Scott: listen to the 26 new Keeper Throne clips on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html)
  - [x] Mr. Scott: the W7-L5 World batch, S-437 to S-440 (the three sprites are in)
  - [x] Claude (Opus): W7-L5 stage 6: the test, the alarms list, sprite gaps (spots measured in [Test 192](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)), then Build C
  - [x] W7-L5 stage 6 passes ([Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), Dec 25, Studio 4c4a225); Mr. Scott marked none of the 26 clips wrong
  - [x] (Done Dec 25, Studio c9fefcf, both pass, [Test 196](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: mic fixes S-444 and S-445, one sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [Test 195](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
  - [x] Claude: read the short e, o and u mic file (Dec 25, [Test 198](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)); one gap found, S-446
  - [x] (Done Dec 25, Studio 41341d5, passes, [Test 199](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: mic fix S-446, then sync ([prompt](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [ ] Mic: -ed endings read right and wrong (Mr. Scott records, Claude reads the file)
  - [x] Mr. Scott: W7-L5 Build C, S-441, S-442 and S-443, one sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] Claude: the speech checker takes words up to 20 letters, so misunderstand works ([Test 194](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), Dec 25)
  - [x] (Done Dec 25, no problems) Mr. Scott: play Keeper Throne on Normal and Expert, 10 words on the mic (stage 8)
  - [x] Claude: test Build C and save the golden set (Dec 25, [Test 199](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)): all pass
  - [x] W7-L5 Keeper Throne closed (stage 9, Dec 25, [Test 200](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)); World 7 complete
  - [x] W7-L5 boss victory video: S-551 is in and passes (Dec 29, [Test 257](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
  - [x] Claude (Opus): the World 8 gate (Power Plan numbers locked, W8-L1 words checked, [World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md) started) and the W8-L1 Rift Edge brief (stage 1), Dec 25: [docs/BRIEF-W8-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md)
  - [x] Mr. Scott: answered the four W8-L1 questions (yes to all, Dec 25)
  - [x] (Done Dec 25, Studio e877b5f) Mr. Scott: paint and sync the W8-L1 map ([World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), W8-L1-A)
  - [x] (Done Dec 25, [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md)) Claude (Opus): W8-L1 stage 1b on the painted map: traced with no redo, health 0.12 / 0.30 / 0.36 / 0.38, Rule 3 and the ground-hold check pass
  - [x] (Done Dec 25) Claude (Opus): W8-L1 stage 2: words, phrase cards, Photon Cannon, two creatures, the first World 8 level in the game code, prompts S-447 to S-455 ([docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 25, Studio 833e47f, [Test 201](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: W8-L1 Words batch, S-447 to S-451
  - [x] (Done Dec 25, Studio 0fd7bfc, [Test 204](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); syl:ma left for S-458) Mr. Scott: S-456, five clips, then sync
  - [x] (Done Dec 25: only "dispute" wrong) Mr. Scott: listen to the 167 new Rift Edge clips
  - [x] (Dec 29, Mr. Scott: all clear) Listen to the seven World 8 rule lines ([learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html))
  - [x] (Done Dec 25, Studio 25f4324, [Test 202](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: W8-L1 World batch, S-452 to S-454
  - [x] (Done Dec 25, Studio 788dbb5, [Test 203](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-455, the Rift Edge looks
  - [x] (Done Dec 25, [Test 201](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: W8-L1 stage 4 pages (listening, mic test, learning cards)
  - [x] (Done Dec 25, [Test 202](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): W8-L1 stage 6 test and Build C
  - [x] (Done Dec 25, Studio 0fd7bfc, [Test 204](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: W8-L1 Build C, S-457, then sync
  - [x] (Done Dec 25, [Test 204](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: W8-L1 stage 7, test S-456 and S-457
  - [x] (Done Dec 26, Studio 0aa880a, [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-458, the "ma" sound tile, then sync
  - [x] (Done Dec 26, [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): Mr. Scott's Hard win with a full Anchor: Hard checked for drift across Worlds 5 to 8 (the headroom measure), Rift Edge Hard 0.40, the Lab's Mega Forge pay found
  - [x] (Done Dec 26: Anchor 2 of 20, "tough, pretty good"; Expert 0.38 locked) Mr. Scott: Rift Edge on Expert
  - [x] (Done Dec 26: Anchor 1 of 20, "perfect"; Hard 0.40 locked) Mr. Scott: Hard at Creature health 111% on the dials, no reading during a wave
  - [x] (Done Dec 26, Studio 7c82bbf, [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-459, S-460, S-461, then sync. Reminder: Hard dial back to 100%
  - [x] (Done Dec 26, [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), all pass) Claude: test S-459, S-460 and S-461
  - [ ] Claude, a quiet session: save new golden plans for Worlds 4 to 7 with robot v3.3 (World 8 Levels 1 to 3 saved, Dec 26 and 27)
  - [x] (Fix written and tested Dec 26, S-463, [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): robot voices at the press, first word lost 32 of 32 before and 0 of 32 after. Built and tested Dec 26, [Test 208](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).) Open, rank 2 ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 5): a phrase read throws away the first half second after the mic opens, so the first word goes amber on a correct read. Confirmed by Mr. Scott's hand check, Dec 26. Claude (Opus): prewrite the fix (keep the settle sound, or hold the button on "Wait") and test it with robot voices. Close before W8-L2 builds
  - [ ] Open, rank 3 ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 6): the word "invent" passed on the mic only with a pause between its parts. Cause not known
  - [x] (Fix written and tested Dec 26, S-464, [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 38 of 38 words heard with downloads failing. Built and tested Dec 26, [Test 208](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).) Open, rank 2 ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 8, reproduced): a word whose sound fails to download is skipped in silence (Hear dropped "faster" and "last"; the silent tap on "Jets"). Claude (Opus): prewrite a second and third try in `audio.ts` and fetch a card's clips when it opens; test with `tools/studio-tests/t206/hear_drop.py`. Close before W8-L2 builds
  - [x] (Cause found Dec 26, [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): the 10 second alarm fired on a late answer from the checker. Fix in S-463. Built and tested Dec 26, [Test 208](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).) Open, rank 2 ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 9, seen twice): the mic does not open for a phrase read within 10 seconds, then works on the next press. Claude (Opus): with the problem 5 fix, make the phrase read use the mic the Forge already holds open, and try once more on a stall
  - [x] (Made better in S-463, Dec 26, [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): quiet is judged against the reader's own voice; a loud room still needs the tap.) Open, rank 3 ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 10): with a TV or room talk, a phrase read does not send itself after the reader stops; the button still works. Claude: look at it with the phrase fixes
  - [ ] Open, rank 4 ([Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 12): Mr. Scott heard "Final wave" when a bonus wave launched. Not reproduced with Send (the game says "Wave 1"). Claude: try a launch by reading the last word; either way give bonus waves their own line or none
  - [x] (Done Dec 26, Studio e6c1ffb; his listen test passes) Mr. Scott: one batch, in order: S-462 (scout report hearing help), S-463 (phrase mic fixes), S-464 (no silent words). One sync after S-464. Then the Done when lists with a headset ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 26, [Test 208](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): all three pass; nothing ranked 1 or 2 is open) Claude: test S-462, S-463 and S-464
  - [x] (Done Dec 26, [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: close Rift Edge (stage 9). Golden set saved: `tools/studio-tests/golden_7c82bbf_w8l1.json`
  - [x] (Done Dec 26) Claude (Opus): the W8-L2 Null Field brief ([docs/BRIEF-W8-L2.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md))
  - [x] (Answered Dec 26: all yes; phrases stay at 3 to 5 words) Mr. Scott: answer the questions at the end of the [Null Field brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md)
  - [x] (Done Dec 26, Studio 19af795; no redo) Mr. Scott: paint the map ([World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), W8-L2-A) and sync
  - [x] (Done Dec 26, [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md)) Claude (Opus): W8-L2 stage 1b, the trace and health on the real map: 0.16 / 0.40 / 0.52 / 0.56
  - [x] (Done Dec 26, Studio a6ea232, [Test 211](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 174 of 180 clips in) Mr. Scott: the Null Field Words batch, S-465 to S-468 ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)); sync after S-467 and after S-468
  - [x] (Done Dec 26, [Test 211](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude, stage 4: check the new clips, rebuild the listening page, the mic test page and the learning card page
  - [x] (Done Dec 27, [Test 212](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): only "biovump" is wrong) Mr. Scott: listen to the new Null Field clips and cards
  - [x] (Done Dec 27: no wrong sounds) Mr. Scott: listen to the seven clips of S-474 and S-475 (synced and checked Dec 27, [Test 213](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), Changed only)
  - [x] (Done Dec 26, [Test 213](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-474 (six missing clips) and S-475 (biovump again), one sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)), then listen to those seven
  - [x] (Decided Dec 27, Mr. Scott) The two-letter blend sounds are accepted as they are. Do not re-record or raise them again
  - [ ] Watch, rank 4 ([Test 211](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 2): about 1 word clip in 7 has a quarter second of near silence before the word. Fix by numbers only if a tap ever feels slow
  - [x] (Done Dec 26, Studio 2cacff6; Claude's stage 6 test passes, [Test 213](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: the Null Field World batch, S-469 to S-472; sync after S-471 and after S-472. Then Claude tests (stage 6)
  - [x] (Done Dec 26, [Test 214](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-473, the "Start fresh on this device" button
  - [x] (Done Dec 26, Studio 7abc826; both pass, [Test 215](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-476 (the Photon Spire's light shows on the road) and S-477 (the AI Studio preview takes words over 12 letters on the mic), one sync
  - [x] (Done Dec 27: his son won Expert with 19 on the Anchor; Expert 0.56 locked) Mr. Scott, stage 8: play Null Field
  - [x] (Done Dec 27, [Test 214](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude, stage 9: close Null Field
  - [x] (Done Dec 27) Claude (Opus): the W8-L3 Hydra Pools brief ([brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md), [card text](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-ORDERS.md), art list Level 3, DESIGN.md 40)
  - [x] (Done Dec 27: yes to all five) Mr. Scott: answer the five questions in the Hydra Pools brief (section 13)
  - [x] (Done Dec 27, Studio 7ba812d; follows the sketch) Mr. Scott: paint the Hydra Pools map ([art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), W8-L3-A), sync, tell Claude
  - [x] (Done Dec 27, [Test 216](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); health 0.28 / 0.42 / 0.56 / 0.56, waves unchanged; open doubt: the Intel cards plan loses Hard) Claude: W8-L3 stage 1b on the painted map
  - [x] (Done Dec 27, [Test 217](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: W8-L3 stage 2, the code and three batches, S-478 to S-487
  - [x] (Done Dec 27, Studio 337aab9, [Test 219](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: the W8-L3 Words batch, S-478 to S-482 ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md); sync after S-481 and after S-482)
  - [x] (Done Dec 27, [Test 219](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): all pass, four clips missing) Claude: W8-L3 stage 4: test the Words batch, rebuild the three sound pages
  - [x] (Done Dec 27, Studio 174e909) Mr. Scott: S-489, the four missing clips, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 27, [Test 223](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): six wrong) Mr. Scott: listen to the 144 new clips ([listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), Changed only) and the five mark lines ([learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html)). Closely: "That plan is impossible!" and "Did you write a telegram?"
  - [x] (Done Dec 27, all four clips pass, [Test 221](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: the S-489 clip checks
  - [x] (Done Dec 27, all three match, [Test 219](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: the three W8-L3 sprites (art list W8-L3-B to D), any time before the World batch
  - [x] (Done Dec 27, synced; Claude's stage 6 test is next) Mr. Scott: the W8-L3 World batch, S-483 to S-486 (sync after S-485 and after S-486); S-487 stays on hold
  - [x] (Done Dec 27, Studio a655d2b) Mr. Scott: S-490, the Net Boat in Hydra Pools, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [Test 220](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
  - [x] (Done Dec 27, passes, health unchanged, [Test 221](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): W8-L3 stage 6 test, with the Net Boat
  - [x] (Done Dec 27, passes, [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-491, the hydra's three small beasts, its card and its picture, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 27, passes, [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-492, three Forge fixes from his play, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [Test 222](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
  - [x] (Done Dec 27, [Test 223](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): six wrong sounds; Hard feels right) Mr. Scott: listen to the new Hydra Pools clips and play the level
  - [x] (Done Dec 27, both pass, [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); "bal" is left for S-495) Mr. Scott: S-493 (no read back) and S-494 (six sounds), then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)); then hear the six sounds (the five mark lines are good, Dec 27)
  - [x] (Done Dec 27, [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Sonnet), after S-494 is synced: check S-491 to S-494, save the golden plans, close W8-L3
  - [x] (Done Dec 27, Studio 9f75816, passes, [Test 225](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-495, the "bal" sound tile, then sync ("bal" is accepted as it is, Dec 27; do not raise it again) ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Holds nothing up
  - [x] (Done Dec 27, [Blackout Hollow brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md)) Claude (Opus): the W8-L4 brief
  - [x] (Done Dec 27: yes to all; the level is renamed Blackout Hollow and the Rift Leech the Gloom Moth) Mr. Scott: answer the five questions at the end of the [Blackout Hollow brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md)
  - [x] (Done Dec 27, Studio d9b1085; follows the sketch) Mr. Scott: paint the W8-L4 map ([World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), piece W8-L4-A; [sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-sketch.png)), sync, tell Claude
  - [x] (Done Dec 27, [Test 226](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); health 0.30 / 0.40 / 0.56 / 0.58, waves unchanged; Expert needs the Nova Bomb, and that is kept) Claude: W8-L4 stage 1b on the painted map
  - [x] (Done Dec 27, in S-502 and S-505; the planned id `riftleech` stays inside the Lab data) Claude, in W8-L4 stage 2: the Studio's planned data still says Leech Hollow and Rift Leech (`riftleech`). The prompts rename them to Blackout Hollow and Gloom Moth (`gloommoth`) and add the decision to the Studio BUILD.md
  - [x] (Done Dec 27, [Test 227](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): W8-L4 stage 2: the passage card code (three reads, sentence by sentence on the mic, the line after a read, "Hear it", "See my pace", tap questions, the saved record), the Nova Bomb, and the three batches
  - [x] (Done Dec 27, all pass, [Test 228](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: W8-L4 S-500 to S-502
  - [x] (Done Dec 28, Tests 235, 236 and 238) Mr. Scott: S-510 (Seal and Scan mic), S-503, sync, S-504, sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)). S-503 saved no clip on Dec 27; both voice prompts now save as they go
  - [x] (Done Dec 28, [Test 239](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md); the passages are on the learning card page) Claude (Sonnet): W8-L4 stage 4: check the clips; rebuild the listening page (with the eight passages, from the ui pack), the mic test page and the learning card page (Read it again and three read lines are new)
  - [x] (Done Dec 28, Studio a7ee3c8, all pass, [Test 239](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: W8-L4 Batch B, World: S-505 to S-507, sync, S-508, sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 28, [Test 239](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): W8-L4 stage 6 test; write the looks test for S-508 (loading glow, ring, falls)
  - [x] (Done Dec 28, Studio 7ab8eef, both pass, [Test 240](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-518 and S-519
  - [x] (Done Dec 28: all lines OK, one clip wrong, [Test 240](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: the learning card lines and the 74 clips
  - [x] (Done Dec 28, [Test 244](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-521
  - [ ] Spanish teacher, with the next batch: the S-521 lines "El mismo texto", "Pronto lo leerás una vez más.", "Hiciste las 3 lecturas."
  - [x] (Done Dec 28, [Test 244](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-520
  - [x] (Done Dec 28, [Test 240](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: check S-518 and S-519, write the re-record, save the golden plans
  - [x] (Done Dec 28: won with 20 on the Anchor, Hard locked at 0.56, [Test 243](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Hard at Blackout Hollow
  - [x] (Done Dec 28, Studio eabd3b4, [Test 244](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: check S-520 and S-521 and close W8-L4
  - [x] (Done Dec 28: the map, the helpers, the story cards and the looks are yes; no limit on the Photon Fortress, because the balance does not call for one) Mr. Scott: answer the five questions at the end of the [Heart of the Rift brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md)
  - [x] (Done Dec 28, Studio c1281ae, follows the sketch) Mr. Scott: paint the W8-L5 map ([World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), piece W8-L5-A; [sketch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-sketch.png)), sync, tell Claude
  - [x] (Done Dec 28, Studio 95635ad, both pass) Mr. Scott: the last two W8-L5 sprites (art list W8-L5-C and D)
  - [x] (Done Dec 28, health 0.22 / 0.32 / 0.42 / 0.45, [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md) section 1b, [Test 245](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): W8-L5 stage 1b on the painted map. Run the robot, Rule 3 and the walls with no limit on the Photon Fortress, with stacks of 3 and 4 among the walls. Search an Expert plan with no Chrono Tower again, and plans built round a Cryo Cannon or a Fire Foam Tower on Hard
  - [x] (Done Dec 29, Studio c9ece64, [Test 248](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: Batch A, Words: S-522, S-523, S-524, S-525, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 29, Studio c9ece64, [Test 248](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: W8-L5 stage 4 after S-525: check the 45 clips, rebuild the listening page, the mic test page and the learning card page
  - [x] (Done Dec 29, Studio c9ece64, [Test 248](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: the new boss picture, the Rift Behemoth ([art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), piece W8-L5-E), then sync
  - [x] (Done Dec 29, Studio c9ece64, [Test 248](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: check the picture (size, outline, closed white gaps with `sprite_holes.py`), set HEART_PIC in `tools/studio-tests/w8l5/s526_patch.py`, pack S-526 to S-530 again, turn the four WAIT lines to ready
  - [x] (Done Dec 29, Studio a417283, [Test 249](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-531, the sound "sunk"
  - [x] (Done Dec 29, Studio 58a433c, passes, [Test 251](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: Batch B, World: S-526, S-527, S-528 and S-529
  - [x] (Done Dec 29, Studio e979713, passes, [Test 251](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-532, the soft computer voice on a first tap
  - [x] (Done Dec 29, passes, [Test 251](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: test S-532 with `tools/studio-tests/s532/stale_tap.py`
  - [x] (Done Dec 29, none wrong, [Test 249](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: listen to the new Heart of the Rift clips (listening page, Changed only; the ten lines on the learning card page)
  - [x] (Done Dec 29, [Test 251](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude (Opus): W8-L5 stage 6: compare with studio-code, play it, the looks of S-529, Rule 3 and the Test Plans on the built level, then Batch C
  - [x] (Done Dec 29, Studio 412fd10, [Test 253](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: Batch C, S-533 and S-534, then sync ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
  - [x] (Done Dec 29: won on Expert, "it is good") Mr. Scott: play Heart of the Rift (stage 8)
  - [ ] Mr. Scott: (not holding the level) read 10 words or story parts of Heart of the Rift on the real mic
  - [x] (Done Dec 29, Studio 412fd10, [Test 253](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: test S-533 and S-534 with `tools/studio-tests/w8l5/looks_all.sh`, save the golden plans, close W8-L5
  - [x] (Done Dec 29, [Test 246](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md) section 1c) Claude (Opus): W8-L5 stage 2: the code and the three batches of prompts (S-522 to S-530)
  - [x] (Done Dec 28, [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md)) Claude (Opus): the W8-L5 brief, the last level (stage 1). Read first: the W8-BOSS row of [WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md), DESIGN sections 7, 38 and 41, the words3 note below, the end scan ([RIFT-SCAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md))
  - [x] (Done Dec 29, Anchor 1 of 20, [Test 247](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [his board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-winning-plan-expert.jpg)) Mr. Scott: finish Blackout Hollow on Expert
  - [ ] Mr. Scott: (not holding the level) read one passage three times on the real mic, "telepathy" and "subtotal" too
  - [x] (Done Dec 28, section 11 of the [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md): edits written, 10 of 10 tests) Claude, in the W8-L5 brief: words2/sprite.mp3 is near its 20 MB limit, so the boss level needs a third word pack (words3): new pack in WORD_PACKS in audio.ts and in scripts/check-audio.mjs, words2 closed
  - [x] (Done Dec 27, synced; they match the art list) Mr. Scott: the three W8-L4 sprites (art list W8-L4-B to D), any time before the World batch
  - [ ] Claude, a quiet session: cut the white gaps out of the Radar Tower's dish (SPRITE_HOLES, look only, Test 221)
  - [x] (Done Dec 27: the brief has no Net Boat and no deep water) Claude, in W8-L4: do not copy the Net Boat or the pool's `waterPolys` from W8-L3 unless the map has deep water
  - [x] (Done Dec 27: the Dec 6 draft pool is replaced; no "meth" tile) Claude, in the W8-L4 brief: the draft pool splits "method" as meth | od; the word check now blocks that tile
  - [x] (Done Dec 26, [Test 210](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: W8-L2 stage 2, the code and the three batches. Includes the "ch says k" checker key, the Photon Spire chain rule, the Gamma Ray glow setting, a road trap at the crossing (does it count creatures on both passes), and how the game takes an Easy wave list of its own
  - [x] (Done Dec 26, Studio 9656c90; all three match the art list) Mr. Scott: the three W8-L2 sprites ([World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), W8-L2-B to D), any time before the World batch
  - [x] (Dec 26: his headset is wired, so the wireless guess is out; the mic slow to open once and the silent first tap on "Jets" stay unexplained, [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 1. Reopen if either happens again)
  - [x] (Decided Dec 26, Mr. Scott) The scout report's Hear button stays word by word. No recorded clips for the reports
  - [x] (Written and tested Dec 26, S-473; waits for Mr. Scott to run it) Claude, with the W8-L2 batch (Mr. Scott, Dec 26): a "Start fresh on this device" button in Builder Mode only. It erases every piece of the game's saved data in this browser (the 12 save keys that start with rift_runners_: progress, settings, student code, shop, voice fits, Rift Scan, Seal reads, unsent report records, Lab runs), after a confirm step, then reloads to the title screen. A web page cannot clear the browser's own history; this clears the game's data, which is what a fresh student needs. Prewritten code. Never on a student screen
  - [ ] **Playtest notes to fix after the build is complete (Mr. Scott, Dec 27, from his play as a student; he said to hold them until then):**
    - [x] (Done Dec 29, S-538 and S-540, [Test 255](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) The first time the crystal speedometer voice message comes up, it is in a robot voice and it talks over whatever is being said. Find the line, give it a recorded clip, and make it wait its turn
    - [x] (Done Dec 29, S-539, all 122 cards, [Test 255](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) The Sound Rule learning card needs retiming: the voice and the lit tiles do not line up. He saw it on the soft c card ("When c comes before e, i or y, it says s, like in ice and fence", example price). Check the timing of every rule card when this is picked up, starting with that one
    - [x] (Written Dec 29 into S-554 and S-555: each part says it is part 1, 2 or 3 of 3 and earns 10 cogs) Before the scans, tell students that they are earning cogs for skins, and for how long
  - [ ] Mr. Scott, after the last level is built: play the whole game as a student with a code on a fresh device (the button above), then give Claude the report data for a last word fix list and a cost estimate per student ([docs/TEACHER-REPORT.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md))
  - [ ] Open (Mr. Scott, Dec 26): in Microsoft Edge the music stops and weapon sounds do not play right. Not tested by Claude (headless Chrome hears nothing). He adds (Dec 26): it is Edge with the AI Studio preview pane, it starts fine and goes wrong a wave or two in, and he has not noticed it in Chrome. He will playtest on the published site in Chrome from now on. Two things differ at once (Edge, and the preview pane), so the cause is not known. Reopen only if it happens on the published site
  - [ ] On hold (Claude, Dec 26: his clean Hard play at 0.40 was close, so the ease came mostly from reading during waves; reopen only if he plays one of these on Hard with no reading during waves and finds it easy): raise Hard on the eight levels of Worlds 6 and 7 with headroom over 1.55 (Hangar Nine, Cloud Deck, Storm Gantry, Vault Gate, Rune Hall, Gilded Crypt, Shifting Sands, Keeper Throne) to World 5's level? If yes, Claude (Opus) sets the numbers in one prompt
  - [ ] Claude: after S-460, judge every World 5 to 8 Expert again with the game's pay; change a number only where Mr. Scott's own play disagrees with it
  - [x] (Done Dec 26, [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): Normal won, Anchor 20 of 20, 81% first try; Normal stays 0.30) Mr. Scott: W8-L1 stage 8, play Normal (Expert and Hard done Dec 26)
  - [ ] Mr. Scott: read 10 Rift Edge words and 5 phrases aloud on the mic (the Latin prefix mic rule and the phrase cards have only heard robot voices)
  - [x] (Done Dec 25, Studio 02faa1d) Mr. Scott: the three W8-L1 sprites ([World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), W8-L1-B to D), any time before the World batch
  - [x] Mr. Scott: the three W7-L5 sprites (art list W7-L5-B to D) (Dec 25, Studio a627dd6)
  - [x] (In S-434) The first W7-L5 prompt adds this line to the Studio BUILD.md decisions: the Shifting Sands mic stays as it is; the vowel slips it cannot hear are left to tap mode (Mr. Scott, Dec 24)
  - [x] Accepted (Mr. Scott, Dec 24), mic only: 62 of 510 wrong robot readings of Shifting Sands words still pass (the checker shows no slip); tap mode is the firm check
  - [x] Mr. Scott: pick the replacement for dr, tr, sl, sm, sn, sk/sc, fl, zhun, frac, ni and flimption on the [blend sound pick page](https://jimmaoscott-lang.github.io/rift-runners/blend-sound-pick.html) (made Dec 24 from the game's own voice, `tools/blend-pick/`). thr and the short o stay: he marked their cards OK (done Dec 24)
  - [x] Claude: package his picks as ready-made audio (S-424, same way as S-180) in Build C (done Dec 24, studio-code/S-424)
  - [ ] Saved plan sets for W4-L1, W4-L2 and W4-L3 are stale (Claude, found Dec 23): `golden_c5ed3b8_w4l1.json`, `golden_eff4008_w4l2.json` and `golden_19b5501_w4l3.json` in tools/studio-tests move on the untouched Studio 0c465c4 too, so they cannot show whether a new change broke those levels. Save new sets on the current Studio with `golden_plans.ts save` (four runs at once, one per difficulty, then `golden_merge.py`), check them once, and move the old ones to docs/archive
  - [ ] Spanish teacher review: Vault Gate lines (five ending tips, intel, scenes, scout questions)
  - [ ] Overlord Spire: Mr. Scott's winning Expert plan is saved (tools/power-plan/step9w6l5/smart/scott_x4.json) but its Lab replay loses around Wave 5; ask him for a Level Report screenshot next time he wins, then make it the saved best plan
  - [ ] Spanish teacher review: the new Overlord Spire lines (intel, scenes, scout questions)
  - [x] W6-L5 boss victory video: S-550 is in and passes (Dec 29, [Test 256](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md))
- [ ] Scout report questions all ask the same thing (Mr. Scott, Dec 18, from his testing): every report asks "What will come first?", and most reports open with "First up is...", so after a minute a student just hunts for the word after "first" and stops reading the rest. Change them up. Claude's plan (reading-instruction call, record it in docs/DESIGN.md):
- [x] Battle orders: can any be answered without reading the whole sentence? (Claude, Dec 24, Test 183) Yes; fixes written as S-413
  - [ ] Check the battle orders the same way: can any be answered from one word's place without reading the sentence?
- [ ] Idea parked (Mr. Scott, Dec 17): a point-target aiming weapon. Claude's note: for the Plasma Cannon, a tap-to-aim override on top of automatic fire keeps the Lab results valid (assume about half the shots land on a better point). Revisit when a later weapon fits, then write the Lab rule first and the prompt after.
  - [ ] Rank 3 (Test 117): Laser Turret "Twin Laser" only draws its second beam; it does no damage (opens in World 5, so it can be bought now). S-258 built and checked (Dec 16)
- [x] Test 119: Mountain Golem rebuild time and Firestorm burn stay as they are (Mr. Scott, Dec 16). Do not re-flag
  - [x] (Done Dec 27, S-496) World 5 cutscene scripts, all five levels ([scripts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md))
  - [x] (Done Dec 27, both pass, [Test 227](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-496 and S-497
  - [x] (Done Dec 27, both pass, [Test 228](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Mr. Scott: S-498 and S-499, the World 5 cutscene pictures
  - [ ] Worlds 6 to 8 cutscenes (Mr. Scott asked, Dec 29). The words are written ([Test 264](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Prompts S-558 to S-569 ([prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
    - [x] (Done Dec 29) Mr. Scott: Batch 1, World 6: S-558, S-559, S-560, S-561
    - [x] (Done Dec 29, all pass, [Test 265](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: test Batch 1 and look at the ten pictures
    - [x] (Done Dec 29) Mr. Scott: Batch 2: S-568 (heads stay in the picture), S-569 (Hangar Nine victory picture again), then World 7: S-562, S-563, S-564
    - [x] (Done Dec 29, passes, [Test 266](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Claude: test Batch 2 and look at the World 7 pictures
    - [ ] Mr. Scott: Batch 3, World 8: S-565, S-566, S-567
    - [x] (Done Dec 29) Mr. Scott listened to "Sand Wraiths" in the Shifting Sands opening: it stays as it is
    - [ ] Claude: test Batch 3
  - [ ] Mr. Scott reads docs/CUTSCENE-SCRIPTS.md and says what to change (Claude edits tools/cutscenes/scripts_source.py and rebuilds; anything changed after S-228 needs its clip re-recorded)
  - [ ] Boss victory videos: Mr. Scott is keeping the ones he has (Dec 29)
    - [x] New ones in and passing: World 1 (S-552), World 6 (S-550), World 7 (S-551)
    - [x] (Done Dec 29, S-553 passes, [Test 259](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Worlds 2 to 5 without the Rift Warden at the end
    - [x] (Done Dec 29, S-556 passes, [Test 261](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) World 8, from Mr. Scott's three clips
    - [x] (Done Dec 29, S-557 passes, [Test 263](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) Captions for the Rift Warden's words in the World 8 video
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

- [ ] Test 174: in a 1093 x 500 window the pause, speed and Stop buttons drop to a second row during a wave and cover part of the top road
- [ ] Test 71: make the kill crystal gauge text larger (label 12 px, number 14 px today)
- [ ] Test 71: record a Leda line for the kill crystal tip; it uses the computer voice today
- [ ] Test 68: the Forge shows students "Voice check: Azure sound scoring"; reword it in a later Forge text pass
- [ ] Optional, paused (Mr. Scott, Dec 15): the Leda clip trial (`tools/leda-trial/make_clips.py`, written and not run; the saved key needs its header changed to x-goog-api-key first). He records with AI Studio as usual for now

## Code cleanup (one prompt at a time, game must play the same after each)

- [ ] C-1: Speech scoring rule table. Today `scoreAzureWord` in `src/lib/speech.ts` is one 750-line function with a hand-written block per sound family. Turn it into one shared checker plus a table of rules, so new sounds (Worlds 4 to 8) are new table rows (Opus designs the table)
- [ ] C-2: Word lists out of `src/data/level1.ts` (4,300 lines) into one file per world, so Claude can run the decodability checker on them directly
- [ ] C-3: Defender recipe format. Each defender's behavior is special-cased in about 26 places in `src/game/CanvasBattleEngine.ts` (4,860 lines); move to one recipe per defender
- [ ] C-4: Small leftovers (World 1 names typed into save loading and fallbacks). Low priority
- [ ] Rule added to BUILD.md with C-1: new sounds, defenders and levels use the shared formats; no new special-case blocks

## Check whether still needed (older items never checked off)

- [ ] Present it as "designed to supplement reading instruction." No claims that it works yet.
- [ ] Expert too easy for a fast perfect reader (W2-L4): Golem and Spike limits (S-18), Lab models extra words, retune Expert (Opus)
- [ ] Optional: W2-L4 Normal Fluent check
- [ ] Rerun All levels, save to docs/BALANCE-RESULTS.md; Claude writes one prompt setting startCrystals and balance for every level
- [ ] Mr. Scott playtests 2 or 3 rebalanced levels; then the Lab check becomes a required step for every new level
- [ ] Claude tests S-23, then sets the Lab's Expert ceiling from W3-L2 (S-23 step 6b) and decides whether World 3 Hard is too hard (Test 19 problem 2: Hard at 80% won 0 of 500 played his way; Normal won 47%)
- [ ] Claude tests S-20, then writes the Stonewatch Pass map and new creatures/defender prompt and the W3-L2 balance prompt (Sonnet for the test, Opus for creature and balance design)

## Fluency and comprehension checks (Mr. Scott's decisions, Dec 6)
- [ ] Mr. Scott says peg, bike, jetch and next, then "nest" for next, on the mic test page (rebuilt from 8eddb92 Dec 7)
- [ ] Before a full class uses speak mode: Mr. Scott decides whether to move the Speech resource (reading-fluency-speech, East US) to Standard S0 with a budget alert, and whether the district pays. Until then, plan on speak mode for one or two students at a time. For 10 students: about $12 to $18 a month on S0, 25 students about $30 to $45 (measured rate, Dec 24, DESIGN.md "Speech costs, measured"); use a $25 budget alert for 10 students, $50 for a class of 25
- [ ] Mr. Scott on the mic test page: 5 correct tries each of jut, jab, jog, chop, shut and shop, plus 2 vowel misreads of each, so Claude can decide the vowel-after-j rule (Test 61 problem 6)
- [ ] Watch (Test 61): grip (g swallowed into r, 50), moth (th heard as t, 49), chib, chot, thab, one try each
- [ ] Watch: grong. If students read it right and miss often, attach a mic test download and Claude checks the Azure numbers or makes it tap only
- [x] (Answered Dec 27 from his mic tries, [Test 218](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): S-488 turns a short first sound with a clean rest of the word into a Sound check) Watch: the 92 limit for a first letter heard as l or r has thin room (correct blank 92 to 97, dropped-letter readings up to 89 over two Azure runs); decide from real mic tries (Test 53 problem 1)
- [ ] Mr. Scott: (S-488 is in and passes, [Test 219](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) read blast and blend in W2-L5 in a normal voice ([prompts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md))
- [ ] Claude (S-488 is tested and the mic test page rebuilt, Dec 27): ask Mr. Scott for a fresh Sheet download after a few levels and compare with 39 refused in 826
- [ ] Claude: "whum" is refused 4 times in 5 for a right reading (w scores 39 to 45, limit 50; Test 218 problem 3). Take it out of W2-L2 or give it its own limit, after a word count check
- [ ] (Look at this in Mr. Scott's next scan read aloud; the test of S-554 used tap mode) Claude: the Rift Scan passage "scan-mine" got 44 of 52 from a perfect reader twice (Test 218 problem 6). Likely cause: the first and last words were cut off, which S-510 fixes ([Test 228](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Check the next Scan after S-510; if it is still low, read it to the checker word by word
- [ ] Claude, with the hub design: battle minutes stop while the tab is hidden (a Dec 25 record shows the 180 minute cap; Test 218 problem 5)
- [ ] Ask Mr. Scott when he next reports mic trouble in a battle: parked mic fix 4, the teacher-only list of the last 20 mic results, would show whether room sound is the cause (Test 218 problem 4)
- [ ] Watch: grace mode passes a swapped first letter (plack, vrog) at 84 or more; check real mic tries before changing (Test 52 problem 3)
- [ ] Music tracks (Mr. Scott, Dec 12): generated by Gemini, so the license is fine. AI Studio banked music_calm.mp3 and music_battle.mp3 in public/assets/audio/music (Studio ae16243, Dec 12), not played yet. Plan: Claude writes one prompt; Mr. Scott uploads the files into AI Studio with it; AI Studio packs a small looping track for Chromebooks, keeps a volume slider, and the music stays silent until then (Test 87).
- [ ] ON HOLD (Mr. Scott, Dec 6): background music. S-114 made the hum worse; S-118 (turn the drone off, hide the slider) is written but not to be run until he asks. Real music is on AI Studio's backlog (its docs/DESIGN.md). Until then the hum stays; a student who finds it hard can set Ambient Music to 0 in Settings.
- [ ] Opus, later: battle orders, scout reports and Seal passages for Worlds 4 to 8

## On hold
- [ ] **Parked mic fixes (Mr. Scott, Dec 25: no changes yet).** Open when he reports student voice trouble after the site is unblocked: [MIC-PARKED-FIXES.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MIC-PARKED-FIXES.md). One question for him there: do students share Chromebooks across periods?
- Phone layout and progress that follows a student between devices
- Cut scenes and story scripts: paused until the end, then redone as static files
- Unreal Engine move

## Old build

The old Claude build stays live at https://jimmaoscott-lang.github.io/rift-runners/ as a backup. No new work goes into it. Its unfinished steps (painted battlefield 3c to 3g, art work orders, Boot Camp, difficulty dials) are replaced by the Studio build, which already has those features.

- [ ] Rift Seal (Dec 19 talk, DESIGN.md "Rift Seal: practice, privacy and the tap path")
  - [ ] Held until the records show a need, and ask Mr. Scott for a go-ahead first: the read again list and the teacher scoring screen
  - [ ] By hand: a headset mic with a low voice on a Chromebook (the "too quiet" fallback may need tuning)
  - [ ] Check the Anchor badge on every new map in its brief (S-272 Charger Ridge, S-300 Skyport Docks)
