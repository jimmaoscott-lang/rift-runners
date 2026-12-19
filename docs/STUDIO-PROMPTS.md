# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

## S-301: Quick Voice Check ends with a clear "done" message in the Forge

Status: built, tested (Test 139, Dec 19, Studio c77e4ae)
Prewritten code: no (screen only)
Goes with: Mr. Scott's playtest report, Dec 19 ("the voice adapter is not clear enough for a student: after it does a voice check it gives the test the word again without making it clear that it is done"). Run it with the batch; sync once after the batch.

Why: after a missed word the Forge can open the Quick Voice Check. The student taps "Back to Battle" and the same word is simply there again, with no sign that the check is finished or that the next try is a normal try. Now the Forge says so: the check is done, whether it was saved, and what to do next. Only the Forge route changes; the check opened from Settings stays as it is.

PASTE INTO AI STUDIO:

```
Task S-301: make the end of the Quick Voice Check clear in the Forge. Do only this task.

Edit only src/components/QuickVoiceCheckModal.tsx (the footer button when source is 'forge') and src/components/RuneForgePanel.tsx (the onClose of QuickVoiceCheckModal, near the voiceCheckModal block). Leave alone: the check itself (listening, scoring, grace, profiles, word overrides), src/lib/speech.ts, the Settings route (source 'settings' keeps its "Done" button and no new message), the tap path and every other file.

1. In the Forge route the footer button now reads "Done: try the word again" instead of "Back to Battle" (Spanish caption when Spanish captions are on: "Listo: prueba la palabra otra vez", matching how other buttons in this modal handle Spanish; if none do, leave Spanish out).
2. When that button is tapped and the check passed or something was saved (the value onClose already receives as passedOrCalibrated), the Forge feedback line (the {feedback} in RuneForgePanel.tsx) shows, in the green success style the panel already uses: "Voice check done. Your voice is saved. Now say [the missed word] again." Use the real word, spelled as the Forge shows it.
3. When it was closed with nothing saved, the same line shows in the amber style the panel already uses: "Voice check closed. Say [the missed word] again, or use Listen & Pick." Never red.
4. The message stays until the student starts the next try (taps SAY IT or a Listen & Pick choice), then clears the way other feedback does.
5. The word on screen does not change and nothing is scored by closing the check. Do not play a sound that sounds like a pass or a miss.

Protect: speech checking, the voice fit and grace settings, Spanish supports, the "Use Listen & Pick for now" button, the miss counter reset in onClose, save data and the Forge's pay.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-301: Quick Voice Check ends with a clear done message in the Forge." Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Quick Voice Check ends clearly (Dec 19, S-301): in the Forge the button says "Done: try the word again" and the Forge line says the check is done, whether the voice was saved, and which word to say again.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Miss a word on the mic until the Forge offers the voice check. Open it, finish it, tap the bottom button: it says "Done: try the word again".
3. The Forge now says "Voice check done. Your voice is saved. Now say [word] again." in green.
4. Close the check without saving anything: the line is amber and says "Voice check closed. Say [word] again, or use Listen & Pick."
5. Tap SAY IT: the message clears and the try counts like any other try.
6. Open the voice check from Settings: its button still says "Done" and nothing new appears.

CLAUDE TESTS AFTER:
Only the two components, BUILD.md and SESSION-LOG.md changed; the Forge route at both sizes with a faked mic (button text, green and amber messages with the real word, cleared by the next try, miss counter reset as before); Settings route unchanged. The real mic is not tested here; Mr. Scott checks it by hand.

---

## S-300: Rift Anchor badge above the crystal on Skyport Docks

Status: built, tested (Test 139, Dec 19, Studio c77e4ae)
Prewritten code: yes (studio-code/S-300)
Goes with: Mr. Scott's playtest report, Dec 19 ("you can't see the anchor points at the bottom of the screen"). One line; run it with S-298 and S-299 and sync once after the batch.

Why: on Skyport Docks the Anchor crystal sits near the bottom of the map, so its "Rift Anchor 20/20" badge lands under the Rift Locks bar and the student cannot see how much health the Anchor has. Charger Ridge had the same problem (S-272). On Skyport Docks the badge now goes above the crystal.

PASTE INTO AI STUDIO:

```
Task S-300: show the Rift Anchor badge above the crystal on Skyport Docks. Do only this task.

This is prewritten code: copy studio-code/S-300 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists one FIND and REPLACE block; the FIND appears once. Do not retype, reorder or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt.
Leave alone: every other file and every other level. The Anchor, its health, the Rift Locks bar and Charger Ridge must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-300: Rift Anchor badge above the crystal on Skyport Docks (studio-code/S-300)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyport Docks: "Rift Anchor 20/20" shows in full above the crystal, not under the Locks bar. Check it on the big screen and at Chromebook size (125% zoom).
3. Charger Ridge still shows its badge above the crystal; Frozen Peaks or any older level still shows it below.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-300 (apply_edits_check); screenshots of Skyport Docks at 1366 x 768 and 1093 x 614; w6l1_play.py unchanged.

---

## S-298: The Rift Seal result is private until the student asks

Status: built, tested (Test 139, Dec 19, Studio c77e4ae)
Prewritten code: no (screen only)
Goes with: Mr. Scott's Rift Seal talk, Dec 19 (DESIGN.md, "Rift Seal: practice, privacy and the tap path", step 1). Run before S-299; sync once after S-299.

Why: students often will not read aloud in front of others. Today the screen shows words right, words per minute and the amber missed words the moment the read ends, so anyone nearby sees how the read went. Now the screen first says only "Seal closed". The student taps a button to see the score. Nothing about pay, the saved record or Words to practice changes.

PASTE INTO AI STUDIO:

```
Task S-298: the Rift Seal result is private until the student asks. Do only this task.

Edit only src/components/RiftSealScreen.tsx (the 'aloud-result' stage). Leave alone: src/data/riftSeal.ts, src/lib/sealReading.ts, the tap path, the Rift Scan, and every other file.

When a read aloud ends (stage 'aloud-result'):
1. Show only a heading "Seal closed" (Spanish caption when Spanish captions are on: "Sello cerrado") and these three buttons: "Show my score" (Spanish: "Ver mi resultado"), "Read it again" and "Continue". Do not show the words right count, the words per minute, the personal best line, the amber marks on the passage or the "Tap the amber words" line yet. Do not show the crystal amount yet either.
2. "Show my score" reveals exactly what the screen shows today: words right, the words per minute lines, "New personal best!" when it applies, the amber words (tap an amber word to hear it), the "Tap the amber words to hear them. Then read it again." line when the result is help, and the crystals line. After it is tapped, the button goes away.
3. "Read it again" starts a new read and hides the score again. "Continue" works with the score shown or hidden.
4. The record must be saved exactly as now, whether or not the student taps "Show my score": recordSealRead, logSealRead, onPayOnce (pay once per battle, same amount), and onRecordMissed (the missed words still go to Words to practice). Only what is drawn on the screen changes.
5. Nothing in this stage may flash or move. No sound that tells the result (the select or soft sound that plays at the end of the read now plays only when the student taps "Show my score").

Protect: the tap path and its screens, the "too quiet" and mic fallbacks, Read it again pay (still nothing more), the Seal length setting, the teacher report, Spanish captions, and keyboard use.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-298: Rift Seal result is private until the student taps Show my score." Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Seal result is private (Dec 19, S-298): after a read aloud the screen says "Seal closed" and the student taps "Show my score" to see words right, words per minute, the personal best and the amber words. Pay, the saved record and Words to practice do not depend on the tap.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Stormspire Keep, mic on: read the Seal. The screen says "Seal closed" with Show my score, Read it again and Continue. No numbers, no amber words, no crystal amount.
3. Tap Show my score: you see words right, words per minute, the amber words and the crystals. Tap an amber word: you hear it.
4. Tap Read it again: the score is hidden again after the next read.
5. Open Words to practice: the missed words are there even if you never tapped Show my score.

CLAUDE TESTS AFTER:
Only RiftSealScreen.tsx and BUILD.md and SESSION-LOG.md changed; faked mic path at both sizes (heading, hidden then shown, the same pay and record either way, missed words recorded, no sound before the tap); tap path and Rift Scan unchanged.

---

## S-299: The Rift Seal tap path asks every check, not one

Status: built, tested (Test 139, Dec 19, Studio c77e4ae)
Prewritten code: yes (studio-code/S-299)
Goes with: Mr. Scott's Rift Seal talk, Dec 19 (DESIGN.md, step 2). Run after S-298, then sync.

Why: the tap path asks one question, so a blind guess pays the full 60 crystals (World 3) one time in three. Each passage already has 3 checks (short and normal length) or 4 (long). The tap path now asks all of them, one at a time, in reading order. A full read needs 2 right on the first pick out of 3, or 3 out of 4. A blind guesser earns it about 26% and 11% of the time. The pay amounts do not change. There is still no timer and no tap number called words per minute. Rules and numbers: studio-code/S-299/README.md.

PASTE INTO AI STUDIO:

```
Task S-299: the Rift Seal tap path asks every check. Do only this task.

Step 1, prewritten code: copy studio-code/S-299 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists one FIND and REPLACE block; the FIND appears once. Do not retype, reorder or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/data/riftSeal.ts: use riftSeal.ts.edits.txt.

Step 2, yours: change the tap path in src/components/RiftSealScreen.tsx (handleEnterTapCheck, handlePickTapChoice and the 'tap-check' and 'tap-result' stages) to use the new functions:
1. When the student taps Done, get the questions with sealCheckSet(seal, length). Ask them one at a time in that order. Above each, show "Question 1 of 3" (Spanish caption: "Pregunta 1 de 3"; use the real number of questions).
2. Each question looks exactly as the single check does today: the sentence with one word hidden, three choices in random order (sealCheckChoices), every word can be tapped to hear it.
3. After a pick, show the sentence with the word filled in. A right pick shows it in green with a check mark; a wrong pick shows the right word in amber (never red). Then a "Next" button (Spanish: "Siguiente"), or "See result" (Spanish: "Ver resultado") after the last question. A second pick on the same question is not allowed; the first pick is the one that counts.
4. After the last question, count the first picks that were right and call sealTapSetResult(right, total). Pay once with sealPay(level, false, result) through onPayOnce, the same call as today. Show "N of M right" with the existing "+amount Rift Seal" line (or "Practice read. No crystals." when it was already paid this battle).
5. Call logSealRead once at the end with mode 'tap', right = the count right, total = the number of questions, wcpm null.
6. No timer, no clock, no speed shown. Do not call the tap result "words per minute" anywhere.

Leave alone: pickSealCheck and sealTapResult (leave them in the file, unused is fine), sealPay, the read aloud path and its screens, the Seal length setting, the Rift Scan, the Balance Lab (the Lab pays the Seal as a fixed number of word reads and does not change), and every other file. Speech checking, voice fits, Spanish supports and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Seal tap path asks every check (Dec 19, S-299): all 3 checks (4 on long) one at a time in reading order; a full read needs 2 of 3 or 3 of 4 right on the first pick. Pay amounts do not change. No tap fluency score, no timer; a tap read is never called words per minute.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-299: Rift Seal tap path asks every check (studio-code/S-299)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Stormspire Keep with Tap only on, Seal length Normal: Done brings "Question 1 of 3", then 2 of 3, then 3 of 3, each with one word hidden and three choices. Tap a word in the sentence: you hear it.
3. Pick right, right, wrong: the result says "2 of 3 right" and pays 60. Pick right, wrong, wrong: "1 of 3 right" and pays 18.
4. A wrong pick shows the right word in amber, not red. There is no clock anywhere.
5. Seal length Long asks 4 questions; Short asks 3.
6. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-299 (apply_edits_check); s299.test.mts 6 of 6; faked tap path at both sizes for short, normal and long (question count, order, pay for 3, 2, 1 and 0 right, once per battle, log record, no red, console clean); read aloud path unchanged.

---

## S-297: World 5 scout reports ask their own questions

Status: built, tested (Test 138, Dec 19, Studio d645685)
Prewritten code: yes (studio-code/S-297)
Goes with: Mr. Scott's note, Dec 18 ("every report asks What will come first?"). One prompt; sync after it.

Why: in World 5 every scout report asks "What will come first?" and most open with "First up is...", so a student can find the answer without reading the report. World 6 already asks a new question on each card (S-292). This gives the 25 World 5 reports the same treatment: four kinds of question (first, last, which one will not come, which one does an action), no kind twice in a row, and text that never says "first" or "last" or opens with the answer. Text and questions: docs/W5-SCOUT-QUESTIONS.md. No new audio: every word already has a clip.

PASTE INTO AI STUDIO:

```
Task S-297: World 5 scout reports ask their own questions. Do only this task.

This is prewritten code: copy studio-code/S-297 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists one FIND and REPLACE block; the FIND appears once. Do not retype, reorder or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use scoutReports.ts.edits.txt.
Leave alone: every other file, including src/components/ScoutReportCard.tsx, src/lib/scoutReport.ts and the Skyport Docks ('w6-l1') reports. Card pay, the card schedule, the creature pictures, battle orders, Rift Seals, speech checking, voice fits, Spanish supports, save data and every level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 5 scout reports ask their own questions too (Dec 19, S-297): what comes first, what comes last, which one will not come in this wave, or which one does an action named in the report. No two in a row ask the same kind, and the report never says "first" or "last" or opens with the answer. Text source: docs/W5-SCOUT-QUESTIONS.md in jimmaoscott-lang/rift-runners.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-297: World 5 scout reports ask their own questions (studio-code/S-297)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Charger Ridge on Normal: before Wave 3 the scout report reads "To start this wave, the rock beast will charge out..." and asks "What will charge out?" Tap a word of the question: you hear it. Pick hound: the card shows "Answer: beast".
3. Titan Forge: before Wave 3 the question is "What will not come in this wave?" (right answer: mite).
4. Sync.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-297 (apply_edits_check); s297.test.mts; w5scout_play.py and w5l5_play.py at both sizes; Skyport Docks w6l1_play.py unchanged.

---

## W6-L1 Skyport Docks: the three batches (stage 2, Dec 18)

1. **Words:** S-286 (one line of text, left from Test 133), S-287, S-288, S-289. S-288 and S-289 each say "Sync now". Built and synced Dec 18 (Test 135).
2. **World:** S-290 (Drone Bay, Sky Glider, Hover Bot), S-291 (map, ground, waves, health), S-292 (battle orders and scout reports), S-293 (three clips, Sync now), S-294 (looks, Sync now). Built and synced Dec 18 (Test 136).
3. **Fixes and balance:** S-295 (re-record jorth, from Mr. Scott's listening list; Sync now) and S-296 (Swarm Rockets fire three rockets; Sync now). Built and synced Dec 18 (Test 137).

---

## S-296: Swarm Rockets fire three rockets (Fixes batch)

Status: built, tested (Test 137, Dec 18, Studio 43f93f1)
Prewritten code: yes (studio-code/S-296)
Goes with: Mr. Scott's report, Dec 18 ("Swarm Rockets sends one rocket instead of three"). Run after S-295, then sync.

Why: the Rocket Launcher's firing code ignored the "three rockets" setting. Now each shot sends one rocket at each of up to three different creatures. With two creatures in range it sends two; with one, one. Damage, range and rate do not change.

PASTE INTO AI STUDIO:

```
Task S-296: Swarm Rockets fire three rockets. Do only this task.

This is prewritten code: copy studio-code/S-296 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts and src/balance/sim.ts: use the .edits.txt file with the same name.
Leave alone: every other file. The base Rocket Launcher and the Bunker Buster still fire one rocket. Every damage, range, rate and splash number stays as it is. Speech checking, voice fits, Spanish supports, save data and every level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Swarm Rockets send one rocket at each of up to three different creatures per shot (fewer creatures in range, fewer rockets). The Balance Lab fights it the same way. (Mr. Scott, Dec 18, S-296)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-296: Swarm Rockets fire three rockets (studio-code/S-296)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyport Docks: build a Rocket Launcher, buy Swarm Rockets, and watch a wave. Each shot sends three rockets at three different creatures. The base launcher and Bunker Buster still send one.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-296 (apply_edits_check); s296_rocket.py at both sizes; the Lab on Skyport Docks unchanged for plan A.

---

## S-295: Re-record jorth (Fixes batch)

Status: built, tested (Test 137, Dec 18, Studio 43f93f1)
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's listening list, Dec 18 ("jorth sounds like jort"). Sync now.

Why: the jorth clip ends in a short sharp t sound. Claude measured the ending: a loud burst of about 60 ms, where the clips for north and jurth end in a long soft hiss. The word is a Cinder Gate rune choice for jarth, so students hear it as a wrong answer that sounds like "jort".

PASTE INTO AI STUDIO:

```
Task S-295: re-record 1 clip in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section, the "jorth" entry only), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, all other word and sound clips, the "es" Spanish audio, UI sounds and rule clips, word lists and levels.

Record in Leda's voice, American English, from a new take.
1. "jorth" /dʒɔɹθ/. A made-up word. j as in "jam", then the or of "north", then th as in "north" and "forth": the tongue tip between the teeth, soft breathy air, about 0.15 seconds long. Rhymes with "north" and "forth". One syllable. It must end in soft air and have no t sound. It must not sound like "jort", "jot", "jaw" or "jorf".

If the voice keeps the t with the plain spelling, give it a hint spelling for the take (for example "jorrth" or "jawrth") and keep the clip's key name exactly "jorth".

Clean it the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Append the new take to the end of the sprite and point the "jorth" manifest entry at it; do not move any other clip.

Before packing, listen back to the new take (or have the model write down what it hears). If the end sounds like t, record it again. In your reply, say how you checked it.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-295: re-recorded jorth from Mr. Scott's listening list" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now.
3. After Claude rebuilds the listening page: Changed only shows jorth, and it ends in soft air like "north".

CLAUDE TESTS AFTER:
Only the jorth manifest entry moves; its ending is a quiet hiss of at least 80 ms with no loud burst after the vowel (compare north and jurth); check:audio does not report it; listening page rebuilt with jorth under Changed only.

---

## S-290: Drone Bay, Sky Glider and Hover Bot

Status: built, tested (Test 136, Dec 18, Studio e88f2d6)
Prewritten code: yes (studio-code/S-290)
Goes with: W6-L1 stage 5 (Build B, World). Run after the Words batch (S-286 to S-289) is synced.

Why: World 6's new tower and two new creatures. The Drone Bay's drones zap, so they pass the Hover Bot's shell.

PASTE INTO AI STUDIO:

```
Task S-290: Drone Bay, Sky Glider and Hover Bot. Do only this task. S-287 must already be built.

This is prewritten code: copy studio-code/S-290 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/components/BattleHUD.tsx, src/data/intel.ts, src/data/ellSpanish.ts, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-290.patch or s290_292.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before. The three pictures are already in src/assets/images; do not change them.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Drone Bay's drones zap (electric damage), so a Hover Bot's shell does not halve them. Two drones, each hits one creature, ground or air, range 14. Drone Swarm opens in World 7. (Claude, W6-L1 brief; Mr. Scott chose visible drones, Dec 18)
- The Hover Bot is a ground creature (traps and ground towers hit it) with a shell that halves every hit except zaps, beams of light and blasts. (Claude, Dec 18, S-290)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-290: Drone Bay, Sky Glider and Hover Bot (studio-code/S-290)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Intel button on Skyport Docks shows nothing new yet (the waves come in S-291). That is fine.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-290 (apply_edits_check); s290_292.test.mts after S-292.

---

## S-291: Skyport Docks map, waves and health

Status: built, tested (Test 136, Dec 18, Studio e88f2d6)
Prewritten code: yes (studio-code/S-291)
Goes with: W6-L1 stage 5. Run after S-290.

Why: Skyport Docks gets your painting, its roads, open sky, bridges, waves and health. It stops borrowing Charger Ridge.

PASTE INTO AI STUDIO:

```
Task S-291: Skyport Docks map, tower ground, waves and health. Do only this task. S-290 must already be built.

This is prewritten code: copy studio-code/S-291 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-291.patch.
Leave alone: every other file. Do not move any point on the map.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Skyport Docks (W6-L1): towers stand only on the four docks; open sky is no-build with the message "No tower can stand in open sky"; no road trap or Golem on the three bridges. Health Easy 0.12, Normal 0.2, Hard 0.24, Expert 0.22, 700 start crystals, road traps at full power. Do not change without Claude. (Mr. Scott chose a map that is mostly open sky, Dec 18; numbers Claude, S-291)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-291: Skyport Docks map, waves and health (studio-code/S-291)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyport Docks shows your painting with two roads that meet at the hub, and the Drone Bay is on the tower bar.
3. Try to put a tower out in the sky: it says "No tower can stand in open sky".
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-291; Lab on the built level (plan A 8 of 8 on Expert, Anchor 19.4); w6l1_play.py at both sizes.

---

## S-292: Skyport Docks battle orders and scout reports

Status: built, tested (Test 136, Dec 18, Studio e88f2d6)
Prewritten code: yes (studio-code/S-292)
Goes with: W6-L1 stage 5; CHECKLIST "Scout report questions all ask the same thing". Run after S-291.

Why: 48 orders and six scout reports. From World 6 every report asks its own question (what comes last, what follows the bot, what the shade follows, which one will not come), so students have to read the whole report.

PASTE INTO AI STUDIO:

```
Task S-292: Skyport Docks battle orders and scout reports. Do only this task. S-291 must already be built.

This is prewritten code: copy studio-code/S-292 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/scoutReports.ts, src/components/ScoutReportCard.tsx: use the .edits.txt file with the same name.
Do not copy S-292.patch.
Leave alone: every other file. World 5 scout reports must still ask "What will come first?".

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- From World 6 each scout report asks its own question, so students read the whole report instead of looking for the word after "first". No two reports in a row ask the same kind, and the report never opens with the answer. (Mr. Scott, Dec 18; questions Claude, S-292)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-292: Skyport Docks battle orders and scout reports (studio-code/S-292)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Skyport Docks to the end of Wave 1. A scout report opens. It asks "What will come last?" and you can tap each word of the question to hear it.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-292; s290_292.test.mts 7 of 7; w6l1_play.py at both sizes.

---

## S-293: Three new clips: bot, crash, blow

Status: built, tested (Test 136, Dec 18, Studio e88f2d6)
Prewritten code: no (audio only)
Goes with: W6-L1 stage 5. Run after S-292. Sync now.

Why: Three words in the orders and scout reports have no clip yet.

PASTE INTO AI STUDIO:

```
Task S-293: three word clips. Audio only: change no code. Do only this task.

Voice Leda, as in BUILD.md section 5. Pack them into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. bot: /bɑt/, rhymes with hot.
2. crash: /kræʃ/.
3. blow: /bloʊ/, rhymes with snow.
Then run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-293: clips bot, crash, blow."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a Skyport Docks scout report, tap "bot": you hear it in the recorded voice.
3. Sync now.

CLAUDE TESTS AFTER:
Manifest has bot, crash and blow, no older clip moved; orderwords check for w6-l1 shows no word without a clip.

---

## S-294: Skyport Docks looks

Status: built, tested (Test 136, Dec 18, Studio e88f2d6)
Prewritten code: no
Goes with: W6-L1 stage 5. Run after S-293. Sync now.

Why: Claude's code draws a drone's shot as a plain arrow. The look is your job: two drones you can see fly out, zap and fly back.

PASTE INTO AI STUDIO:

```
Task S-294: Skyport Docks looks. Do only this task. S-292 must already be built.

1. Drone Bay picture. The banked picture (src/assets/images/sprite_drone_bay_1797556112105.jpg) has two drones painted above the open hatch. Make a copy of it with the two drones removed: same barrel, lids, gem and style, same 512 x 512 size, white background, under 60 KB. Save it as a new file in src/assets/images and use it for the Drone Bay on the map. Keep the old picture for the tower button and cards.
2. Drones (drawing only, in src/game/CanvasBattleEngine.ts). Every Drone Bay has two small drones drawn in code, hovering just above its open hatch, rotors spinning. When it fires, each drone flies out to its target (the shots marked look 'drone'), gives a small blue zap spark when the shot lands, and flies back to the hatch. Never more than two drones per bay on screen. A Hunter Drones bay shows one bigger drone.
3. Hover Bot: draw it floating a little above the road with a soft blue glow and a small shadow on the road under it. When its shell halves a hit, a quick blue shimmer on the shell.
4. Sky Glider: glides with a gentle tilt on turns (no flapping).
No flashing: nothing may blink or flash the screen. Follow the calm motion setting (this.isCalmMotion()) for particles, spin and trails. Keep it light enough for a school Chromebook.
Do not change any damage, range, timing, target, number, creature, sound or word. A drone's flight is drawing only: the shot still lands when it does now. Leave every other file alone.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-294: Skyport Docks looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Skyport Docks: each Drone Bay shows two drones that fly out, zap and come back, never four. The Hover Bot floats and the Glider glides. Nothing flashes.
3. Sync now. Then tell Claude.

CLAUDE TESTS AFTER:
Diff is drawing and one picture only; s290_292.test.mts; w6l1_play.py at both sizes; stage 6 test report with the ranked problem list.

---

## S-287: Skyport Docks words and syllable tiles

Status: built, tested (Test 135, Dec 18, Studio 0d272ff)
Prewritten code: yes (studio-code/S-287)
Goes with: W6-L1 stage 3 (Build A, Words). Run after S-286.

Why: World 6 teaches words in two parts. Students see two tiles (sun | set, bas | ket), hear each part, and blend them.

PASTE INTO AI STUDIO:

```
Task S-287: Skyport Docks words and syllable tiles. Do only this task.

This is prewritten code: copy studio-code/S-287 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/lib/audio.ts, src/lib/speech.ts, src/components/SoundRuleModal.tsx, src/components/RuneForgePanel.tsx, src/components/BattleHUD.tsx, src/components/TitleScreen.tsx, src/data/ellSpanish.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-287.patch, w6l1-words.ts or s287.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 words are split into two syllable tiles. A compound part (sun, set) plays its syl: clip if one is recorded, else its own word clip. A VC/CV part or rune part (bas, ket) plays only its own syl: clip, read the way it is spelled. Slow blend: part, 320 ms, part, then the whole word. (Claude, Dec 18, S-287)
- A two-part word counts as read only when both parts are heard. (Claude, Dec 18, S-287)
- World 6 runes are tap only. (Claude, Dec 18, S-287)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-287: Skyport Docks words and syllable tiles (studio-code/S-287)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title screen shows a World 6 tab (the tabs may wrap to two rows). World 6 Level 1 is Skyport Docks. It still looks like Charger Ridge until the World batch.
3. Play a wave. Words show two parts. Tap a part to hear it (until S-288 some parts use the device voice).
4. Miss a word on purpose: the rule card shows a thin line between the two parts and reads the rule.
5. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-287; s287.test.mts; s287_skyport.py at both sizes; w5l5_play.py.

---

## S-288: Skyport Docks clips: words, runes, syllables and rule lines

Status: built, tested (Test 135, Dec 18, Studio 0d272ff)
Prewritten code: no (audio only)
Goes with: W6-L1 stage 3. Run after S-287. Sync now.

Why: Every word, rune and syllable part needs a recorded voice, plus the two new rule lines.

PASTE INTO AI STUDIO:

```
Task S-288: Skyport Docks clips (words, runes, syllables, rule lines). Audio only: change no code. Do only this task. S-287 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack word and syllable clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word and syllable clips, 164. The full list and how each one sounds is docs/drafts/w6l1-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file, using the key exactly as the clip name (syl:bas is a clip named syl:bas). Watch these:
   - A syl: clip is one part said alone, the way it is spelled, short and clear: syl:ton is /tɑn/ (rhymes with on), never the word "ton". syl:mon is /mɑn/. syl:ter is /tɝ/. syl:cue is /kju/. syl:low is /loʊ/. Same loudness as a one-syllable word clip.
   - Two-part words stress the part after the mark ˈ. Most stress the first part (SUN-set, BAS-ket). attack, forget, escape, collect and connect stress the second part.
   - Runes (hupjen, chetchen and the rest) are made up. Say exactly the sound spelling.
2. Rule clips, 2, with exactly this text:
   rule.compound.v1: "Two small words can join to make one big word. Find the two words. Read each one, then put them together: sun, set, sunset."
   rule.vccv.v1: "Two consonants in the middle? Split the word between them. Read each part, then put them together: bas, ket, basket. If it does not sound quite right, say it the way you know it."
3. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json" (Claude adds those spellings after). Any other reason on a new clip must be fixed.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-288: Skyport Docks word, rune and syllable clips, rule.compound.v1, rule.vccv.v1."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Skyport Docks, tap the two parts of a word such as basket: you hear "bas", then "ket", in the recorded voice.
3. Miss a word on purpose: the rule card plays its recorded line.
4. Sync now.

CLAUDE TESTS AFTER:
Manifests hold all 164 keys and 2 rule ids, no older clip moved; s287.test.mts with CLIPS=1 after S-289.

---

## S-289: Skyport Docks clips: tap choices

Status: built, tested (Test 135, Dec 18, Studio 0d272ff)
Prewritten code: no (audio only)
Goes with: W6-L1 stage 3. Run after S-288. Sync now.

Why: Students hear each tap choice beside the real word, so every made-up choice needs a voice that differs from the word in one part.

PASTE INTO AI STUDIO:

```
Task S-289: Skyport Docks tap choice clips. Audio only: change no code. Do only this task. S-288 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack them into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Choice clips, 152. The full list and how each one sounds is docs/drafts/w6l1-choice-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file. Watch these:
   - Each choice is made up and must sound different from its real word. Say exactly the sound spelling. sonset is /ˈsɑnsɛt/ (o as in hot), never "sunset". earport is /ˈɪɹpɔɹt/ (ear as in near). cantact is /ˈkæntækt/ (a as in cat). dawntown is /ˈdɔntaʊn/.
   - Stress the part after the mark ˈ, the same as the real word.
2. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-289: Skyport Docks tap choice clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Skyport Docks, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
3. Sync now. Then tell Claude, so the listening page can be rebuilt.

CLAUDE TESTS AFTER:
Manifest holds all 152 choices, no older clip moved; s287.test.mts with CLIPS=1; merge both drafts into docs/word-ipa.json; rebuild the listening page and the learning card page (stage 4).

---

## S-286: One old line in BUILD.md (Charger Ridge Expert health)

Status: built, tested (Test 135, Dec 18, Studio 0d272ff)
Prewritten code: no (one line of text)
Goes with: Test 133 problem 1. Run it with the next batch; no sync of its own.

PASTE INTO AI STUDIO:

```
Task S-286: fix one old line in BUILD.md. Do only this task. Change no code, no number in src, no picture, no sound.

In BUILD.md, in "Mr. Scott's decisions", find this line:
- Charger Ridge (W5-L4) Expert health is 0.17, from Mr. Scott's dial play at 130% (Dec 17).
Replace it with this line, copied exactly:
- Charger Ridge (W5-L4) Expert health is 0.14 and Titan Forge (W5-L5) Expert health is 0.2 (S-284, Dec 18, set with the road trap retune; Mr. Scott played both and they feel good). The older 0.17 is replaced. Do not change without Claude.

Leave alone: every other line of BUILD.md and every other file. src/data/level1.ts already has 0.14 and 0.2; do not touch it.

Add a docs/SESSION-LOG.md entry: "S-286: BUILD.md Charger Ridge Expert health line updated to 0.14 (text only)."
```

Done when (Mr. Scott checks):
1. AI Studio says it changed one line in BUILD.md and nothing else.

CLAUDE TESTS AFTER:
BUILD.md has the new line and no line saying 0.17 for Charger Ridge; src unchanged from fe5bebc.

---

## S-284: Road traps retuned (Charger Ridge and Titan Forge)

Status: tested (Test 133, Dec 18, Studio fe5bebc)
Prewritten code: yes (studio-code/S-284)
Goes with: Test 132 (Dec 18). Batch of two: S-284, then S-285. Sync after S-285.

PASTE INTO AI STUDIO:

```
Task S-284: retune the road traps. Do only this task. S-282 must already be built (S-283 may or may not be).

This is prewritten code: copy studio-code/S-284 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file has FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use level1.ts.edits.txt (10 blocks).
- src/balance/sim.ts: use sim.ts.edits.txt (3 blocks).
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt (4 blocks).
- src/data/intel.ts: use intel.ts.edits.txt (1 block).
Leave alone: every other file, every picture and sound, every word list, every wave list, and every number not in those blocks. Do not change the Spike Pit or Poison Fog numbers in DEFENDERS. Do not change any other level's health.

What it does, so you can check your work:
- Ember Hounds leap every road trap (Spike Pit, Poison Fog, Shock Trap) and a Stone Golem cannot hold them.
- Shock Trap damage: 8.0, 11.5, 16.0; Storm Trap 18.8; Overload Trap 25.9. Cost, size and stun stay.
- New level field trapPower. Charger Ridge and Titan Forge set { spike: 0.5, fog: 0.5 }. No other level sets it.
- Charger Ridge Expert health 0.14. Titan Forge Expert health 0.2.
- The Ember Hound Intel card reads: "A hound of hot ash. The pack is fast. It can leap a trap or a block on the road." and "A flame will not harm it much, and a trap will not stop it."

Must keep working: speech checking, voice fits, Spanish supports, save data, the Shock Trap stopping a charging Rock Charger (S-274), the Eel Strike on The Leviathan Deep (it still leaps a Spike Pit and is still hurt by Poison Fog).

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-284: road traps retuned, Ember Hounds leap traps, trapPower on W5-L4 and W5-L5 (studio-code/S-284)." Add to Mr. Scott's decisions in BUILD.md: "Road traps (Mr. Scott and Claude, Dec 18): no tower holds the ground alone. Ember Hounds leap every road trap and the Golem. A level may set trapPower to scale Spike Pit, Poison Fog and Shock Trap damage on that level; the game and the Lab read it through trapPowerFor. Claude sets it from the ground-hold check. Do not change without Claude."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Charger Ridge, Expert: build your trap layout from Dec 18 (an Overload Trap and a Poison Fog at the first bend of each road, four Prisms). Hound packs run through the traps unhurt, and the layout loses by itself.
3. A Rock Charger that charges onto a Shock Trap still stops.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-284 applied to 006d90b (tools/studio-tests/apply_edits_check.py); lint, build; tools/power-plan/trap-retune/groundhold.mts passes on w5-l4 and w5-l5; tools/studio-tests/w5l4/s284_traps.py 17 of 17 at both sizes; w5l4_play.py 24 of 24 and w5l5_play.py 28 of 28.

---

## S-285: Hounds hop over road traps (look only)

Status: tested (Test 133, Dec 18, Studio fe5bebc)
Prewritten code: no (look only)
Goes with: S-284. Run after S-284. Sync after this one.

PASTE INTO AI STUDIO:

```
Task S-285: show the leap. Do only this task. S-284 must already be built.

Look only. Change no number and no rule. In src/game/CanvasBattleEngine.ts, where creatures are drawn:
- When a creature with leapsTraps crosses a Spike Pit or a Shock Trap, or passes a Stone Golem, draw it in a short hop: it rises about half its own height and comes back down as it crosses. A small shadow stays on the road under it.
- When a creature with leapsFog crosses a Poison Fog, draw the same hop.
- This is the Ember Hound on Charger Ridge and Titan Forge, and the Eel Strike in World 4 (Spike Pit and Golem only for the eel; it has no leapsFog).
- The hop is drawing only. The creature's real place on the road, its speed, its hit area and what towers aim at do not change.
- No flashes. With Reduced Motion on, draw no hop; show the small shadow only.
- Keep it cheap: no new picture files, no particles per frame. It must not slow a wave of 18 hounds on a Chromebook.
Leave alone: src/data/level1.ts, src/balance/sim.ts, src/data/intel.ts, every other file, every number.

Must keep working: everything in S-284, the Shock Trap sparks (S-275), the Rock Charger charge.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-285: leaping creatures hop over road traps (look only)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Charger Ridge, hounds visibly hop over a Shock Trap, a Poison Fog and a Spike Pit, and the hop looks right to you.
3. With Reduced Motion on there is no hop.
4. Sync now.

CLAUDE TESTS AFTER:
level1.ts, sim.ts and intel.ts unchanged from S-284; s284_traps.py still 17 of 17 at both sizes; screenshots of the hop at both sizes with and without Reduced Motion; frame time on a Wave 6 hound pack with and without the hop.

---

## S-283: The World 5 boss victory video

Status: tested (Test 133, Dec 18, Studio fe5bebc)
Prewritten code: yes (studio-code/S-283: the finished video and one line)
Goes with: Mr. Scott's Titan clips (Dec 18). Run by itself in a NEW AI Studio chat. Sync now.

Before you paste:
1. Download the finished video: https://github.com/jimmaoscott-lang/rift-runners/raw/main/studio-code/S-283/w5-boss-victory.mp4 (it saves to your Downloads, 4.3 MB).
2. In AI Studio, start a new chat with the + button.
3. Attach the downloaded file to your message, then paste the prompt below with it.

PASTE INTO AI STUDIO:

```
Task S-283: add the World 5 boss victory video. Do only this task. S-282 must already be built.

I attached w5-boss-victory.mp4. It is finished. Do not edit, trim, re-encode, compress or stitch it. Do not open it to work on it. Save it exactly as it is at public/assets/video/w5-boss-victory.mp4. It must be 4,311,341 bytes. If you cannot save it unchanged, stop and tell Mr. Scott.

This is prewritten code: read studio-code/S-283/README.md in the jimmaoscott-lang/rift-runners repo. Add one line to src/App.tsx, in BOSS_VICTORY_VIDEOS, right after the 'w4-l5' line, copied exactly:
    'w5-l5': '/assets/video/w5-boss-victory.mp4',
Leave alone: every other file, every other video, every picture and sound. Change no number.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-283: World 5 boss victory video added (studio-code/S-283)." Add to Mr. Scott's decisions in BUILD.md: "Boss videos (Dec 18): Claude makes the finished video file. AI Studio only adds the file and its line; it never edits video."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Win Titan Forge (any difficulty): the video plays after the Level Report, with sound, and Skip works.
3. Sync now.

CLAUDE TESTS AFTER:
The Studio file equals studio-code/S-283/w5-boss-victory.mp4 byte for byte; App.tsx has the one line; tools/studio-tests/s283_w5_video.py 14 of 14 at both sizes.

---

## S-282: Close the white gap on the Ashfall Titan

Status: ready
Prewritten code: yes (studio-code/S-282)
Goes with: Test 130, problem 2. Run by itself. Sync now.

PASTE INTO AI STUDIO:

```
Task S-282: close the white gap on the Ashfall Titan. Do only this task. S-281 must already be built.

This is prewritten code: copy studio-code/S-282 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has three FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/sprites.ts: use sprites.ts.edits.txt.
Leave alone: every other file and every picture file. Change no number.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-282: white gap on the Ashfall Titan cut out (studio-code/S-282)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Titan Forge, the Titan has no white patch beside its arm.
3. Sync now.

CLAUDE TESTS AFTER:
Studio sprites.ts equals studio-code/S-282 applied to 2124dab.

---

Finished and cancelled prompts are in `docs/archive/STUDIO-PROMPTS-ARCHIVE.md`. Do not run them again.
Archived: S-269 (folded into S-268, Dec 17), S-174, S-171, S-172, S-173, S-166, S-167, S-168, S-169, S-170, S-165, S-159, S-160, S-161, S-162, S-163, S-164, S-157, S-158, S-156, S-155, S-154, S-153, S-152B, S-152, S-151, S-150, S-149, S-148, S-147, S-146, S-145, S-144, S-143, S-142, S-141, S-139, S-140, S-138, S-137, S-136, S-134, S-135, S-131, S-130, S-129, S-128, S-127, S-126, S-125, S-124, S-123, S-122, S-121, S-120, S-119, S-111, S-112, S-113 (moved Dec 12), S-117, S-108, S-109, S-110, S-100, S-99, S-98, S-97, S-96, S-95, S-94, S-92, S-91, S-90 and every older prompt that was still in this file (moved Dec 6), S-114, S-115, S-116, S-106, S-107, S-101, S-102, S-103 (both versions), S-104, S-105, S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-08, S-09, S-10, S-11, S-12, S-13, S-14, S-15, S-16, S-21, S-22, S-24, S-26, S-27, S-28, S-30, S-31, S-32, S-33, S-34, S-36, S-37, S-38, S-39, S-40, S-41, S-42, S-56, S-56b, S-57, S-58, S-59, S-60, S-61, S-62, S-63, S-64, S-65, S-66, S-67, S-77, S-78, S-79, S-80, S-81, S-82, S-83, S-84, S-85, S-86, S-87.

## Template

```
S-##: <title>
Status: ready | sent | built | tested
Goes with: CHECKLIST step, test report problem number

PASTE INTO AI STUDIO:
<the prompt>

CLAUDE TESTS AFTER:
<what Claude checks in the next session>
```

---

## W5-L5 Titan Forge: the three batches (stage 2, Dec 17)

1. **Words:** S-276, S-277, S-278. Sync after S-278. Then tell Claude, so the listening page can be rebuilt.
2. **World:** S-279, S-280, S-281. Sync after S-281.
3. **Fixes and balance:** no prompts yet. Claude's test of the built level (stage 6) writes them.

**Before you start:** Charger Ridge still needs your listen and your play (see STATUS.md). Claude stays only one level ahead.

---

## S-276: Titan Forge words and locks by sound

Status: tested (Test 129, Studio c0b7be1)
Prewritten code: yes (studio-code/S-276)
Goes with: W5-L5 stage 3 (Build A, Words). Run first.

Why: The World 5 boss reviews every r sound, so spellings of one sound share one lock.

PASTE INTO AI STUDIO:

```
Task S-276: Titan Forge words and locks by sound. Do only this task.

This is prewritten code: copy studio-code/S-276 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/App.tsx, src/components/RuneForgePanel.tsx, src/components/TitleScreen.tsx, src/data/buildGround.ts, src/data/level1.ts, src/lib/lockRule.ts, src/lib/metrics.ts, src/balance/sim.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy the .patch file or any test file.
Leave alone: every other file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-276: Titan Forge words and locks by sound (studio-code/S-276)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 5 shows Level 5, Titan Forge, as a boss level. The Rift Locks show ar, or, er, air. (It still looks like Charger Ridge until S-280.)
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-276; s277.test.mts.

---

## S-277: Titan Forge battle orders and the Rift Seal

Status: tested (Test 129, Studio c0b7be1)
Prewritten code: yes (studio-code/S-277)
Goes with: Run after S-276.

Why: The boss level needs its own 40 orders and the World 5 Seal.

PASTE INTO AI STUDIO:

```
Task S-277: Titan Forge battle orders and the Rift Seal. Do only this task. S-276 must already be built.

This is prewritten code: copy studio-code/S-277 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/riftSeal.ts: use the .edits.txt file with the same name.
Do not copy the .patch file or any test file.
Leave alone: every other file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-277: Titan Forge battle orders and the Rift Seal (studio-code/S-277)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-277; s277.test.mts 8 of 8.

---

## S-278: One new clip: heart

Status: tested (Test 129, Studio c0b7be1)
Prewritten code: no
Goes with: W5-L5 stage 3. Run after S-277. Sync now.

Why: The orders and the Seal use the word heart, which has no recorded voice.

PASTE INTO AI STUDIO:

```
Task S-278: record one word clip. Audio only: change no code. Do only this task.

Voice Leda, as in BUILD.md section 5. Record the word "heart" (/hɑrt/, the thing that beats in your chest; rhymes with art). Pack it into public/assets/audio/words/sprite.mp3 and its manifest, the same loudness as the other words. Do not move or re-record any existing clip.

Run npm run check:audio. The new clip may not be reported. Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-278: word clip heart."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio does not report heart.
2. Sync now.

CLAUDE TESTS AFTER:
Manifest holds heart, no older clip moved; s277.test.mts with CLIPS=1; rebuild the listening page (stage 4).

---

## S-279: Plasma Cannon, Fire Elemental and the Ashfall Titan

Status: tested (Studio 2124dab, Test 130)
Prewritten code: yes (studio-code/S-279)
Goes with: W5-L5 stage 5 (Build B, World). Run first in this batch.

Why: The new tower, the new creature and the World 5 boss.

PASTE INTO AI STUDIO:

```
Task S-279: Plasma Cannon, Fire Elemental and the Ashfall Titan. Do only this task. S-277 must already be built.

This is prewritten code: copy studio-code/S-279 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy the .patch file or any test file.
Leave alone: every other file. Do not change any number.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-279: Plasma Cannon, Fire Elemental and the Ashfall Titan (studio-code/S-279)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Do not sync yet. (The Titan and the Plasma Cannon show up after S-280.)

CLAUDE TESTS AFTER:
Studio equals studio-code/S-279.

---

## S-280: Titan Forge map, waves, health and scout reports

Status: tested (Studio 2124dab, Test 130)
Prewritten code: yes (studio-code/S-280)
Goes with: Run after S-279.

Why: Titan Forge gets its own painting, waves and scout reports.

PASTE INTO AI STUDIO:

```
Task S-280: Titan Forge map, waves, health and scout reports. Do only this task. S-279 must already be built.

This is prewritten code: copy studio-code/S-280 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/buildGround.ts, src/data/level1.ts, src/lib/scoutReport.ts, src/data/scoutReports.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy the .patch file or any test file.
Leave alone: every other file. Do not move any point on the map.

Add this to the "Mr. Scott's decisions" section of BUILD.md: "Titan Forge W5-L5 (Mr. Scott, Dec 17): the rift opens in the middle of the map, at the Titan's forge, and one road spirals out to the beacon. The Ashfall Titan's slam at two thirds and one third health calls 2 Fire Elementals and freezes the towers within 3 range for 2 seconds (traps keep working)."

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-280: Titan Forge map, waves, health and scout reports (studio-code/S-280)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Titan Forge shows your painting with one road from the middle, and the Plasma Cannon is on the tower bar.
3. You can not put a tower on the road or on the forge.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-280; s280.test.mts; w5l5_play.py at both sizes.

---

## S-281: Titan Forge looks

Status: tested (Studio 2124dab, Test 130)
Prewritten code: no
Goes with: Run after S-280. Sync now.

Why: Claude wrote plain stand-in effects. The look is your job.

PASTE INTO AI STUDIO:

```
Task S-281: make the Titan Forge effects look good. Do only this task. S-280 must already be built.

Change drawing only, in src/game/CanvasBattleEngine.ts: the places marked "S-279 look" (Eruption and the Plasma shot), and the way the Ashfall Titan and the Fire Elemental are drawn:
1. Plasma Cannon (the lines marked "S-279 look" and the draw branch for the plasma shot): the shot (a heavy blue-white ball of plasma with a short trail) and its burst where it lands. The burst ring must still match the real blast size.
2. Eruption: the Titan slams the ground, cracks and embers fly out to the edge of the ring, the two Fire Elementals climb out. The ring must still end at the same radius.
3. Fire Elemental: a soft flicker of flame and a few embers as it moves.
4. Ashfall Titan: a heavy glow under its feet and slow smoke from its shoulders.
No flashing: nothing may blink or flash the screen. Follow the calm motion setting (this.isCalmMotion()) for shake, particles and trails. Keep it light enough for a school Chromebook.
Do not change any damage, range, timing, number, creature, sound or word. Leave every other file alone.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-281: Titan Forge looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Titan Forge: the Plasma shot and the Titan slam look right to you, and nothing flashes.
3. Sync now.

CLAUDE TESTS AFTER:
Diff is drawing only; s280.test.mts; w5l5_play.py at both sizes; stage 6 test report with the ranked problem list.

---

## Charger Ridge play fixes: one batch (Dec 17, after Mr. Scott's Expert play)

Run S-273, then S-274, then S-275. Sync once after S-275.

---

## S-273: Charger Ridge Expert health

Status: tested (Test 128, Studio 60ffa0c)
Prewritten code: yes (studio-code/S-273)
Goes with: Test 127, problem 3. Mr. Scott's dial play (Expert health 130% felt right).

PASTE INTO AI STUDIO:

```
Task S-273: Charger Ridge Expert health. Do only this task.

This is prewritten code: copy studio-code/S-273 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has one FIND and REPLACE block; the FIND appears once. If the FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use level1.ts.edits.txt.
Leave alone: every other number, every other level, the difficulty dials, speech, words and save data.

Add this line to "Mr. Scott's decisions" in BUILD.md: "Charger Ridge (W5-L4) Expert health is 0.17, from Mr. Scott's dial play at 130% (Dec 17)."
Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-273: Charger Ridge Expert health 0.17 (studio-code/S-273)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Before playing, set the Expert dials back to 100 / 100 / 100 / 0.

CLAUDE TESTS AFTER:
Studio level1.ts equals studio-code/S-273 applied to 3540788.

---

## S-274: Shock Trap always zaps a charging Rock Charger

Status: tested (Test 128, Studio 60ffa0c)
Prewritten code: yes (studio-code/S-274)
Goes with: Test 127, problem 1. Run after S-273.

PASTE INTO AI STUDIO:

```
Task S-274: a Rock Charger that charges onto a Shock Trap is always zapped. Do only this task. S-273 must already be built.

This is prewritten code: copy studio-code/S-274 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file has one FIND and REPLACE block; each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in its file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt.
- src/balance/sim.ts: use sim.ts.edits.txt.
Leave alone: every number, the charge rule, the Shock Trap's prices and upgrades, speech, words and save data.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-274: a charging Rock Charger is zapped at once by a Shock Trap (studio-code/S-274)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Charger Ridge, a Rock Charger that sprints onto a Shock Trap shows ZAP! and stops its sprint, even right after the trap zapped a hound.

CLAUDE TESTS AFTER:
Both files equal studio-code/S-274 applied after S-273.

---

## S-275: the Shock Trap's stun looks like a shock

Status: tested (Test 128, Studio 60ffa0c)
Prewritten code: no (look only)
Goes with: Test 127, problem 2. Run after S-274. Sync after this one.

PASTE INTO AI STUDIO:

```
Task S-275: the Shock Trap's stun should look like an electric shock, not a block of ice. Do only this task. S-274 must already be built. This is a look-only change.

Today a creature stunned by a Shock Trap is drawn inside the Glacier Totem's ice block, because the stun uses freezeTimer. Players think a frost tower froze it.

In src/game/CanvasBattleEngine.ts only:
1. Add a look-only flag to CreatureRuntime, shockStunned?: boolean (like stasisLocked).
2. In the Shock Trap block (def.type === 'shocktrap'), in both places where a stun is set (the every-4-seconds zap and the S-274 charging zap), set cr.shockStunned = true right where freezeTimer is set.
3. Wherever any other source sets a creature's freezeTimer (Time Freeze hero power, Glacier Totem, Stasis Anchor and any other), set shockStunned = false there, so ice still looks like ice.
4. When freezeTimer counts down to 0, set shockStunned = false.
5. In the creature drawing, before the ice block branch (else if (cr.freezeTimer > 0)), add a branch for freezeTimer > 0 and shockStunned: no ice block. Draw the creature as normal with 3 to 4 small jagged yellow and pale blue lightning lines flickering around it and a faint yellow glow. Keep it small, about the creature's size.

Change nothing else: no numbers, no stun times, no game rules, no Balance Lab files, no other look.
Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-275: the Shock Trap stun is drawn as sparks, not ice."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Charger Ridge, a creature zapped by a Shock Trap shows yellow sparks for a moment, never an ice block.
3. The Glacier Totem and the Time Freeze power still show ice.
4. Sync now.

CLAUDE TESTS AFTER:
Only drawing code and the flag changed in CanvasBattleEngine.ts; sim.ts and level1.ts untouched by S-275.

---

## S-272: Show the Anchor count on Charger Ridge

Status: tested (Test 126, Studio 3540788)
Prewritten code: yes (studio-code/S-272)
Goes with: Test 125, problem 1. Run by itself. Sync now.

Why: The Rift Locks bar covers the "Rift Anchor 20/20" badge on Charger Ridge, so students can not see how much health is left.

PASTE INTO AI STUDIO:

```
Task S-272: show the Anchor count on Charger Ridge. Do only this task. S-271 must already be built.

This is prewritten code: copy studio-code/S-272 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has one FIND and REPLACE block; the FIND appears once. Do not retype, reorder or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use the .edits.txt file with the same name.
Leave alone: every other file, every number, the Rift Locks bar, speech, words and save data.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-272: Anchor count above the Anchor on Charger Ridge (studio-code/S-272)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Charger Ridge the whole "Rift Anchor 20/20" badge shows above the Anchor.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-272; screenshot at 1093 x 614 and 1366 x 768.

---

## W5-L4 Charger Ridge: the three batches (stage 2, Dec 17)

1. **Words:** S-266 (code), then S-267 (clips, needs voice credits). Sync after S-267. Then the listening page (stage 4).
2. **World:** S-268 (Rock Charger, Ember Hound, the charge and the Shock Trap), S-270 (map, waves, health), S-271 (battle orders and scout reports). Sync after S-271. **There is no S-269 to run:** its code is inside S-268 (Test 124).
3. **Fixes and balance** (stage 7): no prompts yet. The stage 6 test writes them if it finds something.

Run them in this order. Each prompt says which Studio files to touch. The Studio must be at the commit after S-265 (0ae08ce or later with no other W5 changes).

---

## S-266: Charger Ridge words

Status: tested (Studio 8f155db, Test 124)
Prewritten code: yes (studio-code/S-266)
Goes with: W5-L4 stage 3 (Build A, Words). Run first.

Why: World 5 needs its fourth level: air, are, ear and eer words, runes, rule cards and speech rules. air and are say /ɛr/; ear and eer say /ɪr/.

PASTE INTO AI STUDIO:

```
Task S-266: Charger Ridge words. Do only this task.

This is prewritten code: copy studio-code/S-266 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/buildGround.ts, src/lib/audio.ts, src/lib/speech.ts, src/lib/tapCheck.ts, src/game/sprites.ts, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx, src/components/QuickVoiceCheckModal.tsx: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Do not copy the .patch file or the test file.
Leave alone: every other file, save data, every other level and every screen layout. Record no clips in this task.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-266: W5-L4 Charger Ridge words (studio-code/S-266)." Add to the "Mr. Scott's decisions" section of BUILD.md: "W5-L4 Charger Ridge teaches air and are (one sound, /ɛr/) and ear and eer (one sound, /ɪr/). The ear lock uses real words only. bear, pear, wear, earth, learn, heard, early and search stay heart words."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The map shows Charger Ridge after Obsidian Hall. It still looks like Obsidian Hall until S-270. Words use air, are, ear or eer, plus review words. Voices may be the computer voice until S-267.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-266; s266.test.mts 11 of 11.

---

## S-267: Charger Ridge clips

Status: tested (Studio 8f155db, Test 124)
Prewritten code: no (audio only)
Goes with: W5-L4 stage 3. Run after S-266. Sync now.

Why: Every new word, two new sound tiles and four rule lines need a recorded voice.

PASTE INTO AI STUDIO:

```
Task S-267: Charger Ridge clips. Audio only: change no code. Do only this task. S-266 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every word, as in BUILD.md section 5. Pack word clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 143. The full list and how each one sounds is docs/drafts/w5l4-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every word in that file that has no clip yet. Watch these:
   - air, are and the like say /ɛr/ as in chair and care. ear and eer say /ɪr/ as in near and deer. These two sounds are different: chair is not cheer.
   - Made-up choices must be clearly different from the real word. Say exactly the sound spelling in the file.
   - bear and pear say /ɛr/ (heart words). earth, learn, heard and search keep their old clips.
2. Sound clips, 2, in the words manifest, the same length and loudness as the existing snd:aw clip. Just the sound, no word.
   snd:air: the sound in chair and care (/ɛr/).
   snd:ear: the sound in near and deer (/ɪr/).
3. Rule clips, 4, with exactly this text:
   rule.air.v1: "When a, i and r come together, they make one sound: air, like in chair. air and are say the same sound."
   rule.are.v1: "When a, r and e come together, they make one sound: are, like in care. The e is silent. air and are say the same sound."
   rule.ear.v1: "When e, a and r come together, they often say ear, like in near. ear and eer say the same sound."
   rule.eer.v1: "When e, e and r come together, they make one sound: eer, like in deer. ear and eer say the same sound."
4. Run npm run check:audio. No clip added in this task may be reported.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-267: Charger Ridge word clips, snd:air, snd:ear, rule.air.v1, rule.are.v1, rule.ear.v1, rule.eer.v1."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio reports none of the new clips.
2. In Charger Ridge, tap several words: each plays a recorded voice. chair and cheer sound different.
3. Miss a chair or deer word on purpose: the rule card plays its recorded line.
4. Sync now.

CLAUDE TESTS AFTER:
Manifests hold the 143 words, 2 sound tiles and 4 rule ids, no older clip moved; s271.test.mts with CLIPS=1; rebuild the listening page and the learning card page (stage 4).

---

## S-268: Rock Charger, Ember Hound, the charge and the Shock Trap

Status: tested (Studio ad7dbb9, Test 125)
Prewritten code: yes (studio-code/S-268)
Goes with: W5-L4 stage 5 (Build B, World). Run next. It includes the Shock Trap (the old S-269).

Why: The level teaches a beast that charges when shot. The Rock Charger runs at double speed for 2 seconds after the first hit, then walks for 3 seconds. The Ember Hound is a fast pack that fire does little to. The Shock Trap is the new answer: it sits on the road, hurts every ground creature in it, and stuns them every few seconds. A stun stops a charge.

PASTE INTO AI STUDIO:

```
Task S-268: Rock Charger, Ember Hound, the charge and the Shock Trap. Do only this task. S-266 must already be built.

Part A, code (prewritten): This is prewritten code: copy studio-code/S-268 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/balance/sim.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Do not copy the .patch file.
The Shock Trap code is in these same files. Its picture (src/assets/images/sprite_shock_trap_1797476106988.jpg) is already in the project. There is no separate S-269 task.
Leave alone: every other file, every number, speech, words, save data and every other creature.

Part B, looks (yours, after Part A). Only the places marked "S-268 look" in CanvasBattleEngine.ts and how these two are drawn: a short dust trail behind a charging Rock Charger and a "CHARGE!" word that already shows; the draw size and bob of the Rock Charger and the Ember Hound. The Ember Hound has its own picture now, banked as src/assets/images/sprite_ember_hound_1797513833295.jpg. In src/game/sprites.ts, change only the emberhound line (and its stand-in comment) from the Rime Hound picture to that file. Do not tint it. If you cannot find the file, leave the line as it is and tell Mr. Scott. No flashing; with calm motion on, no dust. Change no number that changes the fight.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-268: Rock Charger, Ember Hound, the charge and the Shock Trap (studio-code/S-268)." Add to the "Mr. Scott's decisions" section of BUILD.md: "The Rock Charger charges: the first shot that hurts it starts a 2 second sprint at double speed, then it walks for 3 seconds and no hit starts a new sprint. A stun or a Stone Golem hold ends the sprint. Damage over time never starts a sprint."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows on a level yet. That comes with S-270.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-268 apart from look lines; Lab chargecheck (charge and trap stun); browser sprint check and trap placement.

---

## S-270: Charger Ridge map, waves and health

Status: tested (Studio ad7dbb9, Test 125)
Prewritten code: yes (studio-code/S-270)
Goes with: Run after S-268.

Why: Charger Ridge still borrows the Obsidian Hall map and waves.

PASTE INTO AI STUDIO:

```
Task S-270: Charger Ridge map, waves and health. Do only this task. S-268 must already be built.

This is prewritten code: copy studio-code/S-270 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy the .patch file.
Leave alone: every other file. Do not move any point on the map.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-270: Charger Ridge map, waves and health (studio-code/S-270)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Charger Ridge shows your painting with two roads, and the Shock Trap is on the tower bar.
3. You can not put a tower on a road or in the gorge. A Shock Trap can go on either road.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-270; w5l4_play.py map and wave checks.

---

## S-271: Charger Ridge battle orders and scout reports

Status: tested (Studio ad7dbb9, Test 125)
Prewritten code: yes (studio-code/S-271)
Goes with: Run after S-270. Sync now.

Why: Charger Ridge needs its own 48 battle orders and six scout reports.

PASTE INTO AI STUDIO:

```
Task S-271: Charger Ridge battle orders and scout reports. Do only this task. S-270 must already be built.

This is prewritten code: copy studio-code/S-271 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy the .patch file or the test file.
Leave alone: every other file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-271: Charger Ridge battle orders and scout reports (studio-code/S-271)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Charger Ridge on Normal: a scout card shows before Wave 3, and a Battle Order card shows between other waves.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-271; s271.test.mts with clips; w5l4_play.py at both sizes; stage 6 test report with the ranked problem list.

---

## Two scans and the Seal record: one batch (Dec 17, later)

Mr. Scott's decision (Dec 17): only two scans, the baseline (three parts in World 1) and one end scan, the same test; fluency in between comes from the Rift Seals. Run S-264, then S-265. Sync once, after S-265. Both are logic only; students see no change.

---

## S-264: Only two Rift Scans

Status: tested (Studio c44eb54, Test 123)
Prewritten code: yes (studio-code/S-264)
Goes with: Mr. Scott's Dec 17 decision (two scans only). Run first.

Why: no re-scans after boss levels. The baseline and one end scan are compared; the Rift Seals give the fluency in between.

PASTE INTO AI STUDIO:

```
Task S-264: Only two Rift Scans. Do only this task.

This is prewritten code: apply studio-code/S-264/riftScan.ts.edits.txt from the jimmaoscott-lang/rift-runners repo to src/lib/riftScan.ts exactly. Read its README.md first. It lists FIND and REPLACE blocks; apply them in order, each FIND appears once. If a FIND is not in the file, stop and tell Mr. Scott. Do not copy the test file.
Leave alone: every other file and every screen. The Teacher settings button "Start a Rift Scan" stays as it is: it is how a teacher gives the end scan.

In the "Mr. Scott's decisions" section of BUILD.md, replace the end of the Rift Scan placement entry ("No re-scan after W1-L5; the first re-scan is after the World 2 boss. Teacher scans and re-scans run whole.") with: "Only two scans (Mr. Scott, Dec 17): the baseline in three parts in World 1, and one end scan, the same test in one sitting. No re-scans after boss levels. The end scan comes after the final world's boss once it is built; until then a teacher gives it with Start a Rift Scan. Fluency between the two scans comes from the Rift Seals."

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-264: only two Rift Scans (studio-code/S-264)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing looks different. Do not sync yet.

CLAUDE TESTS AFTER:
riftScan.ts equals the S-264 edits; s264.test.mts 8 of 8.

---

## S-265: Rift Seal record keeps the cold read

Status: tested (Studio c44eb54, Test 123)
Prewritten code: yes (studio-code/S-265)
Goes with: run after S-264. Sync after this one.

Why: when a student taps Read it again, the record kept only the newest read, so a practiced re-read replaced the cold first read and the Sheet's words a minute came out too high. This keeps the first read and adds the read count, the best re-read, the missed words and whether it was the first read of that passage ever.

PASTE INTO AI STUDIO:

```
Task S-265: Rift Seal record keeps the cold read. Do only this task. S-264 must already be built.

This is prewritten code: apply the .edits.txt files in studio-code/S-265 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each lists FIND and REPLACE blocks; apply them in order, each FIND appears once. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/teacherReport.ts: teacherReport.ts.edits.txt
- src/components/RiftSealScreen.tsx: RiftSealScreen.tsx.edits.txt
Do not copy the .mts files.
Leave alone: every screen and what the student sees on the Rift Seal (first read, this read, personal best, Words to practice), the Sheet script and every other file.

Add to the "Mr. Scott's decisions" section of BUILD.md: "Rift Seal record (Mr. Scott, Dec 17; built from studio-code/S-265): a level record's Seal part keeps the battle's first read (the cold read), plus the number of reads, the best words a minute of any re-read, the words missed in the first read, and whether it was the student's first read of that passage."

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-265: Rift Seal record keeps the cold read (studio-code/S-265)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. A Rift Seal still reads and shows its result as before.
3. Sync now.

CLAUDE TESTS AFTER:
The two files equal the S-265 edits; s265.test.mts 7 of 7; Sheet script check with make_seal_record.mts 25 of 25.

---

## Rift Scan in three parts: one batch (Dec 17)

Mr. Scott's decision (Dec 17): students play World 1 Level 1 before any scan; the baseline comes in three short parts, after Levels 1, 2 and 3. Run S-261, then S-262, then S-263. Sync once, after S-263. Design: docs/RIFT-SCAN.md.

---

## S-261: Rift Scan in three parts (logic)

Status: tested (Studio e9dde1c, Dec 17)
Prewritten code: yes (studio-code/S-261)
Goes with: CHECKLIST "Rift Scan in three pieces". Run first.

Why: a reading test before any play may turn students off. The scan moves after Level 1 and splits into three parts of about 3 to 4 minutes.

PASTE INTO AI STUDIO:

```
Task S-261: Rift Scan in three parts, the logic. Do only this task.

This is prewritten code: copy studio-code/S-261 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Do not retype, reorder or change anything.
1. Copy studio-code/S-261/riftScan.ts whole over src/lib/riftScan.ts.
2. Apply studio-code/S-261/teacherReport.ts.edits.txt to src/lib/teacherReport.ts. It lists FIND and REPLACE blocks; apply them in order, each FIND appears once. If a FIND is not in the file, stop and tell Mr. Scott.
Do not copy the .mts test files.
Leave alone: every other file, every screen, the words, the stories, the questions, save data of other features, and the Sheet script. The scan screen changes in the next task (S-262).

Add this to the "Mr. Scott's decisions" section of BUILD.md: "Rift Scan placement (Mr. Scott, Dec 17): no scan before World 1 Level 1. The first scan comes in three short parts, after wins on W1-L1, W1-L2 and W1-L3 (four word groups and one story each; the stop rules carry across parts; 10 cogs for finishing each part, never more for being right). One scan record is sent after the last part. No re-scan after W1-L5; the first re-scan is after the World 2 boss. Teacher scans and re-scans run whole. Built from studio-code/S-261 and S-262."

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-261: Rift Scan in three parts, logic (studio-code/S-261)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. With a runner code saved and no level won, no scan shows and Level 1 starts. (Until S-262 the scan after a Level 1 win still runs whole. That is expected.)
3. Do not sync yet.

CLAUDE TESTS AFTER:
riftScan.ts equals studio-code/S-261 exactly; teacherReport.ts equals the edits; s261.test.mts 79 of 79.

---

## S-262: Rift Scan in three parts (screen)

Status: tested (Studio e9dde1c, Dec 17)
Prewritten code: yes, as a starting point (studio-code/S-262)
Goes with: run after S-261.

Why: the scan screen has to show which part this is, say when the next part comes, and pay the cogs.

PASTE INTO AI STUDIO:

```
Task S-262: Rift Scan in three parts, the screen. Do only this task. S-261 must already be built.

Apply the prewritten edits from studio-code/S-262 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/RiftScanScreen.tsx: RiftScanScreen.tsx.edits.txt
- src/App.tsx: App.tsx.edits.txt
- src/components/SettingsModal.tsx: SettingsModal.tsx.edits.txt

What the student sees (exact text comes from SCAN_TEXT in src/lib/riftScan.ts; do not retype it):
1. Part intro: the title "Calibrating your rift gear", then "Gear check, part 1 of 3. A few words and one short story. There is no timer." (part 2 and 3 say 2 and 3). Spanish line under it when Spanish captions are on.
2. End of part 1 or 2: "Part 1 of 3 done" (or 2), then "Nice work, runner. The next part comes after your next level." Then "You earned 10 cogs for finishing." Spanish lines under each when Spanish captions are on.
3. End of the last part: "Gear calibrated", "Thanks, runner. Your gear is ready.", then the cogs line.
4. The done speaker reads the done line, then the cogs line.
5. Next level on the results screen: when a scan part is due, it goes to the title screen with the next level picked, and the part shows there.
6. Teacher Mode, Settings, Teacher report: "Rift Scan due:" shows words such as "Baseline part 2 of 3", and a new row "Baseline parts done: 1 of 3".

You may restyle the cogs line to match the skin shop's look (a cog icon is fine). Keep it under the done line, readable, with no score or percent anywhere on the scan.
Leave alone: the word check, the stories, the questions, the Rift Seal reader, scoring, the progress bar logic, Escape and close behavior, the Spanish question and code card order, and every other screen.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-262: Rift Scan in three parts, screen (studio-code/S-262)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On a fresh browser with a runner code: win Level 1, press Next level. The title screen shows "Gear check, part 1 of 3". Finish it: "Part 1 of 3 done" and "You earned 10 cogs for finishing." Open Skins: 10 more cogs than before.
3. Win Level 2: part 2 shows. Win Level 3: part 3 ends on "Gear calibrated".
4. Do not sync yet.

CLAUDE TESTS AFTER:
The three files equal the S-262 edits (looks may differ); tools/studio-tests/s261.py at 1366 x 768 and 1093 x 614 (74 of 74 each on the scratch build); s219_221.py for the older scan paths (teacher scan, mic path).

---

## S-263: Rift Scan part clips

Status: tested (Studio e9dde1c, Dec 17)
Prewritten code: no (audio only)
Goes with: run after S-262. Sync now (end of the batch).

Why: every line on the scan has a speaker, and each must play a recorded voice.

PASTE INTO AI STUDIO:

```
Task S-263: Rift Scan part clips. Audio only: change no code. Do only this task. S-262 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda, as in BUILD.md section 5, like the other scan lines. Append to the end of public/assets/audio/ui/sprite.mp3 and add each id to its manifest. Do not move or re-record any existing clip. Record exactly this text:
   scan.part1: "Gear check, part 1 of 3. A few words and one short story. There is no timer."
   scan.part2: "Gear check, part 2 of 3. A few words and one short story. There is no timer."
   scan.part3: "Gear check, part 3 of 3. A few words and one short story. There is no timer."
   scan.partDone: "Nice work, runner. The next part comes after your next level."
   scan.cogs: "You earned 10 cogs for finishing."
Say "1 of 3" as "one of three".

Then run npm run check:audio (none of the five may be reported), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-263: Rift Scan part clips scan.part1, scan.part2, scan.part3, scan.partDone, scan.cogs."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio reports none of the five.
2. On a part intro and a part done screen, the speaker plays a recorded voice (not the computer voice).
3. Sync now.

CLAUDE TESTS AFTER:
The ui manifest holds the five ids, no older clip moved; each speaker plays its own clip in the browser; the listening page gets the five under Changed only (rebuild it).

---

## W5-L3 Obsidian Hall: the two batches (stage 2, Dec 16)

1. **Words:** S-253 (code), then S-254 (clips, needs voice credits). Sync after S-254. Then the listening page (stage 4).
2. **World:** S-255, S-256, S-257. Sync after S-257.
3. **Fixes and balance** (stage 7): no prompts yet. The stage 6 test writes them if it finds something.

---

## S-253: Obsidian Hall words

Status: tested (Studio 2ab9d36, Test 118)
Prewritten code: yes (studio-code/S-253)
Goes with: W5-L3 stage 3 (Build A, Words). Run first.

Why: World 5 needs its third level: ore, oar and w rule words, runes, rule cards and speech rules.

PASTE INTO AI STUDIO:

```
Task S-253: Obsidian Hall words. Do only this task.

This is prewritten code: copy studio-code/S-253 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/buildGround.ts, src/lib/audio.ts, src/lib/speech.ts, src/lib/tapCheck.ts, src/game/sprites.ts, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx, src/components/QuickVoiceCheckModal.tsx: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Do not copy w5l3-words.ts or the test file.
Leave alone: every other file, save data, every other level and every screen layout. Record no clips in this task.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-253: W5-L3 Obsidian Hall words (studio-code/S-253)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The map shows Obsidian Hall after Lava Steps. It still looks like Lava Steps until S-256. Words use ore, oar or the w rule, plus review words. Voices may be the computer voice until S-254.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-253; s253.test.mts 9 of 9.

---

## S-254: Obsidian Hall clips

Status: tested (Studio 2ab9d36, Test 118)
Prewritten code: no (audio only)
Goes with: W5-L3 stage 3. Run after S-253. Sync now.

Why: Every new word and three rule lines need a recorded voice.

PASTE INTO AI STUDIO:

```
Task S-254: Obsidian Hall clips. Audio only: change no code. Do only this task. S-253 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every word, as in BUILD.md section 5. Pack word clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 165. The full list and how each one sounds is docs/drafts/w5l3-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every word in that file that has no clip yet. Watch these:
   - or, ore and oar all say the or of corn: for, more, roar.
   - a after w says short o: want sounds like "wont". ar after w says or: war sounds like "wor". or after w says er: word sounds like "werd".
   - Made-up choices must be clearly different from the real word. Say exactly the sound spelling in the file.
2. No new sound clips. The tiles use sounds already recorded.
3. Rule clips, 3, with exactly this text:
   rule.ore.v1: "When o, r and e come together, they make one sound: ore, like in more. The e is silent. or, ore and oar all say the same sound."
   rule.oar.v1: "When o, a and r come together, they make one sound: oar, like in roar. or, ore and oar all say the same sound."
   rule.w.v1: "A w can change the vowel after it. a after w says short o, as in want. ar after w says or, as in war. or after w says er, as in word."
4. Run npm run check:audio. No clip added in this task may be reported.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-254: Obsidian Hall word clips, rule.ore.v1, rule.oar.v1, rule.w.v1."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio reports none of the new clips.
2. In Obsidian Hall, tap several words: each plays a recorded voice.
3. Miss a want or war word on purpose: the rule card plays its recorded line.
4. Sync now.

CLAUDE TESTS AFTER:
Manifests hold the 165 words and 3 rule ids, no older clip moved; s253.test.mts with clips; rebuild the listening page and the learning card page (stage 4).

---

## S-255: Prism Tower, Obsidian Knight and Smoke Shade

Status: tested (Studio 2ab9d36, Test 118)
Prewritten code: yes (studio-code/S-255)
Goes with: W5-L3 stage 5 (Build B, World). Run after S-254.

Why: The level teaches a shielded knight and a hidden shade. The Prism Tower is the new answer.

PASTE INTO AI STUDIO:

```
Task S-255: Prism Tower, Obsidian Knight and Smoke Shade. Do only this task. S-253 must already be built.

Part A, code (prewritten): This is prewritten code: copy studio-code/S-255 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/balance/sim.ts, src/balance/bot.ts, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts, src/components/BattleHUD.tsx: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Do not copy the test file.
Leave alone: every other file, every number, speech, words, save data and every other tower.

Part B, looks (yours, after Part A). Only the places marked "S-255 look" in CanvasBattleEngine.ts and how these three are drawn: the Prism's beams (rainbow colored light; Solar Prism gold), a glassy shimmer on the Obsidian Knight when its shield halves a hit, and the draw size or bob of the knight and the shade. No flashing; with calm motion on, no shimmer or sparks. Change no number that changes the fight.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-255: Prism Tower, Obsidian Knight, Smoke Shade (studio-code/S-255)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows on a level yet. That comes with S-256.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-255 apart from look lines; s255.test.mts 4 of 4; no fight number changed by Part B.

---

## S-256: Obsidian Hall map, waves and health

Status: tested (Studio 2ab9d36, Test 118)
Prewritten code: yes (studio-code/S-256)
Goes with: Run after S-255.

Why: Obsidian Hall still borrows the Lava Steps map and waves.

PASTE INTO AI STUDIO:

```
Task S-256: Obsidian Hall map, waves and health. Do only this task. S-255 must already be built.

This is prewritten code: copy studio-code/S-256 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Leave alone: every other file. Do not move any point on the map.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-256: Obsidian Hall map, waves and health (studio-code/S-256)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Obsidian Hall shows your painting with two roads, and the Prism Tower is on the tower bar.
3. You can not put a tower on a pillar or a road.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-256; w5l3_play.py map and wave checks.

---

## S-257: Obsidian Hall battle orders and scout reports

Status: tested (Studio 2ab9d36, Test 118)
Prewritten code: yes (studio-code/S-257)
Goes with: Run after S-256. Sync now.

Why: Obsidian Hall needs its own 48 battle orders and six scout reports.

PASTE INTO AI STUDIO:

```
Task S-257: Obsidian Hall battle orders and scout reports. Do only this task. S-256 must already be built. Record no clips.

This is prewritten code: copy studio-code/S-257 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy the test file.
Leave alone: every other file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-257: Obsidian Hall battle orders and scout reports (studio-code/S-257)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Obsidian Hall, a scout report shows before Wave 3 and a battle order before Wave 4, in Obsidian Hall words.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-257; s257.test.mts with CLIPS=1; w5l3_play.py all checks at both sizes; golden plans for older levels unchanged.

---

## S-260: Fit all six weapons on the bottom bar

Status: tested (Test 121, Studio 409fc2f)
Prewritten code: no (look only; Claude tried these class changes on a scratch copy of Studio 0bbd5ef)
Goes with: Test 120. Run after S-259 and S-252, then sync once.

Why: the 6th weapon card is cut off under the Loadout button at laptop and Chromebook 125% widths once the kill totals get long.

PASTE INTO AI STUDIO:

```
Task S-260: fit all six weapons on the bottom bar. Look only. Do only this task.

In src/App.tsx, the footer "Compact Bottom Defender Bar". Change class names only:
1. The row that holds data-tut="defender-bar", Loadout and Intel: add flex-1. Add flex-1 to the data-tut="defender-bar" div too.
2. Each weapon card button: replace shrink-0 with min-w-0 flex-1 basis-0 max-w-[230px], so the six cards share the width equally.
3. The card's text column: add min-w-0.
4. The weapon name and the Spanish name: remove max-w-[126px], xl:max-w-none and xl:whitespace-nowrap, so long names wrap to a second line.
5. The price and Total line: add flex-wrap, so Total drops under the price when the card is narrow. Remove the "·" dot between them.
6. The placement guidance block on the right side: replace 2xl:flex with min-[1800px]:flex, so it shows only on very wide screens.

Leave alone: which six weapons show, their order, Loadout, Intel, taps, the tutorial spotlight, all words and numbers, and every other file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-260: six weapon cards fit on the bottom bar."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On the Obsidian Hall screen all six weapons show in full, with no sideways scroll bar.
3. Sync now.

CLAUDE TESTS AFTER:
At 1920, 1536, 1440, 1366 and 1093 wide, long kill totals, Spanish on and off: bar scrollWidth equals clientWidth.

---

## S-259: Re-record grirn and war (Fixes batch)

Status: built (Studio 409fc2f, Test 121: only grirn and war moved); Mr. Scott still listens to the two
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's listening list, Dec 16 (Lava Steps and Obsidian Hall, stage 4). Run it, then S-252, then sync once.

Why: Mr. Scott marked both clips wrong. The sound spellings are right, so only the takes are bad.

PASTE INTO AI STUDIO:

```
Task S-259: re-record 2 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, all other word and sound clips, the "es" Spanish audio, UI sounds and rule clips, word lists and levels.

Record in Leda's voice, American English, each from a new take.
1. "grirn" /ɡɹɝn/. A made-up word. gr as in "green", then the ir of "bird", then n. Rhymes with "burn" and "turn". One syllable. Must not sound like "grin", "green", "grain" or "girn".
2. "war" /wɔɹ/. Rhymes with "for" and "more". Must not rhyme with "car" and must not sound like "wire", "were" or "jar".

If the voice keeps the wrong sound with the plain spelling, give it a hint spelling for the take (for example "grurn" and "wor") and keep the clip's key name exactly as it is.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Append the new takes to the end of the sprite; do not move any other clip.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-259: re-recorded grirn and war from Mr. Scott's listening list" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Then run S-252 and sync once.
3. After Claude rebuilds the listening page: Changed only shows grirn and war, and both sound right.

CLAUDE TESTS AFTER:
Only those 2 manifest entries move; check:audio does not report them; listening page rebuilt with the 2 under Changed only.

---

## S-258: Twin Laser second beam does damage

Status: built and checked (Studio 0bbd5ef equals studio-code/S-258)
Prewritten code: yes (studio-code/S-258)
Goes with: Test 117 problem 1. Sync after it.

Why: students pay 200 crystals for a second beam that does nothing.

PASTE INTO AI STUDIO:

```
Task S-258: Twin Laser second beam. Do only this task.

This is prewritten code: copy studio-code/S-258 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/balance/sim.ts: use the .edits.txt file with the same name.
Leave alone: every other file, every number, the beam drawings, words and save data.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-258: Twin Laser second beam does damage (studio-code/S-258)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a World 5 level, buy a Twin Laser: both creatures under the two beams lose health.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-258; s258_play.py 7 of 7.

---

## S-252: Keep the scout card's Got it button on screen

Status: tested (Test 121, Studio 409fc2f)
Goes with: Test 116 problem 1. Run it any time; it can wait for the re-records.

PASTE INTO AI STUDIO:

```
Task S-252: scout card button. Do only this task.

In src/components/ScoutReportCard.tsx, the last step (the one with data-testid "scout-report-got-it"): on a 1093 x 614 screen the Got it button sits below the visible card. Keep the button pinned to the bottom of the card so it is always visible without scrolling (sticky bottom, with the card's background behind it so pictures scroll underneath). Do the same for nothing else.
Leave alone: the pay, the question, the timing, all words and every other file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-252: scout card Got it button stays on screen."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Miss a scout question on a Chromebook: Got it shows without scrolling.

CLAUDE TESTS AFTER:
Scout miss path at 1093 x 614 and 1366 x 768, Spanish captions on: the button is inside the visible card.

---

## W5-L2 Lava Steps: the three batches (stage 2, Dec 15; reordered the same day, no voice credits until Dec 16)

1. **Dec 15, code only, no voice needed:** S-246, S-247A, S-248, S-249, S-250, S-251. Sync once after S-251. New words use the computer voice until S-247B.
2. **Dec 16, after the voice limit resets:** S-231B (8 cutscene lines), then S-247B (Lava Steps clips). Sync. Then the listening page (stage 4).
3. **Fixes and balance** (stage 7): no prompts yet. The stage 6 test writes them if it finds something, plus any re-records from the listening list.

---

## S-246: Lava Steps words

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: yes (studio-code/S-246)
Goes with: W5-L2 stage 3 (Build A, Words). Run first.

Why: World 5 needs its second level: er, ir and ur words, runes, rule cards and the speech rules for the one sound all three share.

PASTE INTO AI STUDIO:

```
Task S-246: Lava Steps words. Do only this task.

This is prewritten code: copy studio-code/S-246 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/buildGround.ts, src/lib/audio.ts, src/lib/speech.ts, src/lib/tapCheck.ts, src/game/sprites.ts, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx, src/components/QuickVoiceCheckModal.tsx: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Do not copy w5l2-words.ts or the test file.
Leave alone: every other file, save data, every other level and every screen layout. Record no clips in this task.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-246: W5-L2 Lava Steps words (studio-code/S-246)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The map shows Lava Steps after Cinder Gate. It opens and the words use er, ir or ur. Voices may be the computer voice until S-247B.
3. Do not sync yet; S-247A comes next.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-246 applied to ddc9d71; s246.test.mts 8 of 8; golden plans for W5-L1 and W4-L4 unchanged.

---

## S-247A: Lava Steps battle orders and scout reports (code only)

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: yes (studio-code/S-247)
Goes with: W5-L2 stage 3. Run after S-246. No voice credits needed. Do not sync yet.

Why: Lava Steps needs its 48 battle orders and six scout reports. The recordings are a separate task (S-247B).

PASTE INTO AI STUDIO:

```
Task S-247A: Lava Steps battle orders and scout reports, code only. Do only this task. S-246 must already be built. Record no clips; that is task S-247B.

This is prewritten code: copy studio-code/S-247 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts: battleOrders.ts.edits.txt
- src/data/scoutReports.ts: new file, copy scoutReports.ts whole. No card shows it yet; that is a later task.
Do not copy the test file.
Leave alone: every other file in Part A.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-247A: Lava Steps battle orders (48) and scout reports (6), code only (studio-code/S-247)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Do not sync yet.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-247 applied to S-246; s247.test.mts.

---

## S-247B: Lava Steps clips

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: no (audio only)
Goes with: W5-L2 stage 3. S-247A must already be built. Sync now.

Why: every new word, three new sounds and three rule lines need a recorded voice.

PASTE INTO AI STUDIO:

```
Task S-247B: Lava Steps clips. Audio only: change no code. Do only this task. S-247A must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every word, as in BUILD.md section 5. Pack word clips and sound clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 194. The full list and how each one sounds is docs/drafts/w5l2-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every word in that file that has no clip yet. Watch these:
   - er, ir and ur all say the er of her. her, sir and fur have the same vowel.
   - Made-up choices with ar say the ar of car, and with or say the or of corn. Keep them clearly apart from the er words: her and har, per and par, term and tarm are different clips.
   - A final se says s (nurse, purse, verse). A final ve says v (serve, nerve, curve). A final ge says j (merge, urge, surge).
   - here says "heer" and are says "ar".
2. Sound clips, 3, in the words manifest, the same length and loudness as the existing snd:aw clip. Just the sound, no word.
   snd:er: the sound in her and bird (/ɝ/).
   snd:squ: the start of squirm (/skw/).
   snd:nt: the end of burnt (/nt/).
3. Rule clips, 3, with exactly this text:
   rule.er.v1: "When r comes after e, the two letters make one sound: er, like in her. er, ir and ur all say the same sound."
   rule.ir.v1: "When r comes after i, the two letters make one sound: ir, like in bird. er, ir and ur all say the same sound."
   rule.ur.v1: "When r comes after u, the two letters make one sound: ur, like in turn. er, ir and ur all say the same sound."
4. Run npm run check:audio. No clip added in this task may be reported.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-247B: Lava Steps word clips, snd:er, snd:squ, snd:nt, rule.er.v1, rule.ir.v1, rule.ur.v1."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio reports none of the new clips.
2. In Lava Steps, tap several words (any choice, any rune): each plays a recorded voice, never the computer voice.
3. Miss an er word on purpose: the rule card plays its recorded line and the er tile plays its sound.
4. Sync now.

CLAUDE TESTS AFTER:
s247.test.mts with CLIPS=1; s246.test.mts with the sounds; manifests hold the new words, 3 sounds and 3 rule ids, no older clip moved; check the rule lines word for word against level1.ts; rebuild the listening page and the learning card page (stage 4).

---

## S-248: Rocket Launcher, Lava Drake and Spark Mite

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: yes (studio-code/S-248)
Goes with: W5-L2 stage 5 (Build B, World). Run first in the batch.

Why: The level teaches an armored flier. The Rocket Launcher is the new answer; the Lava Drake and the Spark Mite are the new creatures.

PASTE INTO AI STUDIO:

```
Task S-248: Rocket Launcher, Lava Drake and Spark Mite. Do only this task.

Part A, code (prewritten): copy studio-code/S-248 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/balance/sim.ts, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts, src/components/BattleHUD.tsx: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Leave alone: every other file, every number, speech, words, save data and every other tower.

Part B, looks (yours, after Part A). Only the places marked "S-248 look" in CanvasBattleEngine.ts and how these three are drawn: the rocket in flight, its burst, and the draw size or bob of the Lava Drake and Spark Mite. Bunker Buster's rocket should look heavier than the plain one. No flashing; with calm motion on, no trails or sparks. Change no number that changes the fight.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-248: Rocket Launcher, Lava Drake, Spark Mite (studio-code/S-248)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows on a level yet. That comes with S-251.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-248 apart from look lines; no fight number changed by Part B.

---

## S-249: Lava Steps map

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: yes (studio-code/S-249)
Goes with: Run after S-248.

Why: Lava Steps still shows the Cinder Gate map.

PASTE INTO AI STUDIO:

```
Task S-249: Lava Steps map. Do only this task. S-248 must already be built.

This is prewritten code: copy studio-code/S-249 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Leave alone: every other file. Do not move any point on the map.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-249: Lava Steps map (studio-code/S-249)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Lava Steps shows its own painting with one road and one bridge.
3. You can not put a tower on the lava, or a Stone Golem on the bridge.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-249; s248_251_play.py map checks.

---

## S-250: Scout report card

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: yes (studio-code/S-250) for the logic; AI Studio writes the card
Goes with: Run after S-249.

Why: From Lava Steps on, some gaps between waves show a scout report: the student reads which creatures are coming and answers one question.

PASTE INTO AI STUDIO:

```
Task S-250: Scout report card. Do only this task. S-247A and S-249 must already be built.

Part A, code (prewritten): copy studio-code/S-250 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/scoutReport.ts: new file, copy scoutReport.ts whole.
- src/App.tsx: App.tsx.edits.txt. The build fails until Part B makes the card file.
Do not copy the test file.

Part B, the card (yours): new file src/components/ScoutReportCard.tsx, exporting ScoutReportCard. App.tsx already passes it: level, report, difficulty, speakMode, spanishCaptions, textSize, onPay, onClose.
Build it like src/components/BattleOrderCard.tsx (same place, same size, same text sizes, same tap-a-word and Hear behavior, stop audio on close), with a teal or cyan accent so students can tell the two apart. Title: "Scout Report".
Step 1, read:
- Show report.text with scoutTokens(report.text) from ../lib/scoutReport. Every word is a button that plays sound.speakWord(word). A Hear button reads all the words in order.
- Under it: "Tap any word to hear it." Then: "Read the report. Then tap Ready." With Spanish captions on, add "Toca cualquier palabra para oírla." and "Lee el informe. Luego toca Listo."
- Ready button: call onPay(scoutReadPay(level, speakMode)) once, then go to step 2.
Step 2, question:
- The report stays on screen and can still be tapped.
- Show SCOUT_QUESTION from ../data/scoutReports ("What will come first?"). Spanish caption: "¿Qué va a venir primero?"
- Three big choice buttons in the order from scoutChoices(report), worked out once per card. Each has a small speaker button that says the word without picking it.
- Right answer: onPay(scoutQuestionPay(level, speakMode, 'first')), or 'second' if it was the second try.
- Wrong answer: if battleOrderAllowsSecondTry(difficulty) and it was the first try, grey that choice out, show "Try again" and pay nothing yet. In every other case onPay(scoutQuestionPay(level, speakMode, 'miss')) and show which choice was right.
- Pay the question only once.
Step 3, done:
- Show the crystals earned, then the pictures of the creatures in report.named, left to right in that order, using the creature sprites the game already has. Pictures never show before the student answers.
- A "Got it" button closes the card (onClose). After a right answer the card also closes by itself after 3 seconds.
data-testid names: scout-report-card, scout-report-hear-all, scout-report-ready, scout-report-choice-<word>, scout-report-got-it.
No timer on reading or answering. No flashing. The battle does not pause (same as battle orders).

Leave alone: BattleOrderCard.tsx, every number, the files from Part A after copying them.
Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-250: scout report card (studio-code/S-250 plus ScoutReportCard.tsx)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Lava Steps on Normal, a Scout Report card shows before Wave 3 and a battle order before Wave 4.
3. Every word can be tapped and heard. No creature picture shows until you answer.
4. The card fits at your Chromebook's zoom with no sideways scroll.

CLAUDE TESTS AFTER:
s250.test.mts 5 of 5; play the card at both sizes (pay once, second try on Expert, pictures after the answer, Spanish lines); update s248_251_play.py to read the answer from the report data.

---

## S-251: Lava Steps waves and health

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: yes (studio-code/S-251)
Goes with: Run last. Sync now.

Why: This gives Lava Steps its own battle.

PASTE INTO AI STUDIO:

```
Task S-251: Lava Steps waves and health. Do only this task. S-248 to S-250 must already be built.

This is prewritten code: copy studio-code/S-251 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt
Leave alone: every other file and every number.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-251: Lava Steps waves and health (studio-code/S-251)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Lava Steps starts with 640 crystals and the Rocket Launcher in the bar. Lava Drakes fly in from Wave 1; Spark Mites rush in from Wave 2.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-248 to S-251 apart from look files; s248_251_play.py at both sizes; golden plans for W5-L1 and W4-L4 unchanged; rerun built.mts smart and careless plans.

---

## W5-L1 Cinder Gate: the three batches (stage 2, Dec 15)

Run in this order. Each batch is one AI Studio sitting and ends in a sync.

1. **Words** (stage 3): S-233, then S-234. Sync after S-234. Then the listening page (stage 4).
2. **World** (stage 5): S-235, S-236, S-237, S-238. Sync once after S-238. The map and the three pictures are already banked (Studio d8e5568), so nothing here needs new art. AI Studio's time goes to how the Cryo Cannon's shot, the NO HARM puff and the cooled slug look.
3. **Fixes and balance** (stage 7): S-240 (re-records from Mr. Scott's listening list), then S-241 (Cryo Cannon upgrade looks), then S-239 (World 5 colors). Sync after S-239. The stage 6 test (Test 113) found no code or balance fix to add.

---

## Upgrade looks batch: S-242 to S-245 (a second sitting, after the Fixes and balance sync)

Run in order, each in its own AI Studio turn. Sync after S-243 (a save point) and again after S-245. All four are look only; nothing in the fight changes. From Test 113b, the upgrade look audit.

---

## S-242: Specialty rings, plus Archer Tower, Sentinel Lens, Harpoon Gun and Rail Turret upgrade looks

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: no (look only)
Goes with: Mr. Scott, Dec 15: every weapon's full upgrade and its two specialties must look different; Test 113b (upgrade look audit).

Why: both specialties now show the same pink ring and 4 dots, so no tower shows which specialty it has. The four arrow and beam towers also fire the same shot at level 1 and level 3, and three of their specialties look like the base tower.

PASTE INTO AI STUDIO:

```
Task S-242: Specialty rings, plus Archer Tower, Sentinel Lens, Harpoon Gun and Rail Turret upgrade looks. Look only. Do only this task.

Rules for this whole task (look only):
- File: src/game/CanvasBattleEngine.ts only. Change only how things are drawn: shot looks made in each tower's firing block (color, size, arc and any new look-only field you add to a projectile, ring or burst, such as tier or specLook), the draw functions (drawProjectiles, drawLightningArcs, drawFogClouds, drawNetCasts, drawRings, drawParticles, drawExplosions) and drawDefenderSprite.
- Do not change any number that changes the fight: dmg, rate, range, radius, splash, splashRadius, slow, chill, chain, pierce, freeze, pull, burn, hold, hp, timing, flight time, targeting. Leave src/balance/, src/data/, speech, words, save data and every screen alone.
- Read each tower's level as def.level (1 to 3) and its specialty as def.spec ('a' or 'b', or none). Projectiles already carry sourceDef.
- Level 1 looks the same as now. Level 2 is a little bigger or brighter than level 1, level 3 clearly more so. Each specialty looks clearly different from level 3 AND from the other specialty, and fits what it does (the words in brackets).
- No flashing or blinking anywhere: a glow is steady, a sparkle fades. When calm motion is on (isCalmMotion()), skip trails, sparks and moving bits, and keep the shapes and colors so the differences still show.
- Keep the game fast on a Chromebook: no new images, no per-frame filters on big areas, a few particles at most per shot.
- Run npm run lint and npm run build.

Part 1, every tower (drawDefenderSprite):
- Specialty A keeps the pink ring (#e879f9) and a pink last dot. Specialty B gets a lime green ring (#a3e635) and a lime last dot. Level 2 cyan and level 3 gold stay. A student can now tell A from B on any tower at a glance.

Part 2, these towers:
1. Archer Tower. Level 3: a longer arrow with a short faint streak behind it. Sharpshooter (A) [heavy arrows that reach far and hit hard]: one long, heavy bolt with a bright white-blue streak and a small spark where it hits. Volley (B) [three arrows at once]: keep the three gold arrows; fan them out from the bow so the spread is easy to see.
2. Sentinel Lens. Level 3: a brighter shot. Beacon Lens (A) [a much bigger ring shows hidden creatures]: a steady pale light on top of the tower and a soft beam sweep at the edge of its reveal ring now and then (slow, no flashing). Hunter Lens (B) [slow, heavy shots that go for hidden creatures first]: a thick gold bolt with a small target mark that shows on the creature it aims at.
3. Harpoon Gun. Level 3: a bigger harpoon head. Chain Harpoon (A) [hits up to 3 in a line]: the rope is a metal chain, and each creature it passes through gets a small spark. Anchor Harpoon (B) [heavy, punches through armor]: a big anchor-shaped head on a thick rope and a heavy thud ring where it hits.
4. Rail Turret. Already clear for A and B; only add level 3: a brighter, slightly wider beam than level 1.

Then add a docs/SESSION-LOG.md entry: "S-242: specialty rings (A pink, B lime) and upgrade looks for Archer, Lens, Harpoon and Rail. Look only."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Place each of the four towers three times (Teacher Mode for crystals): leave one at level 1, raise one to level 3, give one specialty A, and on another try specialty B. All four looks of each tower are easy to tell apart.
3. Every tower with a specialty shows a pink ring (A) or a lime ring (B).
4. Nothing flashes; with calm motion on the differences still show.

CLAUDE TESTS AFTER:
Diff against the synced engine: only draw code and look fields changed in the named towers; no fight number changed; s235_238.test.ts and the golden plans unchanged; screenshots of level 1, level 3, specialty A and specialty B for each named tower at both sizes.

---

## S-243: Ember Cannon, Tide Mortar, Flak Cannon, Flamethrower and Acid Sprayer upgrade looks

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: no (look only)
Goes with: Mr. Scott, Dec 15: every weapon's full upgrade and its two specialties must look different; Test 113b (upgrade look audit).

Why: these five splash and spray towers fire the same shot at level 1 and level 3. Each has one specialty that only changes color, and the Tide Mortar's two specialties look exactly alike.

PASTE INTO AI STUDIO:

```
Task S-243: Ember Cannon, Tide Mortar, Flak Cannon, Flamethrower and Acid Sprayer upgrade looks. Look only. Do only this task.

Rules for this whole task (look only):
- File: src/game/CanvasBattleEngine.ts only. Change only how things are drawn: shot looks made in each tower's firing block (color, size, arc and any new look-only field you add to a projectile, ring or burst, such as tier or specLook), the draw functions (drawProjectiles, drawLightningArcs, drawFogClouds, drawNetCasts, drawRings, drawParticles, drawExplosions) and drawDefenderSprite.
- Do not change any number that changes the fight: dmg, rate, range, radius, splash, splashRadius, slow, chill, chain, pierce, freeze, pull, burn, hold, hp, timing, flight time, targeting. Leave src/balance/, src/data/, speech, words, save data and every screen alone.
- Read each tower's level as def.level (1 to 3) and its specialty as def.spec ('a' or 'b', or none). Projectiles already carry sourceDef.
- Level 1 looks the same as now. Level 2 is a little bigger or brighter than level 1, level 3 clearly more so. Each specialty looks clearly different from level 3 AND from the other specialty, and fits what it does (the words in brackets).
- No flashing or blinking anywhere: a glow is steady, a sparkle fades. When calm motion is on (isCalmMotion()), skip trails, sparks and moving bits, and keep the shapes and colors so the differences still show.
- Keep the game fast on a Chromebook: no new images, no per-frame filters on big areas, a few particles at most per shot.
- Run npm run lint and npm run build.

1. Ember Cannon. Level 3: a bigger shell with a short ember trail. Inferno Mortar (A) [massive fiery blasts with long reach]: a large shell on a high arc, a big fireball blast with a scorch mark that fades on the ground. Cinder Repeater (B) [rapid-fire shells]: small, quick shells in a flatter arc, each with a thin bright trail, small blasts.
2. Tide Mortar. Level 3: a bigger shell and a water splash ring where it lands. Cluster Mortar (A) [splits into small shells over a wider blast]: the shell splits into 4 or 5 small shells just before it lands, each with its own small splash, spread across the real blast area. Siege Mortar (B) [one huge shell, slow, hits very hard]: one big dark shell with a heavy shadow on the ground under where it will land, and a heavy blast with a short screen shake (keep the shake small).
3. Flak Cannon. Level 3: bigger bursts. Storm Flak (A) [bigger bursts over a wider sky]: each shell bursts into a wide ring of shrapnel puffs. Seeker Flak (B) [one heavy shell that tracks a flier]: a single shell with a red guiding light and a curved smoke trail that follows the flier, then one tight blast.
4. Flamethrower. Level 3: a longer, brighter flame. Firestorm (A) [a wider blast]: a wider orange and red cone with rolling flame. Blue Flame (B) [hotter, narrower]: keep the blue; make it a narrow white-hot core inside the blue.
5. Acid Sprayer. Level 3: a thicker spray. Caustic Cloud (A) [a wide burst that melts a whole pack]: a green mist that puffs out over the blast area and fades. Melt Jet (B) [a focused stream on one creature]: a thin bright green jet with drips and a hissing glow on the creature it hits.

Then add a docs/SESSION-LOG.md entry: "S-243: upgrade looks for Ember Cannon, Tide Mortar, Flak Cannon, Flamethrower and Acid Sprayer. Look only."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. For each of the five towers, compare level 1, level 3, specialty A and specialty B (Teacher Mode for crystals). All four are easy to tell apart.
3. Nothing flashes; with calm motion on the differences still show.
4. Sync now (save point).

CLAUDE TESTS AFTER:
Diff against the synced engine: only draw code and look fields changed in the named towers; no fight number changed; s235_238.test.ts and the golden plans unchanged; screenshots of level 1, level 3, specialty A and specialty B for each named tower at both sizes.

---

## S-244: Tesla Spire, Laser Turret, Rift Crystal Launcher, Frost Totem and Net Boat upgrade looks

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: no (look only)
Goes with: Mr. Scott, Dec 15: every weapon's full upgrade and its two specialties must look different; Test 113b (upgrade look audit).

Why: the Rift Crystal Launcher, Frost Totem and Net Boat have no specialty look at all, the Tesla's Overcharge Beam and the Laser's Focus Laser look like the base towers, and none of the five changes at level 3.

PASTE INTO AI STUDIO:

```
Task S-244: Tesla Spire, Laser Turret, Rift Crystal Launcher, Frost Totem and Net Boat upgrade looks. Look only. Do only this task.

Rules for this whole task (look only):
- File: src/game/CanvasBattleEngine.ts only. Change only how things are drawn: shot looks made in each tower's firing block (color, size, arc and any new look-only field you add to a projectile, ring or burst, such as tier or specLook), the draw functions (drawProjectiles, drawLightningArcs, drawFogClouds, drawNetCasts, drawRings, drawParticles, drawExplosions) and drawDefenderSprite.
- Do not change any number that changes the fight: dmg, rate, range, radius, splash, splashRadius, slow, chill, chain, pierce, freeze, pull, burn, hold, hp, timing, flight time, targeting. Leave src/balance/, src/data/, speech, words, save data and every screen alone.
- Read each tower's level as def.level (1 to 3) and its specialty as def.spec ('a' or 'b', or none). Projectiles already carry sourceDef.
- Level 1 looks the same as now. Level 2 is a little bigger or brighter than level 1, level 3 clearly more so. Each specialty looks clearly different from level 3 AND from the other specialty, and fits what it does (the words in brackets).
- No flashing or blinking anywhere: a glow is steady, a sparkle fades. When calm motion is on (isCalmMotion()), skip trails, sparks and moving bits, and keep the shapes and colors so the differences still show.
- Keep the game fast on a Chromebook: no new images, no per-frame filters on big areas, a few particles at most per shot.
- Run npm run lint and npm run build.

1. Tesla Spire. Level 3: thicker arcs with a soft glow. Storm Conduit (A) [arcs chain across 6 creatures]: keep the purple chains. Overcharge Beam (B) [one surging arc that gets stronger each hit]: one thick white-blue arc locked on a single creature that gets thicker and brighter as its hits build up, and drops back when it switches target.
2. Laser Turret. Level 3: a brighter beam. Twin Laser (A) [splits the beam onto a second creature]: two beams in two colors (red and orange) from the same lens. Focus Laser (B) [a tighter beam that heats up faster]: a thin beam that turns from red to white-hot as it holds, with a small glowing spot on the creature.
3. Rift Crystal Launcher. Level 3: bigger shards. Ember Crystals (A) [crystals glow red-hot after 2 seconds and burn]: the crystals on creatures turn from purple to glowing red-orange after 2 seconds, with small embers rising. Crystal Bloom (B) [one huge shard bursts into crystals across a crowd]: one large shard that bursts at the landing spot into a ring of crystal spikes across the blast.
4. Frost Totem. Level 3: a brighter frost ring on the ground. Glacier Totem (A) [now and then freezes creatures in its ring]: when it freezes, a quick wave of ice crawls out across the ring and frozen creatures wear an ice block that melts away. Blizzard Totem (B) [a wider icy storm that slows and chips packs]: snowflakes and wind streaks that drift around inside its ring all the time.
5. Net Boat. Level 3: a bigger net. Grounding Nets (A) [pulls fliers down]: when it grounds a flier, a weighted net drops it with a small splash ring. Barbed Nets (B) [nets that hurt]: a dark net with metal barbs that glint, and small red sparks on creatures caught in it.

Then add a docs/SESSION-LOG.md entry: "S-244: upgrade looks for Tesla Spire, Laser Turret, Rift Crystal Launcher, Frost Totem and Net Boat. Look only."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. For each of the five towers, compare level 1, level 3, specialty A and specialty B (the Net Boat needs The Leviathan Deep). All four are easy to tell apart.
3. Nothing flashes; with calm motion on the differences still show.

CLAUDE TESTS AFTER:
Diff against the synced engine: only draw code and look fields changed in the named towers; no fight number changed; s235_238.test.ts and the golden plans unchanged; screenshots of level 1, level 3, specialty A and specialty B for each named tower at both sizes.

---

## S-245: Spike Pit, Poison Fog, Gravity Snare and Stone Golem upgrade looks

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: no (look only)
Goes with: Mr. Scott, Dec 15: every weapon's full upgrade and its two specialties must look different; Test 113b (upgrade look audit).

Why: the four trail defenders look the same at every level, and the Spike Pit, Gravity Snare and Stone Golem specialties look exactly like each other.

PASTE INTO AI STUDIO:

```
Task S-245: Spike Pit, Poison Fog, Gravity Snare and Stone Golem upgrade looks. Look only. Do only this task.

Rules for this whole task (look only):
- File: src/game/CanvasBattleEngine.ts only. Change only how things are drawn: shot looks made in each tower's firing block (color, size, arc and any new look-only field you add to a projectile, ring or burst, such as tier or specLook), the draw functions (drawProjectiles, drawLightningArcs, drawFogClouds, drawNetCasts, drawRings, drawParticles, drawExplosions) and drawDefenderSprite.
- Do not change any number that changes the fight: dmg, rate, range, radius, splash, splashRadius, slow, chill, chain, pierce, freeze, pull, burn, hold, hp, timing, flight time, targeting. Leave src/balance/, src/data/, speech, words, save data and every screen alone.
- Read each tower's level as def.level (1 to 3) and its specialty as def.spec ('a' or 'b', or none). Projectiles already carry sourceDef.
- Level 1 looks the same as now. Level 2 is a little bigger or brighter than level 1, level 3 clearly more so. Each specialty looks clearly different from level 3 AND from the other specialty, and fits what it does (the words in brackets).
- No flashing or blinking anywhere: a glow is steady, a sparkle fades. When calm motion is on (isCalmMotion()), skip trails, sparks and moving bits, and keep the shapes and colors so the differences still show.
- Keep the game fast on a Chromebook: no new images, no per-frame filters on big areas, a few particles at most per shot.
- Run npm run lint and npm run build.

1. Spike Pit. Level 3: taller, sharper spikes. Blade Pit (A) [sharper spikes, huge damage]: steel blades in place of spikes, with a cold glint now and then. Tar Pit (B) [sticky tar slows creatures]: a pool of black tar around the spikes with slow bubbles, and creatures in it leave small tar drips.
2. Poison Fog. Level 3: a thicker cloud. Dense Fog (A) [a wider cloud]: keep the wider cloud; make it a heavier, darker yellow-green. Corrosive Fog (B) [eats armor longer and hits harder]: a sharper acid-green cloud with small hissing sparks on creatures inside it.
3. Gravity Snare. Level 3: a stronger purple swirl. Singularity Well (A) [pulls creatures back and cracks armor]: a dark center with streaks spiraling inward, and a visible tug line on a creature when it is pulled. Stasis Anchor (B) [briefly locks creatures in place]: a wide pale violet ring; when it locks creatures, they show a still violet shell for the lock time.
4. Stone Golem. Level 3: a bigger golem with glowing rune cracks. Mountain Golem (A) [huge and tough, holds 6]: bigger and bulkier with moss and stone plates. Quake Golem (B) [every slam hits all it holds]: each slam sends a dust shock ring across the ground under the creatures it holds. Keep its health bar as it is.

Then add a docs/SESSION-LOG.md entry: "S-245: upgrade looks for Spike Pit, Poison Fog, Gravity Snare and Stone Golem. Look only."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. For each of the four, compare level 1, level 3, specialty A and specialty B. All four are easy to tell apart.
3. Nothing flashes; with calm motion on the differences still show.
4. Sync now (end of the batch).

CLAUDE TESTS AFTER:
Diff against the synced engine: only draw code and look fields changed in the named towers; no fight number changed; s235_238.test.ts and the golden plans unchanged; screenshots of level 1, level 3, specialty A and specialty B for each named tower at both sizes.

---

## S-241: The Cryo Cannon looks different when upgraded (Fixes and balance batch)

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: no (look only)
Goes with: Mr. Scott, Dec 15: "the cryo cannon fully upgraded firing looks just like the unupgraded."

Why: in World 5 the most a Cryo Cannon can be is level 3 with Ice Lance (Deep Freeze opens in World 6). Today the only change is a slightly paler shell color, which the S-235 shell drawing mostly hides. A student who pays 215 crystals for Ice Lance should see a different weapon: one big frost spear that hits one spot hard, which is what Ice Lance does (more damage, smaller blast).

PASTE INTO AI STUDIO:

```
Task S-241: make the Cryo Cannon's upgrades easy to see. Look only. Do only this task.

File to change: src/game/CanvasBattleEngine.ts, only these places:
- the Cryo Cannon firing block (def.type === 'cryo'): only the projectile's look fields (color, arcHeight, and any new look-only field you add, such as level or isLance),
- the cryo landing look (p.kind === 'cryo' where the rings and bursts are made),
- the cryo projectile drawing (p.kind === 'cryo' in the draw code),
- the Cryo Cannon tower drawing, if you add the base glow in step 3.
Leave alone: dmg, splashRadius, chill, duration, rate, range, targeting, the damage and slow code, the Balance Lab (src/balance/), every other tower, speech, save data, words, waves and health.

1. Level 2 and level 3 (no specialty yet): the frost shell is about 15% bigger at level 2 and 30% bigger at level 3 than level 1, and the landing ring is a little brighter. Level 1 stays as it is now.
2. Ice Lance (def.spec === 'b'): the shot becomes a long ice spear, about three times as long as it is wide, pointed at the front, pale white-blue with a darker blue edge, always pointing the way it flies. It flies on a flatter arc (arcHeight about 40 instead of 82; the flight time stays the same). Where it lands: 5 to 7 ice spikes jump up from the ground in a tight circle and fade within half a second, with a small white ring the size of its real blast (Ice Lance's blast is smaller than the normal shell's, so the ring must be smaller too). A short puff of frost at the barrel when it fires.
3. A Cryo Cannon with Ice Lance gets a steady pale blue frost glow around its base, so the upgrade shows even between shots. Steady means no pulsing or blinking.
4. Deep Freeze (spec 'a') is locked until World 6. Do not draw anything for it yet.
5. No flashing anywhere. When the calm motion setting is on (isCalmMotion), skip the trail and the spikes jumping and show only the spear, a still ring and the base glow.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-241: Cryo Cannon upgrade looks (bigger shell at levels 2 and 3, Ice Lance spear with ice spikes, steady base glow). Look only."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Cinder Gate (Teacher Mode helps to get crystals fast), place three Cryo Cannons: leave one at level 1, raise one to level 3, and give one Ice Lance. Watch them fire at the same wave. You can tell all three apart at a glance, and the Ice Lance one clearly shoots a spear that bursts into ice spikes.
3. Nothing flashes. With calm motion on, the spikes and trail are gone and the spear still shows.
4. The fight feels the same: the Ice Lance tower does not hit a wider area than before.

CLAUDE TESTS AFTER:
Only look fields and draw code changed in the cryo spots (diff against 6a510fe); no change to dmg, splashRadius, chill, duration or rate; s235_238.test.ts still 9 of 9; screenshots of the three tower states at both sizes.

---

## S-240: Re-record 15 clips Mr. Scott marked wrong (Fixes and balance batch)

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's batched listening list, Dec 15 (stage 4); Test 113.

Why: Mr. Scott listened and marked 15 clips wrong. Twelve are made-up tap choices set beside a real word so students compare one sound. If the made-up choice sounds like the real word (chout like shout, coant like count, sproat like sprout), the tap question has two right-sounding answers. One more is a rune (noaf), one is a W2 rune (tenk) and two are sound tiles (snd:tr, snd:u_e_oo). One mistake was Claude's: "tast" had the sound spelling of "taste" in Claude's W4-L5 list, so its clip says the right answer. That spelling is fixed in docs/word-ipa.json (now /tæst/). No other choice in the game shares its target's sound spelling (Claude checked every level).

PASTE INTO AI STUDIO:

```
Task S-240: re-record 15 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, all other word and sound clips, the "es" Spanish audio, UI sounds and rule clips, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott listened to the current clips and marked every one wrong. Most are made-up words. Read each one exactly as spelled, by its letter sounds. The voice must never swap in the real word written in the "must not sound like" note.

Made-up tap choices with a long o (the o of "go", /oʊ/):
1. "coant" /koʊnt/. k, long o, n, t. Rhymes with "don't". Must not sound like "count" or "can't".
2. "coash" /koʊʃ/. k, long o, sh. Like "coach" but ending in sh. Must not sound like "coach" or "cash".
3. "doan" /doʊn/. Rhymes with "loan" and "phone". Must not sound like "down" or "Don".
4. "moath" /moʊθ/. Rhymes with "both". Must not sound like "mouth" or "math".
5. "soath" /soʊθ/. Rhymes with "both". Must not sound like "south" or "sooth".
6. "sproat" /sproʊt/. Rhymes with "boat" and "float". Must not sound like "sprout" or "sprite".

Made-up tap choices with other sounds:
7. "chout" /tʃaʊt/. ch as in "chin", then "out". Rhymes with "out". Must start with ch: must not sound like "shout".
8. "mutch" /mʌtʃ/. Sounds exactly like the word "much" (short u as in "cup"). Must not sound like "match".
9. "paf" /pæf/. Short a as in "cat". Rhymes with "half" and "laugh". Must not sound like "puff", "pave", "pafe" or "poff".
10. "tast" /tæst/. Short a as in "cat". Rhymes with "fast" and "last". Must not sound like "taste" (its partner on screen is "taist", which says "taste").
11. "vlew" /vluː/. v, l, then the oo of "moon". Rhymes with "blew" and "flew". Must start with a clear v: must not sound like "blew" or "flew".

Runes:
12. "noaf" /noʊf/. Rhymes with "loaf". Must not sound like "nof", "naf" or "nuff".
13. "tenk" /tɛŋk/. Short e as in "bed", then the nk of "sink" and "bank". Must not sound like "tank", "think", "tech" or "ten".

Sound tiles (spoken, never sung or held on one note; no "uh" after):
14. "snd:tr" /tɹ/. The tr at the start of "trip" and "truck", nothing after it. Must not sound like "truh", "ter" or "chr".
15. "snd:u_e_oo" /uː/. The oo of "moon" and "blue". Must not start with a y (not "you"), and must not sound like the oo of "book".

If the voice keeps the wrong sound with the plain spelling, give it a hint spelling for the take (for example "kohnt", "kohsh", "dohn", "mohth", "sohth", "sprohte", "chowt", "much", "paff", "tasst", "vloo", "nohf", "tenk as in bank with e", "trrr" cut short, "oo") and keep the clip's key name exactly as it is.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Sound tiles: the same edges, as short as the sound itself. Append the new takes to the end of the sprite; do not move any other clip.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-240: re-recorded 15 clips from Mr. Scott's listening list (coant, coash, doan, moath, soath, sproat, chout, mutch, paf, tast, vlew, noaf, tenk, snd:tr, snd:u_e_oo)" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Then run S-241 and S-239, and sync once after S-239.
3. On the listening page (Ctrl + Shift + R, after Claude rebuilds it), Changed only shows the 15 clips; each one matches its note above. The tap choices no longer sound like the right answer.

CLAUDE TESTS AFTER:
- Only those 15 manifest entries move; every other clip's start and length is unchanged; check:audio reads tast as /tæst/; listening page rebuilt with the 15 under Changed only.

---

## S-239: World 5 colors (Fixes and balance batch)

Status: built (synced, Studio d5863cc; checked in Test 114)
Prewritten code: no (look only)
Goes with: W5-L1 stage 7 (Build C, Fixes and balance).

Why: World 5 has no color of its own yet. Three places still fall back to the World 1 green: the color behind the map while the painting loads, the Level Report background, and the World 5 tab on the title screen.

PASTE INTO AI STUDIO:

```
Task S-239: give World 5 (The Ashfall Caldera) its own colors. Look only. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts (only the "Biome-aware backdrop fallback" color list), src/components/LevelReportOverlay.tsx (only the world background color list), src/components/TitleScreen.tsx (only the world tab colors).
Leave alone: everything else in those files, every other file, speech, save data, words, towers, creatures, waves and health.

1. In each of the three places there is a list that picks a color for 'w2', 'w3' and 'w4' and falls back to a World 1 green. Add a 'w5' choice in the same style: a dark ash gray with a little warm red in it for the two backgrounds (for example #1f1614), and an ember orange for the selected World 5 tab with dark text. The colors are yours to tune; keep the text on the tab easy to read.
2. Do not change the World 1 to World 4 colors.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-239: World 5 colors (map fallback, Level Report, title tab)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The World 5 tab on the title screen has its own color when picked, and the words on it are easy to read.
3. Win or lose Cinder Gate: the Level Report background is dark ash, not green.
4. Sync with the rest of the Fixes and balance batch.

CLAUDE TESTS AFTER:
Only the three color lists changed; title screen and Level Report at both sizes; tab text contrast.

---

## S-238: Cinder Gate's waves, towers, start crystals and health

Status: tested (Test 113, Studio 6a510fe)
Prewritten code: yes (studio-code/S-238)
Goes with: W5-L1 stage 5 (Build B, World). Run last, after S-235, S-236 and S-237. **Sync now** (the end of the batch).

Why: gives Cinder Gate its own battle: 7 waves of Magma Slugs, Ash Imps, Tide Runners, Barnacle Brutes and Gull Swarms, 640 start crystals, the Cryo Cannon in the tower bar, and health set with smart plans on the traced map (Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29). The waves have fewer Ash Imps and Gull Swarms than the brief's draft, so a plan without the Tesla Spire still has a fair chance on Hard.

PASTE INTO AI STUDIO:

```
Task S-238: Cinder Gate's waves, towers, start crystals and health. Do only this task. S-233 to S-237 must already be built.

Copy studio-code/S-238 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (2 edits)
Leave alone: speech, save data, words, runes, locks, every other level, every screen, the map from S-237, src/balance/.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "Cinder Gate (W5-L1) battle, Dec 15 (Claude, stage 2): 7 waves; one Magma Slug comes alone at the end of Wave 1 and the first four Ash Imps come alone at the end of Wave 2. Easy has half the flocks (Ash Imps and Gull Swarms). 640 start crystals. The Cryo Cannon is new here; Deep Freeze opens in World 6. Health: Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29, set with smart plans on the traced map (Expert judged with a 95% reader). Do not change a wave or a health number without Claude."
2. In BUILD.md section 3, change the W5-L1 line S-233 added: replace "Stand-in battle on Barnacle Wreck until the World prompts." with "Own map, tower, creatures and waves from S-235 to S-238."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-238: Cinder Gate waves, Easy flocks, 640 start crystals, Cryo Cannon in the tower list, health 0.08 / 0.17 / 0.26 / 0.29 (studio-code/S-238)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Cinder Gate starts with 640 crystals and the Cryo Cannon is in the tower bar (150 crystals).
3. Wave 1 ends with one Magma Slug walking in alone. Wave 2 ends with four Ash Imps flying in from the east rift.
4. A Cryo Cannon at level 3 shows Ice Lance to buy and Deep Freeze locked ("Opens in World 6").
5. Seven waves run and the last one says Final Wave.
6. Flame does nothing to a Magma Slug or an Ash Imp (NO HARM shows). A Cryo Cannon hit turns a slug dark for a moment and it stops healing.
7. Tap Intel in Cinder Gate: the Magma Slug and Ash Imp cards show with their pictures.
8. Sync now.

CLAUDE TESTS AFTER:
Studio files equal studio-code S-233 to S-238 applied to d8e5568; s235_238.test.ts 9 of 9; s237_238_play.py 22 of 22 at both sizes; the smart plans and the robot floor check on the built level (stage 6); golden plans 0 moved.

---

## S-237: Cinder Gate's map, the lava pools and the bridges

Status: tested (Test 113, Studio 6a510fe)
Prewritten code: yes (studio-code/S-237)
Goes with: W5-L1 stage 5 (Build B, World). Run after S-236.

Why: Cinder Gate still plays on Barnacle Wreck's map. This wires in its own painting with the two roads, the two lava pools and the tower ground Claude traced from it, and adds the bridge rule (Mr. Scott, Dec 12): no Spike Pit, Stone Golem, Gravity Snare or Poison Fog on a bridge.

PASTE INTO AI STUDIO:

```
Task S-237: Cinder Gate's map, lava pools and bridges. Do only this task. S-233 to S-236 must already be built, and the painting src/assets/images/map_w5_l1_cinder_gate_1797305116088.jpg must be in the project (it is banked).

Copy studio-code/S-237 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (2 edits)
- src/data/buildGround.ts: buildGround.ts.edits.txt (1 edit)
- src/game/sprites.ts: sprites.ts.edits.txt (1 edit)
- src/game/CanvasBattleEngine.ts: CanvasBattleEngine.ts.edits.txt (1 edit)
- src/balance/sim.ts: sim.ts.edits.txt (1 edit)
- src/balance/bot.ts: bot.ts.edits.txt (1 edit)
Leave alone: speech, save data, words, runes, locks, every other level and every other BUILD_GROUND entry, the towers, waves and health of Cinder Gate (S-238 sets them). Do not retrace or move any road point: health was set on these roads.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "Cinder Gate map (S-237, Dec 15): two roads from a west rift and an east rift cross on bridges over two lava pools and meet at one Rift Anchor. No tower on lava. No trail defender (Spike Pit, Stone Golem, Gravity Snare, Poison Fog) on a bridge; the game says 'Not on a bridge' (level.bridgePolys; the Balance Lab follows the same rule). Roads, lava, bridges and tower ground traced by Claude; do not edit by hand."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-237: Cinder Gate map, traced roads, lava pools, bridge rule, tower ground (studio-code/S-237)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Cinder Gate. The volcano painting shows. Creatures walk the painted roads from both rifts, over the bridges, to the Anchor (they are still Barnacle Wreck's creatures until S-238).
3. A tower can not be placed on the lava or on a road. It can be placed on the dark rock between the roads.
4. Try a Poison Fog or a Stone Golem on a bridge: it is refused and says "Not on a bridge". On the road away from the bridges it places as usual.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied; s235_238.test.ts with UPTO=237, 7 of 7; s237_238_play.py map checks at both sizes; overlay of the roads and ground on the painting; the placement check page for Mr. Scott (stage 6).

---

## S-236: The Magma Slug, the Ash Imp and the two World 5 rules

Status: tested (Test 113, Studio 6a510fe)
Prewritten code: yes (studio-code/S-236)
Goes with: W5-L1 stage 5 (Build B, World). Run after S-235. The two pictures are banked.

Why: adds the two new creatures. The Magma Slug is slow, heals itself and can not be hurt by flame; a frost hit stops its healing for 2 seconds. The Ash Imp is a small fast flier that flame can not hurt and that comes in a flock. Students learn that the Flamethrower and Ember Mortar do nothing here, and that frost is the answer to the slug.

PASTE INTO AI STUDIO:

```
Task S-236: the Magma Slug, the Ash Imp, the fireproof rule and the frost rule. Do only this task. S-235 must already be built.

Copy studio-code/S-236 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (4 edits)
- src/game/CanvasBattleEngine.ts: CanvasBattleEngine.ts.edits.txt (7 edits)
- src/balance/sim.ts: sim.ts.edits.txt (3 edits)
- src/game/sprites.ts: sprites.ts.edits.txt (2 edits)
- src/data/intel.ts: intel.ts.edits.txt (1 edit)
- src/balance/testPlans.ts: testPlans.ts.edits.txt (1 edit)
Leave alone: speech, save data, words, every level's waves and lists, every screen layout. No level sends the new creatures yet. Do not change the Intel card words: Claude checked them against the word list.

Then (the look is yours):
1. Two places in src/game/CanvasBattleEngine.ts are marked "S-236 look: AI Studio may restyle": the gray puff and the words NO HARM when flame hits a fireproof creature, and the dark, cooled color of a Magma Slug for 2 seconds after a frost hit. Make them look good. Keep the words NO HARM, keep the puff to at most once every 1.6 seconds per creature, no flashing, and keep the rules and numbers as they are.
2. The sprite keys magmaslug and ashimp already point at the banked pictures (sprite_magma_slug_1797305456277.jpg, sprite_ash_imp_1797305663455.jpg). If either looks wrong in the game (size, facing), fix the drawing only.
3. In BUILD.md, Mr. Scott's decisions, add: "World 5 rules (S-236, Dec 15): a fireproof creature (fire resist 1: Magma Slug, Ash Imp) takes no fire damage and no burn; the game shows NO HARM. Any frost hit stops a Magma Slug's healing for 2 seconds (MAGMA_RULES.coolSeconds); Poison Fog and Acid stop it as before. The Balance Lab follows both rules."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-236: Magma Slug, Ash Imp, fireproof rule, frost stops the slug healing (studio-code/S-236)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing else in the game changed: play one level quickly; creatures, towers and menus all look and act as before. (The new creatures show up in Cinder Gate after S-238.)

CLAUDE TESTS AFTER:
Studio files equal studio-code applied, apart from the marked looks; s235_238.test.ts with UPTO=236, 5 of 5; s235_237_game.py 14 of 14 at both sizes; golden plans 0 moved.

---

## S-235: The Cryo Cannon

Status: tested (Test 113, Studio 6a510fe)
Prewritten code: yes (studio-code/S-235)
Goes with: W5-L1 stage 5 (Build B, World). Run first in the batch. The picture is banked.

Why: adds the World 5 tower. The Cryo Cannon lobs a frost shell that hurts ground creatures where it lands and slows them to half speed for 1 second. Its frost is what stops a Magma Slug from healing (S-236). It can not hit fliers.

PASTE INTO AI STUDIO:

```
Task S-235: the Cryo Cannon. Do only this task. S-233 and S-234 must already be built.

Copy studio-code/S-235 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (4 edits)
- src/game/CanvasBattleEngine.ts: CanvasBattleEngine.ts.edits.txt (8 edits)
- src/balance/sim.ts: sim.ts.edits.txt (5 edits)
- src/game/sprites.ts: sprites.ts.edits.txt (2 edits)
- src/components/BattleHUD.tsx: BattleHUD.tsx.edits.txt (1 edit)
- src/data/ellSpanish.ts: ellSpanish.ts.edits.txt (1 edit)
- src/lib/metrics.ts: metrics.ts.edits.txt (1 edit)
- src/balance/testPlans.ts: testPlans.ts.edits.txt (1 edit)
- src/balance/planned/plannedLevels.ts: plannedLevels.ts.edits.txt (1 edit)
Leave alone: speech, save data, words, every level's lists, every screen layout, every other tower. No level offers the Cryo Cannon yet.

Then (the look is yours):
1. The places in src/game/CanvasBattleEngine.ts marked "S-235 look: AI Studio may restyle" draw the frost shell in the air and where it lands. Make the shot look like frost (pale blue and white, no flashing). Keep the damage, range, splash, slow and timing numbers as they are.
2. The sprite key cryo already points at the banked picture (sprite_cryo_cannon_1797305271622.jpg). If it looks wrong in the game (size, where it sits on its base), fix the drawing only.
3. In BUILD.md, Mr. Scott's decisions, add: "Cryo Cannon (S-235, Dec 15, Power Plan numbers): 150 crystals, ground only, frost shell with splash, slows 50% for 1 second (CRYO_RULES.slowSeconds; Claude's call, health was set with it). Its card counts kills. Specialties: Deep Freeze (opens in World 6; the ice lock is not built yet) and Ice Lance."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-235: Cryo Cannon (studio-code/S-235)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing else in the game changed: play one level quickly; towers, creatures and menus all look and act as before. (The Cryo Cannon shows up in Cinder Gate after S-238.)

CLAUDE TESTS AFTER:
Studio files equal studio-code applied, apart from the marked looks; s235_238.test.ts with UPTO=235, 2 of 2; s235_237_game.py at both sizes; golden plans 0 moved.

---

## S-234: Cinder Gate battle orders and the clips

Status: tested (Test 112, Studio 1f0bd4c)
Prewritten code: yes (studio-code/S-234), plus clips AI Studio records
Goes with: W5-L1 stage 3 (Build A, Words). Run after S-233. Sync now.

Why: Cinder Gate needs its 48 battle orders (five cards a battle) and a recorded clip for every new word, the two new sounds and the two new rule lines, so every word can be tapped and heard.

PASTE INTO AI STUDIO:

```
Task S-234: Cinder Gate battle orders and the clips. Do only this task. S-233 must already be built.

Part A, code (prewritten): copy studio-code/S-234 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts: battleOrders.ts.edits.txt (2 edits)
Leave alone: every other file in Part A, speech, save data, every other level and every screen layout.

Part B, clips (yours). Voice Leda for every word, as in BUILD.md section 5. Pack word clips and the sound clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 228: every word, tap choice, rune and rune choice of Cinder Gate that has no clip yet (213), plus 15 order words: ash, bold, cave, crept, cross, flash, hide, lost, peak, pick, read, rune, sick, skin, slug. The full list and how each one sounds: docs/drafts/w5l1-word-ipa.json in the rift-runners repo (sound spellings in IPA). Watch these:
   - ar says the ar of car. or says the or of corn. Keep the two clearly apart: far and for, farm and form, card and cord, part and port, star and stor, barn and born are different clips.
   - Made-up words with ur say the er of turn: purt, sturt, hurd, lurge, murch, shurp, churt, furm, thurn, grurch (purt rhymes with hurt, murch with church).
   - Made-up words with ar or or rhyme with real ones: larm with farm, flark with park, jarth with the ar of car plus th, grort with sort, clorb with orb, thord with cord, blorsh with or plus sh.
   - th in tharn, thurn, thorch, thord, thorth, tharch, thard, tharth and the like is the quiet th of thorn.
   - A final ce says s (force, farce, furce). A final ge says j (large, charge, lorge, sharge, farge). A final se says s (horse, hurse). A final ve says v (carve, corve, curve).
   - read says "reed" (the order is "Read a rune."). foke rhymes with joke. dack rhymes with back. ar, or and ur as whole words are just the sound with nothing after it.
2. Sound clips, 2, in the words manifest, the same length and loudness as the existing snd:aw clip. Just the sound, no word.
   snd:ar: the sound in car and farm (/ɑɹ/).
   snd:or: the sound in corn and fork (/ɔɹ/).
3. Rule clips, 2, with exactly this text:
   rule.ar.v1: "When r comes after a, the two letters make one sound: ar, like in car. You do not hear short a."
   rule.or.v1: "When r comes after o, the two letters make one sound: or, like in corn. You do not hear short o."
4. Run npm run check:audio. No clip added in this task may be reported.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-234: Cinder Gate battle orders (48, studio-code/S-234), 228 word clips, snd:ar, snd:or, rule.ar.v1, rule.or.v1."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio reports none of the new clips.
2. In Cinder Gate, tap several words (any choice, any rune): each plays a recorded voice, never the computer voice.
3. Miss an ar word and an or word on purpose: the rule card plays its recorded line and the ar or or tile plays its sound.
4. A battle order card shows before Wave 3 and each word on it can be tapped and heard.
5. Sync now.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-234 applied to d8e5568 plus S-233; s234.test.mts 7 of 7 and s233.test.mts 7 of 7 with CLIPS=1; s202.test.mts 113; s177.test.ts 3 of 3 (snd:ar and snd:or present); manifests hold all 228 words, the 2 sounds and the 2 rule ids, no older clip moved; s234_orders.py 9 of 9 at both sizes; rebuild the listening page and the learning card page (stage 4).

---

## S-233: Cinder Gate words (W5-L1: ar and or, World 5 opens)

Status: tested (Test 112, Studio 1f0bd4c)
Prewritten code: yes (studio-code/S-233)
Goes with: W5-L1 stage 3 (Build A, Words). Run first, then S-234.

Why: Cinder Gate is the first level of World 5 and the first level with a vowel plus r. This prompt opens World 5, adds the level's 60 words and 20 runes with their tap choices, the ar and or locks and rule cards, and speech checking that can tell ar from or. The battle is a stand-in (Barnacle Wreck's) until the World batch.

PASTE INTO AI STUDIO:

```
Task S-233: add Cinder Gate (World 5, Level 1) words and open World 5. Code only, no art, no audio. Do only this task.

Prewritten code: copy it exactly from studio-code/S-233 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (7 edits)
- src/lib/speech.ts: speech.ts.edits.txt (7 edits)
- src/data/ellSpanish.ts: ellSpanish.ts.edits.txt (3 edits)
- src/lib/audio.ts, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx, src/components/QuickVoiceCheckModal.tsx, src/game/sprites.ts and src/data/buildGround.ts: their .edits.txt files (1 edit each).
- w5l1-words.ts is a reference copy of the word rows. Do not add it as a file.
Leave alone: save data, every other level, tower and creature numbers, the Balance Lab, the title screen layout and every other screen layout. Do not build Cinder Gate's own map, tower, creatures or waves. That comes in the World prompts.

1. Apply the files above.
2. In BUILD.md section 3 add: "W5-L1 Cinder Gate (World 5: The Ashfall Caldera): 60 words, 20 runes, rune share 0.25, locks ar and or. Each word's vowelSound is its pattern (ar or or). Speech checks the ar or or sound as the word's vowel. Stand-in battle on Barnacle Wreck until the World prompts."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-233: Cinder Gate words (World 5 opens; 60 words, 20 runes, locks ar and or, ar and or speech check), from studio-code/S-233."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title screen shows a World 5 tab after World 4. It holds one level, Cinder Gate.
3. Opening Cinder Gate shows the ar and or locks and a word with three choices. It plays on Barnacle Wreck's map for now, and new words use the computer voice for now.
4. Every other level opens and plays as before.
5. No sync yet; sync after S-234.

CLAUDE TESTS AFTER:
Studio files equal studio-code/S-233 applied to d8e5568 (9 files, 26 edits); s233.test.mts 7 of 7; w5l1_list.py and word_check.py 0 flags; older levels' words unchanged; saved mic tries unchanged; s233_cinder.py 6 of 6 at both sizes.

---

## S-232: Restart shows the wrong wave banner (one prompt)

Test 110 (Dec 15). Reproduced Mr. Scott's Dec 13 report: after a loss or a win, Play again flashes a FINAL WAVE banner for about 3 seconds, and the new run's waves 1 to 6 get no wave banner. The code is prewritten and tested.

## S-232: Stop the old wave banner from showing after Play again

Status: tested (Test 111, Studio 5a8080d)
Prewritten code: yes, `studio-code/S-232/` (a patch of `src/App.tsx`, four small edits)
Goes with: Test 110 problem 1 (rank 2). Sync with S-231 or on its own; one file changes.

PASTE INTO AI STUDIO:

```
Task S-232: fix the wave banner after Play again. Do only this task. File to change: src/App.tsx only.

The problem: when a student presses Play again on the Level Report, the screen goes back to battle while the app still holds the last attempt's numbers (for example wave 7 and Final Wave). The wave banner effect reads those old numbers and shows "FINAL WAVE" for about 3 seconds on a restart that is at wave 0. It also marks wave 7 as already announced, so waves 1 to 6 of the new run get no banner.

Copy the change exactly from the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-232/App.tsx.patch. It has four small edits:
1. Add a ref named engineSnapRef (type BattleSnapshot | null, starts null) right after prevWaveRef.
2. In the battle setup effect, right after "prevWaveRef.current = 0;", add "engineSnapRef.current = null;".
3. In the BattleEngine callbacks, change onSnapshot to: (nextSnap) => { engineSnapRef.current = nextSnap; setSnap(nextSnap); }
4. In the wave banner effect ("Trigger dramatic fly-in & dissolve Wave Announcement"), add "if (snap !== engineSnapRef.current) return;" right after the scene check, and add "snap" to the front of that effect's dependency list.

Copy it as written. Do not retype, rename or improve it. If the file no longer matches the patch, stop and tell Mr. Scott.

Leave alone: every other file, every other effect, the level-start banner ("LEVEL 2: STONEWATCH PASS" must still show on a restart), the engine, speech, saves and the cutscenes.

Then add a docs/SESSION-LOG.md entry: "S-232: wave banner ignores the last attempt's snapshot after Play again (engineSnapRef)." Add one line to BUILD.md or docs/DESIGN.md only if a rule changed (none expected). Run npm run lint and npm run build.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play any level to a loss (or a win), press Play again: the banner says the level name (for example "LEVEL 2: STONEWATCH PASS"), not "FINAL WAVE". The top bar says "Wave 1 of N".
3. Press Send for wave 1: the banner says "WAVE 1". Later waves still say "WAVE 2" and so on, and the last one says "FINAL WAVE".

CLAUDE TESTS AFTER:
`tools/studio-tests/s232_restart_banner.py` 15 of 15 at both sizes; `s227_228_cutscenes.py` 22 of 22; the Studio's App.tsx has the four edits and nothing else changed.

---

## Cutscene batch 2: S-231 (one prompt, Sync now)

Test 109 (Dec 15): S-227 to S-229 passed and most of S-230 is in (38 of 51 clips; AI Studio hit its daily voice limit). S-231 finishes the last 13, re-records one World 3 line that is cut short, and re-records one World 1 line that is too loud.

## S-231B: Finish the last 8 cutscene voice lines

Status: tested (Studio 0ea83e6, Test 116)
Prewritten code: no (audio only; the words are in `studio-code/S-228/clips.json`)
Goes with: S-231, which recorded 7 of its 15 clips on Dec 15 before the voice limit stopped it. Sync now.

PASTE INTO AI STUDIO:

```
Task S-231B: record the last 8 Rift Warden cutscene voice lines (the rest of S-231). Do only this task. Files: public/assets/audio/tts-cache/Leda_<id>.mp3 and a docs/SESSION-LOG.md entry. Do not change any code, cutscene words or pictures. Do not touch the 7 clips S-231 already recorded.

The words for every id are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-228/clips.json. Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, the same settings as before.

Part 1. Record these 7 missing clips (new files):
- w4-l02-vic-v2-2
- w4-l03-vic-v2-1
- w4-l03-vic-v2-2
- w4-l04-vic-v2-1
- w4-l04-vic-v2-2
- w4-l04-def-v2-1
- w4-l05-def-v2-1

Part 2. Record this clip again and replace the old file:
- l02-vic-v1-1: the file is too loud (it peaks at full volume). Record it again at the same loudness as the other clips.

Checks before you finish:
- Listen to every file to the end. A line of 30 words runs about 10 to 14 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 250 KB.
- If the daily voice limit stops you again, stop, add a session log line naming the ids still missing, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other file in public/assets/audio, every code file, the cutscene words, the pictures and the videos.

Then add a docs/SESSION-LOG.md entry: "S-231B: last 7 cutscene clips recorded; l02-vic-v1-1 re-recorded. All 98 cutscene beats have a clip." Run npm run lint and npm run build.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the victory of Barnacle Wreck (w4-l04) and the defeat of The Leviathan Deep: each speaks to the end in Leda's voice. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio folder>`: 98 good, 0 missing, 0 problems; `s228.test.mts` with CLIPS reports 98 of 98; `s227_228_cutscenes.py` 22 of 22 at both sizes.

---

## S-231: Finish the cutscene voice lines (15 clips)

Status: part done (Dec 15: 7 of 15 recorded; the other 8 are S-231B)
Prewritten code: no (audio only; the words are in `studio-code/S-228/clips.json`)
Goes with: Test 109 problems 1 and 2. Sync now.

PASTE INTO AI STUDIO:

```
Task S-231: finish the Rift Warden's cutscene voice lines. Do only this task. Files: public/assets/audio/tts-cache/Leda_<id>.mp3 and a docs/SESSION-LOG.md entry. Do not change any code, cutscene words or pictures.

The words for every id are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-228/clips.json. Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, the same settings as the S-229 and S-230 clips.

Part 1. Record these 13 missing clips (new files):
- w3-l03-vic-v2-1
- w3-l03-vic-v2-2
- w3-l05-vic-v2-1
- w3-l05-vic-v2-2
- w4-l01-open-v2-2 (its words now say "E-E, E-A, A-I, and A-Y"; use the clips.json text)
- w4-l02-vic-v2-1
- w4-l02-vic-v2-2
- w4-l03-vic-v2-1
- w4-l03-vic-v2-2
- w4-l04-vic-v2-1
- w4-l04-vic-v2-2
- w4-l04-def-v2-1
- w4-l05-def-v2-1

Part 2. Record these 2 clips again and replace the old files:
- w3-l05-open-v2-2: the file lasts 7 seconds for 43 words, so the line is cut short. The new file should run about 14 to 18 seconds and end with "long vowels with no silent e."
- l02-vic-v1-1: the file is too loud (it peaks at full volume). Record it again at the same loudness as the other clips.

Checks before you finish:
- Listen to every file to the end. A line of 30 words runs about 10 to 14 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 250 KB. This sync adds or changes 15 files, about 2 MB.
- If the daily voice limit stops you, stop, add a session log line naming the ids still missing, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other file in public/assets/audio, every code file, the cutscene words, the pictures and the videos.

Then add a docs/SESSION-LOG.md entry: "S-231: last 13 cutscene clips recorded; w3-l05-open-v2-2 and l02-vic-v1-1 re-recorded. All 98 cutscene beats have a clip." Run npm run lint and npm run build.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the victory of Barnacle Wreck and the opening of The Silver Crown: each speaks to the end of the line in Leda's voice. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio folder>`: 98 good, 0 missing, 0 problems; only the 15 named files added or changed; `s228.test.mts` with CLIPS reports 98 of 98; `s227_228_cutscenes.py` 22 of 22 at both sizes.

---

## Cutscene batch 1: S-227 to S-230 (run in this order; S-229 and S-230 say Sync now)

Mr. Scott, Dec 13: the cutscene scripts are rewritten, the missing ones are written, and the recorded voice lines go in so the "Voice unavailable" message goes away. The words are in `docs/CUTSCENE-SCRIPTS.md` (read them there, tell Claude what to change). The four boss levels have no victory scene, because winning a boss level will trigger a short animated scene later. The pictures stay as they are (most are stand-ins; AI Studio makes the art).

## S-227: The cutscene voice line must not restart when the app redraws

Status: tested (Test 109, Studio 022bd2e)
Prewritten code: yes (`studio-code/S-227/cutscenePlayer.patch`, tested on Studio 7dd3418)
Goes with: Mr. Scott's report that a cutscene plays a few seconds, then starts over.

Why: the cutscene player lists `onComplete` among the things that restart its voice line. App.tsx passes a new inline function every time it redraws, so any redraw (for example opening the voice picker) stops the line and plays it again from the start. Claude saw this happen: the clip started twice when the voice picker opened 3 seconds in.

PASTE INTO AI STUDIO:

```
Task S-227: stop the cutscene voice line from restarting when the app redraws. Do only this task. File to change: src/components/CutscenePlayer.tsx only.

Use the prewritten change in the director's repo: studio-code/S-227/cutscenePlayer.patch (jimmaoscott-lang/rift-runners, main). Make exactly these three edits:
1. After the line "const beat = script.beats[beatIndex];" add:
   // S-227: keep the newest onComplete in a ref, so a redraw of the app never restarts the voice line.
   const onCompleteRef = useRef(onComplete);
   useEffect(() => {
     onCompleteRef.current = onComplete;
   }, [onComplete]);
2. In the voice effect, where the last beat finishes (the lines "sound.stopSpeaking();" then "onComplete();" inside the autoNextTimer), change "onComplete();" to "onCompleteRef.current();".
3. In that effect's dependency list, remove onComplete. The list becomes: [beat, beatIndex, customVideoUrl, replayNonce, script.beats, wardenVoice].
Leave every other onComplete in the file as it is (the Skip button, the custom video end handler and the Start Level button).

Leave alone: src/App.tsx, src/data/level1.ts, src/lib/audio.ts, every cutscene text, picture and clip, speech checking, the battle, save data.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-227: cutscene voice no longer restarts when the app redraws (onComplete kept in a ref)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Start Level 2 with its opening cutscene. A few seconds into the voice, tap "Voice: Leda" at the top, then close it. The line keeps going and does not start over.
3. Next, Skip and Start Level still work. After the last scene, the battle starts.

CLAUDE TESTS AFTER:
`tools/studio-tests/s227_228_cutscenes.py` check A at both sizes: the clip plays once, opening the voice picker does not play it again, still on scene 1, no console errors.

---

## S-228: The new cutscene words, and no victory scene after a boss level

Status: tested (Test 109; one voice line reworded by AI Studio, adopted)
Prewritten code: yes (`studio-code/S-228/`: `cutsceneScripts.ts`, `wiring.patch`, `s228.test.mts`; tested on Studio 7dd3418 plus S-227)
Goes with: Mr. Scott's cutscene review. Run after S-227.

Why: every level's words are rewritten against the game as it is now. The old ones told students that Frost Totems hit fliers and that locks are saved, and nine levels had no voice line at all. The pictures stay with the Studio. The four boss levels (W1-L5, W2-L5, W3-L6, W4-L5) get no victory scene: after the Level Report the game goes straight to the results, and a short animated scene will fill that place later.

PASTE INTO AI STUDIO:

```
Task S-228: put the new cutscene words in the game. Do only this task. Files: src/data/cutsceneScripts.ts (new), src/App.tsx, src/components/CutscenePlayer.tsx, BUILD.md, docs/SESSION-LOG.md.

Use the prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-228/. Read its README.md first. If src/components/CutscenePlayer.tsx does not have the S-227 change (onCompleteRef), stop and tell Mr. Scott.
1. Copy studio-code/S-228/cutsceneScripts.ts into src/data/cutsceneScripts.ts exactly. Do not retype, reorder or improve it. The words were checked by Claude.
2. Make the three wiring edits shown in studio-code/S-228/wiring.patch:
   a. src/App.tsx: import { getCutsceneScript } from './data/cutsceneScripts'. Right after "const activeLevel = getLevelConfigById(state.activeLevelId);" add the two constants activeCutsceneScript and skipEmptyCutscene exactly as in the patch. Right after the line "const [victoryCutsceneFadeIn, setVictoryCutsceneFadeIn] = useState(false);" add the useEffect from the patch that skips an empty cutscene.
   b. src/App.tsx: where <CutscenePlayer is rendered, change the condition to "state.scene === 'cutscene' && !skipEmptyCutscene" and change script={activeLevel.cutscenes[state.activeCutscene]} to script={activeCutsceneScript}.
   c. src/components/CutscenePlayer.tsx: import getScriptSpanishCaption from '../data/cutsceneScripts' and change the Spanish caption line to: const esLine = getScriptSpanishCaption(beat.id, captionIndex) ?? getCutsceneSpanishCaption(beat.id, captionIndex);
3. Do not change the cutscene data in src/data/level1.ts (its pictures, titles and old text stay; the new words sit on top and take the pictures from it). Do not change src/data/ellSpanish.ts.
4. In BUILD.md, under Mr. Scott's decisions, add: "Cutscenes (Mr. Scott, Dec 13): every level has an opening (two scenes; W1-L1 three), a victory (two scenes) and a defeat (one scene), all spoken by the Rift Warden. The words live in src/data/cutsceneScripts.ts; the director's docs/CUTSCENE-SCRIPTS.md is the source. The four boss levels (W1-L5, W2-L5, W3-L6, W4-L5) have no victory scene: a short animated scene will play after a boss win later. Do not add a victory scene to a boss level. The pictures are stand-ins and stay AI Studio's job."

Leave alone: speech checking, words and runes, the battle, the Balance Lab, the Rift Scan, the shop, save data, every recorded clip.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-228: new cutscene words (src/data/cutsceneScripts.ts) for all 21 levels; boss levels skip the victory scene."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Level 3 opening: scene 2 says the Archer Towers shoot the bats down and Frost Totems cannot hit fliers.
3. Win Level 4: the Level Report, then a two-scene victory. Win Level 5 (Thornking's Heart): the Level Report, then straight to the results, no scene.
4. A defeat still shows its one scene.
5. Levels with no clip yet show "Voice unavailable. Press Next when ready." until S-229 and S-230 are run. That is expected.
6. With Spanish help on, each scene shows its Spanish line under the caption.

CLAUDE TESTS AFTER:
`studio-code/S-228/s228.test.mts` (1,515 checks) with the Studio folder; `tools/studio-tests/s227_228_cutscenes.py` at both sizes (20 of 20 on the scratch build); the new words on a level opening, a victory and a defeat; the four boss levels go straight from the Level Report to the results; the old pictures and titles unchanged; lint and build.

---

## S-229: Record the voice lines for World 1 and World 2 (29 clips)

Status: tested (Test 109: 29 of 29)
Prewritten code: no (audio only; the list is `studio-code/S-228/clips.json`)
Goes with: the "Voice unavailable" message. Run after S-228. Sync now.

Why: the Studio plays a recorded clip for each cutscene line. Missing clips show "Voice unavailable". These 29 lines are written and checked; they need Leda recordings.

PASTE INTO AI STUDIO:

```
Task S-229: record the Rift Warden's voice lines for World 1 and World 2 cutscenes. Do only this task. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (new files only) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-228/clips.json. For the worlds "w1" and "w2", record every entry whose "recorded" value is false. These are the 29 ids:
- l01-def-v3-1
- l02-open-v1-2
- l02-vic-v1-2
- l02-def-v3-1
- l03-open-v1-1
- l03-open-v2-2
- l03-vic-v1-1
- l03-vic-v1-2
- l03-def-v2-1
- l04-open-v1-1
- l04-open-v1-2
- l04-vic-v1-1
- l04-vic-v2-2
- l04-def-v2-1
- l05-open-v1-1
- l05-open-v1-2
- w2-l01-def-v2-1
- w2-l02-open-v1-1
- w2-l02-open-v1-2
- w2-l02-vic-v1-1
- w2-l02-vic-v1-2
- w2-l02-def-v2-1
- w2-l03-open-v2-2
- w2-l03-vic-v1-1
- w2-l03-vic-v1-2
- w2-l03-def-v2-1
- w2-l04-open-v2-1
- w2-l04-def-v2-1
- w2-l05-def-v2-1

How to record each clip: the same way the existing Leda_l01-open-v2-1.mp3 was made. Use the Gemini voice Leda, the entry's "text" as the line and its "style" as the speaking style. Save it as a mono mp3 at 64 kbps named Leda_<id>.mp3 in public/assets/audio/tts-cache/. Use only the text in clips.json, exactly as written. Do not use the computer voice (speechSynthesis) for any clip.
- Skip any id whose file already exists. Never overwrite or rename an existing file.
- Record in groups of about 10. If the voice service says the quota is used up, stop, keep what is done, and tell Mr. Scott which ids are left.
- Listen to the length of each file. A line of 30 words should run about 10 to 14 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 250 KB. This sync adds about 29 files and about 3 MB.

Leave alone: every existing file in public/assets/audio, every code file, cutscene words and pictures.

Then add a docs/SESSION-LOG.md entry: "S-229: 29 Leda cutscene clips recorded for World 1 and World 2." Run npm run lint and npm run build.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the opening of Level 3, the victory of Level 4 and the defeat of Level 2: each scene speaks in Leda's voice and moves on by itself. No "Voice unavailable".
3. Play Level 5's opening: the voice matches the words under it.

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio folder> w1 w2`: all 47 beats have a clip (29 new), mono, 48 to 96 kbps, length matches the word count, no clipping, no long silence at the start or end; older clips unchanged byte for byte; no file over 250 KB; the sync under 5 MB; every World 1 and World 2 scene plays with no "Voice unavailable" in the browser at both sizes.

---

## S-230: Record the voice lines for World 3 and World 4 (51 clips)

Status: built in part (38 of 51; the rest is S-231)
Prewritten code: no (audio only; the list is `studio-code/S-228/clips.json`)
Goes with: the "Voice unavailable" message. Run after S-228 (and after S-229, so the syncs stay small). Sync now.

PASTE INTO AI STUDIO:

```
Task S-230: record the Rift Warden's voice lines for World 3 and World 4 cutscenes. Do only this task. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (new files only) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-228/clips.json. For the worlds "w3" and "w4", record every entry whose "recorded" value is false. That is all 51 entries (28 for w3, 23 for w4):
- w3-l01-open-v1-1
- w3-l01-open-v1-2
- w3-l01-vic-v2-1
- w3-l01-vic-v2-2
- w3-l01-def-v2-1
- w3-l02-open-v2-1
- w3-l02-open-v2-2
- w3-l02-vic-v2-1
- w3-l02-vic-v2-2
- w3-l02-def-v2-1
- w3-l03-open-v2-1
- w3-l03-open-v2-2
- w3-l03-vic-v2-1
- w3-l03-vic-v2-2
- w3-l03-def-v2-1
- w3-l04-open-v2-1
- w3-l04-open-v2-2
- w3-l04-vic-v2-1
- w3-l04-vic-v2-2
- w3-l04-def-v2-1
- w3-l05-open-v2-1
- w3-l05-open-v2-2
- w3-l05-vic-v2-1
- w3-l05-vic-v2-2
- w3-l05-def-v2-1
- w3-l06-open-v2-1
- w3-l06-open-v2-2
- w3-l06-def-v2-1
- w4-l01-open-v2-1
- w4-l01-open-v2-2
- w4-l01-vic-v2-1
- w4-l01-vic-v2-2
- w4-l01-def-v2-1
- w4-l02-open-v2-1
- w4-l02-open-v2-2
- w4-l02-vic-v2-1
- w4-l02-vic-v2-2
- w4-l02-def-v2-1
- w4-l03-open-v2-1
- w4-l03-open-v2-2
- w4-l03-vic-v2-1
- w4-l03-vic-v2-2
- w4-l03-def-v2-1
- w4-l04-open-v2-1
- w4-l04-open-v2-2
- w4-l04-vic-v2-1
- w4-l04-vic-v2-2
- w4-l04-def-v2-1
- w4-l05-open-v2-1
- w4-l05-open-v2-2
- w4-l05-def-v2-1

How to record each clip: the same way the existing Leda_l01-open-v2-1.mp3 was made. Use the Gemini voice Leda, the entry's "text" as the line and its "style" as the speaking style. Save it as a mono mp3 at 64 kbps named Leda_<id>.mp3 in public/assets/audio/tts-cache/. Use only the text in clips.json, exactly as written. Do not use the computer voice (speechSynthesis) for any clip.
- Skip any id whose file already exists. Never overwrite or rename an existing file.
- Record in groups of about 10. If the voice service says the quota is used up, stop, keep what is done, and tell Mr. Scott which ids are left.
- Listen to the length of each file. A line of 30 words should run about 10 to 14 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 250 KB. This sync adds about 51 files and about 6 MB.
- Game names are said as written: "Drowned Coast", "Frostfang Wyrm", "Leviathan" and "Sentinel Lens". Say "Flak" like "flack".

Leave alone: every existing file in public/assets/audio, every code file, cutscene words and pictures.

Then add a docs/SESSION-LOG.md entry: "S-230: 51 Leda cutscene clips recorded for World 3 and World 4." Run npm run lint and npm run build.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the opening of Stormspire Keep and The Leviathan Deep, the victory of Siren Reef and the defeat of Mistveil Gorge: each speaks in Leda's voice and moves on by itself. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio folder>` with nothing missing (all 98 beats have a clip), the same checks as S-229, older clips unchanged; the sync under 8 MB; every scene of all 21 levels plays with no "Voice unavailable" at both sizes; `s228.test.mts` run with CLIPS and NEED_ALL.

---

## Teacher report batch 5: S-226 (one prompt)

## S-226: Rift Scan story box: a scrollbar students can see, and a larger "More below"

Status: tested (Test 108, Studio 7dd3418)
Prewritten code: no (screen only)
Goes with: Test 107 problems 1 and 2. Sync now.

Why: S-224 asked for a visible scrollbar. The classes AI Studio added lose to the global scrollbar rules in src/index.css (6 px wide, thumb about 1.8 to 1 against the card), so the bar is still faint on a Chromebook. The "More below" line also reads small next to the 24 px story.

PASTE INTO AI STUDIO:

```
Task S-226: make the Rift Scan story box scrollbar visible and the "More below" line larger. Do only this task. Files: src/components/RiftScanScreen.tsx and src/index.css only.

The story box (data-testid "scan-story-box") already has Tailwind scrollbar classes, but the global ::-webkit-scrollbar rules in src/index.css override them, so the story box still shows the old thin dim bar.
1. In src/index.css add a class .scan-story-scroll with its own rules that win over the global ones for that class only (write them as .scan-story-scroll::-webkit-scrollbar, .scan-story-scroll::-webkit-scrollbar-track and .scan-story-scroll::-webkit-scrollbar-thumb, and a hover rule for the thumb):
   - width 10px, track #475569 (slate-600) with fully rounded ends, thumb #a5f3fc (cyan-200) with fully rounded ends, thumb on hover #ffffff.
   - Do not change the global scrollbar rules or any other scrollbar in the game.
2. In src/components/RiftScanScreen.tsx put the class scan-story-scroll on the story box and remove the Tailwind [&::-webkit-scrollbar...] classes added in S-224.
3. Make the "More below ↓" text 14px (text-sm) and keep it bold and centered, still plain text with pointer-events none.
4. Do not change the story text size, the card size, the buttons or their place, the punctuation fix, or when the cue shows.

Leave alone: src/lib/riftScan.ts, src/lib/sealReading.ts, src/lib/teacherReport.ts, SettingsModal.tsx, speech checking, words, audio, Spanish supports, the battle, the Balance Lab, the shop, save data, every other screen.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-226: Rift Scan story box scrollbar made visible with its own CSS class; More below text 14 px."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. At 125% zoom (or on a Chromebook), Teacher Mode, Start a Rift Scan, Start, tap to the first story: a bright thin bar shows along the right side of the story box, and "More below" is a little larger. Scroll down: the line goes.
3. No other scrollbar in the game looks different.

CLAUDE TESTS AFTER:
at 1093 x 614 the story box scrollbar is 10 px wide and its colors measure at least 3 to 1 against the card on a screenshot; cue text 14 px; the cue behavior from Test 107 unchanged (shows on all three stories, goes at the bottom, none at 1366 x 768); other scrollbars (Settings window, level list) unchanged; s224_225.py all pass at both sizes; s223_layout.py 160 of 160.

---

## Teacher report batch 4: S-224, S-225 (run in this order; S-224 says Sync now, sync again after S-225)

## S-224: The Rift Scan story box shows when there is more story below

Status: tested (Test 107, Studio 95d4557; the scrollbar part is redone in S-226)
Prewritten code: no (screen only)
Goes with: Test 106 problem 1. Sync now.

Why: at 1093 x 614 (a Chromebook at 125% zoom) the story box is about 280 pixels tall and the story needs 360 to 420. The last sentence or two are out of sight and nothing says so, so a student can press Done without reading the end of the story. The text size stays as it is.

PASTE INTO AI STUDIO:

```
Task S-224: the Rift Scan story box shows when there is more story below. Do only this task. File: src/components/RiftScanScreen.tsx only.

On the story screen (phase "read"), in the story box (data-testid "scan-story-box"):
1. When the box has more story below what is showing, show a soft fade at the bottom edge of the box and a small centered line over it that says "More below" with a down arrow. It is plain text with pointer-events none (not a button).
2. The fade and line disappear when the student has scrolled to the bottom (allow 4 pixels), and when the whole story fits. Work this out again when the box scrolls, when the passage changes and when the window resizes. On the read-aloud path, scrolling a lit sentence into view still works.
3. Show a visible thin scrollbar on the story box (a light track and thumb that pass contrast on the dark card), so it does not hide after a moment.
4. Do not change the story text size, the card size, the buttons or their place, or the punctuation fix from S-223.

Leave alone: src/lib/riftScan.ts, src/lib/sealReading.ts and the Rift Seal screen, src/lib/teacherReport.ts, speech checking, words, audio, Spanish supports, the battle, the Balance Lab, the shop, save data, every other screen.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-224: Rift Scan story box shows a More below cue and a visible scrollbar when the story does not fit."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. At 125% zoom (or on a Chromebook), Teacher Mode, Start a Rift Scan, Start, tap through the word check to the first story: "More below" shows at the bottom of the story box. Scroll the box down: it goes away.
3. At 100% zoom on a large screen, where the whole story fits: no "More below".
4. Press "End scan (teacher)" to leave.

CLAUDE TESTS AFTER:
both sizes: the cue shows at 1093 x 614 on all three stories and goes at the bottom; no cue when the story fits (1366 x 768, passage 2 may still need it); Done, Start and Next still inside the window; story text 24 px; s219_221.py 106 of 106; s223_layout.py all pass.

---

## S-225: Teacher Mode can pause sending records

Status: tested (Test 107, Studio 95d4557)
Prewritten code: yes (studio-code/S-225)
Goes with: Mr. Scott's request, Dec 13 ("turn off reporting if I want to"). Run after S-224. Sync after this prompt.

Why: today the only ways to stop records leaving a device are to give it no code or to change the Sheet script. Mr. Scott wants a switch in the teacher panel. Paused means records still wait on the device and nothing is posted until he presses Resume.

PASTE INTO AI STUDIO:

```
Task S-225: Teacher Mode can pause sending records. Do only this task.

Read studio-code/S-225/README.md in the director's repo (jimmaoscott-lang/rift-runners). The code was tested on Studio 4026d4c.
1. Copy studio-code/S-225/teacherReport.ts whole to src/lib/teacherReport.ts (it replaces the file). It adds setReportPaused(on), isReportPaused(), PAUSED_MESSAGE and reportStatus().paused.
2. In src/components/SettingsModal.tsx, in the Teacher report panel (the block with "Waiting to send", "Send now" and "Copy report"), behind the Teacher Mode lock as that panel already is:
   a. Add one status line under "Sending to:": "Sending: " then "On" (white) or "Paused" (amber), from repStatus.paused.
   b. Add a button next to "Send now". When sending is on, it reads "Pause sending". When paused, it reads "Resume sending". Same size and style as "Send now" (a calm outline style for Pause, the cyan style for Resume). Pressing it calls setReportPaused(!repStatus.paused), then refreshReport(). When it resumes and records are waiting, show the message "Resumed. Sending what is waiting." in the same spot as the Send now message.
   c. While paused, the "Send now" button is disabled, and a line under the buttons reads: "Paused. New records wait on this device and are not sent. Copy report still works."
   d. Nothing about the pause shows anywhere a student sees. The pause is saved on this device only and stays after the page reloads.
3. Add this to the "Mr. Scott's decisions" section of BUILD.md:
   "Dec 13, 2026, teacher report: Teacher Mode has Pause sending and Resume sending (per device). While paused, records still queue on the device and nothing is posted; Resume sends what waits. Students see nothing different."

Leave alone: src/lib/riftScan.ts, src/lib/sealReading.ts, speech checking, words, audio, Spanish supports, the battle, the Balance Lab, the shop, save data, every other screen, and every other part of the Settings window.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-225: teacherReport.ts from studio-code/S-225 (pause sending); Pause and Resume sending in the Teacher report panel."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now (end of batch).
2. Settings, Teacher Mode, Teacher report: press "Pause sending". The button now reads "Resume sending", "Sending:" says Paused, and "Send now" is greyed out.
3. Play a level to the end (or finish a Rift Scan). "Waiting to send" goes up by one and "Sending to" does not change. Nothing arrives in your Sheet.
4. Reload the page, open Teacher report: still Paused.
5. Press "Resume sending": within a couple of seconds "Waiting to send" goes to 0 and the rows show in your Sheet.

CLAUDE TESTS AFTER:
teacherReport.ts equals studio-code/S-225 byte for byte; s225.test.mts 15 of 15, s221 10 of 10, s222 20 of 20, s219 69 of 69 on the synced build; browser: Pause, play a level to the end, no post leaves (checked on a faked Sheet), waiting goes up, reload keeps Paused, Resume posts and empties the queue, Send now disabled while paused, no sign of the pause on a student screen, at 1366 x 768 and 1093 x 614; s219_221.py 106 of 106; s216_218.py still passes.

---

## Teacher report batch 3: S-222, S-223 (run in this order, sync once after S-223)

Goes with: Test 105 problems 1 to 4. Students start after Claude tests this batch.

## S-222: Each student code gets its own first Rift Scan; End scan takes back a teacher scan

Status: tested (Test 106, Studio 4026d4c)
Prewritten code: yes (studio-code/S-222)
Goes with: Test 105 problems 1 and 2. Run first.

Why: AI Studio copied the first version of riftScan.ts; Claude's fix for shared Chromebooks reached the director's repo a few minutes later. Today a teacher's test scan on a Chromebook uses up the student's first scan, so that student gets no baseline. Also, "End scan (teacher)" leaves the teacher's scan due, so it comes back right away.

PASTE INTO AI STUDIO:

```
Task S-222: each student code gets its own first Rift Scan, and End scan takes back a teacher scan. Do only this task.

Read studio-code/S-222/README.md in the director's repo (jimmaoscott-lang/rift-runners). The code was tested on Studio 119cc20.
1. Copy studio-code/S-222/riftScan.ts whole to src/lib/riftScan.ts (it replaces the file; this is the version the director's repo holds now).
2. In src/components/RiftScanScreen.tsx: add cancelTeacherScan to the import list from '../lib/riftScan', and make cancelTeacherScan(); the first line of handleTeacherEndClick. Change nothing else in that file.
3. Add this to the "Mr. Scott's decisions" section of BUILD.md:
   "Dec 13, 2026, Rift Scan on shared devices: each student code gets its own first Rift Scan, even on a Chromebook where another code (a teacher's test code) already did one. End scan (teacher) also takes back a scan the teacher asked for."

Leave alone: src/lib/teacherReport.ts, src/lib/sealReading.ts, src/lib/speech.ts, every other screen, words, audio, Spanish supports, the battle, the Balance Lab, the shop, save data.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-222: riftScan.ts from studio-code/S-222 (first scan per student code; End scan takes back a teacher scan)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Settings, Teacher Mode, Teacher report: press "Start a Rift Scan", close Settings, press "End scan (teacher)". Open and close Settings: the scan does not come back, and Teacher report says "Rift Scan due: No".

CLAUDE TESTS AFTER:
riftScan.ts equals studio-code/S-222 byte for byte; the two-line screen change and nothing else; s222.test.mts 20 of 20 and s219.test.mts 69 of 69 on the synced build; s219_221.py 106 of 106 at both sizes (End scan, second code on the same device).

---

## S-223: The Rift Scan story screen fits a Chromebook; punctuation sits on its word

Status: tested (Test 106, Studio 4026d4c); S-224 adds a scroll cue
Prewritten code: no (screen only)
Goes with: Test 105 problems 3 and 4. Run after S-222. Sync after this prompt.

Why: on a Chromebook at 125% zoom (1093 x 614) the story card is taller than the screen, so the Done button (and the aloud Start and Next buttons) sit below the edge and the student has to find a hidden scroll. On the story and question screens a period or question mark also stands one space away from its word ("dock ." and "hold up ?"), which is not how print looks.

PASTE INTO AI STUDIO:

```
Task S-223: the Rift Scan story screen fits a Chromebook, and punctuation sits on its word. Do only this task. File: src/components/RiftScanScreen.tsx only.

1. Story screen (phase "read"): keep the action row (Start and Next on the read-aloud path, Done on the read-to-yourself path) always on screen at the bottom of the scan card, at every window size down to 1093 x 614. If the story does not fit, only the story box scrolls, inside the card. Keep the story text size as it is now; do not make it smaller. On the read-aloud path, when a sentence lights up, scroll it into view inside the story box if it is hidden.
2. Story and question screens: a period, comma, question mark, exclamation mark or colon sits right after its word, with no space before it ("dock." and "hold up?"). The punctuation stays plain text (not a button). Every word stays a button that plays the word when tapped.
3. Check the word check, question and done screens at 1093 x 614: their buttons are on screen without scrolling (they are today; keep it that way).

Leave alone: src/lib/riftScan.ts, src/lib/sealReading.ts and the Rift Seal screen, src/lib/teacherReport.ts, speech checking, words, audio, Spanish supports, the battle, the Balance Lab, the shop, save data, every other screen.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-223: Rift Scan story screen keeps its buttons on screen at 1093 x 614; punctuation sits on its word."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now (end of batch).
2. On a Chromebook (or a browser at 125% zoom), Teacher Mode, Start a Rift Scan, close Settings, Start. Tap through the word check until the first story shows: the Done button is on screen without scrolling. The story reads "The fog was thick on the dock." with the period right after "dock".
3. Press "End scan (teacher)" to leave.

CLAUDE TESTS AFTER:
both sizes: Done, Start and Next inside the window on every story (aloud and tap); story text size unchanged; a lit sentence is in view; no space before punctuation on story and question screens; every word still a button with its clip; s219_221.py 106 of 106.

---

## Teacher report batch 2: S-219, S-220, S-221 (run in this order; each says Sync now)

Goes with: `docs/TEACHER-REPORT.md` build order step 3 and `docs/RIFT-SCAN.md`. After this batch the game asks for a code, gives the Rift Scan baseline, and sends records to Mr. Scott's work Sheet. Students start only after Claude tests this batch.

## S-219: The Rift Scan logic and its 12 new word clips

Status: tested (Test 105, Studio 3510464). AI Studio copied the first version of riftScan.ts (before 8035fb9); S-222 brings the newer one.
Prewritten code: yes (studio-code/S-219)
Goes with: Teacher report build order step 3. Run first. Sync now (new audio).

Why: the scan's words, stories, questions, stop rules and "when is a scan due" are reading-instruction rules, so Claude wrote and tested them. Students see no change yet.

PASTE INTO AI STUDIO:

```
Task S-219: the Rift Scan logic and its 12 new word clips. Do only this task. No screens in this task.

Part A, code (copy exactly). Read studio-code/S-219/README.md in the director's repo (jimmaoscott-lang/rift-runners). The code was tested on Studio f879013.
1. Copy studio-code/S-219/riftScan.ts whole to src/lib/riftScan.ts. Change no other code file.
2. Add this to the "Mr. Scott's decisions" section of BUILD.md:
   "Dec 13, 2026, Rift Scan: a student with a code takes the Rift Scan (12 word groups and three short stories) before the first level, and again after the first win of each boss level. It is the teacher's baseline. Words, stories, questions and rules live in src/lib/riftScan.ts; change them only through Claude. No timer on screen, no score shown to the student, tap path always available."

Part B, clips (yours). Record these 12 word clips in Leda's voice, American English, like every other word clip (BUILD.md section 5): did, drone, he, hung, mine, no, raft, sent, shaft, she, slid, were. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Append them to the end of public/assets/audio/words/sprite.mp3 and add their keys to its manifest. Do not move or re-record any existing clip. Record each clip once.

Leave alone: src/lib/teacherReport.ts, src/lib/metrics.ts, speech checking, words, Spanish supports, the battle, the Balance Lab, the shop, every screen.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-219: Rift Scan logic copied from studio-code/S-219 (words, stories, questions, stop rules, when a scan is due); 12 word clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The game opens and plays a level the same as before (no scan screen yet).

CLAUDE TESTS AFTER:
riftScan.ts equals the folder byte for byte; s219.test.mts 69 of 69 on the synced build (it also checks every scan word has a clip); the 12 clips are new keys at the end of the word sprite, no older clip moved, each clip passes the Studio's audio check; listening page rebuilt so Mr. Scott can hear the 12.

---

## S-220: The Rift Scan screen

Status: tested (Test 105, Studio 27a5ef5). Follow-ups: S-222 (End scan), S-223 (story screen fit, punctuation).
Prewritten code: no (screen; every rule and line is in src/lib/riftScan.ts from S-219)
Goes with: Teacher report build order step 3. Run after S-219. Sync now (new voice lines).

Why: the baseline must be read before the first level, or it is lost. The screen only shows and calls; src/lib/riftScan.ts does all scoring.

PASTE INTO AI STUDIO:

```
Task S-220: the Rift Scan screen. Do only this task. The look is yours; the words and rules below are exact. Use src/lib/riftScan.ts and do not change it. Every line the student sees comes from SCAN_TEXT in that file.

1. When it shows. On the title screen, after the Spanish help question and the Runner code card are both closed, call scanDue(progress.levelDifficultyStars). If it returns a reason, show the Rift Scan full screen, the same calm style as the Runner code card. Check again every time the title screen shows (after a battle, after Settings closes, after a code is saved). It never shows during a battle. While it is due, the student cannot start a level or Basic Training: the scan covers the title screen and has no close button or Escape. A student who closes the game mid-scan starts the scan over next time (nothing mid-scan is saved).

2. New component src/components/RiftScanScreen.tsx. Keep a ScanState with createScan(reason) and move it only with the riftScan.ts functions.
   - Intro: SCAN_TEXT.title, then SCAN_TEXT.intro (reason "start") or SCAN_TEXT.introAgain (any other reason), and button SCAN_TEXT.start. Spanish captions on: introEs or introAgainEs under the English.
   - A quiet progress bar from scanProgress(state). No numbers, no score, no timer anywhere on this screen.

3. Word check (phase "words"). Heading SCAN_TEXT.wordsHeading. Show currentWord(state).entry.w large in Lexend (same size as the Forge word), with a speaker button that plays sound.speakWord(word) and calls markHeard(state). Under it, SCAN_TEXT.madeUpNote (Spanish: madeUpNoteEs).
   - Mic path, when speech.usable() and not speech.isTapOnly() and speech.canCheck(entry): line SCAN_TEXT.wordsLineSay and a mic button, like the Forge's. Call speech.listen({ ...entry, pattern: word.pattern }) with no taughtPatterns. Then listenOutcome(result.outcome):
     right or wrong: answerWord(state, { right: outcome === 'right', how: 'said', checker: result.engine }).
     again: show SCAN_TEXT.again and let the student try again (nothing counted).
     tap: show the tap path for this word.
   - Tap path (otherwise): line SCAN_TEXT.wordsLineTap and three sound buttons from wordChoices(word), styled like the Forge's Sound 1, Sound 2, Sound 3 (each plays its word with sound.speakWord when tapped and selects it). Button SCAN_TEXT.next sends answerWord(state, { right: picked === entry.w, how: 'tap', checker: 'tap', picked }).
   - After every answer show SCAN_TEXT.gotIt for about 0.8 seconds, then the next word. Never show right or wrong, never a sound check, rule card or second try.

4. Stories (phase "read"). Heading SCAN_TEXT.storyHeading. currentPassage(state).sentences.
   - Aloud, when canReadSealAloud() (src/lib/sealReading.ts) is true: line SCAN_TEXT.storyLineSay. Read it like the Rift Seal screen does: startSealRead(sentences, callbacks), one sentence lit at a time, a Next button calls reader.next(). Every word can be tapped to hear it. On onDone with ok true: passageRead(state, { mode: 'aloud', right: result.wordsRight, total: result.wordsTotal, wcpm: result.wcpm }). On ok false (any reason but "stopped"): show SCAN_TEXT.micFailed and switch this story to the tap path.
   - Tap path: line SCAN_TEXT.storyLineTap. Show the whole story, every word tappable to hear. Button SCAN_TEXT.done calls passageRead(state, { mode: 'tap' }).
   - Never show words right, percent or words a minute.

5. Questions (phase "questions"). Heading SCAN_TEXT.questionHeading. The story is hidden. Show currentQuestion(state).q with every word tappable to hear and a speaker that reads the whole question, and three answer buttons from questionChoices(question), each with a speaker. Tap an answer to select it, then SCAN_TEXT.next calls answerQuestion(state, picked). Show SCAN_TEXT.gotIt as above.

6. Done (phase "done"). As soon as the phase is "done", call finishRiftScan(state, progress.levelDifficultyStars) once (before any button press, so the record is kept even if the tab closes). Show SCAN_TEXT.doneTitle and SCAN_TEXT.doneLine (Spanish: doneLineEs) and a "Continue" button that returns to the title screen.

7. Teacher Mode. In the Rift Scan screen, Teacher Mode only: a small "End scan (teacher)" button that closes it with no record. In Settings, Teacher report section (S-218), when a student code is saved, add:
   - "Rift Scan due: <reason, or No>" (scanDue) and "Scans on this device: <loadReportStore().scans>".
   - "Start a Rift Scan" calls requestTeacherScan(); the scan shows when Settings closes on the title screen.
   - "Skip the scan that is due" asks "Skip the scan on this device? No record is made." then calls skipDueScan(progress.levelDifficultyStars).

8. Voice lines. Each instruction line has a speaker (sound.speakUI). Record these in Leda's voice like the other UI lines, exact text from SCAN_TEXT: scan.intro (intro), scan.introAgain (introAgain), scan.wordsSay (wordsLineSay), scan.wordsTap (wordsLineTap), scan.madeUp (madeUpNote), scan.storySay (storyLineSay), scan.storyTap (storyLineTap), scan.again (again), scan.micFailed (micFailed), scan.doneLine (doneLine). Append to the end of public/assets/audio/ui/sprite.mp3; do not move any existing clip.

Files: src/App.tsx (when the scan shows), new src/components/RiftScanScreen.tsx, src/components/SettingsModal.tsx (Teacher report rows), the UI voice line list and audio.
Leave alone: src/lib/riftScan.ts, src/lib/teacherReport.ts, src/lib/sealReading.ts, src/lib/speech.ts, src/lib/metrics.ts, words, Spanish supports, the Runner code card, the S-129 Spanish question, the battle, the Balance Lab, the shop, save data.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-220: Rift Scan screen (word check, stories, questions, done) and Teacher report scan rows; 10 voice lines."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In a Chrome guest window, open the game, answer the Spanish question, type a test code (`RR-BCRH`) and Save code. The Rift Scan shows: "Calibrating your rift gear". No level can start.
3. Press Start. Tap through a few words. You never see right or wrong, a score or a timer. The speaker on a word plays it.
4. Miss on purpose (pick a wrong sound) for 8 words in a row: the word check stops and the first story shows.
5. Read the story to yourself (or aloud with the mic), answer its two questions, and finish. "Gear calibrated" shows, then Continue goes to the title and levels open.
6. Settings, Teacher Mode, Teacher report: "Rift Scan due: No" and "Scans on this device: 1". Press "Start a Rift Scan", close Settings: the scan shows again. Turn Teacher Mode on and press "End scan (teacher)" to leave it.

CLAUDE TESTS AFTER:
both sizes: the order (Spanish question, code card, scan); no level while due; mic path and tap path (faked speech results); heard first; the stop rules; aloud story with a faked Seal reader result and a mic failure switching to tap; questions hidden story; finishRiftScan called once at done and the record queued; no numbers on screen; re-scan after a forced boss win; teacher Start, Skip and End; Spanish captions; the 10 voice lines recorded (not the computer voice); no console errors.

---

## S-221: Mr. Scott's Sheet address in the game

Status: tested (Test 105, Studio 119cc20). The real send to the Sheet is Mr. Scott's check.
Prewritten code: yes (studio-code/S-221, one line)
Goes with: Teacher report build order step 3. Run after S-220. Sync now.

Why: records wait on the device until the game knows where to send them. Mr. Scott's work Sheet ("Rift Runners Teacher Data", access Anyone) took test records from an incognito window on Dec 13.

PASTE INTO AI STUDIO:

```
Task S-221: Mr. Scott's Sheet address in the game. Do only this task.

Read studio-code/S-221/README.md in the director's repo (jimmaoscott-lang/rift-runners). In src/lib/teacherReport.ts, make the one FIND and REPLACE it gives (the RR line in TEACHERS). If the FIND text is not in the file exactly once, stop and tell Mr. Scott. Change nothing else in that file.

Add this to the "Mr. Scott's decisions" section of BUILD.md:
"Dec 13, 2026, teacher Sheet: teacher tag RR sends records to Mr. Scott's work Sheet, Rift Runners Teacher Data (the address in TEACHERS in src/lib/teacherReport.ts). The address is public on purpose: it can only add rows, and codes not on the Sheet's Roster go to its Holding tab. Change it only through Claude."

Leave alone: everything else.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-221: RR records go to Mr. Scott's work Sheet (studio-code/S-221)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In your work Sheet, menu Rift Runners, Make 5 student codes. Copy one code from the Roster tab.
3. Wait about 3 minutes for the site to update. In a Chrome guest window, open the game, answer the Spanish question, type that code and Save code. (In your usual browser the code card will not come back; use Settings, Teacher Mode, Teacher report, type the code, Save code. The scan then starts for that code.)
4. Do the Rift Scan by tapping (it can stop early; that is fine). In about a minute, the Sheet's Scans tab has a row with that code and "Baseline".
5. Play one level to the end. In about a minute, the Levels tab has a row with that code. Teacher Mode, Teacher report says "Sending to: Teacher Sheet" and "Waiting to send: 0".
6. If a row is missing, tell Claude what Teacher report says under "Last problem".

CLAUDE TESTS AFTER:
the address equals studio-code/S-221 and nothing else in teacherReport.ts changed; s221.test.mts 10 of 10; s217.test.mts 49 of 50 (the expected no-address case); browser: a record posts to that exact address (faked answer).

---

## Teacher report batch 1: S-216, S-217, S-218 (run in this order, sync once after S-218)

Mr. Scott (Dec 13): build the teacher report now; codes only, records to his own Sheet. Plan: `docs/TEACHER-REPORT.md`. S-216 (the small skin fix below) goes first in the same sitting. Before or beside this batch, set up a test Sheet and run the Sheet check (`docs/TEACHER-SHEET-SETUP.md`); the batch works without it (records wait on the device until a Sheet address is set).

## S-217: Teacher report logic (student code, records, queue, sender)

Status: tested (Test 104, Dec 13)
Prewritten code: yes (studio-code/S-217)
Goes with: CHECKLIST "Teacher report", build order step 1. Run first.

Why: the record format, the student code check and the sender are logic, so Claude wrote and tested them. Students see no change yet.

PASTE INTO AI STUDIO:

```
Task S-217: teacher report logic. Do only this task. No screens in this task.

Read studio-code/S-217/README.md in the director's repo (jimmaoscott-lang/rift-runners), then copy the code exactly. The code was tested on Studio f69237a. If a FIND block below is not in the file exactly once, stop and tell Mr. Scott instead of guessing.

1. Copy studio-code/S-217/teacherReport.ts whole to src/lib/teacherReport.ts.
2. Make the 4 edits in studio-code/S-217/App.tsx.edits.txt to src/App.tsx.
3. Make the 8 edits in studio-code/S-217/RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx.
4. Make the 3 edits in studio-code/S-217/RiftSealScreen.tsx.edits.txt to src/components/RiftSealScreen.tsx.
5. Add this to the "Mr. Scott's decisions" section of BUILD.md:
   "Dec 13, 2026, teacher report: progress stays on the student's device, with one exception. Records with a student code and no name go to the teacher's own Google Sheet (docs/TEACHER-REPORT.md in the director's repo). Never send or store names, nicknames, typed text, audio, or what the speech checker heard. A device with no student code keeps and sends nothing. src/lib/teacherReport.ts holds the rules; change it only through Claude."

Leave alone: progress save (src/lib/metrics.ts), words, speech checking (src/lib/speech.ts), Spanish supports, the battle engine, the Balance Lab, the shop, every screen.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-217: teacher report logic copied from studio-code/S-217 (student code, level records, queue, sender). No screen changes."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play one level to the end (win or lose). The game works exactly as before: same results screen, same Level Report, no new messages.

CLAUDE TESTS AFTER:
teacherReport.ts matches the folder byte for byte; the edits are in place (diff against S-217.patch); s217.test.mts 50 of 50 on the synced build; s217_browser.py at both sizes (one record posted, queue empties); a full played battle makes a record with real words in patterns and missed.

---

## S-218: The runner code question and the report settings

Status: tested (Test 104, Dec 13)
Prewritten code: no (screens; the rules are in src/lib/teacherReport.ts from S-217)
Goes with: CHECKLIST "Teacher report", build order step 1. Run after S-217. Sync now (new voice lines).

Why: each student types their code once; teachers need to see that records are leaving the device; a student with no internet needs a way to hand the report in.

PASTE INTO AI STUDIO:

```
Task S-218: the runner code question and the report settings. Do only this task. The look is yours; the words and rules below are exact. Use only these functions from src/lib/teacherReport.ts (do not change that file): codeQuestionAnswered, skipCodeQuestion, setStudentCode, getStudentCode, reportStatus, sendPending, copyReportText, setTestAddress.

1. The code question (first launch). On the title screen, when codeQuestionAnswered() is false and the S-129 Spanish help question is not showing (shouldAskLanguage is false), show a card, the same style as LanguageQuestionCard. Make it a new component, src/components/RunnerCodeCard.tsx.
   - Title: "Runner code"
   - Line: "Type the code your teacher gave you."
   - One text box: large Lexend capitals, autoComplete off, spellCheck false, autoCapitalize characters, maxLength 9. Placeholder: "Code". Never ask for a name, and never add a second box.
   - Button "Save code": calls setStudentCode(text). If it returns a code, show "Code saved: <code>" for 2 seconds, then close the card. If it returns null, show "That code does not match. Check each letter and number, then try again." and keep the card open.
   - Button "I don't have a code": calls skipCodeQuestion() and closes the card. Nothing else changes.
   - A speaker button reads the line aloud with sound.speakUI. Record these three lines in Leda's voice like the other UI lines: report.codeAsk "Type the code your teacher gave you.", report.codeWrong "That code does not match. Check each letter and number, then try again.", report.copied "Report copied. Paste it where your teacher asked."
   - When Spanish captions are on, show these under the English lines: "Escribe el código que te dio tu maestro." / "Ese código no coincide. Revisa cada letra y número, y vuelve a intentarlo." Button captions: "Guardar código" and "No tengo código".
   - The card never shows during a battle and never shows again on this device once answered.

2. Settings, the student part (no teacher lock). Only when getStudentCode() is not null, add a small "My report" row:
   - "My runner code: <code>"
   - When reportStatus().waiting is more than 0: "Reports waiting to send: <n>" and a button "Copy my report". It copies copyReportText() to the clipboard and shows the toast "Report copied. Paste it where your teacher asked." (speakUI report.copied). If the clipboard is blocked, show the text in a read-only box the student can select.

3. Settings, Teacher Mode only (behind the teacher lock, next to the S-130 Teacher Progress section). A section "Teacher report":
   - "Student code: <code or None>". A text box and "Save code" (setStudentCode; same wrong-code message as above). "Remove code from this device" asks "Remove the code? Records already waiting still send." then calls setStudentCode(null).
   - Status from reportStatus(): "Waiting to send: <waiting>", "Last sent: <lastOk as date and time, or Never>", "Last problem: <lastError, or None>", "Sending to: <Teacher Sheet | Test address | No address yet>" (address teacher, test, none), "Device: <dev>".
   - "Send now": awaits sendPending(), then shows "Sent <sent>. Waiting <left>." plus the error if there is one, and refreshes the status lines.
   - "Copy report": same as the student button.
   - "Test address (this device only)": a text box, "Save" and "Clear". Save calls setTestAddress(text); if it returns an empty string, show "That is not an Apps Script web app address. It starts with https://script.google.com/ and ends with /exec." Clear calls setTestAddress(""). Under it: "For testing. Leave empty to use the teacher's Sheet."

Files: src/App.tsx (show the card), new src/components/RunnerCodeCard.tsx, src/components/SettingsModal.tsx, the voice line list and audio for the three lines.
Leave alone: src/lib/teacherReport.ts, src/lib/metrics.ts, speech checking, words, Spanish supports, the S-129 Spanish question, the battle, the Balance Lab, the shop, save data.

Then:
1. Run npm run lint and npm run build.
2. Add a docs/SESSION-LOG.md entry: "S-218: runner code question on first launch, My report row, Teacher report section in Settings."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In a Chrome guest window, open the game. Answer the Spanish question. The Runner code card shows. Type `RR-2222` and press Save code: the "does not match" line shows.
3. Press "I don't have a code": the card closes. Reload: it does not come back.
4. In Settings, Teacher Mode, Teacher report: type a code from your Sheet's Roster (or `RR-BCRH`, a test code) and Save code. "Student code" shows it. "Sending to" says No address yet (or Test address if you saved one).
5. Play one level to the end. Teacher report shows "Waiting to send: 1". Copy report gives text that starts "Rift Runners report for".
6. If your test Sheet is ready: paste its address into Test address, Save, press Send now. It says "Sent 1. Waiting 0." and the Sheet's Levels tab has a row (the code must be on the Roster; otherwise the row is on the Holding tab).

CLAUDE TESTS AFTER:
both sizes: the card's order after the Spanish question, wrong and right codes, skip, no return after reload, never in battle; My report row only with a code; Teacher report section only in Teacher Mode; Send now against a faked script; Copy report text; no name box anywhere; Spanish captions; the three voice lines are recorded (not the computer voice).

---

## S-216: Try any skin never changes the student's saved skins

Status: tested (Test 104, Dec 13)
Prewritten code: no (small screen change; the rules in src/lib/shop.ts stay)
Goes with: Test 103 problem 1. Small; run it in the next sitting and sync with that batch.

Why: in Teacher Mode, Try any skin saves the tried skin as the student's own choice. A student who bought and used Glacier finds the Tesla Spire back on Standard after a teacher shows skins on their Chromebook.

PASTE INTO AI STUDIO:

```
Task S-216: Try any skin never changes the student's saved skins. Do only this task.

Today, in src/components/SkinShopModal.tsx, handleEquip() calls saveShop() even while Teacher Mode "Try any skin" is on. That writes the tried skin into the student's saved equipped skins. Change it so trying is never saved:

1. src/components/SkinShopModal.tsx, handleEquip(): when effectiveTryAny is true, do not call saveShop(). Update the screen with setShop(next) and record the pick with onChangeTeacherTried(tower, pick), where pick is the skin id, or null for Standard. Do this for every pick while trying, owned or not.
2. The try list must be able to hold Standard. Change teacherTriedEquipped (in src/App.tsx and SkinShopModal.tsx) from Partial<Record<DefenderType, SkinId>> to Partial<Record<DefenderType, SkinId | null>>. onChangeTeacherTried(tower, null) stores null (Standard) for that tower; it no longer deletes the tower. The tower is removed from the list only when Try any skin turns off or Teacher Mode ends (both already clear the whole list).
3. Where the try list is laid over the saved shop (loadInitialShopState in SkinShopModal.tsx and the battle start in App.tsx): a skin id sets that tower's equipped skin; null removes that tower from equipped, so it shows Standard. The saved shop in localStorage is not changed.
4. When Try any skin is off, Use and Standard work exactly as now and save with saveShop().

Leave alone: src/lib/shop.ts, src/data/skins.ts, the battle engine, the Balance Lab, buying, cogs, the Level Report, words, speech, the progress save, Spanish supports, the shop's look.

Then:
1. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-216: Teacher Mode Try any skin never saves; the student's own skins stay as they were."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. As a student, buy Glacier and use it.
3. Teacher Mode, Try any skin on, Use Rift Shadow on the Tesla Spire. Start a battle: the Tesla Spire is Rift Shadow.
4. Back in the shop (still trying), tap Standard on the Tesla Spire. A battle shows the normal Tesla Spire.
5. End Teacher Mode. The shop shows Glacier In use, and a battle shows the Glacier Tesla Spire.

CLAUDE TESTS AFTER:
shop.ts and skins.ts unchanged; browser: steps 2 to 5 at both sizes; the shop save in localStorage never changes while trying; s214_215_shop.py still 37 of 37.

---

## Skin shop batch: S-213, S-214, S-215 (run in this order, sync once after S-215)

Mr. Scott (Dec 13): World 4 is complete, so the shop starts now. AI Studio designs the look of the shop screen, the cards, the title button, the Level Report line and the banner; Claude set only the rules, words and numbers (docs/SHOP-DESIGN.md). Anchor glow skins come in a later prompt.

## S-213: Skin shop logic (cogs, buying, using skins, rare feats, saving)

Status: tested (Test 103, Studio f69237a)
Prewritten code: yes (studio-code/S-213)
Goes with: CHECKLIST "Skins for towers and the Rift Anchor", prompts after World 4 is complete. Run first.

Why: the shop's rules (how many cogs a win pays, back pay, rare feats, saving apart from progress) are logic, so Claude wrote and tested them. Students see no change yet; cogs start counting quietly.

PASTE INTO AI STUDIO:

```
Task S-213: skin shop logic. Do only this task. No screens in this task.

Copy studio-code/S-213 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Do not retype, reorder or change anything. If an edit's anchor line is not in the file, stop and tell Mr. Scott.
- New file src/data/skins.ts: copy skins.ts whole.
- New file src/lib/shop.ts: copy shop.ts whole.
- src/App.tsx: App.tsx.edits.txt (3 edits).
- src/lib/metrics.ts: metrics.ts.edits.txt (3 edits).
Leave alone: the battle engine (src/game/), the Balance Lab (src/balance/), words, runes, speech, locks, the progress save, every screen.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "Skin shop (Dec 13, S-213): looks only. Cogs are earned by winning levels: first win Easy 10, Normal 15, Hard 20, Expert 25, plus 10 for 90% or more right on the first try or 5 for 75 to 89% (at least 10 words); a repeat win pays 3; losses and Basic Training pay nothing. Wins saved before the shop get one-time back pay. Prices 60 a skin, Royal Gold 100. Rare skins are never sold. No loot crates, no random draws. The shop saves under rift_runners_shop_v1, apart from progress. Skins never change battle numbers, the Balance Lab or the robot. Shop rules live in src/lib/shop.ts and src/data/skins.ts; do not change them without Claude. Every student screen says cogs."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-213: skin shop logic, skins.ts and shop.ts, back pay on load, cogs at battle end, Teacher setting skinShop (studio-code/S-213)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game loads and plays a level as before. Nothing new shows yet.

CLAUDE TESTS AFTER:
skins.ts and shop.ts equal studio-code; App.tsx and metrics.ts equal the patch; s213.test.mts 49 of 49; s213_browser.cjs 10 of 10 at both sizes.

---

## S-214: The Skins shop screen

Status: tested (Test 103, Studio f69237a)
Prewritten code: no (look only; the rules come from src/lib/shop.ts)
Goes with: S-213. Run after S-213.

Why: students need a place to spend cogs. Mr. Scott wants to see what AI Studio designs, so the look is AI Studio's choice inside the rules below.

PASTE INTO AI STUDIO:

```
Task S-214: the Skins shop screen. Do only this task. S-213 must already be built.

You design the look: layout, colors, frames, icons, any small animation. Make it feel like an armory for teens, not a toy store, and match the game's existing style. Use only what src/lib/shop.ts and src/data/skins.ts give you for every rule, number and word. Do not change those two files.

Build:
1. A "Skins" button on the title screen, beside Settings. Hidden when the Teacher setting skinShop is off.
2. The shop screen. Load the shop with loadShop() each time it opens, and save with saveShop() after every change.
   - Top: the title "Skins" and the student's cogs (a cog icon and the number).
   - One section per tower from shopTowers(unlocked level ids). Use the same unlocked level list the title screen's level picker uses. Section heading: the tower's name from DEFENDERS.
   - In each section, a Standard card first (the tower's normal sprite), then one card per skin from skinsForTower(tower).
   - Each card: the picture (about 128 px), the name, priceText(skin), and for a rare skin the feat (RARE_FEATS[skin.feat].text) and featProgress(...).text. One button whose words come from cardButtonText(cardButton(...)). Use cardButton() to decide what the button does: buy asks first, use equips, in use and rare do nothing, short is dimmed.
   - Under the last section, the line SHOP_TEXT.moreSoon ("More skins open as you meet new towers.").
   - Buy asks one question with buyQuestion(skin) ("Buy Glacier for 60 cogs?") and Yes / No buttons. Yes calls buySkin(); the cog count updates at once.
   - Use calls equipSkin(); the Standard card's Use calls equipSkin(state, tower, null).
   - Every card has a speaker button that reads cardSpeech(...) aloud with the game's existing word voice (the same way other screens read a line).
3. Teacher Mode only: a "Try any skin" switch at the top of the shop. While it is on, pass teacherTryAny = true to cardButton() and equipSkin(), so the teacher can show any skin without cogs. It is not saved and turns off when Teacher Mode ends.
4. Teacher setting "Skin shop" (settings.skinShop, on by default), with the other Teacher settings behind the teacher lock. Off hides the Skins button. Cogs still save while it is off.

Rules: Lexend (or OpenDyslexic when chosen) for all words, large and high contrast. Fits 1366 x 768 and 1093 x 614 with no sideways scroll; long lists scroll inside the screen. Works by mouse, touch and keyboard. Back or Close returns to the title screen.
Leave alone: src/lib/shop.ts, src/data/skins.ts, the battle engine, the Balance Lab, words, speech, the progress save, Spanish supports.

Then:
1. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-214: Skins shop screen and title button; Teacher Mode Try any skin; Teacher setting Skin shop."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title screen has a Skins button. The shop shows his cogs, the Standard card and skins for each tower he has met, with prices.
3. With enough cogs, Buy asks "Buy Glacier for 60 cogs?", Yes takes 60 cogs and the button turns to Use, then In use. Close and reopen: it is still owned and in use.
4. A skin he can't afford says "Need __ more cogs." Rift Shadow says Rare, with "World 4 on Expert: _ of 5".
5. The speaker button reads the card aloud.
6. Teacher Mode: Try any skin lets him use any skin with no cogs. Turning Teacher Mode off puts unbought skins back to Standard.
7. Teacher setting Skin shop off hides the Skins button.
8. He likes the look.

CLAUDE TESTS AFTER:
shop.ts and skins.ts unchanged; browser at both sizes: button, sections, buy, use, short, rare progress, speaker, Try any skin, setting off; cogs and owned skins survive reload; no sideways scroll.

---

## S-215: Skins in battle, the Level Report cog line, the rare banner

Status: tested (Test 103, Studio f69237a)
Prewritten code: no (look only; the rules come from src/lib/shop.ts)
Goes with: S-213, S-214. Run after S-214. **Sync after this prompt** (end of the batch).

Why: a skin has to show on the student's towers, and the Level Report should show what a win earned.

PASTE INTO AI STUDIO:

```
Task S-215: skins on towers in battle, the Level Report cog line and the rare skin banner. Do only this task. S-213 and S-214 must already be built.

1. Skins in battle. When a battle starts, load the shop once with loadShop(). For each tower type, the picture is towerSkinPicture(state, type, { shopOn: settings.skinShop, teacherTryAny }), or the normal sprite from SPRITE_URLS when it returns null. Load the skin pictures the same way the normal sprites load (src/game/sprites.ts). Every placed tower of that type uses it, at the same size and spot as the normal sprite. Upgrade marks, range rings, effects, the tower picker and loadout icons stay as they are. If a skin picture fails to load, use the normal sprite. Skins change only in the shop, never during a battle.
2. Level Report cog line. On the Level Report after a battle (src/components/ResultsScreen.tsx), read lastBattleShopResult(). When its award is not null and settings.skinShop is on, show cogLine(award) as one line, for example "+20 cogs (15 Normal win, 5 read-right bonus)", with a speaker button that reads it aloud. You choose how it looks.
3. Rare banner. When lastBattleShopResult().banners is not empty and settings.skinShop is on, show rareBannerText(id) for each, for example "Rare skin earned: Rift Shadow. Use it in the Skins shop.", on the Level Report, with a speaker button. You choose how it looks. It stays until the student closes the report, with no timer.

Leave alone: src/lib/shop.ts, src/data/skins.ts, battle numbers, the Balance Lab and the robot (they must never read skins), words, speech, the progress save, Spanish supports.

Then:
1. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-215: equipped skins on towers in battle; Level Report cog line; rare skin banner."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. With Glacier in use, every Tesla Spire he places in battle is the ice one, same size and spot. Standard puts the old look back.
3. A first win on a level shows a cog line on the Level Report, and the cogs show in the shop. A repeat win shows "+3 cogs (repeat win)". A loss shows no line.
4. Teacher setting Skin shop off: towers use the normal look and the cog line is hidden.
5. Sync now (end of the batch).

CLAUDE TESTS AFTER:
shop.ts, skins.ts and src/balance/ unchanged; browser at both sizes: a placed Tesla uses the Glacier picture when equipped; a won battle shows the right cog line and cogs saved; a loss shows none; the rare banner on a set-up save; setting off; Lab numbers unchanged on one level.

---

## W4-L5 balance batch: S-208, S-209, S-210, S-211, S-212 (run in this order, sync once after S-212)

From Fable's answer and Mr. Scott's dial tests (docs/fable-w4l5-expert/ANSWER.md, section 5), then the smart-plan trial and his approved numbers (Dec 13). All five are prewritten and tested together on Studio 46316dc. S-208 and S-212 are the changes students feel in battle (S-212 sets the final W4-L5 health; it needs S-208 first); S-209 and S-210 change only the Balance Lab; S-211 fixes a number on the end screen.

---

## S-208: The Leviathan Deep, Expert health 0.20

Status: tested (Studio 34ea773, Test 102)
Prewritten code: yes (studio-code/S-208)
Goes with: W4-L5 stage 7 (balance), Mr. Scott's decision Dec 13 (option A). S-212 later in this batch moves Expert to 0.18; run S-208 anyway (S-212's edit looks for S-208's line).

PASTE INTO AI STUDIO:

```
Task S-208: The Leviathan Deep (W4-L5) Expert health 0.20. Do only this task.

Copy studio-code/S-208 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (1 edit)
Leave alone: Easy, Normal and Hard on this level, every other level, the waves, words, runes, locks, speech, save data, the Balance Lab.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "The Leviathan Deep (W4-L5) Expert health 0.20, Dec 13 (Mr. Scott's dial tests: won at 174%, Anchor 9 of 20). Nothing else changes. Fallback if the quiet middle waves bother him: an Expert-only wave list with tougher Waves 4 to 6."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-208: W4-L5 Expert health 0.115 to 0.20 (studio-code/S-208)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Leviathan Deep on Expert with the Builder Mode dial at 100 feels like his 174 test did (hero powers needed from about Wave 4).

CLAUDE TESTS AFTER:
level1.ts equals studio-code applied; score.mts w4-l5 expert reads 0.2.

---

## S-209: The Balance Lab aims the Harpoon Gun like the game

Status: tested (Studio 34ea773, Test 102)
Prewritten code: yes (studio-code/S-209)
Goes with: Fable fix 2 (docs/fable-w4l5-expert/ANSWER.md). Run after S-208.

Why: in the game only the Rail Turret starts on "Strongest". The Lab started the Harpoon Gun on "Strongest" too, so its Harpoons chased Brutes while eels ran past, and every Lab number with a Harpoon was too gloomy. With the fix, Mr. Scott's Expert plan at 0.20 wins 5 of 8 in the Lab (0 of 8 before), which matches his real win.

PASTE INTO AI STUDIO:

```
Task S-209: the Balance Lab aims the Harpoon Gun like the game. Do only this task. S-208 must already be built.

Copy studio-code/S-209 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/balance/sim.ts: sim.ts.edits.txt (1 edit)
- src/balance/bot.ts: bot.ts.edits.txt (5 edits)
Leave alone: the battle engine (src/game/), every level's data, every screen, speech, save data, words, runes, locks.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "Balance Lab, Dec 13 (S-209): towers start on the same target as in the game. Only the Rail Turret starts on Strongest; the Harpoon Gun starts on First. Lab numbers for World 4 levels move up a little; locked health stays locked."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-209: the Lab's Harpoon Gun starts on First, as in the game (studio-code/S-209)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game plays the same as before (this changes only the Balance Lab).

CLAUDE TESTS AFTER:
sim.ts and bot.ts equal studio-code applied; the saved plan at 0.20 gives 5 of 8; golden plans on levels without the Harpoon 0 moved.

---

## S-210: Mr. Scott's Expert win as the Lab's saved plan, one east Lens for the robot

Status: tested (Studio 34ea773, Test 102)
Prewritten code: yes (studio-code/S-210)
Goes with: Fable fix 3. Run after S-209.

Why: the Lab's "Best known plan" check (Test Plans check 21) has always been empty. It now holds Mr. Scott's real Expert win on The Leviathan Deep, so the Lab reports a smart human plan next to its robot. The robot also stops buying a Lens for the west road, where no hidden creature walks.

PASTE INTO AI STUDIO:

```
Task S-210: Mr. Scott's Expert win as the Lab's saved plan, and one Lens per hidden road for the robot. Do only this task. S-208 and S-209 must already be built.

Copy studio-code/S-210 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/balance/bestKnownPlans.ts: replace the whole file with studio-code/S-210/bestKnownPlans.ts
- src/balance/bot.ts: bot.ts.edits.txt (5 edits)
Leave alone: the battle engine (src/game/), every level's data, every screen, speech, save data, words, runes, locks. Do not change the Balance Lab screen.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "Balance Lab, Dec 13 (S-210): the Best known plan check holds Mr. Scott's Expert win on The Leviathan Deep (one Sentinel Lens, east road). On roads that never meet, the robot owns one Lens per road that hidden creatures walk, on that road's side."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-210: Mr. Scott's W4-L5 Expert plan saved for check 21; robot buys one Lens per hidden road (studio-code/S-210)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game plays the same as before (this changes only the Balance Lab).

CLAUDE TESTS AFTER:
bestKnownPlans.ts and bot.ts equal studio-code; check 21 on W4-L5 Expert prints "Mr. Scott's Expert win (Dec 13)" with about 5 of 8 wins; the robot's best plan has one Lens, east.

---

## S-211: The end screen counts the Sentinel Lens's kills

Status: tested (Studio 34ea773, Test 102)
Prewritten code: yes (studio-code/S-211)
Goes with: Fable fix 4. Run after S-210. No sync yet: S-212 comes next and ends the batch.

Why: the Lens shoots the Archer's arrow, so its kills showed as "Archer Tower" and the Lens always showed 0, even on maps with no Archer.

PASTE INTO AI STUDIO:

```
Task S-211: the Level Report counts the Sentinel Lens's own kills. Do only this task.

Copy studio-code/S-211 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: CanvasBattleEngine.ts.edits.txt (1 edit)
Leave alone: the Level Report screen's look (it already lists every weapon by name), speech, save data, words, runes, locks, every level's data, the Balance Lab.

Then:
1. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-211: Sentinel Lens kills are booked to the Lens, not the Archer Tower (studio-code/S-211)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play The Leviathan Deep with a Lens and no Archer Tower. The end screen shows a Sentinel Lens kill count above 0 and no Archer Tower line.

CLAUDE TESTS AFTER:
CanvasBattleEngine.ts equals studio-code applied; browser play to the end screen at both sizes shows a Lens row with kills.

---

## S-212: The Leviathan Deep final health; the Lab reads Expert at 95%

Status: tested (Studio 34ea773, Test 102)
Prewritten code: yes (studio-code/S-212)
Goes with: W4-L5 stage 7 (balance), Mr. Scott's approval Dec 13 (Normal 0.16, Hard 0.14, Expert 0.18; the Lab reads Expert at 95%). Smart-plan trial ranked 2 problem. Run after S-211. **Sync after this prompt** (end of the batch).

Why: the smart-plan trial found Normal 0.07 and Hard 0.095 far too easy (a careless plan lost nothing on Normal), and Mr. Scott won Normal at double health with the Anchor at 18. He decided an Expert player reads about 95% right, which costs about 0.02 to 0.04 of health, so Expert moves from 0.20 to 0.18.

PASTE INTO AI STUDIO:

```
Task S-212: The Leviathan Deep (W4-L5) final health, and the Balance Lab reads Expert at 95%. Do only this task. S-208 to S-211 must already be built.

Copy studio-code/S-212 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (1 edit)
- src/balance/labTypes.ts: labTypes.ts.edits.txt (3 edits)
Leave alone: Easy health on this level (0.06), every other level's health, the waves, words, runes, locks, speech, save data, the battle engine (src/game/), every screen.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "The Leviathan Deep (W4-L5) final health, Dec 13 (S-212): Easy 0.06, Normal 0.16, Hard 0.14, Expert 0.18. This replaces the Expert 0.20 line from S-208. Expert is judged with a 95% reader: the Balance Lab reads Expert at 95% (it was 100%), and its top column says 95%. Every level's Expert Lab score moves a little; locked health stays locked."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-212: W4-L5 health Normal 0.16, Hard 0.14, Expert 0.18; Lab Expert reads 95%, robot v3.2 (studio-code/S-212)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Balance Lab title line says Robot v3.2.
3. Play The Leviathan Deep on Normal with the Builder Mode dial back at 100. It should feel a little harder than his dial-200 Normal test (that was 0.14, now 0.16): a real fight, the Anchor well above half for a good plan.
4. Sync now (end of the batch).

CLAUDE TESTS AFTER:
level1.ts and labTypes.ts equal studio-code applied; s212.test.mts 9 of 9; s212_play.py 16 of 16 at both sizes; S-211's Lens row on the end screen; re-save golden plans (Expert lines move by design).

---

## S-207: The Leviathan Deep's tower ground and final health (W4-L5 stage 7)

Status: built (Studio 46316dc; Expert health replaced by S-208)
Prewritten code: yes (studio-code/S-207)
Goes with: W4-L5 stage 7 (Build C, Fixes and balance). **Sync now.**

Why: S-203 left the level with no traced tower ground, so a tower could stand on the bay shores, tide pools, seaweed and rocks. This closes them and sets the final health from Claude's Test 101 (Normal 0.07, Hard 0.095, Expert 0.115; Easy stays 0.06).

PASTE INTO AI STUDIO:

```
Task S-207: The Leviathan Deep's tower ground and final health. Do only this task.

Copy studio-code/S-207 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/buildGround.ts: buildGround.ts.edits.txt (2 edits)
- src/data/level1.ts: level1.ts.edits.txt (1 edit)
Leave alone: speech, save data, words, runes, locks, every other level, every other BUILD_GROUND entry, the map and the water from S-203.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "The Leviathan Deep (W4-L5) final health, Dec 13 (Claude, Test 101): Easy 0.06, Normal 0.07, Hard 0.095, Expert 0.115. Tower ground traced (S-207): bay shores, tide pools, seaweed, rocks and the cliff base are closed to towers."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-207: The Leviathan Deep tower ground and final health (studio-code/S-207)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In The Leviathan Deep an ordinary tower cannot be placed on the bay shores, the tide pools, the seaweed, the rocks or the road edges. It can be placed on open sand inside the folds of both roads.
3. The Net Boat still goes only on the two dark bays.
4. Sync now.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied; engine_grid.py on W4-L5; score.mts at all four difficulties on the level's own health; rule 3 and the Golem and Frost checks with Lenses; browser at both sizes.

---

## W4-L5 batch: S-204, S-205, S-203, S-206 (run in this order, sync once after S-206)

The batch builds The Leviathan Deep's creatures, the Net Boat, the map and the waves. Needs the banked pictures from `docs/ART-LIST-W4.md` (Level 5, pieces A to E) before S-205 and S-203: the Net Boat, Eel Strike, Pirate Wraith and Leviathan sprites and the map. S-204 and S-205 have a stand-in picture so they build without art, then you point the keys at the banked pictures. The level stays unlinked from play until S-206 turns on its waves.

---

## S-206: The Leviathan Deep's waves, health, start money and the two-road robot

Status: tested (Test 101, Studio c231533)
Prewritten code: yes (studio-code/S-206)
Goes with: W4-L5 stage 2 (World prompts). Run last, after S-204, S-205 and S-203. **Sync now** (the end of the batch).

Why: gives the level its own 8 waves (wraiths and the Leviathan on the east road only), draft health, 700 start crystals and the Net Boat in its tower list, and teaches the Balance Lab robot to defend two roads that never meet.

PASTE INTO AI STUDIO:

```
Task S-206: The Leviathan Deep's waves, health and the two-road Lab robot. Do only this task. S-204, S-205 and S-203 must already be built.

Copy studio-code/S-206 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (2 edits)
- src/balance/bot.ts: bot.ts.edits.txt (7 edits)
Leave alone: speech, save data, words, runes, locks, every other level, every screen, the map and the water from S-203.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "The Leviathan Deep (W4-L5), Dec 13: on Easy only the Pirate Wraiths are visible (a faint shimmer, towers can still shoot them); Normal and up keep them invisible. The Net Boat stays anchored on its deep bay (it does not drift). The Leviathan always comes up the east road. The two roads never meet; one Rift Anchor. Health numbers are drafts until Claude's stage 6 test." Also change BUILD.md section 3 item 8 (it is out of date; the Net Boat is built now): say "8. The Net Boat is built (S-205): deep water only, at most 2."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-206: The Leviathan Deep waves, draft health, 700 start crystals, Net Boat in the tower list, two-road robot (studio-code/S-206)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Net Boat shows in The Leviathan Deep's tower bar and can be placed only on the two dark bays.
3. Waves 1 to 7 and the Final Wave run. Pirate Wraiths come only from the east rift. The Leviathan comes only in the Final Wave, on the east road.
4. Sync now.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied; s206.test.ts 4 of 4; the Lab robot output on W4-L4, W3-L5 and W2-L3 unchanged; health runs (tools/difficulty/score.mts) at all four difficulties against the brief's targets; set the final health; play the level at both sizes; trace the tower ground (stage 6).

---

## S-203: The Leviathan Deep's map, the two roads and the deep bays

Status: tested (Test 101, Studio c231533)
Prewritten code: no (wire the banked painting and trace the roads and the water; Claude traces the tower ground at stage 6)
Goes with: W4-L5 stage 5 (World). Needs banked art W4-L5-A (docs/ART-LIST-W4.md, Level 5). Run after S-205. **Sync now** is not needed; the batch syncs after S-206.

Why: The Leviathan Deep still borrows Barnacle Wreck's map. Its own map has two roads that never meet, from a sea cave in the west and a wrecked reef in the east, each folding three times to the altar where the Rift Anchor stands, and two bays of deep water that only the Net Boat may use.

PASTE INTO AI STUDIO:

```
Task S-203: give The Leviathan Deep (W4_LEVEL5 in src/data/level1.ts) its own map. Do only this task. S-205 must already be built, and the painting src/assets/images/map_w4_l5_leviathan_deep_<number>.jpg must be in the project (banked from docs/ART-LIST-W4.md, Level 5, piece A, in the jimmaoscott-lang/rift-runners repo).

Files to change: src/data/level1.ts (W4_LEVEL5 only: add the map fields below directly after the line "  name: 'The Leviathan Deep'," inside it, or wherever its name line is), src/game/sprites.ts (the 'w4-l5' MAP_URLS line), src/data/buildGround.ts (delete only the stand-in at the end: the line "BUILD_GROUND['w4-l5'] = BUILD_GROUND['w4-l4'];" and the comment just above it), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in W4_LEVEL5 (words, runes, locks, towers, waves, health), every other level and every other BUILD_GROUND entry, src/balance/, the battle engine.

1. backdropImage: the banked painting's path. In MAP_URLS set 'w4-l5' to the same file and delete the stand-in line that points it at 'w4-l4' and its comment.
2. Trace the two painted roads down their middle, as [u, v] fractions of the picture's width and height (1400 x 782), 15 to 30 points each, like other levels' pathUv:
   - pathUv: starts in the middle of rift A (the west sea cave) and follows road A to the altar.
   - extraPathsUv: [ <one list> ]: starts in the middle of rift B (the east wrecked reef) and follows road B to the same altar.
   - Both lists must END on the exact same last point (the Anchor). Before that they must not share any point.
   - The layout they should follow (from the brief): road A (0.04, 0.30), (0.10, 0.70), (0.187, 0.22), (0.273, 0.70), (0.36, 0.22), (0.42, 0.50), (0.485, 0.50), Anchor (0.50, 0.50). Road B (0.96, 0.70), (0.90, 0.30), (0.813, 0.78), (0.727, 0.30), (0.64, 0.78), (0.58, 0.50), (0.515, 0.50), the same Anchor. Put points on every bend so the line stays on the painted road. Trace what is painted; where the painting differs from these numbers, follow the painting.
3. riftUv: the middle of rift A. extraRiftsUv: [ [u, v] of the middle of rift B ]. campUv: the Anchor on the altar (the last point of both roads). wardenUv: open sand beside the altar, not on a road and not in a bay.
4. waterPolys (NOT noBuildPolys; S-205 added this field): trace the two bays of dark deep water, each as one polygon with a label ("North bay", "South bay"), 10 to 20 points each, following the painted shoreline and staying a little inside it. The tide pools elsewhere are not deep water; leave them out.
5. noBuildPolys (each with a label), traced from the painting and kept tight: the altar and its pillars around the Anchor; the west cliff and sea cave around rift A; the wrecked ship hull and the reef around rift B. The sand, wet sand, small pools and the open sand inside the folds stay buildable (Claude traces small rocks in the tower ground next). Keep the bottom-left Locks bar corner clear as usual. riverUv: [].
6. Do not add pads; the level keeps Free Placement.
7. Point the sprite keys at the banked pictures (they sit in src/assets/images, from docs/ART-LIST-W4.md, Level 5): eelstrike, piratewraith, leviathan and net in src/game/sprites.ts. Replace the stand-in paths S-204 and S-205 left (the Tide Runner, Gale Wraith, Frostfang Wyrm and Frost Totem pictures). If a banked picture is missing, leave that key's stand-in and say which one.
8. In BUILD.md, Mr. Scott's decisions, add: "The Leviathan Deep map (S-203): two roads that never meet, from a west cave and an east reef, to one Anchor on the altar; the two dark bays are deep water (waterPolys), where only the Net Boat can be built. Claude traces the tower ground (BUILD_GROUND['w4-l5']) in a later prompt."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-203: The Leviathan Deep map, two traced roads, two deep bays, sprite keys pointed at banked art; Barnacle Wreck stand-ins removed."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open The Leviathan Deep. The painting shows; the creature paths start at the two rifts and walk the two painted roads without cutting corners.
3. An ordinary tower cannot be placed in either dark bay or on the roads or the altar; it can be placed on the sand inside the folds.
4. The Net Boat can be placed in a bay and nowhere on land.

CLAUDE TESTS AFTER:
Overlay the traced roads and bays on the painting; two-road coverage (sketch 0.71), the two strong areas, bay polygons inside the painted water; then trace the tower ground (tools/placement/README.md, "A new map") for the stage 6 prompt.

---

## S-205: The Net Boat and deep water

Status: tested (Test 101, Studio c231533)
Prewritten code: yes (studio-code/S-205)
Goes with: W4-L5 stage 2 (World prompts). Run after S-204. Needs banked art W4-L5-B (the Net Boat); builds with a stand-in without it.

Why: adds the new tower. A Net Boat floats on deep water, never moves, slows creatures with nets, and its two specs pull fliers down to the ground or hurt what they catch. Only two at a time.

PASTE INTO AI STUDIO:

```
Task S-205: the Net Boat and deep water. Do only this task. S-204 must already be built.

Copy studio-code/S-205 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (6 edits)
- src/game/CanvasBattleEngine.ts: CanvasBattleEngine.ts.edits.txt (6 edits)
- src/balance/sim.ts: sim.ts.edits.txt (4 edits)
- src/balance/bot.ts: bot.ts.edits.txt (5 edits)
- src/data/ellSpanish.ts: ellSpanish.ts.edits.txt (1 edit)
- src/balance/planned/plannedLevels.ts: plannedLevels.ts.edits.txt (1 edit)
- src/balance/testPlans.ts: testPlans.ts.edits.txt (1 edit)
- src/game/sprites.ts: sprites.ts.edits.txt (2 edits)
Leave alone: speech, save data, words, every level's lists, every screen layout. No level lists the Net Boat yet.

Then: if the banked picture src/assets/images/sprite_net_boat_<number>.jpg exists (docs/ART-LIST-W4.md, Level 5, piece B), change the 'net' key in src/game/sprites.ts from the stand-in to that picture. If not, leave the stand-in and say so.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-205: Net Boat and deep water (studio-code/S-205)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing else in the game changed: play one level quickly; towers, creatures and menus all look and act as before.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied; s205.test.ts 7 of 7; s205_game.py at both sizes (15 of 15); golden plans 0 moved.

---

## S-204: The Eel Strike, the Pirate Wraith and the Leviathan

Status: tested (Test 101, Studio c231533)
Prewritten code: yes (studio-code/S-204)
Goes with: W4-L5 stage 2 (World prompts). Run first in the batch. Needs banked art W4-L5-C, D and E; builds with stand-ins without it.

Why: adds the three new creatures. The Eel Strike is fast and leaps over a Stone Golem and a Spike Pit. The Pirate Wraith flies and is invisible except on Easy. The Leviathan is the World 4 boss: a Golem cannot hold it, and it calls three Eel Strikes at two-thirds and at one-third health ("Deep Call").

PASTE INTO AI STUDIO:

```
Task S-204: the Eel Strike, the Pirate Wraith and the Leviathan. Do only this task. S-201 and S-202 must already be built.

Copy studio-code/S-204 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists numbered edits with a FIND and a REPLACE block; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (4 edits)
- src/game/CanvasBattleEngine.ts: CanvasBattleEngine.ts.edits.txt (9 edits)
- src/balance/sim.ts: sim.ts.edits.txt (5 edits)
- src/data/intel.ts: intel.ts.edits.txt (1 edit)
- src/balance/testPlans.ts: testPlans.ts.edits.txt (1 edit)
- src/game/sprites.ts: sprites.ts.edits.txt (2 edits)
Leave alone: speech, save data, words, every level's waves and lists, every screen layout. No level lists the new creatures yet.

Then: point the three sprite keys at the banked pictures if they exist in src/assets/images (docs/ART-LIST-W4.md, Level 5): eelstrike at sprite_eel_strike_<number>.jpg, piratewraith at sprite_pirate_wraith_<number>.jpg, leviathan at sprite_leviathan_boss_<number>.jpg. Replace the stand-ins (Tide Runner, Gale Wraith, Frostfang Wyrm). If one is missing, leave its stand-in and say which.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-204: Eel Strike, Pirate Wraith, Leviathan with Deep Call (studio-code/S-204)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing else in the game changed: play one level quickly; creatures, towers and menus all look and act as before.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied; s204.test.ts 7 of 7; s204_game.py at both sizes (10 of 10); golden plans 0 moved.

---

## S-202: The Leviathan Deep battle orders, the World 4 Seal and the clips

Status: tested (Test 100, Studio ae13bf5)
Prewritten code: yes (studio-code/S-202), plus clips AI Studio records
Goes with: W4-L5 stage 2 (Words). Run after S-201. Sync now.

Why: The Leviathan Deep needs its 12 own boss orders, the World 4 Seal "The Deep Went Still", and a clip for every new word, so every word can be tapped and heard.

PASTE INTO AI STUDIO:

```
Task S-202: The Leviathan Deep battle orders, the World 4 Seal and the clips. Do only this task. S-201 must already be built.

Part A, code (prewritten): copy studio-code/S-202 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts: battleOrders.ts.edits.txt (4 edits)
- src/data/riftSeal.ts: riftSeal.ts.edits.txt (2 edits)
Leave alone: every other file in Part A, speech, save data, every other level and every screen layout.

Part B, clips (yours). Voice Leda for every word, as in BUILD.md section 5. Pack word clips into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 114: every word, tap choice, rune and rune choice of The Leviathan Deep that has no clip yet, plus the order and Seal words dead, leap, loop, there, us and water. The list and how each one sounds: docs/drafts/w4l5-word-ipa.json in the rift-runners repo (sound spellings in IPA). Watch the made-up words: runes with ou or ow in them say the ow of cow (glou rhymes with how, groun with town); runes with oo use the moon sound (gloom, boom); veast, strim, drim, vreath and similar rhyme with real words as the IPA shows. No new sound or rule clips are needed.
2. Run npm run check:audio. It must pass.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-202: The Leviathan Deep battle orders (12 own, 36 reused, studio-code/S-202), the World 4 Seal The Deep Went Still, 114 word clips."
```

Done when (Mr. Scott checks):
1. Lint, build and check:audio pass.
2. In The Leviathan Deep, tap several words (any choice, any rune): each plays a recorded voice, never the computer voice.
3. The first order card of a battle is a boss card (sea beast, dead crew, eel, net boat or the two roads).
4. The Seal "The Deep Went Still" is offered before the final wave and pays crystals on the tap check.
5. Sync now.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied to 7722e98 plus S-201; s202.test.mts 113 (CLIPS=1), s201.test.mts 104, s177.test.ts; s202_seal.py at both sizes; golden plans 0 moved; rebuild the listening page (stage 4).

---

## S-201: The Leviathan Deep words (ea, ow, oo; the ea lock counts both sounds)

Status: tested (Test 100, Studio ae13bf5)
Prewritten code: yes (studio-code/S-201)
Goes with: W4-L5 stage 2 (Words). Run first, then S-202.

Why: W4-L5 is the World 4 boss level. This prompt adds its 69 words and 23 runes, the ea lock that counts both ea sounds, and a stand-in battle (Barnacle Wreck's map) until the World sitting.

PASTE INTO AI STUDIO:

```
Task S-201: add The Leviathan Deep (World 4, Level 5) words. Code only, no art, no audio. Do only this task.

Prewritten code: copy it exactly from studio-code/S-201 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt (6 edits)
- src/lib/lockRule.ts: lockRule.ts.edits.txt (3 edits)
- src/lib/metrics.ts: metrics.ts.edits.txt (3 edits)
- src/balance/sim.ts: sim.ts.edits.txt (2 edits)
- src/data/ellSpanish.ts: ellSpanish.ts.edits.txt (2 edits)
- src/components/TitleScreen.tsx, src/game/sprites.ts and src/data/buildGround.ts: their .edits.txt files (1 edit each).
- w4l5-words.ts is a reference copy of the word rows. Do not add it as a file.
Leave alone: speech, audio, save data, every other level, tower and creature numbers, Spanish supports and every screen layout. Do not build the Leviathan Deep's own map, towers or creatures. That comes later.

1. Apply the files above.
2. In BUILD.md section 3 add: "W4-L5 The Leviathan Deep: 69 words, 23 runes, rune share 0.30, locks ea ow oo. The ea lock counts both ea sounds (head words carry ea_short; lockKeyFor maps it to ea). Stand-in battle on Barnacle Wreck until the World prompts."
3. In BUILD.md, Mr. Scott's decisions, add: "Dec 13, W4-L5: Pirate Wraiths are visible on Easy only (faint shimmer, still shootable); on Normal and above they are invisible. The Net Boat stays anchored where it is placed. The Leviathan always comes up the east road. Do not build these until the World prompts."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-201: The Leviathan Deep words (69 words, 23 runes, locks ea ow oo, lockKeyFor), from studio-code/S-201."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The World 4 tab shows The Leviathan Deep after Barnacle Wreck, with the Boss label.
3. Opening it shows the ea, ow and oo locks and a word with three choices. It plays on Barnacle Wreck's map.
4. Every other level opens and plays as before.
5. No sync yet; sync after S-202.

CLAUDE TESTS AFTER:
Studio files equal studio-code applied to 7722e98; s201.test.mts 104; s177.test.ts; s201_boss.py at both sizes; golden plans 0 moved.

---

## S-200: Barnacle Wreck's tower ground and final health

Status: tested (Test 99, Studio 7722e98)
Prewritten code: yes (studio-code/S-200)
Goes with: W4-L4 stage 7 (Build C); Test 98 problem 1 (Mr. Scott, Dec 13: "the things sticking out the ground you can just build on"). Sync after it.

Why: Barnacle Wreck has no traced tower ground yet, so towers can stand on the mast, the crates, the ship ribs, the rocks and the tide pools. Claude traced the open sand from the painting, the same way as every other map. Health is set on the traced roads and this ground. Before and after pictures: placement-check.html, S-200 section.

PASTE INTO AI STUDIO:

```
Task S-200: Barnacle Wreck's tower ground and final health. Data only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-200 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files:
- src/data/buildGround.ts: buildGround.ts.edits.txt (2 edits: one header line, and the 'w4-l4' rows added after the 'w4-l3' rows). The rows are long lists of numbers; copy them exactly, do not reformat them.
- src/data/level1.ts: level1.ts.edits.txt (1 edit: the W4_LEVEL4.balance line).
- Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: src/game/buildGround.ts, CanvasBattleEngine.ts, sim.ts, bot.ts, every other map's rows, Barnacle Wreck's roads, outlines, waves, words and map picture, every other level, tower and creature numbers, speech, audio, save data, Spanish supports and every screen layout.

1. Apply the files above.
2. In BUILD.md section 3, after the S-191 tower ground line, add: "S-200: W4-L4 Barnacle Wreck ground traced from its painting (the mast, crates, ship ribs, plank, seaweed, rocks and tide pools are not open ground)."
3. In BUILD.md, Mr. Scott's decisions, change the S-199 line "Barnacle Wreck waves and health (S-199)" so its numbers read: "final health (S-200), Easy 0.16, Normal 0.30, Hard 0.28, Expert 0.30, start 580; set by Claude on the traced roads and ground. Do not change without Claude."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-200: Barnacle Wreck tower ground and final health (Normal 0.30, Expert 0.30), from studio-code/S-200."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Barnacle Wreck: drag an Archer Tower over the broken mast, a crate, the ship ribs, a rock and a tide pool. Each turns red and is refused.
3. Open sand works: inside the big middle fold, below the ship ribs, and on the sand left of the bell's rock.
4. Siren Reef and one older level place towers as before.
5. Sync.

CLAUDE TESTS AFTER:
- buildGround.ts and level1.ts equal d56f7c4 plus the edits; s189.test.mts with MASKS 64 of 64; engine_grid.py 0 differences on W4-L4; s198_barnacle.py 14 of 14 at both sizes; W4_LEVEL4.balance reads 0.16, 0.30, 0.28, 0.30. Then Mr. Scott's play check (stage 8: Normal and Expert, 10 words on the mic, the Golem trap).

---

## S-197: Barnacle Wreck gets its own map (two cave mouths, one folding road, the ship's bell)

Status: tested (Test 98, Studio 359f602)
Prewritten code: no (wire the banked painting and trace the roads; Claude traces the tower ground at stage 6)
Goes with: W4-L4 stage 5 (World sitting, first prompt); brief section 1. Needs the four banked W4-L4 pictures (docs/ART-LIST-W4.md, Level 4). **Sync now.**

Why: Barnacle Wreck still borrows Siren Reef's map. Its own map has two roads from the two mouths of one sea cave that meet just past the cave, then one shared road that folds up and down three times across the sand flats to the ship's old bell, in front of a wrecked sailing ship.

PASTE INTO AI STUDIO:

```
Task S-197: give Barnacle Wreck (W4_LEVEL4 in src/data/level1.ts) its own map. Do only this task. S-196 must already be built, and the painting src/assets/images/map_w4_l4_barnacle_wreck_<number>.jpg must be in the project (banked from docs/ART-LIST-W4.md in the jimmaoscott-lang/rift-runners repo).

Files to change: src/data/level1.ts (W4_LEVEL4 only: add the map fields listed below directly after the line "  name: 'Barnacle Wreck'," inside it), src/game/sprites.ts (the 'w4-l4' MAP_URLS line, and the S-186 stand-in comment and line just below the list), src/data/buildGround.ts (delete only the two stand-in lines at the end of BUILD_GROUND: the comment "// Barnacle Wreck (W4-L4) uses Siren Reef's map until its own painting is wired in; it shares Siren Reef's ground." and the line "BUILD_GROUND['w4-l4'] = BUILD_GROUND['w4-l3'];"), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in W4_LEVEL4 (words, runes, locks, towers, waves, health), every other level and every other BUILD_GROUND entry, src/balance/, the battle engine.

1. backdropImage: the banked painting's path. In MAP_URLS set 'w4-l4' to the same file and delete the stand-in line MAP_URLS['w4-l4'] = MAP_URLS['w4-l3']; and its comment.
2. Trace the two painted roads down their middle, as [u, v] fractions of the picture's width and height (1400 x 782), 15 to 30 points each, like other levels' pathUv:
   - pathUv: starts in the middle of the UPPER cave mouth (rift A), follows road A to the meeting point, then the shared road to the middle of the bell's rock.
   - extraPathsUv: [ <one list> ]: starts in the middle of the LOWER cave mouth (rift B), follows road B to the same meeting point, then the shared road to the bell.
   - From the meeting point to the bell both lists must use the exact same points (copy them).
   - The layout they should follow (from the brief): road A (0.04, 0.26), (0.15, 0.36), meeting point (0.20, 0.46). Road B (0.04, 0.70), (0.15, 0.58), the same meeting point. Shared road: (0.20, 0.46), up to (0.305, 0.22), across to (0.38, 0.22), down to (0.455, 0.66), across to (0.53, 0.66), up to (0.605, 0.22), across to (0.68, 0.22), down to the bell (0.775, 0.54). Put points on every bend so the line stays on the painted road. Trace what is painted; where the painting differs from these numbers, follow the painting.
3. riftUv: the upper cave mouth's middle. extraRiftsUv: [ [u, v] of the lower cave mouth's middle ]. campUv: the last point of both roads (the bell). wardenUv: open sand next to the bell's rock, not on a road and not on the wreck.
4. noBuildPolys (each with a label), traced from the painting and kept tight: the west cliff and sea cave around both mouths (one polygon); the wrecked ship, hull and leaning mast; the bell's post and rock; the strip of open sea along the top edge; the open sea along the right edge behind the wreck. The sand, wet sand, small tide pools and the open sand inside the folds stay buildable (Claude traces the small rocks, ribs and crates in the tower ground next). Keep the bottom-left Locks bar corner clear as usual. riverUv: [].
5. Do not add pads; Barnacle Wreck keeps Free Placement.
6. In BUILD.md, Mr. Scott's decisions, add: "Barnacle Wreck map (S-197): two roads from the two mouths of one sea cave meet once near the cave and share every point from the meeting point to the bell; the open sea on the top and right edges is no-build. Claude traces the tower ground (BUILD_GROUND['w4-l4']) in a later prompt; until then the trail gap and these outlines decide."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-197: Barnacle Wreck map and two traced roads; Siren Reef stand-ins removed."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Barnacle Wreck on Easy. From Wave 1 creatures come out of both cave mouths, the two roads meet once near the cave, and every creature walks the folding road to the bell. (The waves are still Siren Reef's until S-199; that is expected.)
3. Towers cannot be placed on the road, the cave, the wreck, the bell's rock or the open sea at the top and right; they can be placed on the sand inside the folds.
4. Sync now.

CLAUDE TESTS AFTER:
- Overlay the traced roads on the painting; two-road coverage score (tools/power-plan/step8w4l4/mapcand.mts, target 0.9 to 1.1, sketch 0.90), shared road (sketch 86%), longest straight, the two strong areas. Then trace the tower ground (tools/placement/README.md, "A new map") for the stage 6 prompt.

---

## S-198: The Poison Fog, the Barnacle Brute and the Jelly Drifter

Status: tested (Test 98, Studio d56f7c4)
Prewritten code: yes for every rule and number (studio-code/S-198); the sprite paths and the looks are AI Studio's
Goes with: W4-L4 stage 5; brief sections 3 and 4. Mr. Scott's decisions Dec 12 (bright yellow-green fog with bubbles, no sound).

Why: the World sitting's tower and creatures. The Poison Fog sits on the road like the Spike Pit: creatures walking through it take acid damage, cannot regrow health and lose their armor for 3 seconds. The Barnacle Brute has a thick shell and heals itself fast, so the Fog (or fire, or acid) is its answer. The Jelly Drifter flies and zap does nothing to it, so a Tesla never aims at it: students need a second answer for fliers. The Balance Lab fights all of it the same way.

PASTE INTO AI STUDIO:

```
Task S-198: add the Poison Fog, the Barnacle Brute and the Jelly Drifter. Do only this task. S-197 must already be built.

Prewritten code: copy it exactly from studio-code/S-198 in the jimmaoscott-lang/rift-runners repo (read its README.md first): src/game/CanvasBattleEngine.ts (13 edits), src/balance/sim.ts (8), src/data/level1.ts (7), src/game/sprites.ts (4), src/balance/testPlans.ts (2), src/data/ellSpanish.ts (1), src/data/intel.ts (1), src/balance/planned/plannedLevels.ts (1). Each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
Leave alone: Barnacle Wreck's map lines from S-197, its words, every earlier level, every other tower's and creature's numbers, src/data/buildGround.ts, speech checking, voice fits, Spanish supports, save data, audio.

1. Apply the edits.
2. The sprites edit points fog, barnaclebrute and jellydrifter at stand-in pictures (the Spike Pit, the Reef Crab and the Gale Wraith). Change only those three paths to the banked files: sprite_poison_fog_<number>.jpg, sprite_barnacle_brute_<number>.jpg, sprite_jelly_drifter_<number>.jpg.
3. Yours (looks only, no rule or number changes): the part marked "S-198 look: AI Studio may restyle" (drawFogClouds). Keep it a bright yellow-green toxic cloud with slow bubbles that covers the Fog's damage circle, drawn over the creatures so they look inside it, still when reduced motion is on, and no sound (Mr. Scott, Dec 12).
4. In BUILD.md, Mr. Scott's decisions, add: "Poison Fog (S-198): a trail tower like the Spike Pit, at most 2. Acid damage (armor and resists do not count); no regrowth while in it and for 1 s after; armor off while in it and for 3 s after (Corrosive Fog 5 s). Ground only. Damage is the Power Plan's x0.7 (23.9, 34.4, 47.7; Dense 53.7, Corrosive 75.5); both specialties open with the tower. Barnacle Brute: 360 health, armor 0.5, regrows 5% a second. Jelly Drifter: 140 health, flies, zap does nothing: a Tesla never aims or chains to it (zapCannotHurt), in the game and the Balance Lab. (Claude and Mr. Scott, Dec 12 and 13)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-198: Poison Fog, Barnacle Brute, Jelly Drifter, zap rule, Intel and Lab lists, from studio-code/S-198; banked sprites wired."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Barnacle Wreck the tower bar ends with Poison Fog 110. Its popup shows both Dense Fog and Corrosive Fog at 175 (neither says "Opens in").
3. A Poison Fog goes on the road, not beside it. A yellow-green cloud with bubbles hangs there; creatures walking through turn yellow-green and lose health. A third Fog is refused with a message.
4. A Tesla never zaps a Jelly Drifter; it zaps the creatures around it.
5. The Intel button shows Barnacle Brute and Jelly Drifter cards in English and Spanish.
6. Siren Reef has no Poison Fog.

CLAUDE TESTS AFTER:
- Files equal studio-code/S-198 applied (the three sprite paths and the look aside); s198_199.test.ts 6 of 6; tools/studio-tests/s198_barnacle.py 14 of 14 at both sizes; the banked sprites and the cloud on a screenshot.

---

## S-199: Barnacle Wreck's own waves and draft health

Status: tested (Test 98, Studio d56f7c4)
Prewritten code: yes (studio-code/S-199)
Goes with: W4-L4 stage 5 (last prompt of the World sitting); brief sections 2, 5 and 7. **Sync after this prompt.**

Why: the level still plays Siren Reef's waves. This sets its own seven waves (both rifts from Wave 1; a Barnacle Brute alone at the end of Wave 1, a Jelly Drifter alone at the end of Wave 2, a Mist Stalker alone at the end of Wave 3) and draft health. Final health comes at stage 6 on the traced roads and ground.

PASTE INTO AI STUDIO:

```
Task S-199: give Barnacle Wreck its own waves and draft health. Do only this task. S-198 must already be built.

Prewritten code: copy studio-code/S-199/level1.ts.edits.txt into src/data/level1.ts exactly (1 edit, placed after the W4_LEVEL4 entry). Read studio-code/S-199/README.md first. If the FIND is not in the file, stop and tell Mr. Scott.
Leave alone: everything else.

1. Apply the edit.
2. In BUILD.md, Mr. Scott's decisions, add: "Barnacle Wreck waves and health (S-199): draft numbers, Easy 0.16, Normal 0.25, Hard 0.28, Expert 0.285, start 580; Claude sets final health on the traced roads and ground. Do not change without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-199: Barnacle Wreck waves (7, labeled, both rifts) and draft health, from studio-code/S-199."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Barnacle Wreck starts with 580 crystals. Wave 1 comes from both cave mouths and ends with one Barnacle Brute; Wave 2 ends with one Jelly Drifter; Wave 3 ends with one Mist Stalker.
3. Sync (end of the World sitting). Then come back to Claude for the stage 6 test.

CLAUDE TESTS AFTER:
- level1.ts equals studio-code/S-199 applied; waves equal waves_draft.json; ground trace for Barnacle Wreck; Lab on the traced roads and ground (tools/difficulty/score.mts), rule 3, the Golem trap check (World 4 level 4 of 5), golden plans saved.

---

## S-196: Easy locks ask for 80%

Status: tested (Test 97, Studio 8993f1e, passed)
Prewritten code: yes (studio-code/S-196)
Goes with: Test 96 (S-195 synced at 83e5000, matches studio-code), Mr. Scott's Mistveil Gorge Easy play (Dec 13). One prompt; sync after it.

Why: Mr. Scott read Mistveil Gorge on Easy at about half right (63 words, 52% first try) and every lock closed at 5 of 7, with a green check beside "Now 50%". His call: time does not matter, "until they get it." Claude set the Easy lock to 80% of each level's own window, rounded up (8 of 10, 9 of 11); levels with short windows (5 of 6, 6 of 7, 7 of 8) keep their rule so Easy is never harder than Normal. Word focus and the missed-word comeback stay.

PASTE INTO AI STUDIO:

```
Task S-196: Easy locks ask for 80%. Do only this task.

Prewritten code: copy it exactly from studio-code/S-196 in the jimmaoscott-lang/rift-runners repo. Read its README.md first.
- Replace src/lib/lockRule.ts with studio-code/S-196/lockRule.ts (whole file).
- Apply sim.ts.edits.txt to src/balance/sim.ts (1 edit) and labTypes.ts.edits.txt to src/balance/labTypes.ts (1 edit).
Each FIND appears once in its file. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change: src/lib/lockRule.ts, src/balance/sim.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else (App.tsx, RuneForgePanel.tsx, metrics.ts, level1.ts, word lists, speech checking, voice fits, tap checks, Spanish supports, save data, audio).

Then:
1. In BUILD.md, Mr. Scott's decisions, find the line that starts "Lock rule and word focus (Mr. Scott and Claude, Dec 13, S-195)" and replace "On Easy a lock needs 5 right in the last 7 first tries" with "On Easy a lock needs 80% of the level's own window, rounded up (8 of 10, 9 of 11; short windows such as 5 of 6 keep their rule) (S-196)". Then replace "An Easy level should take the weakest readers under 15 minutes; a student with a lock still open keeps playing" with "Level length is not a target (Mr. Scott, Dec 13: "until they get it"); a student with a lock still open keeps playing".
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-196: Easy locks ask for 80% of the level's window, Lab robot v3.1 (studio-code/S-196)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Mistveil Gorge on Easy: each lock counter reads 0/8. On Normal: 0/9.
3. The Furnace Core on Easy: 0/6 (unchanged).
4. A missed word still comes back as the fourth word after it.
5. Balance Lab top line: "Robot v3.1 (S-196, Dec 13 2026)".

CLAUDE TESTS AFTER:
- The 3 files equal 83e5000 plus S-196.patch byte for byte, nothing else in src changed; lint, build; s195.test.mts 129 of 129; tools/studio-tests/s196_play.py 16 of 16 at both sizes.

---

## S-195: Easy locks fit a 15-minute level; the Forge practices what is missing

Status: tested (Test 96, Studio 83e5000: code matches; Easy bar raised by S-196)
Prewritten code: yes (studio-code/S-195)
Goes with: Test 95 (S-193 and S-194 passed), docs/DESIGN.md 5.1 (lock rule and level length, Mr. Scott's Dec 13 decisions). One prompt; sync after it.

Why: every level asks 83 to 91% right in the last 6 to 11 reads of each sound, on every difficulty, and the Forge only starts aiming words at the open locks after one lock closes. A reader at 6 in 10 right can need 300 or more words to finish an Easy level. Mr. Scott decided: locks keep asking for accuracy; on Easy the Forge gives more words from the open locks from the first word; an Easy level should take the weakest readers under 15 minutes; with a lock still open at 15 minutes, the student keeps playing. Claude set the numbers: Easy locks need 5 right in the last 7 (about 70%, the instructional range); Easy and Normal take 85% and 75% of words from the open locks from the first word, leaning to the lock with the most recent misses; a missed word comes back 3 words later. Hard and Expert do not change.

PASTE INTO AI STUDIO:

```
Task S-195: Easy lock rule and Forge word focus. Do only this task.

Prewritten code: copy it exactly from studio-code/S-195 in the jimmaoscott-lang/rift-runners repo. Read its README.md first.
- Copy studio-code/S-195/lockRule.ts whole into a new file src/lib/lockRule.ts.
- Apply App.tsx.edits.txt to src/App.tsx (10 edits), RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx (10 edits), sim.ts.edits.txt to src/balance/sim.ts (8 edits) and labTypes.ts.edits.txt to src/balance/labTypes.ts (1 edit).
Apply the edits in order; each FIND appears once in its file. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change: the 4 files above, the new src/lib/lockRule.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else. In particular: src/lib/metrics.ts (the progress record and the teacher view keep the 90% mastery numbers), src/data/level1.ts (every level's own mastery rule, health and waves), word lists, speech checking, voice fits, tap checks, Spanish supports, the crystal limit, the kill cap, save data keys, src/balance/bot.ts, src/data/buildGround.ts, audio.

What it does (for your notes; the code already does all of it):
- Easy: a lock fills at 5 right in the last 7 first tries. The lock counters on the battle screen show x/5.
- Easy: 85% of Forge words come from the open locks from the first word, leaning to the lock with the most recent misses. Normal: 75%, same way. Hard and Expert pick words exactly as before.
- Easy and Normal: a word read wrong, or read after help, comes back after 3 other words (at most twice in one battle).
- No timer and no cutoff. A student with a lock still open keeps playing until they win or the Anchor falls.
- The Balance Lab uses the same rules, so the robot version line reads v3.0.

Then:
1. In BUILD.md, Mr. Scott's decisions, add: "Lock rule and word focus (Mr. Scott and Claude, Dec 13, S-195): locks always ask for accuracy. On Easy a lock needs 5 right in the last 7 first tries; Normal, Hard and Expert use the level's own rule. On Easy and Normal the Forge takes most words from the open locks from the first word and brings a missed word back 3 words later. An Easy level should take the weakest readers under 15 minutes; a student with a lock still open keeps playing (no cutoff, no timer). Rules live in src/lib/lockRule.ts, shared by the game and the Lab. Do not change them without Claude."
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-195: Easy lock rule 5 of 7, Forge focus and missed-word comeback on Easy and Normal, Lab robot v3.0 (studio-code/S-195)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Start any level on Easy: each lock counter on the battle screen reads 0/5.
3. On Easy, read one word wrong on purpose (tap a wrong sound first). It comes back as the fourth word after it. Most of the next words use that word's sound.
4. Start the same level on Normal: the counters read the same as before S-195 (for The Furnace Core, 0/6).
5. Open the Balance Lab (Builder Mode): the line at the top reads "Robot v3.0 (S-195, Dec 13 2026)".
6. Mic, tap mode, Spanish help and the teacher view all work as before.

CLAUDE TESTS AFTER:
- The 5 files equal 95f5103 plus studio-code/S-195 byte for byte (S-195.patch), nothing else in src changed; lint, build; s195.test.mts 129 of 129; s189.test.mts; tools/studio-tests/s195_play.py at both sizes; Furnace Core Expert 0.22 gives the same Lab numbers seed by seed as v2.9 (8%, 95 / 57).

---

## S-193: Two health numbers from Mr. Scott's play, and bonus waves on every level

Status: tested (Test 95, Studio 95f5103, passed)
Prewritten code: yes (studio-code/S-193)
Goes with: docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md, Section 6 (Mr. Scott's Dec 12 plays and decision). Runs first in the batch. No sync needed until after S-194.

Why: Mr. Scott played The Furnace Core on Normal at 0.323 about 8 times with no win, then won on the first try with the Creature health dial at 84% (0.27). He lost The Mirror Shoals on Easy once and won once at 0.25 while reading well above the Easy target reader. He also decided that every level offers bonus waves; Thornking's Heart and The Furnace Core were the only two with none. S-192 is cancelled: every other health number stays as it is.

PASTE INTO AI STUDIO:

```
Task S-193: set two health numbers and turn bonus waves on for the two boss levels. Do only this task.

Prewritten code: copy it exactly from studio-code/S-193 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. level1.ts.edits.txt lists 4 FIND and REPLACE blocks for src/data/level1.ts; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change: src/data/level1.ts (4 edits), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else (other health numbers, waves, creatures, towers, word lists, src/data/buildGround.ts, src/balance/, audio, save data, the bonus wave code in src/game/CanvasBattleEngine.ts).

1. Apply the 4 edits. They set:
   - Thornking's Heart (w1-l5): bonusSurgeWaves 3 (was 0).
   - The Furnace Core (w2-l5): bonusSurgeWaves 3 (was 0), Normal health 0.27 (was 0.323).
   - The Mirror Shoals (w4-l2): Easy health 0.22 (was 0.25).
2. In BUILD.md, Mr. Scott's decisions, add these three lines:
   - "Bonus waves on every level (Mr. Scott, Dec 12): every level offers 3 bonus waves after the win, the World 1 and World 2 boss levels included (S-193)."
   - "Health from play (Mr. Scott and Claude, Dec 13, S-193): The Furnace Core Normal 0.27 and The Mirror Shoals Easy 0.22, set from Mr. Scott's plays. A health number Mr. Scott has played and approved is locked; only Claude changes it, and only after a new play."
   - "S-192 is cancelled (Claude, Dec 13). Do not run it. Every other health number stays as it is."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-193: Furnace Core Normal 0.27, Mirror Shoals Easy 0.22, bonus waves on for w1-l5 and w2-l5 (studio-code/S-193)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Win Thornking's Heart or The Furnace Core on any difficulty: the bonus waves choice appears after the final wave. (Bonus waves reuse the last waves, so the boss comes back, stronger. The win is already saved.)
3. Every other level still opens and plays as before.

CLAUDE TESTS AFTER:
- src/data/level1.ts equals db7252d plus the 4 edits, byte for byte; nothing else in src changed; every level has bonusSurgeWaves 3; lint, build.

---

## S-194: Repair the Lab robot's tower spots on tight maps

Status: tested (Test 95, Studio 95f5103, passed)
Prewritten code: yes (studio-code/S-194)
Goes with: docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md, finding B and Step 1. Runs after S-193. Sync after it (one sync for the batch).

Why: on maps with little open ground the Lab robot scans for tower spots, and it kept spots that reach no road: 15 of 35 on Ironrift Crossing and 14 of 34 on The Furnace Core. That made those maps look harder to the robot than they are for a person, and it is why S-192 wanted to cut Ironrift's health. The repair scans finer, takes the spots with the best road reach first and drops any spot that reaches no road. Only the robot changes; no student sees a difference.

PASTE INTO AI STUDIO:

```
Task S-194: repair how the Balance Lab robot picks tower spots on tight maps. Do only this task.

Prewritten code: copy it exactly from studio-code/S-194 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. edits.txt lists 2 FIND and REPLACE blocks: EDIT 1 is in src/balance/bot.ts (inside samplePlacementSpots, the grid scan block that starts "// S-189: maps with little open ground get a 20 px grid scan"), EDIT 2 is in src/balance/labTypes.ts (the LAB_ROBOT_VERSION line). Apply them in order; each FIND appears once in its file. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change: src/balance/bot.ts (1 edit), src/balance/labTypes.ts (1 edit), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else. In particular src/game/ (the game's own placement rule), src/data/buildGround.ts, src/data/level1.ts, the Lab screen (src/components/BalanceLabScreen.tsx), words, audio and save data.

Must keep working: tower placement in the game exactly as now (the robot change does not touch it), the Balance Lab screen and its runs, Teacher Mode, speech checking, Spanish supports, save data.

1. Apply the 2 edits.
2. In BUILD.md, Mr. Scott's decisions, add: "Lab robot v2.9 (Claude, Dec 13, S-194): on tight maps the robot scans for tower spots on a 6 px grid, takes the spots with the best road reach first, and never uses a spot with no road within reach. Do not change the robot's spot rules without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-194: Lab robot v2.9, tower spot repair on tight maps (studio-code/S-194)."
4. Sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync (this is the batch sync; it includes S-193).
3. Open the Balance Lab (Builder Mode): the line at the top reads "Robot v2.9 (S-194, Dec 13 2026)". Nothing else on the Lab screen looks different.
4. Play any level once: placing towers works exactly as before.

CLAUDE TESTS AFTER:
- bot.ts and labTypes.ts equal db7252d plus the 2 edits, byte for byte; nothing else in src changed; lint, build; s189.test.mts passes; tools/difficulty/dead_spots.mts shows 0 dead spots on all 20 maps; the four calibration cells in studio-code/S-194/README.md give the same numbers on the synced build.

---

## S-188B: Re-record two wrong sounds (twow, wole)

Status: tested (Test 94, Studio db7252d; Mr. Scott listened, both words pass)
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's listening check of Barnacle Wreck, Dec 12 (stage 4, Studio da28daf). Audio only; runs any time. Sync after it.

Why: Mr. Scott marked two clips wrong. Both are made-up tap choices in Barnacle Wreck, set beside a real word so students compare vowel sounds: twow sits next to twew, and wole sits next to wool. Each needs the long o of "go" and "hole". If it sounds like the other choice, the tap question has two right-sounding answers. The sound spellings in docs/drafts/w4l4-word-ipa.json are right; only the recordings are wrong.

PASTE INTO AI STUDIO:

```
Task S-188B: re-record 2 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, all other word and sound clips, the "es" Spanish audio, UI sounds and rule clips, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott listened to the current clips and marked them wrong. Both are made-up words. In both, the vowel is the long o of "go", "hole" and "grow" (/oʊ/).
1. "twow" /twoʊ/. Rhymes with "grow", "throw" and "snow". tw, then long o. Must not sound like "twoo" (rhymes with "too"), "twow" rhyming with "cow", "toe" (the w must be heard), or "twaw".
2. "wole" /woʊl/. Rhymes with "hole", "pole" and "bowl". w, long o, l. Must not sound like "wool", "wall", "whale", "well" or "will".

If the voice keeps the wrong vowel with the plain spelling, give it a hint spelling for the take ("twoh", "twoe"; "wohl", "woal") and keep the clip's key name as it is (twow, wole).

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Append the new takes to the end of the sprite; do not move any other clip.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-188B: re-recorded twow and wole (long o as in go)" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync.
3. On the listening page (Ctrl + Shift + R), Changed only shows the two clips; twow rhymes with grow and wole rhymes with hole.

CLAUDE TESTS AFTER:
- Only those two manifest entries move; every other clip's start and length is unchanged; listening page rebuilt shows the two under Changed only.

---

## S-192: Health on the final tower ground (16 lines, 39 of the 76 tuned cells)

Status: CANCELLED (Dec 13). Do not run. Fable's review (docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md) found most of its moves came from a robot flaw or noise; Mr. Scott's plays set the two cells that needed a change (S-193). Was on hold from Dec 12: Mr. Scott and his son played Furnace Core and Mistveil Gorge on Expert at today's health and both felt right, while the Lab robot called Furnace Core impossible on the new ground. The robot may read some levels too hard, so S-192 would make the game easier than wanted. A Fable session (docs/FABLE-DIFFICULTY.md) analyzes the runs first.
Prewritten code: yes (studio-code/S-192)
Goes with: Test 94 problem 2; docs/PLACEMENT-FIX-PLAN.md. Sync after it. Play check afterward (see Done when).

Why: the new tower ground (S-189 to S-191) made some levels harder for the balance robot and a few easier. Claude ran the robot on every level and difficulty (76 cells) on today's ground and moved health until each cell is as hard as it was before the ground fix. 37 cells stay as they are. Only health numbers change; waves, towers and words are untouched. Biggest moves: The Furnace Core (down 20 to 28%), The Mirror Shoals Easy and Normal (about half), Mistveil Gorge (up 6 to 13%).

PASTE INTO AI STUDIO:

```
Task S-192: set the final health numbers on the new tower ground. Do only this task.

Prewritten code: copy it exactly from studio-code/S-192 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. level1.ts.edits.txt lists 16 FIND and REPLACE blocks for src/data/level1.ts; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change: src/data/level1.ts (16 edits, health lines only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else (waves, creatures, towers, word lists, src/data/buildGround.ts, audio, save data).

1. Apply the 16 edits.
2. In BUILD.md, Mr. Scott's decisions, replace the numbers in these four lines:
   - Stormspire Keep health line: "final at Easy 0.156, Normal 0.269, Hard 0.263, Expert 0.22, retuned for the new tower ground (S-192)".
   - Saltglass Shore health line (S-165): "Easy 0.11, Normal 0.245, Hard 0.285, Expert 0.282 (S-192)".
   - The Mirror Shoals line (S-170, S-171): "final health Easy 0.114, Normal 0.218, Hard 0.256, Expert 0.241, start 580, retuned for the new tower ground (S-192)".
   - Siren Reef line (S-184): "final health Easy 0.174, Normal 0.262, Hard 0.262, Expert 0.265, start 580 (S-192)".
3. In BUILD.md, Mr. Scott's decisions, add: "Health on the final tower ground (Claude, Dec 12, S-192): 39 of the 76 tuned level and difficulty cells were retuned so each plays as hard as before the ground fix, measured by the Balance Lab robot. The numbers are in studio-code/S-192/README.md in the rift-runners repo. Do not change level balance numbers without Claude."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-192: health retuned on the final tower ground (16 lines in src/data/level1.ts), from studio-code/S-192."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync.
2. Play check, when you have time (no rush): The Furnace Core on Normal (now easier on the creatures) and The Mirror Shoals on Easy. Tell Claude if either feels too soft or too hard.
3. Every other level still opens and plays as before.

CLAUDE TESTS AFTER:
- src/data/level1.ts equals db7252d plus the 16 edits, byte for byte; all 76 health numbers equal studio-code/S-192/final_health.json; nothing else in src changed; lint, build; s189.test.mts still passes.

---

## S-191: Retrace the tower ground on four maps (W2-L3, W1-L4, W3-L1, W3-L4)

Status: tested (Test 94, Studio f293026)
Prewritten code: yes (studio-code/S-191)
Goes with: Test 93 problem 1 (Mr. Scott's Dec 12 placement check); docs/PLACEMENT-FIX-PLAN.md. Sync after it. S-192 (health) comes after Claude's Lab run on this ground.

Why: Mr. Scott found good ground the game refuses: beside the rift and by the Anchor on Ironrift Crossing, by the ruin wall on Sunless Ruins, along the top and right edges of Dawnbreak Terrace, and on the ledge above the road on Mistveil Gorge. Claude retraced those four maps. Before and after pictures are on placement-check.html (S-191 section).

PASTE INTO AI STUDIO:

```
Task S-191: retraced tower ground for four maps (W2-L3, W1-L4, W3-L1, W3-L4). Code and data only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-191 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files:
- Replace src/data/buildGround.ts whole with studio-code/S-191/files/src/data/buildGround.ts. Copy it exactly; do not edit or reformat it.
- Change src/data/level1.ts with level1.ts.edits.txt (2 edits, both in Dawnbreak Terrace's noBuildPolys: the 'Fortress wall' and the right 'Cliff drop' outlines get new points).
- Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: src/game/buildGround.ts, CanvasBattleEngine.ts, sim.ts, bot.ts, every other level and outline, every map picture, the roads (pathUv), health, waves, tower and creature numbers, speech, audio, save data, Spanish supports and every screen layout.

1. Apply the files above.
2. In BUILD.md section 3, after the S-190 tower ground line, add: "S-191: ground retraced on W2-L3, W1-L4, W3-L1 and W3-L4 from Mr. Scott's placement check; W3-L1's Fortress wall and right Cliff drop outlines pulled back to the painted edges."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-191: retraced tower ground for W2-L3, W1-L4, W3-L1 and W3-L4 (and two W3-L1 outlines), from studio-code/S-191."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Ironrift Crossing (W2-L3): an Archer Tower fits on the stone ledge just below the rift portal, left of where the bridge starts.
3. Sunless Ruins (W1-L4): a tower fits on the flagstones just right of the low ruin wall, and on the dirt patch inside the right road loop (beside the stone arch). A tower on top of the low wall is refused.
4. Dawnbreak Terrace (W3-L1): a tower fits on the grass strip along the top, above the road, and on the grass along the right cliff edge. Past the cliff edge it is refused.
5. Mistveil Gorge (W3-L4): a tower fits on the ledge above the top road, across from the rift. On the cliff face it is refused.
6. Any other level opens and plays as before.
7. Sync.

CLAUDE TESTS AFTER:
- buildGround.ts equals studio-code/S-191 byte for byte; level1.ts equals 68420c7 plus the 2 edits; s189.test.mts with MASKS 84 of 84; engine_grid.py 0 differences on W1-L4, W2-L3, W3-L1, W3-L4; s191_smoke.py at both sizes. Then the Lab after side on all 76 cells (tools/placement/retune/) and S-192 health.

---

## S-189: One ground rule for towers (Basic Training, World 1, World 2)

Status: tested (Test 93, Studio 68420c7)
Prewritten code: yes (studio-code/S-189)
Goes with: tower placement fix (docs/PLACEMENT-FIX-PLAN.md); Test 92 problem 1. Run S-190 right after, then sync once.

Why: towers can stand on the road, on rocks, water and lava, and off the painted map. The Lab robot plans on ground students should not have. Claude traced the open ground of every built map and wrote one rule that the game and the Lab both use.

PASTE INTO AI STUDIO:

```
Task S-189: one ground rule for where a tower may stand (Basic Training, World 1 and World 2 maps). Code only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-189 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files:
- New: src/game/buildGround.ts and src/data/buildGround.ts. Copy both whole from studio-code/S-189/files/. The data file is long rows of numbers; copy it exactly, do not edit or reformat it.
- Change: src/game/CanvasBattleEngine.ts (3 edits), src/balance/sim.ts (3 edits), src/balance/bot.ts (5 edits).
- Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every level file and map, tower and creature numbers, health, waves, the old no-build zones and outlines on every level, trail-blocker placement (Spike Pits and other road traps), speech, audio, save data, Spanish supports and every screen layout.

1. Apply the files above.
2. In BUILD.md section 3 (battle rules) add: "Tower ground (S-189): a tower's base is nine points around its shadow ellipse (src/game/buildGround.ts). Every point must be at least 26 px from the nearest road's centre line, and on open ground in the level's ground map (src/data/buildGround.ts, 10 px cells traced by Claude from the painting). A tower centred on a painted build pad (W2-L5) skips both checks. The game, the Lab battle and the Lab robot all use these two functions. Ground maps are Claude's; do not edit them by hand. A new map gets its ground map from Claude with its World prompts."
3. In BUILD.md, Mr. Scott's decisions, add: "Tower placement (Mr. Scott, Dec 12; built S-189 and S-190): towers never stand on the trail, rocks, cliffs, water, lava, deep sea or ground off the painted map. One ground rule for the game and the Lab."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-189: one ground rule for towers (26 px trail gap for the whole base, traced open ground for Basic Training, World 1 and World 2, W2-L5 rune pads), shared by the game and the Lab, from studio-code/S-189."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Basic Training: drag an Archer Tower along the road edge. It turns red with "Too close to trail" until the whole tower base is off the dirt.
3. World 1 Level 1 (Thornwood Edge): try a tower on the river, on a boulder and in the thick trees: each is refused. Open grass works.
4. World 2 Level 5 (The Furnace Core): a tower on any of the round rune pads is allowed (except the two in the bottom middle, refused as before); a tower on lava is refused.
5. A World 3 level still plays as before (its ground map comes in S-190).

CLAUDE TESTS AFTER:
- The five files equal studio-code/S-189 applied to da28daf, byte for byte; s189.test.mts 44 of 44 with MASKS; tools/placement/engine_grid.py: 0 differences on W1-L1, W1-L3, W2-L3, W2-L5.

---

## S-190: Ground maps for World 3 and World 4, and the old colour test removed

Status: tested (Test 93, Studio 68420c7)
Prewritten code: yes (studio-code/S-190)
Goes with: tower placement fix; Test 92 problem 1. Run right after S-189. **Sync now** after S-190 (saves S-189 too).

Why: the rest of the built maps get their traced ground (clouds and cliff drops in World 3, deep sea and reef rocks in World 4), and the old test that guessed water, lava and sky by the painting's colours goes away, so the game and the Lab can never disagree again.

PASTE INTO AI STUDIO:

```
Task S-190: ground maps for the World 3 and World 4 levels, and remove the old painting colour test. Code only. Do only this task. S-189 must already be built.

Prewritten code: copy it exactly from studio-code/S-190 in the jimmaoscott-lang/rift-runners repo. Read its README.md first.

Files:
- Replace src/data/buildGround.ts whole with studio-code/S-190/files/src/data/buildGround.ts. Copy it exactly; do not edit or reformat it.
- Change src/game/CanvasBattleEngine.ts with CanvasBattleEngine.ts.edits.txt (6 edits). They remove initTerrainMask, sampleTerrainHazard and the terrainMaskW, terrainMaskH and terrainPixels fields, and the colour test call.
- Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: src/game/buildGround.ts, sim.ts and bot.ts (done in S-189), every level file and map, numbers, health, waves, the old no-build zones and outlines, speech, audio, save data, Spanish supports and screen layouts.

1. Apply the files above.
2. In BUILD.md, Mr. Scott's decisions, find the W4-L4 line that says "the three earlier World 4 maps stay as they are" and change that part to: "open deep sea is no-build on every World 4 map since S-190 (Mr. Scott, Dec 12, tower placement fix); shallows, sand bars, tide pools and islands stay buildable."
3. In BUILD.md section 3, after the S-189 tower ground line, add: "S-190: every free-placement level has a ground map; the old colour test is gone. Barnacle Wreck (W4-L4) shares Siren Reef's ground until its own map."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-190: ground maps for W3-L1 to W3-L6 and W4-L1 to W4-L3 (W4-L4 shares Siren Reef's), old colour test removed, from studio-code/S-190."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 3 Level 3 (Skyreach Bridge): a tower on the clouds or past the cliff edge is refused; stone ground works.
3. World 4 Level 1 (Saltglass Shore): a tower on open sea is refused; the sand and the tide pools work.
4. World 4 Level 2 (The Mirror Shoals): a tower on the island in the Mirror Pool still works.
5. Sync now.

CLAUDE TESTS AFTER:
- CanvasBattleEngine.ts and buildGround.ts equal studio-code/S-190 applied, byte for byte; no terrainPixels left; s189.test.mts 83 of 83; engine_grid.py on W3 and W4; then a full Lab balance run on the new ground for all 20 levels (S-191 retune, Sonnet).

---

## S-186: Teach oo (two sounds), ew and ue, and ea as in head, and add World 4 Level 4, Barnacle Wreck (words, runes, tap choices)

Status: tested (Test 92, Studio da28daf)
Prewritten code: yes (studio-code/S-186)
Goes with: W4-L4 stage 3 (Words sitting, first prompt); docs/BRIEF-W4-L4.md section 9; docs/WORD-PLAN.md "W4-L4"

Why: Barnacle Wreck teaches oo with both of its sounds (moon, book), ew and ue (new, true), and the second sound of ea (head) with no lock. Claude wrote and tested all of it. The level borrows Siren Reef's map, waves and health until the World sitting, so the words can be heard first.

PASTE INTO AI STUDIO:

```
Task S-186: teach the game the vowel teams oo (two sounds), ew and ue, and ea as in head, and add World 4 Level 4, Barnacle Wreck. Code only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-186 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change (all from the edit files): src/data/level1.ts (7 edits), src/lib/speech.ts (6), src/data/ellSpanish.ts (3), src/lib/audio.ts (3), src/components/SoundRuleModal.tsx (2), src/game/sprites.ts (2), src/components/BattleHUD.tsx (1), src/components/QuickVoiceCheckModal.tsx (1). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other level and word list, the battle engine, src/balance/, audio files, save data, every existing rule card, speech rule and Spanish tip (the long ea card and the long ea speech rule stay as they are). It does not matter whether S-185 (the Siren Reef repaint) has run; these edits fit either way.

1. Apply the edit files above.
2. Nothing to record: the four rule clips, the book-sound clip and the word clips come in S-188. Until then the game uses the computer voice for them. That is expected.
3. In BUILD.md section 4 C add: "Vowel teams oo, ew, ue and ea as in head (S-186): each word's vowelSound names the sound its team tile plays: u_e_oo the moon sound, oo_book the book sound (new clip snd:oo_book), u_e the yoo sound (few, cue, hue), e short e (head). Speech: oo accepts either oo sound and never long or short o; ew and ue accept oo or yoo; ea_short wants short e, never long e. The oo and ea_short cards teach: try one sound, and if it is not a word you know, try the other."
4. In BUILD.md, Mr. Scott's decisions, add:
   "World 4 Level 4 Barnacle Wreck teaches oo (moon and book), ew and ue, plus ea as in head (taught, no lock). 60 words, 24 runes, rune share 0.32. Both oo sounds pass in speech checking. (Claude, Dec 12, S-186)"
   "W4-L4 (Mr. Scott, Dec 12): Mist Stalkers come back in Barnacle Wreck; the Poison Fog is a bright yellow-green cloud with slow bubbles, creatures inside tinted yellow-green, no sound; Mr. Scott tests the Golem trap himself at his play check. From W4-L4 on, open deep water on a map is no-build (shallows, sand bars and islands stay buildable); the three earlier World 4 maps stay as they are."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-186: vowel teams oo (two sounds), ew, ue and ea as in head (rule cards, speech, tile sounds, voice checks, Spanish tips) and World 4 Level 4 Barnacle Wreck (60 words, 24 runes) with a borrowed map, from studio-code/S-186."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The World 4 tab shows Barnacle Wreck after Siren Reef. It opens (Teacher Mode unlock if needed) and the lock bar shows oo, ew and ue.
3. Tap a word: it shows tiles like b | oo | k or n | ew. (Its voice is the computer voice until S-188; that is expected.)
4. Siren Reef, The Mirror Shoals, Saltglass Shore and World 1 to 3 levels open and play as before.

CLAUDE TESTS AFTER:
- Every file equals studio-code/S-186 applied to 19b5501, byte for byte (or to 19b5501 plus S-185, if it ran first).
- Word dump of w4-l4 equals tools/studio-tests/w4l4_list.py word for word; earlier word data unchanged; s186.test.ts 7 of 7; mic fixtures unchanged.

---

## S-187: Make the laser, the Flamethrower and the Flak shots easy to see (look only)

Status: tested (Test 92, Studio da28daf)
Prewritten code: no (look only; AI Studio owns how effects look)
Goes with: Mr. Scott, Dec 12: "the laser beam is very thin, the Flamethrower looks a little like a laser, the Flak Cannon's shots cannot be seen." Runs in the W4-L4 Words batch; syncs with S-188.

Why: three weapons are drawn too faintly for a Chromebook screen. Today the laser beam is 1.6 pixels wide when it starts (pale pink), the Flamethrower is drawn as one straight tapered stream from the nozzle to the target (so it reads as a beam), and the Flak shell is a 5.5 pixel pale gray dot that flies for under half a second and bursts in a thin pale ring. Students cannot tell what their towers are doing. Only the drawing changes; what each tower hits, how hard and how often stays exactly the same.

PASTE INTO AI STUDIO:

```
Task S-187: make three weapon effects easy to see. Look only. Do only this task.

File to change: src/game/CanvasBattleEngine.ts, drawing code only: drawProjectiles (the 'flame' and 'flak' parts), drawLightningArcs (add a laser style), the LightningArcFX style type, the Laser Turret's beam push (the S-169 block that pushes a lightning arc with coreColor '#fff7ed'), and the effect pushes where a flak shell or a flame shot lands (rings and spawnBurst calls). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: targeting, damage, cooldowns, shot timing (p.duration), splash sizes, which creatures each tower can hit, every damageCreature call, sounds, the Balance Lab (src/balance/), every other tower's look (the Tesla's lightning keeps its look), speech checking, voice fits, Spanish supports and save data.
Performance rule (school Chromebooks): do not use ctx.shadowBlur or ctx.filter for these effects. Draw a glow as a wider, see-through stroke under the main stroke. At most 8 extra shapes per shot.
Calm motion: when isCalmMotion() is true, skip the flicker and the particle bursts, but still draw the beam, the fire cone, the shell, its trail and the smoke puff, so they stay visible.

1. Laser Turret beam. Give its lightning arc style: 'laser' and draw that style as one straight beam (no zigzag):
   - width: 4 + 0.8 x stacks (4 pixels when it starts, 9.6 at full heat). Colors stay as now: pale pink, then rose, then orange as it heats.
   - under it, a glow: the same color, 2.5 times the width, 35% opacity.
   - on top, a white core: 35% of the width, never thinner than 1.5 pixels.
   - a bright dot at the lens (radius 0.9 x width) and a small flash at the target (radius 1.4 x width).
   It must read as a laser beam from the first hit, not a thin line.
2. Flamethrower. Draw a cone of fire, not a stream:
   - the cone starts 5 pixels wide at the nozzle and is 20 pixels wide at the tip, growing to 30 as the shot travels.
   - its edges flicker: move each side in and out by up to 3 pixels, changing every frame.
   - 6 fire puffs along the cone (from 30% of its length to the tip), radius 5 to 10 pixels, yellow center to orange edge, 70% opacity, rising slowly as they fade.
   - where the shot lands: an orange glow on the ground, radius 0.8 x the splash radius, 25% fill, gone after 0.35 seconds, and 6 orange embers.
   - the Blue Flame specialty keeps blue colors in the same shapes.
   It must look like fire spraying out, clearly different from the laser.
3. Flak Cannon. Make each shell and burst visible against sand and water:
   - shell: radius 8 pixels, dark steel body (#334155) with a 2 pixel near-black outline (#0f172a).
   - trail: a bright line from 22 pixels behind the shell to the shell, 3 pixels wide, yellow-orange (#fbbf24; Storm Flak #fde68a), fading out toward the back.
   - burst: a dark smoke puff, a filled circle the size of the splash radius (26 pixels for Seeker Flak), color #475569 at 45% opacity, fading out over 0.55 seconds; an orange-yellow flash (radius 14 pixels) for the first 0.12 seconds; the ring 5 pixels wide in #f59e0b; 8 dark gray specks (#64748b).
   - muzzle flash at the barrel: 6 orange particles (#f59e0b) instead of the pale ones.
4. Add to the "Mr. Scott's decisions" section of BUILD.md: "Weapon effects (Mr. Scott, Dec 12): the laser beam, the Flamethrower fire and Flak shots must be easy to see on a Chromebook. Laser at least 4 pixels wide from the first hit; the Flamethrower is a flickering cone of fire, never a beam; each Flak shell is dark with a bright trail and bursts in a dark smoke puff. Look only: no change to damage or timing (S-187)."
5. Run npm run lint and npm run build. Add one line to docs/SESSION-LOG.md: "S-187: laser beam, Flamethrower fire and Flak shots drawn bigger and brighter (look only)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Siren Reef on Normal (Teacher Mode if a tower is locked), build a Laser Turret, a Flamethrower and a Flak Cannon near the road and watch a wave on a Chromebook or at the Chromebook size:
   - the laser is a clear glowing beam from its first hit, and it gets thicker and more orange as it holds on one creature;
   - the Flamethrower sprays a flickering cone of fire that looks nothing like the laser;
   - each Flak shot is a dark shell with a yellow trail that bursts in a dark smoke puff near a flier.
3. The game still runs smoothly with several of these towers firing at once.

CLAUDE TESTS AFTER:
- Diff: only drawing code in CanvasBattleEngine.ts, BUILD.md and the session log; every damageCreature call, cooldown, p.duration and splash value unchanged; golden plans 0 moved on the newest sets.
- Screenshots at 1366 x 768 and 1093 x 614 with the three towers firing: beam at least 4 pixels at its first hit, the fire cone wider than the beam, the Flak shell and smoke puff visible on sand and on water; frame time with six of these towers firing.

---

## S-188: Barnacle Wreck battle orders, and its clips (words, orders, rule cards, the book sound)

Status: tested (Test 92, Studio da28daf)
Prewritten code: yes for the orders (studio-code/S-188); the clips are AI Studio's
Goes with: W4-L4 stage 3 (Words sitting, last prompt); docs/W4-L4-ORDERS.md. Sync now (this syncs S-186 and S-187 too).

Why: Barnacle Wreck gets its own 48 battle orders, and every new word, choice, rune, order word and rule line needs a recorded clip, plus one new sound clip: the book sound of oo. This is the big audio prompt of the level.

PASTE INTO AI STUDIO:

```
Task S-188: add Barnacle Wreck's battle orders, then record the World 4 Level 4 clips. Do only this task. S-186 must already be built.

Part A, code (prewritten): copy studio-code/S-188/battleOrders.ts.edits.txt into src/data/battleOrders.ts exactly (1 edit). Read studio-code/S-188/README.md first.

Part B, clips (yours). Voice Leda for every word, as in BUILD.md section 5. Pack word clips and the sound clip into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip. Record each clip once; do not re-record to meet a number.
1. Word clips, 203: every word, tap choice, rune and rune choice of Barnacle Wreck that has no clip yet. The list and how each one sounds: docs/drafts/w4l4-word-ipa.json in the rift-runners repo (sound spellings in IPA). Watch these:
   - oo has two sounds. The book sound (short, as in book): good, look, took, book, foot, wood, cook, stood, hood, wool, shook, and the choice vook (rhymes with book). Every other oo word and every oo rune says the moon sound (as in moon): food, room, soon, cool, roof, tooth, boot, booth, smooth, groove, hoosh, groob, glooch, smoon, cloof, croob, troof. Choices voot, vloom, vooth rhyme with boot, bloom, booth.
   - ew and ue say oo: new, crew, true, blue, knew (says "new"), news (ends in a z sound). few, cue and hue say "fyoo", "kyoo", "hyoo". Made-up: snew, twew, frue, smue, strue rhyme with new. shew says "shoo" (not "show"); vlew rhymes with blew.
   - ea in these words says short e: head, bread, spread, thread, breath, health, wealth, sweat, meant, threat, deaf ("def"), dread. Choices spreed, threed, breeth, heelth, weelth, threet, deef, dreed say long e.
   - Made-up choices with o, w or e endings: drow, twow rhyme with grow; fow, dow, nows rhyme with cow, now, cows; troe, bloe, cloe, gloe, froe, smoe, stroe say "tro", "blow", "clow" (rhymes with low), "glow", "fro", "smo", "stro". mon says "mahn". tock as in tick-tock. keek rhymes with seek. smoath rhymes with loathe.
   - Real words that sound alike are still two clips: dew and due.
2. Order word clips, 18: an, bell, by, crack, drag, drop, eye, fled, glow, has, hook, hull, kept, mast, melt, shift, treat, what.
3. Sound clip, 1, in the words manifest, the same length and loudness as the existing snd:o clip, spoken like the vowel in a word, not sung or held. Just the sound, no word.
   snd:oo_book: the vowel sound in book and foot (/ʊ/).
4. Rule clips, 4, with exactly this text:
   rule.oo.v1: "The letters o and o can say oo, like in moon, or a short oo, like in book. Try one sound. If it is not a word you know, try the other." (The first oo is the moon sound; the second is the book sound.)
   rule.ew.v1: "The letters e and w say oo, like in new. Sometimes they say yoo, like in few. ew is usually at the end of a word." (Say "ew" as the letters e, w.)
   rule.ue.v1: "The letters u and e say oo, like in true. Sometimes they say yoo, like in cue. ue comes at the end of a word." (Say "ue" as the letters u, e.)
   rule.ea_short.v1: "The letters e and a can also say short e, like in head. Try one sound. If it is not a word you know, try the other."
   Each rule clip starts and ends with a short moment of quiet (about 0.15 seconds), so nothing is cut off.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-188: Barnacle Wreck battle orders (48, studio-code/S-188); 203 word clips, 18 order clips, the book-sound clip and 4 rule clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Barnacle Wreck, tap a few words and runes (book, moon, new, few, true, head, hoosh): each plays a clip, not the computer voice. Book has the short book sound; moon the long one; few says "fyoo"; head says "hed". Tap the oo tile in book: you hear the short book sound alone. Miss a word: its rule card plays the new rule line.
3. Sync now (this adds audio, and it saves S-186 and S-187 too).
4. Then stage 4: Claude rebuilds the listening page; tick Changed only, Play changed, mark Wrong, Copy my list, paste it to Claude.

CLAUDE TESTS AFTER:
- battleOrders.ts equals studio-code/S-188 applied, byte for byte; s188.test.ts 5 of 5 (CLIPS=1: every order word has a clip); s186.test.ts with CLIPS=1 (snd:oo_book exists); s177.test.ts: every tile of every level has a clip.
- Every word, choice, rune, order word, snd:oo_book and the four rule ids have a manifest entry; no older clip moved; rule clips have quiet at both ends (tools/rule-card-check/clip_check.py); listening page and learning card page rebuilt.

---

## S-185: Siren Reef's repainted map (optional, look only)

Status: ready (optional; run only after the W4-L3-A2 repaint is banked; after S-190, tell Claude first: the new painting needs its ground map retraced)
Prewritten code: no (two path lines; look only)
Goes with: W4-L3 closed Dec 12; Mr. Scott's play check ("the art of the map was a little too cartoon style"). docs/ART-LIST-W4.md, W4-L3-A2 and the World 4 style lock. Run on its own and sync.

Why: Siren Reef's painting drifted cartoon. The repaint keeps the roads where they are, so only the picture changes.

PASTE INTO AI STUDIO:

```
Task S-185: show the repainted Siren Reef map. Do only this task. The new painting src/assets/images/map_w4_l3_siren_reef_<new number>.jpg must already be in the project (banked from docs/ART-LIST-W4.md, item W4-L3-A2, in the jimmaoscott-lang/rift-runners repo).

Files to change: src/data/level1.ts (W4_LEVEL3's backdropImage line only), src/game/sprites.ts (the 'w4-l3' MAP_URLS line only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W4_LEVEL3's roads, rifts, Anchor, no-build areas and everything else in it; every other level; src/balance/; the battle engine; speech checking, voice fits, Spanish supports and save data.

1. Point both lines at the new painting: backdropImage in W4_LEVEL3 and the 'w4-l3' line in MAP_URLS. Do not move or retrace any road point.
2. Delete two pictures nothing uses after step 1: src/assets/images/map_w4_l3_siren_reef_1797046380961.jpg (the old Siren Reef painting) and src/assets/images/map_w4_l2_mirror_shoals_1797046230593.jpg (an unused copy; The Mirror Shoals uses map_w4_l2_mirror_shoals_1796956548755.jpg, keep that one). Search src first; if anything still uses either file, do not delete it and tell me.
3. Add to the "Mr. Scott's decisions" section of BUILD.md: "World 4 map style lock (Dec 12): every new map matches Saltglass Shore's detailed hand-inked look: real texture, natural muted colors, irregular natural shapes, thin ink lines. Never cartoon, sticker-like, geometric or candy-colored. The exact text is in docs/ART-LIST-W4.md in the director repo."
4. Run npm run lint and npm run build. Add one line to docs/SESSION-LOG.md: "S-185: Siren Reef repaint wired in; old Siren Reef picture and unused Mirror Shoals copy removed."

Done when:
- Siren Reef shows the new painting, and both roads still sit on the painted channels from the rifts to the bell buoy.
- No road point in W4_LEVEL3 changed.
- The two old files are gone and nothing in src points at them.
- BUILD.md has the style lock line.
- npm run lint and npm run build pass.
- Sync now.
```

CLAUDE TESTS AFTER:
- Diff: only the two path lines, the two deleted pictures, the new picture, BUILD.md and the session log.
- Overlay the traced roads on the new painting at both screen sizes; the roads must sit on the painted channels (tools/studio-tests/overlay.py).
- The new painting against the style lock (texture, no geometric coral, muted colors), under 300 KB.

---

## S-182: Siren Reef gets its own map (the braided reef, two rifts, the bell buoy)

Status: tested (Test 91, Studio 19b5501)
Prewritten code: no (wire the banked painting and trace the roads; Claude scores the trace at stage 6)
Goes with: W4-L3 stage 5 (World sitting, first prompt); brief section 1. Needs the four banked W4-L3 pictures (docs/ART-LIST-W4.md, Level 3). Sync now.

Why: Siren Reef still borrows The Mirror Shoals' map. Its own map has two roads that braid: they cross four times in the middle, then meet and run together to the bell buoy. That gives two equal strong areas instead of one kill box at a junction.

PASTE INTO AI STUDIO:

```
Task S-182: give Siren Reef (W4_LEVEL3 in src/data/level1.ts) its own map. Do only this task. S-175 to S-181 must already be built, and the painting src/assets/images/map_w4_l3_siren_reef_<number>.jpg must be in the project (banked from docs/ART-LIST-W4.md in the jimmaoscott-lang/rift-runners repo).

Files to change: src/data/level1.ts (W4_LEVEL3 only: add the map fields listed below directly after the line "  name: 'Siren Reef'," inside it), src/game/sprites.ts (the 'w4-l3' MAP_URLS line only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in W4_LEVEL3 (words, runes, towers, locks, waves, health), every other level, src/balance/, the battle engine.

1. backdropImage: the banked painting's path, and point MAP_URLS 'w4-l3' at the same file.
2. Trace the two painted roads down their middle, as [u, v] fractions of the picture's width and height (1400 x 782), 15 to 30 points each, like other levels' pathUv:
   - pathUv: starts in the middle of the UPPER cave mouth (rift A), follows road A through its zigzag to the meeting point, then the shared road to the middle of the bell buoy's rock.
   - extraPathsUv: [ <one list> ]: starts in the middle of the LOWER cave mouth (rift B), follows road B to the same meeting point, then the shared road to the bell buoy.
   - At the four crossings the roads only pass through each other: each list keeps going straight on its own road. Do not join them there.
   - From the meeting point to the bell buoy both lists must use the exact same points (copy them).
   - The layout they should follow (from the brief): road A (0.04, 0.43), (0.16, 0.29), (0.28, 0.57), (0.40, 0.29), (0.52, 0.57), (0.64, 0.29), meeting point (0.72, 0.50), (0.78, 0.66), bell buoy (0.86, 0.80). Road B (0.04, 0.57), (0.16, 0.71), (0.28, 0.43), (0.40, 0.71), (0.52, 0.43), (0.64, 0.71), then the same meeting point and the same points to the bell buoy. They cross near (0.25, 0.50), (0.31, 0.50), (0.49, 0.50) and (0.55, 0.50). Trace what is painted; where the painting differs from these numbers, follow the painting.
3. riftUv: the upper cave mouth's middle. extraRiftsUv: [ [u, v] of the lower cave mouth's middle ]. campUv: the last point of both roads (the bell buoy's rock). wardenUv: open sand next to the buoy's rock, not on a road.
4. noBuildPolys (each with a label): the reef wall and sea cave around both rift mouths (one polygon); the bell buoy's rock. Keep them tight. The sand and the coral islands between the roads stay buildable. Keep the bottom-left Locks bar corner clear as usual. riverUv: [].
5. Do not add pads; Siren Reef keeps Free Placement.
6. In BUILD.md, Mr. Scott's decisions, add: "Siren Reef map (S-182): two roads traced on the painting; they cross four times without joining and share every point from the meeting point to the bell buoy; the coral islands are buildable (roads cross: Mr. Scott, Dec 12)."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-182: Siren Reef map and two traced roads."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Siren Reef on Easy. From Wave 1 creatures come out of both cave mouths, each group stays on its own road, walks straight through the four crossings, and both roads end at the bell buoy.
3. Towers cannot be placed on either road, the cave or the buoy's rock; they can be placed on the sand and on the coral islands between the roads.
4. Sync now.

CLAUDE TESTS AFTER:
- Overlay the traced roads on the painting; two-road coverage score (tools/power-plan/step8w4l3/mapcand.mts, target 0.9 to 1.1, sketch 0.86), shared road (sketch 21%), longest straight, and the two strong areas.

---

## S-183: The Tide Mortar, the Siren and the Tide Runner

Status: tested (Test 91, Studio 19b5501)
Prewritten code: yes for every rule and number (studio-code/S-183); the sprite paths and the looks are AI Studio's
Goes with: W4-L3 stage 5; brief sections 3 and 4. Mr. Scott's decisions Dec 12 (name Tide Mortar; Siren heal look).

Why: the World sitting's tower and creatures. The Tide Mortar lobs a heavy shell the longest range in the game and hits a whole ground group where it lands (no fliers). The Siren heals the creatures near it the way the Forge Weaver does, with a teal ring instead of gold and no sound. The Tide Runner is fast and frost slows it only half as much. The Balance Lab gets the same heal numbers, both creatures' Intel entries and the Mortar in its lists.

PASTE INTO AI STUDIO:

```
Task S-183: add the Tide Mortar, the Siren and the Tide Runner. Do only this task. S-182 must already be built.

Prewritten code: copy it exactly from studio-code/S-183 in the jimmaoscott-lang/rift-runners repo (read its README.md first): src/data/level1.ts (9 edits), src/game/CanvasBattleEngine.ts (12), src/game/sprites.ts (4), src/balance/sim.ts (4), src/balance/testPlans.ts (3), src/components/BattleHUD.tsx (1), src/data/ellSpanish.ts (1), src/data/intel.ts (1), src/balance/planned/plannedLevels.ts (1). Each FIND appears once. If one does not fit, stop and tell Mr. Scott.
Leave alone: Siren Reef's map lines from S-182, its words, every earlier level, every other tower's and creature's numbers, the Forge Weaver's heal numbers.

1. Apply the edits.
2. The sprites edit points mortar, siren and tiderunner at stand-in pictures (the Harpoon Gun, the Mirror Crab and the Reef Crab). Change only those three paths to the banked files: sprite_tide_mortar_<number>.jpg, sprite_siren_<number>.jpg, sprite_tide_runner_<number>.jpg.
3. Yours (looks only, no rule or number changes): the parts marked "S-183 look: AI Studio may restyle". Keep the shell a dark round shell on a high arc that leaves the top of the Tide Mortar sprite (move the start point if the banked sprite's tube is higher or lower), a gray splash ring where it lands, and the Siren's soft teal ring with the healed creatures flashing teal. No new sound for the heal.
4. In BUILD.md, Mr. Scott's decisions, add: "Tide Mortar (S-183): lobbed shell, ground only, physical splash; range 12.5, the longest in the game; Siege Mortar open, Cluster Mortar opens in World 5. Every healer heals like the Forge Weaver (HEALER_RULES: first pulse 2.4 s, then every 3.4 s, the 3 most hurt within 2.9, 14% and a 3 s shield), in the game and the Balance Lab. Siren: 170 health, heals; a soft teal ring and teal flash, no sound. Tide Runner: 100 health, speed 2.6, slow resist 0.5. (Claude and Mr. Scott, Dec 12)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-183: Tide Mortar, Siren, Tide Runner, healer rule, Intel and Lab lists, from studio-code/S-183; banked sprites wired."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Siren Reef the tower bar ends with Tide Mortar 135. Its popup shows Cluster Mortar "Opens in World 5" and Siege Mortar 200.
3. A Tide Mortar lobs a shell in a high arc that lands with a gray ring and hurts the creatures on the ground there. It never shoots at a Gull Swarm.
4. When a Siren walks among hurt creatures, a teal ring pulses out and they flash teal and heal. Forge Weavers in World 2 still pulse gold.
5. The Intel button shows Siren and Tide Runner cards in English and Spanish.
6. The Mirror Shoals has no Tide Mortar.

CLAUDE TESTS AFTER:
- Files equal studio-code/S-183 applied (the three sprite paths and the looks aside); s183_184.test.ts 6 of 6; tools/studio-tests/s183_siren.py 10 of 10 at both sizes; golden plans unchanged.

---

## S-184: Siren Reef's own waves and draft health

Status: tested (Test 91, Studio 19b5501)
Prewritten code: yes (studio-code/S-184)
Goes with: W4-L3 stage 5 (last prompt of the World sitting); brief sections 2, 5 and 7. Sync after this prompt.

Why: the level still plays The Mirror Shoals' waves. This sets its own seven waves (both rifts from Wave 1; a Siren alone at the end of Wave 1 and a Tide Runner alone at the end of Wave 2) and draft health. Final health comes at stage 6 on the traced roads.

PASTE INTO AI STUDIO:

```
Task S-184: give Siren Reef its own waves and draft health. Do only this task. S-183 must already be built.

Prewritten code: copy studio-code/S-184/level1.ts.edits.txt into src/data/level1.ts exactly (1 edit, placed after the W4_LEVEL3 entry). Read studio-code/S-184/README.md first.
Leave alone: everything else.

1. Apply the edit.
2. In BUILD.md, Mr. Scott's decisions, add: "Siren Reef waves and health (S-184): draft numbers, Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285, start 580; Claude sets final health on the traced roads. Do not change without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-184: Siren Reef waves (7, labeled, both rifts) and draft health, from studio-code/S-184."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Siren Reef starts with 580 crystals. Wave 1 comes from both rifts and ends with one Siren; Wave 2 ends with one Tide Runner.
3. Sync (end of the World sitting). Then come back to Claude for the stage 6 test.

CLAUDE TESTS AFTER:
- level1.ts equals studio-code/S-184 applied; waves equal waves_draft.json; Lab on the traced roads (4 seeds), rule 3, the Golem kill box check (World 4 level 3 of 5), golden plans saved.

---

## S-181: The silent k and w card says the right sound and key word

Status: tested (Test 90, Studio 54f782c)
Prewritten code: yes (studio-code/S-181)
Goes with: Mr. Scott's learning card check, Dec 12 (the kn wr card ends "as in knot"); Test 89 problem 5

Why: the silent k and w card shows "kn wr /n/ and /r/ knot" for every word. Its sound step asks for a sound called "kn wr" that has no clip, so the game uses the computer voice there, then says "as in knot", even after a student misses write or wrap. Each word should get its own row: wr words say "/r/, as in wrap", kn words say "/n/, as in knot". The long o card (snow or down) already works this way.

PASTE INTO AI STUDIO:

```
Task S-181: give the silent k and w Sound Rule card its own key word row for kn words and for wr words. Code only, one small edit. Do only this task.

Prewritten code: copy it exactly from studio-code/S-181 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. SoundRuleModal.tsx.edits.txt has one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.

File to change: src/components/SoundRuleModal.tsx (1 edit, the longClosedRow choice). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other file, the card's look and layout, the kn_wr rule line and its clip, the tiles, all audio files, speech checking, Spanish supports, save data.

1. Apply the edit.
2. In BUILD.md section 4 C add: "Silent k and w card (S-181): the key word row comes from the word. wr words: wr /r/ as in wrap (sound r). kn words: kn /n/ as in knot (sound n)."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-181: the silent k and w card shows kn /n/ knot or wr /r/ wrap, picked by the word, from studio-code/S-181."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Siren Reef, miss write or wrong on purpose: the card shows "wr /r/ wrap" and says the rule line, "r", "as in", "wrap", in the recorded voice. Miss knot or knee: "kn /n/ knot". No computer voice.
3. Sync (with S-180's follow-ups, or on its own; it is one small file).

CLAUDE TESTS AFTER:
- src/components/SoundRuleModal.tsx equals studio-code/S-181 applied to f3daa41 (plus S-180 if it touched nothing here); learning card page rebuilt shows two rows in the kn_wr box.

---

## S-180: Add four spoken vowel sounds (ready-made; no recording)

Status: tested (Test 90, Studio 54f782c)
Prewritten code: yes, audio frames (studio-code/S-180)
Goes with: Mr. Scott's learning card check, Dec 12 ("it sounds like the sound is being sung"); his picks on vowel-sound-pick.html; Test 89 problem 1. Replaces the first S-180, which got stuck twice (stopped, nothing synced).

Why: snd:a, snd:o, snd:a_e and snd:o_e are held on one note, so they sound sung, and they play in every sound-by-sound blend. Claude cut the vowel out of words the game already says in the same voice (at, odd, ate, oat); Mr. Scott picked these four by ear. AI Studio only appends four small ready-made files and changes four manifest values. Nothing to record or measure.

PASTE INTO AI STUDIO:

```
Task S-180 (new version): add four ready-made vowel sounds to the word sound pack. Audio files only. Do only this task. Do not record, re-encode, trim, measure or decode any audio. Ignore the earlier S-180 text.

Files to change: public/assets/audio/words/sprite.mp3 (append bytes), public/assets/audio/words/manifest.json (4 values in "en"), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other manifest value, the "es" section, public/assets/audio/ui/, levels and word lists.

The files are in studio-code/S-180 in the jimmaoscott-lang/rift-runners repo (main branch). Read its README.md first.

1. Check the starting file: public/assets/audio/words/sprite.mp3 must be 14,276,781 bytes with SHA-256 c72630aaed55b69a28c60fd39434d868c6f67082b3171b6758a6e84f31dcb5c3. If not, stop and tell Mr. Scott.
2. Get the four frame files: 1-snd_a.frames.mp3, 2-snd_o.frames.mp3, 3-snd_a_e.frames.mp3, 4-snd_o_e.frames.mp3. Each one's size and SHA-256 are in check.json; check them. If you can only read text, decode the matching .b64.txt file (base64) instead, then check the size and SHA-256.
3. Append the four files' bytes to the end of sprite.mp3, in order 1, 2, 3, 4 (a plain byte append, like `cat`). Do not change any byte that is already in the file.
4. Check the result: sprite.mp3 must now be 14,292,909 bytes with SHA-256 eca636cbf34b97876e1d892f81da582816a1e1874eae9ae74a153bed9d77ecfb. If not, put the original file back and stop.
5. In manifest.json "en", set exactly these four values (they replace the old ones; nothing else changes):
   "snd:a": [1784.607, 0.335]
   "snd:o": [1785.107, 0.405]
   "snd:a_e": [1785.687, 0.285]
   "snd:o_e": [1786.137, 0.305]
6. In BUILD.md section 5 add: "S-180 (Dec 12): snd:a, snd:o, snd:a_e and snd:o_e are spoken vowels cut from the game's own at, odd, ate and oat clips (Mr. Scott's picks), appended as ready-made frames from studio-code/S-180. Sound clips are spoken, never held on one note."
7. Run npm run check:audio, npm run lint and npm run build. check:audio should show 207 problem clips, the same older clips as before; none of the four keys. Add a docs/SESSION-LOG.md entry: "S-180: appended four spoken vowel sounds (snd:a, snd:o, snd:a_e, snd:o_e) from studio-code/S-180; sprite 14,292,909 bytes, SHA-256 checked."
```

Done when (Mr. Scott checks):
1. AI Studio reports both SHA-256 checks matched; lint and build pass.
2. Sync now.
3. In a World 1 battle, miss a short a or short o word on purpose: the sound-by-sound blend says a short, spoken vowel, with no sung note. In a World 3 or 4 battle, do the same with a long a or long o word.

CLAUDE TESTS AFTER:
- sprite.mp3 SHA-256 equals check.json newSha256; the four manifest values equal manifest-lines.json; every other manifest value unchanged; `tools/rule-card-check/clip_check.py` on the four keys matches the README.

---

## S-179: Re-record nine rule lines that start or end cut off

Status: tested (Test 90, Studio 54f782c)
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's learning card check, Dec 12 (Fix timing on 11 lines; ea and ai are fixed by S-178's pauses); Claude's measurements on Studio ae16243

Why: these nine rule lines start the instant the voice starts, or stop while the voice is still sounding, so the first or last sound is clipped (Mr. Scott: "start is clipped and the end" on wh). Measured: every one has 0.00 seconds of quiet before the speech, and wh, endblend, igh, oa and ou end with less than 0.03 seconds after it. A clipped first word ("Two", "When", "Right") is harder to follow for a student who is listening for the rule. The text stays exactly the same.

PASTE INTO AI STUDIO:

```
Task S-179: re-record 9 rule lines in public/assets/audio/ui/sprite.mp3. Audio only. Do only this task. S-178 must already be built.

Files to change: public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json ("en" section only), docs/SESSION-LOG.md.
Leave alone: everything in src/ (keep every ruleAudioId as it is), scripts/, every other ui clip (do not move or re-record them), public/assets/audio/words/, public/assets/audio/tts-cache/, the "es" section, word lists and levels.

Record each line again in Leda's voice, American English, warm and steady, with exactly this text (the key name stays the same; point it at the new take, appended to the end of the sprite so no other clip moves):
1. rule.wh.v2: "Two letters, w and h, team up at the start of a word to make one sound."
2. rule.ck.v2: "Right after a short vowel, c and k team up to make one sound."
3. rule.blend.v2: "Two consonants slide smoothly together at the start, and you hear both sounds." (Today this one plays a separate file from tts-cache. Adding rule.blend.v2 to the ui manifest makes the game play the new take from the sprite. Leave the old tts-cache file where it is.)
4. rule.endblend.v2: "Two consonants blend smoothly together at the end of a word, and you hear both sounds."
5. rule.nk.v1: "At the end of a word, n and k make the ng sound and then a k. Say both."
6. rule.ee.v1: "Two e letters together say long e, the name of the letter e, like in tree."
7. rule.igh.v1: "When i, g and h sit together, they say long i, like in night. You do not hear the g or the h."
8. rule.oa.v1: "When o and a sit together, they say long o, like in boat. You do not hear the a."
9. rule.ou.v1: "When o and u sit together, they usually say ow, like in out."

Cutting each clip:
- 0.10 to 0.20 seconds of quiet before the first word. Never cut into the first sound.
- 0.25 to 0.40 seconds of quiet after the last word. Never cut while the voice is still sounding.
- No pause inside a line longer than 0.8 seconds. Peak at -3 dB.

Before packing, listen back to each take (or have the model write down the words it hears). Every word must match the text above, with nothing added or left out. If not, record it again. In your reply, say how you checked each one.

Must keep working: every Sound Rule card (full and short), Hear it again, the other rule lines, word and sound clips, speech checking, Spanish clips, save data.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-179: re-recorded nine rule lines with quiet at both ends (wh, ck, blend, endblend, nk, ee, igh, oa, ou); rule.blend.v2 now plays from the ui sprite."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (S-178 and S-179 together).
3. Learning card check (Ctrl + Shift + R): the nine boxes say "Re-recorded since you marked it". Press Play line on each: the first and last words are whole. The blend box no longer says "Plays a separate file".

CLAUDE TESTS AFTER:
- `tools/rule-card-check/clip_check.py` on the nine ids: lead 0.10 to 0.20 s, tail 0.25 to 0.40 s, no cut start or cut end, gap under 0.8 s.
- Every other ui manifest entry unchanged; `src/` unchanged except S-178; learning card page rebuilt.

---

## S-178: Longer pauses inside the full learning card

Status: tested (Test 90, Studio 54f782c)
Prewritten code: yes (studio-code/S-178)
Goes with: Mr. Scott's learning card check, Dec 12 (ea and ai: "more time is needed" between the end of the rule line and the sound; the sound, "as in" and the key word run together)

Why: the full Sound Rule card plays the rule line, waits 0.15 seconds, then the sound, "as in" and the key word with no pause between them. The last word of the rule line ("...hear the a.") runs into the sound, and "/ā/ as in rain" runs together, so a student cannot tell where the sound ends. New pauses: 0.7 seconds after the rule line, 0.35 after the sound, 0.2 after "as in".

PASTE INTO AI STUDIO:

```
Task S-178: add pauses inside the full Sound Rule card. Code only, one small edit. Do only this task.

Prewritten code: copy it exactly from studio-code/S-178 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. SoundRuleModal.tsx.edits.txt has one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.

File to change: src/components/SoundRuleModal.tsx (1 edit, inside playSequence). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other file, the card's look and layout, the short card, the sound-by-sound blend, all audio files, speech checking, Spanish supports, save data.

1. Apply the edit.
2. In BUILD.md section 4 C add: "Full Sound Rule card pauses (S-178, Mr. Scott's learning card check): 700 ms after the rule line, 350 ms after the sound, 200 ms after 'as in', then the key word."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-178: pauses inside the full Sound Rule card (700, 350, 200 ms), from studio-code/S-178."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a World 4 Saltglass Shore battle, miss an ai word (rain, paint) on purpose: the card says the rule line, a clear pause, "ā", a short pause, "as in", "rain". Nothing runs together. Got it still closes the card.
3. Sync comes after S-179.

CLAUDE TESTS AFTER:
- src/components/SoundRuleModal.tsx equals studio-code/S-178 applied to ae16243; no other src file changed.
- `tools/rule-card-check/build.py` reads pauses 700, 350, 200 and the learning card page plays with them.

---

## S-177: Siren Reef: split the nt and nch tiles so every tile plays a recorded sound

Status: tested (Test 90, Studio 54f782c)
Prewritten code: yes (studio-code/S-177)
Goes with: Test 88 problem 1. Run it with the Siren Reef World batch (or before it). No sync needed on its own; it syncs with that batch.

Why: in five Siren Reef words the last tile is nt or nch (point, joint, haunt, taunt, launch). The game has no recorded sound for nt or nch, so tapping that tile, or a rule card blending the word, falls back to the computer voice. Earlier levels split these sounds into separate tiles (paint is p | ai | n | t, count is c | ou | n | t), and n, t and ch all have recorded sounds.

PASTE INTO AI STUDIO:

```
Task S-177: split two tiles in five Siren Reef words. Code only. Do only this task. S-175 and S-176 must already be built.

Prewritten code: copy it exactly from studio-code/S-177 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. level1.ts.edits.txt lists 5 FIND and REPLACE blocks for src/data/level1.ts; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change: src/data/level1.ts (the 5 edits), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other word, level, rule card and clip, speech.ts, audio.ts, the sound packs, save data, the battle.

1. Apply the 5 edits. After them: point is p | oi | n | t, joint is j | oi | n | t, haunt is h | au | n | t, taunt is t | au | n | t, launch is l | au | n | ch. Nothing else changes.
2. In BUILD.md section 4 C, under the S-175 line, add: "Tiles (S-177): a final nt or nch is split into separate tiles (n | t, n | ch), as in paint and count, so every tile plays a recorded sound. No tile may need a sound key that has no snd: clip."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-177: Siren Reef point, joint, haunt, taunt and launch split into n | t and n | ch tiles (studio-code/S-177), so every tile plays a recorded sound."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Siren Reef, when launch or point comes up, miss it on purpose: the short rule card sounds out every letter group in the game's recorded voice (for launch: l, aw, n, ch, launch). No robot voice.

CLAUDE TESTS AFTER:
- level1.ts equals studio-code/S-177 applied to ae16243, byte for byte; s177.test.ts 3 of 3 (every tile of every word in every level has a recorded sound); s175.test.ts with CLIPS=1 still 7 of 7.

---

## S-175: Teach oi, oy, aw, au and silent k and w, and add World 4 Level 3, Siren Reef (words, runes, tap choices)

Status: tested (Test 88, Studio ae16243)
Prewritten code: yes (studio-code/S-175)
Goes with: W4-L3 stage 3 (Words sitting, first prompt); docs/BRIEF-W4-L3.md; docs/WORD-PLAN.md "W4-L3"

Why: Siren Reef teaches the vowel teams oi, oy, aw and au, and the silent letters in kn and wr. Each pair (oi and oy, aw and au) shares one sound, and the rule card says where each spelling goes. Claude wrote and tested all of it. The level borrows The Mirror Shoals' map, waves and health until the World sitting, so the words can be heard first.

PASTE INTO AI STUDIO:

```
Task S-175: teach the game the vowel teams oi, oy, aw and au and the silent letters in kn and wr, and add World 4 Level 3, Siren Reef. Code only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-175 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change (all from the edit files): src/data/level1.ts (7 edits), src/lib/speech.ts (5), src/data/ellSpanish.ts (3), src/lib/audio.ts (2), src/components/SoundRuleModal.tsx (1), src/components/BattleHUD.tsx (1), src/components/QuickVoiceCheckModal.tsx (1), src/game/sprites.ts (1). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other level and word list, the battle engine, src/balance/, audio files, save data, the six new skin pictures in src/assets/images (they wait for the shop), every existing rule card, speech rule and Spanish tip. If you already silenced the background music in src/lib/audio.ts, keep that change; the S-175 edits in that file are in the tile sound code only.

1. Apply the edit files above.
2. Nothing to record: the five rule clips, the oi and aw sound clips and the word clips come in S-176. Until then the game uses the computer voice for them. That is expected.
3. In BUILD.md section 4 C add: "Vowel teams oi, oy, aw, au and silent kn, wr (S-175): oi and oy want /ɔɪ/, aw and au want /ɔ/ (the cot vowel /ɑ/ also passes), from the word's own pattern, never Azure's guess. New sound keys oi and aw. A final se tile says z (noise, pause), a final ce tile says s (voice, sauce). kn and wr words: the target tile is kn or wr and plays n or r; each word's vowelSound says its vowel (know o_e, knee e_e, write i_e), and speech follows it."
4. In BUILD.md, Mr. Scott's decisions, add:
   "World 4 Level 3 Siren Reef teaches oi, oy, aw and au, plus silent k and w (kn, wr; taught, no lock). 59 words, 23 runes (no kn or wr runes), rune share 0.30. (Claude, Dec 12, S-175)"
   "W4-L3 (Mr. Scott, Dec 12): the new tower is the Tide Mortar (specialties Siege Mortar and Cluster Mortar); Siren Reef's two roads cross each other; the Siren's heal shows as a soft teal ring pulse and healed creatures flash teal, with no sound."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-175: vowel teams oi, oy, aw, au and silent kn, wr (rule cards, speech, tile sounds, voice checks, Spanish tips, sound keys oi and aw) and World 4 Level 3 Siren Reef (59 words, 23 runes) with a borrowed map, from studio-code/S-175."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The World 4 tab shows Siren Reef after The Mirror Shoals. It opens (Teacher Mode unlock if needed) and the lock bar shows oi, oy, aw and au.
3. Tap a word: it shows tiles like c | oi | n or kn | o | t. (Its voice is the computer voice until S-176; that is expected.)
4. The Mirror Shoals, Saltglass Shore and World 1 to 3 levels open and play as before.

CLAUDE TESTS AFTER:
- Every file equals studio-code/S-175 applied to f1bfa47, byte for byte.
- Word dump of w4-l3 equals tools/studio-tests/w4l3_list.py word for word; earlier word data unchanged; s175.test.ts 7 of 7; mic fixtures unchanged.

---

## S-176: Siren Reef battle orders, and its clips (words, orders, rule cards, the oi and aw sounds)

Status: tested (Test 88, Studio ae16243)
Prewritten code: yes for the orders (studio-code/S-176); the clips are AI Studio's
Goes with: W4-L3 stage 3 (Words sitting, second prompt); docs/W4-L3-ORDERS.md. Sync now.

Why: Siren Reef gets its own 48 battle orders, and every new word, choice, rune, order word and rule line needs a recorded clip, plus two new sound clips: oi (coin) and aw (saw). This is the big audio prompt of the level.

PASTE INTO AI STUDIO:

```
Task S-176: add Siren Reef's battle orders, then record the World 4 Level 3 clips. Do only this task. S-175 must already be built.

Part A, code (prewritten): copy studio-code/S-176/battleOrders.ts.edits.txt into src/data/battleOrders.ts exactly (1 edit). Read studio-code/S-176/README.md first.

Part B, clips (yours). Voice Leda for every word, as in BUILD.md section 5. Pack word clips and the sound clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 219: every word, tap choice, rune and rune choice of Siren Reef that has no clip yet. The list and how each one sounds: docs/drafts/w4l3-word-ipa.json in the rift-runners repo (sound spellings in IPA). Watch these:
   - kn and wr: the k and the w are silent. knot says "not", wrap says "rap", knight says "night", kni says "nih", knoa and knote say "no" and "note".
   - Made-up words with ou or ow say the ow of cow: houk, croul, clou, pou, flou, droun, lounch, fout, froud, souce, hount, tount (hount rhymes with count).
   - Made-up words with oi or oy say oi: foit, spoit, ploin, zoip, smoy, shoy, voil, voy, shoice (foit rhymes with "doit", smoy with boy).
   - Made-up words with aw or au say aw: plawk, drawk, glawp, vawl, vaul, bauth, glaut, zauch, staun, bault (plawk rhymes with hawk, staun with dawn).
   - Words with oe or oa say long o: soe, ploe, coe, thoa, shoa, droe (like so and toe). cheece and seece say "cheese" and "cease" with an s sound at the end.
   - Real words to keep apart: knee and key, cause and cows, pause and paws are different clips.
2. Order word clips, 12: bunch, came, flag, from, go, hunt, lob, many, my, once, quick, weak.
3. Sound clips, 2, in the words manifest, the same length and loudness as the existing snd:o_e clip. Just the sound, no word.
   snd:oi: the vowel sound in coin and boy (/ɔɪ/).
   snd:aw: the vowel sound in saw and haul (/ɔ/).
4. Rule clips, 5, with exactly this text:
   rule.oi.v1: "The letters o and i say oi, like in coin. Use oi in the middle of a word."
   rule.oy.v1: "The letters o and y say oi, like in boy. Use oy at the end of a word."
   rule.aw.v1: "The letters a and w say aw, like in saw. Use aw at the end of a word, or before n, l or k."
   rule.au.v1: "The letters a and u say aw, like in haul. Use au in the middle of a word."
   rule.kn_wr.v1: "In kn, the k is silent, like in knot. In wr, the w is silent, like in wrap."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-176: Siren Reef battle orders (48, studio-code/S-176); 219 word clips, 12 order clips, the oi and aw sound clips and 5 rule clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Siren Reef, tap a few words and runes (coin, boy, saw, haul, knot, write, plawk): each plays a clip, not the computer voice. Knot says "not"; write says "rite". Tap the oi tile in coin: you hear oi alone. Miss a word: its rule card plays the new rule line.
3. Sync now (this adds audio).
4. Then stage 4: Claude rebuilds the listening page; tick Changed only, Play changed, mark Wrong, Copy my list, paste it to Claude.

CLAUDE TESTS AFTER:
- battleOrders.ts equals studio-code/S-176 applied, byte for byte; s176.test.ts 5 of 5; s175.test.ts with CLIPS=1 (the oi and aw clips exist).
- Every word, choice, rune, order word, snd:oi, snd:aw and the five rule ids have a manifest entry; no older clip moved; listening page rebuilt.

---

## S-133: Power Plan note says "8-seed tune" (Lab only, one line)

Status: ON HOLD (Mr. Scott, Dec 7)
Prewritten code: no (one text change)
Goes with: Test 64 problem 1

Why: the grey note under the Power Plan buttons still says "4-seed tune". S-127 changed the tune to 8 seeds. Teacher Lab only; no student sees it.

PASTE INTO AI STUDIO:

```
Task S-133: one text fix in the Balance Lab. Do only this task.

File to change: src/components/PowerPlanPanel.tsx only. Also docs/SESSION-LOG.md.
Leave alone: every number, every Lab run, and every other file.

1. In src/components/PowerPlanPanel.tsx, in the grey note under the Power Plan buttons (near line 794), change "4-seed tune" to "8-seed tune". In the code comment near line 407, change "4-seed tune" to "8-seed tune" too. Change nothing else.
2. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-133: Power Plan note says 8-seed tune (text only)."

Done when:
- Lint and build pass.
- The Power Plan note reads "(8-seed tune, then 8-seed alarms & control)".
- The words "4-seed" appear nowhere in src.
- No sync yet: run S-93 next, then sync once.
```

CLAUDE TESTS AFTER:
- `git diff` shows only those two text changes in src; `grep -rn "4-seed" src` finds nothing.

---

## S-132: Kinder miss wording and a Spanish line under the Forge feedback

Status: ON HOLD (Mr. Scott, Dec 7: Spanish supports work paused)
Prewritten code: yes (tested on Studio 08c2f1a; folder studio-code/S-132/)
Goes with: CHECKLIST Spanish supports item "Spanish line under miss coaching; mic-blaming wording"; supports review item 5; DESIGN.md section 8

Why: after a spoken miss the Forge says "Let's check the sh sound" or "read it clearly", which puts the blame on the student even when the mic misheard an accent. And the Forge coaching after a miss is the one place with no Spanish at all, so a student with Spanish captions on gets no help reading the coaching.

PASTE INTO AI STUDIO:

```
Task S-132: Change two Forge miss lines to neutral wording, and show a Spanish line under the Forge feedback when Spanish captions are on. Do only this task.

Files to change: add src/lib/forgeSpanish.ts (new); change src/components/RuneForgePanel.tsx (4 edits only). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: speech checking (src/lib/speech.ts), the sound check (src/lib/tapCheck.ts), crystal amounts, the Sound Rule card, Voice Check, the teacher note, Tap only mode, the Spanish help panel and save data.

Claude wrote and tested the code. It is in studio-code/S-132/ in jimmaoscott-lang/rift-runners (main branch); README.md there explains it in plain words. Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Copy studio-code/S-132/forgeSpanish.ts to src/lib/forgeSpanish.ts, whole and unchanged.
2. Apply the 4 edits in studio-code/S-132/RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx.
   What they do: after a first spoken miss the Forge says "The mic heard something different. Check the "sh" sound, then read it again." When the mic hears nothing it says "The mic caught no word. Press SAY IT and try again." With Spanish captions on, a Spanish line shows under the feedback line for eleven coaching lines.
3. The look (yours, small): the Spanish line may match the look of the other Spanish captions in the Forge, but keep it at least 11 px, keep lang="es", and keep it inside the feedback box. Do not change any text the code sets.
4. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-132: neutral Forge miss wording; Spanish line under Forge coaching when Spanish captions are on. Code from studio-code/S-132." Add to Mr. Scott's decisions in BUILD.md: "Forge miss wording (Claude, Dec 7, S-132): after a spoken miss the Forge says 'The mic heard something different. Check the (sound), then read it again.' With Spanish captions on, Forge coaching lines show a Spanish line under them (src/lib/forgeSpanish.ts). New Forge lines need a matching Spanish line there. Tap after two spoken misses does not pay full."

Done when:
- Lint and build pass.
- Spanish captions on, World 2 Level 1, say a word wrong with SAY IT: the feedback says "The mic heard something different. Check the "sh" sound, then read it again." and under it "El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla."
- Miss it again: "Listen to the word, then say it or tap Forge." and under it "Escucha la palabra. Luego dila o toca Forge."
- Spanish captions off: the same miss shows the English line only.
- Tap a wrong sound with captions on: "Look at the ..., then try again." and under it "Mira la parte marcada de la palabra y vuelve a intentarlo."
- SAY IT and Forge stay on screen at 1093 x 614 with the Spanish line showing.
- Speak mode, tap mode, the sound check, Tap only mode and crystal amounts work as before.
- No sync yet: run S-133 next.
```

CLAUDE TESTS AFTER:
- forgeSpanish.ts equals studio-code exactly; RuneForgePanel.tsx equals 08c2f1a plus the 4 edits (the Spanish line may differ only in its look).
- `test_forgeSpanish.mts` (37 checks) and `tools/studio-tests/s132_forge_spanish.py` (22 checks at both sizes) pass on the synced build. `s131_forge_check.py` and `s130_teacher_note.py` still pass.

---

## S-118: Turn the background music off until we have real music

Status: on hold (Mr. Scott, Dec 6). Do not run. The music stays as it is until real music is planned; see CHECKLIST
Goes with: Test 58 problem 1 (S-114 made the buzz worse; Mr. Scott, Dec 6)

Why: the background music is a made-up chord of pure tones. S-114 raised and cleaned it and Mr. Scott heard it as louder and buzzier on a laptop. Two tries have failed, and a constant hum is hard on students who are sensitive to sound. Until real music exists (it is on AI Studio's backlog in docs/DESIGN.md), the game plays no background music at all. Voice, word clips and sound effects are not touched.

PASTE INTO AI STUDIO:

```
Task S-118: stop the background music drone. Do only this task.

Files to change: src/lib/audio.ts (setMusic and applyMusicGain only), src/components/SettingsModal.tsx (the "Ambient Music" row only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: sound effects, the sfx function, voice playback, word and sound clips, ducking of other sounds, speech checking, Spanish supports, save data, and every place that calls setMusic (keep those calls exactly as they are).

1. In src/lib/audio.ts, make setMusic create no oscillators, no filters and no music gain node at all. It still records the mood it was given (this.musicMood) so the calls keep working, and if an old music chain exists it fades it out and disconnects it as S-114 does. Leave a short comment: "No background music until real tracks exist (S-118)." Do not delete the music volume setting from the saved data (keep settings.musicVol in saves so nothing breaks), and keep applyMusicGain safe when there are no music nodes.

2. In the Settings screen, hide the "Ambient Music" slider row (do not remove its saved value). Nothing else in Settings moves.

3. Must keep working: voice lines, word clips, Slow blend, the tile sounds, rule cards, sound effects (taps, hits, forge, win and lose sounds), the Voice, Effects sliders, ducking, tap mode, speak mode, Spanish supports, saved progress. The game must start and play with no console errors.

4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-118: background music drone turned off until real music exists." In BUILD.md Mr. Scott's decisions list add: "No background music plays until real tracks exist; the Ambient Music slider is hidden. The drone (S-114) made the hum worse on laptop speakers. (Mr. Scott and Claude, Dec 6, S-118)"

Done when:
- On the title screen, the map and in battle there is no music and no hum at any volume.
- The page never creates an oscillator for music (setMusic makes none).
- Settings has no "Ambient Music" slider; Voice and Effects sliders still work.
- Sound effects, voice lines and word clips still play.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- In headless Chrome at 1366 x 768 and 1093 x 614, hook `createOscillator` on the title screen, the map and in a battle: 0 oscillators made for music. Settings has no Ambient Music row. Console clean. Voice and effects paths unchanged (diff of audio.ts touches only setMusic and applyMusicGain).

---

## S-93: Report how progress is saved (look only, no changes)

Status: ON HOLD (Mr. Scott, Dec 7)
Goes with: CHECKLIST "Features still to come", student Chromebook login test (Dec 5)

Why: Mr. Scott asked (Dec 5) whether saved progress can hit browser limits. Kill counts are tiny, so no. The real risk is school Chromebooks clearing browser data at sign-out, and progress needs to carry between devices anyway. This prompt only asks AI Studio to explain the current save system.

PASTE INTO AI STUDIO:

```
Task S-93: report only. Do not change any code.

Tell me exactly how Rift Runners saves student progress today:
1. Where is it stored (localStorage, IndexedDB, a cloud database, or something else)? Name the file(s) and function(s).
2. What is saved (levels, badges, settings, kill totals, word history), and about how many bytes per student after a lot of play?
3. Does anything in the save grow without limit (for example, a log of every word attempt)?
4. Does progress carry to a different device today? If not, what would be needed?
5. What happens to progress if the Chromebook clears browsing data at sign-out?
Write the answer in docs/SAVE-REPORT.md and add one line to docs/SESSION-LOG.md. Change nothing else.

Done when:
- docs/SAVE-REPORT.md answers all five questions.
- No code file changed.
- Sync now (last prompt of the batch).
```

CLAUDE TESTS AFTER:
- Read docs/SAVE-REPORT.md; confirm no code files changed.
- If progress is browser-only, plan the cloud save with Mr. Scott before anything else on saves.

---

