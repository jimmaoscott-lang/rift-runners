# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

## W7-L4 Shifting Sands: the Words batch and the World batch (stage 2, Dec 24)

Run one prompt at a time, in this order. The code was tested on Studio 1e670fa, alone and together with S-404, S-412, S-413 and S-414.

**Words batch**
1. **S-415** (tiles, eight rule cards, mic rule). No sync.
2. **S-416** (the level, its words, locks and battle orders). S-413 must be in first. No sync.
3. **S-417** (89 word clips and 8 rule lines). **Sync now.**
4. **S-418** (63 clips: tap choices, base words, card words). **Sync now.**

**World batch** (needs S-416 and the three pictures W7-L4-B, C and D from the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md). It does not wait for the clips)
1. **S-420** (Ion Beam, Sand Wraith, Shadow Twin). No sync.
2. **S-421** (map, waves and health). No sync.
3. **S-422** (scout reports). **Sync now.**
4. **S-423** (how the beam, the wraith and the twin look). **Sync now.**

Then tell Claude for the stage 6 test. The third batch (Build C, fixes and balance) is written after that test. There is no S-419.

---

## S-415: longer endings and roots: tiles, eight rule cards and the mic rule

Status: ready
Prewritten code: yes, [studio-code/S-415](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-415)
Goes with: W7-L4 stage 3 (Build A, Words). First in the batch. S-406 must be built (it is). No sync.

Why: Shifting Sands teaches -tion, -sion, -ture, -able, -ible and eight Latin roots. The tiles, the rule cards and the mic need to know them.

PASTE INTO AI STUDIO:

```
Task S-415: longer endings and roots. Do only this task. S-406 must already be built: if src/lib/speech.ts has no function named clearSoundDoubt, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-415 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/partWords.ts: a new file. Copy partWords.ts there, whole.
- src/components/BattleHUD.tsx, src/components/RuneForgePanel.tsx, src/lib/audio.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-415.patch or s415.test.mts.
Leave alone: every other file. Speech checking, tiles, tap choices and cards of every older level must work as before. Do not change voice fits or save data.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 words may end in -tion, -sion, -ture, -able or -ible, or hold a root (port, struct, ject, rupt, spect, dict, tract, form). The ending is always one tile and plays the ending; a root is one tile and plays the root. The rest of the word is split into its beats (in, spec, tion). (Claude, Dec 24, S-415)
- Eight new rule cards: -tion and -sion, -ture, -able and -ible, what a root is, and four cards with two roots each. A root word shows the card that says what a root is once, then the card for its own root. (Claude, Dec 24, S-415)
- When the mic hears the first part of a Shifting Sands word clearly and no ending (inspect for inspection), the Forge asks a Sound check and does not count a miss. Another ending (reader for readable) is a miss. (Claude, Dec 24, S-415)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-415: longer endings and roots (studio-code/S-415)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports one new file and every edit found.
2. Nothing new shows yet. Open Gilded Crypt and read one word: tiles, choices and the mic work as before.
3. Do not sync yet. Run S-416.

Claude tests after: Studio equals studio-code/S-415; s415.test.mts 6 of 6; `mic_same.mts` 0 different on 7,792 saved lines.

---

## S-416: Shifting Sands words, locks and battle orders

Status: ready
Prewritten code: yes, [studio-code/S-416](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-416)
Goes with: W7-L4 stage 3 (Build A, Words). Run after S-415. S-413 must be built before it. No sync.

Why: The fourth World 7 level: its words, four locks, scene captions and 48 battle orders.

PASTE INTO AI STUDIO:

```
Task S-416: Shifting Sands words, locks and battle orders. Do only this task. S-415 and S-413 must already be built: if src/data/partWords.ts or src/data/battleOrderCheckFixes.ts is missing, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-416 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-416.patch or s416.test.mts.
Leave alone: every other file. Every older level must stay as it is. The Shifting Sands painting is already in src/assets/images; do not change it.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 Level 4 is Shifting Sands, with 64 real words and 12 made-up words from Claude's list only, and four Rift Locks: -tion with -sion, -ture, -able with -ible, and roots. (Claude, Dec 24, S-416)
- Shifting Sands cards call the Ion Beam "the ion beam", the Sand Wraith "the sand wraith" or "the wraith", what the beam does to it "solid", the Shadow Twin "the shadow twin" or "the twin", and the level "the vault". (Claude, Dec 24, S-416)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-416: Shifting Sands words, locks and battle orders (studio-code/S-416)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title page shows World 7 with Level 4, Shifting Sands. It looks like Gilded Crypt until S-421. That is fine.
3. Start it: the four locks say -tion, -sion, then -ture, then -able, -ible, then roots.
4. Miss a word on purpose: its card opens.
5. Do not sync yet. Some words use the robot voice until S-417 and S-418.

Claude tests after: Studio equals studio-code/S-416; s416.test.mts 5 of 5; `tools/studio-tests/w7l4/w7l4_words_play.py` 31 of 31 at both sizes.

---

## S-417: Shifting Sands clips: words, made-up words, twenty word parts and eight rule lines

Status: ready
Prewritten code: no (audio only)
Goes with: W7-L4 stage 3 (Build A, Words). Run after S-416. **Sync now.** Uses voice credits.

Why: Every word and made-up word needs a recorded voice, plus the lines on the eight new rule cards.

PASTE INTO AI STUDIO:

```
Task S-417: record 89 new clips into words2 and 8 rule lines into ui. Audio only: change no code. Do only this task. S-416 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio and UI sounds.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has (893, or 915 when S-407 is done).
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l4-word-ipa.json in the rift-runners repo: 89 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these:
   - The ending must be heard clearly at the end of every word. Never drop it.
   - tension, expansion and extension end in SHUN. invasion, explosion and version end in ZHUN, with the buzzing sound in the middle of "measure".
   - picture is PIK-cher, with a clear k. Never "pitcher". capture keeps its p, structure its k (never "stricture"), fracture its k.
   - readable is REE-duh-bul. washable, fixable and portable have three beats; the ending is quick, never "able" as in "I am able".
   - export is EKS-port, loud at the start. perform is per-FORM, never "preform". contradict is kahn-truh-DIKT.
   - The 20 keys that start with syl: are word parts alone, short and clear. The "say" line shows the sound. No word before or after them. syl:fea is "fee". syl:ni is "nih", never "nye". syl:able is "uh-bul", never "able".
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. Capital letters mark the loud part.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | zumption | ZUMP-shun | ZUMP, then SHUN as at the end of "action": UMP as in "jump" /ˈzʌmpʃən/ | zumpture, zump alone, zamption |
   | zumpable | ZUMP-uh-bul | ZUMP, then UH-BUL as at the end of "readable": UMP as in "jump" /ˈzʌmpəbəl/ | zumption, zump alone |
   | zockture | ZOCK-cher | ZOCK, then CHER as at the end of "picture": ZOCK rhymes with "rock" /ˈzɑktʃɚ/ | zoction, zock alone, zacture |
   | zockable | ZOCK-uh-bul | ZOCK, then UH-BUL as at the end of "readable": ZOCK rhymes with "rock" /ˈzɑkəbəl/ | zocture, zock alone |
   | flimption | FLIMP-shun | FLIMP, then SHUN as at the end of "action": IMP as in "limp" /ˈflɪmpʃən/ | flimpture, flimp alone, flumption |
   | blaption | BLAP-shun | BLAP, then SHUN as at the end of "action": BLAP rhymes with "clap" /ˈblæpʃən/ | blapture, blap alone, bloption |
   | vumpture | VUMP-cher | VUMP, then CHER as at the end of "picture": UMP as in "jump" /ˈvʌmptʃɚ/ | vumption, vump alone, vampture |
   | shogture | SHOG-cher | SHOG, then CHER as at the end of "picture": SHOG rhymes with "dog" /ˈʃɑɡtʃɚ/ | shogment, shog alone |
   | plishible | PLISH-uh-bul | PLISH, then UH-BUL as at the end of "visible": PLISH rhymes with "wish" /ˈplɪʃəbəl/ | plishture, plish alone |
   | prestruct | pree-STRUCT | a long PREE, as in "prepaid", then STRUCT as in "construct" /pɹiˈstɹʌkt/ | construct, unstruct, struct alone |
   | misrupt | miss-RUPT | MISS as in "mistake", then RUPT as in "erupt" /mɪsˈɹʌpt/ | disrupt, erupt, rupt alone |
   | unject | un-JECT | UN as in "under", then JECT as in "reject" /ʌnˈdʒɛkt/ | inject, eject, ject alone |
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Rule clips, 8, recorded and packed into public/assets/audio/ui/sprite.mp3 and its manifest like the other rule clips. The text to say is below. Say each ending and root as it sounds in a word, never the letter names: -tion is "shun", -sion is "shun", -ture is "cher", -able and -ible are "uh-bul".
   rule.tion_sion.v1: "T, I, O, N says shun: action, station. S, I, O, N says shun or zhun: tension, invasion." (here only, say the four letter names)
   rule.ture.v1: "T, U, R, E says cher: picture, future." (here only, say the four letter names)
   rule.able.v1: "The endings -able and -ible mean can be: read, readable. You can see it, so it is visible."
   rule.roots.v1: "A root is the main part of a word. Find the root, then read the parts round it."
   rule.port_struct.v1: "Port means carry: a report carries news back. struct means build: construct."
   rule.ject_rupt.v1: "Ject means throw: reject, throw back. rupt means break: erupt, break out."
   rule.spect_dict.v1: "Spect means look: inspect, look into. dict means say: predict, say before."
   rule.tract_form.v1: "Tract means pull: subtract, pull away. form means shape: inform."
   In the root lines say each root as one clear beat: struct, jekt, rupt, spekt, dikt, trakt.
5. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 89 more "en" clips than before you started (982, or 1004 when S-407 is done). None of the 89 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-418 records.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-417: Shifting Sands clips: words, made-up words, twenty word parts and eight rule lines (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 89 more clips and words/ is closed. If it left any clip out, tell Claude which ones.
2. In Shifting Sands, tap a word: you hear the recorded voice. Miss a word on purpose: its rule card plays a recorded line.
3. **Sync now.** Then run S-418.

Claude tests after: words2 gains exactly the 89 keys at its end, nothing else moved; ui gains the 8 rule ids; words/ unchanged; check:audio.

---

## S-418: Shifting Sands clips: tap choices, base words and card words

Status: ready
Prewritten code: no (audio only)
Goes with: W7-L4 stage 3 (Build A, Words). Run after S-417. **Sync now.** Uses voice credits.

Why: Students hear each tap choice beside the real word, and can tap any word on a card.

PASTE INTO AI STUDIO:

```
Task S-418: record 63 new clips into words2. Audio only: change no code. Do only this task. S-417 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has.
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. There are two lists in the rift-runners repo: docs/drafts/w7l4-choice-ipa.json (44 keys) and docs/drafts/w7l4-card-ipa.json (19 keys). Record every key in both files except _note, using the key exactly as the clip name. If words2 already has the key twin (S-407 records it too), skip it. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these:
   - Tap choices differ from the real word only in one part, so every part must be clear.
   - contract is KAHN-tract, the paper. subject is SUB-ject, the school kind. Both are loud at the start. permit is per-MIT, loud at the end.
   - fusion ends in ZHUN. caption, fraction and nation end in SHUN.
   - create has two beats, kree-ATE. feat sounds the same as feet. ion is EYE-un.
   - sense and tense end in a clear s, never z. fears, cards, turns, stays and twins end in a z sound. wraiths is RAYTHS.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. Capital letters mark the loud part.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | flimpture | FLIMP-cher | FLIMP, then CHER as at the end of "picture": IMP as in "limp" /ˈflɪmptʃɚ/ | flimption, flimp alone |
   | blapture | BLAP-cher | BLAP, then CHER as at the end of "picture": BLAP rhymes with "clap" /ˈblæptʃɚ/ | blaption, blap alone |
   | vumption | VUMP-shun | VUMP, then SHUN as at the end of "action": UMP as in "jump" /ˈvʌmpʃən/ | vumpture, vump alone |
   | shogment | SHOG-ment | SHOG, then MENT as at the end of "shipment": SHOG rhymes with "dog" /ˈʃɑɡmənt/ | shogture, shog alone |
   | plishture | PLISH-cher | PLISH, then CHER as at the end of "picture": PLISH rhymes with "wish" /ˈplɪʃtʃɚ/ | plishible, plish alone |
   | preject | pree-JECT | a long PREE, as in "prepaid", then JECT as in "reject" /pɹiˈdʒɛkt/ | project, reject, unject |
   | unstruct | un-STRUCT | UN as in "under", then STRUCT as in "construct" /ʌnˈstɹʌkt/ | instruct, prestruct |
   | misject | miss-JECT | MISS as in "mistake", then JECT as in "reject" /mɪsˈdʒɛkt/ | eject, unject |
   | unrupt | un-RUPT | UN as in "under", then RUPT as in "erupt" /ʌnˈɹʌpt/ | erupt, misrupt |
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 63 more "en" clips than before you started (62 when twin was already there). None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-417 left out.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-418: Shifting Sands clips: tap choices, base words and card words (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 63 more clips (62 if S-407 was done first). If it left any clip out, tell Claude which ones.
2. In Shifting Sands, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
3. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: words2 gains exactly the new keys, nothing else moved; every card word has a clip (CLIPS=1 `w7l4_words_play.py`); rebuild the listening page and the learning card page (stage 4).

---

## S-420: Ion Beam, Sand Wraith and Shadow Twin

Status: ready
Prewritten code: yes, [studio-code/S-420](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-420)
Goes with: W7-L4 stage 5 (Build B, World). First in the batch. S-416 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-420: Ion Beam, Sand Wraith and Shadow Twin. Do only this task. S-416 must already be built.

This is prewritten code: copy studio-code/S-420 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/balance/bot.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-420.patch or s420_422.test.mts.
The pictures: after the edits, open src/game/sprites.ts. Three lines are marked "S-420 stand-in". In src/assets/images find the files whose names start with sprite_ion_beam_, sprite_sand_wraith_ and sprite_shadow_twin_, and point the lines ion, sandwraith and shadowtwin at them. That is the only change to the copied code you may make. If one of the three files is missing, leave its line as it is and tell Mr. Scott which one.
Leave alone: every other file. Do not change any picture. Every older level, tower and creature must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Only light (Laser Turret, Prism Tower, Orbital Laser, Ion Beam), Meteor and the Mega Rune Forge hurt a Sand Wraith. Other towers do not aim at it. An Ion Beam hit makes it solid for 3 seconds, and then every tower can hit it. (Mr. Scott and Claude, Dec 24, S-420)
- The Ion Beam holds one creature, on the ground or in the air, and gets stronger the longer it stays. The beam is steady and never blinks. Ion Spear is open now; Ion Storm opens in World 8. (Claude, Dec 24, S-420)
- The Shadow Twin is hidden until it is inside a ring of light, except on Easy. A beaten twin leaves two Glyph Wisps. (Claude, Dec 24, S-420)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-420: Ion Beam, Sand Wraith and Shadow Twin (studio-code/S-420)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio names the three picture files it used.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-421.

Claude tests after: Studio equals studio-code/S-420 except the three picture lines; s420_422.test.mts after S-422; golden plans 0 moved; check each sprite for gaps where the background was taken away.

---

## S-421: Shifting Sands map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-421](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-421)
Goes with: W7-L4 stage 5 (Build B, World). Run after S-420. No sync.

Why: The traced map with its fork, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-421: Shifting Sands map, waves and health. Do only this task. S-420 must already be built.

This is prewritten code: copy studio-code/S-421 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-421.patch.
Leave alone: every other file. The Shifting Sands painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Shifting Sands has one rift and one road that splits in two at the fork. No tower stands on the sand pit or the sunken floor. (Mr. Scott and Claude, Dec 24, S-421)
- Shifting Sands health: Easy 0.20, Normal 0.28, Hard 0.38, Expert 0.40 with 10% more creatures; 760 start crystals. Easy and Normal have their own wave lists. The Chrono Tower does two fifths of its harm here, as at Gilded Crypt. (Claude, Dec 24, smart plans on the traced map, S-421)
- On Shifting Sands the Rift Anchor badge sits to the left of the lamp post, as at Gilded Crypt. (Claude, Dec 24, S-421)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-421: Shifting Sands map, waves and health (studio-code/S-421)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Shifting Sands: one purple rift at the top left, one cream road that splits round a swirl of sand, and "Rift Anchor 20/20" beside the lamp post.
3. Try to place a tower on the sand pit: the game says "No tower can stand on the sand pit".
4. Start Wave 1: creatures take both roads after the fork.
5. Do not sync yet. Run S-422.

Claude tests after: Studio equals studio-code/S-421; `built_vs_draft.mts` 0 different; `tools/studio-tests/w7l4/w7l4_play.py`; the Anchor badge at 1366 x 650 and 1093 x 500.

---

## S-422: Shifting Sands scout reports

Status: ready
Prewritten code: yes, [studio-code/S-422](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-422)
Goes with: W7-L4 stage 5 (Build B, World). Run after S-421. **Sync now.**

Why: Six scout reports, each with a cause and effect question.

PASTE INTO AI STUDIO:

```
Task S-422: Shifting Sands scout reports. Do only this task. S-421 must already be built.

This is prewritten code: copy studio-code/S-422 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-422.patch.
Leave alone: every other file. Every older level's scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Shifting Sands scout reports ask about cause and effect, as at Gilded Crypt: why to plan for more beasts, what hurts a sand wraith, what the ion beam does to it, why one kind of cannon is not enough. (Claude, Dec 24, S-422)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-422: Shifting Sands scout reports (studio-code/S-422)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Shifting Sands to Wave 2: a scout report opens and asks "Why must you plan for more beasts than you see? A shadow twin ...".
3. **Sync now.** Then run S-423.

Claude tests after: Studio equals studio-code/S-422; s420_422.test.mts 8 of 8; w7l4_play.py 39 of 39 at both sizes.

---

## S-423: Shifting Sands looks

Status: ready
Prewritten code: no (look only)
Goes with: W7-L4 stage 5. Run after S-422 is synced. **Sync now.**

Why: Claude's code draws a plain beam and a plain see-through wraith. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-423: Shifting Sands looks. Do only this task. S-422 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-420 look".
1. The Ion Beam's beam (drawIonBeams). A smooth, steady violet-white beam from the smallest glass ring of the tower to the creature it holds. It starts thin and grows a little wider as beamStacks goes up, never more than twice as wide. Soft edges, no white flash, nothing that lights up the screen.
2. Ion Spear (specialty B). The same beam, a little thicker with a brighter core.
3. The Sand Wraith while it is sand. A little see-through, with a few loose grains of sand that trail behind it and fade in 0.6 seconds.
4. The Sand Wraith while it is solid. Plain and full, with a soft, steady violet-white edge. Use solidVis (0 to 1) to fade between the two looks. Keep the word "SOLID!".
5. The Sand Wraith's drift. Smooth and gliding, with no steps.
6. The Shadow Twin's run. Quick and low. When it breaks, a soft puff of dark smoke that fades in 0.5 seconds. Keep the word "SPLIT!".
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): no grains, no smoke and no drift; the beam and the solid edge still show, and stay steady. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, at most 4 grains on each wraith, and reuse offscreen pictures for the solid edge (getGammaGlowSprite shows how).
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change how faint a hidden Shadow Twin is. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-423: Shifting Sands looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Shifting Sands on Easy and build an Ion Beam: a steady violet-white beam stays on one creature. A Sand Wraith it hits turns plain and solid, then fades back to sand. Nothing flashes.
3. You like how it looks. If one thing is off, tell AI Studio directly.
4. **Sync now.** Then tell Claude.

Claude tests after: diff is drawing only; s420_422.test.mts; w7l4_play.py at both sizes, normal and calm motion; frames of the beam and the solid edge checked for flicker; drawing time.

---

## S-414: Rift Seal questions that need the passage (Dec 24, Test 184)

Status: **ready, on the wait list. It can run at any time, before or after the others**
Prewritten code: yes, [studio-code/S-414](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-414)
Goes with: nothing. It can share a sync with any other prompt.

Why: a student who taps Done without reading the Rift Seal can often pick the right words by common sense, or read the answer in the title at the top of the screen ("The Rift Froze"). The new choices all make sense, so the student has to have read the passage.

PASTE INTO AI STUDIO:

```
Task S-414: Rift Seal questions. Do only this task.

This is prewritten code: copy studio-code/S-414 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/riftSeal.ts: use riftSeal.ts.edits.txt (5 edits, in order; each FIND appears once).
Leave alone: every other file. Do not change any passage or title, the Rift Seal screen, its pay, how many right answers it needs, battle orders or any sound clip.

Must keep working: reading the Seal aloud, Show my score, Read it again, the tap path at every Seal length, tapping any word or choice to hear it, the Final Wave after the Seal, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Seal questions (Claude, Dec 24, S-414): all three choices fit the whole sentence, so a student has to read the passage. The answer is never in the title or in an earlier question, and "a" or "an" never gives it away. The questions are in src/data/riftSeal.ts. Do not change them without Claude.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-414: Rift Seal questions (studio-code/S-414)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 5 edits were found.
2. If you play a boss level (World 3 Level 6 is the shortest passage), read the Seal and tap "Read it, then tap Done". The first question at normal length is "The last troll fell at the ____." with gate, bridge and cliff.
3. Sync with your next batch, or now if this is the only prompt.

Claude tests after: `tools/studio-tests/s414/s414.test.mts` 7 of 7 and `s414_play.py` 168 of 168 at both sizes on the synced code.

---

## S-413: battle orders that need the whole sentence (Dec 24, Test 183)

Status: **ready, on the wait list. Run it before S-416**
Prewritten code: yes, [studio-code/S-413](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-413)
Goes with: nothing. It can share a sync with any other prompt.

Why: in some battle orders only one of the three choices fits the words right next to the blank, so a student can pick it without reading the order. A few cards also show the answer a second time, or give it away with "a" or "an".

PASTE INTO AI STUDIO:

```
Task S-413: battle order check choices. Do only this task.

This is prewritten code: copy studio-code/S-413 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrderCheckFixes.ts: new file, copy battleOrderCheckFixes.ts.
- src/data/battleOrders.ts: use battleOrders.ts.edits.txt (3 edits, in order; each FIND appears once).
Leave alone: every other file. Do not change the words of any battle order, the battle order card, its pay, its schedule, the Rift Seal or any sound clip.

Must keep working: battle orders in every level from World 3 Level 5, tapping any word or choice to hear it, the second try on Expert, scout reports, the Rift Seal, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Battle order choices (Claude, Dec 24, S-413): all three choices fit the words next to the blank, so a student has to read the order. The answer shows only once on the card, and "a" or "an" never gives it away. The choices in src/data/battleOrderCheckFixes.ts win over the ones in the banks. Do not change them without Claude.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-413: battle order check choices (studio-code/S-413)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports one new file and 3 edits found.
2. Play any World 6 or World 7 level to the first battle order. Tap Ready. All three choices could fit the blank, and the right one is the word you read.
3. Sync with your next batch, or now if this is the only prompt.

Claude tests after: `tools/studio-tests/s413/s413.test.mts` 7 of 7 and `s413_play.py` 42 of 42 at both sizes on the synced code.

---

## S-412: scout report wording, and World 6 questions in a new order (Dec 24, Test 182)

Status: **ready, on the wait list. It can run at any time, before or after the others**
Prewritten code: yes, [studio-code/S-412](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-412)
Goes with: nothing. It can share a sync with any other prompt.

Why: thirteen reports say "close it out", but the recorded word is the "near" close. One Vault Gate report is false on Easy. Four World 6 levels in a row ask the same three kinds of question in the same order, so a student can guess what is coming.

PASTE INTO AI STUDIO:

```
Task S-412: scout report wording. Do only this task.

This is prewritten code: copy studio-code/S-412 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. scoutReports.ts.edits.txt lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use scoutReports.ts.edits.txt (9 blocks).
Do not copy S-412.patch.
Leave alone: every other file. Do not change the scout report card, its pay, its schedule, any wave or any sound clip.

Must keep working: every scout report, Hide the report and Look back, tapping any word to hear it, the Spanish line under the question, battle orders, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Scout report wording (Claude, Dec 24, S-412): no report says "close it out", because the recorded word is the "near" close. Each World 6 level asks its kinds of question in its own order.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-412: scout report wording and World 6 question order (studio-code/S-412)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 9 blocks were found.
2. Play Cloud Deck to Wave 2: the scout report asks "What will not come in this wave?". The right answer is wing.
3. Sync with your next batch, or now if this is the only prompt.

Claude tests after: `tools/studio-tests/s412/s412.test.mts` 7 of 7 and `s412_play.py` 76 of 76 at both sizes on the synced code.

---

## S-411: Worlds 1 to 5 mic rule, a doubtful vowel opens the Sound check (Dec 24, Test 181)

Status: built (Studio 1e670fa, Dec 24): the code equals studio-code/S-411 exactly. Mr. Scott checks the Done when list with a headset. Do not run again.
Prewritten code: yes, [studio-code/S-411](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-411)
Goes with: S-406 (must be built first). It can run before or after S-404. Sync after it.

Why: robot voice tests found wrong vowels that pass on the mic in the early worlds: "jit" for jet, "chop" for chap, "curd" for card, "cone" for core. The speech checker cannot tell these from a right reading well enough to call them a miss. So when the checker's own first guess for the vowel is plainly another vowel, the Forge asks one Sound check with the word's three choices, the same step S-406 adds for World 6.

PASTE INTO AI STUDIO:

```
Task S-411: Worlds 1 to 5 mic rule. Do only this task. S-406 must already be built: if src/lib/speech.ts has no function named clearSoundDoubt, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-411 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. speech.ts.edits.txt lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt (3 blocks).
Do not copy S-411.patch or s411.test.mts.
Leave alone: every other file. Do not change tapCheck.ts or RuneForgePanel.tsx: the Sound check screen, its line and its clip already exist and are used as they are. Do not change any word, tap choice, clip, score limit or payout.

Must keep working: pass and miss for every word exactly as now, voice fits, the easier mic, the Spanish voice fit and its two-choice Sound check, the ending Sound check (jump or jumped), the World 6 Sound check from S-406, tap mode for every word, Rift Scan, Rift Seal, Voice Check and save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Worlds 1 to 5 mic (Claude, Dec 24, S-411): when a one-beat word passes on the mic but the checker's first guess for its vowel is plainly another vowel, the Forge asks a Sound check with the word's own three choices. A right tap pays as a spoken read; a wrong tap is a normal miss. It is never a miss by itself.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-411: Worlds 1 to 5 mic rule, a doubtful vowel opens the Sound check (studio-code/S-411)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 3 blocks were found.
2. Play a World 1 level with a headset. Read five words the right way: they forge as before. Now and then a right reading may open the Sound check; tap the matching sound and it pays the same.
3. Read jet as "jit", or jab as "job", two or three times: the Sound check opens on some tries, with three sound buttons.
4. In World 5, read core as "cone": the Sound check opens on most tries.
5. Sync now.

Claude tests after: `s411.test.mts` 8 of 8 on the synced code; `tools/studio-tests/w1w5-mic/s411_e2e.py` all lines; older levels unchanged.

---

## Settings screen tidy: one batch (Dec 24, Test 180)

Mr. Scott said yes to the plan in [Test 180](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) (Dec 24). Run S-408, then S-409, then S-410. Check each Done when list. Sync once, after S-410. None of them needs voice credits, art or audio. They do not wait for S-404, S-406 or S-407 and can run before or after them.

---

## S-408: remove the voice picker

Status: **ready**
Prewritten code: no (it changes what a student sees)
Goes with: Test 180, problem 2. First of three. No sync yet.

Why: the picker offers six voices, but only Leda has recorded lines. Picking another voice changes nothing a student can hear, and four intel lines would fall back to the computer voice.

PASTE INTO AI STUDIO:

```
Task S-408: remove the voice picker. Do only this task.

Files to change: src/components/SettingsModal.tsx, src/components/TitleScreen.tsx, src/components/CutscenePlayer.tsx, src/App.tsx, src/lib/metrics.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/lib/audio.ts, src/data/level1.ts, everything in public/, the Español button, the Skins button, the music mute button, every other Settings row.

1. SettingsModal.tsx: delete the whole "Rift Warden Voice Audition" section (the six voice cards, the Sample buttons and the note line under them). Delete handleAudition and the auditioning and voiceNote state, and any import that is no longer used.
2. TitleScreen.tsx: delete the header button that shows "Voice: Leda". Keep Español, Skins, the music note button and Settings in the same order.
3. CutscenePlayer.tsx: delete the header button that shows "Voice: ..." and its onOpenVoicePicker prop. In App.tsx remove the onOpenVoicePicker line that passed it. Keep the wardenVoice prop; the cutscene still needs it to play lines.
4. metrics.ts: where saved settings are loaded and merged, always set mergedSettings.wardenVoice = 'Leda', so a device where a student once picked another voice goes back to Leda. Do not rename or remove the wardenVoice field. Change no other setting.
5. Add to "Mr. Scott's decisions" in BUILD.md: "Voice (Mr. Scott, Dec 24, S-408): the game voice is Leda. There is no voice picker for students or teachers."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Must keep working: cutscene lines, walkthrough tips and intel lines play in the Leda voice as before; every other Settings row; saved progress.
```

Done when (Mr. Scott checks):
1. The title screen shows Español, Skins, the music note and Settings. No Voice button.
2. As a student, Settings opens straight onto "Gameplay & Reading Display". No voice cards.
3. Watch Intro: the cutscene plays with the same voice as before, and its top bar has no Voice button.
4. AI Studio says lint and build pass.

Claude tests after: `tools/studio-tests/settings_check.py` (voice lines), a cutscene and the tutorial at both sizes, a save that held another voice loads as Leda, console.

---

## S-409: teacher rows leave the student Settings screen

Status: **ready**
Prewritten code: no (it changes what a student sees)
Goes with: Test 180, problems 1 and 3. Second of three, after S-408. No sync yet.

Why: with no teacher lock, a student can tap Save in the mic tester and make a wrong reading count as right for that word. Speak First Tries and Spoken Runes change how reading is checked, so they are the teacher's choice.

PASTE INTO AI STUDIO:

```
Task S-409: move teacher rows behind the teacher lock. Do only this task. S-408 must already be built.

File to change: src/components/SettingsModal.tsx. Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/lib/metrics.ts, src/components/QuickVoiceCheckModal.tsx, src/components/RuneForgePanel.tsx. Change no setting's name, default or saved value. This task only changes who can see each row.

In the "Voice Verification" section, show these only when teacherMode is true. Keep each one where it is for now and keep how it works:
1. The "Engine: ..." line beside the section heading.
2. The "Speak First Tries" row.
3. The "Spoken Runes (Azure)" row.
4. The "Reset All Voice Fits" button.
5. The "Saved Voice Adaptations (Active Across Levels)" list with its Remove buttons.
6. The whole "Microphone & Nonsense Rune Tester" box: the Test button, the word buttons, the level bar, the PASS and MISS line, and the "Save ... for ..." row.

A student (teacherMode false, Tap only mode off) still sees the "Quick Sound Check & Voice Fit" box with its "Check ..." buttons, and they still open the same Sound check.

7. On the "Check ..." buttons, a student sees the tag "(Voice fit on)" in all three cases that today read "(Voice fit)", "(Adapted · number)" and "(Grace on)". In Teacher Mode the three tags stay as they are today.
8. The rule that hides the whole section in Tap only mode for students stays as it is.
9. Add to "Mr. Scott's decisions" in BUILD.md: "Settings, teacher rows (Mr. Scott and Claude, Dec 24, S-409): Speak First Tries, Spoken Runes, the mic tester with its Save button, the saved voice fit list and Reset All Voice Fits show only in Teacher Mode. Students keep the Sound check buttons."
10. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Must keep working: the Sound check from Settings and from the Rune Forge, saving a voice fit inside the Sound check, the Spanish voice fit, tap mode, and every saved setting (a device keeps the Speak First Tries and Spoken Runes values it has now).
```

Done when (Mr. Scott checks):
1. As a student, the mic part of Settings shows only the Sound check box with its Check buttons. No Speak First Tries, no Spoken Runes, no tester, no "Engine" line.
2. Tap a Check button: the Sound check opens as before.
3. Open Teacher Tools with your code: all the hidden rows are back and work.
4. AI Studio says lint and build pass.

Claude tests after: `tools/studio-tests/settings_check.py` (the student text list), the Sound check opens from Settings, saved values of speakFirst and speakRunes unchanged after a reload, the Forge plays the same at both sizes, console.

---

## S-410: the Settings screen in five student sections

Status: **ready**
Prewritten code: no (it changes what a student sees)
Goes with: Test 180, problems 4, 5 and 6. Third of three, after S-409. Sync after this one.

Why: the student screen mixes reading supports, battle choices and the tutorial in one section, some help lines are out of date, and the teacher tools sit in three places.

PASTE INTO AI STUDIO:

```
Task S-410: put the Settings screen in order. Do only this task. S-408 and S-409 must already be built.

Files to change: src/components/SettingsModal.tsx, src/components/ResultsScreen.tsx (one sentence), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other file. Change no setting's field name, default, saved value or behavior. This task moves rows, renames labels and restyles. Each control keeps the same handler it has now.

A. Title. The screen's title reads: Settings

B. Student rows. Everyone sees these five sections, in this order, each with an h3 heading with exactly this text and the data-testid shown.

1. Reading (data-testid="settings-reading")
   - "Reading Font". Help: "Changes the letters in words, captions and menus." Buttons Lexend and OpenDyslexic, as now.
   - "Text Size". Help: "Makes the words you read bigger: Rune Forge words, battle orders and scout reports." Buttons Normal, Large, Extra Large, as now.
   - "Spanish help (Ayuda en español)". Help text and button as now.

2. Battle (data-testid="settings-battle")
   - "Difficulty" (today "Battle Difficulty"). Everything else about this row stays: the four buttons, the Expert lock, the lines under it, and the rule that a battle can only go down.
   - "Half Speed" (today "Focus Mode (Half Speed)"). Help: "Battles start at half speed, with calmer effects." On and Off as now.
   - "Less Motion" (today "Reduced Motion"). Help: "Keeps cutscenes and battle effects steady." On and Off as now.

3. Sound (data-testid="settings-sound")
   - The three sliders, labeled "Voice and words", "Background sound" and "Battle effects". Same settings, same 0 to 10 range, number shown as now.

4. Microphone (data-testid="settings-mic"). Hide this whole section when Tap only mode is on, for students and teachers alike.
   - One status line: "Mic check: ready" when azureStatus is 'azure' or 'chrome'; "Mic check: getting ready" when it is 'checking'; "Mic check: off. Tap mode still works." when it is 'off'.
   - A box headed "Check a sound" (today "Quick Sound Check & Voice Fit"). Help: "Pick a sound and say it to see if the mic hears you. You can save a voice fit for your accent or speech." Then the "Check ..." buttons, as now.

5. Help (data-testid="settings-help")
   - "Replay the tutorial" (today "Level 1 Tutorial"). Help: "Play World 1, Level 1 again with the step-by-step guide." Button "Replay tutorial", as now.
   - The "My report" box, as now, only when a runner code is saved. Make its heading a bold label inside this section, so the section list stays at five h3 headings.

Remove the old headings "Gameplay & Reading Display", "Voice Verification" and "Audio Volumes".

C. Bottom bar. Keep "Teacher Tools" (or "Teacher Mode on" / "Builder Mode on") and "Done" as now. The code entry form opens just above the bottom bar, as now.

D. Teacher block. Only in Teacher Mode, one block (data-testid="settings-teacher") below the Help section and above the bottom bar. Nothing a teacher uses sits above the Help section any more. Give the block one amber border and one heading style; drop the rose, emerald and purple boxes. Inside, in this order:
   - First the row "Teacher Mode on" (or "Builder Mode on") with its "Turn off" button.
   - Group label "Class setup": Tap only mode (no microphone); Chrome backup checker; Speak First Tries; Spoken Runes (drop "(Azure)" from the label); Rift Seal length; Read intel cards aloud; the Skin shop switch; Teacher Level Access (with its Rift Scan clear row, as now).
   - Group label "Reports": Teacher report; Teacher Progress & Support Snapshot.
   - Group label "Testing": Testing Tools: Rift Locks; the mic tester, headed "Microphone and made-up rune tester", with the "Engine: ..." line inside it; the saved voice fits list with "Reset All Voice Fits"; and, in Builder Mode only, Difficulty dials.
   - Last, the change teacher code form.
   The three group labels are plain bold labels, not h3 headings. When Tap only mode is on, the mic tester and the saved voice fits list stay hidden, with the line "Microphone settings are hidden while Tap only mode is on." in their place.

E. Text size and color. In the five student sections and the bottom bar, no text is smaller than 14 px: headings, labels, help lines, button text and slider numbers. Help lines use text-slate-300 (today text-slate-400 at 12 px). Section headings are 16 px. Keep Lexend or the chosen reading font.

F. ResultsScreen.tsx: the Half Speed tip says "in Settings (Focus Mode)". Change those words to "in Settings (Half Speed)". Change nothing else in that file.

G. Add to "Mr. Scott's decisions" in BUILD.md: "Settings layout (Mr. Scott, Dec 24, S-410): the student Settings screen has five sections in this order: Reading, Battle, Sound, Microphone, Help. All teacher tools sit in one block below them, in the groups Class setup, Reports and Testing. A new student setting goes in one of the five sections; a new teacher setting goes in the teacher block."

H. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Must keep working: every control does what it did before; difficulty can only go down in a battle; the Expert lock; the Español menu; the Sound check; My report and Copy my report; Teacher Tools with the code, the wrong code message and the code change form; the teacher report and Rift Scan rows; Builder Mode dials and the Balance Lab button; the existing data-testid names setting-chrome-backup, setting-seal-length and seal-length-*; saved progress and settings.
```

Done when (Mr. Scott checks):
1. As a student, Settings reads top to bottom: Reading, Battle, Sound, Microphone, Help, then Teacher Tools and Done. It is much shorter than before.
2. Change the font, the text size, Half Speed and one slider. Each still works.
3. Open Settings during a battle: difficulty can go down and cannot go up.
4. Open Teacher Tools with your code: one amber block under Help with Class setup, Reports and Testing. Turn Tap only mode on: the Microphone section goes away. Turn it off again.
5. AI Studio says lint and build pass. Sync now, then tell Claude.

Claude tests after: `tools/studio-tests/settings_check.py` at 1366 x 768 and 1093 x 614 (all lines pass), the screen height, each control changes its saved setting, Settings in a battle, tap only mode, My report with a code, Builder Mode dials, a level played at both sizes, console.

---

## S-407: blend sounds, the short o sound and four World 2 words (Dec 24, learning card check)

Status: **ready, on the wait list** (run it when AI Studio time opens up)
Prewritten code: no (audio only)
Goes with: nothing else. It can run before or after S-406. Sync now.

Why: Mr. Scott's card check marked three cards. Most start blend sounds are cut very short (0.12 to 0.3 seconds of sound, while the good ones are about 0.4), str is clipped, and the short o sound is rushed. glad, crab, snap and twin have no recording. The three rule lines themselves are not re-recorded.

PASTE INTO AI STUDIO:

```
Task S-407: record 18 sound clips again and 4 new words. Audio only: change nothing in src/ or scripts/. Do only this task. If the voice limit stops you partway, keep what passed and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/words/manifest.json (only to remove the entries named below), docs/SESSION-LOG.md.
Leave alone: public/assets/audio/words/sprite.mp3 (closed, S-337: not one byte), the ui pack and every rule clip, every other clip, Spanish audio.

Voice Leda, American English. Record with the process in docs/VOICE-RECORDING.md, and pack into words2 as in its Steps 5 and 6.

1. Four new words, one word each, normal speed: glad /glæd/, crab /kɹæb/, snap /snæp/, twin /twɪn/.

2. Eighteen sounds, recorded again under the same key names: snd:br, snd:cr, snd:dr, snd:tr, snd:pr, snd:gl, snd:pl, snd:sl, snd:sm, snd:sn, snd:sw, snd:sk, snd:sc, snd:fl, snd:tw, snd:str, snd:thr, snd:o.
   - The sounds only: no word, and no vowel after them. "br" is never "bruh". str has all three sounds. thr uses the quiet th of "three".
   - snd:o is the short o of "on" and "top" /ɑ/, held calmly, never "oh".
   - snd:sc is the same sound as snd:sk. Record it once and give both keys the same start and length.
   - Make each one unhurried: aim for 0.35 to 0.6 seconds of audible sound, like the good clips snd:bl and snd:gr. Hold the sounds that can be held (s, l, r, w, m, n, f, th, o). Do not stretch with software, loop a piece or count silence as length.
   - Listen blind to each take. It passes only if every consonant is heard, no vowel follows it, and nothing is cut at either end. Up to 5 tries per key. If a key still fails, keep its old clip (leave its entry where it is) and name it in your reply.
   - Start within 0.03 seconds, 0.12 seconds of quiet after the sound, peak -3 dB.

3. For each sound that passed, remove its entry from public/assets/audio/words/manifest.json, so it lives only in words2. Do not change any other entry there.

4. Run npm run check:audio. words/sprite.mp3 must still be 33162477 bytes. If all passed: words/ has 3909 "en" clips and words2/ has 915 (it was 893). No key from this task may appear on a FAIL line.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-407: 18 sounds recorded again and glad, crab, snap, twin (words2)" with the check:audio summary and, for each sound, its new length in seconds and its number of tries.
```

Done when (Mr. Scott checks):
1. AI Studio's reply lists all 18 sounds with lengths, names any it kept old, and lint and build pass.
2. Sync now, then tell Claude. Claude measures the clips and rebuilds the learning card page. Then listen to the three cards again (vowel, two-letter blend, three-letter blend) with the End button.

Claude tests after: clip lengths and cut edges (`tools/rule-card-check/clip_check.py`, reading words2), check:audio, no other manifest entry moved, rebuild the learning card page.

---

## S-406: World 6 mic rule, second pass (Dec 24, Test 178)

Status: built (Studio 1e670fa, Dec 24): the code equals studio-code/S-406 exactly. Mr. Scott checks the Done when list with a headset. Do not run again.
Prewritten code: yes, [studio-code/S-406](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-406)
Goes with: nothing else. Run it any time, alone, then sync. It does not wait for S-404, and S-404 can still run after it.

Why: on new words, about half of the wrong readings of World 6 words still passed on the mic ("plamet" for planet, "traivel" for travel). The speech checker cannot tell these apart from a right reading well enough to call them a miss. So when the checker's own first guess for a sound is another sound, the Forge now asks one Sound check with the word's three choices.

PASTE INTO AI STUDIO:

```
Task S-406: World 6 mic rule, second pass. Do only this task.

This is prewritten code: copy studio-code/S-406 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt (11 blocks).
- src/lib/tapCheck.ts: use tapCheck.ts.edits.txt (2 blocks).
Do not copy S-406.patch or s406.test.mts.
Leave alone: every other file. Do not change RuneForgePanel.tsx: the Sound check screen, its line ("The mic could not tell those sounds apart. Tap the sound that matches the word, then press Forge.") and its clip already exist and are used as they are. Do not change any word, tap choice, clip, score limit or payout.

Must keep working: speech checking in Worlds 1 to 5 exactly as now, voice fits, the easier mic, the Spanish voice fit and its two-choice Sound check, the ending Sound check (jump or jumped), tap mode for every word, Rift Scan, Rift Seal, Voice Check and save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 mic, second pass (Claude, Dec 24, S-406): when a World 6 word passes on the mic but the checker's first guess for one sound is another sound, the Forge asks a Sound check with the word's own three choices. A right tap pays as a spoken read; a wrong tap is a normal miss. It is never a miss by itself. Prefix words wait for S-404's test.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-406: World 6 mic rule, second pass (studio-code/S-406)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 13 blocks were found.
2. Play Hangar Nine or Cloud Deck with a headset. Read five words the right way: they forge as before. Now and then a right reading may open the Sound check; tap the matching sound and it pays the same.
3. Read planet as "plamet" or travel as "traivel" two or three times: the Sound check opens on most tries, with three sound buttons.
4. Sync now.

Claude tests after: `s406.test.mts` 9 of 9 on the synced code; `tools/studio-tests/w6-mic/s406_e2e.py` 42 of 42; older levels unchanged.

---

## S-404: the mic rule for prefixes

Status: **ready, on the wait list** (Dec 24, [Test 179](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): robot voice test run; two small weak rows accepted)
Prewritten code: yes, [studio-code/S-404](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-404)
Goes with: W7-L3. After the robot voice test. Its place in a batch is set then.

Why: When a student says only the base (lock for unlock), the game should ask which word they meant and count no miss. A wrong prefix should be a miss.

PASTE INTO AI STUDIO:

```
Task S-404: the mic rule for prefixes. Do only this task. S-396 must already be built.

This is prewritten code: copy studio-code/S-404 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/prefixWords.ts, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-404.patch or s404.test.mts.
Leave alone: every other file. Speech checking in every older level, the ending Sound check, voice fits, the Spanish voice fit, tap choices and save data must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- When the mic hears only the base of a prefix word (lock for unlock), the game shows the Sound check and does not count a miss. Another prefix the checker can hear (dislike read as mislike) is a miss. (Claude, Dec 23 and 24, S-404)
- The mic accepts the clear and the quick way to say re- and pre- (ree-turn and rih-turn). (Claude, Dec 23, S-404)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-404: the mic rule for prefixes (studio-code/S-404)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Gilded Crypt with the mic on, say "lock" for unlock: the Sound check opens with two choices. Say "unlock": it passes.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-404; s404.test.mts 12 of 12; w7l3_words_play.py with S404=1, 24 of 24; the mic replay gives the same answer on all 1,551 saved lines.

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
