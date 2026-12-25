# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting: Rift Edge (World 8 Level 1), S-447 to S-455, ready to run in order.** Everything through S-446 is built and tested; the finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

## W8-L1 Rift Edge: the Words batch and the World batch (stage 2, Dec 25)

The first World 8 level. Run one prompt at a time, in this order. The code was tested on Studio 02faa1d. The three pictures are already in the Studio.

**Words batch**
1. **S-447** (Latin prefix tiles, rule cards, mic). No sync.
2. **S-448** (World 8, the level, its words, locks and battle orders). No sync.
3. **S-449** (phrase cards). No sync.
4. **S-450** (77 word clips and 7 rule lines). **Sync now.**
5. **S-451** (94 clips: tap choices, card words, phrases). **Sync now.**

**World batch** (can start as soon as S-449 is built; it does not wait for the clips)
1. **S-452** (Photon Cannon, Rift Wraith, Void Hulk). No sync.
2. **S-453** (map, waves and health). No sync.
3. **S-454** (scout reports). **Sync now.**
4. **S-455** (how the light, the wraith and the hulk look). **Sync now.**

Then tell Claude for the test. Build C (fixes) is written after that.

---

## S-447: Latin prefix words: tiles, rule cards and the mic

Status: ready
Prewritten code: yes, [studio-code/S-447](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-447)
Goes with: W8-L1 stage 3 (Build A, Words). First in the batch. No sync.

Why: Rift Edge teaches Latin prefixes. The tiles, the rule cards and the mic need to know a prefix from the rest of the word.

PASTE INTO AI STUDIO:

```
Task S-447: Latin prefix words: tiles, rule cards and the mic. Do only this task.

This is prewritten code: copy studio-code/S-447 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/latinWords.ts: a new file. Copy it whole.
- src/lib/audio.ts, src/components/BattleHUD.tsx, src/data/ellSpanish.ts, src/data/level1.ts, src/components/RuneForgePanel.tsx, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-447.patch.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 words that start with a Latin prefix split into the prefix and the rest (con | nect, sub | ma | rine). inter- is one tile. (Claude, Dec 25, S-447)
- When the mic hears a Latin prefix word without its prefix (port for import), the game shows the Sound check and does not count a miss. The wrong prefix (export for import) is a miss. (Claude, Dec 25, S-447)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-447: Latin prefix words: tiles, rule cards and the mic (studio-code/S-447)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows yet. Open any World 7 level and read one word: tiles, choices and the mic work as before.
3. Do not sync yet. Run S-448.

Claude tests after: Studio equals studio-code/S-447; s447_449.test.mts after S-449; the mic replay gives the same answer on all 12,483 saved lines.

---

## S-448: World 8 and the Rift Edge words, locks and battle orders

Status: ready
Prewritten code: yes, [studio-code/S-448](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-448)
Goes with: W8-L1 stage 3 (Build A, Words). Run after S-447. No sync.

Why: The first World 8 level: its words, four locks, scene captions and 48 battle orders.

PASTE INTO AI STUDIO:

```
Task S-448: World 8 and the Rift Edge words, locks and battle orders. Do only this task. S-447 must already be built.

This is prewritten code: copy studio-code/S-448 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/game/sprites.ts, src/components/TitleScreen.tsx: use the .edits.txt file with the same name.
Do not copy S-448.patch.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 is The Rift Core. Its first level is Rift Edge, with 64 real words and 12 made-up words from Claude's list only. Made-up words are tap only. Four Rift Locks: con- and com-, in- and im-, ex- and sub-, inter- and trans-. (Claude, Dec 25, S-448)
- Rift Edge cards call the Photon Cannon "the light cannon", because ph is taught on the next level, and the Void Hulk "the hulk". (Mr. Scott and Claude, Dec 25, S-448)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-448: World 8 and the Rift Edge words, locks and battle orders (studio-code/S-448)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 8: The Rift Core shows on the title screen with one level, Rift Edge.
3. Open Rift Edge. It borrows the Shifting Sands map for now. The words start with con, com, in, im, ex, sub, inter and trans.
4. Do not sync yet. Run S-449.

Claude tests after: Studio equals studio-code/S-448; s447_449.test.mts after S-449.

---

## S-449: phrase cards

Status: ready
Prewritten code: yes, [studio-code/S-449](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-449)
Goes with: W8-L1 stage 3 (Build A, Words). Run after S-448. No sync.

Why: From World 8 on, about 1 Forge card in 4 is a short phrase, so students practice reading words in a group.

PASTE INTO AI STUDIO:

```
Task S-449: phrase cards. Do only this task. S-448 must already be built.

This is prewritten code: copy studio-code/S-449 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/PhraseCard.tsx: a new file. Copy it whole.
- src/lib/phraseCard.ts: a new file. Copy it whole.
- src/data/phrases.ts: a new file. Copy it whole.
- src/App.tsx, src/game/CanvasBattleEngine.ts, src/components/RuneForgePanel.tsx: use the .edits.txt file with the same name.
Do not copy S-449.patch or s447_449.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Phrase cards start in World 8. About 1 Forge card in 4 is a phrase of 3 to 5 words. It counts as two reads and pays for two words. No timer and no speed number. Every word can be tapped to hear it. (Mr. Scott and Claude, Dec 25, S-449)
- A phrase card always has a tap path: read it, hear three phrases, pick the match. With the mic a missed word turns amber and the student tries again. (Claude, Dec 25, S-449)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-449: phrase cards (studio-code/S-449)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Rift Edge, tap mode: within about 4 words a card shows a phrase such as "connect the two roads". Tap 1, 2 and 3 to hear the choices, pick the match, and it forges.
3. Speak mode: read a phrase aloud. It forges. Read one word wrong on purpose: that word turns amber.
4. Open any older level: no phrase cards.
5. Do not sync yet. Run S-450.

Claude tests after: Studio equals studio-code/S-449; s447_449.test.mts 12 of 12; `w8l1_words_play.py` cards, tap and mic at both sizes.

---

## S-450: Rift Edge clips: words, made-up words, word parts and seven rule lines

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L1 stage 3 (Build A, Words). Run after S-449. **Sync now.** Uses voice credits.

Why: The new words, tiles and rule cards need the recorded voice.

PASTE INTO AI STUDIO:

```
Task S-450: record 77 new clips into words2 and 7 rule lines into ui. Audio only: change no code. Do only this task. S-449 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and older rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has.
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w8l1-word-ipa.json in the rift-runners repo (77 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these:
   - The prefix must be heard clearly at the start of every word. combine, compare and compete start with kum. command and commit start with kuh.
   - concrete is KAHN-creet, loud at the start. transfer is loud at the end, trans-FER. import and transport are loud at the end. impulse, subway, subset, subtitle, interstate and transit are loud at the start.
   - condense and convince end in a clear s. confuse and impose end in a z sound.
   - exhale is eks-HALE. expel, exclude and exclaim start with ik. None of them has a gz sound.
   - submarine is sub-muh-REEN. indirect is in-duh-REKT. transaction is tran-ZAK-shun.
   - The 18 keys that start with syl: are word parts alone, short and clear. The "say" line shows the sound. No word before or after them. syl:pete is "peet". syl:tive is "tiv", never "tive" as in "hive". syl:ma is "muh". syl:rine is "reen".
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. Capital letters mark the loud part.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | conflimp | con-FLIMP | CON as in "contest" (kahn), then FLIMP: IMP as in "limp" /kɑnˈflɪmp/ | reflimp, flimp alone, comflimp |
   | comblap | com-BLAP | COM as in "common" (kahm), then BLAP: rhymes with "clap" /kɑmˈblæp/ | conblap, blap alone |
   | convump | con-VUMP | CON as in "contest" (kahn), then VUMP: UMP as in "jump" /kɑnˈvʌmp/ | comvump, vump alone, convamp |
   | inshog | in-SHOG | IN, then SHOG: rhymes with "dog" /ɪnˈʃɑɡ/ | imshog, shog alone, unshog |
   | implish | im-PLISH | IM as in "import", then PLISH: rhymes with "wish" /ɪmˈplɪʃ/ | inplish, plish alone |
   | inchib | in-CHIB | IN, then CHIB: rhymes with "rib" /ɪnˈtʃɪb/ | imchib, chib alone |
   | exclug | eks-CLUG | EKS as in "exit" with a clear ks, then CLUG: rhymes with "plug" /ɛksˈklʌɡ/ | subclug, clug alone, egzclug |
   | subflotch | sub-FLOTCH | SUB, then FLOTCH: rhymes with "blotch" /sʌbˈflɑtʃ/ | exflotch, flotch alone |
   | exvump | eks-VUMP | EKS as in "exit", then VUMP: UMP as in "jump" /ɛksˈvʌmp/ | subvump, vump alone |
   | interzump | inter-ZUMP | IN-ter as in "internet", then ZUMP: UMP as in "jump" /ɪntɚˈzʌmp/ | transzump, zump alone, enterzump |
   | transblap | trans-BLAP | TRANSS with a clear s, then BLAP: rhymes with "clap" /tɹænsˈblæp/ | interblap, blap alone, tranzblap |
   | interflimp | inter-FLIMP | IN-ter as in "internet", then FLIMP: IMP as in "limp" /ɪntɚˈflɪmp/ | transflimp, flimp alone |
2. The blind check must match the "ipa" part by part: the same vowels, the same prefix, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Rule clips, 7, recorded and packed into public/assets/audio/ui/sprite.mp3 and its manifest like the other rule clips. The text to say is below. Say each prefix as it sounds in a word, never the letter names.
   rule.con_com.v1: "Con and com mean together: connect, combine. In some words the meaning is hard to see." (con is kahn, com is kahm)
   rule.in_im.v1: "In and im can mean in: inhale, import."
   rule.im_not.v1: "In and im can mean not: inactive, impossible."
   rule.n_to_m.v1: "Before P, B or M, the N turns to M: import, combine." (here only, say the letter names)
   rule.ex_sub.v1: "Ex means out: exhale, export. Sub means under: submarine, subway." (ex is eks)
   rule.inter_trans.v1: "Inter means between: intersect, interrupt. Trans means across: transport, transfer."
   rule.phrase.v1: "Read the words in one group, the way you would say them."
5. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 77 more "en" clips than before you started (1167). None of the 77 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-451 records.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-450: Rift Edge clips: words, made-up words, word parts and seven rule lines (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 77 more clips and words/ is closed. If it left any clip out, tell Claude which ones.
2. In Rift Edge, tap a word: you hear the recorded voice. Miss a word on purpose: its rule card plays a recorded line.
3. **Sync now.** Then run S-451.

Claude tests after: words2 gains exactly the 77 keys at its end, nothing else moved; ui gains the 7 rule ids; words/ unchanged; check:audio.

---

## S-451: Rift Edge clips: tap choices, card words and phrases

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L1 stage 3 (Build A, Words). Run after S-450 is synced. **Sync now.** Uses voice credits.

Why: Students hear each tap choice, each word on a card, and the three phrases on a phrase card.

PASTE INTO AI STUDIO:

```
Task S-451: record 94 new clips into words2. Audio only: change no code. Do only this task. S-450 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has.
Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. There are three lists in the rift-runners repo: docs/drafts/w8l1-choice-ipa.json (22 keys), docs/drafts/w8l1-card-ipa.json (24 keys) and docs/drafts/w8l1-phrase-ipa.json (48 keys). Record every key in the three files except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these:
   - insult and refuse are loud at the end, the "do it" words: in-SULT, ree-FYOOZ with a z sound at the end. concept is KAHN-sept. polite is puh-LITE. compel is kum-PEL.
   - dense ends in a clear s. expose ends in a z sound.
   - outrun is out-RUN. island is EYE-lund. void is one beat.
2. The 48 phrases. The key is the whole phrase with its spaces, all lower case, for example "connect the two roads". One clip for each phrase.
   - Say each one as one smooth group, the way a person would say it. Normal speed, no pause between words, every word clear.
   - Do not make any word louder than the others. Two of the three phrases on a card differ by one word, and the voice must not give the answer away.
   - ion is EYE-un. iron is EYE-urn. last has the a of "cat"; lost has the o of "long".
   - a is said "uh" and the is said "thuh".
   - The blind check must hear every word of the phrase, in order, with none missing or changed.
3. The blind check for the single words must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
4. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
5. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 94 more "en" clips than before you started (1261 when S-450 left none out). None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-450 left out.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-451: Rift Edge clips: tap choices, card words and phrases (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 94 more clips. If it left any clip out, tell Claude which ones.
2. In Rift Edge, tap the choices on a word: each plays a recorded voice.
3. On a phrase card, tap 1, 2 and 3: each plays a whole phrase in one smooth voice.
4. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: words2 gains exactly the 94 keys, nothing else moved; s447_449.test.mts with CLIPS=1; rebuild the listening page, the mic test page and the learning card page (stage 4).

---

## S-452: Photon Cannon, Rift Wraith and Void Hulk

Status: ready
Prewritten code: yes, [studio-code/S-452](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-452)
Goes with: W8-L1 stage 5 (Build B, World). First in the batch. S-449 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-452: Photon Cannon, Rift Wraith and Void Hulk. Do only this task. S-449 must already be built.

This is prewritten code: copy studio-code/S-452 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-452.patch.
The three pictures are already in src/assets/images and the code points at them. Do not change them.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Photon Cannon sends one slow, wide blast of light, on the ground and in the air. No coat, shell or sand takes anything off it. No limit on how many. Both of its specialties, Photon Burst and Photon Lance, are open from the start. (Mr. Scott and Claude, Dec 25, S-452)
- The Rift Wraith follows the Sand Wraith rule: only light, true damage and Meteor hurt it until an Ion Beam hit makes it solid. Health 420. (Claude, Dec 25, S-452)
- The Void Hulk has 1,500 health, walks very slowly and wears thick plates. A slow does half as much to it. (Claude, Dec 25, S-452)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-452: Photon Cannon, Rift Wraith and Void Hulk (studio-code/S-452)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-453.

Claude tests after: Studio equals studio-code/S-452; s452_454.test.mts after S-454; saved plans of the older levels 0 moved.

---

## S-453: Rift Edge map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-453](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-453)
Goes with: W8-L1 stage 5 (Build B, World). Run after S-452. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-453: Rift Edge map, waves and health. Do only this task. S-452 must already be built.

This is prewritten code: copy studio-code/S-453 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/buildGround.ts, src/game/CanvasBattleEngine.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-453.patch.
Leave alone: every other file. The Rift Edge painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Edge has two rifts and two roads that run side by side with a glowing crack between them. They meet only at the camp. No tower stands on the crack or over the open rift. (Mr. Scott and Claude, Dec 25, S-453)
- Rift Edge health: Easy 0.12 with half the creatures, Normal 0.30, Hard 0.36, Expert 0.38 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here. (Claude, Dec 25, smart plans on the traced map, S-453)
- World 8 opens Arc Spear, Gamma Burst, Ion Storm and Ghost Round. Nothing is locked on Rift Edge. (Mr. Scott's reward rule, Dec 9; S-453)
- On Rift Edge the Rift label sits to the right of the first road, and the Rift Anchor badge up and to the left of the lamp. (Claude, Dec 25, S-453)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-453: Rift Edge map, waves and health (studio-code/S-453)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Rift Edge: your own map, two purple rifts, and two pale roads with a violet crack between them.
3. The label "The Rift" is to the right of the first road. "Rift Anchor 20/20" is up and to the left of the lamp.
4. Try to place a tower on the crack: the game says no.
5. Do not sync yet. Run S-454.

Claude tests after: Studio equals studio-code/S-453; `built_vs_draft.mts` 0 different; `w8l1_world_play.py` parts a and b; both labels at 1366 x 650 and 1093 x 500.

---

## S-454: Rift Edge scout reports

Status: ready
Prewritten code: yes, [studio-code/S-454](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-454)
Goes with: W8-L1 stage 5 (Build B, World). Run after S-453. **Sync now.**

Why: A scout report before Waves 2 to 7. In World 8 each question asks the student to work something out from the clues.

PASTE INTO AI STUDIO:

```
Task S-454: Rift Edge scout reports. Do only this task. S-453 must already be built.

This is prewritten code: copy studio-code/S-454 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-454.patch or s452_454.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 scout reports ask inference questions: each report leaves one thing unsaid, and the student works it out from the clues. (Claude, Dec 25, S-454)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-454: Rift Edge scout reports (studio-code/S-454)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Rift Edge to Wave 2: a scout report opens and asks "The ground shakes with each step. What can you tell about the hulk? It is ...".
3. **Sync now.** Then run S-455.

Claude tests after: Studio equals studio-code/S-454; s452_454.test.mts 7 of 7; `w8l1_world_play.py` 40 of 40 at both sizes.

---

## S-455: Rift Edge looks

Status: ready
Prewritten code: no (look only)
Goes with: W8-L1 stage 5. Run after S-454 is synced. **Sync now.**

Why: Claude's code draws a plain ball of light, a plain ring, and simple walks. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-455: Rift Edge looks. Do only this task. S-454 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-452 look".
1. The Photon Cannon's shot. A slow, round ball of pale gold light with a soft edge and a short soft tail. Move the start point so the ball leaves the mouth of the cannon in the picture, facing left and facing right. Photon Burst (specialty A): a bigger ball. Photon Lance (specialty B): a smaller, brighter ball.
2. The Photon Cannon's blast. One soft gold ring that opens to the exact edge of the blast and fades in half a second, with a light gold wash inside it. The size of the ring must stay the size of the blast, because it shows students what was hit. No white flash, no shaking screen.
3. The Rift Wraith. It drifts just above the ground with a slow sway and leans into its walk. Up to 4 violet wisps trail behind it and fade in 0.6 seconds. It must stay easy to see on the grey rock and on the pale road. When an Ion Beam makes it solid it gets the same steady violet-white edge as the Sand Wraith (solidVis).
4. The Void Hulk. A slow, heavy, four-legged walk: each step presses down, with a small puff of stone dust at the foot. It should look like the heaviest creature in the game. No shaking screen. Keep it at its present size or a little larger, never so large that it covers its own health bar.
5. How they fall. The Rift Wraith breaks up into violet mist. The Void Hulk settles and crumbles over about 0.6 seconds. Both soft, no bright flash.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): no wisps, no dust, no sway and no tail, and the blast is one thin ring that does not move. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-455: Rift Edge looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Photon Cannon on Rift Edge: the ball of light leaves the mouth of the cannon, the ring opens softly, and nothing flashes.
3. The hulk looks heavy and the wraith is easy to see on both roads.
4. You like how it looks. If one thing is off, tell AI Studio directly.
5. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the blast and both falls; calm motion; drawing cost; the ring equals the blast; both labels where S-453 put them.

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
