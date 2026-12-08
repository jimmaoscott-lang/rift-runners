# Where We Are Now

Updated December 7, 2026 (Test 68): every prompt through S-131 is synced and tested. S-132, S-133 and S-93 are on hold (Mr. Scott, Dec 7). Next: fix round 4 (balance). Keep this to one page. Replace old facts instead of adding to them. The longer page from earlier today is saved as `docs/archive/STATUS-2026-12-06.md`.

## The game
- Main build: AI Studio version (`rift-runners-studio`). Play: https://jimmaoscott-lang.github.io/rift-runners-studio/
- Studio on GitHub: 08c2f1a (Dec 7: S-130 and S-131, Test 68; S-128 and S-129 in 99008d0 and c679c9e, Test 66). Stormspire Keep (W3-L6) is built.
- Built so far: World 1 (Level 1 is a spotlight tutorial), World 2, and World 3 Levels 1 to 6 (Stormspire Keep has its words and clips; it borrows its map, waves and creatures). Mistveil Gorge (W3-L4) and The Silver Crown (W3-L5) have their own words and clips and still borrow maps, waves and creatures.
- Every student sees "Want Spanish help?" once per device (S-129). The teacher note, the Settings progress snapshot and the Forge score readout show only in Teacher Mode (S-130, S-131). With the Spanish voice fit on, the Forge asks for a two-sound tap check when the mic cannot tell an accent from a decoding slip (S-128).
- The title page shows wins by difficulty (E N H EX badges). A Level Report shows after every win or loss.

## Latest news
- Dec 7 (Test 69): Mr. Scott and his son won Mistveil Gorge Expert with three Rails (one win with no Anchor lost; Rail 267 kills, Tesla 69). Mr. Scott decided: the Rail gets weaker (less damage); Claude sets the amount in fix round 4. Bonus-wave stutter traced to creature tints redrawn every frame; fix S-138 ready.
- Dec 7 (Option A, Mr. Scott): build Mistveil Gorge (W3-L4) with Power Plan numbers so he can playtest the new balance before the plan locks. S-135 (map) synced (ff62a62) and checked. S-134 (Sentinel Lens, camo rule, Mist Stalker, Avalanche Ram), S-136 (camo rule in the Balance Lab, which did not model camo before) and S-137 (waves and balance, robot over 4 rolls) prewritten and tested, built by two Sonnet helpers in parallel and checked by Claude. Camo decision: Mist Stalkers are hidden everywhere unless a Sentinel Lens ring covers them; splash and trail damage still hit them; chain lightning does not jump to them.
- Dec 7 (Test 68, Opus): S-130 and S-131 passed. Synced code equals studio-code byte for byte; 18 of 18 unit checks; speech calls unchanged in all modes; teacher note 30 of 30 and Forge readout 16 of 16 at both sizes; Tap only, tap check and the Spanish help question still pass. Wrote S-132 with prewritten code (studio-code/S-132, 37 of 37 unit checks, 22 of 22 headless): the first spoken miss now says "The mic heard something different. Check the (sound), then read it again.", and with Spanish captions on eleven Forge coaching lines show a Spanish line under them. Tap after two spoken misses at full pay not built (DESIGN.md section 8). S-133 fixes the "4-seed tune" note. New Spanish lines for the Spanish teacher: docs/spanish-review/New lines Dec 7.md.
- Dec 7 (teacher note, Opus): S-130 and S-131 written with prewritten code (studio-code/S-130, S-131). S-130: the results support box and the Settings progress snapshot show only in Teacher Mode; students see a small "Teacher note" button that opens Settings for the code (the results screen had no other way to reach Settings). Neutral names (Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions) under "Spanish help on (emergent bilingual supports)"; sound checks counted (asked, right); Spanish voice fit words counted only when the fit changed a miss to a pass, personal voice fit counted apart; every note ends with a caution that speech checking can mishear accents. S-131: Forge score readout Teacher Mode only; Forge button +18 during a sound check. Tested on a scratch copy: 18 of 18 unit checks, speech calls unchanged, 30 of 30 and 16 of 16 headless checks at both sizes (Test 67).
- Dec 7 (Test 66, Opus): S-128 and S-129 passed. Logic files equal studio-code exactly; 31 of 31 and 11 of 11 unit checks; 16 of 517 saved mic tries become tap checks (same 16); ship/chip and peg/pig work at both sizes (right pays 18, wrong is a normal miss); the question card fits at both sizes and Yes, No, Escape, reload and an older save all behave. New problems for the teacher note prompt: the results support list still says "Spanish L1 Voice Fit", Settings shows the Teacher Progress section (IEP/ELL wording) to students, and the Forge button says +12 when a tap check pays 18.
- Dec 7 (Spanish help, Opus): S-128 tap check written with prewritten code (studio-code/S-128). With the Spanish voice fit on, ship said as "chip" in a level that teaches sh/ch (also tch and th), or a short a/o or i/e miss in any level (not before m or n), now gets two sound choices (ship / chip) in place of a pass or a miss. Right counts as the spoken read; wrong is a normal miss. 16 of 517 saved mic tries become tap checks, all on the intended pairs. S-129 written: every student sees one question once ("Want Spanish help? You can change this any time."), Yes turns on all five switches, No changes nothing, and "ELL" and "L1" come off student screens. Test 65 found two student-screen problems: the results screen shows a "Teacher / IEP Note" box with no teacher lock, and the Forge shows Azure's score readout to students.
- Dec 7 (Test 64): S-127 passed. Code equals the prewritten patch, real levels and golden plans unchanged, all Power Plan numbers match. One cosmetic note: the Power Plan tab text says "4-seed tune" (now 8).
- Dec 7 (fix round 3, Sonnet): Tune to ramp now uses 8 seeds and lands green on 49 of 50 Worlds 4 to 8 cells (the four too-easy cells are fixed). Ion Beam breaks phase for 3 seconds in the Lab and Jet Trooper speed is 2.0, which fixes W7-L1 Chrono, W8-L1 Photon Cannon, W8-L2 Photon Spire and W7-L4 Rail on Hard. Expert passes 25 of 25. Still open on Hard: W8-L3, W5-L2, W4-L4 (W8-L4 on the line). All starting healths moved up (S-124 made levels easier). Prompt S-127, nothing a student sees changes.
- Dec 7: Mr. Scott approved the level workflow (docs/LEVEL-WORKFLOW.md): nine stages, three AI Studio sittings per level, an art bank for spare AI Studio time, play check on Normal and Expert. The World 3 art list is ready (docs/ART-LIST-W3.md): all nine sprites can be banked now. World 3 boss decided: The Frostfang Wyrm with Frost Witch helpers.
- Dec 7 (Test 63): S-119 to S-126 all passed. Prewritten code matches studio-code exactly; Level Report buttons on screen at both sizes; Stormspire Keep words match Claude's list (0 flags) and play the right sounds; Tap only mode and the teacher code pass every check; the speech fixes score as predicted (462 of 483 marked mic tries right, up from 454). The Silver Crown's Lab numbers moved because S-124 now counts battle orders (planned). The mic test page needed a one-line fix for Tap only mode; rebuilt from 8eddb92.
- Dec 7 (Test 62): S-112 and S-113 passed. Files match studio-code byte for byte, every Power Plan number is unchanged, runs are about 2x to 3x faster on 4 cores, Stop/Close/Resume clean, keep-awake and save warning work, golden plans 0 of 120 moved.
- Dec 7 (later): Mr. Scott answered the review questions: a Spanish teacher will review the Spanish (sheet ready in `docs/spanish-review/`); the student controls the supports; students are a blend of all three kinds; the school is in Texas; no Chromebook yet. Decisions in DESIGN.md section 8. Next: the tap check prompt (Opus).
- Dec 7: Spanish supports review done (`reports/Emergent bilingual supports review.md`). Most supports should stay. Three gaps: no Spanish speaker has reviewed the Spanish; almost all Spanish audio is the computer voice; the tap check in DESIGN.md section 8 was never built. Sources were read as search summaries, and the audit was a code reading. No prompts written yet; five questions wait for Mr. Scott.
- Dec 7: Azure limits checked. The Free plan allows 1 speech check at a time and cannot be raised; Standard allows 100 at a time (about $1.30 an audio hour with pronunciation scoring, roughly $18 to $20 a month for a class). A full class in speak mode needs Standard. Details in DESIGN.md.
- Dec 6 (night, Test 61): Mr. Scott's real mic test on 82d82d1 (294 tries). The game was wrong on 32 marked tries. Fixable speech causes: first sound clipped (peg, bike, vodge), tch scored low while Azure's own guess was right (jetch, 5 tries), ng after short e heard as n (veng), and no check on the k in x ("nest" passed for next). Fix S-125 written with prewritten code. 11 of the 32 were test page only (Azure busy, tap-only words). Azure said "too many requests" for over a minute at about 5 tries a minute: check before a full class uses speak mode.
- Dec 6 (late): Mr. Scott decided Claude prewrites and tests logic and data code, stores it in `studio-code/` in this repo, and AI Studio copies it when a prompt says so. AI Studio keeps everything a student sees. Rules: `studio-code/README.md`.
- Dec 6 (Test 60): the Level Report (S-90 to S-92) passed. One problem: after a win at 1093 x 614 the Next button is below the screen (fix S-123). S-111 passed with the same Power Plan numbers. New golden plan set saved for 82d82d1 (120 plans).
- Dec 6: prompts written this session: S-119 and S-120 (World 3 boss level words, draft name Stormspire Keep, 61 words, 23 runes, 0 flags), S-121 and S-122 (IT Stage 1: tap only setting, safer teacher code), S-123 (Level Report buttons), S-124 (Lab rule for battle orders, scout reports and Rift Seals). S-112 and S-113 were rewritten to use prewritten code.
- Dec 6: World 3 battle orders and three Rift Seal passages written and checked (docs/W3-ORDERS-AND-SEAL.md, 0 flags).
- Dec 6: old prompts, tests and log entries moved to docs/archive (nothing deleted).
- Earlier Dec 6: W3-L4 and W3-L5 built and fixed (Tests 51 to 59); Lab speed Batch A passed; word plan for W3-L4 to W8-L5 done (docs/WORD-PLAN.md); music fix on hold (S-118); fix round 3 waits until after Mr. Scott's credit reset on Wed Dec 9.

## Do next
1. **Mr. Scott by hand (no AI Studio needed):**
   - Listening page: "Changed only", then "Play changed". It plays the five re-recorded clips (shash, juff, fraf, daf, jaze). Mark any still wrong.
   - Mic test page (rebuilt from 8eddb92): say peg, bike, jetch and next right, then "nest" for next. Also 5 correct tries each of jut, jab, jog, chop, shut and shop plus 2 vowel misreads of each (for the vowel-after-j rule).
   - In Stormspire Keep: tap the s tile in rose and use (z sound). Play The Silver Crown once. Say "odd" for "old" on the mic. Email IT if not sent.
   - Later, not now (Mr. Scott, Dec 7): the rest of the real-mic tap check (thin as "tin" in W2-L2, rip as "rep" and peg as "pig" in W1-L3). Ship as "chip" and chop as "shop" already showed the Sound check. Listen to the tap check line and, on a fresh device (or a private window), the "Want Spanish help?" line.
2. **AI Studio:** nothing queued. S-138 (stutter fix) synced (897dc1a, matches studio-code). Mistveil Gorge (S-134 to S-137) is synced (eee5484) and playable; Mr. Scott on Expert: lost twice, close, feels about right, nothing unfair. S-132, S-133, S-93 and S-118 are on hold.
3. **Next Claude session (Opus, fresh chat):** fix round 4, Rail damage cut first (Mr. Scott's choice), split across cloud sessions; (Hard rule 3 on W8-L3, W5-L2, W4-L4; W8-L4 on the line; inputs listed in CHECKLIST Power Plan step 2). When S-132 comes off hold: test with `s132_forge_spanish.py` and `test_forgeSpanish.mts`.
4. **Fix round 3 done and tested (S-127, Test 64).** Next balance step, after Mistveil Gorge is playable: fix round 4, split across 4 or 5 Sonnet cloud sessions, one per world (Mr. Scott, Dec 7; plan in CHECKLIST), Hard rule 3 on W8-L3, W5-L2, W4-L4 (W8-L4 on the line).
5. **Decided (Mr. Scott, Dec 6):** boss level name Stormspire Keep; Tap only mode OFF by default; no in-game reset for a forgotten teacher code; Builder code off once a custom code is set; Rift Seal passage "The Rift Froze"; reading cards between waves start at 3 a level in World 3 and ramp up; Level Report rows stay as built.
6. **Spanish supports (Dec 7):** give the Spanish teacher `docs/spanish-review/Spanish review sheet.xlsx` and `docs/spanish-review/New lines Dec 7.md` and attach the filled sheet to a Claude session when it comes back. When the Chromebook arrives, turn on Español, tap a Spanish meaning, and report whether a Spanish voice plays.

## Waiting or on hold
- S-132, S-133, S-93 on hold (Mr. Scott, Dec 7). S-132's code was tested on 08c2f1a; if the Forge changes first, recheck it before running.
- S-118 (music off) on hold. Expert hero power on hold.
- Power Plan: steps 2 (round 3 leftovers) to 6 still open; new maps, towers and creatures for W3-L4, W3-L5 and the boss wait for the plan to lock.
- Watch items: v for b in a blend in Spanish mode (vroke, vlaze; computer voices only, Test 63); grong on the mic; grip, moth, chib, chot and thab (Test 61); "job" passes for jab (vowel after j); the 92 start-blend limit; grace mode swapped first letter; Slow and Stop rows ranking above Kills on the Level Report.
- Before release: remove Builder Mode and the dials.

## Separate project
- The district asked for an ELL compliance tracker. It does not belong in this repo.

## Where things are
- Level Report plan: `docs/LEVEL-REPORT.md`
| Need | File |
|---|---|
| Rules | `CLAUDE.md` |
| Prewritten code for AI Studio | `studio-code/` |
| World 3 battle orders and Seal text | `docs/W3-ORDERS-AND-SEAL.md` |
| Lab rule for reading extras | `docs/LAB-READING-EXTRAS.md` |
| IT Stage 1 findings and decisions | `docs/IT-STAGE1-CHECK.md` |
| Open tasks | `CHECKLIST.md` |
| Open prompts | `docs/STUDIO-PROMPTS.md` |
| Recent tests | `docs/STUDIO-TESTS.md` |
| Recent sessions | `docs/SESSION-LOG.md` |
| Balance targets and recent runs | `docs/BALANCE-RESULTS.md` |
| World 3 plan (Levels 2 to 5) | `docs/WORLD3-PLAN.md` |
| Anything older | `docs/archive/` |
