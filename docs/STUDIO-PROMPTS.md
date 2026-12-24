# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

## The mic batch from Mr. Scott's testing of S-430 (Dec 24, Test 189)

Three prompts, in this order: **S-431, S-432, S-433**. Run them after S-424 and S-425 (both are in the Studio, 80d5231). One sync, after S-433. The code was tested on Studio 80d5231, each prompt on top of the one before.

---

## S-431: Shifting Sands mic rule, the vowel with r (Dec 24, Test 189)

Status: ready
Prewritten code: yes, [studio-code/S-431](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-431)
Goes with: the mic batch from Mr. Scott's testing, first of three. S-425 must be built (it is, Studio 80d5231). No sync.

Why: Mr. Scott's own voice was accepted on "expert" for export. S-425 checks the loud vowel but skips the ten words whose vowel has an r. The checker scores that sound very low when it is wrong, so the mic can catch it.

PASTE INTO AI STUDIO:

```
Task S-431: Shifting Sands mic rule, the vowel with r. Do only this task. S-425 must already be built: if src/lib/speech.ts has no function named loudVowelSlip, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-431 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/partWords.ts (1 block), src/lib/speech.ts (3 blocks): use the .edits.txt file with the same name.
Do not copy S-431.patch or s431.test.mts.

What a student sees after this, in Shifting Sands only, on the mic:
- "expert" for export: the word is refused and the root card opens, as for any slip in a root.
- "affirdable" for affordable: the word is refused, the line reads "You got the ending. Check this part, then read the word again." and the ford tile lights up.
- When the mic is less sure, the word passes and the Forge asks one Sound check, as it already does for a doubtful sound.
- A word read right is as before.

Leave alone: every other file, the Forge screen, the Sound check screen, tap mode, every older level, the voice fits, the Spanish supports and save data. Add no clips. Change no number in the copied code.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- In Shifting Sands the mic also checks the vowel with r in ten words (export, report, perform, inform, portable, affordable, remarkable, departure, furniture, version). When the checker's clear first guess there is a sound of another family (er for or), a very low score is a miss and a middling score is one Sound check. (Claude, Dec 24, S-431)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-431: Shifting Sands mic rule, the vowel with r (studio-code/S-431)."
```

Done when (Mr. Scott checks, with a headset):
1. Lint and build pass, and AI Studio reports all 4 edits found.
2. Nothing to check by ear yet. Do not sync. Run S-432.

Claude tests after: Studio equals studio-code/S-431; `s431.test.mts` 7 of 7; `mic_same.mts` 0 different on older words.

---

## S-432: the missed tile, three fixes (Dec 24, Test 189)

Status: ready
Prewritten code: yes, [studio-code/S-432](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-432)
Goes with: the mic batch, second of three. S-431 must be built. No sync.

Why: Mr. Scott's testing of S-430: "auction" and "frocture" lit no tile; a lit tile stayed on into the next try's Sound check; and the mic check opened after three misread words that the mic had heard correctly.

PASTE INTO AI STUDIO:

```
Task S-432: the missed tile, three fixes. Do only this task. S-431 must already be built: if src/lib/speech.ts has no function named rVowelSlip, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-432 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts (2 blocks), src/components/RuneForgePanel.tsx (2 blocks): use the .edits.txt file with the same name.
Do not copy S-432.patch or s432.test.mts.

What a student sees after this, in Shifting Sands only, on the mic:
- A word with one tile before its ending (ac | tion, frac | ture): when the ending was heard and the first part was missed, that tile always lights up and plays, with the line "You got the ending. Check this part, then read the word again."
- The lit tile goes dark as soon as the student presses SAY IT again.
- A miss of that kind no longer counts toward the three misses that open the Quick Sound Check or show the "Mic trouble" button. Every other miss counts as before.

Leave alone: every other file. Pass and miss must not change for any word. Do not change the look of the lit tile, the Quick Sound Check screen, the Sound check, tap mode, the rule cards, the voice fits, the Spanish supports or save data. Add no clips.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- In Shifting Sands a word with one tile before its ending always lights that tile when the ending was heard and the first part was missed. The lit tile goes dark when the mic opens again. (Mr. Scott and Claude, Dec 24, S-432)
- A miss the mic placed before a heard ending is a reading slip. It does not count toward the three misses that open the Quick Sound Check. (Mr. Scott and Claude, Dec 24, S-432)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-432: the missed tile, three fixes (studio-code/S-432)."
```

Done when (Mr. Scott checks, with a headset):
1. Lint and build pass, and AI Studio reports all 4 edits found.
2. Nothing to check by ear yet. Do not sync. Run S-433.

Claude tests after: Studio equals studio-code/S-432; `s432.test.mts` 4 of 4; `s432_433_e2e.py` and `s430_e2e.py` all pass.

---

## S-433: a Battle Order waits for the word in the Forge (Dec 24, Test 189)

Status: ready
Prewritten code: yes, [studio-code/S-433](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-433)
Goes with: the mic batch, third of three. S-432 must be built. Sync after it.

Why: A Battle Order opened over the Forge while Mr. Scott was in the middle of "inspection", and the Forge kept talking under it. A student loses their place and hears help for a word they cannot see.

PASTE INTO AI STUDIO:

```
Task S-433: a Battle Order or scout report waits for the word in the Forge. Do only this task. S-432 must already be built: if src/components/RuneForgePanel.tsx does not hold the text "S-432", stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-433 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/RuneForgePanel.tsx (3 blocks), src/App.tsx (4 blocks): use the .edits.txt file with the same name.
Do not copy S-433.patch or s433.test.mts.

What a student sees after this, in every level with Battle Orders or scout reports:
- When a wave ends while the mic is open, a Sound check is up, or the word on screen has been missed and is not forged yet, the Battle Order or scout report does not open yet. The word stays on screen.
- As soon as that word is forged, the card opens.
- When no try is under way, the card opens at once, as before.
- If that word is the last one before the next wave, forging it starts the wave as it always has, and the order comes at the next gap.

Leave alone: every other file. Do not change which card comes, its words, its pay, its timing rules, the Rift Seal, the Forge screen, speech checking or save data. Add no clips.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- A Battle Order or scout report never covers a word in the middle of a try. It waits while the mic is open, a Sound check is up, or the word has been missed and is not forged yet, then opens. (Mr. Scott and Claude, Dec 24, S-433)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-433: a Battle Order waits for the word in the Forge (studio-code/S-433)."
```

Done when (Mr. Scott checks, with a headset):
1. Lint and build pass, and AI Studio reports all 7 edits found.
2. In Shifting Sands, read export as "expert". It is refused, or you get a Sound check. It does not forge straight away.
3. Read action as "auction". The ac tile lights up and you hear "ac". Press SAY IT again: the tile goes dark.
4. Misread three -tion words in a row, each with the ending right. The Quick Sound Check does not open.
5. Near the end of a wave, miss a word once and leave it. When the wave ends, no Battle Order covers it. Read the word right: the Battle Order opens.
6. Read export, action and perform right: each forges, as before.
7. Sync. Then tell Claude.

Claude tests after: Studio equals studio-code/S-433; `s433.test.mts` 3 of 3; `s432_433_e2e.py`, `w7l4_play.py`, `w7l4_words_play.py` and `s234_orders.py` all pass.

---

## W7-L4 Shifting Sands: Build C, sounds and one mic rule (stage 7, Dec 24, Test 188)

Two prompts, in this order: S-424, then S-425. The stage 6 test found nothing to fix in the level itself and no balance change. S-420 to S-423 and S-430 are tested and moved to the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

---

## S-424: eleven picked sounds, ready-made (no recording)

Status: ready
Prewritten code: yes, audio frames and one script, [studio-code/S-424](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-424)
Goes with: W7-L4 stage 7 (Build C). First in the batch. S-430 must be built. **Sync now.**

Why: Mr. Scott's listening found the blend sounds sl, sm, sn, fl, sk, sc, dr and tr clipped short, and the parts zhun and frac wrong. The part "ni" and the made-up word flimption had no clip. Claude cut and joined new ones from the game's own voice and Mr. Scott picked each by ear. AI Studio only adds the finished files.

PASTE INTO AI STUDIO:

```
Task S-424: add eleven ready-made sounds to the words2 sound pack. Audio files only. Do only this task. Do not record, re-encode, trim, measure or decode any audio.

Files to change: public/assets/audio/words2/sprite.mp3 (bytes added at the end), public/assets/audio/words2/manifest.json (12 values in "en"), public/assets/audio/words/manifest.json (8 entries removed from "en"), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/sprite.mp3 (closed, S-337: not one byte), every other manifest value, the "es" sections, public/assets/audio/ui/, levels and word lists.

The files are in studio-code/S-424 in the jimmaoscott-lang/rift-runners repo (main branch). Read its README.md first.

1. Copy the whole folder studio-code/S-424 to a temporary folder outside src/ and public/ (for example tmp-s424/). It holds s424-apply.mjs, s424-data.json and eleven .frames.mp3 files, each with a .b64.txt copy. If you can only read text, the .b64.txt files are enough: the script decodes them.
2. From the project root run: node tmp-s424/s424-apply.mjs tmp-s424
   The script checks every size and SHA-256 first. If it prints a line that starts with STOP, nothing was changed: tell Mr. Scott the whole line and stop.
3. It must print: S-424 done. words2/sprite.mp3 is 11377581 bytes, SHA-256 f81b7bccfd663522d48b5c8b8eef423eeff4437a175c55828591a6571387a494.
   words/manifest.json then has 3911 "en" clips and words2/manifest.json has 1064.
4. Delete the temporary folder. Do not keep the script or the frame files in the project.
5. If you cannot run the script, do the same by hand as the README's "By hand" paragraph says, and check the size and SHA-256 in step 3.
6. Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
   - The blend sounds sl, sm, sn, fl, sk, sc, dr and tr, the word parts zhun, frac and ni, and the made-up word flimption are cut and joined from the game's own Leda clips. Mr. Scott picked each one by ear. Do not record them again. (Mr. Scott and Claude, Dec 24, S-424)
7. Run npm run check:audio, npm run lint and npm run build. check:audio should show 199 problem clips, all older ones; none of these keys: snd:sl, snd:sm, snd:sn, snd:fl, snd:sk, snd:sc, snd:dr, snd:tr, syl:zhun, syl:frac, syl:ni, flimption. public/assets/audio/words/sprite.mp3 must still be 33162477 bytes.
8. Add a docs/SESSION-LOG.md entry: "S-424: eleven picked sounds added from studio-code/S-424; words2/sprite.mp3 11377581 bytes, SHA-256 checked."
```

Done when (Mr. Scott checks):
1. AI Studio reports "S-424 done" with 11377581 bytes, and lint and build pass.
2. In Shifting Sands, tap the tiles of explosion and fracture: "zhun" and "frac" sound right. Tap furniture's middle tile: you hear "ni".
3. Miss a World 2 blend word on purpose (slip, drop or trap): its blend sound is no longer cut short.
4. **Sync now.** Then run S-425.

Claude tests after: words2/sprite.mp3 SHA-256 equals s424-data.json; the 12 values and 8 removals and nothing else; check:audio; `w7l4_words_play.py` with CLIPS=1, 34 of 34; rebuild the listening page and the learning card page.

---

## S-425: Shifting Sands mic rule, the loud vowel

Status: ready
Prewritten code: yes, [studio-code/S-425](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-425)
Goes with: W7-L4 stage 7 (Build C). Run after S-424. S-430 must be built. Sync after it.

Why: "constriction" for construction passed on the mic in all five robot voices ([Test 187](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). The checker had scored the u low and named "ih" first, but an older rule took that for a weak vowel. The loud vowel of a word is never weak.

PASTE INTO AI STUDIO:

```
Task S-425: Shifting Sands mic rule, the loud vowel. Do only this task. S-430 must already be built: if src/lib/speech.ts has no function named missedPartTile, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-425 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/partWords.ts (1 block), src/lib/speech.ts (4 blocks): use the .edits.txt file with the same name.
Do not copy S-425.patch or s425.test.mts.

What a student sees after this, in Shifting Sands only, on the mic:
- "constriction" for construction: the word is refused. The line reads "You got the ending. Check this part, then read the word again." and the struc tile lights up, as S-430 does for any miss before the ending.
- When the mic is less sure about the loud vowel, the word passes and the Forge asks one Sound check, as it already does for a doubtful sound.
- A word read right is as before.

Leave alone: every other file, the Forge screen, the Sound check screen, tap mode, every older level, the voice fits, the Spanish supports and save data. Add no clips. Change no number in the copied code.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- In Shifting Sands the mic checks each word's loud vowel. When the checker's clear first guess there is another vowel (constriction for construction), a low score is a miss and a middling score is one Sound check. The Spanish voice fit keeps its near vowels. (Claude, Dec 24, S-425)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-425: Shifting Sands mic rule, the loud vowel (studio-code/S-425)."
```

Done when (Mr. Scott checks, with a headset):
1. Lint and build pass, and AI Studio reports all 5 edits found.
2. In Shifting Sands, read construction as "constriction". It is refused or you get a Sound check. It does not forge straight away.
3. Read construction, action and picture right: each forges, as before.
4. Sync. Then tell Claude.

Claude tests after: Studio equals studio-code/S-425; `s425.test.mts` 6 of 6; `mic_same.mts` 0 different on older words; `s430_e2e.py` all pass.

---

## S-411: Worlds 1 to 5 mic rule, a doubtful vowel opens the Sound check (Dec 24, Test 181)

Status: tested (Studio 1e670fa; Test 186, and Mr. Scott with a headset, Dec 24): the code equals studio-code/S-411 exactly. Do not run again.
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

## S-406: World 6 mic rule, second pass (Dec 24, Test 178)

Status: tested (Studio 1e670fa; Test 186, and Mr. Scott with a headset, Dec 24): the code equals studio-code/S-406 exactly. Do not run again.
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
