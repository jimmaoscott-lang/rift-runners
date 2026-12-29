# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready, in this order:** Heart of the Rift, the last level. Batch A, Words: S-522, S-523, S-524, S-525, then sync. Batch B, World (S-526 to S-529) WAITS for the new boss picture, the Rift Behemoth ([art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), piece W8-L5-E). S-530 is ON HOLD.

S-478 to S-508, S-510, S-511 and S-515 to S-521 are built and tested (S-487, S-509 and S-512 to S-514 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

---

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

# Batch A, Words: Heart of the Rift (World 8 Level 5)

The last level of the game. Run S-522 to S-525 in this order. Sync once, after S-525. The first three are code to copy. S-525 records 45 clips and uses voice credits; it can stop and start.

## S-522: Story cards

Status: ready
Prewritten code: yes, [studio-code/S-522](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-522)
Goes with: W8-L5 stage 3 (Build A, Words). First in the batch. No sync.

Why: Hydra Pools had sentences and Blackout Hollow had passages read three times. The last level has a story in parts: new text each time, with one question about what it means.

PASTE INTO AI STUDIO:

```
Task S-522: story cards. Do only this task. The Studio must have S-521 or later.

This is prewritten code: copy studio-code/S-522 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/StoryCard.tsx, src/data/stories.ts, src/lib/storyCard.ts: new files, copy them whole.
- src/components/RuneForgePanel.tsx: use the .edits.txt file with the same name.
Do not copy S-522.patch.
Leave alone: every other file. The phrase cards of Rift Edge and Null Field, the sentence cards of Hydra Pools and the passage cards of Blackout Hollow must look and work as before. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- A story card is one part of a story, four sentences long, read once. Parts come in order, with 2 to 4 words between them, and the place is kept on the device. After the last part the story starts over on "Read it again". (Mr. Scott and Claude, Dec 29, S-522)
- Each part has one question about what it means, the same on the mic and by tap. Looking back is free and a wrong answer takes no crystals away. After one wrong answer the clue sentence lights up; after two the answer is given. (Mr. Scott and Claude, Dec 29, S-522)
- A part counts and pays as four words, and a right first answer as one more. Pay never depends on speed. (Claude, Dec 29, S-522)
- Nothing on a story card plays by itself. (Mr. Scott and Claude, Dec 29, S-522)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-522: story cards (studio-code/S-522)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Blackout Hollow and forge words until a passage card comes. It looks and works as before.
3. Do not sync yet. Run S-523.

Claude tests after: Studio equals studio-code/S-522; `s522_524.test.mts` after S-524; `w8l5_words_play.py` at both sizes.

---

## S-523: Heart of the Rift words, locks and story

Status: ready
Prewritten code: yes, [studio-code/S-523](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-523)
Goes with: W8-L5 stage 3 (Build A, Words). Run after S-522. No sync.

Why: The last level: 64 words from Worlds 6, 7 and 8, four locks, and the story "The Road So Far", which retells the student's own trip through the eight worlds.

PASTE INTO AI STUDIO:

```
Task S-523: Heart of the Rift words, locks and story. Do only this task. S-522 must already be built.

This is prewritten code: copy studio-code/S-523 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/TitleScreen.tsx, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/data/stories.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-523.patch.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 Level 5 is Heart of the Rift, the last level of the game and the World 8 boss. (Mr. Scott and Claude, Dec 28, S-523)
- Heart of the Rift has 64 real words and 8 made-up words, all from the levels that taught them. No new word. Its four Rift Locks are the four ways to read a long word: beats (World 6), endings and prefixes (World 7), Latin parts and Greek parts (World 8). Made-up words are tap only and 1 word in 10. (Claude, Dec 28, S-523)
- The story of Heart of the Rift is "The Road So Far", eight parts, one for each world. Its words come only from Claude's list. (Mr. Scott and Claude, Dec 28, S-523)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-523: Heart of the Rift words, locks and story (studio-code/S-523)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 8 on the title screen shows a fifth level, Heart of the Rift, marked as a boss.
3. Open it. It borrows the Blackout Hollow map for now. The locks say beats, endings, Latin and Greek.
4. Forge words until a story card comes: "The Road So Far, Part 1 of 8". Read it, then answer the question. The card shows the clue from the story. A few words later Part 2 comes. It has no recorded voice yet.
5. Do not sync yet. Run S-524.

Claude tests after: Studio equals studio-code/S-523; `s522_524.test.mts` after S-524.

---

## S-524: Heart of the Rift battle orders, the last Rift Seal, and a Seal screen that keeps its buttons in sight

Status: ready
Prewritten code: yes, [studio-code/S-524](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-524)
Goes with: W8-L5 stage 3 (Build A, Words). Run after S-523. No sync. Test 246, problem 1.

Why: 48 battle orders and the last Rift Seal, "The Last Rift". It is the longest one, and Claude found that a long Seal hides its first sentences while a student reads aloud. This fixes the screen for every Seal in the game.

PASTE INTO AI STUDIO:

```
Task S-524: Heart of the Rift battle orders, the last Rift Seal, and a Seal screen that keeps its buttons in sight. Do only this task. S-523 must already be built.

This is prewritten code: copy studio-code/S-524 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/RiftSealScreen.tsx, src/data/battleOrders.ts, src/data/riftSeal.ts: use the .edits.txt file with the same name.
Do not copy S-524.patch or s522_524.test.mts.
Leave alone: every other file. Every older Rift Seal keeps its words, questions and pay. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Rift Seal screen: the text scrolls in its own box, the title and the buttons always stay on the screen, and the sentence to read comes into view. (Claude, Dec 29, S-524)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-524: Heart of the Rift battle orders and the last Rift Seal; the Seal screen keeps its buttons in sight (studio-code/S-524)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Heart of the Rift: a battle order opens before Wave 3.
3. Do not sync yet. Run S-525.

Claude tests after: Studio equals studio-code/S-524; `s522_524.test.mts` 11 of 11; `seal_aloud.py` on the World 3, 7 and 8 Seals; `w8l5_world_play.py` part s.

---

## S-525: Heart of the Rift clips and the third word sound file

Status: ready
Prewritten code: yes for the four small edits, [studio-code/S-525](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-525); the clips are yours
Goes with: W8-L5 stage 3 (Build A, Words). Run after S-524. **Sync now.** Uses voice credits.

Why: Students hear each word on a card, each part of the story and two card lines. The second word sound file is almost at its size limit, so new words start a third one.

PASTE INTO AI STUDIO:

```
Task S-525: start the third word sound file (words3) and record 45 clips: 35 words for words3 and 10 for ui. Do only this task. S-524 must already be built.

PART 1, the code. This is prewritten: copy studio-code/S-525 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; each FIND appears once. Do not retype or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/audio.ts, scripts/check-audio.mjs, docs/VOICE-RECORDING.md, BUILD.md: use the .edits.txt file with the same name.
After this edit npm run check:audio fails until words3 exists. That is expected. Go on with Part 2 before you stop.

PART 2, the clips.
How to spend the voice time. Do this before anything else, because the time may run out:
- First look in the manifests. A key on these lists that is already there is done: skip it. If good takes from an earlier try are still in your workspace, use them and do not record them again.
- Order: the word "champion" first, and pack it at once, so words3 exists. Then the eight story parts, then the two card lines, then the other 34 words. Pack each story part as soon as it passes.
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to the number of tries given below.
- If the voice limit stops you, stop there. Leave the packed files whole, run steps 5 and 6, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change in Part 2: public/assets/audio/words3/sprite.mp3 and manifest.json (new), public/assets/audio/ui/sprite.mp3 and manifest.json, docs/SESSION-LOG.md.
Leave alone: every other file, every other clip, public/assets/audio/words/ (closed) and public/assets/audio/words2/ (closed at 20016237 bytes), the "es" Spanish audio, UI sounds and older rule clips.

Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. words3 is a new file of the same kind as words2: one sprite.mp3 (24,000 Hz, mono, 64 kbps constant bit rate, the same Info header) and one manifest.json with the same shape: {"sprite": "/assets/audio/words3/sprite.mp3", "en": {...}, "es": {}}. Start it with 0.3 seconds of silence.
2. Single words, 35, into words3. The list is docs/drafts/w8l5-card-ipa.json in the rift-runners repo. Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Watch these:
   - champion is CHAMP-ee-un, champions adds a z sound. jagged is two beats, JAG-id. famous is FAY-muss. inland is IN-lund. alive is uh-LIVE. tonight is tuh-NITE.
   - blinked ends in the sounds k and t, picked in k and t, switched and watched in ch and t: one beat each. aimed, crossed (ends in t), drowned, glowed and hummed are one beat each.
   - boots, counts, fights and rifts end in the s sound. clouds, hums, lands, runners and towns end in the z sound. Keep the last sound in each.
   - break rhymes with "make". learn is one beat. sunk ends in the sounds ng and k.
3. The blind check for a word must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply. A one-word clip must be shorter than 2.2 seconds after cleaning. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB.
4. Ten clips for the ui pack, at its end. The text is also in docs/drafts/w8l5-story-ui.json. The clip id comes first; give the voice only the text after it, with its marks.
   story.w8r01.v1: Do you remember the first rift? It opened in the thorn woods on a quiet night, and a monster with a crown of thorns came out. We had a map, a lamp and four towers. It was the first battle for each one of us.
   story.w8r02.v1: The next rift took us down to a dark foundry under the ground. A beast with a thick coat of metal stopped each shot we tried. Suddenly the captain held up a hand. "Look first," the captain said. "Then pick a tower."
   story.w8r03.v1: Then we went up into the ice. It was impossible to see past the end of my hand. A dragon landed on the road, and we had to interrupt it before its breath could freeze the camp. "Keep the lamp lit," the captain said, and we did.
   story.w8r04.v1: At the coast, whole towns had sunk under the sea. The biologist watched the waves with a telescope each morning. One day a wave came up and did not go back down. Then it blinked.
   story.w8r05.v1: The road to the volcano was so hot that it melted my boots. A giant stood up from the forge, and ash came down like rain. "At least it is not cold," the cook said. The whole crew groaned, and then we got back to work.
   story.w8r06.v1: Next we went up past the clouds. The sky fortress had powerful jets at each gate, and invisible beasts hid in the mist. The strongest tower we had could not hit one of them. Then a scout switched on the radar.
   story.w8r07.v1: The vault was the quiet part of the trip. We had time to explore each room and inspect each old stone. Then the keeper stood up from its throne and turned to sand. How do you fight sand? With light.
   story.w8r08.v1: Now we are at the core, where each rift began. The biologist let a microphone down into the pit on a long rope. It did not pick up wind, and it did not pick up a drum. It picked up a beat, and the beat is getting faster.
   rule.road_so_far.v1: "A story has parts. Think back to the last part before you begin the next one."
   rule.look_back.v1: "You can look back at the story to find the answer."
   Read each story part the way a good reader reads aloud to a friend: smooth, clear, at an easy speed, the whole part in one take. Follow the marks. A short pause at a comma. The voice drops at a period and goes up at the end of a yes or no question. Words in quotation marks sound the way that person would say them, and the tag after them ("the captain said") is plain. Leave about 0.4 seconds between two sentences. a is said "uh" and the is said "thuh" ("thee" before a vowel is fine).
   The blind check must hear every word, in order, with none missing or changed. Each part runs about 12 to 22 seconds. Do not cut a part at a pause.
5. Run npm run check:audio. words/ must still be closed at 33162477 bytes and words2/ at 20016237 bytes with 1705 "en" clips. words3/sprite.mp3 must show 35 "en" clips when all are in. ui/manifest.json must have 212 "en" clips (202 before). If you stopped early, each count is lower by exactly the number of keys you name as left. None of the new keys may appear on a FAIL line.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-525: words3, the third word sound file, with 35 Heart of the Rift words; eight story parts and two card lines (ui)" with the check:audio summary, the sizes of words3/sprite.mp3 and ui/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune in every level; slow blend; rule cards; passage cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words3 has 35 clips and ui has 212, and words2 did not change. If it stopped early, sync what it has, and say "Run S-525" again when your voice time is back.
2. In Heart of the Rift, tap the speaker on a story card: the whole part plays, read smoothly.
3. Open an older level and tap a word: you still hear it.
4. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: Studio equals studio-code/S-525; `clip_scan.py`; words and words2 unchanged; words3 has exactly the 35 keys and ui the 10 new ids; the parts on the `/passage` checker; `s522_524.test.mts` with CLIPS=1; rebuild the listening page, the mic test page and the learning card page (stage 4).

---

# Batch B, World: Heart of the Rift

**Wait for Claude before you run this batch.** You picked a new look for the last boss, the Rift Behemoth (Dec 29). Make that picture first ([art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), piece W8-L5-E), sync, and tell Claude. Claude checks it, puts its file name in S-526 and says go. Then: run S-526, S-527 and S-528, then sync. Run S-529, then sync.

## S-526: Photon Fortress, Rift Champion and the Heart of the Rift

Status: WAIT. Do not run yet: it needs the Rift Behemoth picture (W8-L5-E), and Claude puts the file name in
Prewritten code: yes, [studio-code/S-526](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-526)
Goes with: W8-L5 stage 5 (Build B, World). First in the batch. S-524 must be built. No sync.

Why: The last tower, the last new creature and the last boss, with your three pictures.

PASTE INTO AI STUDIO:

```
Task S-526: Photon Fortress, Rift Champion and the Heart of the Rift. Do only this task. S-524 must already be built.

This is prewritten code: copy studio-code/S-526 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/data/loadoutGroups.ts, src/balance/sim.ts, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-526.patch.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Photon Fortress loads for about eight seconds, then one wide blast of light lands on the leader, on the ground or in the air. No coat and no shell takes anything off it. From a spot near the middle it reaches the whole road. It can not aim at a hidden creature. No limit on how many. Both specialties, Dawn Fortress and Final Light, are open from the start. (Mr. Scott and Claude, Dec 28, S-526)
- The Rift Champion walks in a thick coat and a shell. Zaps, beams and blasts of light go past the shell. (Claude, Dec 28, S-526)
- The Heart of the Rift is the last boss, with 6,000 health. It looks like the Rift Behemoth: a colossal four-legged beast of black crystal with horns, a mane of crystal blades and one bright crack down its chest, drawn taller than any other boss. (Mr. Scott, Dec 29) When it falls under two thirds and again under one third of its health, one champion steps out of the west rift and one out of the east rift. No tower can hold it in place. (Mr. Scott, Dec 28, S-526)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-526: Photon Fortress, Rift Champion and the Heart of the Rift, with their three pictures (studio-code/S-526)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Blackout Hollow and Keeper Throne: they look and play as before. The new tower shows after S-527.
3. Do not sync yet. Run S-527.

Claude tests after: Studio equals studio-code/S-526; `s526_528.test.mts` after S-528; `w8l5_world_play.py` parts f, h, m and r at both sizes.

---

## S-527: Heart of the Rift map, waves and health

Status: WAIT (runs after S-526)
Prewritten code: yes, [studio-code/S-527](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-527)
Goes with: W8-L5 stage 5 (Build B, World). Run after S-526. No sync.

Why: Your painted map with its tower ground, seven waves, the health the smart plans set, and two rifts that take turns.

PASTE INTO AI STUDIO:

```
Task S-527: Heart of the Rift map, waves and health. Do only this task. S-526 must already be built.

This is prewritten code: copy studio-code/S-527 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-527.patch.
Leave alone: every other file. The Heart of the Rift painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Heart of the Rift has two rifts, west and east. Their roads meet at the top and become one last road around a deep pit. No tower stands on the pit. Waves 1 to 5 come from one rift each, and the scout report says which. The Heart comes up out of the pit in the Final Wave. (Mr. Scott and Claude, Dec 28, S-527)
- Before a wave both rifts look the same, so only the scout report tells which one is next. In the wave the open rift glows, and the label says which one is open. (Mr. Scott and Claude, Dec 29, S-527)
- Heart of the Rift health: Easy 0.22 with its own smaller waves, Normal 0.32, Hard 0.42, Expert 0.45 with 10% more creatures; 940 start crystals. The Chrono Tower does two fifths of its harm here, and the Gamma Ray's glow does half. (Claude, Dec 28, smart plans on the traced map, S-527)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-527: Heart of the Rift map, waves and health (studio-code/S-527)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Heart of the Rift: your own map, two dim rifts, a soft light in the pit, and the label "The rifts · quiet".
3. Start Wave 1: the west rift glows and the label says "The west rift is open". In Wave 2 the east rift glows.
4. Try to place a tower on the pit: the game says "No tower can stand on the pit".
5. Do not sync yet. Run S-528.

Claude tests after: Studio equals studio-code/S-527; `built_vs_draft.mts` 0 different; `engine_grid.py` 0 differ; `w8l5_world_play.py` parts a, e, g and v, also at 1366 x 650 and 1093 x 500; `realgame.py` on Normal and Hard.

---

## S-528: Heart of the Rift scout reports

Status: WAIT (runs after S-527)
Prewritten code: yes, [studio-code/S-528](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-528)
Goes with: W8-L5 stage 5 (Build B, World). Run after S-527. **Sync now.**

Why: The scout report tells which rift is next, so a student who reads it can build on the right side in time.

PASTE INTO AI STUDIO:

```
Task S-528: Heart of the Rift scout reports. Do only this task. S-527 must already be built.

This is prewritten code: copy studio-code/S-528 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-528.patch or s526_528.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-528: Heart of the Rift scout reports (studio-code/S-528)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Heart of the Rift to Wave 2: a scout report opens that starts "The west rift is dark now" and asks which rift is next.
3. **Sync now.** Then run S-529.

Claude tests after: Studio equals studio-code/S-528; `s526_528.test.mts` 7 of 7; `tools/studio-tests/w8l5/world_all.sh` at both sizes.

---

## S-529: Heart of the Rift looks

Status: WAIT (runs after S-528)
Prewritten code: no (look only)
Goes with: W8-L5 stage 5 (Build B, World). Run after S-528 is synced. **Sync now.**

Why: Claude's code draws a plain ball and ring, gives the two new creatures the walks of older ones, and lets the great beast fall in two flat halves. This is the last boss of the game. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-529: Heart of the Rift looks. Do only this task. S-528 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-526 look" and "S-527 look".
1. The Heart of the Rift. It is a colossal four-legged beast of black crystal with great horns, a mane of long crystal blades and one bright crack from its brow down its chest. Slow, heavy, proud steps: a front leg and the back leg across from it move together, the shoulders roll, and the body settles with weight after each step. The head stays high and turns a little as it walks. The blades of the mane shift a little, a moment after each step, and the loose shards drift. The tail sways slowly. The light in the crack is steady at full health and a little wider under two thirds and under one third of its health: a slow change, once each time. When it first shows, it climbs up out of the pit over about 1 second, from behind the pit's front edge: horns and mane first, then its front claws on the rim. It must never be mixed up with the Void Hulk, which walks on this level too: keep it much taller, with only the one crack.
2. The call. When the Heart calls for help, one thin pale violet line of light runs from the Heart to each side rift and fades once in 0.5 seconds. Keep the words "IT CALLS FOR HELP!" and "CHAMPION!".
3. The fall of the Heart. It stops and raises its head. The crack opens from its brow down through its chest, the light in it fades to nothing, its front legs fold, and the whole beast comes apart like dark glass: the mane first, then the body, into large dull black shards that sink and fade over about 1.8 seconds. Then the light in the pit goes out for the rest of the battle. This is the end of the whole story: calm and big, with no flash, no white screen, no bright burst and no shaking screen. Keep the words "THE HEART BREAKS!".
4. The Rift Champion. A broad fighter in dark violet plates with a plain crowned helm, a round shield and a staff. A proud, steady march: a firm step, the staff touches the ground with every second step, the shield stays in front. When a shot is cut by its shell, the shield edge shines softly once. A fallen champion sinks to one knee, leans on its staff, and its plates come apart into a few dull pieces that fade over about 0.7 seconds.
5. The Photon Fortress. While it loads, its lamp grows slowly brighter, once, so a student can see when the next shot is near; it is dark again after the shot. Keep the dark shade over the glass: without it the change can not be seen. The shot is a round ball of pale gold light with a dark edge, in a high calm arc, with a soft shadow where it will land. Where it lands, one wide soft pale gold ring opens to the exact edge of the blast and fades once in 0.8 seconds, with a light wash inside. Keep the dark brown edge under the ring: without it students can not see pale gold on the pale road. Dawn Fortress (specialty A): a larger ball and ring. Final Light (specialty B): a smaller, denser ball and a tight ring.
6. The rifts and the pit. The two rifts must look the same before a wave, and dim. The open rift is clearly brighter. The light in the pit swells slowly, no faster than once in 2.6 seconds. Keep the label and its words.
No flashing: nothing may blink, flash the screen, or brighten and fade fast. Follow the calm motion setting (this.isCalmMotion()): a still ring, no glow that grows, no sway, a steady light in the pit, and creatures that fade in place when they fall. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing of a shot, target, health, number, creature, wave, sound or word. Do not change when the Heart calls or which rifts the champions come from. Do not change riftIsOpen. Do not move the Rift Anchor badge or the rift label. Do not change the four pictures. Do not change src/components/StoryCard.tsx. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-529: Heart of the Rift looks (the Heart, its call and its fall, Rift Champion, Photon Fortress, rifts and pit)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Heart feels heavy and huge, and its fall feels like the end of the game. No flash anywhere.
3. You can see the Photon Fortress load, and you can see its gold ring on the pale road.
4. Before a wave you can not tell from the picture which rift is next.
5. **Sync now.** Then tell Claude (stage 6).

Claude tests after: only the two files changed; every number the same (`built_vs_draft.mts`, `s526_528.test.mts`); `w8l5_world_play.py` all parts at both sizes; a looks test for the load, the rings, the fall and calm motion; drawing cost.

---

# Batch C, Fixes and balance: Heart of the Rift

Claude adds the re-records and fixes here after your listening list and the stage 6 test. One balance step is written ahead and waits.

## S-530: Heart of the Rift Hard health 0.42 to 0.40

Status: ON HOLD. Run it only if you find Hard too hard and Claude says so
Prewritten code: yes, [studio-code/S-530](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-530)
Goes with: W8-L5 stage 7 (Build C). S-528 must be built.

Why: 0.42 is the number the rule for strong players picks. 0.40 is the next step down, just past the edge of that rule.

PASTE INTO AI STUDIO:

```
Task S-530: Heart of the Rift Hard health 0.42 to 0.40. Do only this task. S-528 must already be built.

This is prewritten code: copy studio-code/S-530 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use the .edits.txt file with the same name.
Do not copy S-530.patch.
Leave alone: every other file and every other number.

In "Mr. Scott's decisions" in BUILD.md, in the line that starts "Heart of the Rift health:", change "Hard 0.42" to "Hard 0.40".

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-530: Heart of the Rift Hard health 0.42 to 0.40 (studio-code/S-530)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Heart of the Rift on Hard feels hard and fair.

Claude tests after: Studio equals studio-code/S-530; smart plans on Hard; no other level moved.

---

# Older prompts: optional or on hold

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
