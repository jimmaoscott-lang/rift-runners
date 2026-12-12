# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

Finished and cancelled prompts are in `docs/archive/STUDIO-PROMPTS-ARCHIVE.md`. Do not run them again.
Archived: S-117, S-108, S-109, S-110, S-100, S-99, S-98, S-97, S-96, S-95, S-94, S-92, S-91, S-90 and every older prompt that was still in this file (moved Dec 6), S-114, S-115, S-116, S-106, S-107, S-101, S-102, S-103 (both versions), S-104, S-105, S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-08, S-09, S-10, S-11, S-12, S-13, S-14, S-15, S-16, S-21, S-22, S-24, S-26, S-27, S-28, S-30, S-31, S-32, S-33, S-34, S-36, S-37, S-38, S-39, S-40, S-41, S-42, S-56, S-56b, S-57, S-58, S-59, S-60, S-61, S-62, S-63, S-64, S-65, S-66, S-67, S-77, S-78, S-79, S-80, S-81, S-82, S-83, S-84, S-85, S-86, S-87.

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

## S-181: The silent k and w card says the right sound and key word

Status: ready (can run now; it does not need S-180)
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

## S-180: Re-record four sung vowel sounds (short a, short o, long a, long o)

Status: stopped (AI Studio got stuck twice, Dec 12; nothing synced). Replaced: Claude cut spoken candidates from words already in the game (studio-code/S-180); Mr. Scott picks on vowel-sound-pick.html, then Claude rewrites this prompt. Do not run the text below.
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's learning card check, Dec 12 ("it sounds like the sound is being sung"); Claude's measurements on Studio ae16243 (SESSION-LOG, Dec 12)

Why: these four sound clips are held on one flat note, so they sound sung. Each holds a single pitch for 0.44 to 0.60 seconds (under 1.3 semitones of movement; spoken vowels in the game fall 5 to 10). Short o sits at 262 Hz, far above the voice's speaking pitch (about 160 to 230 Hz). The sound tiles play these clips every time a student hears a word sound by sound, so a sung sound teaches a sound that is not in the word. A short vowel should also be short: a held short a starts to sound like a different vowel. Claude's call (reading instruction): short vowels clipped, about a quarter second; long vowels say the letter's name, spoken.

PASTE INTO AI STUDIO:

```
Task S-180: re-record 4 sound clips in public/assets/audio/words/sprite.mp3. Audio only. Do only this task. S-178 and S-179 must already be built and synced.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section only), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, every other word, choice, rune, order and sound clip (do not move or re-record them), the "es" Spanish audio, public/assets/audio/ui/, word lists and levels. Keep the same key names (snd:a, snd:o, snd:a_e, snd:o_e) and point them at the new takes; append the new takes to the end of the sprite so no other clip moves.

The four clips today are held on one flat note, so they sound sung. Record each again in Leda's voice, American English, as one short SPOKEN sound: normal speaking pitch (the same pitch as her rule lines), the pitch falling a little at the end the way a spoken word does. Never held, never sung, nothing added before or after it (no "uh" after, no consonant).
1. snd:a: short a, /æ/, the vowel in "at", "apple" and "map". Sound length 0.20 to 0.30 seconds.
2. snd:o: short o, /ɑ/, the vowel in "on", "hot" and "top". Sound length 0.20 to 0.30 seconds. It must not sound like the o in "go" or the aw in "saw".
3. snd:a_e: long a, /eɪ/, the name of the letter A, the vowel in "ape" and "cake". Sound length 0.35 to 0.50 seconds.
4. snd:o_e: long o, /oʊ/, the name of the letter O, the vowel in "open" and "home". Sound length 0.35 to 0.50 seconds.

If the voice holds or sings the bare sound, record the word "at", "on", "ape" or "oak" in a normal speaking voice and cut out only the vowel, ending before the consonant starts, with a 10 ms fade at each end. That is how the pure blend sounds were made.

Clean them the same way as the other sound clips: the sound starts within 0.03 seconds and rises from quiet (never cut in the middle of the sound), 0.12 seconds of quiet after it ends, peak at -3 dB.

Before packing, listen back to each take (or have the model write down what it hears and whether the pitch moves). If one is held, sung, too long or the wrong vowel, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; the Sound Rule card; speech checking; Spanish clips; save data. The sprite file must stay under 15 MB.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-180: re-recorded snd:a, snd:o, snd:a_e and snd:o_e spoken, not sung (Mr. Scott's learning card check)" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows 0 problem clips.
2. Sync now.
3. Learning card check (Ctrl + Shift + R): press the play button on "a /ă/ at" and "o /ŏ/ on" (short vowel box), "a_e" in the silent e box, and "ow /ō/ snow". Each sound is spoken and short, with no sung note.
4. In a World 1 battle, miss a word on purpose: the card's sound-by-sound blend sounds natural.

CLAUDE TESTS AFTER:
- `tools/rule-card-check/clip_check.py` on snd:a, snd:o, snd:a_e, snd:o_e: pitch span 3 semitones or more, median pitch 150 to 240 Hz, sound 0.20 to 0.30 s (short) and 0.35 to 0.50 s (long), no cut start or cut end, lead under 0.06 s.
- Every other words manifest entry unchanged (same start and length); listening page and learning card page rebuilt; the four show under Changed only.

---

## S-179: Re-record nine rule lines that start or end cut off

Status: built and synced (Studio f3daa41, Dec 12); Claude tests next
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

Status: built and synced (Studio f3daa41, Dec 12); Claude tests next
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

Status: built and synced (Studio f3daa41, Dec 12); Claude tests next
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

## S-174: Re-record four wrong sounds (bround, clouch, houn, snoun)

Status: tested (Test 86, Studio ff8e643)
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's listening check of The Mirror Shoals, Dec 11 (Studio eff4008). Run after S-173; sync after this prompt (end of the batch).

Why: Mr. Scott marked four clips wrong. All four are made-up ou runes whose ou must say the ow of "cow" and "out" (/aʊ/). A rune said wrong teaches the wrong sound for the new team. The sound spellings in docs/drafts/w4l2-word-ipa.json are right; only the recordings are wrong.

PASTE INTO AI STUDIO:

```
Task S-174: re-record 4 clips in public/assets/audio/words/sprite.mp3. Do only this task. S-173 must already be built.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, all other word and sound clips, the "es" Spanish audio, UI sounds and rule clips, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott listened to the current clips and marked them wrong. All four are made-up words (runes). In every one, "ou" says the vowel of "cow", "out" and "loud" (/aʊ/). It must never sound like the oo of "soup", the o of "go", or the short o of "hot".
1. "bround" /bɹaʊnd/. Rhymes with "round", "ground" and "found". br, ow, nd. Must not sound like "broond", "brond", "brawned" or "brand".
2. "clouch" /klaʊtʃ/. Rhymes with "couch", "pouch" and "slouch". cl, ow, ch. Must not sound like "clooch", "cloach", "clutch" or "clatch".
3. "houn" /haʊn/. Rhymes with "town", "down" and "brown". h, ow, n. There is no d at the end: it is "hound" without the d. Must not sound like "hound", "hoon", "hone" or "hon".
4. "snoun" /snaʊn/. Rhymes with "town", "down" and "clown". sn, ow, n. Must not sound like "snoon", "snone", "snon" or "snown-d".

If the voice keeps the wrong vowel with the plain spelling, give it a hint spelling for the take ("brownd", "clowch", "hown", "snown") and keep the clip's key name as it is (bround, clouch, houn, snoun).

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; the rule card; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-174: re-recorded bround, clouch, houn and snoun (ou as in cow)" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync (end of the batch: S-171 to S-174).
3. On the listening page (Ctrl + Shift + R), Changed only shows the four clips; each says ow as in cow.

CLAUDE TESTS AFTER:
- Only those four manifest entries change length; every other clip's length is unchanged; listening page shows the four under Changed only.

---

## S-171: The Mirror Shoals' final health, and remove a leftover picture

Status: tested (Test 86, Studio ff8e643)
Prewritten code: yes (one line, given below)
Goes with: W4-L2 stage 7 (Fixes and balance sitting, first prompt); Test 85 problems 2 and 4

Why: on AI Studio's traced roads, Expert at the draft 0.30 is much harder than Saltglass Shore (only the robot's best plan wins; its usual "good" plan wins under half). 0.29 brings it in line. Easy, Normal and Hard stay. Also, the World sitting left a 1.6 MB test picture (`.tmp_w4l2_grid.png`) in the project's top folder.

PASTE INTO AI STUDIO:

```
Task S-171: set The Mirror Shoals' final health and remove a leftover file. Do only this task.

1. In src/data/level1.ts find this exact line (it appears once):
W4_LEVEL2.balance = { easy: 0.25, normal: 0.33, hard: 0.285, expert: 0.3 };
   and replace it with:
W4_LEVEL2.balance = { easy: 0.25, normal: 0.33, hard: 0.285, expert: 0.29 }; // S-171 (Claude, Dec 11): final health on the traced roads.
2. Delete the file .tmp_w4l2_grid.png from the project's top folder. It is a leftover test picture; nothing uses it.
Leave alone: everything else in level1.ts and every other file.
3. In BUILD.md, Mr. Scott's decisions, replace the line that starts "The Mirror Shoals waves and health (S-170)" with: "The Mirror Shoals waves and health (S-170, S-171): final health Easy 0.25, Normal 0.33, Hard 0.285, Expert 0.29, start 580, set by Claude on the traced roads. Do not change without Claude."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-171: The Mirror Shoals final health (Expert 0.29); removed .tmp_w4l2_grid.png."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Mirror Shoals still opens and plays.

CLAUDE TESTS AFTER:
- The one line and the BUILD.md line equal the prompt; the png is gone; nothing else in src changed; golden plans `golden_eff4008_w4l2.json` replay unchanged.

---

## S-172: In a battle the difficulty only goes down; the win counts for the lowest difficulty used; Expert opens per level after a Hard win (logic)

Status: tested (Test 86, Studio ff8e643)
Prewritten code: yes (studio-code/S-172)
Goes with: Test 84 problem 1 (rank 2); CHECKLIST "Do soon"; Mr. Scott's decisions Dec 11. Run after S-171.

Why: today a student can play on Easy, press the difficulty button in the last wave and get the Expert badge and an Expert Level Report. Mr. Scott decided: in a battle the difficulty can go down, never up, and the win counts for the lowest difficulty used. With it, Expert opens on each level only after that level is won on Hard (Teacher Mode opens everything). This prompt is the logic; S-173 is the buttons' looks.

PASTE INTO AI STUDIO:

```
Task S-172: difficulty rules. Code only. Do only this task. S-171 must already be built.

Prewritten code: copy it exactly from studio-code/S-172 in the jimmaoscott-lang/rift-runners repo. Read its README.md first.
1. Add the new file src/lib/difficultyRules.ts, copied exactly from studio-code/S-172/difficultyRules.ts.
2. Apply studio-code/S-172/App.tsx.edits.txt to src/App.tsx (11 edits, in order; each FIND appears once). If a FIND is not in the file, stop and tell Mr. Scott.
Files to change: src/lib/difficultyRules.ts (new), src/App.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: TitleScreen.tsx, SettingsModal.tsx, BattleHUD.tsx (S-173 changes their looks), the battle engine, src/balance/, every level, save data format, speech, Spanish supports.

3. In BUILD.md, Mr. Scott's decisions, add:
   "Difficulty in a battle (Mr. Scott, Dec 11; S-172): during a battle the difficulty can go down, never up, from any button (the battle button steps down one and stops at Easy; Settings cannot raise it). The win is saved under the lowest difficulty used. Before a battle it changes freely. Rules live in src/lib/difficultyRules.ts. Do not change without Claude."
   "Expert lock (Mr. Scott, Dec 11; S-172): Expert opens on a level after that level is won on Hard (or was already won on Expert). Easy, Normal and Hard are open from the start. Teacher Mode opens everything. A battle picked on Expert where it is locked starts on Hard and says why."
   "Skins (Mr. Scott, Dec 11): tower and Rift Anchor skins are coming: looks only, a shop where every skin and price shows, a separate credit earned by winning levels, a few rare skins for hard feats. No loot crates, no random draws. Wait for Claude's prompts."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-172: difficulty only goes down in a battle, win counts for the lowest difficulty used, Expert opens per level after a Hard win (logic), from studio-code/S-172."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Pick Expert on a level you have not won on Hard and press Jump Straight to Battle: the battle is on Hard and a message says "Expert opens after you win this level on Hard. This battle is on Hard."
3. In a battle on Hard, press the difficulty button next to Pause: it goes to Normal, then Easy, then says "Easy is the lowest difficulty." It never goes up.
4. Normal battles play as before.

CLAUDE TESTS AFTER:
- difficultyRules.ts equals studio-code byte for byte; App.tsx equals the edits applied (S-173's looks aside); test_difficultyRules.mts 8 of 8; s172_difficulty.py 14 of 14 at both sizes.

---

## S-173: The difficulty buttons show the new rules (Expert lock, down only)

Status: tested (Test 86, Studio ff8e643)
Prewritten code: no (looks only; the rules come from S-172's src/lib/difficultyRules.ts)
Goes with: S-172. Then S-174; sync once after S-174 (end of the batch).

Why: S-172 makes the rules work. Students also need to see them: which Expert is locked and why, and that a battle's difficulty only goes down.

PASTE INTO AI STUDIO:

```
Task S-173: show the difficulty rules on the buttons. Looks only. Do only this task. S-172 must already be built.

Use the functions and text in src/lib/difficultyRules.ts (from S-172). Do not change that file, App.tsx's difficulty logic, the battle engine or save data.
Files to change: src/components/TitleScreen.tsx, src/components/SettingsModal.tsx, src/components/BattleHUD.tsx, and src/App.tsx only to pass one new prop (step 2). Then BUILD.md and docs/SESSION-LOG.md.

1. Title screen difficulty buttons (TitleScreen.tsx):
   - Expert open on the shown level = isExpertOpen(progress.levelDifficultyStars, activeLevel.id, teacherMode).
   - When Expert is not open: the Expert button shows a small lock icon, and its second line says "win Hard" (DIFFICULTY_TEXT.expertLockedShort) in place of "not yet". Tapping it does not change the difficulty; it shows "Win this level on Hard to open Expert." (DIFFICULTY_TEXT.expertLocked) under the buttons, where the difficulty description shows now.
   - When the saved difficulty is Expert but Expert is not open on the shown level, show Hard as the selected button (difficultyForLevel gives the one the battle will use).
   - Keep the button sizes and the "✓ won" and "not yet" lines as they are.
2. Settings (SettingsModal.tsx): App.tsx passes a new prop inBattle={state.scene === 'battle'}.
   - In a battle, the buttons above the current difficulty are turned off (dimmed, not clickable), with this line under them: "In a battle, difficulty can only go down." (DIFFICULTY_TEXT.battleOnlyDown).
   - Expert is also turned off when it is not open for the level shown (isExpertOpen with the level prop and teacherMode), with the line "Win this level on Hard to open Expert."
3. Battle button next to Pause (BattleHUD.tsx): change only its title text to: "Difficulty: <label>. <description> Press to lower it. In a battle, difficulty can only go down." At Easy, dim the button a little (still clickable; it shows the "Easy is the lowest difficulty." message).
4. Every new text is readable at 1093 x 614 and does not cover other buttons. Lexend, as the rest of the panel.
5. In BUILD.md section 4 add: "Difficulty buttons (S-173): Expert shows a lock and 'win Hard' until the level is won on Hard; in a battle Settings turns off the difficulties above the current one; the battle button lowers the difficulty."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-173: difficulty buttons show the Expert lock and the down-only rule."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On the title screen, a level you have not won on Hard shows Expert with a lock and "win Hard". Tapping it shows "Win this level on Hard to open Expert." A level you won on Hard shows Expert open.
3. Turn on Teacher Mode: every Expert button opens.
4. In a battle on Normal, open Settings: Hard and Expert are dimmed with "In a battle, difficulty can only go down." Easy still works.
5. Run S-174 next, then sync once.

CLAUDE TESTS AFTER:
- PART=all s172_difficulty.py at both sizes; title and Settings screenshots at both sizes; no other file changed.

---

## S-166: Teach the vowel teams igh, oa, ow and ou, and add World 4 Level 2, The Mirror Shoals (words, runes, tap choices)

Status: tested (Test 85, Studio eff4008)
Prewritten code: yes (studio-code/S-166)
Goes with: W4-L2 stage 3 (Words sitting, first prompt); docs/BRIEF-W4-L2.md section 9; docs/WORD-PLAN.md "W4-L2"

Why: The Mirror Shoals teaches igh, oa, ow and ou. ow is the first spelling with two sounds (snow and cow), so every ow word carries its own sound, and the rule card teaches "try one sound; if it is not a word you know, try the other." ou and the cow sound of ow need a new sound key, `ow_cow`. Claude wrote and tested all of it. The level borrows Saltglass Shore's map, waves and health until the World sitting (S-168 to S-170), so the words can be heard first.

PASTE INTO AI STUDIO:

```
Task S-166: teach the game the vowel teams igh, oa, ow and ou, and add World 4 Level 2, The Mirror Shoals. Code only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-166 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change (all from the edit files): src/lib/speech.ts (11 edits), src/data/level1.ts (7), src/data/ellSpanish.ts (3), src/components/SoundRuleModal.tsx (2), src/lib/audio.ts (2), src/components/BattleHUD.tsx (1), src/components/QuickVoiceCheckModal.tsx (1), src/game/sprites.ts (1). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other level and word list, the battle engine, src/balance/, audio files, save data, every existing rule card, speech rule and Spanish tip.

1. Apply the edit files above.
2. Nothing to record: the four rule clips, the ow_cow sound clip and the word clips come in S-167. Until then the game uses the computer voice for them. That is expected.
3. In BUILD.md section 4 C add: "Vowel teams igh, oa, ow, ou (S-166): igh wants long i, oa long o, ou the ow of cow (/aʊ/), all from the word's own pattern, never Azure's guess. ow has two sounds: each ow word's vowelSound says which (o_e for snow, ow_cow for cow), and speech, the tile sound and the sound card follow it. A final se tile says s (house, mouse)."
4. In BUILD.md, Mr. Scott's decisions, add:
   "World 4 Level 2 The Mirror Shoals teaches igh, oa, ow and ou. Each team word sets vowelSound to i_e, o_e or ow_cow; ow words use o_e (show, low, grow, slow, throw, snow, bowl, own) or ow_cow (how, now, down, town, brown, crown, crowd). No ow runes. (Claude, Dec 11, S-166)"
   "W4-L2 (Mr. Scott, Dec 11): the Laser never aims at a Mirror Crab, and the Mirror Crab's intel card says why; towers can be built on the island in the Mirror Pool; both rifts open from Wave 1."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-166: vowel teams igh, oa, ow, ou (rule cards, speech, tile sounds, voice checks, Spanish tips, the ow_cow sound key) and World 4 Level 2 The Mirror Shoals (59 words, 22 runes) with a borrowed map, from studio-code/S-166."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The World 4 tab shows The Mirror Shoals after Saltglass Shore. It opens (Teacher Mode unlock if needed) and the lock bar shows igh, oa, ow and ou.
3. Tap a word: it shows tiles like n | igh | t. (Its voice is the computer voice until S-167; that is expected.)
4. Saltglass Shore and World 1 to 3 levels open and play as before.

CLAUDE TESTS AFTER:
- Every file equals studio-code/S-166 applied to c5ed3b8, byte for byte.
- Word dump of w4-l2 equals tools/studio-tests/w4l2_list.py word for word; earlier word data unchanged; s166.test.ts 7 of 7; mic fixtures unchanged.

---

## S-167: The Mirror Shoals battle orders, and its clips (words, orders, rule cards, the ow sound)

Status: tested (Test 85, Studio eff4008)
Prewritten code: yes for the orders (studio-code/S-167); the clips are AI Studio's
Goes with: W4-L2 stage 3 (Words sitting, second prompt); docs/W4-L2-ORDERS.md. Sync now.

Why: The Mirror Shoals gets its own 48 battle orders, and every new word, choice, rune, order word and rule line needs a recorded clip, plus one new sound clip: the ow of cow, for ou and half the ow words. This is the big audio prompt of the level.

PASTE INTO AI STUDIO:

```
Task S-167: add The Mirror Shoals' battle orders, then record the World 4 Level 2 clips. Do only this task. S-166 must already be built.

Part A, code (prewritten): copy studio-code/S-167/battleOrders.ts.edits.txt into src/data/battleOrders.ts exactly (1 edit). Read studio-code/S-167/README.md first.

Part B, clips (yours). Voice Leda for every word, as in BUILD.md section 5. Pack word clips and the sound clip into public/assets/audio/words/sprite.mp3 and its manifest; rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 197: every word, tap choice, rune and rune choice of The Mirror Shoals that has no clip yet. The list and how each one sounds: docs/drafts/w4l2-word-ipa.json in the rift-runners repo (sound spellings in IPA). Watch the made-up words: lou, grou, slou, snou, oun and chout say the ow of cow (lou rhymes with how, oun with town); hoa and noa say long o (like hoe and no); runes rhyme with real words (jight like night, smoal like coal, houn like town).
2. Order word clips, 12: all, be, come, crow (the bird), flock, glass, hound, I, or, shine, soak, they.
3. Sound clip, 1, key snd:ow_cow in the words manifest: the vowel sound alone that you hear in cow and out (/aʊ/), the same length and loudness as the existing snd:o_e clip. Just the sound, no word.
4. Rule clips, 4, with exactly this text:
   rule.igh.v1: "When i, g and h sit together, they say long i, like in night. You do not hear the g or the h."
   rule.oa.v1: "When o and a sit together, they say long o, like in boat. You do not hear the a."
   rule.ow.v1: "The letters o and w can say long o, like in snow, or ow, like in cow. Try one sound. If it is not a word you know, try the other."
   rule.ou.v1: "When o and u sit together, they usually say ow, like in out."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-167: The Mirror Shoals battle orders (48, studio-code/S-167); 197 word clips, 12 order clips, the ow_cow sound clip and 4 rule clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In The Mirror Shoals, tap a few words and runes (night, coach, snow, down, cloud, smoal): each plays a clip, not the computer voice. Down and cloud say ow; snow says long o. Tap the ou tile in cloud: you hear the ow sound alone. Miss a word: its rule card plays the new rule line.
3. Sync now (this adds audio).
4. Then stage 4: Claude rebuilds the listening page; tick Changed only, Play changed, mark Wrong, Copy my list, paste it to Claude.

CLAUDE TESTS AFTER:
- battleOrders.ts equals studio-code/S-167 applied, byte for byte; s167.test.ts 4 of 4; s166.test.ts with CLIPS=1 (the ow_cow clip exists).
- Every word, choice, rune, order word, snd:ow_cow and the four rule ids have a manifest entry; no older clip moved; listening page rebuilt.

---

## S-168: The Mirror Shoals gets its own map (two rifts, the Mirror Pool, the tide tower)

Status: tested (Test 85, Studio eff4008)
Prewritten code: no (wire the banked painting and trace the roads; Claude scores the trace at stage 6)
Goes with: W4-L2 stage 5 (World sitting, first prompt); brief section 1. Sync now.

Why: the level still borrows Saltglass Shore's map. Its own map has two roads that wind across the sandbars, meet at the top of the round Mirror Pool, split down its two shores, meet again below it and run to the tide tower. The roads share only 20% (Saltglass Shore 42%), so one kill box does not cover everything.

PASTE INTO AI STUDIO:

```
Task S-168: give The Mirror Shoals (W4_LEVEL2 in src/data/level1.ts) its own map. Do only this task. S-166 and S-167 must already be built, and the painting src/assets/images/map_w4_l2_mirror_shoals_<number>.jpg must be in the project (banked from docs/ART-LIST-W4.md).

Files to change: src/data/level1.ts (W4_LEVEL2 only: add the map fields listed below directly after the line "  name: 'The Mirror Shoals'," inside it), src/game/sprites.ts (the 'w4-l2' MAP_URLS line only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in W4_LEVEL2 (words, towers, locks, waves, health), every other level, src/balance/, the battle engine.

1. backdropImage: the banked painting's path, and point MAP_URLS 'w4-l2' at the same file.
2. Trace the two painted roads down their middle, as [u, v] fractions of the picture's width and height (1400 x 782), 15 to 30 points each, like other levels' pathUv:
   - pathUv: starts in the middle of the west sea cave rift, follows the west road to the top of the pool, then down the pool's WEST shore, then the shared road to the middle of the tide tower's rock.
   - extraPathsUv: [ <one list> ]: starts in the middle of the east rift over the shallows, follows the east road to the top of the pool, then down the pool's EAST shore, then the shared road to the tide tower.
   - Where the roads run together (the short piece at the top of the pool, and from the bottom of the pool to the tower), both lists must use the exact same points (copy them).
   - The layout they should follow (from the brief): west road (0.04, 0.50), (0.10, 0.34), (0.20, 0.24), (0.30, 0.34), (0.24, 0.46), (0.32, 0.54), (0.42, 0.36), top of the pool (0.50, 0.40), (0.50, 0.46), west shore (0.42, 0.54), (0.42, 0.70), (0.46, 0.78), bottom (0.50, 0.80), (0.60, 0.84), tower (0.72, 0.80). The east road mirrors it: (0.96, 0.50), (0.90, 0.34), (0.80, 0.24), (0.70, 0.34), (0.76, 0.46), (0.68, 0.54), (0.58, 0.36), (0.50, 0.40), (0.50, 0.46), east shore (0.58, 0.54), (0.58, 0.70), (0.54, 0.78), (0.50, 0.80), then the same points to the tower. Trace what is painted; where the painting differs from these numbers, follow the painting.
3. riftUv: the west rift's middle. extraRiftsUv: [ [u, v] of the east rift's middle ]. campUv: the last point of both roads (the tide tower's rock). wardenUv: open sand next to the tower's rock, not on a road.
4. noBuildPolys (each with a label): the cliff and cave around the west rift; the reef rocks around the east rift; the tide tower's rock. Keep them tight. The sand, the shallows, the pool and the island in the middle of the pool stay buildable (Mr. Scott, Dec 11: towers can go on the island). Keep the bottom-left Locks bar corner clear as usual. riverUv: [].
5. Do not add pads; The Mirror Shoals keeps Free Placement.
6. In BUILD.md, Mr. Scott's decisions, add: "The Mirror Shoals map (S-168): two roads traced on the painting; they share every point at the top of the Mirror Pool and from the bottom of the pool to the tide tower; the island and the pool are buildable."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-168: The Mirror Shoals map and two traced roads."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play The Mirror Shoals on Easy. From Wave 1 creatures come out of both rifts, walk on the painted roads, meet at the top of the pool, split down both sides and reach the tide tower.
3. Towers cannot be placed on either road, the rift rocks or the tower's rock; they can be placed on the sand and on the island in the pool.
4. Sync now.

CLAUDE TESTS AFTER:
- Overlay the traced roads on the painting; two-road coverage score (tools/power-plan/step8w4l2/mapcand.mts, target 0.9 to 1.1, sketch 0.93), shared road and longest straight.

---

## S-169: The Laser Turret, the Mirror Crab and the Deep Lurker

Status: tested (Test 85, Studio eff4008)
Prewritten code: yes for every rule and number (studio-code/S-169); the sprite paths and the beam's look are AI Studio's
Goes with: W4-L2 stage 5; brief sections 3 and 4

Why: the World sitting's tower and creatures. The Laser Turret locks a beam on one creature and heats up the longer it holds (the tank melter). The Mirror Crab reflects lasers, so a Laser never aims at one (Mr. Scott, Dec 11) and its intel card says why. The Deep Lurker is the slow, heavy tank. The Balance Lab gets the same skip rule, both creatures' Intel entries and the Laser in its lists.

PASTE INTO AI STUDIO:

```
Task S-169: add the Laser Turret, the Mirror Crab and the Deep Lurker. Do only this task. S-168 must already be built.

Prewritten code: copy it exactly from studio-code/S-169 (read its README.md first): src/data/level1.ts (9 edits), src/game/CanvasBattleEngine.ts (7), src/game/sprites.ts (4), src/balance/sim.ts (3), src/balance/testPlans.ts (2), src/components/BattleHUD.tsx (1), src/data/ellSpanish.ts (1), src/data/intel.ts (1), src/balance/planned/plannedLevels.ts (1). Each FIND appears once. If one does not fit, stop and tell Mr. Scott.
Leave alone: The Mirror Shoals' map lines from S-168, its words, every earlier level, every other tower's and creature's numbers.

1. Apply the edits.
2. The sprites edit points laser, mirrorcrab and deeplurker at stand-in pictures (the Harpoon Gun and the Reef Crab). Change only those three paths to the banked files: sprite_laser_turret_<number>.jpg, sprite_mirror_crab_<number>.jpg, sprite_deep_lurker_<number>.jpg.
3. Yours (looks only, no rule or number changes): the beam is marked "S-169 look: AI Studio may restyle". Keep it a thin bright beam from the lens at the top of the Laser sprite to its target that gets thicker and hotter in color as it heats (it already does: pink, then orange). Move the start point so it leaves the banked sprite's lens.
4. In BUILD.md, Mr. Scott's decisions, add: "Laser Turret (S-169): beam on one creature, +40% damage each hit on the same creature, up to 7 steps; Focus Laser +65%; Twin Laser opens in World 5. A laser never aims at a creature it cannot hurt (laserCannotHurt: laser resist 1, the Mirror Crab), in the game and the Balance Lab. Mirror Crab: armor 0.35, lasers do nothing. Deep Lurker: 1,100 health, slow resist 0.4, gravity resist 0.8. (Claude and Mr. Scott, Dec 11)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-169: Laser Turret, Mirror Crab, Deep Lurker, laser skip rule, Intel and Lab lists, from studio-code/S-169; banked sprites wired."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In The Mirror Shoals the tower bar ends with Laser Turret 140. Its popup shows Twin Laser "Opens in World 5" and Focus Laser 200.
3. A Laser near the road beams one creature, the beam gets thicker and brighter while it holds, and it never beams a Mirror Crab (it picks the next creature).
4. The Intel button shows Mirror Crab and Deep Lurker cards in English and Spanish. The Mirror Crab card says a Laser will not aim at it.
5. Saltglass Shore has no Laser.

CLAUDE TESTS AFTER:
- Files equal studio-code/S-169 applied (the three sprite paths and the beam look aside); s169_170.test.ts 6 of 6; s169_mirror.py 9 of 9 at both sizes; golden plans unchanged.

---

## S-170: The Mirror Shoals' own waves and draft health

Status: tested (Test 85, Studio eff4008)
Prewritten code: yes (studio-code/S-170)
Goes with: W4-L2 stage 5 (last prompt of the World sitting); brief sections 2, 5 and 7. Sync after this prompt.

Why: the level still plays Saltglass Shore's waves. This sets its own seven waves (both rifts from Wave 1; a Mirror Crab alone at the end of Wave 1 and a Deep Lurker alone at the end of Wave 2) and draft health. Final health comes at stage 6 on the traced roads.

PASTE INTO AI STUDIO:

```
Task S-170: give The Mirror Shoals its own waves and draft health. Do only this task. S-169 must already be built.

Prewritten code: copy studio-code/S-170/level1.ts.edits.txt into src/data/level1.ts exactly (1 edit, placed after the W4_LEVEL2 entry). Read studio-code/S-170/README.md first.
Leave alone: everything else.

1. Apply the edit.
2. In BUILD.md, Mr. Scott's decisions, add: "The Mirror Shoals waves and health (S-170): draft numbers, Easy 0.25, Normal 0.33, Hard 0.285, Expert 0.30, start 580; Claude sets final health on the traced roads. Do not change without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-170: The Mirror Shoals waves (7, labeled, both rifts) and draft health, from studio-code/S-170."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Mirror Shoals starts with 580 crystals. Wave 1 comes from both rifts and ends with one Mirror Crab; Wave 2 ends with one Deep Lurker.
3. Sync (end of the World sitting). Then come back to Claude for the stage 6 test.

CLAUDE TESTS AFTER:
- level1.ts equals studio-code/S-170 applied; waves equal waves_final.json; Lab on the traced roads (4 seeds), 16-seed rule 3, the Golem kill box check (World 4 level 2 of 5), golden plans saved.

---

## S-165: Saltglass Shore's final health

Status: tested (Dec 11, stage 9, Studio c5ed3b8: passed)
Prewritten code: no (one line, exact text below)
Goes with: W4-L1 stage 7; Test 83.

Why: on the roads AI Studio traced, the balance robot found Normal, Hard and Expert a little easier than the target. This sets the health Mr. Scott plays for his stage 8 play check. Easy stays.

PASTE INTO AI STUDIO:

```
Task S-165: set Saltglass Shore's final health. Do only this task.

Files to change: src/data/level1.ts (one line), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else.

1. In src/data/level1.ts find this line (it appears once):
W4_LEVEL1.balance = { easy: 0.11, normal: 0.23, hard: 0.265, expert: 0.25 };
Replace it with:
W4_LEVEL1.balance = { easy: 0.11, normal: 0.245, hard: 0.285, expert: 0.265 };
2. In BUILD.md, Mr. Scott's decisions, change the S-164 line's numbers to: "Saltglass Shore health (S-165, final on the traced roads): Easy 0.11, Normal 0.245, Hard 0.285, Expert 0.265. Do not change without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-165: Saltglass Shore final health."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync. Then play Saltglass Shore once on Normal and once on Expert (stage 8).

CLAUDE TESTS AFTER:
- The one line equals the text above and nothing else in src changed.

---

## S-159: Teach the vowel teams ee, ea, ai, ay and add World 4 Level 1, Saltglass Shore (words, runes, tap choices)

Status: tested (Dec 10, Test 83, Studio 65171d5: passed)
Prewritten code: yes (studio-code/S-159)
Goes with: W4-L1 stage 3 (Words sitting, first prompt); docs/BRIEF-W4-L1.md section 9; docs/WORD-PLAN.md "W4-L1"

Why: World 4 opens with long e and long a vowel teams. The game has no rule cards, tile sounds or speech checks for them, and no World 4. Claude wrote and tested all of it. Each team tile plays the long vowel clip the game already has, so no new sound clips are needed. The level borrows The Silver Crown's map, waves and health until the World sitting (S-161 to S-164), so the words can be heard first.

PASTE INTO AI STUDIO:

```
Task S-159: teach the game the vowel teams ee, ea, ai and ay, and add World 4 ("The Drowned Coast") with its first level, Saltglass Shore. Code only. Do only this task.

Prewritten code: copy it exactly from studio-code/S-159 in the jimmaoscott-lang/rift-runners repo. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.

Files to change (all from the edit files): src/data/level1.ts (7 edits), src/lib/speech.ts (5), src/lib/audio.ts (1), src/data/ellSpanish.ts (3), src/components/BattleHUD.tsx (1), src/components/QuickVoiceCheckModal.tsx (1), src/components/SoundRuleModal.tsx (1), src/game/sprites.ts (1). Then BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other level and word list, the battle engine, src/balance/, audio files, save data, every existing rule card, speech rule and Spanish tip.

1. Apply the edit files above.
2. Nothing to record: the four rule clips (rule.ee.v1, rule.ea.v1, rule.ai.v1, rule.ay.v1) and the word clips come in S-160. Until then the game uses the computer voice for them. That is expected.
3. In BUILD.md section 4 C add: "Vowel teams (ee, ea, ai, ay) (S-159): a team word wants long e (ee, ea) or long a (ai, ay) from its own pattern, never from Azure's guess; the team tile plays the long vowel clip (vowelSound e_e or a_e); a final se tile says z."
4. In BUILD.md, Mr. Scott's decisions, add:
   "World 4 Level 1 Saltglass Shore teaches ee, ea, ai and ay. Each team word sets vowelSound to e_e or a_e. (Claude, Dec 10, S-159)"
   "W4-L1 (Mr. Scott, Dec 10): the new creature keeps the name Reef Crab; the Harpoon Gun pins a flier for 1.5 seconds and aims at fliers first; when the second rift first opens, the line 'A second rift is open!' plays in a recorded human-sounding voice, never the computer voice."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-159: vowel teams ee, ea, ai, ay (rule cards, speech, tile sounds, voice checks, Spanish tips) and World 4 Level 1 Saltglass Shore (60 words, 20 runes) with a borrowed map, from studio-code/S-159."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title page has a World 4 tab. Saltglass Shore opens (Teacher Mode unlock if needed) and the lock bar shows ee, ea, ai and ay.
3. Tap a word: it shows tiles like gr | ee | n. (Its voice is the computer voice until S-160; that is expected.)
4. World 1 to 3 levels open and play as before.

CLAUDE TESTS AFTER:
- Every file equals studio-code/S-159 applied to e11ea87, byte for byte.
- Word dump of w4-l1 equals tools/studio-tests/w4l1_list.py word for word; World 1 to 3 word data unchanged; s159.test.ts 7 of 7; mic fixtures unchanged.

---

## S-160: Saltglass Shore's battle orders, and the World 4 clips (words, orders, rule cards, the second rift line)

Status: tested (Dec 10, Test 83, Studio 65171d5: passed)
Prewritten code: yes for the orders (studio-code/S-160); the clips are AI Studio's
Goes with: W4-L1 stage 3 (Words sitting, second prompt); docs/W4-L1-ORDERS.md. Sync now.

Why: Saltglass Shore gets its own 48 battle orders (four cards a battle in World 4), and every new word, choice, rune, order word and rule line needs a recorded clip. This is the big audio prompt of the level. The second rift's warning is recorded here too, so it is never the computer voice.

PASTE INTO AI STUDIO:

```
Task S-160: add Saltglass Shore's battle orders, then record the World 4 Level 1 clips. Do only this task. S-159 must already be built.

Part A, code (prewritten): copy studio-code/S-160/battleOrders.ts.edits.txt into src/data/battleOrders.ts exactly (1 edit). Read studio-code/S-160/README.md first.

Part B, clips (yours). Voice Leda for every word, as in BUILD.md section 5. Pack word clips into public/assets/audio/words/sprite.mp3 and its manifest; rule clips and the line into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word clips, 172: every word, tap choice, rune and rune choice of Saltglass Shore that has no clip yet. The list and how each made-up word sounds: docs/drafts/w4l1-word-ipa.json in the rift-runners repo (sound spellings in IPA; runes rhyme with real words: preef like reef, zail like sail, cleem like seem).
2. Order word clips, 27: aim, beach, beam, beast, bring, close (as in near), do, drain, eel, feed, freeze, gull, heal, if, lead (as in lead the way), meet, reef, seal, soft, squid, stand, till, toss, trust, west, you, your.
3. Rule clips, 4, with exactly this text:
   rule.ee.v1: "Two e letters together say long e, the name of the letter e, like in tree."
   rule.ea.v1: "When e and a sit together, they usually say long e, like in sea. You do not hear the a."
   rule.ai.v1: "When a and i sit together, they say long a, like in rain. You do not hear the i."
   rule.ay.v1: "At the end of a word, a and y say long a, like in day."
4. The second rift line, key hud.riftOpen in the UI manifest: "A second rift is open!" Recorded, urgent but calm, a human-sounding voice (Leda or another recorded Gemini voice). Never the browser's computer voice.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-160: Saltglass Shore battle orders (48, studio-code/S-160); 172 word clips, 27 order clips, 4 rule clips and hud.riftOpen."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Saltglass Shore, tap a few words and runes (green, please, zail, cleem): each plays a clip, not the computer voice. Miss a word: its rule card plays the new rule line.
3. Sync now (this adds audio).
4. Then stage 4: Claude rebuilds the listening page; tick Changed only, Play changed, mark Wrong, Copy my list, paste it to Claude.

CLAUDE TESTS AFTER:
- battleOrders.ts equals studio-code/S-160 applied, byte for byte; s160.test.ts 4 of 4.
- Every word, choice, rune, order word and the four rule ids and hud.riftOpen have a manifest entry; no older clip moved; listening page rebuilt.

---

## S-161: Two rift openings in the battle engine and the Balance Lab

Status: tested (Dec 10, Test 83, Studio 65171d5: passed)
Prewritten code: yes (studio-code/S-161)
Goes with: W4-L1 stage 5 (World sitting, first prompt); brief sections 1 and 2; CHECKLIST "closest call and wave labels"

Why: Saltglass Shore is the first map with two rifts. The engine and the Lab learn to send each wave group from a chosen rift, keep each creature on its road, check placement against the nearest road, and warn when the second rift opens. The Lab also records each wave's closest call. Levels with one road play exactly as before (checked on every saved golden plan). Nothing changes on screen until S-162 gives Saltglass Shore its second road.

PASTE INTO AI STUDIO:

```
Task S-161: teach the battle engine and the Balance Lab two rift openings. Code only. Do only this task. S-159 and S-160 must already be built.

Prewritten code: copy it exactly from studio-code/S-161 (read its README.md first): src/game/CanvasBattleEngine.ts (22 edits), src/balance/sim.ts (17), src/balance/bot.ts (3), src/data/level1.ts (2, types only), src/balance/labRunner.ts (1), src/balance/labTypes.ts (1), src/lib/audio.ts (1). Apply each file's edits in order; each FIND appears once. If one does not fit, stop and tell Mr. Scott.
Leave alone: every level's data, words, waves and health, the Rift Seal, battle orders, save data.

1. Apply the edits.
2. Looks marked "S-161 look: AI Studio may restyle" (the second rift's portal and its opening flash) are yours to restyle. Do not change the rules beside them: the second rift is drawn only after it opens, and the hud.riftOpen line never falls back to the computer voice.
3. In the Balance Lab results, show the best plan's closest call for each wave, with the wave's label when the level has labels (closestByWave and waveLabels on each cell), in one small row, for example "Closest call: W1 62% (intro) · W2 97% (intro) · W3 74% (normal)". Lab screen only; students never see it.
4. In BUILD.md, Mr. Scott's decisions, add: "Two rift openings (S-161): extraPathsUv and extraRiftsUv on a level; a wave group's path is 0, 1 or 'both' (alternating). Creatures keep their road; placement uses the nearest road. The second rift's warning plays only as a recorded clip (hud.riftOpen). (Claude, Dec 10)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-161: two rift openings in the engine and the Lab, closest call per wave in the Lab, from studio-code/S-161."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play any World 3 level for two waves: it looks and plays as before.
3. The Balance Lab shows a closest call row for a level you run.

CLAUDE TESTS AFTER:
- Every file equals studio-code/S-161 applied (plus AI Studio's restyled looks only); golden plans for World 1 to 3 unchanged.

---

## S-162: Saltglass Shore gets its own map (two rifts, two roads, the lighthouse)

Status: tested (Dec 10, Test 83, Studio 65171d5: passed)
Prewritten code: no (wire the banked painting and trace the roads; Claude scores the trace at stage 6)
Goes with: W4-L1 stage 5; brief section 1; Test 82 problem 1 (the painted roads may join higher up the beach than the sketch). Sync now.

Why: the painting is already in the Studio (map_w4_l1_saltglass_shore_1796921158440.jpg, synced Dec 10). The level needs its roads traced on it: one from the west sea cave rift, one from the north-east rift over the shallows, joining on the beach and running to the lighthouse.

PASTE INTO AI STUDIO:

```
Task S-162: give Saltglass Shore (W4_LEVEL1 in src/data/level1.ts) its own map. Do only this task. S-161 must already be built.

Files to change: src/data/level1.ts (W4_LEVEL1 only: add the map fields listed below directly after the line "...W3_LEVEL5," inside it), src/game/sprites.ts (the 'w4-l1' MAP_URLS line only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in W4_LEVEL1 (words, towers, locks, waves, health), every other level, src/balance/, the battle engine.

1. backdropImage: '/src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg', and point MAP_URLS 'w4-l1' at the same file.
2. Trace the two painted roads down their middle, as [u, v] fractions of the picture's width and height (1400 x 782), 15 to 30 points each, like other levels' pathUv:
   - pathUv: starts in the middle of the west sea cave rift and follows the west road to the middle of the lighthouse platform.
   - extraPathsUv: [ <one list> ]: starts in the middle of the north-east rift over the shallows and follows the sand road to the lighthouse.
   - Where the two roads meet, both lists must use the exact same points from the join to the lighthouse (copy them).
3. riftUv: the west rift's middle. extraRiftsUv: [ [u, v] of the north-east rift's middle ]. campUv: the last point of both roads (lighthouse platform middle). wardenUv: open rock next to the platform, not on a road.
4. noBuildPolys (each with a label): the cliff wall and cave around the west rift; the reef rocks around the north-east rift; the lighthouse platform; the bottom-right cliff drop to the sea. Leave the sand, tide pools and shallows between the roads open. Keep the bottom-left Locks bar corner clear as usual. riverUv: [].
5. Do not add pads; Saltglass Shore keeps Free Placement.
6. In BUILD.md, Mr. Scott's decisions, add: "Saltglass Shore map (S-162): two roads traced on the painting; they share every point from the join to the lighthouse."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-162: Saltglass Shore map and two traced roads."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Saltglass Shore on Easy. Wave 1 creatures come out of the west cave and walk on the painted road. In Wave 2 the north-east rift opens with a flash, creatures walk the sand road, and a few seconds in you hear "A second rift is open!" in the recorded voice. From Wave 3 both roads are busy and the creatures meet on the beach and reach the lighthouse.
3. Towers cannot be placed on either road or on the reef, cliffs or lighthouse platform; they can be placed on the sand.
4. Sync now.

CLAUDE TESTS AFTER:
- Overlay the traced roads on the painting; two-road coverage score (tools/power-plan/step8w4/mapcand2.mts) and longest straight; where the roads join (an early join lets one killbox cover both roads).

---

## S-163: World 4 rules, the Harpoon Gun, the Reef Crab and the Gull Swarm

Status: tested (Dec 10, Test 83, Studio 65171d5: passed)
Prewritten code: yes for every rule and number (studio-code/S-163); the looks are AI Studio's
Goes with: W4-L1 stage 5; brief sections 3, 4 and 6; Test 82 problem 3 (the Harpoon in the Lab lists, Reef Crab and Gull Swarm Intel, a missing-Intel warning)

Why: the World sitting's tower and creatures. The Harpoon Gun hunts fliers (fliers first, a 1.5 second pin, 1.6 times the damage on fliers). The Reef Crab is the armored ground answer to it; the Gull Swarm is the fast flock. World 4 rules switch on from World 4 only: reading pay x1.15, the Overcharge Beam pierces armor, Storm Flak and Firestorm open. The Balance Lab learns the same rules, finally tries the Harpoon (it ignored air bonuses before), and warns when a creature has no Intel entry.

PASTE INTO AI STUDIO:

```
Task S-163: add the Harpoon Gun, the Reef Crab, the Gull Swarm and the World 4 rules. Do only this task. S-161 and S-162 must already be built.

Prewritten code: copy it exactly from studio-code/S-163 (read its README.md first): src/data/level1.ts (9 edits), src/game/CanvasBattleEngine.ts (12), src/balance/sim.ts (5), src/game/sprites.ts (4), src/components/RuneForgePanel.tsx (4), src/App.tsx (3), src/balance/testPlans.ts (3), src/balance/bot.ts (1), src/components/BattleHUD.tsx (1), src/data/intel.ts (1), src/data/ellSpanish.ts (1), src/balance/planned/plannedLevels.ts (1). Each FIND appears once. If one does not fit, stop and tell Mr. Scott.
Leave alone: Saltglass Shore's map lines from S-162, its words and waves, every World 1 to 3 level, every other tower's and creature's numbers.

1. Apply the edits. The banked pictures (sprite_harpoon_gun_1796921119202.jpg, sprite_reef_crab_1796921121809.jpg, sprite_gull_swarm_1796921123206.jpg) are wired by the sprites edit.
2. Yours (looks only, no rule or number changes):
   a. The spear and the line holding a pinned flier are marked "S-163 look: AI Studio may restyle". Make the spear read as a harpoon with a line (sea-salvage look) and the pin as the line holding the flier for the pin time.
   b. World 4 colors wherever the code picks a color by world (TitleScreen world tab and level trail, the App battle background, LevelReportOverlay's fallback): a sea teal family, never World 1 green.
3. In BUILD.md, Mr. Scott's decisions, add: "Harpoon Gun (S-163): fliers first; a hit pins a flier (never a boss) for 1.5 seconds, again only 4 seconds after the pin starts; 1.6 times damage on fliers; Chain Harpoon opens in World 5. World 4 rules (World 4 and later): reading pay and lock bonus x1.15, Overcharge Beam pierces armor, Storm Flak and Firestorm open. Firestorm has no burn (the Lab never modeled one); its card says 'A wider blast of fire that hits harder.' (Claude, Dec 10)"
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-163: Harpoon Gun, Reef Crab, Gull Swarm, World 4 rules, Lab lists and missing-Intel warning, from studio-code/S-163; World 4 colors."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Saltglass Shore the tower bar ends with Harpoon Gun 130. Its popup shows Chain Harpoon "Opens in World 5" and Anchor Harpoon 195. Storm Flak and Firestorm can be bought.
3. A Harpoon near the road spears gulls before crabs, and a hit gull stops for a moment on a line, then flies on.
4. The Forge buttons show +14 (tap) or +21 (speak) in Saltglass Shore, and +12 or +18 in World 3.
5. The Intel button shows Reef Crab and Gull Swarm cards (English and Spanish).
6. The World 4 tab and battle background are sea teal.

CLAUDE TESTS AFTER:
- Files equal studio-code/S-163 applied (looks aside); s161_163_164.test.ts 10 of 10; s161_164_shore.py at both sizes; golden plans for Worlds 1 to 3 unchanged.

---

## S-164: Saltglass Shore's own waves and draft health

Status: tested (Dec 10, Test 83, Studio 65171d5: passed)
Prewritten code: yes (studio-code/S-164)
Goes with: W4-L1 stage 5 (last prompt of the World sitting); brief sections 2, 5 and 7. Sync after this prompt.

Why: the level still plays The Silver Crown's waves. This sets its own seven waves (Wave 1 from the west rift, Wave 2 from the new rift, then both), the World 4 start of 580 crystals, and draft health. Expert moves from the brief's 0.265 to 0.25 because the Studio's Dec 10 Lab fix made it harder; details in studio-code/S-164/README.md. Final health comes at stage 6 on the traced roads.

PASTE INTO AI STUDIO:

```
Task S-164: give Saltglass Shore its own waves and draft health. Do only this task. S-163 must already be built.

Prewritten code: copy studio-code/S-164/level1.ts.edits.txt into src/data/level1.ts exactly (1 edit, placed after the W4_LEVEL1 entry). Read studio-code/S-164/README.md first.
Leave alone: everything else.

1. Apply the edit.
2. In BUILD.md, Mr. Scott's decisions, add: "Saltglass Shore waves and health (S-164): draft numbers, Easy 0.11, Normal 0.23, Hard 0.265, Expert 0.25, start 580; Claude sets final health on the traced roads. Do not change without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-164: Saltglass Shore waves (7, labeled, two rifts) and draft health, from studio-code/S-164."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Saltglass Shore starts with 580 crystals. Wave 1 ends with a lone Reef Crab from the west; Wave 2 comes only from the new rift with Wyverns, crabs and a small gull flock.
3. Sync (end of the World sitting). Then come back to Claude for the stage 6 test.

CLAUDE TESTS AFTER:
- level1.ts equals studio-code/S-164 applied; waves equal waves_final.json; Lab on the traced roads (4 seeds), 16-seed rule 3, Golem killbox check, golden plans saved.

---

## S-157: Frostfang Wyrm boss: new sprite, its own name, drawn boss size

Status: tested (Dec 10, Test 81, Studio a0c78c9: passed)
Prewritten code: no (one new picture and three small look edits in the battle engine)
Goes with: Mr. Scott's play check of Stormspire Keep (Dec 10): "the boss is underwhelming, it looks like a seahorse" and "the name on it is Thorn King"

Why: three problems found in the code. (1) The first art request asked for a long serpent body in a curve, and with the tail curled under it reads as a seahorse. (2) The name over a boss's health bar says "IRON WARDEN" for the Iron Warden and "THORNKING" for every other boss, so the Wyrm is labeled THORNKING. (3) The engine sets each creature's drawn height in a list, and the Wyrm is not in it, so it is drawn at the default 58, smaller than a Rime Hound (72). The Iron Warden is 136. All three are looks only. Nothing a creature does changes, and the Balance Lab does not read any of it.

PASTE INTO AI STUDIO:

```
Task S-157: Fix the Frostfang Wyrm boss's look: a new picture, its own name over its health bar, and a real boss size. Do only this task. Only looks change; nothing about how any creature plays.

Files to change: src/game/sprites.ts (the frostwyrm line only), src/game/CanvasBattleEngine.ts (the three spots named below only), BUILD.md, docs/SESSION-LOG.md.
New file: src/assets/images/sprite_frostfang_wyrm_boss_<number>.jpg (a new number, so the browser does not show the old picture).
Delete: src/assets/images/sprite_frostfang_wyrm_boss_1796668042902.jpg (the old picture), after the new one is wired in.
Leave alone: src/data/level1.ts (all of it, including FROSTFANG_RULES and the Wyrm's size number); src/balance/ (all of it); the Frost Witch; the Frost Ward ring and frozen tower looks; the boss's swoop, landing and torn wing behavior; the Thornking's and Iron Warden's names, colors and sizes; every word, clip and the Rift Seal.

1. Make the new sprite. Art request:
   Make a game sprite of the Frostfang Wyrm, the final boss of a teen fantasy tower defense world: a huge, heavy, armored ice dragon in flight. Four powerful legs with big ice-blue talons, a broad armored chest, a thick muscular neck, and a large horned head with a crown of tall jagged ice spikes. Enormous wings spread wide and raised high, so the wingspan is the widest shape in the picture, with dark navy wing edges and torn ice-blue membranes. Rows of jagged ice crystal spikes run down its back to a thick tail that stretches straight out behind it, ending in a cluster of ice shards. Mid-blue scales (about #3E6EA8) with dark navy armor plates and glacier-like ice plating on the shoulders and chest. Glowing purple eyes and a cracked, glowing purple rift crystal in the center of its chest. Jaws open with ice-crystal fangs and a short plume of frost breath. Three-quarter side view facing right, powerful and menacing, like a final boss, not cute, no blood. It must NOT have a thin snake body, an S-curve, or a tail that curls or coils under the body. Hand-inked dark outline, rich painterly color, matching the Iron Warden boss style. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Use light blue-gray for frost and ice, never pure white, with a closed dark outline all around so the white background cuts out cleanly. Fill about 92% of the square. 512 x 512 JPG, 60 to 120 KB.
2. In src/game/sprites.ts change only the frostwyrm line to point at the new file.
3. Boss name. In src/game/CanvasBattleEngine.ts find: const bossTitle = cr.type === 'ironwarden' ? 'IRON WARDEN' : 'THORNKING';
   Replace it so the title comes from the creature's own name: take cfg.name, remove a leading "The ", and make it all capitals. The Thornking still shows THORNKING, the Iron Warden still shows IRON WARDEN, and the Wyrm shows FROSTFANG WYRM. Any future boss gets its own name with no new code.
   On the next lines, the name's fill color: keep '#fb923c' for the Iron Warden and '#fbbf24' for the Thornking, and use '#7dd3fc' (ice blue) for the Frostfang Wyrm.
4. Boss size. In the same file find the list that starts: const drawH =   (it begins cr.type === 'ironwarden' ? 136 : cr.type === 'thornking' ? 124 ...). Add the Frostfang Wyrm at the front: cr.type === 'frostwyrm' ? 144 : and keep every other entry the same.
5. Delete the old sprite file. Search the project for "1796668042902" first; if anything other than docs/SESSION-LOG.md still uses it, stop and tell Mr. Scott.
6. In BUILD.md, Mr. Scott's decisions, add: "Frostfang Wyrm look (Mr. Scott, Dec 10): the first sprite looked like a seahorse and the health bar said THORNKING. S-157: a heavy four-legged ice dragon sprite, drawn 144 tall (Iron Warden 136, Thornking 124), and boss titles come from each boss's own name. Looks only; the Balance Lab does not read them."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-157: new Frostfang Wyrm sprite (four-legged ice dragon), drawn 144 tall; boss title from the creature's name (FROSTFANG WYRM, ice blue); old sprite removed; no rule or balance number changed."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Stormspire Keep to the Final Wave (Easy is fastest). The Wyrm is a big dragon with legs and wide wings, clearly the biggest thing on the field, and nothing like a seahorse.
3. Its health bar says FROSTFANG WYRM in ice blue.
4. No white box or white specks around it, while flying or after it lands.
5. When it lands (Frost Breath swoop and torn wing), it still looks right on the road.
6. The intel card picture shows the new dragon.
7. Quick check: World 1 boss still says THORNKING, World 2 boss still says IRON WARDEN (Teacher Mode can open those levels).
8. Sync now (this adds art).

If the picture is not right: tell AI Studio what to change about the picture only (for example "wings wider" or "darker outline"), and run step 1 again. Do not let it change any other file.

CLAUDE TESTS AFTER:
- Only sprites.ts (one line), CanvasBattleEngine.ts (bossTitle, its fill color, one drawH entry), BUILD.md, SESSION-LOG.md and the two image files changed. level1.ts and src/balance/ equal 91ffe26.
- New JPG is 512 x 512, under 120 KB, faces right, cuts out with no white leaks (check at 90 px).
- Titles on all three bosses in the browser; Lab numbers for w3-l6 byte-identical to Test 80.
- At 1093 x 614 the bigger boss does not hide the tower bar or the Seal offer card.

---

## S-158: Draw the new World 3 creatures at their planned sizes

Status: tested (Dec 10, Test 81, Studio a0c78c9: passed)
Prewritten code: no (five entries in one list)
Goes with: found while checking S-157 (Dec 10)
Run after: S-157

Why: the same drawn-height list leaves out every creature added since Mistveil Gorge, so they all draw at the default 58. The art list planned their heights. The Mist Stalker and Avalanche Ram are drawn smaller than a Rime Hound, and the Frost Witch, which should stand as tall as a Shieldbearer, looks like a small runner. Looks only; how they play does not change.

PASTE INTO AI STUDIO:

```
Task S-158: Draw five World 3 creatures at their planned sizes. Do only this task. Only looks change.

File to change: src/game/CanvasBattleEngine.ts (the const drawH = list only), docs/SESSION-LOG.md.
Leave alone: every other file and every other line, including src/data/level1.ts, src/balance/, the sprites, and the S-157 Frostfang Wyrm entry.

1. In the const drawH = list, add these five entries (anywhere before the final default of 58), and change nothing else:
   miststalker 74, avalancheram 84, stormhawk 60, icegargoyle 88, frostwitch 90
   (written the same way as the others, for example: cr.type === 'frostwitch' ? 90 : )
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-158: drawn heights for Mist Stalker 74, Avalanche Ram 84, Storm Hawk 60, Ice Gargoyle 88, Frost Witch 90 (were the default 58). Looks only."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Stormspire Keep, the Frost Witches stand about as tall as a Shieldbearer.
3. In Mistveil Gorge, the Avalanche Rams look bigger than the Rime Hounds.
4. Sync with S-157's batch (or right after it).

CLAUDE TESTS AFTER:
- Only the five drawH entries changed in CanvasBattleEngine.ts; health bars sit above each creature at both screen sizes.

---

## S-156: Stormspire Keep housekeeping (health is final; remove ten leftover temporary recordings)

Status: tested (Dec 10, Studio 91ffe26: passed)
Prewritten code: no (one comment line, one BUILD.md line, ten files to delete)
Goes with: Test 80 (final health on the traced road; problem 5)

Why: Claude checked Stormspire Keep's health on the traced road and the numbers already in the game hold, so they are final and nothing in the game changes. This records that where AI Studio reads it, and removes ten temporary recordings from S-150 that nothing uses but that still ship with the game.

PASTE INTO AI STUDIO:

```
Task S-156: Stormspire Keep housekeeping. Do only this task. Nothing a student sees or hears changes.

Files to change: src/data/level1.ts (one comment, no code), BUILD.md, docs/SESSION-LOG.md. Files to delete: the ten files in public/assets/audio/tts-cache/ whose names start with "Leda_s150_tmp_" and end with ".wav".
Leave alone: every other file. Every number in src/data/level1.ts (waves, health, FROSTFANG_RULES, towers, creatures). public/assets/audio/words/ (the word sprite and its manifest hold the real S-150 clips; do not touch them). Every other file in tts-cache.

1. In src/data/level1.ts find the comment that starts "// S-154 (Dec 10, 2026, Claude): Stormspire Keep's own waves and health. DRAFT numbers". Replace that comment (its two lines) with:
   // S-154 (Dec 10, 2026, Claude): Stormspire Keep's own waves and health. FINAL (S-156, Test 80): checked on the traced
   // road on 4 Lab seeds and with the 16-seed check that no tower carries the level. Do not change without Claude.
   Change no code line.
2. Before deleting, search the whole project for "s150_tmp". If any file other than docs/SESSION-LOG.md uses one of the ten names, stop and tell Mr. Scott. Otherwise delete the ten files: Leda_s150_tmp_boss, pass, ran, shrank, was, we, went, where, white and witch (each ends in a number and .wav).
3. In BUILD.md, Mr. Scott's decisions, add: "Stormspire Keep health (Claude, Dec 10, Test 80): final at Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22, set on the traced road. The Frostfang Wyrm's rules stay as built (it lands for good under 3/4 health)."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-156: Stormspire Keep's health marked final (no number changed); ten temporary S-150 recordings removed from tts-cache."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a Stormspire Keep battle order, tap "boss" and "witch": each still says its word.
3. Sync with the next batch (no art or audio is added).

CLAUDE TESTS AFTER:
- level1.ts equals da2a8ca except the two comment lines; the ten files are gone; the word sprite and manifest are byte for byte the same; BUILD.md has the line.

---

## S-155: Fix "The checker is not answering" on the Rift Seal inside AI Studio's preview

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: yes (tested on Studio c2dbbf3; folder studio-code/S-155/)
Goes with: Mr. Scott's first Seal read (Dec 10); Test 79 problem 1

Why: Inside AI Studio's preview the game reaches the speech checker through a relay in server.ts. The relay knows the one-word check and has no route for the Seal's sentence check, so every Seal read aloud ended with "The checker is not answering." This adds the missing route. Nothing a student sees changes.

PASTE INTO AI STUDIO:

```
Task S-155: add the Rift Seal's sentence check to the speech relay. Do only this task.

Files to change: server.ts (1 edit), docs/SESSION-LOG.md.
Leave alone: every other file, and every other route in server.ts.

1. Apply studio-code/S-155/server.ts.edits.txt from jimmaoscott-lang/rift-runners (main branch) to server.ts. Copy exactly. If the FIND text is not in the file, stop and tell Mr. Scott.
2. Run npm run lint and npm run build. Restart the preview so the server change loads. Add a docs/SESSION-LOG.md entry: "S-155: server.ts relays /api/speech/passage to the speech worker, so the Rift Seal's read-aloud check works in the preview. Code from studio-code/S-155."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Stormspire Keep, read the Rift Seal aloud: the result shows words right and "First read: __ words a minute".
3. The Forge's mic still checks single words as before.

CLAUDE TESTS AFTER:
- server.ts equals c2dbbf3 plus the edit; the relay answers a sentence post (no 404).

---

## S-154: Stormspire Keep's own waves and health (draft numbers; the Frostfang Wyrm joins the Final Wave)

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed). The draft health is final: it holds on the traced road.
Prewritten code: yes (tested on Studio 7f01bb1 plus S-149, S-152, S-152B and S-153; folder studio-code/S-154/)
Goes with: docs/BRIEF-W3-L6.md section 4; Level workflow stage 5

Why: Stormspire Keep still plays Skyreach Bridge's waves. This gives it its own 7 waves, with Frost Witches from Wave 2 and the Frostfang Wyrm in the Final Wave. The health numbers are a draft measured on the sketched road. Claude sets them again once the painted road is traced (S-151).

PASTE INTO AI STUDIO:

```
Task S-154: Stormspire Keep (W3-L6) gets its own waves and health. Do only this task. S-152 and S-152B must already be in the code.

Files to change: src/data/level1.ts (1 edit), docs/SESSION-LOG.md.
Leave alone: every other file, every other level, Stormspire Keep's words, runes, map fields and tower list, every creature and defender number, speech, audio, save data.

1. Apply studio-code/S-154/level1.ts.edits.txt from jimmaoscott-lang/rift-runners (main branch) to src/data/level1.ts. Copy exactly. If the FIND text is not in the file, stop and tell Mr. Scott.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-154: Stormspire Keep has its own 7 waves (Frost Witches from Wave 2; the Frostfang Wyrm comes once, in the Final Wave) and draft health Easy 0.156, Normal 0.30, Hard 0.247, Expert 0.22. Claude sets the health again on the traced road. Code from studio-code/S-154."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Stormspire Keep, Frost Witches show up from Wave 2.
3. Fill the locks and reach the Final Wave: the Frostfang Wyrm comes once, in that wave.
4. The Silver Crown plays as before.

CLAUDE TESTS AFTER:
- level1.ts equals the tested file apart from S-151's map lines; `studio-code/S-154/s154.test.ts` 5 of 5.
- Lab on the traced road at 4 seeds, then the 16-seed rule 3 check (without the Flamethrower, without the Rail). Final health goes out as a new prompt.

---

## S-153: The Rift Seal (the first passage a student reads: "The Rift Froze")

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: yes (the reading logic, the scoring, the speed record, the Seal length setting and the engine gate; tested on Studio 7f01bb1 plus S-149, S-152 and S-152B; folder studio-code/S-153/). The Seal screen, the offer card and the Settings control are AI Studio's.
Goes with: docs/BRIEF-W3-L6.md section 7; DESIGN.md section 7; Mr. Scott's answers (Dec 10): show students their reading speed, first read is the baseline

Why: The Rift Seal is the game's first passage: 3 to 6 connected sentences made only of patterns the student has been taught. Once the locks are full and 6 waves are done, the student reads the Seal, and that brings the Final Wave and the Frostfang Wyrm. Read aloud, it is scored one sentence at a time by the speech worker and shows words right and words correct per minute next to the student's first read. In Tap only mode it is a full path of its own.

PASTE INTO AI STUDIO:

```
Task S-153: the Rift Seal screen in Stormspire Keep (W3-L6). Do only this task. S-149, S-152 and S-152B must already be in the code.

Files to change: new src/lib/sealReading.ts (copied), src/lib/speech.ts (1 edit), src/lib/metrics.ts (5 edits), src/game/CanvasBattleEngine.ts (7 edits), src/App.tsx (wiring only), one new screen component (for example src/components/RiftSealScreen.tsx, your design), src/components/SettingsModal.tsx (one new row in the Teacher area), BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/data/riftSeal.ts and src/data/battleOrders.ts (do not retype or change the passage, the checks or the pay), the Rune Forge's words and pay, word speech checking, voice fits, Spanish help settings, battle orders, the crystal limit, the teacher lock, waves, balance, towers, creatures, maps and the Balance Lab.

1. Copy studio-code/S-153/sealReading.ts from jimmaoscott-lang/rift-runners (main branch) to src/lib/sealReading.ts exactly. Apply studio-code/S-153/speech.ts.edits.txt (1 edit), metrics.ts.edits.txt (5 edits) and CanvasBattleEngine.ts.edits.txt (7 edits), in order. Copy exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one. Read studio-code/S-153/README.md: it lists every function the screen calls, in order.

2. What the engine now does (already in the edits; do not write your own rules): the snapshot has snap.sealDue and snap.sealDone. On Stormspire Keep, once the locks are full and 6 waves are done, snap.sealDue is true between waves and the next wave will not start until the screen calls engineRef.current?.completeRiftSeal().

3. Wiring in src/App.tsx:
   - State: sealOpen (boolean). A ref sealPaidRef (boolean), set to false wherever battleOrderRunRef is reset (a battle starts or restarts).
   - The offer card. When snap.sealDue is true, no battle order card is open and the Seal screen is closed, show a card in the Rune Forge column, in the same place and style as the battle order card. Title: "Rift Seal". Text: "Your locks are full. Read the Rift Seal to bring the Final Wave." Button: "Read the Rift Seal". Tapping the text speaks it (sound.speakNarration). No timer. The student may keep building before they tap the button. If a battle order is due at the same moment, the battle order comes first.
   - Opening the screen: remember whether the battle was paused, call engineRef.current?.setPaused(true), set sealOpen true. Closing it: set the pause back to what it was.
   - The length comes from settings.sealLength. The passage comes from getRiftSeal(activeLevel).
   - Pay with the existing handlePayCrystals(amount), once a battle (sealPaidRef). Do not call anything that counts a Forge word, a lock, the Mega Forge streak or hero power charge.
   - When the student taps Continue on the result, call engineRef.current?.completeRiftSeal() and close the screen. Call it after either path and after any result, right or wrong. If the student leaves with Back before finishing, do not call it; the offer card shows again.

4. The Seal screen (your design; a full reading screen over the battle; readable at 1366 x 768 and 1093 x 614 with no scrolling at Normal length; Lexend or OpenDyslexic as chosen; passage text at least 24 px, high contrast; no timer, no countdown, no clock on screen at any point):
   - Title: "Rift Seal" and the passage title (seal.title).
   - The passage, one sentence per line or as a paragraph, built from sealWords / sealTokens. Every word is its own tap target and plays that word's clip (sound.speakWord, the same as the battle order card). A speaker button plays the whole passage word by word.
   - Two buttons under it when canReadSealAloud() is true: "Read it aloud" and "Read it, then tap Done". When canReadSealAloud() is false (Tap only mode, or the checker is offline) show only "Done" with the line "Read the Seal. Then tap Done."
   - A "Back" button that closes the screen without finishing.

5. Read aloud path (call startSealRead from the student's tap on "Read it aloud", exactly as the README shows):
   - onSentence(i): light sentence i and dim the others. Show the line "Read the lit sentence. Then tap Next." and a "Next" button (on the last sentence the button says "Finish"). Next calls reader.next(). Tapping a word to hear it is turned off while the mic is recording. A small mic level meter from onLevel is welcome.
   - onChecking: show "Checking your read..." (no spinner countdown).
   - onDone with ok true: result = sealReadResult(r.wordsRight, r.wordsTotal); speed = recordSealRead(seal.id, length, r). If sealPaidRef is false: pay sealPay(activeLevel, true, result) and set sealPaidRef true. Then show the result:
     - The passage again with each word colored from r.sentences (right: normal bright text; missed: amber with an underline, never red). Every word can be tapped to hear.
     - "Words right: 36 of 40"
     - Reading speed, shown to the student (Mr. Scott, Dec 10). First read: "First read: 62 words a minute". Later reads: "First read: 62. This read: 70 (+8)". Use speed.baseline.wcpm, speed.last.wcpm and speed.change; show a minus change plainly, with no bad-news color. Add "New personal best!" when speed.isBest and it is not the first read.
     - What was paid: "+90 Rift Seal" (or the amount paid). On a repeat read show "Practice read. No crystals."
     - If result is 'help': the line "Tap the amber words to hear them. Then read it again."
     - Buttons: "Read it again" (starts the read aloud path again; pays nothing; still records the speed) and "Continue" (step 3).
     - Add each word in r.missed to the Words to practice list the Forge's misses go to (forgeStatsRef.current.practice), without repeats.
   - onDone with ok false: release nothing yourself (the reader already did). Show one plain line and the tap path's "Done" button. Lines by r.why: 'mic-blocked' or 'no-mic': "The microphone is not on. Read the Seal, then tap Done." 'offline', 'busy' or 'checker': "The checker is not answering. Read the Seal, then tap Done." 'quiet': "I did not hear a voice. Try again, or read it and tap Done." (also show "Read it aloud" again). 'stopped' and 'tap-only': no line.
   - If the screen closes for any reason during a read, call reader.stop().

6. Tap path ("Read it, then tap Done" or "Done"):
   - check = pickSealCheck(seal, length). Show that one sentence built from sealTokens(sentences[check.sentence], check.key) with the hidden word as a blank box, and three choice buttons from sealCheckChoices(check). Each choice can be heard. Line: "Tap the missing word."
   - One pick only. result = sealTapResult(firstPickRight). If sealPaidRef is false: pay sealPay(activeLevel, false, result) and set sealPaidRef true. Show the full sentence with the right word in place, "+60 Rift Seal" (or the amount paid), and "Continue" (step 3). No reading speed on this path and no recordSealRead call.

7. Spanish captions on: under each instruction line show the Spanish line. Keep the passage in English. "Lee la oración iluminada. Luego toca Siguiente." / "Lee el Sello. Luego toca Listo." / "Toca la palabra que falta." / "Tus candados están llenos. Lee el Sello de la Grieta para traer la Oleada Final." / "Toca las palabras en ámbar para oírlas. Luego léelo otra vez." / "Palabras correctas" / "Primera lectura" / "Esta lectura" / "¡Nuevo récord personal!"

8. Settings (src/components/SettingsModal.tsx): inside the Teacher Mode area, next to the "Tap only mode (no microphone)" row and in the same style, add a row. Label: "Rift Seal length". Helper text: "Short is about half the words. The pay is the same." Three buttons: Short, Normal, Long, calling update('sealLength', value). It shows only when teacherMode is true.

9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-153: the Rift Seal in Stormspire Keep. With locks full and 6 waves done the student reads 'The Rift Froze'; finishing it brings the Final Wave. Read aloud: one sentence at a time, scored by the speech worker, shows words right and words a minute next to the first read. Tap only: read, tap Done, one missing-word check. Pays once (90 aloud, 60 tapped, 18 with help). Teacher setting: Rift Seal length. Logic from studio-code/S-153." Add to Mr. Scott's decisions in BUILD.md: "Rift Seal (Mr. Scott, Dec 6 and Dec 10; S-153): boss levels have a Seal passage read before the Final Wave. No timer on screen. Students see their reading speed; the first read aloud is the baseline and each later read shows beside it. Speeds stay on the device. Tap only is a full path. Seal length (short, normal, long) is a Teacher setting. Rules in src/data/riftSeal.ts and src/lib/sealReading.ts; do not change them without Claude."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Stormspire Keep, fill the locks and clear 6 waves: the card "Rift Seal" shows in the Forge column, and no wave starts until the Seal is read.
3. Tap "Read the Rift Seal": the passage shows, the battle is frozen, and every word can be tapped to hear.
4. Read it aloud, one sentence at a time: the result shows words right, "First read: __ words a minute", and the pay. Tap "Read it again": the new speed shows beside the first one, with no new crystals.
5. Tap Continue: the Final Wave comes and the Frostfang Wyrm is in it.
6. In Tap only mode: read, tap Done, pick the missing word, Continue. The Final Wave comes.
7. Teacher Mode, Settings: "Rift Seal length" has Short, Normal and Long, and Short shows 3 sentences.
8. No clock or countdown anywhere on the Seal screen.

CLAUDE TESTS AFTER:
- sealReading.ts byte for byte; speech.ts, metrics.ts and the engine equal the tested files plus AI Studio's own lines.
- `tools/studio-tests/s153_seal_reading.mts` 18 of 18 and `studio-code/S-153/s153-gate.test.ts` 6 of 6 on the synced code.
- Browser at both sizes: the offer card, the pause, the tap path end to end, pay once, Continue brings the Final Wave, Back leaves the Seal due, no timer text, fits without scrolling, the Settings row behind the teacher lock, Spanish lines. The mic path cannot run headless: Mr. Scott's read is its test.

---

## S-152B: Frost Witch and the Frostfang Wyrm (Frost Ward, Frost Breath, torn wing, Witch call)

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: yes (tested on Studio 7f01bb1 plus S-149 and S-152; folder studio-code/S-152B/)
Goes with: docs/BRIEF-W3-L6.md section 3; Mr. Scott (Dec 10): keep Frost Breath

Why: Stormspire Keep's two new creatures. The Frost Witch shields creatures near her with ice, and fire melts it, which gives the Flamethrower its job. The Frostfang Wyrm is the World 3 boss: it flies, freezes one tower for a moment and swoops low when it does, lands for good when wounded, and calls Witches. The same rules go into the Balance Lab so the Lab and the game agree. Neither creature appears in a battle until S-154 puts them in the waves.

PASTE INTO AI STUDIO:

```
Task S-152B: add the Frost Witch and the Frostfang Wyrm (rules, Lab rules, intel cards, pictures). Do only this task. S-152 must already be in the code.

Files to change: src/data/level1.ts (5 edits), src/game/CanvasBattleEngine.ts (12 edits), src/balance/sim.ts (10 edits), src/data/intel.ts (1 edit), src/game/sprites.ts (2 edits), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other file. Words, runes, waves, balance numbers, every other creature and defender, maps, speech, audio, save data, the teacher lock.

1. Apply these files from studio-code/S-152B/ in jimmaoscott-lang/rift-runners (main branch), each in order: level1.ts.edits.txt, CanvasBattleEngine.ts.edits.txt, sim.ts.edits.txt, intel.ts.edits.txt, sprites.ts.edits.txt. Copy exactly. Do not retype numbers. If a FIND text is not in the file, stop and tell Mr. Scott which file and which edit.
2. The pictures are already in the repo: src/assets/images/sprite_frost_witch_1796668130445.jpg and sprite_frostfang_wyrm_boss_1796668042902.jpg. Do not make new ones.
3. Looks (yours). Lines marked "S-152B look: AI Studio may restyle" are plain placeholders: the ice ring on a warded creature, the frozen shell on a frozen tower, the words "FROST BREATH", "FROZEN" and "WARD MELTED!", and the Wyrm on the ground. You may make them look better in the World 3 style. Keep every rule, number and timer exactly as written, and keep a clear sign a student can see for each: which creatures are warded, which tower is frozen, and when the Wyrm is on the ground.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-152B: Frost Witch (Frost Ward on 3 nearby creatures; fire melts it) and the Frostfang Wyrm (Frost Breath freezes one tower 2.5 seconds and it swoops down 3 seconds; lands for good under 3/4 health; calls 2 Witches twice). A wave group marked finalOnly comes only in the Final Wave. Same rules in the Balance Lab. Code from studio-code/S-152B." Add to Mr. Scott's decisions in BUILD.md: "Frostfang Wyrm (Mr. Scott, Dec 10): it comes once, in the Final Wave after the Rift Seal. Frost Breath stays: it freezes the closest tower for 2.5 seconds every 9 seconds and the Wyrm swoops to the ground for 3 seconds. All its numbers are in FROSTFANG_RULES in src/data/level1.ts; do not change them without Claude."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Intel (in Stormspire Keep) shows cards for the Frost Witch and the Frostfang Wyrm, with Spanish when Spanish help is on.
3. Every other level plays as before.
(The creatures show up in battle after S-154.)

CLAUDE TESTS AFTER:
- Each file equals the tested file except AI Studio's restyled looks; `studio-code/S-152B/s152b-creatures.test.ts` 11 of 11; Lab cells on W3-L5, W3-L4, W2-L5, W1-L4 unchanged.
- `tools/studio-tests/s152_keep.py` at both sizes (13 of 13), `s121_check.py`, `s148_limit.py`.

---

## S-152: Flamethrower (Stormspire Keep's new tower; Firestorm shows "Opens in World 4")

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: yes (tested on Studio 7f01bb1 plus S-149; folder studio-code/S-152/)
Goes with: docs/BRIEF-W3-L6.md section 2; Power Plan step 6

Why: Each level's reward is one new tower. Stormspire Keep's is the Flamethrower: short range, fast, burns packs on the ground, stops troll healing and melts the Frost Witch's ice. It cannot hit fliers, so the Flak Cannon keeps its job.

PASTE INTO AI STUDIO:

```
Task S-152: add the Flamethrower to Stormspire Keep (W3-L6). Do only this task.

Files to change: src/data/level1.ts (5 edits), src/game/CanvasBattleEngine.ts (23 edits), src/game/sprites.ts (2 edits), src/data/ellSpanish.ts (1 edit), src/components/BattleHUD.tsx (1 edit), src/balance/testPlans.ts (1 edit), src/balance/planned/plannedLevels.ts (1 edit), docs/SESSION-LOG.md.
Leave alone: every other file. Words, runes, waves, balance numbers, every other defender and creature, maps, speech, audio, save data, the teacher lock.

1. Apply these files from studio-code/S-152/ in jimmaoscott-lang/rift-runners (main branch), each in order: level1.ts.edits.txt, CanvasBattleEngine.ts.edits.txt, sprites.ts.edits.txt, ellSpanish.ts.edits.txt, BattleHUD.tsx.edits.txt, testPlans.ts.edits.txt, plannedLevels.ts.edits.txt. Copy exactly. Do not retype numbers. If a FIND text is not in the file, stop and tell Mr. Scott which file and which edit. The engine file has 23 edits; 16 of them are the same one-line swap to the new helper isFlying(...). Do them all.
2. The picture is already in the repo: src/assets/images/sprite_flamethrower_1796667916928.jpg. Do not make a new one.
3. Looks (yours). The lines marked "S-152 look: AI Studio may restyle" draw the fire shot as a plain orange streak. You may make it look like a short stream of fire from the nozzle. Keep who gets hit, the damage, the range, the timing and the ground-only rule exactly as written. Use an existing fire sound for the shot, quiet, since it fires 3 times a second.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-152: Flamethrower in Stormspire Keep (125; ground only; fire; splash 2.0; range 4.2; Blue Flame 185; Firestorm opens in World 4). Engine helper isFlying() answers 'is this creature in the air' everywhere. Code from studio-code/S-152."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Stormspire Keep's tower list ends with the Flamethrower (125 crystals), with its picture.
3. Place one by the road: it burns ground creatures near it and never shoots a flier.
4. Upgrade it to Level 3: Blue Flame can be bought; Firestorm says "Opens in World 4".
5. The Silver Crown has no Flamethrower and plays as before.

CLAUDE TESTS AFTER:
- Each file equals the tested file except AI Studio's restyled looks; `studio-code/S-152/s152-flame.test.ts` (8 tower checks); Lab cells on built levels unchanged.

---

## S-151: Stormspire Keep gets its own map (ruined keep, rift in the breach, two switchbacks)

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: no (art and map tracing are AI Studio's)
Goes with: docs/BRIEF-W3-L6.md section 1; Level workflow stage 5

Why: Stormspire Keep borrows Mistveil Gorge's map. This gives the boss level its own, with a road Claude sketched and scored on the robot (coverage 0.94, target 0.9 to 1.1; longest straight run 19%, so the Rail gets no long lane).

PASTE INTO AI STUDIO:

```
Task S-151: give World 3 Level 6 (Stormspire Keep) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (the seven map lines at the top of W3_LEVEL6 only), src/game/sprites.ts (the 'w3-l6' map entry only), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and map, the rest of W3_LEVEL6 (waves, balance, words, runes, and the lines after it that set its defenders), every creature and defender, speech, audio, the tutorial, save data and the Balance Lab code.

1. Make a new battlefield image: src/assets/images/map_w3_l6_stormspire_keep_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Look: use src/assets/images/plate_w3_l6_stormspire_keep_1796668244570.jpg as the style reference. Same 2.5D top-down hand-inked World 3 style as The Silver Crown and Mistveil Gorge: a ruined keep on a storm-struck stone spire, broken dark-gray battlements, heavy purple-gray storm clouds past the edges with distant lightning, and a wide open courtyard of dim gray-green ground that is a clear mid-tone, never black. The pale cobblestone road is the same width as on The Silver Crown. Open buildable ground, no painted tower pads. Frost only on wall tops and rock edges. Any frost or snow on open ground must be warm cream or gray, never bluish white (World 3 reads bluish-white ground as a cliff drop where towers cannot go).
   Layout (positions are fractions of width and height, from the top left):
   - Battlements run along the top edge. A storm has torn a breach in the north-east wall. The purple rift swirls inside that breach at about (0.96, 0.16), with open sky around it.
   - The road runs through these points in order: (0.96, 0.16), (0.78, 0.14), (0.62, 0.20), (0.62, 0.32), (0.76, 0.38), (0.80, 0.50), (0.66, 0.56), (0.50, 0.48), (0.36, 0.40), (0.24, 0.46), (0.24, 0.60), (0.38, 0.66), and ends at the Rift Anchor at about (0.52, 0.70).
   - So: west along the upper battlements, a first switchback down the right side, across the keep to the left, a second switchback, then into the inner courtyard. Keep every bend. Do not straighten the road.
   - Between the legs of road there is open courtyard ground (no walls), so a defender there can reach two legs.
   - Scenery that blocks building: a broken spire at about (0.40, 0.24) and a tall spire at about (0.88, 0.70), each a small round footprint about 0.08 of the width across; the breach wall around the rift.
   - The Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) sits at the road's end, about (0.52, 0.70).
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) plain ground with nothing the student needs, so the Rift Locks bar stays clear.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l6' at the new image.
3. In W3_LEVEL6 (src/data/level1.ts) replace only these seven lines (they borrow W3_LEVEL4's map today): pathUv, riftUv, campUv, wardenUv, riverUv, noBuildPolys, backdropImage. Put its own values in their place:
   - pathUv: trace the center line of the painted road from the rift to the Anchor platform, 24 to 32 points, so creatures walk on the road.
   - riftUv in the breach, campUv on the Anchor platform, wardenUv on open ground just beside the Anchor.
   - riverUv: [].
   - noBuildPolys: the battlements along the top, the breach wall around the rift, each spire, the Anchor platform, and any cliff edge or cloud. Label each one. Towers may go on all open courtyard ground, including between the legs of road.
   - backdropImage: the new image.
   Do not touch the line that starts "// S-145: W3-L6 copies W3-L5" or anything below it.
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must snap to the road. The existing rule stays: no trail defenders in the first quarter of the trail.
5. In BUILD.md, Mr. Scott's decisions, add: "Stormspire Keep (W3-L6) map (Claude, Dec 10, S-151): a ruined keep; the rift opens in a breach in the north-east wall; the road runs west along the battlements and drops through the keep in two switchbacks to the Anchor in the inner courtyard. Coverage score target 0.9 to 1.1 (sketch scored 0.94)."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-151: Stormspire Keep has its own map. Words, waves and balance unchanged."
7. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Stormspire Keep shows the new keep map. Creatures walk on the painted road the whole way, from the breach to the Anchor.
3. Towers cannot go on the battlements, the spires or the breach wall; they can go on the courtyard ground between the legs of road.
4. A Spike Pit snaps onto the road.
5. The open ground is easy to see (not too dark) on your screen.
6. Mistveil Gorge and The Silver Crown look and play as before.
7. Sync now.

CLAUDE TESTS AFTER:
- pathUv follows the painted road (overlay), trail about 2,200 to 2,450 px at 1400 wide, coverage 0.9 to 1.1 on the traced fields, longest straight run under 25%, no-build shapes cover walls, spires and the breach, the Locks bar corner is clear, both screen sizes.
- Only the seven map lines, the one sprites.ts entry and the new image changed.

---

## S-150: Ten new word clips for Stormspire Keep's battle orders and Rift Seal

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: no (audio is AI Studio's)
Goes with: docs/BRIEF-W3-L6.md section 8; Level workflow stage 3

Why: Stormspire Keep's battle orders and the Rift Seal use 10 words that have no clip yet. Every word a student must read can be tapped to hear, so each needs one.

PASTE INTO AI STUDIO:

```
Task S-150: record 10 new word clips. Do only this task.

Files to change: public/assets/audio/words/ (the word sprite and its manifest), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, every existing clip (words, sounds, the "es" Spanish audio, UI sounds, narration), word lists and levels.

1. Record these 10 words in Leda's voice, American English, the word alone, clean start and end, the same loudness as the other word clips. The sounds are in docs/word-ipa.json in jimmaoscott-lang/rift-runners (main branch):
   boss (bɑs), pass (pæs), ran (ɹæn), shrank (ʃɹæŋk), was (wʌz), we (wi), went (wɛnt), where (wɛɹ), white (waɪt), witch (wɪtʃ).
   Watch these: "was" ends in a z sound and has the vowel of "cup". "shrank" starts with sh plus r, and its vowel is the short a of "cat" before nk. "pass" and "ran" have the short a of "cat", never the vowel of "hot".
2. Add them to the word sprite and manifest the way the other word clips are stored. Keep every existing clip exactly as it is.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-150: 10 new word clips (boss, pass, ran, shrank, was, we, went, where, white, witch) for Stormspire Keep's battle orders and Rift Seal."
4. This prompt adds audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now.
3. After Claude rebuilds the listening page (or in a Stormspire Keep battle order): each of the 10 words says the right word.

CLAUDE TESTS AFTER:
- The 10 words are in the manifest; no existing clip's bytes changed; every word and choice in the Keep's 47 orders and the Seal has a clip.
- Rebuild `word-sound-check.html` (`tools/word-sound-check/build.py`) so Mr. Scott can listen with "Changed only".

---

## S-149: Stormspire Keep's own battle orders, and the Rift Seal's text and rules (code only)

Status: tested (Dec 10, Test 80, Studio da2a8ca: passed)
Prewritten code: yes (tested on Studio 7f01bb1; folder studio-code/S-149/)
Goes with: docs/BRIEF-W3-L6.md sections 7 and 8; docs/W3-ORDERS-AND-SEAL.md

Why: Stormspire Keep has been reviewing The Silver Crown's battle orders. This gives it its own bank of 47 (34 boss orders and 13 of the best Silver Crown ones) and adds the Rift Seal passage "The Rift Froze" in three lengths with its rules. A student sees only the new orders for now; the Seal screen is S-153.

PASTE INTO AI STUDIO:

```
Task S-149: copy two prewritten data files. Do only this task.

Files to change: src/data/battleOrders.ts (replace the whole file), src/data/riftSeal.ts (new), docs/SESSION-LOG.md.
Leave alone: every other file. The battle order card, src/App.tsx, the engine, speech, audio, levels, waves, balance, save data.

1. Copy studio-code/S-149/battleOrders.ts from jimmaoscott-lang/rift-runners (main branch) over src/data/battleOrders.ts exactly (the whole file). Copy studio-code/S-149/riftSeal.ts to src/data/riftSeal.ts exactly. Do not retype or change any order, key, choice or sentence.
2. Do not import riftSeal.ts anywhere yet. S-153 uses it.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-149: Stormspire Keep has its own bank of 47 battle orders (34 boss orders, 13 reused from The Silver Crown). New data file riftSeal.ts holds the Rift Seal 'The Rift Froze' in three lengths with its checks and pay; nothing uses it until S-153. Code from studio-code/S-149."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Stormspire Keep a battle order still comes before Waves 3, 5 and 7, and now some name the boss, the witch or the gate (for example "Use flame on the witch.").
3. The Silver Crown's battle orders work as before.
(Words with no clip yet stay silent when tapped until S-150.)

CLAUDE TESTS AFTER:
- Both files equal studio-code byte for byte; `studio-code/S-149/s149.test.ts` 9 of 9.

---

## S-148: Crystal limit: the Forge closes at 1,000 crystals

Status: tested (Dec 10, Test 78, Studio 7f01bb1: passed)
Prewritten code: yes (tested on Studio c5b1b93; folder studio-code/S-148/)
Goes with: Mr. Scott's decision (Dec 10); Test 77

Why: A student can pause before Wave 1 and read without limit. Paused reading pays crystals, fills locks (+100 each) and charges hero powers. The limit stops a stockpile. The Balance Lab shows no Normal, Hard or Expert player reaches 1,000 on any level (highest 863), so the limit changes no level's balance.

PASTE INTO AI STUDIO:

```
Task S-148: crystal limit. When a student holds 1,000 crystals or more, the Rune Forge closes until they spend. Do only this task.

Mr. Scott's rules:
1. At 1,000 crystals or more the whole Rune Forge closes, mic and tap both, and reopens as soon as the student drops below 1,000.
2. In the Forge's place show a large message, tappable to hear: "Crystals full! Build or upgrade to earn more."
3. Rewards always pay in full. A lock bonus at 950 lands at 1,050. Never clamp crystals.
4. If nothing is left to buy, the Forge stays open and words pay no crystals, so locks can still fill and the Final Wave can still come.
5. The same rule paused or unpaused.

Files to change: src/lib/crystalLimit.ts (new), src/App.tsx, src/game/CanvasBattleEngine.ts, src/balance/sim.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: speech checking, voice fits, Spanish help, the tap check, Tap only mode, words, runes, audio, battle orders, save data, the teacher lock, levels, waves, balance numbers, kill pay.

1. Copy studio-code/S-148/crystalLimit.ts from jimmaoscott-lang/rift-runners (main branch) into src/lib/crystalLimit.ts exactly.
2. Apply studio-code/S-148/App.tsx.edits.txt (5 edits), CanvasBattleEngine.ts.edits.txt (1 edit) and sim.ts.edits.txt (4 edits), in order. Copy exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one.
3. Build the card (yours to design). In App.tsx the Forge's state is the variable forgeCrystal ('open', 'full' or 'noPay').
   - When forgeCrystal is 'full': cover the whole Rune Forge panel with a card. Keep RuneForgePanel mounted underneath (do not unmount it or change its key), so the student's current word and streak are still there when the Forge reopens. The card shows CRYSTALS_FULL_MESSAGE from crystalLimit.ts in Lexend, at least 22 px, high contrast, centered in the panel, with a speaker icon. Tapping the card or the icon speaks the message (use sound.speakNarration, the same helper the kill crystal tip uses; no new audio file). With Spanish captions on, show CRYSTALS_FULL_MESSAGE_ES under it in smaller text. No timer, no countdown. The card must fit inside the Forge panel at 1366 x 768 and at 1093 x 614.
   - When forgeCrystal is 'noPay': the Forge works as normal. Show NOTHING_TO_BUY_LINE (and NOTHING_TO_BUY_LINE_ES with Spanish captions on) as one small line at the top of the Forge panel.
   - When forgeCrystal is 'open': nothing changes.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-148: crystal limit. At 1,000 crystals the Rune Forge closes (mic and tap) and shows 'Crystals full! Build or upgrade to earn more.' until the student spends below 1,000. Rewards pay in full; with nothing left to buy, the Forge stays open and words pay 0. Same paused or not. The Balance Lab follows it. Code from studio-code/S-148." Add to Mr. Scott's decisions in BUILD.md: "Crystal limit (Mr. Scott, Dec 10; S-148): at 1,000 crystals or more the whole Rune Forge closes, mic and tap, and reopens below 1,000, with the message 'Crystals full! Build or upgrade to earn more.' Rewards pay in full (no clamping). Nothing left to buy: the Forge stays open and words pay 0. Same paused or not. Known and accepted for now: a paused student can read to 1,000, spend and repeat. Rules in src/lib/crystalLimit.ts; do not change them without Claude."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In any battle, pause and read in the Forge until crystals reach 1,000: the Forge is covered by "Crystals full! Build or upgrade to earn more." Tap it: you hear the line.
3. Build or upgrade something to drop below 1,000: the Forge comes back with the same word it had.
4. Unpaused, the same happens.
5. Tap only mode still works.

CLAUDE TESTS AFTER:
- crystalLimit.ts equals studio-code byte for byte; App.tsx, CanvasBattleEngine.ts and sim.ts equal c5b1b93 plus the prewritten edits, except AI Studio's card code in App.tsx (read it: the panel stays mounted, no new timer).
- `SYNCED=1 python3 -I tools/studio-tests/s148_limit.py` at 1366 x 768 and 1093 x 614 (26 of 26 with the card checks: 24 logic checks plus the card on both levels).
- `tools/studio-tests/s121_check.py` at both sizes (Tap only unchanged).
- Golden plans: W3-L5 golden set unchanged (the limit never triggers there).

---

## S-147: The mic stops listening sooner in a noisy room

Status: tested (Dec 10, Test 77, Studio c5b1b93)
Prewritten code: yes (tested on Studio 169eaa7; folder studio-code/S-147/)
Goes with: Mr. Scott's mic timing test (Dec 10)

Why: With a TV on, Mr. Scott waited 3 to 5 seconds for each mic result (2 to 3 with it off). The game decides the reader is done when the mic goes quiet, and it used one fixed loudness line. TV noise sits above that line, so the game waited for its 4.2 second cap. A classroom will do the same. This learns the room's noise between words and sets the line above it. In a quiet room nothing changes.

PASTE INTO AI STUDIO:

```
Task S-147: the mic stops listening sooner in a noisy room. Do only this task.

Files to change: src/lib/noiseFloor.ts (new), src/lib/speech.ts (6 edits), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other file. Speech scoring, voice fits, Spanish help, the tap check, Tap only mode, words, runes, audio, save data, the teacher lock, levels and balance.

1. Copy studio-code/S-147/noiseFloor.ts from jimmaoscott-lang/rift-runners (main branch) into src/lib/noiseFloor.ts exactly.
2. Apply studio-code/S-147/speech.ts.edits.txt to src/lib/speech.ts, in order. Copy exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-147: the mic's end-of-speech line follows the room's noise (twice the noise, between 0.013 and 0.04), learned while the mic is idle between words. Quiet rooms unchanged. Code from studio-code/S-147." Add to Mr. Scott's decisions in BUILD.md: "Mic end-of-speech line (Claude, S-147): learned from room noise between words, never below 0.013 or above 0.04. Do not change the speech timing numbers without Claude."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. With the TV on, read 5 words on the mic after the first one: each result comes about as fast as with the TV off (about 2 to 3 seconds).
3. With the TV off, the mic works as before.
4. Tap only mode still works.

CLAUDE TESTS AFTER:
- noiseFloor.ts and speech.ts equal studio-code byte for byte (169eaa7 plus the 6 edits).
- `s147_endpoint.mts` gives the same table as studio-code/S-147/README.md.

---

## S-146: Battle orders in the game (W3-L5; Stormspire Keep reviews the same orders)

Status: tested (Studio 4a2a72c, Test 75: passed)
Prewritten code: yes (order data and rules; tested on Studio e7e0fa2 plus S-144 and S-145; folder studio-code/S-146/). The card a student sees is AI Studio's.
Goes with: docs/BRIEF-W3-L5.md section 7 (Mr. Scott, Dec 9: build battle orders with The Silver Crown); Test 73 problem 2; docs/LAB-READING-EXTRAS.md

Why: the Balance Lab already pays 3 battle orders a battle on W3-L5 and W3-L6 (S-124), but the game has none, so the Lab and the game disagree. Battle orders are the first connected-text reading in the game: a short command the student reads between waves, then a quick check. They pay crystals only and never change the battle.

PASTE INTO AI STUDIO:

```
Task S-146: battle orders in The Silver Crown (W3-L5) and Stormspire Keep (W3-L6). Do only this task. S-144 must already be in the code.

Files to change: new src/data/battleOrders.ts (copied), src/balance/readingExtras.ts (1 comment edit), src/App.tsx (wiring only), one new card component (for example src/components/BattleOrderCard.tsx, your design), public/assets/audio/words/ (8 new clips in the sprite and manifest), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the battle engine, the Rune Forge's words and pay, speech checking, voice fits, Spanish help settings, save data, the teacher lock, waves, balance, towers, creatures, maps and the Balance Lab numbers.

1. Copy studio-code/S-146/battleOrders.ts from jimmaoscott-lang/rift-runners (main branch) to src/data/battleOrders.ts exactly. Apply studio-code/S-146/readingExtras.ts.edits.txt to src/balance/readingExtras.ts. Do not retype or change the orders, keys or choices. If a FIND text is not in the file, stop and tell Mr. Scott.

2. Wiring in src/App.tsx (use the functions in battleOrders.ts; do not write your own timing or pay rules):
   - Keep a ref per battle: const battleOrderRunRef = useRef(newBattleOrderRun()); set it to newBattleOrderRun() whenever a battle starts or restarts (the effect that mounts the BattleEngine).
   - Keep state for the open order: activeOrder (the { order, beforeWave } returned below, or null).
   - On every snapshot change (snap.phase, snap.wave, snap.bonusActive), if no order is open, call nextBattleOrder(activeLevel, snap, battleOrderRunRef.current). If it returns something, open the card with it. It returns orders only between waves (never during a wave), 3 a battle on these two levels, and nothing on every other level.
   - speakMode for pay: !speech.isTapOnly() && azureStatus !== 'off' && speech.engine() !== 'off'.
   - Pay with the existing handlePayCrystals(amount). Do not call onWordRead or anything that counts a Forge word, a lock, the Mega Forge streak or hero power charge.

3. The card (your design, readable at 1366 x 768 and 1093 x 614; Lexend or OpenDyslexic as chosen; large high-contrast text; it sits over or inside the Rune Forge column and never covers the battlefield):
   - Title: "Battle Order". Step 1: the order in large text, built from battleOrderTokens(order). Every word is its own tap target and plays that word's clip (the same word audio the Forge uses). A speaker button plays the words of the order one after another. Instruction line: "Read the order. Then tap Ready." Button: "Ready".
   - Step 2: the same order with the hidden word (token.hidden) shown as a blank box, plus three choice buttons from battleOrderChoices(order). Each choice can be heard (a small speaker on each, or long press). Instruction line: "Tap the missing word."
   - Right on the first try: show the full order with the word in place, pay battleOrderPay(level, speakMode, 'first') and show "+27 Battle order" (or the amount paid). Close.
   - Wrong: if battleOrderAllowsSecondTry(difficulty) (Expert), say "Try again" and let them pick once more: right pays battleOrderPay(level, speakMode, 'second'), wrong pays battleOrderPay(level, speakMode, 'miss'). On other difficulties a wrong pick shows the right word in place and pays battleOrderPay(level, speakMode, 'miss'). Show a "Got it" button before closing.
   - No timer of any kind, no countdown. The battle is not paused and does not change; the student can still place and upgrade towers. If the next wave starts while the card is open, the card stays until answered.
   - With Spanish captions on, show under the instruction lines: "Lee la orden. Luego toca Listo." / "Toca la palabra que falta." / "Intenta otra vez." Keep the order itself in English.
   - Tap only mode works fully (the card is all taps).

4. New clips in Leda's voice in the word sprite and manifest, the word alone, clean start and end, sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners: chase, crush, fling, one, scan, shake, smash, to. Keep every existing clip exactly as it is. The other 86 words in the orders already have clips; if any word in an order or choice has no clip, tell Mr. Scott which.

5. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-146: battle orders. 48 orders (Claude's bank) in W3-L5 and W3-L6, 3 a battle before Waves 3, 5 and 7; read, then tap the missing word; pays 27 (mic) or 18 (Tap only), 9 for an Expert second try, 5 for a miss; crystals only. 8 new clips. Code from studio-code/S-146." Add to Mr. Scott's decisions in BUILD.md: "Battle orders (Mr. Scott Dec 9; Claude's design Dec 10, S-146): from W3-L5, 3 a battle in World 3 between waves (rules and pay in src/data/battleOrders.ts, matching the Balance Lab). The student reads the order, then taps the missing word. Crystals only: never changes the battle, the Forge word count, locks, the Mega Forge streak or hero powers. No timer. Orders, keys and choices are Claude's; do not change them without Claude."

6. This prompt adds audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint, build and check:audio pass.
2. In The Silver Crown, after Wave 2 ends, a Battle Order card appears. Tap a word: it plays. Tap Ready, then the right word: crystals go up by 27 (18 in Tap only).
3. A wrong pick on Normal shows the right word and pays 5. On Expert a wrong pick says "Try again".
4. Cards come again after Waves 4 and 6, and never during a wave. Mistveil Gorge has no cards.
5. Sync now.

CLAUDE TESTS AFTER:
- battleOrders.ts equals studio-code/S-146 byte for byte; readingExtras.ts edit applied; Lab hashes unchanged (lab_cells W3-L5 Hard and Expert).
- Headless play of W3-L5 at both sizes: cards before Waves 3, 5, 7 only; pay 27 / 18 / 9 / 5; every word and choice has a clip (manifest check against the 94 bank words); Tap only path; no card on W3-L4; console clean.

---

## S-145: The Silver Crown waves and health

Status: tested (Dec 10, Studio 169eaa7, Test 76: passed)
Prewritten code: yes (tested on Studio 4a2a72c, the traced road; folder studio-code/S-145/)
Goes with: docs/BRIEF-W3-L5.md sections 4 and 5; Power Plan step 6

Why: The Silver Crown still borrows Skyreach Bridge's waves, so the Storm Hawk and Ice Gargoyle never show up. This gives it its own seven waves (half the creature health flies; the hawk flock finale Mr. Scott kept) and its own health, set on the robot to play a little under Mistveil Gorge. Stormspire Keep keeps the waves it has now.

PASTE INTO AI STUDIO:

```
Task S-145: The Silver Crown (W3-L5) waves and health. Do only this task. S-144 must already be in the code.

Files to change: src/data/level1.ts (2 edits), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other file and every other level. Words, runes, speech checking, voice fits, Spanish help, audio, save data, the teacher lock, maps, towers and creatures.

1. Apply studio-code/S-145/level1.ts.edits.txt from jimmaoscott-lang/rift-runners (main branch) to src/data/level1.ts, in order. Copy exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-145: The Silver Crown has its own seven waves (Storm Hawk scout in Wave 2, first flock and Ice Gargoyle in Wave 3, flock of 10 to end Wave 7) and health Easy 0.235, Normal 0.41, Hard 0.275, Expert 0.265. Stormspire Keep keeps its waves. Code from studio-code/S-145." Add to Mr. Scott's decisions in BUILD.md: "The Silver Crown waves and health (Claude, S-145): fliers are about half of the creature health; health set on the robot to play a little under Mistveil Gorge. Do not change W3-L5 waves or balance without Claude. Stormspire Keep pins its own waves until its level brief."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Silver Crown: one Storm Hawk flies in at the end of Wave 2; a flock and one Ice Gargoyle come in Wave 3; Wave 7 ends with a big flock of hawks.
3. Stormspire Keep plays the same waves as before.

CLAUDE TESTS AFTER:
- level1.ts equals the tested file plus the two edits; every other level unchanged; health matches the robot run on the traced road.
- Mr. Scott plays The Silver Crown on Normal and Expert (level workflow stage 8).

---

## S-144: Flak Cannon, Storm Hawk and Ice Gargoyle (Storm Flak shows "Opens in World 4")

Status: tested (Studio 4a2a72c, Test 75: passed)
Prewritten code: yes (tested on Studio e7e0fa2; the edits avoid every line S-143 changes; folder studio-code/S-144/)
Goes with: docs/BRIEF-W3-L5.md sections 2 and 3; Power Plan step 6

Why: The Silver Crown's new tower and creatures. The Flak Cannon hits only fliers, and its burst hurts only fliers. Its first specialty (Storm Flak) is a World 4 reward, so in World 3 it shows "Opens in World 4" and cannot be bought (Mr. Scott's reward rule, Dec 9). The art is already banked. The Balance Lab learns the same rules so its numbers match the game.

PASTE INTO AI STUDIO:

```
Task S-144: Flak Cannon, Storm Hawk and Ice Gargoyle. Do only this task.

Files to change (prewritten edits): src/data/level1.ts (8), src/game/CanvasBattleEngine.ts (9), src/game/sprites.ts (4), src/components/BattleHUD.tsx (4), src/data/intel.ts (1), src/data/ellSpanish.ts (1), src/balance/sim.ts (2), src/balance/bot.ts (1), src/balance/planned/plannedLevels.ts (3), src/balance/sizeCheck.ts (2), src/balance/testPlans.ts (1). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other file. Words, runes, speech checking, voice fits, Spanish help, audio, save data, the teacher lock, the kill gauge, maps (S-143's map fields stay as they are), waves and balance numbers.

1. Claude wrote and tested the code. It is in studio-code/S-144/ in jimmaoscott-lang/rift-runners (main branch). For each file above, apply studio-code/S-144/<file name>.edits.txt to that file, edits in order. Copy exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one.
2. Your part (optional look only): the Flak shell, its burst ring and the tower's place in the bar are placeholders marked "S-144 look: AI Studio may restyle". You may restyle them (keep them small and readable on a Chromebook). Do not change any number, the air-only rule or the "Opens in World 4" lock. The sprites use the banked images sprite_flak_cannon_1796658262190.jpg, sprite_storm_hawk_1796658353099.jpg and sprite_ice_gargoyle_1796658468606.jpg; if one shows a box or a white background on the field, fix the cutout the same way as the Sentinel Lens and Mist Stalker sprites.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-144: Flak Cannon (air only, its burst hurts fliers only; Storm Flak shows 'Opens in World 4' and cannot be bought in World 3), Storm Hawk and Ice Gargoyle, in W3-L5 and W3-L6. Lab: locked specialties honored on real levels, Seeker Flak hits one target, robot reads a built tower's behavior, Power Plan keeps its locked tower order. Code from studio-code/S-144." Add to Mr. Scott's decisions in BUILD.md:
   - "Flak Cannon (Claude, Dec 10, S-144): numbers from the Lab's planned data. Air only: it aims at fliers and its splash hurts fliers only. Seeker Flak hits one flier. Do not change without Claude."
   - "Reward lock (Mr. Scott, Dec 9; built in S-144): a level's lockedSpecs shows a specialty with 'Opens in World N' and it cannot be bought. Storm Flak opens at W4-L1."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In The Silver Crown the tower bar shows "Flak Cannon 120". Place one: it shoots flying creatures and ignores ground ones.
3. Upgrade a Flak to level 3: Storm Flak says "Opens in World 4" and cannot be picked; Seeker Flak (180) can.
4. Mistveil Gorge has no Flak. Level 1 plays as usual.

CLAUDE TESTS AFTER:
- Every file equals e7e0fa2 (plus S-143 if synced) plus the S-144 edits; `flak-engine.test.ts` 13 of 13; `s144_flak.py` 9 of 9 at both sizes.
- Lab: lab_cells on W3-L4, W2-L3, W1-L4 Hard and Expert identical to e7e0fa2; Power Plan W6-L1 Hard control 0.287 gives fe76028788ade972 and W5-L2 Hard control 0.378 gives a560360abb1fd223.

---

## S-143: The Silver Crown gets its own map (summit fortress, three-terrace switchback); Stormspire Keep's picture matches its road

Status: tested (Studio 5f7a76a, Test 75: passed; traced road scores 0.99)
Prewritten code: no (art and map tracing are AI Studio's)
Goes with: Power Plan step 6, docs/BRIEF-W3-L5.md section 1; Test 73 problem 1

Why: The Silver Crown (W3-L5) borrows a map, and since S-135 the borrowed picture is wrong: W3-L5 and W3-L6 paint Skyreach Bridge while their creatures walk Mistveil Gorge's road (they copy W3-L4's road, but sprites.ts still points them at the Skyreach picture). This gives The Silver Crown its own map, with a road Claude sketched and scored on the robot (coverage 0.95, target 0.9 to 1.1), and points Stormspire Keep at the Mistveil picture so its picture and road match until its own map. The Flak Cannon, Storm Hawk and Ice Gargoyle come next (S-144, prewritten), then waves (S-145).

PASTE INTO AI STUDIO:

```
Task S-143: give World 3 Level 5 (The Silver Crown) its own battlefield map, and make Stormspire Keep's picture match its road. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL5 map fields and W3_LEVEL6 map fields only), src/game/sprites.ts (the 'w3-l5' and 'w3-l6' map entries only), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and map, the words, runes, waves, balance and defender lists of W3_LEVEL5 and W3_LEVEL6, every creature and defender, speech, audio, the tutorial, save data and the Balance Lab code.

1. Make a new battlefield image: src/assets/images/map_w3_l5_silver_crown_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Look: use src/assets/images/plate_w3_l5_silver_crown_1796658719740.jpg as the style reference. Same 2.5D top-down hand-inked World 3 style as Mistveil Gorge and Stonewatch Pass: a mountain summit fortress in high clear light, cool green and gray-green grass, gray stone, slender silver-gray towers with deep blue banners, white clouds below and past the edges. The pale cobblestone road is the same width as on Stonewatch Pass. Open buildable grass, no painted tower pads. Frost only on wall tops and cliff edges. Any snow or frost on open grass must be warm cream or gray, never bluish white (World 3 reads bluish-white ground as a cliff drop where towers cannot go).
   Layout (positions are fractions of width and height, from the top left):
   - Battlements and a ruined stone wall run along the top edge. A steep cliff runs down the right edge.
   - The purple rift swirls inside a broken stone outer gate on the left edge, at about (0.04, 0.24).
   - The road climbs three terraces in a switchback, through these points in order: (0.04, 0.24), (0.20, 0.18), (0.38, 0.24), (0.60, 0.20), then turns at (0.67, 0.31), back along (0.60, 0.41), (0.46, 0.37), (0.32, 0.42), turns at (0.26, 0.50), then (0.33, 0.59), (0.48, 0.55), (0.62, 0.60), (0.72, 0.71), and ends at the Rift Anchor at about (0.84, 0.76).
   - Each terrace has a gentle bend in the middle as listed. Do not straighten the road.
   - Between the terraces there is open grass (no walls, no towers), so a defender there can reach the road above and below it.
   - Three slender silver towers (scenery, part of the crown) stand at about (0.80, 0.24), (0.12, 0.48) and (0.52, 0.80). Each is a small round footprint, about 0.08 of the width across.
   - The Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) sits at the road's end, about (0.84, 0.76).
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) plain grass or cliff with nothing the student needs, so the Rift Locks bar stays clear.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l5' at the new image, and point 'w3-l6' at the Mistveil Gorge image (/src/assets/images/map_w3_l4_mistveil_gorge_1796678816761.jpg). 'w3-l3' and 'w3-l4' stay as they are.
3. In W3_LEVEL5 (src/data/level1.ts) add its own map fields on new lines right after the line  ...W3_LEVEL4,  (it copies them from W3_LEVEL4 now):
   - pathUv: trace the center line of the painted road from the rift to the Anchor platform, 24 to 32 points, so creatures walk on the road.
   - riftUv in the gate, campUv on the Anchor platform, wardenUv on open grass just left of the Anchor.
   - riverUv: [].
   - noBuildPolys: the battlements and wall along the top, the outer gate, the right cliff, each silver tower, the Anchor platform, and any cliff edge or cloud. Label each one. Towers may go on all open grass, including between the terraces.
   - backdropImage: the new image.
4. W3_LEVEL6 copies W3_LEVEL5, so without this step it would take the new map too. In W3_LEVEL6 add these lines right after the line  ...W3_LEVEL5,  so Stormspire Keep keeps the road it has now:
   pathUv: W3_LEVEL4.pathUv,
   riftUv: W3_LEVEL4.riftUv,
   campUv: W3_LEVEL4.campUv,
   wardenUv: W3_LEVEL4.wardenUv,
   riverUv: W3_LEVEL4.riverUv,
   noBuildPolys: W3_LEVEL4.noBuildPolys,
   backdropImage: W3_LEVEL4.backdropImage,
5. Trail defenders (Spike Pit, Golem, Gravity Snare) must snap to the road. The existing rule stays: no trail defenders in the first quarter of the trail.
6. In BUILD.md, Mr. Scott's decisions, add: "The Silver Crown (W3-L5) map (Claude, Dec 9, S-143): a summit fortress; the road enters a broken gate on the left and climbs three terraces in a switchback to the Anchor at the bottom right, with open grass between the terraces. Coverage score target 0.9 to 1.1 (sketch scored 0.95). Stormspire Keep keeps Mistveil Gorge's road and now shows Mistveil's picture until its own map." Also add: "Power Plan step 5 health stays (Mr. Scott, Dec 9 Expert play after S-142): W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-143: The Silver Crown has its own summit map; Stormspire Keep shows the Mistveil picture that matches its road. Words, waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The Silver Crown shows the new fortress map. Creatures walk on the painted road the whole way, from the gate to the Anchor.
3. Towers cannot go on the walls, the silver towers or the cliffs; they can go on the grass between the terraces.
4. A Spike Pit snaps onto the road.
5. Stormspire Keep shows the Mistveil Gorge picture, and its creatures walk on that painted road.
6. Mistveil Gorge and Skyreach Bridge look and play as before.
7. Sync now.

CLAUDE TESTS AFTER:
- pathUv follows the painted road (overlay), trail about 2,050 to 2,300 px at 1400 wide, coverage score 0.9 to 1.1 with `tools/power-plan/step6/mapcand.ts` on the traced fields, longest straight run under 28%, no-build shapes cover walls, towers and cliffs, the Locks bar corner is clear, both screen sizes.
- W3-L6 pathUv equals W3-L4's and its picture is Mistveil's; only the listed fields, the two sprites.ts entries and the new image changed.
- Then: prewrite S-144 (Sonnet) and retune S-145 on the traced road.

---

## S-142: Power Plan step 5 (long-range damage fix and Piercing Rail hits 3 in the real game, World 1 to 3 health retuned once)

Status: tested (Studio e7e0fa2, Test 72: passed)
Prewritten code: yes (tested on Studio b21e770; folder studio-code/S-142/)
Goes with: CHECKLIST Power Plan step 5; docs/balance-sweeps/2026-12-09-step5-retune.md

Why: the Balance Lab's Worlds 4 to 8 numbers assume long-range towers hit a little softer (fix D, Dec 5) and Piercing Rail hits 3 creatures in a line. The real game still has the old numbers, so towers would change strength between World 3 and World 4. This puts both into the game and lowers World 1 to 3 creature health once so each level plays about as hard as now. Words, reading and screens do not change.

PASTE INTO AI STUDIO:

```
Task S-142: Power Plan step 5. Do only this task. S-139, S-140 and S-141 must already be in the code.

Files to change: src/data/level1.ts (19 edits) and src/balance/planned/plannedLevels.ts (1 edit). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other file. Words, runes, speech checking, voice fits, Spanish help, audio, save data, the teacher lock, the kill gauge, every screen and drawing, tower prices and ranges, and every number not in the edits.

Claude wrote and tested the code. It is in studio-code/S-142/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly. Apply each file's edits in order. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply studio-code/S-142/level1.ts.edits.txt to src/data/level1.ts.
2. Apply studio-code/S-142/plannedLevels.ts.edits.txt to src/balance/planned/plannedLevels.ts.
3. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-142: Power Plan step 5. Long-range towers carry fix D in DEFENDERS (Archer level 3 14.5, Sharpshooter 20.8, Volley 10, Inferno Mortar 36.5, Storm Conduit 30, Overcharge Beam 22.7, Rail levels 2 and 3 24.7 and 29.9, Piercing Rail 34.3 with pierce 3, Shatter Coil 49.7); the Power Plan no longer cuts built towers; Worlds 1 to 3 health retuned once. Code from studio-code/S-142." Add these to Mr. Scott's decisions in BUILD.md:
   - "Long-range damage (fix D; Mr. Scott Dec 5, in the game Dec 9, S-142): a tower that reaches farther than 8.6 hits softer to match its extra time in reach. The numbers live in DEFENDERS; the Power Plan uses them as they are. Piercing Rail hits up to 3 creatures in a line. Do not change them without Claude."
   - "Power Plan locked (Dec 9). Mr. Scott: Piercing Rail stays open from W2-L2; each new tower's first upgrade path (specialty A) opens at Level 1 of the next world and shows 'Opens in World N' until then (Storm Flak and Firestorm open at W4-L1); no breather waves. Claude: W4-L1's first two waves use one rift opening each, then both. Numbers for every new level come from the Balance Lab's planned data, copied by Claude's prompt for that level. Nothing here is built until a prompt names it."
   - "One retune (Claude, Dec 9, S-142): World 1 to 3 health set once after fix D so each level plays about as hard as before. Do not change level balance numbers without Claude."

Done when:
- Lint and build pass.
- Level 1 plays as usual: Forge, defenders, waves, win.
- In a World 2 or 3 level, the Piercing Rail upgrade card says "up to 3 enemies in a line".
- The Balance Lab opens; the Power Plan tab runs one level (for example W4-L5 Hard, Tune) to the end.
```

CLAUDE TESTS AFTER:
- level1.ts and plannedLevels.ts equal b21e770 plus the S-142 edits byte for byte (apply_edits.py, then cmp).
- `tools/power-plan/step5/diffD.mts` on the synced build prints nothing.
- Power Plan hashes: W6-L1 Hard control at 0.287 gives b9fed53516430346; W5-L2 Hard control at 0.378 gives 302d3df5a4630a0c.
- Level 1 play-through (`s90_92_report.py`) at both sizes; console clean.
- Ask Mr. Scott to play one Expert level per world (W1-L5, W2-L4, W3-L4) and say if any feels easier or harder than before.

---

## S-141: Power Plan after fix round 4 (Lab only: Worlds 4 to 8 health at the Rail cut, Lens in World 4, three wave fixes)

Status: tested (Studio b21e770, Test 71: passed)
Prewritten code: yes (tested on Studio 897dc1a plus S-139; folder studio-code/S-141/)
Goes with: CHECKLIST Power Plan step 2 (fix round 4 leftovers); docs/balance-sweeps/2026-12-09-power-plan-after-round4.md

Why: S-139 makes the Rail hit 15% less hard, so the Balance Lab's planned Worlds 4 to 8 need new starting health. This also closes the last rule 3 problems (levels where one tower was a must-have) and fixes a Lab mistake: World 4's planned levels had no Sentinel Lens. Nothing a student sees changes.

PASTE INTO AI STUDIO:

```
Task S-141: Power Plan numbers after fix round 4. Lab only. Do only this task. S-139 must already be in the code.

Files to change: src/balance/planned/plannedLevels.ts (3 edits) and src/components/PowerPlanPanel.tsx (1 edit). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other file. The live game, words, runes, speech checking, voice fits, Spanish help, audio, save data, the teacher lock, every screen, and the real levels' numbers do not change.

Claude wrote and tested the code. It is in studio-code/S-141/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly. Apply each file's edits in order. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply studio-code/S-141/plannedLevels.ts.edits.txt to src/balance/planned/plannedLevels.ts.
2. Apply studio-code/S-141/PowerPlanPanel.tsx.edits.txt to src/components/PowerPlanPanel.tsx.
3. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-141: Power Plan after fix round 4 (Lab only). Worlds 4 to 8 Hard and Expert starting health at Rail x0.85; Sentinel Lens added to World 4's planned tower list; wave fixes W5-L2 Lava Drake x0.6, W7-L1 Gunship x0.5, W8-L4 Prism Drake x0.35; Power Plan saved-result keys end in _fr4. Code from studio-code/S-141." Add to Mr. Scott's decisions in BUILD.md: "Power Plan stand-in levels (Claude, Dec 9, S-141): every planned level offers every tower unlocked before it, including the Sentinel Lens from World 4 on. Starting health and wave fixes come from Claude's Lab runs; do not change them without Claude."

Done when:
- Lint and build pass.
- The game plays as before (Level 1: Forge, defenders, waves, win).
- The Balance Lab opens; the Power Plan tab lists the Worlds 4 to 8 levels and one run finishes (for example W4-L5 Hard, Tune).
```

CLAUDE TESTS AFTER:
- plannedLevels.ts and PowerPlanPanel.tsx equal the tested files (897dc1a plus S-139 plus these edits; byte compare with apply_edits.py).
- W6-L1 Hard control at default health gives hash acf3f752b90f23be (same as before); W5-L2 Hard control at default gives 4da88b7a6100f9c0.
- The Lab screen: Power Plan tab opens, one run finishes, no console errors.

---

## S-139: Fix round 4 numbers (Rail hits less hard, kill crystal cap, Worlds 1 to 3 health retuned once)

Status: tested (Studio b21e770, Test 71: passed)
Prewritten code: yes (tested on Studio 897dc1a; folder studio-code/S-139/)
Goes with: Test 70 problem 1 (reading skipped, kills paid for everything); fix round 4; docs/balance-sweeps/2026-12-08-fix-round-4.md

Why: a student stopped reading after two upgrades and coasted to Wave 13 on kill crystals from three Rails. This makes the Rail hit 15% less hard, caps kill crystals at 40 a wave, and lowers creature health in Worlds 1 to 3 once so each level plays about as hard as before. Reading becomes most of the income again (about 70% on Normal).

PASTE INTO AI STUDIO:

```
Task S-139: fix round 4 numbers. Do only this task.

Files to change: src/data/level1.ts (18 edits), src/balance/sim.ts (3 edits), src/game/CanvasBattleEngine.ts (7 edits), src/App.tsx (1 edit). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: words, runes, speech checking, voice fits, Spanish help, audio, save data, the teacher lock, every screen and drawing, and every other number. Do not add a kill gauge yet; that is S-140.

Claude wrote and tested the code. It is in studio-code/S-139/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly. Apply each file's edits in order. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply studio-code/S-139/level1.ts.edits.txt to src/data/level1.ts.
2. Apply studio-code/S-139/sim.ts.edits.txt to src/balance/sim.ts.
3. Apply studio-code/S-139/CanvasBattleEngine.ts.edits.txt to src/game/CanvasBattleEngine.ts.
4. Apply studio-code/S-139/App.tsx.edits.txt to src/App.tsx.
5. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-139: fix round 4. Rail damage x0.85; kill crystals capped per wave (40 in Worlds 1 to 3, 15% more each world after); battle snapshot carries waveKillCrystals and waveKillCap; Worlds 1 to 3 health retuned once; W3-L5 and W3-L6 have their own balance. Code from studio-code/S-139." Add to Mr. Scott's decisions in BUILD.md:
   - "Kill crystal cap (Mr. Scott, Dec 8): kills pay at most 40 crystals a wave in Worlds 1 to 3, then 46, 53, 61, 70 and 80 in Worlds 4 to 8 (waveKillCapForWorld in sim.ts). When the cap is reached, kills pay nothing more until the next wave. Reading has no cap."
   - "Rail damage (Mr. Scott, Dec 8): Rail hits 15% less hard (x0.85 on every damage number). Range and speed unchanged."
   - "One retune (Mr. Scott, Dec 8): the Rail cut and the kill cap shipped together with a single health retune of Worlds 1 to 3. Do not change level balance numbers without Claude."

Done when:
- Lint and build pass.
- Level 1 plays as usual: Forge, defenders, waves, win.
- In a World 2 or 3 level, kill many creatures early in one wave: after about 40 crystals from kills, kills stop showing "+" numbers until the next wave starts. Reading still pays every time.
- The Balance Lab still opens and runs.
```

CLAUDE TESTS AFTER:
- The four files equal 897dc1a plus the S-139 edits (or the edits applied cleanly on top of anything newer).
- In-browser: kill pay stops at 40 within a wave and restarts next wave; snapshot fields present; no console errors at 1366 x 768 and 1093 x 614.
- Re-run `tools/power-plan/round4/income_check.mts` on two levels against the synced build.

---

## S-140: Kill crystal gauge (speedometer on the left) and its one-time tip

Status: tested (Studio b21e770, Test 71: passed; three small notes)
Prewritten code: no (AI Studio designs the gauge and the tip; numbers come from S-139)
Goes with: Mr. Scott's Dec 8 decision (gauge option 1, speedometer on the left, tutorial tip)

Why: once kills stop paying, students need to see why and what to do. A gauge shows the wave's kill crystals filling up, and a tip the first time it fills points them back to the Forge.

PASTE INTO AI STUDIO:

```
Task S-140: show the kill crystal cap to the player. Do only this task. S-139 must already be in the code.

The battle snapshot already has two numbers: waveKillCrystals (kill crystals paid so far this wave) and waveKillCap (the most kills can pay this wave). Use them. Do not change how crystals are earned or any balance number.

1. The gauge. Add a small speedometer-style gauge on the left side of the battle screen.
   - A half-circle dial with a needle (or a filling arc) that goes from 0 to waveKillCap. It resets to 0 when a new wave starts.
   - Label under it in Lexend, large and high contrast: "Kill crystals 32/40" (the real numbers).
   - When waveKillCrystals reaches waveKillCap, the dial shows full in a warm color and the label changes to "Read to earn more!".
   - Tapping the gauge reads its label aloud with the same voice the game already uses for spoken help (it is readable text, so it must be hearable).
   - Sci-fi look that fits the rest of the HUD. Teen-appropriate; nothing babyish.
   - It must not cover the map path, the Rune Forge, the defender bar, the wave counter, the speed buttons or Settings at 1366 x 768 or at 1093 x 614. Keep it small (about 110 px wide at 1366 x 768).
2. The one-time tip. The first time a student's gauge fills, pause the battle and show a tip card, built the same way as the existing half speed tip (seenHalfSpeedTip in the saved progress). Save a new flag, seenKillCapTip, so it shows once per device.
   - Text: "Kills pay up to 40 crystals each wave. Read words in the Forge to earn the rest."
     Use the real cap number from waveKillCap in place of 40.
   - A speaker button reads the tip aloud. An "OK" button closes it and the battle continues.
   - If Spanish help is on, show this line under it in the same style as other Spanish help lines: "Las bajas dan hasta 40 cristales por oleada. Lee palabras en la Forja para ganar el resto."
   - It must not show during the Level 1 spotlight tutorial. If the gauge fills during that tutorial, show the tip at the start of the next wave instead.
3. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry for S-140. Add to Mr. Scott's decisions in BUILD.md: "Kill gauge (Mr. Scott, Dec 8): a speedometer gauge on the left of the battle screen shows kill crystals this wave against the cap; full shows 'Read to earn more!'. A one-time tip (seenKillCapTip) explains it the first time it fills."

Protect: speech checking, voice fits, Spanish help, the Forge, the Level Report, the half speed tip, save data (old saves must still load; a missing seenKillCapTip means false), and the teacher lock.

Done when:
- Lint and build pass.
- The gauge shows on the left in every level, starts at "Kill crystals 0/40" and counts up with kills.
- It fills and shows "Read to earn more!" when kill pay stops, and drops back to 0 when the next wave starts.
- The tip shows the first time the gauge fills, with sound, and never again after OK (also after reloading the page).
- Nothing on the battle screen is covered at 1366 x 768 or at 1093 x 614 (check with the browser zoom at 125%).
- Sync now.
```

CLAUDE TESTS AFTER:
- Screenshots at both sizes: gauge placement and overlap with HUD, path and Forge.
- Gauge numbers match the snapshot through a wave; reset at wave start; full state text.
- Tip: once per device (saved flag), not during the spotlight tutorial, speaker button present, Spanish line with Spanish help on; old save without the flag loads.

---

## S-138: Stop the bonus-wave stutter (tint each creature picture once)

Status: tested (Studio 897dc1a; speed test on b21e770, Test 71: passed)
Prewritten code: yes (tested on Studio eee5484; folder studio-code/S-138/)
Goes with: Test 69 problem 2; docs/perf/2026-12-07-bonus-wave-stutter.md

Why: bonus waves stutter on a desktop and will be worse on Chromebooks. The cause is the color tint on frozen or just-hit creatures: the game recolors each picture on every frame. This recolors each picture once and reuses it. Students see the same colors.

PASTE INTO AI STUDIO:

```
Task S-138: make frozen and hit creatures cheaper to draw. Do only this task.

File to change: src/game/CanvasBattleEngine.ts (2 edits only). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every number, every rule, every other drawing, speech, words, audio, save data and the Balance Lab.

Claude wrote and tested the code. It is in studio-code/S-138/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply the 2 edits in studio-code/S-138/CanvasBattleEngine.ts.edits.txt to src/game/CanvasBattleEngine.ts.
2. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-138: creature tints (frozen, hit, corroded, slowed) are drawn from a cached copy, not ctx.filter every frame; fixes the bonus-wave stutter. Code from studio-code/S-138." Add to Mr. Scott's decisions in BUILD.md: "Drawing speed (Claude, Dec 7, S-138): never set ctx.filter on a per-creature or per-frame draw; tint a sprite once and cache it."

Done when:
- Lint and build pass.
- Frozen creatures still turn icy blue, hit creatures still flash bright, corroded ones still look green, slowed ones still look tinted.
- Mistveil Gorge Expert at 2x speed with Frost Totems and Rails: the bonus waves play smoothly on this computer.
- Sync now.
```

CLAUDE TESTS AFTER:
- CanvasBattleEngine.ts equals eee5484 plus the 2 edits; rerun `tools/studio-tests/perf/` measure scripts on the synced build (bonus 3 p95 near 17 ms unthrottled).

---

## S-137: Mistveil Gorge waves and balance (Mist Stalkers and Avalanche Rams join the fight)

Status: built and synced (Studio eee5484, Dec 7); files equal studio-code exactly; Mr. Scott played it
Prewritten code: yes (tested on Studio ff62a62 with S-134 and S-136 applied; folder studio-code/S-137/)
Goes with: Mistveil Gorge playtest (Option A, Dec 7)

Why: Mistveil Gorge still uses Skyreach Bridge's waves, so the new creatures never appear. This gives it its own waves, designed on the robot with the camo rule, and health numbers near the Power Plan ramp.

PASTE INTO AI STUDIO:

```
Task S-137: give Mistveil Gorge (World 3 Level 4) its own waves and balance. Do only this task. Run S-134 and S-136 first.

Files to change: src/data/level1.ts (2 edits only). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other level's waves and balance, every creature and tower, the map, words, speech, audio, save data and the Balance Lab code.

Claude wrote and tested the data. It is in studio-code/S-137/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply the 2 edits in studio-code/S-137/level1.ts.edits.txt to src/data/level1.ts.
   What they do: Mistveil Gorge gets seven waves. One Mist Stalker scouts alone at the end of Wave 2; Stalkers and Avalanche Rams grow from Wave 3; Wave 7 ends with a rush of six Stalkers. Health scale: Easy 0.32, Normal 0.44, Hard 0.33, Expert 0.355. The Silver Crown and Stormspire Keep keep the waves and balance they have now.
2. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-137: Mistveil Gorge waves (Mist Stalker scout in Wave 2, Stalker rush in Wave 7, Avalanche Rams from Wave 3) and balance. Code from studio-code/S-137." Add to Mr. Scott's decisions in BUILD.md: "Mistveil Gorge waves (Claude, Dec 7, S-137): its own seven waves; balance Easy 0.32, Normal 0.44, Hard 0.33, Expert 0.355. W3-L5 and W3-L6 keep W3-L3's waves and balance until they get their own."

Done when:
- Lint and build pass.
- Mistveil Gorge, Normal: one Mist Stalker shows up alone near the end of Wave 2. With no Sentinel Lens, towers do not shoot it (it looks faded). Place a Lens near the road: once the Stalker is inside the ring, it looks solid and towers shoot it.
- Avalanche Rams show up from Wave 3 and are not slowed much by Frost.
- Balance Lab, Mistveil Gorge, seed 101: Easy about 100% wins / 100% Anchor, Normal 100 / 98, Hard 100 / 94, Expert 100 / 90 (a few points either way is fine).
- The Silver Crown and Stormspire Keep play as before.
- Sync now.
```

CLAUDE TESTS AFTER:
- level1.ts equals ff62a62 plus S-134 and S-137 edits; Lab seed 101 W3-L4 numbers as above; W3-L5 and W3-L6 waves equal W3-L3's; headless play of W3-L4 Wave 2 at both sizes (Stalker scout hidden without a Lens, targetable inside a ring).

---

## S-136: The Balance Lab learns the camo rule (Lab only)

Status: built and synced (Studio eee5484, Dec 7); files equal studio-code exactly; Mr. Scott played it
Prewritten code: yes (tested on Studio 08c2f1a; applies cleanly on ff62a62 with S-134; folder studio-code/S-136/)
Goes with: Mistveil Gorge playtest (Option A, Dec 7)

Why: the Lab robot never modeled camo, so it could not test Mistveil Gorge's waves. This adds the same rule the game uses (S-134) to the Lab's battle sim, and teaches the robot to buy a Sentinel Lens when a level has camo creatures. Every built level gives the same Lab results as before (checked: 64 of 64 cells on two seeds, golden plans 0 of 120 moved).

PASTE INTO AI STUDIO:

```
Task S-136: add the camo rule to the Balance Lab. Do only this task. Run S-134 first.

Files to change: src/balance/sim.ts (12 edits) and src/balance/bot.ts (3 edits). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: the game itself (everything outside src/balance), every level's data, every other Lab file and every Lab number.

Claude wrote and tested the code. It is in studio-code/S-136/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply studio-code/S-136/sim.ts.edits.txt to src/balance/sim.ts.
2. Apply studio-code/S-136/bot.ts.edits.txt to src/balance/bot.ts.
3. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-136: Balance Lab models camo (Sentinel Lens rings) and the robot buys a Lens when a level has camo. Code from studio-code/S-136." Add to Mr. Scott's decisions in BUILD.md: "Lab camo (Claude, Dec 7, S-136): the Lab uses the same camo rule as the game. Levels with no camo creatures give the same results as before."

Done when:
- Lint and build pass.
- Balance Lab, any built level from World 1 to World 3 Level 3: results look the same as before.
- No sync yet: run S-137 next.
```

CLAUDE TESTS AFTER:
- sim.ts and bot.ts equal ff62a62 plus the edits; golden plans 0 of 120 moved for levels without camo; Lab hashes for w1-l1 to w3-l3 unchanged.

---

## S-134: Sentinel Lens, the camo rule, Mist Stalker and Avalanche Ram (game code)

Status: built and synced (Studio eee5484, Dec 7); files equal studio-code exactly; Mr. Scott played it
Prewritten code: yes (tested on Studio 08c2f1a; applies cleanly on ff62a62; folder studio-code/S-134/)
Goes with: Mistveil Gorge playtest (Option A, Dec 7); DESIGN of the camo rule in S-135

Why: Mistveil Gorge's new tower and creatures. The Mist Stalker is camouflaged: towers cannot aim at it unless it is inside a Sentinel Lens ring. Splash, Spike Pits, Golems, Frost and hero powers still reach it; Tesla chains do not jump to it. The Avalanche Ram is fast and armored and shrugs off most slows and pulls. Numbers come from the Power Plan.

PASTE INTO AI STUDIO:

```
Task S-134: add the Sentinel Lens tower, the camo rule, the Mist Stalker and the Avalanche Ram. Do only this task.

Files to change: add src/game/camo.ts (new); change src/game/CanvasBattleEngine.ts (17 edits), src/data/level1.ts (8 edits), src/game/sprites.ts (4 edits), src/data/intel.ts (1 edit), src/data/ellSpanish.ts (1 edit), src/components/BattleHUD.tsx (1 edit), src/balance/testPlans.ts (1 edit). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every other level's data, every existing tower's and creature's numbers, Mistveil Gorge's waves and balance (S-137 sets them), the map (S-135), speech, words, audio and save data.

Claude wrote and tested the code. It is in studio-code/S-134/ in jimmaoscott-lang/rift-runners (main branch); README.md there explains it in plain words. Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Copy studio-code/S-134/camo.ts to src/game/camo.ts, whole and unchanged.
2. Apply the edits files in studio-code/S-134/ to their files, in this order: level1.ts, CanvasBattleEngine.ts, sprites.ts, intel.ts, ellSpanish.ts, BattleHUD.tsx, testPlans.ts. The sprites already in the repo are used: sprite_sentinel_lens_1796656766483.jpg, sprite_mist_stalker_1796657011789.jpg, sprite_avalanche_ram_1796657260204.jpg.
3. The look (yours, small): lines marked "// S-134 look: AI Studio may restyle" draw a hidden Mist Stalker at 35% opacity and a faint dashed ring around each placed Lens. You may restyle those two looks so they fit the game (a misty shimmer is fine), but a hidden Stalker must still be visible enough to see where it is, and a revealed one must look fully solid. Do not change any rule or number.
4. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-134: Sentinel Lens, camo rule (src/game/camo.ts), Mist Stalker, Avalanche Ram. Code from studio-code/S-134." Add to Mr. Scott's decisions in BUILD.md: "Camo (Claude, Dec 7, S-134): a camo creature can be targeted only inside a Sentinel Lens ring (the Lens's current range). Splash, trail defenders, Frost, acid, foam and hero powers still reach it; Tesla chains do not jump to it; a Rail must aim at a visible creature but its beam still hurts hidden ones it passes."

Done when:
- Lint and build pass.
- Mistveil Gorge's tower bar shows the Sentinel Lens (90 crystals). Skyreach Bridge's does not.
- A placed Lens shows its ring; it can be upgraded and given Beacon Lens or Hunter Lens.
- Every other level plays as before.
- No sync yet: run S-136 next.
```

CLAUDE TESTS AFTER:
- Files equal ff62a62 plus studio-code/S-134 (looks may differ only on the marked lines); `camo-engine.test.ts` 21 of 21.

---

## S-135: Mistveil Gorge gets its own map (deep gorge, waterfall, winding road)

Status: built and synced (Studio ff62a62, Dec 7); Claude checked the traced road and no-build zones: passed
Prewritten code: no (art and map tracing are AI Studio's)
Goes with: Option A playtest (Mr. Scott, Dec 7): build Mistveil Gorge with Power Plan numbers; docs/ART-LIST-W3.md W3-L4-E

Why: Mistveil Gorge (W3-L4) borrows the Skyreach Bridge map. It is the first level built from the Power Plan. This prompt gives it its own map only. The Sentinel Lens, the camo rule, the Mist Stalker and the Avalanche Ram come next (S-134, prewritten), then waves.

Camo decision (Claude, Dec 7): a Mist Stalker is hidden everywhere unless a Sentinel Lens ring covers it. The map needs no special mist patches; mist is decoration at the cliff edges only.

PASTE INTO AI STUDIO:

```
Task S-135: give World 3 Level 4 (Mistveil Gorge) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL4 map fields only), src/game/sprites.ts (the 'w3-l4' map entry only), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and map, W3_LEVEL4 words, runes, waves, balance and defender list, every creature and defender, speech, audio, the tutorial, save data and the Balance Lab code.

1. Make a new battlefield image: src/assets/images/map_w3_l4_mistveil_gorge_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Look: use src/assets/images/plate_w3_l4_mistveil_gorge_1796657552510.jpg as the style reference. Same 2.5D top-down hand-inked World 3 style as Stonewatch Pass, cooler: deep teal-green grass, mossy gray-blue cliffs, cool morning light. The pale cobblestone road is the same width as on Stonewatch Pass. Open buildable grass, no painted tower pads. Thin mist only along the cliff edges, never over the road or the open grass.
   Layout (positions are fractions of width and height, from the top left):
   - A deep gorge. Tall cliff walls run along the top edge and down the right side.
   - The purple rift swirls inside a dark cave mouth in the right cliff, near the top right, at about (0.84, 0.12).
   - A waterfall pours from the top-left rim into a round pool at about (0.20, 0.24). The pool is water, not grass.
   - The road leaves the cave and winds along the gorge floor through these points, in order: (0.84, 0.12), (0.78, 0.30), (0.55, 0.36), (0.34, 0.34), (0.22, 0.40) just below the pool, (0.16, 0.52), (0.30, 0.64), (0.50, 0.60), (0.64, 0.70), and ends at the Rift Anchor at about (0.74, 0.84). The two big bends make an S shape with open grass inside each bend.
   - The Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) sits at the road's end, about (0.74, 0.84).
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) plain grass or cliff with nothing the student needs, so the Rift Locks bar stays clear.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l4' at the new image. 'w3-l3' stays on the Skyreach Bridge image.
3. In W3_LEVEL4 (src/data/level1.ts) add its own map fields on new lines right after the line nextLevelId: 'w3-l5', (it currently copies them from W3_LEVEL3):
   - pathUv: trace the center line of the painted road from the cave mouth to the Anchor platform, 22 to 30 points, so creatures walk on the road.
   - riftUv at the cave mouth, campUv on the Anchor platform, wardenUv on open ground just left of the Anchor.
   - riverUv: [].
   - noBuildPolys: the cliffs along the top and right, the cave mouth, the waterfall and the pool, and any cliff edge. Label each one. Towers may go on all open grass on the gorge floor, including inside both bends.
   - backdropImage: the new image.
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must snap to the road. The existing rule stays: no trail defenders in the first quarter of the trail.
5. If src/balance/bot.ts has map-specific tower spots for 'w3-l4', remove only those. Change nothing else in the Balance Lab.
6. In BUILD.md, Mr. Scott's decisions, add: "Mistveil Gorge (W3-L4) map: a deep gorge with a waterfall pool at the top left; the road leaves a cave in the right cliff and winds in an S along the gorge floor to the Anchor at the bottom right. Mist only at the cliff edges; Mist Stalkers are hidden everywhere unless a Sentinel Lens ring covers them (S-135)."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-135: Mistveil Gorge has its own gorge map; words, waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Mistveil Gorge shows the new gorge map; Skyreach Bridge still shows its spires.
3. Creatures walk on the painted road the whole way, from the cave to the Anchor.
4. Towers cannot go on the cliffs, the pool or the waterfall; they can go on the grass inside both bends.
5. A Spike Pit snaps onto the road.
6. Sync now.

CLAUDE TESTS AFTER:
- pathUv follows the painted road (overlay.py), road length about 1,900 to 2,100 pixels at 1400 x 782, no-build shapes cover cliffs and water, the Locks bar corner is clear, both screen sizes.
- Only W3_LEVEL4 map fields, sprites.ts 'w3-l4' and the new image changed.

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

## S-131: Forge score readout in Teacher Mode only; the Forge button shows +18 during a sound check

Status: tested (Studio 08c2f1a, Test 68: passed)
Prewritten code: yes (tested on Studio c679c9e with S-130 applied; folder studio-code/S-131/)
Goes with: CHECKLIST teacher note item; Test 65 problem 2, Test 66 problems 3 and 4

Why: students see Azure's score numbers under the Forge feedback, including a "[Spanish L1 fit]" label. That is a developer readout on a student screen. And during a sound check the Forge button says +12 when a right tap pays 18, so the student is told the wrong amount.

PASTE INTO AI STUDIO:

```
Task S-131: Show the Forge score readout only in Teacher Mode, and show +18 on the Forge button during a first-try sound check. Do only this task. Run S-130 first.

Files to change: src/components/RuneForgePanel.tsx (2 edits only). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: speech checking, the sound check logic, crystal amounts, every other part of the Forge, Teacher Mode tools, Tap only mode and save data.

Claude wrote and tested the code. It is in studio-code/S-131/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott.

1. Apply the 2 edits in studio-code/S-131/RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx.
   What they do: the small grey line under the Forge feedback (it starts "Heard" or "azure:") shows only when teacherMode is on. The amount on the Forge button reads +18 while a sound check is open on the first try (what a right tap pays).

2. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-131: Forge score readout shows only in Teacher Mode; Forge button shows +18 during a first-try sound check. Code from studio-code/S-131." Add to Mr. Scott's decisions in BUILD.md: "Forge score readout (Claude, Dec 7, S-131): the speech score line under the Forge feedback shows only in Teacher Mode. Students never see Azure numbers."

Done when:
- Lint and build pass.
- As a student (Teacher Mode off), say a word with SAY IT: the feedback line shows, and no grey "Heard ... azure ..." line shows under it.
- In Teacher Mode, the grey line shows as before.
- With the Spanish voice fit on, in World 2 Level 1, say "chip" for ship: while the two sound buttons show, the Forge button says +18. Tap the right sound and Forge: 18 crystals.
- Speak mode, tap mode, the sound check and Tap only mode work as before.
- Sync now (last prompt of the batch).
```

CLAUDE TESTS AFTER:
- RuneForgePanel.tsx matches S-130 plus studio-code/S-131 (2 edits).
- `tools/studio-tests/s131_forge_check.py` (16 checks at both sizes) and `s130_teacher_note.py` (30 checks) pass on the synced build.

---

## S-130: Teacher note behind the teacher lock, neutral support names, and sound check counts

Status: tested (Studio 08c2f1a, Test 68: passed)
Prewritten code: yes (tested on Studio c679c9e; folder studio-code/S-130/)
Goes with: CHECKLIST teacher note item; Test 65 problem 1, Test 66 problems 1 and 2; DESIGN.md section 8 (teacher note, Texas wording); review report items 11 and "Teacher note counts"

Why: the results screen shows "Accommodation Snapshot (Teacher / IEP Note)" and the list of a student's supports to the student, and Settings shows "Teacher Progress & Accommodation Snapshot" with "IEP/ELL" wording. A teen at a shared screen should not see labels that mark them as needing supports. The note itself still says "ELL" and old switch names, lumps two kinds of voice fit together, and does not count the new sound checks. Texas teacher-facing text says "emergent bilingual", and the counts are for LPAC and ARD records, so they need a caution that speech checking can mishear accents.

PASTE INTO AI STUDIO:

```
Task S-130: Put the teacher note behind Teacher Mode, use neutral support names, and add sound check counts to the note. Do only this task.

Files to change: src/lib/speech.ts, src/lib/metrics.ts, src/components/RuneForgePanel.tsx, src/App.tsx, src/components/ResultsScreen.tsx, src/components/SettingsModal.tsx. Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: how speech checking scores a word (scoreAzureWord and every number in it), the sound check logic (src/lib/tapCheck.ts), the Spanish help panel and question card, Voice Check, Tap only mode, the teacher code, word lists, levels, the Level Report and the Balance Lab.

Claude wrote and tested the code. It is in studio-code/S-130/ in jimmaoscott-lang/rift-runners (main branch); README.md there explains it in plain words. Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Apply the edits, in this order:
   a. studio-code/S-130/speech.ts.edits.txt to src/lib/speech.ts (4 edits).
   b. studio-code/S-130/metrics.ts.edits.txt to src/lib/metrics.ts (9 edits).
   c. studio-code/S-130/RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx (3 edits).
   d. studio-code/S-130/App.tsx.edits.txt to src/App.tsx (3 edits).
   e. studio-code/S-130/ResultsScreen.tsx.edits.txt to src/components/ResultsScreen.tsx (8 edits).
   f. studio-code/S-130/SettingsModal.tsx.edits.txt to src/components/SettingsModal.tsx (5 edits).
   What the code does:
   - The results screen support box shows only in Teacher Mode. Its title becomes "Support Snapshot (teacher note)". A student sees only a small "Teacher note" button with a lock icon; it opens Settings, where the teacher types the code. After closing Settings the box and Copy Teacher Note are there.
   - The Settings section "Teacher Progress & Accommodation Snapshot" shows only in Teacher Mode, renamed "Teacher Progress & Support Snapshot".
   - Support names become Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips and Spanish captions. "ELL" and "L1" leave every teacher note and both teacher views.
   - The note counts sound checks (asked and right) and splits voice fit words into "Spanish voice fit" and "personal voice fit". Every note says "Spanish help on (emergent bilingual supports)" and ends with "Caution: speech checking can mishear accents. Use these counts with other classroom evidence."

2. The look (yours, small): you may restyle the "Teacher note" button to match the results screen, and place it where it fits best near the bottom of the results card. Keep the text "Teacher note", the lock icon, at least 44 pixels tall, and the same onClick. Do not change any other text the code sets.

3. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-130: teacher note and progress snapshot behind Teacher Mode, neutral support names, sound check and Spanish voice fit counts, caution line. Code from studio-code/S-130." Add to Mr. Scott's decisions in BUILD.md: "Teacher note (Claude, Dec 7, S-130): the results support box and the Settings progress snapshot show only in Teacher Mode; students see only a Teacher note button that opens Settings. Teacher-facing support names: Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions, under 'Spanish help on (emergent bilingual supports)'. The note counts sound checks (asked, right), Spanish voice fit words (only when the fit changed a miss to a pass) and personal voice fit words, and ends with the caution line. Code from studio-code/S-130."

Done when:
- Lint and build pass.
- As a student (Teacher Mode off), win or lose a battle: the results screen has no support box, no Copy Teacher Note, and no "IEP", "ELL", "L1" or "Accommodation". It shows a small "Teacher note" button.
- Press Teacher note: Settings opens. With Teacher Mode off, Settings has no "Teacher Progress" section.
- Type the teacher code in Teacher Tools and close Settings: the results screen now shows "Support Snapshot (teacher note)" and Copy Teacher Note. The Teacher note button is gone.
- Copy Teacher Note and paste it somewhere: it has a line starting "Spanish help on (emergent bilingual supports):" and ends with the Caution line. No "ELL" or "L1".
- With the Spanish voice fit on, in World 2 Level 1, say "chip" for ship, tap the right sound and finish the battle: the box and the pasted note both say "Sound checks: 1 right of 1".
- In Teacher Mode, Settings shows "Teacher Progress & Support Snapshot" and "Spanish help on: N of 5". Copy Progress Note works.
- Speech checking, the sound check, the Spanish help question, Tap only mode and the teacher code work as before. Older saved progress loads.
- No sync yet: run S-131 next, then sync once.
```

CLAUDE TESTS AFTER:
- Files match studio-code/S-130 (32 edits; the Teacher note button may differ only in its look); `test_teacherNote.mts` passes on the synced build (18 checks).
- Speech unchanged: `mic_eval.mts` gives the same calls as c679c9e; `s128_tapcheck_replay.mts` still 16 of 517.
- `tools/studio-tests/s130_teacher_note.py` (30 checks at both sizes).

---

## S-129: First-launch "Spanish help" question, and the neutral name "Spanish help" on student screens

Status: built, synced and tested (Studio c679c9e, Dec 7). Test 66: passed
Prewritten code: yes, logic only (tested on Studio f9aa406 with S-128 applied; folder studio-code/S-129/)
Goes with: CHECKLIST "Spanish supports review": first-launch language question, neutral preset name, each switch separate; DESIGN.md section 8.1, Dec 7 decisions

Why: every Spanish switch starts off and the game never asks about language, so a Spanish-speaking student gets nothing unless someone finds the Español button. Mr. Scott decided the student controls the supports. Claude's call: every student sees one short, neutral question once, each switch stays separate, and no student screen says "ELL" (a label can embarrass a teen, and Texas now says "emergent bilingual").

PASTE INTO AI STUDIO:

```
Task S-129: Ask every student once, at first launch, if they want Spanish help, and use the neutral name "Spanish help" on student screens. Do only this task. Run S-128 first.

Files to change: src/lib/languageQuestion.ts (new), src/lib/metrics.ts, src/App.tsx, a new small component for the question card (name it src/components/LanguageQuestionCard.tsx), src/components/EllSupportModal.tsx, src/components/RuneForgePanel.tsx (two labels only), src/components/CutscenePlayer.tsx (one label), src/components/SettingsModal.tsx (one row), src/components/ResultsScreen.tsx (two lines). The UI audio manifest and sprite for one new English clip. Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: speech checking (src/lib/speech.ts, src/lib/tapCheck.ts), what each Spanish switch does, the Teacher Tools section and the Copy Teacher Note text (those change in a later prompt), word lists, levels, the Balance Lab, Tap only mode, the teacher code and save data other than the one new setting.

Claude wrote and tested the logic. It is in studio-code/S-129/ in jimmaoscott-lang/rift-runners (main branch). Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott.

1. Logic (prewritten):
   a. Copy studio-code/S-129/languageQuestion.ts to src/lib/languageQuestion.ts, whole.
   b. Apply the 2 edits in studio-code/S-129/metrics.ts.edits.txt to src/lib/metrics.ts (the new setting languageAsked, false by default).

2. The question card (your design, using the logic):
   a. In App.tsx, while the title screen shows and shouldAskLanguage(progress.settings) is true, show LanguageQuestionCard over the title screen. It is the first thing a student sees. The rest of the title screen waits until it is answered.
   b. The card shows LANGUAGE_QUESTION_TEXT.en as the main line and LANGUAGE_QUESTION_TEXT.es as a second line under it, each with its own speaker button. Two buttons: the first shows LANGUAGE_QUESTION_TEXT.yes with LANGUAGE_QUESTION_TEXT.yesEs under it; the second shows LANGUAGE_QUESTION_TEXT.no with LANGUAGE_QUESTION_TEXT.noEs under it. Use the exact text from the file; do not add other words. No mention of English learners, ELL, reading level or tests.
   c. Yes calls handleSettingsChange(applyLanguageAnswer(progress.settings, true)). No thanks calls handleSettingsChange(applyLanguageAnswer(progress.settings, false)). Escape or a close button calls handleSettingsChange(applyLanguageAnswer(progress.settings, null)). The card then closes and does not come back on this device.
   d. Look: match the game's dark panels, Lexend, large text (the English line at least as large as the Forge word hints), high contrast, buttons at least 44 pixels tall. It must fit with nothing cut off at 1366 x 768 and at 1093 x 614.
   e. Audio: record the English line "Want Spanish help? You can change this any time." in Leda and add it to the UI clips as lang.ask, the same way earlier UI lines were added. The English speaker plays sound.speakUI('lang.ask', LANGUAGE_QUESTION_TEXT.en). The Spanish speaker plays sound.speakUI('lang.ask', LANGUAGE_QUESTION_TEXT.es, 'es'), which uses the Spanish computer voice for now. Do not record Spanish: Spanish clips wait for the Spanish teacher's review. Run npm run check:audio; it must show 0 problem clips.

3. The neutral name on student screens (text only; nothing else changes):
   a. EllSupportModal.tsx: the title "Español / ELL Support" becomes "Spanish help / Ayuda en español". The close button label becomes "Close Spanish help". The line under the title becomes "Turn on any Spanish help you want. Changes apply right away and stay saved on this device." The preset row title "Full Spanish ELL Support" becomes "Spanish help: all on". Its second line becomes "Ayuda en español ({activeCount} of 5 on)". The switch label "Spanish L1 Voice Fit" becomes "Spanish voice fit". The note at the bottom that starts "Spanish L1 Voice Fit is active" becomes "Spanish voice fit is on in every level and in the Settings mic tester." The preset button still turns all five switches on or off, and each switch still works on its own.
   b. RuneForgePanel.tsx: the Español button's title "Español / ELL Accommodations" becomes "Spanish help". The chip "Spanish L1 fit" becomes "Spanish fit", and its title becomes "Spanish voice fit is on. Click to change it."
   c. CutscenePlayer.tsx: the title "Español / ELL Support" becomes "Spanish help".
   d. SettingsModal.tsx, the row that opens the panel: "Español / ELL Support" becomes "Spanish help (Ayuda en español)". The line under it becomes "Spanish voice fit, Slow Blend, word meanings, Spanish sound tips and Spanish captions."
   e. ResultsScreen.tsx: "ELL supports: " becomes "Spanish help: ". "Standard settings were used for this battle (no ELL or display accommodations active)." becomes "Standard settings were used for this battle (no Spanish help or display supports on)."

4. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-129: first-launch Spanish help question (asked once per device, Yes turns on all five Spanish switches, No changes nothing) and the neutral name Spanish help on student screens. Logic from studio-code/S-129." Add to Mr. Scott's decisions in BUILD.md: "Spanish help (Mr. Scott and Claude, Dec 7, S-129): the student controls the Spanish supports. Every student sees one question once per device at first launch ('Want Spanish help? You can change this any time.'). Yes turns on all five switches; No and closing change nothing. Each switch stays separate. No student screen says ELL or L1; the preset is called Spanish help / Ayuda en español. Teacher-facing text says emergent bilingual. Logic in src/lib/languageQuestion.ts, from studio-code/S-129."

Done when:
- Lint, build and npm run check:audio pass (0 problem clips).
- A fresh device (cleared site data) shows the question card over the title screen before anything else. It fits with nothing cut off at 1366 x 768 and 1093 x 614.
- The English speaker plays the line in Leda. The Spanish speaker plays the Spanish line.
- Yes: the card closes, and the Spanish help panel shows all five switches on (5 of 5). Reload: no question.
- No thanks: the card closes, and every switch is as it was. Reload: no question.
- A device with older saved progress sees the question once, keeps its progress and settings, and does not see it again after answering.
- Turning one switch off in the panel after Yes leaves the other four on.
- No student screen shows "ELL" or "L1": the Spanish help panel, the Forge, the cutscene button, the Settings row and the results screen.
- Tap only mode, the teacher code, speech checking and the tap check from S-128 work as before.
- Sync now (this prompt adds audio and is the last prompt of the batch).
```

CLAUDE TESTS AFTER:
- Files match studio-code/S-129 (languageQuestion.ts byte for byte, the two metrics.ts edits); test_languageQuestion.mts passes on the synced build.
- Headless: fresh device, older save, Yes, No, Escape, reload; card size and button height at both sizes; grep the built screens for "ELL" and "L1" text a student can see; the lang.ask clip in the UI manifest and check:audio.
- Spanish lines added here (question, buttons, "Ayuda en español") go on the list for the Spanish teacher's review.

---

## S-128: Tap check when the Spanish voice fit cannot tell an accent from a decoding slip

Status: built, synced and tested (Studio 99008d0, Dec 7). Test 66: passed. Mr. Scott still checks it on the real mic
Prewritten code: yes (tested on Studio f9aa406; folder studio-code/S-128/)
Goes with: CHECKLIST "Spanish supports review": tap check prompt with prewritten code; DESIGN.md section 8.1 (tap check); review report gap 3

Why: with the Spanish voice fit on, a student in speak mode passes "chip" for "ship" in the very level that teaches sh and ch, and a Spanish accent on short a/o or short i/e can count as a misread. The design called for a tap check in these cases and it was never built. Now the game asks the student to tap one of two sound choices (ship / chip) in place of passing or missing.

PASTE INTO AI STUDIO:

```
Task S-128: Tap check for the Spanish voice fit. Do only this task.

Files to change: src/lib/tapCheck.ts (new), src/lib/speech.ts, src/lib/audio.ts, src/components/RuneForgePanel.tsx. The UI audio manifest and sprite for one new English clip. Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: scoreAzureWord and every speech score number, voice fits and Voice Check, the Settings mic tester, Tap only mode, the teacher code, Spanish meanings and captions, word lists, levels, the Balance Lab and save data.

Claude wrote and tested the code. It is in studio-code/S-128/ in jimmaoscott-lang/rift-runners (main branch); README.md there explains it in plain words. Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Copy studio-code/S-128/tapCheck.ts to src/lib/tapCheck.ts, whole.

2. Apply the edits, in order:
   a. studio-code/S-128/speech.ts.edits.txt to src/lib/speech.ts (6 edits).
   b. studio-code/S-128/audio.ts.edits.txt to src/lib/audio.ts (1 edit).
   c. studio-code/S-128/RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx (12 edits).
   What the code does: with the Spanish voice fit on, when the fit was the only reason a word passed on the sound this level teaches (sh, ch, tch or th locks), or when a word missed only on short a/o or short i/e, the Forge shows two sound choices: the word and the word the speech sounded like (ship / chip, sit / set). If that second word is not on Claude's checked list, the word's own three choices show. A right tap counts as that try read aloud (18 crystals on the first try). A wrong tap is a normal miss: the word's own three choices come back and the Sound Rule card opens.

3. The look (yours): while a tap check is open (the tapCheck state is not null):
   a. Show the sound choices in 2 columns when there are 2 (3 columns as now when there are 3). Same buttons as tap mode: speaker icon and number, never the word's text.
   b. Show the small label "Sound check" above the choices.
   c. The SAY IT button looks off (greyed) and cannot be pressed until the student taps Forge. The code already blocks it.
   d. The feedback line shows TAP_CHECK_LINE (the code sets it): "The mic could not tell those sounds apart. Tap the sound that matches the word, then press Forge."
   Nothing else on the battle screen changes.

4. Audio: record TAP_CHECK_LINE in Leda as the UI clip forge.tapCheck, the same way earlier UI lines were added. The code already plays it once when a tap check opens. Run npm run check:audio; it must show 0 problem clips.

5. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-128: tap check for the Spanish voice fit (sh, ch, tch, th on the taught sound; short a/o and i/e anywhere, not before m or n). Code from studio-code/S-128." Add to Mr. Scott's decisions in BUILD.md: "Tap check (Claude, Dec 7, S-128): with the Spanish voice fit on, a word that passed only because of the fit on the sound the level teaches (sh, ch, tch or th lock), or that missed only on short a/o or short i/e (never before m or n), gets two sound choices: the word and the swap word, if it is on TAP_CHECK_PARTNERS in src/lib/tapCheck.ts; otherwise the word's own three choices. A right tap counts as that try read aloud; a wrong tap is a normal miss. Only Claude adds to TAP_CHECK_PARTNERS. Azure only. Code from studio-code/S-128."

Done when:
- Lint, build and npm run check:audio pass (0 problem clips).
- src/lib/tapCheck.ts matches studio-code/S-128/tapCheck.ts exactly.
- With the Spanish voice fit off, speak mode works exactly as before.
- With the Spanish voice fit on, in World 2 Level 1, say "chip" for the word ship: the Forge shows "Sound check", 2 sound buttons and the tap check line, and Leda reads the line. Tapping the sound that says ship and pressing Forge pays 18 crystals. Saying "chip" again and tapping the other sound gives the normal first-miss help (three sounds, Sound Rule card).
- With the Spanish voice fit on, in World 1 Level 3, say "pig" for peg: same 2-choice tap check (peg / pig).
- SAY IT cannot be pressed while the tap check is open.
- Tap only mode, Voice Check, the Settings mic tester and the Balance Lab work as before.
- Sync now (this prompt adds a clip and changes speech code).
```

CLAUDE TESTS AFTER:
- Files match studio-code/S-128 (tapCheck.ts byte for byte, the 19 edits); test_tapCheck.mts passes on the synced build.
- Mic fixture replay: 16 of 517 saved tries become tap checks, the same 16 as in the README; every other result unchanged.
- Headless (fake mic, faked worker reply): ship/chip in W2-L1 and peg/pig in W1-L3 at 1366 x 768 and 1093 x 614; right pays 18, wrong gives the normal miss; fit off gives a normal miss; the forge.tapCheck clip plays from the manifest (no missing-file notes).
- Mr. Scott by hand, on the real mic with Spanish voice fit on: ship said as "chip", chop said as "shop", thin said as "tin" (W2-L2), rip said as "rep" and peg said as "pig" (W1-L3).

---

## S-127: Fix round 3 (Balance Lab only): better Tune to ramp, Ion Beam Phase Break, new wave cuts and new starting health

Status: built, synced and tested (Studio f9aa406, Dec 7). Test 64: passed
Prewritten code: yes (tested on Studio e723970; folder studio-code/S-127/)
Goes with: CHECKLIST Power Plan step 2 "Round 3 leftovers"; docs/balance-sweeps/2026-12-07-fix-round-3.md

Why: the Lab's Tune to ramp used 4 seeds and sometimes picked a health that read far too easy. Four Hard fails on "the newest tower is a must-have" came from phase creatures that only lasers and true damage could hit, and from fast Jet Troopers. This prompt fixes both in the Lab, cuts a few wave counts on W7-L4, W8-L3 and W8-L4, and replaces the 50 starting health numbers for Worlds 4 to 8, because S-124 made every level easier. Nothing a student sees changes.

PASTE INTO AI STUDIO:

```
Task S-127: Balance Lab only. Update the Power Plan code and numbers for fix round 3. Do only this task.

Files to change: src/balance/powerPlanRunner.ts, src/balance/sim.ts, src/balance/bot.ts, src/balance/planned/plannedDefs.ts, src/balance/planned/plannedCreatures.ts, src/balance/planned/plannedLevels.ts, src/components/PowerPlanPanel.tsx. Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: every level, tower, creature and word the game uses (src/data), the real game screens, labRunner.ts, labExtras.ts, readingExtras.ts, labTypes.ts, labWorker.ts, powerPlanPool.ts, keepAwake.ts, BalanceLabScreen.tsx, speech checking, Spanish supports and save data. The real game must not change in any way. Nothing a student sees may change.

1. Claude has written and tested the changes as one patch file. Open studio-code/S-127/S-127.patch in jimmaoscott-lang/rift-runners (main branch) and apply every hunk exactly. It has 14 hunks in the seven files above. Copy the code as written. Do not retype, reorder, rename or "improve" it. The numbers were tested as written. studio-code/S-127/README.md explains each hunk. If a hunk does not fit because the Studio file has changed, stop and tell Mr. Scott which hunk and why. The patch does these things:
   a. powerPlanRunner.ts: Tune to ramp uses the same 8 seeds as the alarm runs, stops only within 2.5 points of the ramp, aims with a straight line fitted through the nearby tries, stays between the last too-easy and last too-hard health, and never reruns a health it already tried.
   b. sim.ts, bot.ts and plannedDefs.ts: Ion Beam "Phase Break". In Power Plan rules only, a phase creature hit by an Ion Beam stays solid for 3 seconds, and the robot values a phase breaker twice as much against phase creatures.
   c. plannedCreatures.ts: Jet Trooper speed 2.4 becomes 2.0.
   d. plannedLevels.ts: the 50 Hard and Expert starting health numbers for W4-L1 to W8-L5 (PLANNED_DEFAULT_BALANCE), and these wave count factors in S98_WAVE_COUNT_FACTORS: W7-L4 Sand Wraith 0.25; W8-L3 Rift Wraith 0.35, Null Swarm 0.4, Shadelord 0.7, Mirror Knight 0.7; W8-L4 Prism Drake 0.5.
   e. PowerPlanPanel.tsx: the two saved-result keys end in _fr3 instead of _s100.

2. Do not use this.rng anywhere new. Do not change any code that runs when Power Plan rules are off.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-127: fix round 3 (Tune to ramp on 8 seeds, Ion Beam Phase Break, Jet Trooper speed 2.0, W7-L4, W8-L3 and W8-L4 wave cuts, new starting health for Worlds 4 to 8). Lab only." In BUILD.md, under the Balance Lab notes, add: "Fix round 3 (S-127, December 7, 2026): Tune to ramp uses the 8 alarm seeds and stops within 2.5 points. Ion Beam breaks phase for 3 seconds (Power Plan rules only). Jet Trooper speed 2.0. New starting health for Hard and Expert, W4-L1 to W8-L5, in plannedLevels.ts. Saved Power Plan results use the _fr3 keys; old _s100 results are not read."

Done when:
- Lint and build pass.
- Balance Lab, seed 101: W1-L2, W2-L5, W3-L4 and W3-L5 print exactly the same numbers as before this change on Normal and Expert.
- Power Plan tab, W8-L4 Hard, "Run all towers" at the default health: health 0.526 and Lab W / A 95 / 78.
- Power Plan tab, W8-L5 Hard, "Run all towers" at the default health: health 0.29 and Lab W / A 95 / 80.
- Power Plan tab, W6-L2 Expert, "Tune to ramp" ends within 3 points of the ramp target 77 (the old tune ended at 0.231, 90 / 88).
- The Power Plan tab saves and reloads a run, and the old saved runs from before S-127 are gone (new keys).
- The game itself plays exactly the same.
```

CLAUDE TESTS AFTER:
- The Studio's seven files match a scratch copy patched with studio-code/S-127/S-127.patch (diff -r on src/).
- lab_cells.mts at seeds 101 and 202: W1-L1 to W3-L5 have the same sha as Studio e723970.
- pp_par.mts, one cell mode all at the default health (8 seeds): W8-L1 Hard 0.523, Lab 97.5 / 79.1, sha f1a21fd0ef479c31; W7-L1 Hard 0.423, Lab 93.8 / 81.0, sha 1116942d3f99db9e; W6-L2 Expert 0.321, Lab 98.8 / 75.1, sha 3b7f421e55e1c67d; W8-L5 Hard 0.29, Lab 95.0 / 80.2, sha a5d926e3b6a696ba.
- The Lab's browser Tune on W8-L5 Hard lands within 3 points of 75.5 and uses at most 6 tries.
- Open after this round (see the report, section 8): W8-L3 Hard, W5-L2 Hard, W4-L4 Hard, W8-L4 Hard on the line.

---

## S-126: Re-record five wrong sounds (shash, juff, fraf, daf, jaze)

Status: built and synced (Studio aba460f, Dec 7). Test 63: only the five clips changed. Mr. Scott to listen again ("Changed only" on the listening page)
Prewritten code: none needed (audio only)
Goes with: Mr. Scott's listening check on word-sound-check.html, Dec 7 (after the S-120 sync, Studio c36f203)

Why: Mr. Scott listened to the Mistveil Gorge (W3-L4) and Stormspire Keep (W3-L6) sounds and marked five clips wrong. Four are tap choices and one is a rune. A tap choice said wrong means the student cannot tell the choices apart. The sound spellings in docs/word-ipa.json are right for all five; only the recordings are wrong. Three of them have the same slip: short a came out as the vowel of "hot".

PASTE INTO AI STUDIO:

```
Task S-126: re-record 5 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, docs/word-ipa.json, all other word and sound clips, the "es" Spanish audio, UI sounds, narration, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott listened to the current clips and marked them wrong. The sounds in docs/word-ipa.json in jimmaoscott-lang/rift-runners are right; only the recordings are wrong. For each word below: what it should say, then what the current clip says.

1. "shash" /ʃæʃ/. Made-up word. Rhymes with "cash", "dash" and "mash". sh, short a as in "cat", sh. The current clip says "shosh". It must not sound like "shosh", "shush", "sash" or "shatch".
2. "fraf" /fɹæf/. Made-up word. Rhymes with "staff" and "laugh". fr, short a as in "cat", f. The current clip says "frof". It must not sound like "frof", "fruff" or "frafe" (long a).
3. "daf" /dæf/. Made-up word. Rhymes with "staff" and "laugh"; it is "daft" without the t. d, short a as in "cat", f. The current clip says "dof". It must not sound like "dof", "doff", "deaf", "duff" or "dafe" (long a).
4. "juff" /dʒʌf/. Made-up word. Rhymes with "puff", "cuff" and "stuff", and starts with the j of "jump". The current clip says "yuff": the j was read as a y sound. It must not sound like "yuff", "jeff", "jiff", "chuff" or "huff". The last sound is a plain f with no "uh" after it.
5. "jaze" /dʒeɪz/. Made-up word. Rhymes with "haze", "maze" and "blaze", and starts with the j of "jump". j, long a as in "cake", z. The current clip says "jaws". It must not sound like "jaws", "jazz", "joze" or "jays-uh".

The rule behind three of these: a short a in a made-up word is always the vowel of "cat" and "staff" (/æ/), never the vowel of "hot" or "saw". If the voice drifts to "o" with the plain spelling, give it a hint spelling for the take (for example "fraff", "daff", "jayz") and keep the clip's key name as it is.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and recent word; slow blend; the rule card; speech checking; Spanish clips; save data.

Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-126: re-recorded shash, fraf, daf, juff and jaze" with the check:audio output.

Done when:
- The five clips are new takes that match the notes above; every other clip is unchanged.
- check:audio shows 0 problem clips; lint and build pass.
- Sync with the current batch (two audio files change).
```

Done when (Mr. Scott checks, after syncing):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html, tick Changed only, press Play changed. Only the five new takes play.
2. shash rhymes with cash. fraf and daf rhyme with staff. juff rhymes with puff and starts like jump. jaze rhymes with haze.
3. Play these rows and check the three sounds in each are clearly different: shatch (shatch, shash, shad), juff (juff, jug, jut), frafe (frafe, frife, fraf), dafe (dafe, dife, daf), joze (joze, jaze, joz).

CLAUDE TESTS AFTER:
- Only the listed files changed; the 5 clips are new and the others keep the same lengths (Spanish clips unchanged).
- If juff still comes out wrong, check whether Azure can judge it; if not, a follow-up makes it tap only.

---

## S-125: Speech fixes from Mr. Scott's Dec 6 mic test (first sound, tch, x, two ng runes tap only)

Status: tested (passed Dec 7, Test 63, Studio 8eddb92)
Prewritten code: yes (tested on Studio 82d82d1; folder studio-code/S-125/)
Goes with: Test 61 problems 1 to 4

Why: Mr. Scott's mic test on 82d82d1 (294 tries) found correct readings failing (peg, bike, vodge, jetch four times, veng) and "nest" passing for "next". The causes are in the Azure sound scores: the mic clips the first sound, Azure's own first guess for tch is right while the score is low, nothing checks the k in x, and Azure hears ng after short e as n. Claude's speech rule calls; details in Test 61 and studio-code/S-125/README.md.

PASTE INTO AI STUDIO:

```
Task S-125: four small speech checking fixes from Mr. Scott's mic test. Do only this task.

Claude has already written and tested the code for this task against Studio commit 82d82d1. Copy it exactly from the folder studio-code/S-125/ in the GitHub repository jimmaoscott-lang/rift-runners (main branch). Do not retype it, reorder it or "improve" it. Read studio-code/S-125/README.md first. If a FIND text does not match the current code, stop and tell Mr. Scott.

How the code files work: each file ending in .edits.txt is a list of edits for one file. Every edit gives a FIND text (it appears once in the file) and a REPLACE text. Apply the edits in order, keeping every space. studio-code/S-125/S-125.patch is the same change as one diff, for reference.

Files to change: src/lib/speech.ts (only scoreAzureWord and the constants just above it), src/data/level1.ts (two runes only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in speech.ts (listening, Azure and Chrome calls, voice profiles, word voice fits, Spanish L1 mode, grace, calibration, WAV encoding, the S-121 tap only code if it is in), every other word and level, RuneForgePanel.tsx, QuickVoiceCheckModal.tsx, every Lab file, audio, save data. Nothing a student sees changes, except that veng and freng now show the tap choices instead of a speak button.

1. src/lib/speech.ts: copy the 4 edits in studio-code/S-125/speech.ts.edits.txt exactly.
   What they do, so you can check them: four new limits (ONSET_SWAP_MAX 45, SH_CH_OWN_FIRST_MIN 90, SH_CH_OWN_FIRST_FLOOR 40, X_K_MIN 70); a ch, sh or tch sound passes when Azure's first guess is that same sound at 90 or more and the sound scored 40 or more; for a word with x, a k under 70 that Azure did not guess as k or g at all becomes a consonant miss; the first consonant of a word counts as a swapped consonant only under 45 (every other consonant keeps 60).

2. src/data/level1.ts: copy the 2 edits in studio-code/S-125/level1.ts.edits.txt exactly. They add noSpeak: true to the runes freng and veng in W3_L4_RUNES (Mistveil Gorge). Their tiles, choices and clips do not change.

3. Must keep working: speech checking for every word in Worlds 1 to 3, tap mode, Spanish supports, grace, voice fits and Voice Check, rift locks, saved progress, the Balance Lab and Builder Mode.

4. Run npm run lint and npm run build and fix anything they report (do not change Claude's code to fix them; tell Mr. Scott instead). Add a docs/SESSION-LOG.md entry starting: "S-125: speech fixes from Mr. Scott's mic test (first sound limit 45, tch own sound, x needs its k, veng and freng tap only)."

5. In BUILD.md, in the "Mr. Scott's decisions" section, add this line exactly:
- Speak mode (Claude, Dec 6, from Mr. Scott's mic test, S-125): the first consonant of a word counts as a wrong sound only under 45, because the mic often clips the start; ch, sh and tch pass when Azure's own first guess is the right sound at 90 or more and the sound scored 40 or more; a word with x misses when its k scores under 70 and Azure did not guess k or g. The runes veng and freng are tap only, like theng (Azure hears ng after short e as n).

Done when:
- Lint and build pass.
- speech.ts differs from before only inside scoreAzureWord and in the four new limits above it.
- In Mistveil Gorge, veng and freng show tap choices only (no speak button); sping, grong and frung still have the speak button.
- The SESSION-LOG entry and the BUILD.md line are there.
```

CLAUDE TESTS AFTER:
- The Studio speech.ts and level1.ts match the files Claude tested (apply S-125.patch in reverse to the Studio copy, or diff against the scratch copy).
- `mic_eval.mts` on the four fixtures: 462 right, 9 missed, 12 passed in plain mode; `mic_replay.mts` outcomes on the three older fixtures identical to 82d82d1; `s103_table.mts` 90 of 92 and 0 dropped-letter passes; `s125_speech.mts` 0 problems.
- In the browser at 1093 x 614, Mistveil Gorge: veng and freng show tap choices only.
- Mr. Scott by hand afterward: say peg, bike, jetch and next (and "nest" for next) on the rebuilt mic test page.

---

## S-124: Lab counts battle orders, scout reports and Rift Seals as word reads (Lab only)

Status: tested (passed Dec 7, Test 63, Studio 8eddb92; W3-L5 Lab numbers moved as planned)
Prewritten code: yes (tested on Studio 82d82d1 with Mr. Scott's card ramp; folder studio-code/S-124/)
Goes with: CHECKLIST "Fluency and comprehension checks", Balance Lab rule for battle orders, Seals and scout reports

Why: battle orders, scout reports and Rift Seals will pay crystals, so the Lab robot must count them before W3-L5 and later levels are balanced. How many cards come a level follows Mr. Scott's decision (Dec 6): start with 3 cards a level and ramp up through the worlds (3 in World 3, 4 in World 4, 5 in World 5, every gap from Wave 2 in Worlds 6 to 8). The rule, the reasons and the scratch results are in docs/LAB-READING-EXTRAS.md. Run after Lab speed Batch B and before fix round 3.

PASTE INTO AI STUDIO:

```
Task S-124: Teach the Balance Lab robot that battle orders, scout reports and the Rift Seal pay crystals like a fixed number of word reads. Lab only. Do only this task.

Files to change: src/balance/sim.ts (only the parts named below) and one new file, src/balance/readingExtras.ts. Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: bot.ts (including estimateCumulativeBudgetAtWave), labRunner.ts, labExtras.ts, labTypes.ts, labWorker.ts, powerPlanRunner.ts, powerPlanPool.ts, PowerPlanPanel.tsx, BalanceLabScreen.tsx, keepAwake.ts, every level, tower, creature and word, FORGE_CONFIG, RuneForgePanel.tsx, CanvasBattleEngine.ts, speech checking, Spanish supports and save data. The real game must not change in any way. Nothing a student sees may change.

The rule for checking: every Balance Lab cell for World 1, World 2 and W3-L1 to W3-L4 must print exactly the same numbers as before, to the last digit. Only W3-L5 and the Power Plan levels (World 4 and later) change.

1. Create src/balance/readingExtras.ts. Claude has written and tested this file. Copy it exactly from studio-code/S-124/readingExtras.ts in jimmaoscott-lang/rift-runners (main branch). Do not retype or reorder it. The same content is printed here for reference; the file is the source if they ever differ:

// Balance Lab only (S-124). Battle orders, scout reports and Rift Seals counted as word reads.
// The live game never imports this file. Crystals only: nothing here touches the battle, the
// Mega Forge streak, the Rift Locks, hero power charge or the count of words read.
//
// One word-equivalent pays like one clean real word: FORGE_CONFIG.speak (18) in speak mode,
// FORGE_CONFIG.real (12) in tap mode, times the world reading pay scale under Power Plan rules.
// The numbers come from reading time: a Forge word card takes about 10 seconds, and connected
// text runs about 60 words a minute in World 3, rising 8 a world to 100 in World 8.

import type { LevelConfig } from '../data/level1';

/** Master switch. false = the Lab behaves exactly as before S-124 (used for the same-numbers check). */
export const LAB_READING_EXTRAS_ON = true;

/** Battle order (from W3-L5): one sentence of 4 to 8 words plus picking the action. */
export const ORDER_WORD_EQ = 1.5;
/** Scout report (from W5-L2): reading part, by world number. */
export const SCOUT_READ_WORD_EQ: Record<number, number> = { 5: 2, 6: 2, 7: 3, 8: 3 };
/** Scout report question: paid like one word (first try right) or the help share (missed). */
export const SCOUT_QUESTION_WORD_EQ = 1;
/** Rift Seal (boss levels from the World 3 boss), by world number. Same at every Teacher length. */
export const SEAL_WORD_EQ: Record<number, number> = { 3: 5, 4: 6, 5: 7, 6: 8, 7: 9, 8: 10 };
/** Boss levels that end with a Rift Seal. w3-l6 is the World 3 boss level (S-120). */
export const SEAL_LEVEL_IDS: readonly string[] = ['w3-l6', 'w4-l5', 'w5-l5', 'w6-l5', 'w7-l5', 'w8-l5'];

/**
 * Battle orders plus scout reports between waves, per level, by world (Mr. Scott, Dec 6: start with
 * 3 cards a level and ramp up through the worlds). 6 = every gap from Wave 2 on a 7-wave level.
 * Capped at the number of gaps. The Rift Seal is extra, once.
 */
export const CARDS_PER_LEVEL: Record<number, number> = { 3: 3, 4: 4, 5: 5, 6: 6, 7: 6, 8: 6 };

export interface ReadingExtrasRule {
  worldNum: number;
  orders: boolean;
  scouts: boolean;
  seal: boolean;
  cards: number;
}

/** Returns null for every level with no extras (all of Worlds 1 and 2, W3-L1 to W3-L4), or when the switch is off. */
export function getReadingExtrasRule(level: LevelConfig): ReadingExtrasRule | null {
  if (!LAB_READING_EXTRAS_ON) return null;
  const worldNum = Number(String(level.worldId).replace('w', '')) || 1;
  const num = Number(level.num) || 0;
  const orders = worldNum >= 4 || (worldNum === 3 && num >= 5);
  const scouts = worldNum >= 6 || (worldNum === 5 && num >= 2);
  const seal = SEAL_LEVEL_IDS.includes(String(level.id));
  if (!orders && !scouts && !seal) return null;
  const cards = orders || scouts ? (CARDS_PER_LEVEL[worldNum] ?? 6) : 0;
  return { worldNum, orders, scouts, seal, cards };
}

/**
 * Which card the gap before wave `waveNum` gets. `waveCount` is the level's planned wave count for the
 * difficulty being run (the larger of its wave list and minWaves), so the gaps are before Waves 2 to
 * waveCount (G gaps). N cards (capped at G) are spread evenly with the early gaps left free first:
 * gap g (1-based) gets card number floor(g*N/G) when that is more than floor((g-1)*N/G).
 * For G = 6: N = 3 gives Waves 3, 5, 7; N = 4 gives 3, 4, 6, 7; N = 5 gives 3 to 7; N = 6 gives 2 to 7.
 * Nothing before Wave 1, and nothing in waves past waveCount (a level that runs long while its locks
 * fill gets no more cards). Levels with scout reports: cards take turns scout report, battle order,
 * starting with a scout report. Levels without scout reports: every card is a battle order.
 */
export function getGapExtra(
  rule: ReadingExtrasRule,
  waveNum: number,
  waveCount: number
): 'order' | 'scout' | null {
  const gaps = waveCount - 1;
  const g = waveNum - 1;
  if (gaps < 1 || g < 1 || g > gaps) return null;
  const n = Math.min(rule.cards, gaps);
  const card = Math.floor((g * n) / gaps);
  if (card <= Math.floor(((g - 1) * n) / gaps)) return null;
  if (rule.scouts) return card % 2 === 1 ? 'scout' : rule.orders ? 'order' : null;
  return rule.orders ? 'order' : null;
}

2. In src/balance/sim.ts:
   a. Right after the import block that ends with "} from '../data/level1';", add:
      import {
        getGapExtra,
        getReadingExtrasRule,
        ORDER_WORD_EQ,
        ReadingExtrasRule,
        SCOUT_QUESTION_WORD_EQ,
        SCOUT_READ_WORD_EQ,
        SEAL_WORD_EQ,
      } from './readingExtras';
   b. In the WaveSnapshot interface, after "upgradesBought: number;", add:
      /** Lab only (S-124): crystals from battle orders, scout reports and the Rift Seal in this gap.
       *  Already included in crystalsFromReading. Present only on levels that have these extras. */
      crystalsFromExtras?: number;
   c. In the HeadlessBattleSim class, right after "private readonly hpRng: () => number;", add:
      // Reading extras (S-124): battle orders, scout reports, Rift Seal. Own random stream.
      private readonly extras: ReadingExtrasRule | null;
      private readonly extrasRng: () => number;
      private readonly extrasWaveCount: number;
      private sealPaid = false;
   d. In the constructor, right after the line that sets this.hpRng, add:
      this.extras = getReadingExtrasRule(level);
      this.extrasRng = createRng((((input.seed ?? 1) ^ 0x2c1b3c6d) >>> 0) || 11);
      this.extrasWaveCount = Math.max(getLevelWaves(level, this.difficulty).length, level.minWaves);
      (getLevelWaves is already imported in sim.ts. this.difficulty is set earlier in the constructor, so this line must stay after it.)
   e. Add this method right above runPreWaveReading:
      // Reading extras (S-124). Crystals only, counted as word reads. Called after the gap's words.
      private runReadingExtras(curAccuracy: number): number {
        const rule = this.extras!;
        const nextWave = this.wave + 1;
        const cleanBase = this.readMode === 'speak' ? FORGE_CONFIG.speak : FORGE_CONFIG.real;
        const missBase = FORGE_CONFIG.real * FORGE_CONFIG.helpShare;
        const payEq = (eq: number, base: number) => Math.round(eq * base * this.payMult);
        let pay = 0;
        const kind = getGapExtra(rule, nextWave, this.extrasWaveCount);
        if (kind === 'order') {
          pay += this.extrasRng() < curAccuracy
            ? payEq(ORDER_WORD_EQ, cleanBase)
            : payEq(ORDER_WORD_EQ, missBase);
        } else if (kind === 'scout') {
          pay += payEq(SCOUT_READ_WORD_EQ[rule.worldNum] ?? 3, cleanBase);
          pay += this.extrasRng() < curAccuracy
            ? payEq(SCOUT_QUESTION_WORD_EQ, FORGE_CONFIG.speak)
            : payEq(SCOUT_QUESTION_WORD_EQ, missBase);
        }
        if (rule.seal && !this.sealPaid && this.locksReady && nextWave >= this.level.minWaves) {
          this.sealPaid = true;
          pay += payEq(SEAL_WORD_EQ[rule.worldNum] ?? 10, cleanBase);
        }
        return pay;
      }
   f. runPreWaveReading: change its return type to
      { readingCrystals: number; lockCrystals: number; extrasCrystals: number }
      and replace its last line "return { readingCrystals, lockCrystals };" with:
      let extrasCrystals = 0;
      if (this.extras && !this.bonusActive) {
        extrasCrystals = this.runReadingExtras(curAccuracy);
        this.crystals += extrasCrystals;
        readingCrystals += extrasCrystals;
      }

      return { readingCrystals, lockCrystals, extrasCrystals };
      Do not change anything inside the word loop above it.
   g. In run(): change
      const { readingCrystals, lockCrystals } = this.runPreWaveReading();
      to
      const { readingCrystals, lockCrystals, extrasCrystals } = this.runPreWaveReading();
      and in the this.waveSnapshots.push({ ... }) object, after "upgradesBought: waveUpgradesBought,", add:
      ...(this.extras ? { crystalsFromExtras: extrasCrystals } : {}),
      (The field must not appear at all on levels without extras, so their results stay identical.)

3. Do not use this.rng anywhere in the new code. Do not change the order of any existing math. Do not add the extras to totalWordsRead, the Mega streak, patternReads, sealedLocks or hero power charge.

4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-124: the Balance Lab counts battle orders, scout reports and Rift Seals as word reads (crystals only)." Add to BUILD.md under the Balance Lab notes: "Reading extras (S-124): src/balance/readingExtras.ts. Battle orders 1.5 word reads (from W3-L5), scout reports 2 to 3 word reads plus a 1-word question (from W5-L2). Cards (orders and scout reports together) a level: 3 in World 3, 4 in World 4, 5 in World 5, every gap from Wave 2 in Worlds 6 to 8 (Mr. Scott, Dec 6); at most one a gap, none before Wave 1, spread evenly with the early gaps free first, a fixed count a level; once scout reports start the cards take turns, scout report first. Rift Seal 5 to 10 word reads (boss levels, before the last wave, same pay at every Teacher length). Crystals only: no battle effect, no streak, no locks, no hero charge. Paid after the gap's words in sim.ts runPreWaveReading." In BUILD.md Mr. Scott's decisions list add: "Battle orders, scout reports and the Rift Seal pay crystals counted as a fixed number of word reads; the Seal pays the same at every Teacher length. Reading cards start at 3 a level in World 3 and ramp up through the worlds (Mr. Scott and Claude, Dec 6, S-124)."

Done when:
- Lint and build pass.
- Balance Lab, Lab seed 101: W3-L4 shows exactly the same numbers as before this change on all four difficulties.
- Balance Lab, Lab seed 101, W3-L5 at the target reader for each difficulty: random plans win about Easy 74%, Normal 22%, Hard 11.5%, Expert 1.5% (before: 73%, 18.5%, 9%, 0.5%); Lab W / A Easy 100/88, Normal 100/100, Hard 100/100, Expert 100/91 (before: 100/100, 100/100, 100/100, 100/98).
- The Power Plan tab still runs (try W4-L5 Expert, Run all towers); its numbers will differ from before.
- The game itself plays exactly the same.
```

CLAUDE TESTS AFTER:
- Recheck first (before Mr. Scott runs it): after S-112 and S-113 are synced, confirm sim.ts still has `runPreWaveReading`, `run()`, the `WaveSnapshot` interface and the `this.hpRng = createRng(...)` line, and that `src/balance/readingExtras.ts` does not exist yet. Update names in the prompt if any moved.
- The Studio's sim.ts matches a scratch copy patched with `tools/lab-extras/extras_patch.py`, and its readingExtras.ts matches `tools/lab-extras/readingExtras.ts` word for word.
- With `lab_cells.mts` at seeds 101 and 202: every built cell from W1-L1 to W3-L4 has the same `sha` as Studio before S-124; W3-L5 hashes at seed 101 are easy b527d3f1fd6cd590, normal b69c3f0bea2969dc, hard 1be6082a670887af, expert b8d267039f2c02ce, and at seed 202 easy ba8632570933cd14, normal 070312e982d89216, hard 3bbe9a9f37433c04, expert 0c6a15419c52e70a (these were measured on 82d82d1; if S-112 or S-113 changed nothing in the robot they must match).
- A scratch copy of the synced Studio with `LAB_READING_EXTRAS_ON = false` gives the pre-S-124 hashes for every Lab cell and for Power Plan W4-L5 Expert mode all, seeds 101 and 202 (4d3658c74181ba33 on 82d82d1).
- `pp_extras.mts` on the synced code reproduces section 4's Power Plan rows (W4-L5 Expert mode all, seeds 101 and 202: random plans win 14.3, Lab 100/95.5, extras 248 a battle, sha 5562d42046c13fde; W5-L2 Hard: random plans win 37.8, Lab 100/98.3, extras 284, sha 3abddc86bc3a9fd7; W8-L5 Expert: random plans win 9, Lab 100/100, extras 959, sha 3b8018d72342573e).
- Card slots: a quick script calling getGapExtra on a 7-wave level (`tools/lab-extras/schedule_check.mts`) gives W3-L5 orders before Waves 3, 5, 7; World 4 before 3, 4, 6, 7; W5-L1 before 3 to 7; W5-L2 scout, order, scout, order, scout before 3 to 7; World 6 to 8 scout and order taking turns before 2 to 7; nothing past Wave 7.
- After S-120 is synced, W3-L6 (World 3 boss) gets 3 orders and the 90-crystal Seal.
- The game files have no diff (git diff shows only sim.ts, readingExtras.ts, BUILD.md, docs/SESSION-LOG.md).

Where the change sits and why: sim.ts and one new file. Lab speed Batch B (S-112, S-113) touches labWorker.ts, labTypes.ts, PowerPlanPanel.tsx, BalanceLabScreen.tsx and new files powerPlanPool.ts and keepAwake.ts; it does not touch sim.ts, and S-111 (already synced) finished powerPlanRunner.ts. So the parts this prompt touches are the least likely to move.

---

## S-123: Keep the Level Report buttons on screen

Status: tested (passed Dec 7, Test 63, Studio c36f203)
Goes with: Test 60 problem 1 (Next is below the bottom edge at 1093 x 614 after a win)

Why: on a Chromebook at 125% zoom (1093 x 614) the win report is taller than the screen. The Mastery box pushes "Next" down, and the student has to scroll to find the only way forward. Looks only; no game numbers change.

PASTE INTO AI STUDIO:

```
Task S-123: keep the buttons on the Level Report always on screen. Do only this task.

Files to change: src/components/LevelReportOverlay.tsx, BUILD.md, docs/SESSION-LOG.md. Leave every other file alone: App.tsx, ResultsScreen.tsx, the battle engine, metrics.ts, all balance and data files, speech checking, Spanish supports and save data.

Today the Level Report screen is one scrolling area (the div with classes "relative z-10 flex h-full w-full flex-col items-center overflow-y-auto") that holds the header, the cards, the Mastery box and, last of all, the "Bottom Action Buttons" row. When the content is taller than the window the buttons scroll off the bottom.

1. Take the "Bottom Action Buttons" row out of the scrolling area and make it a footer that stays at the bottom of the screen. Put the header, the cards and the Mastery box in a scrolling area that fills the space above the footer ("min-h-0 flex-1 overflow-y-auto", keeping the existing padding and the "my-auto max-w-4xl" column). The footer is a solid bar: "shrink-0 border-t border-slate-700 bg-[#0b1020] px-4 py-3", with the buttons centered inside it ("flex flex-wrap items-center justify-center gap-3"). The outer wrapper that holds the scrolling area and the footer is a column that fills the screen ("relative z-10 flex h-full w-full flex-col").
2. Keep every button exactly as it is: same labels, order, icons, colors, sizes, sounds and click actions. Win: "Next". Loss: "Map" then "Play again". Remove only the old top padding on the row ("pt-1").
3. "Hide report" stays in the header at the top right. The frozen battlefield picture and the dark layer stay behind everything, as today. The solid footer sits on top of them.
4. Nothing else changes: no new text, no new colors, no change to what the cards show.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under Mr. Scott's decisions: "The Level Report's Next, Map and Play again buttons stay pinned at the bottom of the screen so they are always visible (S-123)."

Done when:
- At 1366 x 768 and at 1093 x 614, after a win with three weapons, "Next" is fully on screen without scrolling.
- At both sizes, after a loss with four weapons and a "Got past" card, "Map" and "Play again" are fully on screen without scrolling. The cards above them scroll if they are taller than the space.
- "Hide report" is still at the top right of the header and still works.
- The battlefield picture still shows behind the dark layer, and no text or button is cut off at the sides.
- The Tab key reaches "Hide report", the "Got past" rows and the footer buttons.
- Next, Map, Play again and Hide report still do what they did before.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Run `tools/studio-tests/s90_92_report.py 1366 768 a` and `... 1093 614 b`. All 46 checks must pass at both sizes, including `win_next_button_on_screen_without_scrolling` and `loss_map_and_play_again_on_screen`.
- Diff touches only LevelReportOverlay.tsx (the footer move), BUILD.md and the session log.

---

## S-122: Teacher can change the teacher code (three boxes, confirm by typing twice)

Status: tested (passed Dec 7, Test 63, Studio aba460f)
Goes with: docs/IT-PROPOSAL.md "Owed before Stage 1", item 2
Prewritten code: yes (tested on Studio 82d82d1, with S-121 applied first). Folder: `studio-code/S-122/` in this repo. Its README says what each file is and what Claude tested.

Why: the starting teacher code (`rift2026`) and the Builder code (`runner-build`) are both visible in the public repo. The game already has a small "Change teacher code" box, but it shows the current code on screen, saves on one entry, and asks for nothing first. This replaces it with a safer flow and closes the Builder code on any device where a teacher has chosen their own code. The code is stored only on that device and is never sent, logged or put in any note. This is not a security control against a determined student; it keeps students out of teacher tools in normal play. The prompt says so on screen, in plain words.

PASTE INTO AI STUDIO:

```
Task S-122: let the teacher change the teacher code safely, and close the Builder code once a custom code exists. Do only this task. Run it after S-121.

Claude has already written and tested the rules for this task against Studio commit 82d82d1 with S-121 applied. The rules are exact code. Copy them exactly from the folder studio-code/S-122/ in the GitHub repository jimmaoscott-lang/rift-runners (main branch). Do not retype them, reorder them or "improve" them. Read studio-code/S-122/README.md first. If a file is missing, or a FIND text in it does not match the current code, stop and tell Mr. Scott.

Files to change: src/lib/teacherCode.ts (a new file), src/components/SettingsModal.tsx (the Teacher Tools section only: the "Change teacher code" form at about lines 1356 to 1412, the unlock handler at about lines 1415 to 1440, and the state declared near line 126), BUILD.md, docs/SESSION-LOG.md. The line numbers are for the file after S-121.
Leave alone: src/lib/metrics.ts (keep DEFAULT_SETTINGS.teacherCode = 'rift2026', keep the saved-code check in loadProgress, keep BUILDER_CODE as it is), the Tap only mode toggle and every other Settings section, App.tsx teacher and builder state, speech code, word lists, balance, save data format. Do not add any network call, console log, URL parameter or note field that contains a teacher code.

1. The rules (new file src/lib/teacherCode.ts). Claude has written and tested this file. Copy it exactly, as a whole file, from studio-code/S-122/teacherCode.ts. Do not retype or reorder it. It exports:
   - STARTING_TEACHER_CODE ('rift2026');
   - checkTeacherCodeChange(savedCode, currentEntry, newEntry, newEntryAgain), which returns { ok: true, code } or { ok: false, message }. It checks in this order and returns the first problem only:
     a. Current code is not the saved code (settings.teacherCode || 'rift2026'): "The current code is not right."
     b. New code is not 4 to 20 letters or numbers (/^[A-Za-z0-9]{4,20}$/): "Use 4 to 20 letters or numbers. Capital letters count."
     c. New code equals the starting code rift2026: "That is the starting code, and it is public. Choose a different one."
     d. New code equals the current code: "That is the code you already use. Choose a new one."
     e. The two new entries differ: "The two new codes do not match. Type them again."
   - builderCodeAllowed(savedCode), true only while the saved teacher code is still the starting code (or empty);
   - unlockResult(savedCode, entry, builderCode), which says 'builder', 'teacher' or 'wrong' for what was typed in the unlock box;
   - usesStartingCode(savedCode), and the exact message texts.
   The file has no imports and never saves, sends, logs or shows a code.

2. The form (src/components/SettingsModal.tsx). Claude has written a tested starting point in studio-code/S-122/SettingsModal.tsx.edits.txt (6 edits). The look is yours: you may restyle the panel, spacing and colors to match the rest of Settings. The words and the behavior are fixed. The form's checks and the unlock decision must come from the functions in teacherCode.ts, not from new code in the form. Replace the existing "Change teacher code" form (shown only while Teacher Mode or Builder Mode is on) with this form. Title: "Teacher code". Three fields, all type="password", autoComplete="off", maxLength 20, no prefilled value:
   - Label "Current teacher code"
   - Label "New teacher code", placeholder "4 to 20 letters or numbers"
   - Label "Type the new code again"
   Under the fields a checkbox labelled "Show codes" switches all three to type="text" and back. It is off every time the form opens and after every save.
   Button: "Change code".
   Help line under the button (always visible): "Letters and numbers only, 4 to 20 characters. Capital letters count."

3. When the Change code button is pressed, call checkTeacherCodeChange and show the problem it returns, in red under the button (use the existing changeCodeMsg state). Do not clear any field on an error. If it returns ok: update('teacherCode', code); clear all three fields; set "Show codes" off; show in green: "Teacher code changed. It is saved on this device only. Rift Runners cannot show it to you again, so write it down and keep it somewhere safe." Play the same select sound the old form used. The teacher stays in Teacher Mode.

4. Starting-code reminder. While usesStartingCode(settings.teacherCode) is true and Teacher Mode or Builder Mode is on, show an amber line at the top of the Teacher code panel: "This device still uses the starting teacher code. It is published in the game's public source, so students could find it. Choose your own code below." It never blocks anything. Once a custom code is saved the line is gone.

5. Forgotten code note. Always visible at the bottom of the Teacher code panel, small grey text: "If you forget the code, there is no reset inside the game, so students cannot use one either. The only way back in is to clear this site's data in Chrome (Settings, Privacy and security, Site settings, View permissions and data stored across sites). That erases this device's saved progress and puts the starting code back. This lock keeps students out of teacher tools during normal play. It is not a security system."

6. Builder code. The unlock handler asks unlockResult(settings.teacherCode, codeInput, BUILDER_CODE) and acts on the answer: 'builder' enters Builder Mode as today, 'teacher' enters Teacher Mode as today, 'wrong' shows the normal wrong-code message "That code did not work." and does nothing else. So BUILDER_CODE opens Builder Mode only while the saved teacher code is still the starting code. When a custom teacher code is saved, typing BUILDER_CODE shows "That code did not work." Do not mention the Builder code anywhere on screen.

7. The unlock prompt itself is unchanged (label "Enter teacher code", Unlock and Cancel buttons, "That code did not work." on a wrong entry). The "Turn off" button still clears the form fields and messages. The three field values, "Show codes" and the message are also reset whenever Teacher Mode turns on or off.

8. Must keep working: unlocking with the starting code and with a custom code; Teacher Mode tools; Builder Mode with the starting code; a saved code that is not 4 to 20 letters or numbers still falls back to rift2026 (existing loadProgress check); the Teacher Note and Progress Note never contain the code; saved progress; Tap only mode toggle; Spanish supports.

9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry for S-122 that says the rules file was copied from studio-code/S-122/ and lists any place it did not fit. In BUILD.md, under Mr. Scott's decisions, add: "Teacher code: teachers change it in Settings, Teacher Tools, with the current code plus the new code typed twice. It is stored only on the device, never sent or shown again. There is no in-game reset; a forgotten code is recovered by clearing the site's data in Chrome, which also erases that device's progress and restores the starting code rift2026. The Builder code works only while the starting teacher code is in place. The lock keeps students out of teacher tools in normal play and is not a security control. (Mr. Scott and Claude, Dec 6, S-122)"

Done when:
- In Teacher Mode, Settings shows the "Teacher code" panel with three empty password boxes, the Show codes checkbox, the Change code button, the help line and the forgotten-code note. While the starting code is in use, the amber reminder shows.
- Each error message appears for its case in the order above: wrong current code; "abc" (too short); "rift2026" as the new code; the same code as the current one; two new codes that differ. Nothing is saved and no field is cleared on any error.
- A valid change shows the green message, clears the fields, keeps Teacher Mode on, and the amber reminder disappears.
- After a reload, the old code no longer unlocks Teacher Tools ("That code did not work.") and the new code does. The new code is still there after another reload (saved on the device).
- With a custom code saved, typing runner-build in the unlock box gives "That code did not work." With the starting code in use, runner-build still opens Builder Mode.
- Copy Teacher Note and Copy Progress Note do not contain either code. No network request is made when the code is changed.
- src/lib/teacherCode.ts is identical to studio-code/S-122/teacherCode.ts, and the form and the unlock handler call its functions.
- Lint and build pass; no console errors.
```

CLAUDE TESTS AFTER:
- Compare `src/lib/teacherCode.ts` with `studio-code/S-122/teacherCode.ts` (must be identical). Run `studio-code/S-122/teacher_code_rule_test.mts` against the Studio's copy (62 checks). Diff the Studio against `S-121.patch` then `S-122.patch`; any difference in the logic is a copy error.
- Playwright: run `studio-code/S-122/s122_check.py URL 1366 768` and again with `1093 614` (63 checks each: all five error cases and the success path, the three fields are password type and empty on open, "Show codes" toggles type, reload and unlock with the old and new code, runner-build before and after, the localStorage blob keeps `teacherCode` only as before, no code in the Progress Note or in any console message).
- Hook `fetch`, `XMLHttpRequest` and `sendBeacon` during the change: zero calls (the script does this). Console clean.
- Layout check: the form fits in the Settings panel at 1093 x 614 without clipping (the script checks the widths and that the button scrolls into view; Claude also looks at the screenshot).
- Mr. Scott by hand: change the code on a test device, then follow the forgotten-code note on a Chromebook and report whether the Chrome menu wording matches. Claude cannot open Chrome's own settings pages headless.

Batch order and sync: run S-121, then S-122, then sync to GitHub once (both are small, no art or audio).

---

## S-121: Stage 1 setting "Tap only mode (no microphone)"

Status: tested (passed Dec 7, Test 63, Studio aba460f)
Goes with: docs/IT-PROPOSAL.md "Owed before Stage 1", item 1 (and item 5, the live address check)
Prewritten code: yes (tested on Studio 82d82d1). Folder: `studio-code/S-121/` in this repo. Its README says what each file is and what Claude tested.

Why: for the district's first approval stage the game must work with no microphone at all and must contact only `jimmaoscott-lang.github.io`, `fonts.googleapis.com` and `fonts.gstatic.com`. Today the game asks the speech worker `/health` on every load, and offers a speak button whenever the worker or Chrome's own speech engine looks usable. This setting turns all of that off in one place, behind the teacher lock, saved on the device. Mr. Scott decided on Dec 6 that the default is OFF: the mic stays on as it is today, in line with the tutorial, and a teacher turns Tap only mode on per device if IT asks for no microphone. With the default OFF a fresh device still makes the one /health call, so the "three addresses only" rule holds on devices where the setting is turned on. Decisions list: docs/IT-STAGE1-CHECK.md

PASTE INTO AI STUDIO:

```
Task S-121: add a teacher-locked Stage 1 setting called "Tap only mode (no microphone)". When it is on, the game never shows a speak or mic button, never starts the microphone or the browser speech engine, and makes no network call to the speech worker (including /health) or to Azure. Reading by tapping must work fully. Do only this task.

Claude has already written and tested the code for this task against Studio commit 82d82d1. The logic is exact code. Copy it exactly from the folder studio-code/S-121/ in the GitHub repository jimmaoscott-lang/rift-runners (main branch). Do not retype it, reorder it or "improve" it. Read studio-code/S-121/README.md first. If a file is missing, or a FIND text in it does not match the current code, stop and tell Mr. Scott.

How the code files work: each file ending in .edits.txt is a list of edits for one file. Every edit gives a FIND text (it appears once in the file) and a REPLACE text. Apply the edits in order, keeping every space. studio-code/S-121/S-121.patch is the same change as one diff, for reference.

Files to change: src/lib/speech.ts, src/lib/metrics.ts, src/App.tsx, src/components/SettingsModal.tsx, src/components/RuneForgePanel.tsx, src/components/SpotlightTutorial.tsx, src/data/tutorial.ts, src/components/EllSupportModal.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: scoring and matching code in speech.ts (scoreAzureWord, voice profiles, word overrides, Spanish L1 mode, grace, calibration, WAV encoding), word lists, levels, balance, audio.ts, QuickVoiceCheckModal.tsx, ResultsScreen.tsx, TitleScreen.tsx, every Lab file, and the teacher code and Builder Mode logic.

1. Setting and default (src/lib/metrics.ts). Claude has written and tested this code. Copy it exactly from studio-code/S-121/metrics.ts.edits.txt (4 edits). Do not retype or reorder it.
   What it does, so you can check it: tapOnlyMode is a new boolean in GameSettings; DEFAULT_SETTINGS has tapOnlyMode: false; loadProgress sets mergedSettings.tapOnlyMode = mergedSettings.tapOnlyMode === true, so a device with no saved value, or with older saved settings, ends up OFF (the mic works exactly as today) and only an explicit true from the teacher turns it on, saved on the device; the readingSupports list used by the teacher notes gets "Tap only mode (no microphone)" when it is on. Nothing is sent anywhere.

2. One switch inside the speech object (src/lib/speech.ts, class SpeechVerifier). Claude has written and tested this code. Copy it exactly from studio-code/S-121/speech.ts.edits.txt (4 edits). Do not retype or reorder it.
   What it does, so you can check it: a private tapOnly flag that starts true as a safe start (no speech or health call can happen before App has read the saved setting; App sets the flag at startup), setTapOnly(on) and isTapOnly(); engine() returns 'off' first thing when the flag is set; initAzure() returns false before any fetch when the flag is set; ensureWarmPipeline() throws Error('Tap only mode') first thing so getUserMedia can never be reached (the listen code already treats a failure there as outcome 'down', no crash and no console error); setTapOnly(true) also stops any listening and releases the microphone stream at once; setTapOnly(false) changes nothing by itself. Nothing else in speech.ts changes.

3. Wire it to the saved setting (src/App.tsx). Claude has written and tested this code. Copy it exactly from studio-code/S-121/App.tsx.edits.txt (4 edits). Do not retype or reorder it.
   What it does, so you can check it: the startup effect reads the saved setting first. With tap only ON it calls setAzureStatus('off') and never calls initAzure, so a reload makes no speech request at all. With tap only OFF (the default) it calls initAzure at the same moment and in the same way as today, and the status starts as 'checking' as today, so startup looks and behaves exactly as before this change; a second effect reacts when the teacher changes the setting (ON: setTapOnly(true) and status 'off'; OFF: setTapOnly(false), status 'checking', then the same initAzure().then(...) as today), with no page reload either way; a late health answer is ignored if tap only was turned back on; the tutorial gets tapOnly={settings.tapOnlyMode === true}.

4. The toggle, behind the teacher lock (src/components/SettingsModal.tsx). Claude has written a tested starting point in studio-code/S-121/SettingsModal.tsx.edits.txt (5 edits). The look is yours: you may restyle the row, spacing and colors to match the rest of Settings. The words and the behavior are fixed:
   a. The whole "Voice Verification" section, including its heading, shows when Tap only mode is not on (the default, so students see it as today) OR teacherMode is true. A student on a device where a teacher turned Tap only mode on sees no Voice Verification section at all.
   b. When teacherMode is true, the first row inside the section is the toggle: title "Tap only mode (no microphone)", help line "On: no speak buttons, no microphone and no calls to the speech worker or Azure. Reading works by tapping. This is the setting for Stage 1 school approval.", and a button with aria-label "Tap only mode (no microphone)" whose text is "On" or "Off" (same look as the Spoken Runes button). It calls update('tapOnlyMode', !settings.tapOnlyMode). It reads "Off" on a device that has never been changed.
   c. When tapOnlyMode is true, show under the toggle (teachers only) this line and nothing else from the section: "Microphone settings are hidden while Tap only mode is on." (The section heading stays, and its small engine label reads "Tap Mode Only (no microphone)".) When it is false, the rest of the section shows exactly as today (Engine label, Speak First Tries, Spoken Runes, voice fit controls, Microphone & Nonsense Rune Tester).
   d. If the teacher turns it ON while a mic test is running, the test stops and its state is cleared so the test button does not stay on "listening". The tested code does this in two places: the toggle clears the test state, and runMicTest drops its result when tap only is on. The microphone itself is released by App through setTapOnly (step 3), so the toggle must not call speech.stop() on its own.

5. Rune Forge and tutorial text.
   a. src/components/RuneForgePanel.tsx: studio-code/S-121/RuneForgePanel.tsx.edits.txt (7 edits) is a tested starting point. canUseMic already turns false when engine() is 'off', which hides SAY IT, the M key, the voice fit chip, the "Mic trouble" offer and the Quick Voice Check. Keep that. Also, when settings.tapOnlyMode === true: (i) hide the small "Voice check: ... / Tap mode active" line under the word box completely, (ii) the starting feedback is "Read the word. Tap the sound that matches it, then press Forge.", (iii) the feedback at about line 680 is "Listen to the word, then tap Forge.", (iv) the feedback at about line 1247 is "Listen & Pick choices are open below." Use the existing text when tap only is off (the default). The tested code also clears leftover mic text and drops a late mic result if a teacher turns the setting on in the middle of a level. Keep that behavior.
   b. src/data/tutorial.ts: copy exactly from studio-code/S-121/tutorial.ts.edits.txt (2 edits). It adds optional fields tapOnlyEn and tapOnlyEs to the step type and sets them on step tut-06 only: tapOnlyEn 'Read the word. Tap the sound that matches it, then press Forge.' and tapOnlyEs 'Lee la palabra. Toca el sonido que coincide y luego presiona Forge.'. The existing en, es and audioId are untouched.
   c. src/components/SpotlightTutorial.tsx: copy exactly from studio-code/S-121/SpotlightTutorial.tsx.edits.txt (7 edits). New prop tapOnly: boolean. When tapOnly is true and the step has tapOnlyEn, the card shows tapOnlyEn (and tapOnlyEs in the Spanish caption) in place of en and es, and plays no narration for that step: no automatic narration, the "Hear this step again" button stays but does nothing for that step, and the small Spanish speaker button does nothing for that step. No text to speech is called for it, so no computer voice is used. All other steps are unchanged.

6. Spanish supports (src/components/EllSupportModal.tsx). studio-code/S-121/EllSupportModal.tsx.edits.txt (1 edit) is a tested starting point. Under the Spanish L1 Voice Fit description, when settings.tapOnlyMode === true, show a short grey line: "Needs the microphone, so it has no effect while Tap only mode is on." The toggle itself and its saved value stay as they are.

7. Must keep working when Tap only mode is OFF: the health check, SAY IT, Azure scoring, Chrome backup, Quick Voice Check, voice fits, the microphone tester, Spoken Runes, Speak First Tries, Spanish L1 Voice Fit and Spanish supports, the tutorial's original step 6 text and clip. Must keep working in both states: Listen and Pick, Forge, Hear the word, saved progress, teacher unlock, the Teacher Note. The game must start and play with no console errors in both states.

8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry for S-121 that says the code was copied from studio-code/S-121/ and lists any place it did not fit. In BUILD.md, under Mr. Scott's decisions, add: "Stage 1 (school IT approval): 'Tap only mode (no microphone)' is a teacher-locked setting, OFF by default; a teacher turns it on for Stage 1 school approval or if IT asks for no microphone. It is saved on the device. When on, the game shows no speak or mic button, never starts the microphone or Chrome's speech engine, and makes no call to the speech worker (including /health) or Azure. Only jimmaoscott-lang.github.io, fonts.googleapis.com and fonts.gstatic.com are contacted. With it off, the mic works as before, including the one /health call on load. Tutorial step 6 has no narration while it is on, until a Leda clip is recorded. (Mr. Scott and Claude, Dec 6, S-121)"

Done when:
- A fresh browser (no saved data) behaves exactly as before this change: one /health request to the speech worker on load at the same time as before, the title and Settings voice labels as before (no flash of different text), the Voice Verification section in Settings, SAY IT in the Rune Forge, and tutorial step 6 with its original text and clip.
- Teacher Tools (code rift2026) shows the toggle "Tap only mode (no microphone)" set to Off. Turning it On, with no page reload, hides the Voice Verification section (the teacher sees the note "Microphone settings are hidden while Tap only mode is on."), removes SAY IT and the "Voice check" line, and stops any open microphone stream. Turning it Off again makes one /health request and, when the worker answers, brings everything back, again with no reload.
- With the setting On and saved: after a reload the game makes no request to rift-runners-speech.jimmaoscott.workers.dev or any Azure address, ever, including on the title screen. Only the game's own address, fonts.googleapis.com and fonts.gstatic.com appear.
- In that state: no SAY IT button in the Rune Forge, no "Voice check" line, no mic text on the title screen, in Settings (the Voice Verification section is not there for a student) or in the level. The M key does nothing. (The title screen's own small "Voice Verification: Tap Mode Ready" label stays; it is not mic text.)
- In that state, reading works in Level 1 by tapping a sound and pressing Forge; the tutorial step 6 shows "Read the word. Tap the sound that matches it, then press Forge." with no voice and no computer voice.
- The choice is still there after a reload (saved on the device). A save made before this update (no tapOnlyMode value) loads as Off.
- With the setting Off, speech checking, voice fits, Spanish supports and the microphone tester behave exactly as before this change.
- The code in studio-code/S-121/ was copied exactly: the diff of src/lib/speech.ts touches only the four places in speech.ts.edits.txt, and the scoring code above class SpeechVerifier is unchanged.
- Lint and build pass; no console errors in either state.
```

CLAUDE TESTS AFTER:
- Run `tools/studio-tests/stage1_network_check.py URL --expect-mic` (fresh browser, default setting: the /health call and SAY IT are there, as before) and `--expect-tap-only` (turns the setting On through the teacher lock, reloads in the same browser, and counts only the reloaded page). Expect PASS on both. Confirm the host table has only the three Stage 1 hosts in the tap only run.
- Run `tools/studio-tests/s121_default_compare.py NEW_URL OLD_URL` against a build of the commit before S-121: with the default, the /health request timing and the title label sequence must match the old build.
- Run `studio-code/S-121/s121_check.py URL 1366 768` and again with `1093 614` (41 checks each: default state, hooks on `getUserMedia` and `SpeechRecognition`, On and Off with no reload, a saved On with zero speech requests after reload, old save loads Off, tutorial step 6, Level 1 by tapping, console). Run `s121_speech_unit.mts` on the Studio's `speech.ts`.
- Diff the Studio against `studio-code/S-121/S-121.patch` (same change, applied on 82d82d1). Any difference in the logic files (metrics, speech, App effects, tutorial) is a copy error. `engine()` and `initAzure()` have the tapOnly guard before any fetch; `getUserMedia` and `rec.start()` are unreachable when the flag is set; scoring code in `speech.ts` is untouched.
- With the setting Off, replay `mic_replay.mts`, `s103_table.mts` and `s117_long_closed.mts` on the Studio's `speech.ts` and on the unpatched one: output must be identical.
- Teacher Note and the Settings Progress Note list "Tap only mode (no microphone)" while it is on, and not while it is off.
- Mr. Scott by hand: on his own device confirm nothing changed (SAY IT and the mic test work), turn the setting On and confirm SAY IT and the mic test disappear, then on a school-like Chromebook with the setting On confirm a fresh load shows no speak button. Headless cannot hear audio or use a real microphone.

---

## S-120: Stormspire Keep words, clips and level (World 3 boss level, all four silent e vowels)

Status: tested (passed Dec 7, Test 63, Studio c36f203). Mr. Scott marked fraf, daf and jaze wrong by ear; re-recorded in S-126
Prewritten code: yes (tested on Studio 82d82d1). Code folder: studio-code/S-120/ (README.md explains each file).
Level name: Stormspire Keep (Mr. Scott confirmed Dec 6). The 115 sound spellings are already in docs/word-ipa.json.
Goes with: CHECKLIST "W3 boss level"; docs/WORD-PLAN.md "W3-BOSS"; DESIGN.md "World 3 boss". Sync now. Run S-119 first (its code is in studio-code/S-119/).

Why: the word list for the World 3 boss level. Claude chose and checked it (tools/studio-tests/w3boss_list.py: 0 flags in word_check.py, planned-level mode, choices included; check_decodable.py --plan 0 flags). It is the silent e capstone: every word is a_e, i_e, o_e or u_e, mixed together, with the blends and digraphs from Worlds 2 and 3 inside the words (brave, flame, stone, shape, chose, throne and so on). The four locks are a_e, i_e, o_e and u_e, and the level has 61 real words and 23 runes. No new pattern, no new rule card, no new sound clip and no new rule clip are needed: the game already has all of them. 115 new word clips are needed (27 words, 19 choices, 23 runes, 46 rune choices); 34 of the 61 real words already have clips, because they appear in World 3 Levels 1 to 5 or as tap choices. Each tap choice is a near miss. Most real words have a short-vowel partner as their first choice (hope: hop), so the short-versus-long contrast is heard again. Five words (chose, vote, broke, brave, blaze) use the Spanish swap tap sets instead (vote: bote, vite), the same way World 3 Level 4 used its swap sets. There are no heart words in this list; the World 3 heart words are saved for the Rift Seal and scout reports. The level borrows the Silver Crown map, waves and creatures for now so the words can be heard and played. The Flamethrower, a boss creature, the boss map, battle orders and the Rift Seal come in later prompts, after the Power Plan, and before any student reaches this level.
The words, level and wiring are data with no graphics, so Claude has written and tested that code already (it builds, the word dump matches the list word for word, and Levels W3-L1 to W3-L5 and every Lab plan are unchanged). AI Studio copies it exactly and makes the 115 audio clips.

PASTE INTO AI STUDIO:

```
Task S-120: add World 3 Level 6, "Stormspire Keep", the World 3 boss level, with the silent e vowels a_e, i_e, o_e and u_e. Do only this task. S-119 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Prewritten code: Claude has written and tested the code for steps 1 and 3. Copy it exactly from the folder studio-code/S-120/ in jimmaoscott-lang/rift-runners (main branch), file by file as each step says. Do not retype or reorder it. If a file is missing or does not fit the current code, stop and tell Mr. Scott.
Leave alone: src/lib/speech.ts, src/lib/audio.ts, src/components/ (all of it), src/data/placement.ts, src/balance/ (including src/balance/planned/), the battle engine, every other level, defenders and creatures (add no Flamethrower and no boss creature), maps, battle orders, the Rift Seal, costs, difficulty settings, save data, Builder Mode and public/assets/audio/ui/.

1. Words. Claude has written and tested this code. Copy it exactly from studio-code/S-120/w3l6-words.ts in jimmaoscott-lang/rift-runners (main branch). Do not retype or reorder it. If the file is missing or does not fit the current code, stop and tell Mr. Scott. The file holds the two arrays W3_L6_REAL_WORDS and W3_L6_RUNES; studio-code/S-120/w3l6-wiring.txt says where it goes (step 3). The table below is the human-readable record of the same words. The file is the source if they ever differ. Each entry has: word, pattern, tiles, targetTileIdx, options, es. Each row below reads: word, pattern, tiles, targetTileIdx, [two tap choices], Spanish, and in brackets cognate (set cognate: true) or vowelSound 'u_e_oo' (set vowelSound to that value). All real words and runes use the pattern shown, which is also the lock. A word that has a start blend (brave, flame, stone and the like) is still an a_e, i_e, o_e or u_e word; its blend has no lock of its own. throne is an o_e word here (its tiles are thr, o, n, e and its target tile is the o).
   make    a_e   [m,a,k,e]              1 [mike, mad]  hacer
   made    a_e   [m,a,d,e]              1 [mad, mud]  hizo
   take    a_e   [t,a,k,e]              1 [tap, tame]  tomar o llevar
   same    a_e   [s,a,m,e]              1 [sad, safe]  mismo o igual
   state   a_e   [st,a,t,e]             1 [stag, stage]  estado   (cognate)
   game    a_e   [g,a,m,e]              1 [gum, gem]  juego
   name    a_e   [n,a,m,e]              1 [nine, nap]  nombre
   late    a_e   [l,a,t,e]              1 [let, lot]  tarde
   gave    a_e   [g,a,v,e]              1 [gab, gate]  dio
   date    a_e   [d,a,t,e]              1 [dam, dime]  fecha
   trade   a_e   [tr,a,d,e]             1 [trap, trail]  cambiar o intercambio
   safe    a_e   [s,a,f,e]              1 [sag, save]  seguro
   base    a_e   [b,a,s,e]              1 [bat, bake]  base   (cognate)
   lake    a_e   [l,a,k,e]              1 [like, lock]  lago
   scale   a_e   [sc,a,l,e]             1 [scab, scrape]  escala o escama
   grade   a_e   [gr,a,d,e]             1 [grab, gate]  grado o calificación   (cognate)
   wave    a_e   [w,a,v,e]              1 [wag, wade]  ola o saludar con la mano
   frame   a_e   [fr,a,m,e]             1 [fram, flame]  marco
   plate   a_e   [pl,a,t,e]             1 [plan, place]  plato   (cognate)
   brave   a_e   [br,a,v,e]             1 [vrave, brive]  valiente
   flame   a_e   [fl,a,m,e]             1 [flap, blame]  llama
   crane   a_e   [cr,a,n,e]             1 [can, crave]  grúa
   skate   a_e   [sk,a,t,e]             1 [skip, state]  patinar o patín
   blaze   a_e   [bl,a,z,e]             1 [vlaze, blize]  llamarada o incendio
   shape   a_e   [sh,a,p,e]             1 [shop, shade]  forma
   time    i_e   [t,i,m,e]              1 [tame, tin]  tiempo
   life    i_e   [l,i,f,e]              1 [lift, like]  vida
   side    i_e   [s,i,d,e]              1 [sit, sad]  lado
   line    i_e   [l,i,n,e]              1 [lane, lip]  línea   (cognate)
   five    i_e   [f,i,v,e]              1 [fib, fire]  cinco
   fine    i_e   [f,i,n,e]              1 [fin, fan]  bien o fino
   drive   i_e   [dr,i,v,e]             1 [drip, dive]  conducir
   size    i_e   [s,i,z,e]              1 [sit, side]  tamaño
   wide    i_e   [w,i,d,e]              1 [win, wipe]  ancho
   ride    i_e   [r,i,d,e]              1 [rid, red]  montar
   prime   i_e   [pr,i,m,e]             1 [prim, price]  principal o primero   (cognate)
   rise    i_e   [r,i,s,e]              1 [rid, ride]  subir o levantarse
   smile   i_e   [sm,i,l,e]             1 [smell, mile]  sonreír o sonrisa
   prize   i_e   [pr,i,z,e]             1 [print, price]  premio
   slide   i_e   [sl,i,d,e]             1 [slit, slice]  deslizar o resbalar
   tribe   i_e   [tr,i,b,e]             1 [trip, tide]  tribu   (cognate)
   home    o_e   [h,o,m,e]              1 [hum, hike]  casa
   hope    o_e   [h,o,p,e]              1 [hop, hate]  esperanza
   vote    o_e   [v,o,t,e]              1 [bote, vite]  votar   (cognate)
   code    o_e   [c,o,d,e]              1 [cod, cake]  código   (cognate)
   note    o_e   [n,o,t,e]              1 [not, nine]  nota   (cognate)
   broke   o_e   [br,o,k,e]             1 [vroke, brike]  se rompió o sin dinero
   rose    o_e   [r,o,s,e]              1 [rob, rope]  rosa   (cognate)
   stone   o_e   [st,o,n,e]             1 [stun, stem]  piedra
   zone    o_e   [z,o,n,e]              1 [zip, zap]  zona   (cognate)
   smoke   o_e   [sm,o,k,e]             1 [smog, smile]  humo
   spoke   o_e   [sp,o,k,e]             1 [spun, spin]  habló
   chose   o_e   [ch,o,s,e]             1 [shose, chise]  eligió
   globe   o_e   [gl,o,b,e]             1 [glob, glove]  globo terráqueo   (cognate)
   throne  o_e   [thr,o,n,e]            1 [thorn, throw]  trono
   stove   o_e   [st,o,v,e]             1 [stop, stone]  estufa
   use     u_e   [u,s,e]                0 [up, yes]  usar   (cognate)
   rule    u_e   [r,u,l,e]              1 [role, rail]  regla   (vowelSound 'u_e_oo')
   tune    u_e   [t,u,n,e]              1 [tone, tan]  melodía   (vowelSound 'u_e_oo')
   cube    u_e   [c,u,b,e]              1 [cub, cab]  cubo   (cognate)
   cute    u_e   [c,u,t,e]              1 [cut, cat]  lindo

   frafe   a_e   [fr,a,f,e]             1 [frife, fraf]
   dafe    a_e   [d,a,f,e]              1 [dife, daf]
   clale   a_e   [cl,a,l,e]             1 [clile, clal]
   snade   a_e   [sn,a,d,e]             1 [snide, snad]
   prane   a_e   [pr,a,n,e]             1 [prine, pran]
   spame   a_e   [sp,a,m,e]             1 [speme, spam]
   smipe   i_e   [sm,i,p,e]             1 [smape, smip]
   plipe   i_e   [pl,i,p,e]             1 [plape, plip]
   sife    i_e   [s,i,f,e]              1 [sofe, sif]
   spime   i_e   [sp,i,m,e]             1 [spome, spim]
   nibe    i_e   [n,i,b,e]              1 [nabe, nib]
   crife   i_e   [cr,i,f,e]             1 [crafe, crif]
   bofe    o_e   [b,o,f,e]              1 [bafe, bof]
   drode   o_e   [dr,o,d,e]             1 [drade, drod]
   plone   o_e   [pl,o,n,e]             1 [plune, plon]
   snofe   o_e   [sn,o,f,e]             1 [snafe, snof]
   snote   o_e   [sn,o,t,e]             1 [snate, snop]
   joze    o_e   [j,o,z,e]              1 [jaze, joz]
   fluze   u_e   [fl,u,z,e]             1 [flaze, fluz]   (vowelSound 'u_e_oo')
   trute   u_e   [tr,u,t,e]             1 [trate, trut]   (vowelSound 'u_e_oo')
   lufe    u_e   [l,u,f,e]              1 [lafe, luf]   (vowelSound 'u_e_oo')
   mume    u_e   [m,u,m,e]              1 [mame, mum]
   sluze   u_e   [sl,u,z,e]             1 [slaze, sluz]   (vowelSound 'u_e_oo')
   Runes are kind 'rune' with azureRef set to the rune itself, same row shape without Spanish. The four runes marked vowelSound 'u_e_oo' (fluze, trute, lufe, sluze) say oo as in rule; mume says yoo as in cube.
   Do not add, drop or swap any word, rune or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.
   The 29 real words that also appear in World 3 Levels 1 to 5 (make, made, game, name, late, lake, time, line, ride, home, hope, code, note, stone, zone, spoke, use, rule, tune, cube, cute, drive, smile, globe, brave, flame, throne, vote, chose) are new entries in this level. Eight differ from the earlier entry on purpose: brave, vote and chose use the swap tap sets, and flame, drive, smile, globe, brave and throne have a_e, i_e or o_e as their pattern and target tile 1 (their earlier entries used a blend pattern). The other 21 are exact copies of their earlier entries. Do not edit the earlier levels' entries.
   Spanish. Claude has written and tested this code. Copy it exactly from studio-code/S-120/w3l6-spanish.ts (Part A: the 32 word entries for src/data/ellSpanish.ts, Part B: the three Spanish cutscene lines; the file says where each goes). Do not retype or reorder it. If the file is missing or does not fit the current code, stop and tell Mr. Scott. The 32 words that get entries are: take, same, state, gave, date, trade, safe, base, scale, grade, wave, frame, plate, crane, skate, blaze, shape, life, side, five, fine, size, wide, prime, rise, prize, slide, tribe, broke, rose, smoke, stove.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all 115 there). If any of the 115 is missing from that file, stop and tell Mr. Scott. Make them in batches of about 40 per TTS request (BUILD.md section 5, TTS quota hygiene). The list:
   Words (27): same, gave, date, trade, safe, base, scale, grade, wave, frame, crane, skate, blaze, shape, life, side, five, fine, size, wide, prime, rise, tribe, broke, rose, smoke, stove.
   Choices (19): scab, wag, wade, fram, vrave, brive, skip, vlaze, blize, shade, wipe, trip, tide, bote, vite, vroke, brike, shose, chise.
   Runes (23): frafe, dafe, clale, snade, prane, spame, smipe, plipe, sife, spime, nibe, crife, bofe, drode, plone, snofe, snote, joze, fluze, trute, lufe, mume, sluze.
   Rune choices (46): frife, fraf, dife, daf, clile, clal, snide, snad, prine, pran, speme, spam, smape, smip, plape, plip, sofe, sif, spome, spim, nabe, nib, crafe, crif, bafe, bof, drade, drod, plune, plon, snafe, snof, snate, snop, jaze, joz, flaze, fluz, trate, trut, lafe, luf, mame, mum, slaze, sluz.
   No new sound clips and no new rule clips are needed. Every tile this level uses already has a snd: clip, and the silent e card clips (rule.magice.v1 and rule.magice.uoo.v1) already exist.
   Keep every existing clip exactly as it is (take, state, prize, plate, slide and all earlier words already have clips).
   Watch these:
   - Long vowels. Every silent e word says its long vowel: a_e /eɪ/ (take, same, wave), i_e /aɪ/ (life, side, tribe), o_e /oʊ/ (broke, rose, stove). The short-vowel choices say the short one: tap, sad, stag, gab, dam, sag, bat, scab, grab, wag, plan, can, skip, shop, lift, sit, fib, fin, win, rid, prim, print, slit, trip, hop, rob, stop, smog.
   - j says the j of "jump" (/dʒ/), never a y sound. The rune joze and the rune choices jaze and joz start like "joke" and "jazz". (An earlier clip, juff, was recorded as "yuff".)
   - Short a is the vowel of "cat" (/æ/), never the vowel of "hot". (An earlier clip, shash, was recorded as "shosh".) This matters for the short-a choices: tap, sad, stag, gab, dam, sag, bat, scab, grab, wag, plan, can, fraf, daf, clal, snad, pran, spam.
   - z, not s. rise, rose, size, prize, blaze, chose, use and the runes joze, fluze and sluze end in a z sound. use is /juz/, the word for putting something to work. base, same, safe and the rune sife do not.
   - u_e. cube, cute, use and the rune mume start with yoo (/juː/). rule, tune and the runes fluze, trute, lufe and sluze say plain oo (/uː/).
   - Spanish swap choices. shose is /ʃoʊz/ (sh), chise is /tʃaɪz/ (ch). bote is /boʊt/, vite /vaɪt/, vroke /vɹoʊk/, brike /bɹaɪk/, vrave /vɹeɪv/, brive /bɹaɪv/, vlaze /vleɪz/, blize /blaɪz/. Say the b and the v clearly as different sounds.
   - Rune choices. The long-vowel ones (frife, dife, clile, snide, prine, speme, spome, smape, plape, sofe, nabe, crafe, bafe, drade, plune, snafe, snate, jaze, flaze, trate, lafe, mame, slaze) say the long vowel; speme is /spiːm/ and plune is /pluːn/. The short ones (fraf, daf, clal, snad, pran, spam, smip, plip, sif, spim, nib, crif, bof, drod, plon, snof, snop, joz, fluz, trut, luf, mum, sluz) say the short vowel. Every short o says the short o of top (/ɑ/).
   - Blends have no vowel between the letters: frame is /fɹeɪm/, scale /skeɪl/, skate /skeɪt/, plate /pleɪt/, crane /kɹeɪn/, and the runes snade, clale, plipe, smipe, snofe, drode and sluze the same way.

3. Level and wiring. Claude has written and tested this code. Copy it exactly from studio-code/S-120/w3l6-level.ts (W3_L6_CUTSCENES and W3_LEVEL6) and follow studio-code/S-120/w3l6-wiring.txt (the exact old and new text for the LevelId type, W3_LEVEL5.nextLevelId, LEVELS, LEVEL_ORDER, WORLDS.w3.levelIds and MAP_URLS in src/game/sprites.ts). Do not retype or reorder it. If a file is missing or does not fit the current code, stop and tell Mr. Scott. For the record, this is what the code does (the files are the source if they ever differ):
   W3_LEVEL6 copies W3_LEVEL5 and changes only: id 'w3-l6', num 6, name 'Stormspire Keep', headline 'Hold Stormspire Keep', description 'Storm clouds ring a keep at the top of the Silver Spires. Hold the keep while you read every silent e long vowel, with all the blends and endings you have learned.', wordsSummary 'silent e long vowels (a_e, i_e, o_e, u_e) with the blends and digraphs from Worlds 2 and 3, plus runes', rewardSummary 'Stormspire Keep sealed', nextLevelId undefined, vowels ['a_e', 'i_e', 'o_e', 'u_e'], runeRate 0.30, realWords W3_L6_REAL_WORDS, runes W3_L6_RUNES, cutscenes W3_L6_CUTSCENES.
   It keeps the W3-L5 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them. Add no new creature or defender in this task.
   Cutscenes reuse W3-L5's images. No new images, no narration audio. Text only, one beat each, with the beat ids w3-l06-open-v1-1, w3-l06-vic-v1-1 and w3-l06-def-v1-1:
     opening: "Stormspire Keep. Read every silent e word to hold the keep."
     victory: "Stormspire Keep is sealed. The Silver Spires are yours."
     defeat: "The rift creatures stormed the keep. Regroup and try again."
   The cutscene screen titles in the file are "Stormspire Keep", "Stormspire Keep Sealed" and "Keep Breached" (subtitles "World 3 · Level 6 Opening", "Victory" and "Defeat").
   Spanish for those three lines (in w3l6-spanish.ts Part B, under the same ids, as the W3-L5 lines are):
     "La Fortaleza de la Aguja Tormentosa. Lee cada palabra con e muda para defender la fortaleza."
     "La Fortaleza de la Aguja Tormentosa está sellada. Las Agujas de Plata son tuyas."
     "Las criaturas del rift asaltaron la fortaleza. Reagrúpate e inténtalo de nuevo."
   The wiring file sets W3_LEVEL5.nextLevelId to 'w3-l6', adds 'w3-l6' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds (WORLDS.w3.subtitle stays as it is), and sets MAP_URLS 'w3-l6' to the same map image as 'w3-l5'. Do not touch the Power Plan files in src/balance/planned/. They only use the id w3-l6 as a marker in their timeline (where the Flamethrower and two creatures first appear); the Power Plan level list starts at w4-l1, so a real w3-l6 does not clash with it.
   W3-L6 opens on the world map only after W3-L5 is won, like every other level.

4. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab (it may list w3-l6 as a new built level, which is fine), Teacher Mode and Builder Mode. World 3 Levels 1 to 5 play exactly as before. The Balance Lab and its golden plans must not change for any other level.

5. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the 61 real words and 23 runes, plus these swaps that must miss: tap for take, sad for same, lift for life, sit for side, fib for five, fin for fine, win for wide, rid for rise, prim for prime, print for prize, slit for slide, trip for tribe, hop for hope, rob for rose, stop for stove, smog for smoke, shop for shape, scab for scale, grab for grade, plan for plate, skip for skate, can for crane, wag for wave, bat for base, dam for date, gab for gave, sag for safe, stag for state, trap for trade, cod for code, not for note, up for use, cub for cube, cut for cute. Also report (do not fail on) these swaps: bote for vote, vroke for broke, vrave for brave, vlaze for blaze and shose for chose in plain mode (they should miss) and in Spanish mode (b and v count as the same there by design, so bote may pass). Report any word or rune that fails when read correctly, and any short-vowel swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list (set noSpeak: true), as for rupe and baf (BUILD.md decisions, Nov 29); if one of fluze, trute, lufe or sluze needs that, say so in the session log.

6. Run npm run check:audio (0 problem clips), npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-120: Stormspire Keep (W3-L6, the World 3 boss level) added: 61 real words, 23 runes, 115 clips." Update docs/DESIGN.md with the new level row (locks a_e, i_e, o_e, u_e; no new pattern). Add to Mr. Scott's decisions list in BUILD.md: "World 3 Level 6 (Stormspire Keep), the World 3 boss level, locks a_e, i_e, o_e and u_e with 61 real words and 23 runes. Its word list is Claude's and must not change without Claude. It borrows the Silver Crown map and waves until its own are built. The Flamethrower, a boss creature, battle orders and the Rift Seal come later. Mr. Scott confirmed the name (Dec 6). (Claude, Dec 6, S-120)"

7. Sync now (this prompt adds audio). The word sprite grows by about 0.9 MB and the manifest by a few KB, so the sync stays well under 15 MB and 150 files.
```

Done when (Mr. Scott checks):
1. Teacher Mode, Unlock All Levels. Stormspire Keep shows as the sixth card in World 3 with the Boss label, after The Silver Crown.
2. In the level, the Forge shows four locks: a_e, i_e, o_e and u_e.
3. Tap the speaker on take, rose, use, rule, throne and the runes fluze and mume. rose ends in a z sound. use starts with yoo, rule has plain oo, fluze has plain oo and mume has yoo.
4. Tap the tiles of rose: r, long o, z. Press Slow on brave and on scale: the blend sounds run together with no vowel between the letters.
5. Miss "make" on purpose: the hint says "Look at the silent e", and the card shows the silent e rule with key word cake. Miss "rule": the card shows the oo rule.
6. Spanish on: words show their Spanish meaning and the rule card shows the Spanish tip. A tap choice set for vote shows bote and vite.
7. Synced to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio, and the code files match studio-code/S-120/ exactly (compare with studio-code/S-120/S-120.patch). Studio dump, then tools/studio-tests/s_boss_compare.py: the built w3-l6 matches tools/studio-tests/w3boss_list.py word for word (tiles, tap choices, Spanish, vowelSound, cognate), 0 problems; word_check.py (w3boss_list.py reads the dump): 0 flags.
- Re-run tools/studio-tests/golden_plans.ts check with golden_82d82d1.json: 0 plans moved.
- Every word, choice and rune has a clip; 115 new clips; 0 new sounds; check:audio passes; the 32 new Spanish entries and the three Spanish cutscene lines are present.
- Play W3-L6 at 1366 x 768 and 1093 x 614 (s102_soundkeys.py with level 6): lock bar shows four locks with no overlap; clip keys for the 14 words in S-119 plus fluze, mume, flame, shape, skate and blaze match; a miss shows the silent e hint and the right card (a_e or u_e_oo); the title screen shows six cards in World 3 with Boss on the sixth (it reads "Boss · All 4"; no card label is cut off at 1093 wide). W3-L1 to W3-L5 unchanged.
- Read the benchmark from the session log; write fix prompts for any correct reading that fails (tap-only runes) or any short-vowel swap that passes.
- Claude already ran every one of these checks on the prewritten code before any clips existed (see studio-code/S-120/README.md); the only open item then was the 115 missing clips. After the clips are in, s_boss_compare.py should show 0 problems.
- Next prompts after the Power Plan: boss map, Flamethrower, boss creature, then waves and balance on the robot. The Rift Seal and battle orders wait for the Lab rule.

---

## S-119: Silent e miss hint, the z sound in use, rose, rise and chose, and the Boss label

Status: tested (passed Dec 7, Test 63, Studio c36f203)
Prewritten code: yes (tested on Studio 82d82d1). Code folder: studio-code/S-119/ (README.md explains each file).
Goes with: CHECKLIST "W3 boss level"; docs/WORD-PLAN.md "W3-BOSS"; S-120 comes right after. Code only; can run any time.

Why: the World 3 boss level locks a_e, i_e, o_e and u_e again. The game already teaches all four (World 3 Levels 1 to 3 shipped them), so this prompt is small. Claude read the code and ran the game's own tileSoundKey function on all 61 words and 23 runes of the boss list. Nearly everything is right: every tile sound resolves, every sound clip exists, the rule cards, speech floors, Voice Check profiles and Spanish tips are all in place. Three things are wrong today:
1. After a miss on a silent e word, the Forge hint reads 'Look at the "a_e" sound, then try again.' That shows a student the game's inside name. The boss level is all silent e, so every miss would show it.
2. The s tile in use, fuse, these and chose plays the sound of s (/s/). Those words say z. The boss level adds rise and rose, which have the same problem. A student who taps the s in rose hears "s" and then hears "rose" read with a z.
3. The title screen shows "Boss" on any level numbered 5, so The Silver Crown shows "Boss · All 4" today, and a sixth level in World 3 would drop to a second row.

What already works (Claude read each of these in the code; do not change them):
- Sound Rule card for a_e, i_e and o_e: rule line "When a silent e sits at the end, it makes the vowel say its long name." (clip rule.magice.v1), a tile "a_e" (or i_e, o_e) with /ā/ (/ī/, /ō/) that plays snd:a_e (snd:i_e, snd:o_e), key word cake (bike, home) with the vowel and the final e lit, then the word's own tiles, then the word.
- Sound Rule card for u_e: the same line, a tile "u_e" with /ū/ playing snd:u_e (yoo), key word cube. For rule, tune and the four oo runes (vowelSound 'u_e_oo'): the line "With a silent e at the end, u can also say oo, like in rule." (clip rule.magice.uoo.v1), tile "u_e" with /oo/ playing snd:u_e_oo, key word rule.
- Tile taps, Slow blend and the card tiles use tileSoundKey. Silent e words (pattern a_e, i_e, o_e or u_e): the vowel tile and the final e both play the long vowel (snd:a_e and so on, or snd:u_e_oo when the word sets vowelSound 'u_e_oo'); Slow blend skips the silent e; every other tile plays its own sound; start blend tiles (br, cr, dr, tr, pr, gl, pl, sl, sm, sn, sp, st, sk, sc, fl, fr, gr, bl, cl, thr) play their blend clip.
- Speech: a_e, i_e, o_e and u_e have their own floors and forbidden swaps in DEFAULT_PATTERN_FLOOR, every start blend above has its own floor, and Voice Check and the Spanish tip exist for all four patterns. Do not touch them.

Claude has already written and tested the code for all three (lint, build, the 12 clip key lines, a before and after check of every word in the game, the title screen at both screen sizes). AI Studio copies items 1 and 2 exactly. Item 3 is on screen, so it is a tested suggestion and AI Studio may adjust the look.

PASTE INTO AI STUDIO:

```
Task S-119: get the game ready for the World 3 boss level. Code only. Do only this task. Three small changes.

Files to change: src/components/RuneForgePanel.tsx (the function hintSoundPhrase only), src/lib/audio.ts (the function tileSoundKey and one new constant only), src/components/TitleScreen.tsx (the level card label, the level name text size and the card grid only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/speech.ts, the Sound Rule card (SoundRuleModal.tsx), rule clips, audio files, Spanish tips, Voice Check, the battle engine, src/balance/, src/data/placement.ts, save data, every existing pattern rule.

Prewritten code: Claude has written and tested the code for items 1 and 2, and a tested suggestion for item 3. Copy items 1 and 2 exactly from the folder studio-code/S-119/ in jimmaoscott-lang/rift-runners (main branch). Do not retype or reorder them. If a file is missing or does not fit the current code, stop and tell Mr. Scott.

1. Silent e miss hint. Copy studio-code/S-119/RuneForgePanel-hintSoundPhrase.ts into src/components/RuneForgePanel.tsx: it replaces the whole function hintSoundPhrase. Only one line is new, placed before the last return:
   if (/^[aeiou]_e$/.test(pat) || pat === 'u_e_oo') return 'silent e';
   The tap-mode hint then reads "Look at the silent e, then try again." and the speak-mode hint reads "Let's check the silent e, then read it again." Every other pattern's hint stays exactly as it is (soft c, soft g, long vowel, floss and the end blends keep S-104 and S-115 wording).

2. The s before a final silent e. Words where that s says z: use, fuse, these, chose, rise, rose. Copy studio-code/S-119/audio-tileSoundKey.ts into src/lib/audio.ts, exactly as that file says: Part 1 adds the constant VOICED_S_E_WORDS (a Set of those six words) above normalizeTileSound, and Part 2 replaces the whole function tileSoundKey. In the function, the only new code is a check in the existing first rule (pattern a_e, i_e, o_e, u_e or e_e): for a tile that is neither the target nor the silent e, if rawTile === 's' and idx === tiles.length - 2 and VOICED_S_E_WORDS has tiles.join('').toLowerCase(), return 'z'. Nothing else in tileSoundKey changes. The clip snd:z already exists. This fixes Slow blend, the Forge tile taps and the Sound Rule card tiles at once, because all three call tileSoundKey.
   Words like base and case keep the s sound. Expected clip keys, which the tests will check (the silent e is skipped by Slow blend; tapping it plays the vowel's key):
      use: snd:u_e, snd:z          fuse: snd:f, snd:u_e, snd:z      these: snd:th, snd:e_e, snd:z
      rose: snd:r, snd:o_e, snd:z  rise: snd:r, snd:i_e, snd:z      chose: snd:ch, snd:o_e, snd:z
      base: snd:b, snd:a_e, snd:s  prize: snd:pr, snd:i_e, snd:z    make: snd:m, snd:a_e, snd:k
      rule: snd:r, snd:u_e_oo, snd:l   throne: snd:thr, snd:o_e, snd:n   scale: snd:sc, snd:a_e, snd:l
   This changes chose in World 3 Level 2 and use, fuse and these in World 3 Level 3 on purpose (the s tile now says z, as the word does). Every other word in World 1, World 2 and World 3 Levels 1 to 5 plays the same keys as before.

3. Title screen. Claude's tested suggestion is in studio-code/S-119/TitleScreen-suggestion.tsx (five small changes with exact code). Use it as written unless it does not fit the current code; you may adjust the look (spacing, text size, wrapping). These behaviours must stay. In TitleScreen.tsx:
   a. Add const BOSS_LEVEL_IDS = new Set(['w1-l5', 'w2-l5', 'w3-l6']); and use BOSS_LEVEL_IDS.has(lv.id) wherever the code now tests lv.num === 5 for the Boss label (both the Next branch and the normal branch). Boss cards read exactly as today ("Boss · All 5" and so on; with 3 or fewer locks they list the locks). The Silver Crown (w3-l5) stops reading "Boss". The new boss card reads "Boss · All 4".
   b. A card that is not a boss shows each lock's short label instead of its inside key: lv.vowels.map((k) => getPatternRule(k).shortLabel || k).join(' · '). Import getPatternRule from ../data/level1 if it is not already imported. The levels that already have short keys read the same as before (World 1 and 2, W3-L1 to W3-L3: "a_e · i_e", "o_e · a_e · i_e", "u_e · e_e"). W3-L4 and W3-L5 now read with their short labels. A card with 5 or more locks still reads "All N".
   c. The level card grid is grid-cols-2 sm:grid-cols-5 today. Make it sm:grid-cols-6 when the world has 6 or more levels, and keep sm:grid-cols-5 otherwise (write both class names out in full so Tailwind sees them). The thin connector line still runs behind the cards.
   d. With six cards in one row the level name "Dawnbreak Terrace" is 7 pixels too wide at the normal size and shows "Dawnbreak Terra...". In worlds with 6 or more levels the level name text is text-[11px] instead of text-xs (the suggestion does this). The lock labels already fit. No card label may be cut off at 1366 x 768 or 1093 x 614.

4. Must keep working: speech checking in speak mode, tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode, the world tabs, level unlocking. World 1, World 2 and World 3 play exactly as before except the three changes above.

5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-119: silent e miss hint says 'silent e'; the s in use, fuse, these, chose, rise and rose plays z; Boss label comes from a list of boss level ids; level grid fits six cards." Add to Mr. Scott's decisions list in BUILD.md: "The Forge hint for silent e words says 'silent e', never a_e or u_e. The s tile before a final silent e plays z in use, fuse, these, chose, rise and rose (VOICED_S_E_WORDS in audio.ts; add a word there when a new silent e word has a z sound spelled s). The title screen shows Boss only for the ids in BOSS_LEVEL_IDS. (Claude, Dec 6, S-119)"

Done when:
- Miss "make" on purpose in World 3 Level 1: the hint under the Forge reads "Look at the silent e, then try again." and the rule card still opens with the silent e rule and the key word cake.
- Press Slow blend on chose (World 3 Level 2) and use (World 3 Level 3): chose says ch, long o, z; use says yoo, z. Tap the s tile in each: z, not s.
- Slow blend on base still ends with s (b, long a, s).
- Title screen: World 3 shows The Silver Crown without "Boss" and with its short labels (c, g, str and i o or similar); World 1 Level 5 and World 2 Level 5 still show Boss.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Diff touches only the files listed, and items 1 and 2 match studio-code/S-119/ exactly (compare with studio-code/S-119/S-119.patch). In the browser at 1366 x 768 and 1093 x 614 (tools/studio-tests/s102_soundkeys.py with the level and words): the clip keys for the 12 words above match the list, for Slow blend, Forge tiles and rule card tiles. Spot-check make, cake, home, kite, cube, tune and the W3-L1 to W3-L5 words from Tests 51 and 58 (cake, bike, hope, sing, place, kind, strike) for unchanged keys.
- Silent e hint text in tap and speak mode; soft c, soft g and long vowel hints unchanged.
- Title screen: Boss only on W1-L5 and W2-L5 (W3-L6 also, after S-120); no clipped labels at 1093 wide (six cards in World 3 once S-120 is in).
- Claude already ran these checks on the prewritten code (see studio-code/S-119/README.md); this run confirms AI Studio copied it exactly.
- Mr. Scott checks by ear: rose, rise, chose, use say z on the s tile.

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

## S-111: Lab speed 4: Power Plan seed work split out (no workers yet) (Lab only)

Status: tested (passed Dec 6, Test 60, Studio 82d82d1)
Goes with: Fable Lab speed review 3.1, first half

PASTE INTO AI STUDIO:

```
Task S-111: Prepare the Power Plan to run its seeds side by side. This prompt only reorganizes the code; it still runs on one worker. Lab only, no change to any result. Touch only src/balance/powerPlanRunner.ts and src/balance/labWorker.ts. Do not touch sim.ts, bot.ts, labRunner.ts, PowerPlanPanel.tsx, the game, levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Power Plan prints, and every field Copy results shows, must stay exactly the same, to the last digit.

1. In powerPlanRunner.ts add an exported interface and function, above evaluateSinglePass:

export interface PowerPlanSeedJob {
  levelId: PlannedLevelId;
  difficulty: DifficultyId;
  balanceScale: number;
  excludedTypes: string[];
}

export interface PowerPlanSeedPart {
  bot: {
    winRateRandom: number; optimalWinRate: number; optimalAnchorPct: number;
    goodWinRate: number; goodAnchorPct: number;
    balanceTarget: { winRate: number; anchorPct: number };
    optimal: { plan: TowerPlanItem[]; saveHeroPowers?: boolean };
    mostLeakedCreature?: { name: string };
  };
  replays: Array<{ combatReport: any }>;
}

export function computePowerPlanSeedPart(job: PowerPlanSeedJob, baseSeed: number): PowerPlanSeedPart

   computePowerPlanSeedPart does exactly what one turn of the seed loop in evaluateSinglePass does today for its two heavy jobs, with the same arguments:
   a. It calls buildContext(levelId, excludedTypes), works out acc, diffIdx, accIdx, startPlans and cellSeed (getPowerPlanCellSeed(baseSeed, levelId, diffIdx, accIdx)) the same way evaluateSinglePass does.
   b. It calls runBalanceBot with exactly the same options object as today (copy it, do not retype it).
   c. It builds simSeeds with exactly the same formula, and calls simulateBattle for each one with exactly the same options as today (copy them). It pushes { combatReport: simRes.combatReport } for each, in order.
   d. It returns the bot fields listed in PowerPlanSeedPart (copied straight from botResult, unrounded) and the replays list.

2. evaluateSinglePass gets a new required parameter, parts: PowerPlanSeedPart[] (one per seed, in seed order). Inside the seed loop:
   a. Replace the runBalanceBot call with: const botResult = parts[i].bot;
   b. Replace the simulateBattle call inside "for (const sSeed of simSeeds)" with the replay from the part: loop ri from 0 to simSeeds.length - 1 and use const simRes = parts[i].replays[ri];
   c. Everything else in the loop stays exactly as it is: the sums (anySum += vAny / seeds.length and the rest) in seed order, seedSummaries, the weapon and leak totals, the trail lists, bestSeedScore. Do not reorder anything.
   d. Remove the onProgress call from inside the loop (progress moves to step 3).

3. runPowerPlan becomes async, with one optional second argument:

export type SeedPartsFn = (job: PowerPlanSeedJob, seeds: number[], onSeedDone: () => void) => Promise<PowerPlanSeedPart[]>;
export async function runPowerPlan(options: RunPowerPlanOptions, getParts: SeedPartsFn = computePartsHere): Promise<PowerPlanRunResult>

   a. computePartsHere (not exported) runs computePowerPlanSeedPart for each seed in order, calls onSeedDone() after each, and returns the list in seed order.
   b. Before each of the two evaluateSinglePass calls (the one inside the Tune loop and the one for the other modes), get the parts with await getParts(...). The Tune loop passes balanceScale = roundedB and excludedTypes = [] (the same values it passes to evaluateSinglePass today). The other modes pass requestedBalanceScale and excludedTypes. Pass the parts to evaluateSinglePass.
   c. Progress: keep one running count of finished seeds for the whole run. Each onSeedDone() adds 1 and calls onProgress with completedUnits = that count, the same totalUnits as today, and a label like today's (for Tune: "Try 2/6 (health 0.448) · 3/4 seeds done").
   d. The result must keep every field it has today, filled the same way. elapsedMs still measures the whole run.
   e. The returned parts must be used in the order of the seeds list. Never in the order seeds finish.

4. labWorker.ts: the "run_power_plan" handler awaits the result: const result = await runPowerPlan({...}). Make the onmessage handler async so the try / catch still reports errors.

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Power Plan seeds are worked out by computePowerPlanSeedPart and combined in seed order (S-111). Any change to the robot search or the replays goes in computePowerPlanSeedPart."

Done when: lint and build pass; Tune to ramp on W8-L1 Hard prints the same health, Lab W / A and plans as before this change; the progress bar still moves; the game is unchanged. Do not sync yet (sync after S-113).
```

CLAUDE TESTS AFTER: W4-L1 Expert and W8-L1 Hard Tune to ramp (4 seeds) and W8-L1 Hard alarm (8 seeds) full-result hashes identical to before.

---

## S-112: Lab speed 5: Power Plan uses every processor core (Lab only)

Status: tested (passed Dec 7, Test 62, Studio 56466e2)
Goes with: Fable Lab speed review 3.1, second half
Prewritten code: yes (tested on Studio 82d82d1). The code is in `studio-code/S-112/` in this repo (main branch). AI Studio copies it exactly.

What this does, in plain words: today one worker does all the seeds of a Power Plan run, one after another. After this prompt a small team of workers (one per processor core, up to 8) does the seeds at the same time. The answers are put back in the original seed order, so every number comes out the same to the last digit. Only the speed changes. Claude measured 1.7x to 2.5x faster on a 4 core machine that other jobs were also using (rough, the timing moves by 20 to 30 percent).

PASTE INTO AI STUDIO:

```
Task S-112: Run the Power Plan's seeds side by side, one Web Worker per processor core. Lab only, no change to any result.

Claude has written and tested this code on Studio 82d82d1. Copy it exactly from the studio-code/S-112/ folder in jimmaoscott-lang/rift-runners (main branch, read only). Do not retype it, reformat it or reorder it. Read studio-code/S-112/README.md first.

Touch only these files:
- src/balance/powerPlanPool.ts (new file): copy studio-code/S-112/powerPlanPool.ts
- src/balance/labTypes.ts: copy studio-code/S-112/labTypes.ts
- src/balance/labWorker.ts: copy studio-code/S-112/labWorker.ts
- src/components/PowerPlanPanel.tsx: copy studio-code/S-112/PowerPlanPanel.tsx
Do not touch sim.ts, bot.ts, powerPlanRunner.ts (S-111 finished it), labRunner.ts, BalanceLabScreen.tsx, the game, levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Power Plan prints, and every field Copy results shows, must stay exactly the same as with one worker.

Steps:
1. Create src/balance/powerPlanPool.ts from the file in the folder, whole file.
2. For labTypes.ts, labWorker.ts and PowerPlanPanel.tsx: the folder holds the complete patched file, made from Studio 82d82d1, and studio-code/S-112/S-112.patch shows exactly what changed. Before you replace a file, check that the lines the patch shows as unchanged (the ones without a + or -) match your file. If they match, replace your file with the complete copy. If your file has changed since 82d82d1 in a way the patch does not expect, or if any file in the folder is missing, do not overwrite anything. Make the same changes by hand, following the patch file, and tell Mr. Scott what was different.
3. What the code does, so you can check it afterwards:
   a. labTypes.ts: a new request 'run_power_plan_seed' (runId, jobId, job, baseSeed) and a new message 'power_plan_seed_done' (runId, jobId, part).
   b. labWorker.ts: on 'run_power_plan_seed' it calls computePowerPlanSeedPart(req.job, req.baseSeed) and posts the part exactly as it is (no rounding, no JSON text). The old 'run_power_plan' handler is kept.
   c. powerPlanPool.ts: createPowerPlanSeedPool(size) returns { size, getParts, terminate }. Workers are started when a job needs one, up to size. getParts returns Promise.all over the seeds, so the parts come back in seed order, never in the order they finish. terminate() stops every worker and rejects waiting jobs with Error("stopped"). A worker error rejects that call.
   d. PowerPlanPanel.tsx: pool size is Math.max(1, Math.min(navigator.hardwareConcurrency || 2, 8)). A single run makes a pool and calls runPowerPlan(options, pool.getParts) on the page, saves and shows the result exactly as before, then ends the pool. Run all Worlds 5 to 8 uses one pool for the whole batch, runs the steps one after another in the same order, starts Tune steps from PLANNED_DEFAULT_BALANCE, uses the saved tuned health for alarm steps, and saves the result and the batch state after every step so Resume works. Stop, an error, or closing the Lab ends the pool and ignores the "stopped" error; a stopped run saves no result. The progress strip shows "Using N cores" while a run is going.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Power Plan runs one worker per core (S-112). Seed parts are combined in seed order. Never combine in finish order. The code came from studio-code/S-112 in jimmaoscott-lang/rift-runners."

Done when: lint and build pass; the four files above are the only files changed; "Using N cores" shows during a run; Tune to ramp on W8-L1 Hard gives the same health (0.448) and Lab W / A (100 / 85.1) as before, faster; Stop ends the run and Resume continues a Run all Worlds 5 to 8; the game is unchanged. Do not sync yet (S-111 is already synced; sync after S-113).
```

CLAUDE TESTS AFTER: diff of the Studio against studio-code/S-112 (the four files should be identical to the shipped copies). Headless Chrome with real workers: W8-L1 Hard Tune to ramp and 8-seed alarm, and W4-L1 Expert Tune to ramp, full-result hashes identical to the single-worker result (cc7cef7fe009f12e, 7ae08d5d8a98c4ce and cba226883c51b08b); Stop and Resume; closing the Lab leaves no workers; timing. The test script is tools/lab-speed/browser/s112_s113_panel_test.py.

---

## S-113: Lab stays awake during long runs; save warning (Lab only)

Status: tested (passed Dec 7, Test 62, Studio 56466e2)
Goes with: Fable Lab speed review 3.3 and 3.4
Prewritten code: yes (tested on Studio 82d82d1, on top of the S-112 files). The code is in `studio-code/S-113/` in this repo (main branch). AI Studio copies it exactly.

What this does, in plain words: during a long Lab run the page tells Chrome not to freeze the tab and not to dim the screen, and lets both go when the run ends. The running time on screen ticks once a second. If the browser cannot save the Power Plan results (storage full), a red message tells you to Copy results and clear the old ones. No Lab number can change.

PASTE INTO AI STUDIO:

```
Task S-113: Keep long Lab runs alive and warn when results cannot be saved. Lab only. No Lab number can change.

Claude has written and tested this code on Studio 82d82d1, on top of the S-112 files. Copy it exactly from the studio-code/S-113/ folder in jimmaoscott-lang/rift-runners (main branch, read only). Do not retype it, reformat it or reorder it. Read studio-code/S-113/README.md first.

Touch only these files:
- src/balance/keepAwake.ts (new file): copy studio-code/S-113/keepAwake.ts
- src/components/PowerPlanPanel.tsx: copy studio-code/S-113/PowerPlanPanel.tsx
- src/components/BalanceLabScreen.tsx: copy studio-code/S-113/BalanceLabScreen.tsx
Do not touch sim.ts, bot.ts, powerPlanRunner.ts, powerPlanPool.ts, labWorker.ts, labTypes.ts, the game, levels, towers, creatures, words, speech checking, Spanish supports or save data.

Steps:
1. Create src/balance/keepAwake.ts from the file in the folder, whole file.
2. For PowerPlanPanel.tsx and BalanceLabScreen.tsx: the folder holds the complete patched file, and studio-code/S-113/S-113.patch shows exactly what changed (it goes on top of S-112). Before you replace a file, check that the lines the patch shows as unchanged (the ones without a + or -) match your file. If they match, replace your file with the complete copy. If your file has changed since the S-112 step in a way the patch does not expect, or if any file in the folder is missing, do not overwrite anything. Make the same changes by hand, following the patch file, and tell Mr. Scott what was different.
3. What the code does, so you can check it afterwards:
   a. Keep awake while a run is going (Power Plan single runs, Run all Worlds 5 to 8, Balance Lab runs and Test plan runs): startKeepAwake() holds a Web Lock named 'rift-lab-run' (shared mode, so two Lab tabs never wait for each other) and asks for navigator.wakeLock.request('screen'). If the tab becomes visible again while a run is going (visibilitychange) and the screen lock is gone, it asks again. Both are let go when the run ends, stops or errors, and when the screen closes. If a feature is missing or refused, nothing happens and nothing is shown.
   b. The elapsed time display updates once a second (setInterval 1000) in both panels, instead of every 200 ms.
   c. PowerPlanPanel.tsx: if saving the results fails, a red message shows above the results list until the next successful save. The exact text is: "Results could not be saved on this computer (storage is full). Click Copy results now so nothing is lost, then Clear saved." (The first draft of this prompt said "Clear old results", but the button is named "Clear saved", so the text uses the button's name.) MAX_SAVED_RUNS stays 250 and the batch state save is unchanged.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Lab runs hold a Web Lock and a screen wake lock (S-113, src/balance/keepAwake.ts). A failed Power Plan save shows a red message. The code came from studio-code/S-113 in jimmaoscott-lang/rift-runners."

Done when: lint and build pass; the three files above are the only files changed; during a Power Plan run the elapsed time ticks once a second; the screen does not dim during a long run on a laptop; the game is unchanged. Sync to GitHub now (end of Batch B: S-112 and S-113; S-111 was already synced).
```

CLAUDE TESTS AFTER: diff of the Studio against studio-code/S-112 and studio-code/S-113 (the shipped files should match). Code check of the locks and the message; one Power Plan run in headless Chrome still matches (hashes cc7cef7fe009f12e, cba226883c51b08b, 7ae08d5d8a98c4ce); the regular Balance Lab still runs. Test script: tools/lab-speed/browser/s112_s113_panel_test.py. Mr. Scott checks that the screen stays on during a real run, and that the red message reads clearly if he can make a save fail.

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

