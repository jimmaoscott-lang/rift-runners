# Session Log

Newest entry at the top. Each session adds one entry.

---

## Dec 24, 2026 (thirteenth part, Opus): Rift Seal questions and reading the passage

Mr. Scott asked for the Rift Seal questions to be checked the way the battle orders were, with the fixes as a prompt. Studio dfa11ff, read only. [Test 184](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Found:** a blind reader guessed 33 of 40 with no passage, and the title on screen gives 7 answers.
- **Claude's calls (reading instruction):** the Seal gets a stricter rule than battle orders. All three choices fit the whole sentence, and the answer is never in the title or an earlier question. Recorded in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md).
- **Prompt [S-414](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)** is ready, prewritten, no new clips. The tap check tables in the four ORDERS-AND-SEAL docs hold the new questions.
- **Left open:** the World 7 and 8 Seals are not written yet; use the same rule and the same blind test.
- Not tested: audio by ear, a Chromebook, students.

---

## Dec 24, 2026 (twelfth part, Opus): battle orders and reading the whole sentence

Mr. Scott asked whether any battle order can be answered without reading the whole sentence, with the fixes as a prompt. Studio dfa11ff, read only. [Test 183](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Found:** yes, mostly in Worlds 6 and 7, where wrong choices were sound-alikes that do not fit the sentence.
- **Claude's calls (reading instruction):** every choice must fit the words next to the blank. This replaces "sound-alikes where possible" from Dec 10. Recorded in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) and stage 1 of [LEVEL-WORKFLOW.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/LEVEL-WORKFLOW.md).
- **Prompt [S-413](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)** is ready, prewritten: 173 orders, no new clips. The key lists in `tools/battle-orders/` hold the new choices, except six World 3 boss and Saltglass Shore orders that have no key list there. Shifting Sands: 16 orders fixed at the source.
- **Left open:** the Rift Seal checks have not been looked at this way.
- Not tested: audio by ear, a Chromebook, students.

---

## Dec 24, 2026 (eleventh part, Opus): scout report questions and wording

Mr. Scott asked for the scout report questions to stop all asking "What will come first?", and for the older wording to be fixed. Studio dfa11ff, read only. [Test 182](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Found:** the "What will come first?" fix was already in the game (S-292, S-297). Left over: four World 6 levels with the same three questions in the same order, "close it out" in 13 reports, and a Vault Gate report that is false on Easy.
- **Claude's calls (reading instruction):** each World 6 level now has its own order of question kinds; Vault Gate Wave 6 asks what the clock does to the swarm. Recorded in [DESIGN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md) sections 27 and 32.
- **Prompt [S-412](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)** is ready, prewritten ([studio-code/S-412](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-412)). It can run before or after the others. The word sources in docs/ already hold the new text.
- **Left open:** check the battle orders the same way (can one be answered from a word's place without reading?).
- Not tested: audio by ear, a real mic, a Chromebook.

---

## Dec 24, 2026 (tenth part, Opus): the mic rule for Worlds 1 to 5

Mr. Scott asked what could move with no AI Studio time, then said to fix the open mic rules. Studio dfa11ff, read only. [Test 181](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **New robot voice run:** 236 new words, 3,870 clips, 74.5 minutes of Azure audio (about $1.25), 0 failed answers. Saved answers: [tools/robot-voice-test/2026-12-24-w1-w5](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-24-w1-w5).
- **Found:** wrong readings pass 17% of the time in World 1, 21% in World 5, and 36% for a wrong vowel after j, ch, sh or y.
- **Claude's call (reading instruction):** no new miss rule. A doubtful vowel opens the one-tap Sound check, as in S-406, because a few right readings look the same to the checker. Prompt [S-411](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten ([studio-code/S-411](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-411)); it needs S-406 built first.
- **Result:** held-back words 81 of 396 to 39; about 4 in 100 right robot readings get the tap, about 3 in 460 of Mr. Scott's own. `s411.test.mts` 8 of 8; browser check passes at three sizes.
- **Left open (rank 2, mic only):** sh for ch and v for b in World 5. Azure's answer does not show them; trial rules cost more taps than they caught.
- **Next:** when AI Studio time opens: S-406, then S-411, sync; Claude tests the synced code (Sonnet). Other no-Studio jobs offered: scout report questions (Opus), Spanish review page rebuild, office tidy.
- Not tested: a student voice, a Chromebook, audio by ear.

---

## Dec 24, 2026 (ninth part): a look at the Settings screen

Mr. Scott asked how to organize the Settings screen better, mostly the part students see; he finds it confusing and some parts are no longer used. Studio dfa11ff, read only: code read, lint and build pass, screen opened as a new student at both sizes. [Test 180](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/settings-student-2026-12-24.jpg).

- **Found:** almost three screens of scrolling at Chromebook size; the voice picker is dead (only Leda has recorded lines); the mic tester lets a student save a wrong reading as right with no lock (rank 2); three teacher or developer rows on the student screen; out-of-date help lines.
- **Claude's calls (reading instruction):** Speak First Tries, Spoken Runes, the mic tester and Reset All Voice Fits go behind the teacher lock.
- **Mr. Scott said yes.** Prompts [S-408, S-409, S-410](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md) are written (no prewritten code: all three change what a student sees). New check: `tools/studio-tests/settings_check.py W H`; it fails 12 lines on today's build, as it should. The decision is in AI-STUDIO.md.
- **Claude's calls:** students see "(Voice fit on)" in place of the three developer tags; all student text 14 px or larger; a saved non-Leda voice loads as Leda.
- **Next:** after the sync, run the check at both sizes and the Claude tests lines of the three prompts (Sonnet).
- Not tested: audio by ear, a real mic, a Chromebook.

---

## Dec 24, 2026 (eighth part): the S-404 robot voice test

Mr. Scott asked for the test (after asking whether the Fable session had covered it: it had not; no prefix words in any saved answer). [Test 179](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 240 clips, 5.3 minutes, all answered. Studio dfa11ff, read only; scratch copies for S-404.

- **Result:** S-404 marked ready. Older answers unchanged; unit test 12 of 12.
- **Claude's call:** accept that "thislike" passes for dislike (the checker hears right readings the same way). The decision line in the prompt now says "Another prefix the checker can hear".
- **Weak:** "relock" opens the Sound check without the browser's text; raystart passes 3 of 5, as today.
- Not tested: a real mic, the browser's speech text, a Chromebook.
- **Next:** Mr. Scott runs S-404, S-406, S-407 when AI Studio time opens.

---

## Dec 24, 2026 (seventh part): the card check and the clip prompt S-407

Mr. Scott pasted his learning card list: 71 OK; redo rule.cvc (O ending rushed), rule.blend.v2 (most sounds clipped short or missing) and rule.blend3.v1 (str clipped). Studio dfa11ff, read only.

- **Measured:** the later blend sounds hold 0.12 to 0.3 s of sound (bl and gr hold 0.38). The audio really is that short in the sprite; the manifest does not cut it off. snd:o holds 0.28 s.
- **Claude's call:** record the sounds again, not the three rule lines. thr is included (0.12 s, same fault), though no card he marked plays it.
- **Prompt S-407** written: 18 sounds and glad, crab, snap, twin, into words2. The four words are added to `docs/word-ipa.json` (check:audio reads it).
- Read "O ending" as the o example's sound, "as in on". If he meant something else, he should say.
- Not tested: audio by ear. No browser run (audio only).
- **Next:** Mr. Scott runs S-406 and S-407 when AI Studio time opens; then a Sonnet session tests and rebuilds the learning card page.

---

## Dec 24, 2026 (sixth part): the learning card page, End and Word buttons (Opus)

Mr. Scott put S-406 on the wait list (no AI Studio time). He is going through the learning cards and found the word after "as in" missing on many World 6 and 7 cards. He asked for a way to hear the ending alone.

- **Cause, the page and not the game:** the page loaded only `words`; since S-337 the game has two packs, and 18 example words (fantastic, lion, 16 in World 7) are in `words2`. The page also played "as in" on word-part cards (World 6 and 7), where the game plays the rule line and then the student's own word part by part.
- **Fixed in `tools/rule-card-check`:** the page loads every pack the game lists; each example has "all", End and Word buttons; word-part cards say how the game plays them; an example word with no recording gets a red "no clip" tag. Page test: all pass at both sizes (58 checks).
- **Real gap:** glad, crab, snap and twin (World 2 blend cards) have no recording in the game. On the checklist for the next clip prompt.
- S-406 Status line now says "ready, on the wait list".
- Not tested: audio by ear.

---

## Dec 24, 2026 (fifth part): the World 6 mic rule, second pass (Opus)

Mr. Scott asked for the second pass on the World 6 mic rule from Test 177, tested on the saved answers, and the prompt.

- **Finding:** in Azure's answers about half of the passing wrong readings cannot be told from right readings. A stricter miss rule would refuse about 1 good reading in 20.
- **Decision (Claude):** a doubtful sound opens the Sound check that already exists (the word's own three choices). It is never a miss by itself. Recorded in DESIGN.md section 18b.
- **Method:** half of the Dec 24 words were held back by a hash of the word before any limit was set. Limits were set on the rest, then checked once on the held-back half.
- **Result (Test 178):** held-back words 11 of 28 wrong readings fall to 6; 8 of 201 right readings get a tap. Mr. Scott's 62 real-voice tries: 0 taps. Pass and miss change nowhere. Browser test 42 of 42 at three sizes.
- **Prompt S-406** is ready, with prewritten code in studio-code/S-406. It runs alone, any time. S-404 fits before or after it.
- Still open: 20 of 92 wrong readings pass with no check (Azure's limit), rank 2 for the mic only.
- Not done: the mic test page was not rebuilt (it shows pass or miss, which did not change). No Studio change yet.
- **Next:** Mr. Scott runs S-406 and syncs; then a Sonnet session tests the synced code. Shifting Sands still waits for its map.

---

## Dec 24, 2026 (fourth part): the speech checker answers again

Mr. Scott pasted Microsoft's Azure Speech quotas page and asked whether it helps. Then he showed the game scoring the rune gloof with Azure.

- **The checker works.** One clip of "map" from Claude got a full Azure answer. Claude's first clip got azure-400 because of its file header (ffmpeg's default); the same sound saved with `-c:a pcm_s16le -bitexact` passed. Claude first told him Azure was still down; that was wrong.
- **Not known:** why every clip was refused on Dec 23. The chart then read 17,600 of 18,000 seconds, so the free limit may still be close.
- **From the quotas page:** Free limits cannot be raised; Standard has no monthly stop and allows 100 checks at a time; the switch can take several hours; a second resource in the same region adds nothing. Advice given: switch to Standard a day before class use (already his Dec 7 decision).
- No Studio change, no prompt. Checklist and status corrected.
- **Then (Test 177):** his 10 Rune Hall mic words had no problems; his 60 real-voice words were all accepted; Claude ran the 635 waiting World 6 robot clips (0 refused checks). Right readings 98% credited; 29 of 53 wrong readings still pass, so the World 6 rule needs a second pass (Opus). Answers saved in tools/robot-voice-test/2026-12-24.
- **Later the same session: Mr. Scott switched Azure Speech to Standard.** Check: 8 of 8 single clips answered (both file headers, so the header guess above was wrong); 6 at once gave 5 answers and 1 azure-400; 3 at once gave 2 and 1. The stray azure-400 is a watch item. Robot voice free-hours rule retired.

---

## Dec 24, 2026 (third part): the Shifting Sands brief, W7-L4 stage 1 (Opus)

Studio dfa11ff, read only (lint and build pass; nothing played in a browser). Brief: [docs/BRIEF-W7-L4.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L4.md). Orders: [docs/W7-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-ORDERS.md). Sketch: [docs/W7-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-map-sketch.png). S-404 was not run.

- **Words:** 64 real and 12 made-up, 0 flags. graph, ph, transport and transform are out. Other prefixes with the roots (con-, in-, ex-, sub-, inter-) stay as plain syllables until W8-L1 teaches what they mean.
- **Map:** one door, one shared road, then the road splits in two round a sand pit and stays split. Score 0.92.
- **New rule:** only light hurts a Sand Wraith; an Ion Beam hit makes it solid for 3 seconds. The game has no code for it yet.
- **Waves:** the first mix was too many weak creatures (Easy stuck near 78%, the Ion Beam useless in the best plans). The draft has 60% of those counts and health like Gilded Crypt's.
- **The compact two-Chrono plan won Expert again** (7 to 9 of 10). Chrono harm 0.4 on this level settles it, as on Gilded Crypt.
- **Checker:** `check_passages.py` now knows the word wraith. Four older order pages still give 0 flags.
- **Tools:** `tools/power-plan/step9w7l4/` (README there). `docs/word-plan.json` has the new pool; **do not run `tools/word_plan/build.py`.**

**Mr. Scott answered the same day: yes to all four questions** (recorded in the brief, AI-STUDIO.md and DESIGN section 36). He ran out of AI Studio time before painting the map.

**Start here once the map is synced (Opus, stage 1b).**
- The first stage 2 prompt tells AI Studio to add his four answers to the decisions section of its `BUILD.md`.
- Trace the map (`tools/placement/README.md`; copy `tools/placement/w7l3/`). Scratch copy: add the traced ground, run `patch_phase.py`, set `MAP=./map_traced.json`.
- Repeat on the traced map: robot sweeps, plans A, C and E on 40 rolls, Rule 3 on four seeds, the 26 walls plus `search.mts`, Test Plans.
- Settle the three open items in the brief, section 12, in the order given there.
- If a scout report stops being true after a wave change, fix it and run `check_passages.py` again.

## Dec 24, 2026 (second part): Gilded Crypt closed (Opus)

Studio dfa11ff, read only. [Test 176](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). His listening and play passed. Golden set saved. His Expert plan is saved as one way to win; the Lab does not repeat it with a guessed buying order. He will do all the learning cards in one batch later.

**Start here for the W7-L4 Shifting Sands brief (Opus, stage 1).** Copy the shape of [BRIEF-W7-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md); Lab tools are in `tools/power-plan/step9w7l3/` (README there; `BUILT=1` runs a built level).
- **Lesson:** -tion and -sion, -ture, -able and -ible, and eight Latin roots (port, struct, ject, rupt, spect, dict, tract, form). About half middle school words ([DESIGN section 33](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)). Made-up word share 0.15, as in World 7 so far (the old draft says 0.32).
- **Pool draft:** [WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md), W7-L4. Fix in it: graph, photograph and "ph says f" move to W8-L2; transport and transform use trans-, which waits for W8-L1; machine splits ignore the ending or the prefix (rea-dab-le, ag-re-eab-le, tran-sport, res-pect). Decide which prefixes with roots (con-, in-, ex-, sub-, inter-) can stay before W8-L1 teaches them.
- **Do not run `tools/word_plan/build.py`:** it wipes the pools the briefs wrote.
- **Tower:** the plan's newest tower is the Ion Beam (a laser that ignores shields). **Creatures:** Sand Wraith (phases) and Shadow Twin (hidden, splits). Check the numbers in the Studio's `src/balance/planned/` and [POWER-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/POWER-PLAN.md): this level was once unwinnable (phasing, hidden and laser-proof creatures together) and was cut in fix round 3.
- **Lesson from W7-L2 and L3:** the locked plan's waves were too heavy and had no fliers. Weigh them on the sketch first. Look for a small bunched plan that wins Expert too easily.
- **Keep:** Arc Spear and Gamma Burst stay locked (`lockedSpecs`); the Anchor badge clear of the Rift Locks bar at 1366 x 650 and 1093 x 500; no flashing in any look.
- **Also open:** the new roots need a robot voice test of their mic rules once the free hours are back (about Jan 1), with S-404.

## Dec 24, 2026: the Gilded Crypt clips, W7-L3 stage 4 (Opus)

Studio dfa11ff, read only. [Test 175](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): 140 clips and 5 rule lines in, nothing older moved, both listening pages rebuilt. Mr. Scott keeps the white hit blink on the other towers. S-405 is skipped (Mr. Scott: the looks are fine).

- **Tools:** `tools/studio-tests/w7l3/cardwords.mts`; `dump_rules.mts` now knows the "What a prefix is" card.

**Start here once he pastes his listening list (Sonnet).** Fix or swap the clips he marked wrong, then close the level (golden set, stage 9). Do not re-flag the Test 174 look problems.

## Dec 23, 2026 (ninth session): Gilded Crypt tested, W7-L3 stage 6 without the clips (Opus)

Studio bd431ac, read only. Full report: [Test 174](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **S-395, S-396 and S-400 to S-403 pass.** Five equal my code byte for byte; S-403 is drawing only.
- **No rank 1 or 2 problem.** Three rank 3 look problems, all in one function, are fixed in [S-405](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Two of them came from my S-400 code.
- **Flashing:** measured on real pixels. The new looks stay under the limit.
- **Older levels:** 1,056 battles replayed on the old and new builds, 0 different. This replay does not depend on how old a saved plan set is, so it also covers World 4, whose sets are stale.
- **Test mistakes caught:** the first Wave 7 run was stopped by a tip card and measured nothing; the ring check counted after the ring had faded; the crowd check first used a cutoff I had picked myself, and now uses the web safety limit.

**Start here once S-397, S-398 and S-405 are synced (Sonnet, stage 4).**
- S-405: `apply_edits_check.py` against bd431ac; `s403_looks.py` parts r and s; `w7l3_play.py` part b.
- Clips: `s396.test.mts` with WORLD=1 CLIPS=1, `w7l3_words_play.py` with CLIPS=1, check:audio (words2 should be 893).
- Rebuild the listening page and the learning card page. Swap any clip the voice could not say.
- At stage 9: save a golden set, close the level, then the W7-L4 brief (Opus).

## Dec 23, 2026 (eighth session): Gilded Crypt prewritten and tested, W7-L3 stage 2 (Opus)

Studio ea4c66b (the three sprites, art only), read only. Full story: [brief, section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md).

- **Prompts S-395 to S-398 (Words) and S-400 to S-403 (World) are ready**, top of [STUDIO-PROMPTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). There is no S-399. S-404 (the prefix mic rule) waits for the robot voice test.
- **A change from the plan:** the robot voice test was meant to come before the Words batch. The mic rule is now its own prompt, so the words and the world do not wait for January.
- **Balance** on the built level matches stage 1b. No health or wave changed.
- **Found and fixed before any prompt was run:** Wave 4 report count, a blink from the glow damage, the Rift Anchor badge in short windows.
- **Housekeeping:** finished Vault Gate and Overlord Spire prompts moved to `docs/archive/STUDIO-PROMPTS-ARCHIVE.md`; Dec 19 to 22 news moved to `docs/archive/STATUS-news-2026-12-23.md`.
- Not tested: a real mic, audio by ear, a Chromebook.

**Start here once S-395 to S-398 are synced (Sonnet, stage 4).**
- Compare the Studio's `src` with the packages (`tools/studio-tests/apply_edits_check.py`), then `s395.test.mts`, `s396.test.mts`, lint, build, check:audio (words2 should be 893).
- `CLIPS=1` with `w7l3_words_play.py`. Rebuild the listening page and the learning card page. Swap any clip the voice could not say.
- If the World batch is in too: `s400_402.test.mts`, `w7l3_play.py`, `anchor_badge_all.py`, `s396.test.mts` with WORLD=1, then save a golden set at stage 9.

**Start here about Jan 1 (Opus):** the [robot voice test](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/robot-voice-test/w7l3/README.md) for S-404.

## Dec 23, 2026 (seventh session): the Gilded Crypt map traced, W7-L3 stage 1b (Opus)

Studio 88eb4c1, read only: lint and build pass. No browser test (the sync is one picture and a log line; no game code changed since Test 173). Full story: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md).

- **Trace:** no redo. Three roads, 957 tower spots, score 0.96 ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-map-traced.jpg)). Tools in `tools/placement/w7l3/`. The Lab and the trace agree on every spot.
- **Compact plan settled:** more Hornet Drones did not separate it from the full plans. Chrono Tower harm 0.4 on this level only does: 0 of 40, against 39 of 40 before. Full plans keep 35 to 40 of 40.
- **Health:** 0.14 / 0.28 / 0.30 / 0.38. Hard moved from 0.32. Waves are the draft waves, so the scout reports hold.
- **Normal stays 0.28:** the fixed plans that lose there lose at 0.20 too.
- **Found:** Kill box and Golem trap lose Easy now, because the Lab builds them at the first join and the east road never passes it. Kept; it is the map's idea.
- **Tool fix:** `planopt.mts` no longer lets a plan buy a locked specialty (the Lab quietly swaps it for the other one, so older saved plans show an "a" that was played as "b").
- Not done: the Test Plans alarms list. The three sprites are not banked.

**Start here for W7-L3 stage 2 (Opus).** Read the brief, sections 1b, 6, 10 and 12.
- Scratch copy: the Studio plus `tools/placement/w7l3/buildGround_w7l3.ts`, then `patch_rad.py`, then `patch_chrono.py` (`step9w7l3` README).
- Prewrite the Chrono harm rule (`trapPower.chrono`, read by the ring in the game and the Lab), the glow in game, Lab and robot, and three rifts with groups on road 2 (path 2). Prove the older levels do not move.
- Write the tap choices for 76 words, count the clips, check the rule cards.
- The robot voice test waits for the Azure hours (about Jan 1). It comes before the Words batch.
- Look at: creatures crossing the lighthouse lantern, the west and east swirls below their roads, the Anchor badge at 1366 x 650, `sprite_holes.py` on the three sprites once banked.

---

## Dec 23, 2026 (sixth session): the Gilded Crypt brief, W7-L3 stage 1 (Opus)

Studio e17936f, read only: lint and build pass. No browser test (no game code changed since Test 173). Wrote [docs/BRIEF-W7-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md), [docs/W7-L3-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-ORDERS.md), the pool in `docs/word-plan.json`, the Level 3 part of [ART-LIST-W7.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md), [DESIGN section 35](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md). Lab tools: `tools/power-plan/step9w7l3/` (README).

- **Reading:** four locks (un-; re-; pre-; dis- and mis-), 64 real words and 12 made-up words at 0.15 (the start notes said 0.30; World 7 has used 0.15 since Vault Gate), 33 middle school words, every word split at the prefix. 48 orders and 6 scout reports, 0 flags. `check_passages.py` now reads prefixes and allows a level's own pool words; four older order files give the same counts.
- **Tower:** Gamma Ray (the radiation beam). Glow 5 seconds, one at a time, no armor stops it. Changed from the plan: it hits fliers too (ground only it was a weak buy). The robot must be taught to count the glow or it never buys the ray.
- **Map sketch:** three doors, two joins, score 0.93. Waves 40% lighter than the locked plan (which was unwinnable on three roads), a quarter fliers.
- **Draft health on the sketch:** Easy 0.14 at half counts, Normal 0.28, Hard 0.32, Expert 0.38 with 10% more creatures. Rule 3 passes (worst: Chrono 9 under).
- **A mistake caught:** `tools/word_plan/build.py` rebuilds the word plan from the Dec 6 sources and wipes the pools the level briefs wrote. It was run once, the two files were restored with git, and the pool was written again and rechecked. Never run it; the step9w7l3 README says so.
- Not done: no commit touched the Studio; tap choices, clip count, the alarms list, a search for the best compact plan.

**Start here for W7-L3 stage 1b (Opus), once the painted map is in the Studio repo.**
- Mr. Scott answered yes to all four questions (Dec 23); recorded in the brief, DESIGN section 35 and `AI-STUDIO.md`. The first Gilded Crypt prompt tells AI Studio to add them to its `BUILD.md` decisions.
- Trace the map as on Rune Hall (`tools/placement/w7l2/` is the model), three roads this time.
- **The open item:** two Chronos (Decay Field) with two Arc Lances or two Gamma Rays, a Lens and all six road traps, bunched by the last road, win Expert 0.38 10 of 10 and 9 of 10 on the sketch. Fix order: a middle amount of Hornet Drones in Waves 4 to 6, then a slower Decay Field on this level only, then Expert health. Search the plan with `search.mts` and use 40 rolls to compare.
- Find a plan A that wins 8 of 8 (the draft wins 7).
- **Normal:** the robot's plans win 66% at 0.28 but most fixed Test Plans lose and random plans win 1 of 40. Decide between 0.28 and 0.24, or thin the wisps.
- For stage 2: the game has never drawn three rifts or a group on road 2; the glow needs prewritten sim and robot code (`patch_rad.py` is the tested model); tap choices for 76 words; count the clips; `sprite_holes.py` on the three sprites; the Anchor badge at 1366 x 650.
- Waits for Jan 1: the robot voice test of the prefix mic rules.

## Dec 23, 2026 (fifth session, fifth part): Rune Hall closed (Opus)

Studio e17936f, read only. [Test 173](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). S-393 and S-394 pass. Mr. Scott said to close the level. Still his, not holding it: the seven new cards, and 10 words on the mic after Jan 1. Golden set saved on a scratch copy (bot.ts returning allEvaluated).

**Start here for the W7-L3 Gilded Crypt brief (Opus, stage 1).** Copy the shape of [BRIEF-W7-L2.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md); Lab tools are in `tools/power-plan/step9w7l2/`.
- **Lesson:** the prefixes un-, re-, pre-, dis- and mis-; runes 0.30; about half middle school words ([DESIGN section 33](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)). Pool draft: [WORD-PLAN.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/WORD-PLAN.md), W7-L3.
- **Fix in that draft:** some machine splits ignore the prefix (res-tart, rew-rite, rep-lay, ret-reat, di-strust, di-splace, mi-suse, u-na-ble). Split at the prefix. Some words have re-, pre- or dis- with no base a student can use (repeat, prefix, prepare, disgrace); decide which stay.
- **Tower:** the Power Plan's Nanite Hive became the radiation beam (Mr. Scott's idea, Dec 12; [ARSENAL.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ARSENAL.md)). The Lab must count damage that goes on after the tower. Nanite Cloud (W8-L1) needs its new name too.
- **Creatures:** Gilded Beetle (heavy metal coat) and Crystal Spider (lasers do nothing; splits in three). The plan calls for three openings on the map.
- **Keep from Rune Hall:** Arc Spear stays locked (`lockedSpecs`); the Anchor badge clear of the bar at 1366 x 650; check sprites with `sprite_holes.py`; count four locks from the start.
- **Waits for Jan 1:** the robot voice test of the new mic rules.

## Dec 23, 2026 (fifth session, fourth part): Rune Hall stage 6 finished, S-393 and S-394 written (Opus)

Studio 012d996, read only. [Test 172](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

- **Mr. Scott:** all Rune Hall words passed; cards not heard yet; play not finished, good so far. He found the covered Anchor badge and asked if Arc Spear's "four beasts" stays true. It does.
- **New rule for tests:** also check 1366 x 650 and 1093 x 500 (a Chromebook with the browser bars showing). Added to CLAUDE.md, step 3. New tools: `anchor_badge_all.py`, `sprite_holes.py`, `w7l2/s389_looks.py`.
- **For the W7-L3, L4 and L5 briefs:** keep Arc Spear locked (`lockedSpecs`), and place the Anchor badge clear of the bar at 1366 x 650 in stage 2.
- **Next:** he runs S-393 and S-394, checks the cards and finishes his play. The W7-L3 brief can start after S-393 is synced (a rank 2 is open until then).

## Dec 23, 2026 (fifth session, third part): World batch first tests, and a one-page list for Mr. Scott (Opus)

He said he was lost in the back and forth. Studio a62c8f1, read only. Test 171: S-386 to S-389 pass the code, unit and browser checks; S-391 and S-392 were skipped and still fit.

- **New: [docs/MR-SCOTT-LIST.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md)**, his to-do list on one page. Update it at the end of every session (added to CLAUDE.md, step 7).
- **Checklist:** 16 stale items closed from the Studio log and his Dec 22 word that every earlier clip passed.
- **Next:** the rest of stage 6 (listed in Test 171), then the W7-L3 brief (Opus).

## Dec 23, 2026 (fifth session, second part): Rune Hall Words batch checked, both pages rebuilt, S-391 and S-392 written (Opus)

Studio e39e063, read only. Test 170.

- **Checked:** code byte for byte, 187 of 191 clips, 7 rule lines, nothing older moved; unit and browser pass apart from the 4 missing clips.
- **Reading call:** craimly, snoadless and ploonment replace plishly, jeshless and flotchment; zockly's choice is zocking. Changed in w7l2_list.py, mkpool.py, word-plan.json, word-ipa.json, DESIGN section 34; 0 flags. The mic test page still lists the old three (tap only words); rebuild it with the next mic change.
- **Listening page:** built from the swapped word list, so the six new clips show up by themselves after S-391. New extras x000000 (card words) and x000000a (four endings); pass them last. build.py's check updated for the Dec 22 page edit.
- **Next:** he listens, runs S-391, S-392 and the World batch; then stage 6 (Sonnet).

## Dec 23, 2026 (fifth session): does the Azure limit stop the build? (Opus)

Mr. Scott asked where the build is while the last Rune Hall sprite was being made. Read only on the Studio (still 0c465c4: no sprite and no Rune Hall prompt synced).

- **Answer:** no. S-381 to S-390 need no Azure. Only mic checks wait until about Jan 1: 10 words of stage 8, the 60 real-voice words, the W7-L3 robot voice test, the fair check of S-390.
- **Claude's call:** the outage is ranked 1 in Test 169, but it is a monthly limit and not a fault in a level, so the W7-L3 brief may start while Rune Hall is being built. Rune Hall can finish everything except its mic words.
- **Corrected:** Test 169 said real words fall back to Chrome. The Chrome backup is off by default (S-339), so the student gets the tap choices after two tries, and no miss is counted. Read in the code, not played.
- **Next:** Mr. Scott syncs the sprites, then runs the Words batch and the World batch. Claude: stage 4 and stage 6 (Sonnet), or the W7-L3 brief (Opus).

## Dec 23, 2026 (fourth session): the World 6 mic rule and the 60 real-voice words (Opus)

Studio 0c465c4 read only; nothing there changed.

- **Rule (S-390):** `clearSoundSwap` in speech.ts reads the checker's first guess for each sound of a World 6 word. Built on the saved answers of Test 168. 220 more robot clips (25 new words, 20 wrong readings) showed the first version refused 13 of 119 right readings, so it was loosened. Final: 39 to 11 of 40 wrong readings pass, 169 to 163 of 171 right readings credited ([Test 169](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).
- **Checks:** s390 7 of 7, s381 20 of 20, lint and build, 1,551 mic lines and Worlds 1 to 5 with 0 changed, edits fit after S-381 and before S-382. s382 was run without WORLD=1 on a copy that has the World batch in, so its stand-in map check fails there with or without S-390.
- **Speech checker down:** azure-400 for every clip after about 220. 635 clips of the new set were not sent. Mr. Scott's Azure chart shows why: December's free hours are used up, about a third of them by the Dec 22 and 23 robot voice tests. New limits on test audio are in tools/robot-voice-test/README.md.
- **Real-voice set:** 60 words picked ([list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/REAL-VOICE-SET.md)); the mic test page is rebuilt from the scratch copy (S-381, S-382, S-390) and opens on them. Page checked at both sizes; no real mic.
- **Next:** Mr. Scott runs the Words batch and looks at the Azure use. Claude: stage 4 after S-385 (Sonnet), or the 60-word results and World 5 r vowels (Opus).

## Dec 23, 2026 (third session): spot check of the Rune Hall code and a robot voice test of every world

Mr. Scott asked for a spot check of the Rune Hall code written earlier in the day, with no pushes until the other session was done. Studio 0c465c4 read only; nothing there changed.

- **Spot check:** the 68 edits fit and give the tested files; lint, build and tests pass; the reading text is decodable and true. Found: the -er mic rule passed "fastest" for faster (made-up cases, then confirmed with 300 real clips), a "flying" wisp in the S-386 note, order 19 about a locked tower, a Wave 2 report untrue on Easy, rule 3 not rerun on four locks. The second session fixed these (a912ec2, 6709925); my 300 clips now give 3 of 180 wrong passes.
- **All worlds:** 2,010 robot voice clips, 134 words, 40 Azure minutes ([Test 168](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). World 6 is the weak spot (36 of 40 wrong readings pass), then World 5 (17) and World 1 (14).
- **Saved:** scripts, the checker's raw answers and the verdicts in tools/robot-voice-test/2026-12-23/, so later mic rule changes replay for free.
- **Not done:** no mic rule was changed. No real mic, audio or Chromebook check. The Balance Lab counts and browser play of Rune Hall were not rerun.
- **Next:** Opus, the World 6 mic rule fix. Mr. Scott decides on the proposed plan changes (checklist, robot voice item).

---

## Dec 23, 2026 (second session, follow-up): the S-381 mic rule against real checker replies (Opus)

Mr. Scott passed on a 300-clip robot voice test of S-381 with three findings. Its replies are not in this repo, so about 400 new clips were made and sent to the speech worker (Leda splices, espeak-ng, five Piper LibriTTS voices). The Studio is still 0c465c4 and S-381 has not been run, so it was corrected in place.

- **"Fastest" for faster and "happy" for happier:** already stopped by the correction pushed earlier today (a912ec2), and confirmed on the new clips. New: "happy" now offers happy and happier in the Sound check, where it had offered happiest.
- **"Quick-lie" for quickly:** confirmed, 24 of 49 Piper "lie" readings passed and the long e scored up to 79. The rule now uses the checker's long i guess and ignores the score. No right -ly reading in the set has a long i guess.
- **Found on the way:** "explore" passed for explorer, and "big" and "safe" could pass for bigger and safer in the easier mic modes. Fixed.
- **Tests on the scratch copy:** s381 20 of 20 (the earlier code fails four of the real-reply tests), s382 5 of 5, s386_388 6 of 6, lint and build, mic replay 1,551 lines with 0 changed, words play 19 of 19 at both sizes. The edit files applied in order give exactly the tested build. World play and scout report play were not rerun (only speech.ts changed).
- **Known limits:** one Piper voice's "explore" gets the same reply as explorer, so it passes. Two right "explorer" readings (one British, one Piper) get the Sound check, no miss counted. Right "leader" is refused for all five Piper voices because they say "lay-der"; the espeak "leader" clips pass the same vowel check. espeak "exactly" is refused as unclear for three voices; all Piper readings of it pass.
- **Test fix:** the words play now waits for the first sound file (6 MB) before it checks the ending tile.

## Dec 23, 2026 (second session): Rune Hall corrections before the Words batch (Opus)

Studio still 0c465c4, read only. No prompt had been run, so S-381, S-382 and S-388 were corrected in place.

- **Mic (S-381):** the -er check took any weak vowel, so "fastest" passed for faster. Sent about 60 short robot voice and Leda clips to the speech worker (about 1.5 minutes of the free Azure time). It writes "faster" for both and scores the last sound up to 63 for "biggest", so neither the transcript nor the score can tell them apart. Its guesses can: `erHeard()` in speech.ts. -est evidence is a Sound check with the -est word as a choice, never a pass and never a counted miss. 19 of 19 wrong readings stopped, 25 of 25 real -er last sounds pass, in all four modes (each put on the end of a clear "faster"). A Spanish clear e in -er now gets the Sound check with the fit on (it passed before); the checker cannot tell it from -est. The other six endings already told each other apart on real replies.
- **Text:** order 19 promised a bolt through four beasts (Arc Spear, locked until World 8). The Wave 2 report and question said the wisp is hidden, false on Easy. Both reworded, 0 flags, clip lists still 79, 74 and 38.
- **Notes:** a dropped last t in -est passes (the notes said Sound check). The Glyph Wisp walks on the ground (the S-386 note said flying).
- **Rule 3 on the built level:** passes, Tesla worst at 5 under ([brief, section 2b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md)). The robot never builds a Shock Trap here.
- **Tests on the scratch copy:** lint and build; s381 17 of 17, s382 5 of 5, s386_388 6 of 6; mic replay 1,551 lines, 0 changed; words play 19 of 19 and scout report play 5 of 5 at both sizes; the edit files in order give exactly the tested build. World play parts a and b were not rerun (no change to the map, waves, towers or creatures).
- **Added to the checklist:** the stale W4-L1 to L3 plan sets, and Vault Gate's Wave 6 report, false on Easy in the same way.
- **Left as they are:** order 8 and the wisp's Intel card say the wisps are hidden in the darkness, and the wave banner says hidden Glyph Wisps, on Easy too. "Payments" for payment would still pass. Robot voices are clean adult voices; a real student's -er still needs the real mic.

Next: Mr. Scott runs S-381 to S-385. Claude: stage 4 after S-385, Sonnet.

## Dec 23, 2026: W7-L2 Rune Hall stage 2, the code and nine prompts (Opus)

Studio 0c465c4 read only; nothing there changed. Prewritten and tested on a scratch copy: S-381 (seven endings, seven rule cards, Sound check), S-382 (level, words, four locks, 48 orders), S-386 (Arc Lance, Rune Golem, Glyph Wisp, game and Lab), S-387 (map, waves, health), S-388 (six scout reports). Audio prompts S-383 to S-385: 191 clips (79, 74, 38) and 7 rule lines; words2 goes from 560 to 751. S-389 is the looks prompt. The three sprites are not made yet, so S-386 carries stand-in pictures and its prompt has AI Studio point three lines at the real files.

Tests: unit 13, 5 and 6, all pass; mic replay of 1,551 lines, 0 changed; words play 15 of 15 and world play 37 of 37 at both sizes; golden plans of 13 older levels, 0 moved (W4-L1 to L3 sets are stale and move on the untouched Studio too). The edit files applied in order give exactly the tested build. A first export of S-387 used the wrong starting commit; the apply check caught it and it was redone.

Finding: the built level's Expert is harder than stage 1b measured (four Rift Locks, not three). Plan A 32 of 40, plan C 38 of 40, best compact plan 4 of 40. Expert stays 0.40, since 0.38 lets a compact plan win 23 of 40 ([brief, section 2b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md)).

Not tested: real mic, audio by ear, a Chromebook, the real sprites. Found and left for later: older scout reports say "close it out", while the clip for close is the "near" one.

Next: Mr. Scott runs S-381 to S-385 and makes the three sprites; then S-386 to S-389. Claude: stage 4 (listening page) after S-385, Sonnet.

## Dec 22, 2026 (last of the day, 2): W7-L2 Rune Hall stage 1b, the map traced and health set (Opus)

Studio 0c465c4 pulled read only (one new picture; lint and build pass; no browser test, no game code changed). Trace in tools/placement/w7l2/ (1,234 spots; Lab and Python rule differ on 0; coverage 1.06; corners within 0.01 of the sketch). Lab on a scratch copy, tools/power-plan/step9w7l2/ (README, "Stage 1b"). The draft waves on the real map: robot 92 / 63 / 47 at 0.22 / 0.26 / 0.30, but the compact plan won Expert 0.36 10 of 10. Fix: Wave 5 Jet Troopers become 11 Hornet Drones, Wave 6 Vault Guardians become 6 more Hornet Drones, Expert 0.40; the slower Decay Field was not needed. A first try that thinned every wave (tries/waves_v7.json) was dropped because it made scout lines untrue on Easy. 0.38 and 0.39 were not enough: a searched compact plan still won 25 and 17 of 40. Final: compact plan at most 2 of 10 in the check (12 of 40 for the best searched version); plans A and C 40 of 40; robot 91 / 66 / 44 / 0; rule 3 on Hard worst tower 7 under, limit 15 (Radar Tower; Arc Lance and Chrono 4, Tesla 1); Test Plans in results/traced/tp/. Scout reports for Waves 4, 5 and 6 rewritten (0 flags); two older lines were untrue ("a golem or two" with three golems, "stone giants" with one on Easy). tp.mts is not broken, it takes over six minutes. Not tested: audio, mic, Chromebook; nothing is built. Next: W7-L2 stage 2.

## Dec 22, 2026 (last of the day): the W7-L2 Rune Hall brief (Opus)

Studio f7ab2cb pulled read only (lint and build pass; no browser test, nothing new to play). Brief: docs/BRIEF-W7-L2.md. Lab on a scratch copy, tools/power-plan/step9w7l2/ (README): setup.mts builds a scratch w7-l2 from built w7-l1; patch_rune.py adds the rune shield to the scratch sim. Map: 14 candidates; the first family had no shared last road and scored 0.65 to 0.72, so a shared tail was added; candidate N scores 1.02 (1,466 spots, roads 2,451 and 1,944). Arc Lance at the planned 0.7 bolts a second made the Tesla a must-have on Hard (20 under), so it shoots 1.0; the shield passing a quarter put the Tesla at 15 under, a third gives 13. Waves v5, fliers 34% of health. Robot: Easy 0.22 90%, Normal 0.26 59%, Hard 0.30 43 to 44%, Expert 0.36 with countScale 1.1 2% (built W7-L1 at its final Expert measures 7%). Rule 3 passes (4 seeds, worst Tesla 13 under). Plan A wins Expert 8 of 8 (fresh seeds 8 of 8, still 7 of 8 at 0.38); plan C 8 of 8 (fresh 6 of 8); careless plan B wins Easy 8 of 8 once the wisp is visible there and loses Normal. Ground-hold: 15 walls lose 0 of 10, top trap share 17%. Open: a mixed wall (two Chronos, two Arc Lances, a Lens, six traps) wins Expert 9 of 10 at 0.36 and 0.38, 7 at 0.40, 0 at 0.42; the same pieces lose on built W7-L1; left for stage 1b on the real map. tp.mts wrote an empty file, so Test Plans ran one difficulty at a time with tp_one.mts; no alarm list.

Reading (a fork did this part): W7-L2 pool rewritten by mkpool.py (64 real, 12 runes, share 0.15, 21 middle school words); wordcheck_w7l2.py 0 flags; check_decodable --plan passes; check_passages.py now reads -ful, -less, -ness, -ment and y to i, and from W7-L2 accepts a taught ending on a heart word or a made name; 48 orders and 6 scout reports in tools/battle-orders/w7l2_orders.py, 231 distinct words, 0 flags; older order files unchanged. DESIGN section 34 added; skill table row for W7-L2 now 0.15. Art list: Level 2 added (map, Arc Lance, Rune Golem, Glyph Wisp). Not tested: audio, mic, Chromebook; nothing is built.

Afterward: Mr. Scott answered the four questions (map good; only a zap; Expert count and stones are Claude's call). Recorded in the brief, AI-STUDIO.md, STATUS and CHECKLIST. The Studio BUILD.md gets the decision with the stage 2 prompts.

## Dec 22, 2026 (night, last): Vault Gate stage 6 passes, S-379 written, listening page rebuilt (Opus)

Studio ffe90cd. Test 165. S-373, S-374, S-375, S-378 byte for byte; S-376 read in full, drawing only; 11 clips added, none moved. w7l1_play 29/29 and w7l1_words_play 16/16 at both sizes; Lab equals stage 1b; ground-hold 13 walls pass; golden 0 moved on w6-l5, w6-l4, w6-l3, w5-l5. Found: S-376's specks use animPhase (8.5 a second), so they fell 3 times a second (6 at 2x); S-379 gives each creature a fixed offset (0.4 to 0.6 a second), tested on a scratch build at both sizes. New tools: w7l1/s376_looks.py, range_server.py (python's http.server has no byte ranges, so clips in the big words file stay silent in tests). Listening page: CHANGED_SINCE the merged a43feec manifests, 11 under Changed only; Mr. Scott said every earlier word passed. Not run again: rule 3, the fixed Test Plans. Golden set for w7-l1 waits for stage 9. Next: S-379, his listening and play, then close (Sonnet).

Afterward: Mr. Scott could not find the 11 clips; with Changed only ticked they sat under 16 empty section headings. The listening page now hides empty sections (word-sound-check.html, render). He then listened: all 11 sound right.

Then W7-L1 closed (Studio 23d825a, Test 166): S-379 equals the tested build; specks 4/4 at both sizes; golden_23d825a_w7l1.json saved. He won first try on Hard 20/20 and Expert 12/20. His layouts lean on Sonic, Prism, Drone Bay, a Radar and one Decay Field Chrono; no buy order known, so plan A stays the saved best plan. "Total 0" on the Chrono is the finished-battles count, no bug. Next: W7-L2 brief (Opus).

Last: he called Expert a little easy and preferred his dials (120% health, 110% creatures). S-380 written: balance.expert 0.384, countScale expert 1.1; s380_dials.py proves the waves are identical to his dials. Test 167. planopt.mts now takes BUILT=1; new plans A_s380 and C_s380 (8/8, fresh 16/16). waves_traced.json and s373_375.test.mts follow the new numbers, so that test fails on a Studio without S-380. He synced S-380 (Studio f7ab2cb) before resetting his dials: harmless, the dials are not in the repo; src equals the tested build. He then won Expert at 1x, Anchor 17/20, with two Stone Golems: final. Dials live in memory only and reset on reload.

## Dec 22, 2026 (evening): Vault Gate Words batch checked, both pages rebuilt, S-377 and S-378 written (Opus)

Studio a43feec. Test 164. S-368 and S-369 byte for byte; words2 364 to 549, ui +5, nothing moved; 15 of 200 clips left out by AI Studio after 5 tries. w7l1_words_play 15 of 16 at both sizes (only the clip check). Listening page: CHANGED_SINCE the merged d98aaf4 manifests, so the five unreported Overlord Spire words stay in Changed only (190). Reading call: 5 made-up words and 6 choices swapped (w7l1_list.py, mkpool.py, word-plan.json, word-ipa.json minus the 15 plus the 11). S-378 tested on scratch, both orders against S-373 to S-375. Tool fixes: dump_rules.mts places dbl and drop_e; dump_words.ts reads the folder it runs in (a stale clone at /home/claude/jimmaoscott-lang gave a page with no Vault Gate on the first try); s368.test.mts allows w6-l5 nextLevelId. New: w7l1/cardwords.mts, extras x00000 and x00000a. Next: he runs S-377, S-378 and the World batch and listens; then stage 6 (Opus), which also rebuilds the listening page.

## Dec 22, 2026 (afternoon): W7-L1 Vault Gate stage 2, code prewritten and two batches written (Opus)

Studio 8f84675 pulled read only; all code on a scratch copy. studio-code S-368 (endingWords.ts, tiles, five rule cards, scoreEndingWord and the ending Sound check), S-369 (level, words, 48 orders), S-373 (Chrono, Guardian with railProof read by game and sim, swarm, sharesFirstRift), S-374 (map, waves, health), S-375 (scouts); edit files applied in order equal the tested tree. Prompts S-368 to S-376 at the top of STUDIO-PROMPTS (S-370 to S-372 audio: 77 + 5 rule lines, 87, 36; words2 goes 364, 441, 528, 564; S-376 looks). Tests in tools/studio-tests/w7l1/ (unit, w7l1_words_play.py 15/15, w7l1_play.py parts a, b, c 29/29, both sizes). Lab equals stage 1b; ground-hold 13 walls pass; golden 0 moved on w6-l5, w6-l4, w6-l3, w5-l5; w6l5_play 36/36 at 1366 (part b again at 1093), w6l4_play 31/31 at 1093. Not run again: rule 3 (stage 1b has it). Found and fixed: Decay Field would have blinked creatures about five times a second; scout texts for Waves 2, 3, 5 and 7 were untrue on Easy. The 200 new clip keys are already in docs/word-ipa.json, so check:audio says "missing" for them until recorded. mkedits_all.py now copies a brand new file whole. bot.ts was left alone so robot numbers stay comparable. Next: he runs the Words batch, then the World batch; then Claude rebuilds the listening page (stage 4) and tests (stage 6).

## Dec 22, 2026 (midday): W7-L1 Vault Gate stage 1b, the map traced and health set (Opus)

Studio 8f84675 (art only since cfc7afe: map and three sprites; lint and build pass; no browser test, no game code changed). Trace in tools/placement/w7l1/ (738 spots; Lab rule agrees; coverage 1.11, road 12% shorter because the gate wall was painted down to 0.20). Lab on a scratch copy, tools/power-plan/step9w7l1/ (README, "Stage 1b"). Found: the brief's ground-hold walls bought traps first and died early; bought shooters first, 3 or 4 Chronos plus traps win Expert 9 or 10 of 10 with either specialty; Decay damage 20 did not fix it. Decided: Chrono field limit 2, slow 50 / 55 / 45 (plan 55 / 60 / 50; rule 3 on Hard went from 19 to 20 under to 12 under), Shock Trap back to full power, health 0.20 / 0.30 / 0.36 / 0.32, puddles are not tower ground. Robot 88 / 70 / 45 / 30; plan A 8/8 everywhere; a plan with no Chrono wins Expert 8/8. Kill box loses Normal even at 0.26 (hidden Cloud Rays); Normal kept, rerun at stage 2 with a Lens in the plans. Workflow rule added: walls buy shooters first and are improved with search.mts. World 6 walls rerun that way: all hold except Hangar Nine's 4 Teslas, 2 Sonic Cannons and every trap (20 of 30 on Expert), logged in CHECKLIST as a watch item. No prompts written. Next: W7-L1 stage 2.

## Dec 22, 2026 (late night): the 9th grade goal, the upward stretch and the grown Rift Scan (Opus, chat only)

No Studio pull, build or test (Studio cfc7afe unchanged); no prompts written. Mr. Scott asked for grade levels by difficulty, how far the game sits from his 9th grade goal, and whether the same end test is fair. Decided and recorded: DESIGN section 33 (difficulty against grade level; World 7 pools reach up by level; W7-L4 drops graph and ph; W8-L1 Latin prefixes; W8-L2 Greek parts; World 8 Seals at 5th to 6th grade; 4 levels and a boss kept), the skill table rows for W7-L4 and World 8, RIFT-SCAN "Decided Dec 22" (16 groups, unpracticed words, fourth story outside wcpmMiddle, fourth piece after W1-L4), CHECKLIST (the scan gate before the first tracked student; the W7-L1 stage 2 swap; later briefs), AI-STUDIO decisions. Mr. Scott: no student has taken the baseline; tracked students wait for the complete game. Not done: docs/word-plan.json and WORD-PLAN.md still hold the Dec 6 pools for W7-L2 to W8 (changed at each brief); the Vault Gate pool is unchanged until stage 2. Waited for the W7-L1 brief session to finish before writing; fetched main first. Next: Mr. Scott paints the Vault Gate map; stage 1b (Sonnet).

## Dec 22, 2026 (night): World 7 gate and the W7-L1 Vault Gate brief (Opus)

Studio cfc7afe, unchanged since Test 163 (lint and build pass; no new browser test). Lab on a scratch copy: `tools/power-plan/step9w7l1/` (README). Gate: Power Plan World 7 numbers kept; W7-L1 pool rewritten by mkpool.py (64 real, 12 runes, share 0.15; wordcheck 0 flags; check_decodable --plan still shows only the 7 older W5/W6 flags); docs/ART-LIST-W7.md started. check_passages.py reads endings from World 7 (ending_morphs). Map: fork sketch, coverage 0.99 (40 tries). Waves K 1.105 with six World 6 creatures. Stone rule (railProof) in the scratch sim via patch_stone.py. Health 0.20 / 0.30 / 0.33 / 0.32; robot 90 / 67 / 42 / 24 to 27; plan A 8/8 Expert 0.30 to 0.42; rule 3 worst 12 under (Chrono); ground-hold fails at full Shock Trap (40 to 42%), passes at 0.7. Test Plans: Kill box and four others lose Normal even at 0.28 (open item for stage 1b). Plan B reaches Wave 7 on Normal 0.33. Cards: docs/W7-L1-ORDERS.md and tools/battle-orders/w7l1_orders.py, 0 flags; 35 card words need clips. DESIGN.md section 32. Mr. Scott's Overlord Spire win: layout read off his screenshot into step9w6l5/smart/scott_*.json; four replays (his buy order: Drone Bays and two Sonic Cannons first, Orbital Laser next, Golems last) all lose 0/8 at Expert 0.38, Storm Mechs and Cloud Rays leak; the Lab likely misreads his upgrades and timing. Not done: legal_spots.mts errors on the sketch (count comes from the map score: 1,331 spots).

---

## Dec 22, 2026 (later): S-367 checked, W6-L5 Overlord Spire closed, World 6 complete (Opus)

Studio cfc7afe. Test 163. S-367 byte for byte; ring 1.0 a second at 1x and 2x, 0 in calm motion; w6l5_play 36/36 both sizes; unit 6/6 and 9/9; golden 0 moved on seven older sets; golden_cfc7afe_w6l5.json saved. golden_plans.ts save now takes env DIFFS, so the four difficulties run at once (about a minute), and golden_merge.py joins the parts. Mr. Scott played Normal and Expert, no problems reported; plan A stays the saved best plan. Open: his ear on the five new clips, the 10 mic words, the victory video. Next (Opus): the World 7 gate (Power Plan numbers, word plan, art list), then the W7-L1 Vault Gate brief.

---

## Dec 22, 2026: W6-L5 Overlord Spire stage 6 test (Opus)

Studio 68072c6 (9e35815 = S-362 to S-364, 68072c6 = S-365 and S-366). Test 162. 11 files byte for byte; S-365 diff read in full, drawing only. w6l5_play 36/36 both sizes, w6l4_play 31/31 both, w5l5_play 28/28, s362_364 6/6, golden 0 moved (W6-L1 to W6-L4, W5-L4, W5-L5, W4-L5). Lab BUILT=1 equals stage 1b line for line; ground-hold passes; rule 3 worst 2 under. Test Plans alarms kept (only-Rocket and only-Plasma win Hard 6 of 8). New tools: marks/ (lone mark check on every card), w6l5/s365_looks.py (frames, ring rate, drawing cost). Found: the Overlord's ring brightens 2 a second under heavy fire, 4.2 at 2x speed, also in calm motion; S-367 prewritten (once a second by the real clock, none in calm motion), tested on a scratch copy. Listening page rebuilt with the scout report words; when rebuilding, pass the extras in the page's own section order (x09 to x01, x00a, x00, x00b, x000, x0000), or words change sections. Next: he runs S-367 and plays (stage 8); then close (Sonnet).

---

## Dec 22, 2026: Overlord Spire Words batch checked; listening page rebuilt (Opus)

Studio 302a0b8 (S-359 to S-361 in one sync). Test 161: passes. Code byte for byte; only w6-l4 nextLevelId changed in older levels; words2 359 to 364, the five appended. New tools: w6l5/s359_words_play.py (needs vite preview), w6l5/cardwords.mts, extras/x0000.json (pass it last to build.py). Listening page: CHANGED_SINCE the merged d98aaf4 manifests, 5 under Changed only. cardwords.mts reads the scout reports once S-364 is in: run it again at stage 6 and rebuild. No new rule card, so the learning card page is unchanged. Next: he listens to the five and runs the World batch; then stage 6 (Opus).

---

## Dec 22, 2026: W6-L5 Overlord Spire stage 2, code and prompts (Opus)

Studio d98aaf4, read only; all code on a scratch copy. Prewritten: S-359 (level, words, runes, lock groups, scenes, stand-in on Storm Gantry's map), S-360 (48 orders, Seal "The Fortress Went Dark"), S-362 (Orbital Laser, Escort Gunship, Overlord with OVERLORD_RULES in game and Lab, Sweeping Orbit as real jumps), S-363 (traced map, ground, waves, health), S-364 (seven scout texts). Audio prompt S-361 (alone, behind, escort, overlord, zigzag; added to word-ipa.json, so check:audio lists those five as missing until it runs). S-365 is AI Studio's drawing. S-366 (new, every level): punctuation stays with its word; a lone full stop showed in the Seal at 1093 x 614; the no-break span took it from 10 to 0 cases on a sample page (a word-joiner character did not help). Edits applied in order equal the tested tree. Tests: unit 8/9 (ninth = the five clips) and 6/6, browser 36/36 at both sizes, W6-L4 31/31, W5-L5 28/28, golden W6-L2 to W6-L4 and W5-L5 0 moved, Lab same as stage 1b. The Rift label moved right of the gate on this level (it covered the boss's name bar). Mr. Scott: the four S-357 clips sound fine; closed. Not tested: audio, real mic, Chromebook, S-365, S-366. Next: he runs the Words batch; then Sonnet checks it and rebuilds the listening page.

---

## Dec 22, 2026: W6-L5 Overlord Spire stage 1b, the traced map (Opus)

Studio pulled read only (d98aaf4: the map and three sprites, art only; lint and build pass). Trace in `tools/placement/w6l5/` (README there): corners from colour runs, sky and props by hand on 2x crops; the Anchor moved to the lamp, where the painted road ends; terrace railings cut at the foot of the posts (cutting the whole drawing left 552 spots); 650 legal spots (docs/W6-L5-map-traced.jpg). Scratch copy: `BUILD_GROUND['w6-l5']` added, patch_overlord.py run. Coverage 1.15. At the sketch health the robot read 99 / 84 / 54 / 45, too easy, so health was swept again: 0.20 / 0.42 / 0.38 / 0.38 (robot 99 / 75 / 43 / 30). Plan A searched again on the real map (planopt.mts, 4 seeds): Expert 8 of 8 on the report seeds and on fresh ones. Rule 3 worst 5 under (Harpoon). Ground-hold passes. Test Plans at Normal 0.42 are fair apart from the camo gate; watch for stage 6: a plan of only Rocket Launchers, or only Plasma Cannons, wins Hard 6 of 8. Not tested: any browser play, audio, the real mic, a Chromebook. Next: stage 2.

---

## Dec 22, 2026: S-357 and S-358 checked (Opus)

Studio f02d5b6. Test 160. words2 355 to 359, exactly the four appended (header frame count only); words/ unchanged; level1.ts equals studio-code/S-358 applied to 98a714c; check:audio 199 older lines only; lint, build; w6l1_play 29/29, w6l2_play 42/42 at both sizes (vite preview; pip playwright 1.63.0 to match the installed browser). Listening page: BASELINE was already the 98a714c manifest, so only the four rows and UNUSED changed (4 under Changed only, 21 hidden). Watch: sohlid heard "soul lid" on try 5. Mr. Scott is generating the World 6 art; next is W6-L5 stage 1b once the map syncs.

---

## Dec 21, 2026 (night, after close): W6-L5 Overlord Spire stage 1 brief (Opus)

Studio 98a714c, read only; Lab on a scratch copy. Brief docs/BRIEF-W6-L5.md, sketch docs/W6-L5-map-sketch.png, docs/W6-L5-ORDERS-AND-SEAL.md, art list Level 5, DESIGN.md section 31, word-plan.json w6-boss rewritten (4 locks with lockGroups, reuseRunes, 64 words, 12 runes). check_decodable.py reads lockGroups and reuseRunes (plan check: same 7 older flags). Lab tools in tools/power-plan/step9w6l5 (patch_overlord.py adds Escort Call and laser damage for the orbital beam to the scratch sim). Findings: a boss crosses any road in about 37 s on Normal, so road length buys no time; at 6,200 no plan beat the Overlord, so 3,600. Mr. Scott asked mid-session to move the boss later in the wave, near the end with a big group behind it: adopted (5th of 6 groups, jets behind). Draft health 0.20 / 0.38 / 0.33 / 0.33; plan A (planopt search) Expert 8/8 Anchor 20 (95% reader); rule 3 worst 9 under; ground-hold passes. Three questions in brief section 13; he answered yes to all three the same night (map, Escort Call with Gunships only, Overlord 3,600), recorded in the brief, DESIGN 31, STATUS, CHECKLIST, AI-STUDIO.md. On hold: he paints the map Dec 22; then stage 1b (Opus).

---

## Dec 21, 2026 (night, last): W6-L4 closed (Opus)

Mr. Scott playtested Storm Gantry and approved. Golden set saved on Studio 98a714c (scratch bot.ts returning allEvaluated): Expert best 20/20, Hard best 19/20; W6-L1 to W6-L3 golden 0 moved. His AI Studio time is out for about 11 hours; S-357 and S-358 wait. Next: the W6-L5 Overlord Spire brief in a fresh Opus chat.

---

## Dec 21, 2026 (night, later): his full recheck; four new tap choices; rune speech probe; unused clips hidden (Opus)

Studio 98a714c. Test 159. His list: sangstorm, chelter, collact, soalid still wrong; kagdeb, cruntifesp, anergy unused. New choices sankstorm, shelper, colluct, sohlid (w6l1_list.py, w6l2_list.py, word-plan.json drops the shelter sh/ch set in w6-l1 and w6-boss, DESIGN.md). S-357 (record) and S-358 (prewritten, scratch-tested: lint, build, choice checks 0 flags, w6l1_play 29/29, w6l2_play 42/42 both sizes). The speech worker is reachable from this session: new rune_speak_check.mts on 15 World 6 runes passed every misread too; runes stay tap only, folded into the robot voice mic test. build.py writes UNUSED (17 clips) and the page hides them; w6l1_clips.py gains sank, luct, per and leb. Next: S-357, S-358.

---

## Dec 21, 2026 (night, late): S-355 and S-356 checked; listening page rebuilt (Opus)

Studio 98a714c. Test 158. S-355 in part: rairm, plastic, ansect, ampact, jondig (moved out of words), kagleb and alkitude in words2; sangstorm, chelter, collact, prottect, soalid and skyscroper failed 5 tries. S-356 equals its edits exactly. check:audio, s327 CLIPS=1 7/7, clipgap none, w6l1_play 29/29, w6l4_play 31/31, s327_words_play 11/11, s333_play 13/13 (needs vite preview for byte ranges) at both sizes. Listening page rebuilt with CHANGED_SINCE the merged 18fda22 manifest and extras in the order x09 to x01, x00a, x00, x00b, x000 (keeps the old section order): 11 under Changed only. Next: his list, plus new choices for the six.

---

## Dec 21, 2026 (later still): AI Studio's voice process reviewed (Opus)

Studio 6eb057f (docs/VOICE-RECORDING.md). Sound method: blind check, phonetic text only, live voice with coaching for look-alikes, byte-exact append. Two gaps fixed in S-355 and AI-STUDIO.md: the blind check now must match the "Must sound like" column part by part (it passed crundofesp heard as "kroon"), and look-alikes skip the standard voice. Watch: the live Leda may not match the standard Leda on one card; Mr. Scott uses Play row.

---

## Dec 21, 2026 (later): S-354 checked (Opus)

Studio a38bd0c. Test 157: exactly the 4 clips appended in Leda, BUILD.md voices line word for word, words/ unchanged; inner gaps measured. crundofesp heard by AI Studio as "kroon": his ear decides. The new voice process is not in the repo; asked for AI Studio's reply.

---

## Dec 21, 2026 (late night): his full listening check; S-355 written, swap moved to S-356; listening page shows every clip (Opus)

Studio 18fda22. Test 156. His list (jimmaoscott browser, where all listening happens from now on): 15 wrong. S-355 re-records 12 into words2 (10 leave the closed words manifest) and records kagleb; S-356 (was S-355) adds kagteb's choice kagleb (w6l1_list.py); re-tested on a scratch copy: lint, build, w6l4_play 31/31 and w6l1_play 29/29 both sizes. word-sound-check.html: an Other words and Other word parts section (319 clips that had no section, the "304 not checked") and apostrophe-safe buttons; checked headless at both sizes. Next: S-354 to S-356, then his list, then stage 8.

---

## Dec 21, 2026 (night): S-353 checked; crundofesp and onergy swap in; S-354 and S-355 written; stage 8 set up (Opus)

Studio 18fda22. Test 155. S-353 moved 6 entries (anergy skipped), words/ unchanged. His second browser's list is the pre-S-353 list, all accounted for. Reading call: rune crundofesp replaces cruntifesp, choice onergy replaces anergy (word-plan.json, w6l4_list.py, DESIGN.md section 30). docs/word-ipa.json 4,273: the 4 new keys and 12 S-309 card words. S-355 prewritten and tested on a scratch copy of 18fda22 (lint, build, s327.test.mts word checks, choice_check 0 flags, w6l4_play.py 31/31 both sizes). S-354 records the 4 clips and adds the Dec 21 clip voices decision to BUILD.md. Next: Mr. Scott runs S-354 and S-355, listens; then stage 8.

---

## Dec 21, 2026 (evening): S-333 and S-334 tested; W6-L4 stage 6; S-353 written (Opus)

Studio af975d9 (f88ac26 S-333, af975d9 S-334). Test 154. words2 336 to 345: exactly the nine card words, nothing older moved (header frame count only), words/ closed by SHA-256; check:audio as the prompt says. S-334 diff read in full: drawing and look timers only; src/balance unchanged. Unit: s337 11/11, s326 9/9, s327 CLIPS=1 7/7, s330_332 7/7 (Jam badge line loosened for the allowed restyle), clipgap none. Browser on vite preview (the live site is not in this session's network): w6l4_play 31/31 both sizes, s337_play 20/20 and 19/19, s327_words_play 11/11, new w6l4/s333_play.py 13/13, new w6l4/s334_looks.py. Lab BUILT=1 on the Studio: A Expert 8/8, B Normal 0/8, same as stage 2. Card draft merged (docs/word-ipa.json 4,257). Listening page rebuilt (CHANGED_SINCE the 576c04b merged manifest; new extras x000 Storm Gantry parts, saved from the page, and x00b Storm Gantry card words from new w6l4/cardwords.mts): 9 under Changed only; new w6l4/wsc_check.js serves both packs locally, 0 errors. His list: seven Storm Gantry clips wrong, measured with new w6l4/clipsim.py; S-353 re-records them from hint spellings; embty is unused. Python Playwright 1.63.0 installed by pip to match the browser. Moved to the saved rift-runners environment; on the live site s337_play 20/20 and 19/19, s333_play 13/13 and s327_words_play 11/11 at both sizes. check:audio after the word-ipa push: 211 lines, the older ones only. Next: S-353, then his listening list, then stage 8.

---

## Dec 21, 2026 (later still): S-329 tested; listening page rebuilt (Opus)

Studio 576c04b. Test 153. 151 choices in words2 after the 185, none moved (only the file header's frame count changed; the 185 decode identically). check:audio, s337.test.mts 11 of 11, s327.test.mts CLIPS=1 7 of 7; live site s337_play.py 20 of 20 and 19 of 19, s327_words_play.py 11 of 11. Choice draft merged (docs/word-ipa.json 4,248). tools/word-sound-check/build.py reads words2; listening page rebuilt with CHANGED_SINCE the 2465d63 manifest (the last listening build), its 11 extra sections kept and a Storm Gantry word parts section added: 336 under Changed only. Needs /home/claude/jimmaoscott-lang/rift-runners-studio linked to the clone for dump_words.ts. Next: S-333, S-334; Mr. Scott listens.

---

## Dec 21, 2026 (later): S-337 tested, passes (Opus)

Studio 1538da6. Test 152. Code equals studio-code/S-337; words/sprite.mp3 is the closed file by SHA-256; words2 holds exactly the 185 Storm Gantry clips (1,764,717 bytes) and reached the live site; check:audio flags none of them. s337.test.mts 11 of 11; on the live site s337_play.py 19 of 20 and 18 of 19, the misses being the made-up tap choices (S-329). This session moved to the saved rift-runners environment to reach the live site. Next: S-329, S-333, S-334.

---

## Dec 21, 2026: S-330 to S-352 tested; S-337 words pack split written; S-329 and S-333 rewritten (Opus)

Studio 2b5d32c (six syncs since cc62619). Test 151.
- **Tested what Mr. Scott synced:** S-330 to S-332 and S-338 to S-352. The 17 prewritten prompts replay byte for byte; S-338 bundles the two fonts and drops Google Fonts. Lint and build pass; w6l4_play.py 31 of 31, s340_342.py 22 of 22, s343_352.py 20 of 20, s336_play.py 16 and 15, at 1366 x 768 and 1093 x 614. Privacy page confirmed (the build reaches only the Sheet and the speech scorer).
- **S-337 written and tested** (studio-code/S-337): words/sprite.mp3 closed at the GitHub file (33,162,477 bytes, SHA-256 checked by check:audio); a new words2 pack for Storm Gantry and later (24,000 Hz, mono, 64 kbps CBR, so S-336's byte ranges work). AI Studio moves its 185 recorded clips into words2; nothing is recorded again. audio.ts merges the packs (later pack wins, missing pack skipped); check-audio.mjs checks both. Scratch tests with stand-in packs (185, then 160 appended): s337.test.mts 11 of 11, s337_play.py 20 of 20 and 19 of 19, s327_words_play.py 11 of 11, s327.test.mts CLIPS=1 7 of 7.
- **S-329 and S-333 rewritten** to add to words2 (old versions in docs/archive/STUDIO-PROMPTS-ARCHIVE.md). New order: S-337, S-329, S-333, S-334, each with Sync now.
- **Tools made pack-aware:** the listening page (word-sound-check.html) reads words2 as well; s327_words_play.py, s327.test.mts and clipgap.mts read both packs; w3l2_open.open_level takes before_goto. New: tools/studio-tests/s337/.
- Decision recorded (AI-STUDIO.md, and BUILD.md through S-337): the words file is closed; new and re-recorded clips go in words2; Claude starts words3 when check:audio says words2 passed 20 MB.
- Not tested: AI Studio's own cut and encode, the real sync, a Chromebook, audio by ear.

---

## Dec 20, 2026: code audit of both repos, three decisions carried out (Fable)

Read-only audit of the Studio game (cc62619) and this repo: speech and mic code, save data and the teacher lock, the battle engine, the published pages, the speech checker, the Sheet script and the workflows. No student data, no committed keys, no known dependency vulnerabilities. The full ranked report went to Mr. Scott in chat and is kept out of this public repo because it lists open weaknesses; ask him for it.

Mr. Scott's decisions (Dec 20) and what was done:
- **Parent letter reworded.** The mic keeps starting on. The letter now says he sets tap mode on the child's school Chromebook for a No or an unreturned slip, and tells families to choose Block on any other device. The Spanish wording is Claude's and needs the Spanish teacher's review.
- **Old game no longer published.** `deploy.yml` stops copying `game/` and the all-in-one file to the site, and the home page sends visitors to the Studio game. The files stay in the repo as an archive.
- **Public docs say "the district".** District, school and staff names and the approval status lines were replaced in the current files. Earlier versions remain in the repo history.
- **Hardening the speech checker and the Sheet script: not now.**

Later the same day (Mr. Scott chose both):
- **Small fixes, pushed.** Privacy page: the Sheet address is named and the mic light sentence is accurate. Showcase page uses local fonts (Cinzel added to `assets/fonts`, OFL). The learning card page takes its audio only from this project's site or the same site as the page. Two pages escape saved values. Background speech blanked in 8 mic test rows. The site rebuild no longer voices lines for the frozen old game, so it no longer uses the Azure key, and its repo permission dropped to read.
- **Tap is always reachable batch written: S-340, S-341, S-342** (prewritten, `studio-code/S-340` to `S-342`). Tested on a scratch copy of cc62619 with S-339 applied: lint, build, and `tools/studio-tests/s340_342.py` 22 of 22 at 1366 x 768 and 1093 x 614. Found while testing: the second word of the scan word check ("baf") is tap only by design, with or without the edits. Not tested: a real mic or a real permission bubble.
- **Four more audit batches written: S-343 to S-352** (prewritten, `studio-code/S-343` to `S-352`; Mr. Scott chose all four). Stability: battle art retries (S-343), a battle error shows a message (S-344). Speech reliability: the scorer rests after two failed requests (S-345), the Forge closes the mic on a word change (S-346), clip lookups are remembered (S-347). Small bugs: meteor waits on pause (S-348), stray 0 on Basic Training results (S-349), shortcut keys behind cards and with Ctrl (S-350). Speed: reduced-motion asked once (S-351), battle updates only on a change (S-352). Tested on a scratch copy of cc62619 with S-339 to S-342 applied: lint, build, `tools/studio-tests/s343_352.py` 20 of 20 at both sizes (the build before fails 14), and s340_342.py still 22 of 22. S-349 has no browser check. The audit's "Expert saved as Hard" item could not be reproduced and was dropped. Mr. Scott chose to wait on the teacher page items and said "Not now" to hardening the speech checker and the Sheet script. Not tested: a real Chromebook, mic or Wi-Fi drop.

Open from the audit, for coming batches (details in the report): the mic tester and voice-fit saving belong behind Teacher Mode; a start-up check that the device can save; art loading that survives one failed picture; an error screen for crashes. The privacy page still needs its Chrome recognizer line confirmed after S-338 and S-339 are synced and verified.

---

## Dec 20, 2026: privacy page, parent mic letter, S-338 and S-339 (Sonnet)

Wrote `privacy.html` and `parent-letter.html` (English and Spanish, yes or no slip), added both to the deploy copy list and `test-links.html`. Wrote S-338 (bundle Cinzel and JetBrains Mono with @fontsource) and S-339 (Chrome backup checker as a teacher switch, off by default; 7 edits in studio-code/S-339). Both tested on a scratch copy of Studio cc62619: lint and build pass, built site has no Google font address, Cinzel 700 and JetBrains Mono 500 load, page contacts only its own site and the speech worker. Not tested: a real mic, Azure, the Spanish page wording (needs the Spanish teacher). Privacy page says no Chrome engine and no Google fonts, true once S-338 and S-339 are synced. Retention claim kept to what the repo shows: the game and the worker store no audio; Microsoft's terms for Azure Speech are cited, not summarized.

---

## Dec 20, 2026: Test 150, S-336 synced, S-335 sound file dropped again (Opus)

Studio pulled: 7758a29 (S-336; audio.ts cmp equal to /home/claude/scratch), cc62619 (S-335: manifest only, 185 W6-L4 "en" entries moved to 4,145.5 to 4,363.3 s, 0 others; AI Studio log says step 2, 34,910,637 bytes; GitHub sprite.mp3 still 33,162,477). Conclusion: the AI Studio sync drops the words sprite above about 33 MB. Checked S-330 to S-332 edit files against cc62619: 37 edits, each FIND once. Statuses: S-335 built, not fixed; S-329 and S-333 on hold. Next session (Opus): prewrite S-337, the words pack split, then retarget S-329 and S-333. Docs: Test 150, STATUS, CHECKLIST, prompts.

## Dec 20, 2026: Test 149, word sounds silent everywhere; S-336 prewritten (Opus)

Mr. Scott: no tap-to-read sound in any world (Cloud Deck rule card first). Moved this session to the rift-runners environment and added jimmaoscott-lang.github.io (his approval). Live words sprite equals GitHub's (33,162,477 bytes, max-age 600, no service worker). Headless taps play on w1-l2, w4-l1, w6-l3 locally and live, so the code path works; `decodeAudioData` of the whole words sprite needs 731 MB at 44.1 kHz and 796 MB at 48 kHz, which a school laptop cannot give. Both sprites: ID3 45 bytes, Info frame (LAME tag delay 576) to byte 237, then constant 192-byte 24 ms frames (checked every frame). Calibrated on the live site: a byte-range slice decodes to the full decode exactly with sample offset 1,105 (576 + 529). Wrote S-336 on a scratch worktree of 47e50c4 (/home/claude/scratch, tags s336base, s336): `parseMp3Layout`, `mp3ClipRange` (4 frames lead-in; 2 gave a 1.7% miss from the bit reservoir), `loadSpriteLayout`, `loadSpriteClip` (80 kept), fallback to the whole file only for other layouts or no range support. Tests: `tools/studio-tests/s336/s336.test.mts` 6 of 6; `s336/s336_play.py` 16 of 16, 15 of 15, 12 of 12 (RATE=0), bulk 345 clips exact; w6l3_play 32 of 32; s327_words_play 9 of 11 (as Test 148). studio-code/S-336 made with mkedits_all and checked. Prompt S-336 runs first, before S-335 and S-329.

## Dec 20, 2026: W6-L4 Storm Gantry stage 4, Test 148 (Studio 47e50c4)

Studio pulled (read only) to /home/claude/studio; worktrees of 8e2a4af and b86a8db for the edit checks. Lint and build pass. `apply_edits_check.py`: S-326 7 of 7 OK; S-327 3 of 4 OK, level1.ts differs by one blank line only. s327.test 6 of 6; s326.test 8 of 9 with BASE=8e2a4af (expected: the Cloud Deck nextLevelId); CLIPS=1 6 of 7, the 151 S-329 choices missing. Words manifest +185 (S-328), 0 moved, but sprite.mp3 unchanged since 2465d63 (4,145.28 s): all 185 start past its end. UI sprite synced (two rule lines inside it). New `tools/studio-tests/w6l4/s327_words_play.py` (11 checks, measures the live sound file length): 9 of 11 at both sizes. Merged `docs/drafts/w6l4-word-ipa.json` into docs/word-ipa.json (4,097); choice draft held. Learning card page rebuilt (`tools/rule-card-check`), test ALL PASS. Listening page not rebuilt (no playable new clips). Wrote S-335 (check the workspace file, else record the 185 again, append) and set S-329 to run again. Statuses, CHECKLIST, STATUS updated. Not tested: audio, the real mic, a Chromebook.

## Dec 20, 2026: W6-L4 Storm Gantry stage 2, the three batches (Opus)

Scratch copy of Studio 8e2a4af (read only clone, packages installed, lint passes). Wrote and applied `tools/studio-tests/w6l4/s326_patch.py`, `s327_patch.py`, `s330_patch.py`, `s331_patch.py`, `s332_patch.py` in order (tags s326 to s332), made the edit files with `w4l2/mkedits_all.py` into `studio-code/S-326`, `S-327`, `S-330`, `S-331`, `S-332` (READMEs written), and checked each step with `apply_edits_check.py` (every file OK). The first S-326 folder had picked up two S-327 files (the working tree held both); remade from the s326 tag. S-326: `multi3` and `v_v` tiles, split marks before every part, soft part clips (`PART_SOUNDS`), two rule cards, N-part speech scoring; fuel, cruel, duel and poem pass in one beat; s326.test 9 of 9; mic replay 1,551 lines, 0 changed. S-327: `w6l4_list.py` (64 words, 12 runes, 152 choices); telescope, thunderstorm and druen replace asteroid, disaster and bruen (also in `docs/word-plan.json` via `mkpool.py`, `docs/WORD-PLAN.md`, and two order choices); decodable, word check and choice check 0 flags; drafts `docs/drafts/w6l4-word-ipa.json` (185) and `w6l4-choice-ipa.json` (151); s327.test 6 of 6. S-330 to S-332: Missile Silo (rocket code, reach 30), Airship, Hornet Drone with a typed `jam` rule in the game and the Lab (Jam badge on the tower), map, 1,363 tower spots, waves, health, Anchor badge, 48 orders, 6 scout reports; s330_332.test 7 of 7; Lab `BUILT=1` equals stage 1b (`tools/power-plan/step9w6l4/results/built/`); golden plans for w6-l3, w6-l2, w6-l1 and w5-l5 0 moved; build passes; `w6l4/w6l4_play.py` 31 of 31 at 1366 x 768 and 1093 x 614. Card clip gap (`w6l4/clipgap.mts`, Intel cards included): buzz, disaster, fix, gantry, hornet, lose, silo, until, whole (S-333, `docs/drafts/w6l4-card-ipa.json`). Prompts S-326 to S-334 written; the W6-L2 prompts and S-297 to S-301 moved to the archive. Docs: brief section 13b, DESIGN section 30, AI-STUDIO decisions, CHECKLIST, STATUS (Dec 18 news to `docs/archive/STATUS-news-2026-12-20.md`), LEVEL-WORKFLOW, tool READMEs. Not tested: audio, the real mic, the speech worker, a Chromebook; the ground-hold check was not rerun.

## Dec 20, 2026: W6-L4 Storm Gantry stage 1b, the traced map (Opus)

Mr. Scott: yes to all three brief questions; map painted and pushed. Studio pulled read only (8e2a4af: the map and three sprites, art only; lint and build not run). Trace in `tools/placement/w6l4/` (README there): corners measured from colour runs across the pale road; three open corners and the storm rod traced by hand on 2x crops; compile.py and render.py give 1,363 legal spots (docs/W6-L4-map-traced.jpg). Scratch copy: `BUILD_GROUND['w6-l4']` rows added to the scratch buildGround.ts; every tool run with `MAP=./map_traced.json`. Coverage 0.87. Plans: A (no buy moved) Expert 8 of 8 Anchor 20 at 0.29 to 0.33, Hard 19.3, Normal 15.8; C Expert 8 of 8 (0.33: 6 of 8); seed 404 style 8 of 8; B Easy 0.22 8 of 8 Anchor 15.8, Normal 0 of 8; ten Silos 0 of 8. Robot 99 / 61 / 40 / 30. Rule 3 worst 10 under (Plasma; Radar and Lens out together 10 under). Ground-hold passes (top trap share 16%). Test Plans at Normal 0.36: camo gate as on Cloud Deck. Health unchanged: 0.22 / 0.36 / 0.34 / 0.29. Decision added to AI-STUDIO.md (shared beam, Hornet Drone, the jam). Noted for his eye: the rod's mast is painted across the last road run. Not tested: any browser play, audio, the real mic, a Chromebook.

## Dec 20, 2026: W6-L4 Storm Gantry brief (stage 1, Opus)

Mr. Scott: the 6 S-325 clips sound right (closes the rank 2). Studio 2465d63 cloned read only; lint, build and browser not run (stage 1, nothing built). Scratch copy at /home/claude/tests/scratch with `tools/power-plan/step9w6l4/simpatch.py` applied (the Gun Drone jam rule, scratch only). Wrote [docs/BRIEF-W6-L4.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L4.md), [docs/W6-L4-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-ORDERS.md), the sketch, the art list entry, DESIGN section 30, `tools/battle-orders/w6l4_orders.py`, the pool in `docs/word-plan.json` and `docs/WORD-PLAN.md`. Map: 148 sketches in four rounds, chosen try 6 of m4 (score 0.91): rifts at the top, both roads on one cross beam in opposite directions, then a join and one road. Lab: Silo as blast 54% against 51% as one-target shot (Hard 0.30); jam off 59%. Draft health 0.22 / 0.36 / 0.34 / 0.29: robot 100 / 66 / 46 / 29; plan A (five Silos) Expert 8 of 8 Anchor 20 up to 0.33, plan C (no Silo) 8 of 8, ten Silos alone 0 of 8; careless plan B wins Easy 8 of 8 and loses Normal 0 of 8. Rule 3 on Hard: worst 9 under (Plasma). Ground-hold: all 12 walls lose, top trap share 15%. Test Plans run at Normal 0.38 and 0.30 (hidden rays and rays in sight); not run at exactly 0.36. Reading: plan check and word check 0 flags, orders page 0 flags, keys 0 flags. Words left out: a known word plus -er (defender, invader, commander, computer), trial, dial, create. Open for stage 2: the mic on one-beat readings of fuel, cruel, duel, poem. Three questions for Mr. Scott: the shared cross beam, the jam, the name Hornet Drone. Not tested: audio, the real mic, a Chromebook.

## Dec 20, 2026: Test 147, S-325 passes (Studio 2465d63), listening page rebuilt

Studio pulled read only (2465d63, S-325, audio only: manifest, sprite.mp3, SESSION-LOG). Manifest diff against 08937e4: exactly the 6 "en" keys moved, 0 Spanish. Sprite grew 4,136.9 to 4,145.3 s, old file is its first bytes; every clip ends inside it. ffmpeg: tails 0.14 to 0.16 s, peaks -2.1 to -4.5 dB. last_vowel.py: the five "igh" takes open at F1 830 to 1,000 Hz and rise (eye); twenty and fifty near 330; emply has an l-like start. dump_words.ts run (needs /home/claude/jimmaoscott-lang/rift-runners-studio linked to the clone and node_modules linked from the scratch copy). Listening page rebuilt with CHANGED_SINCE the 08937e4 manifest and extras x09 to x01, x00a, x00 in that order: LEVELS unchanged, 6 changed. wsc_check.js (needs /home/user/jimmaoscott-lang/rift-runners-studio linked and the screenshot folder made) at both sizes: 6 changed, 0 console errors. S-325 marked tested. Not tested: the clips by ear, mic, Chromebook.

## Dec 20, 2026: W6-L3 Cloud Deck stage 8 report, closed on play, Test 146, S-325

Mr. Scott: game test passed (Normal and Expert, mic), ear card OK, six clips still sound like the correct word (twentigh, dirtigh, sixtigh, windigh, fiftigh, embty). Studio 08937e4 cloned read only (no new sync). Golden set saved for w6-l3 (tools/studio-tests/golden_08937e4_w6l3.json and .log; scratch copy at /home/claude/tests/scratch with bot.ts returning allEvaluated); w6-l2 and w6-l1 golden 0 moved. Cut the six clips and their real words from sprite.mp3 and measured the last vowel with praat-parselmouth: sixtigh and fiftigh end in a flat "ee" (F1 about 400 Hz), so the S-323 takes are the real word again. embty is unused since S-322; the empty row's choice is emply, which S-325 re-takes too. S-325 written: the voice gets only hint spellings (twen-tie, dir-tie, six-tie, win-dye, fif-tie, emp-lee) and the model must write down what it hears. Level closed on play; the W6-L4 brief waits for S-325 (rank 2). Not tested: audio by ear, mic, speech worker, Chromebook, browser (no new sync).

## Dec 20, 2026: W6-L3 Cloud Deck stage 7, Test 145 (Studio ee5a73d, 08937e4)

Studio pulled read only (ee5a73d S-321 to S-323, 08937e4 S-324); npm install, lint and build pass. S-321: only rule.ear.v1 changed (12.87), UI sprite same Git hash, last 0.15 s quiet, voice not cut; learning card page test all pass (Python Playwright needed the installed Chromium; wrapper in scratch). S-322: the level1.ts line equals studio-code/S-322; BUILD.md line in. Manifest diffs against 331ad25: exactly the 22 and 14 "en" keys moved, 0 Spanish. Sprite grew twice, each new file starts with the old one byte for byte; every clip ends inside it (the five S-319 card words now play). All 36 takes measured: onset 0.02 to 0.03 s, tail 0.12 to 0.26 s, peaks -1.4 to -3.6 dB. s313.test CLIPS=1 7 of 7; w6l3_play.py 32 of 32 at both sizes. Listening page rebuilt with a new CHANGED_SINCE option in build.py (ONLY_NEW_SINCE would have hidden 35 re-takes; meetal and beacon kept nearly their old lengths) and a new Cloud Deck order and card words section (extras/x00a.json); new headless check tools/studio-tests/w6l3/wsc_check.js: 36 changed, 0 console errors at both sizes. Fixes batch marked tested. No rank 1 or 2 open. Not tested: audio by ear, mic, speech worker, Chromebook.

## Dec 20, 2026 (Opus): W6-L3 Cloud Deck stage 6, Test 144 (Studio 331ad25), listening list, Fixes batch S-322 to S-324

Studio pulled read only (0989016 S-316 to S-319, 331ad25 S-320); lint and build pass. S-316 to S-318 edit files chained on c5eee7d equal 0989016 (11 files); six BUILD.md lines in. S-319: manifest has the five clips but sprite.mp3 did not change (4,080.7 s long; the clips start at 4,081.1 to 4,086.1 s), so they play nothing (rank 2). S-320 diff read: drawing and look timers only. s316_318.test 6 of 6; w6l3_play.py 32 of 32 at both sizes; new `tools/studio-tests/w6l3/s320_look.py` 10 of 10 at both sizes, calm motion on and off. Lab BUILT=1: six runs equal stage 2. Golden w6-l2, w6-l1, w5-l5: 0 moved (golden_plans.ts needs /home/claude/tests/scratch linked to the Studio clone). w6l2_play.py 42 of 42 at both sizes. Mr. Scott's listening list: 31 clips (22 Hangar Nine, 9 Cloud Deck); every sound spelling right; he said some sounded exactly like another. Scan of every W6-L2 and W6-L3 choice for one-voicing changes: only embty sits between consonants (cannot be heard apart from empty). Claude's call: emply (S-322 prewritten, s313.test 6 of 6, lint and build pass on a scratch copy of 331ad25); choice_check.py now flags this case; DESIGN section 29 and AI-STUDIO.md note it. emply, beacon, check, drift, rumble and seek added to docs/word-ipa.json. Prompts: S-322 (code), S-323 (22 Hangar Nine re-takes, Sync now), S-324 (8 Cloud Deck re-takes, emply, the five card words, Sync now). S-316 to S-320 marked tested. Listening page not rebuilt this session: next session rebuilds it with ONLY_NEW_SINCE the 331ad25 manifest, so only the 36 new takes show. Not tested: audio, mic, speech worker, Chromebook.

## Dec 20, 2026 (Opus): learning card check, S-321

Mr. Scott's learning card list: 54 OK (both Cloud Deck cards among them), rule.ear.v1 Fix timing. Cut the clip from the Studio ui sprite (c5eee7d) and measured it with ffmpeg: voice ends at 12.72 s (silencedetect -38 dB), clip length 13.8555 s, tail -45.9 dB after 12.87 s; one 0.88 s pause between sentences (eer and air have none over 0.73 s). Wrote S-321: the manifest length becomes 12.87, no re-record. Test 143 note added; CHECKLIST and STATUS updated.

## Dec 20, 2026 (Opus): W6-L3 Cloud Deck stage 4, Test 143 (Studio c5eee7d)

Mr. Scott synced S-312 to S-315. Studio pulled (read only), lint and build pass. Code files byte for byte the scratch copy; BUILD.md lines in. Clips: 315 words, runes, parts and choices plus 2 rule lines, 0 older moved, check:audio only "extra key" on new clips. s313.test CLIPS=1 7 of 7; s312.test 6 of 7 (expected: its older-level check predates S-313's Hangar Nine link). New `tools/studio-tests/w6l3/s313_words_play.py` 10 of 10 at both sizes. Merged both drafts into docs/word-ipa.json (3,906). Listening page rebuilt with `NEW_AS_CHANGED=1`; `tools/word-sound-check/build.py` now takes "tags" in an extra file, used for a new Cloud Deck word parts section (88 syl: clips); the extra section files are saved in `tools/word-sound-check/extras/` (x09 to x00 is the order to pass them). Changed only 547. Learning card page rebuilt, test ALL PASS. Watches: syl:ea 1.49 s; words sound pack 32.6 MB of 50 MB (rank 3). Prompt statuses: S-312 to S-315 tested; S-316 to S-320 ready.

## Dec 20, 2026 (Opus): W6-L3 Cloud Deck stage 2 (Code, Words and World batches)

Scratch copy of Studio db307c4 (read only clone, packages installed, lint passes). Wrote and applied `tools/studio-tests/w6l3/s312_patch.py` to `s318_patch.py` in order, made the edit files with `w4l2/mkedits_all.py` into `studio-code/S-312`, `S-313`, `S-316`, `S-317`, `S-318` (READMEs written), and checked the chain from db307c4 with `apply_edits_check.py` (every file OK). S-312: `cle` and `vcccv` tiles, two rule cards, a speech rule that ties the le part to its final l ("lit" passed for little before it); s312.test 7 of 7; mic replay 1,551 lines, 0 changed. S-313: `w6l3_list.py` (64 words, 12 runes, 152 choices); humble replaces rumble (the part "rum" is on the blocked list's sound check), also in `docs/word-plan.json` and `docs/WORD-PLAN.md`; decodable, word check and choice check 0 flags; clip drafts `docs/drafts/w6l3-word-ipa.json` (163) and `w6l3-choice-ipa.json` (152); s313.test 6 of 6. S-316 to S-318: Radar Tower (archer code, `detects`), Cloud Ray, Storm Mech, map, ground, waves, health, Anchor badge, 48 orders, 6 scout reports; s316_318.test 6 of 6; Lab `BUILT=1` equals stage 1b (results in `tools/power-plan/step9w6l3/results/built/`); golden plans for w6-l2, w6-l1 and w5-l5 0 moved; build passes; `w6l3/w6l3_play.py` 32 of 32 at 1366 x 768 and 1093 x 614. Card clip gap (`w6l3/clipgap.mts`): beacon, check, drift, rumble, seek (S-319). Prompts S-312 to S-320 written; the W6-L1 prompts moved to the archive. Docs: brief section 13b, DESIGN section 29, AI-STUDIO decisions, CHECKLIST, STATUS, tool READMEs. Not tested: audio, the real mic, the speech worker, a Chromebook; the ground-hold check was not rerun.

## Dec 20, 2026 (Opus): W6-L3 Cloud Deck map traced (stage 1b)

Mr. Scott: yes to all three Cloud Deck questions; map and three sprites synced (Studio db307c4, art only since 6ead68e). Studio cloned read only, packages installed; no browser test (no code change). Traced the painting with new tools/placement/w6l3/ (fit.py, make_map.py, loops.py, README): road corners within 0.01 of the sketch, holes within 0.02, no redo; road A 2,381 and road B 2,175 world px, worst turn 69 degrees; Anchor at the beacon (0.6843, 0.9015); Warden moved to (0.59, 0.88) off a painted sack; three open sky holes and the beacon as no-build; 13 prop cuts; cloud wisps and steel plates stay buildable. compile.py and render.py: 1,100 spots (docs/W6-L3-map-traced.jpg); areas.json w6-l3 entry added. Lab on a scratch copy of db307c4 with the w6-l3 ground rows: waves_traced.json = waves_draft.json; plan A moved to legal deck (6 of 19) wins Expert 8 of 8 Anchor 20 up to 0.32 (7 of 8 at 0.38), fresh seeds 8 of 8 to 0.36; plan B wins Easy, loses Normal; robot 93 / 70 / 49 / 29, all in band; health unchanged 0.20 / 0.30 / 0.32 / 0.30, Expert next step 0.32. Second style: robot seed 404 (plan C, Tesla, Cryo, Flak, one Radar) Expert 7 of 8, Hard 8 of 8. Rule 3 Hard 0.32 passes (Radar 4 under; Radar and Lens out 15 under). Ground-hold: 12 walls moved to legal deck lose 10 of 10, Fog 16% top. Test Plans at Normal 0.30: gate holds (only One of each, with a Lens, wins Normal); rays in sight 11 of 40 random. Sprites checked against the art list (39, 50, 54 KB). Brief sections 1b and 14 written; art list W6-L3-A to D ticked; AI-STUDIO.md decision added (BUILD.md gets it through the World prompt). Installed scipy, scikit-image and shapely. Not tested: audio, mic, browser. Next: stage 2 (Opus).

---

## Dec 19, 2026 (Opus): W6-L3 Cloud Deck brief (stage 1)

Hangar Nine closed (Test 142), so the next level's brief could start. Studio 6ead68e, read only (cloned, packages installed; no new build or browser test this session, Test 142 covers 6ead68e). Wrote docs/BRIEF-W6-L3.md. Pool rewritten in docs/word-plan.json at made-up word share 0.15: 64 real words (36 consonant-le, 28 with three middle consonants), 12 tap-only runes, 0 flags in check_decodable --plan and the planned-level word check; docs/WORD-PLAN.md section edited by hand; eag-le and need-le splits fixed to ea-gle and nee-dle. Map: 48 sketches scored 0.69 to 1.01, then 24 with a jog in each road scored 0.92 to 0.99; chosen a ring of deck around one open well (0.92, about 1,200 legal spots, no bridges). Radar Tower, Cloud Ray and Storm Mech at planned numbers; Cloud Ray plainly visible on Easy (draft call). Draft waves (World 6 machines only, four kinds in Waves 2 to 5, Easy list at 0.6). Draft health 0.20 / 0.30 / 0.32 / 0.30: plan A (robot seed 202) wins Expert 8 of 8 with a 95% reader at 0.30 and 7 of 8 at 0.32; careless plan B wins Easy only, so Normal was set with the fixed Test Plans run with the rays in sight (0.28 and 0.36; 0.30 itself not run). Rule 3 on Hard passes (Plasma 7 under; Radar 2 under; Radar and Lens both out 25 under, the camo gate). Ground-hold check passes at full trap power (12 walls lose 10 of 10). Reading text: 48 orders, 6 scout reports, Intel and card text, 0 flags (docs/W6-L3-ORDERS.md, tools/battle-orders/w6l3_orders.py); "deck" flagged as sounding like a blocked word, so cards say "the base". Art list Level 3 written (map and three sprites). DESIGN.md section 29 added and the skill table share set to 0.15. Tools: tools/power-plan/step9w6l3/ (README). Installed cmudict, wordfreq and pillow for the checkers. Not done: no browser play, no audio, no mic; every balance number is on the sketch and is reset at stage 1b. Three questions for Mr. Scott (map as sketched, hidden rays on Easy, the word "deck" in the title).

---

## Dec 19, 2026 (Opus): Test 142, S-311 passes, Hangar Nine closed (W6-L2 stage 9)

Studio 6ead68e, read only. apply_edits_check.py: studio-code/S-311 on 157c4c2 equals 6ead68e. Lint and build pass. s311_badge.py at both sizes: the Hangar Nine badge shows in full above the crystal; Skyport Docks, Charger Ridge and Saltglass Shore unchanged; console clean. w6l2_play.py 42 of 42 at both sizes. Golden set saved for w6-l2 (golden_6ead68e_w6l2.json); w6-l1 and w5-l5 golden 0 moved. Mr. Scott: "play was good at hard and expert"; listening list later (does not hold the close, as on Charger Ridge). Level closed. Installed the Python playwright package again (pyshim). Not tested: audio, mic, speech worker, Chromebook. Next: W6-L3 Cloud Deck brief (Opus).

---

## Dec 19, 2026 (Opus): Test 141, Hangar Nine World batch passes (W6-L2 stage 6)

Studio 157c4c2, read only (a3fa499 S-306 to S-309, 157c4c2 S-310). Mr. Scott sent no listening list. S-306, S-307 and S-308 edit files applied in order to 19f5337 equal a3fa499 (11 files); five BUILD.md lines in. S-309: 12 clips added, 0 older moved, old sprite bytes identical; clipgap.mts shows no gap. S-310 diff read: drawing and card styling only, every data-testid and word kept. Lint and build pass. s306_308.test.mts 6 of 6; w6l2_play.py 42 of 42 at both sizes (the Look back check now ignores case, since S-310 shows the label in capitals); Lab BUILT=1 equals stage 2 (plan A Expert 8 of 8 at 95%, Hard 8 of 8, plan B Easy 8 of 8, Normal 0 of 8); w6l1_play.py 29 of 29 and w5l5_play.py 28 of 28 at both sizes; golden w6-l1 and w5-l5 0 moved. Found: the Anchor badge sits under the Locks bar at 1093 x 614 (rank 2). S-311 prewritten (studio-code/S-311, one line, as S-300) and tested on a scratch copy with new s311_badge.py (before and after screenshots, four levels, both sizes). Listening page rebuilt (ONLY_NEW_SINCE the a0a78ae manifest, 329 under Changed only, a Hangar Nine order, scout and card words section added, older sections kept; page loads with no errors). Installed the Python playwright package again (the pyshim points it at the preinstalled browser). Not tested: audio, mic, speech worker, Chromebook.

---

## Dec 19, 2026 (Opus): Test 140, Hangar Nine Words batch passes

Studio 19f5337, read only. S-302 (65888c4) and S-302 plus S-303 (19f5337) src files equal the tested scratch copies byte for byte; five BUILD.md lines in. Manifests: 317 word clips and 5 UI clips added, 0 older moved; check:audio shows only "extra key" on the new clips. s303.test.mts CLIPS=1 7 of 7. New s303_words_play.py 8 of 8 at both sizes. W6-L2 IPA drafts merged into docs/word-ipa.json (3,591). Listening page rebuilt (ONLY_NEW_SINCE the a0a78ae manifest, 317 under Changed only, extra sections kept) and learning card page rebuilt (page test ALL PASS). S-302 to S-305 marked tested. Next: Mr. Scott finishes S-306 to S-310 and syncs; then the stage 6 test.

---

## Dec 19, 2026 (Opus): W6-L2 Hangar Nine stage 2, nine prompts

Studio a0a78ae (read only). Scratch copy at /home/user/work/scratch. Prewrote and tested: S-302 (open, flex, y_i and y_e tiles; four rule cards; speech: a two-part word that ends in a vowel needs its last vowel heard; the scout report bonus card, pay, dare and record counts; the Lab rule), S-303 (64 words, 12 runes, made by tools/studio-tests/w6l2_list.py; local's choice is now loccal; the part six reviewed and kept), S-306 (Sonic Cannon on the Gravity Snare's code with plain damage, limit 2; Jet Trooper; Riot Mech; Intel and Spanish), S-307 (map, 998 spots, waves and health from the Lab files, tools/studio-tests/w6l2/s307_patch.py), S-308 (48 orders, 6 scout reports). Audio and look prompts: S-304 (175 clips, 4 rule lines, the dare), S-305 (142 choices), S-309 (12 clips: answer, damp, door, frozen, hid, pull, push, report, runway, so, who, zoom), S-310 (looks, the bonus card's look, the Look back fit at 1093 x 614).

Checks: lint and build pass; the edit files applied in order to a0a78ae give exactly the tested copy; s302.test.mts 13 of 13 (on the S-302 copy), s303.test.mts 6 of 6, s306_308.test.mts 6 of 6; mic replay of 517 saved tries unchanged; golden plans (w6-l1, w5-l5, w5-l2) 0 moved; Lab on the built level (results/built): plan A Expert 8 of 8 at a 95% reader, Hard 8 of 8, plan B Easy 8 of 8, Normal 0 of 8; browser w6l2_play.py 42 of 42 at 1366 x 768 and 1093 x 614. Found: the Resonator cracks only the metal coat (brief corrected). Installed the Python playwright package to match the preinstalled browser. Not tested: audio, the real mic, the speech worker, a Chromebook.

Old finished prompts (S-284 and older) moved to docs/archive/STUDIO-PROMPTS-ARCHIVE.md; prompts still ready or on hold stay.

---

## Dec 19, 2026 (Opus): W6-L2 Hangar Nine stage 1b, the map traced

Studio a0a78ae (read only): the Hangar Nine map and the Sonic Cannon, Jet Trooper and Riot Mech sprites. The painting follows the sketch (road corners within 0.01, pits within 0.02, the Anchor 0.016 east at the radar post's side); no redo. Traced in tools/placement/w6l2/ (README): roads from brightness profiles across the road's dark edge lines (A 1,960, B 1,897 world px; a guide point on long legs fixed a 244 degree spline kink at road A's first corner, worst turn now 91); the three pits by hand on 2x crops, guided by a sky colour mask that also caught one steel plate (left buildable); the radar post and six crate and barrel stacks cut. 998 legal spots (docs/W6-L2-map-traced.jpg). Lab on a scratch copy of a0a78ae with the w6-l2 ground rows: the Lab refuses each pit with the open sky message. Plan A moved 2 of 13 buys, plan B 2 of 11. Health unchanged 0.20 / 0.26 / 0.42 / 0.42: plan A Expert 8 of 8 (95% reader, fresh seeds too; 0.44 fresh 7 of 8), plan B Easy 8 of 8 and Normal 0 of 8; robot 87 / 82 / 48 / 12 (as on the sketch). Rule 3 Hard 0.42: control 48, no tower more than 7 under; Sonic Cannon 3 under (was 14), watch closed. Ground-hold (walls moved to legal ground): passes, top trap share 33%, plan A top tower 47%. Test Plans: Golem trap and Rail sniper now lose Normal; new alarm "too strong alone: Tesla Spire on Hard (6/8)", kept as a watch (Claude's call, as on W5-L1). Sprites match the art list. Brief section 1b, art list, CHECKLIST, LEVEL-WORKFLOW, STATUS updated. Not done: no browser play, audio or mic (nothing new is built in the game yet). Next: stage 2 (Opus).

---

## Dec 19, 2026 (Opus): Hangar Nine questions answered

Mr. Scott: yes to all three (map as sketched, Sonic Cannon on the road with rings of sound, two scout report counts in the level record). Recorded in the brief (section 14), AI-STUDIO.md, STATUS, CHECKLIST and LEVEL-WORKFLOW. The Studio BUILD.md gets the decisions with the stage 2 prompts. Next: he paints map W6-L2-A.

---

## Dec 19, 2026 (Opus): Skyport Docks closed, W6-L2 Hangar Nine brief (stage 1) with the scout report bonus

Mr. Scott closed Skyport Docks. Saved its golden set (tools/studio-tests/golden_c77e4ae_w6l1.json, Studio c77e4ae, read only). Wrote docs/BRIEF-W6-L2.md. Pool rewritten in docs/word-plan.json at made-up word share 0.15: 64 real words (28 open, 16 flex, 8 y long i, 12 y long e), 12 tap-only runes, 0 flags in check_decodable --plan (669 words) and the planned-level word check; docs/WORD-PLAN.md section edited by hand. Map: 48 sketches scored 0.88 to 1.06; chosen a hangar floor with three open pits and one runway (1.05, about 1,100 legal spots, no bridges). Sonic Cannon, Jet Trooper and Riot Mech at planned numbers. Draft waves (four creature kinds in Waves 2 to 5, Easy list at 0.6). Draft health 0.20 / 0.26 / 0.42 / 0.42: plan A (robot seed 404) wins Expert 8 of 8 with a 95% reader up to 0.42, careless plan B wins Easy only, so Normal was set with the fixed Test Plans. Rule 3 on Hard passes (Sonic Cannon 14 under, limit 15, watch). Ground-hold check passes at full trap power (8 walls lose 10 of 10). Scout report bonus: pay set in Forge words (Ready 0.75, showing 2.25, hidden 3.25, second chance 1.5) and run in the Lab with a scratch patch of sim.ts; it moves no win. Wording changed to "one more chance" and a new message without "challenge", "earned" or "another". Reading text: 48 orders, 6 scout reports, Intel and card text, 0 flags (docs/W6-L2-ORDERS.md, tools/battle-orders/w6l2_orders.py). Art list Level 2 written (map and three sprites). DESIGN.md section 28 added; AI-STUDIO.md decision line updated. Tools: tools/power-plan/step9w6l2/ (README). Not done: no browser play, no audio, no mic; every balance number is on the sketch and is reset at stage 1b. Three questions for Mr. Scott (map as sketched, the Sonic Cannon's look, two new counts for the Sheet).

---

## Dec 19, 2026 (Sonnet): Test 139, S-298 to S-301 pass

Studio c77e4ae, read only. Lint and build pass. riftSeal.ts and CanvasBattleEngine.ts equal the S-299 and S-300 edit files (apply_edits_check 1 of 1 each). Wrote s298_s299.py (298 of 298 at both sizes), s301_forge.py (32 of 32 at both sizes) and s300_badge.py (screenshots); s299.test.mts 6 of 6, w6l1_play.py 29 of 29, w5l5_play.py 28 of 28. The python Playwright here needs the shim in tools/studio-tests/pyshim (a different browser build is installed). The old s153_seal.py is out of date by design and is marked as replaced. Not tested: audio, mic, speech worker, Chromebook. No rank 1 or 2 problem open. No new prompts: Mr. Scott plays Skyport Docks next, and the W6-L2 brief (with the scout report bonus) is an Opus session after he closes it.

---

## Dec 19, 2026 (Sonnet): S-301 from Mr. Scott's playtest

Mr. Scott: the voice check is not clear enough; after it finishes the Forge shows the same word again with no sign it is done. Read the Studio (read only): QuickVoiceCheckModal's footer button says "Back to Battle" and RuneForgePanel's onClose only closes the modal and resets the miss counter, with no feedback line. Prompt S-301 (screen only, no prewritten code): button "Done: try the word again", a green or amber Forge line naming the word, cleared on the next try; Settings route unchanged. Not run in a browser by me yet.

---

## Dec 19, 2026 (Sonnet): S-300 from Mr. Scott's playtest

Mr. Scott, playtesting Skyport Docks, could not see the Rift Anchor points at the bottom of the screen. Cause (CanvasBattleEngine.ts, drawLandmarkBadges): the badge sits 44 px under the crystal and the Rift Locks bar covers it; only w5-l4 was special-cased (S-272). Reproduced at 1093 x 614 on d645685 ("ift Anchor 20/20"). One-line fix for w6-l1 tested on a scratch copy: lint and build pass, badge fully visible at 1366 x 768 and 1093 x 614. Prompt S-300 written (studio-code/S-300), kept separate from the Seal prompts (one job per prompt).

---

## Dec 19, 2026 (Sonnet): Rift Seal prompts S-298 and S-299 written

Mr. Scott approved writing the Seal prompts from the Dec 19 talk. Read the Studio Seal code at d645685 (read only). S-298 (screen only): after a read aloud the screen says "Seal closed" and the score, amber words, personal best and crystals show only after "Show my score"; pay, record and Words to practice unchanged. S-299 (prewritten, studio-code/S-299): the tap path asks every check of the length (3, 3, 4) in reading order; full read at 2 of 3 or 3 of 4 first picks; pay unchanged; a blind guess earns it about 26% and 11% (was 33%). The passages already had these checks, so no new questions or clips. Scratch copy of d645685: lint passes, s299.test.mts 6 of 6. The Lab needs no run (the Seal is paid as a fixed number of word reads).

---

## Dec 19, 2026 (Sonnet): Test 138, S-297 passes

Studio d645685, read only. Lint and build pass. scoutReports.ts equals the S-297 edit file (apply_edits_check 1 of 1); only it, BUILD.md and SESSION-LOG.md changed. s297.test.mts 6 of 6; w5scout_play.py 24 of 24, w5l5_play.py 28 of 28 and w6l1_play.py 29 of 29, both sizes. Not tested: audio, mic, speech worker, Chromebook. No rank 1 or 2 problem open. No new prompts: the Rift Seal prompts wait for Mr. Scott's go-ahead, and the W6-L2 brief is an Opus session after he closes Skyport Docks.

---

## Dec 19, 2026: Rift Seal talk with Mr. Scott (talk only, no prompt)

Same chat as the scout report bonus. Mr. Scott asked how the Seal can show fluency when reading aloud is never required, and whether a tap fluency number could be trusted. Answer: no tap fluency score; the rule stays; the Seal is fluency practice and a teacher-started Rift Scan is the test. He says students tap mostly to avoid reading aloud near others, and most play will be at home or in spare time. Plan in DESIGN.md ("Rift Seal: practice, privacy and the tap path"): private result first, then a stronger tap check; the read again list is held back. He confirmed S-297 is run and synced (Studio d645685) and will start a Sonnet session to test it. Nothing built, no Lab run.

---

## Dec 19, 2026: scout report bonus planned with Mr. Scott (talk only, no prompt)

Mr. Scott's idea: let a student hide the scout report before answering for bonus crystals. Read the Studio cards at 43f93f1 (read only). Decided: scout reports only, from W6-L2 forward, framed as an earned unlock; question hidden until the pick; a hidden miss brings the report back in a new color with "You get another chance" and a lower second pay; "Answer: ..." only after the final miss; most pay moves from the Ready tap to the question from W6-L2 (today Ready pays with no check); one unlock message that is also the directions clip, with a replay button. World 5, Skyport Docks and battle orders unchanged. Recorded in DESIGN.md (after the World 5 scout questions entry) and AI-STUDIO.md. No code, no Lab run, no prompt. Next: S-297 first; the bonus goes into the W6-L2 brief (Opus) with the Lab run. Mr. Scott wants to talk about the Rift Seal next (its tap path has the same guess hole).

---

## Dec 19, 2026 (Opus): S-297, World 5 scout reports ask their own questions

Caught up from Tests 135 to 137 (Skyport Docks built, no rank 1 or 2 open). Took the open CHECKLIST item from Mr. Scott's Dec 18 note. Wrote 25 new World 5 reports (docs/W5-SCOUT-QUESTIONS.md, source tools/studio-tests/w5scout/reports.py): kinds first, last, not in this wave, action; shown cards (Waves 3, 5, 7) three different kinds. Lava Steps has all seven kinds in Waves 4 to 7, so "not" works there only on Wave 3; that forced a fourth kind. Wave 2 reports of L2 to L4 fixed to the built waves. Reading check 0 flags, no new clips. Scratch 43f93f1: lint and build pass, edit file exact, unit 6 of 6, w5scout_play 24 of 24 and w5l5_play 28 of 28 at both sizes (w5l5_play updated for the new answers). STATUS Do next cleaned of stale Dec 18 lines. Prompt S-297 written.

---

## Dec 18, 2026 (Sonnet): Test 137, S-295 and S-296 pass

Studio 43f93f1, read only. S-296 edit files equal the Studio (2 of 2); s296_rocket.py 6 of 6, w6l1_play.py 29 of 29, w5l5_play.py 28 of 28, both sizes. jorth: only its manifest entry moved, old sprite bytes identical, ending fades softly (no burst), check:audio quiet. Listening page: jorth removed from BASELINE by hand (its length change is under the 0.004 threshold). Mr. Scott beat Skyport Docks on Expert and will playtest more later. No new prompts: Skyport Docks closes after his playtest, then the W6-L2 brief (Opus).

---

## Dec 18, 2026 (Sonnet): S-296, Swarm Rockets fire three rockets

Mr. Scott: Swarm Rockets sends one rocket. Cause: the Rocket Launcher branch in CanvasBattleEngine.ts and the Ember Cannon branch in sim.ts both ignored multi 3 (only the archer branch used it). Fixed on a scratch copy of e88f2d6 (studio-code/S-296): one rocket per target, up to three. Browser s296_rocket.py 6 of 6 at both sizes; plan A Expert 0.22 identical (8 of 8, Anchor 19.4); robot floor within noise. Prompt S-296 written.

---

## Dec 18, 2026 (Sonnet): Test 136, S-290 to S-294 pass; S-295 re-records jorth

Studio e88f2d6, read only. Chained S-290 to S-292 edits equal the Studio at 8729c32 in all 12 files; unit 7 of 7; browser 29 of 29 at both sizes; Titan Forge 28, Charger Ridge 24, S-287 13. S-294 look check: 2 drones per bay at most, calm motion fine. Listening page rebuilt with the extras kept (build.py, ONLY_NEW_SINCE the 0d272ff manifest): contact cantact, new Skyport orders section, 3 changed clips. IPA for bot, crash, blow added to docs/word-ipa.json. Mr. Scott's list: jorth ends in a t burst (measured). S-295 written. Next: he runs S-295 and syncs, then plays Skyport Docks on Normal and Expert.

---

## Dec 18, 2026 (Sonnet): Test 135, S-286 to S-289 pass; listening and learning card pages rebuilt

Studio 0d272ff, read only. S-287 code equals studio-code/S-287 exactly; unit 10 of 11 (the miss is the known cintact versus cantact choice, fixed by S-290); browser 13 of 13 at both sizes; Titan Forge 28 of 28. Manifests: 316 new word clips and 2 rule lines, none of the older clips moved. check:audio shows only "extra key" on the new clips. W6-L1 IPA drafts merged into docs/word-ipa.json. Listening page rebuilt with ONLY_NEW_SINCE (316 under Changed only, plus a Skyport Docks section) and the learning card page rebuilt. Next: Mr. Scott listens, then runs S-290 to S-294.

---

## Dec 18, 2026 (Opus): Test 134, Words batch not on GitHub; W6-L1 World batch prewritten

Studio on GitHub still fe5bebc (ls-remote, fetch, one branch): S-286 to S-289 not synced, so no test and no listening page rebuild. Found that S-287 gives contact the choice cintact while S-289 records cantact (151 of 152 choices match); fixed in S-290. Scratch: fe5bebc + S-287 (apply_edits_inplace), patch scripts tools/studio-tests/w6l1/s290_patch.py, s291_patch.py (from map_traced.json, waves_traced.json, buildGround_w6l1.ts), s292_patch.py, edit files by w4l2/mkedits_all.py; chain to a clean fe5bebc identical. S-290 Drone Bay (archer behavior, multi 2, electric, look 'drone'), Sky Glider, Hover Bot, Intel, Spanish, sprites, testPlans; S-291 map, open sky, bridges, ground, waves, health, 700 crystals, towers, lockedSpecs drone only; S-292 48 orders and six scout reports with their own questions (Mr. Scott's note; kinds last, follows X, X follows, not in wave; "before" and "after" not decodable yet, so "follow" both ways), question words tappable, questionEs, "Answer:" on a miss. New: dumplevel.mts (Lab level and built level: no field differs), plan.mts BUILT=1 (A Expert 8/8 19.4, Hard and Normal 8/8; B Easy 8/8, Normal 4/8 2.4, Hard 0/8), s290_292.test.mts 7 of 7, w6l1_play.py 29 of 29 at both sizes; Titan Forge 28, Charger Ridge 24, s287_skyport 13 at both sizes, s287.test 10. Word checks 0 flags; new clips bot, crash, blow (S-293). S-294 looks written for AI Studio (drone-less picture, code drones). Docs: STUDIO-PROMPTS (S-290 to S-294, Words batch status sent), STUDIO-TESTS Test 134, DESIGN 27, W6-L1-ORDERS scout section, BRIEF-W6-L1 World batch, AI-STUDIO decisions, CHECKLIST, STATUS. Next: Mr. Scott syncs the Words batch; then the World batch.

---

## Dec 18, 2026 (Opus): W6-L1 Skyport Docks stage 2, Words batch prewritten

Studio fe5bebc, read only; scratch copies for the Lab (tests/scratch with the W6-L1 build ground) and S-287 (tests/s287). Found the step9w6l1 setup copied Titan Forge's trapPower into Skyport Docks; removed. Old plan A on the S-284 Shock Trap: Expert 1 of 8, Hard 3 of 8. Robot on Expert 0.22, four seeds: every best plan 8 of 8 at a 95% reader; new plan A smart/A_s2.json (seed 404) 8 of 8 Anchor 19.4, fresh seeds 19.1, 0.23 8 of 8, 0.24 7 of 8. Drone Bay swaps weaker. Ground-hold check (six hand walls on legal ground) passes at full trap power and at 0.5: no trapPower. Robot floor 87 / 74 / 41 / 14 at 0.12 / 0.20 / 0.24 / 0.22, health unchanged. Rule 3 Hard over 4 seeds passes, Golem 11.5 under (watch). Prewrote studio-code/S-287 (40 edits in 10 files: World 6, words, syllable tiles, part: and syl: sound keys, Slow blend 320 ms, split mark, two rule cards, two-part speech scorer, runes tap only, tabs wrap). Lint, build, apply_edits_check, s287.test.mts 10 of 10, s287_skyport.py 13 of 13 at both sizes, w5l5_play.py 28 of 28, saved mic tries 517 with no change, word checks 0 flags. Choices changed: garden, contest, sandstorm (t and d blur), contact (cantact), fitsheg (fitseg) and chetchen (chetjen) where the sounds ran together. VC/CV rule line drops "each part has a short vowel". New tools: w6l1_list.py, w6l1_clips.py (IPA drafts, 164 and 152 clips), w6l1/ tests, step9w6l1 w6wrap.mts and legal_spots.mts. Prompts S-287 to S-289. Orders and scout reports moved to the World batch. Next: Mr. Scott runs S-286 to S-289; Sonnet tests them and prewrites the World batch.

---

## Dec 18, 2026: Test 133, S-283 to S-285 pass, World 5 closed

Studio fe5bebc, read only. Mr. Scott ran S-284 and S-285 and synced (S-283 in the same sync) and reported both levels feel good. Files equal the prewritten code (apply_edits_check; engine has the S-284 edits plus S-285 drawing only); video byte for byte. Ground-hold check passes on both levels on the Studio's own files. Browser: s284_traps.py 17 of 17, new s285_hop.py 19 of 19, w5l4_play.py 24 of 24, w5l5_play.py 28 of 28, s283_w5_video.py 14 of 14 (needs env STUDIO=clone), all at both sizes. Closed W5-L4 and W5-L5; golden sets saved on fe5bebc. One problem, rank 3: the Studio BUILD.md still says Charger Ridge Expert 0.17; S-286 written (one line). AI-STUDIO.md decision line updated to 0.14. Next: W6-L1 stage 2 (Opus), starting with Skyport Docks health and the ground-hold check on the new Shock Trap numbers; the scout report question variety.

---

## Dec 18, 2026 (Opus): Test 132, road traps retuned (S-284, S-285)

Studio 006d90b, read only; scratch copy for the Lab and browser. Mr. Scott: two Overload Traps, two Fogs and four Prisms win Charger Ridge Expert with the traps making most kills; he sent a screenshot and two ideas mid-session (hordes that jump traps; flier hordes do the same). Rebuilt his layout: 10 of 10 at 0.17, Shock Trap 69% of damage; the traps hold the ground at any health. New tools in tools/power-plan/trap-retune/ (run, robot, search, sweep, patch switches, groundhold.mts). Sweeps: a trap alone loses Wave 1, so the check uses walls and damage share; damage cuts alone need about 10%; leaping hounds plus Shock Trap 18% and trap power 0.5 for Spike Pit and Fog pass. New per-level `trapPower` (closed levels untouched), `leapsFog` flag, new smart plans (A_s284.json for both levels), Charger Ridge Expert 0.14, Titan Forge Expert 0.20. Prewrote studio-code/S-284 (18 edits in 4 files), lint and build pass, ground-hold check passes on both levels, browser s284_traps.py 17 of 17 at both sizes; play tests now expect the S-284 health. Hound Intel card rewritten, 0 flags. Ground-hold check added to LEVEL-WORKFLOW. Next: Mr. Scott runs S-284 and S-285, syncs, plays Charger Ridge and Titan Forge on Expert. W6-L1 stage 2 must re-run health and the check.

---

## Dec 18, 2026 (Opus): W6-L1 Skyport Docks stage 1b, map traced

Studio 006d90b (map c21d8d8, sprites 006d90b), read only. The painting follows the sketch (corners within 0.01); new: the lighthouse is the Anchor (the road passes its lamp and runs behind it), rope bridges, crates. Traced two roads (2,267 and 2,240 world px, worst turn 147 degrees), the four dock tops by colour, open sky as no-build labelled "No tower can stand in open sky", the lighthouse, three bridges; painted-road colour test off (plank road and deck match), the 26 px road clearance covers it. 131 tower spots (tools/placement/w6l1/, docs/W6-L1-map-traced.jpg). Warden moved to (0.58, 0.93) so it does not cover the strong area. Lab on the traced map: health 0.12 / 0.20 / 0.24 / 0.22 (Normal up from 0.19: careless plan 4 of 8 at 0.20); plan A on legal ground (14 of 17 buys moved, plan.mts FIXR) Expert 8 of 8, Anchor 17.1; rule 3 max 7 under; Golem trap and One of each lose Hard and Expert; "required tower: Golem on Hard" alarm is noise (robot without it 39 vs 45). Sprites match the art list; stage 2 note on the painted drones. Brief section 1b.

---

## Dec 18, 2026 (Opus): World 5 boss video (S-283)

AI Studio froze while stitching the World 5 boss clips ("Failed to restore"); after a reload it reported no file changes after S-282. Mr. Scott shared the three clips by Drive link (environment now allows drive.google.com and drive.usercontent.google.com; the Drive connector is a different account). Claude made the video: clip 1 from 0.25 s, clip 2 whole, clip 3 to 7.5 s with its first 68 frames zoomed past the black bars (tools/boss-video/debar.py), short sound fades at the cuts, loudnorm I=-15, 0.6 s fade out, two-pass H.264 1650k + AAC 128k 44.1 kHz. Result 19.25 s, 4,311,341 bytes, largest brightness jump 14.5 (limit 51). Stored in studio-code/S-283 with prompt S-283 (attach the file in a new chat; AI Studio never edits video, added to AI-STUDIO.md decisions and CLAUDE.md). Scratch copy of Studio b6c337d: lint, build, tools/studio-tests/s283_w5_video.py 14 of 14 at both sizes. Skyport Docks map synced (Studio c21d8d8); trace next.

## Dec 18, 2026 (Opus): W6-L1 answers

Mr. Scott said yes to both picks: the Drone Bay shows two small drones flying out, zapping and flying back; the Skyport Docks map stays mostly open sky with towers only on the docks. Recorded in the brief (section 13), AI-STUDIO.md decisions, CHECKLIST, STATUS and LEVEL-WORKFLOW. Next: he paints the map (stage 1b).

---

## Dec 17, 2026 (Opus): W6-L1 Skyport Docks brief, World 6 gate

Studio b6c337d, read only (scratch copy for the Lab). World gate: Power Plan locked; W6-L1 pool rewritten at made-up word share 0.15 (64 real, 12 runes, all runes tap only; tools/power-plan/step9w6l1/mkpool.py; 0 flags in both checkers); docs/ART-LIST-W6.md started. Brief docs/BRIEF-W6-L1.md: sky docks map (coverage 1.05, open sky no-build, three bridges), Drone Bay with zap damage, Sky Glider, Hover Bot, waves with an Easy list at 0.6, draft health 0.12 / 0.19 / 0.24 / 0.22 (robot 86, about 71, 45, 20 to 30), plan A (two Teslas swapped for Drone Bays) 8 of 8 on Expert with a 95% reader (Anchor 16.5), plan B wins Easy only and half of Normal, rule 3 passes (max 5 under), Golem trap 0 of 8 on Hard and Expert, "One of each" wins Hard and Expert 6 of 8 (watch). Syllable tiles, speech and tap choice rules designed (DESIGN.md). 48 orders, six scout reports (sequence question), Intel and tower text: 0 flags (docs/W6-L1-ORDERS.md, tools/battle-orders/w6l1_orders.py). Next: Mr. Scott answers two questions and paints the map.

---

## Dec 17, 2026 (Sonnet): Test 130, Titan Forge built

Studio 2124dab, read only. S-279 to S-281 pass (code, lint, build, 4 of 4, 28 of 28 at both sizes, Charger Ridge 24 of 24, Lab plans). The Test 129 Eruption miss was a stun holding the slam; w5l5_play.py now waits for it. Wrote and tested S-282 (white gap on the Titan picture). Mr. Scott: Charger Ridge not done yet. Next: he runs S-282, syncs, then plays Titan Forge.

---

## Dec 17, 2026 (Sonnet): Test 129, S-276 to S-278

Studio c0b7be1, read only. Words batch passes (code equals studio-code, lint, build, 9 of 9, only heart added). Added heart to docs/word-ipa.json. Listening page rebuilt (148 under Changed only). Dry run of S-279 and S-280 applies, builds and plays; the second Eruption check is timing-sensitive on a busy machine (Test 129). New: tools/studio-tests/w5l5/order_words.mts. Mr. Scott's Charger Ridge results: "none"; not marked closed. Next: he runs S-279 to S-281 and syncs.

---

## Dec 17, 2026 (Sonnet): W5-L5 Titan Forge stage 2

Prewrote and tested the whole level on a scratch copy of Studio 60ffa0c: studio-code/S-276 (words, `lockGroups`), S-277 (40 orders, the Seal), S-279 (Plasma Cannon, Fire Elemental, Ashfall Titan, Eruption, frostWeak), S-280 (traced map, waves, health, scout reports). Prompts S-276 to S-281 (S-278 is the heart clip, S-281 the looks). Added tools/battle-orders/w5l5_orders.py and tools/studio-tests/w5l5/. Lab and browser results: BRIEF-W5-L5 section 13. Changed three Seal wrong choices.

## December 17, 2026: W5-L5 Titan Forge stage 1b, map traced (Opus)

Studio 60ffa0c, read only. The painting follows the sketch (corners within 0.02); new: three lava pools, a metal pool by the anvil, beacon higher. Traced road (2,706 world px, worst turn 92 degrees), forge and pools as no-build, tower ground 1,297 spots (tools/placement/w5l5/, docs/W5-L5-map-traced.jpg). Sprites match. Slam freeze moved into patch_titan.py. Lab on the traced map: health 0.11 / 0.23 / 0.19 / 0.19 (robot 88, 69, 48, 31); plan A Expert 95% reader 8 of 8 (Anchor 14.6), 0.20 3 of 8; plan B wins Easy, loses Normal and Hard; rule 3 passes at Hard 0.20; Golem trap wins Hard 7 of 8 at 16% Anchor (accepted, watch). Brief section 1b.

---

## December 17, 2026: Test 128, S-273 to S-275 passed (Sonnet)

Studio 60ffa0c, read only. All three match studio-code (plus the S-275 look lines); lint and build pass; trap and looks 8 of 8 and w5l4_play 24 of 24 at both sizes; smart plan 13 of 16 on Expert (Test 128). He also synced the Titan Forge map and three sprites; the map follows the sketch. New test: tools/studio-tests/w5l4/s273_275.py. Next: Opus traces the map (stage 1b).

---

## December 17, 2026: W5-L5 answers (Opus)

Mr. Scott: rift in the middle is fine; the Titan's slam also freezes nearby towers. Scratch Lab: slam freezes towers (not traps) within 3 range for 2 s. Plan A Expert 95% reader: 0.19 7 of 8 (Anchor 11), 0.18 8 of 8 (Anchor 15.5); Hard 0.19 49%, 0.18 53%. Draft health now 0.11 / 0.19 / 0.19 / 0.18. Titan Intel and order 11 mention the freeze (0 flags). Next: S-273 to S-275 batch, then the Titan Forge map (stage 1b).

---

## December 17, 2026: Test 127, Charger Ridge Expert play fixes (Opus)

Mr. Scott: Expert too easy, 130% health felt right, the Shock Trap did not stop the charge, something froze creatures. Code read on Studio 3540788: the trap zaps once every 4 seconds for all, so a charger behind a hound pack runs through; its stun is drawn as Glacier ice (the Lens freezes nothing). S-273 (Expert 0.17) and S-274 (a charging beast is zapped at once, game and Lab) prewritten and tested (lint, build, Lab: best plan wins at 0.17 with half the Anchor). S-275 look only (sparks). Next: he runs the batch and syncs; Sonnet checks it.

---

## December 17, 2026: Test 126 (S-272 passed) and the W5-L5 Titan Forge brief (Opus)

Studio 3540788, read only. S-272 equals studio-code exactly; lint and build pass; the Anchor badge shows whole above the Anchor at both sizes (Test 126). W5-L5 brief written (docs/BRIEF-W5-L5.md), the World 5 boss: spiral map with the rift in the forge (coverage 1.06), Plasma Cannon as a blast (as fire the robot never built it), Fire Elemental, the Ashfall Titan with Eruption, every World 5 creature in the waves, draft health 0.11 / 0.19 / 0.19 / 0.19, plan A 8 of 8 on Expert with a 95% reader, rule 3 passes (Plasma 5 under), Golem trap 0 of 8 on Hard and Expert. Reading: locks by sound, pool from W5-L1 to L4 written into docs/word-plan.json (0 flags), 40 orders, scout reports, Intel and the Seal (0 flags, one new clip). Art list Level 5 with the style lock inside the map request. Tools in tools/power-plan/step9w5l5/. Next: Mr. Scott answers two questions and banks the map; Opus traces it (stage 1b).

---

## December 17, 2026: Test 125, W5-L4 World batch passes; S-272 written (Sonnet)

Studio ad7dbb9, read only. S-268, S-270, S-271 pass (details in docs/STUDIO-TESTS.md, Test 125). One rank 2 problem: the Rift Locks bar covers the Anchor count on Charger Ridge. S-272 prewritten and tested. Mr. Scott will do the Charger Ridge listening check later. Next: he runs S-272, then listens and plays W5-L4; Opus checks S-272 and writes the W5-L5 brief.

---

## December 17, 2026: Test 124, S-266 and S-267 passed, S-269 folded into S-268 (Sonnet)

Studio 8f155db, read only. Words batch passes. Listening page rebuilt (147 under Changed only: 145 Charger Ridge sounds plus grirn and war; new order and scout words section). Learning card page rebuilt (47 rule lines; its test ALL PASS). Found S-268 already contains S-269, so the World batch is now S-268, S-270, S-271 (dry run passes). W5-L4 clip spellings added to docs/word-ipa.json. Next: Mr. Scott listens, then runs the World batch.

---

## December 17, 2026: Ember Hound made, S-268 updated (Sonnet)

Mr. Scott made the Ember Hound picture; it is not on GitHub yet (Studio still 0ae08ce). S-268 now tells AI Studio to use that picture in place of the tinted Rime Hound. Claude checks the picture after the next sync.

---

## December 17, 2026: repo check, S-266 handed to Mr. Scott (Sonnet)

Studio on GitHub is still 0ae08ce (art only), so nothing new to test. Charger Ridge Words batch (S-266, S-267) is next. STATUS "Do next" updated.

---

## December 17, 2026 (latest): W5-L4 Charger Ridge stage 2 (Sonnet)

Prewrote and tested all Charger Ridge code on a scratch copy of Studio 0ae08ce: S-266 (words, rule cards, speech rules), S-268 (Rock Charger, Ember Hound, the charge in the game and the Lab), S-269 (Shock Trap family), S-270 (traced map, waves, health) and S-271 (48 orders, six scout reports); S-267 is the clips prompt (143 words, snd:air, snd:ear, four rule lines; `tools/studio-tests/w5l4_clips.py` wrote `docs/drafts/w5l4-word-ipa.json`). Each edit set was checked against the pristine file for its step. Lab on the traced map: plan A 8 of 8 on all four difficulties (Expert Anchor 18), plan B wins Easy only, rule 3 passes, random Easy 32 of 40. Browser 24 of 24 at both sizes. One design fix on the way: the Shock Trap starts ready so the first creature in is zapped at once. Not tested: audio, the real mic, the speech worker. Prompts S-266 to S-271 are ready in docs/STUDIO-PROMPTS.md. Next: Mr. Scott runs the Words batch (stage 3).

---

## December 17, 2026 (latest): W5-L4 Charger Ridge stage 1b (Opus)

Studio pulled at 0ae08ce (map, Shock Trap and Rock Charger sprites; no code change), only read. The painting keeps two ridges, a gorge and roads that meet only at the flare, but each road is an S with two bends instead of one long charge run (the style lock was probably not pasted). Traced (tools/placement/w5l4/): 7 corners a road, mirrored, 1,360 px, worst turn 95 degrees; gorge as no-build; 1,299 tower spots (docs/W5-L4-map-traced.jpg). Lab on the traced map: careless plan with the charge lets 3.1 chargers through on Hard (1.8 without), so the lesson holds and no redo is needed. Robot at the sketch health ran high (Hard 52, Expert 42); new health Easy 0.06, Normal 0.09, Hard 0.12, Expert 0.13 (robot 84, 65, 46, 34). Plan A = the robot's best Expert plan at 0.13: 8 of 8 with a 95% reader (Anchor 18.1; fresh seeds 19.3; 0.14 still 8 of 8). Careless plan B wins Easy (Anchor 16), loses Normal and Hard. Rule 3 on Hard 0.12: none more than 5 under. Test Plans: random Easy 34 of 40. Sprites match. Brief section 1b, art list, CHECKLIST, STATUS updated; style lock now written into future map requests.

---

## December 17, 2026 (late night): W5-L4 Charger Ridge brief finished (Opus)

Studio pulled at c44eb54, only read. Scratch copy at /home/claude/tests/scratch. **Charge rule** added to the scratch Lab (tools/power-plan/step9w5l4/patch_charge.py): a shot starts a 2 s sprint at double speed, then a 3 s rest; damage over time does not start one; a stun or a Golem hold ends it. Shock Trap stun added (every 4 s, 0.8 s, all ground creatures in the field). chargecheck.mts: an Archer on the run makes the charger arrive 2 s sooner; a trap stun ends the sprint. **Waves** from the Power Plan, reordered for the scout question, Wave 2 hound pack of 4. **Finding:** on two roads that never meet, plans that build on one ridge lose even on Easy at any health; with the W4-L5 robot setting (separateRoads) and much lighter Easy waves, Test Plans' random plans win Easy 34 of 40. **Draft health** Easy 0.06, Normal 0.07, Hard 0.10, Expert 0.11 (robot 78, 63, 40, about 26). Smart plan A (robot plan plus an east Harpoon) 8 of 8 on all four, Expert Anchor 19 with a 95% reader; careless plan B wins Easy, loses Normal and Hard. Rule 3 on Hard: no tower more than 4 under. The brief's Shock Trap table was corrected to the locked Lab numbers (2.6 times the sheet's). 48 orders, six scout reports, intel and tower card text, 0 flags (docs/W5-L4-ORDERS.md, tools/battle-orders/w5l4_orders.py); 17 new clip words. Art list Level 4 (map, Shock Trap, Rock Charger, Ember Hound). One question for Mr. Scott (brief section 14); his answer: no tip (recorded in the brief, AI-STUDIO.md decisions and CHECKLIST). Not done: anything on the real map (waits for stage 1b).

---

## December 17, 2026 (night): mic test review and robot voice pilot

Mr. Scott's mic test (48 rows, Studio 409fc2f): 11 wrong accepts (7 real: job for jab, nest for next, florth and flarth for flerth, shorl for sherl) and 37 refusals of right words (th, ng, tch, clipped first sounds, Azure misreading baf, theng and chot, Chrome checking runes). Cause of the accepts: the "clearly another vowel" check in scoreAzureWord is off for runes and after j, ch, sh and y. Robot voice pilot: 256 clips, worked, saved in tools/robot-voice-test/. The speech worker's site is now allowed in the cloud environment. Decisions: the full test waits for the finished game (Mr. Scott); rune share drops to 0.15 in Worlds 6 and 7 (Claude, DESIGN.md). Open: why nest passed for his voice and not the robot voices; the 12 azure-401 answers. Studio repo only read.

---

## December 17, 2026 (evening): Test 123, S-264 and S-265 (Opus)

Studio c44eb54: the three files equal the edits; lint, build, s264 8 of 8, s265 7 of 7, Sheet script 25 of 25, browser s261.py 74 of 74 at both sizes. Rift Scan work finished. Studio repo only read.

---

## December 17, 2026 (later): Test 122, two scans only, S-264 and S-265 (Opus)

Mr. Scott ran and synced S-261 to S-263 (Studio e9dde1c). Test 122 passed: files equal studio-code exactly, five clips appended, lint and build, 79 of 79 unit, 74 of 74 browser at both sizes. He then decided: only two scans (the World 1 baseline in parts and one end scan, the same test, compared), fluency in between from the Rift Seals. S-264 (studio-code/S-264: no boss level brings a scan; the teacher gives the end scan until the final boss exists; 8 of 8) and S-265 (studio-code/S-265: the Seal record keeps the cold first read, plus reads, best re-read, missed words, first read of that passage; 7 of 7; Sheet script 25 of 25) prewritten on e9dde1c; each alone lints and builds. RIFT-SCAN.md, TEACHER-REPORT.md, DESIGN.md section 21 and AI-STUDIO.md updated. An interrupted command changed only a scratch copy; studio-code/S-261 is as run.

---

## December 17, 2026: Rift Scan in three parts prewritten (S-261 to S-263); W5-L4 brief started (Opus)

Studio pulled at 409fc2f (no new sync since Test 121), only read. **Rift Scan:** studio-code/S-261 (riftScan.ts whole, teacherReport.ts 4 edits) and S-262 (RiftScanScreen.tsx 12 edits, App.tsx 4, SettingsModal.tsx 5), tested on a scratch copy. No scan before a W1-L1 win; parts after W1-L1, L2, L3 (four groups and one story each); stop rules carry across parts; a closed part starts over; one record after the last part with a `pieces` list; 10 cogs a part; one part per battle; Next level goes to the title screen when a part is due; no re-scan after W1-L5 (Claude's call; the first re-scan is after W2-L5); re-scans stay whole for now (question for Mr. Scott). Results: S-261 alone lints and builds; s261.test.mts 79 of 79; S-219 and S-222 checks adjusted for the planned changes 69 of 69 and 20 of 20; Sheet script 25 of 25 with a three-part record; browser tools/studio-tests/s261.py 74 of 74 at 1366 x 768 and 1093 x 614. Not tested: Next level going to the title (needs a real win), a real mic, the five new clips (S-263). Prompts S-261, S-262, S-263 in docs/STUDIO-PROMPTS.md; sync after S-263. **W5-L4:** brief started (docs/BRIEF-W5-L4.md): word pool 0 flags (tools/power-plan/step9w5l4/wordcheck_w5l4.py), reading decisions (DESIGN.md section 25; rear leaves the pool), Shock Trap, Rock Charger with a new charge rule, Ember Hound, the two-ridge map idea, three questions. Mr. Scott then approved the map idea, the tower and the creatures. Map sketched and scored (tools/power-plan/step9w5l4: setup.mts, mkmaps.py, mkmaps2.py, mapcand.mts; docs/W5-L4-map-sketch.png): 56 tries, best 0.64; separate roads cap the score near half the usual, by design. Waves, health, smart plans, orders, scout reports and art list are next (brief section 8).

---

## December 17, 2026: W5-L2 and W5-L3 closed, mic test page rebuilt, Rift Scan placement proposal

Mr. Scott said to close both levels and update the voice recognition page; he will work through it over the Christmas break. Golden sets saved on a scratch copy of Studio 409fc2f (bot.ts returning allEvaluated): tools/studio-tests/golden_409fc2f_w5l2.json and golden_409fc2f_w5l3.json. mic-test.html rebuilt from 409fc2f (the page was a Dec 13 build); it lists W5-L1, W5-L2 and W5-L3 and loads with no page errors at 1366 x 768 and 1093 x 614. A real mic was not tried here. He worries the Rift Scan up front may turn students off; Claude's proposal (three pieces after World 1 Levels 1 to 3) is in docs/RIFT-SCAN.md and waits for his pick. Later the same session he picked it: three short pieces between the levels. Recorded in docs/RIFT-SCAN.md, docs/TEACHER-REPORT.md decision 9 and the AI-STUDIO.md decisions list. Nothing built for it; the prompts are the next Opus session. Studio repo only read.

---

## December 17, 2026: Test 121, the three fixes checked

Mr. Scott asked for a catch-up after work on Dec 16. Studio read at 409fc2f, read only. S-259, S-252 and S-260 are all in the one sync. Lint and build pass; only grirn and war moved in the manifest; new script tools/studio-tests/s252_260_check.py 18 of 18 (bar at five widths, Spanish off and on; Got it button at both sizes). No problems found. Listening page: checked list reset in place from the 0bbd5ef manifest so only grirn and war show under Changed only (the page's sections were not rebuilt). W5-L2 and W5-L3 are not closed: they wait on his ear for the two clips, 10 mic words each, and his go. Not checked: sound of the two clips; the speech worker is unreachable from here.

---

## December 16, 2026: weapon bar overlap, S-260 (Sonnet)

Studio read at 0bbd5ef; Studio repo only read. Mr. Scott ran S-259 and S-252 but the Studio on GitHub does not have them yet (not synced). His screenshot shows the 6th weapon cut off beside Loadout. Reproduced (Test 120), wrote S-260. He syncs once after S-260.

---

## December 16, 2026: Listening list for Lava Steps and Obsidian Hall, S-259 (Sonnet)

Studio read at 0bbd5ef; Studio repo only read. Mr. Scott marked two clips wrong: grirn (W5-L2 rune) and war (W5-L3 word). Every other new clip passes. Both sound spellings are right, so S-259 re-records the takes. His play of both levels is satisfactory so far; he will test more tonight, so neither level is closed. Mic words not reported.

---

## December 16, 2026: S-258 Twin Laser fix (Sonnet)

At Mr. Scott's request. Prewritten and tested on a scratch copy of Studio 2ab9d36: the second beam now does 86% damage to the next creature in range, in the game and the Lab (studio-code/S-258; Claude's call on the 86%). World 5 smart plans unchanged.

## December 16, 2026: W5-L3 stage 6 test (Sonnet)

Studio 2ab9d36, read only. Test 118: Obsidian Hall passes; no rank 1 or 2. Listening page rebuilt (Lava Steps and Obsidian Hall clips under Changed only, 362) and learning card page rebuilt (43 rule lines). Fixes batch waits for Mr. Scott's listening list and play.

## December 16, 2026: W5-L3 stage 2, code and prompts (Sonnet)

Studio read at d79e5bf; Studio repo only read.
- Prewritten and tested: studio-code/S-253 (words, speech), S-255 (Prism Tower, Obsidian Knight, Smoke Shade), S-256 (map, waves, health), S-257 (48 orders, six scout reports). Prompts S-253 to S-257 in docs/STUDIO-PROMPTS.md (S-254 is the clips: 165 words, 3 rule lines, no new sounds).
- Claude's calls (DESIGN.md 24): w rule tiles reuse recorded sounds; a Harpoon is not an arrow; a blast is a Level 3 splash tower, not damage over time.
- Checks: Test 117. Lab tool added: tools/power-plan/step9w5l3/built.mts; browser test tools/studio-tests/w5l3/w5l3_play.py.
- Found: Twin Laser draws a second beam that does nothing (rank 3, on the checklist).

## December 16, 2026: W5-L3 Obsidian Hall map traced (stage 1b, Opus)

Studio read at d79e5bf (map and three sprites banked); Studio repo only read.
- The painting follows the sketch. Traced (tools/placement/w5l3/, README there): two roads from 13 hand-measured corners each (nave shared), 24 points each, no loop; eight pillars as no-build shapes; tower ground in areas.json w5-l3 (1,240 spots). Picture docs/W5-L3-map-traced.jpg. Rifts (0.041, 0.286) and (0.964, 0.221); Anchor (0.505, 0.79) at the throne; Warden (0.42, 0.84).
- Sprites checked against the art list: Prism Tower, Obsidian Knight, Smoke Shade (ART-LIST-W5 Level 3 all checked).
- Balance on the traced map (tools/power-plan/step9w5l3/results/traced/): plan A re-placed with smartopt (A_traced.json); Expert 0.25 to 0.27 (8 of 8, Anchor 16.5; fresh seeds 19.5; 0.28 is 7 of 8). Easy 0.12, Normal 0.22, Hard 0.25 unchanged (robot 87, 64, 39; Expert robot 24 at 0.27). Careless plan B loses Normal (camo, decided). Rule 3 on Hard 0.25: control 39, worst Tesla and Harpoon 32. Test Plans as on the sketch; Easy random 36 of 40.
- waves_traced.json holds the draft waves with Expert 0.27 for stage 2.

---

## December 16, 2026: W5-L3 Obsidian Hall brief (Opus)

Studio read at 0ea83e6; Studio repo only read.
- Brief docs/BRIEF-W5-L3.md, tools in tools/power-plan/step9w5l3/ (README there). 62 map sketches scored; chosen two rifts whose roads loop through side galleries and join into one nave with eight obsidian pillars (coverage 0.96, 57% shared road).
- Two new Lab rules on the scratch copy (stage 2 puts them in the game): arrows do nothing to the Obsidian Knight; the shield lets light (laser) through, so the Prism is the knight answer (without it the Tesla did 100% and the Prism 35%). Smoke Phantom visible on Easy (the Pirate Wraith rule).
- Waves from the Power Plan, reordered so each wave leads with a different creature; Wave 1 and 2 imps cut to 6 (Easy random plans lost to early imp flocks); Easy imps to a third (random plans 74% to 86%).
- Draft health Easy 0.12 (robot 90, random 83), Normal 0.22 (68), Hard 0.25 (41), Expert 0.25 (smart plan A 8 of 8, Anchor 14.8 and 15.9 on two roll sets; robot about 33). Rule 3 on Hard: every tower passes (Prism 3 under; Lens 0 under: fog, acid and blast splash hurt phantoms without aiming). Careless plan loses Normal (wins 5 to 6 of 8 at 0.14). Test Plans: plans with no Lens lose Normal even at 0.16; with phantoms visible they win at 0.22 (question 3: camo on Normal or not).
- Reading (DESIGN.md 24): ore, oar and the w rule (three sounds, no w-rule runes, war and jar near choices); 48 orders, six scout reports, keys and choices, 0 flags. Art list Level 3 (map, Prism Tower, Obsidian Knight, Smoke Phantom).
- Not done: smartopt re-placement (stage 1b, on the traced map).

Later: Mr. Scott answered (Dec 16): two roads into one is fine; rename to Smoke Shade (code id stays smokephantom); camo on Normal is fine. Recorded in the brief, AI-STUDIO.md decisions, the art list (sprite now sprite_smoke_shade), DESIGN.md 24.

---

## December 16, 2026: W5-L2 stage 6 test (Sonnet)

Studio 0ea83e6, read only. Test 116: Lava Steps passes; one rank 3 (scout card Got it button below the edge at 1093 x 614; S-252). 98 of 98 cutscene clips good. W5-L1 and W5-L2 word spellings merged into docs/word-ipa.json (quiets the "extra key" audio warnings). Listening page rebuilt (197 new clips under Changed only; Lava Steps order and scout section added) and learning card page rebuilt.

Later: Mr. Scott's Lava Steps play test is fine. He will do the listening and mic tests at home and asked to start the next level (W5-L3 brief, Opus).

---

## December 15, 2026: W5-L2 stage 2, code and prompts (Sonnet)

Studio read at ddc9d71; Studio repo only read.
- Prewrote and tested S-246 (words, speech, rule cards), S-247 (48 orders, 6 scout reports, clip list), S-248 (Rocket Launcher, Lava Drake, Spark Mite), S-249 (map), S-250 (scout card logic and wiring; AI Studio writes the card), S-251 (waves and health). Prompts at the top of docs/STUDIO-PROMPTS.md.
- Tests: s246 8 of 8, s247 4 of 4, s250 5 of 5, s248_251_play.py 31 of 31 at 1366 x 768 and 1093 x 614, golden W5-L1 and W4-L4 identical to the unchanged Studio.
- Built level, smart plan: Easy, Normal, Hard, Expert (95% reader) all 8 of 8, Anchor 20, 20, 18.5, 15.3. Careless plan: Easy 8 of 8, Normal 7 of 8, Hard 0 of 8. Bunker Buster's armor crack (new in the Lab) made almost no difference.
- Decisions in DESIGN.md 23 (perm for herb, two sound clips, report stays up during the question).
- Not tested: AI Studio's card, the new clips, real voices on er, ir, ur.

---

## December 15, 2026: W5-L2 stage 1b, map traced and numbers rerun (Opus)

Studio read at 8364dbc; Studio repo only read.
- Mr. Scott synced the Lava Steps map (8364dbc). It follows the sketch; the rift sits lower with a ramp for step 1, and the drops are diagonal stairs. The same sync re-saved the World 4 maps and cutscene pictures at 135 to 200 KB (Test 115 rank 3 closed).
- Traced (tools/placement/w5l2/, README there): road from 18 hand-measured corners (the stone finder misses stairs and the bridge), 34 points, no loop; lava fall, pool, bridge box; tower ground in areas.json w5-l2 (965 spots). Picture docs/W5-L2-map-traced.jpg.
- Reran on the traced map (tools/power-plan/step9w5l2/results/traced/): plan A re-placed (smart/A_traced.json), plan B moved to legal spots. New draft health Easy 0.16, Normal 0.22, Hard 0.34, Expert 0.34 (waves_traced.json; brief section 1b). Rule 3 passes on Hard 0.34 (Tesla 6 under, Harpoon 8). Test Plans: Golem trap 0 of 8 on Hard; Easy random plans 90% at 0.16 (82% at 0.18, the brief's watch).
- Watch for stage 2: Normal random plans 21 of 40 in the Test Plans; the robot reads Normal 93% (above its band, as on the sketch).

---

## December 15, 2026: W5-L1 closed (Test 115), W5-L2 Lava Steps brief (Opus)

Studio read at a10568b; Studio repo only read.
- Mr. Scott: Cinder Gate play check done, nothing wrong. Stage 9: golden set saved (golden_a10568b_w5l1.json). Two new Studio syncs checked: S-231 partial (7 clips) and Mr. Scott's own World 4 map and cutscene restyle (roads unchanged, 0 of 16 golden plans moved; pictures 680 to 910 KB, rank 3).
- W5-L2 brief (docs/BRIEF-W5-L2.md, tools/power-plan/step9w5l2/): 176 map sketches scored; chosen a one-rift stair road (four steps down east, turn at the east cliff, four steps back west), lava fall under one bridge, pool inside the bend at (0.68, 0.53), coverage 0.89. Waves from the Power Plan with Pirate Wraiths cut (Runners and Brutes in), each wave led by a different creature (for the scout question), swarm at 85% after rule 3 on the Tesla failed at full size. Smart plan A from the robot's Expert plan, re-placed and swapped to the lesson (Rocket on the ledge, Cryo for slugs). Draft health 0.18, 0.22, 0.32, 0.30; rule 3 passes; Test Plans: Golem trap Hard 2 of 8, Build only Hard 0 of 8; Easy random plans 82% (watch at 1b).
- Reading (DESIGN.md 23): er, ir, ur as one sound with three spellings; tap choices never another spelling of the sound or a homophone; Spanish tap check for a clear vowel before a tapped r; runes virth and shirp swapped (both were swap choices). Scout reports designed (card like the order card, text per level checked in code against the waves, singular names until World 7) and six written. 48 orders, keys and choices: 0 flags.
- Art list Level 2 (map, Rocket Launcher, Lava Drake, Cinder Swarm). Three questions for Mr. Scott.
- Limits: all numbers are on the sketch; the traced map reruns them (stage 1b). The cutscene scripts for W5-L1 and W5-L2 are still not written.

---

## December 15, 2026: Test 114, Fixes and balance and upgrade looks (Sonnet)

Studio read at d5863cc; Studio repo only read.
- Mr. Scott ran S-240, S-241, S-239, S-244 and S-245 and synced. The Studio log shows S-242 and S-243 ran too (commit 9029354).
- S-240: exactly 15 manifest entries moved (chout, coant, coash, doan, moath, mutch, noaf, paf, snd:tr, snd:u_e_oo, soath, sproat, tast, tenk, vlew); no clip removed; Spanish audio identical.
- S-239: only three color additions (map fallback, Level Report, title tab), World 1 to 4 unchanged.
- Lint and build pass. s235_238 9 of 9 on the new Studio (no balance number moved). A diff of the engine with whitespace ignored shows no change to damage, slow, rate or cost code in S-241 to S-245; the changes are look and draw code.
- Not done: no browser screenshots of the new tower looks (level 1, level 3, specialties); Mr. Scott's own look check covers it.
- Listening page rebuilt: Changed only shows the 15 re-recorded clips (all sections kept).

- Later: Mr. Scott listened to the 15 clips (no wrong words) and checked the upgrade looks (great). Stage 7 closed.
---

## December 15, 2026: Test 113, W5-L1 stage 6 (Opus)

Studio read at 6a510fe; Studio repo only read.
- Mr. Scott ran S-235 to S-238 and synced, and pasted his listening list (15 clips).
- Code: the edits files on a clean 1f0bd4c equal 11 of 12 synced files; the engine differs only in the three marked looks. Lint, build, s235_238 9 of 9, browser 14 of 14 and 22 of 22 at both sizes.
- Balance on the built level: smart plans exactly as stage 2; robot Easy 97, Hard 41 (stage 2 47, not explained; floor only); rule 3 Tesla 14 under (passes); Test Plans identical; new alarm "required tower: Cryo Cannon on Hard (new tower)", kept. "Too strong alone" on Hard kept (Claude); his stage 8 play adds a Tesla-only Hard try.
- Placement section for Cinder Gate added to placement-check.html (tools/placement/s237_pictures.py; needs STUDIO=<studio clone>).
- Listening: 15 wrong. "tast" was Claude's error (sound spelling of "taste" in the W4-L5 list); fixed in docs/word-ipa.json and the two W4-L5 sources. Scan: no other choice shares its target's sound. S-240 written (re-record 15). S-235 to S-238 marked tested.
- Mr. Scott: the fully upgraded Cryo Cannon fires just like level 1. Cause: Ice Lance only changes the shell color, which AI Studio's S-235 drawing hides. S-241 (look only): bigger shell at levels 2 and 3, Ice Lance spear with ice spikes and a smaller ring, steady base glow.
- Mr. Scott asked (while AI Studio ran) for every weapon's full upgrade and both specialties to look different. Audit of the engine code (Test 113b): both specialties share one pink ring and 4 dots; shot looks never check the level; 8 towers have no specialty look; only Rail is clear. S-242 to S-245 written (look only, four weapon families; specialty B ring lime).
- Next: Fixes and balance sitting (S-240, S-241, then S-239, sync); then the upgrade looks sitting (S-242 to S-245), then his stage 8 play. S-231 still due Dec 16.

---

## December 15, 2026: Test 112, W5-L1 Words batch checked, stage 4 pages rebuilt

Opus. Studio read at 1f0bd4c; Studio repo only read.
- Mr. Scott synced S-233 and S-234. Files equal studio-code; s233 7 of 7, s234 8 of 8 with all clips.
- Listening page rebuilt (242 changed; extra sections: Rift Scan, Leviathan Deep orders, Cinder Gate orders). Learning card page rebuilt; test_page.py world heading count made automatic.
- Next: Mr. Scott listens (stage 4b), then runs the World batch S-235 to S-238 (sync after S-238). S-231 still due Dec 16.

---

## December 15, 2026: W5-L1 stage 2, rule 3 fixed, health reset, three batches written

- Mr. Scott asked for stage 2: fix rule 3 on the Tesla in the waves, reset health with the smart plans on the traced map, write the three batches.
- Rule 3: seven wave variants tried on Hard (tools/power-plan/step9w5l1/results/s2/). Chosen: Ash Imps 4, 5, 6, 7, 8, 10 and Gull Swarms 6, 4, 6, 6, 8, 8; Easy half of that. Without the Tesla the robot's winning plans now fall 13 points at the final Hard health (was 22). Every other tower is inside 15 too.
- Found: the Lab never applied the Cryo Cannon's slow. Claude's call: the slow lasts 1 second; built into the game and the Lab. The card counts kills.
- Health (smart plans; robot as floor): Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29. Brief section 1c, docs/BALANCE-RESULTS.md.
- Prewritten and tested on scratch copies of Studio d8e5568 (never the Studio repo): studio-code/S-233 (words, World 5 opens, ar and or speech check), S-234 (48 orders), S-235 (Cryo Cannon), S-236 (Magma Slug, Ash Imp, fireproof and frost rules), S-237 (map, lava, bridge rule, tower ground), S-238 (waves and health). The whole chain applied to a fresh copy equals the tested copy; lint and build pass; s233 7 of 7, s234 7 of 7, s235_238 9 of 9; browser s235_237_game.py 14 of 14 and s237_238_play.py 22 of 22 at both sizes; golden plans W4-L4 and W4-L5 0 moved. A helper session wrote the Words batch; its work was reviewed here.
- Reading decisions (DESIGN.md section 22): two rule cards (ar, or); the checked vowel of an ar or or word is its pattern; chart's choices changed for classroom safety; order 35 says cash (it said gold).
- Prompts: S-233 to S-239 in docs/STUDIO-PROMPTS.md. S-239 (World 5 colors) starts the Fixes and balance batch; stage 6 adds to it.
- Watches for stage 6: Tesla gap (13), "too strong alone" (Tesla, Harpoon, Laser on Hard), Build only wins Normal and Hard 6 of 8, a Lab set plan wins Expert 8 of 8.
- Limits: no person has heard a clip or seen the looks; real voices on ar and or are untested (no saved tries hold those sounds); the speech worker is unreachable from here. W5-L1 cutscene scripts are not written (caption-only stand-ins ship in S-233).

---

## December 15, 2026: W5-L1 stage 1b, map traced and numbers rerun (Opus)

- Mr. Scott synced the Cinder Gate map and the three sprites (Studio d8e5568, art bank, not wired in). All four match their art list entries.
- Traced (tools/placement/w5l1/, README there): roads fitted to the painted centre (21 points each, no loops), rifts, Anchor in the gate, Warden in front of it, lava pools, bridge boxes, tower ground (areas.json w5-l1). Picture: docs/W5-L1-map-traced.jpg.
- Reran on the traced map (tools/power-plan/step9w5l1/results/traced/): smart plan A re-placed (smartopt.mts, smart/A_traced.json); new draft health Easy 0.08, Normal 0.17, Hard 0.24, Expert 0.28 (brief section 1b). Golem trap 0 of 8; "too strong alone" unchanged.
- Open for stage 2: rule 3 fails on the Tesla (18% without it, 40% with it). Claude's call: fix in the waves (Ash Imp flocks), not by weakening the Tesla.
- Slips in the brief's Lab setup, fixed: W4-L5's Anchor (0.50, 0.50) sat in the eye; setup.mts ignored wavesEasy (now read). The brief's control reruns match (plan A Expert 8 of 8, Anchor 12). Studio repo not touched.

---

## December 15, 2026: W5-L1 Cinder Gate brief, stage 1 (Opus)

- Mr. Scott asked for the W5-L1 brief. World gate met: Power Plan locked, word plan 0 flags (2,442 words), World 5 art list written (docs/ART-LIST-W5.md).
- Brief: docs/BRIEF-W5-L1.md. Map sketch docs/W5-L1-map-sketch.png (288 sketches; braid with two lava bridges, 0.88). Orders docs/W5-L1-ORDERS.md (48, 0 flags) and tools/battle-orders/w5l1_orders.py. Lab tools and results tools/power-plan/step9w5l1/.
- Decided (Claude): fireproof is zero fire damage (question 1 confirms); frost stops slug healing 2 s; wraiths cut; Brutes in; Jellies to Gull Swarms; half flocks on Easy; draft health 0.08, 0.21, 0.24, 0.26; reading decisions in DESIGN.md section 22.
- Mistake caught: running tools/word_plan/build.py rewrote the word plan from an older source; restored with git right away. Use wordcheck_w5l1.py instead.
- Three questions for Mr. Scott (fireproof, the Ash Imp name, a cooled slug look); he answered yes to all three the same day (recorded in the brief and AI-STUDIO.md decisions). Studio repo not touched.

---

## December 15, 2026: what to fix next, Mr. Scott's checks recorded (Opus)

- Mr. Scott asked what is next while S-231 waits for Dec 16. No rank 1 or 2 problem is open; next is the W5-L1 brief (Opus).
- Mr. Scott confirmed by hand: Play again no longer shows FINAL WAVE (S-232); Mirror Shoals Easy plays easy, as it should.
- Decided (Mr. Scott): clip listening is batched; he collects several levels of clips and listens in one sitting. S-231 runs Dec 16.
- Updated STATUS, CHECKLIST. No prompt written. Studio repo not touched.

---

## December 15, 2026: Test 111, S-232 and the music mute tested (Sonnet)

- Mr. Scott said S-231 was never run (AI Studio voice unavailable until tomorrow; my Test 110 note that it was "synced" came from his message, the repo showed otherwise), S-232 is pushed, and he added a music mute button and fixed the music buzz.
- Studio 5a8080d: S-232 edits equal studio-code/S-232; audio.ts rewritten (procedural music, 125 Hz high-pass, war horn), two MP3s removed, mute buttons on the title and battle screens. Lint and build pass.
- Tests: s232 15 of 15 at both sizes; mute button works and saves at both sizes; no legal tower spot under the battle button on all 21 levels (1093 x 614); measured output of calm, build-phase and wave music (no steady tone under 125 Hz, no clipping). `w3l2_open.py` gained an `init_script` option.
- S-231 set back to "ready" for Dec 16. No new prompt this session; no rank 1 or 2 open.
- Studio repo only read.

---

## December 15, 2026: Test 110, restart Final Wave bug reproduced, S-232 written (Sonnet)

- Mr. Scott said S-231 is synced and asked for a clip check, the restart bug reproduced, and S-232 written.
- Studio main is still 6f7d4a3 (Dec 14, W4 boss victory video). None of the 15 S-231 clips are in it (`cutscene_clip_check.py`: 83 good, 2 problems, 13 missing). Told Mr. Scott; he re-syncs. W4 video checked: 16.0 s, 0 flashes.
- Reproduced the bug in headless Chrome (both sizes, loss and win, W3-L2 and W1-L2): after Play again a FINAL WAVE banner shows about 3 s, and wave 1 gets no banner. The HUD, engine and locks are right. Cause: the wave banner effect in App.tsx runs with the old snapshot in the same pass as the setup effect's reset.
- Fix written and tested on a scratch copy: studio-code/S-232 (App.tsx, four edits). New `tools/studio-tests/s232_restart_banner.py` (9 of 15 before, 15 of 15 after at both sizes); `s227_228_cutscenes.py` 22 of 22. `w3l2_open.py` now closes the student code card.
- Prompt S-232 in docs/STUDIO-PROMPTS.md; S-231 marked "sent". Studio repo only read.

---

## December 15, 2026: Test 109, cutscene batch and graphics checked, S-231 written (Opus)

- Mr. Scott asked for a check of the repo updates, the World 1 and 2 words, the cutscenes and the graphics work.
- Studio 022bd2e (eight commits since 7dd3418). Lint and build pass. World 1 and 2 word data unchanged. S-227 and S-228 in; S-229 complete (W1 and W2 all voiced); S-230 38 of 51. Three boss victory videos wired (W1-L5, W2-L5, W3-L6), 0 flashes. 30 new cutscene pictures. Net Boat look is drawing only.
- AI Studio reworded one voice line (letter names for the W4-L1 vowel teams); adopted in scripts_source.py and rebuilt, so studio-code/S-228 equals the Studio again.
- s227_228_cutscenes.py updated for the boss videos and the voice-paced captions: 22 of 22 at both sizes.
- S-231 written: 13 missing clips plus 2 re-records. S-227 to S-229 marked tested, S-230 built in part.
- Restart "Final Wave" bug not started; first job next session (fix prompt will be S-232).
- Studio repo only read.

---

## December 13, 2026: cutscene scripts, restart bug, clips (Sonnet)

- Mr. Scott asked to examine the cutscene scripts, write the missing ones, check all of them against the game after the changes, find the repeat, leave out boss victories (a short animated scene later), and get the audio clips in. CLAUDE.md's "cutscenes are paused" rule changed to say scripts and voice are active work.
- Found: nine levels (W3-L2 to W4-L5) had one caption and an empty voice line each, so the player always showed "Voice unavailable"; clips existed for only 27 beats (W1-L1, part of W1-L2, W1-L5 defeat and victory, most of W2-L1, W2-L4 and W2-L5). Accuracy errors in the old text: Frost Totems cannot hit fliers (W1-L3 open and defeat, W2-L3 defeat); Bramble Stalkers resist frost (W1-L2 defeat); defeat lines saying locks are saved (W1-L1, W2-L4, W2-L5) are false since every attempt clears them; map places that no longer exist; the Tesla Spire reward missing from W1-L4's victory.
- The repeat: `CutscenePlayer` restarts its voice effect when `onComplete` changes, and `App.tsx` passes a new function every render. Reproduced on 7dd3418 (voice picker opened at 3 s: clip plays twice). Fix tested: one play, still scene 1.
- Wrote 98 beats for 21 levels in `tools/cutscenes/scripts_source.py` (English voice, captions, Spanish); `build.py` writes `docs/CUTSCENE-SCRIPTS.md` and `studio-code/S-228/` (`cutsceneScripts.ts`, `clips.json`). Boss victories empty (W1-L5, W2-L5, W3-L6, W4-L5); old W1-L5 and W2-L5 victory words kept at the bottom of the doc.
- Tests on a scratch copy of 7dd3418 + S-227 + S-228: lint and build pass; `s228.test.mts` 1,515 of 1,515; new `tools/studio-tests/s227_228_cutscenes.py` 20 of 20 at both sizes; new `cutscene_clip_check.py` (length, mono, bitrate, clipping, silence) run on the 18 existing clips: one note, l02-vic-v1-1 peaks at 0.0 dB.
- Prompts S-227 to S-230 written (80 clips to record: 29 for W1 and W2, 51 for W3 and W4, about 9 MB in two syncs). Spanish lines are Claude's; they go in the Spanish review sheet.
- Also tested S-226 (Test 108, earlier this session).
- Studio repo only read.

---

## December 13, 2026: Test 108, S-226 tested (Sonnet)

- Studio 7dd3418 (S-226). Lint and build pass. The new CSS only adds four .scan-story-scroll rules, so no other scrollbar changed.
- New tools/studio-tests/s226_scrollbar.py: 53 of 53 at 1093 x 614 (bar 10 px, thumb rgb(165, 243, 252) on track rgb(71, 85, 105), 13.4 to 1 against the card, cue 14 px bold, none at the bottom) and 47 of 47 at 1366 x 768 (no overflow, no bar, no cue). s224_225 82 and 103, s223_layout 160 of 160 at both sizes.
- No rank 1 or 2 open. No new prompt needed; the first 3 to 5 students can start. Not checked here: audio, real mic, the real Apps Script.

---

## December 13, 2026: Test 107, S-224 and S-225 tested, S-226 written (Sonnet)

- Studio 95d4557 (ab8d04f S-224, 95d4557 S-225). Lint and build pass. teacherReport.ts equals studio-code/S-225. Unit: s225 15 of 15, s221 10, s222 20, s219 69. Browser: s219_221 106 of 106, s223_layout 160 of 160, new tools/studio-tests/s224_225.py 82 of 82 (1366 x 768) and 103 of 103 (1093 x 614).
- S-224: the "More below" cue works on all three stories at 1093 x 614 and is absent at 1366 x 768. Rank 3 found: the scrollbar is still the faint global one (src/index.css rules beat the added Tailwind classes; about 1.8 to 1). Wrote S-226 (own CSS class, 10 px bar, 14 px cue).
- S-225: Pause and Resume sending behave as designed on a faked Sheet; nothing posts while paused; a student sees nothing.
- s216_218.py is out of date since S-219 and S-221 (noted, not a Studio problem).
- No rank 1 or 2 open: the first 3 to 5 students can start. Not checked here: audio, real mic, the real Apps Script.

---

## December 13, 2026: Test 106, S-222 and S-223 tested, S-224 written (Sonnet)

- Studio 4026d4c (one commit for S-222 and S-223). Lint and build pass. riftScan.ts equals studio-code/S-222. s222 20 of 20, s219 69 of 69, s219_221.py 106 of 106 at 1366 x 768 and 1093 x 614.
- New tools/studio-tests/s223_layout.py (160 of 160 at both sizes): action buttons and card inside the window on every story and question, text size 24 px, punctuation on its word, lit sentence in view.
- Problem found (rank 3): the story box scrolls at 1093 x 614 with no cue, so the end of a story can stay hidden. Wrote S-224 (scroll cue, visible scrollbar).
- Not checked here: audio, real mic, the lit-sentence scroll past sentence 1 (faked worker fails). Test 106 lists what Mr. Scott checks.
- Mr. Scott asked for a pause switch for reporting. Wrote S-225 with prewritten teacherReport.ts (paused flag per device, records keep queuing, nothing posted, Resume sends; s225.test 15 of 15; s221, s222, s219 still pass; s217 49 of 50 as expected). The Teacher report panel buttons are AI Studio's.

---

## December 13, 2026: Test 105, Rift Scan tested, batch 3 written (Opus)

- Studio 119cc20 (S-219 3510464, S-220 27a5ef5, S-221 119cc20). Lint and build pass.
- S-219: riftScan.ts is the first version of studio-code/S-219 (AI Studio ran it before 8035fb9 reached the repo). 12 word clips at the end of the sprite, older audio identical, check:audio clean for the 12. s219.test 67 of 69 (shared device; the clip check now updated for after S-219).
- S-220: new tools/studio-tests/s219_221.py, 104 of 106 at 1366 x 768 and 1093 x 614 (order, lock, tap and faked mic paths, heard first, stop rule, stories, questions, record to the S-221 address, teacher rows, boss re-scan, Spanish off, recorded voice lines). Misses: the shared device case and End scan leaving a teacher scan due.
- S-221: address equals studio-code; s221 10 of 10.
- Found at Chromebook size: the story Done button sits below the screen; punctuation one space from its word.
- S-222 prewritten (studio-code/S-222): the 8035fb9 riftScan.ts plus cancelTeacherScan and a one-time carry-over for old stores; one line in RiftScanScreen.tsx. s222.test 20 of 20; browser 106 of 106 on the scratch build. S-223 written (story screen fit, punctuation).
- Listening page rebuilt (Rift Scan section, 12 under Changed only; build.py tags the section "Rift Scan").
- Studio repo only read.

---

## December 13, 2026: Test 104, teacher report batch 2 written (Opus)

- Studio f879013 (S-216 in 454297f, S-217 and S-218 in f879013). Lint and build pass.
- S-217: teacherReport.ts equals studio-code; all 15 edits in place; s217.test 50 of 50; s217_browser at both sizes (record posted to a faked script, queue empties).
- S-216 and S-218: new tools/studio-tests/s216_218.py 44 of 44 at 1366 x 768 and 1093 x 614. s214_215_shop.py now marks the code question answered; 37 of 37. Three new UI voice lines at the end of the sprite, 140 older clips unmoved.
- S-219 prewritten on a scratch copy of f879013 (studio-code/S-219/riftScan.ts): scan words looked up in the game's own lists, stories, questions, SCAN_TEXT, stop rules, when a scan is due (start, first boss wins, teacher), finishRiftScan. s219.test 69 of 69; Sheet script with a real scan record 25 of 25. The prompt also records the 12 new word clips (IPA added to docs/word-ipa.json).
- S-220 written (scan screen, Teacher report scan rows, 10 voice lines). Claude's calls: no level while a scan is due; no right or wrong during the scan; teacher start, skip, end. Recorded in docs/RIFT-SCAN.md.
- S-221 prewritten (studio-code/S-221): RR sends to the work Sheet address Mr. Scott gave. s221.test 10 of 10; s217.test then 49 of 50 by design.
- Studio repo only read.

---

## December 13, 2026: Sheet check result, signed-in send (Opus)

- Mr. Scott: the work account Sheet check worked from his district sign-in; Error 404 from incognito and his personal Google account. Read as the district blocking outsiders (deploy setting still to confirm).
- Added the signed-in send: Code.gs doGet takes `callback` and `d` and answers through a script tag, so a district-only script ("Anyone within the district") can take records from students' signed-in school Chromebooks. The script never reads who is signed in. Fake Sheet check 25 of 25; sheet-check.html has a "Send as a signed-in student" button (tested against a faked script, working and 404).
- Setup part E written. S-216 to S-218 still run as written; records wait on the device until S-221.

---

## December 13, 2026: Teacher report batch 1, record format, Rift Scan design (Opus)

- Record format version 1 written (docs/TEACHER-REPORT.md): level records at every level end, scan records, missed words with wrong taps and "heard first", which checker scored each word, supports, the Seal. No names, typed text, audio or heard text, ever.
- Student code: teacher tag RR, a dash, 3 random characters and a check character (no vowels, no look-alikes); every single typo is caught.
- Rift Scan designed and written (docs/RIFT-SCAN.md, Claude's reading call): word check of 12 groups (2 real, 2 made-up, World 1 to 4, stop after two weak groups in a row) and three matched cold reads decodable through World 3 with a detail and an inference question each; middle words-a-minute kept; 0 flags on check_passages.py; 12 new clips needed.
- Prewritten and tested S-217 (studio-code/S-217, Studio f69237a): src/lib/teacherReport.ts plus small hooks in App.tsx, RuneForgePanel.tsx and RiftSealScreen.tsx. Unit 50 of 50, Sheet script 22 of 22 in a fake Sheet, browser at both sizes: a forced battle end posts one record to a faked script and the queue empties.
- Wrote S-218 (code question on first launch, My report row, Teacher report section with Send now, Copy report and a test address). Batch: S-216, S-217, S-218.
- Sheet script tools/apps-script/report/Code.gs (Roster, Levels, Missed words, Scans with Baseline by date, Holding, Checks, Paste, codes menu); setup steps docs/TEACHER-SHEET-SETUP.md; new test page sheet-check.html (added to test-links and the deploy list).
- Not tested: a real Apps Script deploy and the "Anyone" question (Claude's computer cannot reach script.google.com). Mr. Scott's Sheet check answers it.

---

## December 13, 2026: Teacher report brainstorm (Fable)

- Mr. Scott is going ahead. Plan written to docs/TEACHER-REPORT.md: student codes, records to a Sheet in his work Drive, the Rift Scan baseline, the Sheet as the hub.
- His answers: mic on at home, codes only, a small group of students first, other teachers maybe this year, school Chromebooks at home, a new computer restarts game progress.
- His work account's Apps Script menu offers "Anyone" (screenshots). A real send from outside the district is still unproven; first test of the first batch.
- Claude's calls: receiving address built into the game with a roster check in the Sheet; Rift Scan in place of reusing the World 3 Seal (practice would inflate it); earliest scan is the baseline.
- Read-only look at Studio f69237a: battles, pattern accuracy, supports and placement are saved; missed words, wrong choices, comprehension answers and minutes are missing.
- Rule change recorded in CLAUDE.md and AI-STUDIO.md: coded records may go to the teacher's district Sheet. No prompts written; next is an Opus session from S-217. Studio repo only read.

---

## December 13, 2026: Test 103, S-213 to S-215 tested (Opus)

- Studio f69237a (one commit on 34ea773): lint and build pass. shop.ts and skins.ts equal studio-code; the S-213 patch gives metrics.ts exactly and every S-213 App.tsx edit is intact.
- s213.test.mts 49 of 49; s213_browser.cjs 10 of 10 at both sizes; new tools/studio-tests/s214_215_shop.py 37 of 37 at 1366 x 768 and 1093 x 614 (shop screen, buy, use, short, rare progress, reload, Glacier on a placed Tesla, cog lines for first win, loss and repeat win, Rift Shadow banner, setting off).
- src/balance unchanged; nothing in the Lab or battle numbers reads skins.
- Found: Try any skin in Teacher Mode saves the tried skin as the student's choice (my S-214 wording, "save after every change"). Rank 3. S-216 written (no prewritten code; small screen change).
- Prompts S-213 to S-215 marked tested. Studio repo only read.

---

## December 13, 2026: skin shop batch S-213 to S-215 (Opus)

- Mr. Scott: start the shop now that World 4 is complete; leave the graphics to AI Studio.
- S-213 prewritten on a scratch copy of Studio 34ea773 (studio-code/S-213): src/data/skins.ts (5 sold skins, 3 rare; Warden's Iron and Runeforged have no art yet, hidden but earnable), src/lib/shop.ts (pay table, back pay once, buy, use, Try any skin, battle picture, Level Report line and banner text, card speech, own save key), 3 App.tsx edits (back pay on load, cogs and words read at battle end, outside setProgress), 3 metrics.ts edits (Teacher setting skinShop, default on).
- Tests: lint and build pass; s213.test.mts 49 of 49; s213_browser.cjs 10 of 10 at 1366 x 768 and 1093 x 614 (back pay 50 cogs on a three-win save; Warden's Iron from an old Furnace Expert win; no console errors apart from the speech server). Not tested: a full battle end in the browser.
- S-214 (shop screen and title button, Teacher Mode Try any skin, Teacher setting) and S-215 (skins in battle, Level Report cog line, rare banner, sync) written as look-only prompts.
- Studio repo only read.

---

## December 13, 2026: map-first workflow (Opus)

- Mr. Scott asked for the build steps and where the Dec 13 changes fit, then why the map is built after the brief's battle check. The brief balances on a sketch; final health waits for the real map (W4-L5 draft 0.10 and 0.11 became 0.16 and 0.18; W4-L4 ground retrace 1,176 to 618 spots).
- Decision (Mr. Scott): map first, from W5-L1. New stage 1b: he paints and syncs the map right after the brief, Claude traces road and tower ground, and all waves and health are set on the real map. Old stage numbers kept so older notes still point right. Four AI Studio sittings per level.
- Smart-plan method written into the workflow: two smart plans per brief, his winning plan replaces Claude's, Expert at a 95% reader, robot as floor alarm only.
- Files: docs/LEVEL-WORKFLOW.md (stages, sittings, "How health is set", status table), CLAUDE.md, AI-STUDIO.md decisions list. Merged with Test 102's stage 8 change (he reports only problems).
- Held the push until the Test 102 session finished (Mr. Scott). Studio repo not touched.

---

## December 13, 2026: Test 102, S-208 to S-212 tested, W4-L5 closed (Opus)

- Studio 34ea773. Lint and build pass. S-208 to S-212 chain from a clean 46316dc equals the Studio in all six files; BUILD.md has the four decision lines.
- s212.test.mts 9 of 9; s212_play.py 16 of 16 at 1366 x 768 and 1093 x 614; new tools/studio-tests/w4l5/s211_lens_report.py 6 of 6 at both sizes (Level Report "Sentinel Lens 1 KILLS", no Archer row).
- Golden checks: newest set (W4-L4) moved only its Expert best plan (95% reader, by design). Sets before the Dec 12 ground fix are stale. A full 21-level re-save ran about 20 minutes per World 4 cell, so it was cut to W4-L4 and W4-L5 (plus World 1 if it finished); the rest is a checklist item.
- Mr. Scott: Normal with a learning reader (50% early, fluent by the end, about 70%) felt right. He does not know where "three lines back" came from and will report only problems; LEVEL-WORKFLOW.md stage 8 and CLAUDE.md updated (it came from the Dec 7 workflow and Fable's Step 5). Expert counted from his 0.20 dial win (harder than 0.18).
- W4-L5 closed; World 4 complete. Listening list for the 114 clips still parked. No prompts written: the next step is his choice (W5-L1 brief, skins, music).
- Studio repo only read.

---

## December 13, 2026: S-212, W4-L5 final health and Lab Expert at 95% (Opus)

- Mr. Scott approved W4-L5 health Normal 0.16, Hard 0.14, Expert 0.18, and the Lab reads Expert at 95%. Studio still at 46316dc (S-208 to S-211 not synced), so S-212 runs after S-211 in the same batch and the sync moves to S-212.
- Prewrote S-212 (studio-code/S-212): the W4_LEVEL5.balance line; labTypes.ts Expert target 0.95 and top Lab column 0.95 (Expert cells keep index 3 and their seeds), robot v3.2. The old W1-L1 grade targets (measured at 100%) left alone.
- Tests on 46316dc plus S-208 to S-212: lint and build; chain from a clean 46316dc equals the tested files; s212.test.mts 9 of 9; new tools/studio-tests/w4l5/s212_play.py 16 of 16 at 1366 x 768 and 1093 x 614 (health read in the real engine, Leviathan 129 Normal and 288 Expert, Lab shows v3.2).
- Lab at the new health: trial plans and robot numbers in the S-212 README. W4-L4 Expert robot 36% to 34% with the 95% reader. Golden sets read the Lab target, so Expert lines move after the sync; re-save.
- Later the same session: Mr. Scott synced S-208 to S-212 (Studio 34ea773); the six code files equal the tested copy. His W4-L5 play: won, 77% first try, felt good, needed all three powers at the end; Lens row shows 12 kills. Full Sonnet test still to run.
- Studio repo only read.

---

## December 13, 2026: smart-plan trial W4-L5, four helpers (Opus)

- Ran docs/SMART-PLANS-W4-L5.md. Studio 46316dc plus S-208 to S-211 on a scratch copy (not synced yet); lint and build pass. Helpers worked on a copy with the saved plan removed, so none saw Mr. Scott's plan or each other's.
- Engine, Expert 0.20: Mr. Scott's saved plan 4/4, Anchor 8 to 12 (his real play 9); Helper 1 (Harpoon and Laser) 4/4, 13 to 18; Helper 3 (Frost and Mortar) 4/4, avg 12.5, and 4/4 at 0.22; Helper 2 (Golem and Fog) and Helper 4 (careless) 0/4.
- The best plan wins about 6 of 8 with the Anchor near half at about 0.22. Expert 0.20 stands. Normal 0.07 and Hard 0.095 are far too easy (Lab; careless plan wins Normal with the full Anchor up to 0.14). Ranked 2; asked Mr. Scott before writing a prompt.
- Report: docs/STUDIO-TESTS.md "Smart-plan trial W4-L5". Plans, helper reports and tools: tools/studio-tests/w4l5-expert/smart/.
- Cost about 610,000 helper tokens and 30 minutes. Worth it on boss levels; two helpers (best style and careless) on regular levels.
- Studio repo only read.

---

## December 13, 2026: W4-L5 Expert prompts S-208 to S-211 (Opus)

- Read docs/fable-w4l5-expert/ANSWER.md (section 5: Mr. Scott's dial tests, decision 0.20). Studio 46316dc (S-207 synced).
- Prewrote and tested on a scratch copy: S-208 (W4-L5 Expert 0.115 to 0.2), S-209 (Lab target: `type === 'rail'`, 1 sim.ts and 5 bot.ts edits; Fable named 3 lines, there were 6), S-210 (BEST_KNOWN_PLANS gets Mr. Scott's Expert build; `camoRoadSides` gives one Lens per hidden road, on that road's side), S-211 (Lens arrow kills booked to 'lens'). Lint and build pass; chain applies to clean 46316dc and equals the tested files.
- Lab results at Expert: his plan 0.17 0/8 to 8/8 and 0.20 0/8 to 5/8 (Anchor 4.6) with the aim fix. Robot score at 0.20: 0% before, 2% after (best 23/12). At 0.115: 44% (Test 101 said 30%). Robot best plan: 2 Lenses to 1 east.
- The late Frosts and Mortar moved to Waves 7 and 8 in the saved plan: the Lab's game ends after about 8.5 waves, so Wave 9 purchases never happened.
- Mr. Scott's idea: set levels by smart play and ignore the robot. Claude's call: yes for setting health. Each level gets 2 smart plans (Claude writes them in the brief, Mr. Scott's real wins replace them), run in the Lab with the aim fix; his play is the final check. The robot stays only as a floor alarm (rule 3: no single tower carries a level; Easy random plans). Not in this batch; it goes into the next brief.
- Not tested: the end screen in a browser (after the sync). Tools: tools/studio-tests/w4l5-expert/.

---

## December 13, 2026: W4-L5 stage 6, Test 101 (Sonnet)

- Tested Studio c231533 (S-203 to S-206 and the five pictures). Code equals studio-code; unit s204 7, s205 7, s206 4; browser s204_game 10, s205_game 15, new s203_206_play.py 20 of 20 at 1366 x 768, 1093 x 614 and Easy. Map overlay and coverage 0.74. Golden W4-L4 0 moved; older W3 sets moved identically on ae13bf5.
- Traced W4-L5 tower ground (areas.json), 621 and 621 against the game. Final health Normal 0.07, Hard 0.095, Expert 0.115, Easy 0.06 kept. Wrote S-207 (studio-code/S-207).
- Found: Easy about 73% regardless of health (two roads); Net Boat reaches about 13% of one road. Scripted playtest (play_one_try.py) placed 0 towers because its tower names were not in the default bar: not a valid try; Mr. Scott asked for one try only, so no second run. Not run: Golem trap and Frost ambush with Lenses.
- New tools in tools/studio-tests/w4l5: s203_206_play.py, play_one_try.py (needs the loadout fixed), cov_built.mts, diag_built.mts, score_patch.mts.

---

## December 13, 2026: W4-L5 stage 2, World prompts (Sonnet)

- Mr. Scott skipped the listening check for now ("move forward with world prompt"). The listening page stays rebuilt with 114 clips under Changed only.
- Wrote and tested on scratch copies of ae13bf5: S-204 (Eel Strike leaps Golems and Spike Pits; Pirate Wraith visible on Easy only; Leviathan 1,600 health, no hold, Deep Call at 66% and 33%), S-205 (Net Boat, `waterOnly`, `waterPolys`, Grounding and Barbed specs, robot ignores water), S-206 (own waves, 700 crystals, `separateRoads` robot: two anchors, 50/50 split, one Lens per road). Each folder has edits, a patch, a test and a README in `studio-code/`.
- Tests: s204 7 of 7, s205 7 of 7, s206 4 of 4; browser 10 of 10 (S-204) and 15 of 15 (S-205) at both sizes; the whole chain applies to a clean ae13bf5 (`tools/studio-tests/apply_edits_inplace.py`), lint and build pass; golden W4-L4 0 moved; `runBalanceBot` output identical on W4-L4 Hard, W3-L5 Normal, W2-L3 Expert.
- Draft health on a mocked map (no Net Boat in the robot): Easy 73, Normal 59, Hard 53, Expert 36. Brief targets 85, 59, 45, 23. Claude sets final health at stage 6.
- Wrote S-203 (map prompt for AI Studio) and the W4-L5 art list (A to E). Prompts in `docs/STUDIO-PROMPTS.md` in run order S-204, S-205, S-203, S-206.
- Open: Mr. Scott's listening list; five pictures to bank; BUILD.md section 3 item 8 is out of date (S-206 prompt fixes it).

## December 13, 2026: Test 100, S-201 and S-202 tested; W4-L5 stage 4 listening page

Sonnet. Studio read at ae13bf5 (one commit on 7722e98); Studio repo only read.
- Both prompts passed: ten source files equal studio-code; s201 104 of 104, s202 114 (CLIPS=1), s177 3 of 3; s201_boss 5 of 5 and s202_seal 30 of 30 at 1366 x 768 and 1093 x 614; golden W4-L4 0 moved (the old W4-L3 set moves 7 plans on 7722e98 too, so not this sync). Manifest +114 exactly as asked.
- Listening page rebuilt with a new `ONLY_NEW_SINCE` option in tools/word-sound-check/build.py (so only the 114 new clips show as changed) and an order and Seal words section. Tested at both sizes.
- Report: Test 100. Next: Mr. Scott listens and pastes his list; then the World prompts (stage 2, second half).

---

## December 13, 2026: W4-L5 stage 2 (Words prompts)

Sonnet. Studio read at 7722e98; Studio repo only read.
- Wrote and tested S-201 (words: 69 real words, 23 runes, locks ea ow oo; lockKeyFor makes the ea lock count head words; Spanish glosses; stand-in battle on Barnacle Wreck) and S-202 (12 own boss orders plus 36 reused, the World 4 Seal "The Deep Went Still", 114 clips for AI Studio to record). Code in studio-code/S-201 and S-202.
- Tests on scratch copies: lint and build pass; s201.test 104 of 104; s202.test 113 of 113; s177 3 of 3; golden plans 0 moved; apply_edits_check OK; browser s201_boss 5 of 5 and s202_seal 30 of 30 at 1366 x 768 and 1093 x 614.
- Fixes along the way: order 4 choices changed to spot, find (hit was in the text); Seal Long check choices boat, hull; Normal Seal shortened (66 to 61 words) so it fits at 1093 x 614. Long Seal (89 words) still scrolls about 181 px inside its panel at that size; accepted.
- word-ipa.json gained 114 keys; docs/drafts/w4l5-word-ipa.json is the clip list.
- Next: Mr. Scott runs S-201 then S-202 (sync now after S-202); stage 4 listening page; then the World prompts (stage 5).

---

## December 13, 2026: W4-L5 brief (stage 1)

Opus. Studio read at 7722e98; Studio repo only read.
- Found W4-L5 is the World 4 boss level in the locked Power Plan (The Leviathan Deep). The Dec 12 Eel Strike (W4-L5) and Net Boat (W4-L6) counted from the old seven-level table; both land in W4-L5 (note in docs/ARSENAL.md).
- Map: 72 sketches of roads that never meet; chosen west and east zigzags to a central Anchor with two deep bays (coverage 0.71). docs/W4-L5-map-sketch.png.
- Lab on a scratch copy (tools/power-plan/step8w4l5/): eel leap, Leviathan Deep Call, deep water for the Net Boat, and robot changes for separate roads (split kill box, one Lens per road, Lens near air towers). Without them the robot lost every plan.
- Changes from the plan: Leviathan 3,200 to 1,600 (no plan won at 3,200); Pirate Wraiths halved and east road only. Draft health Easy 0.06, Normal 0.10, Hard 0.09, Expert 0.11. Rule 3 passes. Golem trap 0 of 8 on Expert on this map.
- Reading: ea lock counts the head words; five review runes became oo runes (ploon, sloof, throom, spoom, gloof); 0 flags. Orders (12) and the World 4 Seal written (docs/W4-L5-ORDERS-AND-SEAL.md), 0 flags, 8 new clips.
- Mr. Scott's Barnacle Wreck Expert win with no Golem (Anchor 2 of 20) logged in Test 99.
- His answers (same day): wraiths visible on Easy only, Net Boat anchored, Leviathan on the east road. Recorded in the brief and AI-STUDIO.md decisions; stage 2 prompts tell AI Studio to add them to BUILD.md.

---

## December 13, 2026: Test 99, S-200 and W4-L4 closed

Sonnet. Studio read at 7722e98; Studio repo only read.
- S-200 passed: buildGround.ts and level1.ts equal d56f7c4 plus the patch byte for byte; lint and build; s189.test with MASKS 84 of 84; game against the rule 618 and 618 (W4-L3 709 and 709); s198_barnacle.py 14 of 14 at both sizes; health on the live build 91, 67, 45, 29.
- Mr. Scott played Normal at about a 60% reader: easy with the Golem trap; two losses with no Golem and no Fog on the last wave. No health change (Normal 0.30 in band; Golem answer is W4-L5).
- Golden plans saved (tools/studio-tests/golden_7722e98_w4l4.json). W4-L4 closed. Next: W4-L5 brief (Opus).

---

## December 13, 2026: Test 98, Barnacle Wreck ground and S-200

Opus (same session as the World prompts). Studio read at d56f7c4; Studio repo only read.
- Mr. Scott synced S-197 (359f602) and S-198, S-199 (d56f7c4) with the four banked pictures. His report: "the things sticking out the ground you can just build on" (expected: the ground trace is stage 6).
- Checked all three: code equals the tested scratch copy apart from the pictures and the map trace; s198_barnacle.py 14 of 14 at both sizes; BUILD.md lines in. Report: Test 98.
- Traced Barnacle Wreck's tower ground (tools/placement/areas.json, w4-l4): sand open; mast, crates, ribs, plank, seaweed, rocks, tide pools and the painted road edges closed. 618 spots; game equals the Python rule (engine_grid.py, 0 differences). engine_grid.py and spot_check.py no longer borrow Siren Reef's ground for W4-L4. New tools/placement/s200_pictures.py; placement-check.html has an S-200 section.
- Lab on the traced roads and ground (results in tools/power-plan/step8w4l4/results/stage6/): final health Easy 0.16, Normal 0.30, Hard 0.28, Expert 0.30. Rule 3 on Hard passes.
- S-200 prewritten (studio-code/S-200) and written up; S-197 to S-199 marked tested.

---

## December 13, 2026: W4-L4 World prompts (S-197 to S-199)

Opus. Studio read at 8993f1e; Studio repo only read.
- Read the Studio BUILD.md decisions; no open problem ranked 1 or 2 (Test 97). The four W4-L4 pictures are not banked yet; S-197 needs them.
- S-197 written (AI Studio's map trace, no prewritten code): wire the painting, trace both roads, outlines for the cave, wreck, bell rock and the sea on the top and right edges; remove the Siren Reef map and ground stand-ins. Claude traces the tower ground at stage 6.
- S-198 prewritten (studio-code/S-198): Poison Fog (trail tower, acid, no regrowth, armor off 3 s, at most 2, damage x0.7), Barnacle Brute, Jelly Drifter, Intel and Spanish, Lab lists, a yellow-green cloud with bubbles drawn in code.
- Decided (Claude): zap does nothing to the Jelly Drifter in both the game and the Lab (`zapCannotHurt`): a Tesla never aims or chains to it. The Lab used to let it take 22%. The Lab's Fog now keeps armor off for the Fog's armor time after a creature leaves, as the card says (it was 1 s).
- S-199 prewritten (studio-code/S-199): the brief's waves; draft health Easy 0.16, Normal 0.25 (was 0.21 in the brief: 79% of plans won, Siren Reef 74%), Hard 0.28, Expert 0.285, from winning plans on the sketched roads. Rule 3 on Hard passes (no Fog 43 to 31; no Flamethrower, Mortar or Tesla under 5 points).
- Tests on a scratch copy (S-198, a mock of S-197 on the sketched roads, S-199): lint and build; s198_199.test.ts 6 of 6; s198_barnacle.py 14 of 14 at 1366 x 768 and 1093 x 614; S-198's edit files applied after the mock S-197 equal the tested files byte for byte.
- tools/difficulty/score.mts takes `EXCLUDE=` for rule 3.

---

## December 13, 2026: Test 97 (S-196)

Sonnet. Studio read at 8993f1e; Studio repo only read.
- S-196 passed: lockRule.ts equals studio-code/S-196 byte for byte; sim.ts and labTypes.ts match the patch; lint and build; s195.test 129 of 129; s189.test 63 of 63; s196_play.py 16 of 16 at both sizes. Test 97 written.
- Not re-run: s195_play.py (still expects Easy 0/5; needs the new numbers before reuse).
- No prompts written this session; the next step is the W4-L4 World prompts (Opus).

---

## December 13, 2026: Test 96 (S-195) and S-196 prewritten

Opus, same session. Studio read at 83e5000; Studio repo only read.
- S-195 synced: the five files equal studio-code/S-195 byte for byte.
- Mr. Scott played Mistveil Gorge Easy at about half right: 63 words, 52%, every lock closed with "Now 50 to 60%". He said length does not matter, "until they get it."
- Decided (Claude): Easy asks 80% of the level's own window, rounded up; short windows keep their rule (a flat 8 of 10 made Easy slower than Normal on three levels). studio-code/S-196, prompt S-196, robot v3.1. Tests: 129 of 129, s189 63 of 63, s196_play.py 16 of 16, Lab Easy down 3 points on two cells.

---

## December 13, 2026: Test 95 (S-193, S-194) and S-195 prewritten

Opus. Studio read at 95f5103; Studio repo only read.
- S-193 and S-194 passed: code equals db7252d plus both patches byte for byte; all 20 levels have bonus waves; s189.test 63 of 63; dead robot spots 15 and 14 to 0; the four calibration cells equal the S-194 README; s191_smoke at both sizes. Test 95 written.
- S-195 prewritten (studio-code/S-195): new src/lib/lockRule.ts shared by the game and the Lab. Easy lock 5 of 7; Easy 85% and Normal 75% of words from open locks from the first word, leaning to the lock with recent misses; missed word back after 3 words (at most twice); Hard and Expert unchanged (same random calls). Robot v3.0.
- Decided (Claude): Easy bar 5 of 7 (about 70%, instructional range); 6 of 8 left the 90th percentile over 100 words on five-lock levels. Normal keeps each level's rule (Mr. Scott's Normal plays felt right). Comeback reads count like any read. Recorded in DESIGN.md 5.1 and the AI Studio decisions.
- Tests: lint and build; s195.test.mts 129 of 129; s195_play.py 12 of 12 at both sizes; Lab Furnace Core Expert identical seed by seed, Normal 55 to 52% (noise), Easy random plans win more. Model: tools/difficulty/easy_focus.py.

---

## December 13, 2026: Fable review merged; S-193 and S-194

Opus. Studio read at db7252d (no new commits); Studio repo only read.
- Merged PR 2 (docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md). S-192 cancelled.
- S-193 prewritten (studio-code/S-193): Furnace Core Normal 0.27, Mirror Shoals Easy 0.22, bonusSurgeWaves 3 on W1-L5 and W2-L5. 4 values move, lint and build pass, bonus waves run in the sim.
- S-194 prewritten (studio-code/S-194): robot tower spot scan on tight maps at 6 px, best road reach first, no spot without road in reach; robot v2.9. Dead spots 15 and 14 to 0; s189 test 63 of 63.
- Retired the mix score; tools/difficulty/score.mts reports winning plans. Calibration: Furnace Core Expert 8%, Mistveil Expert 50%, Furnace Core Normal 39% at 0.323 and 55% at 0.27, Mirror Shoals Easy 67% at 0.22.
- Lock length finding checked: the lock rule is 83 to 91% on every difficulty and the robot's reader gains 5 points a wave. Decided: softer count-based locks on Easy and Normal (DESIGN.md 5.1); numbers in S-195.
- AI-STUDIO decisions updated (bonus waves, health from play, robot v2.9, kill pay idea pending).
- Mr. Scott's answer: an Easy level should take his weakest readers under 15 minutes (first said 15 to 20, then changed to under 15). Recorded in DESIGN.md 5.1, AI-STUDIO.md and CHECKLIST for S-195. Then Mr. Scott: a lock that fills on effort pushes students past sounds they have not learned; give them the missing pattern's words instead. Decision changed: locks keep asking for accuracy; the Forge focuses Easy words on the open locks from the first word. At 15 minutes with a lock open: keep playing (Mr. Scott).

---

## December 12, 2026: S-192 on hold; Fable difficulty review written

Sonnet. Mr. Scott and his son played Furnace Core and Mistveil Gorge on Expert at today's health on the new ground and both felt right (several attempts). The Lab calls Furnace Core Expert unwinnable at that health, so S-192 would make it easier than approved. Claude agreed the robot may read levels too hard and that cutting health to match it would leave the rest of the build too easy. S-192 marked on hold in STUDIO-PROMPTS, STATUS and CHECKLIST. Wrote docs/FABLE-DIFFICULTY.md: the problem, the data files, five questions, and the one file Fable delivers (docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md). Nothing in the Studio changed.

---

## December 12, 2026: Lab after side and S-192 (health)

Sonnet. Studio read at db7252d (S-191 and S-188B synced); Studio repo only read.
- Reran the retune on all 76 cells with the saved before-side scores (about 2 hours): tools/placement/retune/retune_db7252d.jsonl, summary_db7252d.txt, final_s192.json. Six steep cells refined by hand. 37 hold, 39 move.
- Decided (Claude): W4-L2 keeps its closed water (Mr. Scott's Dec 12 decision) and takes a health cut (Easy 0.114, Normal 0.218, Hard 0.256, Expert 0.241); W2-L5 down 20 to 28%; W3-L4 up 6 to 13%.
- Wrote studio-code/S-192 (16 health edits to level1.ts, patch, README with the full table, final_health.json) and prompt S-192. Tested on a scratch copy: edits apply cleanly, all 76 numbers read back, lint and build pass. Updated STATUS, CHECKLIST, PLACEMENT-FIX-PLAN, AI-STUDIO decisions.
- Next: Mr. Scott runs S-192 and syncs; Claude tests it, then the W4-L4 World prompts (Opus).

---

## December 12, 2026: Test 94 (S-191, S-188B)

Sonnet. Studio read at db7252d. Both prompts passed: S-191 code equals studio-code, 84 of 84 mask checks, 798 Lab spots legal, game equals rule, four maps look right with spot dots; S-188B moved only twow and wole, and Mr. Scott's listening found no wrong sounds. Wrote Test 94. Next: Lab after side on 76 cells, then S-192 health.

---

## December 12, 2026: skin shop design page

Opus, run at the same time as the S-189 to S-191 session (new file only until Mr. Scott's OK). Studio read at 68420c7.
- Wrote docs/SHOP-DESIGN.md: cogs by difficulty and read-right share, back pay for old wins, prices, three rare skins (Rift Shadow: all of World 4 on Expert; Warden's Iron: Furnace Core on Expert; Runeforged: 1,000 words read), shop screen, skins in battle, separate save key, Teacher Mode try-on.
- Mr. Scott's answers: repeat wins pay 3; Anchor skins are a glow ring; each student keeps their own Chromebook; a Teacher setting turns the shop off (on by default); the money is called Cogs (decodable from World 1).
- Decisions added to AI-STUDIO.md. Prompts wait until World 4 is complete.

## December 12, 2026: Barnacle Wreck listening marks; S-188B

Studio read at f293026 (S-191 synced). Opus.
- Mr. Scott's listening check (stage 4): twow and wole wrong. Both are tap choices that need long o (twow beside twew, wole beside wool). S-188B written (audio only, re-record and append).
- S-191 sync: buildGround.ts and level1.ts equal the tested files byte for byte. Full test next session.
- Mr. Scott asked whether he can sync the shop before the S-191 test. Yes: the S-191 checks read only the placement files, and the shop is looks only. Conditions: the shop must not change level files, buildGround.ts, battle numbers or existing save keys; credits stay separate from crystals; no student data leaves the device; sync under 150 files and 15 MB. Claude checks the shop against the hard rules in the next test.

---

## December 12, 2026: S-191 prewritten (retraced tower ground on four maps)

Studio repo only read (68420c7, unchanged since Test 93). Opus.
- Retraced from Mr. Scott's Dec 12 placement check (tools/placement/areas.json): W2-L3 rift ledge and the rock floor below the last bridge by the Anchor; W1-L4 low wall cut moved onto the wall stones, arch cut off the grass island in the right loop, pillar cut as a column; W3-L4 open ground up to the cliff foot above the top road. W3-L1: AI Studio's 'Fortress wall' and right 'Cliff drop' outlines pulled back to the painted edges (2 edits to level1.ts); the tracing itself already covered that grass.
- Found: on W1-L4 the old low wall cut missed the wall's bend, so 26 spots stood on the wall (closed now). The road lines on W1-L4 and W3-L1 sit up to 20 to 28 px off the middle of the painted road in places; left as is (creature paths, a balance change), cost at most about 15 px of grass on one side.
- studio-code/S-191 (whole buildGround.ts, level1.ts.edits.txt, patch, README). Tests: lint and build; s189.test.mts with MASKS 84 of 84; 798 Lab spots legal; engine_grid.py 0 differences on the four maps; tools/studio-tests/s191_smoke.py same counts at both sizes, no errors.
- Pictures: tools/placement/s191_pictures.py writes placement-check/s191_*.jpg and an S-191 section at the top of placement-check.html.
- Prompt S-191 in docs/STUDIO-PROMPTS.md. Health waits for S-192 after the Lab run on this ground.

---

## December 12, 2026: Test 93 (S-189, S-190), Lab on the new ground, Mr. Scott's placement check

Studio repo only read (68420c7). Opus.
- S-189 and S-190 passed: code equals studio-code byte for byte, s189.test.mts 83 of 83, 803 of 803 Lab spots legal, engine_grid.py 0 differences on 18 maps and 1 rounding point on W2-L2 and W3-L6, both screen sizes (tools/studio-tests/s189_190_smoke.py).
- Lab retune on all 76 tuned cells (tools/placement/retune/): 37 hold, 28 harder, 11 easier. Not shipped.
- Mr. Scott's placement check (five screenshots) found ground to retrace on W2-L3, W1-L4, W3-L1 and W3-L4. Decided (Claude): ground first (S-191), then health on the final ground (S-192), so health is measured once. W2-L5 pads on the trail stay (Mr. Scott; added to the AI Studio decisions).
- Another session is writing docs/SHOP-DESIGN.md at the same time; it numbers its prompts after S-192. This session did not touch that file.

---

## December 12, 2026: Test 92 (S-186 to S-188) and the tower placement fix prewritten

Studio repo only read (da28daf). Opus.
- S-186 to S-188 passed: code equals studio-code (S-187 is drawing only), unit tests 7, 6 and 3 of 3, 222 new word clips and 4 rule clips with no older clip moved, check:audio clean on the new clips, S-187 look check 4 of 4 at both sizes (tools/studio-tests/s187_look.py). Listening page rebuilt (baseline from 6bd9bff, so the four re-cut vowel sounds show too); learning card page rebuilt.
- Placement audit of all 20 maps (tools/placement/): traced open ground per map in areas.json, painted-road finder per map, before and after pictures on placement-check.html (added to the test links page and the deploy copy list).
- Decided (Claude): tower base = nine points on its shadow ellipse; every point 26 px from the road line and on 10 px open-ground cells; one shared function for the game, sim.ts and bot.ts; robot tower rings start at 62 px, plus a grid scan on tight maps; W2-L5 rune pads stay buildable (pad exception, its road crosses seven pads); the Mirror Pool island stays buildable (Mr. Scott's Dec 11 decision); deep sea closed on W4-L1 to W4-L3 (Dec 12 placement decision replaces the older "earlier World 4 maps stay" line).
- S-189 and S-190 prewritten (studio-code/), tested: lint and build, s189.test.mts 83 of 83, all 803 robot spots legal in Python, game grid equals Python on 15 maps (one 0.04 px rounding point on W3-L6).
- Balance: 70 of 80 saved W1 and W2 plans move; fresh robot plans still win most cells; W2-L5 falls to 20, 16, 13, 10 of 20. S-191 retune after a full Lab run (Sonnet).

---

## December 12, 2026: tower placement fix planned

No Studio change; Studio read at 6bd9bff. Opus.
- Mr. Scott's screenshot (W4-L4 Words build on the Siren Reef stand-in): Tide Runners too big; a tower on the trail. He added that several levels let towers sit on rocks, water and outside the map.
- Causes from the code: 36 px trail gap, pixel color check only for W1 water, W2 lava, W3 sky (none for rocks or World 4), and the Lab skips the pixel check. Plan and time estimate in docs/PLACEMENT-FIX-PLAN.md; decided to run it after the S-188 sync and before the W4-L4 World prompts. Checklist, STATUS and the AI Studio decisions updated.

---

## December 12, 2026: new ideas for W4-L5 on (map types, jumper, Net Boat, radiation beam)

No Studio change; docs only. Opus. Waited for the W4-L4 session to finish before writing.
- Mr. Scott's ideas weighed against the plan with time costs. Decided: new map types (pond-bridge crossings, roads that never meet, Anchor near the middle reached from different sides; one Anchor), Eel Strike leaps Golems and Spike Pits (W4-L5), Net Launcher becomes the Net Boat on deep water (W4-L6), radiation beam replaces the Nanite Hive (W7-L3). Anchor-healing tower dropped.
- Recorded in docs/ARSENAL.md ("Decided for W4-L5 on"), the AI Studio decisions list and the checklist. Nothing applies before W4-L5.

---

## December 12, 2026: W4-L4 Barnacle Wreck stage 2 (Words sitting) and the weapon look prompt

Studio repo only read (19b5501, unchanged since Test 91). Opus.
- S-186 prewritten (studio-code/S-186; patch tools/studio-tests/w4l4/s186_patch.py; list tools/studio-tests/w4l4_list.py): rule cards oo, ew, ue, ea_short; tile sounds (vowelSound u_e_oo, oo_book, u_e, e; kn says n, final s in news says z, ve says v); speech (oo takes either oo sound; ew and ue take u, Azure's ju counts; ea_short wants short e; no single-vowel key for these words); voice checks, lock colors, Spanish tips and 60 glosses; W4-L4 with Siren Reef's battle as a stand-in. Choices and swaps recorded in docs/DESIGN.md.
- Decided: no new key ew_yoo; the existing yoo and moon clips are reused, so the only new sound clip is snd:oo_book.
- The sprites edit avoids the 'w4-l3' line (MAP_URLS['w4-l4'] follows Siren Reef's map), so S-185 can run before or after it; the edit file was written by hand as two edits and checked to rebuild the tested file.
- Tests: s186.test.ts 7 of 7; mic fixtures identical before and after (4 sets, 3 modes); s175 fails only its "last level" line and s177 lists only the 11 book-sound tiles (both expected); lint and build pass; tools/studio-tests/s186_barnacle.py 5 of 5 at both sizes (plays nothing: with no clips the computer voice cannot finish headless).
- S-188 prewritten (studio-code/S-188; tools/battle-orders/w4l4_orders.py): 48 orders, keys and choices 0 flags (deck and sign swapped out), 5 of 5. Clip lists in the prompt; docs/drafts/w4l4-word-ipa.json (203); docs/word-ipa.json gained 222 keys (W4-L4 words, 18 order words, snd:oo_book).
- S-187 written (look only): laser, Flamethrower and Flak drawing sizes and colors from a read of CanvasBattleEngine.ts (beam 1.6 px at first hit; flame drawn as one straight stream; flak shell 5.5 px pale gray).
- Art list: docs/ART-LIST-W4.md Level 4 (map with the style lock, Poison Fog, Barnacle Brute, Jelly Drifter). Prompt order S-186, S-187, S-188 (sync).

---

## December 12, 2026: Siren Reef closed; W4-L4 Barnacle Wreck brief (stage 1)

Studio repo only read (19b5501, no change since Test 91). Opus.
- Stage 9, Siren Reef: Mr. Scott's play check, "the play was good"; the map art was a little too cartoon, a drift seen before. Health stays as drafted; golden plans were saved in Test 91. No mic words or kill box result reported.
- Art: compared the three World 4 maps. Siren Reef drifted to flat fills, sticker-like geometric coral (our layout said "diamond-shaped"), candy pink and empty flat sand. Wrote a World 4 style lock for every map request (docs/ART-LIST-W4.md), added it to the AI Studio decisions, an optional Siren Reef repaint (W4-L3-A2) and S-185 to wire it (look only, also removes an unused Mirror Shoals copy).
- Mr. Scott asked about the invisible creatures: Mist Stalkers last came in Stormspire Keep; Pirate Wraiths (camo fliers) come at the World 4 boss. The brief proposes Mist Stalkers in Barnacle Wreck (question 1).
- W4-L4 brief (docs/BRIEF-W4-L4.md): 239 map sketches; chosen an early-merge fold road past a wreck (coverage 0.90, two strong areas, shared 86%). Poison Fog carried Hard at the planned numbers (gap 30); Brute armor, Brute regrowth, fewer Brutes and a separate-roads map did not fix it; Fog damage x0.7 passes (no Fog 73 against control 67; no Flamethrower 97; no Mortar 90; Expert best plans all win). Draft health Easy 0.16, Normal 0.21, Hard 0.28, Expert 0.285. Golem trap wins Expert 8 of 8 (question 3).
- Words: rune praid swapped for praif (sounds like prayed); soip, thoik, boist moved to twew, smue, strue (the ew and ue locks had 2 runes); 0 flags. docs/WORD-PLAN.md and docs/word-plan.json changed by hand. Speech: both oo sounds accepted, long or short o a miss; ew and ue accept oo or yoo; new key ew_yoo (few, cue, hue).
- Mr. Scott answered: Mist Stalkers stay (draft unchanged); bright yellow-green fog; he tests the Golem trap. Water check: the game and the Lab share no-build areas, water buildable on all World 4 maps (25%, 43%, 8% of spots); new maps from W4-L4 block open deep water. Weapon effects hard to see: look prompt at stage 2.
- Order bank of 48 (docs/W4-L4-ORDERS.md), 0 flags, 14 new clips. Tools: tools/power-plan/step8w4l4/. STATUS news from Dec 11 moved to docs/archive/STATUS-news-2026-12-11.md.

---

## December 12, 2026: Siren Reef World sitting tested (Test 91)

Studio repo only read (19b5501). Sonnet.
- `src/` equals 54f782c plus the S-183 and S-184 patches byte for byte; only AI Studio's S-182 map block, the 'w4-l3' map line and three sprite paths differ. Lint, build, browser `s183_siren.py` 10 of 10 at both sizes.
- Overlay of the traced roads on the painting looked at. Map score 0.87, roads 1,838 and 1,842 px, shared 22%, two strong areas. Added `BUILT=1` to `tools/power-plan/step8w4l3/setup.mts`, plus `stage6.sh` and `tries.sh`; results in `results/stage6/`.
- Health (4 seeds) kept at the draft; rule 3 on Hard passes; Test Plans kill box 8, 8, 6, 4 of 8 (8, 8, 4, 0 without the Mortar); golden plans saved (`golden_19b5501_w4l3.json`) and 0 moved on four older sets.
- Test 91 written; S-182 to S-184 marked tested. No fix prompt needed. Checklist and STATUS updated.

---

## December 12, 2026: Siren Reef World sitting written (W4-L3 stage 2, World)

Studio repo only read (54f782c). Opus.
- Scratch copy of 54f782c at /home/claude/tests/scratch3. `tools/studio-tests/w4l3/s183_patch.py` (Tide Mortar, shared `HEALER_RULES` and `isHealer()` for the game engine and the Lab, Siren with a teal pulse and no sound, Tide Runner, Intel and Spanish, Lab lists, stand-in sprites) and `s184_patch.py` (waves_draft.json, draft health). Edit files made with `w4l2/mkedits_all.py` into studio-code/S-183 (37 edits in 9 files) and S-184 (1 edit); the FIND texts still fit after a mock of S-182.
- Only Lab change beyond lists: every healer's first pulse waits 2.4 s, as the Weaver's always did (planned healers pulsed at 0 s).
- Tests: lint and build pass; `studio-code/S-183/s183_184.test.ts` 6 of 6; `tools/studio-tests/s183_siren.py` 10 of 10 at 1366 x 768 and 1093 x 614; golden plans 0 moved (eff4008_w4l2, c5ed3b8_w4l1, a0c78c9_w3l4_w3l6, 169eaa7_w3l5).
- Art list: Level 3 section in docs/ART-LIST-W4.md (map, Tide Mortar, Siren, Tide Runner). The brief's crossing points were wrong (0.22, 0.34, 0.46, 0.58); the straight roads cross at 0.25, 0.31, 0.49, 0.55. Brief, art list and S-182 corrected.
- Prompts S-182 (map, AI Studio traces), S-183, S-184 in docs/STUDIO-PROMPTS.md. 58 finished prompts (S-111 to S-174, except on-hold ones) moved to docs/archive/STUDIO-PROMPTS-ARCHIVE.md.

---

## December 12, 2026: S-177 to S-181 tested, pages rebuilt (Test 90)

Studio repo only read (54f782c). Sonnet.
- `src/` equals ae16243 plus the S-177, S-178 and S-181 patches, byte for byte. Lint, build, s177 test 3 of 3 pass. check:audio 207 flags, same as before, none of the four new vowel keys.
- `clip_check.py`: the nine S-179 lines all have 0.14 s before, 0.32 s after, no cut edges, gaps under 0.8 s; the four S-180 vowels fall 5 to 11 semitones (spoken). Words sprite SHA-256 equals check.json with the old bytes an exact prefix; ui sprite decodes identical in the old part.
- Learning card page rebuilt (31 lines, pauses 700/350/200, kn_wr box has two rows); `test_page.py` ALL PASS at both sizes after changing its separate-files count from 3 to 2. Listening page rebuilt: identical output, no word rows changed.
- Test 90 written, S-177 to S-181 marked tested. Nothing to fix.

---

## December 12, 2026: S-180 rewritten with ready-made sounds

Studio repo only read (f3daa41). Opus.
- AI Studio's cleanup: nothing had changed (sprite, manifest, BUILD.md and SESSION-LOG match f3daa41; .tmp_s180 deleted).
- Mr. Scott's picks: a1 (at), o2 (odd), ae2 (ate), oe2 (oat).
- `tools/vowel-pick/append.py` made bare MP3 frames (no ID3, no Xing) for the four picks and the exact manifest values. Appending them leaves the old audio identical, sample for sample, in ffmpeg and Chromium; each new span has sound inside and silence around it; Studio check:audio 207 before and after, none of the four. S-180 rewritten: check SHA-256, append bytes, set four values. No recording, no decoding. Files and checks in studio-code/S-180.

---

## December 12, 2026: S-180 stuck; vowel sound pick page

Studio repo only read (f3daa41). Opus.
- AI Studio ran S-180 twice: the first run failed on "Append 4 clips losslessly" after 13 minutes, the second hit an internal error while recording (it re-recorded trying to meet the pitch and length numbers). Mr. Scott stopped it. Nothing synced.
- Cleanup message for AI Studio, if the stuck runs changed anything: "S-180 was stopped. Undo everything the stopped S-180 runs changed: public/assets/audio/words/sprite.mp3 and manifest.json must match the last GitHub version, delete the .tmp_s180 folder and any other files those runs added, and undo any S-180 lines in BUILD.md and docs/SESSION-LOG.md. Do not record anything. Run npm run lint and npm run build. Then list every file that still differs from the last GitHub version."
- New approach: `tools/vowel-pick/make.py` cuts the vowel out of words the game already says in Leda's voice (at, odd, on, aim, ate, own, oat): falling pitch like speech, 0.15 to 0.28 s. The sung clips hold one note (0.5 to 1.4 semitones) for 0.57 to 0.72 s. `vowel-sound-pick.html` (all clips embedded) plays today's clip, each choice alone, in a blend (m-a-p, t-o-p, c-a-k, h-o-m, then the word, 130 ms between tiles as in the game) and the source word; Pick or None of these with a note; Copy my picks. Checked at both sizes, no errors. Added to test links and the deploy list.
- S-181 no longer waits for S-180.

---

## December 12, 2026: learning card reminder

Run by Mr. Scott. No Studio check (S-180 still running).
- Mr. Scott will test the learning cards again as one batch after more are built. Reminder added to CHECKLIST "Do next" and STATUS: when World 5 is complete, remind him and rebuild the learning card page first.

---

## December 12, 2026: silent k and w card (S-181)

Studio repo only read (f3daa41: S-177 to S-179 synced). Opus.
- Mr. Scott asked whether the kn wr box ending "as in knot" is right. Partly: right for kn words, wrong for wr words, and the sound before it ("kn wr") has no clip, so the game uses the computer voice. The learning card page skips a missing sound, so he heard only "as in knot".
- S-181 prewritten (studio-code/S-181): the card picks kn /n/ knot or wr /r/ wrap from the word, like long_closed and ow. Lint and build pass on a scratch copy. Clips already exist (snd:n, snd:r, knot, wrap). build.py shows the two rows once the Studio has the change. Test 89 problem 4; DESIGN.md section 20.

---

## December 12, 2026: learning card fixes (S-178 to S-180)

Studio repo only read (ae16243). Another session tested S-175 and S-176 at the same time (Test 88) and used S-177 for a tile fix, so these are S-178 to S-180 and Test 89. Opus. Mr. Scott asked not to push until he says so: committed locally.
- Mr. Scott's list: 15 OK, 11 Fix timing (wh, ck, blend, endblend, nk, ee, ea, ai, igh, oa, ou), plus the sung sound on the short vowel card.
- New `tools/rule-card-check/clip_check.py` (length, lead, tail, cut edges, pitch). The sung clips are snd:a, snd:o, snd:a_e, snd:o_e (pitch span 0.5 to 1.3 semitones). Nine of the marked lines have 0.00 s lead or under 0.03 s tail; ea and ai are fine clips whose problem is the 150 ms pause before the sound.
- S-178 prewritten (studio-code/S-178): pauses 700, 350, 200 ms in SoundRuleModal playSequence; lint and build pass on a scratch copy. S-179 (re-record nine rule lines, same ids, quiet at both ends) and S-180 (four sounds spoken, cut from carrier words if needed) written. Decisions in DESIGN.md section 20. Test 89.
- Learning card page rebuilt on ae16243: 31 lines (Siren Reef's oi, oy, aw, au, kn_wr added); `build.py` now reads the card pauses from SoundRuleModal.tsx so the page plays like the game. 22 of 22 checks at both sizes.

---

## December 12, 2026: Test 88, S-175 and S-176 checked; listening page for Siren Reef

Studio repo only read (ae16243). Opus.
- S-175 and S-176 passed (Test 88). All 9 changed source files equal studio-code byte for byte; s175 7 of 7 (CLIPS=1), s176 5 of 5; lint and build pass.
- Clips: 233 new word entries (219 level words, 12 order words, snd:oi, snd:aw) and 5 rule clips; no older entry moved; decoded old audio identical in both sound packs; all 233 pass the Studio's audio check (run against this repo's word list locally).
- Browser (`tools/studio-tests/s175_siren.py`, both sizes, 30 words each): own clip on every Hear the word, all five new rule cards, oi and aw tile sounds, kn and wr tiles say n and r.
- Found: point, joint, haunt, taunt and launch end in nt or nch tiles with no recorded sound (computer voice). Claude's S-175 rows; the S-175 test had skipped those keys with a wrong note. S-177 prewritten and tested (studio-code/S-177, 3 of 3, every tile of every level now has a clip); w4l3_list.py and w4l3-words.ts updated to match.
- docs/word-ipa.json: added the 233 Siren Reef keys (IPA for the 12 order words written by hand).
- Listening page rebuilt: 22 sections, 953 rows; Changed only shows exactly the 233 new clips (The Mirror Shoals clips already checked no longer show). Learning card page rebuilt (31 lines, 68 cards); its test now reads the box count instead of expecting 26.
- AI Studio banked two music tracks (not wired in); CHECKLIST music item updated.
- An old Studio clone at /home/claude/jimmaoscott-lang/rift-runners-studio (c5ed3b8) is what dump_words.ts reads; pulled to ae16243 before dumping.

---

## December 12, 2026: learning card page

Studio repo only read (f1bfa47). Opus.
- Built `learning-card-check.html` with `tools/rule-card-check/` (`dump_rules.mts` reads PATTERN_RULES, the Spanish rule tips, each level's words and the card-picking rule in SoundRuleModal.tsx; `build.py` writes the page from `page.html`; `test_page.py` is the headless check).
- 63 rule cards, 26 recorded lines. Boxes group cards that play the same recording with the same text (the 21 start blends, 7 end blends, 5 short vowels, 5 silent e, ff/ll/ss/floss). Every card is shown in a built level except 10 start blends (cr, tr, pr, pl, sl, sn, sw, sk, sc, tw) and the floss card itself (its words use the ff, ll and ss cards); those show faded in their box.
- The page loads the live ui and words sound packs, so lengths and checks follow each sync. Play line plays the rule clip; the example button plays the whole card as the game does (line, sound, as in, word). Marks (OK, Redo audio, Fix timing, note) are saved on the device and clear when a clip is re-recorded.
- Page checks on f1bfa47: none missing; sh, ch and the blend line play separate files (not in the sprite); short for its words: rule.cvc and rule.magice.v1; long: rule.softc.v1; no quiet lead-in on 8, ends while still sounding on 7 (th, wh, endblend, igh, oa, ow, ou). These are hints for Mr. Scott's ear; headless testing cannot hear audio.
- Follow-up: the page was missing from the website's publish list in `.github/workflows/deploy.yml` (Mr. Scott saw "not found"); added, and CLAUDE.md now says new test pages go on that list too.
- Follow-up 2: Mr. Scott heard only the rule line from the example buttons (desktop, fiber; cause not seen from here, the live site is blocked to Claude). The page now loads the word sounds as it opens, unpacks both sound packs at their own 24 kHz rate (half the memory), waits for them before a card starts, and shows a line saying whether the word sounds loaded and, if not, the error. Tested with a slow connection: an early press waits, then plays all four parts.
- Mr. Scott's report (Dec 12): on the short vowel card the vowel sound sounds sung, and the timing is off. Measured on f1bfa47: snd:a and snd:o are held 0.44 s on one flat pitch (o at 262 Hz, well above the voice's speaking pitch of about 150 to 165 Hz in "as in"); snd:a_e and snd:o_e are the same (0.6 s, flat). snd:e, i and u fall like speech but are also held 0.36 to 0.44 s (a clipped short vowel is about 0.2 to 0.3 s). Every sound and word clip starts with no lead-in, and the card plays sound, "as in" and word back to back (about 0.19 s and 0.14 s of quiet between them; SoundRuleModal.tsx playSequence has no pause there), so it runs together. The page plays the same order and gaps as the game. Fix waits for his full list: re-record those sounds spoken, and add short pauses in playSequence.
- Headless Chrome at 1366 x 768 and 1093 x 614: 22 of 22 checks each (load, flags, play offsets, marks, reload, filters, Copy my list, re-record clears a mark, no console errors, no sideways scroll, 24 px Lexend rule text).

---

## December 12, 2026: W4-L2 closed; Mr. Scott's notes

Run by Mr. Scott. No Studio check (S-176 still running).
- Mr. Scott dropped the rule that every commit names who ran the session (removed from CLAUDE.md).
- The Mirror Shoals play check: fine, maybe a tiny bit easy; he thinks every level is a tiny bit easy. W4-L2 closed with its health as is; the balance note is on the CHECKLIST for when World 4 is complete.
- Skins wait until World 4 is complete. Music is Gemini-made (license fine), on his computer; one prompt later. New to-do: a learning card page (see and hear every rule card; mark Redo).
- S-175 built; S-176 running.

---

## December 12, 2026: W4-L3 Siren Reef stage 2 (Words sitting)

Run by Mr. Scott. Studio repo only read (f1bfa47). Opus.
- Mr. Scott's answers: Tide Mortar; roads cross; Siren heal is Claude's pick (teal ring, teal flash, no sound). Recorded in the brief, AI-STUDIO.md and the S-175 prompt (for the Studio BUILD.md).
- S-175 prewritten and tested (studio-code/S-175): oi, oy, aw, au and silent kn and wr; Siren Reef's 59 words and 23 runes (tools/studio-tests/w4l3_list.py, 0 flags); 7 of 7, mic fixtures unchanged, lint and build pass, title loads at both sizes.
- S-176 prewritten and tested (studio-code/S-176): 48 battle orders (tools/battle-orders/w4l3_orders.py, keys and choices 0 flags), 5 of 5; the prompt lists 219 word clips (docs/drafts/w4l3-word-ipa.json; vole fixed by hand), 12 order clips, snd:oi, snd:aw and 5 rule clips.
- docs/word-ipa.json: added the 409 World 4 keys the Studio's check:audio was missing (W4-L1 and W4-L2 drafts, 39 order words, snd:ow_cow).
- Skins: six starter tower skins banked in the Studio, not wired in. Music: none in the Studio repo yet; license check first. Both on the CHECKLIST.
- STATUS news for Dec 9 and 10 moved to docs/archive/STATUS-news-2026-12-10.md.

---

## December 11, 2026: Test 86, S-171 to S-174 checked

Run by Mr. Scott. Studio repo only read (ff8e643). Two sessions: Claude Code on his school computer (shell blocked by group policy; read GitHub and played the live site), then a cloud session that rechecked, built, ran the unit test and pushed this repo.
- All four passed (Test 86). Health line and file removal as written; difficultyRules.ts byte for byte; App.tsx equals the patch plus the `inBattle` line for S-173; unit test 8 of 8; lint and build pass; live Expert lock and message work.
- S-174: only four manifest entries changed; sprite append lossless (39 header bytes differ); clips clean.
- Prompt statuses set to tested; CHECKLIST and STATUS updated. W4-L2 waits on Mr. Scott's play check (stage 8), then Claude closes it.

---

## December 11, 2026: W4-L3 Siren Reef brief (stage 1)

Run by Mr. Scott. Studio repo only read (eff4008). Opus. No prompts written: stage 2 waits for the S-171 to S-174 sync.
- Map: 258 sketches. Chosen: two roads that braid across a coral reef, cross four times, then meet (coverage 0.86, shared 21%, two equal strong areas). Every sketch at 0.9 or more put one kill box back at the junction.
- Mortar, Siren and Tide Runner at the locked planned numbers. The Siren heals like the Forge Weaver (the Lab already ran it that way). Planned waves kept; one Tide Runner comes alone first in Wave 2.
- Draft health Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285, between the robot (The Mirror Shoals yardstick) and the Test Plans (too hard on Easy and Normal at the Power Plan health). Rule 3 passes (Hard 6 seeds, biggest gap 7 without Tesla; 2 seeds alone read gap 20). Kill box 8, 8, 2, 0 of 8.
- Words: moist dropped; six runes swapped (tawl, maum, clawn, bawk, loil, croin to drawk, glaut, glawp, plawk, spoit, ploin); 0 flags. aw and au accept the cot vowel. docs/WORD-PLAN.md and docs/word-plan.json changed by hand (build.py would regenerate runes).
- Order bank of 48 (docs/W4-L3-ORDERS.md), 0 flags, 12 new clips, no "gun" in reading text.
- Three questions for Mr. Scott: tower name, crossing roads, Siren heal look. Tools: tools/power-plan/step8w4l3/.

---

## December 11, 2026: Test 85, The Mirror Shoals stage 6; listening page; S-171 to S-173

Run by Mr. Scott. Studio repo only read (eff4008). Opus.
- S-166 to S-170 synced (fb4d3eb, eff4008) and all passed: 13 logic and data files equal studio-code byte for byte; unit tests 7/7, 4/4, 6/6; browser 9 of 9 at both sizes; 210 new word clips and 4 rule clips, no older clip moved.
- Traced roads score 0.91, shared 18%. Lab on the traced roads (4 seeds): Easy, Normal, Hard hold; Expert 0.30 too hard (mix 0.30 against 0.57), 0.29 scores 0.74. S-171 sets Expert 0.29 and removes `.tmp_w4l2_grid.png`. Rule 3 on Hard passes (without Tesla 95%, Flamethrower 100%, Laser 100%). Kill box 8, 8, 3, 0 of 8. Golden plans saved; earlier sets 0 moved.
- Listening page rebuilt (stage 4): 210 clips under Changed only, battle order sections for both World 4 levels. Found: Saltglass Shore's level words were never on the page; its section is there now.
- S-172 (prewritten, studio-code/S-172): difficulty down only in a battle, the win counts for the lowest difficulty used, Expert per level after a Hard win (Teacher Mode opens all; an older Expert win stays open). Unit checks 8 of 8, browser 14 of 14 at both sizes. S-173: the buttons' looks (AI Studio).
- Listening page fix: "Done, reset changes" saved a list that hid the new clips (Mr. Scott saw 0 changed); a rebuilt page now replaces an older saved list.
- Mr. Scott's listening check: four wrong, all ou runes (bround, clouch, houn, snoun). S-174 re-records them (ou as in cow, hint spellings). AI Studio time ran out during S-171; S-171 to S-174 run Dec 12.
- Tools: `orderwords.mts`, `s172_difficulty.py`, build.py extra sections, `BUILT=1` and `stage6.sh` in step8w4l2. Older STATUS news moved to `docs/archive/STATUS-news-2026-12-08.md`.

---

## December 11, 2026: difficulty button, Expert lock, skins; workflow review closed

Run by Mr. Scott (his son's skin idea included). Studio repo only read (c5ed3b8). No prompts written.
- Test 84 (code reading): a mid-battle difficulty switch lets an Easy play earn the Expert badge. Mr. Scott chose: down only in a battle, win counts for the lowest difficulty used.
- Mr. Scott's idea: Expert locked per level until Hard is won. Decided as described (Easy, Normal, Hard open; Teacher Mode opens all).
- Skins (his son): yes. Visible shop, separate credit earned by winning levels (by difficulty and by share of words read right), rare skins for hard feats. Claude advised against loot crates (the mechanic can put off a principal, parent or IT reviewer, and a bad draw punishes effort); Mr. Scott agreed.
- Workflow review closed: no sync trial, no direct delivery ("the time saving is not worth the risk"). CLAUDE.md is unchanged.
- Order: The Mirror Shoals first; the button fix and Expert lock are written against the build that has W4-L2 in it.
- Decisions added to `AI-STUDIO.md`; the next prompt that follows them tells AI Studio to add them to its BUILD.md.

---

## December 11, 2026: W4-L2 The Mirror Shoals prewrite (stage 2) and the W4-L2 art list

Run by Mr. Scott. Studio repo only read (c5ed3b8; all code written on a scratch copy). Opus.
- S-166 (studio-code/S-166): vowel teams igh, oa, ow, ou (rule cards, speech, tile sounds, sound cards, voice checks, lock colors, Spanish tips) and W4-L2 with 59 words and 22 runes from `tools/studio-tests/w4l2_list.py` (0 flags; IPA in `docs/drafts/w4l2-word-ipa.json`). Each word carries vowelSound; ow words say o_e (8) or ow_cow (7); a final se says s. New sound key ow_cow. Mic fixtures (all four sets) score identically before and after. One tap choice changed (tet sounded like a blocked word; now tat).
- S-167 (studio-code/S-167): 48 battle orders (`tools/battle-orders/w4l2_orders.py`, 0 flags; boat's other choices now ship and dock). Clip list: 197 word clips, 12 order clips, snd:ow_cow, 4 rule clips.
- S-168: AI Studio paints and traces the map (no prewritten code). Pool and island buildable (Mr. Scott).
- S-169 (studio-code/S-169): Laser Turret, Mirror Crab, Deep Lurker at the planned numbers; shared `laserCannotHurt()` in level1.ts used by the engine and the Lab; beam drawn in code (pink to orange, thicker per step). Intel card body says "sea beast" like the Reef Crab card. Sprites point at stand-ins in the edit file; AI Studio swaps in the banked art.
- S-170 (studio-code/S-170): waves_final.json, start 580, draft health 0.25 / 0.33 / 0.285 / 0.30.
- Tests: lint and build pass with all five; s166 7/7, s167 4/4, s169_170 6/6; skip rule 1,270 vs 577 laser damage in one battle (`tools/studio-tests/w4l2/skip_check.sh`); browser `s169_mirror.py` 9 of 9 at 1366 x 768 and 1093 x 614 (Laser in the bar, beam on the Reef Crab only and heats up, Intel cards, console clean); golden plans 0 moved on the W4-L1, W3-L4/W3-L6 and W3-L5 sets (the old 8eddb92 set moves only on W3-L5, retuned since).
- Lab on the real code with the brief's sketched map: Easy 1.73 (73% random wins), Normal 1.39 (52), Hard 0.81 (9), Expert 0.49 (5); brief 1.69 (72), 1.45 (46), 0.97 (12), 0.69 (4). The gap on Hard and Expert is the word list rolling differently (with the brief's word file: Hard 0.95, Expert 0.58). Numbers for the tower and creatures are identical. Draft until the traced roads.
- `docs/ART-LIST-W4.md` written: W4-L2 map painting (layout from the brief), Laser Turret, Mirror Crab, Deep Lurker, with art requests and checks.
- Tools: `tools/studio-tests/w4l2/` (patch scripts, `mkedits_all.py`, `skip_check.sh`), `tools/studio-tests/s169_mirror.py`.

---

## December 11, 2026: W4-L2 The Mirror Shoals brief (stage 1)

Run by Mr. Scott. Studio repo only read (c5ed3b8; scratch copy only). Opus.
- Brief `docs/BRIEF-W4-L2.md`, map sketch `docs/W4-L2-map-sketch.png`, orders `docs/W4-L2-ORDERS.md` (0 flags), DESIGN.md section 19 (ow two sounds, ow_cow, order names for the new creatures). Tools and results `tools/power-plan/step8w4l2/`.
- Map: 138 two-road sketches. Late joins scored 0.51 to 0.65; long shared roads bring back the single junction. Chosen: roads meet at the top of the Mirror Pool, split round it, meet again (0.93, shared 20%). Every sketch still had one strongest area.
- Laser: in the planned Lab a laser could lock onto a Mirror Crab (laser resist 1) and do nothing; `patch_laser.py` makes lasers skip such creatures. Deep Lurker fire resist tried and dropped (Laser share did not move).
- Waves: planned waves failed rule 3 on Hard (no Tesla 20 vs control 80). v2 (Gale Wraiths, Rime Hounds) moved it to the Flamethrower (50 vs 90). v3 (Crag Trolls) passes: no Flamethrower 70, no Tesla 80, no Rail 70 vs control 80; Expert best plan wins without each.
- Health: the robot alone matches Saltglass Shore at 0.30, 0.36, 0.305, 0.32, but there the Test Plans lose much more than on Saltglass Shore; at 0.22, 0.30, 0.26, 0.27 a Harpoon-only plan wins Hard and Expert. Draft between: 0.25, 0.33, 0.285, 0.30.
- Kill box test plan (World 4 level 2 of 5): 8/8, 8/8, 0/8, 0/8 at every health tried, as on Saltglass Shore.
- Questions for Mr. Scott: Laser skip or bounce, pool island buildable, both rifts from Wave 1.
- Mr. Scott answered the same day: Laser skips Mirror Crabs and the crab's intel card explains why; towers on the pool island; both rifts from Wave 1. Recorded in the brief and AI-STUDIO.md.

---

## December 11, 2026: test pages rebuilt; Spanish review page added

Run by Mr. Scott. Studio repo only read (c5ed3b8). Same session as Test 83.
- `mic-test.html` rebuilt from c5ed3b8 (was 8eddb92, Dec 7): Saltglass Shore and the vowel team rules are in. Listening page baseline reset (his listening check passed). `progress.json` and `progress.html` rewritten for the Studio build (17 of 41 levels, 173 sessions so far, about 88 to 121 left; the split across finished rows is approximate).
- New `spanish-review.html` (Mr. Scott asked): all 644 Spanish lines in the game with a "Better version" box per line and Copy my notes; 162 lines tagged New since the Dec 6 sheet. Build: run `tools/spanish-review/dump.mts` on a Studio clone, then `python3 -I tools/spanish-review/build_page.py DUMP.json BUILD_ID`. Current dump saved as `docs/spanish-review/spanish-lines-c5ed3b8.json`. Added to the deploy file list and to `test-links.html`. Rebuild it after any sync that adds Spanish.
- All pages open in headless Chrome with no errors. The live site and the speech checker cannot be reached from the test computer.

---

## December 11, 2026: Mr. Scott's Saltglass Shore kill box note

Run by Mr. Scott. No Studio change. Same session as Test 83.
- Mr. Scott on Expert: kill box at the junction (Golem, Spike Pit, three Rails, two Flamethrowers, all fully upgraded) won Saltglass Shore, lost on the third bonus wave. Level 1 of 5 for the World 4 kill box check. He holds off on any change.
- He asked whether the robot can place towers anywhere. It cannot: `samplePlacementSpots` in `src/balance/bot.ts` takes spots 50, 82, 118 and 156 px from the road on both sides, ranks them by road covered and keeps 40 to 60. The gap between him and the robot is upgrading (few towers, fully upgraded) more than placement. Later job, only if he asks: teach the robot that style.
- Time saved by direct delivery, estimated from commit times: about 30 to 45 minutes of his AI Studio time and a quarter to a third of the Claude work per level. Still his decision; no rule changed.

---

## December 11, 2026: Saltglass Shore (W4-L1) closed, stage 9

Run by Mr. Scott. Studio repo only read (c5ed3b8). Sonnet.
- S-165 checked: `src/data/level1.ts` differs from 65171d5 by the one health line only (Easy 0.11, Normal 0.245, Hard 0.285, Expert 0.265); BUILD.md and the session log changed as asked. Passed.
- Mr. Scott: S-165 synced; listening check and play check both fine ("everything felt good"). His message did not include a Wrong list or three play lines, so none were recorded.
- Golden plans saved on c5ed3b8 (`tools/studio-tests/golden_c5ed3b8_w4l1.json`, 8 plans): Easy 13/20 best (100% Anchor) and 20/20 p90; Normal 20/20, 20/20; Hard 20/20, 12/20; Expert 20/20, 0/20. Easy's best plan wins fewer rolls than its p90 plan; it keeps full Anchor, so watch only.
- Not run: 16-seed rule 3, Golem killbox check (left until students play). Level marked closed in CHECKLIST and STATUS.

---

## December 10, 2026: workflow review; Test 83, Saltglass Shore stage 6

Run by Mr. Scott. Studio repo only read (65171d5).
- Workflow review (asked by the session runner): Claude prewrites nearly all code (5 of 6 W4-L1 prompts); 14 of the last 20 tests say "equals studio-code byte for byte"; the problems that mattered came from play and from the robot before the build. Proposal: test on a throwaway copy whether AI Studio keeps a change Claude makes on GitHub; if yes Claude delivers code directly, if no GitHub becomes the game's home and AI Studio makes art and sound only. Needs Mr. Scott to reverse the Nov 27 "Claude never changes the Studio repo" rule. Smaller: short tests, rougher balance until play, Sonnet for routine work, less paperwork. No rule changed yet.
- Test 83: S-159 to S-164 passed. Reference built from e11ea87 plus the studio-code patches; 15 files identical. `s161_164_shore.py` 17 of 17 at both sizes. Traced map score 0.96 (the scorer run on the real level, no setup step). Health retune on 2 seeds: Normal 0.245, Hard 0.285, Expert 0.265; Easy holds. Best plans win without the Flamethrower and without the Rail. Test Plans at the new health: Kill box 8/8, 8/8, 0/8, 0/8.
- S-165 written (one line). Listening page rebuilt with `NEW_AS_CHANGED=1` and a Saltglass Shore order words section.
- Not done: 4-seed and 16-seed runs and golden plans (left for the close, after the play check, in line with "rougher balance until play").
- The Studio's `check:audio` prints 199 "extra key not in docs/word-ipa.json" lines for the new clips (Test 83 problem 4).

## December 10, 2026: W4-L1 stage 2 prewrite (S-159 to S-164)

Run by Mr. Scott. Studio repo only read (e11ea87; scratch copies only). Opus.
- Scratch at e11ea87; each prompt applied by a script in `tools/power-plan/step8w4/stage2/` and committed in the scratch; edit files made with `make_edits.py`; the whole chain applied to a clean e11ea87 equals the scratch byte for byte (S-163 and S-164 apply before or after S-162).
- S-159: word list `tools/studio-tests/w4l1_list.py` (0 flags; speak's choice speck changed to spoke after the classroom-safe check; paint split into p ai n t, so no new sound clips). Team words want their long vowel from the pattern; a rune read with Azure's wrong vowel now misses (passed before). Mic fixtures identical.
- S-160: keys and choices for the 48 orders (0 flags); 27 order clips.
- S-161: golden plans identical before and after on all three saved sets.
- S-162: AI Studio traces; the scratch used the brief's sketched roads as a stand-in (`p162_standin.py`).
- S-163: brief patches folded in with fixed numbers; Firestorm desc changed (no burn exists anywhere); lock bonus and Forge pay scaled for World 4; Power Plan spot checks: W5-L2 Hard 96/82 to 95/84, planned W4-L1 Expert 96/73 to 100/80.
- S-164: real level equals the brief's setup on the current Lab; Expert at 0.265 scored 0.46 (target 0.79), 0.25 scores 0.84, so the draft is 0.25. Easy 1.54, Normal 1.23, Hard 0.70.
- Browser `s161_164_shore.py` 17 of 17 at both sizes. Golden plans unchanged with every prompt in.
- Not pushed yet: waiting for Mr. Scott's go-ahead (he said no pushes until he says so).

## December 10, 2026: Test 82, AI Studio's Balance Lab fixes; W4-L1 art check

Run by Mr. Scott. Studio repo only read (bc558cd). Opus.
- AI Studio's Lab fix (bc558cd) checked on W2-L4, W3-L6 (and W3-L4, W3-L5 plan lists) and the planned W4-L1: Flamethrower air fixed; Flak and Flamethrower added to the lists by hand; six World 3 INTEL entries added. Not done: Reef Crab and Gull Swarm INTEL, the missing-INTEL warning, lists built from stats (go into S-163).
- W2-L4 did not move. W3-L6 Test Plans moved (Build only now wins Normal and half of Hard; watch only). W3-L6 main Lab within noise. W4-L1 Power Plan: Normal easier, Expert a little harder.
- W4-L1 art: missing at the first check; it synced at 10:58 (Studio e11ea87). Checked at 12:05: all four pieces fit the brief.
- Mr. Scott's W4-L1 answers recorded: keep Reef Crab, keep the Harpoon pin, keep the rift B warning in a recorded human-sounding voice (never a robot voice).
- Not pushed: Mr. Scott said no pushes until he says so.

---

## December 10, 2026: W4-L1 Saltglass Shore brief (stage 1)

Run by Mr. Scott. Studio repo only read (a0c78c9). Opus.
- Scratch Lab taught two rift openings (`tools/power-plan/step8w4/patch_multi.py`): `extraPathsUv`, each wave group's opening, nearest-road placement, robot spots on every road. Closest call per wave recorded. World 4+ levels run the Power Plan rules.
- Two-road map scorer calibrated on Stormspire Keep (0.94, same as its brief). 24 sketches; picked S1: coverage 0.94, roads 1,935 and 1,954 px, join at 42%, longest straight 12%.
- Two roads against one road at the same health: not harder (Normal mix 0.16 against 0.07; same Wave 4 flier losses). No power cut.
- The robot never tried the Harpoon: it ignored air bonuses when scoring towers against fliers (`patch_robot.py`). Harpoon gets fliers first and a 1.5 second pin (`patch_pin.py`); it then shows up in some best plans (2 to 8% of damage on Hard and Expert).
- Planned waves: almost every random plan lost to gull flocks and Wyverns in Wave 4. Flocks trimmed (24% to 18% fliers). Draft health Easy 0.11, Normal 0.23, Hard 0.265, Expert 0.265 against Stormspire Keep's mix scores. Rule 3 on 2 seeds passes (Hard gaps 0; Expert best plan wins without Rail or Harpoon). Normal best plans lean on the Rail (75 to 86%).
- Order bank of 48, 0 flags (`docs/W4-L1-ORDERS.md`); "crab" fails the classroom-safe check, so orders say "the beast".
- Brief: `docs/BRIEF-W4-L1.md`, map picture `docs/W4-L1-map-sketch.png`. Three questions for Mr. Scott.
- Note for the next scratch: the robot try counter is one added line in `bot.ts` addTower (`globalThis.__tries`), used with `TRIES=1`.

---

## December 10, 2026: Test 81, S-157 and S-158 tested; World 3 closed

Run by Mr. Scott. Studio repo only read (a0c78c9).
- S-157 and S-158 passed (Test 81): only the named lines and files changed; new sprite 512 x 512, 106 KB, clean cut-out; titles THORNKING, IRON WARDEN, FROSTFANG WYRM in their colors at both sizes; drawn heights as listed.
- Golden plans: W3-L5 set 0 moved; new set for W3-L4 and W3-L6 saved (`golden_a0c78c9_w3l4_w3l6.json`).
- Mistveil Gorge: word list matches (0 problems), hints right at both sizes, listening page done (Mr. Scott). Closed.
- Stormspire Keep closed (stage 9). World 3 is done.
- Kill cap browser test misses 2 of 40 on both the old and new builds (test timing). Noted as a tool fix.
- Next: World 4 Level 1 brief (Opus).

---

## December 10, 2026: S-156 checked; S-157 Wyrm sprite

Run by Mr. Scott. Studio repo only read (91ffe26).
- S-156 passed: level1.ts equals da2a8ca except the two comment lines; the ten Leda_s150_tmp WAVs are gone; BUILD.md has the line.
- Mr. Scott (play check in progress): the Wyrm is underwhelming and looks like a seahorse. Cause: the ART-LIST request asked for a long serpent body in a curve.
- S-157 written (look only): new sprite as a heavy four-legged ice dragon, wide raised wings, straight tail; size 1.6 to 1.8 (Thornking 1.5, Iron Warden 1.65). Checked that creature size is used only for drawing in the engine and not at all in src/balance/.
- Mr. Scott (same session): the health bar says Thorn King. Cause: CanvasBattleEngine.ts sets bossTitle to IRON WARDEN or else THORNKING. Also found: the Wyrm is not in the drawH list, so it draws at the default 58 (size in level1.ts only sizes the Frost Ward ring). S-157 rewritten (sprite, title from cfg.name, drawH 144; level1.ts untouched). S-158 added: Mist Stalker 74, Avalanche Ram 84, Storm Hawk 60, Ice Gargoyle 88, Frost Witch 90 (art list heights; Mist Stalker a little over the Rime Hound's 72).
- Mr. Scott: Stormspire Keep play check passed (good for now; may change across the board once students play), mic TV check ok, old Stonewatch Pass and Skyreach Bridge checks covered. Checklist ticked.
- Next: Mr. Scott runs S-157 and S-158 and syncs; Claude tests both and closes W3-L6.

---

## December 10, 2026: Test 80, S-149 to S-155 tested; Stormspire Keep health final

Run by Mr. Scott. Studio repo only read (c2dbbf3, then da2a8ca once S-155 reached GitHub; scratch copies only).
- At the start S-155 was not on GitHub yet; Mr. Scott pushed it during the session. server.ts equals c2dbbf3 plus the edit; the relay answers a sentence post.
- File comparison: 7f01bb1 plus all prewritten code rebuilt with `tools/power-plan/round3/apply_edits.py` and compared with the sync. Only S-151's map lines, the sprites map entry, AI Studio's looks in the engine and its own App, Settings and Seal screen code differ.
- Unit tests pass (the S-152 and S-152B "nothing else changed" checks cannot run once both prompts are in; noted in the tests README).
- Road: coverage 0.99, 2,158 px, straight 24% (`tools/power-plan/step7/mapcand.ts` with `base: w3-l6`). Overlay saved in docs/balance-sweeps.
- New `tools/studio-tests/s153_seal.py` (54 of 54 at both sizes). A battle order is also due before Wave 7 and comes first, so the script answers it before looking for the Seal card. The read-aloud path runs with routed `/health` and `/passage` and Chrome's fake microphone.
- Lab on the traced road: `score8.mts` with `ROOT=<studio> MAP=built` and waves `built`. One seed alone read Hard far too hard (0.35); 4 seeds gave 0.75. Draft health stands. Rule 3 on 16 seeds (`rule3.sh`): Hard 89 / 93 / 79, Expert 100 / 100 / 100. Landing at 0.8 (`l80.sh`, scratch copy): 94 / 75, no help. Normal 0.315: no better.
- Listening page: `build.py` now takes an extra words file (order and Seal words get their own section) and `NEW_AS_CHANGED=1`. 20 words show as changed (10 new, 5 Silver Crown order words, 5 earlier re-cuts; the old baseline is kept).
- S-156 written (comment, BUILD.md line, delete ten temporary WAVs). No health prompt needed.
- Not done: golden plan replay (sim.ts and every built level are byte-identical to the tested set, so it was skipped).
- Next: Mr. Scott's play check; then close W3-L6 and start the W4-L1 brief (Opus).

---

## December 10, 2026: Test 79, Seal checker fix S-155

Run by Mr. Scott. Studio repo only read (c2dbbf3, scratch copies only).
- Mr. Scott ran S-149 to S-154 and reported "The checker is not answering" on the Seal.
- Cause: `server.ts` (the preview's relay) has `/api/speech/health` and `/api/speech/check` and no `/api/speech/passage`; a sentence post got 404. Reproduced by running the relay.
- S-155 prewritten (studio-code/S-155, 1 edit to server.ts): lint passes; before 404, after the route answers.
- Not done: the full test of S-149 to S-154, the traced road, final health, the listening page.

---

## December 10, 2026: Test 78 (S-148 passed), Stormspire Keep prompts S-149 to S-154 prewritten

Run by Mr. Scott. Studio repo only read (7f01bb1, scratch copies only).
- S-148: files equal studio-code plus AI Studio's card; `SYNCED=1 s148_limit.py` 26 of 26 and `s121_check.py` 41 of 41 at both sizes; W3-L5 golden plans 0 moved. No problems. `s148_limit.py`'s panel finder widened (AI Studio changed the wrapper class); new `s148_card.py`.
- Mr. Scott answered the last brief question: keep Frost Breath.
- Stage 2 for Stormspire Keep. Scratch work copy `/home/claude/work` (git, one commit per prompt); scripts in `tools/power-plan/step8/` (`s152_data.py` and `s152_engine.py` take PART A or B, `s152_sim.py`, `s153_engine.py`, `mk_edits.sh`, `setup8.mts`, `score8.mts`, `run4.sh`).
- S-149 (order bank of 47, `riftSeal.ts`). Two reused Silver Crown orders named a bridge (34, 41); swapped for 27 and 38. `docs/W3-ORDERS-AND-SEAL.md` updated. 10 new sounds added to `docs/word-ipa.json`.
- The brief's S-152 was split: S-152 Flamethrower (34 edits) and S-152B Frost Witch and Wyrm (30 edits). The Wyrm's numbers sit in one `FROSTFANG_RULES` block read by the engine and the Lab. One engine helper `isFlying()` replaces 16 direct checks.
- S-153: a helper session wrote the read-aloud reader (`sealReading.ts`, 18 of 18). The Seal gate in the engine moved here from S-149 so the game never waits for a screen that is not built.
- S-154: draft waves and health, placed after the level entry so S-151's map lines do not clash. Lab on the real code and sketched road matches the brief within a few points.
- Not done: the 16-seed rule 3 check (it needs the traced road).
- Next: Mr. Scott runs the three sittings; Sonnet tests them and sets final health.

---

## December 10, 2026 (Opus): Test 77 (S-147 passed), crystal limit S-148, Stormspire Keep brief

Run by Mr. Scott. Studio repo only read (c5b1b93, scratch copies only).
- S-147: noiseFloor.ts and speech.ts equal studio-code byte for byte; `s147_endpoint.mts` matches the README table 13 of 13; `s121_check.py` 41 of 41 at both sizes; lint and build pass.
- Mr. Scott's new decision mid-session: crystal limit of 1,000 (rules in AI-STUDIO.md and studio-code/S-148/README.md). Lab peak check on all 16 levels and 4 difficulties (`tools/power-plan/step7/peak.mts`, `peak_all.sh`): Normal, Hard, Expert never reach 1,000 (highest 863; levels starting at 440 top out at 732). Easy: best plans pass 1,000 on W1-L1, W1-L2, W1-L3, W3-L4 late in the level from kills and wave bonuses; with the limit on, no plan was ever stopped from reading and every Lab number is identical. S-148 prewritten: crystalLimit.ts, 5 App edits, 1 engine edit (cached buy check), 4 Lab edits; 9 of 9 unit checks, `s148_limit.py` 24 of 24 at both sizes.
- Stormspire Keep brief (docs/BRIEF-W3-L6.md, tools in tools/power-plan/step7/): K5 map; Lab versions of Frost Ward, fire melting it, Frost Breath with swoop, torn wing, Witch calls and a final-wave-only boss (`patch_sim.py`). The planned 2,200 flying boss could not be tuned and made the Rail a must-have (Hard 0 vs 100 without it); with the boss removed there was no gap, so the boss was the cause. Landing at 3/4 health plus the swoop fixed it. Flier share cut from about 49% to 16% after random plans kept losing to flocks. Draft health Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22; 8-seed rule 3 with the limit on: Flamethrower gap 0, Rail gap 10 on Hard, Expert passes. Seal text "at the gate"; order bank 47; 0 flags; 10 new clips.
- Scratch bot.ts used for `diag_random.mts` and `peak.mts` adds `randomPlansEvaluated` to runBalanceBot's return (sed on the line `evaluatedCount: allEvaluated.length,`).
- Next: Mr. Scott runs S-148 and answers three questions; Sonnet tests S-148 and prewrites S-149 to S-154.

---

## December 10, 2026 (Opus): Test 76, S-145 synced; The Silver Crown closed

Run by Mr. Scott. Studio repo only read (169eaa7, scratch copies only).
- Mr. Scott's starting message asked to check the trace and prewrite S-144 to S-146; that was done last session (Tests 74 and 75). This session tested S-145, which he had run and synced.
- S-145: level1.ts equals 4a2a72c plus the two edits byte for byte; only W3-L5 waves and health changed across 16 levels; waves spawn as planned; `s144_flak.py` 9 of 9 and `s146_orders.py` 13 of 13 at both sizes; lint and build pass.
- Golden plans saved for W3-L5 (`tools/studio-tests/golden_169eaa7_w3l5.json`).
- Mr. Scott's play: felt ok; Flak helped but is hard to see among Rail explosions; battle order cards fine. W3-L5 closed (stage 9). Leftovers: "scrape" click, 10 mic words.
- Later: Mr. Scott found no click in "scrape" and no checker errors on the mic, and timed mic results: 2 to 3 s with the TV off, 3 to 5 s with it on. Cause: TV noise above the fixed end-of-speech line (0.013) keeps the mic open to the 4.2 s cap. S-147 prewritten (studio-code/S-147, new `tools/studio-tests/s147_endpoint.mts` drives the real SpeechVerifier with a fake mic): quiet rooms identical, TV cases drop from 4.2 s to 1.6 s.
- Next: Mr. Scott runs S-147; then the Stormspire Keep brief (Opus).

---

## December 10, 2026 (Opus): Test 75, S-143, S-144 and S-146 synced; S-145 rechecked

Run by Mr. Scott. Studio repo only read (4a2a72c, scratch copies only).
- S-143 (5f7a76a): traced road on the painted road, coverage 0.99, longest straight 25%, no-build shapes right, Locks corner clear; W3-L6 keeps Mistveil's road and picture.
- S-144 and S-146 (4a2a72c): every prewritten file equals studio-code byte for byte; 13 of 13 and 10 of 10 unit checks; Lab and Power Plan numbers as predicted; browser checks 9 of 9 (Flak) and 13 of 13 (battle orders, new `tools/studio-tests/s146_orders.py`) at both sizes.
- S-145 rechecked on the traced road: Hard 0.27 to 0.275 (0.27 scored 0.924 against Mistveil's 0.838); Easy, Normal and Expert hold. Rule 3 passes on 16 seeds. studio-code/S-145 and the prompt updated; status ready.
- Small notes: "scrape" clip tail 1 dB loud; battle order cards do not pause a wave that starts on its own; Locks bar covers far grass on the small screen.

---

## December 10, 2026 (Opus): S-143 sync check; S-144, S-145 and S-146 prewritten

Run by Mr. Scott. Studio repo only read (e7e0fa2, scratch copies only).
- S-143: Mr. Scott ran it and synced, but GitHub still ends at e7e0fa2 (checked twice). The trace check could not run. Test 74.
- S-144 (studio-code/S-144, 11 files): Flak Cannon (air only, burst hurts fliers only, Seeker Flak one target), Storm Hawk, Ice Gargoyle, Storm Flak "Opens in World 4" lock in the popup and engine. Lab: locked specialties honored on real levels, Seeker Flak single target, robot reads built tower behavior, Power Plan keeps its locked tower order. 13 of 13 engine checks, 9 of 9 headless at both sizes, real-level Lab results identical.
- S-145 (studio-code/S-145): the brief's waves and health Easy 0.235, Normal 0.41, Hard 0.27, Expert 0.265 on the sketched road (Expert down from 0.275 after S-144's Lab fixes). Rule 3 passes. On hold until the trace is checked.
- S-146 (studio-code/S-146): battle orders. 48 orders with a "tap the missing word" check (Claude's design, DESIGN.md), Lab gap rule and pay, 10 of 10 checks. 8 new clip sounds added to docs/word-ipa.json. New Spanish lines: docs/spanish-review/New lines Dec 10.md.
- Next: Mr. Scott syncs S-143 again, runs S-144 and S-146 (Sync now). Claude checks the trace and S-145's health, then S-145 runs.

## December 9, 2026 (Opus): Power Plan step 6 starts, W3-L5 The Silver Crown brief

Run by Mr. Scott. Studio repo only read (e7e0fa2, scratch copies only).
- Mr. Scott's Expert play after S-142: W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good. Step 5 closed; health stays.
- Map: scored 14 candidate roads with the step 1b measure. Pick: summit fortress, three-terrace switchback, 2,153 px at 1400 wide, coverage 0.95, longest straight 23%. Spirals near 3,000 px scored 0.5 to 0.8; a plain serpentine had a 35% straight run.
- Waves on the robot with the planned Flak (Storm Flak held back for World 4), Storm Hawk and Ice Gargoyle. Draft 1 (32% fliers) left the Flak unused; draft 2 (49% fliers) puts it in 4 of 8 best plans. Health set so random-plan wins sit just under Mistveil Gorge. Rule 3 on 16 seeds passes for Flak and Rail on Hard; Expert best plan wins without either. Watch: Tesla does about half the damage.
- Found by reading the code (Test 73 problem 1): W3-L5 and W3-L6 draw the Skyreach Bridge picture over Mistveil Gorge's road since S-135. S-143 fixes both (lint checked on a scratch copy for the W3-L6 lines).
- Wrote docs/BRIEF-W3-L5.md, S-143 (map prompt), tools/power-plan/step6/. Updated STATUS, CHECKLIST, POWER-PLAN, AI-STUDIO decisions, STUDIO-TESTS.
- Mr. Scott answered: keep the Wave 7 hawk finale; build battle orders with W3-L5 as written (S-146).
- Next: Mr. Scott runs S-143 (sync now); Sonnet checks the trace and prewrites S-144, S-145 and S-146.

## December 9, 2026 (Opus): Test 72 (S-142)

Run by Mr. Scott. Studio repo only read (e7e0fa2).
- S-142 passed every CLAUDE TESTS AFTER item: level1.ts and plannedLevels.ts equal b21e770 plus the edits byte for byte; diffD.mts prints nothing; W6-L1 and W5-L2 Hard control hashes match; Piercing Rail card says 3 and the engine reads pierceCount 3; lint and build pass.
- Level 1 play-through (`s90_92_report.py`): 46 of 46 at 1093 x 614, 44 of 45 at 1366 x 768 (the known Golem total script quirk). Console clean apart from the known test-computer messages.
- No new problems. Report: Test 72 in docs/STUDIO-TESTS.md.
- Next: Mr. Scott plays W1-L5, W2-L4 and W3-L4 on Expert; Opus starts Power Plan step 6.

## December 9, 2026 (Opus): Power Plan step 5 (S-142)

Run by Mr. Scott. Studio repo only read (b21e770, scratch copies only).
- Found the exact numbers the Lab cuts with fix D: 10 damage numbers on Archer, Ember, Tesla and Rail, plus Piercing Rail pierce 4 to 3. Put them in the game's DEFENDERS (rounded to 0.1) and made the Power Plan stop cutting built towers, so D is counted once. Power Plan numbers move at most 0.17%; W4-L5 and W5-L1 Hard rule 3 calls unchanged.
- Retuned all 64 World 1 to 3 cells with the fix round 4 score on 4 seeds. 63 of 64 within 0.06; W3-L1 Expert sits on a cliff (0.196). W2-L3 Easy set by hand to 0.245.
- Lint and build pass; edits rebuild the tested files exactly; Level 1 play-through 45 of 46 at both sizes, the same as unchanged b21e770 (Golem total check).
- studio-code/S-142, prompt S-142, report docs/balance-sweeps/2026-12-09-step5-retune.md, tools tools/power-plan/step5/. ROSTER tower rows updated.
- Next: Mr. Scott runs S-142 and syncs; Sonnet tests; Mr. Scott plays W1-L5, W2-L4 and W3-L4 on Expert.

## December 9, 2026 (Opus): Power Plan game-feel decisions and the lock

Run by Mr. Scott. Studio repo only read (b21e770).
- Mr. Scott decided: Piercing Rail stays open from W2-L2 (no World 4 reward, no retune for it); reward upgrades as planned (specialty A of each new tower opens at the next world's Level 1); no breather waves.
- Claude decided: W4-L1's first two waves come from one opening each, then both (test in the W4-L1 brief). Found while locking: the real game still has the old long-range damage and Piercing Rail pierce 4, while the Lab's Worlds 4 to 8 numbers assume fix D and pierce 3. Step 5 puts both into the game and retunes World 1 to 3 health to play as hard as now.
- Locked: POWER-PLAN.md "Locked plan" section; Locked tab in docs/power-plan.xlsx (W4-L1 reward list no longer has Piercing Rail); power_plan.py and build_sheet.py match; AI-STUDIO.md decisions list; CHECKLIST step 2 stale items closed, steps 3 and 4 checked. The next prompt that reaches AI Studio adds the decisions to its BUILD.md.
- Next: step 5 (Opus).

## December 9, 2026 (Sonnet, then Fable): Claude in Chrome trial; Test 71 (S-139, S-140, S-141, S-138 speed)

Run by Mr. Scott, on his son's Claude account. Studio repo only read (b21e770).
- **Trial asked for:** use Claude in Chrome to run one ready prompt in AI Studio, sync it, test it, and say whether this can replace pasting.
- **What it took to connect:** a cloud chat cannot reach a browser. It needs a session in the Claude Desktop app set to run on this computer (any folder), plus the Claude in Chrome extension (the one from claude.ai/chrome, made by Anthropic) installed in the Chrome profile that owns the AI Studio apps and signed in to the same Claude account as the Desktop app. The Google account in that profile stays Mr. Scott's. Claude works only in tabs it opens itself, and it will not accept terms or permission boxes (the game preview's microphone box stays up; it blocks nothing).
- **What ran:** the local session opened aistudio.google.com/apps, opened "Gemini Version: Rift Runner" (left "Rift Runner Speech Sync" alone), sent "Run S-139" and waited 56 seconds. Gemini answered that S-139, S-140 and S-141 were already built. The sync button read "in sync" and "No changes to save". About 1 minute in all.
- **Verdict:** it connects, but it is dropped. No real build and no sync click were exercised. Watch: the Return key did not send at first and the session clicked send again, which on a real prompt could run it twice. Mr. Scott then dropped the idea: it does not save his time or let Claude work without him.
- **Test 71:** S-139, S-140 and S-141 passed on b21e770; S-138 passed its speed test. Report in docs/STUDIO-TESTS.md. New scripts `s139_140_killcap.py` and `s141_panel_check.py`; `s90_92_report.py` closes the new tip.
- An earlier chat today ("S-139/140/141 testing") was started by mistake and did nothing; this session did the test.
- Next: Power Plan game-feel decisions and the lock (Opus).

## December 9, 2026 (Opus): Power Plan after fix round 4 (S-141)

Run by Mr. Scott. AI Studio was out for the night, so this was Claude-only work. Studio repo only read (897dc1a, S-139 applied on a scratch copy).
- Checked that the helpers' x0.85 runs equal the S-139 code (same result hash), so their tuned health carries over.
- Leftovers: World 4's planned levels had no Sentinel Lens (W4-L5 thin; fixed by adding it). W5-L2 Lava Drake x0.6, W7-L1 Gunship x0.5 (Gun Drone cuts and holding the Airship back did not work), W8-L4 Prism Drake x0.35. W6-L2 passes on 16 seeds.
- Retuned the changed cells; every Hard cell passes rule 3 and every Expert cell 100. Lint and build pass; edits rebuild the tested files exactly.
- studio-code/S-141, prompt S-141, report docs/balance-sweeps/2026-12-09-power-plan-after-round4.md, tools and results in tools/power-plan/round4/.
- Next: Mr. Scott runs S-139, S-140, then S-141; Sonnet tests.
- Later the same session: Mr. Scott played World 3 Expert on the build with S-139 and S-140 in. The Golem, Spike Pit and Rail killbox won with two Rails, Anchor 20 of 20; the kill gauge fills fast. He decided to leave the killbox alone, build World 4, then check whether it wins every level (if so, weaker Golem, maybe no regeneration). Recorded in AI-STUDIO.md, STATUS and CHECKLIST.

## December 8, 2026 (Opus, same session): fix round 4 written (S-139, S-140)

Run by Mr. Scott.
- Collected the five helper worlds and the Worlds 2 and 3 runs. Rail factor x0.85 (World 5 needs it; Worlds 6 to 8 do not care).
- Test 70 (son coasted on kill crystals) led to the kill cap now. Mr. Scott: cap and Rail cut together, one retune; option 1 with a speedometer gauge on the left and a one-time tip; cap by world (40, then 46, 53, 61, 70, 80).
- Retuned all 64 World 1 to 3 cells with a mixed score (random-plan wins plus good plan), holdout on new seeds, 12 cells redone on four seeds.
- Reading share at the new health: 69 to 80%; no-reading play loses everywhere checked.
- studio-code/S-139 (18 + 3 + 7 + 1 edits, lint and build pass, 46 of 46 Level 1 checks). Prompts S-139 (numbers) and S-140 (gauge and tip). Report docs/balance-sweeps/2026-12-08-fix-round-4.md.
- Next: Mr. Scott runs S-139 and S-140; Sonnet tests them.

## December 8, 2026 (Opus): fix round 4 started, Rail damage cut

- Mr. Scott ran this session. Studio repo only read (897dc1a, S-138 synced).
- Mr. Scott asked about setting the robot's best plans to 70 to 75% wins to make up for its weaker play. Claude advised against it for now (Normal students play worse than the robot; the robot's gap to strong players is about 10 to 15 Anchor points on Expert; changing two things at once hides which one worked). Mr. Scott: try the Rail damage cut alone. Possible later: an Expert-only margin if strong play still wins with no loss after the cut.
- Tools: tools/power-plan/round4/ (rail_patch.py, run_world.sh, rail_stack.mts, README). One edit to DEFENDERS.rail reaches the real game and the Lab's Worlds 4 to 8.
- Pilot: Mistveil Gorge Expert robot best plans are three Piercing Rails (Anchor 84 to 89, matches Test 69); x0.85 drops them to 32 to 73. W4-L4 Hard passes the no-Rail check at x0.8.
- Worlds 2 and 3 searched at four factors (results/w23/SUMMARY.md): Normal barely moves; Expert collapses for the typical plan even at x0.9.
- Five Sonnet helper sessions started, one per world (4 to 8), pushing to claude/round4-w#. Next Opus session collects them.

---

## December 7, 2026 (Opus, same session): Mistveil Gorge playtest batch (S-134 to S-137)

- Mr. Scott ran this session. He put S-132, S-133 and S-93 on hold and chose Option A: build Mistveil Gorge with Power Plan numbers to playtest the new balance before the plan locks.
- Two Sonnet helpers ran at once on scratch copies: S-134 game code (Lens, camo rule, Stalker, Ram; 21 of 21 engine checks) and S-136 Lab camo (golden plans 0 of 120 moved, 128 of 128 Lab hashes unchanged). Claude rechecked both on fresh copies and on the synced map.
- S-135 map synced (ff62a62); traced road 1,907 px, no-build zones correct. Mr. Scott: the teal floor is fine.
- Waves designed on the robot over 4 rolls (S-137). Caught: W3-L5 and W3-L6 copy W3-L4, so S-137 pins them to their old waves and balance.
- Found for fix round 4: with camo modeled, Worlds 4 to 8 Lab numbers moved; W4-L5 has camo but no Lens in its list. Mr. Scott approved running fix round 4 split across cloud sessions, one per world.

---

## December 7, 2026 (Opus): Test 68, S-130 and S-131 tested; S-132 and S-133 written

- Mr. Scott ran this session. Studio repo only read (08c2f1a).
- Test 68: S-130 and S-131 passed every Done when item. Synced files equal studio-code byte for byte; lint and build pass; 18 of 18 unit checks; speech calls unchanged (plain, grace, Spanish); 16 of 517 tap checks; `s130_teacher_note.py` 30 of 30, `s131_forge_check.py` 16 of 16, `s121_check.py` 41 of 41 at both sizes. `s121_check.py` needed a fix for the S-129 question card (script only).
- Reading call (DESIGN.md section 8): the first spoken miss says "The mic heard something different. Check the (sound), then read it again."; "read it clearly" is gone; with Spanish captions on, eleven Forge coaching lines get a Spanish line that names "the marked part of the word". Tap after two spoken misses at full pay not built.
- Prewritten code `studio-code/S-132/` (new forgeSpanish.ts, 4 edits in RuneForgePanel.tsx), tested on 08c2f1a: lint and build pass, 37 of 37 unit checks, new `s132_forge_spanish.py` 22 of 22 at both sizes.
- Prompts: S-132 (miss wording and Spanish line), S-133 ("8-seed tune" note), S-93 added to the batch. New Spanish lines for the Spanish teacher in `docs/spanish-review/New lines Dec 7.md`.

---

## December 7, 2026 (Opus): teacher note prompts S-130 and S-131, prewritten and tested

- Mr. Scott ran this session. Studio repo only read (c679c9e).
- Reading and wording calls (DESIGN.md section 8): the results support box and the Settings progress snapshot go behind Teacher Mode; students see only a "Teacher note" button that opens Settings (the results screen had no other path to Settings). Teacher-facing names: Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions, under "Spanish help on (emergent bilingual supports)". Sound checks counted as asked and right. A Spanish voice fit word counts only when the same reply misses with the fit off; personal voice fit words count apart. Every note ends with a caution that speech checking can mishear accents.
- Prewritten code: `studio-code/S-130/` (32 edits in speech.ts, metrics.ts, RuneForgePanel.tsx, App.tsx, ResultsScreen.tsx, SettingsModal.tsx) and `studio-code/S-131/` (2 edits in RuneForgePanel.tsx: score readout Teacher Mode only, +18 during a sound check). Lint and build pass; 18 of 18 unit checks; speech calls unchanged on all saved mic tries; tap check replay still 16 of 517; headless `s130_teacher_note.py` 30 of 30 and `s131_forge_check.py` 16 of 16 at both sizes.
- Test 67 (code reading while writing): no Settings path from the results screen (fixed in S-130); "speech accommodation" in a student Settings line (fixed in S-130); the old Spanish fit count overcounted.
- Prompts S-130 and S-131 written. Mr. Scott runs S-130, then S-131, then syncs once.

---

## December 7, 2026 (Opus): Test 66, S-128 and S-129 tested

- Mr. Scott ran this session. Studio repo only read (c679c9e).
- S-128 (99008d0) and S-129 (c679c9e) passed every Done when item Claude can test. Prewritten logic equals studio-code exactly; lint and build pass; unit checks 31 of 31 and 11 of 11; mic replay 16 of 517 (same 16); tap check and question card checked in headless Chrome at 1366 x 768 and 1093 x 614.
- New problems (all for the teacher note prompt): results support list says "Spanish L1 Voice Fit"; Settings Teacher Progress section (IEP/ELL wording) has no teacher lock; Forge button says +12 during a tap check that pays 18. check:audio still shows only the old scrape tail on Claude's computer.
- Test scripts: new `s129_language_check.py`; `s128_tapcheck_e2e.py` runs at both sizes, presses SAY IT once and retries the word swap; `w3l2_open.py` saves `languageAsked: true` so the question card does not block older tests.
- Mr. Scott on the real mic: ship said as "chip" and chop said as "shop" both showed the Sound check, as designed. The rest of the tap check by hand is put off until later.
- No prompts written this session (asked to test only). Next: the teacher note prompt (Opus).

---

## December 7, 2026 (Opus): S-128 tap check and S-129 Spanish help question, prewritten and tested

- Mr. Scott ran this session. Studio repo only read (f9aa406).
- Reading calls (DESIGN.md section 8.1): the tap check covers the taught sound for sh, ch, tch and th locks (th added: it is the other taught sound the fit touches), and short a/o and i/e misses in any level, never before m or n. The second choice is heard, never shown, and comes only from a checked list of 134 words with Leda clips; otherwise the word's own three choices. Right counts as the spoken read; wrong is a normal miss. First-launch question asked once per device; Yes turns on all five switches; No changes nothing; "Spanish help / Ayuda en español" replaces "ELL" and "L1" on student screens.
- Prewritten code: `studio-code/S-128/` (new tapCheck.ts; 6 speech.ts, 1 audio.ts and 12 RuneForgePanel.tsx edits) and `studio-code/S-129/` (new languageQuestion.ts; 2 metrics.ts edits). Lint and build pass; 31 of 31 and 11 of 11 unit checks; 16 of 517 saved mic tries become tap checks, all intended; headless Chrome with a fake mic and faked worker reply: ship/chip and peg/pig work, right pays 18, wrong gives the normal miss, fit off unchanged.
- Partner list filtered with the blocked-word and sound-alike checks; 14 possible partners left out for safety.
- Test 65 (code reading, no sync): results screen shows a Teacher / IEP Note box to students; the Forge shows Azure's score readout to students. Both rank 3, added to the checklist.
- Prompts S-128 and S-129 written. Mr. Scott runs S-128, syncs, then S-129, syncs.

---

## December 7, 2026 (Opus): Test 64, S-127 synced and tested

- Mr. Scott ran this session. Studio repo only read (f9aa406).
- S-127 passed every Done when item: the code equals the prewritten patch; lint and build pass; all 128 real-level Lab hashes unchanged (seeds 101 and 202); golden plans 0 of 120 moved; the four Power Plan hashes in the prompt match in Node; in headless Chrome the W8-L4 and W8-L5 default runs, both tunes, saving, reloading and the new keys all work.
- One rank 4 wording problem: the Power Plan note still says "4-seed tune". Cosmetic, Lab only; Mr. Scott can fix it in AI Studio directly.
- New script `tools/studio-tests/s127_panel_check.py`. No prompts written.

---

## December 7, 2026 (Sonnet): fix round 3 run, report, prewritten code and prompt S-127

- Mr. Scott ran this session. Studio repo only read (e723970, same code as 8eddb92 plus art).
- The Dec 7 first pass had left scripts in `tools/power-plan/round3/` but no written notes, so this session reran the whole round: Tune to ramp (variant B, 8 seeds, stop within 2.5), Ion Beam Phase Break (3 s), then Hard and Expert for Worlds 4 to 8 with the alarm runs (50 cells), plus 16-seed checks on every cell near the 15-point line.
- Results: 49 of 50 cells tune green; W7-L1, W8-L1, W8-L2 and W7-L4 now pass rule 3 on Hard; Expert passes 25 of 25. Open on Hard: W8-L3, W5-L2, W4-L4 (W8-L4 on the line). Report: `docs/balance-sweeps/2026-12-07-fix-round-3.md`; raw lines in `docs/balance-sweeps/r3-raw/`.
- Found on the way: Jet Trooper speed 2.0 and wave cuts on W7-L4, W8-L3, W8-L4 were needed beyond the Phase Break; 8-seed alarm gaps near 15 are noise-sized (W6-L4 and W8-L5 failed on 8 seeds and passed on 16).
- Wrote `studio-code/S-127/` (patch of 14 hunks, tested: applies clean, lint passes, real-level Lab hashes unchanged, default health reproduces the tune) and prompt S-127 (ready). New scripts: `summarize.py`, `make_s127.py`, `queue.sh` in `tools/power-plan/round3/`.
- Not done: nothing run in the browser Lab; no person played anything. The paper splash credit, Harpoon job, little-used towers and the closest-call number stay open.

---

## December 7, 2026 (Sonnet): World 3 art bank check, first four pieces

- Mr. Scott ran this session. He synced four banked pieces to the Studio (e723970). Studio repo only read.
- Checked W3-L4-A to D (docs/ART-LIST-W3.md, boxes ticked): Sentinel Lens, Mist Stalker, Avalanche Ram and the Mistveil Gorge plate all meet the size, white background and cutout specs. Only images and log lines changed; no code touched. Build not run.
- One flaw (rank 3): the Sentinel Lens has two small white patches inside the sprite, between the brass uprights and the lens, that the white cutout will not remove. It is also a short drum, not a tall pillar. Optional redo.
- Still to bank: Level 5 sprites and plate, Level 6 sprites and plate. The Level 6 entries still need rewriting for the Frostfang Wyrm and Frost Witch. The Level 4 map waits for the brief.

---

## December 7, 2026: level workflow approved; fix round 3 and the art list started

- Mr. Scott ran this session (same chat as the Dec 6 late entry). He asked for a level development workflow; Claude wrote docs/LEVEL-WORKFLOW.md and he approved it: three sittings per level, the art bank, play check on Normal and Expert. Short version added to CLAUDE.md and AI-STUDIO.md.
- He also said fix round 3 no longer waits for Wednesday. Started it as an Opus job, and a Sonnet job for the World 3 art list. Results: another session finished fix round 3 first and published S-127, so this session's Opus pass was archived as a second pass (docs/archive/fix-round-3-second-pass/) and its extra findings were added to the round 4 list. Lesson repeated: fetch main and check for an active session before starting a long job.
- The World 3 art list is done and reviewed (docs/ART-LIST-W3.md). Mr. Scott approved the World 3 boss: The Frostfang Wyrm with Frost Witch helpers, so all nine sprites can be banked.

---

## December 7, 2026 (Opus): Test 63, S-119 to S-126 synced and tested

- Mr. Scott ran this session. He asked for the full browser test of S-123, S-119 and S-120, plus everything else he synced (S-121, S-122, S-124 to S-126).
- Studio 8eddb92 (three commits: c36f203, aba460f, 8eddb92) holds all eight prompts. Lint and build pass.
- All eight passed (Test 63). Every prewritten file matches studio-code exactly. Level Report 46 of 46 at both sizes; S-121 41 of 41, S-122 63 of 63, Stage 1 address check passes with Tap only on and off; Stormspire Keep matches Claude's list, 0 flags, right sounds and hints, six cards with Boss on the sixth; S-125 mic replay 462 of 483 right, as predicted; S-126 changed only its five clips.
- Golden plans: 2 of 120 moved, both The Silver Crown, caused only by S-124 (0 move with its switch off). New set `tools/studio-tests/golden_8eddb92.json` (made from the check run, because `golden_plans.ts save` now stops on a bot result with no random plans).
- Found and fixed in this repo: the mic test page would have stayed in Tap only mode after S-121. `tools/mic-test/main.ts` now turns it off for the test page; `mic-test.html` rebuilt from 8eddb92.
- New scripts: `tools/studio-tests/s119_hint.py` and `s119_120_title.py`. Listening page not rebuilt on purpose, so "Changed only" still shows the five S-126 clips.
- Not done: nothing heard, no real mic, no speech worker, live site not reachable from here. No new prompts: nothing broke; the next prompts (tap check, Opus) come next session.

---

## December 7, 2026: listening page rebuilt for every level

- Mr. Scott ran this session. He asked for a page where he can listen to the words. One existed (word-sound-check.html, Nov 29) but stopped at Stonewatch Pass. Rebuilt it from Studio 56466e2 with the new script tools/word-sound-check/build.py: 16 levels, 646 rows, including the planned boss level Stormspire Keep, whose 115 new clips show "no sound file" until S-120 is synced. After that sync, "Changed only" then "Play changed" plays just the new clips. Tested in headless Chrome at 1366 x 768 and 1093 x 614 against a local copy of the sounds (1102 sounds loaded, no errors). Not heard by ear.
- Mr. Scott listened and marked two W3-L4 sounds wrong: shash (a tap choice for shatch) and juff (a rune). The sound spellings are right, so only the recordings are redone: prompt S-126.
- What the bad clips said (Mr. Scott): shash as "shosh" and juff as "yuff" (the j read as a y sound). Added both warnings to S-126 and to the S-120 clip notes (joze, jaze, joz and the short-a choices), since the same slip could hit the boss level clips.
- Later the same day: Mr. Scott ran and synced S-123, S-119 and S-120 (Studio c36f203). Quick check only: s_boss_compare.py says the built w3-l6 matches Claude's list word for word with clips and Spanish present; w3boss_tilekeys.py shows 0 differences on 84 entries. He listened to the new clips and marked fraf ("frof"), daf ("dof") and jaze ("jaws") wrong; S-126 now re-records five clips. Listening page rebuilt from c36f203. Not done: lint, build and the browser test of S-123, S-119 and S-120.
- Rebuild it after any sync that adds a level: run dump_words.ts, then tools/word-sound-check/build.py.

---

## December 7, 2026 (Opus): Test 62, S-112 and S-113 synced

- Mr. Scott ran this session. He asked Claude to test what he synced (S-112, S-113, S-123, S-119 to S-122).
- GitHub had one new commit, 56466e2, with S-112 and S-113 only. S-123 and S-119 to S-122 were not there, so they were not tested.
- S-112 and S-113 passed (Test 62): six files byte for byte equal to studio-code, lint and build pass, the three Power Plan hashes match the one-worker results, Stop, Close and Resume clean, keep-awake and save warning work, regular Balance Lab runs, golden plans 0 of 120 moved, Level 1 fine at both sizes.
- S-124's sim.ts patch still applies cleanly to 56466e2; S-124 moved from hold to ready. Prompt statuses, CHECKLIST and STATUS updated.
- Not done: real wake lock and screen dimming cannot be seen headless; Mr. Scott checks those by hand.

---

## December 7, 2026: Spanish supports review (research and audit)

- Mr. Scott ran this session. He asked for a deep dive on supports for emergent bilingual students and whether what is built is good.
- Four research passes: an audit of the Spanish supports in Studio 82d82d1 (code reading only), the reading research, speech check fairness, and how other programs and Texas rules handle supports. Notes in `research_notes/Emergent bilingual supports review/`; report in `reports/Emergent bilingual supports review.md`.
- Found: most built supports match the research and the screening test manuals. Three gaps: no Spanish speaker review; about 12 of 313 Spanish meanings have a recorded clip and the rest use the device's computer voice; the tap check was designed and never built. Also wrong cognate tags, English-only miss feedback, all five switches off with nothing asking, no cover for dropped final consonants in the voice fit.
- CHECKLIST and STATUS updated. No prompts written: five questions for Mr. Scott come first (reviewer, Chromebook Spanish voice, student mix, Texas, how supports turn on).
- Later the same session, Mr. Scott answered: a Spanish teacher will help; no Chromebook yet; students are a blend of all three kinds; the school is in Texas; the student controls the supports. Recorded in DESIGN.md section 8, AI-STUDIO.md and CHECKLIST. Built a review sheet for the Spanish teacher (`docs/spanish-review/Spanish review sheet.xlsx`: 313 meanings, 51 sound tips, 115 captions pulled from Studio 82d82d1 by `tools/spanish-review/`). Left out: story scene captions (cutscenes are paused) and about ten short lines written inside screen code.
- Not done: most web pages could not be opened, so research findings come from search summaries and quotes are unchecked; nothing was played or heard; the Spanish quality flags are Claude's reading.

---

## December 7, 2026 (Opus): Azure speech check limits

- Mr. Scott ran this session. He asked for the current limits on the Azure speech check after Test 61's busy answers.
- Found (Microsoft's quotas page, through search; the page itself could not be opened from Claude's computer): Free F0 allows 1 real-time speech check at a time and cannot be raised. Standard S0 allows 100 at a time and can be raised. Third-party price lists give about $1.00 an audio hour plus about $0.30 for pronunciation assessment.
- Recorded in DESIGN.md (Azure limits), CHECKLIST (item checked, new decision item for Mr. Scott), STATUS.
- Not done: prices not confirmed on Microsoft's own page; Test 61's exact cause (overlap or used-up free hours) not confirmed. The Azure portal's Metrics page shows which.

---

## December 6, 2026 (Opus): Test 61, Mr. Scott's mic test on 82d82d1; S-125 written

- Mr. Scott ran this session. He attached his mic test download from the rebuilt page (294 tries on 82d82d1, many blends) and said the older-build tries in the file are mostly fixed already.
- Replayed every try through the game's scoreAzureWord (matched the game every time). The game was wrong on 32 marked tries plus one unmarked jetch. Causes and ranking in Test 61. Saved the file as mic-fixtures/2026-12-06.json.
- Claude's speech calls (DESIGN.md section 18): first consonant swap limit 45 (was 60); ch, sh and tch pass when Azure's own first guess is right at 90 or more; x misses when its k is missing; veng and freng tap only. Kept as decided: the vowel-after-j exemption (jab/job, jitch) and s equal to z (zess/sess). Tried and dropped: making the j exemption need the right vowel in the top two (broke correct "jut") and the vowel swap check for runes (no effect on the data).
- Wrote S-125 with prewritten code (studio-code/S-125). On a scratch copy of 82d82d1: 454 to 462 right of 483 marked tries; older fixtures identical in three modes; 92 start-blend readings unchanged; lint and build pass; applies after every waiting prompt.
- New tools: mic_eval.mts (scores all marked tries), s125_speech.mts (37 cases, 0 problems).
- Found: Azure returned 429 for over a minute at about 5 tries a minute, and the page fell back to Chrome, which cannot judge runes. Added a CHECKLIST item to check the Azure plan before a full class uses speak mode.
- Not done: nothing heard; the speech worker cannot be reached from Claude's computer.

---

## December 6, 2026 (Opus): mic test page rebuilt from Studio 82d82d1

- Mr. Scott ran this session.
- Rebuilt mic-test.html from Studio 82d82d1. It now has 15 levels, with The Silver Crown (W3-L5, 85 words and runes) added. It loads clean at 1093 x 614 (only the expected offline errors).
- Mr. Scott tests the words not tried yet with Show: Not tried yet. Earlier tries are remembered only in the browser he used before.

---

## December 6, 2026 (late): Six jobs handed out by model; prewritten code arrangement

- Mr. Scott ran this session. He was out of AI Studio time and asked what could be made ready, then asked Claude to hand the work to the right models and do it all.
- **Sonnet:** Test 60. S-90 to S-92 (Level Report) and S-111 passed on Studio 82d82d1; fix prompt S-123 (Next off screen at 1093 x 614); golden plan set saved for 82d82d1.
- **Sonnet:** World 3 boss level prompts S-119 and S-120 (draft name Stormspire Keep, id w3-l6, 61 words, 23 runes, 115 clips, 0 flags). 115 sound spellings added to docs/word-ipa.json. Decisions recorded in DESIGN.md section 16.
- **Sonnet:** IT Stage 1 prompts S-121 and S-122, with a live address check (docs/IT-STAGE1-CHECK.md). Found a second public code (the Builder code) and an existing bare change-code box.
- **Opus:** Lab rule for battle orders, scout reports and Rift Seals (docs/LAB-READING-EXTRAS.md, DESIGN.md section 17), prompt S-124, on hold until S-112 and S-113 are synced.
- **Opus:** World 3 battle orders and Rift Seal passages (docs/W3-ORDERS-AND-SEAL.md) with a new checker, tools/word_plan/check_passages.py.
- **Haiku:** moved old prompts, tests and log entries to docs/archive. Nothing deleted.
- **New arrangement (Mr. Scott):** Claude prewrites and tests logic and data code and stores it in `studio-code/`; AI Studio copies it and keeps everything visual. Added to CLAUDE.md and AI-STUDIO.md. Prewritten and tested on scratch copies of 82d82d1: S-112, S-113, S-119, S-120, S-121, S-122, S-124. Building the code for real changed several prompts (a clipped level name on the six-card row, a late health answer turning the mic back on, the save warning naming a button that does not exist).
- STATUS.md rewritten to one page; the old page is docs/archive/STATUS-2026-12-06.md. CLAUDE.md's pointer to the sync limit sources now names the archive.
- Not done: nothing was heard by ear or tried on a real mic or Chromebook; the Lab and Power Plan screens were tested only on scratch copies; cleanup items C-1 and C-2 were left as written instructions because long rewrites of big files are risky to copy.
- Mr. Scott decided (same session): boss level name Stormspire Keep; Tap only mode OFF by default (the mic stays on, in line with the tutorial; a teacher turns it off if IT asks); no in-game reset for a forgotten teacher code; Builder code off once a custom code is set; Rift Seal passage "The Rift Froze"; reading cards between waves start at 3 a level in World 3 and ramp up (4, 5, then every gap); Level Report rows stay as built. S-124 and S-121 were retested with these decisions and their prewritten code updated.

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

---

## December 6, 2026 (Opus): Test 52, S-104 and S-105 tested; new S-103 written

- Mr. Scott ran this session.
- Studio pulled read only (74bf4c4). Lint, build and check:audio pass (878 clips, 0 problem clips).
- S-104 passed: the Forge try-again hint shows ll, ff, ss, sk, st, tch and ng at both sizes; Skyreach Bridge still shows u_e. S-105 passed: length gone, W3-L4 62 real words (12 ng), matches w3l4_list.py, word_check.py 0 flags.
- Read AI Studio's 92-reading start-blend table (first S-103, stopped at step 2). The first rule would have let lack pass for black in three voices and would not have fixed blink, frog or freng.
- Claude's call (speech checking): first letter heard as the l or r needs 92 (was 99) in every mode, which also closes a grace-mode gap where lack passes for black; first letter heard as another sound needs 75 when the l or r is clean (95 or more), with real letter swaps kept at 95; a reading where Azure heard the word without its first letter misses. On a compiled scratch copy: 58 of 60 correct readings pass (was 51), 0 of 32 dropped-letter readings pass, plain, grace and Spanish; Mr. Scott's 150 saved mic readings identical. Written as the new S-103; the first version moved to the archive with S-101, S-102, S-104 and S-105.
- New scripts: s103_table.py, s103_table.mts, s103b_trial.mts, s104_hint.py.
- Not tested: clip sound, real mic, speech worker.

---

## December 6, 2026 (Opus): Test 51, S-101 and S-102 tested; S-103 to S-105 written

- Mr. Scott's son ran this session and set new session rules: pull first, tell him the next step and wait for his OK, small commits starting with the prompt number, never force push, stop on a conflict. Also set up the personal cloud environment "rift-runners" (setup script installs the test tools and a read-only Studio clone).
- Studio pulled read only (280360f). S-101 and S-102 had both been run and synced, though S-102 was marked on hold for the Power Plan. Mr. Scott's son is checking with Mr. Scott.
- Tested both (Test 51): lint, build, check:audio pass; mic fixtures identical; 32 made-up speech cases right; W3-L4 matches w3l4_list.py word for word; golden plans unchanged by these prompts; browser tiles, Slow blend and rule cards right at both sizes.
- Problems found: blank and blink fail when read right (start-blend lead check, from AI Studio's benchmark); lenth passes for length in Azure; the Forge hint shows "floss", "sk_end" and "st_end".
- Claude's calls (reading instruction): drop length from W3-L4 (many students say "lenth"; Azure accepts it) and remove it from w3l4_list.py and the word plan (all checkers 0 flags). Keep the Spanish-mode ch and sh overlap for tch words, as in World 2. Keep theng, tenk and jonk as tap-only runes.
- Wrote S-103 (measure, then fix the start-blend check), S-104 (hint names) and S-105 (drop length). One sync after S-105.
- New scripts: s101_speech.mts, s102_compare.py, s102_soundkeys.py, s103_trial.mts.
- Not tested: clip sound quality, real mic, speech worker.

---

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

