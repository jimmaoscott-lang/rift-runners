# Studio Build Test Reports: Archive

Older test reports, in their original order. Moved December 2, 2026.

## Test 55: Buzz in the background music (December 6, 2026, Opus)

Mr. Scott heard a buzz in the background music that goes away when the Music slider is turned down. Claude read the Studio music code (studio 11e7dcc, `src/lib/audio.ts`, `setMusic` and `applyMusicGain`). No headless play test; headless Chrome cannot hear audio.

1. **Background music buzzes (high confidence).** The "music" is a nonstop drone of four very low synthesized tones: a 73 Hz triangle wave plus 110, 147 and 175 Hz sines, each detuned a few cents. A low triangle wave is buzzy by nature (its overtones at 220, 367 and 514 Hz pass the 280 to 420 Hz filter), and laptop and Chromebook speakers cannot play 73 Hz cleanly, so they rattle. That fits "goes away when turned down." It matters for students because a constant buzz is distracting, and some students with sensory needs will find it hard to work through. Fix: S-114 (sine waves only, one octave higher, no detune, rumble filter, fade-outs, slightly lower ceiling).
2. **Clicks when music changes (medium confidence, from reading code).** `setMusic` stops the old oscillators instantly, which usually makes a pop. Included in S-114.

For Mr. Scott to check by hand after S-114: Music at 10 on a Chromebook, title screen and a battle, listen for buzz and for pops between screens.

---

## Test 54: Fable's Lab speed review repeated; S-108 to S-113 written (December 6, 2026, Opus)

No Studio change to test. Claude repeated the "same numbers" checks from `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md` on scratch copies of Studio 7c7dc69 (balance code identical to the 280360f Fable used; only one word-data line differs). Fable's patches (`tools/lab-speed/fast_patch.py` ABCEDF, `par_patch.py`) applied cleanly. Machine: 4-core cloud container, Node 22.23, Playwright Chromium.

| Check | Result |
|---|---|
| Every built Lab cell (56: W1-L1 to W3-L4, 4 difficulties, with S-80 extras), Lab seed 101 | All 56 lines identical, including the hash of the whole robot report |
| Same, Lab seed 202 | All 56 identical |
| Golden plans (`golden_9fe0712.json`) | 105 output lines identical. The same 2 plans Fable named had already moved before this work (W3-L2 and W3-L3 Expert best) |
| Tune to ramp, 4 seeds, W4-L1 Expert | Identical: health 0.296 after 3 tries, full-result hash cba226883c51b08b, unchanged copy and faster copy with 2 workers |
| Tune to ramp, 4 seeds, W8-L1 Hard | Identical: 0.448 after 1 try, hash cc7cef7fe009f12e, in Node and in headless Chrome with 0 and 4 real Web Workers |
| Alarm, 8 seeds, W8-L1 Hard without the newest tower | Identical, unchanged copy vs faster copy with 4 workers |

Timing (this machine; slower than Fable's):
- All 56 cells: 1,287 s to 676 s at seed 101 and 1,232 s to 649 s at seed 202 (1.9 times; four runs sharing the machine, so only the ratio counts). Fable: 1.86 times.
- W3-L3 Expert, one cell, idle machine, median of 3: 15.7 s to 11.8 s (1.3 times; Fable 1.54). Noise between runs here was about 15%.
- 8-seed alarm, W8-L1 Hard: 131 s (unchanged, machine shared with two golden runs) to 35 s (faster copy, 4 workers).
- Tune to ramp W8-L1 Hard in Chrome: 33 s with the faster battle step on 1 worker, 20 s with 4 workers. Node unchanged copy: 70 s under load.

Verdict: Fable's claims hold. The battle step speedups and the per-seed split keep every number. Expect about 1.5 to 2 times from Batch A and about 3 to 3.5 times total on a 4-core computer once Batch B is in.

Claude's code reading (agrees with Fable): nothing in sim.ts writes to the object getDefenderStats returns (A is safe); creatures are made in one place (spawnCreature) and never change type (B is safe); the range helper keeps the Math.hypot fallback, so it gives the same answer for any radius of 0 or more, and every radius in those three functions is 0 or more (C is safe).

Ranked problems:
1. To watch: **AI Studio could build these carelessly** (medium confidence it matters). The risks are a dropped Math.hypot fallback (S-109), seeds combined in finish order (S-112), and a later prompt writing to tower stats (S-108). Each prompt names its risk, and Claude reruns the full checks after each batch.
2. To watch: **saved Power Plan results near the browser's storage limit.** A full list is about 3.5 MB of the roughly 5 MB the site gets, and a failed save is silent today. S-113 adds a warning.
3. Not measured: a real Chromebook, an 8-core laptop, a hidden tab. Mr. Scott's first Batch B run is the real timing.

Prompts written: S-108 to S-110 (Batch A, sim.ts only), S-111 to S-113 (Batch B, Power Plan on every core and keep awake). Left out (Claude's call): speedup F, the early stop for break-even health, exact-repeat lookup, splitting one robot search.

---

## Test 53: S-103, start blends (December 6, 2026, Fable)

Passed its "Done when" list (Studio 7c7dc69). Lint, build and check:audio pass (878 clips, 0 problem clips).

- The diff touches only speech.ts (the four constants, six new lines and two changed lines, exactly as written in the prompt), one BUILD.md line and the session log.
- AI Studio's first table (before the fix) through the built code (tools/studio-tests/s103_table.mts), plain, grace and Spanish: 90 of 92 right, 0 dropped-letter passes. Same as Claude's scratch copy in Test 52. The two misses are teen blink and male freng, as expected.
- AI Studio ran the 92 readings through Azure again after the fix and put the new table in its session log: 58 of 60 correct readings pass, 0 of 32 dropped-letter readings pass. Claude loaded that second table too: the built code gives the same 92 outcomes in plain mode, and 90 of 92 right with 0 dropped-letter passes in all three modes. The old code on the same rows misses 8 correct readings, and in grace mode passes lank for blank.
- The second Azure run did not give the same scores as the first. The same test voices moved by a few points (female blank 94 to 92, male blank 95 to 97, chromebook frog 80 to 92), and one moved a lot (male freng, r 82 to 96, now passes; chromebook freng, f 59, now misses). So the two misses are teen blink and chromebook freng this time. Still 58 of 60.
- tools/studio-tests/s103b_trial.mts (21 made-up readings, three modes): 0 problems.
- Mr. Scott's 150 saved mic readings (3 fixture files, plain, grace and Spanish): all 450 results identical before and after S-103.
- Browser at 1366 x 768 and 1093 x 614: the game loads, Level 1 runs at 60 frames a second, Mistveil Gorge opens with its four locks, and blank and blink play the right tile sounds and rule card. Only the usual offline 404 and blocked speech-worker messages.

Ranked problems:
1. To watch: **the room around the new limits is thin once both Azure runs are counted** (high confidence on the numbers, low confidence that it matters on real voices). First letter heard as the l: correct blank scored 92, 94, 95 and 97 across the two runs, and the highest dropped-letter reading rose from 88 to 89 (teen lank for blank). The limit is 92, so a correct blank one point lower would miss. First letter heard as another sound: female frog scored 75 against a limit of 75. Both still land on the right side. All of these are computer voices; no change until Mr. Scott's real mic tries are in. If real students read blank right and miss, the 92 can drop to 91 with no dropped-letter reading passing in either table.
2. To watch (carried from Test 52): grace mode passes a swapped first letter (plack, vrog) at 84 or more; teen blink still misses (Azure heard the l as r).
3. To watch (carried from Test 51): theng, tenk and jonk are tap only; the golden plan set predates the Power Plan prompts.

Real mic (Mr. Scott, Dec 6, after this test): he played all of Mistveil Gorge on Expert. Every misread he tried was caught. One problem: **the rune grong was marked wrong when read right** (cause unknown; the test voices passed it 4 of 4). He records it on the rebuilt mic test page next.

Not tested by Claude: a real mic. Read blank, blink and frog right (should pass), then say "lack" when black comes up (should miss). The speech worker cannot be reached from Claude's computer, so AI Studio's Azure table is the only live check.

---

## Test 52: S-104 and S-105, Forge hint names and length dropped; new S-103 written (December 6, 2026, Opus)

Both passed their "Done when" lists (Studio 74bf4c4, one sync for both). Lint, build and check:audio pass (878 clips, 0 problem clips). The diff touches only the files each prompt named.

S-104 (Forge hint names):
- The diff adds hintSoundName next to getWordPattern and changes only the two hint lines, as written in the prompt.
- Browser, tap a wrong choice then Forge (tools/studio-tests/s104_hint.py), 1366 x 768: hill shows "ll", cliff "ff", moss "ss", desk "sk", mist "st", match "tch", sing "ng", and Skyreach Bridge cube still shows "u_e". 1093 x 614: hill, cliff and cube the same. The rule card still opens after the miss. Only the usual offline 404 and blocked network messages.

S-105 (drop length):
- Only the length row left level1.ts. W3-L4 now has 62 real words (12 ng) and 24 runes and matches tools/studio-tests/w3l4_list.py word for word (s102_compare.py, 0 problems). word_check.py in planned-level mode: 0 flags over 2,787 words in 42 levels. The length and lenth clips stay in the sprite, as asked. BUILD.md and DESIGN.md lines are in.

S-103 (the stopped first version, read from the Studio session log):
- AI Studio measured 92 readings and stopped at step 2, as the prompt told it to. Its table shows the first version would have been wrong in two ways: it would have let lack pass for black in three voices and lock for block in one, and it would not have fixed blink, frog or freng, because Azure's top guess for their first letter was u, sh or t, not l or r.
- Claude loaded all 92 rows as made-up Azure results (tools/studio-tests/s103_table.py and s103_table.mts). The current code gives exactly AI Studio's 92 outcomes, so the test copy is faithful.
- New rule (Claude's numbers): first letter heard as the l or r needs 92 (was 99; correct blank 94 and 95, worst dropped-letter reading 88); first letter heard as another sound needs 75 when the l or r is clean (95 or more), with real swaps (b and p, f and v, k and g and the like) kept at 95; any reading where Azure heard the word without its first letter misses. On a scratch copy that compiles: 58 of 60 correct readings pass (was 51), 0 of 32 dropped-letter readings pass, in plain, grace and Spanish modes. Room on both sides: the 92 can move anywhere from 89 to 94, and the clean l or r line can go from 93 up, with the same zero dropped-letter passes (above 95 it starts failing correct freng readings again). 21 made-up cases (tools/studio-tests/s103b_trial.mts), including plack, dlack, vrog and glap: 0 problems. Mr. Scott's 150 saved mic readings: identical in all three modes. Written as the new S-103.

Ranked problems:
1. **blank, blink, frog, freng and frung fail when read right** (high confidence, from AI Studio's real Azure table: 9 of 60 correct readings). Fix: the new S-103.
2. **Grace mode lets lack pass for black today** (high confidence on the table: teen voice, b scored 88 heard as l, and grace only asks for 84). A student on grace who drops the b is told it is right. The new S-103 closes it (92 in every mode).
3. To watch: grace mode also passes a swapped first letter at 84 or more (made-up plack, dlack, vrog and glap at 85 pass in grace, before and after S-103). That is the older grace rule, out of this prompt's scope; check on real mic tries before changing it.
4. To watch: teen blink (Azure heard the l as r at 58) and male freng (r at 82) still miss after S-103. Both are pitch-shifted test voices; check on a real student mic before acting.
5. To watch (carried from Test 51): theng, tenk and jonk are tap only; the golden plan set predates the Power Plan prompts.

Not tested (Mr. Scott checks by hand): sound of the new clips, a real mic on blank, blink, frog and black (after S-103), the speak-mode hint wording on a real mic (same helper as the tap hint, so it should match).

---

## Test 51: S-101 and S-102, Mistveil Gorge endings and words (December 6, 2026, Opus)

Both passed their "Done when" lists (Studio 11be3a6 for S-101, 280360f for S-102), with three follow-ups (S-103 to S-105). Lint, build and check:audio pass (878 clips, 0 problem clips). S-102 was marked "on hold until the Power Plan allows new levels" but was run and synced; Mr. Scott's son is checking with Mr. Scott.

S-101 (speech, rule cards, Spanish):
- Diff touches only the seven listed files.
- Mr. Scott's saved mic readings (3 fixture files, 150 readings, plain, grace and Spanish modes): all 450 results identical before and after S-101.
- Made-up Azure results (tools/studio-tests/s101_speech.mts): 32 of 32 as expected. sing, think, bank, length, match, hill, moss, help, next, desk, mist and freng pass when read right in plain, grace and Spanish modes. sin for sing, thin for thing, thin and thing for think, sing for sink, lenth for length (when Azure labels the ŋ), mash for match, hash for hatch, held for help, net for next and fren for freng miss. king, long and blink, which existed before, still pass. A weak ng (60, with n heard) now misses where it passed before, as intended.
- inferWordPatterns gives the right key for all ten new endings. Of the 283 words in Worlds 1 to 3, only blast picks up a new key (st_end), and blast scores the same as before on 2,304 made-up readings.
- getPatternRule returns all twelve new entries; sk_end plays the sound sk.
- In Spanish mode mash passes for match. That comes from the older rule that lets ch and sh stand in for each other for Spanish speakers, the same as in World 2. Kept (Claude's call).

S-102 (words, clips, level):
- The built W3-L4 matches tools/studio-tests/w3l4_list.py word for word (tools/studio-tests/s102_compare.py): 63 real words, 24 runes, every tile, tap choice, Spanish meaning, vowelSound and cognate mark. The six review words are exact copies. Every word, choice and rune has a clip; the six new sounds, five aliases and four rule clips are present; every new real word has a Spanish dictionary entry. word_check.py in planned-level mode: 0 flags.
- Level wiring: locks ng, nk, tch, floss; W3-L3 now leads to W3-L4; World 3 subtitle, level order, map and the reused Skyreach Bridge cutscene images are as asked. scripts/check-audio.mjs also changed (not on the file list); it only teaches the checker the five aliases, so it is fine.
- Golden plans (golden_9fe0712.json) give identical results before and after S-101 and S-102 (102 same, 2 moved both times; the 2 moved lines come from the Power Plan prompts before them). Neither prompt touched the Lab.
- Browser, W3-L4 on Normal at 1366 x 768 and 1093 x 614 (tools/studio-tests/s102_soundkeys.py): the lock bar shows ng, nk, tch and ll. Tiles and Slow blend play the right sounds for sing, hill, think, match, cliff, moss, still, help, freng, hope and length (the ll, ff and ss tiles play one sound). Rule cards after a miss show and play the right rule, key word and sound (cliff shows ff /f/ and the floss rule). W3-L3 still plays the same sounds as in Test 41. Only the usual offline 404 and blocked speech-worker errors.
- AI Studio's Azure benchmark (Studio session log, S-102): 218 of 228 correct readings of new words passed, 83 of 96 runes, 48 of 52 swaps caught. theng, tenk and jonk are tap only (Azure cannot judge them), following the Nov 29 decision.

Ranked problems:
1. **blank and blink fail when read correctly** (high confidence, from AI Studio's benchmark). blank passed 1 of 4 voices, blink 2 of 4, freng 2 of 4, with the rest of the word at 92 to 100. Cause: the start-blend check in speech.ts misses any blend where Azure's top guess for the first letter is the l or r that follows it, unless that letter scores 99. In blank, Azure often hears the b as l (the two sounds run together). A student who reads blank right would be told it is wrong. Fix: S-103 (measure, then set a cutoff).
2. **"lenth" passes for "length", and the tap choice teaches a regional pronunciation as wrong** (high confidence). Azure's dictionary accepts /lɛnθ/ for length, so the ŋ check never runs. Many speakers, including many in the Gulf South, say "lenth," and tap mode marks that choice wrong. Claude's call: drop length from W3-L4 (12 ng words remain; its clips stay). S-105.
3. **The Forge hint shows internal names** (high confidence, seen on screen). After a miss on hill, cliff or moss the hint reads 'Look at the "floss" sound, then try again.' desk and mist would show "sk_end" and "st_end". The speak-mode hint does the same. Fix: S-104.
4. To watch: three of 24 runes are tap only (theng, tenk, jonk). Fine under the Nov 29 decision; replace them if a later rune list runs short of speakable runes.
5. To watch: the teen test voice missed a few vowels (thank, tank, fetch) and a b (batch). Single-voice misses on a pitch-shifted voice; check on a real student mic before acting.
6. Housekeeping: the golden plan set predates the Power Plan prompts (2 moved lines). Save a new set after fix round 3.

Not tested (Mr. Scott checks by hand): how the 169 new clips sound (sing with no hard g, length with no k, short o in off and moss, crisp ch in the tch words), the four rule clips, a real mic on blank, blink, sing and think, and Spanish captions on screen.

---

## Test 50: S-88, creature health spread, robot fix plan step 6 (December 4, 2026, Sonnet)

Passed (Studio 9fe0712, robot v2.8). Lint, build and check:audio pass (704 clips, 0 problem clips). Only the six named files changed, and the decision is in BUILD.md.

- Every target cell, Lab seeds 101 and 202 (104 cells): all identical to docs/balance-sweeps/step6-raw/sp08_101.txt and sp08_202.txt (run time column aside). Studio runs: step6-raw/studio_v28_101.txt and studio_v28_202.txt.
- Golden plans against b046104: 83 same, 21 moved, every line identical to step6-raw/golden_08.txt. New golden set saved for 9fe0712 (tools/studio-tests/golden_9fe0712.json); it replays with 0 moved.
- Browser, W1-L1 and W3-L3 on Normal at 1366 x 768 and 1093 x 614, 200 spawns per type: W1-L1 Wisp 8 to 10, Rift Splitter 65 to 76; W3-L3 Rime Hound 18 to 21, Rift Splitter 32 to 37. Thornking and Iron Warden are the same number every time. Health bars start full. Natural Wave 1 creatures show the spread. Only the usual offline 404 and blocked network errors.
- Split children get no roll: every Wisp from a split had the same health (9 in W1-L1, 4 in W3-L3). They do not follow the parent's spread there, because the existing split rule never scales a child below its base (the parent has less than its base 140 on these levels). S-88 did not change that rule.
- The scripted student (playtest_level.py, Level 1 Normal, every word right) lost on this build (2 of 2) and also on the build before S-88 (f257463, 2 of 2). The script never upgrades, so this is no sign of a change from S-88.

Ranked problems:
1. None from S-88.
2. To watch (low confidence): the scripted student losing Level 1 Normal with perfect reading. The Lab and golden plans win it easily. Check a real first try on Level 1 with a student, or rework the script, before changing anything.

Not tested: audio, real mic, speech worker, Tap extra row, how the spread feels to a person.

---

## Test 49: S-85, S-86 and S-87, robot fix plan step 5 (December 4, 2026, Opus)

All three passed (Studio f257463, robot v2.7). Lint, build and check:audio pass (0 problem clips). Only Lab files, BUILD.md and the session log changed; the game engine was not touched. The sim.ts change sits inside the Lab's leftover spending only. Three decisions are in BUILD.md.

- Every target cell, Lab seeds 101 and 202 (104 cells), against the "New" columns of docs/balance-sweeps/2026-12-04-step5-habits.md: all 104 identical. Random plans win, Rail share, no-Rail wins, best plan (and its towers), good plan, unspent crystals and Best without Rail all match. Raw output: docs/balance-sweeps/step5-raw/studio_v27_101.txt and studio_v27_202.txt.
- Examples: W3-L3 any 78 / 24 / 10 / 2 (seed 101); W2-L2 Normal 77; W1-L2 Expert 56; W3-L1 Normal Best without Rail 100W 100A.
- Golden plans against b046104: 104 same, 0 moved (no game change).
- Screen, Skyreach Bridge at 1366 x 768 and 1093 x 614: header says Robot v2.7; "Best without Rail  Easy 100W 96A | Normal 60W 56A | Hard 0W 0A | Expert 0W 0A" sits under the Rail openings row, fully on screen at both sizes, and Copy results includes it. W1-L1 shows no such line. No page errors (only the usual offline 404 and blocked network messages). The run took about 4 minutes in the browser.

Ranked problems:
1. On Hard and Expert, no plan without a Rail Turret wins W2-L3, W2-L5, W3-L3 or any Expert level except W2-L2 (20% wins). High confidence in the Lab. This is the evidence for step 8 (the bigger Rail question), not a bug.
2. Most Rail levels still read "Too hard" on random plans, and World 1 numbers moved (W1-L2 Expert 28 to 56, W1-L3 Expert 28 to 16). Expected; targets get re-picked and every level retuned once at step 7.
3. Builder Mode at 1093 wide: the page behind the Lab still runs 47 px wide (same as Test 48 problem 3). Builder only. Small, fix later.

Not tested: audio, real mic, speech worker, Tap extra row.

---

## Test 48: S-84, Rail openings out of the random plans (December 4, 2026, Sonnet)

Passed (Studio 1326f08). Lint, build and check:audio pass (704 clips, 0 problem clips). Only Lab files, BUILD.md and the session log changed.

- Seed 101, main seed: W3-L3 any 86 / 31 / 15 / 2. W3-L3 (all four), W3-L1 Expert, W2-L4 Expert, W2-L5 Expert and W2-L3 Hard match the scratch table on random win, Lab W and A, best, good and the Rail openings row.
- World 1 and W2-L1: all 24 target cells identical to 3098c5c (random win, Lab, best, good, plans counted). No Rail openings row.
- Golden plans against b046104: 104 same, 0 moved.
- Screen, Skyreach Bridge at 1366 x 768 and 1093 x 614: robot v2.4, Rail openings line under Tap's place and fully on screen, Copy results includes it. W1-L1 prints no such line.
- Test plans, W3-L3, against 3098c5c: only the version and "#18 robot best without" lines differ (robot best plan changed, as expected). Alarms unchanged: Rail Turret required on Hard; Spike Pit and Rift Crystal Launcher unused.

Ranked problems:
1. Most Rail levels now read "Too hard" on random plans. Expected. No level changes until step 7, after the targets are re-picked.
2. W3-L3 best plan without the Rail wins 0 of 8 on Normal, Hard and Expert (medium confidence, Lab only). Step 5.
3. At 1093 wide in Builder Mode, the top bar behind the Lab runs 47 px wide and pushes the Settings button off the edge (high confidence). Builder only; S-84 did not touch that file. Small, fix later.

Not tested: audio, real mic, speech worker, Tap extra row.

---

## Test 47: S-82 and S-83, test plans and tower alarms (December 4, 2026)

Both passed (Studio 3098c5c). Lint, build and check:audio pass (704 clips, 0 problem clips). Only Lab files changed.

- Plans 1 to 16 (W1-L1, W2-L3, W3-L3): 187 of 188 draft lines match. The one difference is W2-L3 Hard plan 6: Studio says FAIL, the draft said PASS. Studio is right. The draft judged plan 6 before plan 7 had run.
- Checks 17 to 20: all 80 lines match.
- Alarms worked from the check lines: W1-L1 Archer too strong alone (Hard, Expert) and required (Easy, Normal, Hard). W2-L3 Rail required on Hard, Spike Pit unused. W3-L3 Rail required on Hard, Spike Pit and Rift Crystal Launcher unused. Mr. Scott's W3-L3 alarms match.
- Old Run, W3-L3 seed 101, compared with cb9f99c: only the robot version text differs.
- Screen, W3-L3: Stop works, Copy test plans matches the headless text, nothing off screen at 1366 x 768 or 1093 x 614, no page errors. The run took about 80 s.
- Golden plans check against b046104: 104 plans the same, 0 moved.

Ranked problems:
1. W3-L3 Hard needs the Rail Turret: the robot's best plan wins 8 of 8 with it and 0 of 8 without (high confidence in the Lab, not checked by a person). Judge at steps 5 and 7.
2. The Rift Crystal Launcher, the new tower on W3-L3, is in no winning plan on Normal, Hard or Expert (medium confidence: few fixed plans use it and the robot may play it poorly). Look at step 5.

Not tested: audio, real mic, speech worker.

---

## Test 46: S-80 and S-81, Lab robot v2.1 (December 4, 2026)

Both passed (Studio cb9f99c). Lint, build and check:audio pass (704 clips, 0 problem clips).

- Old numbers: W1-L1, W2-L5 and W3-L3 at seed 101 compared with b046104: all 48 cells match on Lab W and Anchor, best and good plan numbers, grades and plans counted; suggestions match.
- Random plans win changes only on target cells that earned extra seeds. W2-L5 Normal reads 48% on 8 seeds (single seed 54%) and turns from green to yellow.
- Claude's own 8 seed runs (pool_any.ts): W3-L3 Expert 23.1 +-2, W2-L5 Normal 47.8 +-2, W1-L1 Hard 40.9 +-2, all matching. Tap row 88 / 50 / 38 / 16 matches. S-80 lines for W2-L5 Normal and W3-L3 Expert best plan match proto_step2.ts.
- Screen, Skyreach Bridge with tap rows, 1366 x 768 and 1093 x 614: version in the header, error bars, Tap row, Checks box closed by default and opening. Run took 185 s in headless Chrome.
- Golden plans check against b046104: all 104 plans the same, 0 moved.
- Bottom bar change Mr. Scott made directly (f990e53), W3-L3 at 1093 wide with Spanish on: all cards, Loadout and Intel on screen, no clipped text. The "Won't launch wave" label is gone.
- Console: only 404 and blocked network messages expected offline.

Ranked problems:
1. The full Lab runs longer: three levels took 394 s before and 650 s now on Claude's computer, about 65% more (high confidence). Cause: extra seeds fired on 9 of 12 target cells. This is what S-81 asked for.

Step 3 draft findings (testPlans_proto.ts, docs/balance-sweeps/2026-12-04-test-plans.md):
- Archers alone win W1-L1 Expert 8 of 8.
- Skyreach Bridge Normal and Hard: the robot's best plan wins 0 of 8 with its Rails swapped out.
- Skyreach Bridge: of the fixed plans, Gravity cluster is far the best on Normal; none wins Hard 6 of 8, while the robot's best plan wins 8 of 8.

Not tested: audio, real mic, speech worker.

---


## Mr. Scott playtest and step 2 prep: Skyreach Bridge Expert after the Rail limit (December 4, 2026, Opus)

No new Studio build on GitHub (still b046104). Mr. Scott's label fix (remove "Won't launch wave") was made directly in AI Studio and shows correctly in his screenshot; it reaches GitHub with the next sync.

Playtest (screenshot, Builder Mode, playtest buttons): Skyreach Bridge Expert won on the first try, Rift Anchor 17 of 20 (85%) going into the Bonus Surge. Build: 3 Rail Turrets around the first bridge, Ember Cannons in the center, a Rift Crystal Launcher by the Rift. He says the level is still pretty easy. This agrees with the Lab: Expert ramp target about 80% Anchor, Lab Anchor 100. No retune now: the level is retuned once at BOT-FIX-PLAN step 7.

Scratch prototype of step 2 (`tools/studio-tests/proto_step2.ts`, seed 101, 20 fresh rolls):

| Cell | Best plan on Lab rolls | Best plan on fresh rolls | Old good plan | Good first try (90th pct random) | Break-even health | Kill share | Random plans win |
|---|---|---|---|---|---|---|---|
| W3-L3 Expert | 100W / 100A | 100W / 96A | 100W / 98A | 100W / 78A | 1.23x | 47% | 24 |
| W2-L5 Normal | 100W / 89A | 95W / 63A | 100W / 80A | 95W / 66A | 1.21x | 54% | 54 |
| W1-L3 Hard | 100W / 96A | 100W / 80A | 95W / 69A | 100W / 84A | 1.39x | 30% | 49 |

- The best plan reads high on its own rolls, by 4 to 26 Anchor points. Today's Anchor grades are inflated.
- Break-even 1.2 to 1.4x: the robot's best plans still win with 20 to 40% more creature health.
- The 75th percentile of random plans loses W3-L3 Expert every time; the 90th percentile is a fair "good first try".
- Extra cost per target cell about 2 seconds (Lab search about 8 seconds).
- Golden plans saved for b046104 (`tools/studio-tests/golden_plans.ts`, `tools/studio-tests/golden_b046104.json`): best plan and good first try for every target cell, 20 fixed rolls each. Run `check` after every sync.

S-80 early check (Mr. Scott's pasted Skyreach Bridge results, before sync): version line present; every checks number matches the prototype. Normal shows the robot's "best plan" (65W / 58A, break-even 1.04x) doing worse than its good first try (100W / 94A): the search ranks plans on one roll. Feeds step 5.

S-81 early check (screenshot, before sync): error bars correct on all 8 numbers; pooled Normal 60% +-3 (4 seeds), Expert 23% +-2 (8 seeds), both green. Tap readers: Easy 88, Normal 50, Hard 38, Expert 16 (speak 91, 56, 48, 24). Tap readers win Expert about a third less often; note for step 7.

Ranked problems:
1. Best-plan Anchor is measured on the rolls it was picked on (high confidence). Fix: S-80 reports fresh rolls; grading switches at step 7.
2. Skyreach Bridge Expert is easy for a strong player (high confidence; Mr. Scott and Lab agree). Waits for step 7.

---

## Test 45: S-77, S-78 and S-79 synced (December 4, 2026, Sonnet)

All three passed (Studio c50ffd4, 5090c74, b046104). Lint, build and check:audio pass (704 clips, 0 problem clips). No console errors in the Chrome runs apart from the expected offline ones. Tested on Skyreach Bridge at 1366 x 768 and 1093 x 614; W1-L1 was not run.

- S-77: student view has no playtest row; Teacher Mode shows three buttons. Normal and Expert: pay matches FORGE_CONFIG (speak 18, rune 25, tap-only word 12; 2nd try 4, Expert 6 real and 13 rune; 2 misses 3), 8th clean word adds 115, a miss resets the streak and lowers the lock count, missed-twice words enter the practice queue and come back, no dialog, 0 mic requests.
- S-78: every DEFENDERS.foam number unchanged; s69_71.py foam, frostproof and wyvern results hold; Ember burn starts after 2 s and the Crag Troll stops healing at once. W3-L3 Lab (seed 101) matches 7204e09 except Easy random 92 to 91. Crystals sit on the body (Brute, Wisp, Rime Hound, Crag Troll), red-hot when Ember, shown in Reduced Motion. Rime Hound and Spire Wyvern cards: 81 words tapped, 0 without a clip. Sprite 38 KB.
- S-79: diff touches only the four files. 4th Rail refused by engine and by a real click, with the toast; selling one frees a spot; Golem and Spike Pit stay at 2; wall6 now logs the limit and wins 0 of 8; W3-L3 Expert 0.35 random plans 22% (predicted 22), best plan 100W/100A.
- AI Studio also built the cancelled S-74 look inside c50ffd4. S-78 replaced it. BUILD.md still carries the old S-74 line, followed by the S-78 line that replaces it.
- Lab shift from the Rail limit (docs/balance-sweeps/2026-12-04-rail-limit.md): biggest drops in random plans win are W3-L1 Expert 24 to 12, W3-L2 Expert 23 to 11, W3-L2 Normal 57 to 44. W3-L1 Normal rose 56 to 71. Expected; retune once at BOT-FIX-PLAN step 7.

Ranked problems:
1. The playtest row says "Won't launch wave", but a press counts like a real read, so the last word before a wave launches it (high confidence; Claude's S-77 prompt asked for both). Fix: remove that label (small, direct to AI Studio).
2. At 1093 x 614 with all Spanish supports on, Loadout covers the end of the Rift Crystal Launcher card (high confidence, cosmetic; same as Test 43).

Mr. Scott should check by hand: crystal grow, shatter and Crystal Bloom in motion; Skyreach Bridge Expert with his son; sound of the new intel card clips.

Headless limits: no audio heard, no real mic, no speech worker.

---

Tests 1 to 24 and the code structure review are in `docs/archive/STUDIO-TESTS-ARCHIVE.md`.

---

## Test 44: Rail stack and Fire Foam look, Skyreach Bridge (December 3, 2026, Opus)

No new Studio build (still 7204e09). Lint and build pass. Lab work on a scratch copy only; numbers in docs/balance-sweeps/2026-12-03-rail-foam.md.

- Rail stack confirmed on the robot: six Piercing Rails and nothing else win Expert 8 of 8, losing Anchor only in Wave 1. With no pierce the same wall loses by Wave 4. A higher Rail price alone never stops it. Pierce weakening 40% per creature plus 50 more per extra Rail does (wall 25% wins at health 0.35, 88% with only 25% Anchor at 0.34).
- Every winning robot plan in every Rail level uses 3 to 5 Rails. Weakening pierce game-wide dropped all six Expert levels with Rails far below target and made W3-L1 Expert unwinnable, so the fix is a Skyreach Bridge Expert trial first (S-76).
- Fire Foam look, from the code: a foamed creature gets four fixed dots 5 to 7 px wide at mid body, the same on every creature, and no tint. That is the "flashlight". Mega Splatter has no look of its own beyond a bigger ring. Wildfire flames are 7 to 8 px tall. Fix: S-74 and S-75. Wildfire waiting 2 seconds to light changes no Lab number.
- Not done: headless screenshots of the foam. The local test web server was refused by this session's safety check, so nothing was played in Chrome this session.

Ranked problems:
1. Rail stack wins Expert with no other plan (high confidence, Lab and Mr. Scott's play agree). Trial: S-76.
2. Fire Foam does not look like foam (high confidence, code and Mr. Scott). S-74, S-75.
3. Fire Foam is weak in Lab plans: no best or good plan buys it, and Mr. Scott's build with foam did worse than Rails alone (medium confidence). Watch after S-74 to S-76; retune with the son's result.

Mr. Scott should check by hand: the foam coat and Wildfire after S-74 and S-75; Expert after S-76 (he and his son).

Headless limits: nothing played in Chrome this session; no audio, no real mic, no speech worker.

---

## Mr. Scott playtest: Skyreach Bridge (December 3, 2026, after Test 43)

Expert, Fluent income every round (Builder Mode).

- First game: won with 7 Anchor left without much difficulty.
- Second game (screenshots in chat): Anchor 20/20 into the Final Wave, 18/20 at Bonus Surge. Build: one Fire Foam Tower by the Rift and Rail Turrets (piercing specialty) grouped where the first bridge meets the center spire, two more added by the Rift for Waves 6 and 7, a Tesla Spire at Bonus Surge. One leak while he tried to show the fire effect.
- Rail piercing "wiped out everyone". Rime Hounds were never a real challenge against a Rail array.
- Fire Foam is disappointing. He expects globs that visibly coat creatures like the Bloons glue gunner, then flames bursting out after a few seconds at full upgrade. Now it looks like creatures carry a flashlight (small orange dots). Mega Splatter shows no visible splatter. Wildfire looks "pretty bleh".
- His son will play test tonight for a second opinion.

For the next session (Opus):
1. Foam look prompt: coating on the creature body, splat burst for Mega Splatter, delayed flames for Wildfire. Test 42 checked foam mechanics and did not judge the look well enough.
2. Rail piercing on Expert: the straight first bridge may let one shot pass through the whole line. Compare a Rail stack plan on the Lab robot with the best plan before changing numbers. Test 43 already showed Expert best plan 100% wins and 99 Anchor.
3. Wait for the son's result before final balance numbers.

---

## Test 43: S-72 and S-73 synced (December 3, 2026, Sonnet)

Both passed (Studio 5e00104 and 7204e09). Lint, build and check:audio pass (704 clips, 0 problem clips). No console errors apart from the expected offline ones.

- S-72: the two bot.ts lines match. All 48 rows for W1-L1 to W3-L2 (seed 101) are identical to a fresh run of the pre-S-71 robot (3813bd8). The same commit also changed src/App.tsx (bottom bar spacing), the small Loadout cover fix.
- S-73: only W3_LEVEL3 waves and balance changed. Seed 101: Easy 92 random (100W / 100A), Normal 61 (90 / 87), Hard 54 (100 / 100), Expert 22 (100 / 99). 8 rolls: random plans 91 / 65 / 46 / 26, matching the design.
- Headless at both sizes: one Rime Hound at 9 s in Wave 1, one Spire Wyvern at 10 s in Wave 2; Stonewatch Pass keeps its own waves. Frostproof, foam and wyvern rules hold.
- Intel cards: every tapped word plays a clip. "run" showed nothing on its first tap while the word sound file was still loading; it played on three later taps.

Ranked problems (cosmetic):
1. At 1093 x 614 with Spanish on, the bottom bar is 16 px too wide and Loadout covers the end of the Fire Foam Tower card (high confidence). Fixed at 1366 and at 1093 in English.
2. The Loadout fix also hides the placement hint text at the right of the bottom bar on screens narrower than 1536 px, which includes school Chromebooks (from the code; high confidence). That text includes the "Placing ..." guidance. Ask Mr. Scott whether he misses it.

Mr. Scott should check by hand: play Skyreach Bridge once on Normal; look and sound of hounds and wyverns.

Headless limits: no audio heard, no real mic, no speech worker.

---

## Test 42: S-68, S-69, S-70, S-71 synced (December 3, 2026, Opus)

All four passed their own checks (Studio aaab1bb holds S-68 and S-69, 3813bd8 S-70, 09af1f4 S-71). Each diff touches only its listed files plus new art and 24 card word clips. Lint, build and check:audio pass (704 sprite clips, 0 problem clips). Console clean apart from the expected offline errors. One problem found in the Lab robot (problem 1), caused by Claude's own S-71 wording.

- S-68: only the one line in speech.ts changed. `s65_ju.mts`: cube passes; cub, cab, cut and hub (for hube) now miss (all passed before). `s64_speech.mts`: all 24 cases as expected. `mic_replay.mts`: 150 saved tries in plain, grace and Spanish modes score exactly as before. The benchmark step was skipped (AI Studio stall), so Mr. Scott should still say cube and cub once.
- S-69: AI Studio's painting has its own layout (rift top left, a question-mark road that loops over the big center spire, a straight second bridge down to the Anchor on the lower spire). Different from the prompt's sketch and fine. The road traced in pathUv sits on the painted road the whole way, both bridges included (`overlay_w3l3.png`). No-build areas cover clouds, cliffs, both bridges and the arch; towers fit on all three spire tops and inside the loop. The first bridge falls inside the first quarter of the trail, so trail defenders cannot go there (existing rule); the second bridge takes a Spike Pit. Rift Locks corner is clouds only. Road length 1,957 px (Stonewatch Pass 3,300), so creatures cross faster: a brute takes 22 s at Normal, a Rime Hound 9 s.
- S-70 (`s69_71.py`, both sizes): Fire Foam never shoots fliers; Level 1 foams exactly 3 of 6 bunched creatures for 2.5 s at slow 0.55; the slow lasts 2.5 s after the tower is removed, then ends; Wildfire Foam burns a Crag Troll about 13 HP per second with no healing while foamed, and healing returns after foam and burn end; Mega Splatter foams exactly 12 of 15. Game and Lab sim code match line for line. Sprite keyed cleanly; foam blobs and flames draw on creatures.
- S-71: Rime Hound ignores the Frost ring (slow 1.0, "Frostproof!" shown once), the Glacier freeze (0 frozen frames, brute 88) and Time Freeze; Blizzard damage still hurts it; Fire Foam slows it. Spire Wyvern takes no damage from Foam, Acid, Spike Pit or Golem; Archer, Tesla and Rail hit it; armor 0.3 (20 arrow damage does 14). Intel card text matches the prompt. The cards do not appear yet because the creatures are in no wave (expected until S-73).

Ranked problems:
1. The Lab robot's new fast-pack rule (speed 2.0 or more) also fires on Wisps, Bats and Cinder Imps, so the robot builds differently in older levels and their Lab numbers drift from the tuning (high confidence; Claude's prompt wording). Seed 101 before and after: W1-L2 Normal random 66 to 52 and best plan 100W/99A to 70W/62A; W1-L1 Normal 56 to 47; W1-L2 Expert 28 to 39. The game is unchanged; only the measuring moved. Fix: S-72 (two lines). Tried on a copy: all 48 older rows match the old robot exactly.
2. At 1366 x 768 (Spanish off) and 1093 x 614 (Spanish on) the Loadout button covers the right end of the Fire Foam Tower card by 8 to 12 px, cutting its name to "Fire Foam Towe" (high confidence, cosmetic; the card still works). Small enough for Mr. Scott to give AI Studio directly.
3. Skyreach Bridge still uses the Stonewatch waves, so the new creatures never appear (expected). Fix: S-73, designed on the robot with S-72 in place.

Mr. Scott should check by hand: speak mode cube and cub; how the hounds and the wyvern look moving; the foam splash and burn look.

Headless limits: no audio heard, no real mic, no speech worker.

---

## Test 41: S-64, S-65, S-66, S-67 synced (December 3, 2026, Opus)

All four passed (Studio 688d063 for S-64 and S-65, 2f30322 for S-66 and S-67). Each diff touches only its listed files plus new audio. Lint, build and check:audio pass (704 clips, 47 new, 0 problem clips). Console shows only the expected offline errors (Google Fonts, speech worker health).

- S-64: code matches the prompt. 150 saved mic tries (3 fixtures, plain, grace and Spanish modes) score exactly as on the old build. Made-up Azure results (`s64_speech.mts`, 24 cases): theme, these, cube, tube, use, rule and zede pass; "them" for theme, "zed" for zede, cub for cube (separate j and u) and tub for tube miss; every a_e, i_e, o_e and short vowel case matches the old build. Two new catches the old build missed: "them" for theme and "zed" for zede. Pin/pen support no longer turns theme into "thime".
- S-65: W3-L3 matches Claude's list word for word (21 words, 9 runes, choices, Spanish, vowelSound on the six /oo/ words and rupe, cognates); word_check.py 0 flags; every word, choice, rune, snd:u_e, snd:u_e_oo, snd:e_e and rule.magice.uoo.v1 has a clip. Locks show u_e and e_e. Sound keys played (`s65_soundkeys.py`): cube blends c, u_e, b; rule and tube blend with u_e_oo; use blends u_e, s; these and theme with e_e; no computer voice. Rule card after a miss: rule plays the oo rule line, /oo/ and "as in rule"; theme plays "long e as in these"; cake unchanged. rupe and vede went tap only (Azure expects a final /i/), as the rule allows.
- S-66: no "Free Placement unlock" or "earned Free Placement" text left; W3-L1 headline, reward line, opening scene (English and Spanish), defeat tip and World 3 subtitle match the prompt. With Spanish captions on, the Stonewatch Pass and Skyreach Bridge bars fit with nothing off screen at 1366 x 768 and 1093 x 614.
- S-67 (`s67_badges.py`): an older save shows only E lit on beaten levels, with the stars as stars; wins, losses and battles unchanged. A forced Hard win at half the Anchor saved hard 2 stars; a later 3-star win raised it to 3; a 1-star win kept 3; a forced Expert loss saved nothing. Reload keeps everything. All badges sit inside their cards in Worlds 1 to 3 at both sizes; the difficulty buttons stay in one row with "✓ won" or "not yet" under each.

Ranked problems:
1. Speak mode skips the vowel check on long u words that start with a y sound: cube, cute, mule, mute, fuse, fume, use and the runes pume, vune, hube (high confidence). Azure sends that sound as one "ju" token, which is not in the game's vowel list, so any try Azure scores 40 or more passes. AI Studio's own S-65 benchmark had "cub" pass for "cube" 4 out of 4 times; a made-up "cab" for cube also passes. Students who drop the silent e still earn the word. Fix: S-68 (one line, tried on a copy: cub, cab, cut and hub miss, correct cube passes, all saved tries unchanged).

Mr. Scott should check by hand: the clips for cube (with a y sound), tube (no y sound), these and theme; speak mode on cube and cub after S-68.

Headless limits: no audio heard, no real mic, no speech worker.

---

## Test 40: S-62 and S-63 synced (December 3, 2026, Opus)

Both passed (Studio 5474a70, synced 8:17 a.m.; Test 39 checked before it arrived). The diff touches only App.tsx, CanvasBattleEngine.ts (drawWorldPill) and the session log. Lint and build pass. Console shows only the expected offline errors (Google Fonts, speech worker health).

- S-62: at 1093 x 614 on Stonewatch Pass all six defender cards, Loadout and Intel are fully on screen, Spanish captions off and on. At 1366 x 768 the bar looks as before with the hint on the right.
- S-63: at 1093 x 614 the "Rift Anchor 20/20" label is whole on World 2 Levels 3 to 5; World 3 Levels 1 and 2 unchanged at 1366 x 768.

Ranked problems:
1. World 3 Level 1 still calls Free Placement a World 3 unlock: results screen "Free Placement unlocked for World 3" (Mr. Scott's screenshot), the level card headline, the opening scene line and caption, a defeat tip, World 2 Level 5's reward line and the World 3 subtitle. Free Placement is in every level now (high confidence; confusing for students). Fix: S-66.
2. At 1366 x 768 with Spanish captions on, the placement hint pushes the defender cards 42 px into scrolling, so the newest card (Acid Sprayer) is cut off (high confidence, small). Fix: S-66 step 3.

Headless limits: no audio, no real mic, no speech worker.

---

## Test 39: S-62 and S-63 not on GitHub; W3-L3 word list (December 3, 2026, Opus)

No build test this session. Mr. Scott ran S-62 and S-63 and synced, but GitHub's newest Studio commit is still 075aac8 (S-59 to S-61, 5:46 a.m.). The App.tsx bar still has `hidden lg:flex` and drawWorldPill has no clamp, so neither change reached GitHub. Mr. Scott is re-syncing. Test S-62 and S-63 as soon as a newer commit shows.

W3-L3 Skyreach Bridge word list written and checked (word_check.py: 0 flags; tools/studio-tests/w3l3_list.py). Reading the Studio code for the level turned up five gaps a long e or long u word would hit, now fixed in S-64:
1. Speech checking only knew silent e for a, i, o, u with at least one starting consonant. "theme" and "these" got no long vowel check, "them" for "theme" was not caught, and "use" was skipped (high confidence, read from speech.ts).
2. Long u has two sounds, but the game has one u_e sound clip, so "rule" would blend as "r, you, l" (high confidence).
3. Slow blend needs 4 tiles to treat a word as silent e, so "use" would be spelled out letter by letter (high confidence).
4. Rule card, tiles and lock colors list only a, i, o, u for silent e (high confidence).
5. word_check.py flagged review words with no lock; fixed in the checker (review patterns from earlier levels are allowed).

Mr. Scott should check by hand after S-65: the clips for cube (with a y sound), tube (no y sound), these, theme and zede.

---

## Test 38: S-59, S-60, S-61 synced (December 3, 2026, Sonnet)

All three passed (Studio 075aac8). The diff matches the prompts. Lint, build and check:audio pass (657 clips, 0 problem clips). No console errors from the game.

- S-59: the wave list and balance match the prompt; World 3 Level 1 untouched. Wave 1 sends one Crag Troll (8 s), Wave 2 one Granite Shellback (10 s). Lab seed 101: Easy 93% random (80W / 75A), Normal 58% (100 / 92), Hard 43% (100 / 100), Expert 23% (100 / 83). 8 rolls: random plans 94 / 60 / 44 / 21, matching the design.
- S-60: the Acid Sprayer picture shows in the build bar and the Loadout.
- S-61: the Stonewatch Pass Rift label sits below the gate. It also moved below the gate on World 3 Level 1 and the other levels with a high Rift. That is better there too. The prompt's "World 3 Level 1 label stays put" line was Claude's mistake. World 1 Level 1 is unchanged.

Ranked problems (both older than this batch):
1. At 1093 x 614 the bottom bar scrolls sideways and Loadout and Intel are off screen (high confidence; students cannot find them; Stonewatch Pass also cuts off the Acid Sprayer card). With Spanish captions on, the bar is also slightly too wide at 1366 x 768. Fix: S-62.
2. At 1093 x 614 on World 2 Levels 3 to 5 the Rift Anchor label runs under the Rune Forge panel (high confidence; students cannot read lives left). Fix: S-63.

Mr. Scott should check by hand: play Stonewatch Pass once on Normal (map feel, troll and Shellback fairness).

Headless limits: no audio, no real mic, no speech worker.

---

## Test 37: S-56, S-56b, S-57, S-58 synced (December 2, 2026, Opus)

All four passed (Studio 07e95c5). Each diff touches only its listed files. Lint, build and check:audio pass (657 clips, 0 problem clips). Tested headless at 1366 x 768 and 1093 x 614 with all levels unlocked (`tools/studio-tests/s56_58_engine.py`, `s58_sparks.py`, `s57_spec.py`, helper `w3l2_open.py`).

S-56 and S-56b (map):
- Stonewatch Pass shows the new switchback map; World 3 Level 1 still shows Dawnbreak. Image 213 KB.
- A creature walked from the gate to the Anchor on the painted road the whole way.
- Towers are blocked on the cliffs, gorge walls, watchtowers and chasm, and allowed inside both hairpins. Spike Pits snap onto the bridge and the gorge road. The top road counts as the first quarter of the trail, so trail defenders are blocked there (existing rule).
- Nothing important under the Rift Locks bar. The Lab robot uses the Dawnbreak spots on W3-L1 only.

S-57 (Acid Sprayer):
- In the W3-L2 Loadout and build bar; not in W3-L1. Never fired at a lone Rift Shrieker (0 shots in 3 seconds).
- Acid ignores armor and sets armor shred and corrode for 2.5 seconds. An Archer hit for 20 does 6 to a Shieldbearer, 11 after acid; a Granite Shellback 8, then 20.
- Both specialties buy (375 crystals for the two upgrades plus the specialty) and work: Caustic Cloud hit all 3 of a pack (3.9 s shred); Melt Jet hit one for 170 with a 6 s shred.
- The game and the Lab use the same code for firing, splash, shred and corrode. Spanish name and descriptions match the prompt.

S-58 (Crag Troll, Granite Shellback):
- Troll heals 6% a second, stops for 2 seconds after a fire hit and 2.5 seconds after acid, never above full. Same rule in the Lab.
- Healing sparks show, and none with Reduced Motion. Both sprites have clean backgrounds in battle. No level's waves changed.
- Every word on both Intel cards has a clip (word list or Leda file). Card text matches the prompt.

Lab on the new map (old waves, seed 101): Easy 97%, Normal 57%, Hard 37%, Expert 0% (the best plan lost too). The new road is harder than Dawnbreak's; Expert needs about 0.30 instead of 0.43. S-59 sets new waves and numbers (BALANCE-RESULTS.md).

Ranked problems:
1. The Acid Sprayer button shows an empty purple square in the build bar and the Loadout (high confidence; students cannot tell what the button is). The picture list in App.tsx names each defender by hand, and that file was not in S-57. Fix: S-60.
2. At 1093 x 614 the "The Rift · wave incoming" label slides under the Pause and Stop buttons, because this Rift sits near the top edge (high confidence, low harm). Fix: S-61.
3. The watchtower no-build boxes reach over the road where it passes the towers. Trail defenders ignore no-build boxes, so nothing is blocked (no fix needed).
4. A strip of grass at the far left (around x 0.05 to 0.10) is inside a cliff box (low harm; plenty of open ground).

Mr. Scott should check by hand: does the map look good and feel different from Level 1; the acid and healing sounds; tap a few words on the two new Intel cards in Teacher Mode.

Headless limits: no audio, no real mic, no speech worker.

---

## Test 36: S-55 synced, victory finish (December 2, 2026, Opus)

S-55 passed (Studio 17b6b25). The diff is only the seven listed files. Lint and build pass. Forced each ending through the game engine headless at 1366 x 768 and 1093 x 614 (`tools/studio-tests/victory_finish_check.py`).

- Final Wave on a Bonus Surge level: battle holds 1.5 seconds (phase victory, no panel, no hero powers or wave button), then the milestone panel with 3 stars. Seal the Rift fades to black, the victory cutscene fades in, results show the same 3 stars.
- Bonus Surge cleared, and a level with no Bonus Surge: hold, then the "Rift Sealed!" panel with stars and Continue, fade, cutscene, results.
- The hold waits while paused (2 seconds paused, still holding).
- The win is reported once, even with a double press. Projectiles clear at the hold.
- Reduced Motion: hold still 1.5 seconds, stars appear at once, no fades.
- Loss: the Anchor falling goes straight to the defeat cutscene, as before.
- Panels fit at both window sizes. No console errors from the game.

Ranked notes (no prompt needed):
1. "Rift Sealed!" uses a serif font, like the milestone panel did before S-55 (low harm; a cosmetic fix he can give AI Studio directly if he wants Lexend there).

Headless limits: the sounds (win chime, star taps) and the feel of the timing need Mr. Scott's ears and eyes.

---

## Test 35: S-54 synced, tutorial ending (December 2, 2026, Sonnet)

S-54 passed (Studio e5d8abf). The diff is only the five listed files. Lint, build and check:audio pass (657 clips, 0 problem clips). Played the tutorial headless at 1366 x 768 and 1093 x 614 (`tools/studio-tests/tutorial_end_check.py`).

- Steps 10 and 15 show the new text. Step 15 spotlights the Rune Forge and the card does not cover it.
- Got it closes the tutorial, no wave starts, counter reads 7 words. The 7th word starts Wave 1. The wave button starts it early. Skip tutorial at step 15 works.
- Both clips are new (64 kbps mono). Offline speech recognition matches the new text apart from two likely recognizer slips near the end of step 15.
- Spanish "Entendido" checked in code only.

Ranked notes (no prompt needed):
1. Words read while step 15 is up count down to 1 and hold there. The first word after Got it starts Wave 1. Extra crystals are kept (high confidence, low harm).
2. The step 15 clip is a little quieter than its neighbors (-19.6 LUFS against about -16 to -18). Mr. Scott should listen once.
3. At 1093 x 614 the Skip tutorial button covers part of the Espanol button while the tutorial is up.

Headless limits: no listening, mic or play feel checked. Console errors seen come from the test computer (no speech server or Google Fonts).

---

## Test 34: S-53 synced, full Lab run and borderline cells (December 2, 2026, Sonnet)

S-53 passed (Studio 513f20f). The diff is the 8 numbers, the BUILD.md line and the log entry. Lint, build and check:audio pass (657 clips, 0 problem clips). Full Lab run, all 48 cells, seeds 101 and 202: seed 101 matches every S-53 prediction on the 8 cells, and the other 40 cells match Test 31.

| Retuned cell | Target | Seed 101 | Seed 202 | Average |
|---|---|---|---|---|
| W1-L2 Normal | 65 | 66 | 62 | 64 |
| W1-L3 Normal | 64 | 66 | 63 | 64.5 |
| W1-L3 Hard | 49 | 49 | 48 | 48.5 |
| W1-L5 Normal | 63 | 64 | 63 | 63.5 |
| W2-L1 Hard | 48 | 52 | 48 | 50 |
| W2-L2 Hard | 48 | 53 | 53 | 53 |
| W2-L3 Normal | 62 | 60 | 59 | 59.5 |
| W2-L5 Hard | 47 | 53 | 49 | 51 |

Borderline cells, 8 rolls (seeds 101 to 808):

| Cell | Target | Random plans win | Off by | Lab W / A |
|---|---|---|---|---|
| W1-L1 Normal | 65 | 59 | -6 | 100 / 98 |
| W1-L1 Hard | 50 | 42.5 | -7.5 | 99 / 96 |
| W1-L4 Normal | 64 | 71 | +7 | 94 / 84 |
| W1-L4 Hard | 49 | 42 | -7 | 91 / 78 |
| W2-L1 Normal | 63 | 71 | +8 | 99 / 95 |
| W2-L2 Normal | 63 | 70 | +7 | 100 / 96 |
| W2-L3 Easy | 92 | 87 | -5 | 100 / 98 |
| W2-L3 Hard | 47 | 40 | -7 | 95 / 66 |
| W2-L4 Normal | 62 | 54 | -8 | 100 / 90 |
| W2-L5 Normal | 62 | 57 | -5 | 99 / 92 |

Decision (Claude): leave all ten. None is more than about 8 points off, every Hard cell stays inside the 36 to 50 tries band, and the average best plan still wins at least 90%. Recheck a cell only if play shows a problem.

Ranked notes:
1. W2-L3 Hard Anchor is low (66) and it is a little hard (40). First one to look at if Mr. Scott finds it unfair.
2. Single rolls can still be rough: best plan wins as low as 50% on one W1-L4 Hard roll and 70% on one W1-L4 Normal roll.
3. W1-L2 Normal seed 202 shows 90W / 71A. The 8-roll check in Test 32 was 98 / 94, so one seed is not a reason to retune.

Headless limits: Lab numbers only; no audio, mic or play feel checked.

---

## Test 33: tutorial forces Wave 1 before the student can earn (December 2, 2026, Opus)

Reported by Mr. Scott. Confirmed in the Studio code (2c2f9bc), no play test needed.

1. **The tutorial sends a broke student into Wave 1** (high confidence). World 1 Level 1 starts with 105 crystals; after the tutorial's 1 word, Archer (60) and Spike Pit (40), about 17 are left. Step 10 promises an upgrade that costs 145. Step 15 (advance 'waveSent') has no other exit, so Wave 1 starts with 7 of its 8 words unread. A new student's first battle starts with a broken promise and an empty purse. Fix: S-54.

---

 retune of the 8 off-target cells (December 2, 2026, Opus)

No new Studio build to test (still 2c2f9bc; lint passes). Ran the Lab robot (diag2.ts) on each of the 8 cells: a wide sweep on 4 rolls, then 3 values per cell on 8 rolls. Health alone puts every cell on target; no wave lists needed. Picks are in S-53; raw data in docs/balance-sweeps/2026-12-02-retune-8-cells.md.

Ranked notes:
1. **All 8 cells land within 3 points of target** (8 rolls; high confidence). Best plan wins 98 to 100% in each. Slopes are steep (W2-L5 Hard drops from 57% to 38% between 0.31 and 0.34), so the numbers are set to 0.01.
2. **W2-L5 Hard Anchor stays low** (Lab 98W / 75A, target 84.5; medium confidence it matters). Cinder Imps leak in every roll. It was already 77A before; the retune barely moves it. Tries to win is the main target, so leave it; look again if Mr. Scott finds Hard there feels unfair.
3. **Seed 101 is an unlucky roll for W1-L3 Normal Anchor** (76A on seed 101, 92A over 8 rolls). Ignore a yellow or red Anchor there in Mr. Scott's Lab.
4. Borderline cells from Test 31 (W1-L1 Normal and Hard, W1-L4 Hard, W2-L3 Easy and Hard, W2-L4 Normal) are not touched by S-53. Recheck them in the full Lab run after S-53 syncs and decide then.

Headless limits: Lab numbers only; no audio, mic or play feel checked. Mr. Scott can spot-check by playing W1-L2 Normal or W2-L1 Hard once.

---

## Test 31: S-52 synced, full Lab run (December 2, 2026, Opus)

S-52 passed (Studio 2c2f9bc). bot.ts and labTypes.ts are identical to the copy Claude tested; BUILD.md decision added; lint and build pass. Lab robot run on every cell at Lab seeds 101 and 202: seed 101 matches the Test 30 prediction exactly, and every best plan and Anchor number is unchanged. Grid in BALANCE-RESULTS.md.

Ranked problems:
1. **Eight cells are 10 or more points off the random-plans target** (average of both seeds; high confidence): W1-L2 Normal (50, target 65), W1-L3 Hard (31.5, 49), W2-L1 Hard (32, 48) are too hard; W1-L3 Normal (74.5, 64), W1-L5 Normal (73, 63), W2-L2 Hard (64, 48), W2-L3 Normal (79.5, 62), W2-L5 Hard (63.5, 47) are too easy. Best plan still wins 90 to 100% everywhere, so these are retune jobs, with no game breaking.
2. Borderline (6 to 8 points, recheck after the retune): W1-L1 Normal and Hard, W1-L4 Hard, W2-L3 Easy and Hard, W2-L4 Normal. W3-L2 Expert (18.5) is the decided Expert reference and stays.
3. Single seeds still differ by up to about 12 points in a few cells (plan sampling, not reading luck). Use the average of 2 seeds when tuning.

All Expert cells are on target.

---

## Test 30: Lab fix, random plans on their own word rolls (December 2, 2026, Opus)

Tested on Claude's copy of the Studio Lab (d4e3c23) before writing S-52. No game change.

What was wrong: Phase 1 of `runBalanceBot` (src/balance/bot.ts) plays all 200 random plans on one shared word roll. On Hard, about 1 roll in 6 gets an early Mega Forge, so "random plans win" for one Lab seed was really a reading of that one roll. W1-L4 Hard at 0.66, 8 seeds: 68, 79, 44, 38, 64, 27, 47, 30.

Two fixes tried, 8 seeds, W1-L4 Hard 0.66:

| Version | Random plans win, per seed | Average | Best plan and Anchor | Lab time |
|---|---|---|---|---|
| Now (one shared roll) | 27 to 79 | 49 | 91W / 78A | 1.0x |
| A: each plan also plays its own roll, only that counts (S-52) | 38 to 49 | 42 | 91W / 78A (identical, every seed) | about 1.3x |
| B: each plan plays only its own roll, used for ranking too | 38 to 49 | 42 | 94W / 80A (shifts per seed) | 1.0x |

Claude's call: A. It fixes the number and leaves every best plan and Anchor result exactly where the wave redesign put it. B is faster but moves every Anchor number, so all recent Done when checks would change.

Stability with A, 5 Lab seeds (101 to 505): W1-L3 Easy 92 to 96, Normal 71 to 75, Hard 30 to 35, Expert 24 to 28; W2-L3 Easy 82 to 88, Normal 78 to 82, Hard 37 to 42, Expert 23 to 37 (Expert spread is plan sampling, not reading luck). The exact S-52 code was applied to a fresh copy: lint passes and results match version A.

Ranked problems:
1. **The true random-plan numbers are off target in several cells** (seed 101, high confidence it is real, a few points of noise): Hard W1-L1 39, W1-L3 32, W1-L4 38, W2-L1 34, W2-L3 38 (targets 46 to 50, too hard); Hard W2-L2 63, W2-L5 65 (target 47 to 48, too easy); Normal W1-L2 51 (65), W2-L2 73, W2-L3 79 (62 to 63). The 8-roll averages used in the wave redesign carried about 7 points of roll noise. Retune after S-52 is synced and a full Lab run confirms (checklist item added). Best plan and Anchor targets are not affected.
2. The Lab is about a third slower. Fine for a builder tool.

Full seed 101 grid (before and after) is in BALANCE-RESULTS.md. Tool: tools/studio-tests/allcells.ts (env LABSEED, LEVELS).

Hand check for Mr. Scott after S-52: run the Lab, seed 101, and compare the four Done when rows.

---

## Test 29: S-42 and W2-L4 Normal on eight rolls (December 2, 2026, Sonnet)

Studio 0e4519f, read only. Lint, build and check:audio pass (657 clips, 0 problem clips).

**S-42 passed.** Only bot.ts, RuneForgePanel.tsx and the session log changed. All four places that use countMult now use countScale too. Lab, seed 101: W1-L4 Hard 45% random, best plan 90% wins / 74% Anchor; W2-L5 Normal 47%, 100% / 97%. Both match. The wave length estimate was checked by reading the code.

W2-L4 Normal, eight rolls (seeds 101 to 808), target 62% random plans win:

| Balance | Random plans that win, average | Range | Best plan wins, lowest roll |
|---|---|---|---|
| 0.49 (now) | 69% | 51 to 90 | 90% |
| 0.50 | 66% | 49 to 87 | 90% |
| 0.51 | 63% | 46 to 85 | 100% |

Ranked problems:
1. **W2-L4 Normal is a little easy (low, eight rolls, fairly sure of direction).** 69% sits just above the Normal range of 50 to 65%. 0.51 lands on target and the best plan still wins every roll. Fix: S-43. Best plan Anchor swings by roll (73 to 100%) against a ramp target of 93%.

Headless play: loads at 1366 x 768 and 1093 x 614. A scripted perfect reader played Level 1 Normal after skipping the tutorial, forged 37 words and placed 16 defenders, then lost around the Final Wave. The script never upgrades, and S-42 changes no Level 1 number (no countScale there). Console: three missing files (the traced ones are the speech health check, which the local server does not have, and the favicon) and one blocked outside connection.

Test script note: playtest_level.py does not skip the Level 1 spotlight tutorial. Fixed in this session.

---

## Test 28: S-40 and S-41 (December 2, 2026, Sonnet)

Studio 23b671f, read only. Lint, build and check:audio pass (0 problem clips).

**S-40 passed for the game.** Only the expected files changed. Both spawn lines match. Before S-41, W1-L4 Hard matched the Dec 2 baseline (any 96%, best plan 100%W / 86%A).

**S-41 passed for the game.** All six settings match. Spawn counts run through the real engine code: W1-L4 Hard Wave 1 is 3 Splitters and 8 Bats (Normal 4 and 10); W2-L4 Normal Wave 1 is 4 Shieldbearers, 2 Weavers, 8 Cinder Imps; the Iron Warden comes once in W2-L5 Waves 5 and 7 on Normal.

| Cell | Predicted | Studio 23b671f | With bot fix (test copy) |
|---|---|---|---|
| W1-L4 Hard | 45 / 90 / 74 | 52 / 100 / 83 | 45 / 90 / 74 |
| W1-L5 Hard | 49 / 100 / 89 | 49 / 100 / 89 | not affected |
| W2-L4 Normal | 78 / 100 / 95 | 75 / 100 / 81 | 79 / 90 / 73 |
| W2-L5 Normal | 47 / 100 / 97 | 51 / 100 / 91 | 47 / 100 / 97 |
| W3-L1 Normal | 59 / 100 / 99 | 59 / 100 / 99 | not affected |
| W3-L2 Normal | 65 / 100 / 100 | 69 / 100 / 100 | 60 / 100 / 100 |

Columns: random plans that win / best plan wins / Anchor left, percent, seed 101.

W2-L4 and W3-L2 predictions were reproduced exactly by repeating the Dec 2 method (wave lists trimmed in the data), so the rest of the gap comes from that method.

Ranked problems:
1. **The Lab bot's kill crystal estimate ignores countScale (medium, reproduced).** computeWaveShardsEstimate in bot.ts. Claude's S-40 prompt missed it. estimateAverageWaveSeconds in RuneForgePanel.tsx also ignores it (small, code read). Fix: S-42.
2. **W2-L4 Normal may still be easy (low, one roll).** 79% of random plans win with the fix, target 62%. Recheck on eight rolls after S-42. Numbers stay for now.

Not done: no full playthrough. The screen check at 1366 x 768 and 1093 x 614 loaded, with some failed file loads in the console that were not traced.

---

## Test 27: S-38, S-39 and the six balance cells (December 2, 2026, Opus)

Studio 84852ed, read only. Lint and build pass. Headless Chrome at 1366 x 768 and 1093 x 614.

**S-38 passed.** Only App.tsx and the session log changed. At step 8 a right-click inside the spotlight cancels the Archer and step 7 comes back; tapping Archer returns to step 8; placing it moves to step 9. Normal placement still goes straight to step 9. Same at both sizes. (Escape does nothing during the tutorial, as before.)

**S-39 passed.** Only the word sprite, its manifest and the session log changed. 145 new word clips; all 512 old clips are the same sound (decoded and compared one by one) at the same spots. All 159 different words on the 13 intel cards now have a clip. In Level 1, every tapped card word (including "small", "comes", "tower") played a recorded clip, no computer voice. One gap from Claude's prompt: npm run check:audio reported 145 problems because the new words had no entry in this repo's docs/word-ipa.json. Claude added their sounds (Dec 2); the check now shows 0 problem clips. The intel words were recorded from plain text, which is fine for common English words.

**Balance (Lab robot, eight rolls per cell; raw data docs/balance-sweeps/2026-12-02-wave-check.txt).** Six cells were more than 10 points from target. Health alone could not fix four of them, so Claude tested wave changes. Fewer creatures with more health each (counts x0.77) works best: careless builds leak, planned builds still win. More bats, more Brambles, tighter spacing and a heavier start were weaker or made good plans lose. Prompts S-40 (the setting) and S-41 (the numbers).

| Cell | Now | New | Random plans that win (8 rolls) | Target | Best plan wins |
|---|---|---|---|---|---|
| W1-L4 Hard | 0.50 | 0.63, counts x0.77 | 71% -> 51% | 49% | 96% avg |
| W1-L5 Hard | 0.50 | 0.48 | 40% -> 51% | 49% | 94% avg |
| W2-L4 Normal | 0.37 | 0.49, counts x0.77 | 83% -> 67% | 62% | 100% |
| W2-L5 Normal | 0.45 | 0.56, counts x0.77 | 78% -> 58% | 62% | 98% avg |
| W3-L1 Normal | 0.48 | 0.44 | 50% -> 59% | 61% | 100% |
| W3-L2 Normal | 0.35 | 0.45, counts x0.77 | 87% -> 60% | 61% | 98% avg |

Ranked problems:
1. **Six balance cells off (medium, sure from the Lab).** Fix: S-40, then S-41.
2. **W1-L4 Hard for a fluent reader (low, his call stands).** Mr. Scott's build-only line (Fluent, no upgrades, no powers) still wins with no Anchor lost after S-41. That fits his Dec 1 decision that World 1 Hard is a warm-up for fluent readers. S-41 targets the 80% reader Hard is tuned for.
3. **W3-L2 uses the same seven waves as W3-L1 (low, noted).** Its own waves come with the Stonewatch Pass creature prompt (Step 8).
4. One roll in eight still shows best plans winning 80% on W1-L4 Hard and W3-L2 Normal; Lab noise, the same as the current numbers.

By hand: listen to two intel cards' tapped words; after S-41, play W1-L4 Hard the way he did Nov 30.

---

## Test 26: S-37 and S-36 (December 2, 2026)

Studio c7a3868, read only. Lint, build and check:audio pass (the audio check covers the word sprite; the UI sprite was checked separately). Headless Chrome at 1366 x 768 and 1093 x 614.

**S-37 passed.** Only the UI sprite, UI manifest and session log changed. 13 new ids, no old clip moved or altered. Read all played the recorded clip for all 13 creatures, no robot voice. A rough machine transcription of each clip follows its card text. Claude cannot judge the voice by ear. The first Read all after loading can take a few seconds to start.

**S-36 passed except one trap.** All 15 steps run in order at both sizes, cards on screen and never over the spotlight, outside clicks ignored, 15 clips play once each, no robot voice. Missed word shows the rule card above the tutorial and the tutorial continues after Got it. Skip (No and Yes), no replay after reload, Replay tutorial in Settings, Spanish captions (steps 1 to 6 checked), Teacher Starting level (never locks), old placement unlocks kept, Basic Training gone from the title: all work. Balance files unchanged; Lab not rerun. Wave 1 starts from step 15.

Ranked problems:
1. **Right-click (two-finger tap) at step 8 traps the student (high, reproduced).** It cancels the Archer selection, the Archer button is dimmed, and only Skip tutorial gets out. Fix: S-38.
2. **Most tapped words on intel cards use the computer voice (medium, reproduced on "small", "comes", "tower").** About 133 of the 146 different words in the card text have no clip under that spelling. Older than S-37. Fix: S-39.
3. Small: selling the Archer at step 10 moves the spotlight to the Spike Pit while the card still says Archer (can continue). Skip tutorial button covers part of the Rune Forge header.

By hand: listen to the tutorial and two intel cards; try it on a Chromebook; Say It at step 6 (no mic here).

---

## Test 25b: Price check with the Lab, and a correction (December 1, 2026, Opus)

**Correction from Mr. Scott:** the build-only wins in Test 25 below were **World 1** Levels 2 to 5, not World 2. In World 2 the same line fails around Wave 2 (his retest, same day).

Studio 2a13cec, read only. Scratch runs of the Studio's own sim and Lab robot; one line also checked in the real game engine headless. Scripts: `tools/studio-tests/test25/`. Raw numbers: `docs/balance-sweeps/2026-12-01-price-sweep.txt`.

**His plan in the Lab** (Archer and Ember alternating, no upgrades, no powers, Fluent, buys as soon as affordable, best placement found from a dense spot search):

| Level, Hard | Prices x1.0 | x1.1 | x1.2 |
|---|---|---|---|
| W1-L2 | wins, 0 lost | wins, 0 lost | wins, 0 lost |
| W1-L3 | wins, 0 lost | wins, 0 lost | wins, 0 lost |
| W1-L4 | wins, 0 lost | wins, 0 lost | wins, 0 lost |
| W1-L5 | wins, 0 lost | wins, 0 lost | wins, 8 lost |
| W2-L2 | wins, 0 lost | wins, 3 to 6 lost | dies in Wave 1 or 2 |
| W2-L3 to L5 | dies in Wave 1 to 3 | dies | dies |

The Lab matches what he saw in both worlds. A real-engine replay of a W2-L3 line also lost.

**The Lab's graded cells with higher prices** (Hard graded at 80% reading, target any-plan about 48%; Expert at 100%, target about 26%):
- Hard x1.1: any-plan drops below target on 10 of 12 levels (W1-L2 28 to 11%, W1-L5 37 to 8%, W2-L5 56 to 2%, W3-L1 37 to 5%). Even x1.05 drops most cells.
- Expert x1.05: W2-L5 any-plan 34 to 2%, best plan Anchor 71 to 40%; W3-L2 any-plan 22 to 8%. x1.1: W2-L5 best plan wins only 20%. This breaks the decision that W3-L2 Expert is the Expert ceiling.
- Hard at 100% reading (how he plays) with x1.1: W2 best plans still win with Anchor 78 to 100%.

**Ranked problems:**
1. **Higher prices are the wrong tool (high, sure).** They hit the 80% reader that Hard is tuned for much harder than the fluent reader they are aimed at. A price that stops his World 1 line (x1.2 or more) makes most Hard cells far harder than target and World 2 and 3 Hard very hard. Expert cannot go up at all without breaking the W3-L2 ceiling. **Claude's call: do not raise prices now.** The tool stays in reserve.
2. **World 1 Hard is easy for a fluent reader (medium, sure it happens; game-feel call is his).** The ramp makes World 1 the gentlest world, and Hard is graded for an 80% reader, who earns about 25% fewer crystals than Fluent. World 2 already stops build-only at Wave 2, so the game does force upgrades and counters from World 2 on. W1-L4 Hard is still the one World 1 cell the Lab calls too easy at 80% (already on the checklist; needs a wave change).
3. **Lab roll noise (medium).** Single rolls swing a lot (Test 21). Numbers above are one roll each; the direction is the same on every level.

No new prompt this session.

---

## Test 25: Mr. Scott's playtest, World 2 Levels 2 to 5 on Hard (December 1, 2026)

**Corrected in Test 25b: these were World 1 levels.**

Studio build 2a13cec or later. His report, with answers to Claude's questions:
- Levels 2, 3 and 4 on Hard: he reused his World 2 Level 1 line (Arrow towers and Ember cannons, alternating) and **never lost an Anchor**. He read Fluent (every word right) between waves, **built only, no upgrades, no hero power**.
- Level 5 on Hard: same plan, only the Storm King (boss) got through. He finds it hard to judge, since nothing earlier forced him to upgrade.

Ranked problems:
1. **World 2 Hard is too easy for a fluent reader (high, sure).** The Hard ramp expects even the best plan to lose some Anchor (about 85% left by World 2), and only 36 to 50% of random plans to win. A plain build-only line with no upgrades losing nothing on three levels is far above that. Likely cause: a fluent reader earns enough to build many base towers, so upgrades and counters never matter.
2. **Trigger met for the reserve tool (CHECKLIST, Nov 30 idea):** higher tower and upgrade prices on Hard and Expert. Mr. Scott points to this as the likely fix. Easy and Normal stay as they are.
3. **The Lab missed it (medium).** S-27 numbers came from the Lab sweep, so the robot's plans or its income model differ from his play. Next session should run the Lab with his exact plan (alternating Arrow and Ember, no upgrades, no hero power, Fluent) and use it as a "must lose some Anchor on Hard" check.

Next step (Opus session): run the Lab on W2-L2 to W2-L5 Hard with his plan, pick a Hard and Expert price multiplier (towers and upgrades) that makes a build-only line lose Anchor and need upgrades by Level 3 or 4, check it does not break W1 or W3 targets, and write the AI Studio prompt.

---
## Test 24: Live mic check of S-30 and S-31, plus a second voice (November 30, 2026)

Mic test page built from 8656304. Replay matches the game on every try in both files.

**Mr. Scott (fixture 2026-12-01b.json), Level 3:** planted vowel misreads all miss (peg/pig, beg/bag, mix/max, and rip, note says "rip" but marked as a correct miss, likely read as "rep"). Every Level 3 word and rune read correctly passed first try.

**Second voice (Mr. Scott's wife), Levels 1 to 3, correct readings only. File kept off the repo.** Every real word passed on the first scored try (40 of 40). Two Azure glitches on "net" got the free redo, then passed. Runes: gos and fum each missed once (Azure heard long o and long u, so she likely gave the made-up word a long vowel) and passed on the next try. yit missed twice, but yit is tap only in the game, so it never reaches a student. The "use saved voice settings" box was on, but no saved fit or profile was applied to any try.

Ranked problems:
1. **None new for real words.** S-29, S-30 and S-31 hold up with a second, higher voice.
2. **Runes with o and u can draw a long vowel reading (low).** Expected for made-up words; the miss card teaches the short vowel. Watch in student play.
3. **Still untested:** student voices, Chromebook mics, levels past World 1 Level 3, f read as p or b (Test 23, problem 3).

---

## Test 23: Mr. Scott's mic test after S-29 (November 30, 2026)

Studio commit e063468 (S-29 built; S-30 not yet). 38 tries in Level 3: about 8 correct readings and 30 planted misreads, mostly one per word. Fixture: mic-fixtures/2026-12-01.json. Replay of the new code matches both test files exactly, so S-29 was built as written.

**S-29 works.** Every consonant misread Azure could hear now misses: let/led, dig/pig, pin/pim, jet/jed, jet/jen, net/pet, vet/wet, bed/bet, red/rec, red/ref, leg/keg. No correct reading was turned away by the consonant rule.

Ranked problems:
1. **Vowel mistakes between neighbors pass (high, sure).** peg/pig twice, beg/big, beg/bag, rip/rep, mix/max, mix/mex. Azure's first vowel guess was the wrong vowel at 95 or higher, but its overall vowel score stayed above 60, so the game passed it. Fix: S-31. Replay: catches all 7, nothing else changes in either file.
2. **A correct "net" was turned away (medium).** Azure could not split short e from short a (a 100, e 95). Fixed in S-31 (a close second at 90 or higher is not a swap).
3. **f read as p or b passes (low to medium, sure it is a limit).** fit/pit and fed/bed. Azure heard p or b first, but scored the f at 64, and correct readings look nearly the same (his correct "vet" had v at 70 with b heard first). No safe rule yet; needs more samples, ideally student voices. The vowel and the rest of the word still have to be right.
4. **Closest good reads to the new vowel line:** zim (right vowel second at 95), mix (92), win (91). The line is 80, with room. jut is exempt because it follows j.

Not tested: student voices, Chromebook mics, longer words.

---

## Test 22: Mr. Scott's mic test, Levels 1 to 3 (November 30, 2026)

Studio commit abb7e51, mic-test.html, real mic and real Azure on his computer. 78 tries: Levels 1 and 2 read correctly, Level 3 misread on purpose. **Marks mean "was the game's call right"; notes are what he actually said.** Claude replayed every try through the game's own scoreAzureWord in Node (tools/studio-tests/mic_replay.mts, fixture mic-fixtures/2026-11-30.json); the replay matched the game's outcome on every try.

Ranked problems:
1. **Wrong consonants pass (high, sure).** All 16 of his Level 3 misreads kept the right vowel and changed a consonant; 13 passed. Azure often heard the wrong sound clearly (let as led: d 100, t 22), but consonants are only checked by a floor of 8 and an average of 35, and a good vowel skips the word score. Students who guess from the vowel and one letter would pass. Fix: S-29 (consonant swap rule). Replay: catches red, beg, let, pin, fit, dig, win, zip, map (as mad), and the bed with a "w"; every good reading in the file still passes, in plain, grace and Spanish L1 modes. Closest good reads to the line: pun (p was Azure's second guess at 66; line 60), vet (v scored 70; line 60), zup (z heard as s; s and z count as the same).
2. **A word voice fit switches the checker off for that word (high, sure from code).** With Azure, the saved "heard" text is the target word itself, and Azure's text always equals the target, so every later reading passes. Not the cause of today's passes (no fits were used in Level 3). Fix: S-30.
3. **Good readings turned away (medium).** mib (a "y" glide came first in Azure's vowel guesses), map (Azure noise: every sound guessed as long o, word 35, just above the existing glitch line of 30), mub (Azure returned 2 sounds for a 3-sound word). Fixed in S-29 (mib passes; map and mub get a free redo). gas (first try, read correctly per Mr. Scott): first sound heard as s and vowel nearer short e; looks like a clipped start; no safe rule rescues it, so it stays a miss.
4. **Misreads no rule can catch (medium, sure).** web as deb, peg as meg, hit as lit: Azure never reported the wrong sound (it put a vowel or an h in that slot). Three more are unknown: bed try 1 and fed (marked wrong, no note) and bed try 3 (note "wed" but the data shows a clean b at 90). Mr. Scott does not remember these. fed looks the same as his correct "vet" (first sound heard as b at 99), so catching it would turn away good readings. Tap mode and the rule card stay the backstop.
5. **Sample is one adult voice (medium).** The 85 and 60 lines were set from his tries only. Watch for false misses on consonants in student play, especially final sounds and students with speech goals.

Not tested: student voices, Chromebook mics, Chrome fallback path.

---

## Test 21: S-27 and S-28 (November 30, 2026)

Studio commit abb7e51. Studio repo only read. **Both pass.** S-27 changed only the 12 balance lines and two docs. S-28 changed only the listed files; sim.ts and bot.ts untouched. Lint and build pass. Level 1 loads at 1366 x 768 and 1093 x 614 at about 60 frames a second headless. Missing files were only favicon.ico and /api/speech/health on the test server; one outside address was blocked from Claude's computer. Claude did not play a full level, hear audio or use a mic.

Ranked problems:
1. **Lab suggestions are unreliable (high).** They come from a 45-plan search; the table uses 200. Both numeric suggestions in this run fail in full-size runs. Do not apply them. No effect on students.
2. **One Lab roll is too noisy to tune from (high).** Pick numbers from several rolls. No effect on students.
3. **Six cells are more than 10 points off on a four-roll average (medium).** List in BALANCE-RESULTS.md. Students may find those too easy or too hard.
4. **W2-L5 Expert: the robot's best plans win only 60 to 100% (medium).** Needs Mr. Scott's playtest.
5. **BUILD.md still lists the older any-plan targets (Nov 29) above the new ones (low).** Fix with the next prompt.

---

## Test 20: Mr. Scott's second W3-L2 Expert win, replayed in the real game and the Lab (November 29, 2026)

From 14 screenshots, Builder Mode on, Expert. Locks cleared before wave 1, Fluent before every wave, no reading during waves, towers bought during waves with kill crystals. **Won with Anchor 17/20; all 3 lost in wave 1.** Rally and Meteor were charged from wave 3 and saved for the Final Wave; Freeze was never used.

**His build, in order** (map spots as u, v; checked against a screenshot of the real game):
1. Rail at 0.371, 0.429 (below the first stretch), straight to Piercing Rail, Strong. Archer at 0.624, 0.618 (inside the lower S bend).
2. During wave 1: Archer to level 2, then 3. Then Rail 2 at 0.535, 0.372 (inside the top bend).
3. Archer to Volley Tower; Rail 2 to Piercing Rail, Strong.
4. Rail 3 at 0.313, 0.290 (above the trail by the Rift) to Shatter Coil, Strong. Archer 2 at 0.733, 0.668 (by the Anchor), to Volley Tower.
5. Rail 4 at 0.173, 0.403 (at the Rift mouth) to Piercing Rail. Gravity Snare on the trail at 0.453, 0.309, to Singularity Well.
6. Rail 5 at 0.624, 0.385 (right side of the top bend) to Piercing Rail.
7. Final Wave: second Snare on the trail at 0.641, 0.221 (level 1) and a Tesla Spire (level 3) at 0.696, 0.661.

The shape: every Rail sits along the first two passes of the trail near the Rift, where its long range covers the trail twice; both Archers (Volley) guard the last stretch before the Anchor; the Snares sit on the trail between the Rails.

**Replayed in the real game engine (headless, his order, Fluent including Mega Forge):** after wave 1, Anchor 17 and 94 crystals, the same as his second screenshot. Wins with Anchor 13 to 15 (3 runs).

**Replayed in the Lab with the same build and order:**

| Lab version | Wave 1 lost | Final Wave lost | Result (3 seeds) |
|---|---|---|---|
| As it is | 7 to 9 | 11 to 12 | 1 win |
| Buys during waves | 7 to 9 | 11 to 12 | 1 win |
| Buys during waves, upgrades allowed ahead of the next new tower | 4 | 11 to 16 | 1 win |
| Same, powers saved for the Final Wave | 4 | 11 to 16 | 2 wins (Anchor 4, 5) |

**Final Wave, his full army from the start, no other changes:** real game loses 10 or 19; Lab loses 10 to 20. With Rally, Meteor and Freeze fired at 4, 8, 15 or 25 seconds the real game still loses 8 to 17. So the Lab's Final Wave matches the real game. He lost 0, which no bot run did; aiming Meteor by hand is the likely difference (bots drop it at a default spot).

**What this adds to Test 19 (high confidence):**
1. **The Lab's buy list puts every new tower ahead of every upgrade in the same wave.** He upgraded his Archer during wave 1 while saving for Rail 2; the Lab waited for the Rail. Fixing that cut wave 1 losses from 7 to 9 down to 4.
2. **The robot never tries his layout:** Rails along the first two passes near the Rift, Volley Archers by the Anchor, Snares on the trail between.
3. **The robot fires powers as soon as they charge.** He saves them for the Final Wave. Small gain in the Lab.
4. **The Final Wave decides Expert and swings 8 to 20 Anchor** even for his army. That fits "very difficult"; it also means Expert results will depend on hand-aimed powers that no robot copies.

---

## Test 19: Why the Lab robot cannot win World 3 (November 29, 2026, corrected the same day)

Studio commit 031949b. Studio repo only read. Experiments ran on a scratch copy of the Studio's own code: the Lab sim, the Lab robot, and the real game engine (CanvasBattleEngine) driven in headless Chrome. Scripts and patches: `tools/studio-tests/w3-lab-probe/`.

**Correction from Mr. Scott (Nov 29):** on his fair win (Test 18) he did not read during waves. He pressed Fluent, built, added towers during the wave with crystals from kills, then Fluent and build again. It took about 10 to 12 attempts. The first version of this report blamed reading during waves; that was wrong for his win.

**What the evidence shows (high confidence):**

1. **The Lab fights like the real game.** The same openings were played in the real game engine and in the Lab sim:

| W3-L2 Expert wave 1, 4 Rails + Gravity Snare, all 660 crystals spent | Real game | Lab |
|---|---|---|
| Placement A | lost 9 | lost 11 |
| Placement B | lost 6 | lost 6 |
| Placement C | lost 10 | lost 10 |

   Mr. Scott lost 8 with this opening in Test 16. Creature stats, wind dash, path speed and tower code also match line for line.

2. **The robot never buys during a wave.** Mr. Scott spends kill crystals mid-wave. The robot spends only between waves.
3. **The robot never tries his kind of plan, and it stops spending.** It does not open with 4 Rails and a Snare, and its budget guess counts only 75 kill crystals per wave (World 3 kills pay 100 to 600). It reached the Final Wave with 1,000 to 2,600 crystals unspent.

**Mr. Scott's method copied in the Lab** (Fluent only, 4 Rails + Snare first, then Archers, Tesla and more Rails, bought as soon as affordable, everything spent; 500 placement and order variations):

| Cell | Buys during waves | Wins |
|---|---|---|
| W3-L2 Expert, 100% | yes | 3 of 500 (best: Anchor 6, army of 7 Rails, 3 Archers, Tesla, Snare) |
| W3-L2 Expert, 100% | no | 0 of 300 |
| W3-L1 Expert, 100% | yes | 3 of 500 |
| W3-L2 Hard, 80% | yes | 6 of 500 |
| W3-L2 Normal, 60% | yes | 13 of 300 |

So the Lab can win World 3 when it plays like Mr. Scott, and it wins only rarely, which matches his 10 to 12 attempts. Most variations die in wave 2.

**Mr. Scott's own opening (screenshot, Nov 29):** one Rail Turret fully upgraded to Piercing Rail (not Shatter Coil), set to Strong, plus an Archer Tower upgraded as soon as kill crystals came in. Wave 1 Anchor lost, same towers at six placements:

| Placement | Real game | Lab, buys during wave | Lab, buys between waves only |
|---|---|---|---|
| 1 | 9 | 9 | 10 |
| 2 | 5 | 5 | 8 |
| 3 | 7 | 10 | 12 |
| 4 | 14 | 9 | 9 |
| 5 | 1 | 4 | 7 |
| 6 | 3 | 3 | 5 |

He lost 4 (Test 17). Real and Lab agree closely (the real game uses random creature lanes). Buying the Archer upgrades during the wave saves up to 3 Anchor; placement swings it from 1 to 14.

Full level with this opening (500 variations of what comes after): W3-L2 Expert at 100% wins 2; **Hard at 80% wins 0**; Normal at 60% wins 235 (47%). In World 3, Hard creatures are almost as tough as Expert (health 0.92 x 0.49 = 0.45 against 1.0 x 0.43 = 0.43) with less reading income, so Hard is the likely wall, more than Normal.

**Ranked problems:**

1. **Lab robot (high confidence):** no buying during waves, no Rail-heavy openings, unspent crystals. Fix: S-23 (Lab only, on hold until after Dec 2).
2. **World 3 Hard may be too hard (medium confidence).** Played his way, Hard at 80% won 0 of 500 with his Rail and Archer opening and 6 of 500 with 4 Rails; most die in wave 2. Normal at 60% won 47% with his opening, which looks fine. Expert winning rarely fits "very difficult". These variations are one strategy, not a full search, so wait for the fixed Lab before retuning.
3. **Students who read during waves get more crystals** (words past 7 still pay). With reading during waves added, the robot won W3-L2 Expert easily. That is a separate balance question (Test 12 problem 1), not the cause here.

---

## Test 16: Mr. Scott's W3-L2 Expert replays (November 29, 2026)

Real play on the live game, Builder Mode on (dial settings not confirmed). Read from his screenshots and notes. Claude did not play these. Use for the World 3 Lab robot problem (Test 13).

**Run 1 (lost on wave 2, reading "level two" as wave 2).** His note: 4 Rail Turrets (2 Strong, 2 First) and a Gravity Snare, level 1, then upgrades to three towers and the Snare. His screenshot shows Anchor 12/20 before wave 2. It is not confirmed which towers were bought before wave 1.

**Run 2 (defeat, his "level 8", read as wave 8, the Final Wave).**

| Screenshot taken before | Anchor | What is on the map or changed |
|---|---|---|
| Wave 2, first shot | 12/20 | 2 Rail Turrets (one upgraded), 1 Gravity Snare; 154 crystals |
| Wave 2, second shot | 12/20 | Top Rail specialized; added Archer and Tesla; 19 crystals |
| Wave 3 | 2/20 | Tesla specialized; Rally and Meteor ready |
| Wave 4 | 2/20 | Added Rail near the Rift, Archer specialized; then Tesla near the Rift and Archer near the Anchor. All three powers ready |
| Wave 6 | 2/20 | Second Snare; 517 crystals; Rally and Meteor recharging from 0 (used), Freeze ready |
| Final Wave | 2/20 | Added Golem and a Rail near the Anchor, more upgrades; 324 crystals; Freeze ready |

**What it shows:** 18 of the 20 Anchor lost in Run 2 were gone before wave 3 (8 before wave 2, 10 more before wave 3). No Anchor was lost from the wave 3 screenshot to the Final Wave screenshot. The last 2 went in the defeat.

**Not known:** which creatures got through, the dial settings, and whether Freeze was used in the Final Wave. One run cannot show whether this is also why the Lab robot loses.

---

## Test 18: W3-L2 Expert fair win, reached Bonus Surge (November 29, 2026)

One screenshot from the live game, sent with no note. It shows Expert, all three locks done, Bonus Surge active (Bonus 1/3 next, Finish button), so the Final Wave was cleared.

- Anchor 15/20; 607 crystals unspent
- On the map: 5 Rail Turrets, 1 Tesla Spire, 1 Gravity Snare, 2 Archer Towers. No Golem on the map at this point (whether one was used earlier is not known)
- Rally and Meteor recharging from 0; Freeze ready
- Builder Mode on

**Confirmed by Mr. Scott (Nov 29): this was a fair run.** W3-L2 Expert can be won, so a Lab robot that wins 0% (Test 13) is more likely at fault. That is not proven, and one win after earlier tries does not show how hard the level is for other players. This fair win replaces the doubtful earlier win as evidence.

**Not known:** whether a Golem was used earlier in the run. Mr. Scott (Nov 29): the win took him about 10 to 12 attempts to figure out.

---

## Correction to Tests 13, 16 and 17 (November 29, 2026)

Mr. Scott says he may have accidentally given himself extra crystals on the run where he beat the level (read as his earlier W3-L2 Expert win). **Do not count that win as proof that Expert can be won.** Test 13 leaned on hand wins to say the Lab robot's World 3 numbers were wrong. That is now less certain: the robot may have a fault, the level may be too hard on Expert, or both. Both replays recorded in Tests 16 and 17 (Runs 2 and 3) ended in defeat. Whether any other World 3 hand win used extra crystals is not confirmed.

---

## Test 17: W3-L2 Expert replay, Run 3 (November 29, 2026)

Real play on the live game, Builder Mode on (dial settings not confirmed). Read from Mr. Scott's screenshots. His note "go beat on the last level" is read as "got beat". Anchor figures are what each screenshot shows before the named wave.

| Before | Anchor | What is on the map |
|---|---|---|
| Wave 2 | 16/20 | 1 Rail Turret and 1 Archer Tower, both specialized; 122 crystals |
| Wave 3 | 16/20 | Added a second Archer |
| Wave 4 | 16/20 | Added a second Rail; Rally and Meteor ready |
| Wave 5 | 16/20 | Added a third Rail and a Gravity Snare; all powers ready |
| Wave 6 | 16/20 | Added a Golem; 480 crystals; all powers ready |
| Final Wave | 14/20 | Added a Tesla Spire; 556 crystals; all three powers recharging from 0 |

**Result:** defeat in the Final Wave, which took the last 14.

**What it shows:** this start lost 4 Anchor before wave 2 and none in wave 2 (Run 2 lost 18 over the same stretch). So a different tower choice got through the early waves. No loss in waves 3 to 5, 2 in wave 6.

**Correction to Test 16:** in the code, once all locks are full the Final Wave can be wave 7 or later (minWaves 7). In Runs 2 and 3 the screenshots go from "next is wave 6" to "next is Final Wave", so it was most likely wave 7. Read Test 16's "wave 8" as the Final Wave.

**Final Wave list in code (before difficulty changes):** 18 Gale Wraiths, 13 Shieldbearers, 8 Forge Weavers, 16 Rift Shriekers, 6 Ironbark Brutes, 7 Rift Splitters, 26 Cinder Imps (94 creatures, plus the final health boost). W3-L2 uses W3-L1's waves.

**Not known:** which creatures broke through, when the powers were used, and whether the 556 crystals were spent during the Final Wave.

---

## Test 15: S-22 sync check (November 29, 2026)

Studio commit 031949b. Studio repo only read. Changed files: sprite.mp3, manifest.json and the session log. check:audio, lint and build were run. Mr. Scott called the voice check good: still a little off to his ear, but he does not think more re-records are helping. Claude did not repeat the full timing measure or a play test, and cannot hear the clips.

---

## Test 14: S-21 word sound rebuild (November 29, 2026)

Studio commit fe623a7. Studio repo only read. **S-21 passed the technical checks. Three sounds need a new recording (S-22).**

| Checked | Result |
|---|---|
| Clip list | 512 English keys match docs/word-ipa.json, none missing or extra |
| Spanish | 16 clips, same timings; audio matches the old clips (lowest correlation 0.996) |
| Files changed | Only the listed files (sprite, manifest, check-audio.mjs, package.json, BUILD.md, session log) |
| npm run check:audio, lint, build | All pass; 0 problem clips |
| Late starts | None past 0.06 s at the check script's threshold (40 dB below peak). At a stricter 35 dB, dan, line, name, sag and tag read 0.08 s |
| Loudness | Word peaks -4.2 to -1.0 dB; sound tile peaks -6.9 to -4.6 dB. A few peaks are over the -3 dB target; all pass the limits |
| Game | Loads at 1366 x 768 and 1093 x 614; 3 minute scripted Level 1 Normal run (80% accuracy, 37 words, ended by the time limit). Console: missing local speech server and favicon (404), plus one blocked outside connection |

Ranked problems:

1. **chib, grem and snd:wh sound wrong (Mr. Scott).** All three pass timing and loudness. Claude cannot hear them. In a sound picture chib looks much like chip, so the b may sound like p (medium to low confidence). For grem the cause is unknown. snd:wh is nearly identical audio to snd:w (correlation 0.999) and its picture suggests it opens into a vowel (medium confidence). Matters because students match what they read to these sounds. Fix: S-22, which also replaces snd:w.
2. **The cut-off check in check-audio.mjs cannot catch every chopped word (high confidence).** The clips end in added pure silence, so a word cut early and then padded would still pass. Claude also looked at the level just before the silence: most clips fade out well. son (-18 dB) and several held sound tiles (v, th, c, x, s, sh, gr, z) are still louder as they end. Pictures of v, th, s and sh show a short fade, which is expected for a held sound. Listen to son.

Not checked: how any clip sounds, tapping each clip inside the game, slow blend, the rule card, real mic, speech worker, Spanish playback by ear.

---

## Test 13: W3-L2 Balance Lab run, and why World 3 reads red (November 29, 2026)

Studio commit 8335f7d. Studio repo only read; experiments ran on a scratch copy.

Mr. Scott's Lab run on W3-L2: Hard and Expert 0% wins in every column, even for a perfect reader. He won W3-L2 Expert by hand on his second try, very close.

What Claude ran (Studio's own Lab code, lab_variant.ts):
| Run | Hard @ 80% | Expert @ 100% |
|---|---|---|
| W3-L1, current code | 0%W | 0%W |
| W3-L1, S-18 limits switched off (scratch only) | 0%W | 0%W |

Findings:
1. **The Lab robot cannot win World 3 on Hard or Expert, whatever the level.** W3-L1 was already red in Test 12, before S-18, and Mr. Scott wins both levels by hand. So the third lock in W3-L2 and the S-18 limits are not the cause. Sure: high.
2. **Likely cause (not proven):** World 3 brings in the Gale Wraith (Wind Dash). The robot's counter-aware buying (Prompt 6) covers air, armor, swarm and resists, and may not know what stops a dashing creature. Check before trusting any World 3 Lab number.
3. **Decision for now:** do not apply the Lab's World 3 suggestions (they would cut health to 0.10). W3-L2 keeps the W3-L1 numbers; Mr. Scott's own Expert win (close, second try) matches the intended Expert feel.

Not checked: real play by Claude, audio, mic.

---

## Test 12: S-14 to S-17 sync check and Lab Run 4 (November 28, 2026)

Latest Studio commit checked: a6f92b9. Studio repo only read.

| Prompt | Result |
|---|---|
| S-14 | Passed. All five World 2 balance lines and both 440 start crystal values are exact (45a0582) |
| S-15 | Passed. Cinder Imp slowResist 0.5, fireResist removed, nothing else on the creature changed (45a0582) |
| S-16 | Passed. Only the one constant and the session log (6f95025) |
| S-17 | Synced (a6f92b9). Passed code read, lint and build. Not played by Claude |

Lab Run 4 matches Run 3 on all 80 World 2 cells.

Mr. Scott says S-17 was active when his son won W2-L4 Expert easily (screenshot: Anchor 20/20 in bonus surge, Builder Mode on, dial settings not confirmed). Mr. Scott thinks the Golem and Spike Pit combination is too strong; the son sold the Spike Pit just before winning.

Ranked problems:

1. **W2-L4 Expert is too easy for a strong reader (playtest).** Likely causes, share of each unknown:
   - Kill box: the code has no limit on Golems or Spike Pits. Golems hold ground creatures and Spike Pits damage every ground creature in range.
   - Tuning: the Lab predicted 100%W / 96%A for a perfect reader on this cell, and Claude marked it green against W1-L1. At starting accuracy 80% it predicts 100%W / 68%A.
   - Income: words past the one-wave bank cap still pay full crystals and the Lab does not count them. The S-17 prompt rationale was wrong to say crystals per wave stay at the Lab figure.
2. **W3-L1 is red on all four target cells.** Test numbers before applying the 0.10 to 0.20 suggestions.
3. **Unprompted addition: a Wave 3s playtest button** (RuneForgePanel.tsx). It is inside the teacherMode check, so students do not see it (code read).

Proposed in chat, not yet in STUDIO-PROMPTS.md and not confirmed as run: S-18 (at most 2 Golems and 2 Spike Pits; no Golem, Spike Pit or Gravity Snare in the first 25 percent of the trail; the Lab follows the same rules).

Not checked: headless play, real play feel, audio, mic.

---

## Test 11: S-13 sync and the World 2 Cinder Imp question (November 28, 2026)

Studio commit e9698c7. **S-13 passed:** the diff from 25a1ebb shows only the w1-l2 balance line and the session log. The Studio repo was only read; all experiments ran on a scratch copy.

Method: ran the Studio's own Balance Lab code headlessly (tools/studio-tests/lab_variant.ts). The baseline W2-L1 run matched Mr. Scott's pasted Run 2 cell for cell. Full numbers are Run 3 in docs/BALANCE-RESULTS.md.

Ranked problems:

1. **World 2 creature health was never tuned (high confidence).** All of World 2 sits at balance 1.0. World 1 Levels 3 to 5 needed 0.40. At 1.0, a strong reader loses every World 2 level on Hard and Expert. Fix: S-14 (0.25, plus 440 start crystals on W2-L4 and W2-L5). Matters for students: World 2 is where the digraphs start, and a wall there would end the game for most of them.
2. **The W2-L1 briefing gives advice that does not work (high confidence).** It says Cinder Imps resist half of slows and to use Ember Cannons; the data has 85% slow resist and 65% fire resist. Sim shows fixing the data does not change win rates. Fix: S-15. Matters because students learn to trust the briefings for tower choice.
3. **The Lab cannot suggest balance below 0.40 (high confidence).** That made it report "Needs wave redesign" for W2-L4 and W2-L5 when numbers alone fix them. Fix: S-16.
4. **The checklist idea "Cinder Imps are the problem" was wrong.** Resist and count changes alone did almost nothing. Cinder Imps top the leak list because they are the most numerous creature.
5. **W3-L1 is still red** (not part of this step). Expect the same cause; handle it in the "rerun All levels" step once the floor is 0.10.

Not checked headlessly: real play feel, audio, mic. Mr. Scott should play W2-L1 and W2-L4 on Hard with the Fluent button after S-14 and S-15.

---

## Test 10: S-11 word list fixes (November 27, 2026)

Studio commit 0e92c26. **S-11 passed.** The Studio repo was only read.

| Checked | Result |
|---|---|
| Word check | 0 flags in 333 words and runes, 11 levels. The commit before S-11 still gives 33 |
| Data compared before and after | Word changes match S-11. Level settings, placement data and pattern rules in the dump are unchanged. No i/e choice pairs before m or n found |
| Word clips | All 410 words and choices are listed in the audio manifest |
| Files changed | Pass: BUILD.md, session log, level1.ts (3 files, about 251 KB full size) |
| Lint and build | Pass |
| W1 L3, tap mode, headless Chrome 1093 x 614 | 28 of 29 words and runes seen, with bed, leg, set, beg and let. No removed words seen. No computer voice calls. Level reached the victory screen. Progress was seeded by the test to open L3 |
| Choice playback | One first tap on a "pin" choice logged no clip. The other first-time choice taps logged the matching clip |
| Opening battle screen, 1366 x 768 and 1093 x 614 | Ran. Console showed failed resource loads (404s and one blocked connection); the addresses were not logged in this run |

In the L3 run, failed loads were the local speech health check, the L3 victory narration files and the cutscene voice service. No page errors were logged.

### Ranked problems

| # | Problem | Why it matters | How sure |
|---|---|---|---|
| 1 | **Some word clips measure quiet** in sprite.mp3. Nearly silent by file level: bamp, bet, bite, get, dak. Very faint: bake, hate, kide, tape. Some "snd:" sounds also measured quiet (bl and cl close to silent). S-11 did not change the audio, and Test 9 only checked that clips were listed. Mr. Scott says he can hear the words but some need fixing; which ones is not recorded yet | Every word must be heard clearly | File levels: certain. How they sound in the game: for Mr. Scott's word session |

### Not verified
- Sound by ear (headless testing cannot hear), real mic, speech worker.

### Next
- No new prompt written. Mr. Scott chose a separate session focused on getting all the words correct (Opus).

---

## Test 9: Every Studio word list (November 27, 2026)

Studio commit 4008919 (same as Test 8). Code and data read only; nothing in the Studio repo was changed.

**How:** pulled every level's words and choices out of `src/data/level1.ts` with `tools/studio-tests/dump_words.ts`, then ran the new `tools/studio-tests/word_check.py`. It reuses the blocked-word fingerprints and the sound-alike rule from `tools/check_decodable.py` and checks each level against the skill sequence the Studio build actually uses. 11 levels, 335 words and runes, 670 tap choices. Placement probe words were checked against their source levels (all present).

**Key fact found while checking:** in tap mode the two wrong choices are **heard**, not read. The student sees the word and taps sound buttons. So a choice must never sound like the word, must never sound like a crude or hurtful word, and its spelling only matters for the audio file. Words and runes on screen still have to be decodable.

**Result:** 33 flags before the fix (some flagged twice), 0 after S-11 on a scratch copy outside the Studio repo. Every replacement word already has a recorded clip, so S-11 adds no audio.

### Ranked problems

| # | Problem | Where | Why it matters | How sure |
|---|---|---|---|---|
| 1 | **Hurtful or crude words played aloud as tap choices.** One World 3 rune choice is a spelling of an anti-gay slur. One World 1 choice is a slur for Mexican people. Others are a weight insult (2 levels), crude slang (2 levels each, two words) and a soda word that also means a drug. A World 1 rune and a World 2 choice each sound like crude words when read aloud. | W1 L1 to L5, W2 L3 and L5, W3 L1 | Students hear these from the game's own voice. Many of Mr. Scott's students are Hispanic. This is the kind of thing that ends a pilot. | Certain. The slur spelling was missing from the blocked list; added as a fingerprint. |
| 2 | **Short i and short e choices before m or n** (pin and pen, him and hem, ten and tin): 16 entries. | W1 L3, L4, L5 | These sound the same for many Gulf Coast speakers (the pin-pen merger). A student who hears two identical choices has to guess, and a right reader loses crystals and lock credit. W1 L3 is the e versus i level, so it hit hardest there. | High |
| 3 | **A choice that sounds exactly like the word:** sun with the choice "son". | W1 L4 | Two buttons say the same thing. No way to be right except luck. | Certain |
| 4 | **Words that use a pattern before it is taught:** frost (final st, taught in L4) and frill (ll, never taught) in W2 L3; blink (nk, never taught) in W2 L5. | W2 L3, L5 | Breaks the rule that every word on screen is decodable with what was taught. | Certain |
| 5 | **Rune "tev"** ends in v. English words do not end in a single v, so the rune teaches a spelling that does not exist. | W1 L3 | Small, but runes are pure decoding practice and should follow real spelling rules. | Certain |
| 6 | Skill sequence gaps in World 2: no ng, nk, tch, floss (ff, ll, ss), three-letter blends, or most l and r blends. World 1 adds o and u together in Level 2 (DESIGN.md had them one level at a time). | World 2, World 1 L2 | Students finish World 2 without patterns World 3 words will lean on. No fix now; Claude plans these with Step 8. The World 1 order stays as built. | Certain |

### Fixes chosen (Claude's reading call)

- W1 L3: hem, pen, men, den and ten are replaced by bed, leg, set, beg and let, so the e versus i level is fair for merged speakers. Short e keeps 12 real words and 6 runes.
- Every i/e choice before m or n becomes a, o or u.
- Runes: "fim" becomes "zim" (L1, L5); "tev" becomes "teb" (L3).
- W2 L3: frost and frill come out (fr keeps 4 real words and 2 runes). W2 L5: blink becomes blip.
- All flagged choices get ordinary replacements that already have recordings.
- Full list: prompt S-11.

### Not verified
- Sound of the new choices in the game (all clips exist in the word sprite; not heard).
- Spanish glosses for the 5 new W1 L3 words have no Spanish audio clip, same as the other levels after Level 1.

### For Mr. Scott to check by hand
- After S-11, play W1 L3 in tap mode for a minute: tap the choice buttons on "pin" and "bed". No two choices should sound alike.

---

## Test 8: S-09 half crystals on Expert (November 27, 2026)

Studio commit 4008919. **S-09 passed.** Lint and build clean. No page errors in the payout runs.

| Checked | Result |
|---|---|
| 48 payout cases: four difficulties; first try, second try, heard first, heard first then second try, shown; real words and runes (tap), real words spoken first and second try | Pass. Only Expert second try changed: real word 6, rune 13, spoken 6. Other difficulties still pay 4, 8 and 4 |
| Feedback line | Pass: the new line shows only on the Expert half payout. Fits on screen at 1093 x 614 |
| Streak and Rift Lock counts, Expert and Normal | Pass: a second try reset the streak to 0 and added no lock credit |
| Files changed | Pass: BUILD.md, session log, RuneForgePanel.tsx, level1.ts (4 files, about 300 KB full size) |

### Ranked problems

| # | Problem | Why it matters | How sure |
|---|---|---|---|
| 1 | The sound rule card after a first miss ends by saying the missed word. The second try then pays half (6 or 13), while tapping the speaker before answering pays 4 or 8. This card behavior is older than S-09; S-09 raises what the second try pays on Expert. | A student can miss on purpose or guess, hear the word, then pick from the two choices left for half pay. A miss still resets the streak and gives no lock credit. | High (from code; audio cannot be heard in testing) |

### Not verified
- Real microphone and Azure scoring. Spoken reads used a stand-in for Chrome's recognizer, which does not check spoken runes.
- The voice fit version of the new line (code read only).
- A full 8 word Mega Forge run after a miss. The practice list code did not change.

---

## Test 7: How the Studio build handles missed words (code read, November 27, 2026)

Studio commit 72b0305. Read the code and ran lint (clean). No play test; nothing changed since Test 6. Checked before writing the Expert grace prompts.

### What happens on a miss today (all difficulties)

| Step | What the code does |
|---|---|
| First miss (tap or speak) | Word stays up, letter tiles show, the sound rule card opens with time stopped. No crystals lost. |
| Right on the second try | Pays 30% (real word 4, rune 8, spoken 4). Streak resets. Counts as not clean for the Rift Lock. Word goes on the practice list. |
| Second miss | Word is shown and read aloud. Forging it pays 3. Word comes back later. |
| Three spoken misses on one sound | Quick voice check opens once per sound. |
| Difficulty | No miss rule checks the difficulty. Expert treats misses the same as Easy. |

### Ranked problems

| # | Problem | Why it matters | How sure |
|---|---|---|---|
| 1 | **Closed, not a problem (Mr. Scott, Nov 27):** missing many words should be able to cost the level, which motivates careful reading. S-10 cancelled. Original note: **Misses can end an Expert level.** A level is won only after all Rift Locks fill (for example 10 of the last 11 first-try reads). Misses delay the locks. Past the listed waves, each extra wave gets 10 to 18% more health and about 14% more creatures (World 1 Level 3: after 5 extra waves, about 1.75 times the health and 1.7 times the creatures). On Expert this spiral ends in defeat for a student who misses words. | Breaks the approved rule "misses never end the level". Hits the readers who need the practice most. | High (from code; growth numbers from the level data) |
| 2 | **No second-try grace.** Expert pays 30% for a second-try read, the same as every difficulty. The approved rule is half. | Approved decision not built. | Certain |
| 3 | The Expert grace decision is in AI-STUDIO.md but not in the Studio BUILD.md decisions list. | AI Studio reads BUILD.md every time. | Certain. S-09 and S-10 add it. |

Note for later (no prompt): the same extra-wave spiral exists on Easy, Normal and Hard. Mr. Scott decides after his Normal playtest (CHECKLIST Step 6) whether lower difficulties get it too.

### Prompts written
- S-09: half crystals for a second-try read on Expert (problem 2).
- S-10: cancelled (see problem 1).

### For Mr. Scott to check by hand
- After S-09, on Expert: miss a word, then read it right. It should pay 6 (rune 13).

---

## Test 6: S-08 documentation check (November 27, 2026)

Studio commit 72b0305. **S-08 passed.**

- Only `BUILD.md` and `docs/SESSION-LOG.md` changed.
- The sync rule and the decision line say the 150 file and 15 MB numbers apply to each sync.
- A search of `BUILD.md`, `README.md` and `docs/DESIGN.md` found no rule applying them to the whole repo.
- Documentation only, so no lint, build or play test was run. No new problems to rank.

---

## Test 5: November 27, 2026 (S-05, S-06 and S-07, Studio commit 05a82e3)

Result: **S-05 passed. S-06 passed. S-07 passed.** The two voice tasks still need Mr. Scott's listening check. Lint and build clean.

| Step | Checked | Result |
|---|---|---|
| S-05 | All 7 walkthrough speaker buttons at 1366 x 768 and 1093 x 614 (each step opened directly, not played through) | Pass: each played its own `walk.step` clip, no computer voice |
| S-06 | All 11 level card speakers | Pass: each played its own `level.*` clip, no computer voice |
| S-06 | Silent e card after a missed word in World 3, both screen sizes | Pass: `rule.magice.v1` played when the card opened and when tapped |
| S-05, S-06 | Audio file | Pass: 19 new clips inside the sprite, no overlaps, none silent. 77 old entries unchanged and old audio identical sample for sample |
| S-07 | New build at default dials against commit b4049ab at Mr. Scott's dials: 11 levels, regular, extra and bonus waves, 558 creature groups per difficulty | Pass: no mismatches in counts, health or speed. 48 boss checks, no boss count changed. Dials start at 100 |
| S-07 | Difficulty descriptions and BUILD.md decision line | Pass (code) |

A scripted Level 1 run on Normal (about 2 minutes, 31 words) reached wave 3 with no page crash. Console errors were failed or missing resource loads in the test setup.

### Not verified
- How the new clips sound. A basic offline speech-to-text tool followed the walkthrough text roughly and could not judge single names or pronunciation. AI Studio's log says it listened to the clips.
- Walkthrough steps 1 and 5 and the silent e rule start with no quiet lead-in, unlike the other new clips. Listen for a clipped first sound.
- Microphone and the online speech checker (not reachable from the test computer).

### Size
146 tracked files, 16.3 MB (15.5 MB before these tasks). AI Studio's log reports 147 files and 29 MB with no total change, which does not match this count. The syncs succeeded.

### Correction to Test 1, problem 4
Test 1 called it certain that the repo was past its sync limit. That was wrong. See "GitHub and sync limits" below.

### GitHub and sync limits (checked November 27, 2026)

| Limit | Number | Source |
|---|---|---|
| GitHub: one file | blocked over 100 MiB, warning over 50 MiB | GitHub Docs, About large files |
| GitHub: one push | 2 GB | GitHub Docs, Repository limits |
| GitHub: whole repository | recommended under 10 GB on disk (the large files page says ideally under 1 GB) | GitHub Docs |
| GitHub Pages: published site | 1 GB | GitHub Docs, Pages limits |
| AI Studio: GitHub import | 1,000 files | Google AI developers forum reports, not official documentation |

- No GitHub or Google documentation found in this search gives a 150 file or 15 MB limit. Those were this project's own safety numbers.
- Project history: the Studio BUILD.md says a 653 file commit failed. In the last 30 commits, the 106 file, 9.0 MB commit is the largest by file count and by size, and it is on GitHub. Syncs also succeeded with the whole repo at 16.3 MB.
- Conclusion: the evidence fits a problem with how much one sync carries. The exact per sync limit is unknown. 150 files and 15 MB per sync are kept as cautious project numbers.

---

## Test 4: November 27, 2026 (S-04 hero power voices, Studio commit af697b2)

Result: **S-04 passed.** Lint and build clean. Only the three speech ids and the Studio session log changed.

| Done when | Result |
|---|---|
| Rally, Meteor and Time Freeze play a recorded clip, no computer voice | Pass: each started its `hero.*` clip during a live wave |
| On-screen messages unchanged | Pass (code) |

- AI Studio's log says the clips say "Rally.", "Meteor." and "Time Freeze." Claude cannot hear them. Mr. Scott checks by ear.
- Still on the computer voice: walkthrough speaker button (S-05). Level names and silent e rule wait for S-06.
- Studio repo: 146 files, 15,495,248 bytes.
- S-07 has not been run yet.

---

 November 27, 2026 (S-02 Builder Mode and S-03 top bar, Studio commit b4049ab)

Result: **S-02 passed. S-03 passed.** Lint and build clean, no page errors.

### S-02

| Done when | Result |
|---|---|
| Student view and Teacher Mode show no dials | Pass |
| Code runner-build shows the badge and 16 dial boxes | Pass |
| Default dials: wave 1 matches the build before S-02 (creature counts, health, speed, words to wave) | Pass, identical on all four difficulties in Level 1 and World 2 Level 1 |
| One dial at a time (Normal: count 50, extra words +2 and -3, health 200, speed 150) | Pass, only Normal changed each time |
| Limits, Copy dial values, Reset to default | Pass |
| Reload turns Builder Mode off and resets dials; no new saved data | Pass |
| Changing a dial mid-battle | Pass, word counter went from 8 to 10 |

Not tested by play: bosses staying at full count (confirmed by reading the code).

### S-03

| Done when | Result |
|---|---|
| No overlap, clipping, covered buttons or buttons under 32 x 32 | Pass at 1024 x 576, 1093 x 614, 1199 x 700, 1200 x 700, 1366 x 768 and 1920 x 1080; student, Teacher and Builder Mode; normal, last word, and bonus round with Finish |
| 1366 x 768 looks as before | Pass, student view buttons are in the same positions |
| Walkthrough banner clears the top bar | Pass at 1024 x 576 (step 1) |

Small note, no prompt: when the bar runs out of room it wraps to a second row. In student view at some widths (seen at 1024 and 1200) the right-side buttons drop a row when the wave button text gets longer ("Build first!" or "Bonus").

A scripted Level 1 run on Normal still built defenders, forged 52 words and ran waves to the end screen.

### Robotic voice (CHECKLIST Step 4)

Checked by catching every call to the browser's computer voice.

| # | Problem | Cause | How sure |
|---|---|---|---|
| 1 | Rally, Meteor and Time Freeze speak in the computer voice | The engine asks for `power.rally`, `power.meteor`, `power.freeze`. Recorded clips exist under `hero.*` and are never used. | Certain (heard in test) |
| 2 | Walkthrough speaker button uses the computer voice | No recordings for the 7 steps | Certain (heard in test) |
| 3 | Silent e rule line and level card speaker use the computer voice on the live site | No `rule.magice.v1` or `level.*` recordings | High (from code and audio files; not played in test) |

Good news: all 434 Rune Forge words and sound choices have recordings.

### For Mr. Scott to check by hand
- After S-04: listen to what the three hero clips say. Claude cannot hear them.
- After S-05 and S-06: listen to every new line.

---

## Test 2: November 27, 2026 (S-01 Teacher lock, Studio commit 8fbb0ee)

Result: **S-01 passed.** Lint and build clean, no game errors.

| Done when | Result |
|---|---|
| Fresh load: no Playtest, scene previews, Clear, Unlock All, Reset Placement, Load MP4 | Pass at 1366 x 768 and 1093 x 614 (title, Settings, battle, defeat cut scene) |
| Wrong code shows "That code did not work." | Pass, Teacher Mode stays off |
| Code rift2026 shows the tools and the amber badge | Pass |
| Reload turns Teacher Mode off | Pass |
| Level 1 still plays | Pass in Listen and Pick (words forge, defenders build, waves run, defeat screen shows). SAY IT not testable here |

AI Studio also gated extra tools it found (Clear Level/All Locks in Settings, a teacher unlock button on locked level cards). Good.
Also in this build: the Level 1 walkthrough was reordered so it finishes before Wave 1 (Mr. Scott's direct request). It starts and shows 7 steps; Mr. Scott checked the rest.
Note: the scripted player still loses Level 1 on Hard (expected; it plays worse than a person, and Mr. Scott judged Hard right).

---

## Test 1: November 27, 2026 (Studio commit 8ceb3df, "adjust wave pacing and combat speed")

**How it was tested:** built exactly the way GitHub Pages builds it, served under `/rift-runners-studio/`, played in headless Chrome at 1366 x 768 and 1093 x 614. A scripted player read every Level 1 word through Listen and Pick (waiting 1.7 seconds before each Forge, like a real student), placed defenders near the trail, and used hero powers. Four full runs plus code reading.

**What works well:** `npm run lint` and the build pass with no errors. The page loads in about a second. The painted map, defenders, creatures, effects and Rune Forge look finished and run at 60 frames a second in the test browser. Three sound choices differ only in the vowel (hat, hut, hit), which is a good decoding check. Runes are tap only. Runner Basic Training, four difficulties, Spanish supports, voice fits and Copy Teacher Note are all present. No game errors in the console.

**Could not test here:** audio, a real mic, Azure speech (the speech service is not reachable from Claude's computer), and a real Chromebook.

### Ranked problems

| # | Problem | Why it matters | How sure |
|---|---|---|---|
| 1 | **Test and setup tools are on student screens.** Playtest buttons (Fluent +273, Steady +112, Guided +61) in the Rune Forge, Opening/Victory/Defeat scene links on the title, lock Clear buttons, Unlock All Levels and Reset Placement in Settings, Load MP4 in the cut scene player. | Students get free crystals without reading and can open every level, which breaks the game and the teacher data. The Dec 2 audience will see them too. | Certain. Prompt S-01 |
| 2 | **Level 1 is likely too hard since this morning's change.** That change cut all defender damage by a third, slowed creatures by a third and raised Level 1 to 5 waves with bigger groups (17 creatures in wave 3). Scripted results: perfect reader on Normal with 21 defenders lost at wave 4; 60% reader on Normal lost at wave 2; 60% reader on Easy lost at wave 3. | Level 1 is where a struggling reader decides whether to keep playing. Losing it with every word right will end the game for them. | Medium-high. The script never upgrades defenders and places them less cleverly than a person. Mr. Scott should play Level 1 on Normal once to confirm before S-02. |
| 3 | **Speak mode on the live site needs a second web address.** On GitHub Pages the game sends audio to `rift-runners-speech.jimmaoscott.workers.dev`. Title fonts come from Google Fonts. | If IT unblocks only github.io, speak mode drops to Chrome speech and the title font looks wrong. | Certain (from the code). Added to the Dec 2 list. |
| 4 | **The repo is past its own GitHub sync limit:** 146 files (limit 150) and 16 MB (limit 15 MB). | The next art or audio addition can make AI Studio's sync to GitHub fail, which leaves no backup and no live update. | Certain. Prompt S-03 |
| 5 | **The level card story cannot be heard and reads above students' level.** The speaker on the level card reads only the level name. The story paragraph ("The dimensional rift has torn open at the forest border...") has long, multisyllable words. | Breaks the rule that every word can be heard; students who read at a 3rd to 4th grade level will skip it. | Certain. Prompt S-04 |
| 6 | **The Level 1 walkthrough can be skipped the first time.** | Mr. Scott decided Nov 21 that the first-time tutorial cannot be skipped. | Certain. Prompt S-05 |
| 7 | **Creatures still pay crystals** (1 to 4 each) and wave clears pay 15 to 50. | Conflicts with the Nov 21 rule that reading is the only income. The amounts are small. | Certain. Needs his decision, then S-06 |
| 8 | **Small screen overlap:** at 1093 x 614 (a Chromebook at 125% zoom) the pause button covers "Send now". | Hard to tap on some Chromebooks. | Certain, small. S-07 |
| 9 | **A lock count went down after a miss** (Easy run: short a went from 7/9 to 6/9). | May feel like a penalty for a miss. Could be on purpose. | Medium. Check the code first (S-08). |

### Mr. Scott's answers (Nov 27)
- 2: Hard and Expert are spot on for Level 1. Open: make Easy and Normal easier for struggling readers.
- 4: Not a problem. The trouble came from one huge first sync; syncing after every build keeps it small.
- 5: The story paragraph needs a speaker now; rewriting the text waits for the final static story-script pass. Hero power names play in a robotic voice.
- 6, 7, 9: Fine as they are. Walkthrough skip, a few crystals per kill and lock counts stay.

### For Mr. Scott to check by hand
- Play Level 1 on Normal once: too hard, about right, or too easy?
- On a Chromebook: SAY IT on "pin", "cut" and "top" (the words the old build's mic missed).

---

## Code structure review: November 27, 2026

Mr. Scott asked whether AI Studio is writing the same things over and over. Findings, biggest first:

1. **Speech scoring:** `scoreAzureWord` (`src/lib/speech.ts`, lines 681 to about 1420) is one function of about 750 lines. Each sound family (short vowels, sh/ch, th, wh, -ck, L and R blends, S blends, final blends, silent e) has its own hand-written block with its own numbers. Every new world adds another block. Risk: inconsistent rules and bugs that are hard to find. Fix: one checker plus a rules table (C-1).
2. **Level data:** `src/data/level1.ts` is about 4,300 lines holding all 12 levels, word lists, waves, creatures, defenders and cut scene text. Works, but word lists are hard to check and every level adds to one file (C-2).
3. **Battle engine:** `src/game/CanvasBattleEngine.ts` is about 4,860 lines with about 26 places that branch on defender type. Adding a defender means editing many spots (C-3).
4. **Leftovers:** World 1 level names typed directly into save loading (`src/lib/metrics.ts`, about lines 378 to 434) and about 20 "w1-l1" fallbacks. Saves for later worlds still work, so this is cleanup only (C-4).

What is already done once and shared, and works well: audio sprites, the Spanish text file (`src/data/ellSpanish.ts`), level definitions read from one table, difficulty multipliers, and art loading.
Recommendation: no cleanup before Dec 2. After, one cleanup prompt at a time, each saying the game must play exactly the same, with Claude's scripted test before and after.
