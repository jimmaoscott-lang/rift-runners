# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready, in this order:** S-510 (the Seal and Scan mic, no voice credits), S-503, sync, S-504, sync, then Batch B, World: S-505 to S-507, sync, S-508, sync. S-509 is ON HOLD. If the voice time is used up, skip S-503 and S-504 for now and run S-505 to S-508: they use no voice.

S-498 to S-502 are built and tested. Do not run them again. S-495, S-496 and S-497 are built and tested. World 8 Level 3, Hydra Pools, is closed. S-478 to S-486 and S-488 to S-497 are built and tested. Do not run them again. S-487 is cancelled.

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

# World 5: made-up words become tap only (Mr. Scott's choice, Dec 28)

Report: [Test 233](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). No voice time, no balance change.

## S-515: World 5 made-up words are tap only

Status: built, tested Dec 28 (equals the tested code, Test 238)
Prewritten code: yes, [studio-code/S-515](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-515)
Goes with: [Test 234](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Uses no voice credits. No sync of its own: it goes with the next sync.

Why: You could not say many of the World 5 made-up words, and the mic could not tell their r-sounds apart. Tapping fixes both. It also drops the 15 words whose choices you could not tell apart.

PASTE INTO AI STUDIO:

```
Task S-515: World 5 made-up words are tap only. Do only this task. S-512 must NOT be in the build; if it is, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-515 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. level1.ts.edits.txt lists 5 FIND and REPLACE blocks for src/data/level1.ts (W5_L1_RUNES, W5_L2_RUNES, W5_L3_RUNES, W5_L4_RUNES and the name list of W5_L5_RUNES); apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
What the blocks do: add noSpeak: true to 69 made-up words, remove 20 made-up words (shairt, crart, prorl, grort, drarf, frerf, crurch, sherl, shoarl, troarsh, slare, cheerf, glairl, thairt, pleerb, crairch, thorch, thorth, thoarth, turch), and take crart, prorl, frerf, glairl and slare out of the W5_L5_RUNES name list.
Leave alone: every other file and every other line. No clip, rate, pay, health, real word or tap choice changes. Speech checking of real words, Tap only mode, Spanish supports and save data must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- From World 5 on, made-up words are tap only (noSpeak): students hear them and pick by tapping, and the mic never asks for them. (Mr. Scott, Dec 28, S-515)
- 20 made-up words are removed from World 5: shairt, 15 whose tap choices Mr. Scott could not tell apart by ear, and 4 with a bad recording. Every tap choice of a made-up word must be easy to tell from the right word by ear; Mr. Scott checks them on the sound-alike page. (Mr. Scott, Dec 28, S-515)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-515: World 5 made-up words are tap only; 20 removed (studio-code/S-515)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Cinder Gate with the mic on. When a made-up word comes, you get tap choices and no mic.

Claude tests after: `src/data/level1.ts` equals the tested file; a browser play of World 5 with the mic on; the sound pages rebuilt.

---

# Worlds 6 and 7: wrong choices you can hear apart (Mr. Scott's sound-alike list, Dec 28)

Two prompts. S-516 records, S-517 swaps the choices in. Run S-517 only when S-516 has all 29 new choices. Report: [Test 234](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## S-516: Record 29 new wrong choices and 2 new takes

Status: built, tested Dec 28 (29 of 31 clips; mistivun and fridmulesh failed 5 tries, Test 237)
Prewritten code: no (audio only)
Goes with: S-517. **Sync now.** Uses voice credits: 31 clips. Blackout Hollow (S-503, S-504) comes first if your voice time is short.

Why: 31 wrong choices sounded the same as the right word to you, and gly and sny were bad takes.

PASTE INTO AI STUDIO:

```
Task S-516: record 31 clips into words2. Audio only: change no code. Do only this task.

How to spend the voice time. Do this before anything else, because the time may run out:
- Order: gly and sny first, then the 29 tap choices in the order of the list.
- gly and sny are in the words manifest already and are bad takes. Record them again: the new take goes into words2 and the old key comes out of public/assets/audio/words/manifest.json (a clip lives in one pack only; this is the one change allowed there). For the other 29, a key already in a manifest is done: skip it.
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to 5 tries.
- If the voice limit stops you, stop there. Leave the packed files whole, run steps 2 and 3, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/words/manifest.json (only to take out the old gly and sny keys), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, normal speed. Every key is a made-up word: skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (coaching in systemInstruction).
1. The list is docs/drafts/w6w7-choice-ipa.json in the rift-runners repo (31 keys). Record every key except _note, using the key exactly as the clip name. Give the voice ONLY the "say" text, never the key spelling. "ipa" is how it must sound, "hint" is coaching, and "not" names what it must NOT sound like.
   The whole point of these clips: each one must be easy to tell by ear from the word in its "not" line. Say the first beat loud and clear, with its vowel held a little. If a take could be mistaken for a "not" word, throw it away.
   - gly and sny: one beat, rhymes with "fly". Nothing after the vowel: no d, no t, no breath. The end must not be cut off.
   - jushed is one beat and rhymes with "rushed".
   - Three-beat words are loud on the first beat: SLIN-fay-tep, MISS-tie-vun, DOSS-tie-vun, FRID-myoo-lesh, TRUL-bay-zom, SKON-tie-vap, PLIM-pee-rist, SLOM-pee-rist.
2. Run npm run check:audio and report the count of "en" clips in words2 before and after.
3. Add a docs/SESSION-LOG.md entry: "S-516: N of 31 clips (new wrong choices for Worlds 6 and 7; gly and sny again)" with the names of any keys left.
```

Done when (Mr. Scott checks):
1. AI Studio says how many of the 31 are in and names any that are left.
2. Sync now. If some are left, say "Run S-516" again when you have voice time.
3. gly and sny: after the sync, play them on the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html).

Claude tests after: every key is in one manifest once; gly and sny have new lengths.

---

## S-517: 29 new wrong choices for made-up words of Worlds 6 and 7

Status: built, tested Dec 28 (equals the tested code, Test 238)
Prewritten code: yes, [studio-code/S-517](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-517)
Goes with: [Test 234](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Uses no voice credits. Sync after it.

Why: The choices you could not tell apart are swapped for ones with a clearer difference.

PASTE INTO AI STUDIO:

```
Task S-517: 29 new wrong choices for made-up words of Worlds 6 and 7. Do only this task. S-516 must be in (27 new choice clips; mistivun and fridmulesh are not needed here).

This is prewritten code: copy studio-code/S-517 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. level1.ts.edits.txt lists 14 FIND and REPLACE blocks for src/data/level1.ts; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
What the blocks do: change one or both names in the options list of 23 made-up words. Nothing else on those lines changes.
Leave alone: every other file and line, every clip (the old choice clips stay in the sound files). Speech checking, Tap only mode, Spanish supports and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- 29 wrong choices of made-up words in Worlds 6 and 7 were swapped because Mr. Scott could not tell them from the right word by ear. A wrong choice changes the vowel of the loud beat to a far-off vowel or the first consonant of the word. Claude writes every choice and Mr. Scott checks it by ear. (Mr. Scott and Claude, Dec 28, S-517)

Then run npm run lint, npm run build and npm run check:audio. Add a docs/SESSION-LOG.md entry: "S-517: 29 new wrong choices in Worlds 6 and 7 (studio-code/S-517)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync, then tell Claude. Claude rebuilds the sound-alike page and you listen to the 23 changed rows.

Claude tests after: `src/data/level1.ts` equals the tested file; every choice has a clip; the sound-alike page rebuilt; a browser play of one level of each world.

---

# World 5: made-up words that are too hard to say (Mr. Scott, Dec 27)

**CANCELLED (Mr. Scott, Dec 28: S-515 is the fix). Do not run S-512, S-513 or S-514.** Three prompts, in this order. S-512 uses no voice time and fixes the problem alone. S-513 and S-514 add the 24 real words; run S-514 only when S-513 has all 36 clips in. Report: [Test 230](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## S-512: World 5 loses 65 made-up words

Status: CANCELLED (Mr. Scott, Dec 28). Do not run
Prewritten code: yes, [studio-code/S-512](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-512)
Goes with: [Test 230](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. Uses no voice credits. No sync of its own: it goes with the next sync.

Why: You could not say crurch, prorl and 63 more. They come out of the game.

PASTE INTO AI STUDIO:

```
Task S-512: World 5 loses 65 made-up words. Do only this task.

This is prewritten code: copy studio-code/S-512 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. level1.ts.edits.txt lists 29 FIND and REPLACE blocks for src/data/level1.ts; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
What the blocks do: remove 65 lines from W5_L1_RUNES, W5_L2_RUNES, W5_L3_RUNES and W5_L4_RUNES, give W5_L5_RUNES a new list of 22 names, set runeRate to 0.15 on the five World 5 levels, and lower the hard and expert numbers in the balance line of each of those levels by 5%.
Leave alone: every other file and every other line. Do not delete any sound clip. Do not add made-up words. Real words, tap choices, waves, towers, Easy and Normal health, speech checking, Tap only mode, Spanish supports and save data must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 5 has 24 made-up words, down from 89: the rest were too hard to say out loud. Made-up words are 15% of the words in World 5, as in Worlds 6 to 8. (Mr. Scott, Dec 27, S-512)
- World 5 creature health on Hard and Expert is 5% lower on all five levels, because fewer made-up words pay fewer crystals: W5-L1 0.247 and 0.275, W5-L2 0.323 and 0.323, W5-L3 0.238 and 0.257, W5-L4 0.114 and 0.133, W5-L5 0.18 and 0.19. (Claude, Dec 27, S-512)
- A made-up word must be easy to say. From World 5 on: no r before an r-vowel, no l and no th after it, at most one consonant pair in the word, and it must not sound like a rude word. Claude writes and checks every made-up word; do not add one. (Mr. Scott and Claude, Dec 27, S-512)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-512: 65 made-up words removed from World 5; made-up words are 15% there (studio-code/S-512)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Cinder Gate (World 5 Level 1) for a minute or two. A made-up word comes up now and then, and it is one of larm, slarb, flark, shork, clorb, thord.
3. No sync yet if you go on to S-510, S-511 or S-503; it goes with the next sync.

Claude tests after: `src/data/level1.ts` equals the tested file; a browser play of all five World 5 levels at both sizes; the listening and mic test pages rebuilt.

---

## S-513: Record 36 clips for the new World 5 real words

Status: CANCELLED (Mr. Scott, Dec 28). Do not run
Prewritten code: no (audio only)
Goes with: S-514. **Sync now.** Uses voice credits: 36 clips. Run it after S-503 and S-504 if your voice time is short; Blackout Hollow comes first.

Why: The 24 real words that take the place of the made-up words need the recorded voice. Four have clips already.

PASTE INTO AI STUDIO:

```
Task S-513: record the clips that are missing from a list of 36, into words2. Audio only: change no code. Do only this task.

How to spend the voice time. Do this before anything else, because the time may run out:
- First look in the manifest. A key on this list that is already there is done: skip it.
- Order: the 20 real words first, then the 16 tap choices.
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to 5 tries.
- If the voice limit stops you, stop there. Leave the packed files whole, run steps 2 and 3, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, one word, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w5-swap-word-ipa.json in the rift-runners repo (36 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint.
   Watch these:
   - Every one is a single beat with an r-vowel.
   - hoarse sounds the same as "horse". fore sounds the same as "four". pore sounds the same as "pour". urn sounds the same as "earn".
   - rear rhymes with "near".
   - The 16 tap choices are made-up, except quark and larch. Give the voice the "say" hint as coaching, never the spelling alone. sporse and torse rhyme with "horse". spurse rhymes with "nurse". borge and vorge rhyme with "forge". burge rhymes with "urge". varge and parge rhyme with "large". tarse rhymes with "sparse". gorth rhymes with "north". quark rhymes with "park". quork rhymes with "fork". larch rhymes with "march". lorch rhymes with "porch". storve is "store" with a v at the end. garth is "gar" as in "garden" with the th of "thin".
2. Run npm run check:audio and report the count of "en" clips in words2 before and after.
3. Add a docs/SESSION-LOG.md entry: "S-513: N of 36 clips for the new World 5 real words" with the names of any keys left.
```

Done when (Mr. Scott checks):
1. AI Studio says how many of the 36 are in and names any that are left.
2. Sync now. If some are left, say "Run S-513" again when you have voice time.

Claude tests after: every key is in the manifest once; the listening page is rebuilt with a "Changed only" list for you.

---

## S-514: 24 real words take the place of the World 5 made-up words

Status: CANCELLED (Mr. Scott, Dec 28). Do not run
Prewritten code: yes, [studio-code/S-514](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-514)
Goes with: [Test 230](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Uses no voice credits. Sync after it.

Why: You asked for real words with academic value where the made-up words were.

PASTE INTO AI STUDIO:

```
Task S-514: 24 real words take the place of the World 5 made-up words. Do only this task. S-512 must already be built, and all 36 clips of S-513 must be in the words2 manifest. If either is missing, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-514 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Apply the FIND and REPLACE blocks in order; each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: level1.ts.edits.txt, 5 blocks. They add 24 real words to W5_L1_REAL_WORDS, W5_L2_REAL_WORDS, W5_L3_REAL_WORDS and W5_L4_REAL_WORDS and 12 names to W5_L5_REAL_WORDS.
- src/data/ellSpanish.ts: ellSpanish.ts.edits.txt, 1 block. It adds the 24 meanings.
Leave alone: every other file and line, every clip. Do not change a word, a tap choice or a meaning. Speech checking, Tap only mode, Spanish supports and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 5 has 24 more real words with school value (sparse, verge, purge, hoarse and others) in place of made-up words. (Mr. Scott, Dec 27, S-514)

Then run npm run lint, npm run build and npm run check:audio. Add a docs/SESSION-LOG.md entry: "S-514: 24 real words added to World 5 (studio-code/S-514)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and check:audio names none of the 24 words or their tap choices as missing.
2. Sync.

Claude tests after: both files equal the tested files; a browser play of the five levels at both sizes, mic and tap; the listening, mic test and learning card pages rebuilt.

---

## S-511: The speech checker's spelling for five made-up words

Status: built, tested Dec 28 (equals the tested code, Test 238)
Prewritten code: yes, [studio-code/S-511](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-511)
Goes with: [Test 229](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. Uses no voice credits. No sync of its own: it goes with the next sync. Run it before or after S-510; they touch different files.

Why: When you read "houn" and "thoab" right in World 4, the mic refused them. The checker was reading their spellings the wrong way.

PASTE INTO AI STUDIO:

```
Task S-511: the speech checker's spelling for five made-up words. Do only this task.

This is prewritten code: copy studio-code/S-511 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. level1.ts.edits.txt lists 5 FIND and REPLACE blocks for src/data/level1.ts; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
Each block changes only the azureRef of one made-up word: grob, plaip, houn, thoab, doip. Do not change w, tiles, options, vowelSound or any sound clip. Do not record anything.
Do not copy S-511.patch.
Leave alone: every other file and every other line. Speech checking rules, scoring, voice fits, Tap only mode, Spanish supports and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The azureRef of a made-up word is the spelling the speech checker reads, and Claude tests each one with voices. Do not add, change or "tidy" an azureRef without Claude. (Claude, Dec 27, S-511)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-511: the checker spelling of grob, plaip, houn, thoab and doip (studio-code/S-511)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. AI Studio says it changed five lines in one file.

Claude tests after: `src/data/level1.ts` equals the tested file; the mic test page is rebuilt.

---

## S-510: The Rift Seal and the Rift Scan keep the first and last words

Status: built, tested Dec 28 (equals the tested code, Test 238)
Prewritten code: yes, [studio-code/S-510](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-510)
Goes with: [Test 228](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. Uses no voice credits. No sync of its own: it goes with the S-503 sync.

Why: A student who starts reading right away, or taps Next while saying the last word, lost right words on the Seal and the Scan. Your own Seal lost four.

PASTE INTO AI STUDIO:

```
Task S-510: the Rift Seal and the Rift Scan keep the first and last words. Do only this task. The Studio must have S-502 or later.

This is prewritten code: copy studio-code/S-510 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/sealReading.ts, src/components/RiftSealScreen.tsx, src/components/RiftScanScreen.tsx: use the .edits.txt file with the same name.
Do not copy S-510.patch.
Leave alone: every other file. Speech checking, scoring, voice fits, Tap only mode, Spanish supports, save data, sentence cards and passage cards must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Rift Seal and the Rift Scan read with the Forge's mic, which opens when the passage shows. Nothing said after the press is thrown away, and after a tap on Next the mic keeps up to 0.45 seconds more for that sentence. Do not change this without Claude. (Claude, Dec 27, S-510)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-510: the Rift Seal and the Rift Scan keep the first and last words (studio-code/S-510)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On a Rift Seal, press the mic button and start reading at once. Tap Next as you say the last word of each sentence. At the end, no first or last word is marked.
3. Do not sync yet. Run S-503.

Claude tests after: Studio equals studio-code/S-510; `s298_s299.py` and `s510/s510_scan_play.py` at both sizes.

---

# Batch A, Words: Blackout Hollow (World 8 Level 4), what is left

S-500, S-501 and S-502 are in and pass ([Test 228](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). The first try at S-503 ran out of voice time and saved none of its 39 clips. Both voice prompts now save after every few clips, so a stop never loses more than a few. If one stops partway, sync what you have and run the same prompt again later: it records only what is missing.

---

## S-503: Blackout Hollow clips 1: words, made-up words and word parts

Status: built, tested Dec 28 (38 of 39 clips; syl:thy is left, Test 235)
Prewritten code: no (audio only)
Goes with: W8-L4 stage 3 (Build A, Words). Run after S-502. **Sync now.** Uses voice credits.

Why: The new words and tiles need the recorded voice.

PASTE INTO AI STUDIO:

```
Task S-503: record the clips that are missing from a list of 39, into words2. Audio only: change no code. Do only this task. S-502 must already be built.

How to spend the voice time. Do this before anything else, because the time may run out:
- First look in the manifest. A key on this list that is already there is done: skip it. If good takes from an earlier try are still in your workspace, use them and do not record them again.
- Order: the 20 real words, then the 12 made-up words, then the 7 word parts (syl:).
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to the number of tries given below.
- If the voice limit stops you, stop there. Leave the packed files whole, run steps 5 and 6, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has (1589 if none of the 39 is in yet).
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w8l4-word-ipa.json in the rift-runners repo (39 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these. Capital letters mark the loud part:
   - tuh-LEP-uh-thee (the th of thin), al-TIM-uh-ter, kuh-MYOO-nuh-kate, top-uh-GRAFF-ik, by-oh-dih-GRAY-duh-bul, my-crow-PLASS-tik, jee-oh-SIGH-unss, trans-LOO-sunt, in-ter-SEK-shun, aw-toe-kum-PLEET.
   - AW-toe-foe-kus, FOE-toe-shoot, FOE-toe-cop-eez, BY-oh-fyoo-ul, SUB-toe-tul, IM-uh-grate, IM-print, IN-ter-face are loud at the start.
   - inhabit is in-HAB-it. graphed is one beat and ends in the sounds f and t: "graft".
   - The 7 keys that start with syl: are word parts alone, short and clear. The "say" line shows the sound. No word before or after them. For syl:pa the vowel is very short. If one still fails after 5 tries, leave it out: Claude will cut it from a clip the game already has.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. The blind check may write one of these as two words; that is fine.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | comzump | com-ZUMP | COM as in "compare" said clearly, then ZUMP: UMP as in "jump" /kɑmˈzʌmp/ | zump alone, inzump |
   | teleclug | tell-uh-CLUG | TELL-uh as in "telephone", then CLUG: rhymes with "plug" /tɛləˈklʌg/ | clug alone, teleplug |
   | autoflimp | aw-toe-FLIMP | AW-toe as in "auto", then FLIMP: IMP as in "limp" /ɔtoʊˈflɪmp/ | flimp alone, autoblimp |
   | imvump | im-VUMP | IM as in "import", then a clear v: VUMP, UMP as in "jump" /ɪmˈvʌmp/ | vump alone, "in vump", "im bump" |
   | photoclug | foe-toe-CLUG | FOE-toe as in "photo", then CLUG: rhymes with "plug" /foʊtoʊˈklʌg/ | clug alone, photoplug |
   | microzump | my-crow-ZUMP | MY-crow as in "microchip", then ZUMP: UMP as in "jump" /maɪkɹoʊˈzʌmp/ | zump alone, microvump |
   | exshog | eks-SHOG | EKS as in "export", then SHOG: rhymes with "dog" /ɛksˈʃɑg/ | shog alone, "egg shog" |
   | subplish | sub-PLISH | SUB as in "subway", then PLISH: rhymes with "wish" /sʌbˈplɪʃ/ | plish alone, "publish" |
   | geovump | jee-oh-VUMP | JEE-oh, two full beats, then a clear v: VUMP /dʒioʊˈvʌmp/ | vump alone, a hard g, "geo bump" |
   | interclug | in-ter-CLUG | IN-ter as in "internet", then CLUG: rhymes with "plug" /ɪntɚˈklʌg/ | clug alone, interplug |
   | transvump | trans-VUMP | TRANS as in "transport", then a clear v: VUMP /tɹænsˈvʌmp/ | vump alone, "trans bump" |
   | plishmeter | PLISH-meeter | PLISH: rhymes with "wish", loud, then MEE-ter /ˈplɪʃmitɚ/ | meter alone, "publish meter" |
2. The blind check must match the "ipa" part by part: the same vowels, the same loud part, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. trans- may end in an s or a z sound. Up to 5 tries per key (8 for a made-up word); if a key still fails, leave it out, finish the rest and name it in your reply.
3. Length check, before packing: a clip must be shorter than 2.2 seconds after cleaning. Throw away a longer take, or a take with any extra words.
4. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
5. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 1628 "en" clips when all 39 are in, or fewer by exactly the number of keys you name as left. None of the 39 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-504 records.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-503: Blackout Hollow clips 1: words, made-up words and word parts (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 1628 clips and words/ is closed. If it stopped early, sync what it has, and say "Run S-503" again when your voice time is back.
2. In Blackout Hollow, tap a new word such as telepathy: you hear the recorded voice.
3. **Sync now.** Then run S-504.

Claude tests after: `clip_scan.py --hear` against the build before; words2 gains exactly the 39 keys at its end; words/ unchanged; check:audio; `clip_hear.py`.

---

## S-504: Blackout Hollow clips 2: tap choices, card words and the eight passages

Status: built, tested Dec 28 (all 60 clips, Test 236)
Prewritten code: no (audio only)
Goes with: W8-L4 stage 3 (Build A, Words). Run after S-503 is synced. **Sync now.** Uses voice credits.

Why: Students hear each tap choice, each word on a card, and the whole passage when they ask for it. The eight passages matter most: each one is the model of a smooth read.

PASTE INTO AI STUDIO:

```
Task S-504: record the clips that are missing from a list of 48 for words2 and 12 for ui. Audio only: change no code. Do only this task. S-503 must already be finished and synced.

How to spend the voice time. Do this before anything else, because the time may run out:
- First look in the manifest. A key on this list that is already there is done: skip it. If good takes from an earlier try are still in your workspace, use them and do not record them again.
- Order: the eight passages (step 4), the four card lines (step 5), then the 14 tap choices, then the 34 card words. Pack each passage as soon as it passes.
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to the number of tries given below.
- If the voice limit stops you, stop there. Leave the packed files whole, run steps 6 and 7, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and older rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has. Count the "en" clips in ui/manifest.json too (190 if none of the 12 is in yet).
Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. Single words, 48, into words2. There are two lists in the rift-runners repo: docs/drafts/w8l4-choice-ipa.json (14 keys) and docs/drafts/w8l4-card-ipa.json (34 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Watch these:
   - DED-uh-kate, kuh-MYOO-nuh-tee, SIM-puh-thee, dih-GRAY-duh-bul, tuh-POG-ruh-fee, IM-uh-grunt, im-PLOR, REE-sunt.
   - copies, beans, cools, crawls, hurts, intervals, jams, loads, numbers, pairs, trucks, waves and words each keep the s or z sound at the end. moths ends in the sounds th and s.
   - laughed is "laft", zapped is "zapt", one beat each. loaded is LOAD-id, translated is trans-LAY-tid, transferred is trans-FURD.
2. The blind check for a word must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply. A one-word clip must be shorter than 2.2 seconds after cleaning.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. The eight passages, one clip each, into the ui pack. The text is also in docs/drafts/w8l4-passage-ui.json. The clip id comes first; give the voice only the text after it, with its marks.
   passage.w8h01.v1: A scout sent a plan by telegraph at dawn. Did the captain confirm it? Yes, and the crew will construct a nova by the road.
   passage.w8h02.v1: The scouts have no telepathy. "Then communicate with a flag!" the captain said. Now each scout on the rim can connect with the camp.
   passage.w8h03.v1: Moths inhabit the floor of the hollow, and they jam any tower close by. One jammed the microchip in my camera! Now my report is incomplete.
   passage.w8h04.v1: The scout took up photography on the rim. "Did you include the drake?" the captain asked. The scout held up a print of one impolite drake.
   passage.w8h05.v1: It is subzero in the hollow at night. "Expect moths at dusk," the biologist said. They wake when the floor cools, and they come in swarms.
   passage.w8h06.v1: The camp trucks run on biofuel. Can the scouts explore the hollow and extend the map? A moth swarm is in the tank!
   passage.w8h07.v1: A glass drake has translucent plates, so no beam can hurt it. Did the altimeter show how high it flies? Yes, the scout graphed each trip.
   passage.w8h08.v1: The scout drew an infographic of the hollow. "Translate it for me!" the captain said. The graphics had no words at all.
   Read each one the way a good reader reads aloud to a friend: smooth, clear, at an easy speed, the whole passage in one take. Follow the marks. A short pause at a comma. The voice drops at a period and goes up at the end of a question. A strong voice at an exclamation mark, with no shouting. Words in quotation marks sound the way that person would say them, and the tag after them ("the captain said") is plain. Leave about 0.4 seconds between two sentences. a is said "uh" and the is said "thuh" ("thee" before a vowel is fine).
   The blind check must hear every word, in order, with none missing or changed. Each clip runs about 8 to 14 seconds. Do not cut a passage at a pause.
5. Four card lines, into the ui pack like the other rule clips:
   rule.passage_read1.v1: "First read. Get each word."
   rule.passage_read2.v1: "Second read. Keep the words and follow the marks."
   rule.passage_read3.v1: "Third read. Make it sound like speaking."
   rule.read_again.v1: "Good readers go back. The first read is for the words. The next read is for the sense and the sound."
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 1676 "en" clips when all are in and must stay under 20 MB. ui/manifest.json must have 202. If you stopped early, each count is lower by exactly the number of keys you name as left. None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-503 left out.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-504: Blackout Hollow clips 2: tap choices, card words (words2), eight passages and four card lines (ui)" with the check:audio summary, the sizes of words2/sprite.mp3 and ui/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 1676 clips and ui has 202. If it stopped early, sync what it has, and say "Run S-504" again when your voice time is back.
2. In Blackout Hollow, tap the speaker on a passage card: the whole passage plays, read smoothly, the way its marks ask.
3. Tap the line under the passage ("First read. Get each word."): a recorded voice reads it.
4. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: `clip_scan.py --hear`; words2 gains exactly the 48 keys and ui the 12 ids, nothing else moved; the passages on the `/passage` checker; `s500_502.test.mts` with CLIPS=1; rebuild the listening page (with the eight passages), the mic test page and the learning card page (with Read it again and the three lines), stage 4.

---

# Batch B, World: Blackout Hollow

Run S-505, S-506 and S-507, then sync. Run S-508, then sync. You can run this batch before or after you listen to the clips. Your three pictures are in the project already and match the art list.

## S-505: Nova Bomb, Gloom Moth and Prism Drake

Status: ready
Prewritten code: yes, [studio-code/S-505](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-505)
Goes with: W8-L4 stage 5 (Build B, World). First in the batch. S-502 must be built. No sync.

Why: The new tower and the two new creatures, with your three pictures.

PASTE INTO AI STUDIO:

```
Task S-505: Nova Bomb, Gloom Moth and Prism Drake. Do only this task. S-502 must already be built.

This is prewritten code: copy studio-code/S-505 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/data/loadoutGroups.ts, src/game/sprites.ts, src/balance/testPlans.ts, src/balance/planned/plannedCreatures.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-505.patch.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Nova Bomb loads for about six seconds, then one blast hits a very wide patch of road, on the ground and in the air. No coat, shell or shield takes anything off it. It can not aim at a hidden creature. No limit on how many. Both of its specialties, Supernova and Nova Shell, are open from the start. (Mr. Scott and Claude, Dec 27, S-505)
- The Gloom Moth crawls on the ground in swarms. Every 4 seconds it jams the closest tower within its reach (4.5) for 2 seconds. It can not jam a road trap or a Golem. (Mr. Scott and Claude, Dec 27, S-505)
- The Prism Drake flies and has plates. No beam can hurt it, and a beam tower never aims at it. (Mr. Scott and Claude, Dec 27, S-505)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-505: Nova Bomb, Gloom Moth and Prism Drake, with their three pictures (studio-code/S-505)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Rift Edge and Hydra Pools: they look and play as before. The new tower shows after S-506.
3. Do not sync yet. Run S-506.

Claude tests after: Studio equals studio-code/S-505; `s505_507.test.mts` after S-507; `w8l4_world_play.py` parts m, n and r at both sizes.

---

## S-506: Blackout Hollow map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-506](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-506)
Goes with: W8-L4 stage 5 (Build B, World). Run after S-505. No sync.

Why: Your painted map with its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-506: Blackout Hollow map, waves and health. Do only this task. S-505 must already be built.

This is prewritten code: copy studio-code/S-506 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-506.patch.
Leave alone: every other file. The Blackout Hollow painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Blackout Hollow has one rift and one road that makes an S across the floor of a sunken hollow. Towers stand on the floor or up on the rim. No tower stands on the slope. There is no deep water and no Net Boat. (Mr. Scott and Claude, Dec 27, S-506)
- Blackout Hollow health: Easy 0.3 with its own smaller waves, Normal 0.4, Hard 0.56, Expert 0.58 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here, and the Gamma Ray's glow does half. (Claude, Dec 27, smart plans on the traced map, S-506)
- The Rift label on Blackout Hollow sits on the rock beside the rift. (Claude, Dec 27, S-506)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-506: Blackout Hollow map, waves and health (studio-code/S-506)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Blackout Hollow: your own map, one purple rift, and one pale road in an S across the floor.
3. Try to place a tower on the dark slope: the game says "No tower can stand on the slope".
4. Place one tower on the floor beside the road and one up on the rim. When a moth comes by, the floor tower goes dim and says Jam. The rim tower keeps on.
5. Do not sync yet. Run S-507.

Claude tests after: Studio equals studio-code/S-506; `built_vs_draft.mts` 64 of 64; `engine_grid.py` 0 differ; `w8l4_world_play.py` parts a, e and v, also at 1366 x 650 and 1093 x 500.

---

## S-507: Blackout Hollow scout reports

Status: ready
Prewritten code: yes, [studio-code/S-507](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-507)
Goes with: W8-L4 stage 5 (Build B, World). Run after S-506. **Sync now.**

Why: Scout reports for Blackout Hollow. Each leaves one thing unsaid, and the question asks the student to work it out.

PASTE INTO AI STUDIO:

```
Task S-507: Blackout Hollow scout reports. Do only this task. S-506 must already be built.

This is prewritten code: copy studio-code/S-507 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-507.patch or s505_507.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-507: Blackout Hollow scout reports (studio-code/S-507)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Blackout Hollow to Wave 2: a scout report opens about a tower that went dark and one on the rim that kept on.
3. **Sync now.** Then run S-508.

Claude tests after: Studio equals studio-code/S-507; `s505_507.test.mts` 8 of 8; `tools/studio-tests/w8l4/world_all.sh` at both sizes.

---

## S-508: Blackout Hollow looks

Status: ready
Prewritten code: no (look only)
Goes with: W8-L4 stage 5 (Build B, World). Run after S-507 is synced. **Sync now.**

Why: Claude's code draws a plain shell and ring and gives the two creatures the walks of older ones. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-508: Blackout Hollow looks. Do only this task. S-507 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-505 look".
1. The Nova Bomb. While it loads, the pale core inside its glass shell grows slowly brighter, once, so a student can see when the next shot is near; it is dim again after the shot. The shell flies in a high, calm arc: dark smoky glass with a pale blue white core and a dark edge, and a soft shadow on the ground where it will land. Where it lands, one wide soft pale blue ring opens to the exact edge of the blast and fades once in 0.7 seconds, with a light wash inside. Keep the dark blue edge under the ring: without it students can not see pale blue on the pale road. Supernova (specialty A): a slightly larger shell. Nova Shell (specialty B): a smaller, denser shell and a tight ring. No flash, no white screen, no shaking screen.
2. The Gloom Moth. It crawls with its wings folded: small quick steps of its legs, its body low, its feelers moving a little. It never flies and never opens its wings. The moths of a swarm do not step in time with each other. Keep it at its present size, and easy to see on the dusty floor and the pale road.
3. The jam. When a moth jams a tower, one thin line runs from the moth to the tower and fades in 0.3 seconds, as the Hornet Drone's does. Keep the yellow line, the dim tower and the "Jam" badge exactly as the Hornet Drone has them, so students know them at once.
4. The Prism Drake. A lean, steady glide with slow wing beats, and its shadow on the ground below. Thin pale lines may shine softly along its glass plates as it turns. When a beam tower is near, nothing special shows: no beam ever aims at it.
5. The falls. A fallen moth folds its legs and fades to grey dust over about 0.5 seconds. A fallen drake glides down and its plates come apart into a few dull glass pieces that fade over about 0.6 seconds. No bright burst for either one.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): a still ring, no glow that grows, no sway and no shine. Keep it light enough for a school Chromebook: up to 10 moths can be on the road at once, so no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change how long a jam lasts. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Do not change src/components/PassageCard.tsx. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-508: Blackout Hollow looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Nova Bomb: you can see it load, the ring is easy to see on the pale road, and nothing flashes.
3. A moth swarm crawls and does not fly. A jammed tower goes dim with the Jam badge you know.
4. You like how it looks. If one thing is off, tell AI Studio directly.
5. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the loading glow, the ring, the jam and both falls; calm motion; the ring's contrast on the road (2.4 or more); drawing cost with a full Wave 7; both labels where S-506 put them.

---

# Batch C, Fixes and balance: Blackout Hollow

Claude adds the fix prompts here after your listening list (stage 4) and the stage 6 test. One prompt is written now, because one doubt is already known: the Lab's robot almost never wins Hard, and a student who only follows the Intel cards loses it.

## S-509: Blackout Hollow Hard health 0.56 to 0.54

Status: ON HOLD. Do not run unless Mr. Scott plays Hard and finds it too hard
Prewritten code: yes, [studio-code/S-509](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-509)
Goes with: W8-L4 stage 7 (Build C). S-507 must be built.

Why: 0.56 is the number the rule for strong players picks. 0.54 is the next step down and still inside that rule.

PASTE INTO AI STUDIO:

```
Task S-509: Blackout Hollow Hard health 0.56 to 0.54. Do only this task. S-507 must already be built.

This is prewritten code: copy studio-code/S-509 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use the .edits.txt file with the same name.
Do not copy S-509.patch.
Leave alone: every other file and every other number.

In "Mr. Scott's decisions" in BUILD.md, in the line that starts "Blackout Hollow health:", change "Hard 0.56" to "Hard 0.54".

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-509: Blackout Hollow Hard health 0.56 to 0.54 (studio-code/S-509)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Blackout Hollow on Hard feels hard and fair.

Claude tests after: Studio equals studio-code/S-509; smart plans on Hard; no other level moved.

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
