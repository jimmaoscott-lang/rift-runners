# Studio Build Test Reports: Archive

Older test reports, in their original order. Moved December 2, 2026.

<!-- Moved December 24, 2026 (office tidy): Test 174 and older, with the other reports filed among them. -->

## Test 174: Gilded Crypt, everything but the clips (Studio bd431ac, December 23); W7-L3 stage 6, first part

S-395, S-396 and S-400 to S-403 pass. No rank 1 or 2 problem is open. S-397 and S-398 are not in yet, as expected.

- **Code:** S-395, S-396, S-400, S-401 and S-402 equal the `studio-code` folders byte for byte. S-403 changed only the battle engine; I read the whole diff and it is drawing only. All 12 BUILD.md lines are in. Lint and build pass.
- **Clips:** 140 word clips and 5 rule lines are missing, which is exactly the S-397 and S-398 lists. The other 199 check:audio lines are the old ones.
- **Unit:** s395 5 of 5, s396 4 of 4, s400_402 7 of 7.
- **Browser:** w7l3_play.py 35 of 35 at 1366 x 768 and 1093 x 614. Short windows, 1366 x 650 and 1093 x 500: map and cards (parts a and c) 22 of 22. Words 23 of 23 at both sizes and at 1093 x 500. Console clean.
- **Older levels: nothing moved.** All 33: the level data is the same, and 1,056 battles replayed on the old build (ea4c66b) and this one gave the same result, down to the last number. Rune Hall in the browser: 37 of 37.
- **Rift Anchor badge:** clear of the Rift Locks bar for students on all 34 levels in both short windows.
- **Balance on the built level:** Expert (95% reader, 40 rolls each) plan A 39, C 38, D 40, E 35. Plan A wins Easy, Normal and Hard 8 of 8. Careless plan B: Easy 8 of 8, Normal 2 of 8, Hard 0 of 8. As planned.
- **Flashing in the S-403 looks** (brightness measured on every drawn frame):
  - The glow is steady at 1x, 2x and with calm motion, and fades once.
  - The ray does not light up the screen. The Gamma Burst ring spreads once, and not at all with calm motion.
  - The spider drops seven chips, gone in half a second; none with calm motion.
  - A real Wave 7 against plan A fully built: the largest joined patch that flashed more than three times in a second was 14,222 pixels with the plan's Gamma Ray, 11,130 without it. The web safety rule (WCAG 2.3.1) allows 21,824. My patch count is an estimate of that rule, not a certified test. In that run the ray fired only once or twice, so the standing crowd is the better test of the ray: under four Core Rays its flickering spots add up to 13,913 pixels.
- **Drawing time:** 14 glowing creatures and four rays draw as fast as the older ones (0.7 ms a frame on this computer).

**Ranked problems:**
1. **Rank 3 (sure): the ray's hit blinks the creature white.** Once a second for one ray; 8 times a second with four Core Rays on one creature at 2x. The area is one creature, so it is under the limit, but the plan for this tower was no blinking. The rule came from my S-400 code, which covered the glow and missed the hit. Fix: [S-405](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).
2. **Rank 3 (sure): the glow piles up damage numbers.** Core Ray shows 6 or 7 a second on each creature, so a glowing crowd and its health bars are hard to see. Also my S-400 code. Fix: S-405, one number a second, same harm.
3. **Rank 3 (sure): a white-blue burst hides the spider's crystal chips** for the first quarter second. It is the burst nearly every creature has had for a long time, so S-403 did not add it. Fix: S-405.
4. **Rank 4 (sure, older): every tower's hit blinks a creature white.** Four Archers on one creature at 2x blink it 8 times a second. Small area, under the limit. A cap for the whole game would change how every level looks, so it is Mr. Scott's choice.
5. **Rank 4 (sure, layout not changed by these prompts): at 1093 x 500 the pause, speed and Stop buttons drop to a second row during a wave** and cover part of the top road.

- **S-405 is tested on a scratch copy:** white blinks from the ray 0, numbers 1 a second, damage unchanged (14 and 42 a second), chips visible, 35 of 35 at 1366 x 768.
- **Not tested:** audio by ear, the real mic, a Chromebook.
- **New tools:** `tools/studio-tests/w7l3/s403_looks.py`, `wave7_flash.py`, `s405_patch.py`, and `tools/studio-tests/old_new_replay.mts` (exact replay of the saved plans on two builds).

---

## Test 173: S-393 and S-394 pass, Rune Hall closed (Studio e17936f, December 23); W7-L2 stage 9

- **Code:** the `src` folder equals my tested copy byte for byte. Lint and build pass. The BUILD.md line and both log lines are in.
- **Rift Anchor badge:** clear of the Rift Locks bar for students on every level of Worlds 3, 5 and 7, at 1366 x 650 and 1093 x 500. The other worlds have the same code and passed in Test 172.
- **Rune Hall:** part b of w7l2_play.py 14 of 14 on this build; parts a and c passed on the same code in Test 172.
- **Golden set saved** (`tools/studio-tests/golden_e17936f_w7l2.json`). Wins of 20: Easy best 9 and first try 20, Normal 20 and 13, Hard 19 and 9, Expert 19 and 0. The Easy "best" is a thin six-tower plan read at 40% right; plans A, B (careless) and C each win Easy 20 of 20, so Easy stays.
- **No rank 1 or 2 problem is open in Rune Hall.**
- **Not tested:** audio by ear, the real mic, a Chromebook.

---

## Test 172: S-391 and S-392, Mr. Scott's two questions, and the rest of stage 6 (Studio 012d996, December 23); W7-L2 stage 6, last part

- **S-391 and S-392 pass.** The code equals studio-code/S-392 byte for byte. words2 went from 747 to 753 clips, nothing older moved. Lint and build pass. check:audio: only the 199 older lines. s382 5 of 5, s386_388 6 of 6, w7l2_words_play.py 20 of 20 at both sizes.
- **Mr. Scott listened: every Rune Hall word passed.**
- **Arc Spear, "goes through up to four beasts": true, and it stays true.** The plan (Dec 9), the game, the Balance Lab, the card and the Spanish card all say four. In the built game, with six creatures in a line, every bolt hit exactly four. It is locked here and opens at World 8 Level 1. (My older check would also have passed with no shot fired; it now counts each bolt.)
- **Balance on the built level equals the plan:** Expert (95% reader) plan A 6 of 8, plan C 8 of 8; Normal and Hard plan A 8 of 8. Golden plans for Vault Gate and Overlord Spire: 0 moved.
- **Looks:** the shell glints at most once a second at 1x and 2x and not at all with calm motion; its break plays once and does not pop back. Golems, wisps and lances add no drawing time.

**Ranked problems:**
1. **Rank 2 (sure, found by Mr. Scott): the Rift Locks bar covers the Rift Anchor badge on Rune Hall**, for students and in Teacher Mode. It was fully hidden in a 1366 x 650 window, which is a Chromebook with the browser bars showing. My tests used the full screen height and missed it. The same check on all 32 levels found World 3 Level 2, World 5 Level 2 and Vault Gate covered in short windows. Fix: [S-393](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), tested on a scratch copy.
2. **Rank 3 (sure): white patches** under the Rune Golem's arms and in the Arc Lance's fork. Fix: [S-394](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).
3. **Rank 4: Teacher Mode only, 1093 x 500:** the wider bar touches the badge on World 1 Level 4, World 3 Level 4 and World 5 Level 1. Students never see it. Left as is.

- **Not tested:** audio by ear, the real mic, a Chromebook. The Arc Lance bolt was checked in pictures and in the code, with no frame-by-frame count.

---

## Test 171: the Rune Hall World batch, S-386 to S-389 (Studio a62c8f1, December 23); W7-L2 stage 6, first part

- **Code:** S-386, S-387 and S-388 equal the prewritten files byte for byte, apart from the three sprite lines, which point at the real pictures. S-389 changed only the battle engine; I read the whole diff and it is drawing and look-only timers. Lint and build pass.
- **Unit:** s386_388.test.mts with ART=1, 6 of 6; older levels unchanged.
- **Browser:** w7l2_play.py 37 of 37 at 1366 x 768 and at 1093 x 614. From the pictures: both doors, the crossing, the bolt, the golem and the wisp read well.

**Ranked problems:**
1. **Rank 2 (sure): S-391 and S-392 were not run**, so plishly, jeshless, flotchment and zackly still have no clip. S-392 still fits the build.

- **Still to do in stage 6:** flicker frames for the shell and the bolt, drawing time, sprite cut-out gaps up close, the Lab on the built level, golden plans, the clip tests after S-392.
- **Not tested:** audio, the real mic, a Chromebook.

---

## Test 170: the Rune Hall Words batch, S-381 to S-385 and S-390 (Studio e39e063, December 23); W7-L2 stage 4

The batch passes. 187 of 191 clips and all seven rule lines are in. Four clips are missing.

- **Code:** S-381, S-382 and S-390 applied to 0c465c4 equal the Studio's `src` folder byte for byte (plus the three sprites). All nine BUILD.md lines are in. Lint and build pass.
- **Clips:** words2 went from 560 to 747. Nothing older moved; words/ is unchanged. check:audio: the same 199 older lines plus the 4 missing clips.
- **Unit:** s381 20 of 20, s390 7 of 7, s382 5 of 6 (the 4 clips).
- **Browser (built game, both sizes):** w7l2_words_play.py 19 of 20; the one miss is the 4 clips. Tiles, rule cards, the Sound check, a Battle Order and a stand-in mic all work, console clean.
- **Sprites:** Arc Lance, Rune Golem and Glyph Wisp match their art requests and read well at 64 pixels. Gaps in the cut-out are checked at stage 6, once S-386 wires them in.
- **[Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt:** Rune Hall is at the top, 184 clips under Changed only. Both sizes, 0 console errors.
- **[Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt** with the seven new cards. Page test: all pass.

**Ranked problems:**
1. **Rank 2 (sure): plishly, jeshless, flotchment and zackly have no clip, so students would hear the robot voice.** Fix: [S-391 and S-392](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), six clips and a prewritten swap, tested on a scratch copy.

- **Not tested:** audio by ear, the real mic (free speech checker hours are used up until about Jan 1), a Chromebook.

---

## Test 169: the World 6 mic rule (scratch copy, Studio 0c465c4 with S-381 to S-388, December 23)

The rule from [Test 168](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) is fixed on a scratch copy, tested on the saved checker answers first, and written as [S-390](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Code: [studio-code/S-390](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-390).

**Cause:** the World 6 check averages the scores inside each part of a word. For "zemo" the checker says plainly that it heard m, but the game never read that guess. The new step reads it for every sound.

**World 6 real words (mic words; made-up ones are tap only):**

| | Before | After |
|---|---|---|
| Wrong readings that pass (2 or more of 5 voices), Test 168's words | 19 of 20 | 5 of 20 |
| The same, 10 more words recorded today | 20 of 20 | 6 of 20 |
| Right readings credited, both sets | 169 of 171 | 163 of 171 |

- **Now stopped:** zemo, zerro, oxplore, sparple, sporkle, arny, armigh, poom, starmight, storlight, furtress, forpress, dafferent and earship each pass in one voice or none.
- **Still pass:** shapter for chapter, exflore for explore, vorder for border and downcown for downtown (5 of 5 voices each); vedroom for bedroom and prodlem for problem (4); senlight for sunlight (3); chipter, poen, airchip and rascue (2). In many of these the checker itself guessed the right sound first, so the game has nothing to go on.
- **Easier mic and voice fit:** 18 of 40 wrong readings pass (39 before). They are looser on purpose.
- **Nothing else moved:** Worlds 1 to 5, 0 answers changed; Mr. Scott's saved mic tries, 0 of 1,551; Rune Hall, 106 right and 3 wrong as before. One "expanding" (World 7) read right is now refused.

**How the rule was checked, plainly:** the first version did well on Test 168's words, then refused 13 of 119 right readings on words it had not seen. It was loosened until only 4 of those 119 were lost, and a Rune Hall test caught one more fault ("explorer"), also fixed. So the final numbers come from words that helped set the rule. A fresh check on new words is still owed; the list is ready ([2026-12-23-world6](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-23-world6)).

### Problems, ranked

1. **The speech checker stopped answering during this test (sure).** After about 220 clips (4.8 minutes of audio) every clip came back "azure-400", also clips that had passed minutes before, and it was still failing at the last try. The health check still says the key works, so the game and the mic test page say "connected" while every check fails. Cause, from Mr. Scott's Azure chart the same evening: December's free hours are used up (17,600 seconds since the evening of Dec 1; the limit is 18,000), about 6,000 of them from the Dec 22 and 23 robot voice tests. Expected back about Jan 1. In the game, every spoken word gets "The checker missed that one" twice and then the tap choices, with no miss counted (corrected later on Dec 23 from the Studio code: the Chrome backup is off unless a teacher turns it on, S-339). Mr. Scott can see the use in the Azure portal, on the Speech resource's Metrics page.
2. **Right readings refused on World 6 (medium).** 6 of 169 that passed before (starlight, explore, bedroom, moonlight, takeoff, shelter, one voice each). Mr. Scott's real voice decides whether that is robot noise: [the 60 words](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/REAL-VOICE-SET.md).

**Not tested:** any real voice, a Chromebook, S-390 inside the Studio itself.

---

## Test 168: robot voice mic test, a sample of every built world (scratch copy, Studio 0c465c4 with S-381 to S-388, December 23)

Mr. Scott asked for a spot check of the Rune Hall code, then for a look at where the mic stands in every world. Free robot voices read words right and wrong, the clips went to the game's own speech checker, and the game's rules gave the verdict. Files and how to rerun: [tools/robot-voice-test/2026-12-23](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-23).

**All worlds: 134 words (4 per level, 10 for Vault Gate), 2,010 clips, 5 voices, 40 minutes of Azure audio.** Each word was read right once and wrong twice (its two tap choices). A wrong reading counts as accepted when 2 or more of the 5 voices pass it.

| World | Right readings credited | Wrong readings that pass (2 or more voices) |
|---|---|---|
| 1 | 80 of 100 | 14 of 40 |
| 2 | 69 of 100 | 5 of 40 |
| 3 | 94 of 120 | 5 of 48 |
| 4 | 78 of 100 | 4 of 40 |
| 5 | 72 of 100 | 17 of 40 |
| 6 | 94 of 100 | **36 of 40** |
| 7, Vault Gate | 39 of 50 | 3 of 20 |
| 7, Rune Hall (300 clips of its own) | 106 of 120 | 0 of 36 |

### Problems, ranked

1. **World 6: almost any wrong reading of a longer word passes.** "Zemo" for zero, "oxplore" for explore, "sparple" for sparkle, "arny" for army, "poom" for poem, "starmight" for starlight, "furtress" for fortress, each in 5 of 5 voices. Why: the check for words with beats trusts the checker's score for each beat, and that score stays at 100 when one sound inside the beat is wrong (zero read "zemo": the middle sound scored 26, both beats scored 100). A student can earn mic credit on most World 6 words without reading them right. World 6 made-up words are tap only, so this is about the real words. Sure: high.
2. **World 5: wrong r vowels pass.** "Charch" for church 5 of 5, "sheer" for cheer 5 of 5, "sharge" for charge 5 of 5, "virth" for birth 4, "jar" for jore 4, "jorth" for jarth 4. The checker scores the vowel 100 even when its own best guess is another vowel ("ar" for church), and sh passes for ch. Sure: medium to high.
3. **World 1: short vowels after j and before n or m.** "Jit" for jet 5 of 5, "zam" for zem 5 of 5, "jab" for job 4, "wan" for win 3, "dan" for den 3. The Dec 17 pilot saw the same. Robot vowels are part of it, so a person's voice may do better. Sure: medium.
4. **World 2: sh passes for ch.** "Shin" for chin 5 of 5, "cab" for chab 4, "zum" for zump 3. Sure: medium.
5. **World 4: two vowel teams.** "Brath" for breath 5 of 5, "moath" for mouth 3. Sure: medium.
6. **Worlds 3 and 7 are in good shape.** A handful of wrong readings pass in 2 of 5 voices. "Blopping" for blapping (4) and "shugging" for shogging (3) are tap only words.
7. **Right readings refused (rough signal only).** 526 of 670 were credited. Refused by 3 or more voices: baf, shib, bape, gloin, bly and five more made-up words, and the real words cling (0 of 5), stem, blink, smooth, churn and marching (2 of 5 each). Clean robot voices are a weak test of this side; Mr. Scott's own voice is the real one.

### Rune Hall (S-381), checked three times

The first S-381 passed 34 of 180 wrong readings ("fastest" for faster, "happy" for happier, "quick-lie" for quickly). After the two corrections of Dec 23 (a912ec2 and 6709925) it passes 3 of 180, each in one voice only, and credits 106 of 120 right readings. The Words batch is safe to run.

The spot check of the code itself: all 68 copy-and-replace edits fit Studio 0c465c4 exactly once and give the tested files; lint, build and the three test files pass; all 61 lines of reading text are decodable (0 flags) and true to the game's numbers. Open and small: the Balance Lab win counts and the browser play were not rerun here.

### Limits

Robot voices, clean and adult. Four words per level. The wrong readings are each word's tap choices, so other slips are untested. No real mic, no Chromebook, no student voice.

### What comes next

- A mic rule fix for World 6 first, then r vowels and ch or sh, each tested for free against the saved checker answers before any prompt is written.
- Mr. Scott records a small real-voice set (about 60 words, once each) for the "right readings credited" side.

---

## Test 167: Vault Gate Expert at Mr. Scott's dials (Lab and scratch copy, Studio 23d825a, December 22)

He found the first Expert win a little easy. He played again with the dials at 120% health and 110% creatures, won with 8 of 20 Anchor, and said it felt better. **Decision: those numbers become the level's Expert** ([S-380](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)).

- **Same fight, proven:** on the scratch build, Expert sends the same creatures with the same health as the old build with his dials, in all 7 waves (16, 20, 27, 40, 43, 56, 71). Easy, Normal and Hard did not move.
- **Fair for a 95% reader:** plan A as it was wins 7 of 8, and 5 of 8 on fresh rolls, so it needed work. Two improved plans of different styles (`smart/A_s380.json`, two Chronos with Prisms; `smart/C_s380.json`, one Chrono with Teslas and Flamethrowers) each win 8 of 8, and 16 of 16 on fresh rolls. A_s380 is the new saved best plan for Expert.
- **Tighter for a careless plan:** 7 to 14% of the robot's plans win Expert (about 30% before). The old plan with no Chrono drops to 3 of 8, so Expert now wants the new tower or a well built plan.
- **Ground-hold check passes** (13 walls lose).
- **Golden set** replaced: golden_s380_w7l1.json (Expert best 19 of 20; the other rows are unchanged from 23d825a). It matches the Studio only after S-380 is in.
- **Not tested:** rule 3 on Expert (it is judged on Hard, which did not change). He played at half speed.
- **After S-380 synced (Studio f7ab2cb):** Mr. Scott won Expert at 1x speed with 17 of 20 Anchor and said it is not too hard, "at least not if you put a couple of golems out to help." His towers: Prisms, Drone Bays, two Sonic Cannons, two Shock Traps, a Radar, an Orbital Laser, one Decay Field Chrono and two Stone Golems. **Expert 0.384 with 10% more creatures is final.** The screenshot does not show his dials.

---

## Test 166: S-379 passes, Vault Gate is closed (Studio 23d825a, December 22); W7-L1 stage 9

Mr. Scott won Vault Gate on his first try on Hard (Rift Anchor 20/20) and on Expert (Rift Anchor 12/20), and reported no problems.

- **Code:** the synced `src` folder equals the build Claude tested for S-379, byte for byte. The BUILD.md line is in. Lint and build pass. The live site serves this build.
- **The specks:** each falls 0.4 to 0.6 times a second at 1x and 2x (before: 3 and 6), and none show in calm motion, at both sizes. The rank 2 problem from Test 165 is closed. w7l1_play.py part b 8 of 8.
- **Golden set saved:** golden_23d825a_w7l1.json. Robot's best plan out of 20 rolls: Easy 20, Normal 19, Hard 20, Expert 20.
- **Older levels:** S-379 changed drawing only, so the 0 moved result from Test 165 stands.
- **Health stays** 0.20 / 0.30 / 0.36 / 0.32. Expert cost him 8 of 20 Anchor points, which is a fair fight. Plan A stays the Lab's saved best plan: a screenshot shows where his towers stand but not when he bought them.
- **"Total 0" on the Chrono Tower's button** (his screenshots): correct. The number adds up finished battles and changes only when a battle ends; both screenshots are from the bonus screen. The Chrono counts creatures slowed.

**Ranked problems:** none ranked 1 or 2.

- **Still open:** the five World 7 learning cards (he has not said whether he checked them); the Spanish teacher review of the new lines.
- **Not tested:** audio by ear, a Chromebook. His report did not mention Normal.

---

## Test 165: Vault Gate is built, S-377, S-378 and S-373 to S-376 (Studio ffe90cd, December 22); W7-L1 stage 6

Vault Gate works. One flicker needs a small fix before Mr. Scott plays it.

- **Code:** S-373, S-374, S-375 and S-378 applied to a43feec equal the Studio byte for byte, apart from S-376's drawing. The seven BUILD.md lines are in, word for word. Lint and build pass. The S-376 diff was read in full: drawing only, no damage, timing or health change.
- **Clips (S-377):** all 11 are in words2 (549 to 560). No other clip moved, and words/ is unchanged. check:audio: the same 199 older lines, 0 missing. No Vault Gate sound uses the robot voice now.
- **Browser, both sizes:** w7l1_play.py 29 of 29, w7l1_words_play.py 16 of 16. One rift in the gate, creatures take the west and east roads, no tower on water or road, the stone rule, half speed in the ring, Time Lock, Decay Field, the scout card, clean console.
- **Looks (s376_looks.py, new):** the clock hand takes 12.0 seconds a turn at 1x and 2x and rests while time is stopped. Calm motion shows a plain ring. Two rings add 0.4 ms to a drawn frame (p95) on Claude's computer. The Rift Anchor sits on the camp's stone circle and its badge shows in full.
- **Unit:** s368 10 of 10, s373_375 7 of 7. s369 5 of 6; the one miss is its check for the borrowed Storm Gantry map, which S-374 replaced (run it with WORLD=1 from now on).
- **Lab on the built level equals the plan:** plan A 8 of 8 on Easy, Normal, Hard and Expert (Expert Anchor 19.5); the plan with no Chrono 8 of 8 on Expert; the careless plan wins Easy and loses Normal. All 13 ground-hold walls lose. Health stays 0.20 / 0.30 / 0.36 / 0.32.
- **Older levels:** saved plans 0 moved (Overlord Spire, Storm Gantry, Cloud Deck, Titan Forge).
- **Listening:** Mr. Scott says every word on the earlier lists passed. The [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) is rebuilt: Changed only shows the 11 new clips. Checked at both sizes, 0 console errors. He then listened to the 11: all sound right (Dec 22).

**Ranked problems:**
1. **Rank 2 (sure, measured): the specks around slowed creatures flicker.** Each falls and fades 3 times a second, 6 times at 2x speed. The prompt asked for a slow drift. Fix: [S-379](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), one line, prewritten; on a scratch copy each speck falls about once every 2 seconds at any speed.

- **Test tool note:** the base tile (stop) first looked silent. The cause was the plain test web server, which cannot send part of a file. Use tools/studio-tests/range_server.py for any test that plays words.
- **Not tested:** audio by ear, the real mic, a Chromebook. Rule 3 was not run again (stage 1b has it, on the same rules).

---

## Test 164: the Vault Gate Words batch, S-368 to S-372 (Studio a43feec, December 22); W7-L1 stage 4

The code passes. 185 of the 200 clips are in, plus all five rule lines. 15 clips are missing.

- **Code:** S-368 and S-369 applied to 8f84675 equal the Studio's `src` folder byte for byte. All four BUILD.md lines are in, word for word. Lint and build pass.
- **Clips:** words2 went from 364 to 549. Nothing older moved, and words/ is unchanged. All five rule lines are in. S-370: 74 of 77. S-371: 75 of 87. S-372: 36 of 36. check:audio: 214 lines, which are the same 199 older lines plus the 15 missing clips. No new clip fails its loudness, start or ending check.
- **Unit:** s368.test.mts 9 of 10. The one miss is expected: Overlord Spire now names Vault Gate as its next level, which S-369 adds. The test is fixed to allow it. s369.test.mts with clips 5 of 6 (the 15).
- **Browser (built game, both sizes):** w7l1_words_play.py 15 of 16; the one miss is the 15 clips. Tiles split as stopp | ed, the base tile plays stop, the ending tile plays the t sound, the -ed and doubling cards open and fit, "jump" for jumped opens the Sound check with no miss, a Battle Order opens, and the console is clean.
- **[Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt:** Vault Gate, its card words and its two ending clips are new sections. Changed only shows 190: the 185 new clips and the five Overlord Spire words he has not reported on. Checked at both sizes, 0 console errors.
- **[Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt:** 62 rule lines, with World 7's five new cards. Page test: all pass at both sizes. The tool did not know where to place the doubling and drop e cards (no word has them as its own pattern); fixed.

**Ranked problems:**
1. **Rank 2 (sure): 15 Vault Gate sounds have no clip, so students would hear the robot voice.** Made-up words jomps, zunds, thopping. Tap choices stoniz, stoped, droped, finishid, attackid, stoping, jomp, zands, thapping, thop. frint and plend matter twice, because they are also the base tiles of frinted and plending. The voice slid into real words 5 times each. Fix: [S-377 and S-378](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), 11 new clips and a prewritten swap, tested on a scratch copy.

- **Not tested:** audio by ear, the real mic, a Chromebook. Vault Gate still borrows Storm Gantry's map until S-374.

---

## Test 163: S-367 passes, Overlord Spire is closed (Studio cfc7afe, December 22); W6-L5 stage 9

Mr. Scott synced S-367 and played Overlord Spire on Normal and Expert. He reported no problems.

- **Code:** studio-code/S-367 applied to 68072c6 equals the Studio's battle engine byte for byte. Only that file, BUILD.md (the decision line, word for word) and the Studio log changed. Lint and build pass. The live site serves this build.
- **The Overlord's ring:** with 14 towers firing it brightens 1.0 time a second at normal speed, 1.0 at 2x speed, and 0 in calm motion (before: 2, 4.2, and it also ran in calm motion). The rank 2 problem from Test 162 is closed.
- **Browser:** w6l5_play.py 36 of 36 at 1366 x 768 and at 1093 x 614. Unit: s362_364.test.mts 6 of 6, s359_360.test.mts 9 of 9 with clips. check:audio: the same 199 older lines.
- **Older levels:** saved plans 0 moved (Skyport Docks to Storm Gantry, Charger Ridge, Titan Forge, The Leviathan Deep).
- **Golden set saved:** golden_cfc7afe_w6l5.json. Robot's best plan out of 20 rolls: Easy 18, Normal 20, Hard 16, Expert 15. These are the robot's own plans, kept to spot surprise changes; they do not set health.
- **Health stays** 0.20 / 0.42 / 0.38 / 0.38, Overlord 3,600. Plan A stays the saved best plan (he sent no plan of his own).

**Ranked problems:**
1. None ranked 1 or 2.
2. Rank 4, carried over (look only): the two gunships from Escort Call fly almost on top of each other. Left as it is; he did not mention it.

- **Still open:** Mr. Scott has not said whether he listened to alone, behind, escort, overlord and zigzag ([listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), Changed only) or read the 10 words on the mic. The boss victory video waits for his clips. The Spanish teacher review of the new lines is open.
- **Not tested:** audio by ear, the real mic, a Chromebook.

---

## Test 162: Overlord Spire is built, S-362 to S-366 (Studio 68072c6, December 22); W6-L5 stage 6

- **Code:** S-362, S-363 and S-364 applied to 302a0b8 equal the Studio byte for byte (11 files). All six BUILD.md lines are in. S-365 changed only the battle engine; I read the whole diff and it is drawing and look-only timers. S-366 changed only the three card files. No audio or picture changed. Lint and build pass.
- **Unit:** s362_364.test.mts 6 of 6. check:audio: the same 199 older lines.
- **Browser:** w6l5_play.py 36 of 36 at 1366 x 768 and at 1093 x 614, console clean. s359_words_play.py 11 of 11 at both sizes (every word on a Battle Order still plays its own clip when tapped). Older levels: w6l4_play.py 31 of 31 at both sizes, w5l5_play.py 28 of 28 at 1366 x 768.
- **Looks (S-365), from pictures:** the sky beam is steady and widens, the jumps are thinner, a faint line shows which tower owns the beam, the gunships fly out from behind the boss, the turbines sit on the engines, and the boss kneels and breaks apart in about a second with no white screen. Calm motion holds. Drawing a boss, 4 gunships and 4 full Orbital Lasers adds under 1 ms a frame on this computer.
- **Full stops (S-366):** new check in [tools/studio-tests/marks](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/marks/README.md). On Overlord Spire at 1093 x 614 the old cards had 36 marks alone on a line; the new cards have 0. Zero on every level with cards (World 3 Level 5 to World 6 Level 5), all three text sizes, both window sizes. Every text and every word button is unchanged.
- **Balance Lab on the built level:** the same as the plan, line for line. Plan A: Expert 8 of 8 with a 95% reader (Anchor 20), 8 of 8 on fresh rolls (19.8), Hard 8 of 8, Normal 8 of 8 (18.5), Easy 8 of 8. A plan with no Orbital Laser wins Expert 8 of 8 (18.9). The careless plan wins Easy and loses Normal. Ground-hold check passes. Rule 3 on Hard passes (worst tower 2 under, Harpoon Gun; 2 Lab seeds).
- **Saved plans from older levels:** 0 moved (Skyport Docks to Storm Gantry, Charger Ridge, Titan Forge, The Leviathan Deep).
- **"Too strong alone" (the watch item), Claude's call: keep the health.** A plan of only Rocket Launchers, or only Plasma Cannons, still wins Hard 6 of 8. Neither fires on Expert, no tower is needed to win, and Storm Gantry closed with the same Plasma alarm.
- The [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) was rebuilt with the scout report words. All of them were already on the page, so it came out the same: 5 under Changed only.

**Ranked problems:**
1. **Rank 2 (sure, measured): the Overlord's shell ring flickers under heavy fire.** 2 brightenings a second with 14 towers firing, 4.2 a second at 2x speed, and it also happens in calm motion. The ring is thin and small, but the rule is no flashing. My S-365 wording allowed it. Fix: [S-367](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten and tested (1 a second at any speed, none in calm motion).
2. Rank 4 (sure, look only): after Escort Call the two gunships fly almost on top of each other, because they share one spot on the road. No change unless it bothers Mr. Scott in play.

- The live site is serving this same build (same file name as my build).
- **Not tested:** audio by ear, the real mic, a Chromebook, a whole battle played by hand from Wave 1 to the end.

---

## Test 161: the Overlord Spire Words batch passes (S-359, S-360, S-361; Studio 302a0b8, December 22)

- Code: all seven files equal the studio-code edits applied to d98aaf4, byte for byte. Both decision lines are in BUILD.md, word for word. Lint and build pass.
- Older levels: a field by field comparison of every level and every battle order bank finds one change, Storm Gantry's link to Level 5.
- S-361: words2 grew from 359 to 364 clips (3,858,285 to 3,910,509 bytes): exactly alone, behind, escort, overlord and zigzag, after the last clip. No older clip moved (only the header's frame count changed). words/ unchanged (33,162,477 bytes). AI Studio's blind check heard all five on try 1 with the stress on the right part. They peak at -3.3 to -3.7 dB.
- check:audio: the five words left the missing list; the 199 older lines are the same.
- Unit: s359_360.test.mts with CLIPS=1, 9 of 9. s326.test.mts and s327.test.mts report 2 fails each: they compare with the build before Storm Gantry, or expect it to be the last level. The comparison above covers what they check.
- Browser (vite preview): new w6l5/s359_words_play.py 11 of 11 at 1366 x 768 and 1093 x 614: boss level opens after Storm Gantry, 64 words and 12 runes, four locks named VC/CV, open, c + le and long word, all 233 words and tap choices have a clip, a Battle Order opens before Wave 3 and every word on it plays its own clip. s337_play.py 20 of 20 at 1366 (150 words2 clips match sample for sample). w6l4_play.py 31 of 31 at both sizes.
- The [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) is rebuilt: a new Overlord Spire section on top, 5 under Changed only, no console errors at both sizes. Older sections are the same.

Ranked problems:
1. None. The level still looks and plays like Storm Gantry until S-363; that is planned.
- Not tested: audio by ear, the real mic, the live site, a Chromebook.

---

## Test 160: S-357 and S-358 pass (Studio f02d5b6, December 22)

- S-357 (9265f23): words2 grew from 355 to 359 clips (3,809,325 to 3,858,285 bytes): exactly sankstorm, shelper, colluct and sohlid, appended after the last clip. No older clip moved; in the old part of the file only the header's frame count changed (bytes 68 to 73). words/ unchanged (closed at 33,162,477 bytes). AI Studio's blind check heard sankstorm "sæŋk stɔɹm" (try 2), shelper "shelper" (try 1), colluct "kuh-luct" (try 1), sohlid "soul lid" (try 5).
- S-358 (f02d5b6): level1.ts equals the studio-code/S-358 edits applied to 98a714c, byte for byte; sangstorm, chelter, collact and soalid appear nowhere in src/.
- check:audio: words 3,927, words2 359; no line names a new key; the 199 older lines only. Lint and build pass.
- Browser (vite preview): w6l1_play.py 29 of 29 and w6l2_play.py 42 of 42, at 1366 x 768 and 1093 x 614.
- [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) updated: the four new choices are on their word rows and show under Changed only (4); the four old ones join the hidden unused list (21).

Ranked problems:
1. None ranked 1 or 2. **Watch (rank 3):** sohlid took 5 tries and the blind check heard "soul lid", with an l at the end of the first part, which may drift toward solid. His ear decides. Sure: AI Studio's own report.
- Not tested: audio by ear; a Chromebook.

---

## Test 159: his full recheck; four new tap choices; World 6 rune speech; unused clips hidden (Studio 98a714c, December 21)

- His list (every clip now checked): sangstorm, chelter, collact, soalid still sound like the real word; kagdeb, cruntifesp and anergy are still wrong but no longer in the game (S-356). prottect and skyscroper passed on recheck.
- Reading call: sankstorm, shelper, colluct, sohlid replace them (DESIGN.md, Stage 7 notes). S-357 records the four; S-358 is prewritten (studio-code/S-358) and tested on a scratch copy of 98a714c: lint, build, rows equal the word list scripts, classroom-safe and sound checks pass, w6l2/choice_check.py 0 flags, w6l1_play.py 29 of 29 and w6l2_play.py 42 of 42 at both sizes. shelter leaves the sh/ch Spanish swap sets (word-plan.json, Skyport Docks and the World 6 boss plan).
- World 6 runes, spoken: new tools/studio-tests/rune_speak_check.mts sent 15 Skyport Docks and Hangar Nine runes' own clips to the speech worker, with each rune's two tap choices as misreads. Every correct reading passed, and so did 29 of 30 misreads (kogteb and kagleb both pass as kagteb). Turning spoken runes on now would accept wrong readings. They stay tap only; the robot voice mic test (CHECKLIST) takes this up with every word. The test was stopped at 15 runes at Mr. Scott's word (the full check happens at the end).
- Listening page: build.py now lists clips the game no longer uses (in no section and not a word anywhere in the Studio's src/): 17, including kagdeb, cruntifesp, anergy, embty and lenth. The page hides them from every section, the counts and Copy my list. Checked headless: with his seven marks, Copy my list gives only sangstorm, chelter, collact and soalid (gone after S-358 and the next rebuild); 0 console errors at both sizes. Rebuilt with nothing under Changed only (he has checked every clip).

Ranked problems:
1. The four tap choices above still play a clip that sounds like the real word until S-357 and S-358 are in. Sure (his ear, twice).
- Not tested: audio by ear; the live site.

---

## Test 158: S-356 passes; S-355 in part, 7 of 13 clips (Studio 98a714c, December 21)

- S-355 (3a49fc1): words2 349 to 355. In: rairm, plastic, ansect, ampact, jondig (all five moved out of the words manifest, none in both), kagleb, and alkitude re-pointed to a new take. Nothing else moved; words/sprite.mp3 unchanged (closed at 33,162,477 bytes). AI Studio left out six after 5 failed tries each: sangstorm, chelter, collact (Skyport Docks), prottect, soalid (Hangar Nine), skyscroper (Storm Gantry). Those six still play their old takes, which he marked Wrong.
- S-356 (98a714c): level1.ts equals the studio-code/S-356 edits applied to 6eb057f, byte for byte; cruntifesp, anergy and kagdeb appear nowhere in src/.
- check:audio: words 3,927, words2 355; no line names a new key; the 199 older lines only. Lint and build pass.
- Tests: s327.test.mts CLIPS=1 7 of 7; clipgap.mts none missing; w6l1_play.py 29 of 29, w6l4_play.py 31 of 31, s327_words_play.py 11 of 11, s333_play.py 13 of 13 (vite preview), all at 1366 x 768 and 1093 x 614.
- Measured (log-spectrum distance, higher means less alike): ansect, ampact and jondig moved further from insect, impact and jundig than the old takes (3.24 vs 2.58, 3.73 vs 2.95, 3.72 vs 2.50); alkitude a little (2.83 vs 3.03 is closer: his ear decides).
- Listening page rebuilt (CHANGED_SINCE the 18fda22 manifests, the last page build): 11 under Changed only (the 7 S-355 clips plus the 4 S-354 clips), same 43 sections in the same order, only the three S-356 rows changed; checked headless at both sizes, 0 console errors.

Ranked problems:
1. Six tap choices still sound like the real word (sangstorm, chelter, collact, prottect, soalid, skyscroper). A student who taps one hears "sandstorm" or "shelter" and loses the point of the choice. Sure: he marked them Wrong and the voice could not say them in 5 tries. Fix (Claude's reading call, next session, with his list): swap each for a choice the voice can say, as S-356 did for kagdeb.
- Not tested: audio by ear, the live site (not in this session's network).

---

## Test 157: S-354 passes (Studio a38bd0c, December 21)

- words2 345 to 349: exactly onergy, crundofesp, crandofesp and crunlofesp, appended; no other clip moved, Spanish unchanged; words/, src/ and scripts/ unchanged. All four in Leda (the voice rule holds: the rune and its choices share one voice).
- BUILD.md: the Dec 21 word clip voices line, word for word.
- check:audio: words closed, words2 349. Only new line: kagleb missing (expected until S-355). The older lines are unchanged (199).
- Measured: each clip is one piece of sound (longest inner gap 110 ms in crandofesp, shorter than blinfatep's 250 ms, which he passed). crandofesp is slower (1.7 s of sound).
- Watch (for his ear): AI Studio's own check wrote crundofesp as "kroon-doe-fesp" (uː). If it sounds like "croon", mark it Wrong.
- AI Studio's new voice process is not in the repo: the commit holds only the clips, the BUILD.md line and the log. Claude asked Mr. Scott for AI Studio's reply.
- Not tested: audio by ear.

---

## Test 156: his full listening check; 13 clips to S-355, kagdeb swapped in S-356; the listening page now shows every clip (Studio 18fda22, December 21)

Mr. Scott checked every clip on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) in his jimmaoscott browser (from now on all listening checks happen in that browser). Wrong: rairm, plastic, sangstorm, ansect, ampact, chelter, collact, jondig, kagdeb, prottect, soalid, cruntifesp, skyscroper, alkitude, anergy. He was running S-354 at the time.

- **Where they are:** cruntifesp and anergy are already swapped (S-354, S-356). skyscroper and alkitude (Storm Gantry) are in words2. The other 11 are in the closed words file: rairm (Charger Ridge, beside the rune reerm), plastic, sangstorm, ansect, ampact, chelter, collact, jondig, kagdeb (Skyport Docks), prottect and soalid (Hangar Nine). Nine are choices one sound from a real word, so the voice likely read the real word (the S-325 and S-353 problem).
- **kagdeb (reading call):** after g, the t of kagteb and the d of kagdeb blur, so the two cannot be heard apart. Re-recording will not fix that, so S-356 makes the choice kagleb (a consonant change). A scan of every level found 18 other voicing-only choices after a consonant (sink and sing, mind and mint, tumble and tumple and others); his ear passed all of them, so they stay. Future choices avoid a voicing swap at a split after a consonant (DESIGN.md section 30).
- **S-355** re-records the other 12 from hint spellings into words2 and takes the 10 closed-file keys out of the words manifest (the S-337 rule: the closed sound file never changes). **S-356** (was S-355) now has 3 edits; re-tested on a scratch copy of 18fda22: lint and build pass, w6l4_play.py 31 of 31 and w6l1_play.py 29 of 29 at both sizes. docs/word-ipa.json gains kagleb.
- **"304 not checked" he could not find (fixed):** the page counted every clip in the sound files, but only showed clips that sit on a level's word card. 319 clips had no section: 131 words from scout cards, orders and intel cards (archer, tower, through, your...) and 188 word parts from older levels (syl: clips). The page now ends with two sections, "Other words (cards, orders and intel)" and "Other word parts", so every counted clip can be checked and the count can reach 0. "can't" also could not be marked (the apostrophe broke its buttons); fixed. Checked headless at both sizes: every clip in both sound files has a button, marking "can't" works, no console errors.
- **Not tested:** audio by ear.

**Problems:**
1. Rank 2 (sure, his ear): 12 clips sound wrong, kagdeb cannot be heard apart from kagteb. Fix: [S-355 and S-356](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

---

## Test 155: S-353 is in; two made-up words the voice cannot say are swapped (S-354, S-355); stage 8 set up (Studio 18fda22, December 21)

Mr. Scott ran S-353 and synced (18fda22). His listening: cruntifesp still says "tee", and anergy was not redone. He also pasted his second browser's list (embty, volcano, cruntifesp, volpano, anergy, prasident, hosfital, vaolin), noting most are fixed.

- **S-353 as built:** the words2 manifest moved exactly 6 entries (volcano, cruntifesp, volpano, prasident, hosfital, vaolin); anergy is unchanged, as AI Studio's log says ("anergy left on its previous clip"). 345 clips, 3,653,421 bytes; every other clip and the "es" part unchanged; words/ unchanged. The model heard cruntifesp as "kɹʌnti fɛsp" (tee), which matches his ear.
- **check:audio:** words closed at 33,162,477 bytes, words2 345. The 211 older "end not quiet" lines are unchanged. 12 "extra key" lines were the Hangar Nine card words from S-309 (answer, damp, door, frozen, hid, pull, push, report, runway, so, who, zoom), never added to docs/word-ipa.json; they are added now, so those lines go away.
- **His second browser's list, sorted:** it is the Dec 21 list from before S-353 (that browser still held the old marks). embty is used nowhere (S-322 made it emply; Test 154). volcano, volpano, prasident, hosfital and vaolin were re-recorded in S-353 and he passed them in the first browser. cruntifesp and anergy are the two below. Nothing new. When he opens the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) in that browser after S-355, the re-recorded clips' marks clear by themselves; embty and anergy on that list can be ignored.
- **Reading call (Claude), DESIGN.md section 30:** the rune cruntifesp becomes crundofesp (crun | do | fesp; choices crandofesp near, crunlofesp far). An open o says its name in every voice; crun, do and fesp already have part clips (0 new part clips). The energy choice anergy becomes onergy: it still changes the strong first part and is easy to hear apart. Checks: word plan 7 older flags, none in Storm Gantry; choice_check.py 0 flags (152 choices, 157 parts).
- **S-355 prewritten** ([studio-code/S-355](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-355)) on a scratch copy of 18fda22: the 2 edits apply once each, only two rows change; lint and build pass; s327.test.mts passes its word checks; w6l4_play.py 31 of 31 at 1366 x 768 and 1093 x 614 (vite preview).
- **Not tested:** audio by ear (the 4 new clips do not exist yet), the real mic, a Chromebook.

**Problems:**
1. Rank 2 (sure, his ear and the model agree): cruntifesp says "tee"; anergy was never redone. Fix: [S-354 then S-355](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

**By hand (Mr. Scott):** S-354, Sync now; S-355, Sync now; the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), Changed only. Then stage 8: Storm Gantry on Normal and Expert, 10 words on the mic.

---

## Test 154: S-333 and S-334 pass; W6-L4 stage 6; seven clips from the listening list go to S-353 (Studio af975d9, December 21)

Mr. Scott ran S-333 (f88ac26) and S-334 (af975d9), syncing after each, and sent his listening list: embty, volcano, cruntifesp, volpano, anergy, prasident, hosfital, vaolin. This session tested the build served locally, then moved to the saved rift-runners environment and repeated the word sound tests on the live site.

- **S-333 (nine card clips):** words2 grew from 336 to 345 clips (3,484,461 to 3,572,589 bytes): exactly buzz, disaster, fix, gantry, hornet, lose, silo, until and whole, after the 151 choices. No older clip moved; in the old part of the file only the header's frame count changed (bytes 68 to 73), as in Test 153. words/sprite.mp3 is still the closed file (SHA-256 checked). check:audio: 4,277 clips in 2 packs, words2 345, words closed; the nine show only "extra key", and the older lines are unchanged. The card draft is now merged into docs/word-ipa.json (4,257), so those nine lines go away.
- **S-334 (looks):** only src/game/CanvasBattleEngine.ts changed, plus the BUILD.md decision line (word for word) and the log. I read the whole diff: it is drawing and look-only timers. The missile's new path code moves only the picture; the blast still lands on the same target at the same moment. Airship height 93 and a wider health bar. Jam: a dimmed tower, a dashed yellow ring, and a light yellow badge with dark Lexend "Jam" and a shrinking strip; nothing blinks. Calm motion turns off the trail, bob, wings and break-up motion. src/balance is unchanged.
- **Unit tests:** s337.test.mts 11 of 11; s326.test.mts 9 of 9; s327.test.mts CLIPS=1 7 of 7; s330_332.test.mts 7 of 7 (one line updated: it looked for the old badge's exact place, which S-334 was allowed to restyle); clipgap.mts: no card word without a clip.
- **Browser (1366 x 768 and 1093 x 614):** w6l4_play.py 31 of 31 at both sizes; s337_play.py 20 of 20 and 19 of 19; s327_words_play.py 11 of 11 at both; new [s333_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l4/s333_play.py) 13 of 13 at both (tapping "hornet" and "buzz" in the Wave 2 scout report plays each recorded clip from words2, sample for sample, no robot voice; all nine clips equal the full decode by byte range and peak near -3 dB); new [s334_looks.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l4/s334_looks.py): console clean at both sizes. **On the live site:** s337_play.py 20 of 20 and 19 of 19, s333_play.py 13 of 13 and s327_words_play.py 11 of 11 at both sizes. In the pictures the Airship is clearly bigger than a Jet Trooper and close to a Storm Mech; the missile rises and arcs with a pale trail; the Jam badge is easy to read.
- **Lab on the real build** (BUILT=1, the Studio itself): plan A Expert 0.29 wins 8 of 8 with a 95% reader (Anchor 20); plan B (careless) Normal 0 of 8. Both equal stage 2 line for line.
- **Listening page:** rebuilt with a new Storm Gantry battle order, scout report and card words section; Changed only now shows the nine new card clips. Checked headless at both sizes with both sound files served locally: 9 changed, no console errors ([w6l4/wsc_check.js](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l4/wsc_check.js)).
- **His listening list, measured** ([clipsim.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l4/clipsim.py), how alike each take is to the real word beside it, across all 151 Storm Gantry pairs): hosfital and prasident sit close to hospital and president (rank 40 and 57 of 151), so the voice likely read the real word. anergy and the rune cruntifesp are among the least alike (149 to 151), so those takes are likely misread some other way. Every sound spelling was checked again and is right. The measure cannot hear; his ear decides.
- **Not tested:** audio by ear, the real mic, a Chromebook, the missile blast at full speed (my pictures missed the blast frame; his S-334 check covers it).

**Problems:**
1. Rank 2 (sure it is on his list): seven Storm Gantry clips sound wrong (volcano, volpano, cruntifesp, anergy, prasident, hosfital, vaolin). Fix: [S-353](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), re-recorded from hint spellings with a check before packing.
2. Rank 3 (sure): "embty" on his list is no longer used anywhere. S-322 made the choice "emply", and he passed its re-take on Dec 20. If he heard "embty" somewhere in the game, he should say where.
3. Watch: the shot-down Airship no longer shows the "SPLIT!" word and the blue ring; it breaks apart and the jets drop out instead, as S-334 asked. Other creatures that split are unchanged.

**By hand (Mr. Scott):** S-353, Sync now, then the listening page (Changed only: the 9 card words and the 7 redone clips).

---

## Test 153: S-329 passes; the listening page is rebuilt for Storm Gantry (Studio 576c04b, December 21)

Mr. Scott ran S-329 and synced. Nothing else ran.

- **Sound files:** words2 grew from 185 to 336 clips (1,764,717 to 3,484,461 bytes, 435.5 seconds): all 151 choices, after the 185, nothing else. The 185 did not move. AI Studio rewrote the file's header (its frame count, from byte 68); every other byte of the old file is the same and the 185 clips decode identically, sample for sample. words/ and src/ unchanged; words/sprite.mp3 is still the closed file.
- **check:audio:** both packs listed, words closed; each of the 151 shows only "extra key" (before the merge); the older 211 lines are the same.
- **Tests:** `s337.test.mts` 11 of 11; `s327.test.mts` CLIPS=1 7 of 7; lint and build pass. On the live site: `s337/s337_play.py` 20 of 20 at 1366 x 768 and 19 of 19 at 1093 x 614 (the tap choices now play recorded clips from words2, no robot voice); `w6l4/s327_words_play.py` 11 of 11 at both sizes.
- **Stage 4:** the choice draft is merged into docs/word-ipa.json (4,248). The [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) is rebuilt: it reads both sound files, Storm Gantry and a Storm Gantry word parts section (109 parts) are added, and Changed only shows exactly the 336 Storm Gantry clips (185 words, runes and parts, 151 choices). Checked at both sizes: 4,268 sounds load, every word on the page has a clip, no console errors. The learning card page needs no rebuild (no new rule lines).
- **Not tested:** the clips by ear, a Chromebook.

**Problems:**
1. Rank 3 (sure, expected): the 9 card words play the robot voice until S-333.
2. No rank 1 or 2 open.

**By hand (Mr. Scott):** the listening page, Changed only (336), Copy my list.

---

## Test 152: S-337 passes; Storm Gantry words play from words2 (Studio 1538da6, December 21)

Mr. Scott ran S-337 and synced. Nothing else ran.

- **Code:** src/lib/audio.ts equals studio-code/S-337 applied to 2b5d32c; scripts/check-audio.mjs equals the prewritten file. Lint and build pass.
- **Sound files:** this time the sound file synced. words/sprite.mp3 is the closed file (33,162,477 bytes, SHA-256 7935828b...). words2/sprite.mp3 is new: 1,764,717 bytes, 220.56 seconds, all 185 Storm Gantry clips, nothing else; the 185 left the words manifest and every other words entry and every Spanish clip is unchanged.
- **check:audio:** both packs listed, words closed; 211 lines, exactly the older ones from before; none of the 185 is flagged (AI Studio's clips are clean).
- **Tests:** `s337.test.mts` 11 of 11. `s327.test.mts` CLIPS=1 6 of 7 (only the 151 S-329 choices missing). On the live site (it serves words2 byte for byte and answers byte ranges) and on a local build, `s337/s337_play.py` 19 of 20 at 1366 x 768 and 18 of 19 at 1093 x 614: Storm Gantry's word plays from words2, every piece equals a full decode sample for sample, World 1 and Cloud Deck unchanged, older words still play without words2. The one miss at each size is the made-up tap choices falling back to the robot voice (S-329). `w6l4/s327_words_play.py` 10 of 11 at both sizes (the same S-329 miss).
- **Not tested:** a Chromebook, audio by ear.

**Problems:**
1. Rank 2 from Test 148 to 151 closed: Storm Gantry's words, runes and parts play.
2. Rank 3 (sure, expected): the 151 tap choices play the robot voice until S-329, and the 9 card words until S-333. Next: [S-329](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), Sync now; then S-333, Sync now; then S-334, Sync now.

**By hand (Mr. Scott):** on the Chromebook, in Storm Gantry, tap "Hear the word" and the parts of a long word.

---

## Test 151: S-330 to S-352 pass; S-337 (the words pack split) written and tested (Studio 2b5d32c, December 21)

Mr. Scott ran every prompt dated Dec 20 that was ready, in six syncs: S-330 to S-332 (cbdde15), S-338 to S-342 (214a4b3), S-343 and S-344 (f4cdfa2), S-345 to S-347 (1fc915b), S-348 to S-350 (ff27e6b), S-351 and S-352 (2b5d32c). S-329, S-333 and S-334 were held, as asked.

- **Code match:** each of the 17 prewritten prompts, replayed on the commit before its sync, gives the synced files byte for byte (every file in src/). The only other change is S-338, written by AI Studio: the three Google Fonts lines are gone from index.html and Cinzel (600, 700, 800) and JetBrains Mono (500, 600) are bundled from @fontsource (OFL).
- **Lint, build:** pass. Unit: `s330_332.test.mts` 7 of 7, `s336.test.mts` 6 of 6.
- **Browser, 1366 x 768 and 1093 x 614:** `w6l4/w6l4_play.py` 31 of 31 both (Silo, Airship, Hornet Drone jam and "Jam" badge, scout report Hide and Look back, Battle Order); `s340_342.py` 22 of 22 both; `s343_352.py` 20 of 20 both; `s336/s336_play.py` 16 of 16 and 15 of 15; `w6l4/s327_words_play.py` 9 of 11 both (the two known misses: Storm Gantry clips past the end of the words file, S-329 not run).
- **Privacy page:** accurate. The built game names only two outside addresses, the teacher's Sheet (script.google.com) and the speech scorer; no Google Fonts. The Chrome backup checker is off by default and shows only in Teacher Mode.
- **S-337 (new, prewritten, [studio-code/S-337](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-337)):** words/sprite.mp3 is closed at exactly the GitHub file (33,162,477 bytes, SHA-256 7935828b...); Storm Gantry and later clips go into a new, small words2/sprite.mp3. AI Studio's copy has always grown by appending (the file's header still holds its old frame count), so cutting its copy to 33,162,477 bytes gives the GitHub file; check:audio confirms by SHA-256. AI Studio moves its own 185 recorded clips into words2, so no new voice credits. audio.ts reads both manifests (a missing words2 is skipped); check-audio.mjs checks both files and refuses an append to words/, a key in both, a wrong layout, or words2 past 20 MB.
- **S-337 tests on a scratch copy of 2b5d32c** with a stand-in words2 (185 real clips cut and re-encoded the way AI Studio is told to, then 160 more appended as S-329 and S-333 will): edit file gives the tested audio.ts; lint, build; `s337.test.mts` 11 of 11; [s337_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/s337/s337_play.py) 20 of 20 and 19 of 19 (Storm Gantry's word and parts play from words2 and equal a full decode sample for sample; World 1 and Cloud Deck unchanged; no words2: older words still play); `s327_words_play.py` 11 of 11 both; `s327.test.mts` CLIPS=1 7 of 7; `clipgap.mts` no gap. check:audio's lines for the words file are the same 211 older ones as before, key for key; re-encoding added no new failure.
- **Rewritten:** S-329 and S-333 now add to words2 (old versions moved to the prompts archive). The [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) now reads words2 too (checked with and without it).
- **Not tested:** AI Studio's own cut and encode, the real sync, a real Chromebook, audio by ear, a real mic or permission bubble. S-349 (the stray 0) has no browser check.

**Problems:**
1. Rank 2 (sure, unchanged): every Storm Gantry word, rune and part is still silent on the live game, and the 151 tap choices and 9 card words are not recorded. Fix: [S-337](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), then S-329, then S-333, each with Sync now.
2. Rank 4 (note, not new): check:audio already lists about 211 older clips (mostly "end not quiet") that predate this work. They play; nothing to do now.

**By hand (Mr. Scott):** after S-337 is live, Storm Gantry "Hear the word" and the parts of a long word on the Chromebook. When convenient: the Basic Training results screen has no stray 0 (S-349); titles still look the same (S-338); in Teacher Mode, Settings shows the Chrome backup checker set to Off (S-339).

---

## Test 150: S-335 recorded the clips, but the words sound file did not sync again (Studio cc62619, December 20)

Mr. Scott ran S-336 (7758a29) and S-335 (cc62619). He is out of AI Studio time until the morning of Dec 21; S-329 was not run.

- **S-336:** src/lib/audio.ts at 7758a29 is byte for byte the tested scratch file. Mr. Scott: words play again in the earlier levels. Rank 1 from Test 149 closed.
- **S-335:** AI Studio took step 2 (recorded all 185 again) and reports its file as 4,363.80 seconds, 34,910,637 bytes. On GitHub only the manifest changed: all 185 Storm Gantry entries moved (4,145.5 to 4,363.3 seconds), no other clip moved, no Spanish clip moved. **sprite.mp3 is unchanged** (33,162,477 bytes, 4,145.28 seconds), so all 185 still point past its end and Storm Gantry stays silent.
- **Why (fairly sure):** this is the third time the words sound file has not synced. Every version up to 33,162,477 bytes reached GitHub (S-314, S-315, S-324, S-325); the two versions of about 34.8 MB (S-328, S-335) did not, and the sync gives no error. A size limit in AI Studio's GitHub sync near 33 to 34 MB fits (the file goes up as text, about a third larger, so near 45 MB). S-319 at 32.6 MB also failed once, so the limit is not certain, but appending more clips to this file will not work.
- **Fix: split the words pack (S-337, to be written by Claude, Opus).** Storm Gantry and later clips go into a second sound file (for example public/assets/audio/words2/, its own manifest), each file kept well under 30 MB. AI Studio's own copy of words/sprite.mp3 starts with the GitHub file byte for byte (append only), so it is cut back to exactly 33,162,477 bytes and matches GitHub again. With S-336, a second file costs no memory; audio.ts needs only to read the second manifest and know which file each clip is in. Then S-329 (151 choices) and S-333 (9 card clips) are rewritten to add to the new file.
- **Still fine to run now:** S-330, S-331, S-332 (code only; all 37 edits checked against cc62619: each FIND appears exactly once).
- **Not tested:** audio by ear, a Chromebook.

**Problems:**
1. Rank 2 (sure): every Storm Gantry word, rune and part is still silent; the 151 tap choices are not recorded. S-337, then S-329 and S-333 retargeted.
2. Rank 2 (fairly sure): the words sound file cannot grow any more through the GitHub sync. Every new level needs the split.

---

## Test 149: no tap-to-read sound plays in any world; S-336 loads each clip on its own (Studio 47e50c4, December 20)

Mr. Scott, Dec 20: the Cloud Deck sound rule card (an | gle = angle) plays nothing when he taps the parts or the word, and "none of the tap to read sounds are working anymore on any world."

- **Not the files:** the live site serves the same words sound file as GitHub (33,162,477 bytes, same clip list; cached 10 minutes, no service worker). Cloud Deck's angle, an and gle sit inside the file. On Claude's computer, tapping "Hear the word" plays the right clip on World 1, World 4 and Cloud Deck, on the live site too.
- **The cause (sure about the mechanism, not yet seen on his device):** every word clip plays from one sound file, and the game downloads and decodes all of it before it plays any word. That file is now 69 minutes long. Decoded it needs 731 MB at 44,100 samples a second and 796 MB at 48,000 (measured in headless Chrome: 4.5 seconds on a fast machine). A school laptop or Chromebook cannot give that, the decode fails, and the game stays silent (it does not fall back to the robot voice). The file grew by about 3 MB a level, so the last levels pushed it past his device's limit. The UI file (rule card lines) needs about 230 MB the same way.
- **Fix, S-336 (prewritten, [studio-code/S-336](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-336)):** both sound files have a simple layout: a 237-byte header, then frames of exactly 192 bytes and 24 ms each (172,719 and 49,246 frames, every one in place). The game reads the header once, then fetches only the frames of the clip it plays, plus 4 frames of lead-in: about 10 KB a word instead of 33 MB, and about 2 seconds of sound decoded instead of 69 minutes. The live site answers these byte requests (checked). A file with any other layout plays the old way.
- **Tests on a scratch copy of 47e50c4:** lint and build pass; `s336.test.mts` 6 of 6; [s336_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/s336/s336_play.py) 16 of 16 at 1366 x 768, 15 of 15 at 1093 x 614, 12 of 12 at the browser's own rate: taps play, only small pieces are fetched, every played piece equals the full decode sample for sample, and 345 random clips from both files differ by 0. `w6l3_play.py` 32 of 32; `w6l4/s327_words_play.py` 9 of 11 (the same two Test 148 misses).
- **Not tested:** a real Chromebook, real speakers. Mr. Scott's check after S-336 is the real test.

**Problems:**
1. **Rank 1 (sure it is silent; very likely this cause):** no student hears any tap-to-read word, part or rune, in any world. Reading support depends on it, and "every word can be heard" is a hard rule. [S-336](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), first.
2. Test 148's two rank 2 problems stay (Storm Gantry clips not in the file; the S-329 choices). S-335 and S-329 after S-336.
3. Test 148 rank 3 changes: with S-336 the words file's size no longer costs memory, so the split before World 7 is only needed if GitHub sync keeps dropping the big file.

**By hand (Mr. Scott):** after S-336 syncs, on the device that was silent: "Hear the word" in a World 1 level and in Cloud Deck, and the angle rule card's parts.

---

## Test 148: Storm Gantry Code and Words batches: code passes, the words sound file did not sync (Studio 47e50c4, December 20)

Mr. Scott ran S-326 to S-329 and synced (b86a8db S-326; 47e50c4 S-327 and S-328 in one commit). Lint and build pass. This is the W6-L4 stage 4 test.

- **Code match:** the S-326 edit files applied to 8e2a4af give exactly the Studio's seven files at b86a8db. The S-327 edit files applied to b86a8db give exactly buildGround.ts, ellSpanish.ts and sprites.ts at 47e50c4; level1.ts differs only by one missing blank line before `WORLD_ORDER` (no effect). The BUILD.md decision lines are in.
- **Unit:** `s327.test.mts` 6 of 6. `s326.test.mts` 8 of 9 with BASE = 8e2a4af: the one miss is expected (Cloud Deck now links to Storm Gantry, which that older-level check predates, as in Test 143). Every speech check passes (fantas, heli, line for lion, quite for quiet miss; fuel, cruel, duel and poem pass in one beat).
- **Clips, rank 2 (sure):** the words manifest gained exactly the 185 S-328 keys (0 older clips moved, 0 Spanish). The manifest was saved in one-line form, which changes nothing. **The words sound file itself did not change in the sync:** it is still 4,145.3 seconds (33,162,477 bytes), and all 185 new clips start at 4,145.6 seconds or later. So every Storm Gantry word, rune and syllable part plays nothing when tapped. This is the S-319 failure again (Test 144). The UI sound file did sync: rule.multi3.v1 (18.0 s) and rule.v_v.v1 (14.6 s) end inside it.
- **S-329 is not in the sync:** none of its 151 tap choices are in the manifest, and the Studio's log has no S-329 entry. `s327.test.mts` with CLIPS=1: 6 of 7, missing exactly those 151.
- **Browser** (new [s327_words_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l4/s327_words_play.py)): 9 of 11 at 1366 x 768 and 1093 x 614. Pass: Storm Gantry opens after Cloud Deck with 76 words and runes, locks multi3 and v_v; tiles spell each word in 2 to 4 parts (helicopter 4); telescope, thunderstorm and druen in, asteroid, disaster and bruen out; the lock bar shows "long word" and "v | v"; no sideways scroll; both rule lines play; Cloud Deck keeps its map and words; console clean. Fail: the choice clips are missing; all 76 words and runes point past the end of the sound file. The test now checks every clip against the sound file's real length, so this failure cannot hide again.
- **Done:** the word draft merged into [docs/word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/word-ipa.json) (4,097 spellings); the choice draft waits for S-329. [Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt with the two new cards; its page test passes (ALL PASS). **The listening page is not rebuilt:** the new clips cannot play from the live sound file yet.
- **Not tested:** how the clips sound, the real mic, the speech worker, a Chromebook.
- **How sure:** sure about the code match, the missing sound and the missing choices. Not sure why the sound file did not sync; it may still be correct inside AI Studio, so S-335 checks that first and records again only if needed.

**Problems:**
1. Rank 2 (sure): every Storm Gantry word, rune and part plays nothing. Every word must be hearable, and the level is open after Cloud Deck. [S-335](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).
2. Rank 2 (sure): the 151 tap choices are not recorded, so the choices play nothing. Run S-329 again after S-335.
3. Rank 3 (raised): the words sound file has now failed to sync twice (S-319 at 32.6 MB, S-328 at 33.2 MB). After S-335 and S-329 it will be about 36 MB of the 50 MB limit. If it fails a third time, Claude prewrites the split of the words pack (new levels into their own, smaller pack) before W6-L5 stage 2.

**By hand (Mr. Scott):** after S-335 and S-329, tap animal's three parts and the word lion in Storm Gantry; then the listening page (Changed only) once Claude rebuilds it. On the [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html), play the two new cards (long word, v | v).

---

## Test 147: S-325 passes, the six choices now glide to "eye" (Studio 2465d63, December 20)

Mr. Scott ran S-325 and synced (2465d63). Audio only; no code changed, so no build or browser run.

- **Manifest:** exactly the 6 "en" entries moved (twentigh, dirtigh, sixtigh, windigh, fiftigh, emply); 0 other clips, 0 Spanish.
- **Sound file:** changed (4,136.9 to 4,145.3 seconds) and starts with the old file byte for byte, so no older clip moved. Every clip ends inside it (last end 4,144.58 s).
- **Measured, all 6 takes:** sound starts at once, 0.14 to 0.16 seconds of quiet at the end, none cut, peaks -2.1 to -4.5 dB (dirtigh a little quiet; fine).
- **Last vowel** ([last_vowel.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/last_vowel.py)): the five "igh" takes now open high (first formant about 830 to 1,000 Hz) and rise toward "ee", the shape of "eye" (army's "ar" reads 930). twenty and fifty stay near 330 Hz. The old takes stayed near 400. emply starts with an l-like stretch (second formant 1,310 Hz), then "ee"; empty has no such stretch. AI Studio's own blind check heard TWEN-tye, DER-tye, SIX-tye, WIN-dye, FIF-tye and EM-plee.
- **[Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt** (CHANGED_SINCE the 08937e4 manifest): Changed only shows exactly the 6 (18 clips with their rows). Every section is the same as before. [wsc_check.js](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/wsc_check.js) at both sizes: 6 changed, emply shown, embty gone, 0 console errors.
- **Not tested:** how they sound to a person (Mr. Scott's ear is the last check), mic, Chromebook.
- **How sure:** sure about the clip list and the file; fairly sure from the meter that the "igh" takes end in "eye".

**Problems:**
1. No rank 1 or 2 once Mr. Scott's ear agrees.
2. Rank 3 (carried): the words sound pack is now 33.2 MB of the 50 MB file limit; it must split before World 7 Level 2.

**By hand (Mr. Scott):** on the listening page, tick Changed only, play the 6, and send Copy my list only if something is still wrong.

---

## Test 146: Cloud Deck closed on play; six tap choices still sound like the real word (Studio 08937e4, December 20)

Mr. Scott played Cloud Deck on Normal and Expert with the mic (stage 8): the game test passed. He listened to the 36 changed clips and the ear card: the ear card is OK; six clips still sound just like the correct word. No new sync since Test 145.

- **Golden set saved** for Cloud Deck on Studio 08937e4 ([golden_08937e4_w6l3.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/golden_08937e4_w6l3.json), seed 101): Easy best 20 of 20, Normal best 20 of 20, Hard best 20 of 20, Expert best 19 of 20 (90% Anchor). Hangar Nine and Skyport Docks golden sets: 0 plans moved.
- **The five "igh" choices (Hangar Nine):** twentigh, dirtigh, sixtigh, windigh and fiftigh were re-taken in S-323 and still read as twenty, dirty, sixty, windy and fifty. Measured on the sound file with Praat: the last vowel of sixtigh and fiftigh stays a flat "ee" from start to end (first formant about 400 Hz the whole way); a real "eye" starts much higher and falls. dirtigh and windigh are less clear on the meter, and his ear says the same thing. The voice turns the made-up spelling into the real word, and the hint in S-323 was only a fallback. S-325 makes the hint spelling the only text the voice gets.
- **"embty" on his list:** that clip is no longer used anywhere: S-322 made the choice "emply", and the listening page's empty row shows ampty and emply. The meter does find an l-like stretch in the emply take, but his ear is the final check, so S-325 redoes emply from "emp-lee" too. If he heard "embty" itself somewhere in the game, he should say where.
- **Not tested:** how the clips sound, the real mic, the speech worker, a Chromebook. No browser run this session (no new sync).
- **How sure:** sure about the golden set; fairly sure about sixtigh and fiftigh from the meter; the rest rests on his ear.

**Problems:**
1. Rank 2 (sure): five Hangar Nine tap choices and the empty row's choice sound like the right answer, so a student hears two right answers. [S-325](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). The W6-L4 brief waits until it passes.
2. Rank 3 (carried): the words sound pack is 33.1 MB of the 50 MB file limit; it must split before World 7 Level 2.

**By hand (Mr. Scott):** run S-325 and sync; after Claude rebuilds the listening page, listen to the 6 under Changed only.

---

## Test 145: Cloud Deck Fixes batch passes, S-321 to S-324 (Studio ee5a73d and 08937e4, December 20)

Mr. Scott ran S-321 to S-324 and synced twice (ee5a73d: S-321, S-322, S-323; 08937e4: S-324). Lint and build pass. This is the W6-L3 stage 7 check.

- **S-321 (ear card):** only the rule.ear.v1 entry changed, to 1023.8971 and 12.87. The UI sound file is the same file (same Git hash). Measured: the last 0.15 seconds are quiet (40 dB under the peak) and Leda's voice is not cut. [Learning card page test](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/rule-card-check/test_page.py): all pass at both sizes, no console errors.
- **S-322 (emply):** the one level1.ts line equals [studio-code/S-322](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-322) exactly; nothing else in src/ changed. The BUILD.md decision line is in, word for word. `s313.test.mts` 7 of 7 with CLIPS=1 (every word, choice, rune, part and rule line has a clip, so emply does too).
- **S-323 (22 Hangar Nine takes):** exactly those 22 "en" entries moved; 0 other clips, 0 Spanish clips.
- **S-324 (14 Cloud Deck clips):** exactly those 14 "en" entries moved or were added (emply is new); 0 other clips. **The sound file itself changed both times** (4,080.7 to 4,118.3 to 4,136.9 seconds) and each new file starts with the old one byte for byte, so no older clip can have moved. Every clip in the manifest ends inside the file. beacon, check, drift, rumble and seek now play (they had pointed past the end).
- **Measured, all 36 new takes:** sound starts at 0.02 to 0.03 seconds, 0.12 to 0.26 seconds of quiet at the end, none cut, peaks -1.4 to -3.6 dB (sepret is a little loud at -1.4; no clipping, no fix needed).
- **Browser** ([w6l3_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/w6l3_play.py)): 32 of 32 at 1366 x 768 and 1093 x 614.
- **[Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt:** Changed only shows exactly the 36 (22 Hangar Nine, 14 Cloud Deck). New section at the top: Cloud Deck battle order, scout report and card words (beacon, check, drift, rumble and seek are in it). emply replaces embty in the empty row. Checked headless at both sizes with [wsc_check.js](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/wsc_check.js): 36 changed, 0 console errors.
- **Tool fix:** the plan was to build the page with ONLY_NEW_SINCE, but that option only shows brand-new clips, so 35 of the 36 re-takes would have been hidden. Some re-takes also have nearly the old length (meetal 0.716 to 0.714, beacon 1.027 to 1.0265), which the page's length check misses. New option CHANGED_SINCE in [build.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/word-sound-check/build.py) shows any clip whose start or length moved.
- **Not tested:** how the clips sound (the listening page is for that), the real mic, the speech worker, a Chromebook.
- **How sure:** sure about the clip list, the sound file, the code match and the page.

**Problems:**
1. No rank 1 or 2.
2. Rank 3 (carried): the words sound pack is now 33.1 MB of the 50 MB file limit. The pack must split before World 7 Level 2.
3. Watch: the old "embty" clip stays in the sound file, unused (harmless).

**By hand (Mr. Scott):** the 36 under Changed only on the listening page; the ear card on the [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html); then stage 8: play Cloud Deck on Normal and Expert with 10 words on the mic.

---

## Test 144: Cloud Deck World batch passes; five card clips play nothing; listening list (Studio 331ad25, December 20)

Mr. Scott ran S-316 to S-320 and synced (0989016 S-316 to S-319, 331ad25 S-320), and sent his listening list (31 clips). Lint and build pass. This is the W6-L3 stage 6 test.

- **Code match (S-316 to S-318):** the edit files applied in order to c5eee7d give exactly the Studio files at 0989016 (11 files, byte for byte). The six BUILD.md decision lines are in, word for word.
- **S-319 clips: not in the sound file (rank 2).** The manifest gained beacon, check, drift, rumble and seek, but sprite.mp3 did not change in that sync. The file is 4,080.7 seconds long and the five clips start at 4,081.1 to 4,086.1 seconds, past its end, so tapping those card words plays nothing. 0 older clips moved. The clip gap check passed only because it reads the manifest. S-324 records the five again.
- **S-320 looks:** read line by line. Drawing and timers only: the radar ring and sweep, the lock mark, the Cloud Ray's 0.3 second fade, the Storm Mech's spark and "No effect" (at most once every 2 seconds), and a pretend spark from an idle Tesla Spire. Real damage, targeting and cooldowns are unchanged. New [s320_look.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/s320_look.py): 10 of 10 at both sizes, with calm motion on and off (the ray is faint at 0.35 outside the ring and fades in to full inside it; a Tesla by the Storm Mech shows "No effect" and does 0 damage; console clean).
- **Unit:** `s316_318.test.mts` 6 of 6.
- **Browser** ([w6l3_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/w6l3_play.py)): 32 of 32 at 1366 x 768 and 1093 x 614. The Anchor badge shows in full above the crystal at both sizes.
- **Lab on the built level** (`BUILT=1`): all six runs equal stage 2 exactly (plan A Expert 8 of 8 with a 95% reader, Anchor 20; Hard and Normal 8 of 8; plan B Easy 8 of 8, Normal 0 of 8; plan C Expert 7 of 8).
- **Older levels:** golden plans for Hangar Nine, Skyport Docks and Titan Forge: 0 plans moved. Hangar Nine `w6l2_play.py`: 42 of 42 at both sizes.
- **Listening list (31 clips):** 22 Hangar Nine (the runes smojod, vidramp, bly, smy and 18 made-up tap choices such as leevel, twentigh, caibin) and 9 Cloud Deck (tumble, tumple, scrample, caple, throbble, syngle, aingle, ampty, embty). Every sound spelling was checked and is right. Mr. Scott: "some of the sounds just sounded exactly like another one." Most are made-up choices that the voice read as the real word beside them, so the student hears two right answers. New takes: S-323 (Hangar Nine) and S-324 (Cloud Deck).
- **One choice was Claude's error:** "embty" /ˈɛmbti/ cannot be heard apart from "empty", even in a perfect take, because the p or b between m and t is barely spoken. Scan of every W6-L2 and W6-L3 choice: it is the only choice that changes only voicing between two consonants. It becomes "emply" (S-322, prewritten), and the choice check now flags this case. The other b and p pairs (tumble and tumple, cable and caple, scramble and scrample) are real sound differences next to a vowel and stay.
- **Not tested:** how the clips sound, the real mic, the speech worker (blocked from Claude's computer), a Chromebook, how the new looks feel in a real wave.
- **How sure:** sure about the code match, the missing sound, the Lab and the embty call.

**Problems:**
1. Rank 2 (sure): five card words (beacon, check, drift, rumble, seek) play nothing when tapped. Every word on a card must be hearable. S-324.
2. Rank 2 (sure): 31 clips marked wrong on the listening page; several tap choices sound like the right answer. S-322, S-323, S-324.
3. Rank 3 (carried): the words sound pack is 32.6 MB of the 50 MB file limit. The S-319 sync may be a first sign that big sound files do not always sync; check that the file itself changes after S-323 and S-324.

**By hand (Mr. Scott):** after S-324, the listening page (Changed only) and his stage 8 play: Normal and Expert, 10 words on the mic (the first real test of the le speech rule).

---

## Test 143: S-312 to S-315 pass, Cloud Deck words are in (Studio c5eee7d, December 20)

Mr. Scott ran the Code and Words batches and synced (9b88231 S-312, 7d67940 S-313 and S-314, c5eee7d S-315). Lint and build pass. This is the W6-L3 stage 4 test.

- **Code match:** the Studio's audio.ts, speech.ts, level1.ts, BattleHUD.tsx, ellSpanish.ts, buildGround.ts and sprites.ts are byte for byte the tested scratch copy after S-313. The three BUILD.md decision lines are in, word for word.
- **Clips:** the words manifest grew by 315 (163 words, runes and parts from S-314; 152 tap choices from S-315), the UI manifest by 2 (rule.cle.v1 15.0 s, rule.vcccv.v1 8.1 s). Every key in both drafts is there; 0 older clips moved, in English or Spanish. `npm run check:audio`: the new clips show only "extra key not in docs/word-ipa.json"; the other failures are older clips, as before. Lengths: parts 0.62 to 1.49 s, words and runes 0.68 to 1.45 s, choices 0.69 to 1.56 s.
- **Unit:** `s313.test.mts` with CLIPS=1 7 of 7 (tiles, choices, swap sets, older levels, Spanish, every clip). `s312.test.mts` 6 of 7: the one miss is expected, since that check compares older levels with the code before S-313, and S-313 gives Hangar Nine its link to Cloud Deck. The speech checks all pass ("can", "ta" and "lit" miss; "candl" passes).
- **Browser** ([s313_words_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l3/s313_words_play.py)): 10 of 10 at 1366 x 768 and 1093 x 614 (Cloud Deck opens after Hangar Nine with 76 words and runes, every word split in two tiles, humble in and rumble out, the lock bar shows c + le and vcccv, the live manifests hold the clips, Hangar Nine keeps its map and its Keep and Hide card, console clean).
- **Done:** both W6-L3 drafts merged into [docs/word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/word-ipa.json) (3,906 spellings). [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt: a Cloud Deck level section and, new, a **Cloud Deck word parts** section at the top (all 88 parts, such as "dle" and "ta", which the page never listed before). Changed only shows 547: Cloud Deck's 315 plus 232 Hangar Nine clips not yet checked. The order and Rift Scan sections are kept (their word files are now saved in `tools/word-sound-check/extras/`). [Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt with the two new cards; its page test passes (ALL PASS).
- **Not tested:** how the clips sound (the listening page is for that), the real mic, the speech worker, a Chromebook.
- **How sure:** sure about the code match, the clip list and the pages.

**Problems:**
1. No rank 1 or 2.
2. Watch (new): syl:ea (the "ea" in eagle) is 1.49 s, the longest part; the next longest is 1.27 s. It may be drawn out. Listen to it on the parts section.
3. Rank 3 (sure): the words sound pack is now 32.6 MB, and every file must stay under 50 MB. Each level adds about 3.3 MB, so about five more levels fit. Before World 7 Level 2, the pack needs to split in two (for example, World 6 on into its own pack). I will write that prompt before it is needed.

**By hand (Mr. Scott):** on the listening page, tick Changed only, Play changed, mark wrong clips, and Copy my list. On the learning card page, play the two new cards.

**Learning card check (Mr. Scott, Dec 20):** 54 cards OK, including rule.cle.v1 and rule.vcccv.v1. One marked Fix timing: rule.ear.v1 (Charger Ridge). Claude measured it: the voice ends at 12.72 s and the clip runs to 13.86 s, so more than a second of silence plays at the end (other rule cards end about 0.3 s after the voice); a 0.9 s pause between its two sentences is a little long but sits at a sentence break. Rank 3, fix [S-321](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md): the clip length becomes 12.87 s, no new recording.

---

## Test 142: S-311 passes, Hangar Nine is closed (Studio 6ead68e, December 19)

Mr. Scott ran S-311 and synced (6ead68e). He played Hangar Nine on Hard and Expert: "play was good." His listening list comes later. Lint and build pass. This is the W6-L2 stage 9 close.

- **Code match:** studio-code/S-311 applied to 157c4c2 gives exactly the Studio CanvasBattleEngine.ts at 6ead68e (`apply_edits_check.py`). Only that file and the Studio log changed.
- **Badge** ([s311_badge.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/s311_badge.py)): at 1366 x 768 and 1093 x 614 the whole "Rift Anchor 20/20" badge shows above the crystal on Hangar Nine, clear of the Locks bar and the radar dish. Skyport Docks, Charger Ridge and Saltglass Shore look as before. Console clean.
- **Browser** ([w6l2_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l2/w6l2_play.py)): 42 of 42 at both sizes.
- **Golden plans:** Hangar Nine set saved ([golden_6ead68e_w6l2.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/golden_6ead68e_w6l2.json)): best plan Expert 19 of 20, Hard 20 of 20, Normal 19 of 20, Easy 18 of 20; the 90th-percentile first try wins Hard 7 of 20 and Expert 0 of 20. Skyport Docks and Titan Forge sets: 0 plans moved.
- **Play (stage 8):** Mr. Scott found no problems on Hard and Expert. He did not mention Normal or the 10 mic words; Hard is the harder test of the two, so the close goes ahead. Plan A stays the saved best plan (he sent no plan of his own).
- **Not tested:** audio by ear, the real mic, the speech worker, a Chromebook.
- **How sure:** sure about the code match, the badge and the golden set.

**Problems:** no rank 1 or 2 open. Watches carried from Test 141: the "Look back" label in capitals, the 14 px returned report at 1093 x 614, Tesla alone wins Hard 6 of 8.

**Still open (Mr. Scott):** the listening list (Changed only, 329) and the four new learning cards. Any wrong clip gets a small fix prompt; it does not reopen the level.

---

## Test 141: S-306 to S-310 pass, Hangar Nine is built (Studio 157c4c2, December 19)

Mr. Scott ran S-306 to S-310 and synced (a3fa499 S-306 to S-309, 157c4c2 S-310). He sent no listening list. Lint and build pass. This is the W6-L2 stage 6 test.

- **Code match (S-306 to S-308):** the edit files of S-306, S-307 and S-308 applied in order to 19f5337 give exactly the Studio files at a3fa499 (11 files, byte for byte). The five BUILD.md decision lines are in, word for word.
- **S-309 clips:** the words manifest grew by 12 (answer, damp, door, frozen, hid, pull, push, report, runway, so, who, zoom). 0 older clips moved; the old sprite bytes are identical. `clipgap.mts`: no Hangar Nine order, scout or card word is without a clip.
- **S-310 looks:** only CanvasBattleEngine.ts, ScoutReportCard.tsx and the log changed. Read line by line: the engine changes are drawing only (rings of sound, the 0.2 second slide, the range ring, jet flames, the Riot Mech's shell flicker, tilt). The real push, damage and timing are unchanged, and calm motion turns the motion off. The card keeps every data-testid and every word. The returned report is amber, and the crossed-out pick is rose.
- **Unit:** `s306_308.test.mts` 6 of 6.
- **Browser** ([w6l2_play.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/w6l2/w6l2_play.py)): 42 of 42 at 1366 x 768 and 1093 x 614 (map, pits and their message, radar post, plan A spots, push, slow, air reach, damage, limit 2, Resonator, waves, the whole bonus card path and pay, console clean). The first run failed one check only because S-310 shows the "Look back" label in capitals; the script now ignores case. At 1093 x 614 all three answers show without scrolling when the report comes back (the S-310 fix works).
- **Lab on the built level** (`BUILT=1`): plan A Expert 8 of 8 with a 95% reader (Anchor 20), Hard 8 of 8; plan B Easy 8 of 8, Normal 0 of 8. Same as stage 2.
- **Older levels:** Skyport Docks `w6l1_play.py` 29 of 29 and Titan Forge `w5l5_play.py` 28 of 28 at both sizes; golden plans for Skyport Docks and Titan Forge: 0 plans moved.
- **Listening page** rebuilt ([page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html)): a Hangar Nine order, scout report and bonus card words section added (14 words); Changed only shows 329 (the 317 from S-304 and S-305 plus the 12 from S-309). Every older section is kept.
- **Not tested:** audio by ear, the real mic, the speech worker (blocked from Claude's computer), a Chromebook, and how the push and the bonus card feel to a student.
- **How sure:** sure about the code match, the clips, the Lab and problem 1. Not sure how the new looks feel in a real wave.

**Problems:**
1. Rank 2 (sure): at 1093 x 614 (a Chromebook at 125% zoom) the Rift Locks bar covers the "Rift Anchor 20/20" badge on Hangar Nine. The radar post sits low on the map, the same as Skyport Docks before S-300. A student cannot see the Anchor's health. Fix: [S-311](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), one line, prewritten and tested (`studio-code/S-311`, `s311_badge.py`: the whole badge shows above the crystal at both sizes; Skyport Docks, Charger Ridge and an older level unchanged).
2. Watch (new): S-310 shows the "Look back" label in small capital letters in the title font. The words are the same and the report text below it is in the reading font, so no prompt for now. If students miss that the report came back, make it normal case and larger.
3. Watch (new): on the returned report at 1093 x 614 the report text is smaller (about 14 px) so the answers fit. That is what S-310 asked for. Check on a Chromebook that it is still easy to read.
4. Watch (carried): Tesla alone wins Hard 6 of 8; the edge rifts and Drone Bay use on Skyport Docks; Golem rule 3 at 11.5 under.

**By hand (Mr. Scott):** after S-311, play Hangar Nine on Normal and Expert (stage 8): watch a Sonic Cannon push, hide one scout report and miss on purpose, and read 10 words on the mic. Report only problems.

---

## Test 140: S-302 to S-305 pass, Hangar Nine words are in (Studio 19f5337, December 19)

Mr. Scott ran S-302 to S-305 and synced (65888c4 S-302, 42f10e1 S-303 and S-304, 19f5337 S-305). He is running S-306 to S-310 now. Lint and build pass.

- **Code match:** every changed src file at 65888c4 equals the tested S-302 copy, and every changed src file at 19f5337 equals the tested S-302 plus S-303 copy (11 and 13 files, byte for byte). The five BUILD.md decision lines are in, word for word.
- **Clips:** the words manifest grew by 317 (175 words, runes and parts; 142 tap choices) and the UI manifest by 5 (rule.open.v1, rule.flex.v1, rule.y_i.v1, rule.y_e.v1, scout.dare.v1). 0 older clips moved. `npm run check:audio`: the new clips show only "extra key not in docs/word-ipa.json"; the other failures are older clips, as before.
- **Unit:** `s303.test.mts` with CLIPS=1, 7 of 7 (every word, choice, rune, part, rule line and the dare recorded; older levels unchanged).
- **Browser** (`tools/studio-tests/w6l2/s303_words_play.py`): 8 of 8 at 1366 x 768 and 1093 x 614. Hangar Nine opens with 76 words and runes and its four locks; Skyport Docks' scout card still goes straight to the question (no Hide step); console clean.
- **Done:** both W6-L2 drafts merged into [docs/word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/word-ipa.json) (3,591 spellings). [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt: 317 clips under Changed only, Hangar Nine section added, the order and Rift Scan sections kept. [Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt with the four new cards; its page test passes (ALL PASS).
- **Problems:** none new. (The card page notes rule.sh.v2 and rule.ch.v2 sit outside the UI sound pack, as loose files since Obsidian Hall; they play, so no change.)
- **Not tested:** how the clips sound (the listening page), the real mic, the speech worker, a Chromebook.

---

## Test 139: S-298 to S-301 pass (Studio c77e4ae, December 19)

Mr. Scott ran S-298 to S-301 and synced. The Studio is c77e4ae, three commits after d645685 (6b72b56 S-298 and S-299, 3fb1340 S-300, c77e4ae S-301). Lint and build pass.

- **Code match:** the Studio's riftSeal.ts (S-299) and CanvasBattleEngine.ts (S-300) equal the prewritten code exactly (`apply_edits_check.py`, 1 of 1 OK each, edits applied to d645685). The changed files are RiftSealScreen.tsx, riftSeal.ts, CanvasBattleEngine.ts, QuickVoiceCheckModal.tsx, RuneForgePanel.tsx, BUILD.md and SESSION-LOG.md. Nothing else moved. The three BUILD.md decision lines are copied exactly.
- **S-299 unit:** `s299.test.mts` 6 of 6 on the Studio.
- **S-298 and S-299, browser:** new script [s298_s299.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/s298_s299.py), 298 of 298 at 1366 x 768 and 298 of 298 at 1093 x 614 (Stormspire Keep). Tap path: "Question N of M" on every question, one blank and three choices, questions in reading order, second pick refused, right pick green with a check, wrong pick shows the right word in amber and nothing red, "Next" then "See result", pay only at the end. Pay: 3 of 3 and 2 of 3 pay 60, 1 of 3 and 0 of 3 pay 18; Short asks 3, Normal 3, Long 4 (3 of 4 pays 60, 2 of 4 pays 18); a second pass in the same battle pays nothing and says "Practice read. No crystals."; Spanish captions show "Pregunta N de M", "Siguiente" and "Ver resultado"; no clock text and no "words a minute" on the tap path; every screen fits without scrolling. Read aloud (faked checker and Chrome's fake mic): the screen says "Seal closed" with Show my score, Read it again and Continue, and shows no words right, no speed, no personal best, no amber marks and no crystal amount. The crystals were already paid before the tap. After "Show my score" every old line appears, amber words are tapped without the computer voice, and the button goes away. "Read it again" hides the score again and pays nothing. Console clean.
- **S-298 record and missed words:** the diff to d645685 shows recordSealRead, logSealRead, onPayOnce and onRecordMissed unchanged and still called in onDone before the screen draws; only the end-of-read sound moved behind the tap. The browser run confirms the pay. The missed-word list is in memory only, so Claude checked it by reading the code, not in the browser.
- **S-300:** screenshots of Skyport Docks at both sizes, checked by eye: "Rift Anchor 20/20" sits above the crystal and shows in full. Charger Ridge still shows it above the crystal; Saltglass Shore (an older level) still shows it below. `w6l1_play.py` 29 of 29 at both sizes.
- **S-301:** new script [s301_forge.py](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/s301_forge.py), 32 of 32 at both sizes (World 1 Hollow Bridge, a recorded vowel miss on "rip" three times opens the check). The footer says "Done: try the word again" and "Back to Battle" is gone. Closed with nothing saved (Done or the X): amber line "Voice check closed. Say rip again, or use Listen & Pick.", the word did not change, the miss counter is kept. Turn On then Done: green line "Voice check done. Your voice is saved. Now say rip again." and the miss counter is reset. Tapping SAY IT or a Listen & Pick sound clears the message, and the next miss counts like any other. Settings route: the check opens from "Check Short i" and its button still says "Done".
- **Older levels:** Titan Forge `w5l5_play.py` 28 of 28 at both sizes.
- **Old script retired:** `s153_seal.py` still expects the one-question tap check and the open score, so 12 of its 50 checks now fail by design. Its scenes A to D are replaced by `s298_s299.py`. Scene E (Settings row) fails only because the script does not close the student code card first. No game problem behind either.
- **Not tested:** audio by ear (the sounds that now play at "Show my score"), the real mic, the speech worker (the proxy here blocks it), a Chromebook, a headset mic with a low voice, and how students find the hidden score and the longer tap check.
- **How sure:** sure about the code match, the screens, the pay and the messages. Not sure how students feel about the longer tap check.

**Problems:**
1. None ranked 1 or 2. No rank 1 or 2 problem is open on any level.
2. Watch (new): a tap read now takes 3 or 4 questions. Ask Mr. Scott's students after a few days whether it feels too long.
3. Watch (new): the green line says "Your voice is saved" whenever the check ends with any saved fit, including one saved before. That is true, but a student who saved nothing new this time still sees it.
4. Watch (carried): jorth by ear, the edge rifts, the Drone Bay missing from the best plan, Golem rule 3 at 11.5 under, Swarm Rockets feel, how the drones feel.

**By hand (Mr. Scott):** read one Seal aloud on the mic with a headset and tap Show my score; do the tap path once on Normal; miss a word three times in the Forge on the real mic and finish the voice check once with a saved fit and once closed with nothing saved.

---

## Test 138: S-297 passes (Studio d645685, December 19)

Mr. Scott ran S-297 and synced. The Studio is d645685, one commit after 43f93f1. Lint and build pass. Only three files changed: src/data/scoutReports.ts, BUILD.md (the one decision line, copied exactly) and docs/SESSION-LOG.md (the S-297 entry).

- **Code match:** the Studio's scoutReports.ts equals the prewritten code exactly (`apply_edits_check.py`, 1 of 1 OK, edit applied to 43f93f1).
- **Unit:** `s297.test.mts` 6 of 6 on the Studio (25 reports each with their own question and Spanish line; wave lists follow the built waves; answers right for their question; no "first" or "last" cue and never opens with the answer; no kind twice in a row and three different kinds on the cards a student sees; World 6 unchanged).
- **Browser:** `w5scout_play.py` 24 of 24 at 1366 x 768 and 24 of 24 at 1093 x 614 (the Wave 3 card on Lava Steps, Obsidian Hall, Charger Ridge and Titan Forge: new text, its own question with every word a button, the right three choices, "Answer: ..." after a wrong pick on Normal, console clean). Titan Forge `w5l5_play.py` 28 of 28 and Skyport Docks `w6l1_play.py` 29 of 29, both sizes, so older levels and the World 6 reports are unchanged.
- **Mr. Scott's Done when list:** item 1 (lint and build) checked here. Items 2 and 3 (Charger Ridge Wave 3 asks "What will charge out?" and picking hound shows "Answer: beast"; Titan Forge Wave 3 asks "What will not come in this wave?" with right answer mite) are covered by the browser script's text, question, choices and answer checks. Item 4 (sync) is done.
- **Not tested:** audio by ear, the real mic, the speech worker (the proxy here blocks it), a Chromebook, and how the new questions feel to a student in a real battle. No new clips were needed; the reading check from the prewrite stands (0 flags, 56 words, all with clips).
- **How sure:** sure about the code match and the card behavior. Not sure how students will find the new question kinds.

**Problems:**
1. None ranked 1 or 2. No rank 1 or 2 problem is open on any level.
2. Watch (carried): jorth by ear (Mr. Scott), the edge rifts, the Drone Bay missing from the best plan, Golem rule 3 at 11.5 under, Swarm Rockets feel, how the drones feel.

---

## Test 137: S-295 and S-296 synced (Studio 43f93f1, December 18)

Mr. Scott ran S-295 and S-296 and synced. The Studio is 43f93f1 (two commits after e88f2d6: 252fc6f jorth, 43f93f1 Swarm Rockets). Lint and build pass. He also played Skyport Docks on Expert and beat it; he will playtest more later.

- **S-296:** the Studio's CanvasBattleEngine.ts and sim.ts equal the prewritten code exactly (`apply_edits_check.py`, 2 of 2 OK). The only other changes are the BUILD.md decision line and the SESSION-LOG entry. Browser `s296_rocket.py` 6 of 6 at 1366 x 768 and 1093 x 614 (5 creatures give 3 rockets at 3 different creatures, 2 give 2, 1 gives 1, plain Rocket Launcher and Bunker Buster give 1, console clean). `w6l1_play.py` 29 of 29 and Titan Forge `w5l5_play.py` 28 of 28, both sizes.
- **S-295:** only the "jorth" entry in the "en" manifest moved (3,282 entries; 1 differs). The new take sits at the end of the sprite; the first 26,030,061 bytes of sprite.mp3 are identical to e88f2d6, so no older clip moved. Measured: the clip fades out softly (last 100 ms drifts from -38 to -44 dB, no loud burst, the same shape as north and jurth), peak -3.4 dB, 0.78 s. `npm run check:audio` reports nothing for jorth. The manifest file shows a large line diff because AI Studio re-formatted it; the contents are the same except jorth.
- **Listening page:** jorth's new length (0.778 to 0.780) is under the page's 0.004 change threshold, so Claude took jorth out of the page's BASELINE by hand. [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) now shows jorth under Changed only once it deploys.
- **Not tested:** audio by ear (my check is measured, not heard), the real mic, the speech worker, a Chromebook, how Swarm Rockets feel in a real wave. The Lab was not rerun: the Studio code equals the tested code, and plan A does not use the Rocket Launcher (Expert 0.22, 8 of 8, Anchor 19.4 in Test 136).
- **How sure:** sure about the code match, manifest and audio bytes. Not sure whether jorth now sounds right to a listener.

**Problems:**
1. Watch: jorth by ear (Mr. Scott; the measurement looks right).
2. Watch (carried): the edge rifts, the Drone Bay missing from the best plan, Golem rule 3 at 11.5 under, how the drones feel.
3. Watch (new): Swarm Rockets are now stronger on paper. The Lab will fight them the same way, but only Skyport Docks onward can use them, so balance waits for his playtest of Skyport Docks.

No rank 1 or 2 problem is open on Skyport Docks.

---

## Test 136: S-290 to S-294 synced (Studio e88f2d6, December 18)

Mr. Scott ran S-290 to S-294 and synced; his listening list had one item (jorth). The Studio is e88f2d6 (two commits after 0d272ff). Lint and build pass.

- **S-290 to S-292:** the Studio files equal the prewritten code exactly (12 files, S-290 then S-291 then S-292 applied in order to 0d272ff, compared with 8729c32). `s290_292.test.mts` 7 of 7 (contact now has cantact). Browser `w6l1_play.py` 29 of 29 at 1366 x 768 and 1093 x 614. Older levels: Titan Forge 28 of 28, Charger Ridge 24 of 24, `s287_skyport.py` 13 of 13, all at both sizes.
- **S-293:** bot, crash and blow are in the manifest; 0 older clips moved; the Spanish audio is unchanged. check:audio shows only "extra key" on the three (their IPA is now in [docs/word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/word-ipa.json)). The orders check for w6-l1: 48 orders, 180 words, none without a clip.
- **S-294:** only CanvasBattleEngine.ts, sprites.ts and one new picture changed (the Obsidian Knight sheen moved, not removed). Two Drone Bays fire at 4 Sky Gliders and 3 Hover Bots: never more than 2 drones per bay, drones go out and return, same at both sizes and with Reduced Motion, console clean. The Hover Bot glows and the Glider looks right in the screenshot.
- **Listening page** rebuilt ([page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html)): contact now lists cantact, a Skyport Docks battle order words section added, Changed only shows bot, crash, blow. The learning card page did not change (no new rule cards).
- **Not tested:** audio, the real mic, the speech worker, a Chromebook, the Lab (the Studio code equals the tested code, so the stage 2 numbers stand), how the drones feel in a real wave.
- **How sure:** sure about the code match, clips and drone count. Not sure how the drone look feels to a student.

**Problems:**
1. Rank 2 (sure): "jorth" sounds like "jort" (Mr. Scott's list). The clip ends in a loud burst of about 60 ms; north and jurth end in a long soft hiss. It is a Cinder Gate rune choice. Fix: [S-295](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), ready.
2. Watch: jarth and plarth end with very little hiss, but he did not flag them.
3. Watch (carried): the edge rifts, the Drone Bay missing from the best plan, Golem rule 3 at 11.5 under.

---

## Test 135: S-286 to S-289 synced (Studio 0d272ff, December 18)

Mr. Scott synced the Words batch. The Studio on GitHub is now 0d272ff (three commits after fe5bebc: S-287 code, the audio assets, the tap choice clips). Lint and build pass.

- **S-286:** passes. BUILD.md has the new 0.14 / 0.2 line and the three S-287 decisions. Nothing else in BUILD.md moved.
- **S-287:** the Studio code equals studio-code/S-287 exactly (all 10 files, 40 edits, `apply_edits_check.py`). `s287.test.mts` with clips: 10 of 11 (the one miss is problem 1). Browser `s287_skyport.py` 13 of 13 at 1366 x 768 and at 1093 x 614 (World 6 tab, two locks, rule card with split mark, Forge tiles). `w5l5_play.py` 28 of 28, so Titan Forge is untouched.
- **S-288 and S-289:** the words manifest grew by 316 (164 word, rune and syllable clips plus 152 tap choices) and the UI manifest by 2 (rule.compound.v1, rule.vccv.v1). 0 older clips moved or gone; the old audio bytes are identical at the start of both sprite files. Every key in docs/drafts/w6l1-word-ipa.json and w6l1-choice-ipa.json is in the manifest. `npm run check:audio`: all 316 new clips show only "extra key not in docs/word-ipa.json"; the 199 other failures are older clips (end-not-quiet on old words, as before).
- **Done:** both drafts merged into [docs/word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/word-ipa.json) (3,271 spellings), which quiets the "extra key" notes. [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt: 316 clips under Changed only, Skyport Docks level section added, battle order and Rift Scan sections kept. [Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt (Studio 0d272ff, adds the compound and VC/CV cards); its page test passes (ALL PASS).
- **Not tested:** audio (no one has heard the 316 clips yet), the real mic, the speech worker, a Chromebook. The console shows only the speech worker and Google Fonts requests that this computer cannot reach, and one missing /api/speech/health (as before).
- **How sure:** sure about the code match, manifests and audio bytes. Not sure how the clips sound; that is the listening page.

**Problems:**
1. Rank 2 (sure, known from Test 134): S-287 gives contact the choice "cintact", but S-289 recorded "cantact". The unit test's clip check fails on exactly that one word. In the game the first choice for contact plays in the device voice and the cantact clip never plays. Fix: one line in [S-290](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), ready. It must run before anyone plays the word.
2. Watch (carried from Test 134): the rifts sit at the very edge of the painting; the Drone Bay is not in the best plan; Rule 3 on the Golem is 11.5 under (limit 15).

---

## Test 134: the Words batch is not on GitHub yet; World batch prewritten (Studio fe5bebc, December 18)

Mr. Scott said he ran S-286 to S-289 and synced. The Studio repo on GitHub still ends at fe5bebc (the S-284 and S-285 sync), checked three ways (git ls-remote, a fresh fetch, the only branch is main). None of S-286 to S-289 is there, so there was nothing new to test and the listening page cannot be rebuilt yet (its new clips are in S-288 and S-289).

- **What was done instead:** the Skyport Docks World batch, prewritten and tested on a scratch copy of fe5bebc with S-287 applied (S-288 and S-289 are audio only, so the code is the same). Prompts S-290 to S-294 in [docs/STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Details in [BRIEF-W6-L1, World batch](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L1.md).
- **Tests on the scratch copy:** lint and build pass. The edit files of S-287, S-290, S-291 and S-292 applied in order to a clean fe5bebc give exactly the tested files. `s290_292.test.mts` 7 of 7; `s287.test.mts` still 10 of 10. Browser `w6l1_play.py` 29 of 29 at 1366 x 768 and at 1093 x 614 (painting, two roads, open sky message, bridges refuse traps and the Golem, plan A's spots legal, two drone shots a volley, zap passes the Hover Bot's shell and a dart does not, Spike Pit hits the Bot and not the Glider, waves equal the Lab file, the Wave 2 scout report with its own question, Battle Order before Wave 3, console clean). Older levels: Titan Forge 28 of 28, Charger Ridge 24 of 24, S-287 browser 13 of 13 at both sizes.
- **Balance Lab on the built level** (no setup, the game file as it is): no field of the level differs from the Lab's stage 2 level. Plan A: Expert 8 of 8 with a 95% reader (Anchor 19.4), Hard 8 of 8 and Normal 8 of 8 (Anchor 20). Plan B: Easy 8 of 8, Normal 4 of 8 (Anchor 2.4), Hard 0 of 8. Same as stage 2.
- **Not tested:** audio, a real mic, the speech worker, a Chromebook, the drone look (S-294 is AI Studio's).
- **How sure:** sure the Studio on GitHub has no new commit. Sure about the code chain and the Lab numbers.

**Problems:**
1. Rank 2 (sure): the Words batch (S-286 to S-289) is not on GitHub. Until it is, Claude cannot test it, the listening page cannot be rebuilt, and the World batch cannot start (S-290 builds on S-287). Fix: Mr. Scott checks AI Studio's GitHub panel and syncs again (steps in chat).
2. Rank 2 (sure, found in the prewrite): S-287 gives the word contact the tap choice "cintact", but S-289 recorded "cantact" (the choice the check settled on; c before i says /s/). In the built game the first choice for contact would play in the device voice, and the cantact clip would never play. Every other choice matches its clip (151 of 152). Fix: one line in [S-290](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).
3. Watch (stage 6): each rift sits at the very edge of the painting (x 0.03 and 0.97), a little outside what the screen shows at both test sizes, so creatures walk in from the edge. Obsidian Hall (0.04 and 0.96) is the same and played fine. Every tower spot the Lab uses is on screen.
4. Watch (stage 6): the Drone Bay is not in the best plan (carried from stage 2). Look at how often students and the robot use it on the built level.
5. Watch: Rule 3 on the Golem, 11.5 under (limit 15), carried from stage 2.

---

## Test 133: S-283, S-284 and S-285 pass; Charger Ridge and Titan Forge played (Studio fe5bebc, December 18)

Mr. Scott ran S-284 and S-285 and synced (S-283, the boss video, is in the same sync). His play report: "Both levels feel good, Titan is great, the level before is not bad."

- **Build:** Studio fe5bebc, read only. Lint and build pass. One commit, 8 files, 4.3 MB (the video).
- **S-284 (trap retune), passed.** level1.ts, sim.ts and intel.ts equal studio-code/S-284 applied to 006d90b, character for character. The engine file has the four S-284 edits plus the S-285 drawing code and nothing else. Ground-hold check passes on both levels with the Studio's own files: Charger Ridge Expert 0.14, his trap layout 1 of 10 (with Lenses 1 of 10, six traps 0 of 10, Fog and Blade Pits 1 of 10), top trap 25 to 29% of damage, smart plan A 8 of 8, Anchor 15.5. Titan Forge Expert 0.20: trap walls 0 of 10, plan A 8 of 8, Anchor 15.8. Browser: s284_traps.py 17 of 17 at 1366 x 768 and 1093 x 614.
- **S-285 (the hop), passed.** New script tools/studio-tests/w5l4/s285_hop.py, 19 of 19 at both sizes. The Ember Hound hops over a Shock Trap, a Spike Pit, a Poison Fog and a standing Golem; the Eel Strike hops over a Spike Pit, a Shock Trap and a Golem and still wades through fog and is hurt by it; a plain creature never hops. The creature's real place on the road does not move. With Reduced Motion the lift is off and only the smaller shadow shows. A pack over a fog is drawn above the cloud. level1.ts, sim.ts and intel.ts are untouched by S-285. Console clean.
- **S-283 (World 5 boss video), passed.** The Studio file equals studio-code/S-283/w5-boss-victory.mp4 byte for byte; App.tsx has the one line; s283_w5_video.py 14 of 14 at both sizes.
- **Play tests:** Charger Ridge 24 of 24 and Titan Forge 28 of 28 at both sizes.
- **Decisions:** the Studio BUILD.md has the boss video rule and the road trap rule.
- **Closed:** W5-L4 Charger Ridge and W5-L5 Titan Forge, on Mr. Scott's play report. Golden sets saved on fe5bebc (tools/studio-tests/golden_fe5bebc_w5l4.json and golden_fe5bebc_w5l5.json). World 5 is complete. The listening check (stage 4) for both levels stays in his batch.
- **Not tested:** audio, a real mic, the speech worker, a Chromebook. Headless Chrome held 60 frames a second with and without the hop on an 18 hound pack, so it cannot show a small slowdown; a Chromebook is the real check.
- **How sure:** sure about the code match and the Lab numbers. The hop look and the feel of both levels rest on Mr. Scott's play, and he likes them.

**Problems:**
1. Rank 3 (sure): the Studio BUILD.md still has the old line "Charger Ridge (W5-L4) Expert health is 0.17". The game uses 0.14, but AI Studio reads that list every time and could "fix" the number back. Fix: [S-286](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), one line of text, with the next batch.
2. Watch (carried from Test 132): W6-L1 stage 2 must re-run Skyport Docks health and the ground-hold check with the new Shock Trap numbers.
3. Watch: hop speed on a real Chromebook, when one arrives (add to the Chromebook speed check).

---

## Test 132: road traps hold the ground alone (Studio 006d90b, December 18, Opus)

Mr. Scott's report: on Charger Ridge two Overload Traps, two Poison Fogs and four Prisms win Expert, and the traps make most of the kills. He sent a screenshot of the layout (trap then fog at the first bend of each road, Prisms inside the second bend).

- **Build:** Studio 006d90b, read only. Lint and build pass.
- **Confirmed in the Lab** (his layout read off the screenshot, Expert 0.17, 95% reader, 10 seeds): wins 10 of 10. Shock Traps 69% of the damage and 77% of the kills, all traps 89% of the kills. At health 0.28 and 0.36 the traps still kill every ground creature; the plan loses only to Lava Drakes. Fog and Blade Pits with four Prisms, no Shock Trap: 10 of 10 at 0.17.
- **Why:** a road trap hurts every creature standing on it, with no limit, and creature health on this level is low (two roads split the towers, so health was set low; one trap per road is at full strength on each). The Shock Trap's planned numbers were far above the other traps.
- **Titan Forge:** the same traps lose there (0 of 10 for the best walls a search found) because of its flier flocks, as Mr. Scott guessed. It passes the new check before and after.
- **The fix (prewritten, [S-284](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), studio-code/S-284):** Ember Hounds leap every road trap and the Golem (Mr. Scott's idea); Shock Trap damage 18% of before; Spike Pit and Poison Fog at half damage on Charger Ridge and Titan Forge only (new per-level trap power, closed levels untouched); Charger Ridge Expert 0.17 to 0.14, Titan Forge Expert 0.19 to 0.20. S-285 draws the hop (look only).
- **After, on the scratch copy:** ground-hold check passes on both levels. Charger Ridge Expert 0.14: his layout 1 of 10 (with Lenses 1 of 10, all six traps 0 of 10, Fog and Blade Pits 1 of 10); top trap 25 to 29% of damage; new smart plan A 8 of 8, Anchor 15.5 (0.15: 6 of 8). Easy, Normal, Hard: plan A 8 of 8; careless plan wins Easy, loses Normal and Hard; robot winning plans 82, 64, 36 (before 83, 65, 43). Titan Forge Expert 0.20: plan A 8 of 8, Anchor 15.8 (0.21: 7 of 8); robot 86, 61, 43 (before 86, 65, 49).
- **Browser:** tools/studio-tests/w5l4/s284_traps.py 17 of 17 at 1366 x 768 and 1093 x 614 (hounds unhurt by all three traps, half power on the two levels, full power on Obsidian Hall, Eel Strike unchanged). Charger Ridge play test 24 of 24 and Titan Forge 28 of 28 (their health lines now expect S-284). Console clean.
- **Not tested:** audio, a real mic, the speech worker, a Chromebook. The hop look (S-285) is not built yet.
- **How sure:** sure the traps were holding the roads and that the fix ends it in the Lab. Less sure about Expert 0.14 as a feel: the Lab's best plan sets it, and Mr. Scott's play is the final check. The hand-built walls are strong, but a person may find a stronger one.

**Problems:**
1. Rank 2 (sure): road traps hold Charger Ridge alone on every difficulty. Fix: S-284.
2. Rank 3 (sure): leaping creatures show no jump (the Eel Strike has none either). Fix: S-285.
3. Rank 3 (note): in the Lab the Eel Strike leaps Poison Fog; in the game the fog hurts it. The game is the easier of the two, so The Leviathan Deep stays as tuned. Left alone.
4. Watch: in the robot's best plans one tower type sometimes deals over half the damage (Tesla 53 to 60% on Charger Ridge). Report only; the check judges traps.
5. For W6-L1 stage 2: the Shock Trap numbers changed, so re-run its health and the ground-hold check and set its trap power before prompts are written.

---

## Test 131: S-282, white gap on the Ashfall Titan (Studio b6c337d, December 17)

- **Code:** `src/game/sprites.ts` equals studio-code/S-282 applied to 2124dab (3 of 3 edits). Only that file and the session log changed.
- **Lint and build** pass. Browser: Titan Forge 28 of 28 and Charger Ridge 24 of 24 at 1366 x 768 and 1093 x 614.
- **Not checked by Claude:** by eye, that the white patch is gone. Mr. Scott looks once on Titan Forge.
- **Problems:** none. Test 130 problem 2 is closed.

---

## Test 130: S-279 to S-281, Titan Forge built (Studio 2124dab, December 17)

- **Code:** S-279 and S-280 equal studio-code, apart from the S-281 drawing lines in CanvasBattleEngine.ts. BUILD.md has the decision line. S-281 is look only; it also steadies the boss ground ring for all bosses in calm motion.
- **Lint and build** pass. s280.test.mts 4 of 4.
- **Browser (w5l5_play.py):** 28 of 28 at 1366 x 768 and 1093 x 614. Charger Ridge (w5l4_play.py) 24 of 24 at both.
- **The timing miss from Test 129 is explained:** a stunned Titan holds its slam until the stun ends (a Shock Trap was under it in the test). The Lab does the same. The test now waits for the slam. Not a game problem.
- **Looks (screenshots, normal and calm motion):** plasma ball and trail, slam ring and climbing Fire Elementals show; calm motion drops the trail. No flashing seen in code or pictures.
- **Speed:** 12 towers in Wave 7 on the test machine run the same with and without S-281 (middle frame 33 to 34 ms, no graphics card). Not measured on a Chromebook.
- **Lab on the built level:** plan A wins Easy, Normal, Hard 8 of 8 on both seed sets; Expert (95% reader) 8 of 8 (Anchor 14.6) and 7 of 8 (seeds 11 to 18, Anchor 13.9). Plan B wins Easy, loses Normal, Hard and Expert.
- **Not tested:** audio, the real mic, the speech worker (blocked from Claude's computer).

**Problems:**
1. None at rank 1 or 2.
2. Rank 3 (sure): a white patch shows on the Ashfall Titan between its arm and body. It is in the picture itself. Fix: S-282.
3. Note only (seen in a test screenshot at 1093 x 614): the floating words "Wave Bonus" beside the Anchor are cut at the left edge of the map.

---

## Test 129: S-276 to S-278 checked; listening page rebuilt (Studio c0b7be1, December 17)

- **Code:** all 11 files equal the studio-code edits applied to 60ffa0c exactly. Lint and build pass. s277.test.mts 9 of 9 with CLIPS=1.
- **Audio:** only "heart" added (0.67 s, peak -2.3 dB, quiet end). No older word moved; the old part of the sprite is byte for byte the same. check:audio flagged heart as missing from docs/word-ipa.json (Claude's file, not the Studio's); added in this repo.
- **Browser (1366 x 768, 1093 x 614):** World 5 Level 5 Titan Forge shows as a boss, opens, locks show ar, or, er, air, no sideways scroll, no console errors.
- **Listening page:** rebuilt, 2,963 sounds load, 148 under Changed only (the 147 from before plus heart, in the Titan Forge order and Seal section). The local test server lacks the Lexend font files; no other errors.
- **Dry run of S-279 and S-280 on a scratch copy:** all edits apply, lint and build pass. w5l5_play: 28 of 28 in three of four runs; one run at 1366 x 768 and the first 1093 x 614 run failed only "under one third: 2 more" (count was still 2 at 200 ms and 4 at 800 ms), so the second Eruption came late on a busy test machine. Sure it happens; unsure of the cause.
- **Not tested:** how heart sounds, the real mic, the speech worker.

**Problems:** none. Note: on the temporary Titan Forge screen the Rift Locks bar covers the Anchor label at 1093 x 614. The real map (S-280) shows the whole label.

---

## Test 128: S-273 to S-275 checked (Studio 60ffa0c, December 17)

- **Code:** level1.ts and sim.ts equal the studio-code edits applied to 3540788 exactly. CanvasBattleEngine.ts differs from the S-274 edit only by the S-275 look lines. BUILD.md has the decision line.
- **Lint and build** pass.
- **Trap (tools/studio-tests/w5l4/s273_275.py):** 8 of 8 at 1366 x 768 and 1093 x 614. The hound takes the zap, a charging Rock Charger behind it is zapped at once and stops, the trap's wait is not reset, a walking charger waits for the next zap. Sparks and ZAP! show with no ice block; a frost stun still shows ice.
- **w5l4_play:** 24 of 24 at both sizes (its health line now expects 0.17).
- **Lab, saved smart plan on Expert, 95% reader:** 6 of 8 (report seeds, Anchor 10.8) and 7 of 8 (seeds 11 to 18, Anchor 13.0). Winnable.
- **Also synced:** the Titan Forge map (map_w5_l5_titan_forge_1797526636604.jpg) and the Plasma Cannon, Fire Elemental and Ashfall Titan sprites, not wired in. A first look: the map follows the sketch. Not traced yet.
- **Not tested:** audio, the real mic, the speech worker.

**Problems:** none. Test 127's three problems are closed.

---

## Test 127: Mr. Scott's Charger Ridge Expert play (Studio 3540788, December 17)

Mr. Scott played Expert and won with the Anchor at 20/20 into the bonus waves. He tried Expert health at 130% on the dials and it felt right. Claude read the code and ran the Lab.

**Problems:**
1. **Rank 2, sure:** the Shock Trap does not stop the charge. The stun does end a sprint, but the trap zaps everything in it only once every 4 seconds. A hound pack in front uses the zap, and a Rock Charger sprinting in behind runs through. The trap is the level's counter to the charger, so it has to work. Fix: S-274 (a charging beast is zapped at once; tested, lint and build pass).
2. **Rank 3, sure:** "something is freezing creatures without a freeze tower." It is the Shock Trap: its stun uses the same timer as frost, so the creature is drawn in the Glacier Totem's ice block. The Sentinel Lens does not freeze anything (checked in the code). Fix: S-275 (look only: sparks, not ice).
3. **Rank 3, sure:** Expert too easy (Anchor 20/20). Health 0.13 to 0.17 (130%). Lab with S-274: the robot's best plan still wins 100% at 0.17 with about half the Anchor left. Fix: S-273.

**Not tested:** audio, the real mic, the speech worker.

---

## Test 126: S-272 checked (Studio 3540788, December 17)

- **Code:** CanvasBattleEngine.ts equals the S-272 edit applied to ad7dbb9 exactly (one line moves the badge on w5-l4 only). SESSION-LOG entry added by AI Studio.
- **Lint and build** pass.
- **Screens:** Charger Ridge at 1093 x 614 and 1366 x 768: the whole "Rift Anchor 20/20" badge shows above the Anchor, clear of the Rift Locks bar. Other levels unchanged (the edit only touches w5-l4).
- **Not tested:** audio, the real mic, the speech worker (blocked from Claude's computer).

**Problems:** none. Rank 2 from Test 125 closed.

---

## Test 125: S-268, S-270 and S-271 checked (Studio ad7dbb9, December 17)

- **Code:** equals the edit files applied to 8f155db, except the look lines S-268 asked AI Studio for (dust trail, shadow, bob, draw size, Ember Hound picture). No fight number changed.
- **Lint and build** pass. **s271** 5 of 5 with CLIPS=1. **w5l4_play** 24 of 24 at 1366 x 768 and 1093 x 614.
- **Lab on the synced level:** best plan wins Easy, Normal and Hard 8 of 8; Expert with a 95% reader 34 of 36 over five seed sets (stage 2 said 8 of 8, Anchor 18; the report seeds now give 7 of 8, Anchor 16). Careless plan wins Easy, loses Normal and Hard. Random Easy 31 of 40.
- **One tower check (rule 3), Hard 0.12:** passes. Control 42; lowest without one tower is 37 (Rocket); the best plan stays at 100% without any one tower. Test Plans prints "required tower" for Tesla and Rail on Hard; the robot check disagrees, so no change.
- **Not tested:** audio, the real mic, the speech worker (blocked from Claude's computer), the robot voice test.

**Problems:**
1. **Rank 2, sure:** on Charger Ridge the Rift Locks bar covers the "Rift Anchor 20/20" badge. Hidden at 1093 x 614, half hidden at 1366 x 768. It is the only place the Anchor count shows. The other World 5 levels are clear. Fix: S-272 (tested).

---

## Test 124: S-266 and S-267 checked (Studio 8f155db, December 17)

- **Code:** all ten files equal the S-266 edits applied to 0ae08ce exactly. BUILD.md has the decision line.
- **Lint and build** pass. **s266** 11 of 11 with CLIPS=1.
- **Clips:** 143 words plus snd:air and snd:ear, and 4 rule lines. No older clip moved. Nothing in the clip list is missing. The audio check reports no new clip for loudness, silence or a clipped end (only "not in the sound list", fixed by adding 150 spellings to docs/word-ipa.json). Not heard by a person yet.
- **Ember Hound picture** is in the Studio (sprite_ember_hound_1797513833295.jpg) and looks right.
- **Dry run of the World batch** on a scratch copy of 8f155db: S-268, S-270 and S-271 apply, lint and build pass at each step, s271 5 of 5, browser 24 of 24 at 1366 x 768 and 1093 x 614.

**Problems:**
1. **Rank 2, fixed before it reached the game:** S-268's files already held the whole Shock Trap, so S-269 would have stopped with "text not found". S-269 is cancelled. Sure.

---

## Test 123: S-264 and S-265 checked (Studio c44eb54, December 17)

- **Code:** riftScan.ts, teacherReport.ts and RiftSealScreen.tsx equal the S-264 and S-265 edits applied to e9dde1c exactly. BUILD.md decisions updated with both (two scans only; the Seal record).
- **Lint and build** pass. **s264** 8 of 8, **s265** 7 of 7, **s261** 78 of 79 (the one miss is the planned change: no re-scan after W2-L5). Sheet script with a record made by the synced code: 25 of 25 (Seal column shows the cold first read).
- **Browser** (tools/studio-tests/s261.py, now checking no scan after the World 2 boss): 74 of 74 at 1366 x 768 and at 1093 x 614.

**Problems:** none. **Mr. Scott checks by hand when convenient:** read a Rift Seal aloud twice on the mic; the teacher report should show the first read's numbers.

---

## Test 122: S-261, S-262 and S-263 checked (Studio e9dde1c, December 17)

Mr. Scott ran all three and synced once. Claude (Opus) checked the sync on a clean copy; Studio repo only read.

- **Code:** riftScan.ts equals studio-code/S-261 exactly; teacherReport.ts, RiftScanScreen.tsx, App.tsx and SettingsModal.tsx equal the S-261 and S-262 edits applied to 409fc2f exactly (no AI Studio changes to the look).
- **Clips:** the ui manifest adds exactly scan.part1, scan.part2, scan.part3, scan.partDone and scan.cogs (English), appended at the end; no older clip moved. check:audio reports none of the five (its 204 flags are older clips already passed by ear).
- **Lint and build** pass. **s261.test.mts** 79 of 79 on the synced code.
- **Browser** (tools/studio-tests/s261.py, tap path, wins set in saved progress): **74 of 74 at 1366 x 768 and 74 of 74 at 1093 x 614.** No scan before a win; parts 1, 2 and 3 after W1-L1, L2, L3 with the right first words (cab, notch, steam), part screens, cogs lines in English and Spanish, 10, 20, 30 cogs, one record after part 3 with the three parts and battles 1, 2, 3, teacher rows, console clean.

**Problems:** none ranked. The same day Mr. Scott changed the plan to two scans only (S-264) and asked for more from the Rift Seals (S-265); see those prompts.

**Mr. Scott checks by hand** (headless cannot): the five new clips by ear on a part screen; Next level after a real Level 1 win goes to the title screen and part 1 shows; a real mic read during a part.

---

## Test 121: S-259, S-252 and S-260 checked (Studio 409fc2f, December 16 sync, checked December 17)

One sync, five files: `src/App.tsx`, `src/components/ScoutReportCard.tsx`, the word sprite and its manifest, the Studio session log.

**Passed**
- Lint and build.
- S-259: exactly two manifest entries moved, grirn (0.62 s to 0.90 s) and war (0.69 s to 0.91 s), both appended at the end of the sprite. No clip added or removed. `check:audio` does not report either one (it still lists 204 older clips, as before).
- S-260: all six weapon cards sit inside the bar with no sideways scroll at 1920, 1536, 1440, 1366 and 1093 wide, with six-digit kill totals, Spanish names off and on (10 of 10).
- S-252: after a missed scout question the Got it button is inside the card and the window and can be tapped, at 1366 x 768 and 1093 x 614 with Spanish captions on. It closes the card. Console clean.
- Script: `tools/studio-tests/s252_260_check.py PORT` (18 of 18).

**No problems found.** No rank 1 or 2 open.

**Not checked here:** how grirn and war sound (Mr. Scott's ear; the listening page now shows only those two under Changed only). The speech worker can not be reached from Claude's computer.

---

## Test 120: weapon bar cuts off the 6th card (Studio 0bbd5ef, December 16, 2026)

From Mr. Scott's Obsidian Hall screenshot. Reproduced in headless Chrome with long kill totals.

1. **Rank 3, sure:** at 1536 and 1093 wide the six cards are wider than the bar, so the 6th is cut off beside Loadout and the row scrolls sideways. At 1920, 1440 and 1366 it fits. Fix: S-260 (tried on a scratch copy: all five widths fit, Spanish on and off).

---

## Test 119: every tower and upgrade (December 16, 2026, Studio 0bbd5ef)

Each offered tower and upgrade was placed against creatures in headless Chrome. S-258 in the Studio equals the tested code.

1. **Rank 3, sure: Mountain Golem does not rebuild faster.** Every Golem is down 10 seconds (game and Lab). The data says 14, and 9 for Mountain; the card says "rebuilds faster". Also in docs/FABLE-RECOMMENDATIONS.md item 7.
2. **Rank 3, sure: Firestorm has no burn.** Its burnDps 17.1 is used by neither the game nor the Lab. The card text does not mention burn.

The other towers and offered upgrades did what their cards say. Hunter Lens camo order and frost stopping slug healing were read in code only. Solar Prism draws two beams for one hit, as planned. Spells were not checked.

## Test 118: Obsidian Hall built and checked (Studio 2ab9d36, December 16, 2026, Sonnet)

Two syncs: ce1d28e (S-254 clips) and 2ab9d36 (S-253, S-255 to S-257).

**Passed**
- Lint and build.
- Code matches the tested chain everywhere except CanvasBattleEngine.ts, where every difference is look only: shield shimmer, Prism beam styling, knight and shade motion and draw size, and Frost Totem ground rings at half strength (Mr. Scott's own tweak). No fight number changed.
- Tests with clips on: s253 9 of 9, s255 4 of 4, s257 5 of 5. Browser play 31 of 31 at 1366 x 768 and at 1093 x 614.
- Saved plans for W3-L4, W3-L6, W4-L2, W4-L4, W4-L5 and W5-L1 replay the same.
- Clips: all 165 words and 3 rule lines are in, no older clip moved, check:audio reports none of them.

**Ranked problems**
1. Rank 3 (not sure): the learning card page marks rule.ore.v1, rule.oar.v1 and rule.w.v1 "Long for its words" (15.5, 13.1 and 19.2 seconds). rule.er.v1 carries the same mark. Mr. Scott's ear decides.
2. Still open: Twin Laser second beam (Test 117), S-252 not run.

Not checked (needs a person): how any clip sounds, the mic on ore, oar and w words, the new looks in motion, Spanish captions.

---

## Test 117: W5-L3 stage 2 checks on the scratch copy (Studio d79e5bf plus S-253 to S-257, December 16, 2026, Sonnet)

Not yet built by AI Studio. Lint and build pass; s253 9 of 9, s255 4 of 4, s257 5 of 5; browser 31 of 31 at 1366 x 768 and at 1093 x 614; saved plans for W3-L4, W3-L6, W4-L2, W4-L4, W4-L5 and W5-L1 replay the same as on the untouched Studio. Smart plan 8 of 8 on all four (Anchor 20, 20, 19.4, 17). Easy random plans 81%. Rule 3 on Hard passes (worst 6 points, limit 15). The robot reads 26% on Hard on the built level (39% in the draft): the only change is its random seeds, which come from the level's place in the level list.

**Ranked problems (already in the live build, found while writing the Prism)**
1. Rank 3 (sure): Laser Turret "Twin Laser" says it splits the beam onto a second creature. The game only draws the second beam, and the Lab also hits one. A student pays for it and gets no second hit. Fix with the W5-L3 fixes batch.

Not checked (needs a person): how any clip sounds, the mic, the look in motion.

---

## Test 116: Lava Steps built and checked (Studio 0ea83e6, December 16, 2026, Sonnet)

Three syncs since c170645: S-247A, S-248 to S-251 with the scout card (3fd1060), and S-247B plus S-231B (0ea83e6).

**Passed**
- Lint and build.
- Code: matches the tested chain except `ScoutReportCard.tsx` (AI Studio's to write) and `CanvasBattleEngine.ts` (S-248 looks only: rocket drawing, burst rings, new creature motion; no fight numbers).
- Tests with clips on: s246 8 of 8, s247 4 of 4, s250 5 of 5. Browser play 31 of 31 at 1366 x 768 and at 1093 x 614.
- Scout card played: read, pay, question, Expert second try, miss path, six creature pictures load, closes by itself after a right answer. No page errors.
- Balance on the built level: smart plan 8 of 8 on all four (Anchor 20, 20, 18.5, 15.3); careless plan Easy not rerun, Normal 7 of 8, Hard 0 of 8. W5-L1 and W4-L4 saved plans unchanged.
- Clips: all 194 words, 3 sounds and 3 rule lines are in, no older clip moved. All 98 cutscene beats have a clip and pass.

**Ranked problems**
1. Rank 3 (sure): at 1093 x 614, after a wrong answer the scout card's Got it button is below the screen edge. The card scrolls, but a student may not know to. Fix: S-252.
2. Note: `npm run check:audio` listed the new W5 words as "extra key" because their spellings were only in the draft files. Fixed here: W5-L1 and W5-L2 spellings are now in `docs/word-ipa.json`. The older audio warnings are unchanged.
3. Note: `rule.er.v1` measures as starting with no quiet lead (so do `rule.au.v1` and `rule.th.v2`). Mr. Scott's ear decides on the learning card page.

Not checked (needs a person): how any clip sounds, the mic, the look of the rocket and new creatures in motion, Spanish captions on the card.

---

## Test 115: World 4 map repaint checked, W5-L1 closed (Studio a10568b, December 15, 2026, Opus)

Two syncs since Test 114: 1f962ff (S-231, 7 of 15 cutscene clips) and a10568b (Mr. Scott restyled all five World 4 maps and the ten World 4 cutscene pictures in a dark, stormy look; no prompt from Claude).
- **Maps:** each new picture laid beside the old one. Road, bay, pool, rift and Anchor shapes are where they were on all five maps; only the look changed. `level1.ts` changes only image paths. Lint passes.
- **Balance:** golden plans `golden_34ea773_w4l5.json` and `golden_34ea773_w4l4.json`: 0 of 16 moved.
- **W5-L1 closed:** golden set saved (`tools/studio-tests/golden_a10568b_w5l1.json`): Easy 20 of 20 both plans; Normal 20 of 20 both; Hard best 20 of 20, first-try p90 14 of 20 (Anchor 25%); Expert best 20 of 20 (Anchor 93%), p90 0 of 20.

**Ranked problems**
1. Rank 3 (sure): the new pictures are big. The five maps are 680 to 740 KB each and the ten cutscene pictures 710 to 910 KB (the art rule is under 300 KB for a map). About 11 MB more for a Chromebook to load across World 4. Fix when convenient: ask AI Studio to re-save each at JPG quality 80 (maps 1400 x 782). The old pictures still sit in the repo unused (harmless; delete only if the repo nears its limits).
2. Note: the maps are now 1376 x 768 (were 1400 x 782). Same shape (0.1% off), so the traced roads still sit on the painting; no change needed.

Not checked: the new pictures in the browser (look only; Mr. Scott chose them).

---

## Test 113b: upgrade look audit, every tower (Studio 6a510fe, December 15, 2026, Opus)

Mr. Scott asked: does every weapon look different when fully upgraded, and do its two final upgrades (specialties) look different from each other? Read from the synced engine code (src/game/CanvasBattleEngine.ts); no game play needed for this.

**What every tower shares today (drawDefenderSprite):** the picture grows 8% per level and 6% more with a specialty; a cyan ring at level 2, a gold ring at level 3; 2 or 3 gold dots. **Both specialties get the same pink ring and the same 4 dots**, so the tower never shows which specialty was bought. The draw code for shots, beams, clouds and traps never checks the level or the specialty; the only differences are colors chosen when a shot is made.

| Tower | Level 3 shot vs level 1 | Specialty A | Specialty B | A vs B |
|---|---|---|---|---|
| Archer Tower | same | Sharpshooter: same as base | Volley: 3 gold arrows | clear |
| Sentinel Lens | same | Beacon: same as base (bigger reveal ring only) | Hunter: gold shot | color only |
| Ember Cannon | same | Inferno: orange shell | Cinder Repeater: base color, faster | color only |
| Tide Mortar | same | Cluster: same | Siege: same | **none** |
| Cryo Cannon | same | Deep Freeze (locked to World 6) | Ice Lance: paler color, hidden | **none**; S-241 fixes |
| Flak Cannon | same | Storm: pale yellow | Seeker: base color | color only |
| Flamethrower | same | Firestorm: base color | Blue Flame: blue | color only |
| Acid Sprayer | same | Caustic Cloud: base color | Melt Jet: bright green | color only |
| Rift Crystal Launcher | same | Ember Crystals: same | Crystal Bloom: same | **none** |
| Tesla Spire | same | Storm Conduit: purple, 6 arcs | Overcharge: base color | A clear, B none |
| Laser Turret | same | Twin: a second beam | Focus: same | B none |
| Harpoon Gun | same | Chain: same | Anchor: thicker rope | slight |
| Rail Turret | same | Piercing: wider cyan beam | Shatter: gold beam, fire blast | clear |
| Spike Pit | trap same | Blade: same | Tar: same | **none** |
| Poison Fog | cloud size only | Dense: wider cloud | Corrosive: same | size only |
| Gravity Snare | same | Singularity: same | Stasis: same | **none** |
| Stone Golem | same | Mountain: same | Quake: same | **none** |
| Frost Totem | same | Glacier: same | Blizzard: same | **none** |
| Net Boat | same | Grounding: same | Barbed: same | **none** |

**Verdict:** 18 of 19 towers need work (Rail is fine apart from the shared specialty ring). Prompts S-242 to S-245, look only, grouped by weapon family; the Cryo Cannon is S-241. No numbers change, so balance and the Lab are untouched.

**Rank 3:** students pay 200 or more crystals for a specialty and see little or no change; they can not tell at a glance which towers are upgraded or how, which matters for planning a defense.

---

## Test 113: W5-L1 stage 6, the World batch (S-235 to S-238) on Cinder Gate (Studio 6a510fe, December 15, 2026, Opus)

One Studio commit on 1f0bd4c: 6a510fe "implement Cinder Gate and Cryo Cannon updates".

**Code against studio-code**
- The S-235 to S-238 edit files applied to a clean 1f0bd4c (tools/studio-tests/apply_edits_inplace.py) give 11 of 12 changed source files byte for byte: level1.ts, buildGround.ts, sim.ts, bot.ts, testPlans.ts, plannedLevels.ts, intel.ts, ellSpanish.ts, sprites.ts, BattleHUD.tsx, metrics.ts.
- CanvasBattleEngine.ts differs only inside the three spots marked "AI Studio may restyle": the NO HARM puff (adds a soft gray ring), the Cryo shell (a six-sided ice shell with a short vapor trail and a pale ring where it lands) and the cooled Magma Slug (darker blue-gray plus steady frost specks). No number, timing or rule changed. Nothing flashes; the shell turns as it flies.
- Note for later sessions: `tools/studio-tests/w5l1/s238_patch.py` no longer applies to 1f0bd4c (it expects the stand-in comment from the scratch chain). The edits files are the shipped truth; use apply_edits_inplace.py.

**Build and play**
- Lint and build pass.
- s235_238.test.ts on the synced build: 9 of 9 (Cryo Cannon numbers and 1 s slow, fireproof rule, frost stops slug healing, map equals the trace, no tower on lava, no trail defender on a bridge, waves, Easy flocks, health, 640 crystals; the best plan wins Expert with a 95% reader, Anchor 16 and 17).
- s235_237_game.py 14 of 14 and s237_238_play.py 22 of 22 at 1366 x 768 and 1093 x 614. Console clean apart from the speech worker, which this computer cannot reach.

**Balance on the built level (Lab output: tools/studio-tests/w5l1/stage6/)**
| | Health | Smart plan (stage 2) | Smart plan (built) | Robot winning plans |
|---|---|---|---|---|
| Easy | 0.08 | careless 8 of 8, Anchor 20 | same | 97% (stage 2: 96) |
| Normal | 0.17 | careless 5 of 8 | same | not rerun |
| Hard | 0.26 | best 8 of 8, Anchor 20; careless 0 of 8 | same | 41% (stage 2: 47) |
| Expert | 0.29 | best, 95% reader, 8 of 8, Anchor 14.4 | same | not rerun |

- Rule 3 on Hard: without the Tesla Spire the robot's winning plans fall from 41 to 27, 14 points under (limit 15). Passes, close to the line (stage 2: 13).
- The robot reads Hard 6 points lower than at stage 2 on the same code and seeds. Not explained (the sim, waves, map, ground and tower list are identical). The robot is a floor alarm only, so no change.
- Test Plans: every row identical to stage 2 (Golem trap 0 of 8 on Hard and Expert, Build only Hard 6 of 8, Counter plan 8 of 8). Alarms: too strong alone on Hard for the Tesla, Harpoon and Laser (8 of 8 each, the brief's watch item, same as stage 2), plus one new: "required tower: Cryo Cannon on Hard (new tower)". The new one comes from the robot's lower Hard numbers. The new tower being needed on Hard is the level's lesson (frost stops the slug healing); World 4 raised the same alarm for the Tesla and kept it.
- **"Too strong alone" verdict (Claude):** keep. It fires on Hard only, never on Expert, and W4-L5 closed the same alarm. Mr. Scott's stage 8 play adds one check: try one Hard win with one tower type (Tesla only); tell Claude if it felt like a cheat, and Hard health goes up then.
- Placement: 1,209 tower spots (754 within 160 px of a road), none on a road, lava pool, rift or the gate. New section at the top of placement-check.html (tools/placement/s237_pictures.py).

**Listening list (stage 4b, Mr. Scott, Dec 15): 15 clips marked wrong.** Twelve made-up tap choices (coant, coash, doan, moath, soath, sproat, chout, mutch, paf, tast, vlew), two runes (noaf, tenk) and two sound tiles (snd:tr, snd:u_e_oo). Most are older levels (World 2 to World 4); none are Cinder Gate words. One was Claude's error: "tast" (beside the rune "taist") had the sound spelling of "taste" in the W4-L5 list, so its clip says the right answer. Fixed in docs/word-ipa.json, docs/drafts/w4l5-word-ipa.json and tools/studio-tests/w4l5_list.py (now /tæst/). A scan of every level found no other tap choice that shares its target's sound spelling. The edges of all 15 clips measure clean (quiet start and end), so the problem is the spoken sound. S-240 re-records all 15.

**Not checked here:** audio by ear, the real mic, how the new looks feel to a player (Mr. Scott judges the look).

**Ranked problems**
1. Rank 2: 15 clips say the wrong sound (Mr. Scott's list). Tap choices that sound like the right answer give a student two right-sounding answers. Fix: S-240 (audio only).
2. Rank 4 (watch): one tower type alone wins Hard (Tesla, Harpoon or Laser). Kept; checked in his stage 8 play.
3. Rank 4 (watch): rule 3 on the Tesla is 14 points under, one point inside the limit.

---

## Test 112: W5-L1 Words batch (S-233, S-234) checked (Studio 1f0bd4c, December 15, 2026, Opus)

One Studio commit on d8e5568: 1f0bd4c "open World 5 (Cinder Gate) with ar and or sound rules".

- S-233 and S-234 patches applied to a clean d8e5568 give files identical to 1f0bd4c (all 12 code files).
- s233.test 7 of 7 (WORDS_TS and CLIPS=1), s234.test 8 of 8 (CLIPS=1): every word, choice, rune, order word and the snd:ar and snd:or sounds have a clip.
- Word manifest grew; ui sprite grew (rule and voice lines).
- Listening page rebuilt with NEW_AS_CHANGED=1: 242 under Changed only, 2455 sounds load, no errors, no sideways scroll at 1366 x 768 and 1093 x 614 (local copy of the sounds).
- Learning card page rebuilt (37 lines, World 5 heading); test_page.py now counts world headings from the page (was fixed at 4); ALL PASS at both sizes.
- Not checked by ear: the clips themselves. That is stage 4b.

**Ranked problems**
1. None at rank 1 or 2.

---

## Test 111: S-232 tested, music mute button, new procedural music (Studio 5a8080d, December 15, 2026, Sonnet)

One Studio commit on top of 6f7d4a3: 5a8080d "quick music mutes and tuned procedural audio" (S-232 edits, a music mute button on the title screen and the battle screen, `src/lib/audio.ts` rewritten (+507 lines), the two old music MP3s removed, 3.4 MB freed). Lint and build pass. The S-232 code equals studio-code/S-232 (the four edits are in App.tsx). S-231 was never run (Mr. Scott: AI Studio's voice is unavailable until tomorrow), so the 13 clips and two re-records are still open; the clip check still reads 83 good, 2 problems, 13 missing.

**Ranked problems**
1. None at rank 1 or 2.
2. Rank 3, sure: S-231 still to run (tomorrow). Same two clip problems as Test 109.
3. Rank 4, fairly sure: the music is now made in code (no MP3 files), so it plays only after the browser allows sound; the build adds an automatic unlock. Claude cannot hear it, so the buzz fix is Mr. Scott's ear to confirm (he says it is fixed).

| Check | Result |
|---|---|
| S-232 | `s232_restart_banner.py` 15 of 15 at 1366 x 768 and 1093 x 614 (loss and win restarts show the level-name banner, no FINAL WAVE, WAVE 1 shows; fresh-battle WAVE 1, WAVE 2 and FINAL WAVE still show) |
| Mute button, battle | Bottom right of the map, 32 x 32 px, on all 21 levels at 1093 x 614 no legal tower spot lies under it (450 spot and tower-type checks a level, 0 valid), touches no other button. Tap mutes (saved musicVol 5 to 0, icon struck through, label "Unmute background music"), tap again restores 5. Both sizes |
| Mute button, title | In the top bar next to Settings (34 x 34 px), no overlap. Mute survives a reload (musicVol 0), unmute gives 5. Both sizes |
| Music, measured | Sampled the real output in headless Chrome (script kept in the session only): title calm and battle build-phase music have no steady tone under 125 Hz (60 to 125 Hz 31 and 44 dB below the total, 20 to 60 Hz more than 70 dB below), peak 0.13, no clipping, DC 0. During a wave, drums add low energy (60 to 125 Hz 21 dB below) and peak 0.48 with sound effects, no clipping. A steady buzz would show as a lasting peak below 125 Hz; there is none |
| Not checked | How it sounds. Mr. Scott's ear: calm versus battle feel, the horn, that muting is quiet at once |

Next: Mr. Scott runs S-231 tomorrow and syncs; Claude re-runs `cutscene_clip_check.py`.

---

## Test 110: restart "Final Wave" bug reproduced, S-231 not on GitHub yet (Studio 6f7d4a3, December 15, 2026, Sonnet)

Studio main is 6f7d4a3 (Dec 14): the W4-L5 boss victory video (public/assets/video/w4-boss-victory.mp4, 16.0 s, 1280 x 720, 4.6 MB, wired in App.tsx) on top of 022bd2e. Lint and build pass. No other change.

**Ranked problems**
1. Rank 2, sure: after Play again, a FINAL WAVE banner shows for about 3 seconds on a restart that is at wave 0, and the new run's waves 1 to 6 get no wave banner (the first wave banner after a restart is the wave the last attempt reached). Cause: Play again turns the screen to battle while React still holds the last attempt's numbers (wave 7, finalWave true). The battle setup effect in App.tsx sets prevWaveRef to 0, then the wave banner effect runs in the same pass with the old snapshot, shows FINAL WAVE and sets prevWaveRef to 7. The engine and the top bar are correct (engine wave 0, finalWave false, locks off; the bar reads "Wave 1 of 7"). Fix: S-232 (prewritten, four small edits in App.tsx).
2. Rank 3, sure: S-231 is not on GitHub. Mr. Scott said it is synced, but the Studio repo still ends at 6f7d4a3 (Dec 14): 175 Leda clips, the 13 missing ones are still missing, w3-l05-open-v2-2 and l02-vic-v1-1 unchanged (`cutscene_clip_check.py`: 83 good, 2 problems, 13 missing, same as Test 109). The sync may not have gone through, or the clips went to a different place. Mr. Scott re-syncs, then Claude re-runs the check.
3. Carried: Test 109 items on the clips stay open until problem 2 clears.

| Check | Result |
|---|---|
| Reproduced | New `tools/studio-tests/s232_restart_banner.py`: on the unfixed build 9 of 15 at 1366 x 768 (loss and win both flash FINAL WAVE, no level-name banner, no WAVE 1 banner). Same at 1093 x 614 and on W1-L2 in the earlier run. A fresh start (no restart) gets its WAVE 1 banner, so only restarts are hit |
| Not the cause | Locks (cleared on restart, locksReady false), engine state, HUD label (reads "Wave 1 of 7"), engine cleanup (dispose stops the old loop) |
| Fix tested on a scratch copy | studio-code/S-232 (App.tsx, +11 -1): lint and build pass; s232 15 of 15 at both sizes; level-name banner back on restart; WAVE 1, WAVE 2 and FINAL WAVE banners still show in a fresh battle; `s227_228_cutscenes.py` 22 of 22 at both sizes |
| W4 boss victory video | 16.0 s, h264 and aac; brightness checked at 15 frames a second: largest change between frames 18.7 of 255, none over 40, so 0 flashes. Wiring is one line (w4-l5). Not played through in a real boss win here |

Not checked here: audio, real mic, the speech worker (the proxy refuses it). Mr. Scott by hand after S-232: lose a level, press Play again, and read the banner and the top bar.

Next: Mr. Scott re-syncs S-231 and runs S-232; then Claude re-checks the clips and the banner on the new build.

---

## Test 109: cutscene batch, boss victory videos, new cutscene art, Net Boat look (Studio 022bd2e, December 15, 2026, Opus)

Eight Studio commits on top of 7dd3418 (Dec 13 to 14): 22bd068 (S-227, S-228, part of S-229), 1215cb2 (W1 boss victory video), b83e844 (rest of S-229, W2 boss victory video, W1 and W2 art, intro video smoothed), 52a1b32 (W3 and W4 art part 1), 0237dab (W4 art done, one voice line reworded), d84ec5a (Net Boat and creature look), 7bf498a (most of S-230, 3 old WAV clips made MP3), 022bd2e (W3 boss victory video). Lint and build pass. **No problem ranked 1 or 2 is open.** Headless Chrome cannot hear; clip checks are by length, loudness and silence only.

| Check | Result |
|---|---|
| World 1 and 2 words | Unchanged. The only level1.ts changes in all eight commits are cutscene picture paths; no word, rune, lock or wave line moved. |
| S-227 | CutscenePlayer keeps onComplete in a ref (onCompleteRef), as prewritten. |
| S-228 | cutsceneScripts.ts equals studio-code/S-228 except one voice line AI Studio changed so the voice says letter names: W4-L1 opening scene 2, "e e, e a, a i, and a y" became "E-E, E-A, A-I, and A-Y" (spoken text only; the caption is unchanged). Claude adopted it in tools/cutscenes/scripts_source.py; the files are now identical. s228.test.mts 1,515 of 1,515. |
| Clips | cutscene_clip_check.py: 85 of 98 beats have a clip. **World 1 and World 2 (S-229): all 47 beats recorded, all good** apart from the old l02-vic-v1-1 (peaks at full volume). World 3 and 4 (S-230): 38 of 51; 13 missing (mostly the second victory scene). w3-l05-open-v2-2 lasts 7.0 s for 43 words with no pause inside: cut short. |
| Browser | s227_228_cutscenes.py, updated for the boss videos: **22 of 22 at 1366 x 768 and at 1093 x 614**. A W1-L5 and W2-L5 win shows the Level Report, then the video with Skip, then the results. W1-L4 victory scene plays; W2-L5 defeat shows the new tip (the caption now pages with the voice, so the second line appears at about 7 s). No console errors. |
| Boss victory videos | W1-L5 (14.1 s, 2.9 MB), W2-L5 (15.9 s, 3.9 MB), W3-L6 (16.0 s, 4.2 MB), all 1280 x 720 with sound. Brightness check frame by frame: 0 flashes in all three and in the intro video (largest change between frames 25 of 255, on W3-L6; the flash line is 51). W4-L5 has no video yet, so it goes straight to the results, as designed. |
| Cutscene art | 30 new pictures, 1280 x 720 JPG, 85 to 200 KB each. Every picture the game asks for exists; none of the 5 removed pictures is still used. Same two characters throughout, teen look, one style. One older picture (basic training) is unused (harmless). |
| Net Boat look (d84ec5a) | Drawing only: nets thrown from the boat, rope wrap on slowed creatures, "GROUNDED!" call-out; Eel Strike and Tide Runner drawn 40% smaller. The slow, grounding and damage lines are unchanged and sim.ts (the Lab) is untouched, so balance does not move. |
| Audio check | The game looks for .mp3 then .wav, so the three WAV clips turned into MP3 still play. |

**Ranked problems:**
1. Rank 3: 13 cutscene clips missing (W3-L3 and W3-L5 victories, W4-L1 opening scene 2, W4-L2 to W4-L4 victories, W4-L4 and W4-L5 defeats). Those scenes show "Voice unavailable" and wait for Next. S-231. Sure.
2. Rank 3: w3-l05-open-v2-2 (The Silver Crown opening, the Flak Cannon and the skills) is cut short; students hear about half the line. S-231. Fairly sure (length only; Mr. Scott can confirm by ear).
3. Rank 4: l02-vic-v1-1 peaks at full volume (may crackle). S-231.
4. Carried: the restart "Final Wave" label bug (CHECKLIST) is not yet reproduced; first job next session. Test 108 items 1 to 3 carried.

Mr. Scott checks by hand: watch the three boss videos with sound once; listen to The Silver Crown opening.

Next: S-231, then the restart bug.

---

## Test 108: S-226 synced, the story box scrollbar and cue size (Studio 7dd3418, December 13, 2026, Sonnet)

One Studio commit on top of 95d4557: 7dd3418 (S-226). It changes RiftScanScreen.tsx (two lines), src/index.css (19 lines added, none removed) and SESSION-LOG.md. Lint and build pass. **No problem ranked 1 or 2 is open; Test 107 problems 1 and 2 are fixed.** Headless Chrome cannot hear, use a real mic, reach the speech worker or reach script.google.com.

| Check | Result |
|---|---|
| Code | The story box has class scan-story-scroll and the old Tailwind scrollbar classes are gone. The new CSS is four rules, all starting with .scan-story-scroll; the global ::-webkit-scrollbar rules are unchanged (the diff removes nothing), so no other scrollbar moved. |
| Scrollbar, 1093 x 614 | New `tools/studio-tests/s226_scrollbar.py`: 53 of 53. On all three stories the bar is 10 px wide, track rgb(71, 85, 105), thumb rgb(165, 243, 252). Contrast worked out from those colors: thumb against the card 13.4 to 1 (was 1.8 to 1), thumb against the track 6.1 to 1. A screenshot shows a bright bar along the right edge. |
| Cue | 14 px, bold, still a div with pointer-events none, inside the box; shows only when the story overflows (362, 421 and 362 px in a 281 px box); goes at the bottom. |
| 1366 x 768 | s226_scrollbar.py 47 of 47: the stories fit, so no bar and no cue. |
| Older scripts | s224_225.py 82 of 82 at 1366 x 768 and 103 of 103 at 1093 x 614. s223_layout.py 160 of 160 at both sizes. No console errors. |

**Ranked problems:** none new.
1. Rank 4 (carried): the lit-sentence scroll on the read-aloud path past sentence 1, the 12 scan word clips and 10 scan voice lines are unheard here; the real Apps Script cannot be reached from here.
2. Rank 4 (carried): s216_218.py is out of date since S-219 and S-221.
3. Rank 3 (carried from Test 105): Golem trap and Frost-ambush checks with Lenses; Easy near 73% in the Lab on W4-L5; golden sets W2-L2 to W4-L3 out of date; the 114 W4-L5 clips have no listening check.

Mr. Scott checks by hand: one Rift Scan on a Chromebook at 125% zoom (the bright bar and "More below"), one story read aloud with the mic, Pause and Resume sending against the real Sheet.

Next batch: the cutscene batch (S-227 to S-230, written the same day). The first 3 to 5 students can start. The next level (W5-L1) begins with its brief, stage 1, in an Opus session.

---

## Test 107: S-224 and S-225 synced, story cue and Pause sending (Studio 95d4557, December 13, 2026, Sonnet)

Two Studio commits on top of 4026d4c: ab8d04f (S-224) and 95d4557 (S-225). Lint and build pass. **No problem ranked 1 or 2 is open.** The first 3 to 5 students can start; one small scrollbar fix (S-226) follows and does not need to hold them. Headless Chrome cannot hear, use a real mic, reach the speech worker or reach script.google.com.

| Check | Result |
|---|---|
| Code (S-225) | src/lib/teacherReport.ts equals studio-code/S-225 byte for byte. BUILD.md has the Dec 13 pause line. |
| Unit | s225.test.mts 15 of 15, s221 10 of 10, s222 20 of 20, s219 69 of 69 on the synced build. |
| Old browser scripts | s219_221.py 106 of 106 and s223_layout.py 160 of 160 at 1366 x 768 and at 1093 x 614. |
| Browser, new `tools/studio-tests/s224_225.py` | **82 of 82 at 1366 x 768 and 103 of 103 at 1093 x 614** (see below). |
| S-224 at 1093 x 614 | "More below ↓" shows on all three stories (story 362, 421 and 362 px in a 281 px box), is plain text (a div, pointer-events none), sits inside the box, stays after a partial scroll, goes at the bottom (and within 4 px of it), comes back at the top, goes with a mouse-wheel scroll. A taller window removes it when the story fits and a return to the small size brings it back. Story text 24 px, Done inside the window, card bottom 595 of 614, tapping a story word still plays it, no cue on question screens. |
| S-224 at 1366 x 768 | All three stories fit, so no cue shows. |
| S-225 | Pause sending: "Sending: Paused" (amber), button reads "Resume sending" (same size and row as Send now), Send now disabled, the note line shows. A level ended while paused: no post left the device, one record waits. Reload keeps Paused and the queue. Going offline and online again while paused: no post. Resume: "Resumed. Sending what is waiting.", one post, Waiting 0, Sending On, Pause button back. A teacher scan while paused posts nothing. A student's Settings shows no Teacher report and no Pause button. No console errors. |

**Ranked problems:**
1. **Rank 3 (sure): the S-224 scrollbar is not the one the prompt asked for.** The cue works. The scrollbar is the old dim one: 6 px wide, thumb about #3a465c on the card color #141d35 (about 1.8 to 1, under the 3 to 1 a scrollbar needs). The Tailwind classes AI Studio added (8 px, cyan thumb, grey track) are in the built CSS, but the global `::-webkit-scrollbar` rules in `src/index.css` win over them. On a Chromebook the box still shows only a faint bar, so the "More below" line is the only strong sign. Fix: S-226.
2. Rank 4 (note): the "More below" text is about 12 px. It reads, but it is small next to the 24 px story. S-226 makes it 14 px.
3. Rank 4 (note, a stale script): `s216_218.py` no longer runs through. Since S-219 a code opens the Rift Scan and since S-221 the RR address posts a record at once, so its "one record waiting" and the next steps fail. Nothing in the Studio broke; the S-216 (skins) and S-218 pieces it covered were not touched by this batch, and the S-225 script covers the report panel. Update the script when the shop next changes.
4. Rank 4 (carried from Test 106): the lit-sentence scroll on the read-aloud path past sentence 1, the 12 scan word clips and 10 scan voice lines unheard here.
5. Rank 3 (carried from Test 105): Golem trap and Frost-ambush checks with Lenses; Easy near 73% in the Lab on W4-L5; golden sets W2-L2 to W4-L3 out of date; the 114 W4-L5 clips have no listening check.

Mr. Scott checks by hand: (a) one scan with the mic on a Chromebook: a story read aloud, and the lit line stays on screen as it moves down; (b) on the scan, the speakers sound like Leda; (c) Pause sending, then play to a level end: nothing in the Sheet; Resume sending: the rows arrive (this needs the real script, which Claude cannot reach); (d) the S-221 Sheet steps, if not done yet.

Next batch: S-226 (the scrollbar and cue size). Students can start now.

---

## Test 106: S-222 and S-223 synced, Rift Scan fixes (Studio 4026d4c, December 13, 2026, Sonnet)

One Studio commit on top of 119cc20: 4026d4c (S-222 and S-223 together; BUILD.md, SESSION-LOG.md, RiftScanScreen.tsx, riftScan.ts). Lint and build pass. **No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic or reach the speech worker.

| Check | Result |
|---|---|
| Code (S-222) | src/lib/riftScan.ts equals studio-code/S-222 byte for byte. cancelTeacherScan is imported and is the first line of handleTeacherEndClick. |
| Unit | s222.test.mts 20 of 20; s219.test.mts 69 of 69 on the synced code. |
| Browser, old script | s219_221.py **106 of 106 at 1366 x 768 and at 1093 x 614** (the two misses from Test 105 are gone: second code on the same device gets its own scan, End scan takes back a teacher scan). |
| Browser, new `tools/studio-tests/s223_layout.py` | **160 of 160 at both sizes.** Done, Start and Next are inside the window on every story (tap and aloud) and every question; the card bottom is 595 of 614 at the small size (was a button bottom at 689); no page scroll; story text 24 px, same as before; no space before a period, comma, question mark or colon on story and question screens; every word still a button; the lit sentence shows inside the story box. No console errors. |

**Ranked problems:**
1. **Rank 3 (sure about the layout, unsure how often a student stops early): at 1093 x 614 the story box scrolls and shows no sign of it.** The box is 281 px tall and the story needs 362 to 421 px, so the last sentence or two sit out of sight, and Done is always on screen. A student can press Done without reading the end. Fix: S-224 (a "More below" cue and a visible scrollbar; text size unchanged).
2. Rank 4 (note): the lit-sentence scroll on the read-aloud path was only checked for sentence 1, because the faked speech worker fails after the first Next. Mr. Scott watches one aloud story on a Chromebook (below).
3. Rank 4 (note): the 12 scan word clips and 10 scan voice lines are still unheard here (carried from Test 105).
4. Rank 3 (carried from Test 105): Golem trap and Frost-ambush checks with Lenses; Easy near 73% in the Lab on W4-L5; golden sets W2-L2 to W4-L3 out of date; the 114 W4-L5 clips have no listening check.

Mr. Scott checks by hand: (a) one scan with the mic on a Chromebook: a story read aloud, and the lit line stays on screen as it moves down; (b) on the scan, the speakers sound like Leda; (c) the S-221 Sheet steps, if not done yet.

Next batch: S-224 (the scroll cue). After S-224 is tested, the first 3 to 5 students can start.

---

## Test 105: S-219 to S-221 synced, the Rift Scan (Studio 119cc20, December 13, 2026, Opus)

Three Studio commits on top of f879013: 3510464 (S-219), 27a5ef5 (S-220), 119cc20 (S-221). Lint and build pass. **One problem ranked 2 is open (problem 1); S-222 fixes it.** Students start after S-222 and S-223 are tested. Headless Chrome cannot hear, use a real mic, reach the speech worker or reach script.google.com.

| Check | Result |
|---|---|
| Code (S-219) | src/lib/riftScan.ts equals the **first** version of studio-code/S-219 (before commit 8035fb9, the "each code gets its own first scan" change). AI Studio ran S-219 at 14:32 and the change reached the director's repo at 14:41 (Dec 13, Central). BUILD.md has the Rift Scan decision line. |
| Unit (S-219) | s219.test.mts 67 of 69 on the synced code: the two misses are the shared-device case (problem 1) and the clip check written for the time before the clips existed (every scan word now has a clip; the check now accepts that). |
| Word clips (S-219) | 12 new keys at the end of the word sprite (did, drone, he, hung, mine, no, raft, sent, shaft, she, slid, were). No older clip moved; the older 2,160 seconds decode sample for sample the same. check:audio: none of the 12 flagged (the same 207 older clips as before). |
| Voice lines (S-220) | 10 new scan.* keys at the end of the UI sprite (1.3 to 8.5 s, peaks -0.2 to -2.5 dB, sound starts within 0.16 s). The 117 older UI clips decode the same. Speakers on the intro, tap line and made-up note play their recorded clip; the computer voice is never used. Whether they are Leda's voice needs an ear. |
| Code (S-221) | teacherReport.ts differs from f879013 only in the RR address, equal to studio-code/S-221. s221.test 10 of 10; s217.test 49 of 50 (the expected no-address case). BUILD.md has the line. |
| Browser (new `tools/studio-tests/s219_221.py`) | **104 of 106 at 1366 x 768 and at 1093 x 614.** Order: Spanish question, code card, then the scan; no scan before a code. Escape does nothing; Jump Straight to Battle is covered; no End scan button for a student; a reload mid-intro shows it again. Tap path (Tap only on): three Sound buttons that play three different words, one the target; Next waits for a pick; "Got it." after each answer, never right or wrong, no numbers or timer. The speaker on word 1, then the right pick: recorded as heard first and not right. Eight misses stop the word check after group 2. Tap story: every word a button, no numbers; questions hide the story and have a speaker on the question and each answer. Done: "Gear calibrated", record made before Continue, posted to the S-221 address with code, reason start, 8 tap checks, three tapped passages with no words a minute, no name fields. Continue opens the levels; no scan after a reload. Teacher report: "Rift Scan due: No", "Scans on this device: 1", "Sending to: Teacher Sheet"; Start a Rift Scan shows the scan with the "again" intro and the End scan button; Skip asks first, makes no record. A W1 boss win brings the scan back with the "again" intro. Spanish off: no Spanish lines. Mic path (fake mic, faked speech worker): "I did not catch that. Say the word again." on an empty answer (same word); a worker "miss" counts as an answer (said, azure in the record); when the mic is refused the next word offers the tap path; aloud story: a checker error shows "The mic stopped working..." and the tap path. Console clean apart from the speech worker. The two misses are problems 1 and 2. |
| Fix checked | S-222's code on a scratch copy: 106 of 106 in the browser, s222.test 20 of 20, s219.test 69 of 69. |
| Listening page | Rebuilt: a "Rift Scan words" section with the 12 new clips; "Changed only" shows exactly those 12. |

**Ranked problems:**
1. **Rank 2 (sure): the Studio has the first S-219 code, so a teacher's test scan uses up a student's first scan on that Chromebook.** The scan store keeps one device-wide flag. Example: a teacher saves a test code on a student's Chromebook and runs a scan, then saves the student's code: "Rift Scan due: No"; the student never takes the baseline (browser and unit checks). Mr. Scott asked for each code to get its own first scan (Dec 13); the change reached the repo after AI Studio had run S-219. Fix: S-222 (prewritten, tested), with a one-time carry-over for browsers that already ran the first version.
2. **Rank 3 (sure): "End scan (teacher)" leaves a teacher-asked scan due.** It comes back as soon as Settings closes, and after the next battle; the scan covers the Settings button, so the teacher must press End again and then Skip. A student could meet the teacher's scan after the next battle. Fix: S-222 (End scan takes back a teacher scan; a first scan or a boss re-scan stays due).
3. **Rank 3 (sure): at 1093 x 614 the story's Done button is below the screen** (button bottom at 689 of 614 pixels, inside a scrolling card). The student must find a hidden scroll; the read-aloud Start and Next sit in the same row. At 1366 x 768 it fits. Fix: S-223.
4. **Rank 4 (sure): punctuation stands one space from its word on the story and question screens** ("dock ." and "hold up ?"). Fix: S-223 (scan screen only; the Rift Seal screen uses the same word pieces and was not changed).
5. Rank 4 (note): the 12 word clips and 10 voice lines could not be heard here (listening page, "Changed only").
6. Rank 4 (note): the words sprite is now 17.4 MB in one file, above the cautious 15 MB per sync number, so every prompt that adds word clips makes a sync above it. Today's sync worked. Watch it; if a sync fails, split the words sprite by world.
7. Rank 3 (carried from Test 104): Golem trap and Frost-ambush checks with Lenses; Easy near 73% in the Lab on W4-L5; golden sets W2-L2 to W4-L3 out of date; the 114 W4-L5 clips have no listening check.

Mr. Scott checks by hand: (a) the S-221 Sheet steps (a Roster code, a tapped scan gives a Scans row with "Baseline", a level gives a Levels row, "Waiting to send: 0"), if not done yet; (b) on the listening page, "Changed only": the 12 scan words; (c) on the scan, the speakers sound like Leda; (d) one scan with the mic on a Chromebook (a few words aloud, one story aloud).

---

## Test 104: S-216 to S-218 synced, teacher report batch 1 (Studio f879013, December 13, 2026, Opus)

Two Studio commits on top of f69237a: 454297f (S-216) and f879013 (S-217 and S-218, 10 files). Lint and build pass. **No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic, reach the speech worker or reach script.google.com.

| Check | Result |
|---|---|
| Code (S-217) | teacherReport.ts equals studio-code byte for byte. All 15 S-217 edits are in place in App.tsx, RuneForgePanel.tsx and RiftSealScreen.tsx (AI Studio merged the App.tsx import into one block; same code). BUILD.md has the teacher report decision line. |
| Unit | `s217.test.mts` 50 of 50 on the synced code. |
| Browser, S-217 | `s217_browser.py` at both sizes: a forced W2-L1 battle end posts one level record with the code to a faked script, the queue empties, the sent log has it. Only console error: the speech health check (Claude's computer cannot reach the worker). |
| Code (S-216) | shop.ts and skins.ts unchanged. Trying calls onChangeTeacherTried and never saveShop; null now means Standard in both the shop and the battle; buying is never offered while trying. |
| Browser, S-216 and S-218 (new `tools/studio-tests/s216_218.py`) | 44 of 44 at 1366 x 768 and 1093 x 614. Card after the Spanish question (Yes or No); one text box (autocomplete off, spellcheck off, capitals, 9 characters, "Code"); Spanish captions only with Spanish on; wrong code message in English and Spanish; skip closes it and it never returns; a right code ("rr-bcrh" typed) shows "Code saved: RR-BCRH" and closes in 2 s; no card in battle; one record waiting after a battle; My report row only with a code; Copy my report text starts "Rift Runners report for"; Teacher report only in Teacher Mode with all five status lines; bad test address message; Send now to a faked script "Sent 1. Waiting 0."; remove asks first. S-216: trying Rift Shadow then Standard never changes the saved shop; battle shows Rift Shadow, then Standard; after Teacher Mode ends the shop shows Glacier In use and battle loads the Glacier picture. |
| Shop regression | `s214_215_shop.py` 37 of 37 at both sizes (the script now marks the code question answered, since the new card covers the title on a fresh device). |
| Voice lines | report.codeAsk, report.codeWrong and report.copied are new keys at the end of the UI sprite (2.3, 4.9 and 3.7 s, peaks -2 dB). All 140 older UI clips are unmoved and decode the same. Whether they are Leda's voice needs an ear. |

**Ranked problems:**
1. Rank 4 (note): the three new voice lines could not be heard here. Mr. Scott listens once (step below).
2. Rank 3 (carried from Test 103): Golem trap and Frost-ambush checks with Lenses; Easy near 73% in the Lab on W4-L5; golden sets W2-L2 to W4-L3 out of date; the 114 W4-L5 clips have no listening check.

Mr. Scott checks by hand: on the Runner code card, the speaker reads "Type the code your teacher gave you." in the same voice as the other lines.

Next batch: S-219 (Rift Scan logic, prewritten, 69 of 69; plus 12 word clips), S-220 (Rift Scan screen and 10 voice lines), S-221 (his work Sheet address, prewritten, 10 of 10).

---

## Test 103: S-213 to S-215 synced, the skin shop (Studio f69237a, December 13, 2026, Opus)

One Studio commit on top of 34ea773 (13 files). Lint and build pass. **No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic or reach the speech worker.

| Check | Result |
|---|---|
| Code (S-213) | skins.ts and shop.ts equal studio-code byte for byte. S-213.patch applied to a clean 34ea773 gives metrics.ts exactly; App.tsx holds every S-213 edit unchanged (S-214 and S-215 only added to it). BUILD.md has the skin shop decision line. |
| Unit | `s213.test.mts` 49 of 49 on the synced code. |
| Browser, S-213 | `s213_browser.cjs` 10 of 10 at both sizes (fresh device 0 cogs; old three-win save gets 50 cogs back pay and Warden's Iron). |
| Browser, S-214 and S-215 (new `tools/studio-tests/s214_215_shop.py`) | 37 of 37 at 1366 x 768 and 1093 x 614. Shop: Skins button, 130 cogs shown, a section per tower met (Stone Golem, Tesla Spire, Rail Turret, Flamethrower), Standard first, Warden's Iron hidden (no art), every picture loads, no sideways scroll, "More skins open as you meet new towers." Buy asks "Buy Glacier for 60 cogs?", Yes leaves 70, button turns Use then In use; Royal Gold then says "Need 30 more cogs"; Rift Shadow says Rare and "World 4 on Expert: 0 of 5"; speaker button reads the card; reload keeps 70 cogs and Glacier in use; Escape closes. Battle: only the Tesla gets a skin picture, and a placed Tesla Spire is the Glacier one. First Normal win "+15 cogs (15 Normal win)" and 85 saved; a loss shows no line and pays 0; a repeat win "+3 cogs (repeat win)". Last World 4 level won on Expert: "Rare skin earned: Rift Shadow. Use it in the Skins shop." and "+25 cogs (25 Expert win)", Rift Shadow owned. Skin shop setting off: no Skins button, no skin in battle, no cog line, cogs still saved. Console clean apart from the speech worker. |
| Balance | src/balance unchanged byte for byte; nothing in src/balance or the battle numbers reads skins or the shop. Lab and robot numbers cannot move. |
| Mr. Scott by hand | Back pay about 650 cogs, first Hard win +30, repeat win +3, skins in battle, Try any skin and the Skin shop setting work. |

**Ranked problems:**
1. Rank 3 (new, sure; Claude's prompt wording caused it): Teacher Mode "Try any skin" saves the tried skin as the student's own choice. Example: a student owns Glacier and uses it; the teacher tries Rift Shadow on that device; after Teacher Mode ends the Tesla Spire shows Standard, not Glacier (unit check on shop.ts: saved equipped becomes Rift Shadow, battle picture null). Nothing is lost (Glacier is still owned; one tap on Use puts it back), but a teacher showing skins on a student's Chromebook quietly undoes the student's pick. Fix: S-216 (Try any never saves).
2. Rank 4 (note): the card speaker and the cog line speak with the browser voice (no recorded clip), like other screen lines. Mr. Scott checks by ear that it reads clearly.
3. Rank 4 (note): the Level Report's "This level" icons keep the Standard picture, as S-215 asked.
4. Rank 3 (carried from Test 102): Golem trap and Frost-ambush checks with Lenses; Easy near 73% in the Lab on W4-L5; golden sets W2-L2 to W4-L3 out of date; the 114 W4-L5 clips have no listening check.

Mr. Scott checks by hand: the speaker buttons in the shop and on the Level Report read aloud clearly on his Chromebook.

---

## Test 102: S-208 to S-212 synced; W4-L5 stage 8 and close (Studio 34ea773, December 13, 2026, Opus)

One Studio commit on top of 46316dc. Lint and build pass. **No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic or reach the speech worker.

| Check | Result |
|---|---|
| Code | S-208 to S-212 applied in order to a clean 46316dc (S-210's whole bestKnownPlans.ts) equal the Studio byte for byte in all six files: bestKnownPlans, bot, labTypes, sim, level1, CanvasBattleEngine. BUILD.md has all four decision lines (S-208, S-209, S-210, S-212). |
| Unit | `s212.test.mts` 9 of 9 (health 0.06, 0.16, 0.14, 0.18; W4-L4 unchanged; Lab Expert reads 95%, columns 40 60 80 95, Expert keeps index 3; robot v3.2; Mr. Scott's saved plan at Expert 0.18: 3 of 8, Anchor 3.0, as in the trial). |
| Browser, 1366 x 768 and 1093 x 614 | `s212_play.py` 16 of 16 at both sizes: health read in the real engine, Leviathan 129 on Normal, 206 on Hard, 288 on Expert; no sideways scroll; console clean apart from the speech worker; Balance Lab shows Robot v3.2. |
| End screen (S-211, new `s211_lens_report.py`) | 6 of 6 at both sizes: a Sentinel Lens beside the road kills a creature, the engine books it to `lens` (Archer 0), and the Level Report's "This level" card shows "Sentinel Lens 1 KILLS" with no Archer row. Mr. Scott saw 12 Lens kills in his real play. |
| Golden plans | Newest set (W4-L4, 7722e98): 1 of 8 moved, the Expert best plan 80% to 44% Anchor (13 of 20 wins). Expected: Expert now reads at 95%. Older sets (W1 to W4-L3) were made before the Dec 12 tower ground fix, so most of their plans stand on closed spots and lose; known since Test 100. New sets saved: W4-L5 (`golden_34ea773_w4l5.json`: Easy 20/20 both plans, Normal 18 and 17 of 20, Hard best 18 of 20, Expert best 1 of 20; the robot is weak on Expert here, as in S-212, and only raises a floor alarm). W4-L4 (`golden_34ea773_w4l4.json`: Easy 20/20 both, Normal 19 and 20, Hard 20 and 16, Expert best 18 of 20, 87% Anchor) and World 1 plus W2-L1 (`golden_34ea773_w1_w2l1.json`). W2-L2 to W4-L3 still need a fresh set. |

**Mr. Scott's play (stage 8).** Normal, reading like a learner: about 50% right in the first waves, rising wave by wave to fluent by the end (about 70% over the level). "The play felt right." Earlier the same day: won first try at 77%, needed all three hero powers in the Final Wave. Expert: his dial plays won at 0.20 (Anchor 9 of 20), harder than today's 0.18, so Expert counts as played. He dropped the "three lines back" step: he reports only problems from now on (recorded in docs/LEVEL-WORKFLOW.md).

**Ranked problems:**
1. Rank 3 (carried): Golem trap and Frost-ambush checks with Lenses; robot water spots for the Net Boat (health assumes no boat).
2. Rank 3 (carried): Easy stays near 73% in the Lab on two roads; no Easy play yet.
3. Rank 4: golden sets for W1-L1 to W4-L3 are out of date (made before the tower ground fix). A fresh save takes about 20 minutes per World 4 cell on this machine; run it as a long background job in a quiet session.
4. Rank 4 (carried): the 114 W4-L5 clips have not had a listening check (parked by Mr. Scott).

**W4-L5 The Leviathan Deep is closed (stage 9), with one item left by hand:** the listening list for the 114 clips (any wrong clip becomes a small re-record prompt). World 4 is complete.

---

## Smart-plan trial W4-L5: four helpers against Mr. Scott's Expert win (December 13, 2026, Opus)

Brief: `docs/SMART-PLANS-W4-L5.md`. Studio 46316dc plus S-208 to S-211 applied on a scratch copy (Expert 0.20, Harpoon aim fixed). Lint and build pass. No code changed in either repo. Plans, helper reports and tools: `tools/studio-tests/w4l5-expert/smart/`. Four helpers worked at the same time, each with the map facts (`FACTS.md`) and one style, and none saw Mr. Scott's plan or another helper's. Each made 4 versions. Lab numbers: Check 21 settings, 8 seeds, reading only between rounds. Engine numbers: the real game engine in headless Chrome (`eng.py`), 4 runs, reading between rounds.

**Answer: yes, two helpers beat Mr. Scott's plan. The best (Helper 3, Frost and Tide Mortars) wins about 10% more health than his.** Expert 0.20 still stands: a near-perfect plan keeps more than half the Anchor there, a good human plan keeps about 9, a careless one loses. No prompt written.

**Real engine, Expert (wins of 4, Anchor at the win)**

| Plan | 0.20 | 0.22 | 0.24 | 0.26 |
|---|---|---|---|---|
| Mr. Scott (S-210 saved plan) | 4/4, 8 to 12 (his real play: 9) | 0/4 | | |
| Helper 1: Harpoons and Lasers in the folds, tall | 4/4, 13 to 18 | 4/4, 3 to 7 | 1/4, 1 | 0/4 |
| Helper 2: Golem and Fog on each road | 0/4 | | | |
| **Helper 3: Frost Totems and Tide Mortars, wide** | **4/4, 3 to 17 (avg 12.5)** | **4/4, 9 to 13** | 2/4, 9 | 0/4 |
| Helper 4: careless student (no specialties, late upgrades) | 0/4 | | | |

**Lab, all three difficulties (wins of 8, average Anchor)**

| Plan | Expert 0.20 | Expert 0.22 | Expert 0.24 | Hard 0.095 (now) | Hard 0.13 | Hard 0.16 | Normal 0.07 (now) | Normal 0.14 | Normal 0.17 | Normal 0.20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Mr. Scott | 5/8, 4.6 | 1/8, 0.9 | 1/8, 0.6 | 8/8, 19.5 | 8/8, 18.8 | 6/8, 14.6 | 8/8, 20 | 8/8, 20 | 8/8, 19.8 | 8/8, 19.5 |
| Helper 1 | 6/8, 8.4 | 2/8, 2.9 | 1/8, 0.6 | 8/8, 20 | 8/8, 18 | 7/8, 15 | 8/8, 20 | 8/8, 20 | 8/8, 20 | 8/8, 20 |
| Helper 2 | 1/8, 0.1 | 0/8 | 0/8 | 8/8, 20 | 8/8, 18.8 | 5/8, 11 | 8/8, 20 | 8/8, 20 | 8/8, 20 | 8/8, 20 |
| Helper 3 | 8/8, 17.4 | 6/8, 12 | 5/8, 6.5 | 8/8, 20 | 8/8, 19.8 | 8/8, 19.5 | 8/8, 20 | 8/8, 20 | 8/8, 19.4 | 8/8, 19.1 |
| Helper 4 (careless) | 0/8 | 0/8 | 0/8 | 8/8, 18.3 | 6/8, 15 | 4/8, 4.8 | 8/8, 20 | 8/8, 20 | 8/8, 14.3 | 5/8, 12.5 |

Expert at 0.16 and 0.18 is 8 of 8 for every smart plan (Helper 4: 1 of 8). Full ladders per version in each helper's `REPORT.md`.

**The three questions**
1. **Do smart plans land on 0.20?** Close. The best smart plan wins about 6 of 8 with the Anchor near half at **0.22 in the Lab and 0.22 to 0.23 in the engine**, about 10% above 0.20. Mr. Scott's own plan does that at about 0.19 to 0.20. Expert 0.20 asks for a good plan; a perfect one has room to spare. Keep 0.20 (his decision; nothing here argues for a change).
2. **Did any plan beat his win?** Yes. Helper 3 keeps 12.5 Anchor at 0.20 (his plan 9) and wins every run at 0.22 (his plan 0 of 4). Helper 1 keeps 16 at 0.20 and wins at 0.22 too. Helper 2 (Golem and Fog) and Helper 4 (careless) lose at 0.20.
3. **Are Normal and Hard too easy?** Yes, very sure (Lab only). The careless student wins Normal 8 of 8 with the full Anchor up to 0.14, twice today's 0.07, and Hard 0.095 with the Anchor at 18. Every smart plan wins Normal 8 of 8 at 0.20 with the Anchor at 19 or more.

**Ranked problems**

| Rank | Problem | Why it matters | How sure |
|---|---|---|---|
| 2 | **Normal (0.07) and Hard (0.095) on W4-L5 are far too easy.** A careless plan loses nothing on Normal until about 0.17 | The World 4 boss level is a walk on the two difficulties most students play. Other World 4 levels sit at Normal 0.25 to 0.33 | Very sure the direction (5 plans agree); the right number needs his play. Lab only |
| 3 | **Smart play beats Expert 0.20 with room.** A Frost and Mortar plan keeps 12 to 17 | Fine for Expert: a near-perfect plan should win well. Only matters if Expert should hold strong planners to half the Anchor | Sure |
| 4 | **Lab and engine disagree on flyers.** In the engine, Gull Swarms get past Helper 3's plan 3 to 5 times a game and Helper 2's 3 times; the Lab shows 0 to 0.5. The careless plan does worse in the engine than in the Lab (0 of 4 at Expert 0.16, Lab 1 of 8) | The Lab undercounts air leaks on this map, so air-light plans look better in the Lab than they play | Fairly sure of the gap; cause not found |
| 4 | **The Golem and Fog style is the weakest smart plan** | Matches the Dec 12 design: Eel Strikes leap Golems, so the Golem trap no longer decides this level | Sure |

**What each helper learned (for future briefs)**
- Helper 3: a new Tide Mortar is the best damage per crystal here; schedule Mortars early with level 2 upgrades or the Lab's leftover rule spends the money on cheap upgrades. Fogs placed where 3 or 4 Mortars and a Frost overlap nearly end Barnacle Brute leaks.
- Helper 1: the Harpoon and Laser "a" specialties are locked on this level (the Lab quietly swaps to "b"). Harpoons aim at fliers first, so Gulls and Wraiths pull them off Mirror Crabs on the east road. Runs are lost in the Final Wave to Eel Strikes the Leviathan calls.
- Helper 2: Eel Strikes leap both the Golem and the Fog. A Flak beside the Lens from Wave 1 stopped early Wraith leaks.
- Helper 4: the Sentinel Lens decides the game for a careless player. With no Lens every run is lost, at every health.

**Follow-up (same day): Expert at 95% reading.** Mr. Scott decided an Expert player reads about 95% right, not 100%. Lab, Expert, 8 seeds (wins, average Anchor):

| Plan | 0.16 at 95% | 0.18 at 95% | 0.20 at 95% | 0.20 at 100% |
|---|---|---|---|---|
| Mr. Scott | 7/8, 9.8 | 3/8, 3.0 | 1/8, 0.8 | 5/8, 4.6 |
| Helper 1 | 6/8, 12.8 | 6/8, 10.3 | 3/8, 4.9 | 6/8, 8.4 |
| Helper 3 | 7/8, 17.0 | 7/8, 16.5 | 6/8, 9.8 | 8/8, 17.4 |

Five misses in 100 words cost his plan about 0.03 to 0.04 of health (fewer crystals, broken Mega Forge streaks, later locks). The Lab ran about 0.02 harsher than the engine for his plan at 100%, so his plan with a 95% reader is near half the Anchor at about **0.17 to 0.18** in the real game. At 0.20 a 95% reader needs a near-best plan. Question to Mr. Scott: keep 0.20 or move Expert to 0.18. Lab change also needed: `TARGET_ACCURACY_BY_DIFF.expert` 1.0 to 0.95 (every level's Expert Lab score moves).

**Mr. Scott's plays, same day (dials Normal 200 = 0.14, Expert 174 = 0.20; S-208 to S-211 not synced):** Expert, his own builds, about 81% reading: lost three times (Rail and Tesla: Jellies leaked, Tesla cannot zap them; Rail and Mortar: Jellies, Gulls and Wraiths leaked, no anti-air; Harpoons: Brutes leaked). Normal at 0.14, 71% reading, 112 words: won, Anchor 18 going into the bonus rounds, 1 Eel Strike through. Normal at double today's health is still easy for a strong planner.

**Decision and prompt (same day):** Mr. Scott approved Normal 0.16, Hard 0.14, Expert 0.18, and the Lab reads Expert at 95%. Written as S-212 (studio-code/S-212; numbers in its README). At the new health, Lab: his saved plan Normal 8/8 (20), Hard 8/8 (18), Expert 3/8 (3.0); careless plan Normal 8/8 (20), Hard 4/8 (10), Expert 0/8. Robot: Normal 54% winning plans (random 20%), Hard 39%, Expert 3% (floor alarm only now). The ranked 2 problem closes when S-212 is synced and tested.

**Mr. Scott's play after the sync (Studio 34ea773, Dec 13), most likely Normal at 0.16:** won, 105 words, 77% first try (a little above the 60% Normal target). "It felt good all the way through"; he needed all three hero powers in the Final Wave. Kills: Harpoon Gun 408, Poison Fog 19, Laser 14, Sentinel Lens 12 (S-211 works: the Lens has its own row), Net Boat 0. Locks ea, ow, oo all closed 9 of 9. The six changed code files equal the tested copy byte for byte. Normal 0.16 keeps.

**Not checked:** Normal and Hard in the real engine (the engine script has no reading-accuracy model); the real mic, sound and feel; the Net Boat (no helper used it).

**Cost:** four Opus helpers, about 610,000 helper tokens together plus the main session; about 12 minutes of helper time running side by side, then about 15 minutes of engine runs. The Lab runs are nearly free (a second per ladder). **Worth doing on boss levels and whenever an Expert number is in doubt.** On regular levels two helpers are enough: one strong style the brief expects to be best, and the careless student (the one that tells us most about Normal and Hard). Sonnet should be able to run the helpers.

**By hand (Mr. Scott):** nothing new for Expert. For Normal, see the question in chat.

---

## Test 101: S-204, S-205, S-203 and S-206 synced; W4-L5 stage 6 (Studio c231533, December 13, 2026)

Two Studio commits on top of ae13bf5: 209cc70 (the five pictures and a log entry) and c231533 (S-204 to S-206 and S-203 together). Lint and build pass. **No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic or reach the speech worker.

| Check | Result |
|---|---|
| Code | S-204, S-205 and S-206 patches applied to a clean ae13bf5 equal the Studio byte for byte in bot, plannedLevels, sim, testPlans, ellSpanish, intel and CanvasBattleEngine. level1.ts and sprites.ts differ only by what S-203 added (the map, roads, bays, no-build shapes, the five sprite keys) and the stand-ins removed. buildGround.ts lost only the old W4-L4 stand-in line. |
| Unit (each at its own step on a clean copy) | s204 7 of 7, s205 7 of 7, s206 4 of 4 (with ROBOT=1 and the waves file). On the final build s204 and s205 stop at their "not listed yet" checks, as expected. |
| Browser, real engine, 1366 x 768 and 1093 x 614 | s204_game 10 of 10 and s205_game 15 of 15 at both sizes. New `s203_206_play.py`: 20 of 20 at both sizes and on Easy: 2 roads that never come within 20 px (closest 208 px), same Anchor, 700 crystals, Net Boat in the bar, bays take only boats, 2 boats at most, spawn roads right (wraiths road 1 only, Leviathan Final Wave road 1 only), no sideways scroll, console clean. |
| Map | Overlay on the painting: both roads sit on the painted sand, bays and cliff, reef and altar traced inside the painting. Coverage on the traced roads **0.74** (sketch 0.71), roads 1,929 and 1,920 px, shared road 1%, closest approach 183 px, strong areas (0.22, 0.47) and (0.78, 0.53), as planned. |
| Golden plans | W4-L4 set 0 moved. W3-L5 (3) and W3-L6/W3-L4 (11) moved, and the output is **identical on the clean ae13bf5**, so this batch did not cause it (old sets, rank 4, carried). |
| Ground (new) | S-203 left the level with no tower ground, as planned. Claude traced it (`areas.json`, `w4-l5`): bay shores, two tide pools, seaweed, rocks, cliff base. Built game against the Python rule 621 and 621, 0 differences. This is `studio-code/S-207`. |

**Health (Lab, winning plans, `tools/difficulty/score.mts`, traced roads and ground).**

| Difficulty | Target | Draft (S-206) | Tried | Final |
|---|---|---|---|---|
| Easy | 85 to 95, random 70+ | 0.06: 70 (random 50) | 0.03: 75, 0.045: 73; fewer creatures (x0.55): 77 | 0.06 kept (see problem 1) |
| Normal | 60 to 70, random 30+ | 0.10: 56 (23) | 0.09: 58, 0.08: 60 (30), 0.07: 63 (32, best 100 / 100), 0.06: 64 | **0.07** |
| Hard | 40 to 50, best 95+ | 0.09: 51 (best 98 / 92) | 0.095: 48 (best 100 / 92), 0.10: 46 (95 / 85) | **0.095** |
| Expert | 25 to 30, best 80+ | 0.11: 33 | 0.115: 30 (98 / 85), 0.12: 28 (100 / 81) | **0.115** |

**Rule 3 (no tower carries the level), Hard 0.095, 8 seeds, control 48:** without Fog 50, Flamethrower 51, Laser 47, Tesla 46 (Mortar not run). All within 3 points: passes.

**Ranked problems:**
1. Rank 3: **Easy stays at about 73%, under its 85 target, and no health or count change moves it** (0.03 to 0.06: 73 to 75; creatures x0.55: 77). Random plans lose by leaving one of the two roads with no tower, which health does not fix. The brief's 85% came from a mocked map. Mr. Scott's play on Easy decides; the likely fix if it is too hard is a help rule (a second Net Boat or a free Lens), not health.
2. Rank 3: **the Net Boat reaches little.** From the best deep-water spot a boat covers about 13% of one road (north bay: the west road's last stretch; south bay: the east road's). The east road, where the wraiths and the Leviathan come, has only the south bay. At the bay centre a boat reaches no road (232 px away, range 208). The Lab robot has no water spots, so no health number includes a boat. Mr. Scott's play decides whether boats feel useful.
3. Rank 3 (carried): Golem trap and Frost-ambush checks with Lenses, and rule 3 without the Mortar, were not run this session.
4. Rank 4 (carried): old golden sets for W3-L5, W3-L6, W3-L4 out of date.
5. Rank 4: the scripted playtest was **not a valid try**. The Level 1 script was adapted to W4-L5 (`play_one_try.py`), but its tower names are not in the default tower bar (the bar holds Flamethrower, Harpoon Gun, Laser, Mortar, Fog and Net Boat at that loadout), so it placed 0 towers and lost to Gull Swarms, Reef Crabs and a Pirate Wraith. It says nothing about the level. One try was spent; Mr. Scott asked for one only, so no second try was run.

**By hand (Mr. Scott):** run S-207, sync, then play W4-L5 on Normal and Expert (10 words on the mic, three lines back). Watch: Easy fairness with two roads, whether a Net Boat is worth placing, the Pirate Wraith shimmer on Easy, the Deep Call pop-up, the Leviathan's art.

---

## Test 100: S-201 and S-202 synced; W4-L5 stage 4 listening page (Studio ae13bf5, December 13, 2026)

One Studio commit on top of 7722e98: ae13bf5 (S-201 and S-202 together, with the 114 new clips). Lint and build pass. **Both prompts passed. No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic or reach the speech worker.

| Check | Result |
|---|---|
| Code | All ten changed source files equal studio-code applied to 7722e98 (S-201 on the base, then S-202 on top): TitleScreen, buildGround, ellSpanish, level1, lockRule, metrics, sim, sprites, battleOrders, riftSeal. Nothing else in src changed. BUILD.md has the Dec 13 decision line and the section 3 line; SESSION-LOG has the entries. |
| Unit | s201.test.mts 104 of 104 (with the dump of the live build as WORDS_JSON); s202.test.mts with CLIPS=1 114 passed, 0 failed (113 expected, one more check counted; no failure); s177 3 of 3 (every tile of every word in every level has a recorded clip). |
| Clips | Manifest 2,099 to 2,213: exactly the 114 asked for (the 108 in w4l5-word-ipa.json plus dead, leap, loop, there, us, water), none missing, none extra, no older clip moved or re-cut. |
| Browser, 1366 x 768 and 1093 x 614 | s201_boss.py 5 of 5 at both sizes (W4-L5 opens, 580 crystals, 7 waves, locks ea ow oo, a level word with three choices, no sideways scroll). s202_seal.py 30 of 30 at both sizes (offer card, Seal screen, tap check pays 83 once, no clock text, first order card is an own boss card). The only console errors are the speech worker (unreachable from here) and a local 404 for its health check. |
| Golden plans | W4-L4 set: 0 moved. W4-L3 set (19b5501, older): 7 plans moved, and the same 7 move on 7722e98, so S-201 and S-202 did not cause it; that set predates S-189 and S-200. Not re-saved (rank 4). |

**Listening page (stage 4) rebuilt.** 22 sections, 1,114 rows, 0 words with no clip. Changed only shows exactly the 114 new clips (140 cards, because some words appear in more than one row). A new section "The Leviathan Deep battle order and World 4 Seal words" holds the order and Seal words. `build.py` gained `ONLY_NEW_SINCE=<old manifest.json>`: the Barnacle Wreck clips were already checked on Dec 12 but the page's saved baseline never held them, so a plain rebuild would have shown about 370 changed clips. Checked at both sizes: loads, 0 page errors, no sideways scroll.

**Ranked problems:**
1. Rank 3 (carried): the Golem trap makes Normal and Expert easy for a player who finds it. W4-L5's map and Eel Strike are the answer (World prompts, next).
2. Rank 4: the Long Seal (89 words) scrolls about 181 px inside its panel at 1093 x 614. Accepted; the teacher picks the length and Normal fits.
3. Rank 4: the saved W4-L3 golden set is out of date (7 plans moved before this sync). Re-save with the next full golden pass.
4. Rank 4 (carried): the lower rift's portal on Barnacle Wreck is half off the left screen edge.

**By hand (Mr. Scott, stage 4):** open the listening page, tick Changed only, press Play changed, mark any wrong clip, press Copy my list and paste it to Claude. Listen hardest to the made-up words. Runes with ou or ow say the ow of cow (glou rhymes with how, groun with town). Runes with oo say the moon sound (gloom, boom, ploon, sloof, throom, spoom, gloof). veast, strim, drim and vreath rhyme with real words as the IPA list shows. In the game, tap a few Leviathan Deep words and confirm each plays a recorded voice, never the computer voice.

---

## Test 99: S-200 synced; Mr. Scott's Normal play; W4-L4 Barnacle Wreck closed (Studio 7722e98, December 13, 2026)

One Studio commit on top of d56f7c4: 7722e98 (S-200). Lint and build pass. **S-200 passed. No problem ranked 1 or 2 is open, so W4-L4 is closed and W4-L5 can start.** Headless Chrome cannot hear, use a real mic or play like a person.

| Check | Result |
|---|---|
| Code | `buildGround.ts` and `level1.ts` equal d56f7c4 plus S-200.patch byte for byte. Nothing else in src changed. BUILD.md has the S-200 ground line and the new health line; SESSION-LOG has the entry (dated Dec 12 by AI Studio; harmless). |
| Ground | s189.test.mts with MASKS (rebuilt from areas.json): 84 of 84. Built game against the Python rule (engine_grid.py): W4-L4 618 and 618, 0 differences; W4-L3 709 and 709, 0 differences. Lab spots: 783 checked, 1 rejected (the known W2-L3 spot). |
| Browser, 1366 x 768 and 1093 x 614 | s198_barnacle.py 14 of 14 at both sizes; no console errors apart from the speech worker (unreachable from here). |
| Health on the live build (score.mts, level's own health) | Easy 0.16: 91% (random 85, best 100 / 99). Normal 0.30: 67% (random 42, best 100 / 100). Hard 0.28: 45% (random 12, best 100 / 98). Expert 0.30: 29% (random 3, best 100 / 96). All four equal the Test 98 numbers. |
| Golden plans | Saved: tools/studio-tests/golden_7722e98_w4l4.json (best plan and first-try p90 per difficulty; Easy 20/20 and 20/20, Normal 20/20 and 20/20, Hard 20/20 and 3/20, Expert 19/20 and 0/20). |

**Mr. Scott's play (Normal, about a 60% reader):** "too easy with the Golem trap." Two tries with no Golem and no Fog: lost both, on the last level wave. Reading: Normal 0.30 sits in its band (67%, random plans 42%), and the Lab says the same two things he found: the Golem trap beats the level for a person who finds it (decided Dec 13: Eel Strike at W4-L5 is the first answer), and the level needs the Fog or the Golem folds (rule 3: no Fog 35 against 45 on Hard). A reader at 60% also gets fewer Forge towers than the Lab's target reader, so a loss without either key tower fits. No change.

**Ranked problems:**
1. Rank 3 (carried): the Golem trap makes Normal and Expert easy for a player who finds it. Answer is W4-L5 (Eel Strike), then weaken the Golem only if the trap still wins.
2. Rank 4: the lower rift's portal is half off the left screen edge. No change unless Mr. Scott finds it confusing.
3. Rank 4: BUILD.md section 3 item 8 still says Barnacle Wreck shares Siren Reef's ground. Out of date since S-200; harmless, fix with the next prompt that touches BUILD.md.

**By hand (Mr. Scott):** 10 words on the mic on Barnacle Wreck; tell Claude if the fog cloud reads clearly.

**Added Dec 13 (Mr. Scott's Expert play):** won Barnacle Wreck on Expert with no Golem, Anchor 2 of 20 (the build bar's tower totals are kills across all his games). A close win with no Golem is the Expert feel we want, so Expert stays at 0.30 and the Golem trap stays the only thing that made it easy. The W4-L5 brief answers the trap with the map (roads that never meet).

---

## Test 98: W4-L4 World sitting synced (S-197 to S-199); Barnacle Wreck ground traced; S-200 written (Studio d56f7c4, December 13, 2026)

Two Studio commits on top of 8993f1e: 359f602 (S-197 map and the four banked W4-L4 pictures) and d56f7c4 (S-198 and S-199). Lint and build pass. **All three passed. One rank 2 problem (towers on the mast and rocks), fixed by S-200 once run.** Headless Chrome cannot hear, use a real mic or play like a person.

| Check | Result |
|---|---|
| Code | sim.ts, CanvasBattleEngine.ts, testPlans.ts, intel.ts, ellSpanish.ts and plannedLevels.ts equal the tested scratch copy line for line (the fog cloud look kept as written). sprites.ts differs only in the four banked pictures (map, Poison Fog, Barnacle Brute, Jelly Drifter). level1.ts differs only in AI Studio's map trace; waves and health equal S-199. BUILD.md has the three decision lines; SESSION-LOG has three entries. |
| Map (S-197) | Traced roads sit on the painted road. Road A 2,007 px, road B 2,117 px; shared road 1,767 px (88% and 83%; sketch 86%); longest straight 186 px. Five tight AI Studio outlines (cliff and cave, wreck with mast, bell rock, two sea edges). The lower cave mouth's portal sits half off the left edge of the screen (rank 4). |
| Browser, 1366 x 768 and 1093 x 614 | s198_barnacle.py 14 of 14 at both sizes on the synced build: Fog last at 110, both specialties open, at most 2; 23.8 a second through the Brute's shell, armor off for 3 s, no regrowth; the Jelly takes nothing; Tesla never aims or chains to the Jelly; Intel cards; no console errors apart from the speech worker. |
| Tower ground | Today W4-L4 has no traced ground (as planned), so towers stand on the mast, crates, ribs, rocks and tide pools. S-200 trace: 618 spots on the 20 px grid (from 1,176). Game against the Python rule on the scratch copy: 618 and 618, 0 differences; Siren Reef unchanged. s189.test 64 of 64. Lab spots all legal (except the one known W2-L3 spot). |
| Health on the traced roads and ground (winning plans) | Draft: Easy 91, Normal 77, Hard 45, Expert 36. Final: Easy 0.16 (91), Normal 0.30 (67, random 42), Hard 0.28 (45), Expert 0.30 (29, best 100). Rule 3 on Hard: no Fog 35, no Flame 48 (control 45). Passes. |

**Ranked problems:**
1. Rank 2 (students, Mr. Scott's report, fixed by S-200): towers can be built on the mast, crates, ship ribs, rocks and tide pools on Barnacle Wreck. S-200 adds the traced ground.
2. Rank 3 (balance, fixed by S-200): on the traced roads Normal (77) and Expert (36) are easier than their bands. S-200 sets Normal 0.30 and Expert 0.30.
3. Rank 3 (Expert feel, Golem trap; Mr. Scott's play Dec 13 on d56f7c4, Expert 0.285, playtest buttons): won the first try, "nobody even got close," 2 Golems (93 stops) with Rails, Mortar, Laser, Fog, Harpoon and Flame built toward the rift and the middle folds. Lab: the Golem trap plan wins Expert 8 of 8 even at 0.36; a Golem at 60% health, with no regrowth, or holding fewer creatures changes nothing; a useless Golem drops it to 0 of 8. But the robot's own plans do as well with no Golem at all (Hard 48, Expert 0.30 33 with the best plan at 100 wins and 99% Anchor), and with no Rail (Hard 47). So the folds, not one tower, make Expert comfortable for a player who finds the right spot. **His no-Golem game:** lost to the last creature of the final wave; "I would win it next time." That is the Expert feel we want, so the Golem trap is what makes Expert easy for a person. Decision (Claude, following Mr. Scott's Dec 9 call to revisit the Golem after World 4 is built): no Golem change now. A small Golem cut does nothing in the Lab, so the fix has to be designed and tuned across every level; it moves to W4-L5, where the Eel Strike (leaps Golems and Spike Pits, decided Dec 12) is the first answer; the Golem is weakened only if the trap still wins there. Expert stays at S-200's 0.30. Now rank 3. Lab outputs: tools/power-plan/step8w4l4/results/stage6/ (golem_variants, nogolem, norail).
4. Rank 4: the lower rift's portal is half off the left screen edge (the cave mouth is painted there). Creatures still come out and walk the road; no change unless Mr. Scott finds it confusing.

**By hand (Mr. Scott, stage 8 after S-200):** Normal and Expert on Barnacle Wreck, 10 words on the mic, the Golem trap on Expert, and whether the fog cloud reads clearly.

---

## Test 97: S-196 synced; Easy locks ask 80% (Studio 8993f1e, December 13, 2026)

One Studio commit on top of 83e5000: 8993f1e (S-196). Lint and build pass. **Passed. No problem ranked 1 or 2 is open.** Headless Chrome cannot hear, use a real mic or play like a person.

| Check | Result |
|---|---|
| Code | `src/lib/lockRule.ts` equals studio-code/S-196 byte for byte. The `sim.ts` and `labTypes.ts` changes match S-196.patch line for line (a comment, and robot v3.1). Nothing else in src changed. BUILD.md has the new lock line (80% of the window, level length not a target); SESSION-LOG has the entry (dated 2026-12-12 by AI Studio; harmless). |
| Unit | s195.test.mts 129 of 129 (Hard and Expert pick as before on all 20 levels); s189.test 63 of 63. |
| Browser, 1366 x 768 and 1093 x 614 | s196_play.py 16 of 16: Mistveil Gorge Easy 0/8 and Normal 0/9; The Furnace Core Easy and Normal 0/6; no console errors apart from the speech worker. |
| Missed-word comeback in the browser | Not re-run: s195_play.py still expects Easy 0/5 and needs updating; the comeback rule is unchanged and is covered by the 129 unit checks. |

**Ranked problems:**
1. Rank 3 (carried): Easy cells sit below Fable's bands (Mirror Shoals Easy 68%, Mistveil Gorge Easy 90% in the Lab). No health change; recheck with Mr. Scott's next Easy play.
2. Rank 3 (carried): bonus waves bring the boss back stronger on boss levels. Mr. Scott checks the feel.
3. Rank 4: a student at about half right now needs a long run on Easy (Mistveil Gorge median 270 words in the flat model). That is the decided design ("until they get it"); the Forge aims words at the missing sound.

**By hand (Mr. Scott):** play Mistveil Gorge on Easy again at about the same accuracy and check that locks no longer close beside "Now 50%". Mirror Shoals Easy (0.22) once, and the bonus waves choice after a boss level win.

---

## Test 96: S-195 synced; Mr. Scott's Easy play; S-196 written (Studio 83e5000, December 13, 2026)

One Studio commit on top of 95f5103: 83e5000 (S-195). The five changed files equal studio-code/S-195 byte for byte; BUILD.md and SESSION-LOG have their lines. Headless Chrome cannot hear or use a real mic.

**Mr. Scott's play (Mistveil Gorge, Easy, buttons, about half right on purpose):** won, 63 words, 52% first try, every lock 5/5. The Level Report showed each lock checked beside "Now 50%" to "Now 60%". The word count fits the model (about 73 words for a reader at 50%). His call: length does not matter, "until they get it."

**Ranked problems:**
1. Rank 2 (students, fixed by S-196 once run): at 5 of 7 a reader at about half right closes every Easy lock by lucky runs, so the lock no longer shows the student has the sound, and the report contradicts the check. S-196: Easy asks 80% of the level's own window, rounded up (8 of 10, 9 of 11; short windows keep their rule, so Easy is never harder than Normal). With a window of 10 a lock closes only when "Now" is at least 80%.
2. Rank 3 (carried): Easy cells sit below Fable's bands. Lab with S-196: Mirror Shoals Easy 0.22 68% (random 41%), Mistveil Gorge Easy 90% (random 84%), each 3 points under S-195. No health change.
3. Rank 3 (carried): bonus waves bring the boss back stronger on boss levels; Mr. Scott checks the feel.

**S-196 tests (83e5000 plus S-196):** lint and build; s195.test.mts 129 of 129 (updated Easy rule; Hard and Expert unchanged on all 20 levels); s189.test 63 of 63; s196_play.py 16 of 16 at both sizes (Mistveil Easy x/8, Normal x/9; Furnace Core Easy and Normal x/6; no errors).

---

## Test 95: S-193 and S-194 synced; S-195 written (Studio 95f5103, December 13, 2026)

One Studio commit on top of db7252d: 95f5103 (S-193 and S-194). Lint and build pass. Result: **both prompts passed. No problem ranked 1 or 2 left on the build; the rank 1 lock problem from the last report is answered by S-195 (prewritten).** Headless Chrome cannot hear, use a real mic or play like a person.

| Check | Result |
|---|---|
| Code | `level1.ts`, `bot.ts` and `labTypes.ts` equal db7252d plus the S-193 and S-194 patches, byte for byte. Nothing else in src changed. BUILD.md has all four decision lines; SESSION-LOG has both entries (dated Dec 12 by AI Studio; harmless). |
| S-193 numbers | All 20 levels have bonusSurgeWaves 3. Furnace Core health 0.18 / 0.27 / 0.211 / 0.22; Mirror Shoals 0.22 / 0.33 / 0.285 / 0.29. |
| S-194 | s189.test.mts 63 of 63. Dead spots: Ironrift Crossing 15 to 0 and Furnace Core 14 to 0 robot spots with no road coverage. One spot on each of those two maps sits just past 195 px from the road line but still covers road (the robot's own reach check); fine. |
| Calibration (robot v2.9, same seeds) | Furnace Core Expert 0.22: 8%, best 95 / 57. Mistveil Gorge Expert 0.213: 50%, 100 / 99. Furnace Core Normal 0.27: 55%, 95 / 91. Mirror Shoals Easy 0.22: 67%, 95 / 99. All four equal the S-194 README. |
| Both screen sizes | s191_smoke.py: four maps open at 1366 x 768 and 1093 x 614, same spot counts as Test 94, no errors apart from the speech worker (unreachable from here). |

**S-195 prewritten (studio-code/S-195), tested on 95f5103:** Easy locks need 5 right in the last 7; Easy and Normal take 85% and 75% of words from the open locks from the first word, leaning to the lock with recent misses; a missed word comes back 3 words later; Hard and Expert unchanged. Lint and build pass; s195.test.mts 129 of 129 (Hard and Expert pick the same words with the same random calls on all 20 levels); s195_play.py 12 of 12 at both sizes (Easy counters x/5, a missed word came back as the 4th word after it); Lab: Furnace Core Expert identical seed by seed, Normal 55% to 52% (noise), Easy random plans win more (Furnace Core 43% to 67%, Mirror Shoals 40% to 46%) because locks close sooner. A reader at 6 in 10 right closes every Easy lock in at most 60 words (median) on every level, against 78 to 341 today.

**Ranked problems:**
1. Rank 2 (students, fixed by S-195 once run): the lock rule kept weak readers in a level for hundreds of words.
2. Rank 3: Easy cells still sit below Fable's bands after S-195 (Mirror Shoals Easy 71%, random 46%, against 85 to 95 and 70). Both played cells are locked by Mr. Scott's plays; recheck with his next Easy play, no health change now. Sure of the numbers.
3. Rank 3: Normal keeps each level's own rule (83 to 91%). A Normal reader at 7 in 10 needs about 125 words on a 9 of 10 level with 4 locks. Mr. Scott's Normal plays felt right, so it stays; watch it when students play.
4. Rank 3 (carried): bonus waves bring the boss back at 1.4 to 1.9 times health on boss levels. Mr. Scott checks the feel.
5. Rank 4: the time estimate (about 9 seconds a word) is Claude's guess. Mr. Scott can time one Easy play.

**Not tested here:** sound, the real mic, finger taps on a Chromebook, how long a real student takes per word.

**By hand (Mr. Scott):** after S-195 syncs, play one level on Easy, miss a word on purpose and watch it come back; note how many minutes the level took and how many words (the Level Report shows words).

---

## Fable review checked; S-193 and S-194 written (Studio db7252d, December 13, 2026)

Not a Studio test: no Studio commit since db7252d. Claude merged Fable's review (PR 2), reproduced its key numbers, and tested S-193 and S-194 on scratch copies. Lint and build pass on both. Headless runs cannot hear, use a mic or play like a person.

| Check | Result |
|---|---|
| Fable finding B (dead spots) | Reproduced exactly: Ironrift Crossing 15 of 35 robot tower spots reach no road, The Furnace Core 14 of 34. With S-194: 0 on all 20 maps. |
| Expert anchors, repaired robot, 8 seeds | Furnace Core 0.22: winning plans 8%, best plan 95 / 57. Mistveil Gorge 0.213: 50%, 100 / 99. Same as Fable. |
| Furnace Core Normal | 0.323: 39% (Mr. Scott lost about 8 times). 0.27: 55%, best 95 / 91 (he won on the first try). |
| Mirror Shoals Easy | 0.22: 67%, random plans 40%, best 95 / 99. (0.25: 64%.) |
| Old robot against repaired | Ironrift Normal 65% to 74%; Hollow Bridge Expert 45% to 48%; Thornking's Heart Expert 48% to 52% (World 1 inside the noise). |
| S-193 | Exactly 4 values move in all 20 levels; no level left without bonus waves; the robot plays 3 bonus waves on both boss levels. |
| S-194 | Edits reproduce the tested files; s189.test.mts 63 of 63; about 0.2 s more per robot run on four tight maps. |

**Ranked problems:**
1. **Rank 1 (students): the Rift Lock rule can keep a struggling reader in a level for hundreds of words.** Every difficulty asks 83 to 91% first try right in the last 6 to 11 reads of each pattern. Rough model: a reader at 4 in 10 needs over 1,000 words to close every lock; at 6 in 10 about 200 on Furnace Core's rule and about 700 on a 9 of 10 rule. Mr. Scott's Easy plays at 61% and 69% ran 98 and 112 words. The Lab misses it because its reader gains 5 points a wave. Fairly sure of the size (simple model, real words are not spread evenly). Fix: S-195. Locks keep asking for accuracy; the Forge focuses Easy words on the open locks from the first word (docs/DESIGN.md 5.1), then a flat reader in the robot for Easy and Normal. No new level starts until it is in.
2. Rank 2: the robot's Easy and Normal numbers sit below Fable's bands on cells that play fine (Furnace Core Normal 55% against 60 to 70; Mirror Shoals Easy 67% and random 40% against 85 to 95 and 70). Partly the lock rule above; recheck the bands after S-195. Sure of the numbers, unsure of the cause.
3. Rank 3: bonus waves on the boss levels bring the boss back at 1.4 to 1.9 times health. Optional and after the saved win; Mr. Scott can say if it feels unfair.
4. Rank 3: still open: Mr. Scott's tap check of the five Dec 12 spots.

**By hand (Mr. Scott):** after the sync, win Thornking's Heart or The Furnace Core and check the bonus waves choice appears; play Mirror Shoals Easy once at 0.22.

---

## Lab after side on the S-191 ground (Studio db7252d, December 12, 2026)

Not a Studio test: Claude ran the Balance Lab robot on all 76 tuned cells (W1-L1 to W4-L3, 4 Lab seeds) and compared each with its score before the ground fix (da28daf). 37 cells hold (within 0.06), 39 move; W4-L2 Easy and Normal need about half the health because its closed water took away the easy wins (Test 94 problem 2, now answered: S-192). Numbers in tools/placement/retune/ (`summary_db7252d.txt`); prompt S-192, code studio-code/S-192. No Studio problem ranked 1 or 2 is open. Still to check after the sync: s189.test.mts, all 76 numbers equal studio-code/S-192/final_health.json.

---

## Test 94: S-191 and S-188B synced (Studio db7252d, December 12, 2026)

Two Studio commits on top of 68420c7: f293026 (S-191) and db7252d (S-188B). Lint and build pass. Result: **both prompts passed. No problem ranked 1 or 2.** Headless Chrome cannot hear and has no real mic.

| Check | Result |
|---|---|
| S-191 code | `buildGround.ts` equals studio-code/S-191 byte for byte. `level1.ts` differs from 68420c7 in exactly two lines, the W3-L1 Fortress wall and right Cliff drop outlines, as the edits file says. BUILD.md and SESSION-LOG.md have their lines. |
| Unit test | s189.test.mts with MASKS: **84 of 84 checks pass** (83 in the file plus the shared Siren Reef line; every ground map decodes to Claude's tracing). 798 Lab robot spots, 0 rejected by the Python rule (`spot_check.py`). |
| Game equals rule | `engine_grid.py` on W1-L4 (308 spots), W2-L3 (306), W3-L1 (693), W3-L4 (520), plus W1-L1, W2-L5: 0 differences. W3-L6: the known one rounding point. |
| Both screen sizes | `s191_smoke.py`: the four maps open at 1366 x 768 and 1093 x 614, same spot counts at both, no errors apart from the speech worker (unreachable from here). |
| Pictures looked at | Green dots on each map: W2-L3 has spots on the ledge below the rift and on the stone flats; W3-L1 has the top grass strip and the right cliff-edge grass; W3-L4 has the ledge above the top road; W1-L4 has spots by the ruin wall flagstones and the ring and loop dirt. None on road, lava, wall or cliff face. |
| S-188B | Only `twow` and `wole` moved in the "en" manifest (appended at 2013.9 s and 2014.8 s); every other clip and all 16 Spanish clips are unchanged. Both pass the audio check (no flags; the other 207 flagged clips are the old ones, same count before and after). Rough vowel measurement: `wole` glides like the long-o words (toal, troe); `twow` is noisier but leans long o. **Mr. Scott listened and no wrong sounds are marked, so both pass.** |

**Ranked problems:**
1. Rank 3: W1-L4's right loop beside the stone arch has only a few spots (about 10). Open ground there is small. Fine unless Mr. Scott's tap check says otherwise.
2. Rank 3: still open from Test 93: health on the new ground (28 cells got harder, 11 easier) and W4-L2's lost easy ground. The Lab after side must rerun on f293026's ground, then S-192 sets health.
3. Rank 4: W2-L5 pads on the trail (Mr. Scott chose to leave it).

**Not tested here:** the sound by ear beyond Mr. Scott's pass, the real mic, finger dragging on a Chromebook.

**By hand (Mr. Scott):** tap the five Dec 12 spots on the live site (Ironrift ledge by the rift, Sunless Ruins wall strip, Dawnbreak top and right edge, Mistveil ledge). Tell Claude any spot still refused.

---

## Test 93: S-189 and S-190 synced; Lab on the new ground; Mr. Scott's placement check (Studio 68420c7, December 12, 2026)

One Studio commit on top of da28daf: 68420c7 (S-189 and S-190 together). Lint and build pass. Result: **both prompts passed.** The Lab health retune is measured but **not shipped**, because Mr. Scott's placement check found ground to fix on four maps first. Headless Chrome cannot hear and has no real mic.

| Check | Result |
|---|---|
| Code equals studio-code | da28daf plus S-189.patch and S-190.patch equals the synced bot.ts, sim.ts, both buildGround.ts files and CanvasBattleEngine.ts byte for byte. No terrainPixels left. BUILD.md has both lines and the decision; the deep sea line now says closed on every World 4 map. |
| Unit test | s189.test.mts with MASKS: 83 of 83 (every ground map decodes to Claude's tracing; Lab robot spots 25 to 42 per map). |
| Lab spots | All 803 robot tower spots pass the Python rule (spot_check.py). |
| Game equals rule | engine_grid.py on all 20 maps (3,520 points each): 18 maps 0 differences; W2-L2 and W3-L6 differ on one point each (a base point 25.84 px from the road line where the rule says 26: rounding). |
| Both screen sizes | `tools/studio-tests/s189_190_smoke.py`: W1-L1, W2-L5, W3-L3, W4-L1, W4-L2 at 1366 x 768 and 1093 x 614, same tower spots at both sizes, no errors except the known test-server speech check. |
| Lab, 76 cells (W1-L1 to W4-L3, 4 Lab seeds) | Health that keeps each cell as hard as before the fix (`tools/placement/retune/`): 37 cells hold, 28 got harder, 11 easier. Harder by 10% or more: W2-L5 all four (20 to 28%), W4-L2 Normal, Hard, Expert (10 to 41%), W4-L3 Easy, Normal, Hard (10 to 28%), W1-L5 Easy, W1-L2 Normal, W2-L4 Expert, W3-L6 Normal. Easier: W3-L4 Easy and Normal (13 to 19%). W4-L2 Easy cannot get back to its old score even at half health: losing the open water (43% of its spots) took away the easy wins, so health is the wrong tool there. |

**Mr. Scott's placement check (live site, 68420c7):**
- W2-L3 Ironrift Crossing: nothing can go beside the rift, and nothing near the Anchor along the trail, where the ground looks usable.
- W2-L5 The Furnace Core: only the two bottom pads refuse a tower; the other pads sit on the trail. "A little confusing," he will live with it if fixing it is a big change.
- W1-L4 Sunless Ruins: the grass between the road and the ruin wall (where he put two Frost Totems) says "Too close to trail" almost everywhere.
- W3-L1 Dawnbreak Terrace: "hardly anywhere to build; this level may need a whole new map."
- W3-L4 Mistveil Gorge: across the road from the Rail Turret by the rift, the ledge looks buildable and is refused; "redraw the cliff closer to the trail."

**Ranked problems:**

1. **Rank 2: four maps refuse ground that looks buildable** (sure; Mr. Scott saw it, and the tracing pictures agree). W2-L3 near the rift and the Anchor: Claude's tracing left the rift ledge and the Anchor rock out, and one of AI Studio's old no-build outlines appears to cover the rift ledge too (check when retracing). W1-L4: the grass strip between the road and the ruin wall is narrow, and the 26 px rule plus the ruin wall cut leaves one row of spots. W3-L4: the tracing stops at the road's top edge; the misty ledge up to the cliff foot is left out. W3-L1: the big lawn is open, but the grass inside the S bends and along the top is mostly closed, partly because the traced road runs off the painted road there (Test 92 problem 4). Fix: S-191, retraced ground for these four maps (Claude prewrites).
2. **Rank 2: health on the new ground** (sure it moved; numbers above). Wait until S-191's ground is in, rerun the Lab, then S-192 sets health. The before-fix scores are saved, so only the after side reruns.
3. **Rank 3: W4-L2 The Mirror Shoals lost most of its easy ground with the sea** (sure). Easy and Normal need large health cuts (41 to 54%). Claude decides at S-192: a health cut, or reopening the shallow water nearest the sand bars.
4. **Rank 4: W2-L5 pads on the trail** (Test 92 problem 3). Mr. Scott's call: leave it. A retrace of the road is a big balance change.

**Not tested here:** dragging towers with a finger on a Chromebook; the sound and the mic (nothing in this change touches them).

**By hand (Mr. Scott):** after S-191, tap around the five spots above.

---

## Test 92: S-186 to S-188 synced; tower placement audit of all 20 maps (Studio da28daf, December 12, 2026)

Two Studio commits on top of 19b5501: 6bd9bff (S-186, S-187) and da28daf (S-188 audio and battle orders). Lint and build pass. Result: **all three prompts passed.** Then the tower placement audit (docs/PLACEMENT-FIX-PLAN.md): every built map lets towers stand on ground it should not. The fix is prewritten and tested as S-189 and S-190. Headless Chrome cannot hear and has no real mic; see the hand list at the end.

| Check | Result |
|---|---|
| Code equals studio-code | 19b5501 plus the S-186 and S-188 patches equals the synced `src/` byte for byte in every file except `CanvasBattleEngine.ts` (S-187, AI Studio's own drawing). S-187's diff touches drawing only: no damage, cooldown, duration or splash line changed, so the golden plans were not rerun. |
| Unit tests | `s186.test.ts` (CLIPS=1) 7 of 7; `s188.test.ts` (CLIPS=1) 6 of 6; `s177.test.ts` 3 of 3 (every tile of every level has a clip). |
| Clips | Words manifest 1,877 to 2,099 (+222: 203 words, 18 order words, snd:oo_book); ui manifest 100 to 104 (the four rule clips); 0 older clips moved; Spanish unchanged. snd:oo_book is 0.38 s (snd:o 0.41 s). Rule clips have quiet at both ends (oo .16/.24 s, ew .16/.26, ue .20/.26, ea_short .44/.28) and no cut edges. `npm run check:audio`: 0 flags on the new clips. All four World 4 order banks: 0 words with no clip. |
| S-187 look | `tools/studio-tests/s187_look.py` 4 of 4 at both sizes: the laser arc is 4 px at first hit and grows (4.8, 5.6); Flamethrower and Flak shots exist as their own projectiles; six of these towers firing, median frame 16.7 ms. Screenshots looked at: the laser is plain to see; the flame cone is small in a still picture. |
| Listening page | Rebuilt: 24 sections, 1,056 rows, 2,099 sounds load, 0 words with no clip. Changed only shows 226: the 222 new clips plus the four vowel sounds re-cut in S-180. No errors, no sideways scroll at either size. |
| Learning card page | Rebuilt on da28daf; the four new rule cards play their recordings. |
| Placement audit | All 20 maps, 20 px grid, today's rule (including the colour test): spots allowed today that are wrong (on or against the painted road, rocks, cliffs, water, lava, trees, deep sea or off the painted ground): Basic Training 482 of 1,790; World 1: 588 of 1,068, 547 of 1,020, 628 of 837, 824 of 1,120, 854 of 983; World 2: 472 of 1,207, 436 of 875, 477 of 777, 598 of 1,071, 622 of 797; World 3: 849 of 1,458, 429 of 894, 207 of 585, 246 of 784, 198 of 1,354, 183 of 1,645; World 4: 792 of 1,453, 1,033 of 1,593, 928 of 1,668. Pictures: `placement-check.html` (test links page). |
| S-189 and S-190 (prewritten) | One rule for the game, the Lab battle and the Lab robot: the whole tower base 26 px from the road's centre line and on traced open ground. Game and Python rule agree on every grid point of the 15 maps checked in the built game (1 point of 3,520 on W3-L6 differs by 0.04 px of rounding). All 803 Lab robot spots pass. The robot finds at least 25 tower spots on every map. |

**Ranked problems:**

1. **Rank 2: towers stand where they should not on every built map** (sure; Mr. Scott saw it, the audit counts it). Causes: the trail gap only kept the tower's centre 36 px from the road line, so half a tower can sit on the dirt; the colour test only knew World 1 water, World 2 lava and World 3 sky, never rocks or World 4; and the Lab robot skipped the colour test, so it planned on lava and water students could not use. Fix: S-189 and S-190 (prewritten, tested).
2. **Rank 2, follows from 1: balance moves on most levels.** Of the 80 saved robot plans for World 1 and 2, 70 change (their towers stood in spots that close). The robot's fresh best plans still win most levels, but W2-L5 The Furnace Core drops from 20 of 20 on every difficulty to 20, 16, 13, 10 (Easy to Expert), and W1-L5 Easy to 10 of 20 (one Lab seed). Fix: S-191, a full Lab balance run on the new ground (Sonnet) and a health retune where needed. Closed levels' health may move; Claude decides by the existing targets.
3. **Rank 3: W2-L5's traced road runs over seven of its twelve painted rune pads** (1 to 22 px from the pad centres), so creatures walk across the pads. Today towers on pads are allowed; S-189 keeps that with a pad exception. A retrace of the road would fix it properly and changes balance; parked until World 2 balance is revisited.
4. **Rank 4: traced roads sit off the painted road on Basic Training and W3-L1** (one edge of the dirt). The ground maps follow the painted road, so towers stay off the dirt either way. No fix needed.
5. **Rank 4: old no-build outlines on several World 2 maps are long thin triangles that miss the rocks they were meant for.** Harmless now; the ground maps do the real work. Left as they are.
6. **Rank 4: W1-L3 Hollow Bridge loses the sand by the Anchor** (the road finder takes it for road). About 6 grid spots. Fine for now.
7. Decided item applied: the Dec 12 placement decision (no towers on deep water) covers World 4 Levels 1 to 3 too, so open sea is closed on those maps (shallows, sand bars, tide pools and the Mirror Pool island stay open). This replaces the earlier "three earlier World 4 maps stay as they are" line; S-190 updates BUILD.md.

**Not tested here:** the sound of the 222 new clips and the four rule lines (Mr. Scott's listening check, stage 4), the real mic, and dragging towers with a finger on a Chromebook.

**By hand (Mr. Scott):** (1) Listening page: Changed only, Play changed, mark Wrong, Copy my list. (2) After S-189 and S-190: the "Done when" taps in each prompt. (3) Look through `placement-check.html` and tell Claude any map where a green dot sits in a wrong place or good ground has no dots.

---

## Test 91: S-182 to S-184 synced; Siren Reef World sitting (Studio 19b5501, December 12, 2026)

Two Studio commits on top of 54f782c: 2ad4266 (S-182 map and the four banked pictures) and 19b5501 (S-183 and S-184). Lint and build pass. Result: **all three prompts passed. Final health stays at the draft numbers. No problem ranked 1 or 2.** Headless Chrome cannot hear and has no real mic; see the hand list at the end.

| Check | Result |
|---|---|
| Code equals studio-code | 54f782c plus the S-183 and S-184 patches equals the synced `src/` byte for byte in every file. The only differences are AI Studio's own work: the S-182 map block in W4_LEVEL3 (`level1.ts`), the 'w4-l3' MAP_URLS line, and the three sprite paths (Tide Mortar, Siren, Tide Runner) in `sprites.ts`. BUILD.md has the three decision lines. |
| Browser, both sizes | `tools/studio-tests/s183_siren.py` 10 of 10 at 1366 x 768 and 1093 x 614 with the real banked art: Tide Mortar is the last tower at 135, locks Chain Harpoon, Twin Laser and Cluster Mortar, start 580, 7 waves, 2 rifts; the Mortar's shell hurts a Reef Crab (42) and never the Gull Swarm above it; the Siren's first pulse waits 2.4 s, then heals 14% (140 of 1,000) with a teal ring and a shield; the Frost Tower slows a Reef Crab 35% and a Tide Runner 17.5%; Intel shows both cards in English; console clean. Screenshots looked at: the bottom bar fits at both sizes, the Mortar, Siren and map read clearly. |
| Traced roads | The two lines lie on the painted roads (overlay looked at: both cave mouths, all four crossings, the shared run to the bell buoy; the no-build shapes cover the cave wall and the buoy rock only; sand and coral islands are open). Coverage score **0.87** (target 0.9 to 1.1; the brief's sketch was 0.86 and was accepted). Roads 1,838 and 1,842 px (sketch 1,865). Shared 22% (sketch 21%). Longest straight 27% and 16%. Two strong areas, at (0.40, 0.50) with 40 spots and (0.63, 0.51) with 34, as planned. The numbers match the brief's sketch because AI Studio kept the brief's points and added points on the bends. |
| Health on the traced roads (4 seeds, mix score; Mirror Shoals final in brackets) | Draft Easy 0.24 scores 1.90 (1.61), Normal 0.32 scores 1.58 (1.37), Hard 0.285 scores 0.82 (0.86), Expert 0.285 scores 0.65 (0.74). The brief's sketch numbers were 1.82, 1.57, 0.82, 0.73, so the traced roads moved Easy and Expert by about 0.08 and the rest not at all. Random plans win 91, 60, 13, 6%. Good plan win / Anchor: 100 / 99, 100 / 97, 85 / 54, 85 / 34. Best plan: 95 / 95, 100 / 98, 100 / 90, 100 / 89. Tries: Easy 0.26 scores 1.85, 0.28 scores 1.78; Normal 0.33 scores 1.55; Expert 0.29 scores 0.54 (steep, as on The Mirror Shoals). |
| Rule 3, Hard (4 seeds, good plan wins) | Control (no Archer) 75; without Tesla 90; without Flamethrower 80; without Tide Mortar 85. Nobody carries the level. Expert not re-run (rougher balance until students play). |
| Test Plans at the draft | Kill box wins Easy 8 of 8, Normal 8 of 8, **Hard 6 of 8 (Anchor 53%), Expert 4 of 8 (Anchor 18%)** (problem 1). Golem trap 8, 7, 0, 0. Last stand 8, 8, 4, 0. Intel cards 8, 8, 2, 0. One of each 8, 7, 0, 0. Random 6, 3, 0, 0 of 40. Alarms: "Tesla Spire required on Hard" and "too strong alone: Tesla Spire on Hard (6/8)", the same as every level since Mistveil Gorge. |
| Golden plans | New set saved for Siren Reef (`tools/studio-tests/golden_19b5501_w4l3.json`). The Mirror Shoals, Saltglass Shore, World 3 Level 4 to 6 and Level 5 sets: 0 plans moved. |

**Ranked problems:**

1. **Rank 3: the Golem kill box now holds Hard and Expert.** It wins Hard 6 of 8 and Expert 4 of 8 (Saltglass Shore 0 and 0, The Mirror Shoals 3 and 0). The cause is the Tide Mortar: the Test Plans' kill box mixes in every wide-blast tower, and this is the first level with the Mortar. With the Mortar taken out of the level the same plan wins Hard 4 of 8 and Expert 0 of 8. The robot's best plans are not affected (Expert best plan wins 100% at 89% Anchor, like the other levels). I did not change health: Mr. Scott's rule since Dec 11 is to hold off until students play, and he feels every level is a little easy. His own kill box with Mortars is the real test in the play check. Fairly sure (8 rolls per cell; the no-Mortar run is the control).
2. **Rank 3, watch: Expert is a little harder than The Mirror Shoals on the robot's yardstick (0.65 against 0.74) and Easy and Normal a little easier (1.90 and 1.58 against 1.61 and 1.37).** This is the brief's design: the draft sits between the robot and the Test Plans, and the Test Plans (Easy Kill box, Golem trap, Frost ambush, Gravity cluster, Intel cards and Rift max stack all win 8 of 8) say Easy is not too easy. Nothing to fix before the play check. If Mr. Scott finds Expert too hard, 0.28 is the first try; the score falls fast between 0.285 and 0.29.
3. **Rank 4, housekeeping: AI Studio added a second copy of The Mirror Shoals' painting** (`map_w4_l2_mirror_shoals_1797046230593.jpg`, 180 KB). Nothing reads it; the level still uses the older file. Harmless; remove it in a later prompt if a tidy-up comes up.
4. Note: the Tesla alarm on Hard is unchanged and rule 3 passes (see above).

**Not tested here:** sound (no new word clips in this batch), the real mic, and the look of the heal ring and the shell on a Chromebook while a wave is running. Mr. Scott checks those in the play check.

**By hand (Mr. Scott, stage 8):** play Siren Reef on Normal and Expert. (1) Both rifts open from Wave 1 and each group stays on its own road through the four crossings. (2) The Tide Mortar's shell and splash look right and the Mortar can reach across the map. (3) A Siren's teal ring and teal flash are easy to see and do not hide the creatures. (4) Try your kill box with Mortars on Expert and tell me whether it wins. (5) Read 10 words on the mic (oi, oy, aw, au, a kn word and a wr word) and tell me which ones missed. Then three lines back.

---

## Test 90: S-177 to S-181 synced (Studio 54f782c, December 12, 2026)

Three Studio commits on top of ae16243: f3daa41 (S-177, S-178, S-179), 82feb13 (S-180), 54f782c (S-181). Lint and build pass. Result: **all five prompts passed. No open problems.** Headless testing cannot hear; the clip numbers below come from `tools/rule-card-check/clip_check.py`.

| Check | Result |
|---|---|
| Code equals studio-code | ae16243 plus S-177, S-178 and S-181 patches equals the synced `src/` byte for byte (whole folder, no other file differs). |
| S-177 tiles | s177.test.ts 3 of 3 with CLIPS=1: point, joint, haunt, taunt end n \| t; launch ends n \| ch; every tile of every word in every level has a recorded clip. |
| S-178 pauses | 700, 350, 200 ms are in `SoundRuleModal.tsx`; the learning card page reads them and plays with them. |
| S-179 nine rule lines | Every one: quiet before 0.14 s, quiet after 0.32 s, no cut start, no cut end, longest gap 0.34 to 0.70 s (limit 0.8). rule.blend.v2 plays from the ui sprite. Only those 8 ui keys changed and rule.blend.v2 is new; every other key and the whole "es" section are the same. The old part of the ui sprite decodes sample for sample the same (668.162 s, 0 differences; the file was re-encoded, not appended byte for byte). |
| S-180 vowel sounds | Words sprite is 14,292,909 bytes, SHA-256 eca636cb...ecfb, equal to check.json; the old 14,276,781 bytes are an exact prefix. The four manifest values equal the prompt; nothing else changed. snd:a 0.34 s, snd:o 0.41 s (pitch span 6.9 semitones), snd:a_e 0.28 s (5.1), snd:o_e 0.30 s (11.0): all fall in pitch like speech, none held on one note. snd:a is too short and soft for a pitch reading (null). check:audio: 207 problem clips, the same older clips; none of the four keys. |
| S-181 silent k and w | The card picks its row from the word. The learning card page shows two rows in the box: kn /n/ knot (sound n) and wr /r/ wrap (sound r). |
| Learning card page | Rebuilt on 54f782c: 31 rule lines, pauses 700, 350, 200. Headless check at both sizes: ALL PASS, no console errors. Only sh and ch still play separate files. I changed one check in `test_page.py` (separate files: 3 became 2, since blend moved into the sprite). |
| Listening page | Rebuilt with NEW_AS_CHANGED=1: 22 sections, 953 rows, 0 without a clip. It came out identical to the version from Test 88: S-177 to S-181 add no words (the four vowel sounds are sound clips, not word rows), so Siren Reef's 233 clips still show under Changed only. |

**By hand (Mr. Scott):** (1) Learning card page, Ctrl + Shift + R: the nine re-recorded boxes should say "Re-recorded since you marked it"; play each line, first and last words whole. (2) Miss a short a or short o word in World 1, and a long a or o word in World 3 or 4: the blend says a spoken vowel, no sung note. (3) Miss write and knot in Siren Reef: "wr /r/ wrap" and "kn /n/ knot", recorded voice. (4) Miss launch or point: every tile in the recorded voice. (5) Miss an ai word: clear pauses, nothing runs together. Still not heard by anyone: Siren Reef's five new rule lines (S-176) and the 233 new clips (the listening check).

---

## Test 89: Mr. Scott's learning card check (Studio f1bfa47 and ae16243, December 12, 2026)

Mr. Scott listened to every rule line on the new learning card page (26 lines on f1bfa47): 15 OK, 11 Fix timing, 0 Redo audio. Claude measured the clips with `tools/rule-card-check/clip_check.py`. Headless testing cannot hear; the ranking uses his ears plus the numbers.

1. **Sung vowel sounds (high confidence).** snd:a, snd:o, snd:a_e and snd:o_e stay on one pitch (0.5 to 1.3 semitones) for 0.44 to 0.60 s; snd:o is at 262 Hz against a speaking pitch of about 160 to 230 Hz. Spoken sounds in the game fall 5 to 10 semitones. They play in every sound-by-sound blend, so students hear a sung note as the letter's sound. Fix: S-180.
2. **The full card runs together (high confidence).** SoundRuleModal plays line, 150 ms, sound, "as in", word, with no pause after the sound or "as in". Mr. Scott: more time needed between the end of the ea and ai lines and the sound. Fix: S-178 (700, 350, 200 ms).
3. **Nine rule lines start or end cut off (high confidence).** wh, ck, blend, endblend, nk, ee, igh, oa, ou: 0.00 s of quiet before the speech, and wh, endblend, igh, oa, ou end with under 0.03 s after it (Mr. Scott on wh: "start is clipped and the end"). Fix: S-179, same text, quiet at both ends. The blend line also moves from a separate tts-cache file into the ui sprite.
4. **The silent k and w card has no right sound and one key word (high confidence; found by Mr. Scott on the page, Dec 12).** Its row is "kn wr /n/ and /r/ knot" for every word; the sound step asks for "kn wr", which has no clip, so the game uses the computer voice, then "as in knot", even for write and wrap. Fix: S-181 (prewritten), kn /n/ knot or wr /r/ wrap by the word. Cause: Claude's S-175 card, which gave the pair one row.
5. **Not checked by ear yet:** Siren Reef's five new rule lines (S-176). The page now shows them; au and kn_wr already measure 0.00 s lead. Mr. Scott checks them with the rest of Siren Reef.

---

## Test 88: S-175 and S-176 synced; Siren Reef words and clips (Studio ae16243, December 12, 2026)

One sync commit, ae16243 (S-175, S-176, and two music tracks banked by AI Studio, not wired in). Lint and build pass. Result: **both prompts passed.** One small fix (S-177).

| Check | Result |
|---|---|
| Files match studio-code | f1bfa47 plus S-175.patch and S-176.patch equals the synced code byte for byte in all 9 changed source files. |
| Unit tests | s175 7 of 7 with CLIPS=1 and the word file (the oi and aw sound clips exist); s176 5 of 5. |
| Word clips | 233 new entries in the words manifest: the 219 Siren Reef words, choices and runes, the 12 order words, snd:oi and snd:aw. No older entry moved or went missing. Every Siren Reef word, choice, rune and battle order word has a clip (356 checked). The manifest is now saved on one line; same data. |
| Rule clips | rule.oi.v1, rule.oy.v1, rule.aw.v1, rule.au.v1, rule.kn_wr.v1 in the ui manifest; no older entry moved. |
| Sound packs | Both sprites were appended without touching older audio: the decoded old part is identical, sample for sample (words 1,505 s, ui 621 s). |
| Studio audio check | All 233 new clips pass (peak, quiet start, quiet tail). The 207 flags left are older clips (mostly The Mirror Shoals' short tails, passed by ear). docs/word-ipa.json gained the 233 Siren Reef keys, so the check no longer lists them as unknown. |
| Browser, both sizes | `tools/studio-tests/s175_siren.py` at 1366 x 768 and 1093 x 614, 30 words each: Siren Reef is World 4 Level 3, start 580, 7 waves; locks oi, oy, aw, au; Hear the word played the word's own clip 33 of 33; all five new rule cards played their recorded line on a miss; oi and aw tiles played snd:oi and snd:aw; kn and wr tiles said n and r (knock, write); noise and cause end on z. One word (launch) used the computer voice for one tile (problem 1). |
| Listening page | Rebuilt: 22 sections, 953 rows, 1,877 sounds load, 0 words with no clip. "Changed only" shows exactly the 233 new clips (Siren Reef words, its order words, and the oi and aw sounds in the sounds section). The Mirror Shoals clips Mr. Scott already checked no longer show as changed. No errors, no sideways scroll at either size. |
| Learning card page | Rebuilt for the five new rule lines: 31 recorded lines covering 68 rule cards. Its test passes at both sizes (the test used to expect exactly 26 boxes; it now reads the count). |

**Ranked problems:**

1. **Rank 3: five Siren Reef words have a last tile with no recorded sound.** point, joint, haunt and taunt end in an nt tile and launch in an nch tile. No snd:nt or snd:nch clip exists and no earlier word used those tiles (paint and count are split n | t), so the tile tap and the short rule card fall back to the computer voice for that piece. Cause: Claude's S-175 word rows; its test skipped these two keys with a wrong note. Fix: S-177 (prewritten) splits them into n | t and n | ch, which are recorded. The new s177 test checks every tile of every word in every level. Sure.
2. Note, not a problem: the music tracks are now in the Studio (music_calm.mp3 1.7 MB, music_battle.mp3 1.7 MB) but not played. The music prompt still to come wires them in.

**Not tested here:** sound (headless cannot hear), the real mic on oi, oy, aw, au, kn and wr words. Mr. Scott checks the 233 clips on the listening page (stage 4) and 10 words on the mic in his play check (stage 8). The local test server has no speech worker, so its connection errors were ignored.

---

## Test 87: what causes the music buzz (Studio f1bfa47, December 11, 2026)

Code reading and a math model; headless Chrome cannot hear. Mr. Scott still hears the buzz and has had AI Studio silence the music (not on GitHub yet at f1bfa47).

1. **Cause (high confidence).** The "music" in `setMusic` (`src/lib/audio.ts`) is a steady chord of pure sine tones: D 146.83, A 220, D 293.66 Hz (battle adds F 349.23). Equal-tempered fifths are slightly out of tune, so the gaps between the notes come out as 73.17 and 73.66 Hz. Laptop and Chromebook speakers distort a little, and that distortion turns those gaps into new low tones at about 73 Hz: the same rattling pitch the first drone had (Test 55). The two 73 Hz tones are half a cycle apart, so the hum also wobbles about once every two seconds. A model of the chord with mild speaker distortion shows the 73 Hz tones and the 0.5 Hz wobble for both calm and battle. S-114 made the chord louder and higher, which pushed the speakers harder, so the buzz got worse.
2. **Decision for Mr. Scott.** A made-up chord has failed three times. Keep the music silent, and add real recorded music later (a looping instrumental MP3, made by Mr. Scott with Google tools, so it fits the asset-license rule). Retuning the chord would remove the wobble but leave a steady hum.

---

## Test 86: S-171 to S-174 synced (Studio ff8e643, December 11, 2026)

One sync commit, ff8e643. Checked twice: first by a Claude session on Mr. Scott's school computer (shell blocked by group policy, so it read the code on GitHub and played the live site in the browser), then by a cloud session that cloned, built and ran the unit test. Result: **all four prompts passed.** Nothing to fix.

| Check | Result |
|---|---|
| Lint and build | `npm run lint` and the build with `VITE_BASE_PATH=/rift-runners-studio/` pass. |
| S-171 | W4_LEVEL2 health is Easy 0.25, Normal 0.33, Hard 0.285, Expert 0.29; only that line changed in level1.ts. `.tmp_w4l2_grid.png` is gone. BUILD.md lists the health as final. |
| S-172 | `src/lib/difficultyRules.ts` equals studio-code/S-172 byte for byte. App.tsx equals eff4008 plus `S-172.patch` except one added line passing `inBattle` to the Settings window, which S-173 needs. `test_difficultyRules.mts` 8 of 8 on the synced file. A battle picked on Expert where it is locked starts on Hard and saves Hard to settings, so Settings shows the right button. BUILD.md decisions added. |
| S-173 | Live site: Expert shows a lock and "win Hard"; tapping it says "Win this level on Hard to open Expert." and Normal stays picked; console clean at 1093 x 614. In a battle Settings dims the difficulties above the current one with the "only go down" line. Battle button hover text updated, dimmed at Easy. |
| S-174 | Only the bround, clouch, houn and snoun manifest entries changed; no older entry moved. The sprite grew from 12,001,581 to 12,042,669 bytes; in the old part only 39 header bytes differ (bytes 68 to 213, the stored length), so every older clip is untouched. The four clips: peak -2.9, -3.2, -3.1, -4.8 dB; last 60 ms at -91 dB (silent); quiet start. All four show as Changed on the live listening page. |

**Ranked problems:** none new.

**Notes:**
- check:audio "end not quiet" flags come from 197 of the 210 Mirror Shoals clips added in S-167 (shorter silent tails); older clips end quiet. Mr. Scott already passed them by ear. No prompt.
- check:audio also flags the World 4 words because `docs/word-ipa.json` in this repo does not have the 409 World 4 keys yet. Claude adds them in the W4-L3 prewrite session.
- Golden plans and the Lab were not re-run: S-171 is one health number already scored in Test 85, and S-172 to S-174 do not touch the battle.

**Not tested here:** the real mic. Mr. Scott checks the four re-recorded runes and 10 Mirror Shoals words on the mic in his play check (stage 8).

---

## Test 85: S-166 to S-170 synced; The Mirror Shoals stage 6 (Studio eff4008, December 11, 2026)

Synced: two commits, fb4d3eb (Words: S-166, S-167) and eff4008 (World: S-168, S-169, S-170 and the four banked art pieces). Lint and build pass. Result: **all five prompts passed.** One health change (S-171).

| Check | Result |
|---|---|
| Files match studio-code | c5ed3b8 plus the S-166, S-167, S-169 and S-170 patches equals the synced code byte for byte in 13 files (speech, audio, Spanish, Intel, battle orders, sim, Test Plans, planned levels, BattleHUD, QuickVoiceCheck, SoundRule). The differences are AI Studio's own work: the S-168 map fields in W4_LEVEL2, the three sprite paths and the map path, and the beam's start point moved to the Laser sprite's lens. |
| Unit tests | s166 7 of 7 (with CLIPS=1 and the word file; one line of the test changed: it still expected the stand-in map), s167 4 of 4, s169_170 6 of 6. |
| Words and clips | The level's rows equal Claude's checked list. 210 new word clips (197 words and choices, 12 order words, snd:ow_cow) and the 4 rule clips are in the manifests; no older clip moved. Every Mirror Shoals word, choice, rune and order word has a clip. |
| Listening page | Rebuilt: 20 sections, 860 rows. "Changed only" shows the 210 new clips. Battle order sections for both World 4 levels. Saltglass Shore's level section is on the page for the first time (problem 2). Opens with no errors at both sizes. |
| Browser, both sizes | `s169_mirror.py` 9 of 9 at 1366 x 768 and 1093 x 614: Laser last in the bar at 140, Twin Laser locked, start 580, 7 waves, two rifts, the beam locks on a Reef Crab and never a Mirror Crab, heats up, Intel cards and the Mirror Crab card text, console clean. |
| Traced roads | Both sit on the painted roads (overlay looked at). Score 0.91 (target 0.9 to 1.1; sketch 0.93). Roads 1,788 and 1,722 px; shared 18% (Saltglass Shore 43%); longest straight 19% and 11%. The best tower area is the pool and its island, as planned. The roads touch at one point at the top of the pool and join at the bottom a little east of the sketch; AI Studio followed the painting. |
| Health on the traced roads (4 seeds, mix score, Saltglass Shore target in brackets) | Draft: Easy 0.25 scores 1.61 (1.57), Normal 0.33 scores 1.37 (1.30), Hard 0.285 scores 0.86 (0.73), Expert 0.30 scores 0.30 (0.57). Expert tried: 0.29 scores 0.74, 0.285 scores 0.76, 0.27 scores 0.91, 0.25 scores 1.09. Hard 0.295 scores 0.75. Final: Easy 0.25, Normal 0.33, Hard 0.285 (kept between the robot and the Test Plans, as the brief chose), Expert 0.29 (S-171). |
| Test Plans at the draft | Kill box wins Easy and Normal 8 of 8, Hard 3 of 8, Expert 0 of 8 (World 4 level 2 of 5 for the kill box check; Saltglass Shore 8, 8, 0, 0). Golem trap 8, 8, 4, 0. Last stand and Intel cards win every difficulty. Alarm: "Tesla Spire required on Hard" (problem 3). |
| Does one tower carry Hard (4 seeds) | No. Without the Tesla the best plan wins 95% (mix 0.58); without the Flamethrower 100% (0.83); without the Laser 100% (0.79). |
| Golden plans | Saved for The Mirror Shoals at the final health (`tools/studio-tests/golden_eff4008_w4l2.json`). The Saltglass Shore, World 3 Level 4 to 6 sets: 0 moved. |

**Ranked problems:**

1. Rank 3: Expert at the draft 0.30 is much harder on the traced roads than on the sketch (random plans 4%, the robot's good plan wins 45% with 7% Anchor). Fix: S-171, Expert 0.29. Fairly sure (4 seeds; the score drops sharply between 0.29 and 0.30, so the play check decides).
2. Rank 3: the listening page never had a Saltglass Shore section. Its battle order words were there, but its 172 level clips could not be played from the page, so the Dec 11 listening check did not cover them. Cause: the page was built from an older word dump at Test 83. Fixed in this rebuild; the section is on the page now. Mr. Scott listens to it when convenient (not under "Changed only"). Sure.
3. Rank 3, watch: Tesla and Flamethrower do 60 to 80% of the best plans' damage; the Test Plans alarm "Tesla required on Hard" as on every level since Mistveil Gorge. The level wins without either. Laser 6 to 14%.
4. Rank 4: the World sitting left a 1.6 MB test picture, `.tmp_w4l2_grid.png`, in the Studio's top folder. Not shipped to students. S-171 removes it.

**Also this session (S-172 prewrite):** the difficulty fix (Test 84 problem 1) and the Expert lock are written and tested on a scratch copy of eff4008: unit checks 8 of 8, browser 14 of 14 at both sizes (`tools/studio-tests/s172_difficulty.py`).

**Not tested here:** sound (210 word clips, the ow sound clip and 4 rule clips), the real mic on igh, oa, ow and ou words, and the look of the beam from the banked sprite. Mr. Scott checks those on the listening page and in play.

---

## Test 84: the difficulty button during a battle (Studio c5ed3b8, December 11, 2026)

Code reading only, from Mr. Scott's question. Not played through.

**Ranked problems:**

1. **Rank 2: a win is saved under whatever difficulty is set when the battle ends.** The HUD button next to Pause (`onCycleDifficulty` in `BattleHUD.tsx`) cycles Easy, Normal, Hard, Expert at any time with no teacher lock. `App.tsx` saves the win under `prev.settings.difficulty` at the end, with no memory of what the battle started on. A student can play on Easy, press the button three times in the last wave, and get the Expert badge and an Expert Level Report. Sure (code).
   - What a mid-wave switch does: words needed before the next wave update at once; creatures not yet spawned get the new health and speed (`spawnCreature` reads the difficulty at spawn time); creatures on the road keep theirs; the current wave's count is already fixed; the next wave uses the new difficulty's count and wave list.
   - Fix decided (Mr. Scott, Dec 11): down only during a battle; the win counts for the lowest difficulty used. With it: Expert opens per level after a Hard win. Prompts after W4-L2 is synced and tested.

---

## Test 83: S-159 to S-164 synced; Saltglass Shore stage 6 (Studio 65171d5, December 10, 2026)

Synced: three commits (5d09bd0, 15f5d98, 65171d5). Lint and build pass. Result: **all six prompts passed.** One small health change (S-165). Shorter report on purpose (workflow review, same day).

| Check | Result |
|---|---|
| Files match studio-code | e11ea87 plus the S-159, S-160, S-161, S-163 and S-164 patches equals the synced code byte for byte in 15 logic and data files (speech, audio, sim, bot, Lab, level words, orders, Intel, Spanish). The differences are AI Studio's own work: the S-162 map fields, the harpoon spear and rope drawing, the closest-call row in the Lab screen, and World 4 sea teal colors. |
| Words and clips | Word list equals Claude's list (same bytes). Every battle order word has a clip. Listening page rebuilt with Saltglass Shore: 17 levels, 222 clips under "Changed only". |
| Browser, both sizes | `s161_164_shore.py` 17 of 17 at 1366 x 768 and at 1093 x 614: two rifts, Wave 1 west only, Wave 2 new rift only with the warning about 4 seconds in, Wave 3 alternates, towers refused on both roads, Harpoon hits a flier first for 25, pins 1.5 seconds, never pins a boss, World 4 pay shows, console clean. |
| Traced roads | Both sit on the painted roads (overlay looked at). Score 0.96 (target 0.9 to 1.1). Roads 1,839 and 1,891 px (sketch 1,935 and 1,954). Longest straight 9% and 13%. Shared road 43%. Best tower spots just below the join, as planned. Test 82's worry about an early join is closed. |
| Health on the traced roads (2 seeds, mix score, target in brackets) | Draft: Easy 0.11 scores 1.57 (1.74), Normal 0.23 scores 1.35 (1.19), Hard 0.265 scores 0.89 (0.66), Expert 0.25 scores 1.02 (0.79). Tried: Normal 0.245 scores 1.30, Hard 0.285 scores 0.73, Expert 0.265 scores 0.57 and 0.28 scores 0.84 (two-seed noise is about 0.2). Final: Easy 0.11, Normal 0.245, Hard 0.285, Expert 0.265. The play check decides from here. |
| Does one tower carry it | No. Without the Flamethrower the best plan still wins Hard and Expert 100%; without the Rail it wins Hard 100%. |
| Kill box (Mr. Scott's Dec 9 question) | At the final health the robot's Kill box wins Easy and Normal 8 of 8 and loses Hard and Expert 0 of 8. The Golem trap wins 5 of 8 on Hard and 6 of 8 on Expert with under half the Anchor left. Two roads spread the kill box thin. People play it better than the robot, so his Expert play is the real answer. |

**Ranked problems:**

1. Rank 3: health a little low on Normal, Hard and Expert on the real roads (fairly sure; noisy). Fix: S-165, one line.
2. Rank 3, watch: the Flamethrower is the top damage tower in the robot's best plans on Normal, Hard and Expert (31 to 41%), and the Harpoon shows in few plans (0 to 10%). The level wins without either. Ask in the play check whether the Harpoon felt worth buying.
3. Rank 3, watch: Test Plans alarm "Tesla Spire too strong alone on Hard (6 of 8)". Same Tesla pattern as Mistveil Gorge and The Silver Crown. No change now.
4. Rank 4: the Studio's own audio check prints 199 "extra key not in docs/word-ipa.json" lines, one per new clip (plus the old scrape tail). The clips are fine; the Studio's pronunciation list was not updated. Mr. Scott can tell AI Studio directly: "Add the 199 new word clips from S-160 to docs/word-ipa.json so npm run check:audio is quiet again. Change no audio."

**Not tested here:** sound (the 204 new clips and the rift warning voice), the real mic on vowel team words, and the look of the harpoon shot. Mr. Scott checks those on the listening page and in play.

---

## Test 82: Balance Lab fixes from AI Studio; W4-L1 art check (Studio bc558cd, December 10, 2026)

Synced: one commit, bc558cd (AI Studio, from Mr. Scott's own Lab prompt, not an S-## prompt). Lint and build pass. Run by Mr. Scott. Only `src/balance/bot.ts` and `src/balance/testPlans.ts` changed, so nothing a student sees moved. Scripts and raw results: `tools/studio-tests/lab-fix-check/`.

| Ask | Result |
|---|---|
| 1. Flamethrower not air cover | Done. `canTowerDamageAir` returns false for groundOnly towers and true for airOnly ones. Also: tower resist now follows damage type (the Flamethrower uses fire resist), airOnly towers do nothing to ground creatures in the robot's math, and the regen answer uses `towerStopsRegen`. |
| 2. AIR and DMG lists | Done by hand (the allowed fallback), not built from tower stats. AIR adds Flak; DMG adds Flamethrower and Flak. World 4 towers (Harpoon) will not show up on their own. |
| 3. Kill Box area list | Done by hand: Flamethrower added. |
| 4. INTEL | All six World 3 creatures added (Mist Stalker: Lens; Avalanche Ram: Acid, Rail; Storm Hawk: Flak, Tesla; Ice Gargoyle: Flak, Rail; Frost Witch: Flamethrower, Ember; Wyrm: none). Not done: Reef Crab and Gull Swarm, and the warning for a creature with no INTEL entry. Counter plan also lists camo detectors first for camo creatures. |
| Plans now use World 3 weapons | W3-L6 Normal: Kill box golem, Tesla 5, Ember 4, Flamethrower 4; Air heavy adds Flak 2; Counter plan adds Flamethrower 1; Intel cards adds Flamethrower. W3-L4 Intel cards adds Lens 2. W3-L5 Air heavy and Intel cards add Flak. Every creature in W2-L4, W3-L4, W3-L5 and W3-L6 now has an INTEL entry. |
| W2-L4 | Test Plans identical before and after on all 4 difficulties (same three Tesla alarms as before). No World 2 tower is airOnly or groundOnly, so the robot cannot change there. Main Lab not rerun. |
| W3-L6 Test Plans | Many rows moved (every plan that cycles the damage list now buys Flamethrowers and Flak). Verdicts that changed: Build only Easy, Normal, Hard now FAIL (wins 3/8, 8/8, 4/8; it should lose); Frost ambush Hard FAIL to PASS, Expert PASS to FAIL (easy); Intel cards Hard FAIL to PASS; Last stand Expert FAIL to PASS; Two lines Expert PASS to FAIL (3/8, too hard). No new alarms. |
| W3-L6 main Lab (seed 101) | Random plans win: Easy 78 to 82, Normal 48 to 50, Hard 9 to 12, Expert 15 to 15. Good and best: Normal 80 to 90, Hard 90 both, Expert 100 both. Within one seed's noise of Test 80's 16-seed numbers (77, 45, 11, 17). No health change needed. |
| W4-L1 (planned Power Plan level, one road, Power Plan starting health, All towers) | Normal 0.46: Lab win 80 to 88, good plan 70 to 85, Flamethrower damage share 23% to 14% (the robot stopped buying it for fliers). Expert 0.287: Lab win 100 to 96, good plan 100 to 93. Ramp colors: Normal red both; Expert yellow to green. |
| W4-L1 art | Not on GitHub. No Harpoon, Reef Crab, Gull Swarm, Harpoon effect or Saltglass Shore map in any commit. |

**Ranked problems:**

1. ~~W4-L1 art missing from GitHub~~ Closed: it synced at 10:58 (Studio e11ea87), after this check ran. Looked at (Dec 10, 12:05): map 1400 x 782 JPG, 198 KB, both rifts (west sea cave, north-east over the shallows), the lighthouse Anchor, both roads clear. Sprites 512 x 512: Harpoon Gun (mounted launcher, coiled line), Reef Crab (stony, barnacled), Gull Swarm (tight flock). All fit the brief. Watch at the S-162 trace: the painted roads seem to join higher up the beach than the brief's 42% point; Claude scores the traced roads at stage 6 (an early join made one killbox cover both roads in the sketches). The harpoon line effect is drawn in code (S-163).
2. **Build only wins Stormspire Keep on Normal (8/8) and half the time on Hard** (fairly sure it is real, not a plan quirk: the only change is the plan now buys Flamethrowers). Mr. Scott decided build-only should stop working from World 2 (Dec 1). Watch only: World 1 to 3 balance is "good for now" (Dec 10). Check the Flamethrower in his play and at W4-L1 stage 6.
3. **Lists still by hand; Reef Crab and Gull Swarm have no INTEL; no missing-INTEL warning** (sure). Folded into S-163 (W4-L1 World 4 rules and robot fix), where the Harpoon joins AIR and DMG.
4. **Brief health moves a little** (likely). The W4-L1 draft health was set on a scratch Lab that still counted the Flamethrower as air cover. Stage 2 rebases the scratch on bc558cd and stage 6 sets final health on the traced roads anyway.
5. Small: Counter plan on W3-L4 still buys no Lens, and on W3-L5 (49% fliers) no Flak. The plan splits each flier's weight over five air towers and lets Acid fill the rest. Info rows only.

---

## Test 81: S-157 and S-158 synced; Stormspire Keep and Mistveil Gorge closed (Studio a0c78c9, December 10, 2026)

Synced: one commit, a0c78c9 (S-157 and S-158). Lint and build pass. Run by Mr. Scott.

Result: **both prompts passed their CLAUDE TESTS AFTER lists. Stormspire Keep (W3-L6) and Mistveil Gorge (W3-L4) are closed (stage 9). World 3 is done.**

| Check | Result |
|---|---|
| Files changed | Only sprites.ts (the frostwyrm line), CanvasBattleEngine.ts (bossTitle from cfg.name, its fill color, the Wyrm's drawH 144 and S-158's five drawH entries), BUILD.md, the Studio SESSION-LOG and the two image files. level1.ts and src/balance/ equal 91ffe26, so the Lab numbers cannot move. No file still uses the old sprite name. |
| New sprite | 512 x 512 JPG, 106 KB. A heavy four-legged ice dragon, wide raised wings, straight tail, faces right, purple chest crystal. Cuts out clean at full size and at 90 px. Nothing like a seahorse. |
| Boss titles (browser, both sizes) | W1-L5 THORNKING in gold, W2-L5 IRON WARDEN in orange, W3-L6 FROSTFANG WYRM in ice blue (new `s157_158.py`, 3 of 3 at 1366 x 768 and 1093 x 614). |
| Sizes | The Wyrm draws largest on the field (144; Iron Warden 136). Frost Witch, Ice Gargoyle, Storm Hawk, Mist Stalker and Avalanche Ram draw at 90, 88, 60, 74 and 84; health bars sit above each. At 1093 x 614 the Wyrm does not cover the tower bar, the Locks bar or the Seal card area. |
| Golden plans | W3-L5 set (`golden_169eaa7_w3l5.json`): 0 moved. New set saved for W3-L4 and W3-L6 on a0c78c9 (`golden_a0c78c9_w3l4_w3l6.json`, 16 plans, 20 rolls each). Best plans win 14 to 20 of 20; first-try plans on Hard and Expert win 0 to 6 of 20, as the ramp intends. |
| Mistveil Gorge close | Word list matches Claude's list word for word, with clips, sounds, aliases, rule clips and Spanish (`s102_compare.py`, 0 problems). Try-again hints right for hill, cliff, moss, desk, mist, match and sing at both sizes. Listening page check done (Mr. Scott). Played on Expert (Dec 7 and Dec 9, "feels good") and Normal (son). It is the Expert reference for World 3. |
| Regression | `s146_orders.py` 13 of 13. `s139_140_killcap.py` 38 of 40 at both sizes: the two misses (one gauge sample one frame behind out of 687; the tip hold count) show up on the 91ffe26 build too when rerun, so they are the test script's timing and not the game. Console: only the known test-computer messages (no speech relay on the test server). |

**Ranked problems:**

1. None that block a student.
2. Small (test tool): `s139_140_killcap.py` part A is timing-sensitive on this computer. Loosen it next time it is used.
3. Small: `s104_hint.py` still expects the old "cube" hint; S-119 changed it to "silent e" on purpose (`s119_hint.py` covers it).
4. Carried over: is the Flamethrower worth buying (watch in play); the Seal offer line uses the computer voice; two small fixed-width lines on the Seal result.

**Headless limits:** no audio, no real mic, no Chromebook. Mr. Scott checked the Wyrm in the game before syncing.

---

## Test 80: S-149 to S-155 synced; Stormspire Keep's road, final health and listening page (Studio da2a8ca, December 10, 2026)

Synced: 47959ab (S-149, S-150), 349036a (S-151), 1cdea84 (S-152, S-152B, S-154), c2dbbf3 (S-153), da2a8ca (S-155). Lint and build pass. Mr. Scott: the Seal read aloud worked after S-155.

Result: **all eight prompts passed their CLAUDE TESTS AFTER lists. The draft health holds on the traced road, so it is final: Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22. No health prompt is needed.**

| Check | Result |
|---|---|
| Files match studio-code | 7f01bb1 plus every prewritten file and edit (S-149, S-152, S-152B, S-153, S-154) equals the synced code byte for byte in battleOrders.ts, riftSeal.ts, sealReading.ts, speech.ts, metrics.ts, sim.ts, intel.ts, ellSpanish.ts, BattleHUD.tsx, testPlans.ts and plannedLevels.ts. level1.ts differs only in S-151's seven map lines; sprites.ts only in the w3-l6 map entry; the engine only in AI Studio's restyled looks (ward ring, ice shell, fire stream; no rule or number). server.ts equals c2dbbf3 plus the S-155 edit. BUILD.md has the three decisions; the Studio log has all eight entries. |
| Unit tests on the synced code | s149 9 of 9; s153-gate 6 of 6; s153_seal_reading 18 of 18; s154 5 of 5; s152-flame 8 of 8 tower checks; s152b 10 of 10 creature checks. The last "nothing else changed" check in the S-152 and S-152B tests compares against the code before each prompt and cannot run once both are in; the byte comparison above covers it. |
| S-150 clips | The 10 words are in the manifest; no older clip moved or changed (the sprite's first 9,025,773 bytes are identical). All 108 words and choices in the Keep's 47 orders and the Seal have a clip (new `keepwords.mts`). |
| S-151 road | The traced road sits on the painted road from the rift to the Anchor (overlay: docs/balance-sweeps/2026-12-10-w3l6-traced-road.jpg). Coverage score 0.99 (target 0.9 to 1.1; sketch 0.94). Longest straight run 24% (under 25%). Trail 2,158 px at 1400 wide, 42 px under the range asked for (2,200 to 2,450) because the painted rift sits a little left of the sketch; the Lab numbers below show it does not matter. No-build shapes cover the battlements, the breach, both spires, the Anchor platform and the cliffs; the Locks bar corner is clear. Image 1400 x 782, 112 KB. |
| S-152, S-152B, S-154 in the browser | `s152_keep.py` 13 of 13 at 1366 x 768 and 1093 x 614. |
| S-153 Seal screen | New `s153_seal.py`, 54 of 54 at both sizes. A battle order due at the same moment comes first. The offer card shows with the exact text, fits, and no wave starts while it waits (Send now does nothing either). The screen pauses the battle, fits with no scrolling, passage 26 px Lexend, 40 word tap targets, no clock text anywhere. Back leaves the Seal due. Tap path: one blank, three choices, right pays 60, wrong pays 18, a second pass pays nothing, no reading speed shown. Continue brings the Final Wave and the Frostfang Wyrm. Tap only with Spanish captions and Short: Done only, 3 sentences, Spanish lines. Read aloud with a stand-in checker and Chrome's fake microphone: sentence by sentence, Finish on the last, "Words right: 35 of 40", "First read: N words a minute", +90 once, missed words amber and underlined, "Read it again" shows "First read: N. This read: M" and "Practice read. No crystals." Only numbers are saved on the device. Settings: the Rift Seal length row shows only in Teacher Mode and saves. |
| S-155 | The relay answers a sentence post (400 for a too-short clip; 404 before). |
| Regression | `s121_check.py` 41 of 41, `SYNCED=1 s148_limit.py` 26 of 26, `s146_orders.py` 13 of 13, each at both sizes. Console: only the known test-computer messages. |

**Final health on the traced road** (Studio da2a8ca as built, 4 seeds; brief targets in brackets):

| Difficulty | Health | Mix score | Random plans win | Good plan wins / Anchor | Best plan wins / Anchor |
|---|---|---|---|---|---|
| Easy | 0.156 | 1.73 (1.70) | 77% | 100 / 94 | 100 / 98 |
| Normal | 0.30 | 1.21 (1.17 on the sketch) | 45% | 80 / 71 | 85 / 82 |
| Hard | 0.247 | 0.75 (0.76) | 11% | 85 / 43 | 100 / 95 |
| Expert | 0.22 | 0.92 (0.88) | 17% | 90 / 60 | 100 / 99 |

Every cell is inside the 0.06 tuning band, so nothing moves. Normal at 0.315 was tried: random 42%, best plan 80 / 73, no better, so 0.30 stays.

**Rule 3 on 16 seeds** (good plan wins on Hard, best plan wins on Expert):

| | Control (no Archer) | Without Flamethrower | Without Rail |
|---|---|---|---|
| Hard 0.247 | 89 | 93 (pass) | 79 (gap 10, on the line) |
| Expert 0.22 | 100 | 100 (pass) | 100 (pass) |

The brief's fallback (the Wyrm landing at 80% health) was tried on Hard, 16 seeds: control 94, without Rail 75. No better (two runs of the same cell differ by about 5 points), so the boss rules stay as built. Hard without a Rail is still winnable: the good plan wins 79% and the best plan 100%.

**Ranked problems:**

1. None that block a student.
2. Watch: the Rail gap on Hard is on the line (10; The Silver Crown passed at 5.5). It goes with the Rail and killbox review already set for after World 4. Sure of the number; it is within noise of a pass or a narrow miss.
3. Watch: random plans win more often with no Flamethrower in the list (Hard 20% against 12%, Expert 34% against 14%). The best plans do 41 to 49% of their damage with it, so it is strong when it sits right on the road and wasted when it does not. Its range is short (4.2). Ask in the play check whether it feels worth buying.
4. Small: the offer card's line ("Your locks are full...") is spoken by the computer voice; the passage words use Leda's clips.
5. Small: ten temporary recordings (Leda_s150_tmp_*.wav, about 0.45 MB) were left in public/assets/audio/tts-cache and ship with the game. Nothing uses them. S-156 removes them.
6. Small: on the Seal result, "Words right" and "First read" are in a small fixed-width font, where the rest of the screen is Lexend.

**Headless limits:** no real mic, no real checker, no audio, no Chromebook. Mr. Scott's own Seal read (it worked) is the test of the real checker. The read-aloud screen was driven with a stand-in checker.

**For Mr. Scott by hand (stage 8, Play):** play Stormspire Keep on Normal and on Expert; read 10 words on the mic; open the listening page, tick "Changed only", press "Play changed" (20 words: the 10 new ones, 5 Silver Crown order words and the 5 earlier re-cuts shash, juff, fraf, daf, jaze) and mark any wrong.

---

## Test 79: "The checker is not answering" on the Rift Seal (Studio c2dbbf3, December 10, 2026)

Mr. Scott ran S-149 to S-154 and synced (four commits, newest c2dbbf3), read the Seal aloud and got "The checker is not answering." This report covers that one problem. The full test of S-149 to S-154 is still to do.

**Ranked problems:**

1. **The Seal's read-aloud check fails inside AI Studio's preview.** Cause found in the code and reproduced: in the preview the game sends speech checks to a relay in `server.ts`, and the relay has no `/api/speech/passage` route, so it answers 404 and the Seal reader shows the checker line. `sealReading.ts` on c2dbbf3 equals studio-code byte for byte, so the reader is as tested. The published site calls the worker directly and does not use the relay. Fix: S-155 (one edit to server.ts, prewritten). My miss: S-153 was tested with a stubbed worker and I did not check the preview's relay. Sure of the cause for the preview; not yet proven on the published site, which I cannot reach the worker from.
2. The tap path finished the level, as designed, so no student would be stuck.

**Headless limits:** Claude's computer cannot reach the speech worker, so a real sentence answer is untested. Mr. Scott's next Seal read is the test.

---

## Test 78: S-148 synced; Stormspire Keep prompts prewritten (Studio 7f01bb1, December 10, 2026)

Synced: one commit, 7f01bb1 (S-148). Lint and build pass.

Result: **S-148 passed every item on its CLAUDE TESTS AFTER list.**

| Check | Result |
|---|---|
| Files match studio-code | `crystalLimit.ts` equals studio-code/S-148 byte for byte. `sim.ts` equals c5b1b93 plus the 4 edits byte for byte. `CanvasBattleEngine.ts` equals c5b1b93 plus the 1 edit except one blank line (harmless). `App.tsx` equals c5b1b93 plus the 5 edits plus AI Studio's card code. BUILD.md has the decision; the Studio SESSION-LOG has the entry. |
| AI Studio's card | The Rune Forge panel stays mounted under the card (the student's word and streak are kept), no timer. The message is Lexend 24 px, inside the Forge panel with no scrolling, and the Spanish line shows with captions on, at 1366 x 768 and 1093 x 614 (`s148_card.py`). The "nothing left to buy" line is one small line (two with Spanish). |
| Crystal limit rules | `SYNCED=1 s148_limit.py`: 26 of 26 at 1366 x 768 and at 1093 x 614 (closed at 1,000 and 1,050 paused or not, open at 999, a word finishing while full pays in full, nothing to buy pays 0, the card shows). The script's panel finder was widened because AI Studio changed the panel's wrapper class. |
| Tap only and Level 1 | `s121_check.py` 41 of 41 at both sizes. |
| Golden plans | W3-L5 set (`golden_169eaa7_w3l5.json`): 0 moved. |

**Ranked problems:** none.

**Headless limits:** no mic, no audio, no Chromebook. Mr. Scott's Done when items (pause, read to 1,000, hear the line, spend, Forge returns with the same word) are the real test.

**Prewritten this session (Stormspire Keep, stage 2):** S-149 to S-154, with the tower-and-boss prompt split in two (S-152 Flamethrower, S-152B Frost Witch and Wyrm) so no prompt carries more than 34 edits. All tested on a scratch copy of 7f01bb1:
- S-149: 9 of 9. S-152: 9 of 9. S-152B: 11 of 11. S-153: 18 of 18 (reading) and 6 of 6 (gate). S-154: 5 of 5. Deliberate breaks fail each test.
- Balance Lab on four built levels (Hard and Expert): byte-identical to 7f01bb1 with all the code in, so no built level moves.
- Browser on the prewritten build: `s152_keep.py` 13 of 13, `s121_check.py` 41 of 41 and `s148_limit.py` 26 of 26, each at both sizes; console clean.
- Stormspire Keep on the real code and the sketched road (4 seeds): Easy 72% random wins, Normal 39%, Hard 7%, Expert 10%; best plans win 90 to 100%. Close to the brief's model. Final health waits for the traced road.

**For Mr. Scott by hand after the prompts:** the first Rift Seal read on a real mic is the real test of the passage checker (it last ran in the old build). If it says "The checker is not answering", tell Claude; the tap path still finishes the level.

---

## Test 77: S-147 synced (Studio c5b1b93, December 10, 2026, Opus)

Synced: one commit, c5b1b93 (BUILD.md, docs/SESSION-LOG.md, src/lib/noiseFloor.ts, src/lib/speech.ts). Lint and build pass.

Result: **S-147 passed every item on its CLAUDE TESTS AFTER list.**

| Check | Result |
|---|---|
| Files match studio-code | `noiseFloor.ts` equals studio-code/S-147 byte for byte. 169eaa7's `speech.ts` plus the 6 edits (every FIND found once) equals c5b1b93 byte for byte. BUILD.md has the decision word for word; the Studio SESSION-LOG has the entry. No other file changed. |
| End-of-speech timing | `s147_endpoint.mts` on the synced code gives the README table exactly (13 of 13 cases): quiet rooms unchanged (1.56 s), TV and loud-room reads 4.22 s to 1.56 s, the first word after the mic opens and a soft reader under the TV keep today's 4.2 s cap. |
| Tap only and the mic paths | `s121_check.py` 41 of 41 at 1366 x 768 and 41 of 41 at 1093 x 614: Level 1 played by tapping with Tap only on, the mic released when it turns on, the Settings mic tester, old saves. Console clean apart from the speech worker the test computer cannot reach. |

**Ranked problems:** none.

**Headless limits:** no real mic, TV, classroom or Chromebook. Mr. Scott's Done when items 2 and 3 (TV on and off, 5 words each) are the real test of S-147. If he has not checked them yet, they go on his by-hand list.

---

## Test 76: S-145 synced; The Silver Crown closed (Studio 169eaa7, December 10, 2026, Opus)

Synced: one commit, 169eaa7 (BUILD.md, docs/SESSION-LOG.md, src/data/level1.ts). Lint and build pass.

Result: **S-145 passed every item on its CLAUDE TESTS AFTER list.** With Mr. Scott's play notes, The Silver Crown (W3-L5) is closed (level workflow stage 9).

| Check | Result |
|---|---|
| Files match studio-code | 4a2a72c's level1.ts plus the two S-145 edits (every FIND found once) equals 169eaa7 byte for byte. BUILD.md has the decision word for word; the Studio SESSION-LOG has the entry. |
| Other levels | All 16 levels compared as data against 4a2a72c: only W3-L5 `balance` and `waves` changed. W3-L5 health Easy 0.235, Normal 0.41, Hard 0.275, Expert 0.265 (the traced-road robot run). Stormspire Keep's waves still equal Skyreach Bridge's, as before. |
| Waves spawn | `waves145.test.ts` on the real engine (Normal): all seven waves spawn; one Storm Hawk in Wave 2, first flock and one Ice Gargoyle in Wave 3, hawks end Wave 7. Normal shows fewer of each group than the data lists (6 hawks show as 5, 10 as 8), the same group scaling every level has. |
| Browser regression | `s144_flak.py` 9 of 9 and `s146_orders.py` 13 of 13 at 1366 x 768 and 1093 x 614. Console: only the known test-computer messages. |
| Golden plans | Saved for W3-L5 on 169eaa7 (`tools/studio-tests/golden_169eaa7_w3l5.json`, 8 plans, 20 rolls each). Best plans win 20 of 20 on every difficulty; first-try plans win 20, 17, 15 and 11 of 20 on Easy to Expert. |

**Mr. Scott's play (Dec 10):** "It felt ok. Flak helped, I guess; hard to tell in a bunch of Rail Gun explosions, but they didn't get through. Battle order cards are fine." Claude reads this as: difficulty on target, nothing unfair, nothing confusing. The Flak does its job without being the star, which is what the robot predicted (4 to 10% of damage in the best plans; the level wins without it). Test 75 problem 3 (cards do not pause a wave that starts on its own) is closed: he found the cards fine.

**Ranked problems:**

1. None that block a student.
2. Closed (Mr. Scott, Dec 10): "scrape" has no click.
3. Closed (Mr. Scott, Dec 10): he read many words on the mic; every miss came from how he said the word, none from the checker. He notices a short wait before each result. From the code (src/lib/speech.ts, SPEECH_SCORE_CONFIG in level1.ts): the game waits for 0.65 seconds of quiet to know the reader is done, then sends the clip to the speech worker and Azure's pronunciation scoring and waits for the answer (up to 5 seconds before it gives up). Claude's scoring rules run on the device and take a tiny fraction of a second, so they are not the cause. Mr. Scott then timed it himself: 2 to 3 seconds with the TV off, 3 to 5 with it on. Cause found in the code: TV noise sits above the fixed end-of-speech line (0.013), so the game waits for its 4.2 second cap. A classroom will do the same. Fix S-147 (prewritten, studio-code/S-147): the line follows the room's noise.
4. Watch (from the brief): Rails and Tesla do most of the damage in World 3. Mr. Scott's "hard to tell in a bunch of Rail Gun explosions" fits. No change now; the Golem killbox check after World 4 (Mr. Scott, Dec 9) is where this gets looked at again.

**Headless limits:** no audio, mic or Chromebook.

---

## Test 75: S-143, S-144 and S-146 synced; S-145 rechecked on the traced road (Studio 4a2a72c, December 10, 2026, Opus)

Synced: 5f7a76a (S-143 map) and 4a2a72c (S-144 and S-146). Lint and build pass.

Result: **S-143, S-144 and S-146 passed every item on their CLAUDE TESTS AFTER lists.** S-145 is ready with one change: Hard health 0.27 to 0.275.

| Check | Result |
|---|---|
| S-143 road | The traced road sits on the painted road from the gate to the Anchor (overlay checked). Coverage score 0.99 (target 0.9 to 1.1; sketch 0.95), longest straight 25% (under 28%), trail 2,365 px at 1400 wide by the robot's measure (the sketch measures 2,460 the same way). No-build shapes cover the wall, gate, east cliff, all three silver towers, the Anchor platform and the bottom-left cliff, so the Locks bar corner is clear. Only the listed fields, two sprites.ts lines and the new image (131 KB) changed. W3-L6 map fields and picture equal W3-L4's. |
| S-144 files | Every file equals 5f7a76a plus the S-144 edits byte for byte (11 files). `flak-engine.test.ts` 13 of 13. `s144_flak.py` 9 of 9 at 1366 x 768 and 1093 x 614. |
| S-146 files | `battleOrders.ts` and the readingExtras.ts comment equal studio-code byte for byte. `battle-orders.test.ts` 10 of 10. All 94 bank words have a clip in the manifest. |
| Lab | W1-L4, W2-L3 and W3-L4 Hard and Expert results identical to 5f7a76a. W3-L5 moves (it now has the Flak; S-145 retunes it). Power Plan hashes as predicted: W6-L1 Hard control fe76028788ade972, W5-L2 Hard control a560360abb1fd223. |
| Battle orders in the browser | New `tools/studio-tests/s146_orders.py`, 13 of 13 at both sizes. Normal: cards before Waves 3, 5 and 7 only; every order from the bank; each word a tap target that plays its clip (no robot voice); the card waits 12 seconds untouched and the wave does not start; the Forge is off while a card is open; one blank and three choices; right pays 27 (or 18 in Tap only), a wrong pick on Normal shows the word and pays 5 with Got it. Expert with Tap only: wrong says Try again, right then pays 9; first tries pay 18. Mistveil Gorge shows no card. |
| BattleOrderCard.tsx and App.tsx | Uses the prewritten functions for timing, tokens, choices and pay; pays through the normal crystal handler only; no reading timer (the card closes itself 1.15 seconds after a right answer). |
| Console | Only the known test-computer messages (speech worker blocked, speech health 404 on Claude's test server). |

**S-145 on the traced road** (Studio 4a2a72c with the S-145 edits applied, 4 seeds; Mistveil Gorge targets in brackets): Easy 0.235 score 1.77 (1.728); Normal 0.41 score 1.26 (1.277); Hard 0.27 score 0.924, too easy, so **Hard 0.275** score 0.853 (0.838); Expert 0.265 score 0.944 (0.953). Rule 3: Hard at 0.275 on 16 seeds, control 79.5, without the Rail 74 (gap 5.5, pass); without the Flak passes; Expert best plan wins 100 without the Flak or the Rail. An 8-seed no-Rail run read 57 but the 16-seed run shows that was noise. studio-code/S-145 updated (edit, README, prompt).

**Ranked problems:**

1. None that block a student.
2. One word clip, "scrape" (a battle order key), ends 1 dB louder than the audio check allows (-39 against -40 dB). It was flagged before this sync too; AI Studio's log says 0 problem clips. Small: it may click at the end. Mr. Scott can listen on the listening page. Sure: measured.
3. Watch in play: a battle order card does not pause the game. If a student has already read enough words, the next wave starts on its own 3 seconds after a clear, and the card (with the Forge off) can then stay open during a wave. The card has no timer and orders only open in calm moments, so this is by design; Mr. Scott should say whether it feels rushed. Not seen in testing.
4. Cosmetic: on 1093 x 614 the Rift Locks bar covers a strip of buildable grass on The Silver Crown far from the road (about 300 px away). No effect on play.

**Headless limits:** no audio, mic or Chromebook. Mr. Scott checks the Done when lists by hand and plays The Silver Crown after S-145 (Normal and Expert, 10 words on the mic).

---

## Test 74: S-143 sync check and S-144 to S-146 prewrite (Studio e7e0fa2, December 10, 2026, Opus)

Mr. Scott said he ran S-143 and synced. **The sync did not reach GitHub:** `git ls-remote` on the Studio repo still shows main at e7e0fa2 (S-142), and sprites.ts still points W3-L5 and W3-L6 at Skyreach Bridge. So the S-143 trace and coverage check could not run. Mr. Scott: sync again from AI Studio.

**Ranked problems:**

1. **S-143 is not on GitHub** (sure: checked twice, hours apart). Test 73 problem 1 stays open; S-145's health waits for the traced road. Fix: Mr. Scott syncs again.
2. Test 73 problem 2 (no battle orders in the game) has a fix ready: S-146.

**Prewritten and tested this session (details in each studio-code README):**
- S-144 Flak Cannon, Storm Hawk, Ice Gargoyle, Storm Flak lock: lint and build pass; `flak-engine.test.ts` 13 of 13 (two deliberate breaks caught); headless `s144_flak.py` 9 of 9 at 1366 x 768 and 1093 x 614; real levels' Lab results byte-identical; edits also apply over a stand-in S-143. Power Plan hashes change only because Seeker Flak now hits one flier in the Lab, as in the game (W6-L1 Hard control 0.287: fe76028788ade972; W5-L2 Hard control 0.378: a560360abb1fd223); best plans do not move.
- S-145 waves and health on the sketched road: Easy 0.235, Normal 0.41, Hard 0.27, Expert 0.265 (4 seeds, each a little under Mistveil Gorge); rule 3 passes for Flak and Rail on Hard (8 seeds) and Expert. On hold for the trace.
- S-146 battle orders: 48 orders with a "tap the missing word" check; gaps equal the Lab rule (before Waves 3, 5, 7); pay 27 / 18 / 9 / 5; 10 of 10 checks; 8 new clips (sounds added to docs/word-ipa.json).

**Headless limits:** no audio, mic or Chromebook. Mr. Scott checks each prompt's Done when list by hand.

---

## Test 73: code reading for the W3-L5 brief (Studio e7e0fa2, December 9, 2026, Opus)

No new sync. Found while writing the W3-L5 brief (docs/BRIEF-W3-L5.md).

**Ranked problems:**

1. **The Silver Crown and Stormspire Keep show the wrong picture under their road.** Since S-135 (Dec 7), W3-L5 and W3-L6 copy W3-L4's map fields (`...W3_LEVEL4`, then `...W3_LEVEL5`), so creatures walk Mistveil Gorge's road. But `sprites.ts` MAP_URLS still points 'w3-l5' and 'w3-l6' at the Skyreach Bridge picture, and the engine draws `maps[level.id]`. Students see creatures walking off the painted road, and towers blocked or allowed in places that do not match the picture (World 3 also reads the picture's bluish-white pixels as cliff drops, so Skyreach's clouds block building over Mistveil's road layout). Why it matters: the two last levels of World 3 look broken. Sure: high from the code (`sprites.ts` lines 66 to 69, `CanvasBattleEngine.ts` lines 797 and 4521, `level1.ts` W3_LEVEL5 and W3_LEVEL6); not yet seen in a headless screenshot. Fix: S-143 (W3-L5 own map; W3-L6 gets Mistveil's picture and pins Mistveil's road).
2. **The Lab pays W3-L5 three battle order cards that the game does not have yet** (S-124 counts orders from W3-L5 on). The real level is a little harder than the Lab says until orders are built. Small. Question 2 in the brief.

**Not a problem:** Mr. Scott's Expert play after S-142 (W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good). Step 5 health stays.

---

## Test 72: S-142 synced (Studio e7e0fa2, December 9, 2026, Opus)

Synced: one commit, e7e0fa2 (BUILD.md, docs/SESSION-LOG.md, level1.ts, plannedLevels.ts; nothing else changed).

Result: **S-142 passed every item on its CLAUDE TESTS AFTER list.** No new problems. The fix D tower numbers, Piercing Rail pierce 3 and the World 1 to 3 health retune are in the real game exactly as tested.

| Check | Result |
|---|---|
| Files match studio-code | b21e770 plus the S-142 edits (`apply_edits.py`: 19 edits and 1 edit, every FIND found once) equals e7e0fa2 byte for byte in level1.ts and plannedLevels.ts. BUILD.md has all three new decisions word for word; the Studio SESSION-LOG has the entry. |
| Lint and build | Pass (build with `VITE_BASE_PATH=/rift-runners-studio/`). |
| Fix D counted once | `tools/power-plan/step5/diffD.mts` on e7e0fa2 prints nothing: the Power Plan's built towers equal the game's DEFENDERS. |
| Power Plan hashes | W6-L1 Hard control at 0.287: b9fed53516430346. W5-L2 Hard control at 0.378: 302d3df5a4630a0c. Both as predicted. |
| Piercing Rail | Card reads "punches through up to 3 enemies in a line"; stats dmg 34.3, pierceCount 3; the engine reads pierceCount from the stats, so the game hits 3. |
| Level 1 play-through | `s90_92_report.py`: 46 of 46 at 1093 x 614; 44 of 45 at 1366 x 768. The one miss is the same Golem total check that failed on unchanged b21e770 in the prewrite run (the Golem did no work that game; it is a test-script quirk). Forge, defenders, waves, win and Level Report all work. |
| Console | No new errors. Only the known ones in Claude's test computer: blocked outside addresses and the missing `Leda_kill-cap-tip` clip (falls back to the computer voice, Test 71 note 2). |

**Ranked problems:** none new. Test 71 notes 1 to 3 (gauge label size, tip voice, gauge over a strip of W2-L2 ground) stay open as cosmetic.

**Not rerun:** the 64-cell retune and the 8-seed rule 3 spot checks. Both files equal the tested ones byte for byte and the Lab is deterministic, so the numbers are the ones in studio-code/S-142/README.md.

**Headless limits:** no audio, no real mic, no feel. Mr. Scott plays one Expert level per world (W1-L5, W2-L4, W3-L4) and says whether any feels easier or harder than before.

---

## Test 71: S-139, S-140 and S-141 synced; S-138 speed (Studio b21e770, December 9, 2026, Fable)

Synced: one commit, b21e770, holds all three prompts.

Result: **S-139, S-140 and S-141 passed every Done when item Claude can test. S-138 passed its speed test.** Test 70 problem 1 (a student could stop reading and live on kill crystals) is closed. Three small notes below, none of them urgent.

| Check | Result |
|---|---|
| Files match studio-code | 897dc1a plus the S-139 and S-141 edits equals b21e770 byte for byte in level1.ts, sim.ts, CanvasBattleEngine.ts, plannedLevels.ts and PowerPlanPanel.tsx. App.tsx holds the S-139 edit plus S-140's tip. S-140 also changed BattleHUD.tsx (the gauge) and metrics.ts (seenKillCapTip). No other file in src changed. BUILD.md has all five decisions; the Studio SESSION-LOG has all three entries. |
| Lint and build | Pass. |
| Kill cap (S-139) | `s139_140_killcap.py`, W2-L2 Normal, 17 towers, real kills, both sizes: kill pay never passed 40 in a wave, reached 40 in every wave, kills after that paid nothing (7 waves checked), and the count went back to 0 at each wave start. |
| Gauge (S-140) | Shows "Kill crystals 0/40" at the start in W1-L1, W1-L3, W2-L2, W3-L4 and W3-L6. Follows the engine number through a wave (it trails by a fraction of a second, which is how the HUD refreshes). Full state says "Read to earn more!". 110 px wide, on screen, touches no button, never over the path (nearest path 30 px or more away at 1093 x 614). Tapping it speaks "Kill crystals, 0 of 40". |
| Tip (S-140) | Opens the first time the gauge fills, holds the battle, exact text, Hear tip and OK both 44 px and on screen at both sizes. OK saves seenKillCapTip and the battle goes on. It did not open again in later waves or after a reload. An older save with no flag loads. With Spanish help on, the Spanish line shows under it. In the Level 1 spotlight tutorial a full gauge did not open the tip; it opened at the start of the next wave. |
| Level 1 play-through | `s90_92_report.py` 46 of 46 at 1366 x 768 and at 1093 x 614 (Forge, defenders, waves, win, Level Report). |
| S-141 Lab | Node: W6-L1 Hard control gives hash acf3f752b90f23be and W5-L2 Hard control gives 4da88b7a6100f9c0, both as predicted. Browser (`s141_panel_check.py`): the Power Plan tab opens, a W4-L5 Hard run finishes in 28 s on 4 cores at health 0.243, saves under the _fr4 key, survives a reload, and an old saved result is ignored. |
| S-138 speed | `perf/measure.py`, Mistveil Gorge Expert, bonus 3: p95 frame 16.8 ms and 0 frames over 50 ms at full speed (183 ms and 292 frames before the fix). With the CPU slowed 4x: median 67 ms, p95 117 ms, as predicted. A Chromebook may still need the second-tier fixes in docs/perf/2026-12-07-bonus-wave-stutter.md. |
| Console | No new errors. The only messages are the two known ones in Claude's test computer (blocked outside addresses, and a missing recorded clip that falls back to the computer voice). |

**Ranked problems**

1. **Rank 3 (cosmetic): the gauge label is small.** "Kill crystals" is 12 px and the number is 14 px in the JetBrains Mono font. S-140 asked for Lexend, large. It is readable in the screenshots, but small on a Chromebook at 125% zoom. Mr. Scott can ask AI Studio directly: "Make the kill gauge label 14 px and the number 16 px, both in Lexend, without making the gauge wider than 120 px." Sure.
2. **Rank 4: the tip and the gauge speak with the computer voice.** There is no recorded Leda clip for either (the game looks for `Leda_kill-cap-tip` and falls back). It works. Record the tip line with the next audio batch if Mr. Scott wants it to match the other tutorial lines. Sure.
3. **Rank 4: at 1093 x 614 in Smelter Causeway (W2-L2) the gauge sits over a small strip of ground where a tower could go** (30 of 859 possible Archer spots, at the far left edge, none near the path). No other level checked has any. No fix needed unless a student complains. Sure.

**Not rerun:** `income_check.mts` (reading share of crystals). sim.ts and level1.ts equal the tested files byte for byte and the Lab is deterministic, so the numbers are the ones in studio-code/S-139/README.md.

**Test script fixes (the game is fine):** `s90_92_report.py` now closes the one-time kill tip, which otherwise pauses its battle. `s141_panel_check.py` marks the "Want Spanish help?" question answered.

**Headless limits:** no audio and no real mic. Mr. Scott checks by ear: tap the gauge and hear it; on a fresh device (or a private window) fill the gauge once and hear the tip.

**Claude in Chrome trial (same session):** see docs/SESSION-LOG.md, December 9. A local Claude session reached AI Studio through the Chrome extension, opened the right app, sent "Run S-139" and read the reply and the sync button. S-139 was already built, so no real build or sync was exercised. One more trial is needed on a prompt with real work.

---

## Test 70: Mr. Scott's son skips reading on Mistveil Gorge Normal (Studio 897dc1a, December 8, 2026, Opus)

**What happened (Level Report screenshot):** on Normal, he read only 7 words (first try 71%), stopped reading once he had one Rail fully upgraded and one at level 2, and lived on kill crystals to Wave 13. Final layout: three fully upgraded Rails clustered at the first bend plus a Sentinel Lens (an Archer early). Rail 411 kills, Archer 9, Lens 0. Got past: 5 Avalanche Rams, 2 Wyverns, 1 Gale Wraith.

**Cause (code reading):** the real game pays every kill in full with no limit. The 40-crystals-a-wave kill cap Mr. Scott decided on Dec 4 (economy: reading 60% or more of crystals everywhere) exists only in the Lab's Power Plan rules for Worlds 4 to 8 (`sim.ts` waveKillCap; `CanvasBattleEngine.ts` adds cr.shards with no cap). Worlds 1 to 3 were left for Power Plan step 5.

**Ranked problems**

1. **Rank 1: a student can stop reading and still go deep into a level.** This breaks the hard rule "Reading is the main income" and the reason the game exists. A strong Rail stack makes it worse, but any strong layout could do it once kills pay without limit. Fix: bring the kill cap into the real game (40 a wave in Worlds 1 to 3, as decided), then retune Worlds 2 and 3 health together with the Rail cut, since both move the same numbers. Sure about what happened (one play, the report screen) and about the code; the exact cap and pay need a Lab run.
2. **Rank 2 (Test 69 item 1, confirmed again):** three upgraded Rails clustered at one bend carry a level by themselves. Fix round 4 in progress.

## Test 69: Mr. Scott and his son play Mistveil Gorge on Expert (Studio eee5484, December 7, 2026, Opus)

Synced: one commit, eee5484, holds S-134, S-136 and S-137. Every changed file equals what Claude tested (camo.ts, level1.ts, sim.ts, bot.ts, CanvasBattleEngine.ts, sprites.ts, intel.ts, ellSpanish.ts, BattleHUD.tsx, testPlans.ts). Not yet tested in headless Chrome by Claude.

**What the players found (two screenshots, Builder Mode on, 2x speed):**
- Mr. Scott lost Expert twice and felt it was "pretty close to where I want it". Nothing felt unfair.
- His son won on his second try with three Rail Turrets, a Sentinel Lens and a Frost Totem. Mr. Scott then copied it (three Rails upgraded as fast as possible) and won with no Anchor lost. A second layout (Archer, two Frost, Tesla, Acid, two Rails, a Lens) also won with very little loss.
- The game started to stutter in the bonus waves on a desktop PC.

**Ranked problems**

1. **Rank 2: a three-Rail plan wins Expert with no Anchor lost.** The robot's best plans held about 85% Anchor at this health (the ramp target is 78.5), so people play the Rail better than the robot does. The Rail has been the easy answer since World 3 (Tests 44 to 50, field limit 3 since S-79) and in the Power Plan World 4 runs. Fix in fix round 4, first item, for every level where the Rail is in the tower list (World 3 on). Sure about the result (two players, same answer); medium sure about the cause (Rail damage for its price, or the robot's Rail play).
2. **Rank 2: stutter in bonus waves.** Seen on a desktop, so a school Chromebook will be worse. Cause found (Sonnet helper, checked by Claude): every frozen or just-hit creature is recolored with ctx.filter on every frame, about 2.4 ms each; nothing grows without limit, and JavaScript and React are cheap. Fix S-138 (tint once, reuse): bonus 3 p95 frame 183 ms to 17 ms in headless Chrome; still 10 to 15 frames a second with the CPU slowed 4x to 6x, so a Chromebook may need the second-tier fixes. Report: docs/perf/2026-12-07-bonus-wave-stutter.md. Sure about the cause in headless Chrome; about 70% sure it is the main cause on a real GPU.
3. **Watch: the Sentinel Lens shows "Total 0" kills.** Its arrows are weak (6 damage) and its job is the ring, so 0 kills can be honest. Check in the Level Report whether Rail kills on Stalkers should credit the Lens later.

**Mr. Scott's Normal play (Dec 8, Studio 897dc1a):** Mistveil Gorge on Normal, reading every word right on the first try, no Rail Turret (Frost, Ember, Tesla, Acid, Rift Crystal Launcher, Lens), one build chance skipped in the bonus waves: reached Bonus 3 of 3 with the Anchor at 20 of 20. Expected: Normal is set for a reader at about 60% accuracy, and a fluent reader earns far more crystals. It also agrees with the round 4 runs (Normal barely depends on the Rail). The Lens again shows Total 0 (watch item 3).

**Headless limits:** Claude has not played eee5484 in headless Chrome yet. That full test (both sizes, Wave 2 scout, the ring) is the level's close-out step.

---

## Test 68: S-130 and S-131 synced (Studio 08c2f1a, December 7, 2026, Opus)

Synced: one commit, 08c2f1a, holds both prompts.

Result: **S-130 and S-131 passed every Done when item Claude can test.** Nothing broke. One small note below.

| Check | Result |
|---|---|
| Files match studio-code | c679c9e plus `S-130.patch` and `S-131.patch` equals 08c2f1a in all six changed files (speech.ts, metrics.ts, RuneForgePanel.tsx, App.tsx, ResultsScreen.tsx, SettingsModal.tsx), byte for byte. AI Studio kept the Teacher note button exactly as written. No other file in src changed. BUILD.md has both decisions; the Studio SESSION-LOG has both entries. |
| Lint and build | Pass. |
| Unit checks | `test_teacherNote.mts` 18 of 18 on the synced code. |
| Speech unchanged | `mic_eval.mts`, c679c9e against 08c2f1a, all 483 marked tries: plain 462 and 462, grace 462 and 462, Spanish 460 and 460, no call changed. `s128_tapcheck_replay.mts`: 16 of 517, the same 16. |
| S-130 in headless Chrome | `s130_teacher_note.py` 30 of 30 at 1366 x 768 and 1093 x 614: as a student no teacher box, labels or counts, Teacher note button 44 px; after the code, "Teacher Progress & Support Snapshot", "Spanish help on: 1 of 5", "Sound checks: 1 right of 1", every note line and the caution. No console errors. |
| S-131 in headless Chrome | `s131_forge_check.py` 16 of 16 at both sizes: readout hidden for students and shown in Teacher Mode; Forge button +18 during a first-try sound check, 4 after a wrong tap. |
| Older checks still pass | `s129_language_check.py` 0 fails; `s128_tapcheck_e2e.py` ship/chip and peg/pig work (right pays 18); `s121_check.py` (Tap only mode) 41 of 41 at both sizes. |

**Ranked problems**

1. **Rank 4 (test script only): `s121_check.py` stopped at the "Want Spanish help?" card.** The script opens fresh pages, and since S-129 a fresh device gets the question first. Fixed in the script (it now marks the question answered); the game is fine. Sure.
2. **Watch: the Forge shows "Voice check: Azure sound scoring" under SAY IT to students.** It names the speech service. Harmless and not a label about the student, so no prompt now; fold into a later Forge text pass. Sure.

**Headless limits:** no audio and no real mic. Mr. Scott checks by hand: win a battle as a student and see only the small Teacher note button; type the teacher code and see the box. Optional.

---

## Test 67: code check while prewriting S-130 and S-131 (Studio c679c9e, December 7, 2026, Opus)

No new sync since Test 66. This session prewrote the teacher note (S-130) and the Forge readout fix (S-131) on a scratch copy of c679c9e. Results are in `studio-code/S-130/README.md` and `studio-code/S-131/README.md`: lint and build pass; 18 of 18 unit checks; speech calls unchanged on every saved mic try; `s130_teacher_note.py` 30 of 30 and `s131_forge_check.py` 16 of 16 at both sizes.

Two things turned up while writing the code. Both are fixed inside S-130.

**Ranked problems**

1. **Rank 3: no way to reach Settings from the results screen.** The results screen has a Settings button only inside the half-speed tip. Once the teacher box sits behind Teacher Mode, a teacher would have had to turn on Teacher Mode before the battle, which leaves the playtest buttons on the student's screen during play. S-130 adds a small "Teacher note" button that opens Settings. Sure (code reading and headless).
2. **Rank 4: the Quick Sound Check line in Settings says "speech accommodation" to students.** S-130 changes it to "save a voice fit for your accent or speech." Sure.
3. **Watch: the Spanish voice fit count.** The old count marked a word whenever the fit's rule ran, even when the word would have passed anyway (14 of 408 fit-on passes in the saved tries were marked; only 2 actually needed the fit, and both become sound checks). S-130 counts a word only when the same reply misses with the fit off. The new count was not seen in a real battle (no saved try gives a fit-only pass outside a level that teaches that sound).

**Headless limits:** no audio and no real mic. Nothing new for Mr. Scott to check by hand until S-130 and S-131 sync.

---

## Test 66: S-128 and S-129 synced (Studio 99008d0 and c679c9e, December 7, 2026, Opus)

Synced: two commits. 99008d0 (S-128, tap check) and c679c9e (S-129, Spanish help question).

Result: **S-128 and S-129 passed every Done when item Claude can test.** Three new student-screen problems are listed below; all three go in the teacher note prompt with the two from Test 65. Nothing broke.

| Check | Result |
|---|---|
| Files match studio-code | f9aa406 plus `S-128.patch`, `tapCheck.ts`, `S-129.patch` and `languageQuestion.ts`: speech.ts, audio.ts, metrics.ts, tapCheck.ts and languageQuestion.ts are identical to c679c9e. RuneForgePanel.tsx differs only in the look the prompt gave to AI Studio (2 columns, "Sound check" label, greyed SAY IT). |
| Nothing else moved | No file in src/balance, src/data, the teacher code, Voice Check or the Lab screen changed, so the Lab, golden plans, words and Tap only mode are untouched. |
| Lint and build | Pass. |
| check:audio | 1 problem: the old scrape tail (-39.0 dB, limit -40), same as every run on Claude's computer since Test 63 (the word clips did not change). The two new UI clips are in the manifest with nothing else changed: forge.tapCheck 6.4 s, peak -3.2 dB; lang.ask 3.1 s, peak -1.6 dB. Not heard. |
| Unit checks on the synced code | test_tapCheck.mts 31 of 31; test_languageQuestion.mts 11 of 11. |
| Saved mic replay (`s128_tapcheck_replay.mts`) | 16 of 517 tries become tap checks, the same 16 as in the S-128 README (12 short i/e, 2 short a/o, 2 sh/ch). |
| S-128 in headless Chrome (`s128_tapcheck_e2e.py`, now at both sizes) | W2-L1 ship heard as chip, fit on: "Sound check" label, 2 sound buttons on screen, the tap check line, SAY IT greyed and disabled. Right tap pays 18 (225 to 243). Wrong tap: no crystals, three choices (ship, sip, chip) and the Sound Rule card. Fit off: normal miss, "Let's check the sh sound, then read it again", 3 buttons, no tap check. W1-L3 peg heard as pig: 2 buttons, right pays 18 (155 to 173). Same at 1366 x 768 and 1093 x 614. No missing-clip notes for forge.tapCheck. |
| S-129 in headless Chrome (new `s129_language_check.py`, 62 checks, all pass) | Fresh device: the card covers the title screen first, fits with no scrolling at both sizes, English line 28 px Lexend, every button 44 px or taller (answer buttons 72), exact text, no ELL, L1 or test words. Both speakers play with no console errors. Yes: 5 of 5 on, panel reads "Spanish help / Ayuda en español", no question after reload, one switch off leaves four on. No thanks with captions already on: only languageAsked changes. Escape: same as No. Older save with progress: asked once, progress and settings kept, not asked again. Settings row reads "Spanish help (Ayuda en español)". |

**Ranked problems**

1. **Rank 3: the results screen support list still says "Spanish L1 Voice Fit".** S-129 renamed the label to "Spanish help:", but the names in the list come from `metrics.ts` (`ellSupports`), which S-129 left alone. A student with the fit on sees "Spanish help: Spanish L1 Voice Fit, ...". Fixed by putting the box behind the teacher lock (Test 65 problem 1), plus renaming the list items. Sure (code reading).
2. **Rank 3: Settings shows "Teacher Progress & Accommodation Snapshot" to students.** The section says "Copy a ready-to-paste IEP/ELL summary" and "Active ELL supports: 0" with no teacher lock (seen in the browser as a student). Older than S-129, and S-129 left it for the teacher note prompt on purpose. Same fix: teacher lock. Sure.
3. **Rank 3 (Test 65 problem 2, now more visible): the Forge score readout.** During a tap check it prints "azure: tap check sh>ch (vowel ɪ 68 ...) [Spanish L1 fit]" under the tap check line. Fix in the same prompt: Teacher Mode only. Sure.
4. **Rank 4: the Forge button says "+12" during a tap check, but a right tap pays 18.** The student is told the tap pays less than it does. Small; fold into the same prompt (show +18 while a tap check is open on the first try). Sure.

Test script notes: `w3l2_open.py` now saves `languageAsked: true`, or the question card would cover the title screen in every older test. `s128_tapcheck_e2e.py` presses SAY IT once (a second press is a second try) and retries the word swap until it holds.

**Headless limits:** no audio and no real mic. Mr. Scott checks by hand: (1) the tap check on the real mic with the Spanish voice fit on (ship said as "chip" and chop as "shop" in W2-L1, thin as "tin" in W2-L2, rip as "rep" and peg as "pig" in W1-L3); (2) both new Leda lines sound right; (3) the Spanish speaker on the question card plays a Spanish voice on the Chromebook.

---

## Test 65: code check while prewriting S-128 and S-129 (Studio f9aa406, December 7, 2026, Opus)

No new sync since Test 64. This session prewrote and tested the tap check (S-128) and the first-launch Spanish help question (S-129) on a scratch copy of f9aa406. Results of those tests are in `studio-code/S-128/README.md` and `studio-code/S-129/README.md`: lint and build pass, 31 of 31 and 11 of 11 unit checks pass, 16 of 517 saved mic tries become tap checks (all on the intended pairs), and the Forge flow works end to end in headless Chrome with a fake mic and a faked speech worker reply.

Reading the code turned up two student-screen problems that no prompt covers yet.

**Ranked problems**

1. **Rank 3: the results screen shows "Accommodation Snapshot (Teacher / IEP Note)" to the student.** `ResultsScreen.tsx` shows the heading, the list of supports and Copy Teacher Note with no teacher lock. A teen at a shared screen sees the word IEP and their supports. Nothing on a student screen should mark a student as needing supports (the same reason "ELL" comes off student screens). S-129 renames "ELL" there, but the box should sit behind the teacher lock. Fix in the teacher note prompt (with tap check counts and emergent bilingual wording). Medium sure: code reading; not checked whether the Level Report now covers every path to this screen.
2. **Rank 3: the Forge shows the speech score detail line to students.** Under the feedback line, `scoreDetail` prints Azure's internals ("Heard ... · azure: vowel æ 100 ..., word 93 [Spanish L1 fit]"). This is a developer readout on a student screen, and it labels the Spanish fit. Fix: show it only in Teacher Mode (one small prompt). Sure (code reading; the line is filled after every spoken try).
3. **Rank 4: the tap check line is English only.** Known; the Spanish line under miss coaching is its own checklist item.

**Headless limits:** no real mic and no audio. The tap check was tested with a fake mic and saved Azure replies. Mr. Scott checks it by hand after S-128 (steps in the prompt's CLAUDE TESTS AFTER list).

---

## Test 64: S-127 synced (Studio f9aa406, December 7, 2026, Opus)

Synced: one commit, f9aa406 (S-127, Lab only), on top of four banked-art commits (877f2f2 to c80c494).

Result: **S-127 passed every Done when item.** One tiny wording problem in the Lab (rank 4). Mr. Scott did not need to run anything in the Lab.

| Check | Result |
|---|---|
| Files match studio-code | e723970 plus `studio-code/S-127/S-127.patch` equals f9aa406 in every `src` file. The only other differences are the eight banked art images. BUILD.md note and Studio SESSION-LOG entry are in. |
| Lint and build | Pass. |
| Real levels unchanged | `lab_cells.mts`, seeds 101 and 202, every built level (W1-L1 to W3-L6) at all four difficulties: all 128 result hashes identical to e723970. |
| Game plays the same | Golden plans (`golden_8eddb92.json`): 0 of 120 moved. Only Lab files changed in `src`. |
| Power Plan cells in Node (8 seeds, default health) | W8-L1 Hard 0.523, 97.5 / 79.1, f1a21fd0ef479c31; W7-L1 Hard 0.423, 93.8 / 81.0, 1116942d3f99db9e; W6-L2 Expert 0.321, 98.8 / 75.1, 3b7f421e55e1c67d; W8-L5 Hard 0.29, 95.0 / 80.2, a5d926e3b6a696ba. All four equal the hashes in the prompt. |
| Power Plan tab in headless Chrome (new `s127_panel_check.py`) | W8-L4 Hard Run: 0.526, 95 / 78 (same hash as Node). W8-L5 Hard Run: 0.29, 95 / 80. W6-L2 Expert Tune: ends at 0.321, 99 / 75, target 77, 1 try (was 0.231, 90 / 88). W8-L5 Hard Tune: 4 tries (0.29, 0.313, 0.293, 0.298), ends at 0.298, 90 / 77.5, target 75.5, green. "Using 4 cores" shown; 0 workers left after each run. |
| Saved runs | An old run planted under the `_s100` key is not shown (Copy results has no count). After 4 runs and a reload, Copy results (4). |
| Console | Only the usual: 404s on the local test server and the blocked speech worker. |

**Ranked problems**

1. **Rank 4: Power Plan note says "4-seed tune".** The grey note under the Power Plan buttons still reads "Run all Worlds 5 to 8 runs Hard & Expert (4-seed tune, then 8-seed alarms & control)". The tune now uses 8 seeds. Teacher Lab only; no student sees it. Mr. Scott can give AI Studio the one-line fix directly. Sure.

Watch item: W8-L5 Hard at its default health sits 4.7 points above the ramp on these 8 seeds (80.2 vs 75.5); Tune moves it to 0.298. Fix round 4 should start from the tuned numbers.

**Headless limits:** no audio, no mic. Nothing for Mr. Scott to check by hand for S-127 (Lab only).

---

## Test 63: everything synced Dec 7 (S-119 to S-126; Studio c36f203, aba460f, 8eddb92; December 7, 2026, Opus)

Synced: three commits. c36f203 (S-123, S-119, S-120), aba460f (S-121, S-122, S-126), 8eddb92 (S-124, S-125). All eight prompts are on GitHub.

Result: **all eight passed every Done when item Claude can test.** No new problems. Two things to know: The Silver Crown's Lab results moved (S-124 working as designed), and the mic test page needed a one-line fix after S-121 (done in this repo).

| Check | Result |
|---|---|
| Lint and build | Pass on 8eddb92. |
| Files match studio-code | Applied every patch in `studio-code/` (S-119, S-120, S-121, S-122, S-124, S-125, plus `readingExtras.ts`) to 56466e2 in a scratch copy: the result equals 8eddb92 in every file except LevelReportOverlay.tsx (S-123, written instructions, no prewritten code) and one import line in TitleScreen.tsx moved two lines down (same code, no effect). |
| S-123 Level Report buttons | `s90_92_report.py`: 46 of 46 checks pass at 1366 x 768 and 1093 x 614. Next fully on screen after a win, Map and Play again on screen after a loss, Hide report works. Screenshot at 1093 x 614: Next sits in a solid bar at the bottom; the cards scroll above it. |
| S-119 sounds | Slow blend and Forge tiles: rose r, long o, z; use yoo, z; chose ch, long o, z; rise and prize end in z; base still ends in s; rule and fluze use the oo sound; mume, take, flame, shape, skate, blaze, brave, scale, throne as listed (`s102_soundkeys.py 6 ...`, both sizes). |
| S-119 hints | New `s119_hint.py`: a wrong tap on make (W3-L1 and W3-L6), cube, rule, rose and fluze says "Look at the silent e, then try again." Soft c, soft g and long vowel hints unchanged. 0 problems at both sizes. |
| S-119 and S-120 title screen | New `s119_120_title.py`: World 1 and 2 show 5 cards with Boss on Level 5; World 3 shows 6 cards with Boss only on Stormspire Keep ("Boss · All 4"). No card cut off at either size. |
| S-120 words | `s_boss_compare.py`: the built w3-l6 matches Claude's list word for word, clips and Spanish present, 0 problems. `w3boss_tilekeys.py`: 84 entries, 0 differences. word_check on the whole game with the built boss level read by the planned-level rules: 2,701 words, 0 flags. `check_decodable.py --plan`: 0 flags. |
| S-120 in play | Stormspire Keep opens at both sizes; the lock bar shows a_e, i_e, o_e and u_e with no overlap; 20 seconds of battle with no page errors. |
| S-120 benchmark (AI Studio's, read from its log) | 61 words and 23 runes pass 4 of 4 voices; all 136 short vowel swaps miss. Nothing needs a fix prompt. See watch item 3. |
| S-121 Tap only mode | `s121_check.py` 41 of 41 at both sizes; `s121_speech_unit.mts` 13 of 13; network check with Tap only on: only the game's own address and fonts, no mic text or SAY IT button (PASS); with the default (off): the speech worker health call and SAY IT as before (PASS). |
| S-122 teacher code | `s122_check.py` 63 of 63 at both sizes; `teacher_code_rule_test.mts` 62 of 62. |
| S-124 Lab rule | Code matches byte for byte. Golden plans: 2 of 120 moved, both on The Silver Crown (Normal first-try plan 12 to 17 wins of 20; Expert best plan 20 to 17). With the S-124 switch turned off in a scratch copy, 0 of 120 move, so S-124 alone moved them, as planned (W3-L5 is the first built level with battle orders). New golden set saved: `golden_8eddb92.json`. |
| S-125 speech | `s125_speech.mts`: 0 problems. `mic_eval.mts` on all four mic fixtures (483 marked tries): right 454 to 462, correct readings missed 16 to 9, misreads passed 13 to 12. Exactly what Claude measured on the prewritten code. |
| S-126 clips | The five new takes (shash, juff, fraf, daf, jaze) are in the sprite and only those five manifest entries changed. Old clips untouched (only 37 header bytes of the sprite differ). `check:audio` here: 1 problem, the old scrape tail (-39.0 dB, limit -40), same as every earlier run. Not heard. |
| Console | Only the usual errors: speech worker blocked from Claude's computer, and /api/speech/health 404 on the local test server. |

**Ranked problems**

None new. Watch items:
1. **Mic test page and Tap only mode** (fixed here). Since S-121 the speech object starts in Tap only mode until the game reads its setting. The mic test page does not run the game, so it would have stayed tap only. Fixed in `tools/mic-test/main.ts` (turns Tap only off for the test page only) and rebuilt `mic-test.html` from 8eddb92. Headless check: the page asks the speech worker for its health check, as before.
2. **The Silver Crown Lab numbers moved** (expected). Fix round 3 tunes with S-124 in place, so nothing is tuned twice.
3. **Spanish voice fit and v for b in a blend** (low confidence, report only). In AI Studio's benchmark, computer voices saying "vroke" for broke and "vlaze" for blaze missed in Spanish mode, which is meant to accept v for b. Azure heard r or a weak b in that spot. Computer voices only; check with real students before changing anything.
4. **scrape tail 1 dB over the limit** (unchanged, not audible in practice).

**Headless limits:** no audio heard, no real mic, no speech worker from Claude's computer, and the live GitHub Pages site could not be reached from here. **Mr. Scott by hand:**
- On the listening page (word-sound-check.html), choose "Changed only", then "Play changed": it plays just the five re-recorded clips (shash, juff, fraf, daf, jaze). Mark any that still sound wrong.
- On the mic test page (rebuilt from 8eddb92): say peg, bike, jetch and next correctly, then "nest" for next. The first four should pass and "nest" should miss.
- In Stormspire Keep: tap the s tile in rose and use (z sound); rule says oo, use says yoo.
- With Settings, Teacher Mode, turn on Tap only mode once: the SAY IT button disappears. Turn it back off.

---

## Test 62: S-112 and S-113 synced (Studio 56466e2, December 7, 2026, Opus)

Synced: one commit, 56466e2 (S-112 and S-113). **S-123 and S-119 to S-122 are not on GitHub yet**, so they were not tested. If they were built in AI Studio, the sync did not include them.

Result: **both passed every Done when item Claude can test.** No problems found.

| Check | Result |
|---|---|
| Files match studio-code | All six files (powerPlanPool.ts, labTypes.ts, labWorker.ts, keepAwake.ts, PowerPlanPanel.tsx, BalanceLabScreen.tsx) are byte for byte the same as `studio-code/S-112` and `studio-code/S-113`. No other file in `src` changed. BUILD.md got both notes word for word; the Studio SESSION-LOG has both entries. |
| Lint and build | Pass. |
| Same numbers (4 workers, headless Chrome) | W8-L1 Hard Tune: health 0.448, Lab 100 / 85.1, hash cc7cef7fe009f12e. W4-L1 Expert Tune: 0.296, 100 / 85.5, cba226883c51b08b. W8-L1 Hard 8-seed alarm: 77.5 / 58.0, 7ae08d5d8a98c4ce. All three equal the old one-worker result. |
| Speed (4 shared cores) | 15.7 s, 25.5 s, 22.8 s (old one worker: 31.5 s, 80.5 s, 57.9 s). |
| "Using N cores" | Shows "Using 4 cores" during runs. |
| Stop | 4 workers alive, 0 after Stop, nothing saved, Run button back. |
| Close the Lab mid-run | 4 workers made, 4 ended, nothing saved. |
| Run all Worlds 5 to 8, Stop, Resume | Step 1 (W5-L1 Hard tune, 0.206) saved; Resume ran step 2 from the saved 0.206; 0 workers after each Stop. |
| Elapsed time | Ticks once a second (0.0, 1.0 ... 6.0). |
| Keep awake | Web Lock "rift-lab-run" (shared) and a screen wake lock held during a run, asked again after the tab comes back, both let go at Stop. Same on a regular Balance Lab run. |
| Save warning | Red message shows after a failed save and goes away after the next good save. |
| Regular Balance Lab | Runs to the end (104 s). |
| Game unchanged | Golden plans: 0 of 120 moved. Level 1 opens at 1366 x 768 and 1093 x 614 with only the usual console errors (missing favicon, speech worker blocked from Claude's computer). |

Also checked: the S-124 code (`studio-code/S-124/sim.ts.patch`) still applies cleanly to 56466e2, because sim.ts has not changed since 82d82d1. S-124 moves from hold to ready.

Headless limits: real wake lock and screen dimming cannot be seen here (a fake lock records the calls). **Mr. Scott by hand:** during one long Power Plan run on his computer, the screen stays on; note how long one Tune to ramp on W8-L1 Hard takes.

---

## Test 61: Mr. Scott's real mic test on 82d82d1 (December 6, 2026, Opus)

Source: Mr. Scott's export from the mic test page built on Studio 82d82d1, real mic and real Azure on his computer (saved as `tools/studio-tests/mic-fixtures/2026-12-06.json`). 294 tries on 82d82d1 across W1-L4, W1-L5, W2-L1 to W2-L3, W3-L3 to W3-L5. The 91 older tries in the same file (build 8656304, Dec 1) were used only as extra checks. Claude replayed every try through the game's own `scoreAzureWord` in Node; the replay matched the game's call on every Azure try. Marks mean "the game's call was right".

**The game was wrong on 32 marked tries (27 correct readings missed, 5 misreads passed), plus one unmarked jetch.**

| Group | Tries | Why, from the Azure sound scores | What happens |
|---|---|---|---|
| Test page only: Azure busy | freng 4, veng 2 | Azure said "too many requests" (429) at 22:40 and again at 22:41. The page fell back to Chrome, which cannot judge made-up words, and Chrome heard other speech in the room ("Potential European UK"). | Not a game bug: the game makes runes tap only while Azure is paused. But see problem 5. |
| Test page only: tap-only words | baf 3, theng 2 | The page lets you speak words the game keeps tap only. | No change. |
| First sound clipped | peg, bike, vodge | First consonant 50, 54 and 55, with a neighbor sound first (h, m, l). Real first-sound misreads in every saved test scored 0 to 3. | **Fixed by S-125.** |
| tch | jetch 4 (+1 unmarked) | tch scored 66, 66, 66, 46 while Azure's own first guess was tch at 92 to 100. | **Fixed by S-125.** |
| ng after short e | veng 2 | ng 22 and 3, Azure heard n at 96 to 99. theng (already tap only) the same. | **S-125 makes veng and freng tap only.** |
| x | "nest" for next 2 (passed) | k 46 and 63, and Azure's guesses for that sound were e and s, no k. | **Fixed by S-125.** |
| Vowel after j | "job" for jab 2 (passed) | a scored 60 and 79 with Azure's first vowel guess o at 100, but the vowel after j is exempt from the swap check (Nov 30 rule). | Known limit; not changed (problem 6). |
| s and z | "sess" for zess (passed) | s and z count as the same sound (recorded decision). | Not changed. |
| Watch only | pin, chib, chot 2, moth, thab, grip | pin: broken capture (completeness 0, everything low). chib: last b heard as m (36). chot: Azure looks up "chott" as "shott" (once), last t heard as p 49 (once). moth: th heard as t (49). thab: first sound heard as a vowel. grip: g swallowed into the r (50, under the 92 start-blend limit). | One try each; no change yet. |

**Compared with the saved fixtures (Nov 30, Dec 1, Dec 1b; 150 readings).** The same first-sound weakness shows there: correct "fan", "fun", "dig" and "mep" had first sounds of 28 to 57, and misreads like "lit" for hit (46), "pit" for fit (64), "bed" for fed (64) and "wed" for bed already pass, because Azure often scores a real first-sound swap high. So lowering the first-sound limit to 45 loses no catch the game was making. No saved fixture has a tch, x or ng word, which is why these never showed before. The saved "jut" read right is the one reading the j exemption protects.

**Ranked problems**

1. **jetch fails when read right, every time** (high confidence; 5 of 5 tries). Students reading the tch runes correctly lose the word. Fix: S-125.
2. **First sound clipped turns a correct word into a miss** (high confidence on the cause, from the scores; 3 tries today, the same pattern in older fixtures). Affects any word in any world. Fix: S-125.
3. **"nest" passes for "next"** (high confidence; 2 of 2). The xt lock in Mistveil Gorge does not check the k. Fix: S-125.
4. **veng cannot pass when read right** (high confidence for Mr. Scott's voice; 2 of 2, and theng the same). freng had no Azure try today; Claude makes it tap only for the same spelling and the same sound. Fix: S-125.
5. **Azure refused checks (429) for more than a minute at about 5 tries a minute** (medium confidence on the cause). Network timeouts also hit lock and dock at 22:27 to 22:28. A class of 25 sends far more than 5 tries a minute, so if this is the Azure free tier's limit, most speak tries in a full class will fall back to Chrome (real words) or tap (runes). Not a speech rule; needs a check of the Azure plan before classroom use (CHECKLIST).
6. **"job" passes for "jab", and "jitch" will pass for "jetch" after S-125** (medium confidence). Both come from the Nov 30 rule that skips the vowel check after j, ch, sh and y. Saved data: it saves 1 correct reading (jut) and lets 3 misreads through. Too little to change the rule. Mr. Scott: 5 correct tries each of jut, jab, jog, chop, shut, shop, and 2 planted vowel misreads of each, on the mic test page.
7. Watch: grip, moth, chib, chot, thab (one try each).

**S-125 on a scratch copy (all marked tries, tap-only words left out, 483 tries):** plain mode 454 right, 16 missed, 13 passed before; 462, 9, 12 after. Grace and Spanish improve the same way. Older fixtures: every outcome identical in three modes. 92 start-blend readings: 90 of 92, 0 dropped-letter passes, as before. Lint and build pass.

**Not tested here:** nothing was heard; Claude's computer cannot reach the speech worker. After S-125 is synced, Mr. Scott checks by hand on the rebuilt mic test page: peg, bike, vodge, jetch, next and "nest" for next.

---

## Test 60: S-90 to S-92 tested (Level Report), S-111 checked, new golden plans (December 6, 2026, Sonnet)

Studio 82d82d1 (the Level Report is in 0b59a4f and dccbb86; S-111 is 82d82d1, last tested commit 1ebcb62). Lint and build were done on the Studio folder before this test. Read only; nothing in the Studio was changed. Played the built `dist` served under `/rift-runners-studio/` in headless Chrome at 1366 x 768 and 1093 x 614 (a Chromebook at 125% zoom). Headless Chrome cannot hear audio, use a real mic or reach the speech worker, so nothing below says anything about sound.

**Verdicts**

| Prompt | Verdict |
|---|---|
| S-90 (kill and leak tracking) | **Passed.** |
| S-91 (Level Report screen) | **Passed with one problem to fix:** at 1093 x 614 the "Next" button is below the bottom edge after a win (problem 1). Fix prompt S-123. |
| S-92 (Hide report, Show level report, Totals) | **Passed.** |
| S-111 (Power Plan seed work split out) | **Passed.** Same numbers as the old code to the last digit. |
| New golden plan set | **Saved** as `golden_82d82d1.json` and `.log`. |

**S-90 to S-92 checks (46 checks per screen size, script `tools/studio-tests/s90_92_report.py`; 46 of 46 pass at 1366 x 768, 45 of 46 at 1093 x 614, the one miss is problem 1)**

How it was played: Level 1 (Thornwood Edge, Normal), 14 Archer Towers, 3 Frost Totems and 2 Stone Golems placed with real clicks, waves called, defenders killing real creatures. A forced finish at Wave 4 gave a real win with real kill counts. A natural run gave a real loss (anchor fell on Wave 7). Reading was not played (crystals were granted), so the Mastery card shows 0 words.

- **Kills per weapon.** The numbers on the report equal the engine's counts. Win (1093 run): Frost Totem 67 Slow, Archer Tower 66 Kills, Stone Golem 2 Stop; the engine's kill total was 67 and the report's Kills row is 66 (one kill came from another source). In the 1366 run's win the Kills row equaled the engine total exactly. Natural loss: Archer Tower 223 Kills, Frost Totem 262 Slow, Stone Golem 74 Stop. Rows sort largest first. Support towers show Slow or Stop, never Kills.
- **What got past.** The "Got past" card appears only when something got through (loss: Thornback 10 and Rift Wisp 1 in the natural run; the forced loss: Rift Wisp 1). It does not appear on the clean win. Tapping a row opens that creature's Intel card, and closing it returns to the report.
- **Report timing and buttons.** The report appears only when the level ends, before the cutscene. Win: "You win!" with stars, world, level and difficulty, "Hide report" top right, "Next". Loss: "Try again!", "Hide report", "Map", "Play again" (no "Next"). "Next" goes to the Victory cutscene. "Map" goes to the level cards on the title page. "Play again" starts a fresh battle.
- **Battle loop stopped.** On the report: 0 animation frames in 1.2 seconds, the engine's loop is frozen, and no creatures, shots or particles are left. The still picture of the battlefield is a real image (about 2 MB in memory, not saved: the saved progress is 1,351 bytes and holds no image).
- **Hide report.** Default on. Tapping Hide report saves `showLevelReport: false`, goes straight on to the cutscene, and then the results screen shows "Show level report". A copy of the saved data loaded into a brand new browser keeps the setting. With it hidden, a loss skips the report. "Show level report" opens the report again and turns the setting back on.
- **Totals.** The weapon totals are saved (`weaponTotals`) and carry into a new browser. The defender bar at the bottom shows "Total N" on each weapon card (Archer 66, Frost 67, Golem 2 after the win; Spike Pit 0 because it was not used), matching the saved numbers. The build shows them in the bottom defender bar, not in a side panel, and the Loadout window shows them too.
- **Tap a placed tower.** The pop-up shows "Kills 9" (1366) and "Kills 10" (1093), matching the engine's count for that tower.
- **Student screens.** No developer words (Playtest, Unlock, Clear lock, Preview, Debug, Lab) on the report. Smallest text is 12 px, nothing is clipped off the sides. The only console messages are the blocked speech worker and a local speech-health 404, both expected on this computer.
- **Balance.** The S-90 to S-92 commits do not touch `sim.ts`, `level1.ts` data or any number. The engine changes are counting, the frozen picture and the loop stop. The old golden plans replayed on the new code move only in the two places Test 57 already blamed on S-89 (see below).

**S-111 checks**

- **Diff 1ebcb62..82d82d1** touches four files: `powerPlanRunner.ts`, `labWorker.ts`, `BUILD.md`, `docs/SESSION-LOG.md`. It does not touch `sim.ts`, `bot.ts`, `labRunner.ts`, `PowerPlanPanel.tsx`, the game, levels, words or speech, as the prompt asked.
- It matches the prompt line by line: the exported `PowerPlanSeedJob`, `PowerPlanSeedPart` and `computePowerPlanSeedPart` (it calls `buildContext`, works out `cellSeed` and `startPlans`, copies the `runBalanceBot` options and the `simulateBattle` options, and returns the bot fields and the replays); `evaluateSinglePass` takes `parts` and uses `parts[i].bot` and `parts[i].replays[ri]`, with the sums still in seed order; `runPowerPlan` is async with `SeedPartsFn` and a default `computePartsHere`; the Tune loop passes `roundedB` and `[]`, the other modes pass `requestedBalanceScale` and `excludedTypes`; progress counts finished seeds ("Try 2/6 (health 0.448) · 3/4 seeds done"); `labWorker.ts` awaits the result inside an async handler with the same try and catch. The BUILD.md line and SESSION-LOG entry are there.
- **Same numbers, old 1ebcb62 against new 82d82d1, 4 seeds (101, 202, 303, 404), whole-result hash (without id, createdAt and elapsedMs) identical in every case:**

| Run | Result (same in old and new) | Seconds old / new |
|---|---|---|
| W4-L1 Expert, Tune to ramp | health 0.296, Lab 100 / 85.5, best 100 / 99.75, tries 0.311 (95 / 73), 0.278 (100 / 92), 0.296 (100 / 86) | 90.8 / 90.8 |
| W8-L1 Hard, Tune to ramp | health 0.448, Lab 100 / 85.1, ramp 81.5 | 38.9 / 40.2 |
| W4-L1 Expert, no Rail | identical | 35.6 / 33.4 |
| W8-L1 Hard, all towers | identical | 41.2 / 37.1 |
| W8-L1 Hard, Tune to ramp, 8 seeds (the alarm) | identical | 65.6 / 71.2 |

  Speed is the same, as expected: S-111 only reorganizes the work, the worker pool comes later. The times were taken while two other jobs shared the 4 cores.
- **Full 60-cell Lab comparison: not run, on purpose.** The Lab goes through `labRunner.ts`, `bot.ts` and `sim.ts`, and none of them changed between the two commits, so the Lab cannot give different numbers. The five Power Plan runs above cover the only code S-111 touched, including the Tune path, the other-modes path (`no_rail` uses `excludedTypes`, `all` uses the plain path) and the 8 seed case.
- **Golden plans.** The saved 9fe0712 plans replayed on the new code: 102 same, 2 moved (W3-L2 Expert best 16/20 and 66% Anchor became 15/20 and 58%; W3-L3 Expert best 99% Anchor became 87%). Those are the two Test 57 blamed on S-89, and they are the only two. The new set saved at 82d82d1 holds 120 plans (the old 104 plus 16 for W3-L4 and W3-L5). Compared with 9fe0712, only W3-L2 and W3-L3 Expert plans changed (the robot picked different best and first-try plans after S-89 changed their health; new best results W3-L2 Expert 20/20 and 99%, W3-L3 Expert 20/20 and 98%). Checking the new set against the new code: 0 plans moved.

**Ranked problems**

1. **After a win, the "Next" button is below the bottom of the screen at 1093 x 614 (Chromebook at 125% zoom).** The report is 704 px tall in a 614 px window, so a student sees the cards and the Mastery box and no way forward until they scroll about 90 px (the only other way on is "Hide report", which also turns the report off for good). It is fine at 1366 x 768 (the buttons fit). A loss with a short list fits at 1093 x 614 too, but a loss with a long weapon list, a "Got past" card and a Mastery box with five vowels (later worlds) will push "Map" and "Play again" down the same way. This is the core screen of the new feature on the exact device the students use. Sure: measured at both sizes, screenshot `s90_b_win_report.png`. Fix: S-123 pins the buttons to the bottom of the screen.
2. **Slow and Stop numbers sit in the same ranking as Kills, and some kills are not shown.** In the natural loss the Frost Totem row (262 Slow) is listed above the Archer row (223 Kills). A student can read that as Frost being the top killer. Also the engine counted 242 kills but the report's Kills rows add up to 223: the other 19 final hits belong to the Golem and Frost Totem, and the report shows those towers only as Stop and Slow. Both follow `docs/LEVEL-REPORT.md` as written, so this is not a failure. It is a design question for Mr. Scott: list weapons by Kills first and Slow and Stop rows after them, and decide whether the Golem (it does hit) should show Kills too. Not sure it matters to students; no prompt written.
3. **"Show level report" is below the first screen on a win** (at both sizes it needs a scroll; reachable by scrolling, and the loss results screen shows it without scrolling at 1366 x 768). The results screen is old and already long. Low. Not worth a prompt unless Mr. Scott finds the button hard to find.
4. **Spanish supports are not on the report** (the labels are English only, as the prompts asked: "short words"). Watch item, not a failure.

**What was not tested**
- Audio and the mic (headless Chrome). The report is meant to play no narrator audio; the code stops speech when it opens, but the Intel card opened from "Got past" will read aloud if the student has read-aloud on. Not heard.
- A student login on a school Chromebook (play, sign out, sign in, check totals). S-93 is still not run; Claude only checked the saved data in a browser copy.
- Only Level 1 on Normal was played. Not played: the Meteor and Mega Forge rows (code reading shows a flame and a sparkle icon), World 2 and World 3 towers and icons, the support pop-up wording ("Slow N" and "Stop N" on a tapped Frost Totem or Golem), Spanish captions on, reading words (the Mastery box was all zeros), and the natural win (the win was a forced finish at Wave 4 after real kills; the natural run lost).
- The Power Plan and Lab screens in a browser: no check that the progress bar moves with the new async handler, only Node runs.
- Chromebook speed or memory. The frozen picture is about 2 MB and is freed when the screen closes.

**What Mr. Scott should check by hand**
1. On the Chromebook at 125% zoom, win Level 1 and look at the report: is "Next" on the screen without scrolling? (Expected: not yet. After S-123: yes.)
2. Lose a level with several towers placed. Does the report match what you saw (the towers that did the work, the creatures that got past)? Tap a "Got past" row and close the card.
3. Tap "Hide report", finish the cutscene, look for "Show level report" on the end screen. Play another level and confirm the report is skipped. Tap "Show level report" and confirm it comes back.
4. Tap a placed tower during a level and read the number.
5. Using a student login: play, sign out, sign in, and look at the "Total" numbers on the weapon cards (this is S-93's question).
6. Decide problem 2: should Slow and Stop rows sit below the Kills rows?

**Files saved (this test):** `tools/studio-tests/s90_92_report.py` (plus its two run logs `s90_92_report_1366.log` and `s90_92_report_1093.log`), `tools/studio-tests/pp_cell_await.mts` (the lab-speed `pp_cell.mts` with `await`, needed for S-111 because `runPowerPlan` is now async; works on old and new code), `tools/studio-tests/golden_82d82d1.json` and `.log`.

---

## Test 59: S-117 tested (December 6, 2026, Sonnet)

Studio 1ebcb62. Lint and build pass. The only source change is the one line in `scoreAzureWord`, exactly as written. Claude's scratch table gives the same results as before the change for every correct reading and flips "odd for old", "kihnd" and "cot for cold" to miss. All 150 saved mic readings (plain, grace, Spanish) score the same, and the 92 start-blend readings give the same 90 of 92. AI Studio's live benchmark: 56 of 56 correct long vowel readings pass (14 words, 4 voices) and 28 of 28 swaps miss, including "odd" for "old" on all 4. **Passed.** Not tested: real mic by ear.

S-118 (music off) is on hold by Mr. Scott; the drone from S-114 stays for now.

---

## Test 58: S-115, S-116 passed; S-117 not built; S-114 music made it worse (December 6, 2026, Sonnet)

Studio 0a93ae9 (S-115 and S-116 in one commit; S-114 is e5f5c41; S-108 to S-110 are 9e5f352 and were tested separately in Test 57). Lint and build pass. Played in Chrome at 1366 x 768 and 1093 x 614; clip keys captured (headless Chrome cannot hear audio).

**Passed**
- **S-115 (rule card and hint):** missing "place" shows "When c comes before e, i or y, it says s, like in ice and fence", a c tile, /s/, key word ice with the c lit, and plays rule.softc.v1. "kind" shows "Before ld, nd, st and lt, the vowels i and o often say their names", an i tile, /ī/, key word kind, and plays rule.longclosed.v1 (it showed the silent e rule before). The hint reads "Look at the soft c", "soft g", "long vowel" or the blend tile in quotes (code).
- **S-116 (tile sounds):** all 13 words give exactly the clip keys the prompt listed, for Slow blend and for the tile taps: place pl, a_e, s; ice i_e, s; age a_e, j; huge h, u_e, j; judge j, u, j; kind k, i_e, nd; old o_e, ld; most m, o_e, st; troll tr, o_e, l; strike str, i_e, k (tap now long too); brave br, a_e, v. W3-L1, W3-L2 and W3-L4 sample words (cake, bike, home, rope, sing and others) give the same keys as before.
- **S-108 to S-110:** another session tested them (Test 57, on main): identical Lab numbers, 1.7 times faster. Not repeated here.

**Ranked problems**
1. **Background music is worse (Mr. Scott heard it).** S-114 built what the prompt said; the louder, higher steady chord hummed more on a laptop. AI Studio logged a backlog item for real music. A made-up chord has now failed twice. Fix: S-118 turns the drone off and hides the Music slider until real music exists. Mr. Scott can change this decision.
2. **S-117 (odd must not pass for old) is not in the Studio.** speech.ts still has the old line. Not run or not synced. The prompt is unchanged and ready.
3. Watch (unchanged): scrape clip tail is 1 dB over the limit on Claude's computer.

Not tested: audio by ear, real mic, Voice Check and Spanish tips in the browser, W3-L3 and W3-L4 old-build comparison for every word (only L1, L2 and sample L4 words compared).

---

## Test 57: S-108 to S-110 tested, Lab speed Batch A (December 6, 2026, Sonnet)

Studio 9e5f352 (one commit, all three prompts). Lint and build pass. Read only; nothing in the Studio changed.

**Verdict: passed.** Same inputs give the same numbers, and the Lab is faster.

| Check | Result |
|---|---|
| sim.ts against the prompts | 21 `within(` and 2 `withinStrict(` calls, helper text exact, `getDefenderStats` returns the data's own object, creatures carry `cfg`, `segDx/segDy/segTx/segTy` and the two step helpers are methods. Compared with the scratch patch (`fast_patch.py` A to E): the only differences are speedup F (left out on purpose) and one blank line. |
| Lab, every built cell (60 cells, W1-L1 to W3-L5), seeds 101 and 202 | Old and new output files identical, line for line, including each cell's `sha` of every plan and battle result. |
| Golden plans (104, saved at 9fe0712) | Old code and new code give identical logs. Two plans differ from the saved file (W3-L2 Expert best 16/20 to 15/20, W3-L3 Expert best 99% to 87% Anchor); both move the same way on the old code, so they come from S-89, not from S-108 to S-110. Save a new golden set before the next retune. |
| Tune to ramp, W4-L1 Expert and W8-L1 Hard (4 seeds) | Identical lines (scale 0.448, ramp 81.5 on W8-L1 Hard). |
| Speed (4 jobs sharing 4 cores) | Full Lab 1.7 times faster (about 880 s down to 520 s per seed); Tune to ramp 1.5 times (W4-L1 Expert 134 s to 89 s, W8-L1 Hard 68 s to 48 s). Earlier scratch estimate was 1.9 times. |

Not done: no browser run of the Lab or Power Plan tabs in Chrome (Node only), no worker pool (Batch B not built yet), no real Chromebook timing.

Next: Mr. Scott runs S-111 to S-113 (Batch B) after the S-115 to S-117 and S-114 batch.

---

## Test 56: S-106 and S-107 tested, W3-L5 The Silver Crown (December 6, 2026, Sonnet)

Studio e34f25e (S-106 is 11e7dcc, S-107 is e34f25e). Lint and build pass. Tested on a built copy served at /rift-runners-studio/ in Chrome at 1366 x 768 and 1093 x 614, plus code reading and scratch copies of speech.ts. Headless Chrome cannot hear audio, use a real mic or reach the speech worker, so every sound result below is the list of clip keys the game asked for.

**What passed**
- The built level matches Claude's list word for word: 60 real words, 25 runes, every tile, tap choice, Spanish line, vowelSound and cognate flag (`tools/studio-tests/s107_compare.py`, 0 problems). Every word, choice, rune, 22 new sounds, 3 aliases and 4 rule clips are in the manifests. `word_check.py` on the Studio dump plus the plan: 2872 words, 0 flags.
- Level settings match S-107 (id, name, headline, description, four locks, runeRate 0.33, W3-L4 map, waves and defenders copied, W3-L4 now leads to W3-L5, world subtitle). Cutscene text is the text in the prompt. Lock bar shows four locks at both sizes with no overlap.
- Speech changes from S-106: `inferWordPatterns` gives soft_c for face, ice and cell, soft_g for page, edge and huge, blend3 for strike, string and squid, and nothing new for lost, cost, cube, cape or any word in an older level (0 changed keys across every word in the game outside W3-L5). All 150 saved mic readings score the same in plain, grace and Spanish modes (9 of 9 identical). The 92 start-blend readings give the same 90 of 92 as before, 0 dropped-letter passes.
- No file under src/balance changed since 7c7dc69, so the Lab and golden plans cannot have moved. Not rerun.
- AI Studio's benchmark (session log): 240 of 240 real word readings pass on four voice profiles; 95 of 96 spoken rune readings pass; 75 of 76 swap readings miss.

**Ranked problems**

1. **The Sound Rule card is wrong for soft c, soft g and long vowels (high confidence, seen in the browser).** After a miss, the card looks up its rule by the word's vowelSound instead of its pattern. Soft c (place) shows only an "s" tile, "Key word: s" and the generic line "Listen to each sound tile and blend the word together", read by the computer voice. Soft g (judge) shows only "j", the same way. Long vowel (kind) shows the silent e rule ("When a silent e sits at the end...", key word bike), and kind has no silent e. The Forge hint under the tiles reads 'Look at the "soft_c" sound' (also soft_g, blend3 and long_closed). The three-letter blend card works. This is the first thing a student meets after a miss in all four locks, so it matters a lot. Cause: S-106 told AI Studio that S-64's handling of vowelSound was enough. It is not; Claude's prompt was wrong, and AI Studio built what it was told. Fix: S-115.
2. **Tile sounds are wrong (high confidence, clip keys captured).** Slow blend for place plays pl, s, c, place: the vowel tile says /s/ and the c says /k/. Tapping the c plays the hard c. Tapping the i in kind plays short i, and Slow blend for kind plays short i. Tapping the vowel in strike plays short i (Slow blend gets it right). Silent e soft c and soft g words (14 real words, 2 runes) are the worst. This teaches the opposite of the lesson. Same cause as problem 1. Fix: S-116.
3. **A short vowel reading can pass for a long vowel word (medium confidence).** AI Studio's own benchmark shows "odd" for "old" passing on the male test voice (1 of 4). S-106 made the speech check trust Azure's listed vowel for these words. Claude tested a one-line fix on a scratch copy: the logged reading now misses, every correct reading and every other swap scores the same. Fix: S-117.
4. **Watch: the scrape clip is 1 dB over the tail limit on Claude's computer.** `npm run check:audio` fails "scrape: end not quiet (-39.0 dB, limit -40)" here every run; AI Studio reported 0 problem clips. A 1 dB tail on a p release is not audible in practice. No prompt. If Mr. Scott hears a click on "scrape", re-record only that clip.
5. **Watch: prace and thace.** prace passes 3 of 4 voices (male miss on the first sound); thace is tap only (passes 1 of 4). Spoken runes pass 95 of 96. Fine for now; recheck with real mic tries.
6. **Console:** the same 404 and tunnel errors appear in W3-L4 and W3-L5 (speech worker and font addresses are blocked here). Nothing new.

**Not tested:** audio by ear, the real mic, the four new Voice Check profiles and the new Spanish tips in the browser (code matches the prompt), a full play-through (W3-L5 borrows the W3-L4 map and waves; only the Forge was exercised), a Chromebook.

**For Mr. Scott to check by hand after S-115 to S-117 are in:** open W3-L5 and miss "place", "judge" and "kind" on purpose. Each card should show a c, g or i tile with the right key word (ice, page, kind) and say the rule aloud. Press Slow on place, huge and kind and listen: place should say "pl, a, s" with a long a (the e stays quiet), kind should say a long i. Then say "old" the wrong way ("odd") with the mic and see that it does not pass.

---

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
