# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting (Dec 26): World 8 Level 2, Null Field, in three batches.** Run them in number order.

| Batch | Prompts | Sync |
|---|---|---|
| A, Words | S-465, S-466, S-467, S-468 | after S-467 and after S-468 |
| B, World (after Claude has the listening page ready and you have listened) | S-469, S-470, S-471, S-472 | after S-471 and after S-472 |
| C, Fixes | S-473, plus whatever Claude's test of batch B finds | once, at the end |

S-447 to S-464 are built and tested. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

## S-465: Greek word parts: tiles, rule cards and the mic

Status: ready
Prewritten code: yes, [studio-code/S-465](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-465)
Goes with: W8-L2 stage 3 (Build A, Words). First in the batch. No sync.

Why: Null Field teaches Greek word parts. The tiles, the rule cards and the mic need to know them. The strong beat moves in these words, and the mic must not punish that.

PASTE INTO AI STUDIO:

```
Task S-465: Greek word parts: tiles, rule cards and the mic. Do only this task.

This is prewritten code: copy studio-code/S-465 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/greekWords.ts: a new file. Copy it whole.
- src/components/BattleHUD.tsx, src/components/RuneForgePanel.tsx, src/lib/audio.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-465.patch.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 words built from Greek parts split at the parts (tele | scope, bio | lo | gy, cen | ti | meter). A part tile plays its clear form; a tap on the word plays the word as it is said. (Claude, Dec 26, S-465)
- On the mic a Greek word as said is right. Read part by part with the strong beat in the wrong place, or without its first part (scope for telescope), it opens the Sound check. Another word part (geology for biology) is a miss. (Claude, Dec 26, S-465)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-465: Greek word parts: tiles, rule cards and the mic (studio-code/S-465)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows yet. Open Rift Edge and read one word: tiles, choices and the mic work as before.
3. Do not sync yet. Run S-466.

Claude tests after: Studio equals studio-code/S-465; s465_466.test.mts after S-466; the mic replay gives the same answer on all saved readings.

---

## S-466: Null Field words, locks, battle orders and phrases

Status: ready
Prewritten code: yes, [studio-code/S-466](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-466)
Goes with: W8-L2 stage 3 (Build A, Words). Run after S-465. No sync.

Why: The second World 8 level: its words, four locks, scene captions, 48 battle orders and 16 phrases.

PASTE INTO AI STUDIO:

```
Task S-466: Null Field words, locks, battle orders and phrases. Do only this task. S-465 must already be built.

This is prewritten code: copy studio-code/S-466 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/data/phrases.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-466.patch or s465_466.test.mts.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Null Field is World 8 Level 2, with 64 real words and 12 made-up words from Claude's list only. Made-up words are tap only. Four Rift Locks: tele- and auto-, photo- and micro-, bio- and geo-, graph and -meter. (Claude, Dec 26, S-466)
- Null Field cards say "the photon mast" for the Photon Spire and "the glass knight" for the Mirror Knight, because spire and mirror can not be read yet. (Mr. Scott and Claude, Dec 26, S-466)
- Phrase cards stay at 3 to 5 words on Null Field. (Mr. Scott, Dec 26, S-466)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-466: Null Field words, locks, battle orders and phrases (studio-code/S-466)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 8 on the title screen shows a second level, Null Field.
3. Open Null Field. It borrows the Rift Edge map for now. The words start with tele, auto, photo, micro, bio, geo or graph, or end with graph or meter.
4. Miss a word on purpose: a rule card opens. It has no recorded voice yet.
5. Do not sync yet. Run S-467.

Claude tests after: Studio equals studio-code/S-466; s465_466.test.mts 13 of 13; `w8l2_words_play.py` cards, tap and mic at both sizes.

---

## S-467: Null Field clips 1: words, made-up words, word parts and eight rule lines

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L2 stage 3 (Build A, Words). Run after S-466. **Sync now.** Uses voice credits.

Why: The new words, tiles and rule cards need the recorded voice.

PASTE INTO AI STUDIO:

```
Task S-467: record 98 new clips into words2 and 8 rule lines into ui. Audio only: change no code. Do only this task. S-466 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and older rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has (1261 is expected).
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w8l2-word-ipa.json in the rift-runners repo (98 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these. Capital letters mark the loud part:
   - by-OL-uh-jee, jee-OL-uh-jee, ih-KOL-uh-jee, tek-NOL-uh-jee. by-OG-ruh-fee, jee-OG-ruh-fee, fuh-TOG-ruh-fee. jee-OM-uh-tree. aw-tuh-by-OG-ruh-fee.
   - TELL-uh-graff and FOE-tuh-graff are loud at the start. foe-tuh-GRAFF-ik and aw-tuh-MAT-ik are loud in the middle.
   - thur-MOM-uh-ter, spuh-DOM-uh-ter, kuh-LOM-uh-ter, dy-AM-uh-ter, puh-RIM-uh-ter. SEN-tuh-mee-ter and MIL-uh-mee-ter are loud at the start.
   - technology and biochemist have a k sound for ch: by-oh-KEM-ist. microchip has the ch of "chip". Every ph is an f sound.
   - microbe is MY-crobe, two beats. biomass is BY-oh-mass. bionic is by-ON-ik.
   - The 23 keys that start with syl: are word parts alone, short and clear. The "say" line shows the sound. No word before or after them. For syl:gra, syl:ti_soft, syl:li_soft and syl:si_soft the vowel is a very short "uh". If one of these four still fails after 5 tries, leave it out: Claude will cut it from a clip the game already has.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | teleflimp | tell-uh-FLIMP | TELL-uh as in "telephone", then FLIMP: IMP as in "limp" /tɛləˈflɪmp/ | geoflimp, flimp alone, teleflip |
   | autoblap | aw-toe-BLAP | AW-toe as in "auto", then BLAP: rhymes with "clap" /ɔtoʊˈblæp/ | blap alone, photoblap |
   | televump | tell-uh-VUMP | TELL-uh as in "telephone", then VUMP: UMP as in "jump" /tɛləˈvʌmp/ | biovump, vump alone |
   | photoshog | foe-toe-SHOG | FOE-toe as in "photo", then SHOG: rhymes with "dog" /foʊtoʊˈʃɑg/ | shog alone, photozump, a p sound at the start |
   | microplish | my-crow-PLISH | MY-crow as in "microchip", then PLISH: rhymes with "wish" /maɪkɹoʊˈplɪʃ/ | plish alone, bioplish |
   | photozump | foe-toe-ZUMP | FOE-toe as in "photo", then ZUMP: UMP as in "jump" /foʊtoʊˈzʌmp/ | zump alone, photoshog |
   | bioclug | by-oh-CLUG | BY-oh as in "biomass", then CLUG: rhymes with "plug" /baɪoʊˈklʌg/ | clug alone, biovump |
   | geoflimp | jee-oh-FLIMP | JEE-oh as in "geothermal", then FLIMP: IMP as in "limp" /dʒioʊˈflɪmp/ | teleflimp, flimp alone, a hard g |
   | biovump | by-oh-VUMP | BY-oh as in "biomass", then VUMP: UMP as in "jump" /baɪoʊˈvʌmp/ | televump, vump alone |
   | blapgraph | BLAP-graff | BLAP: rhymes with "clap", loud, then GRAFF as in "telegraph" /ˈblæpgɹæf/ | zumpgraph, graph alone |
   | clugmeter | CLUG-mee-ter | CLUG: rhymes with "plug", loud, then MEE-ter /ˈklʌgmitɚ/ | meter alone, clugometer |
   | zumpgraph | ZUMP-graff | ZUMP: UMP as in "jump", loud, then GRAFF as in "telegraph" /ˈzʌmpgɹæf/ | blapgraph, graph alone |
2. The blind check must match the "ipa" part by part: the same vowels, the same loud part, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Length check, before packing: a one-word clip must be shorter than 2.2 seconds after cleaning. Throw away a longer take, or a take with any extra words.
4. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
5. Rule clips, 8, recorded and packed into public/assets/audio/ui/sprite.mp3 and its manifest like the other rule clips. The text to say is below. Say each word part as it sounds in a word, never the letter names, unless the note says so.
   rule.tele_auto.v1: "Tele means far: telephone, telescope. Auto means self: automatic, autograph." (tele is TELL-uh, auto is AW-toe)
   rule.photo_micro.v1: "Photo means light: photograph, photon. Micro means tiny: microscope, microchip."
   rule.bio_geo.v1: "Bio means life: biology, biography. Geo means earth: geology, geography." (bio is BY-oh, geo is JEE-oh)
   rule.graph_meter.v1: "Graph means write or draw: telegraph, photograph. Meter means measure: thermometer, speedometer."
   rule.ology.v1: "Ology means the study of: biology, ecology." (ology is OL-uh-jee)
   rule.ph_f.v1: "P H says fff: photo, graph, phone." (say the letter names P and H, then the f sound, never "eff")
   rule.strong_beat.v1: "The strong beat can move in a long word: photograph, photography." (FOE-tuh-graff, then fuh-TOG-ruh-fee)
   rule.ch_k.v1: "C H can say kuh in Greek words: technology, chemist." (say the letter names C and H, then a short k sound)
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 98 more "en" clips than before you started (1359). None of the 98 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-468 records.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-467: Null Field clips 1: words, made-up words, word parts and eight rule lines (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 98 more clips (1359) and words/ is closed. If it left any clip out, tell Claude which ones.
2. In Null Field, tap a word: you hear the recorded voice. Miss a word on purpose: its rule card plays a recorded line.
3. **Sync now.** Then run S-468.

Claude tests after: `clip_scan.py --hear` against the build before; words2 gains exactly the 98 keys at its end; ui gains the 8 rule ids; words/ unchanged; check:audio.

---

## S-468: Null Field clips 2: tap choices, card words and phrases

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L2 stage 3 (Build A, Words). Run after S-467 is synced. **Sync now.** Uses voice credits.

Why: Students hear each tap choice, each word on a card, and the three phrases on a phrase card.

PASTE INTO AI STUDIO:

```
Task S-468: record 82 new clips into words2. Audio only: change no code. Do only this task. S-467 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has.
Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. There are three lists in the rift-runners repo: docs/drafts/w8l2-choice-ipa.json (7 keys), docs/drafts/w8l2-card-ipa.json (27 keys) and docs/drafts/w8l2-phrase-ipa.json (48 keys). Record every key in the three files except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Watch these:
   - record is the thing you keep: REK-erd, loud at the start. In "autograph the last scout record" it is the same.
   - chemist and technical have a k sound for ch. phone and photos start with an f sound.
   - photons is FOE-tonz. diversity is dy-VUR-suh-tee. said rhymes with "red". lens ends in a z sound.
2. The 48 phrases. The key is the whole phrase with its spaces, all lower case, for example "a telescope on the wall". One clip for each phrase.
   - Say each one as one smooth group, the way a person would say it. Normal speed, no pause between words, every word clear.
   - Do not make any word louder than the others. Two of the three phrases on a card differ by one word, and the voice must not give the answer away.
   - a is said "uh" and the is said "thuh". close in "up close" ends in a clear s. wind is the wind that blows.
   - The blind check must hear every word of the phrase, in order, with none missing or changed.
3. The blind check for the single words must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
4. Length check, before packing: a one-word clip must be shorter than 2.2 seconds and a phrase clip shorter than 4 seconds after cleaning. Throw away a longer take, or a take with any extra words.
5. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 82 more "en" clips than before you started (1441 when S-467 left none out). None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-467 left out.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-468: Null Field clips 2: tap choices, card words and phrases (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 82 more clips. If it left any clip out, tell Claude which ones.
2. On a phrase card in Null Field, tap 1, 2 and 3: each plays a whole phrase in one smooth voice.
3. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: `clip_scan.py --hear`; words2 gains exactly the 82 keys, nothing else moved; s465_466.test.mts with CLIPS=1; rebuild the listening page, the mic test page and the learning card page (stage 4).

---

## S-469: Photon Spire, Null Swarm and Mirror Knight

Status: ready
Prewritten code: yes, [studio-code/S-469](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-469)
Goes with: W8-L2 stage 5 (Build B, World). First in the batch. S-466 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-469: Photon Spire, Null Swarm and Mirror Knight. Do only this task. S-466 must already be built.

This is prewritten code: copy studio-code/S-469 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/data/loadoutGroups.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-469.patch.
The three pictures are already in src/assets/images and the code points at them. Do not change them.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Photon Spire sends a chain of light from creature to creature, on the ground and in the air. No coat, shell or shield takes anything off it, and zap proof creatures do not stop it. No limit on how many. Both of its specialties, Photon Web and Photon Arc, are open from the start. (Mr. Scott and Claude, Dec 26, S-469)
- The Null Swarm can not be hurt by zaps. It is small, fast and walks in a tight pack. (Mr. Scott and Claude, Dec 26, S-469)
- The Mirror Knight can not be hurt by light beams, and its shield cuts what hits it from the front. It walks slowly. (Mr. Scott and Claude, Dec 26, S-469)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-469: Photon Spire, Null Swarm and Mirror Knight (studio-code/S-469)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-470.

Claude tests after: Studio equals studio-code/S-469; s469_471.test.mts after S-471; saved plans of the older levels 0 moved.

---

## S-470: Null Field map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-470](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-470)
Goes with: W8-L2 stage 5 (Build B, World). Run after S-469. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-470: Null Field map, waves and health. Do only this task. S-469 must already be built.

This is prewritten code: copy studio-code/S-470 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/balance/sim.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-470.patch.
Leave alone: every other file. The Null Field painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Null Field has one rift and one road that crosses itself once, flat, with no bridge. A road trap on the crossing hurts creatures both times they pass. No tower stands on the black glass. (Mr. Scott and Claude, Dec 26, S-470)
- Null Field health: Easy 0.16 with its own smaller waves, Normal 0.40, Hard 0.52, Expert 0.56 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here, and the Gamma Ray's glow does half. (Claude, Dec 26, smart plans on the traced map, S-470)
- On Null Field the Rift label sits on the rock beside the rift, and the Rift Anchor badge under the lamp. (Claude, Dec 26, S-470)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-470: Null Field map, waves and health (studio-code/S-470)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Null Field: your own map, one purple rift, one pale road that crosses itself, and the black glass at the top.
3. Tap Spike Pit, then the middle of the crossing: it can be built there.
4. Try to place a tower on the black glass: the game says "No tower can stand on the null glass".
5. Do not sync yet. Run S-471.

Claude tests after: Studio equals studio-code/S-470; `built_vs_draft.mts` 0 different; `w8l2_world_play.py` parts a and b; `later_pass.mts`; both labels at 1366 x 650 and 1093 x 500.

---

## S-471: Null Field scout reports

Status: ready
Prewritten code: yes, [studio-code/S-471](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-471)
Goes with: W8-L2 stage 5 (Build B, World). Run after S-470. **Sync now.**

Why: Scout reports for Null Field. Each question asks the student to work something out from the clues.

PASTE INTO AI STUDIO:

```
Task S-471: Null Field scout reports. Do only this task. S-470 must already be built.

This is prewritten code: copy studio-code/S-471 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-471.patch or s469_471.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- On a level with seven waves a scout report opens before Waves 2, 4 and 6, and battle orders open before Waves 3, 5 and 7. Claude puts the reports that matter most on Waves 2, 4 and 6. (Claude, Dec 26, S-471)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-471: Null Field scout reports (studio-code/S-471)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Null Field to Wave 2: a scout report opens and asks "What can you tell about darts and a glass knight? Darts are ... on it."
3. **Sync now.** Then run S-472.

Claude tests after: Studio equals studio-code/S-471; s469_471.test.mts 9 of 9; `w8l2_world_play.py` a, b and c at both sizes.

---

## S-472: Null Field looks

Status: ready
Prewritten code: no (look only)
Goes with: W8-L2 stage 5 (Build B, World). Run after S-471 is synced. **Sync now.**

Why: Claude's code draws a plain thin line and gives the two creatures the walks of older ones. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-472: Null Field looks. Do only this task. S-471 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The Photon Spire's places to restyle are marked "S-469 look".
1. The Photon Spire's chain. A thin line of pale gold light from the star at the top of the spire to the first creature, then on to the next ones, with a soft edge and a small soft dot where it lands on each creature. The whole line fades once over about a quarter of a second. Photon Web (specialty A): thinner lines, because it reaches 6 creatures. Photon Arc (specialty B): one slightly thicker line. No flash, no white screen, no shaking screen.
2. The Null Swarm. A small dark cloud of shards that moves fast, close to the ground. The shards drift a little inside the cloud. It must stay easy to see on the grey brown rock and on the pale road, with 14 of them close together. Keep it at its present size.
3. The Mirror Knight. A slow, stiff, upright walk with its shield held in front. When its shield cuts a hit, it uses the Obsidian Knight's shield shimmer, no brighter. Keep it at its present size.
4. How they fall. The Null Swarm comes apart into a few dark shards that fade. The Mirror Knight sinks to one knee and its plates crumble over about 0.6 seconds. Both soft, no bright flash.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): plain thin lines with no fade, a still cloud, no sway and no shimmer. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change how often the "No effect" mark shows. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-472: Null Field looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Photon Spire on Null Field: the light runs from creature to creature, fades softly, and nothing flashes.
3. The swarm is easy to see and the knight looks slow and heavy.
4. You like how it looks. If one thing is off, tell AI Studio directly.
5. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the chain and both falls; calm motion; drawing cost with a full swarm; both labels where S-470 put them.

---

## S-473: Start fresh on this device (Builder Mode)

Status: ready
Prewritten code: yes, [studio-code/S-473](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-473)
Goes with: W8-L2 stage 7 (Build C). Mr. Scott's decision, Dec 26 (his play-through as a new student). It can run any time after S-466. One sync with the rest of its batch.

Why: You want to play the whole game as a new student with a code. A web page can not clear your browser history, so this clears everything the game saved.

PASTE INTO AI STUDIO:

```
Task S-473: Start fresh on this device (Builder Mode). Do only this task.

This is prewritten code: copy studio-code/S-473 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/startFresh.ts: a new file. Copy it whole.
- src/components/StartFreshPanel.tsx: a new file. Copy it whole.
- src/components/SettingsModal.tsx: use the .edits.txt file with the same name.
Do not copy S-473.patch.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Builder Mode has a "Start fresh on this device" button. After a confirm step it erases everything the game saved in this browser and opens the title screen the way a new student sees it. Never in Teacher Mode or on a student screen. (Mr. Scott, Dec 26, S-473)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-473: Start fresh on this device (Builder Mode) (studio-code/S-473)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Settings, Teacher Tools, Builder Mode: a "Start fresh on this device" box sits above the difficulty dials. Teacher Mode does not show it.
3. Press Start fresh, then Keep everything: nothing changes.
4. Only when you are ready to lose the saves on that computer: press Start fresh, then Erase and start fresh. The game opens as if it had never been played.

Claude tests after: Studio equals studio-code/S-473; `s473_play.py` at both sizes.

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
