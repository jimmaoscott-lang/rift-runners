# Where We Are Now

Updated December 7, 2026 (Test 62): S-112 and S-113 synced and passed; seven prompts still wait (S-119 to S-125). Keep this to one page. Replace old facts instead of adding to them. The longer page from earlier today is saved as `docs/archive/STATUS-2026-12-06.md`.

## The game
- Main build: AI Studio version (`rift-runners-studio`). Play: https://jimmaoscott-lang.github.io/rift-runners-studio/
- Studio on GitHub: c36f203 (S-123, S-119 and S-120 synced Dec 7; Stormspire Keep, W3-L6, is built). Before that: 56466e2 (S-112 and S-113 synced and tested).
- Built so far: World 1 (Level 1 is a spotlight tutorial), World 2, and World 3 Levels 1 to 5. Mistveil Gorge (W3-L4) and The Silver Crown (W3-L5) have their own words and clips and still borrow maps, waves and creatures.
- The title page shows wins by difficulty (E N H EX badges). A Level Report shows after every win or loss.

## Latest news
- Dec 7 (Test 62): S-112 and S-113 passed. Files match studio-code byte for byte, every Power Plan number is unchanged, runs are about 2x to 3x faster on 4 cores, Stop/Close/Resume clean, keep-awake and save warning work, golden plans 0 of 120 moved. S-123 and S-119 to S-122 were not on GitHub, so they were not tested. S-124 released (its patch still applies).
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
1. **Mr. Scott, in AI Studio, in this order:**
   - (Done: S-112 and S-113, Test 62.) If S-123 and S-119 to S-122 were already built in AI Studio, sync now; GitHub does not have them.
   - (Done and synced Dec 7, Studio c36f203: S-123, S-119, S-120. Stormspire Keep is in the game. Quick check passed; full browser test still to do.)
   - S-121, then S-122 (IT Stage 1), then sync.
   - S-124 (Lab rule): ready now; run it before fix round 3.
   - S-125 (speech fixes from the mic test) any time; sync with the next batch.
   - S-126 (re-record shash, juff, fraf, daf and jaze, which Mr. Scott marked wrong on the listening page) any time.
2. **Decided (Mr. Scott, Dec 6):** boss level name Stormspire Keep; Tap only mode OFF by default (the mic stays on; a teacher turns it off if IT asks); no in-game reset for a forgotten teacher code; Builder code off once a custom code is set; Rift Seal passage "The Rift Froze"; reading cards between waves start at 3 a level in World 3 and ramp up (4, 5, then every gap); Level Report rows stay as built. S-121 and S-122 are ready to run, any time, S-121 first.
3. **Next Claude session (Sonnet):** pull the Studio and test whatever was synced (S-123, S-119 to S-122, S-124, S-125) against each prompt's Done when list and the files in `studio-code/`. Opus if S-120 (boss level words) is in the sync.
4. **After Wed Dec 9 (Opus):** fix round 3 (8-seed tune, W8-L1 Photon Cannon, W8-L4 Nova, World 8 second answers, Chrono), after S-124 so nothing is tuned twice.
5. **Spanish supports (Dec 7):**
   - Mr. Scott: give the Spanish teacher `docs/spanish-review/Spanish review sheet.xlsx`; attach the filled sheet to a Claude session when it comes back.
   - Mr. Scott: when the Chromebook arrives, turn on Español, tap a Spanish meaning, and report whether a Spanish voice plays.
   - Next Claude session (Opus): the tap check prompt with prewritten code, then the first-launch language question prompt.
6. **Mr. Scott by hand, no AI Studio needed:** on the mic test page, 5 correct tries each of jut, jab, jog, chop, shut and shop plus 2 vowel misreads of each (for the vowel-after-j rule); play The Silver Crown; listen to Slow blend on place and kind; say "odd" for "old" on the mic; at 125% zoom win Level 1 and look for the Next button; email IT if not sent.

## Waiting or on hold
- S-118 (music off) on hold. Expert hero power on hold. S-93 (save report, look only) any time.
- Power Plan: steps 2 (round 3 leftovers) to 6 still open; new maps, towers and creatures for W3-L4, W3-L5 and the boss wait for the plan to lock.
- Watch items: grong on the mic; grip, moth, chib, chot and thab (Test 61); "job" passes for jab (vowel after j); the 92 start-blend limit; grace mode swapped first letter; Slow and Stop rows ranking above Kills on the Level Report.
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
