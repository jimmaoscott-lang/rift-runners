# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready, in this order:** S-538, sync, S-539, S-540, S-541, sync.

**S-535 to S-537 WAIT for Mr. Scott's yes (Dec 29): they change the World 1 scan as well as the final one. Do not run them until this line is gone.**

S-478 to S-508, S-510, S-511, S-515 to S-529 and S-531 to S-534 are built and tested (S-487, S-509, S-512 to S-514 and S-530 are cancelled). Do not run them again.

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

# Three small fixes from Mr. Scott's play (Dec 27 and 28)

Run in this order: S-538, sync, then S-539, S-540, S-541, and sync. About 10 minutes of your checking. Report: [Test 254](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

## S-538: Record four short clips

Status: ready
Prewritten code: no (audio only)
Goes with: finish list F4. **Sync now.** Uses voice credits: 4 clips.

Why: The crystal gauge tip has no recording, so the browser's robot voice says it. fradmulesh needs a new wrong choice with its own sound.

PASTE INTO AI STUDIO:

```
Task S-538: record 4 clips: 3 lines for ui and 1 made-up word for words3. Audio only: change no code. Do only this task.

First look in the manifests. A key on this list that is already there is done: skip it. If the voice limit stops you, pack what passed, leave the files whole, and name the keys that are left.

Files to change: public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, public/assets/audio/words3/sprite.mp3, public/assets/audio/words3/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/ and public/assets/audio/words2/ (closed), every other clip, the "es" Spanish audio and UI sounds.

Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. Three lines, at the end of the ui pack. The clip id comes first; give the voice only the text after it. Clear and friendly. The blind check must hear every word.
   tip.killCap.v1: When the crystal gauge is full, kills stop paying until the next wave. Read words in the Forge to earn more.
   hud.killFull.v1: Read to earn more!
   hud.killCrystals.v1: Kill crystals.
   In "Read to earn more", read rhymes with "need". Pause a little after the first sentence of the tip.
2. One made-up word, at the end of words3. Its key is gradmulesh. Skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (coaching in systemInstruction). Give the voice ONLY this text: GRAD-myoo-lesh
   It must sound like /ˈɡɹædmjulɛʃ/: three beats, loud on the first. GRAD rhymes with "bad". The middle is "myoo", as in "music". The end is LESH, rhymes with "mesh".
   It must NOT sound like fradmulesh, fredmulesh, gradual or graduation. The first sound is a strong g: if it could be mistaken for f, throw the take away.
   Try up to 5 times. If it still fails, leave it out and say so.
3. Clean and pack each clip like the other clips of its pack: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding. gradmulesh is shorter than 2.2 seconds.
4. Run npm run check:audio. words/ must still be closed at 33162477 bytes and words2/ at 20016237 bytes. words3/sprite.mp3 must show 36 "en" clips (35 before). The "en" list in ui/manifest.json must have 215 entries (212 before). None of the new keys may appear on a FAIL line.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-538: three crystal gauge lines (ui) and gradmulesh (words3)" with the check:audio summary.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; story cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says ui has 215 clips and words3 has 36, or names what is left.
2. **Sync now.** Then run S-539.

Claude tests after: `clip_scan.py --hear` (only four new clips, none changed).

---

## S-539: The learning card's light follows the voice

Status: ready
Prewritten code: yes, [studio-code/S-539](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-539)
Goes with: finish list F4, [Test 254](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 1. Uses no voice credits. No sync yet.

Why: The lights came on before the voice, stayed on after it, and did not move when a tile was tapped. Every learning card gets the fix.

PASTE INTO AI STUDIO:

```
Task S-539: the light on the learning card (Sound Rule) follows the voice. Do only this task.

This is prewritten code: copy studio-code/S-539 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Two files:
- audio.ts.edits.txt lists 20 FIND and REPLACE blocks for src/lib/audio.ts.
- SoundRuleModal.tsx.edits.txt lists 16 blocks for src/components/SoundRuleModal.tsx.
Apply the blocks in order; each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
What it does: a line, sound, tile or word on the card is lit from the moment its voice is heard until the voice goes quiet, both when the card plays by itself and when the student taps.
Leave alone: every other file, the words and look of the card, the pauses between sounds, and every clip.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- On the learning card a light is on only while its own sound is heard, in the automatic reading and on a tap. After the last word no tile stays lit. (Mr. Scott and Claude, Dec 29, S-539)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-539: the learning card's light follows the voice (studio-code/S-539)."

Must keep working: tapping any word, choice, sound tile and rune; slow blend; Hear it again; Show the rule; the Spanish rule tip; the scan's read-aloud; speech checking; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In any level, pick a wrong choice on purpose. The learning card opens. Each tile lights as you hear it and goes dark after.
3. After the voice ends, no tile is lit. Tap one tile: only that tile lights.
4. Go on to S-540. No sync yet.

Claude tests after: both files equal the tested files; `s539_cards.py` on every card; `s539_taps.py`.

---

## S-540: The crystal gauge tip waits its turn

Status: ready
Prewritten code: yes, [studio-code/S-540](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-540)
Goes with: finish list F4, [Test 254](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 2. After S-538 and S-539. Uses no voice credits. No sync yet.

Why: The first crystal gauge message used a robot voice and talked over the recorded one.

PASTE INTO AI STUDIO:

```
Task S-540: the one-time crystal gauge tip waits its turn and plays its recorded voice. Do only this task. S-538 and S-539 must be in: if tip.killCap.v1 is not in public/assets/audio/ui/manifest.json, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-540 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Four files of FIND and REPLACE blocks: audio.ts.edits.txt (src/lib/audio.ts, 4), App.tsx.edits.txt (src/App.tsx, 14), BattleHUD.tsx.edits.txt (src/components/BattleHUD.tsx, 2), CanvasBattleEngine.ts.edits.txt (src/game/CanvasBattleEngine.ts, 1).
Apply the blocks of each file in order; each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
What it does: the tip opens when no voice is speaking, the mic is closed and no other card is open. It waits for the word in the Forge to be forged, at most 12 seconds. Its words are now: "When the crystal gauge is full, kills stop paying until the next wave. Read words in the Forge to earn more."
Leave alone: every other file, the crystal cap in each world, all battle numbers, the look of the gauge and the tip, and every clip.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The one-time crystal gauge tip never talks over another voice, never opens on an open mic or in the middle of a try, and is said by Leda. It names no number, so one recording fits every world. (Mr. Scott and Claude, Dec 29, S-540)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-540: the crystal gauge tip waits its turn and uses its recorded voice (studio-code/S-540)."

Must keep working: the kill crystal gauge and its cap; the tip shows once and never again on that device; the Level 1 walkthrough; battle orders; scout reports; pause; speech checking; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a battle, tap the crystal gauge on the left. Leda says "Kill crystals". No robot voice.
3. The tip shows only once on a device, so you may not see it. Claude tests it.
4. Go on to S-541. No sync yet.

Claude tests after: the four files equal the tested files; `s540_tip.py`, `s540_steady.py` and `s540_mic.py` with the real clips.

---

## S-541: New wrong choices for gly and fradmulesh

Status: ready
Prewritten code: yes, [studio-code/S-541](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-541)
Goes with: the made-up word step of the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md). Last in the batch; **sync after it.** Uses no voice credits.

Why: You missed both by ear. The new choices start with a different sound: sly for gly, gradmulesh for fradmulesh.

PASTE INTO AI STUDIO:

```
Task S-541: new wrong choices for two made-up words. Do only this task.

This is prewritten code: copy studio-code/S-541 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. level1.ts.edits.txt lists 2 FIND and REPLACE blocks for src/data/level1.ts; each FIND appears once. Do not retype or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- Edit 1: gly gets glee and sly.
- Edit 2: fradmulesh gets fredmulesh and gradmulesh. Apply it only if gradmulesh is in public/assets/audio/words3/manifest.json. If it is not there, apply Edit 1 only and tell Mr. Scott.
Leave alone: every other file and line, and every clip.

Then run npm run lint, npm run build and npm run check:audio. Add a docs/SESSION-LOG.md entry: "S-541: new wrong choices for gly and fradmulesh (studio-code/S-541)."

Must keep working: tapping any word, choice, sound tile and rune; speech checking; Tap only mode; Spanish supports; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio says both edits are in.
2. **Sync**, then tell Claude. Claude rebuilds the sound-alike page and you listen to the two rows.

Claude tests after: `level1.ts` equals the tested file; every choice has a clip; the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html) rebuilt with the two rows tagged.

---

# ON HOLD, Mr. Scott decides Dec 30: the Rift Scan

**S-535 to S-537 WAIT for Mr. Scott's yes (Dec 29): they change the World 1 scan as well as the final one. Do not run them until this line is gone.**

The 64 new words, the fourth story and the fourth part ([plan and word list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). Run S-535, then S-536 and sync, then S-537 and sync. S-538 to S-541 and their syncs come first (the clip counts below expect them). The two recording prompts can wait for different days.

## S-535: The grown Rift Scan

Status: ON HOLD until Mr. Scott says yes
Prewritten code: yes, [studio-code/S-535](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-535)
Goes with: finish list F2. First in the batch. No sync.

Why: The scan must show whether a student learned the rules. Its old words come from the game's own lists, so practice alone would raise the score. It also stops at World 4.

PASTE INTO AI STUDIO:

```
Task S-535: the grown Rift Scan. Do only this task.

This is prewritten code: copy studio-code/S-535 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/riftScan.ts: replace the whole file with studio-code/S-535/riftScan.ts.
- src/lib/teacherReport.ts, src/components/RiftScanScreen.tsx, src/components/SettingsModal.tsx, src/data/endingWords.ts, src/data/prefixWords.ts, src/data/partWords.ts, src/data/latinWords.ts and src/data/greekWords.ts: use the .edits.txt file with the same name.
Do not copy s535.test.mts or make_scan_records.mts.
Leave alone: every other file, every level, word list, tap choice, sound file and number. The words of the levels do not change.

The new words have no recorded clip yet, so the computer voice says them for now. S-536 and S-537 record them. Record nothing in this task.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Scan (Mr. Scott and Claude, Dec 29, S-535; replaces the older Rift Scan lines where they differ): 64 real words the game uses nowhere else, 4 in each of 16 groups, no made-up words, and four stories. The start scan comes in four parts, after the first wins on W1-L1, W1-L2, W1-L3 and W1-L4, 10 cogs for each finished part. The end scan is the same test in one sitting, after the first win on Heart of the Rift (W8-L5). Never use a scan word in a level, tap choice, order, card or passage. Everything lives in src/lib/riftScan.ts; change it only through Claude.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-535: the grown Rift Scan, 64 real words, four stories, four parts (studio-code/S-535)."

Must keep working: every level, the Rune Forge, speech checking, voice fits, Spanish supports, Rift Seals, the skin shop, teacher settings, save data and the teacher report.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Settings, Teacher Tools, with a student code saved: "Baseline parts done" ends in "of 4".
3. Do not sync yet. Run S-536.

Claude tests after: Studio equals studio-code/S-535 (`apply_edits_check.py`); `s535.test.mts`; `s535.py` at 1366 x 768 and 1093 x 614; no other file moved.

---

## S-536: Record the 64 Rift Scan words and four lines

Status: ON HOLD until Mr. Scott says yes
Prewritten code: no (audio only)
Goes with: finish list F2. **Sync now.** Uses voice credits: 68 clips.

Why: A student may tap any word to hear it, and one of the three sound buttons is always the word itself.

PASTE INTO AI STUDIO:

```
Task S-536: record 68 clips: 64 words for words3 and 4 lines for ui. Audio only: change no code. Do only this task. S-535 must already be built.

How to spend the voice time. Do this before anything else, because the time may run out:
- First look in the manifests. A key on this list that is already there is done: skip it. If good takes from an earlier try are still in your workspace, use them and do not record them again.
- Order: the four ui lines first, then the 64 words in the order of the list.
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to 5 tries.
- If the voice limit stops you, stop there. Leave the packed files whole, run the check steps, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change: public/assets/audio/words3/sprite.mp3, public/assets/audio/words3/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/ and public/assets/audio/words2/ (closed), every other clip, the "es" Spanish audio and UI sounds.

Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. Four lines, into the ui pack at its end. The clip id comes first; give the voice only the text after it. Clear and friendly, with a short pause after each sentence. The blind check must hear every word.
   scan.part1of4: Gear check, part 1 of 4. A few words and one short story. There is no timer. One part comes after each of your first 4 levels, and each part you finish earns 10 cogs. Cogs buy skins for your towers.
   scan.part2of4: Gear check, part 2 of 4. A few words and one short story. There is no timer. Finish it to earn 10 cogs for skins.
   scan.part3of4: Gear check, part 3 of 4. A few words and one short story. There is no timer. Finish it to earn 10 cogs for skins.
   scan.part4of4: Gear check, part 4 of 4. A few words and one longer story. There is no timer. Finish it to earn 10 cogs for skins.
   Leave the older clips scan.part1, scan.part2, scan.part3 and scan.madeUp where they are.
2. Single words, 64, into words3. The list is docs/drafts/rift-scan-words-ipa.json in the rift-runners repo. Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound. All are real words.
   Watch these:
   - nab, dub, shrub and strobe end in a clear b. jog ends in a clear g. med, pond, greed and droid end in a clear d. Keep the last sound in each.
   - ping ends in the ng of "sing", with no hard g after it. yank ends in ng and k.
   - biz, haze and muse end in the z sound. lax, nix and hex end in k and s.
   - med is MED, one beat, never "medical". nook rhymes with "book". rue rhymes with "blue". jute rhymes with "boot". muse rhymes with "fuse".
   - bray rhymes with "day". scowl rhymes with "owl". sworn rhymes with "born". blare rhymes with "care". fawn rhymes with "lawn". jaunt rhymes with "haunt".
   - scrubbed is one beat and ends in b and d. donation is doe-NAY-shun. unload is un-LOAD. conform is con-FORM. transpose is trans-POZE. microfiber is MY-crow-fy-ber. geomagnetic is jee-oh-mag-NET-ick.
3. The blind check for a word must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. If a key still fails after 5 tries, leave it out, finish the rest and name it in your reply. Clean each word the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB, shorter than 2.2 seconds.
4. Run npm run check:audio. words/ must still be closed at 33162477 bytes and words2/ at 20016237 bytes. words3/sprite.mp3 must show 100 "en" clips (36 before). ui/manifest.json must have 219 (215 before). If you stopped early, each count is lower by exactly the number of keys you name as left. None of the new keys may appear on a FAIL line, except the 41 keys of docs/drafts/rift-scan-choices-ipa.json, which show as missing until S-537.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-536: the 64 Rift Scan words (words3) and four part lines (ui)" with the check:audio summary, the sizes of words3/sprite.mp3 and ui/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; story cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words3 has 100 clips and ui has 219. If it stopped early, sync what it has, and say "Run S-536" again when your voice time is back.
2. **Sync now.**

Claude tests after: `clip_scan.py --hear` (only the new clips, none changed); the speech checker on all 64.

---

## S-537: Record the scan's sound choices and the words of story 4

Status: ON HOLD until Mr. Scott says yes
Prewritten code: no (audio only)
Goes with: finish list F2. Last in the batch. **Sync now.** Uses voice credits: 41 clips.

Why: The sound buttons need their wrong choices, and every word of the new story can be tapped.

PASTE INTO AI STUDIO:

```
Task S-537: record 41 clips into words3. Audio only: change no code. Do only this task. S-536 must already be finished.

How to spend the voice time. Do this before anything else, because the time may run out:
- First look in the manifests. A key on this list that is already there is done: skip it. If good takes from an earlier try are still in your workspace, use them and do not record them again.
- Order: the 29 tap choices first, then the 12 story words, in the order of the list.
- Save as you go. After every 6 clips that pass, clean them, add them to the end of the sound file and the manifest, and check that the file still loads. Never hold more than 6 finished clips that are not packed.
- One pass over the whole list first, at most 2 tries a key. Then go back to the ones that failed, up to 5 tries.
- If the voice limit stops you, stop there. Leave the packed files whole, run the check steps, and tell Mr. Scott how many keys are done and the names of the keys that are left.

Files to change: public/assets/audio/words3/sprite.mp3, public/assets/audio/words3/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/ and public/assets/audio/words2/ (closed), every other clip, the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/rift-scan-choices-ipa.json in the rift-runners repo. Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound.
2. A key with a "say" text is made up. Skip Step 1 of docs/VOICE-RECORDING.md for it and go straight to Step 2. Give the voice ONLY the "say" text, never the key spelling. "hint" is coaching. "not" names what it must NOT sound like: if a take could be mistaken for a "not" word, throw it away.
3. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. nub ends in a clear b, yak in a clear k, yam and limp keep the m. If a key still fails after 5 tries, leave it out, finish the rest and name it in your reply. Clean each one the same way as the other word clips.
4. Run npm run check:audio. words/ must still be closed at 33162477 bytes and words2/ at 20016237 bytes. words3/sprite.mp3 must show 141 "en" clips (100 before). If you stopped early, the count is lower by exactly the number of keys you name as left. None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except keys you name as left.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-537: 29 Rift Scan sound choices and 12 story words (words3)" with the check:audio summary, the size of words3/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; story cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words3 has 141 clips. If it stopped early, sync what it has, and say "Run S-537" again when your voice time is back.
2. **Sync now.** Then tell Claude, who puts all 105 new sounds on the listening page for you.

Claude tests after: `clip_scan.py --hear`; `s535.test.mts` with CLIPS=1; the whole scan in the browser with clips; rebuild the listening page with a Rift Scan section (tag "Rift Scan"), then Mr. Scott listens.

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
