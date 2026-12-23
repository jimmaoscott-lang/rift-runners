# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

## W7-L2 Rune Hall: the Words batch and the World batch (stage 2, Dec 23)

Run one prompt at a time, in this order. The code was tested on Studio 0c465c4. **Corrected later on Dec 23, before any prompt was run:** S-381 (fastest no longer passes for faster), S-382 (battle order 19) and S-388 (the Wave 2 report).

**Nothing to run right now (Dec 23):** S-381 to S-394 are built and Rune Hall is closed. The next prompts come with W7-L3 Gilded Crypt.

**Words batch** (done, Test 170)
1. **S-381** (seven more endings, seven rule cards, the ending Sound check). No sync.
2. **S-382** (the level, its words, locks and battle orders). No sync.
3. **S-390** (World 6 mic rule; added later on Dec 23). No sync.
4. **S-383** (79 word clips and 7 rule lines). **Sync now.**
5. **S-384** (74 tap choice clips). **Sync now.**
6. **S-385** (38 card word clips). **Sync now.**

**World batch** (needs S-382 built, and the three sprites W7-L2-B, C and D from the [art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md) made and synced. It does not wait for the clips)
1. **S-386** (Arc Lance, Rune Golem, Glyph Wisp). No sync.
2. **S-387** (map, waves and health). No sync.
3. **S-388** (scout reports). **Sync now.**
4. **S-389** (how the lance, the shell and the wisp look). **Sync now.**

Then tell Claude for the stage 6 test. The listening check (stage 4) waits until all three audio prompts are in.

---

## S-393: move the Rift Anchor badge clear of the Rift Locks bar

Status: built, tested (Test 173, Studio e17936f). Do not run again.
Prewritten code: yes, [studio-code/S-393](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-393)
Goes with: S-394. No sync.

Why: in a normal Chromebook window the Rift Locks bar covers the Rift Anchor number on Rune Hall, so students cannot see how much Anchor is left. Three older levels had the same trouble in short windows (found by Mr. Scott, Dec 23).

PASTE INTO AI STUDIO:

```
Task S-393: move the Rift Anchor badge clear of the Rift Locks bar. Do only this task.

This is prewritten code: copy studio-code/S-393 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use the .edits.txt file with the same name.
Leave alone: every other file, the Rift Locks bar, and the badge on every other level.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Rift Anchor badge must never sit under the Rift Locks bar. Rune Hall: left of the lamp post. World 3 Level 2, World 5 Level 2 and Vault Gate: above the crystal. (Mr. Scott found it, Claude, Dec 23, S-393)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-393: the Rift Anchor badge clear of the Rift Locks bar on four levels (studio-code/S-393)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Rune Hall. "Rift Anchor 20/20" shows to the left of the lamp post, and nothing covers it.
3. Do not sync yet. Run S-394.

CLAUDE TESTS AFTER:
The file equals studio-code/S-393 applied; anchor_badge_all.py at 1366 x 650 and 1093 x 500 shows no COVERED; s389_looks.py part a.

---

## S-394: clear the white gaps in the Rune Golem and the Arc Lance

Status: built, tested (Test 173, Studio e17936f). Do not run again.
Prewritten code: yes, [studio-code/S-394](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-394)
Goes with: S-393. Sync now, after both.

Why: white patches show under the golem's arms and inside the lance's fork.

PASTE INTO AI STUDIO:

```
Task S-394: clear the white gaps in the Rune Golem and the Arc Lance. Do only this task.

This is prewritten code: copy studio-code/S-394 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/game/sprites.ts: use the .edits.txt file with the same name.
Leave alone: every other file, and every picture file.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-394: white gaps cleared in the Rune Golem and the Arc Lance (studio-code/S-394)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build an Arc Lance on Rune Hall. No white shows inside its fork.
3. **Sync now**, then tell Claude.

CLAUDE TESTS AFTER:
The file equals studio-code/S-394 applied; sprite_holes.py points all cleared in a close-up; w7l2_play.py 37 of 37 at both sizes.

---

## S-391: six new clips for Rune Hall

Status: built, tested (Test 172, Studio 012d996). Do not run again.
Prewritten code: no (audio only)
Goes with: S-392 (the rows that use them). Sync now.

Why: the voice could not say plishly, jeshless, flotchment and zackly. New made-up words replace them, built on World 4 words whose clips already work.

PASTE INTO AI STUDIO:

```
Task S-391: record 6 new word clips into words2. Audio only: change no code. Do only this task. S-385 must already be synced.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips. Do not try again plishly, jeshless, flotchment or zackly; they are being replaced.

Voice Leda, American English, one word, normal speed, no pause in the middle. Give the voice ONLY the text in the "Say this" column, never the key spelling. Capital letters mark the loud part. Save each clip under its key name.

| Key name | Say this | Must sound like | Must NOT sound like |
| craimly | CRAYM-lee | CRAIM rhymes with "game", then lee /ˈkreɪmli/ | croamly, creamily, grimly |
| croamly | CROHM-lee | CROAM rhymes with "home", then lee /ˈkroʊmli/ | craimly, calmly |
| snoadless | SNOHD-less | SNOAD rhymes with "road", then less /ˈsnoʊdləs/ | snaidless, snowless |
| snaidless | SNAYD-less | SNAID rhymes with "made", then less /ˈsneɪdləs/ | snoadless, needless |
| ploonment | PLOON-ment | PLOON rhymes with "moon", then ment with a clear t /ˈplunmənt/ | plainment, ploomment |
| plainment | PLAYN-ment | PLAIN, then ment with a clear t /ˈpleɪnmənt/ | ploonment, payment |

All six are made-up words: skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column).
The blind check must match the "Must sound like" column part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel in an ending may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 753 "en" clips" (it was 747). None of the 6 keys may appear on a FAIL line, and no line may say "missing from every words manifest".
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-391: six Rune Hall clips (words2)" with the check:audio summary and what the blind check heard for each key.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 753 clips.
2. AI Studio's reply lists all 6 keys. If it left any out, stop and tell Claude before S-392.
3. **Sync now.** Then run S-392.

CLAUDE TESTS AFTER:
words2 gains exactly the 6 keys at its end, nothing else moved; words/ unchanged; check:audio (199 older lines, 0 missing).

---

## S-392: swap three made-up words and one tap choice in Rune Hall

Status: built, tested (Test 172, Studio 012d996). Do not run again.
Prewritten code: yes, [studio-code/S-392](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-392)
Goes with: S-391 (clips first). Sync now. It fits after S-386 to S-389 (checked on Studio a62c8f1).

Why: see S-391. Until this is in, four sounds use the robot voice.

PASTE INTO AI STUDIO:

```
Task S-392: swap three made-up words and one tap choice in Rune Hall. Do only this task. All 6 clips from S-391 must already be in words2.

This is prewritten code: copy studio-code/S-392 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/endingWords.ts, src/data/level1.ts: use the .edits.txt file with the same name.
Leave alone: every other file, all audio, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rune Hall's made-up words craimly, snoadless and ploonment replace plishly, jeshless and flotchment, and zockly has the choice zocking, because the voice could not say the old ones. (Claude, Dec 23, S-392)

Then run npm run check:audio (no line may say "missing from every words manifest"), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-392: three made-up words and one tap choice swapped in Rune Hall (studio-code/S-392)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now**, then tell Claude.

CLAUDE TESTS AFTER:
The two files equal studio-code/S-392 applied; s382.test.mts with CLIPS=1 all pass; w7l2_words_play.py with CLIPS=1, 20 of 20 at both sizes.

---

## S-381: seven more endings, seven rule cards and the ending Sound check

Status: built, tested (Test 170, Studio e39e063). Do not run again.
Prewritten code: yes, [studio-code/S-381](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-381)
Goes with: W7-L2 stage 3 (Build A, Words). First in the batch. No sync.

Why: Rune Hall teaches seven new endings. The tiles, the rule cards and the mic need to know them.

PASTE INTO AI STUDIO:

```
Task S-381: seven more endings, seven rule cards and the ending Sound check. Do only this task.

This is prewritten code: copy studio-code/S-381 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/lib/audio.ts, src/data/ellSpanish.ts, src/data/endingWords.ts, src/data/level1.ts, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-381.patch, s381.test.mts or ending_replies.json.
Leave alone: every other file. Speech checking, tiles, tap choices and cards of every older level must work as before, Vault Gate too. Do not change voice fits or save data.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 words may also end in -er, -est, -ly, -ful, -less, -ness and -ment. The base tile plays the base word, also when its spelling changes (bigg plays big, saf plays safe, happi plays happy). The ending tile plays the ending. (Claude, Dec 23, S-381)
- When the mic hears only the base of one of these words, the game shows the Sound check and does not count a miss. A soft or dropped last t in -est or -ment passes. (Claude, Dec 23, S-381)
- When an -er word sounds like its -est word (fastest for faster), it does not pass. The Sound check offers both words and does not count a miss. (Claude, Dec 23, S-381)
- When an -ly word is read with a long i (quick-lie for quickly), it is a miss, whatever the checker scores. (Claude, Dec 23, S-381)
- Seven new rule cards: -er and -est; -ly; -ful and -less; -ness and -ment; double the letter; drop e; change y to i. (Claude, Dec 23, S-381)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-381: seven more endings, seven rule cards and the ending Sound check (studio-code/S-381)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows yet. Open Vault Gate and read one word: tiles, choices and the mic work as before.
3. Do not sync yet. Run S-382.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-381; s381.test.mts 20 of 20; the mic replay gives the same answer on all 1,551 saved lines.

---

## S-382: Rune Hall words, locks and battle orders

Status: built, tested (Test 170, Studio e39e063). Do not run again.
Prewritten code: yes, [studio-code/S-382](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-382)
Goes with: W7-L2 stage 3 (Build A, Words). Run after S-381. No sync.

Why: The second World 7 level: its words, four locks, scene captions and 48 battle orders.

PASTE INTO AI STUDIO:

```
Task S-382: Rune Hall words, locks and battle orders. Do only this task. S-381 must already be built.

This is prewritten code: copy studio-code/S-382 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-382.patch or s382.test.mts.
Leave alone: every other file. Every older level must stay as it is. The Rune Hall painting is already in src/assets/images; do not change it.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 Level 2 is Rune Hall, with 64 real words and 12 made-up words from Claude's list only, and four Rift Locks: -er and -est, -ly, -ful and -less, -ness and -ment. Doubling (bigger), drop e (safer) and change y to i (happier) are taught on rule cards and have no lock. (Claude, Dec 23, S-382)
- Rune Hall cards call the Arc Lance "the lance", the Rune Golem "the rune golem" or "the golem", its shield "the rune shell", the Glyph Wisp "the wisp", and a Lens or Radar ring "a ring of light". (Claude, Dec 23, S-382)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-382: Rune Hall words, locks and battle orders (studio-code/S-382)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title page shows World 7 with Level 2, Rune Hall. It looks like Vault Gate until S-387. That is fine.
3. Start it: the four locks say -er, -est, then -ly, then -ful, -less, then -ness, -ment.
4. Do not sync yet. Some words use the robot voice until S-383 to S-385.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-382; s382.test.mts 5 of 5; tools/studio-tests/w7l2/w7l2_words_play.py 19 of 19 at both sizes.

---

## S-390: World 6 mic rule, a clearly wrong sound no longer passes

Status: built, tested (Test 170, Studio e39e063). Do not run again.
Prewritten code: yes, [studio-code/S-390](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-390)
Goes with: the Rune Hall Words batch. Run after S-382 and before S-383. No sync.

Why: On World 6 words the mic passed almost any wrong reading ("zemo" for zero). A student could earn credit without reading the word right.

PASTE INTO AI STUDIO:

```
Task S-390: World 6 mic rule, a clearly wrong sound no longer passes. Do only this task.

This is prewritten code: copy studio-code/S-390 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt.
Do not copy S-390.patch or s390.test.mts.
Leave alone: every other file. Speech checking in Worlds 1 to 5, the ending Sound check, voice fits, the Spanish voice fit, tap choices and save data must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- In a World 6 word, one sound that the checker clearly hears as another sound makes the reading a miss (zemo for zero, sparple for sparkle), even when the rest of the word is clear. (Claude, Dec 23, S-390)
- Weak vowels, blurred pairs (t and d, s and z, j and ch, l and w, short e and short i), clipped first sounds and soft last sounds in World 6 words are not judged by that rule. (Claude, Dec 23, S-390)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-390: World 6 mic rule, a clearly wrong sound no longer passes (studio-code/S-390)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Hangar Nine (World 6 Level 2) with the mic on. Read "zero" the right way: it passes. Say "zemo" for zero: it is a miss.
3. Read five more World 6 words the right way. If a word you read right is refused twice, write it down for Claude.
4. Do not sync yet. Run S-383.

CLAUDE TESTS AFTER:
speech.ts equals S-381 plus S-390; s390.test.mts 7 of 7; s381.test.mts 20 of 20; the mic replay gives the same answer on all 1,551 saved lines.

---

## S-383: Rune Hall clips: words, made-up words, four endings and seven rule lines

Status: built, tested (Test 170, Studio e39e063). Do not run again.
Prewritten code: no (audio only)
Goes with: W7-L2 stage 3 (Build A, Words). Run after S-382. Sync now.

Why: Every word and made-up word needs a recorded voice, plus the lines on the seven new rule cards.

PASTE INTO AI STUDIO:

```
Task S-383: record 79 new clips into words2 and 7 rule lines into ui. Audio only: change no code. Do only this task. S-382 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio and UI sounds.

Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l2-word-ipa.json in the rift-runners repo: 79 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Watch these:
   - Each ending must be heard to its very end. -est ends in a clear t (strongest, longest, biggest, easiest). -ment ends in a clear t (payment, shipment, development).
   - strongest and longest have a hard g after the ng: STRONG-gest, LONG-gest.
   - useful starts with YOOS, a quiet s (/ˈjusfəl/). Never YOOZ.
   - happily is HAP-uh-lee and easily is EE-zuh-lee, three beats each.
   - syl:est, syl:ful, syl:less and syl:ness are the endings alone, short and clear, as at the end of fastest, careful, endless and darkness. No word before them. Save only the ending.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. Capital letters mark the loud part.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | zumpest | ZUMP-est | Z as in "zoo", UMP as in "jump", then est /ˈzʌmpəst/ | jumpiest, zampest, zumpest with no t |
   | flimper | FLIMP-er | FL, IMP as in "limp", then er /ˈflɪmpɚ/ | flumper, limper, whimper |
   | cluggest | CLUG-est | CL as in "club", UG as in "bug", then est /ˈklʌɡəst/ | cloggest, clubbest, biggest |
   | shogly | SHOG-lee | SHOG rhymes with "dog", then lee /ˈʃɑɡli/ | shugly, ugly, shockly |
   | zockly | ZOCK-lee | ZOCK rhymes with "rock", then lee /ˈzɑkli/ | zackly, shockly, exactly |
   | plishly | PLISH-lee | PLISH rhymes with "wish", then lee /ˈplɪʃli/ | plashly, publicly |
   | vumpful | VUMP-ful | V, UMP as in "jump", then ful /ˈvʌmpfəl/ | vempful, bumpful |
   | jeshless | JESH-less | JESH rhymes with "fresh", then less /ˈdʒɛʃləs/ | jashless, just less |
   | blapful | BLAP-ful | BLAP rhymes with "clap", then ful /ˈblæpfəl/ | blopful, playful |
   | chibness | CHIB-ness | CHIB rhymes with "rib", then ness /ˈtʃɪbnəs/ | chabness, chipness |
   | flotchment | FLOTCH-ment | FLOTCH rhymes with "watch", then ment /ˈflɑtʃmənt/ | flatchment, flushment |
   | spoitment | SPOYT-ment | SPOIT rhymes with "Detroit", then ment /ˈspɔɪtmənt/ | spoutment, appointment |
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel in an ending may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Rule clips, 7, recorded and packed into public/assets/audio/ui/sprite.mp3 and its manifest like the other rule clips, with exactly this text. Where the text shows an ending such as -er, -ly or -ness, say the ending as it sounds in a word, never the letter names. "the y" and "the i" are letter names. "long e" is said "long E":
   rule.er_est.v1: "Add -er for more and -est for most: fast, faster, fastest. The ending -er can also name one who does it: teach, teacher."
   rule.ly.v1: "The ending -ly tells how. It adds a beat, and the y says long e: quick, quickly."
   rule.ful_less.v1: "The ending -ful means full of. The ending -less means with none. Care, careful, careless. Each one adds a beat."
   rule.ness_ment.v1: "The endings -ness and -ment turn a word into a thing you can name: dark, darkness. Pay, payment. Each one adds a beat."
   rule.dbl_er.v1: "One beat, one short vowel, one last letter: double that letter, then add -er or -est. Big, bigger, biggest. The twin letters keep the vowel short."
   rule.drop_e_er.v1: "If the base ends in a silent e, drop the e, then add -er or -est. Safe, safer, safest. Keep the e when you add -ly, -ful or -less: safely, hopeful, careless."
   rule.y_to_i.v1: "If the base ends in a consonant and y, change the y to i, then add the ending. Happy, happier, happily, happiness."
5. Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 639 "en" clips" (it was 560). None of the 79 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-384 and S-385 record.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-383: Rune Hall clips: words, made-up words, four endings and seven rule lines (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 639 clips and words/ closed. If AI Studio left any clip out, the number is lower by that many: tell Claude which ones.
2. In Rune Hall, tap a word: you hear the recorded voice. Miss a word on purpose: its rule card plays a recorded line.
3. **Sync now.** Then run S-384.

CLAUDE TESTS AFTER:
words2 gains exactly the 79 keys at its end, nothing else moved; ui gains the 7 rule ids; words/ unchanged; check:audio.

---

## S-384: Rune Hall clips: tap choices and base words

Status: built, tested (Test 170, Studio e39e063). Do not run again.
Prewritten code: no (audio only)
Goes with: W7-L2 stage 3 (Build A, Words). Run after S-383. Sync now.

Why: Students hear each tap choice beside the real word. Here the choices test the ending, so each ending must be easy to hear.

PASTE INTO AI STUDIO:

```
Task S-384: record 74 new clips into words2. Audio only: change no code. Do only this task. S-383 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l2-choice-ipa.json in the rift-runners repo: 74 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Each choice sits beside a word that differs only in its ending, so the ending must be clear. Watch these:
   - -est and -ness end clearly; -er is a plain er.
   - perfected is the action, per-FEC-tid. The loud part is the middle.
   - useless starts with YOOS, a quiet s (/ˈjusləs/). Never YOOZ.
   - stronger and longer have a hard g after the ng.
   - suddenness and exactness keep their last part whole: SUD-un-ness, eg-ZAKT-ness.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. Capital letters mark the loud part.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | zampest | ZAMP-est | Z, AMP as in "lamp", then est /ˈzæmpəst/ | zumpest, dampest |
   | flumper | FLUMP-er | FL, UMP as in "jump", then er /ˈflʌmpɚ/ | flimper, plumper |
   | cloggest | CLOG-est | CLOG rhymes with "dog", then est /ˈklɑɡəst/ | cluggest, closest |
   | shugly | SHUG-lee | SHUG rhymes with "bug", then lee. It keeps the SH /ˈʃʌɡli/ | shogly, ugly, snugly |
   | zackly | ZACK-lee | ZACK rhymes with "back", then lee /ˈzækli/ | zockly, exactly |
   | plashly | PLASH-lee | PLASH rhymes with "flash", then lee /ˈplæʃli/ | plishly, splashy |
   | vempful | VEMP-ful | V, EMP as in "temple", then ful /ˈvɛmpfəl/ | vumpful, tempful |
   | jashless | JASH-less | JASH rhymes with "flash", then less /ˈdʒæʃləs/ | jeshless, cashless |
   | blopful | BLOP-ful | BLOP rhymes with "stop", then ful /ˈblɑpfəl/ | blapful, plopful |
   | chabness | CHAB-ness | CHAB rhymes with "cab", then ness /ˈtʃæbnəs/ | chibness, shabbiness |
   | flatchment | FLATCH-ment | FLATCH rhymes with "match", then ment /ˈflætʃmənt/ | flotchment, attachment |
   | spoutment | SPOUT-ment | SPOUT rhymes with "out", then ment /ˈspaʊtmənt/ | spoitment, spotment |
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel in an ending may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 713 "en" clips" (it was 639). None of the 74 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-385 records, and for any key S-383 left out.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-384: Rune Hall clips: tap choices and base words (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 713 clips and words/ closed. If AI Studio left any clip out, the number is lower by that many: tell Claude which ones.
2. In Rune Hall, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
3. **Sync now.** Then run S-385.

CLAUDE TESTS AFTER:
words2 gains exactly the 74 keys, nothing else moved; words/ unchanged; check:audio.

---

## S-385: Rune Hall clips: words on the cards

Status: built, tested (Test 170, Studio e39e063). Do not run again.
Prewritten code: no (audio only)
Goes with: W7-L2 stage 3 (Build A, Words). Run after S-384. Sync now.

Why: Every word on a battle order, scout report or creature card can be tapped and heard. These 38 have no clip yet.

PASTE INTO AI STUDIO:

```
Task S-385: record 38 new clips into words2. Audio only: change no code. Do only this task. S-384 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l2-card-ipa.json in the rift-runners repo: 38 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   All 38 are real words, said the normal way. Watch these:
   - reading is REE-ding and reads is /ɹidz/ (she reads now). Never "red".
   - than is a clear "than" /ðæn/. Never then.
   - golem is GOH-lum.
   - full is /fʊl/. Never fool or fall.
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel in an ending may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 751 "en" clips" (it was 713). None of the 38 new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-383 or S-384 left out.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-385: Rune Hall clips: words on the cards (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 751 clips and words/ closed. If AI Studio left any clip out, the number is lower by that many: tell Claude which ones.
2. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

CLAUDE TESTS AFTER:
words2 gains exactly the 38 keys; words/ unchanged; check:audio; every card word has a clip; rebuild the listening page and the learning card page (stage 4).

---

## S-386: Arc Lance, Rune Golem and Glyph Wisp

Status: built, first tests pass (Test 171, Studio a62c8f1). Do not run again.
Prewritten code: yes, [studio-code/S-386](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-386)
Goes with: W7-L2 stage 5 (Build B, World). First in the batch. Needs the three sprites synced first. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-386: Arc Lance, Rune Golem and Glyph Wisp. Do only this task. S-382 must already be built, and the sprites W7-L2-B, W7-L2-C and W7-L2-D must already be in src/assets/images.

This is prewritten code: copy studio-code/S-386 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-386.patch or s386_388.test.mts.
After copying the code, change three lines in src/game/sprites.ts and nothing else in it. Each line ends with a comment that says "stand-in". Point each one at the real picture, which is already in src/assets/images, and take away the words "stand-in, wants ..." from its comment:
- arclance: the newest file whose name starts with sprite_arc_lance_
- runegolem: the newest file whose name starts with sprite_rune_golem_
- glyphwisp: the newest file whose name starts with sprite_glyph_wisp_
If one of the three files is not there, leave its line as it is and tell Mr. Scott which one is missing.
Leave alone: every other file. Do not change any picture. Every older level, tower and creature must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Only a zap (Tesla Spire, Shock Trap, Arc Lance) breaks a Rune Golem's rune shell. It stays broken for 4 seconds, then grows back. While it is up, every other hit does a third of its harm. (Mr. Scott and Claude, Dec 22, S-386)
- The Arc Lance shoots one zap bolt a second at one creature, on the ground or in the air. Its Breaker Lance specialty is open now; Arc Spear opens in World 8. A zap does nothing to a Storm Mech. (Claude, Dec 23, S-386)
- The Glyph Wisp is hidden until a Sentinel Lens or Radar ring shows it. It is plainly visible on Easy. (Mr. Scott's Easy rule, Dec 20; S-386)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-386: Arc Lance, Rune Golem and Glyph Wisp (studio-code/S-386)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. AI Studio says it found all three pictures.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-387.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-386 except the three sprite lines; s386_388.test.mts with ART=1 after S-388; golden plans 0 moved; check each sprite for gaps where the background was taken away.

---

## S-387: Rune Hall map, waves and health

Status: built, first tests pass (Test 171, Studio a62c8f1). Do not run again.
Prewritten code: yes, [studio-code/S-387](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-387)
Goes with: W7-L2 stage 5 (Build B, World). Run after S-386. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-387: Rune Hall map, waves and health. Do only this task. S-386 must already be built.

This is prewritten code: copy studio-code/S-387 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-387.patch.
Leave alone: every other file. The Rune Hall painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rune Hall map, as sketched and painted (Mr. Scott, Dec 22): a west door and a north door, two roads that cross once and join for the end. No tower stands on the seven rune stones or the sunken floor. (S-387)
- Rune Hall health: Easy 0.22, Normal 0.26, Hard 0.30, Expert 0.40 with 10% more creatures; 760 start crystals. Easy has its own wave list. (Claude, Dec 23, smart plans on the traced map, S-387)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-387: Rune Hall map, waves and health (studio-code/S-387)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Rune Hall: a purple rift inside the door at the top, a purple glow at the left edge, two cream roads that cross once, and "Rift Anchor 20/20" at the bottom.
3. Start a wave: creatures come from both doors.
4. Try to place a tower on a rune stone: it is not allowed.
5. Do not sync yet. Run S-388.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-387; the Lab on the built level (plan A Expert 6 of 8, plan C 8 of 8); tools/studio-tests/w7l2/w7l2_play.py.

---

## S-388: Rune Hall scout reports

Status: built, first tests pass (Test 171, Studio a62c8f1). Do not run again.
Prewritten code: yes, [studio-code/S-388](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-388)
Goes with: W7-L2 stage 5 (Build B, World). Run after S-387. Sync now.

Why: Six scout reports, each with a cause and effect question.

PASTE INTO AI STUDIO:

```
Task S-388: Rune Hall scout reports. Do only this task. S-387 must already be built.

This is prewritten code: copy studio-code/S-388 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-388.patch.
Leave alone: every other file. Every older level's scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rune Hall scout reports ask about cause and effect, as at Vault Gate: why a wisp cannot be seen, what a zap does to the rune shell, what keeps the shell down, which beast a zap will not hurt. (Claude, Dec 23, S-388)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-388: Rune Hall scout reports (studio-code/S-388)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Rune Hall to Wave 2: a scout report opens and asks "Why can you not see a wisp? The wisp is ...".
3. **Sync now.** Then run S-389.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-388; s386_388.test.mts 6 of 6; w7l2_play.py at both sizes.

---

## S-389: Rune Hall looks

Status: built, first tests pass (Test 171, Studio a62c8f1). Do not run again.
Prewritten code: no
Goes with: W7-L2 stage 5. Run after S-388 is synced. Sync now.

Why: Claude's code draws a plain bolt and a plain ring of runes. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-389: Rune Hall looks. Do only this task. S-388 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-386 look".
1. The Arc Lance's bolt. One thin, jagged blue-white bolt from the tip of the lance to the creature it hits, gone in under 0.2 seconds, with a small spark where it lands. Soft edges, no white flash, nothing that lights up the screen.
2. Breaker Lance (specialty B). The same bolt, a little thicker, with two or three small metal chips that fall off a creature with a metal coat.
3. Arc Spear (specialty A, opens in World 8). The same bolt as one straight line through the creatures it hits.
4. The Rune Golem's shell. A ring of eight small carved teal runes that floats around its body, with a very faint teal skin between them. The ring turns slowly, one full turn in 16 seconds, the same as now. The golem, its health bar and the road must stay easy to see through it.
5. The shell breaking. The eight runes crack apart and drift down while they fade, over 0.4 seconds. When the shell grows back, the runes fade in over 0.8 seconds, the same as now. Keep the words "SHELL CRACKED!" and "RUNE SHELL".
6. The Rune Golem's walk. Slow and heavy, with a small dip at each step.
7. The Glyph Wisp. A slow, smooth float with a short, soft teal trail. While it is hidden, it stays as faint as it is now and has no trail, so a student cannot spot it by the trail.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Keep the rule that the ring glints at most once a second. Follow the calm motion setting (this.isCalmMotion()): the ring stands still, with no glint, no trail, no chips and no drifting runes; the shell still fades out and in. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and draw the runes once to an offscreen canvas and reuse it.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word, or how faint a hidden wisp is. Do not move the Rift Anchor badge or the Rift label. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-389: Rune Hall looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Rune Hall on Easy and build an Arc Lance: a thin blue bolt jumps to one creature at a time. The rune golem's ring breaks apart when the bolt hits it. Nothing flashes.
3. You like how it looks. If one thing is off, tell AI Studio directly.
4. **Sync now.** Then tell Claude.

CLAUDE TESTS AFTER:
Diff is drawing only; s386_388.test.mts; w7l2_play.py at both sizes, normal and calm motion; frames of the ring checked for flicker; drawing time.

---

## Vault Gate: Expert gets harder (Dec 22, Test 167)

1. **S-380** (Mr. Scott's own Expert dials become the level's numbers). **Sync now**, then reset the dials.

---

## S-380: Vault Gate Expert gets harder

Status: built, code checked (Studio f7ab2cb equals the tested build). Do not run again.
Prewritten code: yes, [studio-code/S-380](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-380)
Goes with: Vault Gate, after his play. Sync now.

Why: Expert was a little easy. With his dials at 120% health and 110% creatures it felt better, so those become the level's own Expert numbers.

PASTE INTO AI STUDIO:

```
Task S-380: Vault Gate Expert gets harder. Do only this task. S-379 must already be built.

This is prewritten code: copy studio-code/S-380 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use level1.ts.edits.txt.
Leave alone: every other file, every other level, and Easy, Normal and Hard on this level. Do not change the Builder Mode dials.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Vault Gate Expert is harder: health 0.384 (was 0.32) and 10% more creatures, the numbers Mr. Scott played with his dials. Easy 0.20, Normal 0.30 and Hard 0.36 stay. This replaces the Expert number in the S-374 line. (Mr. Scott, Dec 22, S-380)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-380: Vault Gate Expert gets harder (studio-code/S-380)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.**
3. In Settings, Builder Mode, press **Reset to default** above the difficulty table, so every row reads 100, 100, 100, 0. If the dials stay at 120 and 110, Expert gets both increases at once, in every level.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-380; s373_375.test.mts 7 of 7; s380_dials.py against a 23d825a build; replay golden_s380_w7l1.json.

---

## Vault Gate: the Fixes batch (stage 7, Dec 22; done, Test 166)

The level is closed (Dec 22).

1. **S-379** (the Chrono Tower's specks drift slowly). **Sync now.**

---

## S-379: The Chrono Tower's specks drift slowly

Status: built, tested (Test 166, Studio 23d825a). Do not run again.
Prewritten code: yes, [studio-code/S-379](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-379)
Goes with: W7-L1 stage 7 (Build C, Fixes). Sync now.

Why: The tiny gold specks around a slowed creature fall and fade 3 times a second, and 6 times at 2x speed. That reads as flicker, and the game's rule is no flashing.

PASTE INTO AI STUDIO:

```
Task S-379: the Chrono Tower's specks drift slowly. Do only this task. S-376 must already be built.

This is prewritten code: copy studio-code/S-379 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file has one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt.
Leave alone: every other file and every other look. No damage, health, timing, target, word or sound changes.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Specks and flecks around a creature in the Chrono Tower's ring drift slowly: each takes about 2 seconds to fall, at any battle speed, and calm motion shows none. (Claude, Dec 22, S-379)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-379: the Chrono Tower's specks drift slowly (studio-code/S-379)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.** Then play Vault Gate on Normal and on Expert, and read 10 words on the mic.
3. Build a Chrono Tower: the specks around slowed creatures drift down gently.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-379; w7l1/s376_looks.py part s at both sizes; w7l1_play.py part b.

---

## Vault Gate: eleven new clips and a swap (stage 4, Dec 22; done, Test 165)

The voice could not say 15 of the Vault Gate sounds after 5 tries each. These two prompts give the level sounds it can say. Run S-377, then S-378. They can run before, between or after the World batch prompts (S-373 to S-376); the code was tested in both orders.

1. **S-377** (11 clips). **Sync now.**
2. **S-378** (swap the words that use them). **Sync now.**

---

## S-377: Eleven new clips for Vault Gate

Status: built, tested (Test 165, Studio ffe90cd). Do not run again.
Prewritten code: no (audio only)
Goes with: S-378 (the rows that use them). Run after S-372. Sync now.

Why: 15 clips were left out of S-370 and S-371 because the voice kept sliding into a real word (jomps came out as jumps). These 11 replace them. The five new made-up words are built on older ones whose clips are already in the game (zump, clug, blap, zock, spoit).

PASTE INTO AI STUDIO:

```
Task S-377: record 11 new word clips into words2. Audio only: change no code. Do only this task. S-372 must already be synced.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips. Do not try again the 15 clips left out of S-370 and S-371; they are being replaced.

Give the voice ONLY the text in the "Say this" column, exactly as written, never the key spelling. Capital letters mark the loud part. Save each clip under the key name in the first column, exactly as it is.

Voice Leda, American English, one word, normal speed, no pause in the middle.

| Key name | Say this | Must sound like | Must NOT sound like |
| zumps | zumps | zump + s: Z as in "zoo", UMP as in "jump", then a quiet s. One beat /zʌmps/ | jumps, zamps, zump |
| zamps | zamps | Z as in "zoo", AMPS as in "lamps". One beat /zæmps/ | zumps, lamps |
| clugs | klugz | clug + z: CL as in "club", UG as in "bug", then a buzzing z. One beat /klʌgz/ | clogs, clubs, clug |
| clogs | clogs | the real word clogs, rhymes with dogs /klɑgz/ | clugs, clocks |
| spoited | SPOY-tid | SPOIT (rhymes with "Detroit") + id. Two beats /ˈspɔɪtɪd/ | spotted, spouted, spoiled |
| spouted | SPOW-tid | the real word spouted: SPOUT (rhymes with "out") + id. Two beats /ˈspaʊtɪd/ | spoited, spotted |
| blapping | BLAP-ing | BLAP (rhymes with "clap") + ing. Two beats /ˈblæpɪŋ/ | blopping, slapping, blabbing |
| blopping | BLOP-ing | BLOP (rhymes with "stop") + ing. Two beats /ˈblɑpɪŋ/ | blapping, plopping |
| zocking | ZOCK-ing | ZOCK (rhymes with "rock") + ing. Two beats /ˈzɑkɪŋ/ | zacking, shocking, socking |
| zacking | ZACK-ing | ZACK (rhymes with "back") + ing. Two beats /ˈzækɪŋ/ | zocking, sacking |
| stains | stains | the real word stains, rhymes with trains /steɪnz/ | stones, stain |

Record with the process in docs/VOICE-RECORDING.md, with these changes:
- For the made-up words (zumps, zamps, clugs, spoited, blapping, blopping, zocking, zacking) skip Step 1. Go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column).
- Step 3, strict: the blind check must match the "Must sound like" column part by part. Reject a take if any part has a different vowel, a missing or extra consonant, a missing ending, or a pause in the middle. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
In your reply, list each key with the blind check's spelling and IPA and how many tries it took.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append the 11 takes to the end of public/assets/audio/words2/sprite.mp3 and add their 11 entries to public/assets/audio/words2/manifest.json. Do not move any other clip.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 560 "en" clips" (it was 549). None of the 11 keys may appear on a FAIL line, and no line may say "missing from every words manifest".
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-377: recorded 11 Vault Gate clips in words2 (zumps, zamps, clugs, clogs, spoited, spouted, blapping, blopping, zocking, zacking, stains)" with the check:audio summary and what the blind check heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 560 clips and words/ closed.
2. AI Studio's reply lists all 11 keys, none heard as a "Must NOT" word. If it left any out, stop and tell Claude before S-378.
3. **Sync now.** Then run S-378.

CLAUDE TESTS AFTER:
words2 gains exactly the 11 keys at its end, nothing else moved; words/ unchanged; check:audio (199 older lines, 0 missing).

---

## S-378: Swap five made-up words and six tap choices in Vault Gate

Status: built, tested (Test 165, Studio ffe90cd). Do not run again.
Prewritten code: yes, [studio-code/S-378](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-378)
Goes with: S-377 (clips first). Sync now.

Why: see S-377. Until this is in, those sounds use the robot voice.

PASTE INTO AI STUDIO:

```
Task S-378: swap five made-up words and six tap choices in Vault Gate. Prewritten: copy studio-code/S-378/edits.txt from jimmaoscott-lang/rift-runners exactly. Do only this task. All 11 clips from S-377 must already be in words2.

Files to change: src/data/endingWords.ts (5 rows), src/data/level1.ts (11 rows in W7_L1_REAL_WORDS and W7_L1_RUNES), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other row, all audio, src/lib/, src/game/, src/components/, the Lab, save data.

Apply the 16 edits in studio-code/S-378/edits.txt in order. Each FIND text appears exactly once in the file it names; replace it with the REPLACE text exactly. If a FIND text is not found exactly once, stop and tell Mr. Scott.

After the edits:
- The made-up words zumps, clugs, spoited, blapping and zocking replace jomps, zunds, frinted, thopping and plending.
- stones has the choices stone and stains; stopped has stepped and stopping; dropped has drop and dropping; finished has finish and finishing; attacked has attack and attacking; stopping has stop and stopped.
- Vault Gate still has 64 real words and 12 made-up words.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Vault Gate's made-up words zumps, clugs, spoited, blapping and zocking replace jomps, zunds, frinted, thopping and plending, and six tap choices changed, because the voice could not say the old ones. (Claude, Dec 22, S-378)

Must keep working: every Vault Gate word, tile and tap choice plays its clip; speech checking; Spanish supports; save data; every other level unchanged.

Run npm run check:audio (no line may say "missing from every words manifest"), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-378: five made-up words and six tap choices swapped in Vault Gate (studio-code/S-378)".
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now**, then tell Claude.

CLAUDE TESTS AFTER:
The two files equal the edits applied; s369.test.mts with CLIPS=1 all pass; w7l1_words_play.py with CLIPS=1, 16 of 16 at both sizes; rebuild the listening page (the 11 new clips show under Changed only, the unused ones are hidden).

---

## W7-L1 Vault Gate: the Words batch and the World batch (stage 2, Dec 22)

The first World 7 level. Run one prompt at a time, in this order. The code was tested on Studio 8f84675.

**Words batch (done, Tests 164 and 165, Dec 22)**
1. **S-368** (ending tiles, five rule cards, the ending Sound check). No sync.
2. **S-369** (the level, its words, locks and battle orders). No sync.
3. **S-370** (77 word clips and 5 rule lines). **Sync now.**
4. **S-371** (87 tap choice clips). **Sync now.**
5. **S-372** (36 card word clips). **Sync now.**

**World batch (done, Test 165, Dec 22)** (can start as soon as S-369 is built; it does not wait for the clips)
1. **S-373** (Chrono Tower, Vault Guardian, Tomb Swarm). No sync.
2. **S-374** (map, waves and health). No sync.
3. **S-375** (scout reports). **Sync now.**
4. **S-376** (how the clock, the giant and the swarm look). **Sync now.**

Then tell Claude for the stage 6 test. The listening check (stage 4) can wait until all three audio prompts are in.

---

## S-368: ending tiles, ending rule cards and the ending Sound check

Status: built, tested (Studio f0f73f0, Dec 22, Test 164 passes)
Prewritten code: yes, [studio-code/S-368](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-368)
Goes with: W7-L1 stage 3 (Build A, Words). First in the batch. No sync.

Why: World 7 teaches endings. The tiles, the rule cards and the mic need to know a base word from its ending.

PASTE INTO AI STUDIO:

```
Task S-368: ending tiles, ending rule cards and the ending Sound check. Do only this task.

This is prewritten code: copy studio-code/S-368 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/endingWords.ts: a new file. Copy it whole.
- src/components/BattleHUD.tsx, src/components/RuneForgePanel.tsx, src/data/ellSpanish.ts, src/data/level1.ts, src/lib/audio.ts, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-368.patch or s368.test.mts.
Leave alone: every other file. Speech checking, tiles, tap choices and cards of every older level must work as before. Do not change voice fits or save data.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 words are split into a base and an ending (jump | ing). The base tile plays the base word (hope for hoping). The ending tile plays the ending as it sounds in that word: -ed is /t/, /d/ or /id/, and -s and -es are /s/, /z/ or /iz/. A doubled letter stays with the base (stopp | ed). (Claude, Dec 22, S-368)
- When the mic hears the base of a World 7 word but not its ending, the game shows the Sound check (the word or its base) and does not count a miss. Dropping a final -s or -ed is often how a student talks, not how they read. (Claude, Dec 22, S-368)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-368: ending tiles, ending rule cards and the ending Sound check (studio-code/S-368)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows yet. Open any World 6 level and read one word: tiles, choices and the mic work as before.
3. Do not sync yet. Run S-369.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-368; s368.test.mts 10 of 10; the mic replay gives the same answer on all 1,551 saved lines.

---

## S-369: Vault Gate words, locks and battle orders

Status: built, tested (Studio f0f73f0, Dec 22, Test 164 passes)
Prewritten code: yes, [studio-code/S-369](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-369)
Goes with: W7-L1 stage 3 (Build A, Words). Run after S-368. No sync.

Why: The first World 7 level: its words, three locks, scene captions and 48 battle orders.

PASTE INTO AI STUDIO:

```
Task S-369: Vault Gate words, locks and battle orders. Do only this task. S-368 must already be built.

This is prewritten code: copy studio-code/S-369 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/TitleScreen.tsx, src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-369.patch or s369.test.mts.
Leave alone: every other file. Every older level must stay as it is. The Vault Gate painting and its three sprites are already in src/assets/images; do not change them.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 is The Sunken Vault. Its first level is Vault Gate, with 64 real words and 12 made-up words from Claude's list only, and three Rift Locks: -s and -es, -ed, -ing. Doubling (stopped) and drop e (hoping) are taught on rule cards and have no lock. (Claude, Dec 22, S-369)
- Vault Gate cards call the Vault Guardian "the stone giant", the Tomb Swarm "the swarm", the Chrono Tower "the clock", the Rift Anchor "the camp", and the level "the gate" or "the vault". (Claude, Dec 22, S-369)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-369: Vault Gate words, locks and battle orders (studio-code/S-369)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The title page shows World 7, The Sunken Vault, with Level 1, Vault Gate. It looks like Storm Gantry until S-374. That is fine.
3. Start it: the three locks say -s, -es, then -ed, then -ing.
4. Do not sync yet. Some words use the robot voice until S-370 to S-372.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-369; s369.test.mts; tools/studio-tests/w7l1/w7l1_words_play.py 15 of 15 at both sizes.

---

## S-370: Vault Gate clips: words, runes, two endings and five rule lines

Status: built, tested in part (Studio f0f73f0, Dec 22, Test 164): 74 of 77 word clips and all 5 rule lines are in. Do not run it again; S-377 and S-378 replace the 3 left out
Prewritten code: no (audio only)
Goes with: W7-L1 stage 3 (Build A, Words). Run after S-369. Sync now.

Why: Every word and made-up word needs a recorded voice, plus the lines on the five new rule cards.

PASTE INTO AI STUDIO:

```
Task S-370: record 77 new clips into words2 and 5 rule lines into ui. Audio only: change no code. Do only this task. S-369 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio and UI sounds.

Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l1-word-ipa.json in the rift-runners repo: 77 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound. "say", when it is there, is a hint for the voice.
   Watch these:
   - The ending decides the word, so it must be heard. -ed is one of three sounds: /t/ with no extra beat (helped, jumped, stopped, dropped, hoped, marched, finished, locked, attacked), /d/ with no extra beat (played, turned, named, planned, saved, opened), or /ɪd/ as its own beat (started, wanted, landed, melted, collected, invented, protected).
   - -es is its own beat, /ɪz/: boxes, classes, wishes, matches, branches, torches, flashes, establishes.
   - The twelve kinds "made up" (jomps, zunds, plishes, flotches, vumped, jeshed, chibbed, frinted, shogging, thopping, flimping, plending) are not real words. Say exactly the ipa.
   - syl:iz and syl:ing are the endings alone, short and clear: /ɪz/ as at the end of boxes, /ɪŋ/ as at the end of jumping. No word before them.
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Rule clips, 5, recorded and packed into public/assets/audio/ui/sprite.mp3 and its manifest like the other rule clips, with exactly this text. Where the text shows /id/, /t/ or /d/, say the sound (/ɪd/ like the end of landed, a quick /t/, a quick /d/), never the letter names:
   rule.s_es.v1: "Add -s for more than one, or for what he or she does: plan, plans. If the base ends in s, x, z, ch or sh, add -es. It adds a beat: box, boxes."
   rule.ed.v1: "The ending -ed means it has happened. It has three sounds. After t or d it says /id/ and adds a beat: landed. After a quiet sound like p, k, s, ch, sh or x it says /t/: jumped. After the rest it says /d/: played."
   rule.ing.v1: "The ending -ing means it is going on now. It adds a beat: jumping."
   rule.dbl.v1: "One beat, one short vowel, one last letter: double that letter, then add -ed or -ing. Stop, stopped, stopping. The twin letters keep the vowel short."
   rule.drop_e.v1: "If the base ends in a silent e, drop the e, then add -ed or -ing. Hope, hoped, hoping. One p: the o stays long."
5. Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 441 "en" clips" (it was 364). None of the 77 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-371 and S-372 record.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-370: Vault Gate word and rune clips (words2) and five rule lines" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 441 clips and words/ closed.
2. In Vault Gate, tap a word: you hear the recorded voice. Miss a word on purpose: its rule card plays a recorded line.
3. **Sync now.** Then run S-371.

CLAUDE TESTS AFTER:
words2 gains exactly the 77 keys at its end, nothing else moved; ui gains the 5 rule ids; words/ unchanged; check:audio.

---

## S-371: Vault Gate clips: tap choices

Status: built, tested in part (Studio 3f4e3ad, Dec 22, Test 164): 75 of 87 clips are in. Do not run it again; S-377 and S-378 replace the 12 left out
Prewritten code: no (audio only)
Goes with: W7-L1 stage 3 (Build A, Words). Run after S-370. Sync now.

Why: Students hear each tap choice beside the real word. In World 7 the choices test the ending, so each ending must be easy to hear.

PASTE INTO AI STUDIO:

```
Task S-371: record 87 new clips into words2. Audio only: change no code. Do only this task. S-370 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l1-choice-ipa.json in the rift-runners repo: 87 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound. "say", when it is there, is a hint for the voice.
   Watch these. Each choice sits beside a word that differs only in its ending, so the ending must be clear:
   - Some are wrong on purpose: an ending said as its own beat where the real word has none. jumpid is JUMP-id, playid is PLAY-id, helpid is HELP-id, dayiz is DAY-iz, stoniz is STONE-iz. Two beats (three for finishid, attackid, openid and planetiz). Never jumped, played, helped, days or stones.
   - stoped and droped rhyme with hoped, one beat. stoping is STOH-ping. planed is one beat and planing is PLAY-ning. Never stopped, dropped, stopping, planned or planning.
   - hopped rhymes with stopped, and hopping with stopping. Never hoped or hoping.
   - The real words (handed, boxing, writes, exploded and the rest) are said the normal way.
   - The kinds "made-up tap choice" are not real words. Say exactly the ipa.
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 528 "en" clips" (it was 441). None of the 87 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-372 records.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-371: Vault Gate tap choice clips (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 528 clips and words/ closed.
2. In Vault Gate, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
3. **Sync now.** Then run S-372.

CLAUDE TESTS AFTER:
words2 gains exactly the 87 keys, nothing else moved; words/ unchanged; check:audio; s369.test.mts with CLIPS=1.

---

## S-372: Vault Gate clips: words on the cards

Status: built, tested (Studio a43feec, Dec 22, Test 164 passes: 36 of 36)
Prewritten code: no (audio only)
Goes with: W7-L1 stage 3 (Build A, Words). Run after S-371. Sync now.

Why: Every word on a battle order, scout report or creature card can be tapped and heard. These 36 have no clip yet.

PASTE INTO AI STUDIO:

```
Task S-372: record 36 new clips into words2. Audio only: change no code. Do only this task. S-371 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l1-card-ipa.json in the rift-runners repo: 36 keys. Record every key in that file except _note, using the key exactly as the clip name. "ipa" is how it must sound. "say", when it is there, is a hint for the voice.
   All 36 are real words, said the normal way. Watch these:
   - bow is /boʊ/ and bows is /boʊz/ (the bow that shoots; rhymes with go). Never the bow that rhymes with cow.
   - uses is /ˈjuzɪz/ (YOO-ziz, the action: "she uses it").
   - jammed and slowed are one beat.
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 564 "en" clips" (it was 528). None of the 36 new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest".
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-372: Vault Gate card word clips (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 564 clips and words/ closed.
2. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

CLAUDE TESTS AFTER:
words2 gains exactly the 36 keys; words/ unchanged; check:audio; every card word has a clip; rebuild the listening page and the learning card page (stage 4).

---

## S-373: Chrono Tower, Vault Guardian and Tomb Swarm

Status: built, tested (Test 165, Studio ffe90cd). Do not run again.
Prewritten code: yes, [studio-code/S-373](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-373)
Goes with: W7-L1 stage 5 (Build B, World). First in the batch. No sync.

Why: The new tower and the two new creatures of World 7, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-373: Chrono Tower, Vault Guardian and Tomb Swarm. Do only this task. S-369 must already be built.

This is prewritten code: copy studio-code/S-373 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/balance/sim.ts, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts: use the .edits.txt file with the same name.
Do not copy S-373.patch or s373_375.test.mts.
Leave alone: every other file. The three sprites are already in src/assets/images; do not change them. Every older level, tower and creature must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Chrono Tower: at most 2 on the field. It slows ground and flying creatures in its ring to half speed and does a little damage. Its two specialties are Time Lock (stops the ring for a moment, every 5 seconds) and Decay Field (much more damage). (Claude, Dec 22, S-373)
- The Vault Guardian is made of stone: arrows and Rail shots do nothing to it, cannons and other plain blasts do little, and light, flames and zaps work best. (Mr. Scott and Claude, Dec 22, S-373)
- When two roads start at one rift, the game draws one rift and gives no "new rift" warning for the second road. (Claude, Dec 22, S-373)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-373: Chrono Tower, Vault Guardian and Tomb Swarm (studio-code/S-373)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-374.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-373; s373_375.test.mts after S-375; golden plans 0 moved.

---

## S-374: Vault Gate map, waves and health

Status: built, tested (Test 165, Studio ffe90cd). Do not run again.
Prewritten code: yes, [studio-code/S-374](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-374)
Goes with: W7-L1 stage 5 (Build B, World). Run after S-373. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-374: Vault Gate map, waves and health. Do only this task. S-373 must already be built.

This is prewritten code: copy studio-code/S-374 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-374.patch.
Leave alone: every other file. The Vault Gate painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Vault Gate map, as sketched and painted (Mr. Scott, Dec 22): one vault gate at the top; the road forks around a sunken floor and joins again. Creatures walk out of the gate and take turns going west and east. No tower stands on water, puddles included. (S-374)
- Vault Gate health: Easy 0.20, Normal 0.30, Hard 0.36, Expert 0.32; 760 start crystals; full trap power. Easy has its own wave list. The Drone Swarm specialty opens here. (Claude, Dec 22, smart plans on the traced map, S-374)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-374: Vault Gate map, waves and health (studio-code/S-374)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Vault Gate: one purple rift inside the gate at the top, a road that splits around the water and joins again, and "Rift Anchor 20/20" at the bottom.
3. Start a wave: creatures take turns, some west and some east. No "new rift" warning shows.
4. Try to place a tower on the water: it is not allowed.
5. Do not sync yet. Run S-375.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-374; Lab on the built level: plan A Expert 8 of 8, ground-hold passes; tools/studio-tests/w7l1/w7l1_play.py.

---

## S-375: Vault Gate scout reports

Status: built, tested (Test 165, Studio ffe90cd). Do not run again.
Prewritten code: yes, [studio-code/S-375](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-375)
Goes with: W7-L1 stage 5 (Build B, World). Run after S-374. Sync now.

Why: Six scout reports, each with a cause and effect question.

PASTE INTO AI STUDIO:

```
Task S-375: Vault Gate scout reports. Do only this task. S-374 must already be built.

This is prewritten code: copy studio-code/S-375 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-375.patch.
Leave alone: every other file. Every older level's scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 scout reports ask about cause and effect: why something happens, what will happen, which creature does it, and what the reader must use. No kind comes twice in a row. Hide the report for a bonus works as in World 6. (Claude, Dec 22, S-375)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-375: Vault Gate scout reports (studio-code/S-375)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Vault Gate to Wave 2: a scout report opens and asks "Why can the swarm pass the giants? The swarm is ...".
3. **Sync now.** Then run S-376.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-375; s373_375.test.mts 7 of 7; w7l1_play.py at both sizes.

---

## S-376: Vault Gate looks

Status: built, tested (Test 165, Studio ffe90cd). Do not run again. One fix follows: S-379
Prewritten code: no
Goes with: W7-L1 stage 5. Run after S-375 is synced. Sync now.

Why: Mr. Scott asked for the Chrono ring to look cool. Claude's code draws a plain, faint clock face. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-376: Vault Gate looks. Do only this task. S-375 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-373 look".
1. The Chrono Tower's ring (def.type === 'chrono'). Make it look like a big old clock lying on the stone floor: a thin old-gold rim, twelve hour marks, a small gear pattern near the middle that is easy to see through, and one slow hand with a soft trail of light behind it. The hand takes 12 seconds for one full turn, the same as now. The road, the creatures and the health bars must stay easy to see through the ring. Two rings can overlap: keep both faint enough to read.
2. Slowed creatures (cr.chronoTimer above 0): a soft pale-gold tint, with two or three tiny gold specks that drift slowly down around them.
3. Time Lock (specialty A). A stopped creature (cr.timeLocked) stands completely still in a pale gold tint, with a thin gold ring at its feet. When the ring stops time, the clock hand rests for that moment and then moves on. No ice and no blue.
4. Decay Field (specialty B). The rim and hand turn rust orange, and small rust flecks drift off the creatures inside.
5. The Vault Guardian. A slow, heavy walk: a small dip at each step and a little stone dust at its feet. When an arrow or a Rail shot does nothing to it ("NO HARM"), a few grey stone chips bounce off, at most once every 0.5 seconds for each giant.
6. The Tomb Swarm. Quick, low scuttling steps, each bug a little out of step with the others.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): a plain still ring with no hand, no trail and no specks, flecks, dust or chips; the tints stay. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and draw the clock face once to an offscreen canvas and reuse it.
Do not change any damage, range, timing, slow, freeze, target, health, number, creature, wave, sound or word. Do not move the Rift Anchor badge or the Rift label. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-376: Vault Gate looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Vault Gate on Easy and build a Chrono Tower: a gold clock lies on the floor with one slow hand, and creatures inside move at half speed. Nothing flashes.
3. You like how it looks. If one thing is off, tell AI Studio directly.
4. **Sync now.** Then tell Claude.

CLAUDE TESTS AFTER:
Diff is drawing only; s373_375.test.mts; w7l1_play.py at both sizes, normal and calm motion; frames of the ring checked for flicker; drawing time.

---

## W6-L5 Overlord Spire: the Words batch and the World batch (stage 2, Dec 22)

The World 6 boss level. Run one prompt at a time, in this order.

**Words batch (done, Test 161, Dec 22)**
1. **S-359** (the level, its words and locks). No sync.
2. **S-360** (battle orders and the Rift Seal). No sync.
3. **S-361** (five new word clips). **Sync now.**

**World batch (done, Test 162, Dec 22)**
1. **S-362** (Orbital Laser, Escort Gunship, the Overlord). No sync.
2. **S-363** (map, waves and health). No sync.
3. **S-364** (scout reports). **Sync now.**
4. **S-365** (how the beam, the boss and the gunships look). **Sync now.**
5. **S-366** (a full stop never drops to a line by itself). **Sync now.**

**Fixes batch (done, Test 163, Dec 22)**
1. **S-367** (the Overlord's ring stops flickering). **Sync now.**

The level is closed (Dec 22). The boss victory video comes later, when Mr. Scott has clips for it.

---

## S-367: The Overlord's shell ring stops flickering

Status: built, tested (Test 163, Studio cfc7afe). Do not run again.
Prewritten code: yes, [studio-code/S-367](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-367)
Goes with: W6-L5 stage 7 (Build C, Fixes). Sync now.

Why: With many towers firing, the blue ring around the Overlord brightens over and over, up to 4 times a second at 2x speed. Flicker can bother students, and the game's rule is no flashing.

PASTE INTO AI STUDIO:

```
Task S-367: the Overlord's shell ring brightens at most once a second. Do only this task. S-366 must already be built.

This is prewritten code: copy studio-code/S-367 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt.
Leave alone: every other file and every other look. No damage, health, timing, target, word or sound changes.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Overlord's shell ring brightens softly at most once a second of real time, at any battle speed, and stays steady in calm motion. (Claude, Dec 22, S-367)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-367: the Overlord's shell ring brightens at most once a second (studio-code/S-367)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.** Then play Overlord Spire on Normal and on Expert, and read 10 words on the mic.
3. In the Final Wave, the blue ring around the Overlord stays calm while your towers fire.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-367; w6l5/s365_looks.py part r; w6l5_play.py part b.

---

## S-359: Overlord Spire words and locks

Status: tested (Test 161, Studio 302a0b8). Do not run again.
Prewritten code: yes, [studio-code/S-359](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-359)
Goes with: W6-L5 stage 3 (Build A, Words). First in the batch.

Why: World 6 taught one way to split a word in each level. The boss mixes all four, with words students have already met.

PASTE INTO AI STUDIO:

```
Task S-359: Overlord Spire words and locks. Do only this task.

This is prewritten code: copy studio-code/S-359 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/TitleScreen.tsx, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-359.patch.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before. The Overlord Spire painting and its three sprites are already in src/assets/images; do not change them.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 Level 5 is Overlord Spire, the World 6 boss. It reviews every way to split a word. Its 64 words and 12 runes all come from W6-L1 to W6-L4, from Claude's list only. Four Rift Locks: VC/CV (with compounds and VCCCV words), open (with the flex), c + le, and long word (with V/V). (Claude, Dec 22, S-359)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-359: Overlord Spire words and locks (studio-code/S-359)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 6 shows Level 5, Overlord Spire, as a boss level. It looks like Storm Gantry until S-363. That is fine.
3. Start it: the four locks say VC/CV, open, c + le and long word. Read one word: its lock fills by one.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-359; s359_360.test.mts after S-360.

---

## S-360: Overlord Spire battle orders and Rift Seal

Status: tested (Test 161, Studio 302a0b8). Do not run again.
Prewritten code: yes, [studio-code/S-360](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-360)
Goes with: W6-L5 stage 3. Run after S-359.

Why: 48 battle orders, and the World 6 passage students read to close the rift.

PASTE INTO AI STUDIO:

```
Task S-360: Overlord Spire battle orders and Rift Seal. Do only this task. S-359 must already be built.

This is prewritten code: copy studio-code/S-360 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/riftSeal.ts: use the .edits.txt file with the same name.
Do not copy S-360.patch or s359_360.test.mts.
Leave alone: every other file. Every older level's orders and Seals must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Overlord Spire cards call the Skyport Overlord "the overlord", the Escort Gunship "the escort", the Orbital Laser "the sky beam" or "the beam", the Rift Anchor "the beacon", and the level "the fortress". No card says gun, tower, mech, missile, drone or orbital. The World 6 Rift Seal is "The Fortress Went Dark". (Claude, Dec 22, S-360)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-360: Overlord Spire battle orders and Rift Seal (studio-code/S-360)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Overlord Spire to Wave 3: a Battle Order opens, and its words can be tapped and heard.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-360; s359_360.test.mts.

---

## S-361: Five new clips for the Overlord Spire cards

Status: tested (Test 161, Studio 302a0b8). Do not run again.
Prewritten code: no (audio only)
Goes with: W6-L5 stage 3. Run after S-360. Sync now.

Why: Every card word can be tapped and heard. Five words in the orders, scout reports, Intel cards and the Seal have no clip yet. Everything else is recorded already.

PASTE INTO AI STUDIO:

```
Task S-361: record 5 new word clips into words2. Audio only: change no code. Do only this task. S-360 must already be built.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda, American English, one word, normal speed, no pause in the middle. Give the voice the real word in the first column. Save each clip under that word.

| Word | How it sounds | IPA | Must NOT sound like |
| alone | uh-LOHN (LOHN rhymes with bone) | /əˈloʊn/ | along, a loan (two words) |
| behind | bih-HYND (HYND rhymes with find) | /bɪˈhaɪnd/ | be hind (two words), beyond |
| escort | ESS-kort, stress on the first part (the noun, "an escort") | /ˈɛskɔɹt/ | ess-KORT (stress on the second part) |
| overlord | OH-ver-lord, stress on the first part | /ˈoʊvɚlɔɹd/ | over lord (two words), overload |
| zigzag | ZIG-zag, stress on the first part | /ˈzɪgzæg/ | zig zag (two words) |

Record with the process in docs/VOICE-RECORDING.md. The blind check must hear the word itself with the stress shown. Up to 5 tries per word; if a word still fails, leave it out, finish the rest and name it in your reply.
In your reply, list each word with what the blind check heard and how many tries it took.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append the 5 takes to the end of public/assets/audio/words2/sprite.mp3 and add their 5 entries to public/assets/audio/words2/manifest.json. Do not move any other clip.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 364 "en" clips". None of the 5 words may appear on a FAIL line.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-361: recorded alone, behind, escort, overlord and zigzag in words2 (Overlord Spire cards)" with the check:audio summary and what the blind check heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 364 clips and words/ closed.
2. AI Studio's reply lists all 5 words.
3. **Sync now.** Then go on to S-362.

CLAUDE TESTS AFTER:
words2 gains exactly the 5 words at its end, nothing else moved; words/ unchanged; check:audio; s359_360.test.mts with CLIPS=1, 9 of 9; rebuild the listening page (5 under Changed only).

---

## S-362: Orbital Laser, Escort Gunship and the Skyport Overlord

Status: tested (Test 162, Studio 68072c6). Do not run again.
Prewritten code: yes, [studio-code/S-362](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-362)
Goes with: W6-L5 stage 5 (Build B, World). Run after S-361 is synced.

Why: World 6's last tower, a heavy flier and the World 6 boss.

PASTE INTO AI STUDIO:

```
Task S-362: Orbital Laser, Escort Gunship and the Skyport Overlord. Do only this task. S-360 must already be built.

This is prewritten code: copy studio-code/S-362 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-362.patch or s362_364.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before. The pictures are already in src/assets/images; do not change them.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Orbital Laser reaches the whole map (reach 30), ground and air, laser damage (it passes a shell; a metal coat cuts it). It holds one target and burns harder with each hit, and it starts on "strong". Sweeping Orbit and Focused Orbit both open with the tower. (Claude, W6-L5 brief, S-362)
- The Skyport Overlord has 3,600 health, a metal coat and a shell, and nothing can hold it in place. Escort Call: at two thirds and at one third of its health it sends out 2 Escort Gunships; no shell pulse. The same rule runs in the Balance Lab. (Mr. Scott, Dec 21, S-362)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-362: Orbital Laser, Escort Gunship and the Skyport Overlord (studio-code/S-362)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Overlord Spire still looks like Storm Gantry until S-363. That is fine.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-362; s362_364.test.mts after S-364; golden plans 0 moved.

---

## S-363: Overlord Spire map, waves and health

Status: tested (Test 162, Studio 68072c6). Do not run again.
Prewritten code: yes, [studio-code/S-363](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-363)
Goes with: W6-L5 stage 5. Run after S-362.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-363: Overlord Spire map, waves and health. Do only this task. S-362 must already be built.

This is prewritten code: copy studio-code/S-363 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-363.patch.
Leave alone: every other file. The Overlord Spire painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Overlord Spire (W6-L5) map, as sketched and painted (Mr. Scott, Dec 21 and 22): one road from the gate down four terraces to the signal lamp (the Rift Anchor). The open sky, the fortress and the lamp take no tower. No bridges.
- The Overlord comes near the end of the Final Wave, fifth of six groups, with Jet Troopers right behind it. (Mr. Scott, Dec 21, S-363)
- Overlord Spire health: Easy 0.20, Normal 0.42, Hard 0.38, Expert 0.38; 820 start crystals; full trap power. Easy has its own wave list at 0.6 of every count. The Rift Anchor badge sits below the lamp and the Rift label sits to the right of the gate. (Claude, Dec 22, smart plans on the traced map, S-363)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-363: Overlord Spire map, waves and health (studio-code/S-363)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Overlord Spire: you see the fortress gate at the top, one road back and forth down four terraces, and the lamp at the bottom with "Rift Anchor 20/20" below it.
3. Try to place a tower on the clouds: it says "No tower can stand in open sky".
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-363; Lab BUILT=1 plan A Expert 8 of 8; w6l5_play.py.

---

## S-364: Overlord Spire scout reports

Status: tested (Test 162, Studio 68072c6). Do not run again.
Prewritten code: yes, [studio-code/S-364](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-364)
Goes with: W6-L5 stage 5. Run after S-363. Sync now.

Why: Six scout reports a battle, each with its own question. Wave 7 has two texts, with and without the Overlord.

PASTE INTO AI STUDIO:

```
Task S-364: Overlord Spire scout reports. Do only this task. S-363 must already be built.

This is prewritten code: copy studio-code/S-364 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-364.patch.
Leave alone: every other file. Every older level's scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Overlord Spire scout reports use the World 6 question kinds. Wave 7 has two texts (with the overlord when the locks are full, without it when they are not) that share one question and one answer. (Claude, Dec 22, S-364)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-364: Overlord Spire scout reports (studio-code/S-364)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Overlord Spire to Wave 2: a scout report opens and asks "What will the escort follow?".
3. **Sync now.** Then run S-365.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-364; s362_364.test.mts 6 of 6; w6l5_play.py at both sizes.

---

## S-365: Overlord Spire looks

Status: tested (Test 162, Studio 68072c6; S-367 fixes the shell ring). Do not run again.
Prewritten code: no
Goes with: W6-L5 stage 5. Run after S-364 is synced. Sync now.

Why: Claude's code draws a plain beam and stands the boss on its picture. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-365: Overlord Spire looks. Do only this task. S-364 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts.
1. The sky beam (drawSkyBeams). It comes straight down from the top of the screen onto the creature it holds, and it follows that creature. Make it look like one strong blue and white beam with a soft glow and a small ring of light where it lands. It must keep getting wider as def.beamStacks goes up, and stay thin enough to see the creature under it. The jumps of Sweeping Orbit (hop 1 and 2) stay thinner than the first beam. The beam is steady: it never blinks, and it never fades in and out over and over.
2. The Orbital Laser. While its beam is on, the dish glows softly in the same blue. It must be easy to tell which tower owns the beam: draw a thin, faint blue line from the dish straight up to the top of the screen.
3. The Skyport Overlord (sprite_skyport_overlord_1797947532384.jpg). It walks slowly and heavily, and its cape sways a little. Draw a thin blue shell ring around its body, like the other shelled creatures, so a student can see it has a shell. When a hit is cut by the shell, the ring brightens softly for about 0.3 seconds. Do not start a new brightening until the last one has ended.
4. Escort Call. When the Overlord sends out its two Escort Gunships, they fly out from behind its back, one to each side, and reach their places in about 0.6 seconds. This is drawing only: use a drawing offset that shrinks to zero, and change no creature's place, path or speed. Keep the words "ESCORT CALL!" above the boss.
5. The Escort Gunship (sprite_escort_gunship_1797947531530.jpg). It hovers with a gentle bob, and its two turbines spin.
6. When the Overlord falls, it drops to one knee and breaks apart over about 1 second with a soft blue glow. No white screen and no flash.
No flashing: nothing may blink or flash the screen. Follow the calm motion setting (this.isCalmMotion()): one beam width, no cape sway, no bob, no turbine spin, and the gunships appear in their places. Keep it light enough for a school Chromebook: no new blur filters, and no new shadowBlur on anything drawn every frame.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not move the Rift Anchor badge, the Rift label or the boss's name bar. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-365: Overlord Spire looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Overlord Spire on Easy and build an Orbital Laser: a steady beam comes down from the sky onto a creature and slowly gets wider. Nothing flashes.
3. Fill the four locks and reach the Final Wave: the Overlord has a thin blue ring. As its health drops, "ESCORT CALL!" shows and two gunships fly out, twice.
4. **Sync now.** Then run S-366.

CLAUDE TESTS AFTER:
Diff is drawing only; s362_364.test.mts; w6l5_play.py at both sizes, normal and calm motion.

---

## S-366: A full stop never drops to a line by itself

Status: tested (Test 162, Studio 68072c6). Do not run again.
Prewritten code: no (small display change)
Goes with: found while testing Overlord Spire; it helps every level. Run last. Sync now.

Why: A lone full stop at the start of a line is confusing for a student who is learning to track text. Claude tested this way of fixing it on a sample page: 10 lone marks at 107 widths before, none after.

PASTE INTO AI STUDIO:

```
Task S-366: a full stop or comma never drops to a line by itself. Do only this task.

The problem: on the reading cards each word is a button and the mark after it is a separate piece of text. When a line is full, the browser can put the full stop alone on the next line. It shows now in the Overlord Spire Rift Seal: "Then the overlord came out of the gate, huge and slow" and then "." on its own line, at the 1093 x 614 window size.

Files to change: src/components/RiftSealScreen.tsx, src/components/BattleOrderCard.tsx, src/components/ScoutReportCard.tsx, docs/SESSION-LOG.md.
In each place where these files draw the tokens of a sentence (toks.map, checkSentenceTokens.map, tokens.map and the same pattern elsewhere in the three files):
- When the token after a word starts with punctuation, split that token into the marks before its first space and the rest.
- Wrap the word and those marks together in one <span> with the class "whitespace-nowrap". Draw the rest, with its space, right after the span.
- Do the same for a blank ("_____") and for a filled-in word, so their full stop stays with them too.
- When the marks come before a word (an opening quote mark), leave them as they are.
Change only how the pieces are grouped on the screen. Keep every word its own button, and keep every key, click handler, data-testid, color, size, highlight and missed-word mark.

Leave alone: every other file, all passage text, sealTokens and the other token functions, speech checking, scoring, Spanish supports, save data.

Must keep working: tapping any word to hear it; the reading highlight; the missed-word underline after reading aloud; the missing-word checks; the hide-the-report bonus.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-366: punctuation stays with its word on the Seal, order and scout cards."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open any Battle Order or scout report: tap a word and hear it, as before.
3. **Sync now.** Then tell Claude.

CLAUDE TESTS AFTER:
No mark sits alone at the start of a line on any World 6 card or the W6-L5 Seal, at both window sizes; taps, highlights and tap checks as before; w6l5_play.py, w6l4_play.py.

---

## Skyport Docks and Hangar Nine: four new tap choices (Dec 21, Test 159)

Run in this order, one at a time:
1. **S-357** (four new clips). Sync now.
2. **S-358** (four word rows change; prewritten). Sync now.
3. Tell Claude. Claude checks both and rebuilds the listening page; then you listen to the four under Changed only.

---

## S-357: Record four new tap choice clips

Status: built, tested (Studio 9265f23, Dec 22, Test 160 passes; Mr. Scott listened Dec 22: all four sound fine)
Prewritten code: no (audio only)
Goes with: S-358 (the rows that use them). Mr. Scott's listening list, Dec 21. Sync now.

Why: sangstorm, chelter, collact and soalid still sound like the real word after 5 tries each in S-355. Reading call (Claude): each gets a new choice that keeps its level's choice rule and has no real word close by for the voice to slide into. The key spelling is never shown to students (tap choices are sound buttons), so only the sound matters.

PASTE INTO AI STUDIO:

```
Task S-357: record 4 new word clips into words2. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Give the voice ONLY the text in the "Say this" column, exactly as written, never the key spelling. Capital letters mark the loud part. Save each clip under the key name in the first column, exactly as it is.

Voice Leda, American English, one word, normal speed, no pause in the middle. All 4 use Leda: each sits on a card beside a Leda clip (BUILD.md, word clip voices).

| Key name | Say this | Must sound like | Must NOT sound like |
| sankstorm | SANK-storm | SANK (as in "the ship sank") + storm | sandstorm, sondstorm |
| shelper | SHELL-per | SHELL (as in "sea shell") + per (as in "paper") | shelter, helper |
| colluct | kuh-LUKT | kuh + LUKT (LUCK, as in "good luck", + t) | collect |
| sohlid | SOH-lid | SOH (as in "so") + lid (as in "a box lid") | solid, salad |

Record with the process in docs/VOICE-RECORDING.md, with these changes:
- Skip Step 1. Go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column).
- Step 3, strict: the blind check must match the "Must sound like" column part by part. Reject a take if any part has a different vowel, a missing or extra consonant, or a pause in the middle. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
In your reply, list each key with the blind check's spelling and IPA and how many tries it took.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append the 4 takes to the end of public/assets/audio/words2/sprite.mp3 and add their 4 entries to public/assets/audio/words2/manifest.json. Do not move any other clip.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3927 "en" clips" and "words2/sprite.mp3: 359 "en" clips". None of the 4 keys may appear on a FAIL line.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-357: recorded sankstorm, shelper, colluct and sohlid in words2 (new tap choices for S-358)" with the check:audio summary and what the blind check heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 359 clips and words/ closed.
2. AI Studio's reply lists all 4 keys, none heard as a "Must NOT" word.
3. Sync now. Then run S-358.

CLAUDE TESTS AFTER:
words2 gains exactly the 4 keys at its end, nothing else moved; words/ unchanged; check:audio.

---

## S-358: Swap four tap choices the voice could not say

Status: built, tested (Studio f02d5b6, Dec 22, Test 160 passes; Mr. Scott listened Dec 22: all four sound fine)
Prewritten code: yes, [studio-code/S-358](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-358) (tested on a scratch copy of 98a714c)
Goes with: S-357 (clips first). Sync now.

Why: see S-357. sandstorm, shelter and collect are in Skyport Docks; solid is in Hangar Nine.

PASTE INTO AI STUDIO:

```
Task S-358: swap four tap choices (three in Skyport Docks, one in Hangar Nine). Prewritten: copy studio-code/S-358/edits.txt from jimmaoscott-lang/rift-runners exactly. Do only this task.

File to change: src/data/level1.ts (one row each for sandstorm, shelter and collect in W6_L1_REAL_WORDS and for solid in the Hangar Nine real words), docs/SESSION-LOG.md.
Leave alone: every other row, all audio, src/lib/, src/game/, the Lab, save data.

Apply the 4 edits in studio-code/S-358/edits.txt in order. Each FIND text appears exactly once in src/data/level1.ts; replace it with the REPLACE text exactly. If a FIND text is not found exactly once, stop and tell Mr. Scott.

After the edits:
- sandstorm's choices are sondstorm and sankstorm.
- shelter's choices are sholter and shelper.
- collect's choices are colluct and colpect.
- solid's choices are sohlid and sobid.
- sangstorm, chelter, collact and soalid appear nowhere in src/.

Must keep working: every Skyport Docks and Hangar Nine word and tap choice plays its clip; speech checking; Spanish supports; save data; every other level unchanged.

Run npm run check:audio (no FAIL line may name sankstorm, shelper, colluct or sohlid), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-358: tap choices sankstorm, shelper, colluct (Skyport Docks) and sohlid (Hangar Nine) replace sangstorm, chelter, collact and soalid (studio-code/S-358)".
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now, then tell Claude.

CLAUDE TESTS AFTER:
level1.ts equals the edits applied to the S-357 build (only the four rows); check:audio; w6l1_play.py and w6l2_play.py at both sizes; rebuild the listening page (the four new clips show under Changed only; the four old ones are hidden as unused).

---
## Storm Gantry: swap three made-up words, 13 clips from the full listening check (stage 7, Dec 21, Tests 155 and 156)

Run in this order, one at a time:
1. **S-354** (four new clips and one BUILD.md decision). Sync now.
2. **S-355** (13 clips from the full listening check). Sync now.
3. **S-356** (three word rows change; prewritten). Sync now.
4. About 5 minutes later, open the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only, Copy my list, and tell Claude.

---

## S-354: Four clips for the swapped Storm Gantry words, and the clip voices decision

Status: built, tested (Studio a38bd0c, Dec 21, Test 157)
Prewritten code: no (audio and one BUILD.md line)
Goes with: Mr. Scott's listening after S-353, Dec 21 (cruntifesp still says "tee"; anergy was not redone). W6-L4 stage 7. Sync now.

Why: the voice could not say two made-up words. Claude replaces them (S-356): the rune crundofesp takes the place of cruntifesp, and the choice onergy takes the place of anergy. This prompt records their four clips first, so the game never has a word without a clip. It also writes Mr. Scott's Dec 21 decision on clip voices into BUILD.md.

PASTE INTO AI STUDIO:

```
Task S-354: record 4 new clips in words2 and add one line to BUILD.md. Change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json (4 new "en" entries only), BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips. Never touch public/assets/audio/words/: it is closed (S-337).

Step 1. Record these 4 clips. Do NOT give the voice the key spelling. Give the voice ONLY the text in the "Say this" column, exactly as written. Capital letters mark the loud part. Save each clip under the key name in the first column, exactly as it is.

Voice Leda, American English, one word, normal speed, no pause in the middle. Voice rule: crundofesp, crandofesp and crunlofesp sit on one word card, so all three must use the same voice. If Leda cannot say one of them right after 3 tries, record all three with one other clear voice and say which voice in your reply. onergy must use Leda (energy beside it is Leda).

| Key name | Say this | Must sound like | Must NOT sound like |
| onergy | ON-er-jee | ON (as in "on and off") + er + jee | energy, anergy |
| crundofesp | KRUN-doe-fesp | KRUN (rhymes with "run") + doe (as in "toe") + fesp | cruntifesp, krun-dee-fesp, krun-duh-fesp |
| crandofesp | KRAN-doe-fesp | KRAN (rhymes with "ran") + doe + fesp | crundofesp |
| crunlofesp | KRUN-low-fesp | KRUN + low (as in "slow") + fesp | crundofesp |

Check each take before packing: have the model write down what it hears. Reject any take it writes as a word in the "Must NOT sound like" column, and record it again. In your reply, list each key with what the model heard and the voice used.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append the 4 new takes to the end of public/assets/audio/words2/sprite.mp3 and add the 4 manifest entries; do not move any other clip.

Step 2. Add this line to the end of the "Mr. Scott's decisions" list in BUILD.md, word for word:
- Word clip voices (Mr. Scott, Dec 21; S-353): a word clip may use a voice other than Leda if it sounds good and is easy to understand. Claude's rule for reading: on one word card, the word and its tap choices use the same voice, so a student cannot pick the answer by the voice. A re-take of one choice therefore uses the voice of the word beside it (Leda for every clip recorded so far).

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes and "words2/sprite.mp3: 349 "en" clips". None of the 4 keys may appear on any FAIL line.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-354: 4 clips in words2 for the swapped Storm Gantry words (onergy, crundofesp, crandofesp, crunlofesp); BUILD.md decision on word clip voices" with the check:audio summary and what the model heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 349 clips.
2. AI Studio's reply lists all 4 keys, none heard as a "Must NOT" word, and names the voice for each.
3. Sync now. Then run S-355.

CLAUDE TESTS AFTER:
words2 manifest gains exactly the 4 keys, no other clip moved, words/ unchanged; the BUILD.md line word for word; check:audio; clipsim.py on the 4.

---

## S-355: Re-record 12 clips from Mr. Scott's full listening check, and record kagleb

Status: built in part (Studio 3a49fc1, Dec 21, Test 158: 7 of 13 in; sangstorm, chelter, collact, prottect, soalid and skyscroper failed 5 tries and get new choices instead)
Prewritten code: no (audio only)
Goes with: Mr. Scott's listening list, Dec 21 (his check of every clip, in the jimmaoscott browser). Sync now.

Why: Mr. Scott marked these Wrong. Most are tap choices one sound away from a real word (ansect, ampact, chelter, collact, prottect, soalid, skyscroper, alkitude, sangstorm), so the voice likely read the real word, as in S-325 and S-353. The voice reads a hint spelling only, and the model checks each take. Ten of them are in the closed words file: their new takes go to words2, and their entries leave the words manifest (BUILD.md, S-337). kagleb is new: S-356 makes it kagteb's choice in place of kagdeb.

PASTE INTO AI STUDIO:

```
Task S-355: re-record 12 word clips and record 1 new clip, all into words2. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/words/manifest.json (remove 10 entries only), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips. Never change public/assets/audio/words/sprite.mp3: it is closed (S-337).

Give the voice ONLY the text in the "Say this" column, exactly as written, never the key spelling. Capital letters mark the loud part. Save each clip under the key name in the first column, exactly as it is.

Voice Leda, American English, one word, normal speed, no pause in the middle. All 13 use Leda: each sits on a card beside a Leda clip (BUILD.md, word clip voices).

| Key name | Now in | Say this | Must sound like | Must NOT sound like |
| rairm | words | RARE-m | RARE (as in "rare") + m, one beat | reerm, rarm |
| plastic | words | plastic | PLASS + tick | plostic |
| sangstorm | words | SANG-storm | SANG (as in "sang a song") + storm | sandstorm |
| ansect | words | AN-sekt | AN (as in "and") + sekt | insect |
| ampact | words | AM-pakt | AM (as in "ham") + pakt | impact |
| chelter | words | CHELL-ter | CH (as in "chair") + ELL + ter | shelter |
| collact | words | kuh-LAKT | kuh + LAKT (rhymes with "act") | collect |
| jondig | words | JAHN-dig | JAHN (as in "John") + dig | jundig |
| prottect | words | PRAHT-ekt | PRAHT (rhymes with "hot") + ekt | protect |
| soalid | words | SOLE-id | SOLE (as in "shoe sole") + id | solid |
| skyscroper | words2 | SKY-skroh-per | SKY + skroh (as in "grow") + per | skyscraper |
| alkitude | words2 | AL-kih-tood | AL + kih + tood (as in "food") | altitude |
| kagleb | new | KAG-leb | KAG (as in "bag") + leb (as in "web") | kagteb, kagdeb |

Record with the process in docs/VOICE-RECORDING.md (S-354), with these changes:
- Skip Step 1 for these 13. The standard voice already misread most of them, so go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column).
- Step 3, stricter: the blind check must match the "Must sound like" column part by part, not only avoid the "Must NOT" words. Reject a take if any part has a different vowel (for example "kroon" where the column says KRUN, or "uh" where it says AM), a missing or extra consonant, or a pause in the middle. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
In your reply, list each key with the blind check's spelling and IPA, which step recorded it, and how many tries it took.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append the 13 new takes to the end of public/assets/audio/words2/sprite.mp3. For skyscroper and alkitude, point their words2 entries at the new takes. For the 10 keys marked "words", add words2 entries and delete their entries from public/assets/audio/words/manifest.json (a key may be in only one manifest). Add kagleb to words2. Do not move any other clip. Old takes stay in the files, unused.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes, "words/sprite.mp3: 3922 "en" clips" and "words2/sprite.mp3: 360 "en" clips". None of the 13 keys may appear on a FAIL line, and no line may say a key is in both manifests.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-355: re-recorded rairm, plastic, sangstorm, ansect, ampact, chelter, collact, jondig, prottect, soalid, skyscroper and alkitude in words2 (10 moved out of the words manifest) and recorded kagleb (Mr. Scott's full listening check)" with the check:audio summary and what the model heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 360 clips and words/ closed.
2. AI Studio's reply lists all 13 keys, none heard as a "Must NOT" word.
3. Sync now. Then run S-356.

CLAUDE TESTS AFTER:
words2 gains exactly the 10 moved keys and kagleb, and skyscroper and alkitude point at new takes; the words manifest lost exactly those 10; words/sprite.mp3 unchanged; check:audio; clipsim.py on the 12 re-takes against their real words.

---

## S-356: Swap three made-up tap words the voice could not say

Status: built and tested (Studio 98a714c, Dec 21, Test 158)
Prewritten code: yes, [studio-code/S-356](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-356) (tested on a scratch copy of 18fda22)
Goes with: S-354 and S-355 (clips first). W6-L4 stage 7. Sync now.

Why: the voice kept saying "tee" in cruntifesp and read anergy as energy; in Skyport Docks, kagdeb could not be heard apart from kagteb (t and d blur after g). Reading call (Claude): the rune becomes crundofesp (crun | do | fesp), whose open part o says its name in every voice; the energy choice becomes onergy, which still changes the strong first part; kagteb's choice kagdeb becomes kagleb.

PASTE INTO AI STUDIO:

```
Task S-356: swap three word rows (two in Storm Gantry, one in Skyport Docks). Prewritten: copy studio-code/S-356/edits.txt from jimmaoscott-lang/rift-runners exactly. Do only this task.

File to change: src/data/level1.ts (one row each in W6_L4_REAL_WORDS, W6_L4_RUNES and W6_L1_RUNES), docs/SESSION-LOG.md.
Leave alone: every other row, all audio, src/lib/, src/game/, the Lab, save data.

Apply the 3 edits in studio-code/S-356/edits.txt in order. Each FIND text appears exactly once in src/data/level1.ts; replace it with the REPLACE text exactly. If a FIND text is not found exactly once, stop and tell Mr. Scott.

After the edits:
- energy's choices are onergy and enerby.
- The rune crundofesp (tiles crun, do, fesp) has choices crandofesp and crunlofesp, and azureRef crundofesp.
- kagteb's choices are kogteb and kagleb.
- cruntifesp, anergy and kagdeb appear nowhere in src/.

Must keep working: every Storm Gantry word, rune, tile and tap choice plays its clip; speech checking; Spanish supports; save data; every other level unchanged.

Run npm run check:audio (no FAIL line may name onergy, crundofesp, crandofesp, crunlofesp or kagleb), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-356: rune crundofesp replaces cruntifesp, choice onergy replaces anergy (Storm Gantry), choice kagleb replaces kagdeb (Skyport Docks) (studio-code/S-356)".
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now. About 5 minutes later, open the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only: crundofesp, crandofesp, crunlofesp, onergy, kagleb and the 12 re-takes from S-355 show. Mark any that sound wrong, Copy my list, and tell Claude.

CLAUDE TESTS AFTER:
level1.ts equals the scratch copy (only the three rows); s327.test.mts CLIPS=1; clipgap.mts; w6l1_play.py, w6l4_play.py, s327_words_play.py and s333_play.py at both sizes; rebuild the listening page.

---

## Storm Gantry fixes (stage 7, Dec 21, Test 154)

One prompt: S-353, then Sync now. Then open the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only, and listen.

---

## S-353: Seven Storm Gantry clips sound wrong

Status: built and tested (Studio 18fda22, Dec 21; five pass by ear, anergy was skipped and cruntifesp still says "tee": both words are swapped in S-354 and S-356)
Prewritten code: no (audio only)
Goes with: Mr. Scott's stage 4 listening list, Dec 21 (volcano, volpano, cruntifesp, anergy, prasident, hosfital, vaolin). W6-L4 stage 7. Sync now.

Why: Mr. Scott marked these seven Wrong on the listening page. Claude compared each take with the real word beside it. hosfital and prasident sit close to hospital and president, so the voice likely read the real word (the S-325 problem). anergy and the rune cruntifesp are far from their neighbors, so those takes are likely misread another way. Every sound spelling was checked and is right. As in S-325, the voice reads a hint spelling only, and the model checks each take before it is packed.

PASTE INTO AI STUDIO:

```
Task S-353: re-record 7 clips in words2. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json (the "en" entries of these 7 clips only), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips. Never touch public/assets/audio/words/: it is closed (S-337).

Do NOT give the voice the key spelling. Give the voice ONLY the text in the "Say this" column, exactly as written. Capital letters mark the loud part. Save the clip under the key name in the first column, exactly as it is.

Voice Leda, American English, one word, normal speed, no pause in the middle.

| Key name | Say this | Must sound like | Must NOT sound like |
| volcano | vol-KAY-no | vol + KAY (as in "okay") + no | volcono, volpano |
| volpano | vol-PAY-no | vol + PAY (as in "pay day") + no | volcano |
| cruntifesp | krun-tie-fesp | KRUN (rhymes with "run") + tie (as in "neck tie") + fesp | crantifesp, crunlifesp |
| anergy | AN-er-jee | AN (as in "and") + er + jee | energy |
| prasident | PRAZZ-ih-dent | PRAZZ (rhymes with "jazz") + ih + dent | president |
| hosfital | HOSS-fit-ul | HOSS + fit + ul | hospital |
| vaolin | vay-uh-LIN | vay (as in "day") + uh + LIN | violin |

Check each take before packing: have the model write down what it hears. Reject any take it writes as a word in the "Must NOT sound like" column, and record it again. In your reply, list each key with what the model heard.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append the new takes to the end of public/assets/audio/words2/sprite.mp3 and point the 7 manifest entries at them; do not move any other clip. The old takes stay in the file, unused.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio. The summary must show words/ closed at 33162477 bytes and "words2/sprite.mp3: 345 "en" clips". None of the 7 keys may appear on any FAIL line. No FAIL line may begin "FAIL words:" or "FAIL words2:".
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-353: re-recorded volcano, volpano, cruntifesp, anergy, prasident, hosfital and vaolin in words2 from hint spellings (Mr. Scott's Storm Gantry listening list)" with the check:audio summary and what the model heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 345 clips.
2. AI Studio's reply lists all 7 keys, and none was heard as a "Must NOT" word.
3. Sync now. About 5 minutes later, on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only: the 7 redone clips show with the 9 new card words. Mark any that are still wrong, Copy my list, and tell Claude.

CLAUDE TESTS AFTER:
Exactly the 7 manifest entries moved; every other clip and words/ unchanged; check:audio; clipsim.py (tools/studio-tests/w6l4) on the 7 against their real words; s333_play.py and s327_words_play.py at both sizes.

---

## Storm Gantry sound batch: the words pack split (Dec 21, Test 151)

Run in this order, one at a time, and **Sync now after each one**:
1. **S-337** (the split; no new recording). Sync now. Wait about 5 minutes, then check the play link.
2. **S-329** (151 tap choices, into the new file). Sync now.
3. **S-333** (9 card words, into the new file). Sync now.
4. **S-334** (Storm Gantry looks, unchanged, further down this file). Sync now. Then tell Claude for the stage 6 test.

Why the order: S-329 and S-333 add to the new file that S-337 makes. If S-337 is not on GitHub yet, they would have nowhere to go. All other prompts dated Dec 20 (S-330 to S-352) are in and checked.

---

## S-337: Split the words sound into two files

Status: built, checked (Test 152, Studio 1538da6: code equals studio-code/S-337; words/ is the closed file; words2 holds the 185; Storm Gantry words play on the live site)
Prewritten code: yes (studio-code/S-337)
Goes with: Test 150 and Test 151, problem 1 (rank 2). Run first. Sync now.

Why: The GitHub sync stops carrying the words sound file once it is past about 33 MB. It failed three times (S-319 once, S-328, S-335) and gave no error, so every Storm Gantry word, rune and part still plays nothing on the live game. This task closes the big file and starts a second, small one (words2) for Storm Gantry and every later level. Your copy already has the 185 clips, so nothing is recorded again.

PASTE INTO AI STUDIO:

```
Task S-337: split the words sound into two files (words and words2). Prewritten code plus moving 185 clips you already recorded. Do only this task.

Read studio-code/S-337/README.md in the rift-runners repo first.

Code (copy exactly):
1. Apply studio-code/S-337/audio.ts.edits.txt to src/lib/audio.ts: 4 edits, in order. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. If any FIND text is not in the file, stop and tell Mr. Scott.
2. Replace scripts/check-audio.mjs with studio-code/S-337/check-audio.mjs, the whole file, exactly.

Sound files:
3. Make the new folder public/assets/audio/words2/ with two files, sprite.mp3 and manifest.json, holding exactly the 185 Storm Gantry clips: every key in docs/drafts/w6l4-word-ipa.json in the rift-runners repo except _note.
   - Do not record them again. Your own words/sprite.mp3 already holds them (4,363.80 seconds, 34,910,637 bytes; the 185 sit at 4,145.5 to 4,363.3 seconds by your words manifest). Decode each clip by its manifest start and length.
   - Join them in the order of that draft list: 0.3 seconds of quiet first, then each clip followed by 0.3 seconds of quiet. Save the joined sound as one WAV at 24,000 Hz, mono.
   - Encode it once with exactly this command: ffmpeg -i joined.wav -ar 24000 -ac 1 -c:a libmp3lame -b:a 64k public/assets/audio/words2/sprite.mp3
   - Only if a clip is missing or damaged in your copy, record that one clip again exactly as in S-328 (voice Leda, its sound spelling) and tell Mr. Scott which.
   - Write public/assets/audio/words2/manifest.json in the same form as the words manifest: {"sprite":"/assets/audio/words2/sprite.mp3","en":{ key: [start seconds, length seconds], ... },"es":{}}, with each clip's start and length in the new file.
4. In public/assets/audio/words/manifest.json, remove those same 185 keys from "en". Change nothing else in that file.
5. Cut your public/assets/audio/words/sprite.mp3 back to its first 33,162,477 bytes. It must then be exactly the file on GitHub: 33,162,477 bytes and SHA-256 7935828b0108e52549410ffd7cbce4cafe59f39f5caa41f7b7b158956213f2d2. If it does not match, replace it with the GitHub copy: https://raw.githubusercontent.com/jimmaoscott-lang/rift-runners-studio/main/public/assets/audio/words/sprite.mp3
6. From now on public/assets/audio/words/sprite.mp3 is closed: never add, move or re-record anything in it. New word, part, rune and choice clips go at the end of public/assets/audio/words2/sprite.mp3, in its manifest, with the same settings (24,000 Hz, mono, 64 kbps constant bit rate). A clip recorded again goes into words2 and its old entry leaves the words manifest.

Files to change: src/lib/audio.ts, scripts/check-audio.mjs, public/assets/audio/words/manifest.json, public/assets/audio/words/sprite.mp3 (back to the GitHub file), public/assets/audio/words2/sprite.mp3 (new), public/assets/audio/words2/manifest.json (new), BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: every other file in src/, the "es" Spanish clips, the UI sound file and its manifest, every older word clip, speech checking, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md: "Word clips live in two sound files. public/assets/audio/words/sprite.mp3 is closed at 33,162,477 bytes (the GitHub sync drops a sound file past about 33 MB) and is never changed again. Storm Gantry and every later clip goes at the end of public/assets/audio/words2/sprite.mp3 and its manifest (24,000 Hz, mono, 64 kbps constant bit rate); a clip recorded again goes there too and leaves the words manifest. npm run check:audio checks both. (Claude, Dec 21, S-337)"

Then run npm run check:audio. Its summary must show these two lines:
   words/sprite.mp3: 3932 "en" clips, 4145.23s, 33162477 bytes (31.63 MB), closed
   words2/sprite.mp3: 185 "en" clips, ...
No FAIL line may begin "FAIL words:" or "FAIL words2:", and none may name a Storm Gantry key or say "out of bounds", "in both" or "missing from every words manifest". The other FAIL lines (about 211, on older clips) were there before this task; leave them.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-337: words sound split into words and words2 (studio-code/S-337)" with the size in bytes of words2/sprite.mp3.
```

Done when (Mr. Scott checks):
1. Lint and build pass. AI Studio's reply shows the two check:audio lines above, and words/sprite.mp3 is 33,162,477 bytes.
2. Sync now. Wait about 5 minutes, then open https://jimmaoscott-lang.github.io/rift-runners-studio/ and reload once.
3. In Storm Gantry, tap "Hear the word" in the Forge: you hear the word in the recorded voice. Tap the three parts of animal (or any long word): each part plays.
4. In a World 1 level and in Cloud Deck, "Hear the word" still plays.

The AI Studio preview window may play the old way; judge on the play link.

CLAUDE TESTS AFTER:
audio.ts and check-audio.mjs equal studio-code/S-337 applied to 2b5d32c; words/sprite.mp3 on GitHub is the closed file (size and SHA-256); words2 has 185 clips, none in both manifests, every clip inside its file; check:audio on the synced repo; tools/studio-tests/s337/s337.test.mts; s337_play.py and w6l4/s327_words_play.py at both sizes on the live site.

---

## S-329: Storm Gantry clips: tap choices

Status: built, checked (Test 153, Studio 576c04b: 151 choices in words2, nothing moved; live site 20 of 20)
Prewritten code: no (audio only)
Goes with: W6-L4 stage 3. Run after S-337. Sync now.

Why: Students hear each tap choice beside the real word, so every made-up choice needs a voice that differs from the word. These go in the new words2 file, because the old words file no longer syncs.

PASTE INTO AI STUDIO:

```
Task S-329: Storm Gantry tap choice clips, into words2. Audio only: change no code. Do only this task. S-337 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Add them at the end of public/assets/audio/words2/sprite.mp3 and to public/assets/audio/words2/manifest.json, with the same settings as the rest of that file (24,000 Hz, mono, 64 kbps constant bit rate). Never touch public/assets/audio/words/: it is closed (S-337). Do not move or re-record any existing clip.
1. Choice clips, 151. The full list and how each one sounds is docs/drafts/w6l4-choice-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file. Watch these:
   - Each choice is made up and must sound different from its real word. Say exactly the sound spelling.
   - Many long-word choices change one vowel in one part: fantostic is /fænˈtɑstɪk/ ("fan-TOSS-tick"), never "fantastic". talescope is /ˈtæləskoʊp/.
   - Two-vowel choices often read the pair as one sound: quite is /kwaɪt/ (the real word quite), lin is /lɪn/, dite is /daɪt/, crel is /kɹɛl/. Say one beat, never the two-part word.
   - Stress the part after the mark ˈ.
   - Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB.
2. Run npm run check:audio. The summary must show "words/sprite.mp3: ... 33162477 bytes ..., closed" and "words2/sprite.mp3: 336 "en" clips". A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed. No FAIL line may begin "FAIL words:" or "FAIL words2:".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-329: Storm Gantry tap choice clips (words2)" with the size in bytes of words2/sprite.mp3.
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 336 clips and no new clip with a reason other than "extra key".
2. Sync now. Wait about 5 minutes, open the play link and reload once.
3. In Storm Gantry, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
4. Tell Claude, so the listening page can be rebuilt.

CLAUDE TESTS AFTER:
words2 holds all 151 choices after the 185, no clip before them moved, words/ unchanged; check:audio; s327.test.mts with CLIPS=1 (both packs); s337_play.py; merge the choice draft into docs/word-ipa.json; rebuild the listening page and the learning card page (stage 4).

---

## S-333: Nine new clips for the Storm Gantry cards

Status: built, tested (Test 154, Dec 21, Studio f88ac26)
Prewritten code: no (audio only)
Goes with: W6-L4 stage 5. Run after S-329. Sync now.

Why: Nine words in the orders, scout reports and Intel cards have no clip yet. Every card word can be tapped and heard.

PASTE INTO AI STUDIO:

```
Task S-333: nine word clips, into words2. Audio only: change no code. Do only this task. S-337 and S-329 must already be synced.

Voice Leda, as in BUILD.md section 5. Add them at the end of public/assets/audio/words2/sprite.mp3 and to public/assets/audio/words2/manifest.json, with the same settings as the rest of that file (24,000 Hz, mono, 64 kbps constant bit rate). Never touch public/assets/audio/words/: it is closed (S-337). Do not move or re-record any existing clip.
1. buzz: /bʌz/.
2. disaster: /dɪˈzæstɚ/, stress on sas.
3. fix: /fɪks/.
4. gantry: /ˈɡæntɹi/, stress on gan.
5. hornet: /ˈhɔɹnɪt/, stress on hor.
6. lose: /luz/ (rhymes with news).
7. silo: /ˈsaɪloʊ/, stress on si.
8. until: /ənˈtɪl/, stress on til.
9. whole: /hoʊl/.
The same list is docs/drafts/w6l4-card-ipa.json in the rift-runners repo. Clean them the same way as the other word clips.
Then run npm run check:audio. The summary must show words/ closed at 33162477 bytes and "words2/sprite.mp3: 345 "en" clips". A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed. No FAIL line may begin "FAIL words:" or "FAIL words2:".
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-333: nine clips for the Storm Gantry cards (words2)."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows words2 with 345 clips.
2. Sync now. On the play link, in a Storm Gantry scout report, tap "hornet": you hear it in the recorded voice.
3. Run S-334 next.

CLAUDE TESTS AFTER:
words2 holds all nine after the choices, nothing before them moved, words/ unchanged; w6l4/clipgap.mts (both packs) shows no card word without a clip.

---

## Tap is always reachable batch (Dec 20, from the code audit)

Order: S-340, S-341, S-342, then sync once. Run them after S-338 and S-339. All three are small, touch no sound files and no art, and each changes different files, so one can run without the others.

---

## S-340: Rift Scan word check shows tap choices after two tries with no usable answer

Status: built, checked (Test 151, Studio 214a4b3: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-340, 3 edits, tested on a scratch copy of Studio cc62619 with S-339 applied)
Goes with: the Dec 20 code audit. Why: in the Rift Scan word check, a quiet student or a checker outage got "I did not catch that" again and again, with no tap choices and no way forward except the teacher's End button. Speech recognition is never required.

What changes for students: on a Rift Scan word, the first mic try with nothing usable shows "I did not catch that. Say the word again." as today. The second shows the three tap choices for that word. The next word starts on the mic again.

PASTE INTO AI STUDIO:

```
Task S-340: the Rift Scan word check shows tap choices after two tries with no usable answer. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-340/README.md in the rift-runners repo. Then apply studio-code/S-340/edits.txt: 3 edits, in order, to src/components/RiftScanScreen.tsx. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/components/RiftScanScreen.tsx, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: src/lib/riftScan.ts, the scan text, the story and question parts of the scan, the record that is sent, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "In the Rift Scan word check, two mic tries on one word with no usable answer switch that word to the three tap choices. The next word starts on the mic again. Speech is never required. (Claude, Dec 20, S-340)"

Must keep working: the mic path for a clear reading; the tap path in Tap only mode; "heard first" marking; the stop rule after 8 misses; the teacher End and Skip buttons; no right or wrong shown during the scan.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-340: Rift Scan word check shows tap choices after two tries with no usable answer (studio-code/S-340)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-341 and S-342 below.
3. Teacher Mode, Start a Rift Scan. On a word with the mic button, press it and stay silent. The line "I did not catch that. Say the word again." shows.
4. Press it again and stay silent. Three sound buttons and Next show for the same word.
5. Tap a sound and Next. A later word shows the mic button again.

CLAUDE TESTS AFTER:
The 3 edits apply after S-339; tools/studio-tests/s340_342.py part A passes at 1366 x 768 and 1093 x 614 on the built Studio code; tools/studio-tests/s219_221.py still passes.

---

## S-341: Forge shows the sound choices when the mic cannot score the word

Status: built, checked (Test 151, Studio 214a4b3: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-341, 3 edits, tested on a scratch copy of Studio cc62619 with S-339 applied)
Goes with: the Dec 20 code audit. Why: with Speak First Tries set to 1, 2 or 3, the sound choices stayed hidden until a scored miss. A quiet read, a checker error or a mic that was down never counted, so the choices could stay hidden while the line said tap mode works.

What changes for students: only when a teacher has set Speak First Tries above 0. If the mic is down or cannot check the word, the sound choices show at once. After two tries in a row on one word with nothing heard or a checker error, the choices show and the line says "Use the sound choices below". SAY IT keeps working. With Speak First Tries at 0 nothing changes.

PASTE INTO AI STUDIO:

```
Task S-341: the Forge shows the sound choices when the mic cannot score the word. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-341/README.md in the rift-runners repo. Then apply studio-code/S-341/edits.txt: 3 edits, in order, to src/components/RuneForgePanel.tsx. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/components/RuneForgePanel.tsx, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, payouts, the tap check (two sound buttons), the Voice Check, the Sound Rule card, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "In the Forge, when the mic is down, cannot check the word, or gives two tries in a row with nothing to score, the sound choices show even if Speak First Tries is above 0. Speech is never required. (Claude, Dec 20, S-341)"

Must keep working: a scored miss still counts one try toward Speak First Tries; a spoken match still forges; the tap check; voice fits; Spanish supports; payouts; Tap only mode.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-341: Forge shows the sound choices when the mic cannot score the word (studio-code/S-341)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-340 and S-342.
3. Settings: set Speak First Tries to 3. Start a level. The Forge shows "Choices in 3" and no sound buttons.
4. Press SAY IT and stay silent. The line "The mic caught no word. Press SAY IT and read it clearly." shows, still no sound buttons.
5. Press SAY IT and stay silent again. Three sound buttons show, with the line "The mic caught no word. Use the sound choices below, or press SAY IT to try again."
6. Set Speak First Tries back to what you use.

CLAUDE TESTS AFTER:
The 3 edits apply after S-339; tools/studio-tests/s340_342.py parts C, D and F pass at both sizes on the built Studio code; tools/studio-tests/s128_tapcheck_e2e.py still shows the tap check for ship and peg.

---

## S-342: The mic open gives up after 10 seconds so a student can tap

Status: built, checked (Test 151, Studio 214a4b3: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-342, 2 edits, tested on a scratch copy of Studio cc62619 with S-339 applied)
Goes with: the Dec 20 code audit. Why: while the browser's microphone permission bubble sat unanswered, the Forge stayed on "Opening mic..." with taps locked, and the Rift Seal and Rift Scan story stayed on "Opening microphone...". Nothing ended the wait.

What changes for students: if the microphone has not opened 10 seconds after a speak press, the game stops waiting. The Forge and the Rift Scan word check show the line "The microphone did not turn on. Tap mode still works for everything." and the tap choices. The Rift Seal and the Rift Scan story show their usual mic-failed line and the tap path. A student who answers the bubble later can press the speak button again and it works.

PASTE INTO AI STUDIO:

```
Task S-342: the mic open gives up after 10 seconds so a student can tap. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-342/README.md in the rift-runners repo. Then apply studio-code/S-342/edits.txt: 2 edits, in order, to src/lib/speech.ts and src/lib/sealReading.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/lib/speech.ts and src/lib/sealReading.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: Azure scoring, the speech worker address, the listen time for a word, the warm mic (60 seconds), every screen file, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "A microphone that has not opened 10 seconds after a speak press counts as unavailable for that try, and the student taps. A mic that arrives late is let go. Speech is never required. (Claude, Dec 20, S-342)"

Must keep working: a normal speak press when the mic is already allowed (no added wait); the first-time permission bubble answered within 10 seconds; Tap only mode; the Rift Seal read-aloud; the Chrome backup switch from S-339.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-342: the mic open gives up after 10 seconds so a student can tap (studio-code/S-342)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (once, after S-340 and S-341).
3. On a Chromebook where the game has never used the mic (or after resetting the mic permission for the site): press SAY IT and leave the permission bubble unanswered. Within about 10 seconds the line "The microphone did not turn on. Tap mode still works for everything." shows and you can tap a sound.
4. Click Allow on the bubble, press SAY IT again and read the word. It scores as usual.

CLAUDE TESTS AFTER:
The 2 edits apply after S-339; tools/studio-tests/s340_342.py parts B and E pass at both sizes on the built Studio code (choices show 9 to 12 seconds after the press); a normal fake-mic listen still scores.

---

## Stability batch (Dec 20, from the code audit)

Order: S-343, S-344, then sync once. Run after the tap batch (S-340 to S-342). All use prewritten code and touch no sound files and no art.

---

## S-343: Battle art tries again when a picture fails to load

Status: built, checked (Test 151, Studio f4cdfa2: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-343, 2 edits, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: all 118 battle pictures load as one group, and the game remembered a failed group until the page was reloaded. One dropped picture on school Wi-Fi left every battle on plain circles.

What changes for students: a short Wi-Fi drop no longer costs a student the art. If the art cannot load at all, that battle shows the plain stand-in shapes as it does today, and the next battle tries again.

PASTE INTO AI STUDIO:

```
Task S-343: battle art tries again when a picture fails to load. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-343/README.md in the rift-runners repo. Then apply studio-code/S-343/edits.txt: 2 edits, in order, to src/game/sprites.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/game/sprites.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: src/game/CanvasBattleEngine.ts, the picture files, the white-background cut-out, tower skins, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "A battle picture that fails to load is tried two more times, and a failed load is not remembered, so the next battle tries again. (Claude, Dec 20, S-343)"

Must keep working: normal art loading with no added wait; tower skins; creature portraits on intel cards; the stand-in shapes when art is missing.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-343: battle art tries again when a picture fails to load (studio-code/S-343)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-344 below.
3. Play one level. The map, towers and creatures look the same as before.

CLAUDE TESTS AFTER:
The 2 edits apply; s343_352.py checks 343 pass on the built Studio code at both sizes (a picture that fails twice still loads; a picture that keeps failing gives stand-in art, then real art in the next battle).

---

## S-344: A battle error shows a message in place of a frozen board

Status: built, checked (Test 151, Studio f4cdfa2: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-344, 1 edit, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: an error inside the battle code repeated on every frame and left a frozen or half-drawn board with no message and no way to tell what to do.

What changes for students: nothing in a normal battle. If the battle code ever fails, the student sees "Something went wrong in this battle. Press Stop, then start the level again." and the Stop button works.

PASTE INTO AI STUDIO:

```
Task S-344: a battle error shows a message in place of a frozen board. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-344/README.md in the rift-runners repo. Then apply studio-code/S-344/edits.txt: 1 edit, in order, to src/game/CanvasBattleEngine.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/game/CanvasBattleEngine.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: everything inside the frame (stepSimulation, stepEffects, render), the HUD, the Stop button, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "If the battle loop fails, the game shows "Something went wrong in this battle. Press Stop, then start the level again." and keeps trying, so a student is never left on a frozen board with no message. (Claude, Dec 20, S-344)"

Must keep working: pause, the speed button, the end screens (the loop still stops there), resize, every tower and creature.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-344: a battle error shows a message in place of a frozen board (studio-code/S-344)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (once, after S-343).
3. Play one level to the end. Nothing looks different, and no "Something went wrong" message shows.

CLAUDE TESTS AFTER:
The edit applies; s343_352.py checks 344 pass at both sizes (a forced error shows the message, nothing is thrown at the page, the battle carries on after, Stop works).

---

## Speech reliability batch (Dec 20, from the code audit)

Order: S-345, S-346, S-347, then sync once. S-346 needs S-341 in first. All use prewritten code and touch no sound files and no art.

---

## S-345: A scorer that cannot be reached rests for 30 seconds

Status: built, checked (Test 151, Studio 1fc915b: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-345, 1 edit, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: a "too busy" answer already rested the scorer, but a request that never arrived (Wi-Fi drop, scorer down) did not. Every word then waited the full listen plus up to 5 seconds, for the rest of the session.

What changes for students: when the Wi-Fi or the scorer drops, the second failed speak try turns speak mode off for 30 seconds and the student taps. Before, each word kept waiting on the scorer.

PASTE INTO AI STUDIO:

```
Task S-345: a scorer that cannot be reached rests for 30 seconds. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-345/README.md in the rift-runners repo. Then apply studio-code/S-345/edits.txt: 1 edit, in order, to src/lib/speech.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/lib/speech.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: the scoring rules, the listen time, the 429 and 5xx handling, the speech worker address, every screen file.

Add this line to "Mr. Scott's decisions" in BUILD.md: "A speech scorer request that fails or times out counts as a failure. Two in a row rest the scorer for 30 seconds and the student taps. (Claude, Dec 20, S-345)"

Must keep working: a normal spoken word; the 60 second rest after a busy answer; the Chrome backup switch (S-339); Tap only mode.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-345: a scorer that cannot be reached rests for 30 seconds (studio-code/S-345)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-346 and S-347 below.
3. In a level, turn the Chromebook's Wi-Fi off, press SAY IT and read a word, twice. After the second try the SAY IT button goes away and the sound choices work. Turn the Wi-Fi back on; within about a minute SAY IT is back on a new word.

CLAUDE TESTS AFTER:
The edit applies; s343_352.py checks 345 pass at both sizes (after two failed requests a third speak press sends nothing, and the tap choices are there).

---

## S-346: The Forge closes the mic when the word changes or the battle ends

Status: built, checked (Test 151, Studio 1fc915b: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-346, 3 edits, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: a listen kept running for up to 9 seconds after the word changed or the battle ended. Game sound stayed muted for that time, and a late match could count for a word no longer on screen.

What changes for students: nothing in normal play. When a battle ends or the word changes mid-read, the sound comes back right away.

PASTE INTO AI STUDIO:

```
Task S-346: the Forge closes the mic when the word changes or the battle ends. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-346/README.md in the rift-runners repo. Then apply studio-code/S-346/edits.txt: 3 edits, in order, to src/components/RuneForgePanel.tsx. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/components/RuneForgePanel.tsx, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, payouts, the tap check, the Voice Check, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "The Forge cancels an open mic when its word changes or it closes, and drops that result. (Claude, Dec 20, S-346)"

Must keep working: a normal spoken word (match, miss, tap check); pressing SAY IT again to send early; Speak First Tries; S-341's choices after two tries with nothing to score.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-346: the Forge closes the mic when the word changes or the battle ends (studio-code/S-346)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-345 and S-347.
3. In a level, read three words with SAY IT. Each scores as usual.

CLAUDE TESTS AFTER:
The 3 edits apply after S-341; s343_352.py checks 346 pass at both sizes (the word is swapped with the mic open: SAY IT is back within a second and nothing is sent to the scorer).

---

## S-347: A line with no saved clip is looked up once

Status: built, checked (Test 151, Studio 1fc915b: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-347, 1 edit, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: every spoken line with no saved clip asked the server for two to four files before speaking, on every tap, which delays the voice on slow school Wi-Fi.

What changes for students: a line they tap to hear a second time starts sooner on slow Wi-Fi. Nothing else changes.

PASTE INTO AI STUDIO:

```
Task S-347: a line with no saved clip is looked up once. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-347/README.md in the rift-runners repo. Then apply studio-code/S-347/edits.txt: 1 edit, in order, to src/lib/audio.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/lib/audio.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: the word and rule clip sprites (S-336), the voice choice, the fallback computer voice, every other function in audio.ts.

Add this line to "Mr. Scott's decisions" in BUILD.md: "The game remembers whether a line has a saved clip, so it asks the server once per line, not on every tap. (Claude, Dec 20, S-347)"

Must keep working: saved clips still play when they exist; the computer voice still speaks when they do not; word clips; cutscene voice lines.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-347: a line with no saved clip is looked up once (studio-code/S-347)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (once, after S-345 and S-346).
3. In a level, tap the speaker on a message at the top of the screen twice. It speaks both times.

CLAUDE TESTS AFTER:
The edit applies; s343_352.py check 347 passes at both sizes (three presses of a toast speaker: 2 lookups for 2 files; the build before made 6).

---

## Small bugs batch (Dec 20, from the code audit)

Order: S-348, S-349, S-350, then sync once. Each is a one or two line change. All use prewritten code and touch no sound files and no art.

---

## S-348: A meteor waits while the battle is paused

Status: built, checked (Test 151, Studio ff27e6b: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-348, 1 edit, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: a meteor already in flight kept falling and did its damage while the game was paused or a reading card was open.

What changes for students: a meteor cast just before a pause or a reading card hangs in the air and lands when the battle goes on.

PASTE INTO AI STUDIO:

```
Task S-348: a meteor waits while the battle is paused. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-348/README.md in the rift-runners repo. Then apply studio-code/S-348/edits.txt: 1 edit, in order, to src/game/CanvasBattleEngine.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/game/CanvasBattleEngine.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: meteor damage, aim and charge cost, every other effect, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "A meteor in flight waits while the battle is paused or held for a reading card. (Claude, Dec 20, S-348)"

Must keep working: a normal meteor strike; Rally and Freeze; pause and resume.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-348: a meteor waits while the battle is paused (studio-code/S-348)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-349 and S-350 below.
3. In a level with the meteor charged, cast it and press P at once. The meteor stops in the air. Press P again and it lands.

CLAUDE TESTS AFTER:
The edit applies; s343_352.py check 348 passes at both sizes (the meteor's age does not change while paused, then it lands).

---

## S-349: Remove the stray 0 on the Basic Training results screen

Status: built, checked (Test 151, Studio ff27e6b: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-349, 1 edit, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: Basic Training has 0 bonus waves, and React printed that 0 on its results screen after a win.

What changes for students: the lone "0" under the results on Basic Training is gone.

PASTE INTO AI STUDIO:

```
Task S-349: remove the stray 0 on the Basic Training results screen. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-349/README.md in the rift-runners repo. Then apply studio-code/S-349/edits.txt: 1 edit, in order, to src/components/ResultsScreen.tsx. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/components/ResultsScreen.tsx, docs/SESSION-LOG.md.
Leave alone: the bonus summary box itself, every other part of the results screen.

Must keep working: the bonus summary after a level with bonus waves.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-349: remove the stray 0 on the Basic Training results screen (studio-code/S-349)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-348 and S-350.
3. Win Basic Training. No lone "0" shows on the results screen.

CLAUDE TESTS AFTER:
The edit applies; lint and build pass. Claude reads the Basic Training results screen for a lone 0 after the sync.

---

## S-350: Battle shortcut keys stay quiet behind a card or with Ctrl held

Status: built, checked (Test 151, Studio ff27e6b: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-350, 2 edits, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: S sent a wave and P paused behind those cards, and Ctrl+S (the browser's save) sent a wave too.

What changes for students: a student typing or pressing keys while a card is open no longer sends a wave or pauses by accident.

PASTE INTO AI STUDIO:

```
Task S-350: battle shortcut keys stay quiet behind a card or with Ctrl held. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-350/README.md in the rift-runners repo. Then apply studio-code/S-350/edits.txt: 2 edits, in order, to src/App.tsx. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/App.tsx, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: the Forge's own keys (1, 2, 3, F, M, H), the Settings, Seal, Loadout and Intel key handling, the layout.

Add this line to "Mr. Scott's decisions" in BUILD.md: "Battle shortcut keys (Escape, P, S) do nothing while a card is open over the battle or while Ctrl, Alt or the search key is held. (Claude, Dec 20, S-350)"

Must keep working: S sends a wave, P pauses and Escape clears a selection or pauses when no card is open.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-350: battle shortcut keys stay quiet behind a card or with Ctrl held (studio-code/S-350)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (once, after S-348 and S-349).
3. In a level, press Ctrl+S. No wave starts. Press S. The wave starts.

CLAUDE TESTS AFTER:
The 2 edits apply; s343_352.py checks 350 pass at both sizes (Ctrl+S sends no wave, S sends one).

---

## Speed batch (Dec 20, from the code audit)

Order: S-351, S-352, then sync once. Run after S-344, which changes the same file. Neither changes what a student sees; how much they help needs a real Chromebook. All use prewritten code and touch no sound files and no art.

---

## S-351: Ask for the reduced-motion setting once

Status: built, checked (Test 151, Studio 2b5d32c: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-351, 1 edit, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: in one second of battle the game asked the browser for that setting 524 times in the test, which is wasted work on a weak Chromebook.

What changes for students: nothing to see. It is meant to leave a little more of a weak Chromebook's power for drawing.

PASTE INTO AI STUDIO:

```
Task S-351: ask for the reduced-motion setting once. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-351/README.md in the rift-runners repo. Then apply studio-code/S-351/edits.txt: 1 edit, in order, to src/game/CanvasBattleEngine.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/game/CanvasBattleEngine.ts, docs/SESSION-LOG.md.
Leave alone: every caller of isCalmMotion, Focus Mode, the reduced motion setting in Settings.

Must keep working: Focus Mode and reduced motion still calm the effects; a Chromebook set to reduce motion is still respected, also when the setting changes mid-battle.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-351: ask for the reduced-motion setting once (studio-code/S-351)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync with S-352 below.
3. Play one level. Effects look the same. Turn Focus Mode on; effects calm down as before.

CLAUDE TESTS AFTER:
The edit applies; s343_352.py checks 351 pass at both sizes (asked 0 times in a second of battle; the answer is off normally and on with reduced motion).

---

## S-352: Send the screen a battle update only when a number changed

Status: built, checked (Test 151, Studio 2b5d32c: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-352, 2 edits, tested on a scratch copy of Studio cc62619 with S-339 to S-342 applied)
Goes with: the Dec 20 code audit. Why: the whole screen was redrawn about 7 times a second during battle even when no number had changed, which competes with the battle drawing on a weak Chromebook.

What changes for students: nothing to see. Crystals, waves, health and buttons update as before.

PASTE INTO AI STUDIO:

```
Task S-352: send the screen a battle update only when a number changed. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-352/README.md in the rift-runners repo. Then apply studio-code/S-352/edits.txt: 2 edits, in order, to src/game/CanvasBattleEngine.ts. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: src/game/CanvasBattleEngine.ts, docs/SESSION-LOG.md.
Leave alone: the fields in the snapshot, every place that calls emitSnapshot, App.tsx, BattleHUD.tsx.

Must keep working: every HUD number and button; the tutorial steps; Battle Orders and Scout Reports; the end screens.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-352: send the screen a battle update only when a number changed (studio-code/S-352)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (once, after S-351).
3. Play one level to the end, with one tower built, one upgrade and one wave sent early. Crystals, wave count, anchor health and the power buttons all keep up.

CLAUDE TESTS AFTER:
The 2 edits apply; s343_352.py checks 352 pass at both sizes (0 updates in 2 quiet seconds where the build before sent 13; a crystal change still reaches the screen); the level-play scripts still pass.

---

## Privacy batch: fonts built in, Chrome backup checker switch (Dec 20)

Order: S-338, then S-339, then sync once. Both are small and touch no sound files. They do not depend on the words pack split (S-337), so they can run any time, but not in the middle of S-330 to S-332.

---

## S-338: Put Cinzel and JetBrains Mono inside the game

Status: built, checked (Test 151, Studio 214a4b3: fonts bundled, the Google Fonts links are gone)
Prewritten code: no (Claude tested the same steps on a scratch copy of Studio cc62619: lint and build pass, both fonts load, the page contacts no Google font address)
Goes with: docs/IT-PROPOSAL.md, "Owed before Stage 1", item 4. Why: the game asks Google's font servers for these two fonts on every load. With them inside the game, the only addresses left are the game's own site and the speech scorer, which is simpler for school IT and for the privacy page: https://jimmaoscott-lang.github.io/rift-runners/privacy.html

PASTE INTO AI STUDIO:

```
Task S-338: bundle the two Google fonts so the game stops calling Google. Do only this task.

Steps, in order:
1. In package.json add two dependencies, both licensed OFL-1.1: @fontsource/cinzel and @fontsource/jetbrains-mono (latest versions). Install with npm install --legacy-peer-deps.
2. In src/main.tsx, directly above the line import './index.css';, add exactly these five lines:
import '@fontsource/cinzel/latin-600.css';
import '@fontsource/cinzel/latin-700.css';
import '@fontsource/cinzel/latin-800.css';
import '@fontsource/jetbrains-mono/latin-500.css';
import '@fontsource/jetbrains-mono/latin-600.css';
3. In index.html delete these three lines and nothing else: the two <link rel="preconnect"> lines for fonts.googleapis.com and fonts.gstatic.com, and the <link href="https://fonts.googleapis.com/css2?family=Cinzel..."> line.
4. Add this line to docs/SESSION-LOG.md: "Cinzel and JetBrains Mono (SIL Open Font License 1.1, from the @fontsource packages) are now bundled in the build."

Files to change: package.json, package-lock.json, src/main.tsx, index.html, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: src/index.css (the --display-font and --mono-font names stay as they are), the Lexend and OpenDyslexic files in public/assets/fonts, every other file.

Add this line to "Mr. Scott's decisions" in BUILD.md: "Cinzel and JetBrains Mono are bundled with the game (@fontsource packages, OFL). The game loads no fonts from Google. Do not add a Google Fonts link back. (Claude, Dec 20, S-338)"

Must keep working: Lexend and OpenDyslexic text; every heading and number that uses Cinzel or JetBrains Mono looks the same as before.

Run npm run lint and npm run build. Then check the built site in dist: no file may mention fonts.googleapis.com or fonts.gstatic.com.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game looks the same: titles and number readouts keep their usual fonts.
3. Sync with S-339 below.

CLAUDE TESTS AFTER:
Built site contains the Cinzel 600, 700 and 800 files and JetBrains Mono 500 and 600 files; a page load at both sizes contacts only jimmaoscott-lang.github.io and the speech worker; document.fonts reports Cinzel and JetBrains Mono loaded; w6l3_play.py still passes.

---

## S-339: Chrome backup checker becomes a teacher switch, off by default

Status: built, checked (Test 151, Studio 214a4b3: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-339, 7 edits, tested on a scratch copy of Studio cc62619)
Goes with: docs/IT-PROPOSAL.md, "Owed before Stage 1", item 3. Why: Chrome's own speech engine sends audio to Google. Azure already judges every spoken word. The switch is off, so no audio goes to Google, and a teacher can turn it on if a class needs the backup.

What changes for students: with the switch off, if the speech scorer is busy, down or on a cool-down, the student taps instead. Tap mode is unchanged and always works. With the switch on, the game works as it does today.

PASTE INTO AI STUDIO:

```
Task S-339: make Chrome's backup speech checker a teacher switch that starts off. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-339/README.md in the rift-runners repo. Then apply studio-code/S-339/edits.txt: 7 edits, in order, to src/lib/metrics.ts, src/lib/speech.ts, src/App.tsx and src/components/SettingsModal.tsx. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in its file, stop and tell Mr. Scott.

Files to change: the four files above, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: Azure scoring, the speech worker address, tap mode, Tap only mode, voice fits, the teacher report fields.

Add this line to "Mr. Scott's decisions" in BUILD.md: "Chrome's built-in speech engine is a teacher switch in Settings (Chrome backup checker), off by default. It sends audio to Google, so it stays off unless a teacher turns it on. (Mr. Scott, Dec 20, S-339)"

Must keep working: tap mode for every word and rune; Azure speaking; the Voice Check; Spanish supports; save data; Tap only mode hides the new switch along with the other microphone settings.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-339: Chrome backup checker is a teacher switch, off by default (studio-code/S-339)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now (once, after S-338).
3. Settings, Teacher Mode, Voice Verification: a row "Chrome backup checker" shows Off.
4. A speak tap still scores with the Azure scorer. Turn the Wi-Fi off for a moment and tap Speak: with the switch Off the game says speaking is unavailable and tap mode works. Turn the switch On and try again: the Chrome backup answers.

CLAUDE TESTS AFTER:
The 7 edits apply to the Studio build after S-338; with the switch off and a stubbed SpeechRecognition on the page, the stub is never constructed; with it on, it is; the switch survives a reload; tools/studio-tests/stage1_network_check.py lists only the game's site and the speech worker.

---

## S-336: Play each word clip from its own small piece of the sound file

Status: built, checked (Studio 7758a29: audio.ts equals the tested file; Mr. Scott, Dec 20: words play again in the earlier levels)
Prewritten code: yes (studio-code/S-336)
Goes with: Test 149, problem 1 (rank 1). Run first. Sync now.

Why: No tap-to-read sound plays in any world (Mr. Scott, Dec 20). Every word clip is in one 69-minute sound file, and the game unpacks all of it, about 800 MB of memory, before it plays any word. A school laptop or Chromebook cannot do that. This change loads only the few kilobytes around each clip.

PASTE INTO AI STUDIO:

```
Task S-336: play word and rule clips from small pieces of their sound files. Prewritten code: copy it exactly. Do only this task.

Read studio-code/S-336/README.md in the rift-runners repo. Then apply studio-code/S-336/audio.ts.edits.txt to src/lib/audio.ts: 5 edits, in order. Each FIND text appears exactly once; replace it with the REPLACE text exactly, keeping every space. Do not retype from memory, do not reformat, do not change anything else. If any FIND text is not in the file, stop and tell Mr. Scott.

Files to change: src/lib/audio.ts, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: both sound files (public/assets/audio/words/sprite.mp3, public/assets/audio/ui/sprite.mp3) and both manifests, every other file in src/, speech checking, volumes, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md: "Word and rule clips play from small pieces of their sound files: the game fetches only a clip's own frames (byte ranges) and never decodes a whole sound file, which needs about 800 MB and fails on school laptops. New clips are still appended to the end of the sprite at 24 kHz, 64 kbps, mono, as now; a sound file made another way plays the old whole-file way. (Claude, Dec 20, S-336)"

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; the Voice Check; Spanish clips; cutscene voices; sound effects; speech checking; save data.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-336: word clips play from small pieces of the sound file (studio-code/S-336)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now. Wait about 5 minutes for the site to update, then open the play link on the laptop or Chromebook where the sounds were silent: https://jimmaoscott-lang.github.io/rift-runners-studio/ (reload the page once).
3. In a World 1 level and in Cloud Deck, tap "Hear the word" in the Forge: you hear the word. Miss a word on purpose: the rule card plays, and tapping "an" and "gle" on the angle card plays each part.
4. Storm Gantry words stay silent until S-335; that is expected.

The AI Studio preview window may still be silent if its server does not answer byte ranges (it then uses the old way). Judge on the play link.

CLAUDE TESTS AFTER:
audio.ts equals studio-code/S-336 applied to 47e50c4; s336.test.mts 6 of 6; s336/s336_play.py at both sizes against the live site; w6l3_play.py 32 of 32.

---

## W6-L4 Storm Gantry: Words batch fix (stage 4, Dec 20, Test 148)

S-335 ran (Test 150) and did not fix the sound file. Replaced by S-337 (the Storm Gantry sound batch at the top).

---

## S-335: Storm Gantry clips: the words sound file did not reach GitHub

Status: built; the sound file did not sync again (Test 150, Studio cc62619: manifest moved, sprite.mp3 unchanged at 33,162,477 bytes; AI Studio's copy is 34,910,637). Replaced by S-337 (do not run S-335 again)
Prewritten code: no (audio only)
Goes with: Test 148, problem 1. Run after S-336 and before S-329. Sync now.

Why: The S-328 sync carried the manifest with 185 new clips but not the sound file itself. On GitHub the file still ends at 4,145.3 seconds and every new clip starts after that, so every Storm Gantry word, rune and part plays nothing. The same thing happened to S-319 on Cloud Deck. The two rule lines are fine (the UI sound file did sync).

PASTE INTO AI STUDIO:

```
Task S-335: make the 185 Storm Gantry word, rune and part clips play. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json (only the "en" entries of the 185 keys in docs/drafts/w6l4-word-ipa.json in the rift-runners repo), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, the UI sounds and rule clips (rule.multi3.v1 and rule.v_v.v1 are already in and play).

1. Measure the length in seconds of public/assets/audio/words/sprite.mp3 as it is now in this project.
   - On GitHub it is 4,145.3 seconds long (33,162,477 bytes). The manifest's 185 Storm Gantry clips sit at 4,145.6 to 4,344.9 seconds, past its end.
   - If the file here is at least 4,344.9 seconds long and "fantastic" and "syl:tas" play, the clips are already in it and only the sync missed it. Record nothing; go to step 3.
   - Otherwise go to step 2.
2. Record the 185 again, exactly as in S-328 step 1 (voice Leda, the sound spellings in docs/drafts/w6l4-word-ipa.json, the soft parts, the stress marks). Append them to the end of sprite.mp3; do not move any other clip. Change only those 185 manifest entries to their new places. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB.
3. Check that every clip in the words manifest ends before the end of sprite.mp3. In your reply, give the file's length in seconds and its size in bytes, and say which step you took (1 or 2).

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-335: Storm Gantry word clips in the sound file" with the file length and size.
```

Done when (Mr. Scott checks):
1. Lint and build pass. AI Studio's reply gives a length of at least 4,344.9 seconds.
2. In Storm Gantry, tap the three parts of animal: you hear "an", a quick "ih", then "mal". Tap the word "lion": you hear it.
3. Sync now. Then run S-329 again (unchanged) and Sync now.

CLAUDE TESTS AFTER:
sprite.mp3 itself changed on GitHub and starts with the old file byte for byte; every manifest clip ends inside it; only the 185 Storm Gantry entries moved (if step 2 ran); then after S-329, `w6l4/s327_words_play.py` at both sizes and s327.test.mts with CLIPS=1; merge the choice draft; rebuild the listening page.

---

## W6-L4 Storm Gantry: the three batches (stage 2, Dec 20)

Run in this order. Each batch ends with a sync.
1. **Code batch:** S-326, then Sync now. Nothing a student sees changes yet.
2. **Words batch:** S-327, then S-328 (Sync now), then S-329 (Sync now). Then tell Claude, so the listening page can be rebuilt (stage 4).
3. **World batch:** S-330, S-331, S-332, then S-333 (Sync now), then S-334 (Sync now). Then tell Claude for the stage 6 test.

Dec 21: S-326 to S-328 and S-330 to S-332 are in. S-329 and S-333 were rewritten for the new words2 sound file; they are in the Storm Gantry sound batch at the top of this file, after S-337. The first versions are in docs/archive/STUDIO-PROMPTS-ARCHIVE.md.

The World batch does not wait for the listening page; it may run the same day.

---

## S-334: Storm Gantry looks

Status: built, tested (Test 154, Dec 21, Studio af975d9)
Prewritten code: no
Goes with: W6-L4 stage 5 (Build B, World). Run after S-333. Sync now.

Why: Claude's code fires the Missile Silo with the Rocket Launcher's look and marks a jammed tower with a plain badge. The look is your job.

PASTE INTO AI STUDIO:

```
Task S-334: Storm Gantry looks. Do only this task. S-332 must already be built.

All drawing is in src/game/CanvasBattleEngine.ts.
1. Missile Silo. It stands on its banked picture (src/assets/images/sprite_missile_silo_1797795611966.jpg, white background removed the same way as other towers). When it fires, its hatch opens for a moment and the missile rises before it arcs over. The missile is longer and paler than a Rocket Launcher's rocket, with a thin smoke trail. Cluster Missiles: the blast shows three small bursts close together. Bunker Missiles: a dark red nose and one heavy, deep orange blast.
2. Airship. It flies on its banked picture (sprite_airship_1797795752833.jpg), slow, with a gentle bob. Draw it 60% bigger than now (Mr. Scott, Dec 21): in drawCreatureSprite, the drawH list has no Airship line, so it uses the default 58; add an Airship line with 93 (58 x 1.6), next to the Storm Mech's 94. This is size on screen only: it changes no aim, hit, health or Lab number. Keep its health bar and the shot-down breakup the same distance above and around the bigger picture. When it is shot down, it tips and breaks apart over about 0.4 seconds before the three Jet Troopers drop out. No flash.
3. Hornet Drone. It flies on its banked picture (sprite_gun_drone_1797795899870.jpg), with small fast wings. When it jams a tower, draw a thin yellow line from the drone to the tower that fades in about 0.3 seconds.
4. A jammed tower. Claude's code dims it and shows a small yellow badge with the word "Jam" above it while the jam lasts. You may restyle both, but the word "Jam" must stay readable (Lexend, dark text on a light badge), so color is never the only signal.
No flashing: nothing may blink or flash the screen. Follow the calm motion setting (this.isCalmMotion()): no smoke trails, no bob and no wing motion in calm motion. Keep it light enough for a school Chromebook.
Do not change any damage, range, timing, target, number, creature, sound or word, except the Airship's drawn height in item 2. Leave every other file alone, except BUILD.md and docs/SESSION-LOG.md below.

Add this line to "Mr. Scott's decisions" in BUILD.md: "The Airship is drawn 60% bigger: height 93 in drawCreatureSprite (was the default 58). Size on screen only. (Mr. Scott, Dec 21, S-334)"
Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-334: Storm Gantry looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Storm Gantry on Normal and build a Missile Silo far from the road: its missile rises and arcs across the map, and the blast is easy to see. Nothing flashes.
3. Put an Archer Tower right beside the road in Wave 1: when the Hornet Drone reaches it, the tower dims and shows "Jam" for about 2 seconds, then fires again.
4. The Airship is clearly bigger than the Jet Troopers, about the size of a Storm Mech. Shoot one down: it breaks apart and three jets drop out.
5. Sync now. Then tell Claude.

CLAUDE TESTS AFTER:
Diff is drawing only; s330_332.test.mts; w6l4_play.py at both sizes; stage 6 test report with the ranked problem list.

---

## S-332: Storm Gantry battle orders and scout reports

Status: built, checked (Test 151, Studio cbdde15: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-332)
Goes with: W6-L4 stage 5. Run after S-331.

Why: 48 battle orders and six scout reports, each with its own question and the hide-the-report bonus.

PASTE INTO AI STUDIO:

```
Task S-332: Storm Gantry battle orders and scout reports. Do only this task. S-331 must already be built.

This is prewritten code: copy studio-code/S-332 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-332.patch.
Leave alone: every other file. Every older level's orders and scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Storm Gantry cards call the Airship "the airship", the Hornet Drone "the hornet", the Missile Silo "the silo", the Rift Anchor "the storm rod" or "the rod", and the level "the gantry" or "the base". No card says gun, tower, mech or missile. (Claude, Dec 20, S-332)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-332: Storm Gantry battle orders and scout reports (studio-code/S-332)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Storm Gantry to Wave 2: a scout report opens and asks "What will the storm brute follow?". Before Wave 3 a Battle Order opens.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-332; s330_332.test.mts 7 of 7; w6l4_play.py at both sizes.

---

## S-331: Storm Gantry map, waves and health

Status: built, checked (Test 151, Studio cbdde15: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-331)
Goes with: W6-L4 stage 5. Run after S-330.

Why: The traced map, its tower ground, seven waves and the health the smart plans set. The Rift Anchor badge goes above the crystal from the start, since the storm rod sits low on the map.

PASTE INTO AI STUDIO:

```
Task S-331: Storm Gantry map, waves and health. Do only this task. S-330 must already be built.

This is prewritten code: copy studio-code/S-331 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts, src/game/CanvasBattleEngine.ts: use the .edits.txt file with the same name.
Do not copy S-331.patch.
Leave alone: every other file. The Storm Gantry painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Storm Gantry (W6-L4) map, as sketched and painted (Mr. Scott, Dec 20): the top of a steel frame. Two roads from the two rifts walk the one cross beam in opposite directions, join at the foot, and run to the storm rod (the Rift Anchor). The three broken corners take no tower ("No tower can stand in open sky"). No bridges.
- Storm Gantry health: Easy 0.22, Normal 0.36, Hard 0.34, Expert 0.29; 700 start crystals; full trap power. Easy has its own wave list at 0.6 of every count. The Rift Anchor badge sits above the crystal. (Claude, Dec 20, smart plans on the traced map, S-331)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-331: Storm Gantry map, waves and health (studio-code/S-331)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Storm Gantry: you see the steel frame with the cross beam, three broken corners and the storm rod. "Rift Anchor 20/20" shows above the storm rod's crystal. Try to place a tower in a top corner: it says "No tower can stand in open sky".
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-331; Lab BUILT=1 plan A Expert 8 of 8; w6l4_play.py.

---

## S-330: Missile Silo, Airship and Hornet Drone

Status: built, checked (Test 151, Studio cbdde15: equals the prewritten code byte for byte)
Prewritten code: yes (studio-code/S-330)
Goes with: W6-L4 stage 5 (Build B, World). Run after the Words batch (S-327 to S-329) is synced.

Why: World 6's fourth new tower and two new creatures. The Missile Silo reaches the whole map; the Airship drops three jets when it falls; the Hornet Drone jams a tower that stands beside the road.

PASTE INTO AI STUDIO:

```
Task S-330: Missile Silo, Airship and Hornet Drone. Do only this task. S-327 must already be built.

This is prewritten code: copy studio-code/S-330 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/game/sprites.ts, src/data/intel.ts, src/data/ellSpanish.ts, src/components/BattleHUD.tsx, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-330.patch or s330_332.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before. The three pictures are already in src/assets/images; do not change them.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Missile Silo reaches the whole map (reach 30) and fires a slow missile with a big blast, ground and air, plain damage. Cluster Missiles and Bunker Missiles both open with the tower. No field limit. (Claude, W6-L4 brief, S-330)
- The Gun Drone is named Hornet Drone (Mr. Scott, Dec 20). Every 6 seconds it jams the closest tower within 3.5 for 2 seconds (Mr. Scott, Dec 20), never a road defender, and the same rule runs in the Balance Lab. A jammed tower shows the word "Jam". The Airship has a metal coat (30%) and drops 3 Jet Troopers when it is shot down. (Claude, Dec 20, S-330)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-330: Missile Silo, Airship and Hornet Drone (studio-code/S-330)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Storm Gantry still looks like Cloud Deck until S-331. That is fine.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-330; s330_332.test.mts after S-332.

---

## S-328: Storm Gantry clips: words, runes, parts and rule lines

Status: built; manifest and rule lines in, the words sound file did not sync (Test 148, Studio 47e50c4); S-335 fixes it
Prewritten code: no (audio only)
Goes with: W6-L4 stage 3. Run after S-327. Sync now.

Why: Every word, rune and part needs a recorded voice, plus two rule lines.

PASTE INTO AI STUDIO:

```
Task S-328: Storm Gantry clips (words, runes, parts, rule lines). Audio only: change no code. Do only this task. S-327 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack word and part clips into public/assets/audio/words/sprite.mp3 and its manifest; the rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip. Check afterwards that both sprite.mp3 files changed.
1. Word, rune and part clips, 185. The full list and how each one sounds is docs/drafts/w6l4-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file except _note, using the key exactly as the clip name (syl:i_soft is a clip named syl:i_soft). Watch these:
   - Six clips are soft or special sounds, each very short: syl:i_soft is /ɪ/ (a quick "ih"), syl:e_soft, syl:o_soft and syl:a_soft are /ə/ (a quick "uh"), syl:u_soft is /jə/ ("yuh"), syl:di_ee is /di/ ("dee").
   - A part that ends in a vowel says the long sound: syl:gi is /dʒaɪ/ ("jye"), syl:qui is /kwaɪ/, syl:ri is /ɹaɪ/, syl:po is /poʊ/, syl:fu is /fju/. A part that ends in a consonant says the short sound: syl:fan is /fæn/, syl:tas is /tæs/, syl:cop is /kɑp/.
   - Every part alone is short and clear, the same loudness as a one-syllable word clip.
   - Long words: stress the part after the mark ˈ. These stress a later part: fantastic, gigantic, magnetic, electric, robotic, remember, propeller, volcano, tornado, understand, afternoon, engineer, volunteer, establish, important, example, intercept, interrupt, overhead, idea, violin, pioneer, react.
   - Two vowels that split are two clear beats: lion is /ˈlaɪən/ ("LIE-un"), quiet is /ˈkwaɪət/, poem is /ˈpoʊəm/.
   - Runes (blinfatep, mostivun, voem, druen and the rest) are made up. Say exactly the sound spelling.
2. Rule clips, 2, with exactly this text:
   rule.multi3.v1: "A long word? Find the vowels. Split the word into parts with the rules you know. Read each part, then put them together: fan, tas, tic, fantastic. A vowel alone in the middle can be soft and quick: an, i, mal, animal."
   rule.v_v.v1: "Two vowels side by side that are not a team? Split between them. The first vowel is long: li, on, lion. In a long word, i before a vowel can say ee: ra, di, o, radio."
3. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-328: Storm Gantry word, rune and part clips and two rule lines."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Storm Gantry, tap the three parts of animal: you hear "an", a quick "ih", then "mal", in the recorded voice.
3. Miss a word on purpose: the rule card plays its recorded line.
4. Sync now.

CLAUDE TESTS AFTER:
Manifests hold all 185 keys and 2 rule ids, no older clip moved; s327.test.mts with CLIPS=1 after S-329.

---

## S-327: Storm Gantry words

Status: built, tested (Test 148, Dec 20, Studio 47e50c4)
Prewritten code: yes (studio-code/S-327)
Goes with: W6-L4 stage 3 (Build A, Words). Run after S-326 is synced.

Why: World 6 Level 4 teaches long words of three or four parts (fan | tas | tic) and two vowels that split (li | on).

PASTE INTO AI STUDIO:

```
Task S-327: Storm Gantry words. Do only this task. S-326 must already be built.

This is prewritten code: copy studio-code/S-327 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-327.patch, w6l4-words.ts or s327.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 Level 4 is Storm Gantry: long words of three or four parts (fan | tas | tic) and two vowels that split (li | on). Words and runes from Claude's list only. Runes are tap only. telescope and thunderstorm replace asteroid and disaster (the part "as" said alone is caught by the classroom-safe check), and the rune druen replaces bruen. (Claude, Dec 20, S-327)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-327: Storm Gantry words (studio-code/S-327)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 6 shows Level 4, Storm Gantry. It still looks like Cloud Deck until the World batch.
3. Play a wave. Long words show three parts with a mark before each (fan | tas | tic); helicopter shows four. Until S-328 some parts use the device voice.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-327; s327.test.mts 6 of 6.

---

## S-326: Storm Gantry reading code

Status: built, tested (Test 148, Dec 20, Studio b86a8db)
Prewritten code: yes (studio-code/S-326)
Goes with: W6-L4 stage 2 (the Code batch). Sync now.

Why: The code Storm Gantry needs before its words: tiles for long words and for two vowels that split, soft part clips, two rule cards and a speech check for any number of parts. No level uses it yet, so nothing a student sees changes.

PASTE INTO AI STUDIO:

```
Task S-326: Storm Gantry reading code. Do only this task.

This is prewritten code: copy studio-code/S-326 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/audio.ts, src/lib/speech.ts, src/data/level1.ts, src/components/RuneForgePanel.tsx, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx, src/data/ellSpanish.ts: use the .edits.txt file with the same name.
Do not copy S-326.patch or s326.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Long words of three or four parts and two vowels that split use syllable tiles, with a split mark before every part of a long word. A vowel alone in the middle of a long word plays a soft, quick clip (an | i | mal), and the i that says "ee" plays its own clip (ra | di | o); every other part plays as spelled. (Claude, Dec 20, S-326)
- The mic checks that every part of a long word is heard, and the second vowel of two vowels that split. fuel, cruel, duel and poem may be read in one beat. (Claude, Dec 20, S-326)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-326: Storm Gantry reading code (studio-code/S-326)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play one Cloud Deck wave with the mic: words are checked as before.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-326; s326.test.mts 9 of 9; mic replay of saved tries unchanged.

---

## W6-L3 Cloud Deck: close fix (stage 9, Dec 20)

One prompt: S-325, then Sync now. Then tell Claude.

---

## S-325: Six tap choices still sound like the real word

Status: built, tested (Test 147, Dec 20, Studio 2465d63)
Prewritten code: no (audio only)
Goes with: Mr. Scott's stage 8 listening list, Dec 20 (twentigh, dirtigh, sixtigh, windigh, fiftigh, and the empty row). Sync now.

Why: S-323 re-recorded the five Hangar Nine "igh" choices, and the voice still read them as twenty, dirty, sixty, windy and fifty. Claude measured the takes: the last vowel of sixtigh and fiftigh stays "ee" from start to end, with no "eye" in it. The plain spelling has now failed twice, so this time the voice reads the hint spelling only. Mr. Scott's list also named "embty"; that clip is no longer used (S-322 made it "emply"), so the take for emply is redone the same way.

PASTE INTO AI STUDIO:

```
Task S-325: re-record 6 clips in public/assets/audio/words/sprite.mp3. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json (the "en" entries of these 6 clips only), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips.

The last two takes of these words came out as the real word. This time do NOT give the voice the key spelling at all. Give the voice ONLY the text in the "Say this" column, exactly as written. Save the clip under the key name in the first column, exactly as it is.

Voice Leda, American English, one word, normal speed, no pause in the middle.

| Key name | Say this | Must sound like | Must NOT sound like |
| twentigh | twen-tie | TWEN + tie (as in "neck tie") | twenty |
| dirtigh | dir-tie | DIR + tie | dirty |
| sixtigh | six-tie | SIX + tie | sixty |
| windigh | win-dye | WIN + dye (rhymes with "high") | windy |
| fiftigh | fif-tie | FIF + tie | fifty |
| emply | emp-lee | EMP + lee (an l, no t) | empty |

The last sound of the first five must be the "eye" sound in "high", "my" and "tie", held to the end. If it ends in "ee", it is wrong: record it again.

Check each take before packing: have the model write down what it hears. Reject any take it writes as twenty, dirty, sixty, windy, fifty or empty, and record it again. In your reply, list each key with what the model heard.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Append the new takes to the end of the sprite; do not move any other clip. Afterwards, check that every clip in the manifest ends before the end of sprite.mp3, and say so in your reply.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-325: re-recorded twentigh, dirtigh, sixtigh, windigh, fiftigh and emply from hint spellings (Mr. Scott's stage 8 list)" with the check:audio output and what the model heard for each.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. AI Studio's reply lists all 6 keys, and none was heard as the real word.
3. Sync now. Then tell Claude.

CLAUDE TESTS AFTER:
Only those 6 "en" entries move; the sound file changed and starts with the old one byte for byte; every clip ends inside it; the last vowel of each "igh" take glides from "ah" to "ee" (first formant falls) and is not a flat "ee" like twenty; listening page rebuilt with the 6 under Changed only.

---

## W6-L3 Cloud Deck: Fixes batch (stage 7, Dec 20)

Run in this order: S-321 (the ear card trim, if not run yet), S-322, then S-323 (Sync now), then S-324 (Sync now). Then tell Claude. Then play Cloud Deck (stage 8).

---

## S-321: Trim the silent end of the ear rule card

Status: built, tested (Test 145, Dec 20, Studio ee5a73d)
Prewritten code: none needed (one number in a sound list)
Goes with: Mr. Scott's learning card check, Dec 20 (rule.ear.v1 marked Fix timing). Run any time, before or after the Cloud Deck World batch. Sync with the next sync.

Why: Claude measured the clip. Leda's voice ends at 12.72 seconds, but the clip runs to 13.86 seconds, so the card sits through more than a second of silence before it goes on (the other rule cards end about 0.3 seconds after the voice). Shortening the clip's length to 12.87 seconds keeps 0.15 seconds of quiet after the voice and cuts the rest. No new recording.

PASTE INTO AI STUDIO:

```
Task S-321: shorten one rule card clip. Do only this task. Change one number.

File to change: public/assets/audio/ui/manifest.json, the "rule.ear.v1" entry only. Also add a docs/SESSION-LOG.md entry.
Leave alone: the sprite file public/assets/audio/ui/sprite.mp3 (do not re-record or re-pack anything), every other entry in the manifest, everything in src/, the words sound pack, and every level.

In public/assets/audio/ui/manifest.json find this exact text (it appears once):
    "rule.ear.v1": [
      1023.8971,
      13.8555
    ],
and replace it with:
    "rule.ear.v1": [
      1023.8971,
      12.87
    ],

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-321: trimmed the silent end of rule.ear.v1 (13.8555 to 12.87 seconds) from Mr. Scott's learning card check."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync (with the next sync of the batch).
3. On the learning card page, the ear card says "Re-recorded since you marked it: check again". Play it: the line ends with "the same sound." and the card goes on with no long silence.

CLAUDE TESTS AFTER:
Only the rule.ear.v1 entry changed, to [1023.8971, 12.87]; the sprite bytes are the same; the clip's last 0.15 seconds are quiet and the voice is not cut; learning card page test passes.

---

## S-322: Cloud Deck: a new tap choice for "empty"

Status: built, tested (Test 145, Dec 20, Studio ee5a73d)
Prewritten code: yes (studio-code/S-322)
Goes with: Test 144 (W6-L3 stage 7) and Mr. Scott's listening list, Dec 20.

Why: The tap choice "embty" sounds the same as "empty" even when read perfectly, because the p in "empty" is barely spoken. A student hears two right answers. It becomes "emply", which also changes the part the card asks about ("ty").

PASTE INTO AI STUDIO:

```
Task S-322: one tap choice for the Cloud Deck word "empty". Do only this task.

This is prewritten code: copy studio-code/S-322 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists one FIND and REPLACE block; the FIND appears once. Do not retype or change anything. If the FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use level1.ts.edits.txt. The choice "embty" becomes "emply".

Leave alone: every other word, choice and level, all audio (S-324 records "emply"), speech checking, Spanish, save data.

Add this line to "Mr. Scott's decisions" in BUILD.md: "- The Cloud Deck word empty has the tap choices ampty and emply. embty is out: it sounds the same as empty. (Claude, Dec 20, S-322)"

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-322: empty's tap choice embty becomes emply (studio-code/S-322)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-322; s313.test.mts.

---

## S-323: Re-record 22 Hangar Nine clips from the listening list

Status: built, tested (Test 145, Dec 20, Studio ee5a73d)
Prewritten code: no (audio only)
Goes with: Mr. Scott's listening list, Dec 20. Run after S-322. Sync now.

Why: Mr. Scott marked these clips wrong; some sound exactly like another clip. Most are made-up tap choices next to a real word (leevel next to level). If the voice reads the real word, the student hears two right answers. Each sound spelling was checked and is right, so these are new takes only.

PASTE INTO AI STUDIO:

```
Task S-323: re-record 22 clips in public/assets/audio/words/sprite.mp3. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json (the "en" entries of these 22 clips only), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips.

Voice Leda, American English, a new take for each. Mr. Scott marked every one wrong. Most are made-up words. Read each exactly as spelled, by its letter sounds. The voice must never say the real word in the "must not sound like" note.

Runes:
1. "smojod" /ˈsmoʊdʒɑd/. smo (long o, as in "go") + jod (as in "job" with d). Stress on smo. Must not sound like "smajod" or "smudge".
2. "vidramp" /ˈvaɪdɹæmp/. vi (long i, as in "hi") + dramp (rhymes with "camp"). Stress on vi. Must not sound like "vid ramp" with a short i.
3. "bly" /blaɪ/. Rhymes with "fly" and "sky". Must not sound like "blee" or "bry".
4. "smy" /smaɪ/. Rhymes with "fly" and "sky". Must not sound like "smee" or "swy".

Made-up tap choices (the real word is beside each one on screen):
5. "zerro" /ˈzɛɹoʊ/. Short e as in "bed": "ZEH-roh". Must not sound like "zero".
6. "sepret" /ˈsipɹət/. "SEE-prit", with a clear p. Must not sound like "secret".
7. "prottect" /ˈpɹɑtɛkt/. "PRAH-tekt", stress on the first part. Must not sound like "protect".
8. "tinny" /ˈtɪni/. Short i as in "tin": "TIN-ee". Must not sound like "tiny".
9. "dutty" /ˈdʌti/. Short u as in "cup": "DUH-tee". Must not sound like "duty".
10. "neever" /ˈnivɚ/. Long e: "NEE-ver". Must not sound like "never".
11. "leevel" /ˈlivəl/. Long e: "LEE-vul". Must not sound like "level".
12. "ryver" /ˈɹaɪvɚ/. Long i: "RYE-ver". Must not sound like "river".
13. "moadel" /ˈmoʊdəl/. Long o: "MOH-dul". Must not sound like "model".
14. "lymit" /ˈlaɪmɪt/. Long i: "LYE-mit". Must not sound like "limit".
15. "caibin" /ˈkeɪbɪn/. Long a: "KAY-bin". Must not sound like "cabin".
16. "meetal" /ˈmitəl/. Long e: "MEE-tul". Must not sound like "metal".
17. "armigh" /ˈɑɹmaɪ/. "AR-my" with the last part rhyming with "high". Must not sound like "army".
18. "twentigh" /ˈtwɛntaɪ/. "TWEN-tie", last part rhymes with "high". Must not sound like "twenty".
19. "dirtigh" /ˈdɝtaɪ/. "DIR-tie", last part rhymes with "high". Must not sound like "dirty".
20. "sixtigh" /ˈsɪkstaɪ/. "SIX-tie", last part rhymes with "high". Must not sound like "sixty".
21. "windigh" /ˈwɪndaɪ/. "WIN-die", last part rhymes with "high". Must not sound like "windy".
22. "fiftigh" /ˈfɪftaɪ/. "FIF-tie", last part rhymes with "high". Must not sound like "fifty".

If the voice keeps saying the real word with the plain spelling, give it the hint spelling in quotes above (for example "ZEH-roh", "TWEN-tie") and keep the clip's key name exactly as it is.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Append the new takes to the end of the sprite; do not move any other clip.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the note, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-323: re-recorded 22 Hangar Nine clips from Mr. Scott's listening list" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync now.

CLAUDE TESTS AFTER:
Only those 22 "en" entries move; every other clip's start and length is unchanged; the sprite file itself changed on GitHub; listening page rebuilt with the 22 under Changed only.

---

## S-324: Cloud Deck clips: 8 new takes, emply, and the five card words again

Status: built, tested (Test 145, Dec 20, Studio 08937e4)
Prewritten code: no (audio only)
Goes with: Test 144 and Mr. Scott's listening list, Dec 20. Run after S-323 is synced. Sync now.

Why: Two jobs, both Cloud Deck sound. (a) Mr. Scott marked 8 Cloud Deck clips wrong, and S-322 needs a clip for "emply". (b) S-319's five card words (beacon, check, drift, rumble, seek) are in the manifest, but the sound file on GitHub never got them: their places start after the end of the file, so tapping them plays nothing.

PASTE INTO AI STUDIO:

```
Task S-324: 14 clips in public/assets/audio/words/sprite.mp3. Audio only: change no code. Do only this task. S-322 must already be built.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json (the "en" entries of these 14 clips only), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, the "es" Spanish audio, UI sounds and rule clips.

Voice Leda, American English, a new take for each. Read each exactly as spelled.

A. Re-record (Mr. Scott marked these wrong; several sounded exactly like their partner):
1. "tumble" /ˈtʌmbəl/. The real word, with a clear b: "TUM-bul".
2. "tumple" /ˈtʌmpəl/. A clear p: "TUM-pul", rhymes with "rumple". Must not sound like "tumble".
3. "scrample" /ˈskɹæmpəl/. A clear p: "SCRAM-pul", rhymes with "sample". Must not sound like "scramble".
4. "caple" /ˈkeɪpəl/. Long a and a clear p: "KAY-pul", rhymes with "maple". Must not sound like "cable".
5. "throbble" /ˈθɹɑbəl/. th as in "throw", then "ROB-bul": "THRAH-bul". Must not sound like "throttle".
6. "syngle" /ˈsaɪŋɡəl/. Long i: "SYE-ngul". Must not sound like "single".
7. "aingle" /ˈeɪŋɡəl/. Long a: "AY-ngul". Must not sound like "angle".
8. "ampty" /ˈæmpti/. Short a as in "cat": "AMP-tee". Must not sound like "empty".

B. New (from S-322):
9. "emply" /ˈɛmpli/. "EMP-lee", rhymes with "simply" with an e. Must not sound like "empty".

C. The five card words from S-319. Their manifest entries point past the end of the sprite, so they play nothing. Record them, append them, and change their five manifest entries to the new places:
10. "beacon" /ˈbikən/, stress on bea.
11. "check" /tʃɛk/.
12. "drift" /dɹɪft/.
13. "rumble" /ˈɹʌmbəl/.
14. "seek" /sik/.

If the voice keeps the wrong sound with the plain spelling, give it the hint spelling in quotes above and keep the clip's key name exactly as it is.

Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB. Append the new takes to the end of the sprite; do not move any other clip. Afterwards, check that every clip in the manifest ends before the end of sprite.mp3 (the length of the sound file), and say so in your reply.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the note, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.

Run npm run check:audio, npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-324: Cloud Deck clips: 8 new takes, emply, and beacon, check, drift, rumble, seek" with the check:audio output.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Cloud Deck to Wave 2. In the scout report, tap "drift": you hear it.
3. Sync now. Then tell Claude.

CLAUDE TESTS AFTER:
Only those 14 "en" entries move; every manifest clip ends inside the sprite; the empty card offers ampty and emply, both with clips; listening page rebuilt with the 14 under Changed only.

---

## W6-L3 Cloud Deck: the three batches (stage 2, Dec 20)

Run in this order. Each batch ends with a sync.
1. **Code batch:** S-312, then Sync now. Nothing a student sees changes yet.
2. **Words batch:** S-313, then S-314 (Sync now), then S-315 (Sync now). Then tell Claude, so the listening page can be rebuilt (stage 4).
3. **World batch:** S-316, S-317, S-318, then S-319 (Sync now), then S-320 (Sync now). Then tell Claude for the stage 6 test.

The World batch does not wait for the listening page; it may run the same day.

---

## S-320: Cloud Deck looks

Status: built, tested (Test 144, Dec 20, Studio 331ad25)
Prewritten code: no
Goes with: W6-L3 stage 5 (Build B, World). Run after S-319. Sync now.

Why: Claude's code gives the Radar Tower a plain green bolt and no ring of its own. The look is your job.

PASTE INTO AI STUDIO:

```
Task S-320: Cloud Deck looks. Do only this task. S-318 must already be built.

All drawing is in src/game/CanvasBattleEngine.ts.
1. Radar Tower. It stands on its banked picture (src/assets/images/sprite_radar_tower_1797726016668.jpg, white background removed the same way as other towers). Draw its seeing ring: a faint green ring at its reach, with a slow sweep line that turns once every 3 seconds, like a radar screen. Wide Radar: a wider ring (it already has the longer reach). Target Lock: a small green lock mark on the creature it is aiming at. Keep the ring faint so the road and creatures stay easy to see.
2. Cloud Ray. It flies on its banked picture (sprite_cloud_ray_1797726443490.jpg). Outside every seeing ring on Normal and up it is already drawn faint (the Smoke Phantom's look); keep that. When it enters a Radar Tower's or Sentinel Lens's ring, it fades in over about 0.3 seconds instead of popping in.
3. Storm Mech. It walks on its banked picture (sprite_storm_mech_1797726560912.jpg). When a zap reaches it (a Tesla Spire, Shock Trap or drone), show a small spark on its metal coat that fades in about 0.3 seconds, so a student sees the zap did nothing. Also show "No effect" in small text above it, at most once every 2 seconds.
No flashing: nothing may blink or flash the screen. Follow the calm motion setting (this.isCalmMotion()). Keep it light enough for a school Chromebook.
Do not change any damage, range, timing, target, number, creature, sound or word. Leave every other file alone.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-320: Cloud Deck looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Cloud Deck on Normal: a Radar Tower shows a faint green ring with a turning sweep line. A Cloud Ray is faint until it flies into the ring, then it fades in and your towers hit it.
3. Put a Tesla Spire by the road in Wave 2: when it zaps the Storm Mech, you see a small spark and "No effect". Nothing flashes.
4. Sync now. Then tell Claude.

CLAUDE TESTS AFTER:
Diff is drawing only; s316_318.test.mts; w6l3_play.py at both sizes; stage 6 test report with the ranked problem list.

---

## S-319: Five new clips for the Cloud Deck cards

Status: built, tested (Test 144, Dec 20, Studio 0989016): the manifest synced but the sound file did not; the five clips are redone in S-324
Prewritten code: no (audio only)
Goes with: W6-L3 stage 5. Run after S-318. Sync now.

Why: Five words in the orders and scout reports have no clip yet. Every card word can be tapped and heard.

PASTE INTO AI STUDIO:

```
Task S-319: five word clips. Audio only: change no code. Do only this task.

Voice Leda, as in BUILD.md section 5. Pack them into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. beacon: /ˈbikən/, stress on bea.
2. check: /tʃɛk/.
3. drift: /dɹɪft/.
4. rumble: /ˈɹʌmbəl/.
5. seek: /sik/.
Then run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-319: five clips for the Cloud Deck cards."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In a Cloud Deck scout report, tap "drift": you hear it in the recorded voice.
3. Sync now.

CLAUDE TESTS AFTER:
Manifest has all five, no older clip moved; w6l3/clipgap.mts shows no word without a clip.

---

## S-318: Cloud Deck battle orders and scout reports

Status: built, tested (Test 144, Dec 20, Studio 0989016)
Prewritten code: yes (studio-code/S-318)
Goes with: W6-L3 stage 5. Run after S-317.

Why: 48 battle orders and six scout reports, each with its own question and the hide-the-report bonus.

PASTE INTO AI STUDIO:

```
Task S-318: Cloud Deck battle orders and scout reports. Do only this task. S-317 must already be built.

This is prewritten code: copy studio-code/S-318 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-318.patch.
Leave alone: every other file. Every older level's orders and scout reports must stay as they are.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The title stays Cloud Deck, and its cards say "the base", never "deck" (Mr. Scott, Dec 20).
- Cloud Deck cards call the Cloud Ray "the ray", the Storm Mech "the storm brute", the Radar Tower "the radar", the Rift Anchor "the beacon" and the hole in the middle "the open well". (Claude, Dec 20, S-318)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-318: Cloud Deck battle orders and scout reports (studio-code/S-318)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Cloud Deck to Wave 2: a scout report opens and asks "What will the ray follow?". Before Wave 3 a Battle Order opens.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-318; s316_318.test.mts 6 of 6; w6l3_play.py at both sizes.

---

## S-317: Cloud Deck map, waves and health

Status: built, tested (Test 144, Dec 20, Studio 0989016)
Prewritten code: yes (studio-code/S-317)
Goes with: W6-L3 stage 5. Run after S-316.

Why: The traced map, its tower ground, seven waves and the health the smart plans set. The Rift Anchor badge goes above the crystal from the start, since the beacon sits low on the map.

PASTE INTO AI STUDIO:

```
Task S-317: Cloud Deck map, waves and health. Do only this task. S-316 must already be built.

This is prewritten code: copy studio-code/S-317 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/buildGround.ts, src/game/sprites.ts, src/game/CanvasBattleEngine.ts: use the .edits.txt file with the same name.
Do not copy S-317.patch.
Leave alone: every other file. The Cloud Deck painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Cloud Deck (W6-L3) map, as sketched and painted (Mr. Scott, Dec 20): a ring of deck round one open well. Two roads from the two rifts run on opposite sides of the well, join near the end and loop to the beacon (the Rift Anchor). The well and the two broken corners take no tower ("No tower can stand in open sky"). No bridges.
- Cloud Deck health: Easy 0.20, Normal 0.30, Hard 0.32, Expert 0.30; 700 start crystals; full trap power. Easy has its own wave list at 0.6 of every count. The Rift Anchor badge sits above the crystal. (Claude, Dec 20, smart plans on the traced map, S-317)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-317: Cloud Deck map, waves and health (studio-code/S-317)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Cloud Deck: you see the top deck with the open well, two broken corners and the beacon. "Rift Anchor 20/20" shows above the beacon's crystal. Try to place a tower in the well: it says "No tower can stand in open sky".
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-317; Lab BUILT=1 plan A Expert 8 of 8; w6l3_play.py.

---

## S-316: Radar Tower, Cloud Ray and Storm Mech

Status: built, tested (Test 144, Dec 20, Studio 0989016)
Prewritten code: yes (studio-code/S-316)
Goes with: W6-L3 stage 5 (Build B, World). Run after the Words batch (S-313 to S-315) is synced.

Why: World 6's third new tower and two new creatures. The Radar Tower lets every tower see a hidden Cloud Ray, and the Storm Mech shrugs off zaps.

PASTE INTO AI STUDIO:

```
Task S-316: Radar Tower, Cloud Ray and Storm Mech. Do only this task. S-313 must already be built.

This is prewritten code: copy studio-code/S-316 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/data/intel.ts, src/data/ellSpanish.ts, src/components/BattleHUD.tsx, src/balance/testPlans.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-316.patch or s316_318.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before. The three pictures are already in src/assets/images; do not change them.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Radar Tower gives a seeing ring like the Sentinel Lens (reach 11, Wide Radar 14): while a hidden creature is inside it, every tower can aim at it. It also shoots, ground and air, plain damage. Wide Radar and Target Lock both open with the tower. No field limit. (Claude, W6-L3 brief, S-316)
- The Cloud Ray flies and hides. It is plainly visible on Easy and hidden on Normal and up (Mr. Scott, Dec 20). The Storm Mech has a metal coat (35%) and a zap does nothing to it. (Claude, Dec 20, S-316)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-316: Radar Tower, Cloud Ray and Storm Mech (studio-code/S-316)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Cloud Deck still looks like Hangar Nine until S-317. That is fine.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-316; s316_318.test.mts after S-318.

---

## S-315: Cloud Deck clips: tap choices

Status: built, tested (Test 143, Dec 20, Studio c5eee7d)
Prewritten code: no (audio only)
Goes with: W6-L3 stage 3. Run after S-314. Sync now.

Why: Students hear each tap choice beside the real word, so every made-up choice needs a voice that differs from the word.

PASTE INTO AI STUDIO:

```
Task S-315: Cloud Deck tap choice clips. Audio only: change no code. Do only this task. S-314 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack them into public/assets/audio/words/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Choice clips, 152. The full list and how each one sounds is docs/drafts/w6l3-choice-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file. Watch these:
   - Each choice is made up and must sound different from its real word. Say exactly the sound spelling.
   - Many choices swap the long and short sound of the first part: litle is /ˈlaɪtəl/ (like "light-ul"), never "little". midle is /ˈmaɪdəl/. setle is /ˈsitəl/. symple is /ˈsaɪmpəl/.
   - The end part says "ul": vattle is /ˈvætəl/, puzle is /ˈpjuzəl/.
   - Stress the part after the mark ˈ.
2. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-315: Cloud Deck tap choice clips."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Cloud Deck, tap the choices on a word: each plays a recorded voice, and none sounds like the real word.
3. Sync now. Then tell Claude, so the listening page can be rebuilt.

CLAUDE TESTS AFTER:
Manifest holds all 152 choices, no older clip moved; s313.test.mts with CLIPS=1; merge both drafts into docs/word-ipa.json; rebuild the listening page and the learning card page (stage 4).

---

## S-314: Cloud Deck clips: words, runes, parts and rule lines

Status: built, tested (Test 143, Dec 20, Studio c5eee7d)
Prewritten code: no (audio only)
Goes with: W6-L3 stage 3. Run after S-313. Sync now.

Why: Every word, rune and part needs a recorded voice, plus two rule lines.

PASTE INTO AI STUDIO:

```
Task S-314: Cloud Deck clips (words, runes, parts, rule lines). Audio only: change no code. Do only this task. S-313 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Voice Leda for every clip, as in BUILD.md section 5. Pack word and part clips into public/assets/audio/words/sprite.mp3 and its manifest; the rule clips into public/assets/audio/ui/sprite.mp3 and its manifest. Do not move or re-record any existing clip.
1. Word, rune and part clips, 163. The full list and how each one sounds is docs/drafts/w6l3-word-ipa.json in the rift-runners repo (sound spellings in IPA). Record every key in that file, using the key exactly as the clip name (syl:dle is a clip named syl:dle). Watch these:
   - The le parts say "ul" with the consonant in front: syl:ble is /bəl/ ("bul"), syl:dle is /dəl/ ("dul"), syl:gle, syl:ple, syl:tle, syl:zle, syl:cle and syl:kle the same way. Never "bleh" or "lee".
   - A part that ends in a vowel says the long sound: syl:ta is /teɪ/ (like "tay"), syl:sta is /steɪ/, syl:no is /noʊ/, syl:a is /eɪ/ (the letter a), syl:i is /aɪ/ (the letter i), syl:smi is /smaɪ/. A part that ends in a consonant says the short sound: syl:sin is /sɪn/, syl:hun is /hʌn/.
   - syl:ea is /i/ and syl:nee is /ni/ (eagle, needle).
   - Every part alone is short and clear, the same loudness as a one-syllable word clip.
   - Two-part words stress the part after the mark ˈ. Most stress the first part (CAN-dle). complete, explain, explore, explode, extreme, inspect, transmit, instruct, construct and surprise stress the second part.
   - Runes (blupple, pruggle, temfrop and the rest) are made up. Say exactly the sound spelling.
2. Rule clips, 2, with exactly this text:
   rule.cle.v1: "A consonant and le at the end? Count back three letters and split there. If the first part ends in a vowel, the vowel is long: ta, ble, table. If it ends in a consonant, the vowel is short: can, dle, candle."
   rule.vcccv.v1: "Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred."
3. Run npm run check:audio. A new clip may show only one reason: "extra key not in docs/word-ipa.json". Any other reason on a new clip must be fixed.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-314: Cloud Deck word, rune and part clips and two rule lines."
```

Done when (Mr. Scott checks):
1. Lint and build pass; check:audio shows no new clip with a reason other than "extra key".
2. In Cloud Deck, tap the two parts of table: you hear "tay", then "bul", in the recorded voice.
3. Miss a word on purpose: the rule card plays its recorded line.
4. Sync now.

CLAUDE TESTS AFTER:
Manifests hold all 163 keys and 2 rule ids, no older clip moved; s313.test.mts with CLIPS=1 after S-315.

---

## S-313: Cloud Deck words

Status: built, tested (Test 143, Dec 20, Studio c5eee7d)
Prewritten code: yes (studio-code/S-313)
Goes with: W6-L3 stage 3 (Build A, Words). Run after S-312 is synced.

Why: World 6 Level 3 teaches consonant-le (can | dle, ta | ble) and three consonants in the middle (hun | dred).

PASTE INTO AI STUDIO:

```
Task S-313: Cloud Deck words. Do only this task. S-312 must already be built.

This is prewritten code: copy studio-code/S-313 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/data/buildGround.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-313.patch, w6l3-words.ts or s313.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 Level 3 is Cloud Deck: consonant-le (can | dle, ta | ble) and three consonants in the middle (hun | dred). Words and runes from Claude's list only. Runes are tap only. humble replaces rumble in the word pool, because the part "rum" is caught by the classroom-safe check. (Claude, Dec 20, S-313)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-313: Cloud Deck words (studio-code/S-313)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 6 shows Level 3, Cloud Deck. It still looks like Hangar Nine until the World batch.
3. Play a wave. Words show two parts (can | dle, hun | dred). Until S-314 some parts use the device voice.
4. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-313; s313.test.mts 6 of 6.

---

## S-312: Cloud Deck reading code

Status: built, tested (Test 143, Dec 20, Studio c5eee7d)
Prewritten code: yes (studio-code/S-312)
Goes with: W6-L3 stage 2 (the Code batch). Sync now.

Why: The code Cloud Deck needs before its words: consonant-le and three-consonant tiles, two rule cards and a speech check for the le ending. No level uses it yet, so nothing a student sees changes.

PASTE INTO AI STUDIO:

```
Task S-312: Cloud Deck reading code. Do only this task.

This is prewritten code: copy studio-code/S-312 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/audio.ts, src/lib/speech.ts, src/data/level1.ts, src/components/BattleHUD.tsx, src/data/ellSpanish.ts: use the .edits.txt file with the same name.
Do not copy S-312.patch or s312.test.mts.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Consonant-le and three-middle-consonant words are two-part words with syllable tiles. A consonant-le word splits by counting back three letters (can | dle, ta | ble), and its le part plays its own syl: clip. (Claude, Dec 20, S-312)
- For a consonant-le word, the le part counts only as well as its final l is heard, so "can" alone misses for candle. (Claude, Dec 20, S-312)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-312: Cloud Deck reading code (studio-code/S-312)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play one Hangar Nine wave with the mic: words are checked as before.
3. Sync now.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-312; s312.test.mts 7 of 7; mic replay of saved tries unchanged.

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
