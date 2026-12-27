# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready (Dec 27): one mic fix, S-488.** It stands alone. Run it first tomorrow, before S-478, or any time later; it syncs with the next sync. It is the first prompt below, under "Mic fix".

**Ready (Dec 27): World 8 Level 3, Hydra Pools, in three batches** ([brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md)). Run them in this order.

| Batch | Prompts, in order | Sync |
|---|---|---|
| **A. Words** | S-478, S-479, S-480, S-481, S-482 | after S-481 and after S-482 |
| **B. World** (needs the three pictures, [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md), W8-L3-B to D) | S-483, S-484, S-485, S-486 | after S-485 and after S-486 |
| **C. Fixes and balance** | S-487 is on hold. Claude adds the fixes after your listening list and the stage 6 test | with the batch |

Batch B can start as soon as S-480 is built; it does not need the clips.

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

# Mic fix

## S-488: A short first sound in a blend opens the Sound check

Status: ready
Prewritten code: yes, [studio-code/S-488](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-488)
Goes with: [Test 218](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. Stands alone. No sync of its own.

Why: Mr. Scott read blast and blend right 13 times on the mic test page and 5 were refused. Only the "b" was weak; the rest of each word scored 85 to 95. He had to stress the b to be sure of a pass. A student should get credit for a natural reading. With this fix, such a reading passes and the Forge asks one Sound check (blast, last, fast).

PASTE INTO AI STUDIO:

```
Task S-488: A short first sound in a blend opens the Sound check. Do only this task.

This is prewritten code: copy studio-code/S-488 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt (4 blocks).
Do not copy S-488.patch or s488.test.mts.
Leave alone: every other file. Do not change any number in speech.ts. Speech checking for every other word, voice fits, Spanish supports, the Sound check screen, tap mode and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- A word that starts with an l or r blend (blast, clock, grin) is not refused for a short first sound when the rest of the word is clear. It passes and the Forge asks one Sound check. (Claude, from Mr. Scott's mic tries, Dec 27, S-488)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-488: a short first sound in an l or r blend opens the Sound check (studio-code/S-488)."

Done when:
- npm run lint and npm run build pass.
- src/lib/speech.ts has the three numbers BLEND_LEAD_DOUBT_LEAD = 40, BLEND_LEAD_DOUBT_LIQUID = 84 and BLEND_LEAD_DOUBT_WORD = 85.
- No other file changed, except BUILD.md and docs/SESSION-LOG.md.
- Mr. Scott: in World 2 Level 5 with the mic on, read blast and blend a few times in a normal voice. Each one is accepted, or shows the Sound check with three sound buttons. Tap the right sound and it pays.
```

CLAUDE TESTS AFTER:
- `src/lib/speech.ts` equals the tested file (`tools/studio-tests/apply_edits_check.py`), and `studio-code/S-488/s488.test.mts` passes 7 of 7 on the synced build.
- `tools/studio-tests/w1w5-mic/s488_e2e.py` passes at three sizes.
- Rebuild the [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html) (`node tools/mic-test/build.mjs <Studio folder>`), since speech checking changed.

---

# Batch A: Words

## S-478: Hydra Pools word parts: new words and lock names

Status: ready
Prewritten code: yes, [studio-code/S-478](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-478)
Goes with: W8-L3 stage 3 (Build A, Words). First in the batch. No sync.

Why: Hydra Pools teaches no new word part. It mixes the parts of Rift Edge and Null Field and gives them new words. The tiles, cards and mic need to know those words, and a lock that holds two older locks needs its own name.

PASTE INTO AI STUDIO:

```
Task S-478: Hydra Pools word parts: new words and lock names. Do only this task.

This is prewritten code: copy studio-code/S-478 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/components/TitleScreen.tsx, src/data/greekWords.ts, src/data/latinWords.ts, src/data/level1.ts, src/lib/metrics.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-478.patch.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- A level may group two older locks into one (lockGroups) and give that lock its own name (lockNames). The words keep their older rule cards, tiles and mic rules. (Claude, Dec 27, S-478)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-478: Hydra Pools word parts: new words and lock names (studio-code/S-478)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows yet. Open Null Field: the four locks at the bottom have the same names as before, and one word works.
3. Do not sync yet. Run S-479.

Claude tests after: Studio equals studio-code/S-478; s478_480.test.mts after S-480; the mic replay gives the same answer on all saved readings.

---

## S-479: Sentence cards

Status: ready
Prewritten code: yes, [studio-code/S-479](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-479)
Goes with: W8-L3 stage 3 (Build A, Words). Run after S-478. No sync.

Why: From Hydra Pools on, a phrase card can be a whole sentence with its capital letter and marks. The card teaches what the mark asks of the voice. The mic checks only the words.

PASTE INTO AI STUDIO:

```
Task S-479: sentence cards. Do only this task. S-478 must already be built.

This is prewritten code: copy studio-code/S-479 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/PhraseCard.tsx, src/components/RuneForgePanel.tsx, src/data/phrases.ts, src/lib/phraseCard.ts: use the .edits.txt file with the same name.
Do not copy S-479.patch.
Leave alone: every other file. The phrase cards of Rift Edge and Null Field must look and work as before. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Sentence cards are whole sentences of 4 or 5 words with their marks. The marks are taught and never scored: the mic checks the words only. (Mr. Scott and Claude, Dec 27, S-479)
- After a sentence is read right on the mic, the card plays the recorded sentence once so the student hears the mark. One tap goes on. (Mr. Scott, Dec 27, S-479)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-479: sentence cards (studio-code/S-479)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Null Field and forge words until a phrase card comes. It looks and works as before.
3. Do not sync yet. Run S-480.

Claude tests after: Studio equals studio-code/S-479; s478_480.test.mts after S-480; `w8l3_words_play.py` tap and mic at both sizes.

---

## S-480: Hydra Pools words, locks, battle orders and sentences

Status: ready
Prewritten code: yes, [studio-code/S-480](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-480)
Goes with: W8-L3 stage 3 (Build A, Words). Run after S-479. No sync.

Why: The third World 8 level: its words, four mixed locks, scene captions, 48 battle orders and 16 sentence cards.

PASTE INTO AI STUDIO:

```
Task S-480: Hydra Pools words, locks, battle orders and sentences. Do only this task. S-479 must already be built.

This is prewritten code: copy studio-code/S-480 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/data/phrases.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-480.patch or s478_480.test.mts.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Hydra Pools is World 8 Level 3, with 64 real words and 12 made-up words from Claude's list only. Made-up words are tap only. No new word part: four Rift Locks mix the parts of Rift Edge and Null Field, half words that come back and half new words. (Claude, Dec 27, S-480)
- Hydra Pools cards say "the star tower" for the Starfall Array, because starfall and array can not be read yet. (Mr. Scott, Dec 27, S-480)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-480: Hydra Pools words, locks, battle orders and sentences (studio-code/S-480)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 8 on the title screen shows a third level, Hydra Pools.
3. Open Hydra Pools. It borrows the Null Field map for now. The locks say con-, in- and ex-, inter- and tele-, photo- and bio-, -meter.
4. Forge words until a sentence card comes. It has a capital letter and marks, and a line that says what the mark means. It has no recorded voice yet.
5. Do not sync yet. Run S-481.

Claude tests after: Studio equals studio-code/S-480; s478_480.test.mts 13 of 13; `w8l3_words_play.py` cards, tap and mic at both sizes; `word_gate.mts`.

---

## S-481: Hydra Pools clips 1: words, made-up words, word parts and five mark lines

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L3 stage 3 (Build A, Words). Run after S-480. **Sync now.** Uses voice credits.

Why: The new words, tiles and mark lines need the recorded voice.

PASTE INTO AI STUDIO:

```
Task S-481: record 55 new clips into words2 and 5 mark lines into ui. Audio only: change no code. Do only this task. S-480 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and older rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has (1441 is expected).
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w8l3-word-ipa.json in the rift-runners repo (55 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these. Capital letters mark the loud part:
   - aw-TON-uh-mee, fuh-TOG-ruh-fer, jee-OG-ruh-fer, oh-DOM-uh-ter, zoh-OL-uh-jee, meth-uh-DOL-uh-jee.
   - tell-uh-SKOP-ik, jee-uh-GRAFF-ik, trans-at-LAN-tik, trans-LAY-shun, in-kum-PLEET, im-BAL-unss, in-TUR-prit.
   - TELL-uh-thon, AW-tuh-may-tid, KOM-ent, SUB-plot, IN-ter-vul, GRAFF-ih-kul are loud at the start.
   - biome is BY-ome, two beats, and rhymes with home at the end. biotech is BY-oh-teck. microbes and microscopes end in a clear z or s sound: MY-crobes (z), MY-crow-scopes (s).
   - The th in telethon and methodology is the th of thin. Every ph is an f sound.
   - The 14 keys that start with syl: are word parts alone, short and clear. The "say" line shows the sound. No word before or after them. For syl:ance, syl:val, syl:ted and syl:pret the vowel is very short. If one of these four still fails after 5 tries, leave it out: Claude will cut it from a clip the game already has.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. The blind check may write one of these as two words; that is fine.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | conshog | con-SHOG | CON as in "concrete", then SHOG: rhymes with "dog" /kɑnˈʃɑg/ | shog alone, inshog |
   | imflotch | im-FLOTCH | IM as in "import", then FLOTCH: rhymes with "watch" /ɪmˈflɑtʃ/ | flotch alone, inflotch |
   | inzump | in-ZUMP | IN as in "inside", then ZUMP: UMP as in "jump" /ɪnˈzʌmp/ | zump alone, unzump |
   | exflimp | eks-FLIMP | EKS as in "export", then FLIMP: IMP as in "limp" /ɛksˈflɪmp/ | flimp alone, exclimp |
   | subshog | sub-SHOG | SUB as in "subway", then SHOG: rhymes with "dog" /sʌbˈʃɑg/ | shog alone, sushog |
   | transclug | trans-CLUG | TRANS as in "transport", then CLUG: rhymes with "plug" /tɹænsˈklʌg/ | clug alone, transplug |
   | telezump | tell-uh-ZUMP | TELL-uh as in "telephone", then ZUMP: UMP as in "jump" /tɛləˈzʌmp/ | televump, zump alone |
   | autoclug | aw-toe-CLUG | AW-toe as in "auto", then CLUG: rhymes with "plug" /ɔtoʊˈklʌg/ | clug alone, autoplug |
   | microvump | my-crow-VUMP | MY-crow as in "microchip", then a clear v: VUMP, UMP as in "jump" /maɪkɹoʊˈvʌmp/ | biovump, "micro bump", "micro pump" |
   | geoshog | jee-oh-SHOG | JEE-oh, two full beats, then SHOG: rhymes with "dog" /dʒioʊˈʃɑg/ | shog alone, a hard g |
   | bioplish | by-oh-PLISH | BY-oh, two full beats, then PLISH: rhymes with "wish" /baɪoʊˈplɪʃ/ | microplish, "by a plish", "publish" |
   | flimpmeter | FLIMP-meeter | FLIMP: IMP as in "limp", loud, then MEE-ter /ˈflɪmpmitɚ/ | meter alone, flipmeter |
2. The blind check must match the "ipa" part by part: the same vowels, the same loud part, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key (8 for a made-up word); if a key still fails, leave it out, finish the rest and name it in your reply.
3. Length check, before packing: a one-word clip must be shorter than 2.2 seconds after cleaning. Throw away a longer take, or a take with any extra words.
4. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
5. Mark lines, 5, recorded and packed into public/assets/audio/ui/sprite.mp3 and its manifest like the other rule clips.
   rule.mark_period.v1: "A period ends a sentence. Stop, and let your voice drop."
   rule.mark_comma.v1: "A comma is a short pause. Do not stop."
   rule.mark_question.v1: "A question mark ends a question. Let your voice go up at the end."
   rule.mark_exclamation.v1: "An exclamation mark shows a strong feeling. Read it with a strong voice."
   rule.mark_quote.v1: "Quotation marks hold the exact words that a person said. Read them the way that person would say them."
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 55 more "en" clips than before you started (1496). None of the 55 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-482 records.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-481: Hydra Pools clips 1: words, made-up words, word parts and five mark lines (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 55 more clips (1496) and words/ is closed. If it left any clip out, tell Claude which ones.
2. In Hydra Pools, tap a new word such as geographer: you hear the recorded voice. On a sentence card, tap the line about the mark: a recorded voice reads it.
3. **Sync now.** Then run S-482.

Claude tests after: `clip_scan.py --hear` against the build before; words2 gains exactly the 55 keys at its end; ui gains the 5 ids; words/ unchanged; check:audio.

---

## S-482: Hydra Pools clips 2: tap choices, card words and sentences

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L3 stage 3 (Build A, Words). Run after S-481 is synced. **Sync now.** Uses voice credits.

Why: Students hear each tap choice, each word on a card, and the three sentences on a sentence card. The sentence clips are the lesson: they show what the mark sounds like.

PASTE INTO AI STUDIO:

```
Task S-482: record 93 new clips into words2. Audio only: change no code. Do only this task. S-481 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has.
Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. There are three lists in the rift-runners repo: docs/drafts/w8l3-choice-ipa.json (19 keys), docs/drafts/w8l3-card-ipa.json (26 keys) and docs/drafts/w8l3-sentence-ipa.json (48 keys). Record every key in the three files except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Watch these:
   - ih-KON-uh-mee for economy. JEE-nome for genome. at-LAN-tik with a very soft first a. MARE-uh-thon for marathon. pruh-FESS, kun-SIST, IN-stinkt.
   - pose, protons, probes, finds, needs, rains, scans, tells and jobs end in a z sound. scopes, telescopes, laps, shapes and bolts end in an s sound.
   - asked is "askt", looked is "lookt", joked is "jokt", shocked is "shokt", all one beat. groaned, yelled, bored and amazed end in a d sound.
2. The 48 sentences. The key is the clip name: the words in small letters with no marks, for example "explain it the captain said". Give the voice the "say" text, which has the capital letter and the marks.
   - Read each sentence the way its marks ask, clearly, the way a good reader reads aloud. The clip teaches the mark.
   - Comma sentences: a short pause at the comma, then the voice drops at the period.
   - Questions: a real question. The voice goes up at the end.
   - Exclamations: a strong feeling and a strong voice. Do not shout.
   - Quotation marks: say the words inside them the way that person would say them, then the last part ("she said", "the captain groaned") in a plain voice.
   - The three sentences of one card must have the same feeling and speed, so the voice does not give the answer away.
   - Every word must be clear, with no pause except at a comma or a closing quotation mark. a is said "uh" and the is said "thuh".
   - The blind check must hear every word of the sentence, in order, with none missing or changed.
3. The blind check for the single words must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
4. Length check, before packing: a one-word clip must be shorter than 2.2 seconds and a sentence clip shorter than 4 seconds after cleaning. Throw away a longer take, or a take with any extra words.
5. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Do not cut a sentence at the pause after its comma. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 93 more "en" clips than before you started (1589 when S-481 left none out). None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-481 left out.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-482: Hydra Pools clips 2: tap choices, card words and sentences (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 93 more clips. If it left any clip out, tell Claude which ones.
2. On a sentence card in Hydra Pools, tap 1, 2 and 3: each plays a whole sentence, read the way its mark asks.
3. Read one sentence right on the mic: the recorded sentence plays once, and then the next word comes.
4. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: `clip_scan.py --hear`; words2 gains exactly the 93 keys, nothing else moved; s478_480.test.mts with CLIPS=1; rebuild the listening page, the mic test page and the learning card page (stage 4).

---

# Batch B: World

## S-483: Starfall Array, Rift Hydra and Shade Lord

Status: ready (needs the three pictures W8-L3-B, C and D from the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md))
Prewritten code: yes, [studio-code/S-483](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-483)
Goes with: W8-L3 stage 5 (Build B, World). First in the batch. S-480 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-483: Starfall Array, Rift Hydra and Shade Lord. Do only this task. S-480 must already be built.

First look in src/assets/images for three pictures whose names start with sprite_starfall_array_, sprite_rift_hydra_ and sprite_shade_lord_. If one is missing, stop, change nothing and tell Mr. Scott which one.

This is prewritten code: copy studio-code/S-483 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/data/loadoutGroups.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-483.patch.
Then make one change of your own in src/game/sprites.ts: the three lines marked "S-483 stand-in" (starfall, rifthydra, shadelord) point at older pictures. Point each one at the newest picture with the name in its comment, and change each comment to "// S-483". Change no other line.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Starfall Array rains bolts on a wide patch of road from very far away, on the ground and in the air. No coat, shell or shield takes anything off it. It can not aim at a hidden creature. No limit on how many. Both of its specialties, Meteor Rain and Star Spear, are open from the start. (Mr. Scott and Claude, Dec 27, S-483)
- The Rift Hydra is big and slow. When it falls, three Null Swarm come out side by side. (Mr. Scott and Claude, Dec 27, S-483)
- The Shade Lord is hidden until a Radar Tower or a Sentinel Lens shows it, and it has a shield. The Phase Sniper can hit it with no help. On Easy it is plainly visible. (Mr. Scott and Claude, Dec 27, S-483)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-483: Starfall Array, Rift Hydra and Shade Lord (studio-code/S-483), with their three pictures."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio names the three pictures it used.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-484.

Claude tests after: Studio equals studio-code/S-483 except the three picture lines; s483_485.test.mts with ART=1 after S-485; saved plans of the older levels 0 moved.

---

## S-484: Hydra Pools map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-484](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-484)
Goes with: W8-L3 stage 5 (Build B, World). Run after S-483. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-484: Hydra Pools map, waves and health. Do only this task. S-483 must already be built.

This is prewritten code: copy studio-code/S-484 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-484.patch.
Leave alone: every other file. The Hydra Pools painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Hydra Pools has one rift and one road that runs most of the way round a long pool and then hooks round to the camp. No tower stands in the pool. (Mr. Scott and Claude, Dec 27, S-484)
- Hydra Pools health: Easy 0.28 with its own smaller waves, Normal 0.42, Hard 0.56, Expert 0.56 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here, and the Gamma Ray's glow does half. (Claude, Dec 27, smart plans on the traced map, S-484)
- On Hydra Pools the Rift label sits on the rock beside the rift. (Claude, Dec 27, S-484)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-484: Hydra Pools map, waves and health (studio-code/S-484)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Hydra Pools: your own map, one purple rift, the long pool, and one pale road round it.
3. Try to place a tower in the water: the game says "No tower can stand in the pool".
4. Place a Starfall Array on the rock north of the pool: it can be built there, and its ring reaches the road on the far side.
5. Do not sync yet. Run S-485.

Claude tests after: Studio equals studio-code/S-484; `built_vs_draft.mts`; `w8l3_world_play.py` parts a and b; both labels at 1366 x 650 and 1093 x 500.

---

## S-485: Hydra Pools scout reports

Status: ready
Prewritten code: yes, [studio-code/S-485](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-485)
Goes with: W8-L3 stage 5 (Build B, World). Run after S-484. **Sync now.**

Why: Scout reports for Hydra Pools. Each holds a spoken line, and the question asks what it means or how the speaker feels.

PASTE INTO AI STUDIO:

```
Task S-485: Hydra Pools scout reports. Do only this task. S-484 must already be built.

This is prewritten code: copy studio-code/S-485 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-485.patch or s483_485.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-485: Hydra Pools scout reports (studio-code/S-485)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Hydra Pools to Wave 2: a scout report opens and asks about a radar that beeps when no beast is in sight.
3. **Sync now.** Then run S-486.

Claude tests after: Studio equals studio-code/S-485; s483_485.test.mts 8 of 8; `w8l3_world_play.py` a, b and c at both sizes.

---

## S-486: Hydra Pools looks

Status: ready
Prewritten code: no (look only)
Goes with: W8-L3 stage 5 (Build B, World). Run after S-485 is synced. **Sync now.**

Why: Claude's code draws plain streaks and gives the two creatures the walks of older ones. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-486: Hydra Pools looks. Do only this task. S-485 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-483 look".
1. The Starfall Array's bolts. Thin pale gold streaks that fall straight down from the sky and land together, with one soft gold ring where they land that opens to the exact edge of the blast and fades once over half a second. Keep the dark brown edge on every streak: without it students can not see pale gold on the pale road. Meteor Rain (specialty A): five thinner streaks spread over the wider blast. Star Spear (specialty B): one long, thicker streak and a small tight ring. When the tower fires, its five prongs may glow softly once. No flash, no white screen, no shaking screen.
2. The Rift Hydra. A heavy, slow walk with weight in each step. Its three necks may sway a little. Keep it at its present size, and easy to see on the grey brown rock, the pale road and beside the dark water.
3. The hydra splits. When it falls, the pale seams part, the body sinks and fades over about 0.5 seconds, and the three Null Swarm are plain to see at once, side by side. Keep the word SPLIT! No bright burst.
4. The Shade Lord. A tall, steady, upright walk with its round shield held in front and its cape trailing. Outside a Radar or Lens ring it stays faint, as now; it fades in smoothly when a ring shows it. When its shield cuts a hit, use the Obsidian Knight's shield shimmer, no brighter. When it falls, the cape folds and it fades to dark smoke over about 0.6 seconds.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): still streaks, one thin still ring, no sway and no shimmer. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change where the three Null Swarm come out. Do not change how faint a hidden Shade Lord is. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-486: Hydra Pools looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Starfall Array on Hydra Pools: the bolts are easy to see on the pale road, and nothing flashes.
3. Beat a hydra: you can count three small beasts at once.
4. A Shade Lord is faint until a Radar shows it.
5. You like how it looks. If one thing is off, tell AI Studio directly.
6. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the bolts, the split and both falls; calm motion; the streaks' contrast on the road (2.4 or more, as in Test 215); drawing cost with a full Wave 7; both labels where S-484 put them.

---

# Batch C: Fixes and balance

Claude adds the fix prompts here after your listening list (stage 4) and the stage 6 test. One prompt is written now, because one doubt is already known: a student who only follows the Intel cards loses Hard.

## S-487: Hydra Pools Hard health 0.56 to 0.52

Status: on hold (AI Studio: do not run this unless Mr. Scott types "Run S-487")
Prewritten code: yes, [studio-code/S-487](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-487)
Goes with: W8-L3 stage 7 (Build C). Only if Mr. Scott plays Hard and finds it too hard. S-485 must be built.

Why: 0.56 is the number the rule for strong players picks. 0.52 is the next step down. Strong players then have a little more room than the rule likes, so this waits for his play.

PASTE INTO AI STUDIO:

```
Task S-487: Hydra Pools Hard health 0.56 to 0.52. Do only this task. S-485 must already be built.

This is prewritten code: copy studio-code/S-487 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use the .edits.txt file with the same name.
Do not copy S-487.patch.
Leave alone: every other file and every other number.

In "Mr. Scott's decisions" in BUILD.md, in the line that starts "Hydra Pools health:", change "Hard 0.56" to "Hard 0.52".

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-487: Hydra Pools Hard health 0.56 to 0.52 (studio-code/S-487)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Hydra Pools on Hard feels hard and fair.

Claude tests after: Studio equals studio-code/S-487; smart plans on Hard; no other level moved.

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
