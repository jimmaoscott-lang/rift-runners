# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

## W6-L2 Hangar Nine: the three batches (stage 2, Dec 19)

Run in this order. Each batch ends with a sync.
1. **Code batch:** S-302, then Sync now. Nothing a student sees changes yet.
2. **Words batch:** S-303, then S-304 (Sync now), then S-305 (Sync now). Then tell Claude, so the listening page can be rebuilt (stage 4).
3. **World batch:** S-306, S-307, S-308, then S-309 (Sync now), then S-310 (Sync now). Then tell Claude for the stage 6 test.

The World batch does not wait for the listening page; it may run the same day.

---

## S-311: Rift Anchor badge above the crystal on Hangar Nine

Status: tested (Studio 6ead68e, Test 142, Dec 19)
Prewritten code: yes (studio-code/S-311)
Goes with: W6-L2 stage 7 (Build C, fixes). Test 141, problem 1. One line. Sync after it.

Why: on Hangar Nine the radar post sits near the bottom of the map, so at Chromebook size the "Rift Anchor 20/20" badge lands under the Rift Locks bar and a student cannot see the Anchor's health. Skyport Docks had the same problem (S-300). Here too the badge now goes above the crystal.

PASTE INTO AI STUDIO:

```
Task S-311: show the Rift Anchor badge above the crystal on Hangar Nine. Do only this task.

This is prewritten code: copy studio-code/S-311 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists one FIND and REPLACE block; the FIND appears once. Do not retype, reorder or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt.
Leave alone: every other file and every other level. The Anchor, its health, the Rift Locks bar, Skyport Docks and Charger Ridge must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-311: Rift Anchor badge above the crystal on Hangar Nine (studio-code/S-311)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Hangar Nine: "Rift Anchor 20/20" shows in full above the crystal at the radar post, not under the Locks bar. Check it at Chromebook size (125% zoom).
3. Skyport Docks still shows its badge above the crystal.
4. Sync. Then play Hangar Nine (stage 8).

CLAUDE TESTS AFTER:
Studio equals studio-code/S-311 (apply_edits_check); s311_badge.py screenshots at both sizes; w6l2_play.py 42 of 42.

---

## S-310: Hangar Nine looks and the bonus card's look

Status: built, tested (Test 141, Dec 19, Studio 157c4c2)
Prewritten code: no
Goes with: W6-L2 stage 5 (Build B, World). Run after S-309. Sync now.

Why: Claude's code gives the Sonic Cannon plain pale blue rings and the bonus card a plain look. The look is your job. One fix from Claude's test: at 1093 x 614 the returned "Look back" report pushes the answer buttons below the edge of the panel.

PASTE INTO AI STUDIO:

```
Task S-310: Hangar Nine looks and the scout report bonus card's look. Do only this task. S-308 must already be built.

1. Sonic Cannon (drawing only, in src/game/CanvasBattleEngine.ts). It stands on the road using its banked picture (src/assets/images/sprite_sonic_cannon_1797714828016.jpg, white background removed the same way as other towers). When it pushes (the moment its ring code pushes creatures), draw two or three pale blue rings of sound that spread out from the horn to the edge of its ring and fade. Shockwave: rings a little wider and brighter. Resonator: a thin sharp inner ring. While a creature is in its ring, a faint pale blue ring on the road shows the range.
2. Knock-back: when a creature is pushed, it slides back along the road over about 0.2 seconds instead of jumping. This is drawing only: the creature's real place on the road changes at the same moment it does now.
3. Riot Mech: when its shell halves a hit, a quick pale blue flicker on the shell (the Hover Bot's shimmer). Jet Trooper: two small blue jet flames under it, and a slight tilt on turns.
4. Scout report bonus card (src/components/ScoutReportCard.tsx). Restyle the new steps to match the card: the "Keep the report" and "Hide the report: +N bonus" buttons (Hide is the bold one, with a small gem), the dare message box with its speaker button, the "Look back" report (a different color from the first report so a student sees it came back), the "You get one more chance" line, and the crossed-out wrong pick. At 1093 x 614 (a Chromebook at 125% zoom) every answer button must show without scrolling when the report comes back: make the returned report's text smaller or let it scroll inside its own box. Keep every data-testid, every word and every number exactly as they are. Keep the rule that the report never shows while it is hidden, and that nothing on the returned report points at the answer.
No flashing: nothing may blink or flash the screen. Follow the calm motion setting (this.isCalmMotion()). Keep it light enough for a school Chromebook.
Do not change any damage, range, timing, push, target, pay, number, creature, sound or word. Leave every other file alone.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-310: Hangar Nine looks and the bonus card's look."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Hangar Nine: a Sonic Cannon sends out rings of sound, and creatures slide back a short way. The Riot Mech's shell flickers when hit. Nothing flashes.
3. On a scout report, tap Ready, then Hide, then pick a wrong answer on purpose: the report comes back in a new color, and you can see all three answers without scrolling.
4. Sync now. Then tell Claude.

CLAUDE TESTS AFTER:
Diff is drawing and card styling only; s306_308.test.mts; w6l2_play.py at both sizes; stage 6 test report with the ranked problem list.

---

## S-309: Twelve new clips for the Hangar Nine cards

Status: built, tested (Test 141, Dec 19, Studio 157c4c2)
Prewritten code: no (audio only)
Goes with: W6-L2 stage 5. Run after S-308. Sync now.

Why: Twelve words in the orders, scout reports and bonus card have no clip yet.

PASTE INTO AI STUDIO:

```
Task S-309: twelve word clips. Audio only: change no code. Do only this task.

Voice Leda, as in BUILD.md section 5. Pack them into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. answer: /ˈænsɚ/, the w is silent.
2. damp: /dæmp/.
3. door: /dɔɹ/.
4. frozen: /ˈfɹoʊzən/.
5. hid: /hɪd/.
6. pull: /pʊl/.
7. push: /pʊʃ/, rhymes with bush.
8. report: /ɹɪˈpɔɹt/, stress on port.
9. runway: /ˈɹʌnweɪ/.
10. so: /soʊ/.
11. who: /hu/.
12. zoom: /zum/.
Then run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-309: twelve clips for the Hangar Nine cards."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a Hangar Nine scout report, tap "zoom": you hear it in the recorded voice.
3. Sync now.

CLAUDE TESTS AFTER:
Manifest has all twelve, no older clip moved; clipgap.mts for w6-l2 shows no word without a clip.

---

## S-308: Hangar Nine battle orders and scout reports

Status: built, tested (Test 141, Dec 19, Studio 157c4c2)
Prewritten code: yes (studio-code/S-308)
Goes with: W6-L2 stage 5. Run after S-307.

Why: 48 battle orders and six scout reports, each with its own question. These are the first scout reports with the bonus.

PASTE INTO AI STUDIO:

```
Task S-308: Hangar Nine battle orders and scout reports. Do only this task. S-307 must already be built.

This is prewritten code: copy studio-code/S-308 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-308.patch.
Leave alone: every other file. Every older level's orders and scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Hangar Nine cards call the Jet Trooper "the jet", the Riot Mech "the tank", the Rift Anchor "the radar post", the hangar "the base" and the straight road "the runway". Scout reports there are short enough to hold in mind: 4 to 6 creatures, 2 to 4 sentences. (Claude, Dec 19, S-308)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-308: Hangar Nine battle orders and scout reports (studio-code/S-308)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Hangar Nine to Wave 2: a scout report opens. The first time, a message offers a dare. Tap Ready, then Hide the report, and answer.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-308; s306_308.test.mts; w6l2_play.py at both sizes.

---

## S-307: Hangar Nine map, waves and health

Status: built, tested (Test 141, Dec 19, Studio 157c4c2)
Prewritten code: yes (studio-code/S-307)
Goes with: W6-L2 stage 5. Run after S-306.

Why: The traced map, its tower ground, seven waves and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-307: Hangar Nine map, waves and health. Do only this task. S-306 must already be built.

This is prewritten code: copy studio-code/S-307 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-307.patch.
Leave alone: every other file. The Hangar Nine painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Hangar Nine (W6-L2) map, as sketched and painted (Mr. Scott, Dec 19): two roads from the two hangar doors join at the runway, which ends at the radar post (the Rift Anchor). The three open pits take no tower ("No tower can stand in open sky"). No bridges.
- Hangar Nine health: Easy 0.20, Normal 0.26, Hard 0.42, Expert 0.42; 700 start crystals; full trap power. Easy has its own wave list at 0.6 of every count. (Claude, Dec 19, smart plans on the traced map, S-307)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-307: Hangar Nine map, waves and health (studio-code/S-307)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Hangar Nine: you see the hangar floor with three open pits and the radar post. Try to place a tower in a pit: it says "No tower can stand in open sky".
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-307; Lab BUILT=1 plan A Expert 8 of 8; w6l2_play.py.

---

## S-306: Sonic Cannon, Jet Trooper and Riot Mech

Status: built, tested (Test 141, Dec 19, Studio 157c4c2)
Prewritten code: yes (studio-code/S-306)
Goes with: W6-L2 stage 5 (Build B, World). Run after the Words batch (S-303 to S-305) is synced.

Why: World 6's second new tower and two new creatures. The Sonic Cannon sits on the road and pushes creatures back.

PASTE INTO AI STUDIO:

```
Task S-306: Sonic Cannon, Jet Trooper and Riot Mech. Do only this task. S-303 must already be built.

This is prewritten code: copy studio-code/S-306 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/game/sprites.ts, src/data/intel.ts, src/data/ellSpanish.ts, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-306.patch or s306_308.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before. The three pictures are already in src/assets/images; do not change them.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Sonic Cannon sits on the road like a Gravity Snare and sends out rings of sound (Mr. Scott, Dec 19). It slows and pushes back everything in its ring, ground and air. Its damage is plain, so a shell halves it and a metal coat cuts it. Ember Hounds do not leap it. At most 2 on the field. Shockwave and Resonator both open with the tower; the Resonator cracks the metal coat for 3 seconds. (Claude, W6-L2 brief, S-306)
- The Riot Mech has a metal coat and the Hover Bot's shell. The Jet Trooper flies, with a metal coat. (Claude, Dec 19, S-306)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-306: Sonic Cannon, Jet Trooper and Riot Mech (studio-code/S-306)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Hangar Nine still looks like Skyport Docks until S-307. That is fine.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-306; s306_308.test.mts after S-308.

---

## S-305: Hangar Nine clips: tap choices

Status: built, tested (Test 140, Dec 19, Studio 19f5337)
Prewritten code: no (audio only)
Goes with: W6-L2 stage 3. Run after S-304. Sync now.

Why: Students hear each tap choice beside the real word, so every made-up choice needs a voice that differs from the word.

PASTE INTO AI STUDIO:

```
Task S-305: Hangar Nine tap choice clips. Audio only: change no code. Do only this task. S-304 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack them into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Choice clips, 142. The full list and how each one sounds is docs/drafts/w6l2-choice-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file. Watch these:
   - Each choice is made up and must sound different from its real word. Say exactly the sound spelling. robbot is /ˈɹɑbɑt/ (o as in hot), never "robot". oppen is /ˈɑpən/. romot is /ˈɹoʊmɑt/. herro is /ˈhɛɹoʊ/ (e as in bed). loccal is /ˈlɑkəl/.
   - A y choice swaps the two y sounds: say exactly the sound spelling.
   - Stress the part after the mark ˈ.
2. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-305: Hangar Nine tap choice clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Hangar Nine, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
3. Sync now. Then tell Claude, so the listening page can be rebuilt.

CLAUDE TESTS AFTER:
Manifest holds all 142 choices, no older clip moved; s303.test.mts with CLIPS=1; merge both drafts into docs/word-ipa.json; rebuild the listening page and the learning card page (stage 4).

---

## S-304: Hangar Nine clips: words, runes, parts, rule lines and the dare

Status: built, tested (Test 140, Dec 19, Studio 19f5337)
Prewritten code: no (audio only)
Goes with: W6-L2 stage 3. Run after S-303. Sync now.

Why: Every word, rune and part needs a recorded voice, plus four rule lines and the bonus message.

PASTE INTO AI STUDIO:

```
Task S-304: Hangar Nine clips (words, runes, parts, rule lines, the dare). Audio only: change no code. Do only this task. S-303 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack word and part clips into public/assets/audio/words/sprite.mp3 and its manifest; the rule clips and the dare into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word, rune and part clips, 175. The full list and how each one sounds is docs/drafts/w6l2-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file, using the key exactly as the clip name (syl:ro is a clip named syl:ro). Watch these:
   - A part that ends in a vowel says the long sound: syl:ro is /ɹoʊ/ (like row), syl:ti is /taɪ/ (like tie), syl:o is /oʊ/ (the letter o), syl:mu is /mju/. A part that ends in a consonant says the short sound: syl:cab is /kæb/, syl:lev is /lɛv/.
   - Parts at the end of a y word say long e: syl:py is /pi/, syl:ty is /ti/, syl:my is /mi/.
   - syl:six is the part six, said like the number.
   - Every part alone is short and clear, the same loudness as a one-syllable word clip.
   - Two-part words stress the part after the mark ˈ. Most stress the first part (RO-bot). protect, defend and begin stress the second part.
   - Runes (prufeg, glachab, gly and the rest) are made up. Say exactly the sound spelling.
2. Rule clips, 4, with exactly this text:
   rule.open.v1: "One consonant in the middle? Split the word in front of it. The first part ends in a vowel, so the vowel is long: ro, bot, robot."
   rule.flex.v1: "If the long sound does not make a word you know, flex it. Split after the consonant and try the short sound: cab, in, cabin."
   rule.y_i.v1: "At the end of a short word, y says long i, like in fly."
   rule.y_e.v1: "At the end of a longer word, y says long e, like in happy."
3. The dare clip, 1, with exactly this text:
   scout.dare.v1: "You made it this far, so you get a new dare. Hide the report, then answer, and win a bonus. If you miss, the report will come back and you get one more chance."
4. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-304: Hangar Nine word, rune and part clips, four rule lines, scout.dare.v1."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Hangar Nine, tap the two parts of robot: you hear "ro" (like row), then "bot", in the recorded voice.
3. Miss a word on purpose: the rule card plays its recorded line.
4. Sync now.

CLAUDE TESTS AFTER:
Manifests hold all 175 keys, 4 rule ids and the dare, no older clip moved; s303.test.mts with CLIPS=1 after S-305.

---

## S-303: Hangar Nine words

Status: built, tested (Test 140, Dec 19, Studio 19f5337)
Prewritten code: yes (studio-code/S-303)
Goes with: W6-L2 stage 3 (Build A, Words). Run after S-302 is synced.

Why: World 6 Level 2 teaches open syllables (ro | bot), the flex (cab | in) and y as a vowel (fly, happy).

PASTE INTO AI STUDIO:

```
Task S-303: Hangar Nine words. Do only this task. S-302 must already be built.

This is prewritten code: copy studio-code/S-303 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-303.patch, w6l2-words.ts or s303.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 Level 2 is Hangar Nine: open syllables (ro | bot), the flex (cab | in), y says long i (fly) and y says long e (happy). Words and runes from Claude's list only. Runes are tap only. (Claude, Dec 19, S-303)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-303: Hangar Nine words (studio-code/S-303)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 6 shows Level 2, Hangar Nine. It still looks like Skyport Docks until the World batch.
3. Play a wave. Words show two parts (ro | bot) or sound tiles (fl | y). Until S-304 some parts use the device voice.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-303; s303.test.mts.

---

## S-302: Hangar Nine reading code and the scout report bonus

Status: built, tested (Test 140, Dec 19, Studio 19f5337)
Prewritten code: yes (studio-code/S-302)
Goes with: W6-L2 stage 2 (the Code batch). Sync now.

Why: The code Hangar Nine needs before its words: open syllable and flex tiles, y as a vowel, four rule cards, a speech check for words that end in a vowel, and the scout report bonus (Mr. Scott's idea, Dec 19). No level uses it yet, so nothing a student sees changes.

PASTE INTO AI STUDIO:

```
Task S-302: Hangar Nine reading code and the scout report bonus. Do only this task.

This is prewritten code: copy studio-code/S-302 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/audio.ts, src/lib/speech.ts, src/data/level1.ts, src/components/BattleHUD.tsx, src/components/SoundRuleModal.tsx, src/data/ellSpanish.ts, src/balance/readingExtras.ts, src/balance/sim.ts, src/lib/scoutReport.ts, src/lib/teacherReport.ts, src/components/ScoutReportCard.tsx: use the .edits.txt file with the same name.
Do not copy S-302.patch or s302.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data, the teacher report and every older level must work as before. Skyport Docks and World 5 scout reports keep their card and pay.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Scout report bonus, from W6-L2 on (Mr. Scott's idea, Dec 19; pay Claude's call): after Ready the student may keep the report or hide it for a bonus. Hidden and right on the first pick pays one more Forge word. A miss brings the report back as "Look back" with "You get one more chance". Pay in Forge words: Ready 0.75, right with the report showing 2.25, right hidden 3.25, right on the second chance 1.5, a miss the help share. The dare message shows once per device; a speaker button replays it on every card. (S-302)
- The level record adds two scout report counts: cards answered with the report hidden, and how many of those were right on the first pick (Mr. Scott, Dec 19). No names, no text. (S-302)
- Open syllable, flex and y long e words are two-part words with syllable tiles; a part that ends in a vowel plays its own syl: clip with the long sound. y at the end of a one-part word (fly) is a sound tile that plays long i. (Claude, Dec 19, S-302)
- For a two-part word that ends in a vowel (hero, happy), the second part counts only as well as its last vowel is heard. (Claude, Dec 19, S-302)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-302: Hangar Nine reading code and the scout report bonus (studio-code/S-302)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Skyport Docks to Wave 2: the scout report works as before (Ready, then the question, no Hide button).
3. Play one Skyport Docks wave with the mic: words are checked as before.
4. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-302; s302.test.mts 13 of 13; mic replay of saved tries unchanged; golden plans 0 moved.

---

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

## Charger Ridge play fixes: one batch (Dec 17, after Mr. Scott's Expert play)

Run S-273, then S-274, then S-275. Sync once after S-275.

---

## W5-L4 Charger Ridge: the three batches (stage 2, Dec 17)

1. **Words:** S-266 (code), then S-267 (clips, needs voice credits). Sync after S-267. Then the listening page (stage 4).
2. **World:** S-268 (Rock Charger, Ember Hound, the charge and the Shock Trap), S-270 (map, waves, health), S-271 (battle orders and scout reports). Sync after S-271. **There is no S-269 to run:** its code is inside S-268 (Test 124).
3. **Fixes and balance** (stage 7): no prompts yet. The stage 6 test writes them if it finds something.

Run them in this order. Each prompt says which Studio files to touch. The Studio must be at the commit after S-265 (0ae08ce or later with no other W5 changes).

---

## Two scans and the Seal record: one batch (Dec 17, later)

Mr. Scott's decision (Dec 17): only two scans, the baseline (three parts in World 1) and one end scan, the same test; fluency in between comes from the Rift Seals. Run S-264, then S-265. Sync once, after S-265. Both are logic only; students see no change.

---

## Rift Scan in three parts: one batch (Dec 17)

Mr. Scott's decision (Dec 17): students play World 1 Level 1 before any scan; the baseline comes in three short parts, after Levels 1, 2 and 3. Run S-261, then S-262, then S-263. Sync once, after S-263. Design: docs/RIFT-SCAN.md.

---

## W5-L3 Obsidian Hall: the two batches (stage 2, Dec 16)

1. **Words:** S-253 (code), then S-254 (clips, needs voice credits). Sync after S-254. Then the listening page (stage 4).
2. **World:** S-255, S-256, S-257. Sync after S-257.
3. **Fixes and balance** (stage 7): no prompts yet. The stage 6 test writes them if it finds something.

---

## W5-L2 Lava Steps: the three batches (stage 2, Dec 15; reordered the same day, no voice credits until Dec 16)

1. **Dec 15, code only, no voice needed:** S-246, S-247A, S-248, S-249, S-250, S-251. Sync once after S-251. New words use the computer voice until S-247B.
2. **Dec 16, after the voice limit resets:** S-231B (8 cutscene lines), then S-247B (Lava Steps clips). Sync. Then the listening page (stage 4).
3. **Fixes and balance** (stage 7): no prompts yet. The stage 6 test writes them if it finds something, plus any re-records from the listening list.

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

## S-232: Restart shows the wrong wave banner (one prompt)

Test 110 (Dec 15). Reproduced Mr. Scott's Dec 13 report: after a loss or a win, Play again flashes a FINAL WAVE banner for about 3 seconds, and the new run's waves 1 to 6 get no wave banner. The code is prewritten and tested.

## Cutscene batch 2: S-231 (one prompt, Sync now)

Test 109 (Dec 15): S-227 to S-229 passed and most of S-230 is in (38 of 51 clips; AI Studio hit its daily voice limit). S-231 finishes the last 13, re-records one World 3 line that is cut short, and re-records one World 1 line that is too loud.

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

## Teacher report batch 5: S-226 (one prompt)

## Teacher report batch 4: S-224, S-225 (run in this order; S-224 says Sync now, sync again after S-225)

## Teacher report batch 3: S-222, S-223 (run in this order, sync once after S-223)

Goes with: Test 105 problems 1 to 4. Students start after Claude tests this batch.

## Teacher report batch 2: S-219, S-220, S-221 (run in this order; each says Sync now)

Goes with: `docs/TEACHER-REPORT.md` build order step 3 and `docs/RIFT-SCAN.md`. After this batch the game asks for a code, gives the Rift Scan baseline, and sends records to Mr. Scott's work Sheet. Students start only after Claude tests this batch.

## Teacher report batch 1: S-216, S-217, S-218 (run in this order, sync once after S-218)

Mr. Scott (Dec 13): build the teacher report now; codes only, records to his own Sheet. Plan: `docs/TEACHER-REPORT.md`. S-216 (the small skin fix below) goes first in the same sitting. Before or beside this batch, set up a test Sheet and run the Sheet check (`docs/TEACHER-SHEET-SETUP.md`); the batch works without it (records wait on the device until a Sheet address is set).

## Skin shop batch: S-213, S-214, S-215 (run in this order, sync once after S-215)

Mr. Scott (Dec 13): World 4 is complete, so the shop starts now. AI Studio designs the look of the shop screen, the cards, the title button, the Level Report line and the banner; Claude set only the rules, words and numbers (docs/SHOP-DESIGN.md). Anchor glow skins come in a later prompt.

## W4-L5 balance batch: S-208, S-209, S-210, S-211, S-212 (run in this order, sync once after S-212)

From Fable's answer and Mr. Scott's dial tests (docs/fable-w4l5-expert/ANSWER.md, section 5), then the smart-plan trial and his approved numbers (Dec 13). All five are prewritten and tested together on Studio 46316dc. S-208 and S-212 are the changes students feel in battle (S-212 sets the final W4-L5 health; it needs S-208 first); S-209 and S-210 change only the Balance Lab; S-211 fixes a number on the end screen.

---

## W4-L5 batch: S-204, S-205, S-203, S-206 (run in this order, sync once after S-206)

The batch builds The Leviathan Deep's creatures, the Net Boat, the map and the waves. Needs the banked pictures from `docs/ART-LIST-W4.md` (Level 5, pieces A to E) before S-205 and S-203: the Net Boat, Eel Strike, Pirate Wraith and Leviathan sprites and the map. S-204 and S-205 have a stand-in picture so they build without art, then you point the keys at the banked pictures. The level stays unlinked from play until S-206 turns on its waves.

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
