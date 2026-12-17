# AI Studio Prompts: Archive

Prompts that were tested or cancelled. Kept for history. Do not run any of these. Moved December 2, 2026.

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

## S-117: Long vowel words must be read with the long vowel (speech check, one line)

Status: tested (Test 59, Studio 1ebcb62)
Goes with: Test 56 problem 3 (odd passed for old on one of four voice profiles in AI Studio's S-107 benchmark)

Why: for the long vowel words with no silent e (find, kind, mind, child, wild, old, told, hold, gold, cold, bolt, most, post, troll), S-106 made the speech check trust whatever vowel Azure lists in the word, instead of the vowel the word should have. If Azure lists the wrong vowel for the word (it did for "odd" said for "old" on the male test voice), a short vowel reading passes. Claude tested the one-line fix below on a scratch copy of speech.ts: the logged "odd for old" reading now misses, every correct reading, every other swap and all 150 saved mic readings score exactly as before.

PASTE INTO AI STUDIO:

```
Task S-117: in the speech check, a long vowel word with no silent e must be judged against the long vowel. One line in src/lib/speech.ts. Do only this task.

Files to change: src/lib/speech.ts (one line in scoreAzureWord), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else in speech.ts, every other file, word lists, audio, save data.

1. In scoreAzureWord, find this line:
   const want = explicitKey === 'long_closed' ? v.p : shortVowel(target) || v.p;
   Replace it with:
   const want = explicitKey === 'long_closed' ? (/[aeiou]/.exec(String(target).toLowerCase())?.[0] === 'i' ? 'aɪ' : 'oʊ') : shortVowel(target) || v.p;
   That means: for a long_closed word, the wanted vowel is aɪ when the word's vowel letter is i (kind, find, mind, child, wild) and oʊ when it is o (old, told, hold, gold, cold, bolt, most, post, troll). Nothing else changes.

2. Check it with the Azure benchmark you already have (BUILD.md section 4 B, 4 voice profiles):
   a. All 14 long_closed words read correctly: every word must pass on all 4 profiles as it did in S-107 (find, old, told, kind, post, mind, child, hold, gold, cold, wild, bolt, troll, most). If any word that passed in S-107 now fails when read correctly, stop, do not ship the change, and tell Mr. Scott which word and the phoneme list.
   b. The swaps that must miss: odd for old (must now miss on all 4 profiles), kin for kind, mint for mind, hole for hold, cot for cold, will for wild, mist for most. Report the table.
   c. Run your saved Azure replays for the other patterns (short vowels, silent e, ng, nk, tch, double letters, end blends, start blends) and confirm every outcome is unchanged.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-117: long vowel words with no silent e are checked against aɪ or oʊ (odd for old now misses)." with the table from step 2. In BUILD.md section 4 C, change the long_closed line to say: "long_closed is never inferred, only set by a word's own pattern, and its wanted vowel is aɪ for an i word and oʊ for an o word."
```

CLAUDE TESTS AFTER:
- The line in speech.ts is exactly as written and nothing else in the file changed (diff against e34f25e).
- Claude's scratch table (tools/studio-tests/s117_long_closed.mts in this repo): odd for old, "kihnd" and "kin" miss; every correct long vowel reading passes; all 150 saved mic readings and the 92 start-blend readings score the same in plain, grace and Spanish modes.
- AI Studio's benchmark in the session log: 14 of 14 correct words pass 4 of 4; odd for old misses 4 of 4.

---

## S-108: Lab speed 1: stop copying tower stats; creatures keep their own data (Lab only)

Status: tested (Test 57, passed)
Goes with: Fable Lab speed review 3.2 A and B; CHECKLIST Lab speed

PASTE INTO AI STUDIO:

```
Task S-108: Make the Balance Lab's battle step faster. Lab only, no change to any result. Touch only src/balance/sim.ts. Do not touch bot.ts, labRunner.ts, powerPlanRunner.ts, any level, tower, creature, word, speech checking, Spanish supports or save data. The real game (CanvasBattleEngine.ts) must not change. Nothing a student sees may change.

The rule: every number the Lab prints must stay exactly the same, to the last digit. Do not reorder any math, change any formula, round anything, or "tidy" nearby code.

1. Stop copying tower stats. In sim.ts, function getDefenderStats, change
      return { ...cfg.spec[def.spec].stats };
   to
      return cfg.spec[def.spec].stats;
   and change
      return { ...cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)] };
   to
      return cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)];
   Put this comment on the line above the function:
      // Returns the tower data's own stats object. Read only: never write to it.
   Then check: nothing in sim.ts may ever write to the object getDefenderStats returns (for example st.range = ..., st.dmg *= ...). Today nothing does. Do not add any.

2. Each creature keeps its own data record.
   a. In the CreatureRuntime interface, add this line right after "type: CreatureType;":
      cfg: SimExtraCreatureDef;
   b. In spawnCreature, the creature object (const cr: CreatureRuntime = { ... }) gets "cfg," on the line right after "type,". The local variable cfg already holds this.getCreatureDef(type) there.
   c. Replace every this.getCreatureDef(X.type), where X is a creature (cr, a, b, o, c, v, cand or primary), with X.cfg. There are 19 of them, including the one inside isCreatureFlying. Examples:
      this.getCreatureDef(cr.type).slowResist   becomes   cr.cfg.slowResist
      const aCfg = this.getCreatureDef(a.type);  becomes   const aCfg = a.cfg;
   d. Leave these 3 alone: this.getCreatureDef(grp.type) (two places, grp is a wave group) and this.getCreatureDef(type) inside spawnCreature.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add this line to BUILD.md under the Balance Lab notes: "sim.ts getDefenderStats returns the data's own stats object (read only, S-108). Creatures carry cfg from spawnCreature."

Done when: lint and build pass; the Balance Lab tab still runs a level and the Power Plan tab still runs a Tune to ramp; the game itself plays the same. Do not sync yet (sync after S-110).
```

CLAUDE TESTS AFTER: diff of sim.ts matches fast_patch.py A and B; `lab_cells.mts` hashes at seeds 101 and 202 identical to the unchanged copy; golden check identical; W4-L1 Expert and W8-L1 Hard Tune to ramp hashes identical.

---

## S-109: Lab speed 2: faster range checks with the same answers (Lab only)

Status: tested (Test 57, passed)
Goes with: Fable Lab speed review 3.2 C

PASTE INTO AI STUDIO:

```
Task S-109: Faster "is this creature in range" checks in the Balance Lab's battle step. Lab only, no change to any result. Touch only src/balance/sim.ts. Do not touch bot.ts, the real game (CanvasBattleEngine.ts), levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Lab prints must stay exactly the same, to the last digit.

1. In sim.ts, add these two functions just above the line "class HeadlessBattleSim {". Copy them exactly, including the 1.000001 and 0.999999 numbers and the Math.hypot fallback lines. The fallback is what keeps the answers identical; never remove it.

// Same answer as Math.hypot(dx, dy) <= r (r must be 0 or more). The squared test settles every case
// except a hair-thin band at the edge, where the original Math.hypot test decides.
function within(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) <= r;
}
// Same answer as Math.hypot(dx, dy) < r.
function withinStrict(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) < r;
}

2. Inside these three functions only: castHeroPower, maybeCastHeroPowers and stepWaveTick, replace
      Math.hypot(A, B) <= R     with   within(A, B, R)
      Math.hypot(A, B) < 150    with   withinStrict(A, B, 150)
   Keep A, B and R exactly as written. There are 23 places: 21 with "<=" and 2 with "< 150". Example:
      Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
   becomes
      within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
   Do not change any other Math.hypot in the file: the placement checks near the top (the "< 70", "< 76", "< 46", "< 72", "< 78", "< 48" ones) and any Math.hypot that works out a distance or a direction stay as they are.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "sim.ts range checks use within() and withinStrict() (S-109). They must keep the Math.hypot fallback."

Done when: lint and build pass; sim.ts has 21 within( calls and 2 withinStrict( calls inside the three functions; the Balance Lab and Power Plan tabs still run. Do not sync yet (sync after S-110).
```

CLAUDE TESTS AFTER: count of within/withinStrict calls (21 and 2) and the helper text; same number checks as S-108.

---

## S-110: Lab speed 3: trail directions worked out once; step helpers become methods (Lab only)

Status: tested (Test 57, passed)
Goes with: Fable Lab speed review 3.2 E and D

PASTE INTO AI STUDIO:

```
Task S-110: Two more speedups in the Balance Lab's battle step. Lab only, no change to any result. Touch only src/balance/sim.ts. bot.ts has its own copy of the path class: leave bot.ts alone. Do not touch the real game (CanvasBattleEngine.ts), levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Lab prints must stay exactly the same, to the last digit.

1. SmoothPath (in sim.ts) works out each trail piece's direction once.
   a. Next to "private cumLen: number[] = [];" add four lists:
      private segDx: number[] = [];
      private segDy: number[] = [];
      private segTx: number[] = [];
      private segTy: number[] = [];
   b. At the end of the constructor, after "this.totalLen = Math.max(1, acc);", add:
      for (let i = 0; i < this.samples.length - 1; i++) {
        const dx = this.samples[i + 1].x - this.samples[i].x;
        const dy = this.samples[i + 1].y - this.samples[i].y;
        const d = Math.hypot(dx, dy) || 1;
        this.segDx.push(dx);
        this.segDy.push(dy);
        this.segTx.push(dx / d);
        this.segTy.push(dy / d);
      }
   c. In pointAt, keep the search for lo and hi and the frac line exactly as they are. Replace the part from "const a = this.samples[lo];" to the end of the return statement with:
      const a = this.samples[lo];
      if (hi !== lo + 1) {
        // Only possible on a path with a single sample; keep the original arithmetic.
        const b = this.samples[hi];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const d = Math.hypot(dx, dy) || 1;
        return { x: a.x + dx * frac, y: a.y + dy * frac, tx: dx / d, ty: dy / d };
      }
      return {
        x: a.x + this.segDx[lo] * frac,
        y: a.y + this.segDy[lo] * frac,
        tx: this.segTx[lo],
        ty: this.segTy[lo],
      };

2. The two small helper functions made inside stepWaveTick on every step become ordinary methods.
   a. Delete the two arrow functions "const tagNewProjectiles = () => { ... };" and "const mergeSplitChildren = () => { ... };" from inside stepWaveTick.
   b. Add these two methods to the class, just above "private stepWaveTick(dt: number)":
      private tagNewProjectiles(prevDef: DefenderRuntime | null, projStartIdx: number): void {
        if (!prevDef) return;
        for (let i = projStartIdx; i < this.projectiles.length; i++) {
          this.projectiles[i].owner = prevDef;
        }
      }

      private mergeSplitChildren(allCreatures: CreatureRuntime[]): void {
        if (this.creatures !== allCreatures) {
          for (const c of this.creatures) {
            if (!allCreatures.includes(c)) allCreatures.push(c);
          }
        }
      }
   c. They are called in two places today, each as "mergeSplitChildren();" then "tagNewProjectiles();". Change both places to:
      this.mergeSplitChildren(allCreatures);
      this.tagNewProjectiles(prevDef, projStartIdx);
      Same two places, same order, same variables as today. Do not move the calls.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Lab speed S-108 to S-110 are in sim.ts. Any later sim.ts change must keep them."

Done when: lint and build pass; the Balance Lab and Power Plan tabs still run; the game plays the same. Sync to GitHub now (end of Batch A: S-108, S-109, S-110).
```

CLAUDE TESTS AFTER: sim.ts diff against fast_patch.py E and D; full same-number checks for Batch A (lab_cells hashes at seeds 101 and 202 over every built level, golden check, two Tune to ramp cells), and timing before and after.

---

## S-103: Start blends: stop failing blank, blink and frog when read right

Status: tested (Test 53, Dec 6; Studio 7c7dc69; new version, replaced the stopped first version)
Goes with: Test 51 problem 1, Test 52 problem 1

Why: AI Studio's benchmark (Studio session log, "S-103 ... stopped at Step 2") showed 9 of 60 correct readings of start-blend words failing: blank (2 voices), blink (2), frog (2), freng (2) and frung (1). Two things cause it. When Azure hears the b in blank as the l after it, the check wants the b at 99 or more; correct blanks scored 94 and 95, while every dropped-letter reading (lack for black, lock for block) scored 88 or less. When Azure hears the first letter as some other sound (b as u, f as sh or t), the check wants 95 or more, even when the l or r is clean. Claude set three new limits from the table and ran all 92 benchmark readings through a copy of the new code: 58 of 60 correct readings pass (only teen blink, where Azure heard the l as r, and male freng, where the r scored 82, still miss) and all 32 dropped-letter readings still miss, in plain, grace and Spanish modes. Mr. Scott's 150 saved mic readings score exactly the same. The same change closes a gap in grace mode, where lack read for black passes today.

PASTE INTO AI STUDIO:

```
Task S-103: stop the start-blend check from failing blank, blink, frog and freng when they are read right. Do only this task. The numbers are Claude's, set from your S-103 benchmark table; do not change them.

Files to change: src/lib/speech.ts (four constants above scoreAzureWord, and the initial L-blend and R-blend check inside it), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, every other speech check (sh, ch, th, wh, ck, ng, nk, s-blends, end blends, vowels, silent e), the liquid branch of the blend check (the "if" that tests liqSc), src/lib/audio.ts, the battle engine, src/balance/, save data, voice fits.

1. In src/lib/speech.ts, right above "export function scoreAzureWord(", add:

// S-103: first-letter limits for start blends (bl, cl, fr, gr and the rest), set by Claude from the S-103 benchmark table (Dec 6).
// First letter heard as the l or r after it: dropped-letter readings (lack, lock) topped out at 88; correct blank scored 94 and 95.
const BLEND_LEAD_SWALLOW_FLOOR = 92;
// First letter heard as some other sound while the l or r is clean (95 or more): its limit drops from 95 (grace 84) to 75.
const BLEND_CLEAN_LIQUID = 95;
const BLEND_LEAD_CLEAN_LIQUID_FLOOR = 75;
// Real letter swaps keep the old limit (plack for black, vrog for frog, glap for clap).
const BLEND_LEAD_NEAR_SWAPS: Record<string, string[]> = {
  b: ['p', 'd'], p: ['b'], d: ['b', 't'], t: ['d'], k: ['g'], g: ['k'], f: ['v', 'θ'], s: ['ʃ', 'z'],
};

2. In scoreAzureWord, in the initial L-blend and R-blend check, right after the line
      const leadSwapFloor = blendGrace ? 84 : 95;
   add:
      const liquidClean = liqSc >= BLEND_CLEAN_LIQUID && (!liqTop || liqTop === expectedLiquid);
      const leadNearSwap = Boolean(leadTop && (BLEND_LEAD_NEAR_SWAPS[leadPh.p] || []).includes(leadTop));
      const heardDroppedLead = normTokens(res.heard || '').includes(targetLower.slice(1));
      const leadOtherFloor = liquidClean && !leadNearSwap && !heardDroppedLead && !heardSingleWord
        ? Math.min(leadSwapFloor, BLEND_LEAD_CLEAN_LIQUID_FLOOR)
        : leadSwapFloor;

3. In the same check, the lead branch (the "else if" after the liquid branch) has these two lines:
        (mismatchedLead && leadSc < leadSwapFloor) ||
        (leadSwallowedByLiquid && !blendGrace && leadSc < 99)
   Replace them with:
        (mismatchedLead && !leadSwallowedByLiquid && leadSc < leadOtherFloor) ||
        (leadSwallowedByLiquid && (leadSc < BLEND_LEAD_SWALLOW_FLOOR || heardDroppedLead))
   Keep the first line of the condition (leadSc < leadFloor) and the body of the branch exactly as they are. Change nothing else.

4. Run the S-103 benchmark again with the change: the same 15 correct readings and 8 dropped-letter readings, the same 4 voice profiles (92 Azure checks). Put the after table in the session log in the same layout as before. Claude expects 58 of 60 correct readings to pass (teen blink and male freng still miss) and all 32 dropped-letter readings to miss. If any dropped-letter reading passes, undo steps 1 to 3, write the table in the session log, and tell Mr. Scott that Claude needs the numbers.

5. Must keep working: speech checking for every word in Worlds 1 to 3 (the saved Azure results in tools/studio-tests/mic-fixtures in jimmaoscott-lang/rift-runners must score exactly the same), tap mode, Spanish supports, voice fits and Voice Check, rift locks, saved progress, the Balance Lab and Builder Mode.

6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry starting: "S-103: start blend check no longer fails a clean blend when Azure blurs the first letter (blank, blink, frog, freng)." In BUILD.md section 4 C add one line: "Start blends (S-103, Claude's numbers): when Azure hears the first letter as the l or r after it, the first letter needs 92 in every mode, and the reading misses if Azure heard the word without its first letter. When Azure hears the first letter as another sound and the l or r is clean (95 or more), the first letter needs 75, except real swaps (b for p or d, f for v, k for g and the like), which keep 95 (grace 84)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The session log shows the after table: 58 of 60 correct readings pass (only teen blink and male freng miss) and all 32 dropped-letter readings miss.
3. Play a World 2 blend level for a minute: words read right still pass.
4. On a real mic in Mistveil Gorge or a World 2 level: read blank, blink and frog right (should pass), then read "lack" when black comes up (should miss).

CLAUDE TESTS AFTER:
- Diff touches only the four constants, the six new lines and the two changed lines in speech.ts, BUILD.md and the session log.
- tools/studio-tests/s103_table.mts on the built speech.ts, plain, grace and Spanish: 90 of 92 right, 0 dropped-letter passes (same as Claude's scratch copy).
- tools/studio-tests/s103b_trial.mts: 0 problems.
- tools/studio-tests/mic_replay.mts on all three fixtures, three modes: identical to Test 52.
- Compare AI Studio's after table with Claude's expected outcomes row by row.

---

## S-105: Drop "length" from Mistveil Gorge

Status: tested (Test 52, Dec 6; Studio 74bf4c4)
Goes with: Test 51 problem 2

Why: Azure's dictionary accepts "lenth" as a way to say length, so the game cannot tell length from lenth in speak mode, and "lenth" is a tap choice students are told is wrong. Many speakers, including many in the Gulf South, say "lenth." Claude's call: drop the word. The -ng lock keeps 12 words, more than its 9 reads. The length clips stay in the sprite, unused.

PASTE INTO AI STUDIO:

```
Task S-105: remove the word length from World 3 Level 4 (Mistveil Gorge). Do only this task.

Files to change: src/data/level1.ts (the length row in W3_L4_REAL_WORDS only), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: every other word, rune and choice, the audio files and manifests (keep the length and lenth clips), src/data/ellSpanish.ts, src/lib/speech.ts, every other level, the battle engine, src/balance/, save data.

1. Delete the one W3_L4_REAL_WORDS entry whose w is 'length'. Change nothing else in the list.

2. In BUILD.md, Mr. Scott's decisions, add one line: "length was dropped from World 3 Level 4 (Claude, Dec 6, S-105): Azure accepts lenth for it, and many students say it that way. Mistveil Gorge has 62 real words; the -ng lock has 12."
   In docs/DESIGN.md, in the World 3 Level 4 row, change the word count to 62 real words (12 ng).

3. Must keep working: every other Mistveil Gorge word, the four locks, tile sounds, rule cards, speech checking, tap mode, Spanish supports, saved progress, the Balance Lab.

4. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-105: length removed from Mistveil Gorge."

5. This is the last prompt of the batch: remind Mr. Scott to sync to GitHub.
```

Done when (Mr. Scott checks):
1. Lint, build and check:audio pass.
2. Play Mistveil Gorge for a minute: length never comes up; other -ng words do.
3. Synced to GitHub (once, for S-103 to S-105).

CLAUDE TESTS AFTER:
- Dump the words: W3-L4 has 62 real words and no length; everything else matches w3l4_list.py (length removed there too); word_check.py 0 flags.

---

## S-104: Forge hint shows the sound students see, never an internal name

Status: tested (Test 52, Dec 6; Studio 74bf4c4)
Goes with: Test 51 problem 3

Why: after a miss on hill, cliff or moss the Forge says 'Look at the "floss" sound, then try again.' "floss" is the code's name for double letters, and students have never seen it. desk and mist would show "sk_end" and "st_end". The hint should name the letters on the highlighted tile (ll, ff, ss, sk, st), the same letters the tile shows.

PASTE INTO AI STUDIO:

```
Task S-104: make the Forge's try-again hints name the letters students see. Do only this task.

Files to change: src/components/RuneForgePanel.tsx (the two try-again hint lines only), docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/speech.ts, src/lib/audio.ts, src/data/level1.ts, the rule cards, Spanish supports, the battle engine, src/balance/, save data.

1. In RuneForgePanel.tsx add a small helper next to getWordPattern:
   function hintSoundName(entry: WordEntry, pat: string): string {
     if (pat === 'floss' || pat.endsWith('_end')) {
       const tile = entry.tiles && typeof entry.targetTileIdx === 'number' ? entry.tiles[entry.targetTileIdx] : undefined;
       return tile || getPatternRule(pat as PatternKey).shortLabel;
     }
     return pat;
   }
2. Use it in the two hint lines, so they read:
   `Look at the "${hintSoundName(cur, pat)}" sound, then try again.`
   `Let's check the "${hintSoundName(cur, pat)}" sound, then read it again.`
   Keep the pat.length > 1 test and the vowel lines exactly as they are. Every other pattern (sh, ch, bl, nd, a_e, ng, nk, tch, lp, ft, xt and the rest) shows exactly what it shows today.

3. Must keep working: the rule card after a miss, tile sounds, speech checking, tap mode, Spanish supports, rift locks, saved progress.

4. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-104: Forge try-again hints show the tile letters (ll, ff, ss, sk, st) instead of floss, sk_end and st_end."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Teacher Mode, Unlock All Levels, Mistveil Gorge. Tap a wrong choice on hill: the hint says 'Look at the "ll" sound, then try again.'
3. In Skyreach Bridge, miss a word on purpose: the hint reads the same as before (for example "u_e").

CLAUDE TESTS AFTER:
- Diff touches only the two hint lines, the helper and the session log.
- Browser: misses on hill (ll), cliff (ff), moss (ss), desk (sk), mist (st), match (tch) and cube (u_e) show those names.

---

## S-103 (first version, stopped): Start blends: stop failing blank and blink when read right

Status: stopped at step 2, no code changed (Dec 6). Replaced by the new S-103 in docs/STUDIO-PROMPTS.md. Do not run this version.
Goes with: Test 51 problem 1

Why: AI Studio's S-102 benchmark showed blank passing in only 1 of 4 voices, blink in 2 of 4 and the rune freng in 2 of 4, even though the rest of each word scored 92 to 100. The start-blend check fails any bl, cl, fr and similar blend when Azure's top guess for the first letter is the l or r that comes right after it, unless that letter scores 99. In blank the b and l run together, so Azure often guesses l for the b. A student who reads blank right is told it is wrong. This prompt first measures the scores, then lets a clean blend pass. Claude tested the rule on made-up results: blank, blink and freng pass, and lack for black, lank for blank, link for blink, back for black, bank for blank and rog for frog still miss.

PASTE INTO AI STUDIO:

```
Task S-103: stop the start-blend check from failing blank, blink and freng when they are read right. Do only this task.

Files to change: src/lib/speech.ts (the initial L-blend and R-blend check in scoreAzureWord only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, every other speech check (sh, ch, th, wh, ck, ng, nk, s-blends, end blends, vowels, silent e), src/lib/audio.ts, the battle engine, src/balance/, save data, voice fits.

1. Measure first. Change no code in this step. Run the multi-voice Azure benchmark (BUILD.md section 4 B, the same 4 profiles as S-102) and for every reading log: the lead consonant's score (effectiveCons[0]), Azure's top guess for the lead, the liquid's score (effectiveCons[1]) and top guess, the word accuracy, the heard text, and the outcome.
   Correct readings: blank, blink, cling, class, clutch, black, clap, frog, grab, and the runes freng, frung, fraff, grank, grong, clitch.
   Dropped-letter readings that must miss: lack for black, lank for blank, link for blink, lock for block, ling for cling, fog for frog, feng for freng, gab for grab.
   Put the table in the session log.

2. Set the cutoff from the table. Call it BLEND_LEAD_BLUR_FLOOR.
   Take every dropped-letter reading where Azure's top guess for the lead was the l or r. BLEND_LEAD_BLUR_FLOOR = the highest lead score among them, plus 5, rounded to a whole number, and never below 40 or above 60. If none of them had the l or r as the top guess, use 50.
   If any correct reading of blank, blink or freng that failed in step 1 has a lead score below BLEND_LEAD_BLUR_FLOOR, stop here: change no code, write the table and the reason in the session log, and tell Mr. Scott that Claude needs the numbers.

3. Code. In scoreAzureWord, in the initial L-blend and R-blend check, the lead branch is the "else if" that tests leadSc < leadFloor, mismatchedLead and leadSwallowedByLiquid. Add a constant BLEND_LEAD_BLUR_FLOOR with the number from step 2 and a comment naming S-103. Inside that branch, before it sets digraphSwapMiss, add:
   const leadBlurredIntoLiquid = leadSwallowedByLiquid && !heardSingleWord && liqSc >= 80 && (!liqTop || liqTop === expectedLiquid) && (w.accuracy || 0) >= 88 && leadSc >= BLEND_LEAD_BLUR_FLOOR;
   Set digraphSwapMiss, digraphBorderlineMiss, digraphExpected, digraphHeard and digraphScore only when leadBlurredIntoLiquid is false. Change nothing else in the blend check.

4. Run the benchmark from step 1 again with the change. Report in the session log: each correct reading (should now pass in at least 3 of 4 voices) and each dropped-letter reading (must still miss in all 4). If any dropped-letter reading now passes, undo step 3 and report.

5. Must keep working: speech checking for every word in Worlds 1 to 3 (the saved Azure results in tools/studio-tests/mic-fixtures in jimmaoscott-lang/rift-runners must score exactly the same), tap mode, Spanish supports, voice fits and Voice Check, rift locks, saved progress, the Balance Lab and Builder Mode.

6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-103: start blend check no longer fails a clean blend where Azure hears the first letter as the l or r (blank, blink, freng)." In BUILD.md section 4 C add one line: "Start blends: when Azure's top guess for the first letter is the l or r after it, the reading still passes if the l or r is clean (80 or more), the word scores 88 or more, Azure did not hear the dropped-letter word, and the first letter scores at least BLEND_LEAD_BLUR_FLOOR (S-103)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The session log shows the measurement table, the cutoff chosen, and the after results: blank, blink and freng pass in at least 3 of 4 voices, and every dropped-letter reading still misses.
3. Play a World 2 blend level for a minute: words read right still pass.

CLAUDE TESTS AFTER:
- Diff touches only speech.ts (blend check), BUILD.md and the session log.
- tools/studio-tests/mic_replay.mts on all fixtures, three modes: identical to Test 51.
- Made-up results: blank, blink and freng with a blurred lead above the cutoff pass; lack, lank, link, back, bank and rog still miss (tools/studio-tests/s103_trial.mts).
- Read the measurement table and check the cutoff math.

---

## S-102: Mistveil Gorge words and clips (World 3 Level 4, ng nk tch and double letters)

Status: tested (Test 51, Dec 6; built and synced as Studio 280360f). Follow-ups: S-103 to S-105
Goes with: CHECKLIST "W3-L4 Mistveil Gorge"; docs/WORD-PLAN.md "W3-L4"; DESIGN.md "World 3 Level 4"

Why: the word list for World 3 Level 4. Claude chose and checked it (tools/studio-tests/w3l4_list.py: 0 flags in word_check.py, planned-level mode). The level is short versus long: the locks are short vowel endings (ng, nk, tch, and ff ll ss), the other end blends and six silent e words come back as review with no lock, and each silent e word's tap choice is its short partner (hope: hop) so the contrast is heard. This prompt adds the words, the new clips and the level. The level borrows the Skyreach Bridge map, waves and creatures for now so the words can be heard and played. Its own map, the Sentinel Lens, the Mist Stalker (camo) and the Avalanche Ram come in later prompts, before any student reaches it.

PASTE INTO AI STUDIO:

```
Task S-102: add World 3 Level 4, "Mistveil Gorge", with the endings ng, nk, tch and double letters (ff, ll, ss). Do only this task. S-101 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (four rule clips), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/lib/audio.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L4_REAL_WORDS exactly as listed, one entry each: word, pattern, tiles, targetTileIdx, options, es. Each row below reads: word, pattern, tiles, targetTileIdx, [two tap choices], Spanish. Where a row ends with vowelSound 'xx', set vowelSound to that value. Mark cognate: true on bank, tank, blank and class.
   long    ng      [l,o,ng]               2 [lang, ling]  largo
   thing   ng      [th,i,ng]              2 [thin, thick]  cosa
   song    ng      [s,o,ng]               2 [sang, sing]  canción
   king    ng      [k,i,ng]               2 [kin, kid]  rey
   ring    ng      [r,i,ng]               2 [rin, rip]  anillo
   wing    ng      [w,i,ng]               2 [win, wig]  ala
   hang    ng      [h,a,ng]               2 [hong, hing]  colgar
   sing    ng      [s,i,ng]               2 [sin, sip]  cantar
   lung    ng      [l,u,ng]               2 [lun, lug]  pulmón
   sting   ng      [st,i,ng]              2 [stin, stick]  picadura o picar
   cling   ng      [cl,i,ng]              2 [clin, clip]  aferrarse
   fang    ng      [f,a,ng]               2 [fong, fung]  colmillo
   length  ng      [l,e,ng,th]            2 [lenth, lent]  largo o longitud
   think   nk      [th,i,nk]              2 [thing, thick]  pensar
   thank   nk      [th,a,nk]              2 [thonk, think]  agradecer
   bank    nk      [b,a,nk]               2 [vank, bunk]  banco
   link    nk      [l,i,nk]               2 [ling, lip]  eslabón o enlace
   tank    nk      [t,a,nk]               2 [tang, tap]  tanque
   sink    nk      [s,i,nk]               2 [sing, sit]  hundirse
   rank    nk      [r,a,nk]               2 [rang, rat]  rango
   blank   nk      [bl,a,nk]              2 [vlank, blink]  en blanco
   blink   nk      [bl,i,nk]              2 [vlink, blank]  parpadear
   ink     nk      [i,nk]                 1 [in, it]  tinta
   chunk   nk      [ch,u,nk]              2 [chuck, chug]  trozo
   sank    nk      [s,a,nk]               2 [sang, sad]  se hundió
   match   tch     [m,a,tch]              2 [mash, mutch]  fósforo o partido
   catch   tch     [c,a,tch]              2 [cash, citch]  atrapar
   pitch   tch     [p,i,tch]              2 [pish, patch]  lanzar
   patch   tch     [p,a,tch]              2 [pash, pitch]  parche
   ditch   tch     [d,i,tch]              2 [detch, datch]  zanja
   hatch   tch     [h,a,tch]              2 [hash, hat]  escotilla
   fetch   tch     [f,e,tch]              2 [fesh, fed]  ir a traer
   notch   tch     [n,o,tch]              2 [nosh, not]  muesca
   latch   tch     [l,a,tch]              2 [lash, lap]  pestillo
   clutch  tch     [cl,u,tch]             2 [clush, club]  agarrar fuerte
   stitch  tch     [st,i,tch]             2 [stetch, statch]  puntada
   batch   tch     [b,a,tch]              2 [bash, bat]  tanda
   still   floss   [st,i,ll]              2 [stell, stall]  quieto o todavía   vowelSound 'll'
   well    floss   [w,e,ll]               2 [will, woll]  bien o pozo   vowelSound 'll'
   off     floss   [o,ff]                 1 [on, at]  apagado o fuera   vowelSound 'ff'
   tell    floss   [t,e,ll]               2 [tall, ten]  decir   vowelSound 'll'
   less    floss   [l,e,ss]               2 [loss, let]  menos   vowelSound 'ss'
   class   floss   [cl,a,ss]              2 [clash, clap]  clase   vowelSound 'ss'
   miss    floss   [m,i,ss]               2 [mess, mill]  extrañar o fallar   vowelSound 'ss'
   hill    floss   [h,i,ll]               2 [hall, hit]  colina   vowelSound 'll'
   shell   floss   [sh,e,ll]              2 [shall, shed]  concha   vowelSound 'll'
   grass   floss   [gr,a,ss]              2 [gross, grab]  pasto   vowelSound 'ss'
   spell   floss   [sp,e,ll]              2 [spill, spend]  hechizo o deletrear   vowelSound 'll'
   cliff   floss   [cl,i,ff]              2 [cuff, clip]  acantilado   vowelSound 'ff'
   moss    floss   [m,o,ss]               2 [mass, mob]  musgo   vowelSound 'ss'
   chill   floss   [ch,i,ll]              2 [chip, chat]  frío o escalofrío   vowelSound 'll'
   help    lp      [h,e,lp]               2 [held, hop]  ayudar
   gift    ft      [g,i,ft]               2 [gill, gap]  regalo
   left    ft      [l,e,ft]               2 [lift, let]  izquierda o se fue
   desk    sk_end  [d,e,sk]               2 [disk, dust]  escritorio
   next    xt      [n,e,xt]               2 [net, nest]  siguiente
   mist    st_end  [m,i,st]               2 [mitt, mix]  neblina
   Then add these six review words with no lock by copying their entries exactly from the earlier levels (same tiles, options and Spanish): cape, kite, ride (from W3_L1_REAL_WORDS), hope, note (from W3_L2_REAL_WORDS), cube (from W3_L3_REAL_WORDS).
   The pattern keys lp, ft, xt, sk_end and st_end are review only: they are not locks.
   Add W3_L4_RUNES (kind rune, azureRef = the rune itself), same row shape without Spanish:
   freng   ng      [fr,e,ng]              2 [fren, frog]
   sping   ng      [sp,i,ng]              2 [spin, spit]
   grong   ng      [gr,o,ng]              2 [gron, grog]
   veng    ng      [v,e,ng]               2 [ven, vet]
   frung   ng      [fr,u,ng]              2 [frun, frug]
   theng   ng      [th,e,ng]              2 [then, thud]
   grank   nk      [gr,a,nk]              2 [gran, grab]
   tenk    nk      [t,e,nk]               2 [teng, tep]
   nonk    nk      [n,o,nk]               2 [nong, nop]
   nank    nk      [n,a,nk]               2 [nang, nap]
   jonk    nk      [j,o,nk]               2 [jong, job]
   venk    nk      [v,e,nk]               2 [ven, vet]
   clitch  tch     [cl,i,tch]             2 [clish, clip]
   sputch  tch     [sp,u,tch]             2 [spush, spud]
   shatch  tch     [sh,a,tch]             2 [shash, shad]
   jotch   tch     [j,o,tch]              2 [josh, job]
   jetch   tch     [j,e,tch]              2 [jesh, jet]
   stetch  tch     [st,e,tch]             2 [stesh, step]
   fraff   floss   [fr,a,ff]              2 [frap, frat]   vowelSound 'ff'
   juff    floss   [j,u,ff]               2 [jug, jut]   vowelSound 'ff'
   zess    floss   [z,e,ss]               2 [zet, zed]   vowelSound 'ss'
   peff    floss   [p,e,ff]               2 [pet, peg]   vowelSound 'ff'
   thuss   floss   [th,u,ss]              2 [thud, thug]   vowelSound 'ss'
   vuss    floss   [v,u,ss]               2 [vud, vug]   vowelSound 'ss'
   Do not add, drop or swap any word, rune or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.
   Add a Spanish meaning and an English definition line to src/data/ellSpanish.ts for every new real word that is not already in it, same shape as the other entries. Use the Spanish in the rows above.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all 169 there). Make them in batches of about 40 per TTS request (BUILD.md section 5, TTS quota hygiene). The list:
   Words (49): thing, song, ring, wing, hang, sing, lung, sting, cling, fang, length, think, thank, bank, tank, rank, blank, ink, chunk, sank, match, pitch, patch, ditch, hatch, fetch, notch, latch, clutch, stitch, batch, still, well, off, tell, less, class, miss, hill, shell, grass, spell, cliff, moss, gift, left, desk, next, mist.
   Choices (63): lang, ling, thick, sang, kin, rin, hong, hing, lun, stin, stick, clin, fong, fung, lenth, lent, thonk, vank, bunk, tang, rang, vlank, vlink, chuck, mutch, citch, pish, pash, detch, datch, hash, fesh, nosh, lash, clush, stetch, statch, bash, stell, stall, will, woll, tall, loss, clash, mess, mill, hall, shall, gross, spill, spend, cuff, mass, mob, held, gill, gap, lift, disk, dust, nest, mitt.
   Runes (24): freng, sping, grong, veng, frung, theng, grank, tenk, nonk, nank, jonk, venk, clitch, sputch, shatch, jotch, jetch, stetch, fraff, juff, zess, peff, thuss, vuss.
   Rune choices (28): fren, gron, grog, ven, frun, frug, thud, gran, teng, nong, nop, nang, jong, clish, spush, spud, shash, shad, josh, jesh, stesh, frap, frat, zet, pet, thug, vud, vug.
   Sounds: snd:ng (/ng/ as in sing), snd:nk (/ngk/ as in think), snd:lp, snd:ft, snd:sk, snd:xt (/kst/ as in next). Pure sounds with no schwa, made the same way as snd:nd and snd:mp (BUILD.md section 5).
   Sound aliases, no new audio: register snd:tch as a copy of the snd:ch entry, and snd:ff, snd:ll, snd:ss and snd:zz as copies of the snd:f, snd:l, snd:s and snd:z entries.
   Keep every existing clip exactly as it is (long, king, link, sink, blink, catch, chill, help, hope, note, cape, kite, cube and ride already have clips).
   Watch these:
   - Words that end in ng say one back-of-the-mouth sound and no hard g: sing is /sɪŋ/, never "sing-guh". The n choices (sin, kin, win, rin, lun, stin, clin, thin, fren, gron, frun, ven, then, gran) end in a clear n.
   - length is /lɛŋθ/ (l, e, ng, th). lenth ends in n then th (/lɛnθ/).
   - Every short o word, choice and rune says the short o of top (/ɑ/), including off, moss, notch, nosh, josh and mob. The only exceptions are the o words that end in ng (long, song, hong, fong, jong, nong, grong), which say the o of song (/ɔ/). tall, stall, hall and loss say the aw sound of tall (/ɔ/).
   - tch words and choices end in a crisp ch (/tʃ/). The sh choices (mash, cash, pish, pash, hash, fesh, nosh, lash, clush, bash, clish, spush, shash, josh, jesh, stesh) end in a soft sh (/ʃ/).
   - Every th in thing, thick, think, thank, thonk, theng, thud, thug, thuss, length and lenth is the quiet th (/θ/).
   - nk words say the ng hum and then a k: bank is /bæŋk/.

3. Four rule clips in the ui manifest, same voice and style as rule.endblend.v2:
   rule.ng.v1: "At the end of a word, n and g team up to make one sound, like in sing. The g stays quiet."
   rule.nk.v1: "At the end of a word, n and k make the ng sound and then a k, like in think. Say both."
   rule.tch.v1: "After a short vowel, t, c and h team up to make one ch sound, like in match. The t stays quiet."
   rule.floss.v1: "After a short vowel, a double f, l, s or z at the end makes just one sound, like in hill."

4. Level. Add W3_LEVEL4 by copying W3_LEVEL3, then change only these:
   id 'w3-l4', num 4, name 'Mistveil Gorge'
   headline 'Hold Mistveil Gorge'
   description 'A road winds along the bottom of a misty gorge, past a roaring waterfall. Hold the pass while you master the endings ng, nk, tch and double letters.'
   wordsSummary 'the endings ng, nk, tch and double letters (ff, ll, ss), with other end blends and silent e review, plus runes'
   rewardSummary 'Gorge endings sealed'
   nextLevelId undefined
   vowels ['ng', 'nk', 'tch', 'floss'] (the review words have no lock)
   runeRate 0.32
   realWords W3_L4_REAL_WORDS, runes W3_L4_RUNES
   Keep the W3-L3 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them. Add no new creature or defender in this task.
   Cutscenes: add W3_L4_CUTSCENES by reusing W3-L3's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Mistveil Gorge. Master the endings ng, nk, tch and double letters to hold the pass."
     victory: "Mistveil Gorge is sealed. The gorge endings are mastered."
     defeat: "The rift creatures flooded the gorge. Regroup and try again."
   Spanish for those three lines:
     "Desfiladero Velo de Bruma. Domina las terminaciones (ng, nk, tch) y las letras dobles para defender el paso."
     "El Desfiladero Velo de Bruma está sellado. Dominaste las terminaciones del desfiladero."
     "Las criaturas del rift inundaron el desfiladero. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL3.nextLevelId = 'w3-l4'. Add 'w3-l4' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels and Short Endings · Free Placement'. In MAP_URLS set 'w3-l4' to the W3-L3 map image for now.
   W3-L4 opens on the world map only after W3-L3 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 to 3 play exactly as before. The Balance Lab and its golden plans must not change for any other level.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the new real words and runes, plus these swaps that must miss: sin for sing, thin for thing, thin for think, thing for think, sing for sink, mash for match, cash for catch, hash for hatch, bash for batch, lenth for length, held for help, net for next, disk for desk. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-102: World 3 Level 4, Mistveil Gorge words (ng, nk, tch, double letters)". Update docs/DESIGN.md with the new level row. Add to Mr. Scott's decisions list in BUILD.md: "World 3 Level 4 (Mistveil Gorge) teaches the endings ng, nk, tch and double letters (ff, ll, ss) as its four locks, with the end blends lp, ft, xt, sk, st and six silent e words as review with no lock. Its word list is Claude's and must not change without Claude. It borrows the Skyreach Bridge map and waves until its own are built. (Dec 6)"

8. Sync now (this prompt adds audio). The word sprite grows by about 1.3 MB, so the sync stays well under 15 MB.
```

Done when (Mr. Scott checks):
1. Teacher Mode, Unlock All Levels. Mistveil Gorge shows on the World 3 map after Skyreach Bridge.
2. In the level, the Forge shows four locks: ng, nk, tch and the double letters.
3. Tap the speaker on sing, think, match, hill and the rune freng. sing ends with one hum and no hard g, think has the hum and then a k, match ends in ch, hill says "hil" with one l.
4. Tap the tiles of sing: the ng tile says the ng hum. Tap the tiles of hill: the ll tile says one l. Try the Slow button on help.
5. Miss "sing" on purpose: the card says the -ng rule with key word sing. Miss "hill": the card says the double l rule.
6. Spanish on: a word shows its Spanish meaning, and a rule card shows the Spanish tip.
7. Synced to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L4 matches tools/studio-tests/w3l4_list.py word for word (tap choices and Spanish included).
- Every W3-L4 word and choice has a clip; snd:ng, snd:nk, snd:lp, snd:ft, snd:sk, snd:xt, the aliases and the four rule clips exist; check:audio passes.
- Play the level headless at both sizes; tiles and rule cards call the right sound keys, including the ff, ll and ss tiles.
- Read the Azure benchmark results in the Studio session log.
- Next prompts: Mistveil Gorge map (Sync now), Sentinel Lens, Mist Stalker and Avalanche Ram, then waves and balance on the robot. The Lab needs a rule for battle orders before W3-L5.

---

## S-101: Teach the game the Mistveil Gorge endings (ng, nk, tch, double letters, end blends)

Status: tested (Test 51, Dec 6; Studio 11be3a6)
Goes with: CHECKLIST "W3-L4 Mistveil Gorge"; docs/WORD-PLAN.md "W3-L4"; S-102 comes right after

Why: Mistveil Gorge teaches the endings ng (sing), nk (think), tch (match) and the doubled endings ff, ll, ss (still), with the end blends lp, ft, xt, sk and st as review. The game has rule cards, sounds and speech checks for none of them. Today a student who says "sin" for "sing" would pass. This prompt changes code only. The words, clips and level come in S-102. Nothing a student sees in an existing level changes.

PASTE INTO AI STUDIO:

```
Task S-101: teach the game the endings ng, nk, tch, double letters (ff, ll, ss) and the end blends lp, ft, xt, sk and st. Code only. Do only this task. S-64 must already be built.

Files to change: src/data/level1.ts (PATTERN_RULES only), src/lib/speech.ts, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/audio.ts, the battle engine, src/balance/, src/data/placement.ts, audio files, save data, every existing pattern rule, Spanish tip and speech rule.

1. PATTERN_RULES: add these entries with exactly this text. (The clips named here arrive in S-102. Until then the game falls back to the computer voice for them. That is expected.)
   ng:  label '-ng ending', shortLabel 'ng', show '/ng/', word 'sing', ruleAudioId 'rule.ng.v1', ruleLine 'At the end of a word, n and g team up to make one sound. The g stays quiet.'
   nk:  label '-nk ending', shortLabel 'nk', show '/ngk/', word 'think', ruleAudioId 'rule.nk.v1', ruleLine 'At the end of a word, n and k make the ng sound and then a k. Say both.'
   tch: label '-tch ending', shortLabel 'tch', sound 'ch', show '/ch/', word 'match', ruleAudioId 'rule.tch.v1', ruleLine 'After a short vowel, t, c and h team up to make one ch sound. The t stays quiet.'
   floss: label 'Double ending (ff, ll, ss, zz)', shortLabel 'll', sound 'l', show '/l/', word 'hill', ruleAudioId 'rule.floss.v1', ruleLine 'After a short vowel, a double f, l, s or z at the end makes just one sound.'
   ff:  label 'Double f (ff)', shortLabel 'ff', sound 'f', show '/f/', word 'cliff', ruleAudioId 'rule.floss.v1', same ruleLine as floss
   ll:  label 'Double l (ll)', shortLabel 'll', sound 'l', show '/l/', word 'hill', ruleAudioId 'rule.floss.v1', same ruleLine as floss
   ss:  label 'Double s (ss)', shortLabel 'ss', sound 's', show '/s/', word 'moss', ruleAudioId 'rule.floss.v1', same ruleLine as floss
   lp:  label '-lp blend', shortLabel 'lp', show '/lp/', word 'help'
   ft:  label '-ft blend', shortLabel 'ft', show '/ft/', word 'gift'
   xt:  label '-xt blend', shortLabel 'xt', show '/kst/', word 'next'
   sk_end: label '-sk blend', shortLabel 'sk', sound 'sk', show '/sk/', word 'desk'
   st_end: label '-st blend', shortLabel 'st', sound 'st', show '/st/', word 'mist'
   For lp, ft, xt, sk_end and st_end use ruleAudioId 'rule.endblend.v2' and the ruleLine of the nd entry ('Two consonants blend smoothly together at the end of a word, and you hear both sounds.'). The keys sk_end and st_end are named that way because sk and st already mean the start blends.
   Words that end in a doubled letter will set vowelSound to ff, ll or ss (S-64 already sends vowelSound to the rule card and to the target tile). Nothing else is needed for that.

2. Speech checking (src/lib/speech.ts). Change nothing that exists today.
   a. inferWordPatterns: add these keys for the target word t. ng when t ends in ng or ngth. tch when t ends in tch. floss when t ends in a vowel followed by ff, ll, ss or zz. nk, ft and the other end blends: change the end blend pattern to /(nd|mp|nt|nk|ft|lt|lp|xt)$/. sk_end when t ends in sk. st_end when t ends in a vowel followed by st.
   b. DEFAULT_PATTERN_FLOOR: add
      ng: { base: 50, min: 28, forbiddenSwaps: ['n', 'm'] },
      nk: { base: 48, min: 26, forbiddenSwaps: ['n'] },
      tch: { base: 70, min: 36, forbiddenSwaps: ['ʃ'] },
      floss: { base: 50, min: 28, forbiddenSwaps: [] },
      lp: { base: 42, min: 24, forbiddenSwaps: [] }, ft, xt, sk_end and st_end the same as lp.
   c. Final nasal check for ng and nk. In scoreAzureWord, in the consonant loop that holds the sh, ch, th, wh and ck branches, add one more branch right after the ck branch, modeled on it (same getDigraphProfile lookup, same grace handling, same observedDigraph and digraphDetail fields).
      It runs when cp.p is 'ŋ' and the target ends in ng, ngth or nk. The expected key is 'ng' for ng and ngth, 'nk' for nk. observedDigraph targetIpa is 'ŋ'.
      swapped = the top heard phoneme is n, m or ɲ and is not in the profile's allowedHeard.
      baseFloor = the profile's targetFloor, or 40 with grace, or 52. swapFloor = 66 with grace, or 70.
      It is a miss (digraphSwapMiss true; digraphBorderlineMiss true when not swapped and the score is 26 or more) when the score is under baseFloor, or when swapped and under swapFloor. Set digraphExpected, digraphHeard and digraphScore as the ck branch does.
      Result: "sin" for "sing", "thin" for "thing" and "thin" for "think" now miss.
      If Azure does not label the nasal as ŋ in these words, say so in the session log and leave the branch in place.
   d. tch needs no new branch: the existing ch branch treats a final ch as tʃ and tch words end in ch. The floss words and the end blends use the ordinary per-sound scoring.

3. Lock colors: in BattleHUD.tsx VOWEL_LOCK_STYLES add ng: LOCK_STYLE_PALETTE[2], nk: LOCK_STYLE_PALETTE[0], tch: LOCK_STYLE_PALETTE[4], floss: LOCK_STYLE_PALETTE[3].

4. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as nd:
   ng:  label '-ng Sound', soundTile 'ng', anchor 'sing', contrast 'sin', contrastPattern 'n', tip 'Let the sound hum in the back of your mouth and your nose. Keep the tip of your tongue down.', swapHint 'Finish with the back-of-the-mouth hum of sing, so it does not turn into the n of sin.'
   nk:  label '-nk Sound', soundTile 'nk', anchor 'think', contrast 'thing', contrastPattern 'g', tip 'Hum the ng in the back of your mouth, then pop a quick k.', swapHint 'Finish with a crisp k after the hum, so think does not turn into thing.'
   tch: label '-tch Sound', soundTile 'tch', anchor 'match', contrast 'mash', contrastPattern 'sh', tip 'Start with a quick t pop and slide into a crisp ch.', swapHint 'Finish with the crisp ch of chip, so match does not turn into mash.'
   floss: label 'Double Ending', soundTile 'll', anchor 'hill', contrast 'hit', contrastPattern 't', tip 'Say the last sound one time and hold it a moment so it rings clear.', swapHint 'Keep the last l, s or f clear before you stop.'
   lp: label '-lp Blend', soundTile 'lp', anchor 'help', contrast 'hell', contrastPattern 'l', tip 'Hold the l, then close your lips for a clean p.', swapHint 'Close your lips on the p at the end.'
   ft: label '-ft Blend', soundTile 'ft', anchor 'left', contrast 'let', contrastPattern 't', tip 'Let the f hiss, then tap a clean t.', swapHint 'Make sure both the f and the t come through.'
   xt: label '-xt Blend', soundTile 'xt', anchor 'next', contrast 'net', contrastPattern 't', tip 'Say k, s and t quickly with no vowel between them.', swapHint 'Make sure the k, the s and the t all come through.'
   sk_end: label '-sk Blend', soundTile 'sk', anchor 'desk', contrast 'deck', contrastPattern 'ck', tip 'Hiss the s, then finish with a dry k.', swapHint 'Hiss the s before the k so desk does not turn into deck.'
   st_end: label '-st Blend', soundTile 'st', anchor 'mist', contrast 'miss', contrastPattern 's', tip 'Hiss the s, then tap a clean t.', swapHint 'Tap the t after the s so mist does not turn into miss.'

5. Spanish (ellSpanish.ts), same shape as nd:
   ng:  labelEs 'Sonido final "-ng"'
        tipEs 'Deja que el sonido vibre en la parte de atrás de la boca y en la nariz. La "g" queda en silencio.'
        bridgeEs 'Es la "n" de "banco" o "tengo", pero al final de la palabra. Compara "sin" con "sing" y "thin" con "thing".'
   nk:  labelEs 'Sonido final "-nk"'
        tipEs 'Di el sonido "ng" en la parte de atrás de la boca y termina enseguida con una "k" clara.'
        bridgeEs 'Es la "n" de "banco" seguida de una "k". En inglés "bank" suena casi igual que "banco". Practica con "think", "sink" y "tank".'
   tch: labelEs 'Sonido final "-tch"'
        tipEs 'Las tres letras hacen un solo sonido "ch". La "t" no se dice por separado.'
        bridgeEs 'Suena como la "ch" de "chico" al final de la palabra, como en "match", "catch" y "pitch".'
   floss: labelEs 'Letras dobles al final ("ff", "ll", "ss")'
        tipEs 'Las letras dobles se dicen una sola vez. Mantén el sonido final claro antes de parar.'
        bridgeEs 'En inglés la "ll" suena como una "l" normal, sin la "y" de "calle". Practica con "hill", "well" y "still".'
   lp:  labelEs 'Combinación final "-lp"', tipEs 'Deja sonar la "l" y cierra con una "p" clara.', bridgeEs 'Pronuncia las dos letras al final, como en "help".'
   ft:  labelEs 'Combinación final "-ft"', tipEs 'Deja sonar la "f" y termina con una "t" clara.', bridgeEs 'Pronuncia las dos letras al final, como en "gift" y "left".'
   xt:  labelEs 'Combinación final "-xt"', tipEs 'Suena "kst". Junta la "k", la "s" y la "t" sin vocales entre ellas.', bridgeEs 'Escucha las tres consonantes al final de "next".'
   sk_end: labelEs 'Combinación final "-sk"', tipEs 'Haz una "s" larga y cierra con una "k" seca.', bridgeEs 'Pronuncia las dos letras al final de la palabra, como en "desk". En inglés no se agrega una "e" al final.'
   st_end: labelEs 'Combinación final "-st"', tipEs 'Haz una "s" y toca la "t" enseguida.', bridgeEs 'Pronuncia las dos letras al final, como en "mist".'

6. Must keep working: speech checking for every sh, ch, th, wh, ck, blend, short vowel and silent e word that exists today (same scores as before on the saved Azure results in tools/studio-tests/mic-fixtures), tap mode, Spanish supports, voice fits, rift locks, saved progress, the Balance Lab and Builder Mode. World 1, World 2 and World 3 Levels 1 to 3 play exactly as before.

7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-101: ng, nk, tch, double letters and end blends added to rule cards, speech checking, voice checks and Spanish tips." In BUILD.md section 4 C add a line for the new endings (ng and nk are checked for the n swap; tch rides on the ch check; double letters and the end blends use ordinary per-sound scoring). Add to Mr. Scott's decisions list: "The endings ng, nk, tch, ff, ll, ss and the end blends lp, ft, xt, sk, st are taught in World 3 Level 4 (Mistveil Gorge). A word with a doubled ending sets vowelSound to ff, ll or ss so its rule card and tile play the single sound. Keys sk_end and st_end mean the end blends; sk and st mean the start blends. (Claude, Dec 6, S-101)"
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play World 2 Level 4 and World 3 Level 3 for a minute: tiles, the Slow button and rule cards sound and look the same as before.
3. Nothing new shows yet. The new endings appear with S-102.

CLAUDE TESTS AFTER:
- Diff touches only the listed files.
- A small script feeds scoreAzureWord made-up Azure results: "sing" with a clear ŋ passes; "sing" heard as "sin" misses; "think" heard as "thin" and as "thing" miss; "match" heard as "mash" misses (ch branch); "hill" and "help" pass when read right; the same saved Azure results as before score exactly the same for sh, ch, th, wh, ck, blends and silent e words (tools/studio-tests/mic-fixtures).
- inferWordPatterns gives ng for sing and length, nk for think, tch for match, floss for hill, lp for help, sk_end for desk, st_end for mist; nothing new for words that exist today.
- getPatternRule returns the new entries; the sk_end entry plays the sound 'sk'.

---

## S-100: Power Plan fix round 2 (Lab only)

Status: built and checked in code (Studio 37949df, Dec 6)
Goes with: docs/balance-sweeps/2026-12-05-fix-round-2.md, CHECKLIST Power Plan step 2 "second fix round"

PASTE INTO AI STUDIO:

```
Task S-100: Balance Lab fix round 2 for Worlds 5 to 8. Lab only. Touch only these files: src/balance/sim.ts (one line), src/balance/bot.ts (one line), src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts, src/balance/powerPlanRunner.ts and src/components/PowerPlanPanel.tsx. Do not change the game's levels, towers, creatures, words, speech checking, Spanish supports or save data. Nothing a student sees may change.

1. Rail damage takes the physical resist, under Power Plan rules only.
   a. src/balance/sim.ts, in damageCreature: change
      } else if (dType === 'physical' && this.powerPlanRules) {
      to
      } else if ((dType === 'physical' || dType === 'rail') && this.powerPlanRules) {
   b. src/balance/bot.ts, in towerDamageMult: change
      : dType === 'physical' && activePowerPlanCtx
      to
      : (dType === 'physical' || dType === 'rail') && activePowerPlanCtx
   Change nothing else in sim.ts or bot.ts.

2. src/balance/planned/plannedDefs.ts: set these dmg values (and the Flamethrower burnDps). Change nothing else.
| Tower | Level 1 / 2 / 3 dmg | Specialty a / b dmg |
|---|---|---|
| flame | 15 to 12 / 21.6 to 17.3 / 30 to 24 | 32.2 to 25.8 (burnDps 21.4 to 17.1) / 47.2 to 37.8 |
| nova | 154.9 to 193.6 / 223 to 278.8 / 309.8 to 387.2 | 339.3 to 424.1 / 516.3 to 645.4 |
| photonspire | 20.2 to 16.2 / 29.1 to 23.3 / 40.4 to 32.3 | 41.6 to 33.3 / 63.5 to 50.8 |
| starfall | 35.7 to 30.6 / 51.4 to 44 / 71.3 to 61.1 | 75.3 to 64.5 / 150.5 to 129 |

3. src/balance/planned/plannedLevels.ts:
   a. In S98_WAVE_COUNT_FACTORS add one line after the w8-l2 line:
      'w8-l3': { riftwraith: 0.5, nullswarm: 0.5 },
      All other waves stay exactly as they are.
   b. In PLANNED_DEFAULT_BALANCE set these Hard / Expert numbers. Leave World 4, Normal and Easy as they are.
      w5-l1 0.206/0.231, w5-l2 0.304/0.35, w5-l3 0.268/0.273, w5-l4 0.299/0.285, w5-l5 0.33/0.376,
      w6-l1 0.297/0.27, w6-l2 0.231/0.272, w6-l3 0.437/0.428, w6-l4 0.354/0.318, w6-l5 0.277/0.3,
      w7-l1 0.386/0.418, w7-l2 0.54/0.531, w7-l3 0.545/0.494, w7-l4 0.107/0.115, w7-l5 0.21/0.183,
      w8-l1 0.448/0.437, w8-l2 0.305/0.35, w8-l3 0.332/0.45, w8-l4 0.378/0.4, w8-l5 0.27/0.25.

4. src/balance/powerPlanRunner.ts: a control run and 8 seeds for the alarm.
   a. Add a new mode 'control' to PowerPlanMode. It removes only 'archer' from the level's towers. Label: "Control: without Archer". Add it to POWER_PLAN_BATCH_MODES after 'no_flame'.
   b. Add export const POWER_PLAN_ALARM_SEEDS = [101, 202, 303, 404, 505, 606, 707, 808]. In runPowerPlan, when config.seeds is not given: mode 'tune' keeps POWER_PLAN_SEEDS (4 seeds); every other mode uses POWER_PLAN_ALARM_SEEDS.
   c. In formatPowerPlanPlainText, the summary line of each cell also shows the control run and, for every alarm run, the 75th-percentile plan, like this:
      no_rail 94W/80A 75th 88 | control 93W/84A 75th 85
      (75th = goodWinRate as a whole percent.) Keep everything else in the text the same.

5. src/components/PowerPlanPanel.tsx:
   a. Add a "Control (no Archer)" button next to "Without Flamethrower", same style, that calls startRun('control').
   b. Change both storage keys from _s98 to _s100, so Run all Worlds 5 to 8 starts fresh.

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. In BUILD.md, under Mr. Scott's decisions, add: "Power Plan Lab (Claude, Dec 5): Rail damage takes the physical resist under Power Plan rules; Hard rule 3 is judged against a control run without Archer, on 8 seeds."

Done when: lint and build pass; the Power Plan tab shows the Control button and opens with the new starting health numbers and no old results; Run all Worlds 5 to 8 lists 5 runs per level and difficulty (tune, without newest, without Rail, without Flamethrower, control); the game itself is unchanged; golden plans unchanged; sync to GitHub now.
```

CLAUDE TESTS AFTER: diff against docs/balance-sweeps/r2-raw/scratch-r2.diff (same numbers, plus the control mode and seeds); golden plans unchanged; W7-L3 Hard at 0.545 without Flamethrower on 8 seeds reads about 80 (75th) as in the report. Then the full Worlds 5 to 8 run (Claude in a Sonnet chat, or Mr. Scott in the Lab), graded with the control rule.

---

## S-98: Power Plan Lab, Worlds 5 to 8 resize and wave fixes (Lab only)

Status: built and checked in code (Studio 989a9fa, Dec 5)
Goes with: docs/balance-sweeps/2026-12-05-lab-w5-8.md

PASTE INTO AI STUDIO:

```
Task S-98: Balance Lab numbers for Worlds 5 to 8. Lab only. Touch only src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts and, for step 4, src/components/PowerPlanPanel.tsx. Do not change sim.ts, bot.ts, the game's levels, towers, words or save data.

1. In plannedDefs.ts multiply every dmg value (all 3 levels and both specialties) by this factor, rounded to 1 decimal. Change nothing else: cryo 1.2, rocket 1.3, prism 1.3, plasma 1.5, drone 1.2, arclance 1.35, missile 1.9, starfall 1.4, fortress 1.25, nanite 0.8, nova 0.8, photonspire 0.8. Exact results:
| Tower | Factor | Level 1 / 2 / 3 damage | Specialty a / b damage |
|---|---|---|---|
| cryo | x1.2 | 33.8 to 40.6 / 48.7 to 58.4 / 67.7 to 81.2 | 72.9 to 87.5 / 123.6 to 148.3 |
| rocket | x1.3 | 24 to 31.2 / 34.6 to 45 / 48.1 to 62.5 | 28.3 to 36.8 / 91.9 to 119.5 |
| prism | x1.3 | 10.4 to 13.5 / 15 to 19.5 / 20.8 to 27 | 22.1 to 28.7 / 29.4 to 38.2 |
| plasma | x1.5 | 36.5 to 54.8 / 52.5 to 78.8 / 73 to 109.5 | 76 to 114 / 139.8 to 209.7 |
| drone | x1.2 | 9.1 to 10.9 / 13 to 15.6 / 18.1 to 21.7 | 17.1 to 20.5 / 35.2 to 42.2 |
| arclance | x1.35 | 28.7 to 38.7 / 41.3 to 55.8 / 57.3 to 77.4 | 62.5 to 84.4 / 93.8 to 126.6 |
| missile | x1.9 | 37.9 to 72 / 54.6 to 103.7 / 75.8 to 144 | 75.8 to 144 / 142.7 to 271.1 |
| starfall | x1.4 | 25.5 to 35.7 / 36.7 to 51.4 / 50.9 to 71.3 | 53.8 to 75.3 / 107.5 to 150.5 |
| fortress | x1.25 | 127.2 to 159 / 183.2 to 229 / 254.4 to 318 | 271.4 to 339.2 / 466.4 to 583 |
| nanite | x0.8 | 25.2 to 20.2 / 36.3 to 29 / 50.5 to 40.4 | 55.5 to 44.4 / 88.3 to 70.6 |
| nova | x0.8 | 193.6 to 154.9 / 278.8 to 223 / 387.2 to 309.8 | 424.1 to 339.3 / 645.4 to 516.3 |
| photonspire | x0.8 | 25.3 to 20.2 / 36.4 to 29.1 / 50.5 to 40.4 | 52 to 41.6 / 79.4 to 63.5 |

2. In plannedLevels.ts change wave groups after they are built, for these levels only. Counts are rounded, never below 1.
   w7-l4: sandwraith x0.4, shadowtwin x0.4, glyphwisp x0.5; every crystalspider group becomes gildedbeetle with count = original count divided by 3, rounded up.
   w8-l1: sandwraith x0.4, riftwraith x0.4, shadowtwin x0.5, vaultdrake x0.5.
   w8-l2: riftwraith x0.5, vaultdrake x0.5, nullswarm x0.5.
   Waves of all other levels must stay exactly as they are now.
3. Set these starting health numbers (Hard / Expert). Leave World 4, Normal and Easy as they are.
   w5-l1 0.206/0.231, w5-l2 0.304/0.328, w5-l3 0.268/0.231, w5-l4 0.253/0.266, w5-l5 0.384/0.40,
   w6-l1 0.244/0.252, w6-l2 0.231/0.251, w6-l3 0.370/0.354, w6-l4 0.300/0.300, w6-l5 0.258/0.254,
   w7-l1 0.37/0.354, w7-l2 0.50/0.45, w7-l3 0.60/0.58, w7-l4 0.12/0.115, w7-l5 0.178/0.155,
   w8-l1 0.38/0.37, w8-l2 0.355/0.33, w8-l3 0.44/0.367, w8-l4 0.493/0.493, w8-l5 0.255/0.265.
4. Saved Power Plan results from before this change must not be reused: change both saved-results storage keys in PowerPlanPanel.tsx (add "_s98") so Run all Worlds 5 to 8 starts fresh.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; the Power Plan tab opens with the new starting health numbers and no old results; the game itself is unchanged; sync to GitHub now.
```

CLAUDE TESTS AFTER: compare plannedDefs and wave counts to this prompt; golden plans unchanged.

---

## S-99: Lab Size Check uses Power Plan rules; Tune gets 6 tries (Lab only)

Status: built and checked in code (Studio 989a9fa, Dec 5)
Goes with: docs/balance-sweeps/2026-12-05-lab-w5-8.md

PASTE INTO AI STUDIO:

```
Task S-99: two Balance Lab fixes. Lab only.

1. src/balance/sizeCheck.ts: when planned towers are included, use buildPowerPlanDefenders(true) from planned/plannedLevels.ts as extraDefenders (instead of PLANNED_DEFENDERS), and pass powerPlanRules: true to every simulateBattle call in this file. When planned towers are not included, behave as now.
2. src/balance/powerPlanRunner.ts: change POWER_PLAN_TUNE_MAX_TRIES from 4 to 6. Keep the early stop.
3. Do not change sim.ts, bot.ts or any level or tower numbers. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; Size Check with "Include planned towers" on runs; Tune can show up to 6 tries.
```

CLAUDE TESTS AFTER: Size Check on w3-l1 Deep Lurker matches Claude's scratch run.

---

## S-97: Power Plan robot, Worlds 5 to 8 stand-in levels (Lab only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2 "Worlds 5 to 8 on the robot"

Why: same as S-96 for the rest of the game, so the whole 8-world curve can be checked in the Lab.

PASTE INTO AI STUDIO:

```
Task S-97: add Worlds 5 to 8 stand-in levels to the Power Plan Lab tab from S-96. Lab only; nothing new appears in the game.

1. Read tools/power-plan/power_plan_spec.py (LEVELS, NEW_DEF, NEW_CR) in the jimmaoscott-lang/rift-runners repo. For every World 5 to 8 level, build a stand-in level in src/balance/planned/plannedLevels.ts the same way S-96 built World 4: today's built maps as stand-ins (reuse each map no more than twice per world), the towers available by that level, its creatures, start crystals and economy (reading pay x1.15 per world after World 3, kill cap 40 x the same factor).
2. Waves: 7 waves per level. Use the creature mix that power_plan_spec.py lists for the level; wave health climbs 1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6 (the World 1 pattern), new creatures scout alone in their first wave.
3. Starting health number per difficulty: 0.30 Expert, 0.30 Hard, 0.40 Normal, 0.25 Easy. The Tune button from S-96 finds the real numbers.
4. In the tab, add a "Run all Worlds 5 to 8" button (Hard and Expert, 4 seeds, tune then alarm) that saves progress after each level, so closing the tab does not lose finished levels. Copy results works as in S-96.
5. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: the four worlds show in the tab; each level runs; Run all can be stopped and resumed; nothing changed for students.
```

CLAUDE TESTS AFTER: Mr. Scott pastes the Copy results text into a short Claude chat (Sonnet). Claude reads ramp, alarms and dead towers per world and says which planned towers to resize.

---

## S-96: Power Plan robot, World 4 stand-in levels (Lab only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2 (moves Claude's scratch robot runs into the Lab, Dec 5)

Why: the robot runs Claude did on its own computer (about an hour of Claude time each) can run in the Lab in Mr. Scott's browser for free.

PASTE INTO AI STUDIO:

```
Task S-96: add World 4 stand-in levels and a Power Plan tab to the Balance Lab. Lab only: students never see these levels, and the real level list, LEVEL_ORDER, title page and save data do not change.

Read these files in the jimmaoscott-lang/rift-runners repo first: tools/power-plan/w4_patch.py, w4_waves.json, second_answers_patch.py, robot_knows_patch.py, fix.ts, rerun.py, w4x.ts, and docs/balance-sweeps/2026-12-05-step2-size-check.md.

1. In src/balance/planned/plannedLevels.ts, build levels w4-l1 to w4-l5 exactly as w4_patch.py does: the map each borrows, defenders available, waves and start crystals from w4_waves.json, lockedSpecs (harpoon a, laser a, mortar a), the World 4 economy (reading pay x1.15, kill cap 46 a wave).
2. Model the second answers from second_answers_patch.py: Overcharge Beam (Tesla specialty b) pierces armor; Grounding Nets pull a flier inside the Net Launcher's reach to the ground for 2.5 seconds, at most once every 5 seconds; while grounded it counts as a ground creature for every tower. Teach the robot to pick them (robot_knows_patch.py). Lab sim only.
3. Fix D (fix.ts): for these Lab runs, built towers with range over 8.6 have damage divided by the reach ratio in fix.ts. Planned towers are not cut again.
4. Add a "Power Plan" tab to BalanceLabScreen (builder access only). For a chosen W4 level and difficulty: Run (4 seeds: 101, 202, 303, 404) showing best plan, 75th-percentile plan win % and Anchor %, the ramp target, and the towers in each best plan. Buttons: "Without newest tower", "Without Rail Turret", "Without Flamethrower" (the leave-one-out alarm), and "Tune to ramp" (the search in rerun.py, up to 4 tries). "Copy results" copies everything as text.
5. Run it in a Web Worker so the screen does not freeze. Save each finished run so a refresh does not lose it.
6. Kill report for the robot: in the Lab sim (src/balance/sim.ts), count kills per weapon and creatures that got past, the same way S-90 counts them in CanvasBattleEngine.ts (reuse the S-90 counting rules and names from src/lib/metrics.ts). Add them to the sim result. For each Run, show the best plan's kills by weapon and what got past (average over its seeds), in the same short format as the student Level Report, and include them in Copy results. Kills alone mislead (a tower near the Anchor gets last hits on creatures others wore down), so also show, per weapon: damage dealt (count the health each hit removes, inside damageCreature) and its share of all damage, damage per crystal spent on that weapon, and where each tower stands along the trail (0 = rift, 1 = Anchor, from the nearest trail point to its spot). Support towers (Frost, Net, Gravity, Golem) show creatures slowed or held, as in S-90. Sort the list by damage share. Lab only; the game's own tracking and the student Level Report do not change.
7. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: W4-L1 Expert at health 0.311 on 4 seeds shows about 100 win / 87 Anchor for all towers and about 60 / 50 without Rail Turrets (Claude's numbers; within 8 points is fine); the best plan's kills, damage share, damage per crystal and trail position by weapon, and what got past, show for each Run and in Copy results; the five W4 levels never show outside the Lab; golden plans for Worlds 1 to 3 unchanged.
```

CLAUDE TESTS AFTER: compare a few cells with docs/balance-sweeps/2026-12-05-step2-size-check.md.

---

## S-95: Planned towers and creatures for the Lab only (Worlds 4 to 8)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2

Why: the Lab needs the planned towers and creatures to test them. They must never show in the game until their level is built.

PASTE INTO AI STUDIO:

```
Task S-95: add the planned towers and creatures as Lab-only data.

1. Read tools/power-plan/power_plan_spec.py (NEW_DEF, NEW_CR), tools/power-plan/scale.json and tools/power-plan/w4_patch.py in the jimmaoscott-lang/rift-runners repo.
2. Create src/balance/planned/plannedDefs.ts with every planned defender. Numbers: power_plan_spec.py values times its scale.json factor (dmg, dps, burnDps), the same way w4_patch.py does. Each reuses a built defender's code through a "behavior" field (flak, flame, mortar use the Ember code; harpoon the Rail code; laser the Tesla code; fog the Spike Pit code; net the Frost code), keeps its own damage type and air rules (Flak hits fliers only; Flamethrower, Mortar, Fog hit ground only; Harpoon x1.6 on fliers). Net Launcher prices: 88, upgrades 62 and 92, specialties 145.
3. Create src/balance/planned/plannedCreatures.ts the same way from NEW_CR.
4. These files are imported only by the Balance Lab and its worker. The game's DEFENDERS, CREATURES, Loadout, Arsenal and Rift Intel must not list them.
5. Add a checkbox "Include planned towers" to the S-94 Size Check. When on, planned towers and creatures appear in its lists.
6. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: Size Check with planned towers shows Flak about 1.9 damage per crystal on Gull Swarm-type fliers and Mortar about 2.4 on ground streams (Claude's numbers, within 20%); no planned tower or creature appears anywhere students can reach.
```

CLAUDE TESTS AFTER: grep the built game bundle for planned tower names outside the Lab chunk.

---

## S-94: Tower Size Check in the Balance Lab (builder only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2; docs/balance-sweeps/2026-12-05-step2-size-check.md

Why: Claude's size check (one tower alone against a stream of creatures) found Flak and Mortar at half strength. It runs in seconds. In the Lab, Mr. Scott can rerun it any time without Claude credits.

PASTE INTO AI STUDIO:

```
Task S-94: add a "Size Check" tab to the Balance Lab (BalanceLabScreen.tsx), visible only with builder access like the other Lab tools.

Read tools/power-plan/size.ts and tools/power-plan/net.ts in the jimmaoscott-lang/rift-runners repo; copy their method exactly.

1. Damage check: pick a level (map), a creature, a count (default 12) and a gap in seconds (default 1.2), and tick the towers to test. For each tower and each form (Level 3, specialty a, specialty b): place one tower alone at each legal spot from samplePlacementSpots(level, 70), fully upgraded before Wave 1 (start crystals 5000), one wave of that creature with health x200 (overrideBalanceScale 200) and Anchor damage 0, so the whole stream walks the trail. Count all damage dealt (wrap damageCreature). Keep the best spot. Show damage, crystals spent, and damage per crystal.
2. Support check (for Frost Totem and slow towers): partner tower at its best spot, then the support tower at each spot; show extra partner damage per support crystal.
3. A "Run all maps" button repeats the check on every built map and shows the average per tower.
4. "Copy results" copies the table as text.
5. Run it in the Lab Web Worker so the screen does not freeze. Change nothing in sim.ts behavior, the robot or any level numbers.
6. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: the tab runs a 12-tower check on one map in under a minute; Copy results works; students cannot reach it; Lab golden plans unchanged.
```

CLAUDE TESTS AFTER: run size.ts on the same map and compare a few rows.

---

## S-92: Level report hide and show setting, side panel totals

Status: tested (passed Dec 6, Test 60; S-91 follow-up S-123)
Goes with: CHECKLIST "Level report"; mockups approved Dec 5 (Design canvas "Rift Runners Wave Report Mockups")

PASTE INTO AI STUDIO:

```
Add a large, easy-to-see "Hide report" button at the top right of the Level Report. Tapping it hides the report and saves the choice with the student's progress, so later levels skip it too. The default is on. When the report is hidden, show a "Show level report" button at the bottom of the end screen; tapping it opens the report and turns the setting back on. Also show each weapon's all-time count as "Total" plus the number in the weapons side panel, and when a student taps a placed tower during a level, show "Kills" plus that tower's count for this level.
```

CLAUDE TESTS AFTER:
- Setting saved with progress, default on; Show level report turns it back on.
- No balance, timing or crystal values changed.

---

## S-91: Level report screen (win and loss, before the cutscene)

Status: tested (passed Dec 6, Test 60; S-91 follow-up S-123)
Goes with: CHECKLIST "Level report"; mockups approved Dec 5

PASTE INTO AI STUDIO:

```
Using the counts from the last change, show a Level Report after every level ends, win or loss, before the cutscene. It never appears during a wave. Keep the battlefield frozen with all placed towers and put one dark see-through layer over it (about 70% dark). Show the report cards solid on top. Short words for low readers, no sentences. Title "You win!" or "Try again!" plus the world, level and difficulty. Left card "This level": one row per weapon used, icon first, small name, then a big number labeled "Kills", "Slow" or "Stop", sorted most to least. Right card "Got past", only if something got through: creature icon, name, big number; tapping a row opens that creature's existing intel card. No hints or tower suggestions. Keep the existing mastery summary on this screen. Buttons: on a win "Next" (goes to the cutscene); on a loss "Map" (opens the level select: the title page level cards for now, the world map once it is built) and "Play again". No narrator audio.

While the Level Report or end screen is showing, stop the battle animation loop and show the battlefield as a frozen still image. Free any creature and effect objects from the finished level before the cutscene starts.
```

CLAUDE TESTS AFTER:
- Report only at level end; battle loop stopped behind it; no change to wave timing.

---

## S-90: Kill and leak tracking (data only)

Status: tested (passed Dec 6, Test 60; S-91 follow-up S-123)
Goes with: CHECKLIST "Level report"

PASTE INTO AI STUDIO:

```
Add kill tracking to Rift Runners. Count kills per weapon type for the current level and all time per student. Save the all-time counts with the student's progress so they carry between devices. For support towers that slow or hold creatures (Frost Totem, Golem, and any future slow or block tower), count creatures slowed or held instead, since they rarely land the final hit. Also count which creature types get through to the anchor during the level, and how many of each. Do not change any balance, damage, timing, or crystal values. No visible changes yet except a debug log of the counts at the end of each level.
```

CLAUDE TESTS AFTER:
- git diff: counting only; Balance Lab results unchanged on one known level.

---

## S-89: World 3 Expert harder, two health numbers (robot fix plan step 7, first part)

Status: built and synced (Studio c997ad9; diff checked: only the two numbers, BUILD.md and the log)
Goes with: docs/BOT-FIX-PLAN.md step 7; Mr. Scott's Expert playtests Dec 4; data in docs/balance-sweeps/2026-12-04-step7-w3-expert.md

Why: Mr. Scott won every World 3 Expert level on the first try (Skyreach Bridge with 17 of 20 Anchor). World 1 and 2 Expert feel good and stay as they are. Claude ran the fixed robot (v2.8) on 8 Lab seeds per health number. Skyreach Bridge Expert has room: 0.35 to 0.38 drops the robot's best plan from 91 to 78 Anchor on fresh rolls (ramp target 80) and it still wins 99%. Stonewatch Pass Expert has little room: 0.30 to 0.31 drops it from 81 to 72 Anchor and it still wins 93%; 0.32 falls to 75% wins. Dawnbreak Terrace (W3-L1) Expert has no room on the robot (best plan already wins only 86% at 0.40), so it stays until Mr. Scott plays it again. Game numbers only; no Lab or robot change in this prompt.

PASTE INTO AI STUDIO:

```
Task S-89: make World 3 Expert a little harder. Do only this task.

Files to change: src/data/level1.ts (two numbers), BUILD.md, docs/SESSION-LOG.md. Leave every other file alone.

1. In src/data/level1.ts, level 'w3-l2' (Stonewatch Pass): change balance.expert from 0.30 to 0.31. Leave easy, normal and hard as they are.
2. In src/data/level1.ts, level 'w3-l3' (Skyreach Bridge): change balance.expert from 0.35 to 0.38. Leave easy, normal and hard as they are.
3. Change nothing else: no wave lists, no creature or defender numbers, no other level, no Lab or robot code (src/balance/ stays as it is). Level 'w3-l1' keeps expert 0.40.
4. In BUILD.md, "Mr. Scott's decisions", add: "World 1 and 2 Expert stay where they play now (Mr. Scott's playtest, Dec 4). World 3 Expert gets harder: Stonewatch Pass Expert 0.31, Skyreach Bridge Expert 0.38 (S-89). Dawnbreak Terrace Expert stays 0.40 until Mr. Scott plays it again. The robot fix plan step 8 (Rail question) waits until after this playtest."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Must keep working: speech checking, tap mode, word audio, Spanish supports, save data and win badges, the Rail limit of 3, the 8% health spread, Teacher Mode playtest buttons, Balance Lab (it will now show Stonewatch Pass Expert below the old Expert ceiling line; that is expected).

Done when:
- w3-l2 balance is { easy: 0.20, normal: 0.44, hard: 0.28, expert: 0.31 }.
- w3-l3 balance is { easy: 0.34, normal: 0.49, hard: 0.31, expert: 0.38 }.
- No other file in src/ changed.
- Lint and build pass; BUILD.md decision added; session log entry added.
- Sync to GitHub (this is the whole batch).
```

CLAUDE TESTS AFTER:
- git diff of the sync: only the two numbers in src/data/level1.ts plus BUILD.md and the log.
- `golden_plans.ts check golden_9fe0712.json`: only w3-l2 and w3-l3 Expert lines may move.
- `w3x.ts` on w3-l2 Expert 0.31 and w3-l3 Expert 0.38, 8 seeds, matches the table in the step 7 sweep file (W3-L2 93W/72A, W3-L3 99W/78A).
- Mr. Scott plays Stonewatch Pass and Skyreach Bridge Expert (tries to a first win, Anchor left, towers used) and Dawnbreak Terrace Expert once more (Anchor left).

---

## S-88: Small random spread in creature health, game and Lab together (robot fix plan step 6)

Status: tested (passed, Test 50, Studio 9fe0712)
Goes with: docs/BOT-FIX-PLAN.md step 6 (idea 57, Fable R4); data in docs/balance-sweeps/2026-12-04-step6-health-spread.md

Why: Every creature of one type has exactly the same health. When a tower's hit lands right at that number, a 1% health change flips every one of them from one hit to two at once, and the result jumps (37 Anchor points in one 1% step with 3 Piercing Rails on Skyreach Bridge Expert). A spread of 8% either way softens that to 20 points. Claude tested it on a scratch copy of f257463: Lab random plans win moves 0.8 points on average (largest 2.5), so no level needs retuning because of it. One prompt, then sync.

PASTE INTO AI STUDIO:

```
Task S-88: small random spread in creature health, in the game and the Lab together. Do only this task.

Reference code: tools/studio-tests/step6_patch.py in the jimmaoscott-lang/rift-runners repo (read only). Claude ran it on a scratch copy of this repo. Copy its sim.ts logic exactly, in the same order, without the process.env switch; the order of random draws decides the numbers Claude checks.

Files to change: src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts, labRunner.ts, testPlans.ts, labExtras.ts, every level, wave, tower and creature number, the difficulty dials, words, speech, audio, save data, the Spanish supports.

1. src/data/level1.ts: add and export
   export const CREATURE_HEALTH_SPREAD = 0.08;
   with the comment: "Each creature's health is multiplied by a random number from 1 - spread to 1 + spread when it spawns. Bosses and split children get no roll (Mr. Scott's robot fix plan step 6, S-88)."

2. src/game/CanvasBattleEngine.ts, spawnCreature: add a fifth parameter isSplitChild = false. Inside, before scaledHp:
   const spreadRoll = Math.random();
   const spread = (cfg.isBoss || isSplitChild) ? 1 : 1 + (spreadRoll * 2 - 1) * CREATURE_HEALTH_SPREAD;
   Multiply the existing product inside Math.round(...) by spread, as the last factor. hp and maxHp both use the new scaledHp.
   In the split code (cfg.splitsInto, where childHpMult is worked out) pass true as the fifth argument. Do not change childHpMult. Leave the wave spawn and the Cinder Imp summon calls as they are (they get a roll).

3. src/balance/sim.ts, the same change with its own random stream:
   a. Next to "private readonly rng: () => number;" add "private readonly hpRng: () => number;".
   b. Right after "this.rng = createRng(input.seed ?? 1);" add
      this.hpRng = createRng((((input.seed ?? 1) ^ 0x5bd1e995) >>> 0) || 7);
   c. spawnCreature: fifth parameter isSplitChild = false. Draw "const spreadRoll = this.hpRng();" on every call, bosses and split children included, then the same spread line as step 2 and the same last factor inside Math.round. Never use this.rng for the spread; word rolls and lanes must not shift.
   d. Pass true as the fifth argument in the split code.

4. src/balance/labTypes.ts: raise LAB_ROBOT_VERSION to 'v2.8 (S-88, Dec 4 2026)'. The robot did not change, but the battle did, so Lab numbers before and after must not be compared.

5. Health bars still show the share left of each creature's own maxHp. No screen shows health numbers today; do not add any.

6. Expected: Lab numbers move by about 1 point on average, up to about 3. That is correct. Do not change any level, wave, health, crystal or target number because of it.

7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-88: creature health varies 8% either way (bosses and split children excluded), game and Lab; robot v2.8." In BUILD.md add under Mr. Scott's decisions: "Dec 4: each creature's health varies at random by up to 8% either way when it spawns, in the game and the Lab. Bosses and creatures born from a split get no roll (robot fix plan step 6, S-88)."

Done when:
- Lint and build pass.
- In the game, Normal on Level 1 and one World 3 level: creatures of one type no longer all die to the exact same number of hits; health bars look normal; bosses are unchanged.
- The Lab header says Robot v2.8.
- Only the six files above changed.
- Sync now.
```

CLAUDE TESTS AFTER: diff touches only the six files. `s87_cells.ts` on the real Studio at Lab seeds 101 and 202 matches docs/balance-sweeps/step6-raw/sp08_101.txt and sp08_202.txt exactly (any gap means the draw order differs; trace it). Golden plans check: the 21 MOVED lines in step6-raw/golden_08.txt and no others; then re-save the golden set for the new build. In the browser, W1-L1 and W3-L3 at both sizes: read maxHp of 20 creatures of one type from the engine (spread within 0.92 to 1.08 of the base), bosses exact, Rift Splitter children (Wisps) carry the parent's health, health bars full at spawn, no page errors. Then play one level per world (Mr. Scott, by hand).

---

## S-85: Robot picks counters from the game's damage numbers (robot fix plan step 5, part 1)

Status: tested (passed, Test 49, Studio f257463)
Goes with: docs/BOT-FIX-PLAN.md step 5 (ideas 21, 22); data in docs/balance-sweeps/2026-12-04-step5-habits.md

Why: The robot chooses towers from hand-written lists and bonuses. A hidden "armor needs a Rail or Acid" rule made every random plan on every Rail level buy a Rail. Claude tested a version that works out each tower's damage per crystal from the tower and creature numbers, using the same armor and resist math as the battle sim, on a scratch copy of 1326f08. New towers then need no robot edits. Run order: S-85, S-86, S-87, then sync once.

PASTE INTO AI STUDIO:

```
Task S-85: the Lab robot picks counters from the game's damage numbers. Lab only. Do only this task. No game change.

Reference code: tools/studio-tests/step5_patch.py in the jimmaoscott-lang/rift-runners repo (read only). Claude ran it on a scratch copy of this repo. It holds TypeScript inside Python strings, each piece behind a switch such as __H('ctr'). This task uses only the pieces behind 'ctr', 'arm5' and 'soft', always on. Do not add globalThis switches. Copy the logic exactly, in the same order; the order of random draws decides the numbers Claude checks.

Files to change: src/balance/bot.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labRunner.ts, src/balance/testPlans.ts, src/balance/labExtras.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.5 (S-85, Dec 4 2026)'.

2. bot.ts: add the helper functions from the reference (S5_DMG_TYPE, s5Top, s5Cost, s5HitsAir, s5Mult, s5Power, s5Shreds, s5Effect, s5IsDamage, s5IsPack, s5IsFastAnswer, s5StopsRegen). Give them plain names if you like, for example towerDamageMult and towerPowerPerCrystal. Skip s5Support (not used). In short: s5Mult is the damage share the sim's damageCreature lets through (armor unless the tower pierces or is acid, the matching resist, never under 0.22, and 0 when the tower cannot hit a flier). s5Power is level 3 damage per second divided by the crystals to reach level 3, with splash, chain and trail area counted against packs.

3. getTowerEffectiveness(type, creatures, preferMulti) returns s5Effect(type, creatures, preferMulti) * 10. Remove the old body and its hand bonuses (support 0.45, gravity 0.65, multi 1.35 and 1.1, fast pack 1.35, Rail and Acid armor 1.45 and 1.25, regen 1.45, flier 1.15).

4. pickWeightedCounterType: after scoring, keep the counters that score at least 45% of the top score and pick one at random with chance in proportion to its score (one rng() draw, walk the list in score order). This replaces the old "top 72% plus 62% best" rule.

5. generateRandomGenesMrScott, the wave loop, step 2 (armor). Replace both blocks (heavy armor, then armored) with the reference block behind __H('ctr'), using 0.5 as the line (the 'arm5' value): for the heavy armor list, then the armored list, the wave is answered when an owned tower's level stats crack armor (s5Shreds) or an owned damage tower lets through at least 50% against every creature in that list. If not answered, add the pickWeightedCounterType choice for that list, with preferMulti false, from the damage towers that were not at their field limit when the step began (the list is made once, before the heavy armor check).

6. Same function: the regen pool is towers whose damage is fire or acid, or whose specialty a has burnDps. The swarm pool is damage towers with s5IsPack. The fast pack pool is towers whose level 3 stats have hold, foam, or chain above 1. Everything else in the wave loop stays as it is.

7. generateRandomGenes (the old 'current' robot, not used by the Lab) may keep its own rules.

8. Expected: random plans win moves on most levels, in World 1 too. That is correct. Do not change any level, wave, health, crystal or target number because of it. Claude retunes every level once after step 5 (robot fix plan step 7).

9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-85: robot picks counters from the damage numbers (robot v2.5)." In BUILD.md add under Mr. Scott's decisions: "Dec 4: the Lab robot works out counters from the tower and creature numbers with the sim's own armor and resist math. No hand lists and no Rail or Acid bonus (S-85)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Stonewatch Pass, press Run: the header says Robot v2.5 and the run finishes.
3. Go straight on to S-86. Sync after S-87.

CLAUDE TESTS AFTER: together with S-86 and S-87 (see S-87).

---

## S-86: Robot builds a kill zone first and spends its leftovers (robot fix plan step 5, part 2)

Status: tested (passed, Test 49, Studio f257463)
Goes with: docs/BOT-FIX-PLAN.md step 5 (idea 20, and the leftover crystals found Dec 4); S-85 must be built first

Why: Mr. Scott builds his kill zone first; the robot did that in 7 of 10 plans and often put its first two towers elsewhere. And once every tower in its plan was maxed, the robot stopped spending (Skyreach Bridge Easy left 1,337 then 2,190 crystals in the last two waves). On the scratch copy, kill zone first raised random plans win 3 to 10 points on most cells, and reserve towers cut unspent crystals about in half.

PASTE INTO AI STUDIO:

```
Task S-86: the Lab robot builds its kill zone first and spends its leftover crystals. Lab only. Do only this task. S-85 must be built first. No game change.

Reference code: tools/studio-tests/step5_patch.py in the jimmaoscott-lang/rift-runners repo (read only). This task uses only the pieces behind 'kz' and 'leftover', always on, no globalThis switches. Do not add the pieces behind 'slow' or 'finish' (Claude tested them and dropped them). Copy the logic exactly, in the same order of random draws.

Files to change: src/balance/bot.ts, src/balance/sim.ts (the Lab's battle sim only), src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: the game engine (CanvasBattleEngine and everything students play), src/balance/labRunner.ts, src/balance/testPlans.ts, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.6 (S-86, Dec 4 2026)'.

2. Kill zone first (bot.ts, generateRandomGenesMrScott):
   - useKillbox = rng() < 0.9 (was 0.7).
   - addTower: when useKillbox is true, every tower goes through pickSpot (the kill zone), the first two included. When useKillbox is false, keep today's rule (first two towers 55% pickDiverseRailSpot). In code: useKillbox ? pickSpot(kind) : (genes.length < 2 && kind is tower && rng() < 0.55 ? pickDiverseRailSpot(false) : pickSpot(kind)).

3. Reserve towers (bot.ts, generateRandomGenesMrScott):
   - maxTowers gets 3 more: Math.min(spots, (12, 14 or 16 as today) + 3).
   - In the step 5 spend loop only, the "genes.length < maxTowers" check becomes "genes.length < maxTowers - 3", so ordinary buying is unchanged.
   - After the late upgrade pass and before the return, add up to 3 reserve towers exactly as the reference does: pickWeightedCounterType among damage towers not at their field limit, against every creature in the level, preferMulti when any wave has a swarm; spot from pickSpot; addTowerAtSpot with buyBeforeWave, lv2Wave, lv3Wave and specWave all set to the last planned wave, spec from chooseSmartSpec, interleaveImmediate true. Mark the gene reserve: true. Stop early when no tower can be added.
   - Add reserve?: boolean to InternalTowerGene and to TowerPlanItem in sim.ts. genesToTowerPlan copies it. cloneGenes keeps it.

4. Spend leftovers (sim.ts, spendLeftoverCrystalsBeforeWave): when no upgrade can be bought, and every built defender already has its specialty, find the first pending build action whose plan item has reserve. If that tower type is at its field limit, drop the action and look again. If crystals are short, stop. Otherwise place it (resolvePadForPlan, placeDefender, defendersByPlan) and keep looping, so the same pass upgrades it when crystals allow. Its queued upgrade actions stay where they are. This runs only when spendLeftoverCrystals is on (the Lab robot).

5. Expected: random plans win rises on many cells and unspent crystals fall. Do not change any level number because of it.

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-86: robot builds its kill zone first and spends leftovers on reserve towers (robot v2.6)." In BUILD.md add: "Dec 4: the Lab robot builds its kill zone first in 9 of 10 plans and keeps 3 reserve towers it builds once every tower is maxed, so it spends everything (S-86)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press Run: header says Robot v2.6.
3. Go straight on to S-87. Sync after S-87.

CLAUDE TESTS AFTER: together with S-85 and S-87 (see S-87).

---

## S-87: Robot search tries specialties, targeting and the test plans, and shows its best plan without Rails (robot fix plan step 5, part 3)

Status: tested (passed, Test 49, Studio f257463)
Goes with: docs/BOT-FIX-PLAN.md step 5 (ideas 23, 24, 33, 34); S-85 and S-86 must be built first

Why: The search never tried a different specialty or targeting on its own, so towers like the Shatter Coil were rarely tested. Starting the search from the 16 test plans gives it strong plans without Rails to improve. A "Best without Rail" line shows how far a plan without Rails gets on each level, which Claude needs for the Rail question (step 8).

PASTE INTO AI STUDIO:

```
Task S-87: the Lab robot's search tries specialties, targeting and the test plans, and the Lab shows the best plan without Rails. Lab only. Do only this task. S-85 and S-86 must be built first. No game change.

Reference code: tools/studio-tests/step5_patch.py and tools/studio-tests/step5.ts in the jimmaoscott-lang/rift-runners repo (read only). This task uses only the pieces behind 'spec', 'seedtp' and 'style', always on, no globalThis switches. Do not add 'spots100' (placement spots stay at 50). Copy the logic exactly.

Files to change: src/balance/bot.ts, src/balance/testPlans.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.7 (S-87, Dec 4 2026)'.

2. Specialty and targeting (bot.ts, mutateGenes): at the start of each of the 1 or 2 mutations, with chance 0.18 (one rng() draw) pick one tower at random. Then one more rng() draw: under 0.5, give it a specialty if it has none (a or b at random, level 2 and 3 filled in, specialty one wave after level 3) or swap a and b; otherwise change its targeting to one of the other two of first, strong, last. Normalize the timing and go to the next mutation. Otherwise the mutation runs as today.

3. Test plans as starting plans:
   - testPlans.ts: export testPlanStarts(levelId, difficulty): for each plan from plansFor(levelId, difficulty) that has wants, add buildTestPlan(levelId, wants, 'tall', false, noUp) and then buildTestPlan(levelId, wants, 'wide', false, noUp). Same as __TP_PLANS in step5.ts.
   - bot.ts: add startPlans?: TowerPlanItem[][] to BotSearchInput. In runBalanceBot, in 'mr_scott' mode, after the Rail openings and before candidates.sort, turn each start plan into genes and score it as in the reference ('seedtp' block): find its spot among the robot's spots by pad id or u and v; if it is missing, take it from samplePlacementSpots(levelId, 50), give it id 'tp-' + its id, and add it to the tower or trail spots; copy type, wave, level 2, level 3, specialty, targeting and order. Score with evaluateGenes, origin 'opening', and push into candidates only (never into allEvaluated or randomPlansEvaluated, never counted as random plans). Count these sims in totalPlannedEvals.
   - labRunner.ts and testPlans.ts (check 18b): pass startPlans: testPlanStarts(levelId, difficulty) in every runBalanceBot call with robotMode 'mr_scott'.

4. Best without Rail (bot.ts, runBalanceBot): on levels that have the Rail Turret, after the good plan, take the highest scoring plan with no Rail Turret among everything the search scored (allEvaluated plus candidates). Play it on the word rolls with evalMultiSeed. Add to the report: noRailBest?: { winRate: number; anchorPct: number; towers: number }. Leave it undefined on levels without the Rail Turret or when no such plan exists. Copy it onto the Lab cell result (cached reports too).

5. Text report (labTypes.ts), right after the Rail openings line, only on Rail levels, one line from each difficulty's target cell:
   Best without Rail  Easy 100W 100A | Normal 100W 97A | Hard 80W 51A | Expert 0W 0A
   W and A are whole percents over the word rolls. Show "none" when no plan without a Rail was scored and "..." for a difficulty not run yet. Screen (BalanceLabScreen.tsx): the same line under the Rail openings row, same style. At 1366 x 768 and 1093 x 614 nothing may run off the screen.

6. Expected: random plans win does not change from S-86 (the search does not touch random plans). Best plans may get a little stronger. Do not change any level number.

7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-87: robot search tries specialties, targeting and the test plans; Best without Rail line (robot v2.7)." In BUILD.md add: "Dec 4: the Lab robot's search also starts from the test plans and tries other specialties and targeting. The Lab shows the best plan without Rails on Rail levels (S-87). New robot measures stay report only until Claude's retune pass."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press Run: header says Robot v2.7, and a "Best without Rail" line shows under Rail openings.
3. Thornwood Edge (W1-L1) shows no Best without Rail line (no Rail Turret there).
4. Sync now (once, for S-85, S-86 and S-87 together).

CLAUDE TESTS AFTER: Lab main row at seeds 101 and 202 matches docs/balance-sweeps/2026-12-04-step5-habits.md, "New" columns (for example W3-L3 random plans win 78 / 24 / 10 / 2 on seed 101; W2-L2 Normal 77; W1-L2 Expert 56; Best without Rail on W3-L1 Normal 100W 100A). Small gaps are fine if the Lab's other calls draw random numbers in another order; any gap over 3 points gets traced. Unspent crystals about half of v2.4. Golden plans: 104 the same, 0 moved (no game change). Test plans 1 to 16 unchanged; check 18b may move. Screen at both sizes.

---

## S-84: Rail openings leave the random plans and get their own row (robot fix plan step 4)

Status: tested
Goes with: docs/BOT-FIX-PLAN.md step 4 (idea 17); docs/FABLE-CHECK.md R2; data in docs/balance-sweeps/2026-12-04-step4-openings.md

Why: 65% of the robot's "random" plans start with one of three scripted Rail openings copied from Mr. Scott's own play. That makes "random plans win" measure his strategy, not a student trying things. Claude tested the change on a scratch copy of 3098c5c. With the openings out, random plans win drops 10 to 30 points on Normal, Hard and Expert of every Rail level (Skyreach Bridge Expert 24% to 2%). Taking them out of the search as well made the robot's best plan collapse on two Expert levels (Gloomfen W3-L1 Expert 100 wins to 40), so the openings stay in the search as extra starting plans. They are reported in their own row and never counted as random plans.

PASTE INTO AI STUDIO:

```
Task S-84: take the three scripted Rail openings out of the robot's random plans and report them as their own row. Lab only. Do only this task. No game change.

Files to change: src/balance/bot.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labExtras.ts, src/balance/testPlans.ts, src/balance/bestKnownPlans.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION in labTypes.ts to 'v2.4 (S-84, Dec 4 2026)'.

2. bot.ts, generateRandomGenesMrScott: add a last parameter opening: 'none' | 'a' | 'b' | 'c' = 'none'. Change the start of the "Mr. Scott's Openings" block from
     if (hasRail) {
       const openRoll = rng();
   to
     if (hasRail && opening !== 'none') {
       const openRoll = opening === 'a' ? 0.1 : opening === 'b' ? 0.3 : 0.5;
   Keep the three opening branches (a), (b) and (c) exactly as they are. With 'none' no random number is drawn for the opening.

3. bot.ts, runBalanceBot, Phase 1: the random plan loop keeps calling generateRandomGenesMrScott with opening 'none'. Nothing else in that loop changes.

4. bot.ts, runBalanceBot: right after the Phase 1 loop and before "candidates.sort", add the Rail openings set. Run it only when robotMode is 'mr_scott', the level's defenders include 'rail', and refineRounds is more than 0.
   - Make a separate random stream: openingRng = createRng(((seed ^ 0x9e3779b9) >>> 0) || 3). Never use the main rng here.
   - k = 0. For kind in the order 'a', 'b', 'c', make 20 plans each (60 in all): generateRandomGenesMrScott(openingRng, level, towerSpots, trailSpots, input.readingAccuracy, maxPlanWave, readMode, input.difficulty, input.dials, input.overrideStartCrystals, kind).
   - Score each with evaluateGenes on the shared roll, with a new origin 'opening' (add 'opening' to the origin type). Push it into candidates so the search can start from it. Do not push it into allEvaluated or randomPlansEvaluated.
   - Then k += 1 and play it once on its own roll: rollSeed = ((seed * 2654435761 + k * 3266489917 + 668265263) >>> 0) || k + 11, using runSimWithSeed with that plan's saveHeroPowers. Count wins per kind.
   - Add to the report: railOpenings?: { wins: number; count: number; a: [number, number]; b: [number, number]; c: [number, number] } (each pair is wins, plans). Leave it undefined when the set did not run.
   - Count the 120 extra sims in totalPlannedEvals so the progress bar still ends at 100%.

5. labRunner.ts: copy report.railOpenings onto the cell result (new optional field railOpenings on LabCellResult in labTypes.ts). Cached reports carry it too.

6. Text report (labTypes.ts), right after the Tap line, only on levels that have the Rail Turret, add one line built from each difficulty's target cell:
   Rail openings  Easy 92 +-4 (a85 b90 c100) | Normal 75 +-6 (a90 b35 c100) | Hard ... | Expert ...
   The first number is wins / count as a whole percent, the error bar is computeAnyPlanErrorBarPts(wins / count, count), and a, b, c are each opening's whole percent. Show "..." for a difficulty not run yet.
   Screen (BalanceLabScreen.tsx): the same line under the Tap row, same style. At 1366 x 768 and 1093 x 614 nothing may run off the screen.

7. Expected: random plans win falls a lot on every Rail level, so most Rail level cells will show as too hard. That is correct. Do not change any level, wave, health, crystal or target number because of it. Claude retunes every level once, later (robot fix plan step 7).

8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-84: Rail openings out of the random plans, own row in the Lab (robot v2.4)." In BUILD.md add under Mr. Scott's decisions: "Dec 4: the robot's scripted Rail openings are no longer counted as random plans. They stay in the search as starting plans and print as their own Rail openings row (S-84)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press Run: the header says Robot v2.4, and a "Rail openings" line shows under Tap.
3. Random plans win on Skyreach Bridge Expert is now very low (about 2%) and the cell looks red. That is expected. Do not fix it.
4. Thornwood Edge (W1-L1) shows the same numbers as before. World 1 has no Rail Turret.
5. Sync after this prompt.

CLAUDE TESTS AFTER: Lab at seed 101 matches docs/balance-sweeps/2026-12-04-step4-openings.md (W3-L3 any 86 / 31 / 15 / 2 on the main seed; Rail openings Expert 33 (a30 b0 c70); best plan Expert 100W). Worlds 1 and W2-L1 unchanged from 3098c5c, number for number. Golden plans check: 104 the same, 0 moved (no game change). Test plans check 18b may move (robot best plan changes); note it. Screen at both sizes.

---

## S-82: Robot test plans 1 to 16 in the Balance Lab (robot fix plan step 3, part 1)

Status: tested
Goes with: docs/BOT-FIX-PLAN.md step 3; docs/TEST-PLANS.md plans 1 to 16

Why: Today a level is judged mostly by the robot's own random plans. Fixed plans show whether a level rewards good strategy and punishes bad strategy. Claude built and ran a working draft on a scratch copy; it takes about 20 to 40 seconds a level.

PASTE INTO AI STUDIO:

```
Task S-82: add "robot test plans" to the Balance Lab. Lab only. Do only this task. No game change.

Reference code: read tools/studio-tests/testPlans_proto.ts in the jimmaoscott-lang/rift-runners repo (read only). Claude wrote and ran it against this repo at cb9f99c. Move its plan building, plan list, sim settings and pass or fail rules for plans 1 to 16 into a new file src/balance/testPlans.ts, with the same numbers, seeds and order. Do not copy its checks() function (that is S-83), its command line part, its environment variables or its globalThis switches; pass those as normal function arguments.

Files to change: new src/balance/testPlans.ts, src/balance/labTypes.ts, src/balance/labWorker.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/bot.ts (import samplePlacementSpots from it, change nothing), src/balance/labRunner.ts, src/balance/labExtras.ts, the game engine, every level, tower and creature number, words, speech, audio, save data.

Most important rule: the existing Run button and everything it prints stay exactly the same, apart from the robot version line.

1. Raise LAB_ROBOT_VERSION to 'v2.2 (S-82, Dec 4 2026)'.
2. Add a second button beside Run: "Run test plans". It uses the same Level picker and runs in the worker, with the progress bar and Stop working as they do for Run.
3. Plans: 1 Kill box, 2 Golem trap, 3 Frost ambush, 4 Gravity cluster, 5 Rail sniper, 6 Two lines, 7 Last stand, 8 Air heavy, 9 Ground heavy, 10 Counter plan, 11 Intel cards, 12 One of each, 13 Build only, 14 Random, 15 Strong and weak pairs, 16 Rift max stack. A plan whose towers a level does not have prints "not available". Plan 9 is also "not available" when the level has no flying creature.
4. Each of plans 1 to 13, 15 and 16 is tried in these variants: build order "tall" (open with up to 3 towers, damage towers first, then finish one tower before starting the next) or "wide" (buy all towers, then upgrade), and targeting "set" or "varied". Plan 13 never upgrades and uses wide only. Pick the best variant on the 4 selection rolls (5003, 12922, 20841, 28760), then report it on the 8 report rolls (7001 + i x 7919, i = 0 to 7).
5. Plan 14: 40 truly random plans per difficulty, one roll each, exactly as in the reference.
6. Extra rows: plans 10 and 11 again with a 60% reader on Easy and Normal (want: win), and the strongest test plan of each difficulty run again with hero powers off.
7. Pass or fail, using wins out of 8: "Wins" passes at 6 or more. "Loses" and "Must not win alone" pass at 2 or fewer. "Close" passes when the plan is not an easy win (6 or fewer wins, or average Anchor 50% or less) and not hopeless (at least 1 win, or at least 4 rolls reach the final wave). Plan 6 passes on Hard and Expert only when it scores higher than both plan 3 and plan 7. Plan 14 passes on Easy with at least 1 win of 40, and on Normal, Hard and Expert with 4 or fewer. Cells with no want print "info". The want for every plan and difficulty is in the reference plan list.
8. Screen: under the level, a table with one row per plan and the columns Easy, Normal, Hard, Expert. Each cell reads like "PASS 8/8 91A" or "FAIL (easy) 8/8 74A", green for PASS, red for FAIL, grey for info. Add its own "Copy test plans" button. The copied text starts with "Rift Runners Test Plans", then the robot version line, then one line per level, difficulty and plan in this form:
   W3-L3 normal #4 Gravity cluster: 8/8 wins 91A, 14 towers, unspent 122, tall/set [W] PASS
   At 1366 x 768 and 1093 x 614 nothing may run off the screen.
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-82: robot test plans 1 to 16 in the Balance Lab (separate button)." In BUILD.md add: "Balance Lab test plans (S-82) are report only. They change no level number until Claude's one retune pass."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, pick Skyreach Bridge, press "Run test plans": a pass or fail table appears in about a minute or two.
3. Copy test plans gives readable text.
4. The old Run button still works.

CLAUDE TESTS AFTER: W1-L1, W2-L3 and W3-L3 lines match testPlans_proto.ts (docs/balance-sweeps/2026-12-04-test-plans.md); old Run output at seed 101 unchanged; screen at both sizes.

---

## S-83: Tower checks and alarms (robot fix plan step 3, part 2)

Status: tested
Goes with: docs/BOT-FIX-PLAN.md step 3 (ideas 6 to 9, 66); docs/TEST-PLANS.md checks 17 to 21

Why: These checks show when one tower is too strong, never needed, or required to win. Claude's draft already found two real cases: Archers alone win Thornwood Edge (W1-L1) Expert, and on Skyreach Bridge Normal and Hard the robot's best plan wins no rolls once its Rail Turrets are swapped out.

PASTE INTO AI STUDIO:

```
Task S-83: add tower checks and alarms to "Run test plans". Lab only. Do only this task. S-82 must be built first. No game change.

Reference code: the checks() function in tools/studio-tests/testPlans_proto.ts in the jimmaoscott-lang/rift-runners repo (read only). Use the same numbers, seeds and order.

Files to change: src/balance/testPlans.ts, new file src/balance/bestKnownPlans.ts, src/balance/labTypes.ts, src/balance/labWorker.ts, src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: sim.ts, bot.ts (call runBalanceBot, change nothing), labRunner.ts, labExtras.ts, the game engine, every level, tower and creature number, plans 1 to 16 from S-82, words, speech, audio, save data.

1. Raise LAB_ROBOT_VERSION to 'v2.3 (S-83, Dec 4 2026)'.
2. Check 17, All one tower: for each tower on the level, a plan of only that tower (up to 14, field limits apply), best variant, 8 report rolls.
3. Check 19, Newest only: only the towers this level adds over the level before it. Skip when there are none.
4. Check 20, Old favorites: only towers that appear in an earlier world. Skip in World 1.
5. Check 18, Leave one out, once per tower type, two ways:
   a. Every test plan from 1 to 12, 15 and 16 that won 6 or more of 8 on that difficulty, rebuilt with the banned tower swapped for the other damage towers in turn (dropped when there is none). Stop at the first rebuilt plan that wins 6 or more.
   b. Run the robot once for the difficulty (the Lab's main settings at base seed 101). In its best plan, swap the banned tower for another damage tower that is not the Rail Turret; drop it when it is a trail defender or there is no other. Run it on the 8 report rolls.
6. Check 21, Best known plan: bestKnownPlans.ts exports an empty list of { levelId, difficulty, name, plan: TowerPlanItem[] }. When a saved plan exists for the cell, run it on the 8 report rolls and print it beside the robot's best plan. When none exists print "no saved plan yet". Claude adds plans later.
7. Alarms, printed at the top of each level in plain words:
   - Too strong alone: a check 17 tower wins 6 or more of 8 on Hard or Expert. Example: "ALARM too strong alone: Archer Tower on Expert (8/8)".
   - Required tower: on Easy, Normal or Hard, some plan wins 6 or more of 8, and without that tower neither 5a nor 5b reaches 6. Example: "ALARM required tower: Rail Turret on Hard". Add "(new tower)" when it is new to this level. Expert may require a tower (Mr. Scott, Nov 30), so no alarm there.
   - Unused tower: the tower is in no test plan that wins 6 or more, and not in the robot's best plan, on Normal, Hard and Expert. Example: "ALARM unused tower: Spike Pit".
   - No alarm: "No tower alarms".
8. Add the checks and alarms to the screen (alarms first, the check rows in a box that opens and closes) and to "Copy test plans".
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-83: tower checks 17 to 21 and tower alarms." Remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. "Run test plans" on Skyreach Bridge shows alarms at the top (expect Rail Turret required on Hard). It may take 3 to 4 minutes.
3. Mr. Scott says whether he can read one level's pass or fail list.
4. Sync now (end of batch).

CLAUDE TESTS AFTER: checks 17 to 20 match docs/balance-sweeps/2026-12-04-test-plans.md; alarm lines worked by hand for W1-L1 and W3-L3; golden_plans.ts check.

---


## S-80: Lab robot version stamp and truer numbers for target cells (robot fix plan step 2, part 1)

Status: tested (Test 46, Studio cb9f99c)
Status note (Dec 4): built in AI Studio, not synced. Claude checked Mr. Scott's pasted Skyreach Bridge results: version line present; all four checks blocks match proto_step2.ts at seed 101 exactly; old numbers (random plans win 91 / 56 / 48 / 24) match b046104. Full Lab and character-for-character check after sync.
Goes with: docs/BOT-FIX-PLAN.md step 2 (ideas 4, 5, 10, 11, 13, 14, 16, 45); docs/FABLE-RECOMMENDATIONS.md R5, R7, R9

Why: The Lab picks its best plan on the same five word rolls it then reports, so the best plan reads high. Claude tried it on a scratch copy (seed 101): on 20 fresh rolls the best plan's Anchor drops from 89 to 63 on W2-L5 Normal, 96 to 80 on W1-L3 Hard, and 100 to 96 on Skyreach Bridge Expert. The "good plan" today is mostly a refined copy of the best plan. This prompt adds new report lines only. Every number the Lab prints today, every grade and every suggestion stays exactly the same, so nothing is retuned until step 7. Run time goes up about 2 to 3 seconds per target cell.

PASTE INTO AI STUDIO:

```
Task S-80: give the Balance Lab a robot version stamp and add new measures for each target cell. Lab only. Do only this task. No game change.

Files to change: src/balance/bot.ts (one new field in the returned report, nothing else), src/balance/labTypes.ts, src/balance/labRunner.ts, a new file src/balance/labExtras.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, the game engine, every level, defender and creature number, the robot's plan writing, search, refining and scoring, MAIN_RANDOM_PLANS and the other run sizes, every existing number, grade, marker and suggestion the Lab prints today, the Lab screen layout (S-81 does the screen), words, speech, audio, save data.

Most important rule: every number the Lab prints today must come out exactly the same as before this task, at the same seed. The new measures use their own word-roll seeds and never touch the robot's random number generator.

1. Version stamp. In labTypes.ts add:
   export const LAB_ROBOT_VERSION = 'v2 (S-80, Dec 4 2026)';
   Print it as the second line of the copied results: "Robot version: v2 (S-80, Dec 4 2026)". Older results had no stamp; treat them as v1.
   In BUILD.md add the rule: "Any prompt that changes how the Lab robot plans, buys, places or measures raises LAB_ROBOT_VERSION. Numbers from different robot versions are never compared."

2. bot.ts: add one field to BotSearchReport, randomPlansEvaluated: EvaluatedPlan[], holding the 200 random plans in the order they were made (the same objects already pushed to allEvaluated with origin 'random'). Return it. Change nothing else in bot.ts.

3. New file src/balance/labExtras.ts with export function computeTargetCellExtras(level, difficulty, readingAccuracy, report, cellSeed, dials). It runs only for target cells. Every sim run uses simulateBattle with the same options the robot uses for a "Plays like Mr. Scott" run: dt 0.05, readMode 'speak', playBonusSurge false, maxWaves 25, strictBuildOrder false, validatePlacement true, useHeroPowers true, buyDuringWaves true, spendLeftoverCrystals true, preservePlanOrder true, saveHeroPowersForFinal set from that plan's saveHeroPowers, plus the run's dials.
   a. Fresh rolls: 20 word-roll seeds the search never used. Seed i (i = 0 to 19) is ((cellSeed * 40503 + (i + 1) * 2654435761 + 12345) >>> 0) || (i + 99).
   b. Best plan on fresh rolls: run report.optimal.plan on all 20 fresh rolls. Record win rate, average Anchor percent, average Anchor lost in each wave (by wave number), how many rolls were lost and on which wave (the last wave in that roll's waves list; call it "Final" when isFinalWave is true), average finalCrystals (unspent crystals at the end), average totalWavesRun, and the number of towers in the plan.
   c. Good first try (replaces nothing; new line): sort report.randomPlansEvaluated by score from low to high and take the plan at index Math.floor(0.9 * (count - 1)), the 90th percentile of the robot's first tries. Run it on the same 20 fresh rolls and record the same numbers as b.
   d. Kill share for the best plan: over its 20 fresh rolls, add up crystalsFromKills plus crystalsFromWaveBonus, and crystalsFromReading plus crystalsFromLocks, from every wave record. Kill share = kills part / (kills part + reading part), as a whole percent.
   e. Break-even health for the best plan: the creature health scale where the best plan wins half its rolls. Use the first 8 fresh rolls and overrideBalanceScale. Start with lo = 0.5 x today's balance for this difficulty and hi = 3 x today's balance. If the plan wins fewer than 4 of 8 at lo, report "under 0.50x". If it wins 4 or more of 8 at hi, report "over 3.00x". Otherwise repeat 7 times: mid = (lo + hi) / 2; if it wins 4 or more of 8 at mid, lo = mid, else hi = mid. Report ((lo + hi) / 2) / today's balance with 2 decimals, for example "1.23x". Above 1 means the best plan still has room; 1.00x means it just barely wins.
   f. Waves needed to finish: from report.randomPlansEvaluated (their stored result), for the plans that won: average totalWavesRun (1 decimal) and the longest. Also count random plans whose outcome is 'max_waves' or 'wave_timeout' (they never finished).

4. labTypes.ts: add an optional field extras to LabCellResult holding these numbers. labRunner.ts: call computeTargetCellExtras for each target cell right after buildLabCell, with that cell's seed, and attach the result. Do not call it for the 12 non-target cells or for suggestion probes. Count its sim runs in the progress bar (about 160 per target cell).

5. In formatLabResultsPlainText, after each level's four target detail lines, add one block per target cell, exactly in this form (numbers are examples):
  Normal checks (Robot v2, 20 fresh rolls):
    Best plan 95W / 63A (on Lab rolls 100W / 89A), 6 towers, break-even health 1.21x
    Good first try (90th pct random plan) 95W / 66A, 6 towers
    Best plan Anchor lost per wave: 0 0 0 1.2 0 3.5 4.0 | lost rolls: none
    Kill share 54% | unspent crystals at the end: best 1486, good first try 1167
    Random plans that won: 7.9 waves on average, 12 longest | never finished: 0 of 200
   Round Anchor lost per wave to 1 decimal and print 0 as "0". For lost rolls write each wave and count, for example "Final x20" or "4 x2, Final x1".

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-80: Lab robot v2 stamp; fresh-roll best plan, good first try, break-even health, Anchor per wave, kill share, unspent crystals, waves to finish (report lines only)." In BUILD.md Mr. Scott's decisions add: "Lab robot fix plan step 2 (Dec 4, S-80 and S-81): new Lab measures are report lines only until Claude's one retune pass (step 7)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Builder Mode, Balance Lab, run Skyreach Bridge only, press Copy results: the second line says "Robot version: v2 (S-80, Dec 4 2026)", and each difficulty has a "checks" block of five lines.
3. Sync after S-81 (one sync for the batch).

CLAUDE TESTS AFTER:
- Every old number in the copied results matches the pre-S-80 build (b046104) at seed 101 for W1-L1, W3-L3 and one World 2 level, character for character apart from the new lines.
- The new numbers match Claude's scratch prototype (`tools/studio-tests/proto_step2.ts`) for the same cells.
- Full Lab run time grows by no more than about 15%.

---

## S-81: Lab error bars, extra seeds near a band edge, random plans win in every cell, tap reader rows, and the screen (robot fix plan step 2, part 2)

Status: tested (Test 46, Studio cb9f99c)
Goes with: docs/BOT-FIX-PLAN.md step 2 (ideas 12, 39, 41); docs/FABLE-RECOMMENDATIONS.md R5, R7

Why: One Lab seed is good to about 5 to 7 points on "random plans win" (Fable, 24 seeds), and the Expert green band is only 4 points either way, so one run cannot place an Expert cell. Mr. Scott often tests with every word right on the first try, a 100% reader; the Lab already runs that reader in its "Starts at 100%" column but does not print random plans win there. Tap readers earn less per word than speakers, and the Lab never shows them. The new lines from S-80 also need to be readable on the Lab screen.

PASTE INTO AI STUDIO:

```
Task S-81: add error bars and automatic extra seeds to "random plans win", show random plans win in every cell, add optional tap reader rows, and show the S-80 checks on the Lab screen. Lab only. Do only this task. No game change. S-80 must be built first.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/balance/labExtras.ts, src/balance/labWorker.ts (pass the new option), src/components/BalanceLabScreen.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts, src/balance/sim.ts, the game engine, every level, defender and creature number, the robot's planning and search, the suggestion probes, words, speech, audio, save data, and how Lab Anchor (the W / A numbers) and its ramp grade are worked out.

1. Raise LAB_ROBOT_VERSION to 'v2.1 (S-81, Dec 4 2026)'.

2. Error bar on random plans win, target cells only. With p = random plans win as a fraction and n = number of random plans counted (200 per seed), the error bar is 2 x the square root of (p x (1 - p) / n), in points, rounded to a whole number, with a smallest value of 1. Print it as "any 24% +-6".

3. Extra seeds near a band edge, target cells only. After a target cell finishes, find the edges of its green band for random plans win (target minus greenTolerance and target plus greenTolerance, from ANY_PLAN_WIN_TARGETS). If either edge lies inside the error bar (from p - bar to p + bar), run the robot again for this cell with 3 more Lab seeds: the same cell seed rule with the base seed plus 1000, 2000 and 3000. Count random plans win over all 4 runs together (800 plans) and work out a new error bar. If an edge is still inside it, add 4 more seeds (base plus 4000 to 7000), so 8 in all, and stop there. Only random plans win, its error bar and its any-plan grade use the pooled number. Lab Anchor, W, the ramp grade, the S-80 checks and the suggestions still come from the first seed only. Print the seed count after the bar when more than 1 seed was used: "any 22% +-3 (4 seeds)".

4. Random plans win in every cell. Non-target cells print it too, with no grade and no error bar: "100W / 96A any 88%". This shows the fluent reader (the Starts at 100% column) for Normal and Hard, which is how Mr. Scott often tests.

5. Tap reader rows (optional). Add a checkbox to the Lab controls, off by default: "Extra rows: tap reader (slower)". When on, each level runs its four target cells again with readMode 'tap' (tap-only pay for every word) and prints one more row under the grid, in this form:
   Tap     Easy any 85% +-5 | Normal any 51% +-7 | Hard any 38% +-7 | Expert any 12% +-5
   Tap rows use the same cell seeds as the speak rows, no extra seeds, no grades, no suggestions. bot.ts already accepts readMode.

6. Lab screen. Under each level's grid, show the S-80 checks block for each difficulty in a small monospace box that can be opened and closed, closed by default, titled "Checks (Robot v2.1)". Show the robot version in the Lab header next to "Builder Mode only". At 1366 x 768 and 1093 x 614 nothing may run off the screen; long lines wrap.

7. In BUILD.md add: "Lab random plans win carries an error bar; the Lab adds seeds (up to 8) when a band edge is inside it (S-81)."

8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-81: Lab error bars, extra seeds near band edges, random plans win in every cell, optional tap rows, checks on the Lab screen."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Balance Lab, Skyreach Bridge: the header shows the robot version; target cells show "any NN% +-N"; the 100% column shows "any NN%"; opening "Checks (Robot v2.1)" shows five lines per difficulty. Mr. Scott says whether he can read it.
3. Tick "Extra rows: tap reader", run Skyreach Bridge again: a Tap row appears under the grid.
4. Sync now (end of batch).

CLAUDE TESTS AFTER:
- Lab Anchor, W, ramp grades and suggestions match S-80 at seed 101; pooled random plans win matches Claude's own 4 or 8 seed runs (`diag2.ts`).
- Error bar math checked by hand on three cells.
- Tap row numbers match `proto_step2.ts LEVEL DIFF 101 ACC tap` style runs.
- Screen at 1366 x 768 and 1093 x 614.

---

## S-79: Rail Turrets limited to 3 on the field (replaces S-76)

Status: tested (Test 45, Studio b046104)
Goes with: docs/BOT-FIX-PLAN.md step 1; docs/FABLE-CHECK.md R1 (Mr. Scott Dec 4: drop S-76, limit Rails to 3)

Why: Every winning robot plan leans on 3 to 5 Piercing Rails, and six Rails alone win Skyreach Bridge Expert. Fable and Claude both found that a field limit of 3 ends the Rail wall with one number, using a rule students already know from Golems and Spike Pits. S-76 weakened the shot and raised the price, but once health was lowered to fix it the best plans held 4 Rails again. The game and the Lab robot read the same limit list, so they stay in step. Lab (Skyreach Bridge Expert, health 0.35, seeds 101 and 202): random plans win 22% (today 24%), best plan 100% wins, 100% Anchor. Level health does not change here; every level is retuned once after the robot is fixed (BOT-FIX-PLAN step 7).

PASTE INTO AI STUDIO:

```
Task S-79: limit Rail Turrets to 3 on the field at a time, the same way Stone Golems and Spike Pits are limited to 2. Do only this task. S-76 (the Rail trial) is cancelled: do not build any part of it.

Files to change: src/balance/sim.ts (DEFENDER_FIELD_LIMITS only), src/game/CanvasBattleEngine.ts (getDefenderLimitToast only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts (it already reads DEFENDER_FIELD_LIMITS through canAddDefenderType), every number in DEFENDERS.rail (cost, upgrade costs, damage, range, rate, pierceCount, armorPierce, armorShred), the Golem and Spike Pit limits, every other defender and creature, every level's waves and balance numbers, Rail card text in level1.ts and ellSpanish.ts, words, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In src/balance/sim.ts, change DEFENDER_FIELD_LIMITS to:
   golem: 2,
   spike: 2,
   rail: 3,
   Nothing else in sim.ts changes.
2. In CanvasBattleEngine.ts getDefenderLimitToast, add a line for the Rail next to the Golem and Spike Pit lines:
   if (type === 'rail') {
     return 'You can have 3 Rail Turrets at a time. Sell one to move it.';
   }
   The engine already blocks the build and shows this toast when the limit is reached. Do not add any other new rule.
3. Selling a Rail Turret frees its spot, so a new one can be built right after (same as Golems today).
4. In BUILD.md, change the line "At most 2 Golems and 2 Spike Pits; no trail defenders in the first quarter of the trail. (Nov 28)" to:
   "At most 2 Golems, 2 Spike Pits and 3 Rail Turrets; no trail defenders in the first quarter of the trail. (Nov 28; Rail limit Dec 4, S-79)"
   In Mr. Scott's decisions, add: "Rail Turret field limit 3 (Mr. Scott, Dec 4, S-79): replaces the S-76 Rail trial, which is cancelled. Game and Balance Lab share DEFENDER_FIELD_LIMITS. Level health is not changed here; Claude retunes every level once after the Lab robot is fixed."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-79: Rail Turrets limited to 3 on the field (S-76 cancelled)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge Expert: the 4th Rail Turret will not build, and the toast reads "You can have 3 Rail Turrets at a time. Sell one to move it."
3. Sell a Rail, and a new one builds.
4. Golems and Spike Pits still stop at 2.
5. Mr. Scott and his son play Skyreach Bridge Expert and say how it feels.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only the four files; rail_stack.ts PLANS=wall6 refuses the 4th Rail and logs "Field limit reached for rail (max 3)"; diag2.ts W3-L3 Expert 0.35, seeds 101 and 202, random plans near 22% (FABLE-CHECK.md); allcells.ts W2-L2 to W3-L3 before and after, saved for the step 7 retune (about 7 cells may move 10 points or more, expected).

---

## S-78: Fire Foam Tower becomes the Rift Crystal Launcher (same numbers, new look)

Status: tested (Test 45; replaces S-74 and S-75)
Goes with: Mr. Scott Dec 3: the foam coat looked like a hat; he chose the Rift Crystal Launcher

Why: The foam idea is not reading well on screen. Mr. Scott chose a new tower theme with the same job: shards grow rift crystals on a creature's legs and back, weighing it down after it walks away (the foam slow), Ember Crystals glow red-hot and burn (Wildfire), and Crystal Bloom bursts over a crowd (Mega Splatter). Every number and rule stays, and the code name 'foam' stays, so the Balance Lab does not change. One small rule from S-75 comes along: the burn starts 2 seconds after the crystals grow; Claude's Lab check showed no change on Skyreach Bridge.

PASTE INTO AI STUDIO:

```
Task S-78: turn the Fire Foam Tower into the Rift Crystal Launcher. Same numbers and rules, new name, art and effects. Do only this task. If S-74, S-75 or S-74b were built, their foam coat, cap, blobs, drips, puddles, falling drops, foam splats and foam flames are all replaced by this task.

Files to change: src/data/level1.ts (DEFENDERS.foam text only), src/data/ellSpanish.ts (foam entry), src/data/intel.ts (three foam lines), src/game/CanvasBattleEngine.ts (foam projectile look, hit effects, the creature effect in drawCreatureSprite, ground decals, the foamAge burn start), src/balance/sim.ts (the foamAge burn start only), src/game/sprites.ts (new sprite path), one new sprite in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: the code name 'foam' and every field name (foamTimer, foamSlow, foamBurnDps, foamAge), every number in DEFENDERS.foam (cost, upgrade costs, damage, range, rate, splash, maxHits, foam length, slow, burnDps), ground creatures only, src/balance/bot.ts, every other defender and creature, waves and balance, words lists, speech, the tutorial, the victory finish, save data.

1. Names and text (level1.ts):
   - name "Rift Crystal Launcher", shortName "Crystal".
   - desc: "Fires rift shards that grow crystals on creatures and weigh them down, even after they walk away. Ground creatures only."
   - Specialty a name "Ember Crystals", desc: "The crystals glow red-hot 2 seconds after they grow. Burning creatures take damage, and fire stops healing."
   - Specialty b name "Crystal Bloom", desc: "One huge shard bursts into crystals across a whole crowd."
2. Spanish (ellSpanish.ts, foam entry): nameEs "Lanzador de Cristales de la Grieta", descEs "Dispara fragmentos de la grieta que hacen crecer cristales sobre las criaturas y las frenan aunque se alejen. Solo criaturas de tierra." Specialty a "Cristales Ardientes", "Los cristales se ponen al rojo vivo 2 segundos después de crecer. Las criaturas en llamas reciben daño, y el fuego detiene la curación." Specialty b "Floración de Cristal", "Un fragmento enorme estalla en cristales sobre todo un grupo."
3. Intel cards (intel.ts), change only these lines:
   - rimehound beats: "Rift crystals still slow them down. A Golem can block the pack, and a Tesla Spire can zap the whole group." esBeats: "Los cristales de la grieta sí los frenan. Un Golem puede bloquear al grupo, y una Tesla Spire puede electrocutar a todos."
   - wyvern does: "The Spire Wyvern flies over the bridges, so crystals, spikes and Golems cannot touch it. Its scales block some damage." esDoes: "El Spire Wyvern vuela sobre los puentes, así que los cristales, los pinchos y los Golems no lo tocan. Sus escamas bloquean algo de daño."
   - wyvern beats: "Archers, Tesla Spires and Rail Turrets can hit it in the air, so mix them in with your crystals." esBeats: "Los Archers, las Tesla Spires y las Rail Turrets pueden darle en el aire, así que combínalos con tus cristales."
   Every word on these cards must play in Leda's voice when tapped. Record any missing word (for example "crystals", "rift") in Leda's voice and run npm run check:audio (0 problem clips).
4. Burn start (engine AND sim.ts, exactly the same): add foamAge to each creature if it is not there yet. It counts up while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0; a new hit refreshes foamTimer but does not reset foamAge. The Ember Crystals burn (burnDps per second, damage type 'fire') applies only while foamTimer is above 0 and foamAge is 2.0 or more. The shard's own hit stays damage type 'fire' for Ember Crystals, so a Crag Troll stops healing as soon as it is hit.
5. The shot: a spinning violet shard (core '#a78bfa', bright edge '#e0e7ff', cyan glow '#67e8f9') with a short sparkle trail, in place of the foam glob. Crystal Bloom's shard is twice as big.
6. Crystals on a creature (drawCreatureSprite, while foamTimer is above 0). Delete every foam drawing first. Then:
   a. Pick spots on the creature: when a creature type's sprite is first drawn, find solid pixels on the sprite and cache 6 spots in the lower 60% of the body (legs, belly, back). Spots must sit on the body.
   b. At each spot draw a cluster of 2 to 3 crystal spikes: long six-sided points 0.12 to 0.22 x drawH tall, leaning outward and up, fill '#8b5cf6' to '#c4b5fd' (lighter tip), thin '#e0e7ff' edge line and one white facet line. Draw them inside the same transform as the sprite so they flip, bob and tilt with the creature.
   c. They grow in: size goes from 0 to full over the first 0.3 seconds of foamAge.
   d. A soft violet glow on the ground under the creature, alpha 0.35.
   e. When foamTimer reaches 0 the crystals shatter: 8 small violet shard particles fall and fade.
   f. Ember Crystals: before foamAge 2.0 the crystals show a faint orange glow at the base. At 2.0 they flare: spawnExplosion at the creature's middle, size 36, 'fire', shake 0, plus a quick orange ring. From then on the crystals are red-hot (fill '#f97316' to '#fde047' tip), with small flames licking off the tips and embers rising.
   g. Reduced Motion and Focus Mode: show the crystals at full size and the red-hot color; no grow-in, shatter, flames flicker or embers.
7. Ground: where a shard lands, a small ring of crystal spikes pokes out of the ground and fades over 2 seconds (at most 18 at a time, drawn under creatures, skipped in Focus Mode). Crystal Bloom: on landing, a burst of crystals across the full splash radius, screen shake 3, sound.sfx('cannon', 80), and a small shard flies from the landing point to each creature it coats over 0.25 seconds (look only; the rules still apply at landing). Skip the flying shards in Reduced Motion.
8. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a stone and brass launcher on a short tower, with a large glowing violet rift crystal in a cradle on top and a few loose shards. Under 120 KB. Point sprites.ts foam at it and remove the old Fire Foam sprite file.
9. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam Tower is now the Rift Crystal Launcher (Mr. Scott, Dec 3, S-78): same code name 'foam' and the same numbers; crystals grow on ground creatures and weigh them down; Ember Crystals burn 2 seconds after the crystals grow; Crystal Bloom covers a crowd. S-74 and S-75 are replaced."
10. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-78: Rift Crystal Launcher replaces the Fire Foam Tower look (numbers unchanged)."
11. This task adds art and audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass; npm run check:audio shows 0 problem clips.
2. Skyreach Bridge Loadout shows "Rift Crystal Launcher" with the new crystal tower picture; English and Spanish names and descriptions match.
3. Creatures hit grow violet crystals on their legs and back (no hat), stay slow for a couple of seconds, then the crystals shatter.
4. Ember Crystals: crystals glow, then about 2 seconds later flare red-hot and burn. A Crag Troll stops healing right away.
5. Crystal Bloom: one big shard bursts into crystals across a crowd.
6. Rime Hound and Spire Wyvern intel cards say crystals, and tapped words play in Leda's voice.
7. Synced to GitHub right away.

CLAUDE TESTS AFTER: diff keeps every DEFENDERS.foam number; engine and sim foamAge burn start match; Lab W3-L3 rows match Test 43 and docs/balance-sweeps/2026-12-03-rail-foam.md; s69_71.py foam checks still pass (fliers, maxHits, timer, lingering slow, troll regen, 12 of 15); screenshots of crystals on a Brute, Wisp, Rime Hound and Crag Troll at both sizes, normal and Reduced Motion; s71_intel.py taps every card word; sprite size and keying.

---

## S-77: Playtest buttons: 1st try, 2nd try, 2 misses (one word per press)

Status: tested (Test 45)
Goes with: Mr. Scott request Dec 3

Why: The Teacher Mode playtest row has four whole-round buttons (Wave 3s, Fluent, Steady, Guided) that use their own made-up pay math. Mr. Scott wants three buttons that each play one word the way a real student would: right the first time, right on the second try, or missed twice. Running them through the real word code means crystals, the Mega Forge streak, Rift Locks and the wave count all behave exactly as in a real read. The Balance Lab robot has its own reading model and does not use these buttons.

PASTE INTO AI STUDIO:

```
Task S-77: replace the four Teacher Mode playtest buttons in the Rune Forge (Wave 3s, Fluent, Steady, Guided) with three buttons that each play one word. Do only this task.

Files to change: src/components/RuneForgePanel.tsx (the "Playtest Economy Simulator" block and the code behind it), src/App.tsx only to remove what becomes unused, BUILD.md, docs/SESSION-LOG.md.
Leave alone: FORGE_CONFIG numbers, completeForge's pay rules, speech checking, voice fits and saved mic tries, the rule card, Voice Check, Rift Lock rules, the wave count rule (words read during a wave count toward the next wave), the Balance Lab (src/balance), save data, the tutorial, Spanish supports. Student screens must not change: the row stays Teacher Mode only.

1. In the Teacher Mode playtest block, show three buttons in one row (grid-cols-3) instead of four:
   - "1st try" (green): the word on screen is read right on the first try.
   - "2nd try" (blue): the word is missed once, then read right on the second try.
   - "2 misses" (amber): the word is missed twice and shown to the student.
   Header text: "Playtest · one word per press". Keep "Won't launch wave".
2. Each press plays exactly one word, the word on screen, through the same code a real read uses (completeForge), set up as if it really happened:
   - 1st try: tries 0, no help, not revealed.
   - 2nd try: tries 1, no help, not revealed.
   - 2 misses: tries 2, revealed.
   Use mode 'speak' when the student is in speak mode (Say It), otherwise 'tap'. So pay, the Mega Forge streak (only first tries build it; anything else resets it), Expert's half pay on a second try, the shown word going back into the practice queue, Rift Lock progress, the words-until-wave count, the results screen stats and the recent list all match a real read. Then move to the next word the same way a real read does.
3. A simulated miss applies the same Rift Lock effect as a real miss (a miss may lower a lock count). It must NOT open the rule card, Voice Check or Listen and Pick, must not start the mic, overheat the forge, play word audio, or change voice fits or saved mic tries.
4. Under each button show the crystals that press would pay for the word on screen right now, from the same payout logic (for example 1st try 18 for a spoken real word, 25 for a rune; 2nd try 6 on Expert, otherwise 4 for a real word; 2 misses 3). Tooltip on each: "Play this word as [1st try / 2nd try / 2 misses]: +N crystals".
5. Remove the old round simulator if nothing else uses it: computeSimRound, SimProfileId, SimRoundResult, simPreviews, estimateAverageWaveSeconds, onSimulateRound and handleSimulateRound in App.tsx. If Basic Training placement code still needs any of it, leave that part and say so in the log.
6. In BUILD.md, Mr. Scott's decisions, add: "Teacher Mode playtest row (S-77, Mr. Scott, Dec 3): three one-word buttons, 1st try, 2nd try and 2 misses, run through the real word code. They replace Wave 3s, Fluent, Steady and Guided."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-77: playtest row is now 1st try, 2nd try, 2 misses (one word per press)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Teacher Mode, the playtest row shows three buttons with crystal numbers under them. With Teacher Mode off, students see no playtest row.
3. 1st try pays full and fills a Mega Forge pip; 8 in a row fires a Mega Forge.
4. 2nd try pays less (half on Expert) and resets the Mega Forge pips.
5. 2 misses pays 3, no rule card or Voice Check pops up, and the word comes back later.
6. Each press moves to the next word and counts toward the next wave.

CLAUDE TESTS AFTER: diff touches only the listed files; headless in Teacher Mode on W1-L1 and W3-L3 (Normal and Expert): each button's pay against FORGE_CONFIG, streak and Mega Forge, lock counts, words until wave, practice queue, no modal, no mic; Teacher Mode off shows no row; lint and build.

---

## S-74: Fire Foam coats creatures (look only)

Status: cancelled (replaced by S-78; the coat read as a hat, Mr. Scott Dec 3)
Goes with: Mr. Scott playtest Dec 3 (foam looks like "a flashlight"); STUDIO-TESTS problem 1 of Test 44

Why: Today a foamed creature shows four small dots at a fixed spot, the same size on a wisp and a brute, so it reads as a light, not foam. Mr. Scott wants foam that visibly coats the creature, like the glue in Bloons. This prompt changes only how foam looks. No numbers change, so the Balance Lab stays the same.

PASTE INTO AI STUDIO:

```
Task S-74: make Fire Foam visibly coat the creatures it hits, and leave foam splats on the ground. Look only. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts (drawCreatureSprite foam drawing, the foam projectile hit, a new foamSplats list drawn like craters), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every number in DEFENDERS.foam, how foam slows and burns, src/balance/sim.ts, src/balance/bot.ts, every other defender and creature, waves and balance, words, speech, audio, the tutorial, the victory finish, save data.

1. In drawCreatureSprite, delete the block that starts "Sticky white foam blobs while foamed" (the four small blobs and small flames). Replace it with a foam coat drawn while cr.foamTimer is above 0. Everything below is sized from the creature's drawW and drawH, so a Brute gets a big coat and a Wisp a small one. Let coat = Math.min(1, cr.foamTimer / 1.0), so the coat fades out over its last second.
   a. Foam skin: for each creature sprite, build once and cache (a Map keyed by creature type) a cream copy of the sprite: an offscreen canvas the size of sprite.canvas, draw the sprite, then globalCompositeOperation 'source-in' and fill '#fff3dc'. Draw this copy inside the same transform as the sprite (right after the sprite's drawImage, before its ctx.restore), same rectangle, at globalAlpha 0.62 x coat. It must flip, bob and tilt with the creature.
   b. Goo cap: over the top 45% of the body, a lumpy cream cap made of 6 overlapping circles spread across 0.85 x drawW, each radius 0.16 to 0.22 x drawW. Fill '#fff7ed', outline '#fdba74' 2 px, alpha coat.
   c. Drips: 3 rounded drips hang from the lower edge of the cap, each 0.06 x drawW wide. Add a visual-only number to CreatureRuntime, foamAge: it counts up every frame while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0. Each drip's length grows from 0.08 x drawH to 0.22 x drawH over the first 1.5 seconds of foamAge.
   d. Two small white shine arcs on the cap.
   e. Foam puddle: a cream ellipse under the creature's feet (drawn with the shadow, before the sprite), width 1.8 x the shadow radius, alpha 0.45 x coat.
   f. Falling drops: every 0.35 seconds while foamed, one cream drop falls from the cap to the creature's feet (reuse pushParticle).
   g. Reduced Motion and Focus Mode: draw the skin, cap, drips (at full length, still) and puddle. Skip the falling drops.
   h. Wildfire Foam keeps its current small flames for now, drawn on top of the cap (S-75 replaces them).
2. Foam splats on the ground: add a foamSplats list that works like craters (at most 18, oldest removed first, drawn on the ground layer where craters are drawn, under creatures, skipped in Focus Mode like craters). When a foam glob lands, add one splat at the landing point: an irregular blob of 7 lobes, radius 0.55 x the glob's splash radius, fill '#fff7ed' at alpha 0.75 with an orange rim '#fb923c' 2 px, life 2.5 seconds, fading over the last 1 second.
3. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam look (S-74): foam coats the creature (cream skin over the sprite, goo cap, drips, puddle) and leaves splats on the ground. Look only; numbers unchanged."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-74: Fire Foam visibly coats creatures and splats the ground (look only)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Skyreach Bridge, a creature hit by foam looks covered in cream goo with drips, not a few dots. A big creature gets a big coat.
3. The coat fades away about a second before the slow ends.
4. Each glob leaves a splat on the road that fades in a couple of seconds.
5. With Reduced Motion on, the coat still shows, without falling drops.

CLAUDE TESTS AFTER: diff touches only CanvasBattleEngine.ts, BUILD.md and the log; no change to sim.ts, bot.ts or DEFENDERS; screenshots of a foamed Brute, Wisp, Rime Hound and Crag Troll at both sizes, normal and Reduced Motion; frame rate with 20 foamed creatures; Lab W3-L3 rows identical.

---

## S-75: Mega Splatter splats, Wildfire bursts into flame after 2 seconds

Status: cancelled (folded into S-78)
Goes with: Mr. Scott playtest Dec 3 (no visible splatter; Wildfire "pretty bleh")

Why: Mega Splatter should look like one huge glob bursting over a crowd. Wildfire Foam should look like foam that catches fire: coat first, then flames burst out. That is a small rule change for Wildfire: the burn starts 2 seconds after a creature is first coated, instead of right away. Claude ran this in the Lab on Skyreach Bridge Normal and Hard: every number matched today's (the robot rarely picks Wildfire), so no balance change is needed.

PASTE INTO AI STUDIO:

```
Task S-75: give Mega Splatter a big splat and make Wildfire Foam burst into flame 2 seconds after it coats a creature. Do only this task. S-74 must be done first.

Files to change: src/game/CanvasBattleEngine.ts (foam projectile drawing and hit, the foam timer, drawCreatureSprite foam drawing), src/balance/sim.ts (the Wildfire burn start only), src/data/level1.ts (Wildfire desc only), src/data/ellSpanish.ts (Wildfire Spanish desc only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every number in DEFENDERS.foam, the slow, maxHits, foam length, Mega Splatter's rules, src/balance/bot.ts, every other defender and creature, waves and balance, words, speech, audio clips, the tutorial, the victory finish, save data.

1. Mega Splatter (foam specialty b), look only:
   a. Its flying glob is twice the size of the normal glob (core 16 px, glow 40 px) and wobbles as it flies.
   b. On landing: one big splat on the ground (the S-74 foamSplats list) with radius equal to the full splash radius and 12 lobes, plus 8 thin streaks flung outward from the center. Screen shake 3. Play sound.sfx('cannon', 80).
   c. For each creature it coats, a foam droplet flies in a short arc from the landing point to that creature over 0.25 seconds. The foam rules still apply at the moment of landing, as now; the droplets are only the look. Skip the droplets in Reduced Motion.
2. Wildfire Foam (foam specialty a), rule change in BOTH the engine and sim.ts, exactly the same:
   a. Use foamAge (S-74) in sim.ts too: it counts up while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0. A new foam hit refreshes foamTimer but does not reset foamAge.
   b. The burn (burnDps damage each second) applies only while foamTimer is above 0 AND foamAge is 2.0 seconds or more. burnDps stays 10.
   c. The glob's own hit stays damage type 'fire', so a Crag Troll still stops healing as soon as it is hit. Do not change that.
3. Wildfire look in drawCreatureSprite:
   a. Before it lights (foamAge under 2.0): the normal cream coat from S-74 with a faint orange glow and 2 thin smoke wisps rising, so the student sees it is about to catch.
   b. The moment it lights (foamAge crosses 2.0): a flame burst on the creature, spawnExplosion at the middle of its body, size 40, 'fire', shake 0, plus a quick orange ring.
   c. While burning: the coat turns dark orange (draw the S-74 skin again tinted '#c2410c' at alpha 0.5), 4 to 5 flames rise from the cap, each 0.35 to 0.6 x drawH tall, flickering, with embers rising. This replaces the small flames from S-70.
   d. Reduced Motion: still show the tint and still flames, no flicker, embers or smoke.
4. New Wildfire text. level1.ts desc: "The foam bursts into flame 2 seconds after it lands. Burning creatures take damage, and fire stops healing." ellSpanish.ts: "La espuma estalla en llamas 2 segundos después de caer. Las criaturas en llamas reciben daño, y el fuego detiene la curación."
5. In BUILD.md, Mr. Scott's decisions, add: "Wildfire Foam (S-75): foam bursts into flame 2 seconds after it first coats a creature; the burn waits for that, the glob's own hit still stops Regen at once. Mega Splatter shows one big splat with droplets flying to each coated creature. Claude's Lab check: no balance change."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-75: Mega Splatter splat; Wildfire Foam bursts into flame after 2 seconds."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Mega Splatter: one huge glob, a big splat on the road, foam droplets flying onto the crowd.
3. Wildfire Foam: creatures look coated and smoking, then about 2 seconds later burst into flames and keep burning while coated.
4. A Crag Troll hit by Wildfire stops showing green healing sparks right away.
5. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: engine and sim foamAge and burn start match line for line; s69_71.py Wildfire timeline (no burn damage before 2.0 s, burn after; troll regen stops at hit); Mega Splatter still coats 12 of 15; Lab W3-L3 rows match docs/balance-sweeps/2026-12-03-rail-foam.md; screenshots before and after ignition.

---

## S-76: Rail Turret trial on Skyreach Bridge Expert (pierce weakens, each extra Rail costs more)

Status: cancelled (replaced by S-79, Rail field limit 3; Mr. Scott Dec 4)
Goes with: Mr. Scott playtest Dec 3 (Rail stack "massacres everything" on Expert); docs/balance-sweeps/2026-12-03-rail-foam.md

Why: Claude tested a Rail wall on the Lab robot before changing anything. With today's numbers, six Piercing Rails and nothing else win Skyreach Bridge Expert every time. The piercing is the whole trick: with no pierce, the same wall loses by Wave 4. A higher price alone does not stop it (even 80 more per Rail, the wall still wins every time). Both ideas together do. This is a trial on Skyreach Bridge Expert only, because the whole game leans on the Piercing Rail: making the change everywhere dropped every Expert level with Rails far below target, and World 3 Level 1 Expert became unwinnable. If it feels right, Claude retunes it for every Expert level later.

Lab results (8 rolls, Expert): today, Rail wall wins 100% keeping 63% of the Anchor; best plan 100% wins, 100% Anchor; random plans 26%. With this prompt (health 0.34): Rail wall wins 88% but keeps only 25% of the Anchor; best plan (3 to 4 Rails mixed with other towers) wins 100% keeping 72% (the Expert reference is 100% and 78%); random plans 1%.

PASTE INTO AI STUDIO:

```
Task S-76: on World 3 Level 3 (Skyreach Bridge) Expert only, make Piercing Rail hits weaken as they pass through creatures and make each extra Rail Turret cost more. Do only this task.

Files to change: src/data/level1.ts (LevelConfig, W3_LEVEL3, a new helper), src/game/CanvasBattleEngine.ts (Rail firing, building, the snapshot), src/App.tsx (bottom bar and Loadout prices), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), BUILD.md, docs/SESSION-LOG.md.
Leave alone: DEFENDERS.rail numbers, every other level and difficulty (they must play exactly as now), every other defender and creature, W3_LEVEL3 waves and its easy, normal and hard balance, words, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In LevelConfig add an optional setting:
   railRules?: Partial<Record<DifficultyId, { pierceFalloff: number; extraCostPerRail: number }>>;
   In W3_LEVEL3 add: railRules: { expert: { pierceFalloff: 0.6, extraCostPerRail: 50 } },
   and change W3_LEVEL3 balance expert from 0.35 to 0.34. Easy, normal and hard stay 0.34, 0.49, 0.31.
2. Add a helper in level1.ts, used by the engine, sim.ts and bot.ts:
   getDefenderBuildCost(level, difficulty, type, railsOnField) returns DEFENDERS[type].cost, except for 'rail' when level.railRules?.[difficulty] exists: DEFENDERS.rail.cost + extraCostPerRail x railsOnField (railsOnField = Rail Turrets already on the field). So on Skyreach Bridge Expert the first Rail costs 135, the second 185, the third 235. Selling a Rail lowers the next price again.
3. Building (engine): every place that checks or charges cfg.cost for a build uses the helper. The extra cost goes into def.spent, so selling refunds 70% of what was paid. The build toast reads: "Rail Turret (185 crystals). On Expert here, each extra Rail costs 50 more." Upgrade and specialty prices do not change.
4. Prices on screen: add the current build price for each defender to the battle snapshot, and have the bottom bar and the Loadout in App.tsx show that price (and use it for the can-afford check) instead of def.cost.
5. Pierce (engine and sim.ts, the same): in Rail firing, today the first creature takes full damage and every creature after it takes 85%. When level.railRules?.[difficulty] exists, creature number k after the first (k = 1, 2, 3) takes Math.round(baseDmg x pierceFalloff^k): Piercing Rail 62, then 37, 22, 13. Without railRules, keep 85% exactly as now. Look: the hit flash on each later creature is smaller by the same factor, so the student can see the shot weakening.
6. Balance Lab: sim.ts charges builds with the helper. bot.ts uses the helper wherever it estimates what a plan can afford, counting Rails already planned.
7. In BUILD.md, Mr. Scott's decisions, add: "Rail trial (S-76, Claude, Dec 3): on Skyreach Bridge Expert only, Piercing Rail hits weaken 40% per creature (62, 37, 22, 13) and each extra Rail Turret costs 50 more crystals. Expert balance 0.34. Lab (8 rolls): Rail wall wins 88% keeping 25% Anchor; best plan 100% wins, 72% Anchor; random plans 1%. Mr. Scott and his son judge it by playing. Do not spread it to other levels without Claude."
8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-76: Rail trial on Skyreach Bridge Expert (pierce weakens, each extra Rail costs 50 more)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge Expert: the Rail button shows 135, then 185 after one Rail is placed, 235 after two. Selling one brings the price back down.
3. Skyreach Bridge Normal, and Stonewatch Pass Expert: Rail always shows 135.
4. A Piercing Rail shot shows smaller hit flashes on the creatures behind the first.
5. Balance Lab, seed 101: only the Skyreach Bridge Expert row changes; every other row matches its last run.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only the listed files; allcells.ts on every level (all rows except W3-L3 Expert identical to Test 43); diag2.ts W3-L3 Expert 0.34 over 8 rolls matches docs/balance-sweeps/2026-12-03-rail-foam.md; rail_stack.ts wall plans in the real build; headless price check on the bottom bar and Loadout at both sizes, Spanish on and off; Mr. Scott and his son play Expert.

---

## S-73: Skyreach Bridge gets its own waves and balance (Rime Hounds and Spire Wyverns join the fight)

Status: tested (Test 43, passed)
Goes with: CHECKLIST W3-L3; Test 42; docs/balance-sweeps/2026-12-03-w3l3-s73.md

Why: Skyreach Bridge still borrows the Stonewatch Pass waves, so the new creatures never appear. This list follows the wave design rules: a lone Rime Hound scouts Wave 1, a lone Spire Wyvern scouts Wave 2, small hound packs from Wave 2 on, weight in Waves 5 and 6, and a Rime Hound rush closes Wave 7. Cinder Imps and Splitters are out (the hounds are this level's fast creature). Claude tested it on the Lab robot over 8 rolls with S-72 in place; all four difficulties land on target.

PASTE INTO AI STUDIO:

```
Task S-73: give World 3 Level 3 (Skyreach Bridge) its own waves and balance numbers. Do only this task. S-72 must be done first.

Files to change: src/data/level1.ts (W3_LEVEL3 only: waves and balance), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL2 and every other level, W3_LEVEL3 words, runes, map, defenders, startCrystals (stays 520), countScale (stays normal 0.77), every creature and defender, the Balance Lab code, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In W3_LEVEL3, set its own balance (instead of the one copied from W3_LEVEL2):
   balance: { easy: 0.34, normal: 0.49, hard: 0.31, expert: 0.35 },
2. In W3_LEVEL3, set its own waves (instead of the ones copied from W3_LEVEL2). No wavesByDifficulty. Exactly:
   waves: [
     { hp: 1.12, groups: [ { type: 'shieldbearer', count: 4, gap: 2.7 }, { type: 'galewraith', count: 4, gap: 2.1, delay: 3.5 }, { type: 'rimehound', count: 1, gap: 1, delay: 9 } ] },
     { hp: 1.3, groups: [ { type: 'galewraith', count: 6, gap: 1.75 }, { type: 'shrieker', count: 3, gap: 1.85, delay: 3 }, { type: 'shieldbearer', count: 4, gap: 2.4, delay: 6.5 }, { type: 'wyvern', count: 1, gap: 1, delay: 10 }, { type: 'rimehound', count: 4, gap: 0.8, delay: 13 } ] },
     { hp: 1.5, groups: [ { type: 'galewraith', count: 7, gap: 1.5 }, { type: 'weaver', count: 4, gap: 3, delay: 2.5 }, { type: 'wyvern', count: 3, gap: 2.2, delay: 5.5 }, { type: 'cragtroll', count: 2, gap: 3, delay: 8 }, { type: 'rimehound', count: 5, gap: 0.7, delay: 11 } ] },
     { hp: 1.74, groups: [ { type: 'shieldbearer', count: 6, gap: 1.95 }, { type: 'shellback', count: 2, gap: 2.6, delay: 2.5 }, { type: 'galewraith', count: 8, gap: 1.35, delay: 4.5 }, { type: 'wyvern', count: 4, gap: 1.9, delay: 7 }, { type: 'shrieker', count: 4, gap: 1.4, delay: 9 }, { type: 'rimehound', count: 6, gap: 0.6, delay: 12 } ] },
     { hp: 2.0, groups: [ { type: 'galewraith', count: 9, gap: 1.2 }, { type: 'shellback', count: 3, gap: 2.4, delay: 2.2 }, { type: 'cragtroll', count: 3, gap: 2.6, delay: 5 }, { type: 'weaver', count: 4, gap: 2.5, delay: 7.5 }, { type: 'wyvern', count: 5, gap: 1.7, delay: 9.5 }, { type: 'rimehound', count: 8, gap: 0.55, delay: 12 }, { type: 'brute', count: 3, gap: 2.8, delay: 14 } ] },
     { hp: 2.28, groups: [ { type: 'galewraith', count: 10, gap: 1.1 }, { type: 'shieldbearer', count: 7, gap: 1.7, delay: 2 }, { type: 'shellback', count: 4, gap: 2.2, delay: 4.5 }, { type: 'wyvern', count: 6, gap: 1.5, delay: 7 }, { type: 'shrieker', count: 5, gap: 1.2, delay: 9 }, { type: 'cragtroll', count: 3, gap: 2.2, delay: 11.5 }, { type: 'rimehound', count: 10, gap: 0.5, delay: 14.5 } ] },
     { hp: 2.55, groups: [ { type: 'galewraith', count: 10, gap: 1 }, { type: 'shellback', count: 5, gap: 2, delay: 2 }, { type: 'shieldbearer', count: 7, gap: 1.6, delay: 4 }, { type: 'weaver', count: 5, gap: 2.1, delay: 6.5 }, { type: 'wyvern', count: 7, gap: 1.4, delay: 8.5 }, { type: 'brute', count: 4, gap: 2.35, delay: 11 }, { type: 'rimehound', count: 8, gap: 0.7, delay: 20 } ] },
   ],
   W3_LEVEL2 must keep its own waves and balance exactly as they are now.
3. The Intel button in Skyreach Bridge should now list the Rime Hound and the Spire Wyvern (it lists the creatures in the level's waves). Their card text is already in src/data/intel.ts from S-71; do not change it. Every word on both cards must play in Leda's voice when tapped. If a word has no clip, record it in Leda's voice and run npm run check:audio (0 problem clips).
4. In BUILD.md, Mr. Scott's decisions, add: "Skyreach Bridge (W3-L3) has its own waves (S-73): Rime Hound scout in Wave 1, Spire Wyvern scout in Wave 2, hound packs from Wave 2, a Rime Hound rush closes Wave 7; no Cinder Imps or Splitters. Balance easy 0.34, normal 0.49, hard 0.31, expert 0.35 (Claude, Lab robot, 8 rolls). Do not change without Claude."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-73: Skyreach Bridge has its own waves and balance; Rime Hounds and Spire Wyverns in the fight."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge on Normal: one fast icy hound runs alone near the end of Wave 1; one Spire Wyvern flies alone in Wave 2; Stonewatch Pass still plays its own waves (a lone Crag Troll in its Wave 1).
3. A Frost Totem shows "Frostproof!" once when a hound walks through it, and the hound does not slow; Fire Foam slows it.
4. Intel in Skyreach Bridge shows Rime Hound and Spire Wyvern cards, and tapped words play in Leda's voice.
5. Balance Lab, seed 101, Skyreach Bridge row: random plans win about Easy 92, Normal 61, Hard 54, Expert 22 (Hard is a lucky roll, Normal a slightly unlucky one; the 8-roll averages are 91, 65, 46, 26). Every other row matches its last run.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only W3_LEVEL3 waves and balance; W3_LEVEL2 unchanged; allcells.ts on every level (all other rows identical to Test 42); diag2.ts on W3-L3 over 8 rolls matches docs/balance-sweeps/2026-12-03-w3l3-s73.md; headless Wave 1 and 2 scout timing; s71_intel.py taps every word on both new cards; Mr. Scott plays it once on Normal.

---

## S-72: Lab robot: the "fast pack" rule is for frostproof creatures only

Status: tested (Test 43, passed)
Goes with: Test 42 problem 1

Why: S-71 taught the Lab robot to answer fast packs (speed 2.0 or more) with Fire Foam, a Golem or a Tesla Spire. Claude's prompt set that line at speed 2.0, which also catches Wisps, Bats and Cinder Imps. So the robot now builds differently in every World 1 to World 3 level, and its numbers drifted far from the tuned ones (for example World 1 Level 2 Normal: random plans 66% to 52%, best plan 100% to 70%). The game itself did not change; only the robot's measuring did. Claude tried this fix on a copy: all 48 older rows match the old robot exactly again.

PASTE INTO AI STUDIO:

```
Task S-72: in the Balance Lab robot, the fast-pack rule from S-71 applies only to frostproof creatures (the Rime Hound). Do only this task.

Files to change: src/balance/bot.ts only (two lines), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other line of bot.ts, sim.ts, the game engine, every level, creature and defender, words, speech, audio, save data, EXPERT_CEILING.

1. In analyzeWaveThreats in src/balance/bot.ts, change
     if (cfg.speed >= 2.0) {
   to
     if (cfg.speed >= 2.0 && cfg.frostproof) {
2. In getTowerEffectiveness in src/balance/bot.ts, change
     if (cfg.speed >= 2.0 && (type === 'foam' || type === 'golem' || type === 'tesla')) eff *= 1.35;
   to
     if (cfg.speed >= 2.0 && cfg.frostproof && (type === 'foam' || type === 'golem' || type === 'tesla')) eff *= 1.35;
   Change nothing else.
3. In BUILD.md, Mr. Scott's decisions, add: "The Lab robot's fast-pack answer (Fire Foam, Golem, Tesla) applies only to fast frostproof creatures, so World 1 to World 3 Level 2 Lab numbers match their tuning (S-72)."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-72: Lab fast-pack rule limited to frostproof creatures; older Lab rows back to their tuned values."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game plays exactly as before (the Lab robot is the only thing changed).
3. Balance Lab, seed 101: World 1 Level 2 Normal shows random plans 66% and 100W/99A again.

CLAUDE TESTS AFTER: diff is the two lines; allcells.ts on every level matches the pre-S-71 robot exactly (Test 42 table).

---

## S-71: Rime Hound and Spire Wyvern (new creatures for Skyreach Bridge)

Status: tested (passed, Test 42; robot fast-pack rule fixed in S-72)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge)

Why: Skyreach Bridge gets two new creatures that need a mix of defenders. Rime Hounds run in fast packs and shrug off ice, so the Frost Totem stops working on them and the new Fire Foam Tower earns its place. The Spire Wyvern flies over the bridges, so foam and trail defenders cannot touch it. This prompt adds them to the game and the Lab with Intel cards. They do not go into any wave yet; S-72 does that after Claude tests the waves on the Lab robot.

PASTE INTO AI STUDIO:

```
Task S-71: add two new creatures, the Rime Hound and the Spire Wyvern. Do only this task. Do not put them in any wave yet.

Files to change: src/data/level1.ts (CreatureType, CreatureDef, CREATURES), src/game/CanvasBattleEngine.ts (the frostproof rule, drawing), src/balance/sim.ts and src/balance/bot.ts (same rules), src/game/sprites.ts (two new sprites), two new sprite images in src/assets/images, src/data/intel.ts (two cards), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every existing creature and defender, every level's waves and balance numbers, words, speech, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add to CreatureDef an optional field frostproof?: boolean.
2. Frostproof rule (engine and sim.ts, same code). A frostproof creature is never slowed or frozen by:
   - the Frost Totem ring (all levels, Glacier Totem and Blizzard Totem). Blizzard Totem's damage still hurts it.
   - the Glacier Totem's freeze (freezeEvery).
   - the Time Freeze hero power (it keeps running while others are frozen).
   Every other slow still works on it: Fire Foam, Spike Pit slow, Gravity Snare, Gravity Well.
   Look: no frost tint on a frostproof creature inside a Frost ring. The first time one walks into a Frost ring in a battle, show floating text "Frostproof!" over it once.
3. Rime Hound: id 'rimehound', name "Rime Hound", hp 80, speed 2.4, anchor 1, shards 3, hit 8, size 0.9, frostproof true.
   Sprite: a lean wolf-like hound with pale blue frost-crusted fur, icicle spikes along its back and glowing cyan eyes, hand-inked, 1:1 on pure white, facing the same way as the other walking creatures. Under 120 KB.
4. Spire Wyvern: id 'wyvern', name "Spire Wyvern", hp 150, speed 1.35, anchor 2, shards 6, hit 14, size 1.15, flying true, armor 0.3, gravityResist 0.6.
   Sprite: a lean gray-silver wyvern with leathery wings, stone-colored scales and purple rift light in its wing veins, hand-inked, 1:1 on pure white, same facing as the other fliers. Under 120 KB.
5. Intel cards in src/data/intel.ts (exact text):
   rimehound:
     does: "Rime Hounds run in fast packs. Ice cannot slow them, so a Frost Totem and Time Freeze do nothing to them."
     beats: "Sticky foam still slows them down. A Golem can block the pack, and a Tesla Spire can zap the whole group."
     esDoes: "Los Rime Hounds corren en grupos rápidos. El hielo no los frena, así que un Frost Totem y Time Freeze no les hacen nada."
     esBeats: "La espuma pegajosa sí los frena. Un Golem puede bloquear al grupo, y una Tesla Spire puede electrocutar a todos."
   wyvern:
     does: "The Spire Wyvern flies over the bridges, so foam, spikes and Golems cannot touch it. Its scales block some damage."
     beats: "Archers, Tesla Spires and Rail Turrets can hit it in the air, so mix them in with your foam."
     esDoes: "El Spire Wyvern vuela sobre los puentes, así que la espuma, los pinchos y los Golems no lo tocan. Sus escamas bloquean algo de daño."
     esBeats: "Los Archers, las Tesla Spires y las Rail Turrets pueden darle en el aire, así que combínalos con tu espuma."
   World 3 cards use tap-a-word audio. Every word on these cards must play in Leda's voice when tapped. If a word has no clip yet, record it in Leda's voice and run npm run check:audio (0 problem clips).
6. Balance Lab: sim.ts applies the frostproof rule exactly like the game. In bot.ts the counter-aware buyer does not count the Frost Totem as a slow for a level whose creatures are mostly frostproof, and treats Fire Foam, Golem and Tesla as counters for fast packs (speed 2.0 or more). Fliers already need Archer, Tesla or Rail; keep that rule.
7. In BUILD.md, Mr. Scott's decisions, add: "Rime Hound (fast packs, frostproof: Frost Totem, Glacier freeze and Time Freeze do not slow it; foam, spikes and gravity still do) and Spire Wyvern (flier, armor 0.3) are Skyreach Bridge's new creatures (S-71). Starting numbers; Claude tunes them and places them in waves (S-72)."
8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-71: Rime Hound and Spire Wyvern added (not in waves yet)."
9. This prompt adds art and audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass, and npm run check:audio shows 0 problem clips.
2. No level's waves changed: every level plays exactly as before.
3. In Teacher Mode, the Intel card text is correct for both creatures, and every word on the cards plays in Leda's voice when tapped.
4. Both sprites show on a clean background (no white box).
5. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; headless on Skyreach Bridge: force-spawn Rime Hounds into a Frost ring, a Glacier freeze and Time Freeze (no slow, "Frostproof!" once), then into foam and a Spike Pit (slowed); Spire Wyvern never targeted by Foam, Spike, Golem or Acid; game and Lab sim match on one fixed setup; card word clips; then design the S-72 waves on the Lab robot over 8 rolls.

---

## S-70: Fire Foam Tower (new defender for Skyreach Bridge)

Status: tested (passed, Test 42)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge), Mr. Scott's tower idea (Nov 29)

Why: Mr. Scott's own tower idea. It sprays sticky foam that keeps slowing creatures after they walk away, which the Frost Totem cannot do. The Rime Hounds in S-71 shrug off ice, so the foam becomes the student's main slow in this level. Upgrades make the foam last longer; one specialty sets it on fire, the other splatters a whole crowd.

PASTE INTO AI STUDIO:

```
Task S-70: add a new defender, the Fire Foam Tower, unlocked in World 3 Level 3 (Skyreach Bridge). Do only this task.

Files to change: src/data/level1.ts (DefenderType, DEFENDERS, ALL_DEFENDER_ORDER, W3_LEVEL3.defenders), src/game/CanvasBattleEngine.ts (firing, the foam timer, drawing), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), src/game/sprites.ts (new sprite), one new sprite image in src/assets/images, src/data/ellSpanish.ts (Spanish name and descriptions), BattleHUD.tsx only if a defender list there needs the new type, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other defender and creature, every level's waves and balance numbers, World 3 Levels 1 and 2 and every earlier level, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add DefenderType 'foam', named "Fire Foam Tower", shortName "Foam", kind 'tower'. Add it to the end of ALL_DEFENDER_ORDER.
   desc: "Sprays sticky foam that keeps slowing creatures even after they walk away. Ground creatures only."
2. Numbers (starting numbers; Claude retunes them after testing):
   - cost 105, up [70, 110]
   - Level 1: dmg 4, range 5.4, rate 0.9, splash 1.5, maxHits 3, foam 2.5, slow 0.45
   - Level 2: dmg 5, range 5.8, rate 0.95, splash 1.6, maxHits 3, foam 3.0, slow 0.48
   - Level 3: dmg 6, range 6.2, rate 1.0, splash 1.7, maxHits 4, foam 3.5, slow 0.5
   - Specialty a, "Wildfire Foam", cost 170: dmg 6, range 6.4, rate 1.0, splash 1.8, maxHits 4, foam 3.5, slow 0.5, burnDps 10. desc: "The foam catches fire. Foamed creatures burn, and burning stops healing."
   - Specialty b, "Mega Splatter", cost 170: dmg 5, range 6.6, rate 0.55, splash 3.2, maxHits 12, foam 3.5, slow 0.5. desc: "One huge glob coats a whole crowd in foam."
3. How it fires: like the Acid Sprayer's lobbed glob (copy that code path), with these differences:
   - It never targets flying creatures.
   - Damage type 'physical'. Wildfire Foam's damage type is 'fire' (so it sets burnTimer and stops Regen, like the Ember Cannon).
   - It hits at most maxHits creatures in the splash, the ones nearest the landing point.
   - Add a new creature timer, foamTimer (in CreatureRuntime in the engine and in sim.ts). Every creature hit gets foamTimer = foam seconds, times (1 - slowResist x 0.5).
   - While foamTimer is above 0 the creature is slowed: slowMult is at most 1 - slow x (1 - slowResist), the same formula the Frost Totem uses. Count foamTimer down every frame. A stronger slow from another defender still wins, the same as today.
   - Wildfire Foam only: while foamTimer is above 0 the creature takes burnDps fire damage per second (damage type 'fire', so burnTimer stays set).
   - Look: a white-orange foam glob and a foam splash. A foamed creature shows white foam blobs on it while foamTimer is above 0, with small flames for Wildfire Foam. No extra effect in Focus Mode or Reduced Motion beyond the blobs.
4. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a stout brass and stone tower with a wide nozzle on top, a glass tank of glowing orange foam, and small vents. Under 120 KB. Same sprite for all levels of the tower, the way the other towers do.
5. Unlock: add 'foam' to the end of W3_LEVEL3.defenders. No other level gets it yet.
6. Spanish (ellSpanish.ts): nameEs "Torre de Espuma de Fuego", descEs "Rocía espuma pegajosa que sigue frenando a las criaturas aunque se alejen. Solo criaturas de tierra." Specialty a: "Espuma Incendiaria", "La espuma se prende fuego. Las criaturas con espuma se queman, y el fuego detiene la curación." Specialty b: "Mega Salpicadura", "Una bola enorme cubre de espuma a todo un grupo."
7. Balance Lab: sim.ts plays the Fire Foam Tower exactly like the game (same targeting, maxHits, foamTimer, slow, Wildfire burn, no fliers). In bot.ts, random plans may pick it whenever the level offers it. The counter-aware buyer treats it as a slow (like Frost) and Wildfire Foam as a counter for regen creatures (like Ember and Acid).
8. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam Tower (S-70): Mr. Scott's tower idea, World 3 Level 3's new defender. Sticky foam slows ground creatures and lasts 2.5 to 3.5 seconds after a hit; Wildfire Foam burns and stops Regen; Mega Splatter coats up to 12. Starting numbers; Claude tunes them."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-70: Fire Foam Tower added to Skyreach Bridge."
10. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge shows the Fire Foam Tower in the Loadout; Stonewatch Pass and earlier levels do not.
3. It shoots foam at ground creatures only. Creatures it hits show foam and stay slow for a couple of seconds after they leave its range.
4. Wildfire Foam makes foamed creatures burn; a Crag Troll stops showing green healing sparks while foamed.
5. Mega Splatter coats a big group with one shot.
6. Spanish captions show the Spanish name and description.
7. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; headless on Skyreach Bridge: place a Foam Tower, force-spawn ground creatures and a flier, check no shots at fliers, maxHits, foamTimer length with and without slowResist, slow lasting after leaving range, Wildfire burn and burnTimer against a Crag Troll, Mega Splatter count; game and Lab sim match on one fixed wave; sprite size and keying; Spanish text.

---

## S-69: Skyreach Bridge gets its own map (three spires, two rope bridges)

Status: tested (passed, Test 42)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge), Mr. Scott (Dec 2: no reused maps)

Why: World 3 Level 3 borrows the Stonewatch Pass map. This prompt gives it its own map only. Waves, creatures and balance stay borrowed for now; the new defender (S-70), creatures (S-71) and waves (S-72) come next.

PASTE INTO AI STUDIO:

```
Task S-69: give World 3 Level 3 (Skyreach Bridge) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL3 map fields only), src/game/sprites.ts (the 'w3-l3' map entry only), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1, W3_LEVEL2 and their maps, every other level, W3_LEVEL3 words, runes, waves, balance, defender list, cutscenes and locks, every creature and defender, speech, audio, the tutorial, the victory finish, save data, the Balance Lab code and EXPERT_CEILING.

1. Make a new battlefield image: src/assets/images/map_w3_l3_skyreach_bridge_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Style: the same World 3 look as the Dawnbreak Terrace and Stonewatch Pass maps (2.5D top-down hand-inked illustration, sunlit, pale cobblestone road the same width). This level is high above the clouds: three flat-topped stone spires with grass on top, rising out of a sea of white clouds. Open buildable grass on the spire tops, no painted tower pads.
   Layout (positions are fractions of width and height, measured from the top left):
   - Left spire (top roughly x 0.06 to 0.32, y 0.08 to 0.42). The purple rift swirls inside a broken stone arch near its top left (about 0.12, 0.16). The road leaves the arch, curves across the spire top and reaches its right edge (about 0.31, 0.34).
   - First rope-and-plank bridge: from (0.31, 0.34) down and right across the clouds to the center spire (about 0.43, 0.42).
   - Center spire, the biggest (top roughly x 0.42 to 0.70, y 0.28 to 0.66). The road makes a wide loop around it: it arrives at the upper left (about 0.44, 0.40), runs right across the top (about y 0.34), down the right side (about x 0.66), and back left along the bottom (about y 0.60) to the lower left of the spire (about 0.47, 0.62). The open grass inside the loop is wide enough for several towers.
   - Second rope-and-plank bridge: from (0.47, 0.62) down and slightly left across the clouds to the lower spire (about 0.42, 0.72).
   - Lower spire (top roughly x 0.32 to 0.56, y 0.70 to 0.95). The road ends at the Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) at about (0.45, 0.85).
   - Both bridges are narrow planks on ropes with clouds below. Nothing but clouds under and beside them.
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) clouds only, so the Rift Locks bar stays clear. Keep the right 12 percent of the image clouds or a distant spire, with nothing the student needs there.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l3' at the new image. 'w3-l2' stays on the Stonewatch Pass image.
3. In W3_LEVEL3 (src/data/level1.ts) give the level its own map fields instead of copying W3_LEVEL2:
   - pathUv: trace the center line of the painted road from the rift arch to the Anchor platform, 22 to 30 points, so creatures walk on the road and across both bridges.
   - riftUv at the arch, campUv on the Anchor platform, wardenUv on open ground just right of the Anchor.
   - riverUv: [].
   - noBuildPolys: all the clouds around and between the spires, the spire cliff edges, the rift arch, and the clouds under both bridges. Label each one. Towers may go on all open grass on the three spire tops, including inside the center loop. Towers can never sit on a bridge.
   - backdropImage: the new image.
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must snap to the road, including onto both bridges. The existing rule stays: no trail defenders in the first quarter of the trail.
5. If src/balance/bot.ts has map-specific tower spots for 'w3-l3' (it should not), remove only that. Change nothing else in the Balance Lab.
6. In BUILD.md, Mr. Scott's decisions, add: "Skyreach Bridge (W3-L3) map: three spires above the clouds joined by two rope bridges; the road loops around the center spire; bridges are trail only (S-69)."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-69: Skyreach Bridge has its own three-spire map; waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge shows the new spire map; Stonewatch Pass still shows its switchbacks.
3. Creatures walk on the painted road the whole way, including across both bridges.
4. Towers cannot go on the clouds or the bridges; they can go on all three spire tops and inside the center loop.
5. A Spike Pit snaps onto a bridge.
6. Nothing important sits under the Rift Locks bar in the bottom-left corner.
7. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; overlay pathUv and noBuildPolys on the image (tools/studio-tests/overlay.py) at both sizes and check the road match; force-spawn creatures and watch them cross both bridges; try towers on every no-build area, both bridges and inside the loop; Spike Pit on each bridge; Lab run on W3-L3 (all four difficulties) to see where the borrowed waves land before S-72.

---

## S-68: Speak mode checks the long u in cube, cute and use

Status: tested (passed, Test 42)
Goes with: Test 41 problem 1; S-65 Azure benchmark (Studio SESSION-LOG, Dec 3)

Why: Azure sends the long u in cube, cute, mule, mute, fuse, fume, use and the runes pume, vune and hube as one combined sound, "ju". The game's vowel list has no "ju", so speak mode skips the vowel check for those words and passes anything Azure scores 40 or more. The S-65 benchmark proved it: "cub" passed for "cube" 4 out of 4 times. A student who drops the silent e still earns the word. Claude tried this one change on a copy of the Studio code: cub, cab and cut now miss, a correct cube still passes, and the 150 saved mic tries from World 1 and 2 score exactly the same.

PASTE INTO AI STUDIO:

```
Task S-68: score Azure's combined "ju" sound as the vowel u, so speak mode checks the long u in cube, cute, mule, mute, fuse, fume, use, pume, vune and hube. Do only this task.

Files to change: src/lib/speech.ts (scoreAzureWord only), BUILD.md (section 4 C only), docs/SESSION-LOG.md.
Leave alone: every word list, the tap-only (noSpeak) list, PATTERN_RULES, audio, the engine, the Balance Lab, every other function in speech.ts.

1. In scoreAzureWord, find this line:
     const ph: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = w.phonemes || [];
   Replace it with:
     // Azure sends long u after a y sound (cube, use) as one combined 'ju' sound. Score it as the vowel u.
     const juToU = (q: string) => (q === 'ju' ? 'u' : q);
     const ph: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = (w.phonemes || []).map(
       (q: any) => ({ ...q, p: juToU(q.p), best: Array.isArray(q.best) ? q.best.map((b: any) => ({ ...b, p: juToU(b.p) })) : q.best })
     );
   Change nothing else in speech.ts.

2. Rerun the multi-voice Azure speech benchmark (BUILD.md section 4 B) on cube, cute, mule, mute, fuse, fume, use, pume, vune, hube, tube and rule read correctly, plus these swaps that must miss: cub for cube, cut for cute, mutt for mute, fuzz for fuse, up for use, hub for hube. List every result in the session log. If a correct reading now fails, or a swap still passes, stop and report it to Mr. Scott; do not change anything else to fix it.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-68: Azure's combined ju sound is scored as long u; cub for cube now misses." In BUILD.md section 4 C, add to the Silent-E line: "Azure's combined 'ju' sound (cube, use) is scored as the vowel u."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and the session log lists the benchmark results with every swap missing.
2. Speak mode in Skyreach Bridge: say "cube" clearly and it passes; say "cub" for cube and it misses.
3. A World 1 short u word (like "cub" or "sun") still passes when read right.

CLAUDE TESTS AFTER:
- Diff touches only the listed files and only that line in speech.ts.
- tools/studio-tests/s65_ju.mts: cube passes; cub, cab, cut and hub miss.
- mic_replay.mts on all three fixtures in plain, grace and Spanish modes: same results as before S-68.
- s64_speech.mts: all 24 cases as expected.

---

## S-55: Victory finish (watch the last creature fall, earn stars, fade into the cutscene)

Status: tested (passed, Test 36)
Goes with: CHECKLIST victory finish (Mr. Scott, Nov 30)

Why: when the last creature dies, the game jumps away in the same instant. The student never sees the battle end. Wanted: the last creature falls, a short celebration with stars, then a smooth fade into the victory cutscene.

PASTE INTO AI STUDIO:

```
Task S-55: add a victory finish. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts, src/components/BattleHUD.tsx, src/App.tsx (wiring and the new phase only), src/components/CutscenePlayer.tsx (victory fade-in only), src/index.css, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance (the Balance Lab), level data, balance, waves, star thresholds, crystals, words, speech, audio files, cutscene art and narration, the tutorial, ResultsScreen, save data, and everything about losing.

1. In CanvasBattleEngine.ts add a new phase 'victory'. Use it in two places in the wave completion check: (a) the Final Wave is cleared, (b) the last Bonus Surge wave is cleared. Bank the win, stars, anchor and wave bonus exactly as now, but do not show the milestone panel or call finishBattle yet.
2. While the phase is 'victory': keep drawing and keep running effects (stepEffects) so the last death, explosions and sparks finish. Do not run stepSimulation. Clear projectiles still in the air. Clear the selected tower and build selection. Ignore battlefield clicks, hero powers, Send Wave, upgrade, sell and Start Bonus Surge. Set music to calm and play sfx('win') once (remove the second 'win' sound when the milestone panel opens). Add gold and cyan spawnBurst effects at the Anchor, except in Focus Mode or Reduced Motion.
3. Run a victory hold timer of 1.5 real seconds (not affected by game speed; it waits while paused or while Settings is open).
   - After the hold, if this was the Final Wave and the level has Bonus Surge waves: switch to phase 'milestone' (the existing panel).
   - Otherwise (no Bonus Surge on this level, or the last Bonus wave was just cleared): stay in 'victory' and set a snapshot flag victoryReady = true.
4. In BattleHUD.tsx, when phase is 'victory' and victoryReady is true, show a centered panel in the same style as the milestone panel:
   - Three large stars. Earned stars pop in one at a time, 0.45 seconds apart, each with sfx('tap'). Stars not earned stay gray.
   - Title: "Rift Sealed!" and, when Spanish captions are on, "¡Grieta sellada!" under it.
   - One large button: "Continue" (Spanish captions on: "Continue · Continuar"). The panel waits for the button. No countdown.
   - The stars shown are the same number the results screen will show.
5. In the existing milestone panel, pop its earned stars in the same way.
6. Fade out: pressing Continue, or "Seal the Rift & Finish Level" on the milestone panel, fades the battle screen to black over 0.6 seconds, then finishes the level the same way as now (finishBattle with a win). Block double presses. The victory cutscene then fades in from black over 0.6 seconds. The defeat cutscene is unchanged.
7. If the Anchor falls (including during Bonus Surge), behave exactly as now: no victory finish.
8. Reduced Motion or Focus Mode: no pop animation, no bursts, no fades. Stars appear at once. The 1.5 second hold stays.
9. In BUILD.md, Mr. Scott's decisions, add: "Victory finish (Mr. Scott, Nov 30; Claude, S-55): after the last creature falls the battle holds 1.5 seconds, then shows stars, then fades into the victory cutscene when the student continues. No countdown."
10. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-55: victory finish with a short hold, star celebration and fade into the victory cutscene."
11. This is the only prompt in the batch: remind Mr. Scott to sync.

Done when:
- Lint and build pass.
- Win a level with Bonus Surge (World 1 Level 1): you see the last creature die, about 1.5 seconds pass, then the milestone panel appears with stars popping in. "Seal the Rift & Finish Level" fades into the victory cutscene, then results with the same stars.
- Choose Bonus Surge and clear all 3 waves: hold, star panel with Continue, fade, cutscene, results.
- Win World 1 Level 5 (no Bonus Surge): hold, star panel with Continue, fade, cutscene, results.
- Losing looks the same as before.
- With Reduced Motion on, the stars and screens appear without animation.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless at 1366 x 768 and 1093 x 614, force a win with and without Bonus Surge and a finished Bonus Surge; screenshot the hold and both panels; check the win and stars save once; check a loss, Reduced Motion and the console. Mr. Scott checks by hand: sound and feel.

---

## S-54: Tutorial ends with "keep reading" instead of forcing Wave 1

Status: tested (passed, Test 35)
Goes with: Mr. Scott's tutorial report (Dec 2), Test 33

Why: World 1 Level 1 starts with 105 crystals. The tutorial has the student read 1 word (+12), build an Archer (60) and a Spike Pit (40), which leaves about 17. Step 10 then says the Archer can be made stronger, but an upgrade costs 145. Step 15 is the only way out and it forces Wave 1, so the student starts the first battle broke, with 7 words still left before the wave would normally come. Fix: step 10 says upgrades come later, and step 15 points at the Rune Forge, tells the student to keep reading, and ends the tutorial with a button. Wave 1 then comes the normal way (after the level's words, or when the student taps the wave button).

```
Task S-54: fix the end of the World 1 Level 1 tutorial. Do only this task.

Files to change: src/data/tutorial.ts, src/components/SpotlightTutorial.tsx (button label only), public/assets/audio/tts-cache/Leda_tut_10.mp3, public/assets/audio/tts-cache/Leda_tut_15.mp3, docs/SESSION-LOG.md.
Leave alone: steps 1 to 9 and 11 to 14, src/App.tsx tutorial advance logic, the engine (CanvasBattleEngine.ts), costs, startCrystals, balance, waves, words, speech, the Skip tutorial button, save data.

1. In src/data/tutorial.ts, step tut-10: keep primaryTarget, secondaryTarget and advance ('popupThenNext'). Change the text to exactly:
   en: "Tap your Archer Tower. Later, when you have more crystals, you can make it stronger here. You can also sell it to build somewhere else."
   es: "Toca tu Torre de Arqueros. Más tarde, cuando tengas más cristales, puedes hacerla más fuerte aquí. También puedes venderla para construir en otro lugar."
2. In src/data/tutorial.ts, step tut-15: change primaryTarget to { kind: 'dom', target: 'forge' } and advance to 'next'. Change the text to exactly:
   en: "Keep reading to earn more crystals. The first wave comes after a few more words. You can also tap the wave button when you are ready."
   es: "Sigue leyendo para ganar más cristales. La primera ola llega después de unas palabras más. También puedes tocar el botón de ola cuando estés listo."
3. In src/components/SpotlightTutorial.tsx, on the last step only, the Next button reads "Got it" (Spanish caption mode: "Entendido"). Pressing it ends the tutorial the same way Next on the last step already does (completeTutorial). Do not change the button on other steps.
4. Re-record Leda_tut_10.mp3 and Leda_tut_15.mp3 in Leda's voice with the new English text, the same way as the other tts-cache clips (64 kbps mono mp3), replacing the old files. No live TTS for these steps.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-54: tutorial step 10 says upgrades come later; step 15 points at the Rune Forge and ends with Got it instead of forcing Wave 1."
6. This prompt adds audio: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Play World 1 Level 1 from the start (fresh save or Teacher Mode reset). Step 10 shows and speaks the new text. Step 15 spotlights the Rune Forge, shows the new text, and the voice matches it.
- Tapping Got it closes the tutorial. No wave starts. The wave counter shows 7 words to go (8 minus the 1 tutorial word).
- Reading 7 more words starts Wave 1 the normal way; tapping the wave button before that starts it early.
- Skip tutorial still works at any step.
- Synced to GitHub (Sync now).
```

CLAUDE TESTS AFTER: diff touches only the listed files; play the tutorial headless at 1366 x 768 and 1093 x 614 through Got it; check no wave starts and the counter reads 7; read words until Wave 1 starts; check both clips exist and are new.

---

## S-53: Retune 8 balance numbers (random plans win on target)

Status: tested (passed, Test 34)
Goes with: CHECKLIST "Retune the 8 cells", Test 32, Test 31 problem 1

Why: after S-52 the Lab shows the true random-plans numbers, and 8 cells were 10 or more points off their target. Health alone fixes all 8. Claude checked every new number on the Lab robot over 8 word rolls: random plans win lands within 3 points of target in every cell, and the best plan still wins 98 to 100%. No waves, countScale or other difficulties change.

| Cell | Now | New | Random plans win, 8 rolls (target) | Lab W / A, 8 rolls |
|---|---|---|---|---|
| W1-L2 Normal | 0.95 | 0.87 | 65% (65) | 98W / 94A |
| W1-L3 Normal | 0.75 | 0.81 | 64% (64) | 100W / 92A |
| W1-L3 Hard | 0.65 | 0.59 | 48% (49) | 93W / 81A |
| W1-L5 Normal | 0.70 | 0.74 | 65% (63) | 99W / 91A |
| W2-L1 Hard | 0.50 | 0.45 | 48% (48) | 96W / 91A |
| W2-L2 Hard | 0.35 | 0.39 | 49% (48) | 100W / 85A |
| W2-L3 Normal | 0.50 | 0.57 | 61% (62) | 99W / 89A |
| W2-L5 Hard | 0.30 | 0.33 | 49% (47) | 98W / 75A |

```
Task S-53: change eight balance numbers. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other number in each balance line, waves, wavesByDifficulty, countScale, creatures, defenders, costs, startCrystals, the Balance Lab code, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, change only these numbers in each level's balance line:
   - level w1-l2: balance.normal 0.95 to 0.87. Keep easy 0.60, hard 0.63, expert 0.90.
   - level w1-l3: balance.normal 0.75 to 0.81 and balance.hard 0.65 to 0.59. Keep easy 0.50, expert 0.72.
   - level w1-l5: balance.normal 0.70 to 0.74. Keep easy 0.60, hard 0.48, expert 0.56.
   - level w2-l1: balance.hard 0.50 to 0.45. Keep easy 0.50, normal 0.60, expert 0.57.
   - level w2-l2: balance.hard 0.35 to 0.39. Keep easy 0.20, normal 0.45, expert 0.53.
   - level w2-l3: balance.normal 0.50 to 0.57. Keep easy 0.45, hard 0.45, expert 0.56.
   - level w2-l5: balance.hard 0.30 to 0.33. Keep easy 0.40, normal 0.56, expert 0.39, countScale normal 0.77.
2. In BUILD.md, Mr. Scott's decisions, add this line at the end of the list:
   "- Dec 2 retune (Claude, S-53, from the Lab after S-52): W1-L2 Normal 0.87; W1-L3 Normal 0.81 and Hard 0.59; W1-L5 Normal 0.74; W2-L1 Hard 0.45; W2-L2 Hard 0.39; W2-L3 Normal 0.57; W2-L5 Hard 0.33. These replace the older numbers for those cells. Do not change them without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-53: retuned 8 balance numbers from the Balance Lab (W1-L2 Normal, W1-L3 Normal and Hard, W1-L5 Normal, W2-L1 Hard, W2-L2 Hard, W2-L3 Normal, W2-L5 Hard)."
4. This is the only prompt in the batch: remind Mr. Scott to sync.

Done when:
- Lint and build pass. Only the eight numbers above changed in src/data/level1.ts.
- Balance Lab, seed 101, all levels, Plays like Mr. Scott, target reader. Random plans win should read about:
  W1-L2 Normal 66%, W1-L3 Normal 66%, W1-L3 Hard 49%, W1-L5 Normal 64%, W2-L1 Hard 52%, W2-L2 Hard 53%, W2-L3 Normal 60%, W2-L5 Hard 53%.
  Lab W / A about: W1-L2 Normal 100/99, W1-L3 Normal 100/76, W1-L3 Hard 100/96, W1-L5 Normal 100/97, W2-L1 Hard 100/96, W2-L2 Hard 100/84, W2-L3 Normal 100/96, W2-L5 Hard 100/77.
  Every other row the same as before (Test 31 seed 101 column).
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff of level1.ts shows only the 8 numbers; BUILD.md line and log entry; full Lab run on seeds 101 and 202 (allcells.ts). Seed 101 is an unlucky roll for W1-L3 Normal Anchor (76A; 8-roll average 92A), so do not retune that from seed 101 alone.

---

## S-52: Balance Lab: each random plan gets its own word roll

Status: tested (passed Dec 2, 2c2f9bc: code identical to Claude's tested copy; seed 101 matches all 48 cells)
Goes with: CHECKLIST "Lab fix" (Mr. Scott approved Dec 2), Test 30

Why: the Lab plays all 200 random plans on one shared word roll. A lucky roll (an early Mega Forge) lets most plans win, an unlucky one sinks most of them, so "random plans win" swung from 27% to 79% on W1-L4 Hard depending on the seed, and the Lab's balance suggestions swung with it. Fix: each random plan also plays once on its own word roll, and only that result counts toward "random plans win". Ranking, refining, the best plan, the good plan and Anchor stay on the shared roll, so those numbers do not move at all. Claude tested the exact code: best plan and Anchor match in all 48 cells; random plans win now stays within a few points across Lab seeds (W1-L4 Hard 38 to 49, was 27 to 79). The Lab takes about a third longer.

```
Task S-52: in the Balance Lab, count each random plan's win on its own word roll. Do only this task.

Files to change: src/balance/bot.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labRunner.ts, the Lab screen, every level, wave list, balance number, creature, defender and cost, words, speech, audio, the tutorial, save data.

1. In src/balance/bot.ts, inside runBalanceBot, in "Phase 1: Evaluate counter-aware random plans", find these lines:

    const entry = evaluateGenes(genes, 'random', saveHeroPowers);
    allEvaluated.push(entry.evalPlan);
    if (entry.evalPlan.result.win) randomWins += 1;
    candidates.push(entry);

   Replace them with exactly:

    const entry = evaluateGenes(genes, 'random', saveHeroPowers);
    allEvaluated.push(entry.evalPlan);
    // S-52: count this plan's win on its own word roll, so "random plans win"
    // averages over 200 different rolls instead of one shared roll.
    // Ranking and refining still use the shared roll above.
    const ownRollSeed = ((seed * 2654435761 + (i + 1) * 2246822519 + 374761393) >>> 0) || i + 7;
    const ownRollResult = runSimWithSeed(entry.evalPlan.plan, ownRollSeed, saveHeroPowers);
    completedEvals += 1;
    if (ownRollResult.win) randomWins += 1;
    candidates.push(entry);

   Do not change evaluateGenes, the shared roll (primarySimSeed), the order plans are made, or anything in Phase 2 or Phase 3.
2. In the same function, in totalPlannedEvals, change "randomPlans +" to "randomPlans * 2 +" so the progress bar stays right.
3. In src/balance/labTypes.ts, the results header has this text twice: "word-roll seeds per cell)". Change both to "word-roll seeds per cell; each random plan on its own word roll)".
4. In BUILD.md, Mr. Scott's decisions, add: "The Balance Lab plays each random plan once on its own word roll and counts only that result for random plans win, so one lucky or unlucky roll cannot swing it. Ranking, the best plan, the good plan and Anchor stay on the shared roll. (Claude, Dec 2, S-52)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-52: Balance Lab counts each random plan on its own word roll."
6. This is the only prompt in this batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass. The game plays the same (this touches only the Lab).
- Balance Lab, seed 101, Plays like Mr. Scott: every W (wins) and A (Anchor) number is the same as before. Only "random plans win" changes. These rows should read about:
  - W1-L4 Hard: random 38% (was 68%), 80%W / 75%A
  - W1-L3 Hard: random 32% (was 49%), 100%W / 83%A
  - W2-L3 Hard: random 38% (was 28%), 100%W / 64%A
  - W2-L4 Normal: random 53% (was 73%), 100%W / 73%A
- The results header says "each random plan on its own word roll".
```

CLAUDE TESTS AFTER: diff touches only the Phase 1 lines and totalPlannedEvals in bot.ts, the two header strings, BUILD.md and the log; tools/studio-tests/allcells.ts on the synced code matches the seed 101 grid in BALANCE-RESULTS.md (Test 30); then rerun 4 Lab seeds on two levels to confirm the spread stays small.

---

## S-51: World 2 Expert: a fair Wave 1 (Levels 2 to 5)

Status: tested (passed Dec 2, d4e3c23: synced code seed 101 matches every prediction)
Goes with: CHECKLIST "Wave redesign", Expert W2-L2, W2-L3, W2-L4, W2-L5

Why: on Expert in World 2, most Anchor loss came in Wave 1, when Cinder Imps (fastest ground creature) arrived before any plan could have towers ready. Every plan paid it, so health could not separate good plans from careless ones. On W2-L5 a heavy Wave 1 also wiped out the best plan on 1 reading roll in 5. Fix: each level's Expert list is its main waves with only Wave 1 changed, then health goes up. Claude's 8-roll checks: W2-L2 0.53 random 27% / Lab 98W/74A; W2-L3 0.56 29% / 99W/79A; W2-L4 0.39 25% / 100W/83A; W2-L5 0.39 28% / 99W/85A (targets about 26% random, Anchor 78 to 83%).

```
Task S-51: give four World 2 levels an Expert wave list that changes only Wave 1, and raise their Expert health. Do only this task. S-46 (wavesByDifficulty) is already built.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's main waves list, Easy, Normal and Hard numbers, every other level, countScale, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, change these Expert balance numbers (keep easy, normal and hard as they are):
   - W2_LEVEL2 (w2-l2): balance.expert 0.50 to 0.53
   - W2_LEVEL3 (w2-l3): balance.expert 0.55 to 0.56
   - W2_LEVEL4 (w2-l4): balance.expert 0.40 to 0.39
   - W2_LEVEL5 (w2-l5): balance.expert 0.35 to 0.39
2. In src/data/level1.ts, right above "export const LEVELS", add these lines exactly. Each Expert list is that level's main waves with a new Wave 1:

// Expert Wave 1 for World 2 (Claude, S-51): main waves with only Wave 1 changed, so early Cinder Imps no longer leak before any plan can build.
W2_LEVEL2.wavesByDifficulty = { ...W2_LEVEL2.wavesByDifficulty, expert: [
  { hp: 1.0, groups: [
    { type: 'shieldbearer', count: 5, gap: 3.1 },
    { type: 'bat', count: 6, gap: 0.95, delay: 5 },
  ] },
  ...W2_LEVEL2.waves.slice(1),
] };
W2_LEVEL3.wavesByDifficulty = { ...W2_LEVEL3.wavesByDifficulty, expert: [
  { hp: 1.0, groups: [
    { type: 'shrieker', count: 6, gap: 2.3 },
    { type: 'cinderimp', count: 5, gap: 0.78, delay: 10 },
  ] },
  ...W2_LEVEL3.waves.slice(1),
] };
W2_LEVEL4.wavesByDifficulty = { ...W2_LEVEL4.wavesByDifficulty, expert: [
  { hp: 1.05, groups: [
    { type: 'shieldbearer', count: 5, gap: 2.6 },
    { type: 'weaver', count: 2, gap: 4.2, delay: 3.0 },
    { type: 'cinderimp', count: 5, gap: 0.78, delay: 10 },
  ] },
  ...W2_LEVEL4.waves.slice(1),
] };
W2_LEVEL5.wavesByDifficulty = { ...W2_LEVEL5.wavesByDifficulty, expert: [
  { hp: 1.08, groups: [
    { type: 'shieldbearer', count: 4, gap: 2.5 },
    { type: 'weaver', count: 1, gap: 3.8, delay: 3.0 },
    { type: 'shrieker', count: 5, gap: 1.95, delay: 5.5 },
    { type: 'cinderimp', count: 4, gap: 0.65, delay: 10 },
  ] },
  ...W2_LEVEL5.waves.slice(1),
] };

3. In BUILD.md, Mr. Scott's decisions: in the Dec 2 balance line add " W2-L2 Expert 0.53, W2-L3 Expert 0.56, W2-L4 Expert 0.39, W2-L5 Expert 0.39, each with an Expert list that changes only Wave 1 (S-51);". Then add: "World 2 Expert lists (W2-L2 to W2-L5) are the main waves with a lighter Wave 1, so Cinder Imps do not leak before any plan can build. If a main wave changes, Expert follows it except Wave 1. Do not change without Claude. (Claude, Dec 2, S-51)"
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-51: World 2 Expert Wave 1 lists and Expert balance for W2-L2 to W2-L5."
5. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Balance Lab, seed 101: Easy, Normal and Hard rows of W2-L2 to W2-L5 are the same as before. Expert, Starts at 100%, shows about:
  - W2-L2: random 32%, 100%W / 85%A
  - W2-L3: random 27%, 100%W / 81%A
  - W2-L4: random 31%, 100%W / 89%A
  - W2-L5: random 31%, 100%W / 81%A
```

CLAUDE TESTS AFTER: diff touches only the four balance.expert numbers, the four assignments above LEVELS, BUILD.md and the log; diag2 seed 101 and 8 rolls match.

---

## S-50: Expert health for W1-L5 and W2-L1

Status: tested (passed Dec 2, d4e3c23: Mr. Scott's Lab W1-L5 Expert 90%W / 72%A, random 37%, as predicted)
Goes with: CHECKLIST "Wave redesign", Expert W1-L5 and W2-L1

Why: both are a little easy on Expert, and an Expert reader reads every word right, so health alone fixes them. Claude's 8-roll checks: W1-L5 0.56 random 25% (target 26), Lab 98W/81A (target 80); W2-L1 0.57 random 25%, Lab 100W/92A.

```
Task S-50: change two Expert balance numbers. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, waves, wavesByDifficulty, countScale, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts:
   - level w1-l5: balance.expert 0.55 to 0.56. Keep easy 0.60, normal 0.70, hard 0.48.
   - level w2-l1: balance.expert 0.55 to 0.57. Keep easy 0.50, normal 0.60, hard 0.50.
2. In BUILD.md, Mr. Scott's decisions, in the Dec 2 balance line, after "W1-L3 Expert 0.72 (S-49);" add " W1-L5 Expert 0.56 and W2-L1 Expert 0.57 (S-50);".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-50: W1-L5 Expert 0.56, W2-L1 Expert 0.57."
4. S-51 comes next in this batch: no sync yet.

Done when:
- Lint and build pass.
- (Checked after S-51, in one Lab run) Balance Lab, seed 101, Expert, Starts at 100%: W1-L5 random about 37%, 90%W / 72%A; W2-L1 random about 28%, 100%W / 81%A. Other rows the same as before.
```

CLAUDE TESTS AFTER: two numbers changed plus BUILD.md and the log; seed 101 matches.

---

## S-49: World 1 Level 3 Expert a little harder

Status: tested (passed Dec 2: Lab seed 101 Expert 100%W / 85%A, random 30%, as predicted)
Goes with: CHECKLIST "Wave redesign", Expert W1-L3

Why: Expert was a little easy (8 rolls at 0.70: random plans win 32% against 27%, Anchor 90% against 83%). An Expert reader reads every word right, so there is no reading-luck swing, and health alone fixes it. No new waves. 8 rolls at 0.72: random plans win 25% (rolls 21 to 31), best plan 100% wins, Lab Anchor 86%.

```
Task S-49: change one balance number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, waves, wavesByDifficulty, countScale, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l3, change balance.expert from 0.70 to 0.72. Keep easy 0.50, normal 0.75, hard 0.65.
2. In BUILD.md, Mr. Scott's decisions, in the Dec 2 balance line, after "W1-L2 Hard 0.63 with its own Hard waves (S-48);" add " W1-L3 Expert 0.72 (S-49);".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-49: W1-L3 Expert balance 0.72."
4. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Balance Lab, seed 101, World 1 Level 3: Easy, Normal and Hard rows are the same as before; Expert, Starts at 100%: random plans win about 30%, best plan 100% wins / 85% Anchor.
```

CLAUDE TESTS AFTER: diff is one number plus BUILD.md and the log; diag2 seed 101 and 8 rolls match.

---

## S-48: World 1 Level 2 Hard gets its own waves

Status: tested (passed Dec 2: Lab seed 101 Hard 100%W / 100%A, random 51%, as predicted; other rows unchanged; BUILD.md sync rule fixed, 72b5c31)
Goes with: CHECKLIST "Wave redesign", W1-L2 Hard (Bramble Stalker)

Why: same cause as W1-L4. Random plans lost in Waves 2 and 3 on unlucky reading rolls, so "random plans win" swung from 28% to 94% between rolls (seed 101 is an unlucky one, 28%). The new list is lighter in Waves 1 to 3, heavier in Waves 4 to 6, and closes Waves 5 and 6 with a Bramble Stalker rush. Random plans now lose in Wave 5, where the plan decides. 8 rolls at 0.63: random plans win 51% (target 50), best plan 100% wins, Lab Anchor 97%.

Also fixes a step S-46 missed: the sync rule in BUILD.md.

```
Task S-48: give World 1 Level 2 (Bramble Crossing) its own Hard wave list, and update the sync rule in BUILD.md. Do only this task.

Files to change: src/data/level1.ts (level w1-l2 only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the main waves list of w1-l2 and its Easy, Normal and Expert numbers, every other level, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l2:
   a. Change balance.hard from 0.60 to 0.63. Keep easy 0.60, normal 0.95, expert 0.90.
   b. Add this field after the waves list, exactly:

  wavesByDifficulty: {
    hard: [
      { hp: 1.0, groups: [
        { type: 'wisp', count: 10, gap: 1.25 },
        { type: 'thornback', count: 4, gap: 3.1, delay: 6 },
      ] },
      { hp: 1.12, groups: [
        { type: 'bramble', count: 3, gap: 3.1 },
        { type: 'wisp', count: 12, gap: 0.85, delay: 5 },
        { type: 'thornback', count: 4, gap: 2.9, delay: 11 },
      ] },
      { hp: 1.32, groups: [
        { type: 'wisp', count: 16, gap: 0.72 },
        { type: 'bramble', count: 5, gap: 2.5, delay: 4.5 },
        { type: 'thornback', count: 6, gap: 2.5, delay: 10.5 },
      ] },
      { hp: 1.7, groups: [
        { type: 'bramble', count: 10, gap: 2.15 },
        { type: 'thornback', count: 10, gap: 2.2, delay: 4 },
        { type: 'wisp', count: 18, gap: 0.7, delay: 10 },
      ] },
      { hp: 2.0, groups: [
        { type: 'bramble', count: 12, gap: 1.85 },
        { type: 'wisp', count: 22, gap: 0.62, delay: 4 },
        { type: 'thornback', count: 11, gap: 1.95, delay: 9.5 },
        { type: 'bramble', count: 5, gap: 1.0, delay: 20 },
      ] },
      { hp: 2.3, groups: [
        { type: 'bramble', count: 14, gap: 1.7 },
        { type: 'thornback', count: 13, gap: 1.8, delay: 4 },
        { type: 'wisp', count: 24, gap: 0.55, delay: 9 },
        { type: 'bramble', count: 6, gap: 1.0, delay: 20 },
      ] },
    ],
  },

2. In BUILD.md, Mr. Scott's decisions:
   a. In the Dec 2 balance line, after "W1-L4 Hard 0.66 with its own Hard waves (S-47);" add " W1-L2 Hard 0.63 with its own Hard waves (S-48);".
   b. Add: "W1-L2 Hard has its own wave list: lighter Waves 1 to 3, heavier Waves 4 to 6, and a Bramble Stalker rush closing Waves 5 and 6. Do not change it without Claude. (Claude, Dec 2, S-48)"
   c. Replace the line "Sync to GitHub after every build. (Nov 27)" with: "Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says 'Sync now' (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces 'sync after every build')"
   d. In section 1, change step 5 to: "After every build: if the prompt says Sync now, or it is the last prompt of the batch, remind Mr. Scott to sync."
   e. In section 6, change the Push Reminder Rule to the same wording as step 5.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-48: W1-L2 Hard wave list, balance 0.63; sync rule updated."
4. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- BUILD.md has the new sync rule in all three places.
- Balance Lab, seed 101, World 1 Level 2:
  - Easy, Normal and Expert rows are the same as before (Easy 100%W / 100%A any 97%, Normal 100%W / 100%A any 62%, Expert 100%W / 100%A any 27%).
  - Hard, Starts at 80%: random plans win about 51%, best plan 100% wins / 100% Anchor.
```

CLAUDE TESTS AFTER: diff touches only w1-l2 (balance.hard, wavesByDifficulty.hard matches), BUILD.md (three sync spots plus two balance lines) and the log; diag2 on the synced repo reproduces seed 101 and the 8-roll average.

---

## S-47: World 1 Level 4 Hard gets its own waves

Status: tested (passed Dec 2: Lab seed 101 68% / 80%W / 75%A as predicted; synced code 8 rolls 49% / 91%W / 78%A)
Goes with: CHECKLIST "Wave redesign", first cell (W1-L4 Hard, Rift Splitter)

Why: on Hard, reading luck before Wave 1 decided the level. About 1 roll in 6 gets a Mega Forge (8 clean reads in a row, +115) before Wave 1; without one, most plans fell in Wave 2 no matter how they were built. The new list opens light, ramps smoothly, and ends the Final Wave with a tight Rift Splitter rush that a planned defense handles and a careless one does not. Claude tested it on the Lab robot over 8 rolls (BALANCE-RESULTS.md, Dec 2 wave redesign).

```
Task S-47: give World 1 Level 4 (Sunless Ruins) its own Hard wave list. Do only this task. S-46 must already be built.

Files to change: src/data/level1.ts (level w1-l4 only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the main waves list of w1-l4 and its Easy, Normal and Expert numbers, every other level, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l4:
   a. Change balance.hard from 0.60 to 0.66. Keep easy 0.55, normal 0.75, expert 0.65.
   b. Delete the line countScale: { hard: 0.77 }. (Hard counts are now written into the list below.)
   c. Add this field, exactly:

  wavesByDifficulty: {
    hard: [
      { hp: 1.0, groups: [
        { type: 'splitter', count: 2, gap: 3.4 },
        { type: 'bat', count: 5, gap: 1.1, delay: 5.5 },
      ] },
      { hp: 1.05, groups: [
        { type: 'splitter', count: 3, gap: 2.9 },
        { type: 'bramble', count: 2, gap: 2.7, delay: 5 },
        { type: 'bat', count: 5, gap: 0.95, delay: 9.5 },
      ] },
      { hp: 1.3, groups: [
        { type: 'splitter', count: 5, gap: 2.5 },
        { type: 'bat', count: 10, gap: 0.8, delay: 4.5 },
        { type: 'bramble', count: 5, gap: 2.3, delay: 10 },
      ] },
      { hp: 1.5, groups: [
        { type: 'splitter', count: 6, gap: 2.2 },
        { type: 'bramble', count: 6, gap: 2.05, delay: 4.5 },
        { type: 'bat', count: 11, gap: 0.72, delay: 10 },
      ] },
      { hp: 2.0, groups: [
        { type: 'splitter', count: 10, gap: 1.6 },
        { type: 'bat', count: 16, gap: 0.65, delay: 4 },
        { type: 'bramble', count: 9, gap: 1.85, delay: 9.5 },
      ] },
      { hp: 2.3, groups: [
        { type: 'splitter', count: 10, gap: 1.8 },
        { type: 'bramble', count: 11, gap: 1.75, delay: 3.5 },
        { type: 'bat', count: 19, gap: 0.6, delay: 9 },
        { type: 'splitter', count: 6, gap: 1.2, delay: 20 },
      ] },
    ],
  },

2. In BUILD.md, Mr. Scott's decisions: in the Dec 2 balance line, change "W1-L4 Hard 0.60 with countScale 0.77" to "W1-L4 Hard 0.66 with its own Hard waves (S-47)". Then add: "W1-L4 Hard has its own wave list: a light opening so a student without an early Mega Forge can hold, and a Rift Splitter rush at the end of the Final Wave that a planned defense handles. Do not change it without Claude. (Claude, Dec 2, S-47)"
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-47: W1-L4 Hard wave list, balance 0.66, countScale removed."
4. This is the last prompt of the batch: remind Mr. Scott to sync to GitHub now (one sync covers S-46 and S-47).

Done when:
- Lint and build pass.
- Balance Lab, seed 101, World 1 Level 4:
  - Easy, Normal and Expert rows are the same as before (Easy 100%W / 91%A any 98%, Normal 100%W / 87%A any 61%, Expert 100%W / 89%A any 32%).
  - Hard, Starts at 80%: random plans win about 68%, best plan about 80% wins / 75% Anchor. Seed 101 is a lucky reading roll for this level, so these look easier than the true average; Claude judges the level from 8 rolls (random plans win 50%, Anchor about 78 to 82%).
```

CLAUDE TESTS AFTER: diff touches only w1-l4 (balance.hard, countScale gone, wavesByDifficulty.hard matches the list), BUILD.md and the log. wavevar/diag2 on the synced Studio repo reproduces seed 101 (68 / 80 / 75) and the 8-roll average.

---

## S-46: A level can have its own wave list for one difficulty

Status: tested (passed Dec 2, e9a3378; the BUILD.md sync rule step was missed, carried into S-48)
Goes with: CHECKLIST "Wave redesign" (needed by every cell in it)

Why: waves are shared by all four difficulties. Changing W1-L4's waves for Hard would also make its Expert far too easy (Lab robot: random plans win 49% against a 27% target). Same idea as countScale (S-40): a level can carry one extra setting for one difficulty.

```
Task S-46: let a level have its own wave list for one difficulty. Do only this task. No level gets a new list yet, so the game must play exactly as before.

Files to change: src/data/level1.ts (the LevelConfig type and one new helper only), src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/balance/bot.ts, src/components/RuneForgePanel.tsx, src/App.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's numbers and waves, src/data/intel.ts, creatures, defenders, costs, countScale, words, speech, audio, the tutorial, save data.

1. In the LevelConfig type in src/data/level1.ts, add an optional field next to countScale:
   // Optional wave list for one difficulty. Uses only creature types already in waves. Missing = use waves.
   wavesByDifficulty?: Partial<Record<DifficultyId, WaveDef[]>>;
2. In src/data/level1.ts, add and export:
   export function getLevelWaves(level: LevelConfig, difficulty: DifficultyId): WaveDef[] {
     return level.wavesByDifficulty?.[difficulty] ?? level.waves;
   }
3. Everywhere a battle, the Lab sim or the Lab bot reads level.waves, use getLevelWaves(level, difficulty) instead:
   - CanvasBattleEngine.ts: the wave start code (regular waves, Final Wave and Bonus Surge) and totalWaves in the battle snapshot.
   - sim.ts: startNextWave (regular and Bonus Surge) and chooseDefaultSmartSpec.
   - bot.ts: analyzeWaveThreats (add a difficulty parameter and pass it from every caller), computeWaveShardsEstimate, each planHorizon line, the random buyWave line, and maxPlanWave in runBalanceBot.
   - RuneForgePanel.tsx: estimateAverageWaveSeconds.
   - App.tsx: totalWaves in the starting battle snapshot.
4. Keep src/data/intel.ts reading level.waves. A difficulty's list may use only creature types that are already in level.waves, so the Intel cards stay correct.
5. countScale still applies on top of a difficulty's list (leave that code as it is).
6. In BUILD.md, Mr. Scott's decisions:
   a. Replace the line "Sync to GitHub after every build. (Nov 27)" with: "Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says 'Sync now' (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces 'sync after every build')"
   b. In section 1, change step 5 to: "After every build: if the prompt says Sync now, remind Mr. Scott to sync. Otherwise remind him to sync after the last prompt of the batch."
   c. In section 6, change the Push Reminder Rule the same way.
   d. Add: "A level may give one difficulty its own wave list (wavesByDifficulty). It uses only creatures already in the level's main waves, so Intel cards stay right. Claude designs these lists from the Balance Lab. (Claude, Dec 2, S-46)"
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-46: wavesByDifficulty and getLevelWaves; no level uses it yet."

Done when:
- Lint and build pass.
- No level has wavesByDifficulty yet, and battles look and play as before (wave count on the top bar is the same).
- BUILD.md has the new sync rule.
- No sync needed yet. Go straight on to S-47.
```

CLAUDE TESTS AFTER: BUILD.md sync rule changed in all three places; every battle, sim and bot read of level.waves goes through getLevelWaves (grep); intel.ts unchanged; Lab numbers unchanged on a W1-L4 run.

---

## S-43: World 2 Level 4 Normal a little harder

Status: tested (passed, Dec 2)
Goes with: Test 29 problem 1

```
Task S-43: change one balance number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, countScale, waves, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w2-l4, change balance.normal from 0.49 to 0.51. Keep easy 0.35, hard 0.30, expert 0.40 and countScale normal 0.77.
2. In BUILD.md, in Mr. Scott's decisions section, where the Dec 2 balance numbers list W2-L4 Normal 0.49, change it to 0.51. If that line is not there, add: "W2-L4 Normal balance is 0.51 with countScale 0.77. (Claude, Dec 2)"
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-43: W2-L4 Normal balance 0.51."

Done when:
- Lint and build pass.
- Balance Lab, seed 101, W2-L4 Normal shows about: random plans win 73%, best plan 100% wins / 73% Anchor.
```

CLAUDE TESTS AFTER: diff touches only those files; one balance number changed; that Lab cell matches.

---

## S-40: Fewer, tougher creatures setting (countScale), code only

Status: tested (Test 28; follow-up S-42)
Goes with: CHECKLIST Step 8 (W1-L4 Hard needs a wave change; six cells still off), Test 27

Why: health alone cannot fix W1-L4 Hard, W2-L4 Normal, W2-L5 Normal or W3-L2 Normal. Raising health makes good plans lose before random plans stop winning. Claude's Lab tests (Dec 2) found that fewer creatures with more health each (about the same total health) works: a careless build lets them through, a planned build still wins. This prompt adds the setting only. Nothing changes in the game until S-41 uses it.

```
Task S-40: add a per-level, per-difficulty creature count setting. Code only; no level uses it yet. Do only this task.

Files to change: src/data/level1.ts (LevelConfig type only), src/game/CanvasBattleEngine.ts, src/balance/sim.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's numbers, waves, balance values, DIFFICULTIES, Builder Mode dials, the Lab screen, words, speech, audio, the tutorial, save data.

1. In the LevelConfig interface in src/data/level1.ts, right under the balance field, add:
   // Per-level creature count scale for one difficulty. 1.0 = no change. Bosses are never scaled.
   countScale?: Partial<Record<DifficultyId, number>>;
2. In CanvasBattleEngine.ts, where each wave group's spawn count is worked out (the line with baseCount * diffCfg.countMult * dial.countPct), multiply by the level's count scale for the current difficulty:
   const levelCount = this.level.countScale?.[this.difficulty] ?? 1;
   count = Math.max(1, Math.round((baseCount * diffCfg.countMult * levelCount * dial.countPct) / 100));
   Bosses keep baseCount, as now. Splitter children (Rift Wisps from a Splitter) are not scaled.
3. Make the same change in src/balance/sim.ts at the matching line (baseCount * diffCfg.countMult * this.dial.countPct), so the Balance Lab plays exactly like the game. Keep the "Keep in sync with CanvasBattleEngine.ts" rule.
4. Add to "Mr. Scott's decisions" in BUILD.md: "When health alone cannot balance a level on one difficulty, Claude may set countScale (fewer, tougher creatures) for that difficulty. The game and the Balance Lab both read it. (Dec 2, S-40)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-40: countScale setting added (no level uses it yet)."

Done when:
- No level has countScale, so every level plays exactly as before. Spot check: W1-L4 Hard Wave 1 still sends 4 Rift Splitters and 10 Rift Bats.
- Lint and build pass.
```

CLAUDE TESTS AFTER: diff touches only the files above; both count lines match; Lab rerun at seed 101 matches the Dec 2 baseline on W1-L4 Hard (any 96%, best plan 100%W / 86%A).

---

## S-41: Balance numbers for the six cells still off (W1-L4 Hard included)

Status: tested (Test 28; follow-up S-42)
Goes with: CHECKLIST Step 8 (W1-L4 Hard wave change; "Opus picks numbers for the six cells still off"), Test 27

Why: Claude reran the Lab robot on eight rolls per cell (Dec 2). These six cells were more than 10 points from their "any plan wins" target. W1-L4 Hard was the biggest miss (71% of random plans won, target 49%).

```
Task S-41: change balance numbers on six level and difficulty cells. Data only. Do only this task. S-40 must already be built.

Files to change: src/data/level1.ts (only the balance and countScale lines of the levels below), BUILD.md, docs/SESSION-LOG.md.
Leave alone: all waves, all other levels and difficulties, startCrystals, DIFFICULTIES, prices, code, words, speech, audio, the tutorial.

Set exactly these values (other difficulties in each balance line stay as they are):
1. w1-l4 (Sunless Ruins): balance hard 0.50 -> 0.63. Add countScale: { hard: 0.77 }
2. w1-l5 (Thornking's Heart): balance hard 0.50 -> 0.48
3. w2-l4 (Crucible Bastion): balance normal 0.37 -> 0.49. Add countScale: { normal: 0.77 }
4. w2-l5 (The Furnace Core): balance normal 0.45 -> 0.56. Add countScale: { normal: 0.77 }
5. w3-l1 (Dawnbreak Terrace): balance normal 0.48 -> 0.44
6. w3-l2 (Stonewatch Pass): balance normal 0.35 -> 0.45. Add countScale: { normal: 0.77 }

Add to "Mr. Scott's decisions" in BUILD.md: "Dec 2 balance (Claude, S-41): W1-L4 Hard 0.63 with countScale 0.77; W1-L5 Hard 0.48; W2-L4 Normal 0.49, W2-L5 Normal 0.56 and W3-L2 Normal 0.45, each with countScale 0.77; W3-L1 Normal 0.44. Do not change these without Claude."

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-41: six balance cells set (Claude's Dec 2 Lab check)."

Done when:
- W1-L4 Hard Wave 1 sends 3 Rift Splitters and 8 Rift Bats (was 4 and 10). W1-L4 Normal Wave 1 still sends 4 and 10.
- W2-L4 Normal Wave 1 sends 4 Shieldbearers, 2 Forge Weavers and 8 Cinder Imps. W2-L4 Hard is unchanged.
- The Iron Warden still comes once in W2-L5 Waves 5 and 7 on Normal.
- In Builder Mode, the Balance Lab on these six cells (seed 101) shows about: W1-L4 Hard any 45%, best plan 90%W / 74%A; W1-L5 Hard any 49%, 100%W / 89%A; W2-L4 Normal any 78%, 100%W / 95%A; W2-L5 Normal any 47%, 100%W / 97%A; W3-L1 Normal any 59%, 100%W / 99%A; W3-L2 Normal any 65%, 100%W / 100%A.
```

CLAUDE TESTS AFTER: diff is only these six lines plus docs; spawn counts in the real engine headless; Lab cells match the numbers above. Then Mr. Scott plays W1-L4 Hard the way he did Nov 30.

---

## S-38: Tutorial cannot trap a student who cancels the Archer

Status: tested (Test 27, passed)
Goes with: Test 26 problem 1

```
Task S-38: fix a trap in the Level 1 tutorial. Do only this task.

Problem: at step 8, a right-click or two-finger tap on the battlefield cancels the Archer Tower selection. The Archer button is dimmed, so only Skip tutorial gets out.

Files to change: src/App.tsx (tutorial advancement), docs/SESSION-LOG.md.
Leave alone: right-click cancel outside the tutorial, all other tutorial steps and text, voice clips, balance, words, speech.

1. While the tutorial is on step 8 (advance "defenderPlaced"), if no defender has been placed and the build selection is no longer "archer", go back to step 7 so the Archer Tower button is spotlighted again.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-38: tutorial returns to step 7 if the Archer selection is cancelled."

Done when:
- At step 8, two-finger tap the battlefield: step 7 comes back, tapping Archer Tower returns to step 8, and placing it moves to step 9.
- Placing the tower normally still goes straight to step 9.
```

---

## S-39: Recorded voice for every word on the intel cards

Status: tested (Test 27, passed; Claude added the 145 new words to docs/word-ipa.json so check:audio shows 0)
Goes with: Test 26 problem 2

```
Task S-39: give every word on the intel cards a recorded Leda clip. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json, docs/SESSION-LOG.md.
Leave alone: all code, card text, existing clips and their timing, the UI sprite.

1. List every different English word in the does and beats text in src/data/intel.ts and in the creature names. Lowercase, punctuation removed, apostrophes kept (can't).
2. For each word with no entry under "en" in the words manifest, record it in Leda, one clear word, and add it under that exact lowercase key. About 130 words are missing. Do not replace any existing entry.
3. Batch the TTS requests. Keep 64 kbps mono. Keep this sync under 15 MB.
4. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-39: intel card words recorded in Leda."

Done when:
- Open Intel in Level 1 and tap "small", "comes" and "tower": Leda says each one, no robot voice.
- Forge words sound the same as before.
```

---

## S-37: Intel cards read aloud in Leda's recorded voice

Status: tested, passed (Test 26)
Goes with: CHECKLIST Step 7 (Mr. Scott found the robot voice on Read all, Dec 2)

Why: Read all on an intel card calls speakUI("intel-<creature id>"). No clip with that id exists in the UI manifest, so the game falls back to the browser's robot voice. Claude confirmed this in src/components/RiftIntelModal.tsx (handleReadAll) and src/lib/audio.ts (speakUI) at feddb6c. Adding the clips under those exact ids fixes it with no code change.

```
Task S-37: record the 13 intel card lines in the Leda voice. Do only this task.

Files to change: public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: all code, card text in src/data/intel.ts, the Intel button, the S-35 setting, word clips, cutscenes.

1. Generate these clips with Leda, the same calm, clear voice as the walkthrough and hero power lines. Say exactly the text after the colon, nothing added. The id is the text before the colon.
   intel-wisp: Rift Wisp. It is small and fast. It comes in big packs. Any tower can stop it.
   intel-thornback: Thornback. It is slow but tough. Thorns stop some arrows. Spike Pits and Golems hit it hard.
   intel-bramble: Bramble Stalker. It runs fast and hits hard. Frost does not slow it much. Use Ember Cannons and Archer Towers.
   intel-bat: Rift Bat. It flies over the trail. Spike Pits and Golems can't reach it. Archer Towers shoot it down.
   intel-splitter: Rift Splitter. When it falls, it makes two Wisps. Shock does not hurt it much. Ember Cannons burn it and the Wisps.
   intel-brute: Ironbark Brute. It is big and slow. Bark armor blocks some harm. Hit it hard and often. A Meteor cuts through the bark.
   intel-thornking: The Thornking. The Thornking rules the woods. Bark armor guards it. Frost slows it just a bit. Build a long line of towers. Save a Meteor for the king.
   intel-cinderimp: Cinder Imp. Cinder Imps dash down the trail in fast swarms. Frost only slows them a little. Archer Towers and Tesla Spires catch them quickly.
   intel-shieldbearer: Shieldbearer. Its huge shield blocks half of most tower damage. Arrows barely hurt it. The Rail Turret punches straight through the shield.
   intel-shrieker: Rift Shrieker. Shriekers fly over the trail in armored shells. Spike Pits and Golems can't touch them. Rail Turrets pierce their armor, and Archers help.
   intel-weaver: Forge Weaver. The Weaver heals the creatures around it. It also gives them a short shield. Fire barely burns it. Take out the Weaver first with Rail Turrets.
   intel-ironwarden: The Iron Warden. The Iron Warden rules the Foundry. It shields nearby creatures and calls in Cinder Imps. Fire and frost barely hurt it. Rail Turrets pierce its armor. Keep fast towers ready for the Imps.
   intel-galewraith: Gale Wraith. The Gale Wraith rides the wind. Every few seconds it dashes ahead in a burst of speed, but cold stops the dash. Shock and gravity barely hurt it. Chill it with a Frost Totem, because a cold Wraith cannot dash. Then burn it with Ember Cannons.
2. Before recording, check each line against src/data/intel.ts and the creature names in src/data/level1.ts. If any card text or name differs, record what the game shows and note the difference in the session log.
3. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with entries under "en" in public/assets/audio/ui/manifest.json using those exact ids. Do not shift or change any existing clip.
4. Run npm run check:audio (must show 0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-37: intel card Read all lines recorded in Leda."
```

Done when (Mr. Scott checks, then syncs):
1. Turn on Teacher Mode, then "Read intel cards aloud". Open Intel in a World 3 level and press Read all on two creatures: Leda reads them, no robot voice.
2. In a World 1 level, Read all on the Rift Wisp and the Thornking: Leda reads them.
3. Tap a single word on a card: it still speaks. Tell Claude if a tapped word sounds robotic.
4. Hero power and walkthrough voices sound the same as before.

CLAUDE TESTS AFTER:
- Only the UI sprite, UI manifest and session log changed; 13 new ids present; check:audio 0 problems; existing clip offsets unchanged.

---

## S-36: Level 1 becomes a spotlight tutorial with voice; Basic Training goes away

Status: tested (Test 26); one trap, fixed by S-38
Goes with: Mr. Scott's request, Dec 1, after his first student playtest ("do away with the basic training and just turn level one into great tutorials ... the screen is greyed out and the area you need to look at is spotlighted ... voice to walk them through paired with the text"); replaces the Nov 27 rule that the walkthrough runs inside Basic Training

Why: the first student playtest went well, and Basic Training is an extra step before the fun starts. Level 1 (Thornwood Edge) now teaches everything, one spotlight at a time, like Mr. Scott's Hold the Keep tutorial: the whole screen dims, one spot stays bright, and a voice reads the same words shown on the card. Students who are ahead get moved up by the teacher instead of by a placement test.

Placement (Claude's call, confirmed by Mr. Scott Dec 1): every student starts at World 1 Level 1, since the easier levels build confidence and teach how the game works. A new Teacher Mode setting opens levels up to a chosen level for a student who is ahead. The placement code stays in the files, unused, so it can come back.

```
Task S-36: turn World 1 Level 1 into a spotlight tutorial with voice, and take Runner Basic Training out of the student path. Do only this task.

Files to add or change:
- NEW src/components/SpotlightTutorial.tsx (the dim layer, the bright cutout, the card)
- NEW src/data/tutorial.ts (the 15 steps below, English and Spanish)
- src/App.tsx (start, advance, skip, replay; remove the old WALKTHROUGH_STEPS card)
- src/components/BattleHUD.tsx (a data-tut="..." attribute on each target listed below; remove the old walkthrough card and its pulse rings)
- src/game/CanvasBattleEngine.ts (a small exported helper that returns screen boxes for battlefield targets, and a tutorial freeze)
- src/components/TitleScreen.tsx, src/lib/metrics.ts, src/components/SettingsModal.tsx (Basic Training removal, teacher starting level, Replay tutorial)
- src/data/level1.ts (w1-l1 hasWalkthrough true) and src/data/placement.ts (hasWalkthrough false; otherwise leave the file alone)
- public/assets/audio/tts-cache/ (15 new Leda clips)
- docs/SESSION-LOG.md and BUILD.md (decisions below)

Leave alone: word lists, runes, speech checking, voice fits, balance, waves, prices, creature stats, the Loadout and Intel panels, the Balance Lab, the intro video file, the miss instruction card.

1. TAKE BASIC TRAINING OUT
- Title screen: remove the Runner Basic Training strip and the Start Basic Training and Retake Basic Training buttons. The main start button starts the selected level. Change the locked-level line "Pass earlier skills in Runner Basic Training or seal the prior level to open ..." to "Win the level before this one to open ...".
- Level select and the world map never show the placement level.
- getUnlockedLevelIds: start from w1-l1 only (drop 'placement'). Keep reading progress.placement.unlockedLevelIds so no student loses levels they already opened.
- The intro video (rift-intro.mp4) now plays the first time a student starts World 1 Level 1 on this device, then the battle opens with the tutorial. Keep any existing Watch Intro or replay button working.
- Do not delete src/data/placement.ts, the placement report code or the placement types. They stay unused.
- Teacher note: leave out the placement report lines when there is no placement data.

2. TEACHER STARTING LEVEL
- In Teacher Mode settings, add "Starting level" with a dropdown of every campaign level in order. Default: World 1, Level 1.
- Choosing a level opens every level up to and including it on this device. It never locks a level that is already open.
- Students never see this setting.

3. THE SPOTLIGHT (SpotlightTutorial)
- A layer over the whole game. Everything is dimmed (black at about 72%) except one rounded cutout around the current target, padded about 12 px, with a soft amber glow ring that pulses slowly.
- Only the cutout and the tutorial card take clicks and taps. Taps anywhere else do nothing.
- The cutout follows its target when the window resizes or the target moves. Read the box every animation frame while a step is open.
- HUD targets: find them by data-tut attribute (getBoundingClientRect). Battlefield targets (spawn, anchor, a stretch of trail, open ground beside the trail, a placed defender): get a screen box from a new exported helper in CanvasBattleEngine, for example getTutorialTargetRect(name).
- If a target is missing (for example no Intel button), skip that step.
- The card sits beside the cutout on the side with the most room and never covers the cutout. It shows "Step X of 15", the step text in large high-contrast Lexend (or OpenDyslexic when chosen), the Spanish text under it in smaller cyan when Spanish captions are on, a speaker button to replay the voice, and a Next button only on steps that use Next.
- A small "Skip tutorial" button sits in the top right corner during every step. It opens an in-game Yes/No box (never a browser confirm). Yes removes the tutorial and the battle runs normally.
- Must fit at 1366 x 768 and at 1093 x 614 (Chromebook at 125% zoom) with nothing cut off.

4. THE VOICE
- Each step's text is spoken in Leda when the step opens, through audioManager.speakNarration with ids tut.01 to tut.15. The words spoken are exactly the words on the card.
- Pre-record the 15 clips into public/assets/audio/tts-cache/ (64 kbps mono mp3, the same way as other cached clips) so the tutorial never spends live TTS quota.
- A new step stops the old step's voice. The voice never plays over a word reading or a sound button: word audio wins, and the step voice waits until it ends.
- The speaker button replays the step voice. The volume slider controls it like other narration.
- When Spanish captions are on, a small tap-to-hear button plays the Spanish line (live TTS is fine for Spanish, as the old walkthrough did).

5. THE BATTLE DURING THE TUTORIAL
- No creatures move and the wave timer does not run until step 15 sends Wave 1. The Forge, building, upgrading and selling all work.
- Crystals earned in the tutorial count. Words read in the tutorial count toward the Rift Locks (decided Nov 27). A missed word shows the normal miss instruction card; the tutorial waits under it.
- The tutorial runs by itself the first time a student plays World 1 Level 1 on this device. Save tutorialDone when it finishes or is skipped. Restarting the level does not replay it.
- Settings gets a "Replay tutorial" button (students can see it). It restarts World 1 Level 1 with the tutorial.

6. THE 15 STEPS (src/data/tutorial.ts). Use this text exactly.

| # | Spotlight (data-tut or battlefield target) | English text (card and voice) | Spanish caption | Moves on when |
|---|---|---|---|---|
| 1 | spawn (battlefield) | Welcome, Runner. Creatures come out of the rift right here. | Bienvenido, Runner. Las criaturas salen de la grieta justo aquí. | Next |
| 2 | anchor (battlefield) | They follow the trail to your Rift Anchor. Do not let them reach it. | Siguen el camino hasta tu Ancla de la Grieta. No dejes que lleguen. | Next |
| 3 | anchor-health (top bar) | This shows your Anchor's health. If it hits zero, you lose the level. | Esto muestra la salud de tu Ancla. Si llega a cero, pierdes el nivel. | Next |
| 4 | crystals (top bar) | These are your crystals. You spend them to build defenders. | Estos son tus cristales. Los usas para construir defensores. | Next |
| 5 | forge (Rune Forge panel) | This is the Rune Forge. Read words here to earn crystals. | Esta es la Forja de Runas. Lee palabras aquí para ganar cristales. | Next |
| 6 | forge-controls (Say It and sound buttons) | Press Say It and read the word out loud. Or tap each sound, then press Forge. | Presiona Say It y lee la palabra en voz alta. O toca cada sonido y luego presiona Forge. | One word forged right |
| 7 | def-archer (bottom bar) | Nice reading! Now tap the Archer Tower. | ¡Buena lectura! Ahora toca la Torre de Arqueros. | Archer selected |
| 8 | open-ground (battlefield, beside the first bend) | Tap open ground beside the trail. Green means you can build there. | Toca el terreno libre junto al camino. Verde significa que puedes construir ahí. | One defender placed |
| 9 | def-spike (bottom bar, then the trail) | Spike Pits go on the trail. Tap Spike Pit, then tap the trail. | Las trampas de púas van en el camino. Toca Spike Pit y luego toca el camino. | Spike Pit placed, or Next if crystals are short |
| 10 | placed-archer (battlefield) | Tap your Archer Tower. You can make it stronger, or sell it to build somewhere else. | Toca tu Torre de Arqueros. Puedes hacerla más fuerte o venderla para construir en otro lugar. | Its popup opens, then Next |
| 11 | defender-bar (bottom bar) | More defenders are here. Each one is good against different creatures. | Aquí hay más defensores. Cada uno es bueno contra criaturas diferentes. | Next |
| 12 | intel-button (bottom bar; skip if missing) | Tap Intel to see the creatures in this level and what beats them. | Toca Intel para ver las criaturas de este nivel y qué las vence. | Next |
| 13 | locks (left side) | Read words right to fill the Rift Locks. Full locks open the final wave. | Lee bien las palabras para llenar los Candados de la Grieta. Los candados llenos abren la ola final. | Next |
| 14 | hero-powers (top bar, with the volume slider in the same cutout if they sit together; otherwise powers only) | When these glow, tap them for a big boost. Turn the sound up or down here. | Cuando brillen, tócalos para un gran impulso. Sube o baja el sonido aquí. | Next |
| 15 | wave-button (top bar) | Ready? Tap here to send the first wave. Keep reading during the battle to earn more crystals. | ¿Listo? Toca aquí para enviar la primera ola. Sigue leyendo durante la batalla para ganar más cristales. | Wave 1 sent; the tutorial ends |

If the volume slider is not near the hero powers, drop "Turn the sound up or down here." from step 14 (card and voice) and its Spanish sentence.

7. REMOVE THE OLD WALKTHROUGH
- Remove WALKTHROUGH_STEPS, the small purple walkthrough card in BattleHUD, its Show/Hide Walkthrough button and the tutorial pulse rings. Leave SPANISH_WALKTHROUGH_STEPS in ellSpanish.ts if anything else uses it; otherwise remove it too.

8. HOUSEKEEPING
- Run npm run lint and npm run build and fix anything they report.
- docs/SESSION-LOG.md entry: "S-36: Level 1 spotlight tutorial with Leda voice; Basic Training removed from the student path; Teacher Mode starting level."
- In BUILD.md "Mr. Scott's decisions", replace the Nov 27 line "the guided walkthrough tutorial now runs inside Runner Basic Training ..." with: "World 1 Level 1 is the tutorial: dimmed screen, one spotlighted spot, Leda voice reading the same words as the card. Runner Basic Training is out of the student path; its code stays unused. Every student starts at World 1 Level 1; the teacher can open levels up to a chosen level in Teacher Mode. (Dec 1)" Also update the Nov 27 intro video note: the intro now plays the first time World 1 Level 1 starts.

Done when:
- A fresh device (cleared site data) shows no Basic Training anywhere. Start goes to the intro video, then World 1 Level 1 with step 1 spotlighted and spoken.
- All 15 steps run in order, each with the right spot bright and everything else dim, and taps outside the bright spot do nothing.
- Each step's voice matches its card word for word, never talks over a word reading, and stops when the next step opens.
- No creature moves before step 15. Wave 1 starts when the wave button is tapped in step 15.
- Skip tutorial asks Yes/No, then the battle plays normally. Restarting the level does not replay it. Replay tutorial in Settings does.
- Teacher Mode Starting level opens levels up to the one picked and never locks an open level.
- Everything fits at 1093 x 614. Spanish captions show under each step when turned on.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Fresh profile in headless Chrome at 1366 x 768 and 1093 x 614: screenshot every step; check the cutout sits on the right target and the card never covers it.
- Click outside the cutout on each step and confirm nothing happens; confirm creature positions do not change before step 15.
- Check the 15 tts-cache clips exist, are Leda, and match the step text (listen to a sample).
- Saved progress with an old placement: those levels stay open. Teacher starting level opens the right set.
- Console clean. Balance Lab still runs.

---

## S-35: Teacher setting "Read intel cards aloud"

Status: built (feddb6c). Setting works, but Read all used the robot voice; fixed by S-37
Goes with: ARSENAL.md section 2 item 4 (approved Nov 22); hard rule "Every word can be heard" (intel cards are the approved exception, and this setting keeps the read-aloud accommodation)

Why: students whose IEP lists read-aloud, or whose EB plan calls for it, must still get full audio on intel cards in every world.

```
Task S-35: add the teacher setting "Read intel cards aloud". Do only this task.

Files to change: the settings type and default settings (where spokenRunes or other teacher-only settings live), src/components/SettingsModal.tsx (teacher mode section only), src/components/RiftIntelModal.tsx (audio rule only), docs/SESSION-LOG.md, BUILD.md decisions.
Leave alone: card text, the Intel button, pause behavior, speech checking, words, balance, save data format other than adding this one setting.

1. Add a boolean setting readIntelAloud, default false, saved with the other settings. Old saves without it load as false.
2. In Settings, teacher mode only (behind the teacher lock), add a toggle:
   Label: "Read intel cards aloud"
   Help line: "For students with read-aloud on their IEP or EB plan. Intel cards keep Read all and tap-a-word in every world."
   Spanish help line (when Spanish captions are on): "Para estudiantes con lectura en voz alta en su IEP o plan EB. Las tarjetas de Intel mantienen Leer todo y tocar una palabra en todos los mundos."
3. In RiftIntelModal: when readIntelAloud is true, every world gets Read all plus tap-a-word. When false, keep the S-34 rule (Worlds 1 and 2 both, Worlds 3 and 4 tap only, World 5 and up none).
4. Students cannot see or change this toggle outside teacher mode.
5. Add to "Mr. Scott's decisions" in BUILD.md: "Teacher setting Read intel cards aloud, off by default, gives full card audio in every world (accommodation)."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- The toggle shows only in teacher mode and is off on a fresh save and an old save.
- With it on, a W3 card shows Read all. With it off, a W3 card shows no Read all but words still tap to speak.
- Everything from S-34 still works. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Toggle hidden for students, present in teacher mode, default off, saved across reload; W3 card Read all appears only when on.

---

## S-34: Rift Intel button beside Loadout, with a card for each creature

Status: tested by Mr. Scott (Dec 2: good)
Goes with: Mr. Scott's request, Dec 1 ("a thing like the loadout screen right beside it ... a card for each type"); CHECKLIST "Creature intel cards that fade audio by world"; ARSENAL.md section 2 (reading levels and audio fade, approved Nov 22)

Why: students win by matching towers to creatures, but nothing in the game tells them what each creature does. The card text is the reading: short in World 1, longer by World 3, per the ARSENAL.md grade ramp. Claude checked every fact on the cards against the Studio code at 2a13cec (CREATURES in src/data/level1.ts and the creature abilities in CanvasBattleEngine.ts).

```
Task S-34: add a Rift Intel button and creature cards. Do only this task.

Files to add or change:
- NEW src/data/intel.ts (card text below)
- NEW src/components/RiftIntelModal.tsx
- src/App.tsx (the button beside Loadout, open and close state, pause while open)
- A small exported helper so the card picture uses the same drawing code as the battlefield (for example drawCreaturePortrait(ctx, type, size) beside drawCreatureSprite in src/game/CanvasBattleEngine.ts). No new image files.
- docs/SESSION-LOG.md, and add this rule to "Mr. Scott's decisions" in BUILD.md: "Rift Intel button beside Loadout shows a card for every creature in the level (Dec 1). Card audio follows ARSENAL.md: Read all plus tap a word in Worlds 1 and 2, tap a word only in Worlds 3 and 4, no audio from World 5 on."

Leave alone: CREATURES stats, waves, balance, prices, the Loadout modal itself, speech checking, word lists, the Forge, voice fits, save data, the Balance Lab.

1. THE BUTTON
- In the bottom defender bar, put a button right beside the Loadout button, same size and shape. Label "Intel", icon ScanEye (lucide), rose colors (border-rose-400/75, bg-rose-950/55, text-rose-200).
- It shows in every battle, including levels where the Loadout button is hidden (then it sits where Loadout would be).
- Tooltip: "See the creatures in this level".

2. THE PANEL (RiftIntelModal)
- Same look and size as the Loadout modal, with a rose border. Escape, the X button and tapping outside close it.
- Opening it pauses the battle. Closing it un-pauses only if the battle was running when it opened.
- Header: small label "RIFT INTEL", title "Creatures in This Level", line "Tap a creature to read its card."
- When Spanish captions are on, add under the line: "Toca una criatura para leer su tarjeta."
- Below: a grid of tiles, one per creature type that appears in this level's waves (include bonus and Final Waves, on the current difficulty), in the order they first appear. Each tile: the creature picture (about 72 px) and its name. Bosses get a small gold "BOSS" tag.
- Tapping a tile opens that creature's card inside the same panel, with a "Back" button to the grid.

3. THE CARD
- Big picture (about 140 px), the name in large Lexend (or OpenDyslexic when chosen), then two parts with headings "What it does" and "What beats it", using the text from intel.ts exactly.
- Text is large and high contrast, Lexend or OpenDyslexic, same as Forge words.
- When Spanish captions are on, show the Spanish text from intel.ts under each English part, smaller, in cyan, like other Spanish captions.
- No defender pictures on the card. Defender names appear in the text only.

4. AUDIO (by the world of the current level: w1 = World 1, and so on)
- Worlds 1 and 2: a "Read all" button reads the English card text with sound.speakUI('intel-' + creature id, full text). Every English word is also a button: tap it to hear that word with sound.speakWord(word).
- Worlds 3 and 4: tap a word only. No Read all button.
- World 5 and up: no card audio (the teacher setting in S-35 will turn it back on).
- Tapping a word or Read all stops any card audio already playing. No narrator speaks when the panel opens.

5. THE CARD TEXT (put in src/data/intel.ts keyed by creature id; copy exactly)

wisp (Rift Wisp)
 Does: It is small and fast. It comes in big packs.
 Beats: Any tower can stop it.
 ES does: Es pequeño y rápido. Llega en grupos grandes.
 ES beats: Cualquier torre lo puede detener.

thornback (Thornback)
 Does: It is slow but tough. Thorns stop some arrows.
 Beats: Spike Pits and Golems hit it hard.
 ES does: Es lento pero fuerte. Sus espinas detienen algunas flechas.
 ES beats: Los Spike Pits y los Golems le hacen mucho daño.

bramble (Bramble Stalker)
 Does: It runs fast and hits hard. Frost does not slow it much.
 Beats: Use Ember Cannons and Archer Towers.
 ES does: Corre rápido y golpea fuerte. El hielo casi no lo frena.
 ES beats: Usa Ember Cannons y Archer Towers.

bat (Rift Bat)
 Does: It flies over the trail. Spike Pits and Golems can't reach it.
 Beats: Archer Towers shoot it down.
 ES does: Vuela sobre el camino. Los Spike Pits y los Golems no lo alcanzan.
 ES beats: Las Archer Towers lo derriban.

splitter (Rift Splitter)
 Does: When it falls, it makes two Wisps. Shock does not hurt it much.
 Beats: Ember Cannons burn it and the Wisps.
 ES does: Cuando cae, se convierte en dos Wisps. Los rayos casi no le hacen daño.
 ES beats: Los Ember Cannons lo queman a él y a los Wisps.

brute (Ironbark Brute)
 Does: It is big and slow. Bark armor blocks some harm.
 Beats: Hit it hard and often. A Meteor cuts through the bark.
 ES does: Es grande y lento. Su armadura de corteza bloquea parte del daño.
 ES beats: Golpéalo fuerte y seguido. Un Meteor atraviesa la corteza.

thornking (The Thornking)
 Does: The Thornking rules the woods. Bark armor guards it. Frost slows it just a bit.
 Beats: Build a long line of towers. Save a Meteor for the king.
 ES does: The Thornking gobierna el bosque. Una armadura de corteza lo protege. El hielo lo frena solo un poco.
 ES beats: Construye una larga fila de torres. Guarda un Meteor para el rey.

cinderimp (Cinder Imp)
 Does: Cinder Imps dash down the trail in fast swarms. Frost only slows them a little.
 Beats: Archer Towers and Tesla Spires catch them quickly.
 ES does: Los Cinder Imps corren por el camino en grupos rápidos. El hielo solo los frena un poco.
 ES beats: Las Archer Towers y las Tesla Spires los atrapan rápido.

shieldbearer (Shieldbearer)
 Does: Its huge shield blocks half of most tower damage. Arrows barely hurt it.
 Beats: The Rail Turret punches straight through the shield.
 ES does: Su gran escudo bloquea la mitad del daño de casi todas las torres. Las flechas casi no le hacen daño.
 ES beats: La Rail Turret atraviesa el escudo.

shrieker (Rift Shrieker)
 Does: Shriekers fly over the trail in armored shells. Spike Pits and Golems can't touch them.
 Beats: Rail Turrets pierce their armor, and Archers help.
 ES does: Los Shriekers vuelan sobre el camino con caparazones blindados. Los Spike Pits y los Golems no los alcanzan.
 ES beats: Las Rail Turrets atraviesan su armadura, y los Archers ayudan.

weaver (Forge Weaver)
 Does: The Weaver heals the creatures around it. It also gives them a short shield. Fire barely burns it.
 Beats: Take out the Weaver first with Rail Turrets.
 ES does: El Weaver cura a las criaturas a su alrededor. También les da un escudo corto. El fuego casi no lo quema.
 ES beats: Elimina primero al Weaver con Rail Turrets.

ironwarden (The Iron Warden)
 Does: The Iron Warden rules the Foundry. It shields nearby creatures and calls in Cinder Imps. Fire and frost barely hurt it.
 Beats: Rail Turrets pierce its armor. Keep fast towers ready for the Imps.
 ES does: The Iron Warden gobierna la Fundición. Protege a las criaturas cercanas y llama a Cinder Imps. El fuego y el hielo casi no le hacen daño.
 ES beats: Las Rail Turrets atraviesan su armadura. Ten torres rápidas listas para los Imps.

galewraith (Gale Wraith)
 Does: The Gale Wraith rides the wind. Every few seconds it dashes ahead in a burst of speed, but cold stops the dash. Shock and gravity barely hurt it.
 Beats: Chill it with a Frost Totem, because a cold Wraith cannot dash. Then burn it with Ember Cannons.
 ES does: The Gale Wraith viaja con el viento. Cada pocos segundos se lanza hacia adelante con mucha velocidad, pero el frío detiene el impulso. Los rayos y la gravedad casi no le hacen daño.
 ES beats: Enfríalo con un Frost Totem, porque un Wraith frío no puede lanzarse. Luego quémalo con Ember Cannons.

If any creature in CREATURES has no entry here, show its name and picture with the line "Intel coming soon." and log a console warning. Do not write new card text yourself.

6. HOUSEKEEPING
- Run npm run lint and npm run build. Fix anything they flag.
- Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- An "Intel" button sits beside Loadout in every battle, W1-L1 through W3-L2, and shows on levels with no Loadout button.
- W1-L1 shows exactly two tiles: Rift Wisp and Thornback. W2-L5 shows seven, with BOSS on The Iron Warden.
- Each card shows the picture, name and the exact text above. Spanish lines show only when Spanish captions are on.
- Opening the panel during a wave freezes the battle; closing it resumes. Opening it while already paused leaves it paused after closing.
- W1 and W2 cards have Read all and tappable words. W3 cards have tappable words and no Read all.
- Escape, X and tapping outside all close the panel.
- Battle, Forge, speech checking, Loadout and save data work as before. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Headless at 1366 x 768 and 1093 x 614: button present on all 12 levels, tile lists match each level's waves, panel pauses and resumes, no console errors.
- Card text in the build matches this prompt word for word (script compare against intel.ts).
- Reading check of the English card text against the ARSENAL.md grade targets.
- Mr. Scott checks by hand: Read all and tapped words play audio; pictures look like the battlefield creatures.

---

## S-33: The wave button says which wave, in plain words

Status: cancelled (Nov 30). Mr. Scott ran it in AI Studio, did not sync, and undid it: he likes the old button font and look. What he wanted was the level shown on screen so Claude can tell which level a screenshot is from. Do not run.
Goes with: Mr. Scott's request, Nov 30 ("add the wave somewhere on the screen")

Why: between waves the top bar button reads "W2 · 8w Send now". Students will not know that W2 means Wave 2 or that 8w means 8 more words before it starts, and there is no total, so nobody knows how far into the level they are. During a wave it reads "Wave 3" with no total. Claude read this in src/components/BattleHUD.tsx at 8656304.

```
Task S-33: show the wave number and total in plain words on the top bar. Do only this task.

File to change: src/components/BattleHUD.tsx (the wave button and the in-wave wave label only), plus docs/SESSION-LOG.md.
Leave alone: wave timing, wordsUntilWave, Send now behavior, the Finish button, bonus waves logic, speech, words, balance, save data.

1. Use the HUD snapshot's totalWaves for the total. If totalWaves does not count the Final Wave, add 1 so the Final Wave is the last number (a level with 5 waves plus the Final Wave shows "of 6").
2. Between waves (build or between phase), the button text becomes:
   Normal wave: "Wave 2 of 6 · 8 words" then "Send now" as today.
   Last word before the wave: "Build first! Wave 2 of 6 · 1 word".
   Final Wave next: "Final Wave · 8 words".
   Bonus: "Bonus 1 of 3 · 8 words".
   Use "word" when the number is 1, "words" otherwise.
3. During a wave the label becomes "Wave 3 of 6" (Final Wave and Bonus labels stay as they are, with "of" in place of "/").
4. The top bar must still fit on one line at 1093 x 614 (Chromebook at 125% zoom) and 1366 x 768. If it does not fit at 1093 wide, use "Wave 2/6 · 8 words" at that width only.
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-33: wave button shows Wave X of Y and words in plain words."
```

Done when (Mr. Scott checks, after syncing):
1. Before Wave 1 the button reads "Wave 1 of ..." with the right total for that level.
2. During a wave the top bar shows "Wave 2 of ..." (or whichever wave is running).
3. On a Chromebook the top bar still fits on one line.

CLAUDE TESTS AFTER:
- Diff touches only BattleHUD.tsx wave text and the log.
- Screenshot the top bar at 1093 x 614 and 1366 x 768.

---

## S-32: Rift Locks start empty every time a level starts

Status: tested (code read, Dec 2; built 2a13cec)
Goes with: CHECKLIST Step 5f (Mr. Scott's request, Nov 30)

Why: Rift Locks are saved per level on the device, and starting a level does not reset them. The lock bonus pays only when a lock goes from open to filled, so a replay earns no bonus. Claude confirmed this by reading the Studio code at 8656304 (not by playing it). Mr. Scott first asked for a reset after a loss, then chose a reset on every start. Only this version should be built.

```
S-32: Rift Locks start empty every time a level starts

PASTE INTO AI STUDIO:
Why: Rift Locks stay saved on the device, so on a replay the student cannot earn the lock bonus again.

This replaces any earlier S-32 rule that reset locks only after a loss. If that rule was already built, remove its win or loss check and any matching line in BUILD.md.

Change only src/App.tsx, plus BUILD.md and docs/SESSION-LOG.md.

1. In src/App.tsx, in the effect that creates the new BattleEngine for a battle, before the engine's starting lock state is worked out: for every campaign level (not placement), call clearPatternLocks(progressRef.current, undefined, lv.id). Do this every time, whether the last attempt was a win, a loss, unfinished, or there was no earlier attempt. Put the result in progressRef.current and pass it to setProgress.
2. Use this up-to-date progress (progressRef.current) in the getPatternLocks call that sets engine.setLocksReady, so the engine and the lock bar both start with open locks.

Rules:
- Reset only the locks for the level being started. Do not change other levels' locks, progress.patterns (overall reading history), totalForged, battles, stars or wins.
- Do not clear anything when a battle ends. The results screen and Teacher Note must still show the locks from that attempt.
- Locks must not reset during a battle that is still running, including between waves, when paused, or during bonus waves.
- Do not change the lock bonus amount, lock requirements, balance numbers or Teacher Mode tools.

Run npm run lint and npm run build and fix anything they report. Add to "Mr. Scott's decisions" in BUILD.md: "Rift Locks start empty every time a level is started or restarted, so the lock bonus can be earned again. (Nov 30)" Add a docs/SESSION-LOG.md entry: "S-32: Rift Locks reset every time a level starts."
```

Done when (Mr. Scott checks, then syncs):
1. Fill a lock and lose. The results screen still shows the lock progress. Press Play Again: the locks are empty.
2. Fill a lock again: the +100 crystal bonus pays.
3. Fill a lock, leave before the battle ends, start that level again: the locks are empty.
4. Replay a level already won: the locks are empty.
5. In one battle, pause and play into the next wave: filled locks stay filled.

The title screen may still show the last locks until the level starts.

CLAUDE TESTS AFTER:
- Only src/App.tsx, BUILD.md and the Studio session log changed; lint and build pass.
- Seed saved filled locks on two levels, start one: only that level's locks clear, and progress.patterns, battles, stars and wins are unchanged.
- Opening Settings or other overlays during a battle does not reset the locks.

---

## S-31: Speak mode catches wrong vowels Azure is sure about

Status: tested (8656304, Nov 30; replay of both fixtures matches Claude's test exactly)
Goes with: Test 23 (Mr. Scott's mic test after S-29, Nov 30), problem 1

Why: After S-29, Mr. Scott's second test showed that vowel mistakes between neighbors still pass: peg read as "pig" (twice), beg as "big" and "bag", rip as "rep", mix as "max" and "mex". In each, Azure's first vowel guess was the wrong vowel at 95 or higher, and the right vowel was weak (under 80) or not near the top. The game let them through because Azure's overall score for the vowel stayed above 60. The same test turned away a correct "net" where Azure could not split short e from short a (a 100, e 95). Claude replayed both of his test files (116 tries) with this change: all 7 vowel misreads now miss, the correct "net" passes, and nothing else changes, in plain, grace and Spanish L1 modes. Reading call (Claude): a short vowel is the heart of a CVC word, so a confident wrong vowel must fail. Vowels after j, ch, sh and y are left alone, because those sounds pull the vowel forward in Azure's ear (a correct "jut" looked like "jet").

```
S-31: Speak mode catches wrong vowels Azure is sure about

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these changes inside scoreAzureWord.

1. Just before the line "const vowelPass =", add:
     const vowelCands = bestList.filter((b) => VOWELS.includes(b.p));
     const targetCand = vowelCands.find((b) => ok.includes(b.p));
     const targetCandScore = targetCand ? targetCand.score || 0 : 0;
     const targetRank = targetCand ? vowelCands.indexOf(targetCand) : 99;
     const prevSound = vi > 0 ? ph[vi - 1].p : '';
     const palatalBefore = ['dʒ', 'tʃ', 'ʃ', 'j', 'ʒ'].includes(prevSound);
     const sureOtherVowel =
       !isRune && !offGuess && topOther && !relaxedShortIOK && !spanishShortIOK && !palatalBefore &&
       (bestList[0]?.score || 0) >= 95 &&
       (targetCandScore < 80 || targetRank >= 2);
     const closeSecond = !isRune && !offGuess && topOther && targetRank === 1 && targetCandScore >= 90;

2. Change the vowelPass statement so it reads:
     const vowelPass =
       !heardDroppedSilentE &&
       !sureOtherVowel &&
       (offGuess
         ? topOK || runeSecondOK || spanishShortIOK
         : spanishShortIOK ||
           (topOK && vs >= 10) ||
           relaxedShortIOK ||
           (vs >= vowelMin && !(topOther && vs < vowelClearMiss && !closeSecond)));
   Keep every other part of that statement exactly as it is now.

3. A sureOtherVowel miss uses the existing vowel_swap diagnostic branch (it already runs when vowelPass is false), so the readout shows the vowel Azure heard. No new diagnostic kind.

The numbers 95, 80 and 90 are fixed. Voice fits, Mic Grace and voice profiles do not change them, but a vowel a student's saved voice profile allows still counts as right (it is in ok).

Leave everything else alone: the S-29 consonant swap rule and glitch redo, S-30 voice fit changes, digraph rules, silent e rule, nasal rules, rune rules, SPEECH_SCORE_CONFIG numbers, Chrome fallback, Mic Grace, Spanish L1 fit, tap mode, crystals and save data.

4. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a short vowel word when Azure's first vowel guess is a different vowel at 95 or higher and the right vowel scores under 80 or is not in its top two, unless the vowel follows j, ch, sh or y. When the right vowel is a close second (90 or higher), it is not called a swap. (Claude, Nov 30, from Mr. Scott's second mic test)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-31: sure wrong vowel check in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on, Level 3):
1. Read "peg" as "pig", "beg" as "bag", "rip" as "rep", "mix" as "max". Each one misses.
2. Read every Level 3 word correctly once. Nothing misses.
3. Read a few Level 2 short u words correctly, including "jut" and "jub". They pass.

CLAUDE TESTS AFTER:
- The diff touches only scoreAzureWord, BUILD.md and the session log.
- Replay both fixtures (mic-fixtures/2026-11-30.json and 2026-12-01.json) with mic_replay.mts in plain, grace and Spanish modes. Expected: the 7 vowel misreads in 2026-12-01 miss, the 00:00:37 "net" passes, nothing else changes.

---

## S-30: Voice fits can never switch the checker off; consonant misses never open Voice Check

Status: tested (24a1063, Nov 30; diff checked; a fit saved for "map" no longer accepts "map" text)
Goes with: Test 22, problem 2

Why: When a student saves a word fit in Voice Check after an Azure miss, the game saves the text Azure "heard". With Azure, that text is always the target word itself (Azure scores against the word; it never writes down what was said). From then on every reading of that word passes, right or wrong, because Azure's text always matches. Mr. Scott decided voice fits stay on (Nov 29); this keeps them on and closes the hole. Also, a consonant swap from S-29 should not count toward Voice Check, since Voice Check tunes vowels and a fit saved there would loosen the vowel for no reason.

```
S-30: Voice fits can never switch the checker off; consonant misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/lib/speech.ts, in saveWordVoiceOverride, after "const tokens = normTokens(heardText).filter((t) => t.length >= 2);" drop any token equal to the word itself: filter out t === key. If no tokens and no heardIpa are left, return null as today.
2. In matchesWordVoiceOverride, skip any accepted token equal to the target word (lowercase), so fits saved before this change stop matching everything. The heardIpa match stays.
3. In matchesWordVoiceOverride, add a fourth optional parameter diagnosticKind?: string. If it is 'consonant', return null. In the Azure result handling, pass scored.diagnostic?.kind as that argument where learnedWordMatch is computed.
4. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], also skip the count when res.diagnostic?.kind === 'consonant' (same as rune misses today). The miss still shows normal feedback and retry and counts in stats.
5. Leave everything else alone: Voice Check, Mic Grace, voice profiles, Spanish L1 fit, the S-29 rules, tap mode, crystals, save data.
6. Add to the Mr. Scott's decisions list in BUILD.md: "A word voice fit never accepts the target word's own text, so it can widen the checker for a student's voice but never switch it off. Consonant swap misses do not count toward Voice Check. (Claude, Nov 30)"
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-30: word voice fits cannot accept everything; consonant misses skip Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Miss a short a word three times on the vowel ("map" as "mop"): Voice Check still opens.
2. Miss "let" three times as "led": Voice Check does not open.
3. In Voice Check, save a word fit for "map". Then read "map" as "mad": it still misses.

CLAUDE TESTS AFTER:
- The diff touches only the listed functions.
- Unit check: saveWordVoiceOverride('map', 'map', 'æ') stores no "map" token; matchesWordVoiceOverride('map', ['map']) returns null.

---

## S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

Status: built (e063468; Claude checked Nov 30: only listed files, lint and build pass, replay of 78 tries matches expected in plain, grace and Spanish L1 modes; mic-test.html rebuilt; Mr. Scott's mic check pending)
Goes with: Test 22 (Mr. Scott's mic test, Nov 30), problems 1 and 3

Why: In Mr. Scott's mic test he misread Level 3 words on purpose and nearly all passed. Every one had the right vowel and a wrong consonant (let read as "led", dig as "big", pin as "pim"). Azure heard the wrong sound clearly (for "let" it rated d at 100 and t at 22), but the game checks consonants only with a floor of 8 and an average of 35, so the word passed. Claude replayed all 78 of his tries through the game's own scoring code with this change: it catches 10 of his planted errors, still accepts every good reading in the file, and also fixes three good readings that were turned away. Reading call (Claude): a decoding game must catch a wrong consonant as surely as a wrong vowel, but only when Azure is confident, so accents and soft final sounds still pass.

```
S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these four changes inside scoreAzureWord and the Azure result handling. Copy the code as written.

1. Vowel guess ignores a consonant in first place. In scoreAzureWord, replace these two lines:
     const bestList = Array.isArray(v.best) ? v.best : [];
     const top = bestList[0]?.p || null;
   with:
     const rawBest = Array.isArray(v.best) ? v.best : [];
     const vowelOnlyBest = rawBest.filter((b) => VOWELS.includes(b.p));
     const bestList = rawBest[0] && !VOWELS.includes(rawBest[0].p) && vowelOnlyBest.length ? vowelOnlyBest : rawBest;
     const top = bestList[0]?.p || null;
   (Why: a "y" glide at the start made Azure's first guess for the vowel "j", so a correct "mib" failed.)

2. Consonant swap check. Just after the line "const NASAL = ['m', 'n', 'ŋ'];" add:
     const CONS_PLAIN: Record<string, string> = {
       b: 'b', d: 'd', f: 'f', g: 'g', h: 'h', j: 'y', k: 'k', l: 'l', m: 'm', n: 'n', p: 'p', s: 's', t: 't',
       v: 'v', w: 'w', z: 'z', ɹ: 'r', ŋ: 'ng', ʃ: 'sh', tʃ: 'ch', dʒ: 'j', θ: 'th', ð: 'th', ʒ: 'zh',
     };
   Then in scoreAzureWord replace the line:
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss;
   with:
     const CONS_SAME: Record<string, string[]> = spanishL1
       ? { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'], v: ['v', 'b'], b: ['b', 'v'], ð: ['ð', 'd'], d: ['d', 'ð'] }
       : { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'] };
     let consSwap: { want: string; heard: string; score: number } | null = null;
     for (let ci = 0; ci < consPh.length; ci++) {
       const cp = consPh[ci];
       if (cp.p === 'ʃ' || cp.p === 'tʃ') continue;
       const nb = Array.isArray(cp.best) ? cp.best : [];
       const t1 = nb[0];
       if (!t1 || VOWELS.includes(t1.p)) continue;
       const same = CONS_SAME[cp.p] || [cp.p];
       if (same.includes(t1.p)) continue;
       const selfInList = nb.find((b) => same.includes(b.p));
       if ((t1.score || 0) >= 85 && (cp.score || 0) < 60 && !(selfInList && (selfInList.score || 0) >= 60)) {
         consSwap = { want: cp.p, heard: t1.p, score: Math.round(cp.score || 0) };
         break;
       }
     }
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss && !consSwap;
   In the diagnostic chain, add this branch right after the "} else if (digraphSwapMiss) {" branch and before "} else if (!vowelPass) {":
     } else if (consSwap && vowelPass) {
       diagnostic = {
         kind: 'consonant',
         expected: CONS_PLAIN[consSwap.want] || consSwap.want,
         heard: CONS_PLAIN[consSwap.heard] || consSwap.heard,
         score: consSwap.score,
         usedGrace: graceActive,
         usedProfile: Boolean(activeProfile || usedSpanishL1),
         observed: primaryObserved,
       };
   In the note line, put this right after ${digraphDetail}:
     ${consSwap ? `, swap ${CONS_PLAIN[consSwap.want] || consSwap.want}>${CONS_PLAIN[consSwap.heard] || consSwap.heard}` : ''}
   The numbers 85 and 60 are fixed. Voice fits, Mic Grace and voice profiles do not change them.

3. Glitch flag. In scoreAzureWord, just before "const nasalSchwa =", add:
     const tops = ph.map((p) => (Array.isArray(p.best) && p.best[0] ? p.best[0].p : ''));
     const sameTopEverywhere = ph.length >= 2 && tops[0] !== '' && tops.every((x) => x === tops[0]) && !ph.some((p) => p.p === tops[0]);
     const simpleWord = /^[a-z]+$/.test(targetCleanLower) && !/(sh|ch|th|wh|ck|ng|qu|ll|ss|ff|zz|ee|oo|ea|ai|oa|e$)/.test(targetCleanLower);
     const expectedSounds = simpleWord ? targetCleanLower.length + (targetCleanLower.match(/x/g) || []).length : 0;
     const glitchRedo = (sameTopEverywhere && Math.round(w.accuracy || 0) < 50) || (simpleWord && ph.length < expectedSounds);
   Add glitchRedo?: boolean to the return type next to alignmentDrop, and return glitchRedo next to alignmentDrop.

4. Glitch gets a free redo. In the Azure result handling (where scoreAzureWord's result is used, near the "aligner glitch" branch), add a new branch right after the spanishSBlendMatch branch and before the "scored.outcome === 'nothing'" branch:
     } else if (scored.glitchRedo) {
       finish({
         outcome: 'again',
         engine: 'azure',
         heard: heardText,
         note: `azure glitch (${scored.note})`,
       });
   This must never turn into a pass, and never into a miss. Leave the existing alignmentDrop branches as they are.

Leave everything else alone: vowel rules, digraph rules, the soft final sound rule, SPEECH_SCORE_CONFIG numbers, Chrome fallback, warm mic and pre-roll, Mic Grace, voice profiles, word voice fits, Spanish L1 fit, noSpeak runes, tap mode, crystals and save data.

5. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a word when Azure clearly hears a different consonant (its first guess 85 or higher, the right sound under 60 and not a close second at 60 or higher). s and z, and ch and j, count as the same; in Spanish L1 mode b and v, and d and th, also count as the same. When Azure returns noise (every sound guessed the same) or loses part of a simple word, the student gets a free redo. (Claude, Nov 30, from Mr. Scott's mic test)"
6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-29: consonant swap check and Azure glitch redo in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on):
1. Level 3: read "let" as "led", "dig" as "big", "pin" as "pim". Each one misses.
2. Level 3: read every word correctly once. Nothing misses that passed before.
3. Level 1 and 2: read the words correctly. Same results as your test today.
4. Test mode readout on a consonant miss shows "swap" with the two sounds, for example "swap t>d".

CLAUDE TESTS AFTER:
- The diff touches only speech.ts, BUILD.md and the session log.
- Replay all 78 tries in tools/studio-tests/mic-fixtures/2026-11-30.json through the new scoreAzureWord with tools/studio-tests/mic_replay.mts. Expected: 10 planted errors now miss, mib (9:12 pm) passes, map (7:55 pm) and mub (9:21 pm) give a free redo, every other good reading still passes, in plain, grace and Spanish L1 modes.
- Rebuild mic-test.html (tools/mic-test/build.mjs) so the test page uses the new code.

---

## S-27: New creature health for every built level (balance numbers only)

Status: tested (fa2ca86; Claude checked the diff, Nov 30: only the 12 balance lines and two docs; Lab run matches the sweep; Mr. Scott's playtests played as expected)
Goes with: CHECKLIST Step 8 (rebalance); docs/BALANCE-RESULTS.md "Run after S-26" and "Sweep, Nov 30"

Why: the S-26 run showed most random plans winning on Hard and Expert in Worlds 1 and 2 (up to 100%), while W3-L1 Hard could not be won (Mr. Scott lost about 7 times; the Lab won 0% of random plans). The old health cuts (0.25 to 0.45) were set for the weaker robot before S-23. Claude ran the Lab's own code headlessly on every graded cell, two seeds each, and picked the creature health (balance) that puts each cell near its tries-to-win target while the robot's best plans still win (Easy and Normal 100%, Hard and Expert 90% or more). Data only: no waves, creatures, defenders or costs change. W3-L2 Expert stays 0.43 (Mr. Scott's Expert reference). Start crystals stay as they are.

```
Task S-27: set new creature health numbers for every built level. Do only this task.

File to change: src/data/level1.ts (only the balance lines named below), plus docs/SESSION-LOG.md and BUILD.md (decisions list only).
Leave alone: every other field in every level (startCrystals, waves, words, runes, defenders, anchor, maps), creatures, defenders, costs, difficulty settings, the Balance Lab code, speech, voices, Spanish supports, save data.

1. Set each level's balance line to exactly these numbers (easy, normal, hard, expert):
   W1-L1 Thornwood Edge: it has no balance line today. Add one right after its startCrystals line:
     balance: { easy: 0.70, normal: 1.0, hard: 0.80, expert: 1.05 },
   W1-L2 Bramble Crossing: balance: { easy: 0.60, normal: 0.95, hard: 0.60, expert: 0.90 },
   W1-L3 Hollow Bridge: balance: { easy: 0.50, normal: 0.75, hard: 0.65, expert: 0.70 },
   W1-L4 Sunless Ruins: balance: { easy: 0.55, normal: 0.75, hard: 0.50, expert: 0.65 },
   W1-L5 Thornking's Heart: balance: { easy: 0.60, normal: 0.70, hard: 0.50, expert: 0.55 },
   W2-L1 Ashgate Outpost: balance: { easy: 0.50, normal: 0.60, hard: 0.50, expert: 0.55 },
   W2-L2 Smelter Causeway: balance: { easy: 0.20, normal: 0.45, hard: 0.35, expert: 0.50 },
   W2-L3 Ironrift Crossing: balance: { easy: 0.45, normal: 0.50, hard: 0.45, expert: 0.55 },
   W2-L4 Crucible Bastion: balance: { easy: 0.35, normal: 0.37, hard: 0.30, expert: 0.40 },
   W2-L5 The Furnace Core: balance: { easy: 0.40, normal: 0.45, hard: 0.30, expert: 0.35 },
   W3-L1 Dawnbreak Terrace: balance: { easy: 0.35, normal: 0.48, hard: 0.30, expert: 0.40 },
   W3-L2 Stonewatch Pass: today it copies W3-L1's balance (balance: W3_LEVEL1.balance ? { ...W3_LEVEL1.balance } : undefined). Replace that line with its own:
     balance: { easy: 0.20, normal: 0.35, hard: 0.30, expert: 0.43 },
2. Change nothing else. The Lab and the game both read these lines, so no other file needs a change.
3. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-27: new balance numbers for W1-L1 to W3-L2 from Claude's Lab sweep." Add to the Mr. Scott's decisions list in BUILD.md: "Level balance is set from the Lab so each difficulty matches its tries-to-win target: Easy 1 to 2 tries, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12, while a good plan still wins. W3-L2 Expert stays the Expert reference. (Nov 30)"
```

Done when (Mr. Scott checks, after syncing):
1. Play W1-L1 on Easy: it should feel easy.
2. Play W3-L1 on Hard: it should be beatable in a few tries.
3. Play one World 2 level on Expert: you should not win it without a loss on your first try.

CLAUDE TESTS AFTER:
- The diff changes only the 12 balance lines (11 edited, 1 added) and the two docs.
- Run the Lab (All levels, Ramp) after S-28 and compare with the sweep.

---

## S-28: Lab aims at tries-to-win, with targets measured from Mr. Scott's games

Status: tested (abb7e51; Claude checked, Nov 30: only listed files, sim.ts and bot.ts untouched, grades match; Lab suggestion estimates are not reliable, see BALANCE-RESULTS.md)
Goes with: docs/BALANCE-RESULTS.md "Calibrating any plan wins"

Why: S-26's "any plan wins" targets were guesses. Mr. Scott's own games now calibrate them: W3-L2 Expert took him 10 to 12 tries and the Lab's random plans win 22%; W1-L4 Hard and W2-L5 Expert he won on his first try (Lab 96% and 79%); W3-L1 Hard he never won (Lab 0%). Fitting those gives new targets for his tries table. The Lab's suggestions should also aim at this number (how many tries a student needs), since that is the feel Mr. Scott asked for. Builder Mode Lab only.

```
Task S-28: update the Balance Lab's "any plan wins" targets and aim suggestions at them. Do only this task.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/components/BalanceLabScreen.tsx (text only if needed), docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: src/balance/sim.ts, src/balance/bot.ts, level data, and everything the game uses. "W1-L1 (old)" grading works exactly as now.

1. In labTypes.ts ANY_PLAN_WIN_TARGETS, set (top is W1-L1, bottom is W8-L5; tolerances unchanged):
   easy: top 95, bottom 80. normal: top 65, bottom 50. hard: top 50, bottom 36. expert: top 27, bottom 21.
2. Change ANY_PLAN_SUMMARY_LINE to:
   "Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21% (about 1 to 2, 2 to 3, 3 to 5 and 8 to 12 tries)"
3. Suggestions in Ramp mode aim at the any-plan target instead of the Anchor ramp:
   - Make a suggestion for a target cell when its any-plan grade is red, or its best plans win under 90%.
   - "Easier than target" means the probe's report.winRateRandom is above the any-plan target and its best plans win 90% or more. Anything else is harder.
   - Distance to target is the any-plan gap in points, plus 100 when best plans win under 90%.
   - Keep the same search steps and bounds (startCrystals 1x to 2x, balance 0.10 to 1.20). Notes say "any plan wins target".
4. The Anchor ramp grade stays in the table and the target lines exactly as now, as a second check. It no longer drives suggestions.
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-28: any plan wins targets calibrated from Mr. Scott's games; suggestions aim at them." Add to the Mr. Scott's decisions list in BUILD.md: "Tries to win is the main balance target. The Lab's any plan wins targets come from Mr. Scott's own games: Easy 95 to 80%, Normal 65 to 50%, Hard 50 to 36%, Expert 27 to 21%. (Nov 30)"
```

Done when (Mr. Scott checks, after syncing):
1. Balance Lab, Ramp: the header shows "Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21%".
2. Run All levels and paste Copy results to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; sim.ts and bot.ts untouched.
- Grades match tools/studio-tests/regrade_ramp.py with the new table, and each cell matches the Nov 30 sweep at the S-27 numbers.

---

## S-26: Lab grades every level on the difficulty ramp and reports "any plan wins"

Status: tested (db8d5a7; Lab run pasted Nov 30; 45 of 48 grades match regrade_ramp.py, the other 3 sit on a grade edge where the Lab uses unrounded Anchor, so the Lab is right)
Goes with: CHECKLIST Step 8 (Lab targets); docs/BALANCE-RESULTS.md ("Losing is part of the fun" and the difficulty ramp, both OK'd by Mr. Scott Nov 29)

Why: today the Lab compares every level to W1-L1, so a later level that is harder on purpose shows red. The ramp gives each level its own target: a little harder each level, each new world starting a bit easier than the last world's final level. The Lab also only grades the robot's best plans (a student who has figured the level out). Mr. Scott wants students to lose some first tries, so the Lab adds a second number: the share of the robot's random plans that win, as a stand-in for a first try. Measurement call (Claude): use the random plans only (bot.ts winRateRandom). The refined plans are small tweaks of the best plans and would make first tries look too easy. This changes only the Builder Mode Balance Lab.

```
Task S-26: grade the Balance Lab on the difficulty ramp and report "any plan wins". Do only this task.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: src/balance/sim.ts, src/balance/bot.ts, and everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data). Both robots must play exactly as now.

1. Grading setting. Add a Lab setting "Grade against" next to "Robot", with "Ramp" (default) and "W1-L1 (old)". "W1-L1 (old)" must work and print exactly as now, Expert ceiling included. Steps 2 to 6 apply to Ramp only. In Ramp mode skip the W1-L1 calibration run.

2. Ramp targets. In labTypes.ts add getRampTarget(levelId, difficulty). World number w comes from the level's worldId ('w3' is 3), level number n from level.num. Best-plan Anchor target, in percent:
   Easy: 95 on every level.
   Normal: 95 - 0.5*(n-1) - 0.5*(w-1).
   Hard: 92 - 1.5*(n-1) - 1.5*(w-1).
   Expert: 86 - 1.5*(n-1) - 1.5*(w-1), then kept between 70 and 85.
   Check numbers: W1-L1 Hard 92, W1-L5 Hard 86, W2-L5 Expert 78.5, W3-L2 Expert 81.5, W1-L1 Expert 85.

3. Ramp grade for each target cell (Easy at 40%, Normal at 60%, Hard at 80%, Expert at 100%), using the cell's winRate and anchorPct as today:
   Red "Too hard" if winRate is under 90%.
   Otherwise compare anchorPct to the ramp target: Green within 5 points; Yellow within 10; Red beyond 10. Yellow and Red are labeled "Too hard" when Anchor is below the target and "Too easy" when above.
   In Ramp mode there is no separate Expert ceiling check (the ramp replaces it).

4. Any plan wins. Add anyPlanWinRate to LabCellResult, set from report.winRateRandom in buildLabCell. Give each target cell a second grade against this per-difficulty table (put it in labTypes.ts as one table so it can be changed later):
   Easy: top 90%, bottom 75%. Normal: top 60%, bottom 40%. Hard: top 30%, bottom 15%. Expert: top 10%, bottom 2%.
   Level index i = 5*(w-1) + (n-1), from 0 (W1-L1) to 39 (W8-L5). Target = top - (top - bottom) * i / 39.
   Green within 10 points of the target (Expert: within 4); Yellow within 20 (Expert: within 8); Red beyond. Label "Too hard" when below, "Too easy" when above.
   This grade is report only. It does not change suggestions.

5. Suggestions in Ramp mode. Red ramp cells get suggestions as today, aimed at the ramp target instead of W1-L1: a result counts as "easier than target" when winRate is 90% or more and anchorPct is above the ramp target; anything else counts as harder. Distance to target is the Anchor gap in points, plus 100 when winRate is under 90%. Keep the same search steps and the same bounds (startCrystals 1x to 2x, balance 0.10 to 1.20). Notes say "ramp" instead of "W1-L1 green band".

6. Copy results text in Ramp mode:
   Header lines: "Robot: ..." as now, then "Grading: Ramp", then
   "Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85"
   "Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 90 to 75% | Normal 60 to 40% | Hard 30 to 15% | Expert 10 to 2%"
   "Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins"
   Remove the "W1-L1 targets" and "Expert ceiling" lines in Ramp mode only.
   Widen each column to 34 characters. Target cells print like this:
   "100%W / 78%A [G] any 6% [G]"
   Non-target cells print as now.
   Under each level's table add one line per difficulty with the targets and grades, for example:
   "  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 8.4% (got 6%, G)"
   Round targets to one decimal.

7. Lab screen: in Ramp mode, the legend says "Green: within 5 pts of the ramp", "Yellow: within 10 pts", "Red: beyond 10 pts or wins under 90%", and the W1-L1 targets strip is replaced by the ramp and any-plan lines from step 6. Each target cell shows its any-plan number and color under its main number.

8. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-26: Lab grades on the difficulty ramp; reports any plan wins." Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab grades every level on the difficulty ramp, not against W1-L1: a little harder each level, each new world a bit easier than the last world's final level. Every Expert level stays about as hard as W3-L2 Expert (Anchor 70 to 85%). (Nov 29)" and "Losing is part of the fun. The Lab reports the share of random plans that win as a stand-in for a student's first try. Targets: Easy 90 to 75%, Normal 60 to 40%, Hard 30 to 15%, Expert 10 to 2%, from World 1 to World 8. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: "Grade against" shows, set to Ramp.
2. Run All levels. Each target cell shows a second number ("any") with its own color.
3. Under each level, the target lines show (for example "Expert target 81.5% Anchor").
4. Switch to "W1-L1 (old)" and run W1-L1 only: it looks like before.
5. Click Copy results (Ramp, all levels) and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; sim.ts and bot.ts untouched, so wins and Anchor numbers match the S-23 run.
- Regrade the pasted run with tools/studio-tests/regrade_ramp.py; the Lab's grades must match.
- Read the any-plan numbers on W3-L2 Expert and set exact any-plan targets from it (BALANCE-RESULTS.md).

---

## S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

Status: built (c4fc193, Nov 30; diff checked by Claude: only the three noSpeak entries and the rune miss guard; his mic checks pending)
Goes with: B5 (Azure cannot judge "baf"); Mr. Scott's report Nov 29 that baf and yit are read right, miss, and open Voice Check

Why: Azure scores a reading against how it thinks a word sounds. For a made-up word it guesses, and for baf and yit it guesses wrong, so a correct reading fails (B5). Three of those false misses open Voice Check, and a voice fit saved there would loosen that vowel for real words too. Reading call (Claude): voice fits get built only from real-word misses, where the checker knows the right sounds. Runes Azure cannot judge become tap only, like the old build did for baf. Mr. Scott decided Voice Check and voice fits stay on (Nov 29).

```
S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/data/level1.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/data/level1.ts add noSpeak: true to every entry whose w is 'baf' or 'yit' (today: baf near line 507, yit near line 1617, baf near line 1902). Keep every other field on those entries. These runes stay tap only even when the Spoken Runes setting is on.
2. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], count it only when the current word's kind is not 'rune'. A rune miss still shows the normal miss feedback and retry, and still counts as a miss in the stats. It just never moves toward opening Voice Check or the voice check offer.
3. Leave everything else alone: src/lib/speech.ts, QuickVoiceCheckModal.tsx, saved voice fits, Spanish L1 Voice Fit, the Spoken Runes setting, tap mode, crystals and save data all work exactly as now.
4. Add to the Mr. Scott's decisions list in BUILD.md: "Voice Check and voice fits stay on. A student could train a voice fit to accept a wrong reading; Mr. Scott judges the benefit worth that risk. (Nov 29)" and "Made-up runes Azure cannot judge (baf, yit) are tap only. Rune misses never open Voice Check; voice fits come only from real-word misses. (Nov 29)" and "Spoken Runes is on by default. Speech checking was balanced well enough to turn it back on. (Nov 29)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-25: baf and yit tap only; rune misses never open Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Spoken Runes on: baf and yit show no Say it button. Other runes still do.
2. Say three runes wrong on purpose in one level: Voice Check does not open.
3. Say three real short a words wrong on purpose in one level: Voice Check still opens.
4. Write down any other rune you read right that still misses, so Claude can add it to the tap-only list.

CLAUDE TESTS AFTER:
- The diff touches only the three data entries and the miss counter.
- Headless check that baf and yit come up tap only with Spoken Runes on.

---

## S-24: Two more cognate fixes (clip, mix)

Status: tested (f68e967, Nov 29; only the two entries changed)
Goes with: Spanish supports; Claude's cognate check of src/data/ellSpanish.ts after the chat and pin fix (5dd3f6f)

Why: a cognate tag tells a Spanish speaker "this English word looks and sounds like the Spanish one." For clip, the Spanish shown (sujetador / recortar) looks nothing like clip, though Spanish does use "clip" for a paper clip. For mix, mezclar is too far from mix in spelling and sound to help a reader. Reading call (Claude): show "clip" first for clip and keep its tag; remove the tag from mix.

```
S-24: Two more cognate fixes (clip, mix)

PASTE INTO AI STUDIO:
Change only src/data/ellSpanish.ts. Touch no other file except docs/SESSION-LOG.md.
1. The clip entry: change es to 'clip / sujetador'. Keep enDef and keep cognate: true.
2. The mix entry: remove cognate: true. Keep es 'mezclar' and keep enDef.
3. Change nothing else in the file. Every other word, translation, definition and cognate tag stays exactly as it is.
4. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-24: clip shows 'clip / sujetador'; mix is no longer marked as a cognate."
```

Done when (Mr. Scott checks, after syncing):
1. Spanish supports on: the clip card shows "clip / sujetador" with the cognate tag.
2. The mix card shows "mezclar" with no cognate tag.

CLAUDE TESTS AFTER:
- The diff touches only those two entries in ellSpanish.ts.

---

## S-23: Lab robot buys during waves, tries Rail openings, spends its crystals

Status: built (synced 324e92d, Nov 29; Lab only, behind Builder Mode; waiting on Mr. Scott's Copy results)
Goes with: CHECKLIST Step 8 (World 3 Lab robot); Test 19 (corrected)

Why: the Lab fights like the real game (checked side by side), but the robot does not play like Mr. Scott. It buys only between waves, puts new towers ahead of upgrades, never tries his openings or layout, fires powers as soon as they charge, and stops spending (Tests 19 and 20). Played his way, the Lab wins World 3 Expert, rarely, like his 10 to 12 tries (Test 19). This changes only the Builder Mode Balance Lab. Students and teachers never see it.

PASTE INTO AI STUDIO:

```
Task S-23: make the Balance Lab robot play like Mr. Scott. Do only this task.

Files to change: src/balance/sim.ts, src/balance/bot.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data).

Mr. Scott's method: press Fluent, build, start the wave, add towers during the wave with crystals from kills, then Fluent and build again. He does not read during waves.

1. Buying during waves. In sim.ts run(), while a wave runs, check every 0.5 seconds of wave time and buy the robot's next planned builds and upgrades that it can pay for, in plan order. Planned items for the next wave may be bought during the current wave.
2. Spend leftover crystals. Before every wave, after the planned buys, spend what is left on the cheapest upgrade of a defender the robot owns (level 2, then level 3, then the specialization the plan picked, else the Lab's smart choice). Repeat until nothing is affordable.
3. Mr. Scott's openings. In bot.ts generateRandomGenes, make 40 percent of random plans start with one of these two openings (half each), then follow the normal counter-aware rules: (a) one Rail Turret upgraded all the way to Piercing Rail (spec a), target Strong, plus one Archer Tower upgraded as soon as crystals allow; (b) as many Rail Turrets as the start crystals plus one Fluent round can buy (at most 4), plus one Gravity Snare on the trail past the first quarter if crystals are left. Try many spots for the first towers: placement changes wave 1 losses from 1 to 14 Anchor.
3b. Plan order. Today buildActionQueue in sim.ts sorts every new tower ahead of every upgrade in the same wave, so the robot cannot upgrade an Archer while saving for its next Rail. Keep each plan's own order instead (an upgrade may come before a later new tower).
3c. Mr. Scott's layout. Add one more opening template from his W3-L2 Expert win (BUILD.md decisions list, Test 20 in jimmaoscott-lang/rift-runners docs/STUDIO-TESTS.md): Rail Turrets on tower spots beside the first 45 percent of the trail, nearest the Rift, preferring spots whose range covers two passes of the trail; Archer Towers (Volley) beside the last 25 percent near the Anchor; Gravity Snares on the trail between the Rails. On W3-L1 and W3-L2 also try his exact spots (u, v): Rails 0.371 0.429, 0.535 0.372, 0.313 0.290, 0.173 0.403, 0.624 0.385; Archers 0.624 0.618, 0.733 0.668; Snares 0.453 0.309, 0.641 0.221; Tesla 0.696 0.661.
3d. Save hero powers. Add a robot choice that holds Rally, Meteor and Freeze until the Final Wave (and Bonus waves). Try both and report the better.
4. Better budget guess. In estimateCumulativeBudgetAtWave, replace the flat 75 kill crystals per wave with 0.9 times the shards of every creature in the wave before it. Raise maxTowers by 4 in each style (12, 14, 16) and let the spend loop take up to 14 steps per wave instead of 6.
5. Old robot switch. Add a Lab setting "Robot" with "Current" and "Plays like Mr. Scott" (default). "Current" must give exactly the same results as before this task.
6. W1-L1 targets. Green, yellow and red compare every level to W1-L1 measured by the same robot. Measure W1-L1 again with the chosen robot and use those targets (the same way custom dials already recompute them). Show them in the Copy results text, and put "Robot: Plays like Mr. Scott" or "Robot: Current" in its header.
6b. Expert ceiling. Mr. Scott decided W3-L2 Expert as it is now is close to the hardest Expert should be. After the robot changes, run W3-L2 Expert at 100% and save its win rate and Anchor as the "Expert ceiling" in labTypes.ts. Mark any Expert target cell that is harder than the ceiling as red "Too hard", even when W1-L1 says otherwise. Show the ceiling numbers in the Copy results text.
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-23: Lab robot buys during waves, tries Rail openings, spends leftover crystals". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab robot plays like Mr. Scott: Fluent between waves, buys during waves with kill crystals, spends everything. (Nov 29)" and "W3-L2 Expert as it is now is close to the ceiling for Expert. Do not make Expert harder than this; the Lab uses it as the top of the Expert scale. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: the Robot setting shows. Run W3-L2 with the default.
2. Expert at 100% shows at least some wins (today it shows 0).
3. The Copy results text shows the Expert ceiling numbers.
4. Click Copy results and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; nothing the game uses changed.
- "Current" gives the same numbers as Test 13 (W3) and Run 4 (W2).
- Compare W3-L2 and W3-L1 with Test 19; then decide whether World 3 Hard needs retuning (Test 19 problem 2).

---

## S-22: Re-record three wrong sounds (chib, grem, wh)

Status: tested (031949b, Nov 29; voices accepted by Mr. Scott, no more re-records)
Goes with: Test 14; Mr. Scott's listening check after S-21, Nov 29

PASTE INTO AI STUDIO:

```
Task S-22: re-record 4 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, docs/word-ipa.json, all other word and sound clips, the "es" Spanish audio, UI sounds, narration, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott marked the current clips wrong.

1. "chib" /tʃɪb/. Made-up word. It rhymes with "rib" and "bib". The last sound is a clear voiced b with a slightly longer vowel before it. It must not sound like "chip". No "uh" after the b.
2. "grem" /gɹɛm/. Made-up word. It rhymes with "them" and "stem", with the same vowel as "get" and "bed". It must not sound like "gram" or "grim".
3. "snd:wh" and "snd:w" /w/. Use one new take for both. It is a quick glide that starts with round lips, like the very start of "wet". End it before the mouth opens into "ah" or "uh". Aim for about 0.2 seconds of sound.

Clean them the same way as S-21: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB, "snd:" clips peak at -6 dB.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and recent word; slow blend; the rule card; speech checking; Spanish clips; save data.

Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-22: re-recorded chib, grem, snd:wh, snd:w" with the check:audio output.
```

Done when (Mr. Scott checks, after syncing):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html.
2. chib ends in b. grem has the short e in "get". The wh and w tiles sound right.
3. Play chip, grid, when and whip to be sure they still sound right.

CLAUDE TESTS AFTER:
- Only the listed files changed; the 4 clips are new and the others keep the same lengths.
- Timing and loudness measure on all 512 clips; Spanish clips unchanged.

---

## S-21: Rebuild the word sound file (every clip, Leda, exact sounds)

Status: tested (fe623a7, Test 14, Nov 29; follow-up S-22)
Goes with: Test 10 problem 1; Mr. Scott's listening check with word-sound-check.html, Nov 29

Why: Mr. Scott listened through every clip and Claude measured them all (Nov 29). Wrong words (zime says something else, so no button matches), 18 near-silent clips, 90 clips with up to 0.44 seconds of silence before the word (zap, pan, fan), and about 90 that end too soon (cap). Fixing one clip at a time would not end, so every clip is re-made the same way, from exact sounds Claude wrote for each one in docs/word-ipa.json. That is how the S-20 words were made, and they came out right.

PASTE INTO AI STUDIO:

```
Task S-21: rebuild public/assets/audio/words/sprite.mp3 so every word and sound clip is correct, clear, even and tight. Do only this task.

Source of truth: docs/word-ipa.json in jimmaoscott-lang/rift-runners (read it from GitHub). It has one entry for every key in our manifest's "en" section: the key and its exact sounds in IPA. Use those sounds. Never guess a sound from the spelling, especially for made-up words.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section only), new scripts/check-audio.mjs, package.json (one script line), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything in src/, the "es" Spanish clips, UI sounds, narration, word lists and levels.

1. Record every "en" key again in Leda's voice from its IPA. Word alone, no carrier phrase, normal speed, American English.
   For "snd:" keys record the pure sound with no added vowel (BUILD.md section 5). Stop sounds (b, c, d, g, k, p, t, ck) are one short clean burst. Long vowel keys (snd:a_e, snd:i_e, snd:o_e) are the vowel name only.

2. Clean each clip:
   - Start: cut silence so the sound begins within 0.03 seconds of the clip start.
   - End: keep the whole word, including final sounds like the p in cap and the t in get. Leave 0.12 seconds of quiet after the sound fades out. Never cut while the word is still sounding.
   - Loudness: word clips peak at -3 dB. "snd:" clips peak at -6 dB.

3. Put all clips into one new sprite.mp3 (mono, 64 kbps or better) and rewrite the "en" start and length numbers in manifest.json. Same keys as now, no extras, none missing. Clips must not overlap.

4. Add scripts/check-audio.mjs and the package.json script "check:audio". For every "en" key it measures and prints any clip that fails:
   - word peak below -6 dB, or "snd:" peak below -9 dB
   - more than 0.06 seconds of silence before the sound
   - the last 0.05 seconds not quiet (louder than 40 dB below that clip's peak), which means the word is cut off
   - a key in docs/word-ipa.json missing from the manifest
   It must end by printing "0 problem clips".

5. Must keep working: tapping any word, choice, sound tile or recent word plays the right clip; slow blend; the rule card; speech checking; Spanish clips; save data.

6. Run npm run check:audio (it must show 0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-21: word sound file rebuilt from word-ipa.json" with the check:audio output. Add to the Mr. Scott's decisions list in BUILD.md: "Word clips are recorded in Leda's voice from the exact sounds in docs/word-ipa.json (jimmaoscott-lang/rift-runners). New words get their sounds from Claude first. Run npm run check:audio after any clip change; it must show 0 problem clips. (Nov 29)"
```

Done when (Mr. Scott checks):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html after the sync (it plays the live game's sounds).
2. Play the rows that were wrong before: zime, gate, tape, cap, zap, pan, and a few sound tiles (bl, cl, fr, m, r). Each says the right thing right away, is easy to hear, and is not cut off.
3. Spot-check 10 other rows. Copy any new problems to Claude.
4. Sync to GitHub.

CLAUDE TESTS AFTER:
- Manifest "en" keys match docs/word-ipa.json exactly; "es" unchanged.
- Re-run Claude's timing and loudness measure (start delay, end cut, peak) on every clip.
- Diff touches only the listed files.

---

## S-20: World 3 Level 2, Stonewatch Pass (silent e long o, o_e)

Status: built (synced 8335f7d, Nov 29; word list and new clips checked by Claude)
Goes with: CHECKLIST Step 8 (World 3 Level 2); DESIGN.md section 5, "World 3 Level 2 word list"

Why: next level in the skill sequence. Long o with silent e (o_e) is the new lock; a_e and i_e from Level 1 come back as review locks. Claude wrote and checked the word list (word_check.py: 0 flags). This prompt adds the words, the sound rule and the level shell. The level borrows the Dawnbreak Terrace map and waves for now; its own map and new creatures come in a later prompt, and the Balance Lab sets its numbers.

PASTE INTO AI STUDIO:

```
Task S-20: add World 3 Level 2, "Stonewatch Pass", with the silent e long o (o_e) words below. Do only this task.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/components/QuickVoiceCheckModal.tsx, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips added to the sprite and manifest), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts (it already has an o_e entry), src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Sound rule. In PATTERN_RULES add o_e: label "Long o (o_e)", shortLabel "o_e", show "/ō/", word "home", ruleAudioId "rule.magice.v1", ruleLine "When a silent e sits at the end, it makes the vowel say its long name."

2. Spanish support. In ellSpanish.ts add o_e:
   labelEs: 'Vocal larga "o_e" (e muda)'
   tipEs: 'La "e" al final es muda y hace que la "o" diga su nombre en inglés: "ou".'
   bridgeEs: 'Compara "hop" (o corta) con "hope" (o larga /ou/). Practica con "home", "note" y "rope".'

3. Voice check profile. In QuickVoiceCheckModal.tsx add o_e: label "Long o (o_e)", soundTile "o_e", anchor "hope", contrast "hop", contrastPattern "o", tip "Let the silent e make the vowel say its long name, "oh", and round your lips as you say it.", swapHint "Round the vowel into its name ("oh") instead of the short "o" in hop."

4. Words. Add W3_L2_REAL_WORDS exactly as listed (word, pattern, tiles, targetTileIdx, options, es). Mark cognate: true on note, code, zone and vote.
   home  o_e  [h,o,m,e]   1  [hum, hike]   casa
   hope  o_e  [h,o,p,e]   1  [hop, hate]   esperanza
   note  o_e  [n,o,t,e]   1  [not, nine]   nota
   rope  o_e  [r,o,p,e]   1  [rap, ride]   cuerda
   robe  o_e  [r,o,b,e]   1  [rob, rib]    bata
   code  o_e  [c,o,d,e]   1  [cod, cake]   código
   zone  o_e  [z,o,n,e]   1  [zip, zap]    zona
   joke  o_e  [j,o,k,e]   1  [jug, jab]    chiste
   vote  o_e  [v,o,t,e]   1  [vat, vet]    votar
   pole  o_e  [p,o,l,e]   1  [pot, pine]   poste
   stone o_e  [st,o,n,e]  1  [stun, stem]  piedra
   spoke o_e  [sp,o,k,e]  1  [spun, spin]  habló
   froze o_e  [fr,o,z,e]  1  [frog, frill] se congeló
   chose o_e  [ch,o,s,e]  1  [chop, chip]  eligió
   gate  a_e  [g,a,t,e]   1  [got, get]    portón
   name  a_e  [n,a,m,e]   1  [nine, nap]   nombre
   tape  a_e  [t,a,p,e]   1  [tap, top]    cinta
   time  i_e  [t,i,m,e]   1  [tame, tin]   tiempo
   kite  i_e  [k,i,t,e]   1  [kit, cat]    cometa
   ride  i_e  [r,i,d,e]   1  [rid, red]    montar
   Add W3_L2_RUNES (kind rune, azureRef = the rune itself):
   zote o_e [z,o,t,e] 1 [zot, zite]
   vope o_e [v,o,p,e] 1 [vop, vipe]
   fobe o_e [f,o,b,e] 1 [fob, fibe]
   jome o_e [j,o,m,e] 1 [jom, jime]
   dobe o_e [d,o,b,e] 1 [dob, dabe]
   tobe o_e [t,o,b,e] 1 [tob, tibe]
   bape a_e [b,a,p,e] 1 [bipe, bap]
   zime i_e [z,i,m,e] 1 [zame, zim]
   Do not add, drop or swap any word or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.

5. New clips in Leda's voice, added to the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Sounds (IPA):
   home hoʊm, hope hoʊp, note noʊt, rope roʊp, robe roʊb, code koʊd, zone zoʊn, joke dʒoʊk, vote voʊt, pole poʊl, stone stoʊn, spoke spoʊk, froze froʊz, chose tʃoʊz,
   hop hɑp, not nɑt, rob rɑb, cod kɑd,
   zote zoʊt, vope voʊp, fobe foʊb, jome dʒoʊm, dobe doʊb, tobe toʊb,
   vop vɑp, fob fɑb, jom dʒɑm, dob dɑb, tob tɑb, vipe vaɪp, fibe faɪb, jime dʒaɪm, dabe deɪb.
   Also add snd:o_e: a pure long o sound /oʊ/, no schwa, made the same way as snd:a_e and snd:i_e (BUILD.md section 5).
   Keep every existing clip exactly as it is.

6. Level. Add W3_LEVEL2 by copying W3_LEVEL1, then change only these:
   id 'w3-l2', num 2, name 'Stonewatch Pass'
   headline 'Hold Stonewatch Pass'
   description 'Wind-carved stone towers guard the high pass. Hold the road while you master silent-e long o (o_e) and keep your a_e and i_e skills sharp.'
   wordsSummary 'silent-e long o (o_e), with a_e and i_e review, plus runes'
   rewardSummary 'Long o (o_e) sealed'
   vowels ['o_e', 'a_e', 'i_e'] (o_e first)
   runeRate 0.28
   realWords W3_L2_REAL_WORDS, runes W3_L2_RUNES
   Keep the same map, backdrop, path, no-build areas, waves, defenders, startCrystals 520, minWaves 7 and balance numbers as W3-L1 for now.
   Cutscenes: reuse W3-L1's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Stonewatch Pass. Master silent-e long o (o_e) to seal the pass."
     victory: "Stonewatch Pass is sealed. Long o (o_e) mastered."
     defeat: "The rift creatures broke through the pass. Regroup and try again."
   Spanish for those three lines:
     "Paso de la Atalaya de Piedra. Domina la o larga con e muda ("o_e") para sellar el paso."
     "El Paso de la Atalaya de Piedra está sellado. Dominaste la o larga ("o_e")."
     "Las criaturas del rift cruzaron el paso. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL1.nextLevelId = 'w3-l2'. Add 'w3-l2' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels (a_e, i_e, o_e) · Free Placement'. In MAP_URLS set 'w3-l2' to the W3-L1 map image.
   W3-L2 opens on the world map only after W3-L1 is won, like every other level.

7. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode.

8. Run the multi-voice Azure speech benchmark (BUILD.md section 4) on the o_e words and the six o_e runes. Report any word or rune that fails when read correctly. Do not change speech.ts in this task; just list the failures in the session log.

9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-20: World 3 Level 2, Stonewatch Pass (o_e)". Update docs/DESIGN.md section 7 with the new level row. Add to the Mr. Scott's decisions list in BUILD.md: "World 3 Level 2 (Stonewatch Pass) teaches silent-e long o (o_e) with a_e and i_e as review locks. Its word list is Claude's and must not change without Claude. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Win W3-L1 (or use Unlock All Levels in Teacher Mode). Stonewatch Pass shows on the World 3 map.
2. In the level, the Forge shows three locks: o_e, a_e, i_e.
3. Tap the speaker on home, hope, stone and a rune like zote. Each sounds right in Leda's voice, long o clearly, not "hop".
4. Miss an o_e word on purpose. The rule card says long o and plays the silent e rule.
5. Spanish on: an o_e word shows its Spanish meaning.
6. Run the Balance Lab on W3-L2 and paste the results to Claude.
7. Sync to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L2 matches this list word for word.
- Every W3-L2 word and choice has a clip; snd:o_e exists.
- W3-L1 plays the same as before. Lint and build pass.
- Read the Azure benchmark results in the Studio session log.
- Next prompt: Stonewatch Pass map, plus new creatures and a defender (Mr. Scott's rule: at least two new creatures and one new defender per level), then balance from the Lab run.

---

## S-19: Kill box robot in the Balance Lab

Status: on hold (Mr. Scott, Nov 28). Do not run unless he asks.
Goes with: CHECKLIST Step 5b; Mr. Scott's report Nov 28

Why: Mr. Scott beat W1-L5 without losing any Anchor using one Golem in front of the bridge and about 4 Tesla Spires and 4 Ember Cannons (difficulty not stated). He expects this to work on nearly every level. The Lab robot clusters defenders in most random plans but does not follow this recipe, and it buys only between waves.

PASTE INTO AI STUDIO:

```
Task: add a "Kill box" robot to the Balance Lab. This is Mr. Scott's strategy. Do only this task.

Files: src/balance/ and the Balance Lab screen only. Do not change the game itself.

1. Add a Lab choice called "Robot style" with "Current" and "Kill box". Current must give the same results as before.
2. Kill box defenders: one Stone Golem blocking the trail, then Tesla Spires and Ember Cannons on legal tower spots that cover the trail closest to that Golem. Up to 4 Tesla Spires and 4 Ember Cannons, built in turns (Tesla, Ember, Tesla, Ember). No other defenders. If a level has only Tesla or only Ember, use the one it has. If it has no Golem, or neither tower, show "not unlocked".
3. Golem position: try every legal spot from 5 percent to 85 percent of the trail, in steps of 5 percent, measured from the Rift. Report the best one. Follow whatever placement limits the game has now.
4. Spend as fast as possible: the Golem comes first. Then buy the next item as soon as it is affordable, at any moment, including during a wave. In Kill box style the simulation must allow building and upgrading during waves, using the same costs and rules as the game. Try three orders and report the best: (a) build all towers, then upgrade; (b) fully upgrade each tower before building the next; (c) build two towers, upgrade both, then repeat. Include specializations, trying both Golem choices and using the Lab's existing smart choice for towers.
5. Hero powers work the same as in the Current robot.
6. Reading: first use the Lab's current reading model unchanged. Then, for each difficulty's target cell only (Easy 40, Normal 60, Hard 80, Expert 100), run the best kill box again with the robot reading fewer words between waves: 5, 3, 1 and 0 (skip any number that is not lower than the level's normal count). The robot starts the next wave right away after those words. Keep all Rift Lock and Final Wave rules. If the locks never fill, stop at the Lab's wave limit and call it "did not finish". Report the lowest number that still wins at least 80 percent of runs, and the total words read.
7. Results: use the same grid for the best kill box. Under each level list the Golem position (percent of trail), the build order, and the fewer-words results. The Copy results header must say "Robot: Kill box". Turn balance suggestions off for this style. Let Mr. Scott run one level or all levels.
8. Do not change levels, creatures, defenders, costs, balance numbers, waves, words, the game engine's rules, speech, voices, Spanish supports, difficulty settings or save data. If the game and the Lab need a shared rule, read it from the game without changing how the game behaves.
9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-19: Kill box robot in the Balance Lab". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab must test Mr. Scott's kill box (one Golem plus Tesla Spires and Ember Cannons, built as fast as possible) before levels are retuned. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Balance Lab, Robot style Kill box, run W1-L5. The copied results say "Robot: Kill box".
2. Run all levels and paste the results to Claude.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- Only src/balance/, the Lab screen, BUILD.md and the session log changed.
- Current robot results are unchanged.
- Kill box buys during waves; compare W1-L5 with Mr. Scott's play.

---

## S-18: Limit trail defenders

Status: parked (Mr. Scott, Nov 28). Do not run unless he asks.

Rules: at most 2 Stone Golems and 2 Spike Pits; no Golem, Spike Pit or Gravity Snare in the first 25 percent of the trail from the Rift; the Lab follows the same rules. Full prompt text was given in chat.

---

## S-17: Words read during a wave count toward the next wave

Status: synced (a6f92b9); code read, lint and build pass; play check from Mr. Scott
Goes with: CHECKLIST Step 5b; Mr. Scott's decision Nov 28

Why: words read during a wave pay full crystals but do not bring the next wave closer, so a fast reader earns far more per wave than the Balance Lab assumes (the Lab models only the words read between waves). Mr. Scott's son won Expert easily this way. With this change, every word still pays in full, crystals per wave stay what the Lab expects, and a fast reader simply gets the next wave sooner.

PASTE INTO AI STUDIO:

```
Task: let words read during a wave count toward the next wave. Do only this task.

Files: src/game/CanvasBattleEngine.ts, and src/components/BattleHUD.tsx only if the wave chip needs it. Leave everything else alone.

1. Add a private counter wordsBankedInWave (starts at 0). While phase is 'wave', every word that would count toward wordsUntilWave between waves (use the exact same rule as the existing code that does this.wordsForgedInWait += 1) adds 1 to wordsBankedInWave, up to a cap of getWordsPerWave(). Words past the cap still pay crystals and everything else as they do now; they just do not bank. Do not start a wave from inside a wave.
2. Every word keeps paying exactly what it pays now, during waves and between waves: crystals, Mega Forge, hero power charge, Rift Lock and mastery credit. Do not reduce any payout.
3. At both places where a cleared wave goes to phase 'between' (the normal wave clear and the bonus wave clear), replace the reset with:
   this.wordsForgedInWait = this.wordsBankedInWave;
   this.wordsUntilWave = Math.max(0, this.getWordsPerWave() - this.wordsBankedInWave);
   this.wordsBankedInWave = 0;
   Keep the wave bonus crystals and the toast as they are.
4. If wordsUntilWave is 0 after step 3, the next wave starts on its own after 3 seconds. Show this toast at the moment of the wave clear: "Next wave words already read! Wave {n} starts in 3 seconds." where {n} is the next wave number. The 3 seconds run on game time: they stop while the game is paused, while the miss instruction card is up, and during Time Freeze, and they follow 2x speed. Students can still build, upgrade and use the Send button during those 3 seconds. If the next wave is the Final Wave, use the same rule.
5. Reset wordsBankedInWave to 0 when a battle starts, when the final wave is cleared, and in startBonusSurge.
6. During a wave, the wave chip in BattleHUD shows the countdown for the next wave the same way it does between waves (for example "W4 · 5w"), going down as words are banked. Only change BattleHUD if it does not already show this.
7. Keep working exactly as now: the Wave 3s and Fluent playtest buttons (still in Teacher Mode only), speech checking, tap mode, voices, Spanish supports, save data, difficulty and dials, the Balance Lab (src/balance/ stays untouched), Expert grace and the miss instruction card.
8. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-17: words read during a wave count toward the next wave (3 second start when already read)". Add this line to the Mr. Scott's decisions list in BUILD.md: "Words read during a wave count toward the next wave; every word still pays in full. A fast reader gets the next wave sooner instead of extra crystals per wave. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Play a World 1 level, keep reading during wave 1: the wave chip counts down during the wave, and after the wave clears, the toast says the next wave starts in 3 seconds and it does.
2. Read nothing during a wave: after it clears, you still need the usual words before the next wave.
3. Teacher Mode, Wave 3s button on an Expert level: it should no longer feel like an easy win.
4. Your son replays an Expert level reading as fast as he can: still winnable, but hard.
5. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only CanvasBattleEngine.ts (and BattleHUD.tsx if needed), BUILD.md and the session log.
- Read the banking code: cap at one wave of words, payouts unchanged, 3 second start uses game time.
- Headless play: read during a wave and check the next wave starts 3 seconds after the clear.

---
## S-14: World 2 creature health and start crystals

Status: tested (passed, Test 12, Studio commit 45a0582)
Goes with: CHECKLIST Step 5b; docs/BALANCE-RESULTS.md Run 3 (Claude's sim)

Why: World 2 still uses balance 1.0 (full creature health), while World 1 Levels 3 to 5 needed 0.40 to feel right. Claude ran the Studio's own Lab code (matches Run 2 exactly) with these numbers: every World 2 target cell comes out green or yellow, none red. W2-L4 and W2-L5 also need more start crystals (440, the same as W1-L5) so students can buy the armor and swarm counters their early waves need.

PASTE INTO AI STUDIO:

```
Task: change World 2 balance numbers. Data only. Do only this task.

1. In src/data/level1.ts, set these exact values:
   - w2-l1: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l2: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l3: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l4: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 }, and startCrystals: 440
   - w2-l5: balance: { easy: 0.15, normal: 0.25, hard: 0.25, expert: 0.25 }, and startCrystals: 440
   If a level has no balance line yet, add it next to startCrystals the same way World 1 levels have it.
2. Change nothing else: World 1 and World 3 levels, waves, creatures (including Cinder Imps), defenders, words, DIFFICULTIES, dials, src/balance/, speech checking, voices, Spanish supports and save data.
3. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-14: World 2 balance 0.25 (W2-L5 Easy 0.15), W2-L4 and W2-L5 start with 440 crystals". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Start W2-L4 on Hard: 440 crystals before reading any word.
2. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the five World 2 balance lines, two startCrystals lines and the session log changed.

---

## S-15: Cinder Imps match what the game tells students

Status: tested (passed, Test 12, Studio commit 45a0582)
Goes with: CHECKLIST Step 5b

Why: the W2-L1 briefing tells students Cinder Imps "resist half of slows" and to "blast clusters with Ember Cannons." The data says 85% slow resist and 65% fire resist, so the game's own advice does not work. Claude's sim shows the change below does not change win rates (World 2 stays green either way), so this is about the advice being true. Changing the data keeps the voiced briefing as is (cutscenes are paused).

PASTE INTO AI STUDIO:

```
Task: make the Cinder Imp match its briefing. Data only. Do only this task.

1. In src/data/level1.ts, in CREATURES.cinderimp: change slowResist from 0.85 to 0.5, and delete the fireResist line. Leave hp, speed, anchor, shards, hit and size as they are.
2. If src/balance/sim.ts or src/game/CanvasBattleEngine.ts has its own copy of Cinder Imp resist numbers, make it match. If both read CREATURES, change nothing there.
3. Change nothing else: other creatures, waves, levels, balance numbers, briefing text, defenders, words, src/balance/ logic, speech checking, voices, Spanish supports and save data.
4. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-15: Cinder Imp slowResist 0.5, no fire resist (matches the W2-L1 briefing)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Play W2-L1 a minute: Frost Totems visibly slow Cinder Imps, and Ember Cannon blasts take out imp packs.
2. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the cinderimp lines and the session log changed.

---

## S-16: Balance Lab can suggest lower health

Status: tested (passed, Test 12 follow-up, Studio commit 6f95025)
Goes with: CHECKLIST Step 5b

Why: the Lab never suggests a balance below 0.40. World 2 needed 0.25, so the Lab said "Needs wave redesign" for W2-L4 and W2-L5 when numbers alone fixed them (Claude tested 0.15 and 0.25 with the Lab code). A lower floor makes its suggestions useful for future levels.

PASTE INTO AI STUDIO:

```
Task: lower one Balance Lab limit. Do only this task.

1. In src/balance/labTypes.ts, change SUGGEST_MIN_BALANCE from 0.4 to 0.1.
2. Change nothing else: SUGGEST_MAX_BALANCE, the bot, the sim, the targets, the results format (it already prints the new floor), levels, creatures and everything in the game itself.
3. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-16: Lab suggestion floor 0.10 (was 0.40)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Builder Mode, open the Balance Lab, run all levels (or only World 2 if the Lab lets you pick levels). The results header says "balance 0.10 to 1.20".
2. Click Copy results and paste them into the next Claude chat.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the one constant and the session log changed.
- Compare the pasted World 2 run with Run 3 in docs/BALANCE-RESULTS.md: every target cell green or yellow.

---

## S-13: W1-L5 start crystals bug, W1-L2 Normal nudge

Status: tested (Nov 28: synced as e9698c7; diff shows only the w1-l2 balance line and the session log)
Goes with: CHECKLIST Step 5b; docs/BALANCE-RESULTS.md Run 2

Why: after S-12, Mr. Scott played W1-L5 and started with 520 crystals, but S-12 set W1-L5 startCrystals to 440 and the Lab ran it at 440 (Run 2 header). 520 is W3-L1's test value, so some code is likely giving W1-L5 (or every level) the wrong start. S-12 never reached GitHub (account was down), so Claude cannot see the code; AI Studio must find the cause. W1-L5 cannot be judged until real play matches the Lab. Also W1-L2 Normal @ 60% stays red (72% Anchor) in both runs, so it gets a small step down (0.80, not the Lab's 0.40).

PASTE INTO AI STUDIO:

```
Task: fix a start crystals bug and change one balance number. Do only this task.

1. Bug: World 1 Level 5 (w1-l5) has startCrystals 440 in src/data/level1.ts, but in real play the battle starts with 520 crystals (520 is W3-L1's startCrystals). Find the cause. Check: every place that sets crystals at battle start (App.tsx makeInitialSnapshot, CanvasBattleEngine constructor), whether the battle uses a stale or wrong level object, any leftover W3-L1 test value applied to other levels, and any bonus added at start. Fix it so every level starts every difficulty with exactly its own startCrystals, before any word is read. Do not change any startCrystals or balance number to hide the bug. If you find no bug and the 520 came from crystals earned by reading words before wave 1, change nothing for step 1 and say so.
2. In src/data/level1.ts, w1-l2 balance becomes exactly:
   balance: { easy: 1.0, normal: 0.80, hard: 0.70, expert: 1.0 },
3. Change nothing else: other levels' startCrystals and balance, waves, words, creatures, defenders, DIFFICULTIES, dials, src/balance/, speech, voices, Spanish supports and save data.
4. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-13: start crystals bug (cause: <one sentence>) and W1-L2 Normal 0.80". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Start a battle on Hard and look at crystals before reading any word: W1-L1 shows 105, W1-L5 shows 440, W3-L1 shows 520.
2. Sync to GitHub if the account is back.
3. Play W1-L5 on Hard with the Fluent button and say whether it still feels too easy.

CLAUDE TESTS AFTER:
- Read the session log cause and the fix (git diff, once synced): only the start crystals code and the w1-l2 balance line changed.
- If W1-L5 is still too easy at 440: raise W1-L5 hard balance in 0.10 steps (0.45 to 0.55) and rerun the Lab, keeping Hard @ 80% green or yellow.
- Lab rerun (W1-L2 only is enough): Normal @ 60% should move to yellow or green.

---

## S-12: World 1 balance from the Lab (health scale and start crystals)

Status: tested (Nov 28: Lab Run 2 shows W1-L3 and W1-L4 green or yellow; W1-L3 Hard playtest felt great; W1-L5 start crystals bug found, see S-13)
Goes with: CHECKLIST Step 5b (apply prompt, World 1 first); docs/BALANCE-RESULTS.md Run 1

Why: the Lab run with hero powers and the counter-aware robot shows World 1 getting much harder after Level 2. On W1-L3, W1-L4 and W1-L5 the robot loses every target cell, and on W1-L5 Hard and Expert it loses even at 100% reading. This matches Mr. Scott's W1-L3 Hard playtest (lost twice, then barely won using every hero power). World 1 has no Cinder Imps, so these levels can be fixed with numbers alone. World 2 waits for a creature fix.

Claude's choices: take the Lab's tested values for every cell that lost games. W1-L2 Normal keeps 1.0, because the robot already wins every game there and only loses some Anchor health, which is fair challenge. W1-L2 Expert keeps 1.0 for the same reason. W1-L1 is the target and does not change.

PASTE INTO AI STUDIO:

```
Task: set the balance numbers for World 1 Levels 2 to 5. Do only this task. Claude (the director) picked every number below from the Balance Lab; use them exactly.

File: src/data/level1.ts only. In each level object below, set startCrystals to the number given and add (or replace) the balance line exactly as written. balance scales creature health for that level and difficulty (1.0 = no change). Change nothing else in these levels: waves, words, runes, pads, names and story stay the same.

1. w1-l1: no change. Do not add a balance line.
2. w1-l2: startCrystals 140 (unchanged).
   balance: { easy: 1.0, normal: 1.0, hard: 0.70, expert: 1.0 },
3. w1-l3: startCrystals 155 (unchanged).
   balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 },
4. w1-l4: startCrystals 205 (unchanged).
   balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.40 },
5. w1-l5: startCrystals 440 (was 255).
   balance: { easy: 0.40, normal: 0.40, hard: 0.45, expert: 0.40 },

Leave alone: every World 2 and World 3 level (W3-L1 keeps its current test values), CREATURES, DIFFICULTIES, the difficulty dials, src/game/CanvasBattleEngine.ts, everything in src/balance/, speech checking, voices, Spanish supports and save data.

Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-12: World 1 balance from the Lab (W1-L2 to W1-L5)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. The game builds and W1-L1 plays the same as before.
2. Builder Mode, Balance Lab, Run All, Copy results, paste into the next Claude chat.
3. Play W1-L3 on Hard with the Fluent button. It should feel close to W1-L1 Hard: a real fight you can win without needing every hero power.

CLAUDE TESTS AFTER:
- level1.ts has exactly these values and no other level changed (git diff).
- Lab rerun: every World 1 target cell is green or yellow, with no losses on the diagonal.
- If W1-L3 to W1-L5 now feel too easy in Mr. Scott's playtest, raise balance in steps of 0.10 and rerun the Lab.

---

## S-11: Word list fixes (choices, runes and a few words)

Status: tested (passed, Claude Test 10, Nov 27)
Goes with: CHECKLIST Step 4 (word list check); Test 9, problems 1 to 5

Why: Test 9 found tap choices that are slurs or crude words when the game says them aloud, short i and short e choice pairs before m or n that sound the same for many Gulf Coast speakers, one choice that sounds exactly like its word, three words that use patterns not taught yet, and one rune with a spelling English does not use. Every new word below already has a clip in the word sprite, so no audio is added.

PASTE INTO AI STUDIO:

```
Task: replace some words and tap choices in the level word lists. Do only this task. Claude (the director) picked every word below; use them exactly.

File: src/data/level1.ts only. Change only the entries listed. Keep each entry's other fields (es, sayAlso, azureRef, pattern, tiles) unless a new line is given in full.

1. LEVEL1_RUNES and LEVEL5_RUNES: replace the rune entry "fim" with
   { w: 'zim', kind: 'rune', options: ['zam', 'zum'] },
2. LEVEL2_REAL_WORDS and LEVEL4_REAL_WORDS: "fog" options become ['fig', 'dog'].
3. LEVEL2_RUNES: "fum" options become ['fam', 'fub'].
4. LEVEL3_REAL_WORDS: replace these five entries, in the same spots:
   hem -> { w: 'bed', kind: 'real', options: ['bad', 'bud'], es: 'cama' },
   pen -> { w: 'leg', kind: 'real', options: ['lag', 'log'], es: 'pierna' },
   men -> { w: 'set', kind: 'real', options: ['sit', 'sat'], es: 'poner' },
   den -> { w: 'beg', kind: 'real', options: ['big', 'bag'], es: 'rogar' },
   ten -> { w: 'let', kind: 'real', options: ['lot', 'lad'], es: 'dejar' },
5. LEVEL3_REAL_WORDS, new options:
   net ['nit', 'nap'], pin ['pan', 'pun'], fit ['fet', 'fot'], mix ['mux', 'max'], win ['wan', 'wun']
6. LEVEL3_RUNES: replace "tev" with { w: 'teb', kind: 'rune', options: ['tab', 'tib'] }, and "zem" options become ['zum', 'zam'].
7. LEVEL4_REAL_WORDS, new options:
   net ['nit', 'nap'], pen ['pun', 'pan'], pin ['pan', 'pun'], win ['wan', 'wun'], sun ['sin', 'san']
8. LEVEL5_REAL_WORDS, new options:
   hem ['hum', 'ham'], den ['dan', 'dug'], fit ['fet', 'fot'], pin ['pan', 'pun']
   LEVEL5_RUNES: "zem" options become ['zum', 'zam'].
9. W2_L3_REAL_WORDS: delete the "frost" and "frill" entries.
   W2_L3_RUNES: "frab" options become ['frib', 'frop'].
10. W2_L5_REAL_WORDS: replace "blink" with
   { w: 'blip', kind: 'real', pattern: 'bl', tiles: ['bl', 'i', 'p'], targetTileIdx: 0, options: ['lip', 'blob'], es: 'señal breve' },
   W2_L5_RUNES: "thab" options become ['tab', 'shab'].
11. W3_L1_REAL_WORDS: "cake" options become ['cap', 'bike'].
    W3_L1_RUNES: "dake" options become ['dak', 'dime'].
12. Do not change: placement probe words, any other entry, speech checking (src/lib/speech.ts), voice fits, the word audio sprite or manifest, Spanish supports, save data, difficulty, waves or defenders. Old saved progress must still load.
13. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: word list rules (Claude): tap choices are heard, so a choice never sounds like its word, never sounds like a crude or hurtful word, and never pairs short i with short e before m or n (pin and pen sound alike for many Gulf Coast students). Words on screen use only patterns taught so far. Claude checks every word list before a level ships. Use only words that already have a clip in public/assets/audio/words, or record new ones in Leda's voice."
14. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you changed and their total size.

Done when:
- In tap mode, World 1 Level 3 shows bed, leg, set, beg and let, and never hem, pen, men, den or ten.
- No word anywhere has a choice that swaps short i and short e before m or n.
- "sun" plays sin and san as its choices.
- World 2 Level 3 has no frost or frill; World 2 Level 5 shows blip in place of blink.
- Every choice button still plays a recorded voice (no computer voice).
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Re-run `dump_words.ts` and `word_check.py` on the new Studio commit: 0 flags.
- Every word and choice is in the word audio manifest.
- Only `src/data/level1.ts`, BUILD.md and the session log changed.
- Play W1 L3 in tap mode in headless Chrome at 1093 x 614: new words appear, choices play, no console errors.

---

## S-10: Expert grace, part 2: overtime waves stop growing on Expert

Status: cancelled (Mr. Scott, Nov 27: missing many words should be able to cost the level; that is motivation to read carefully). Do not run.
Goes with: CHECKLIST decision "Expert grace"; Test 7, problem 1.

Why: a level is won only after every Rift Lock fills, and a lock needs nearly all first-try reads (for example 10 of the last 11). Each miss delays the locks. After the level's listed waves run out, every extra wave gets 10 to 18% more creature health and about 14% more creatures. On Expert, a student who misses words falls into extra waves that keep growing until the anchor falls. That is a miss ending the level.

PASTE INTO AI STUDIO:

```
Task: Expert grace, part 2. On Expert only, extra waves (waves past the level's listed waves, while the Rift Locks are still open) stop getting stronger. Do only this task.

1. In startNextWave in src/game/CanvasBattleEngine.ts, in the regular (not bonus) branch: when this.difficulty is 'expert', treat extraWaves as 0 for strength. So on Expert, extraScale is 1 and waveCountMult is 1, and every extra wave plays at the strength of the level's last listed wave (still with the Expert preset and dials applied, as now).
2. Keep the Final Wave boost (finalBoost) working on Expert. When the locks fill, the Final Wave is still the last listed wave times finalBoost.
3. Easy, Normal and Hard keep growing extra waves exactly as now.
4. Bonus Surge waves (after the level is won) are unchanged on every difficulty.
5. Do not change: level data, endless hpStep and countStep values, creature stats, the S-07 difficulty presets, Builder Mode dials, lock rules, crystal payouts, speech checking, voice fits, Spanish supports or save data.
6. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: Expert grace part 2: on Expert, extra waves while the Rift Locks are still open stay at the strength of the level's last listed wave. Misses can slow a win on Expert but cannot make the level unwinnable. Bonus Surge waves are unchanged."
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you added or changed and their total size.

Done when:
- On Expert, wave 8 of a 6-wave level has the same creature counts and health as wave 6.
- On Hard, wave 8 of a 6-wave level is stronger than wave 6, as before.
- On Expert, the Final Wave still gets its boost.
- Bonus Surge waves play the same as before on every difficulty.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Start waves in World 1 Level 3 (6 listed waves) on Expert and Hard with locks open, through wave 9. Expert waves 7 to 9 match wave 6 in counts and health; Hard waves grow as in commit 72b0305.
- Fill the locks on Expert in overtime: the Final Wave is wave 6 strength times finalBoost.
- Bonus Surge waves match commit 72b0305 on all four difficulties.
- Easy, Normal and Hard regular waves 1 to 6 match commit 72b0305.

---

## S-09: Expert grace, part 1: half crystals for a second-try read on Expert

Status: tested (passed, Claude Test 8, Nov 27)
Goes with: CHECKLIST decision "Expert grace"; Test 7, problem 2.

Today every difficulty pays 30% for a second-try read (real word 4, rune 8). The approved Expert grace pays half on Expert.

PASTE INTO AI STUDIO:

```
Task: Expert grace, part 1. On Expert only, a word read right on the second try earns half crystals. Do only this task.

1. In src/data/level1.ts add expertSecondShare: 0.5 to FORGE_CONFIG. Leave every other FORGE_CONFIG number as it is.
2. In currentPayout in src/components/RuneForgePanel.tsx: when settings.difficulty is 'expert', tries is exactly 1, usedHelp is false and the word is not revealed, pay Math.round(refBase * FORGE_CONFIG.expertSecondShare). That gives real word 6, rune 13, and a spoken second try 6 (spoken reads use the real word base after a miss, as now).
3. Everything else pays as now on every difficulty: first-try reads, heard-it-first (speaker used) at 30%, a second try after using the speaker at 30%, a shown word at 3, and Mega Forge.
4. A second-try read still does not count as a clean read: no Mega Forge pip, no Rift Lock credit, and the word still goes on the practice list.
5. In completeForge, when the Expert half payout is used, change the feedback line to exactly "Second try, and it landed. Half crystals." (with voice fit: "Second try, and it landed (matched your voice profile). Half crystals."). Other difficulties keep the current lines.
6. Do not change: the simulate buttons (computeSimRound), lock rules, wave timing, the difficulty presets, Builder Mode dials, speech checking, voice fits, Spanish supports, the miss instruction card, or save data.
7. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: Expert grace part 1: on Expert, a word read right on the second try earns half crystals (real word 6, rune 13). Misses never cost crystals. One miss never ends a level; missing many words can, and that is intended."
8. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you added or changed and their total size.

Done when:
- On Expert: miss a real word, then pick it right: +6 crystals and the new feedback line.
- On Expert: miss a rune, then pick it right: +13.
- On Expert: use the speaker, then read right: +4 (unchanged).
- On Normal: miss a real word, then pick it right: +4 and the old feedback line.
- Mega Forge streak and Rift Lock counts behave as before after a second-try read.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Payout table on all four difficulties: first try, second try, heard first, heard first then second try, shown; real word, rune and spoken. Only the Expert second-try cells change (4 to 6, 8 to 13).
- Second try on Expert: streak resets, lock shows a miss, word on practice list.
- Diff touches only FORGE_CONFIG, currentPayout, the feedback line, BUILD.md and the session log.

---

## S-08: Correct the GitHub sync rule in BUILD.md

Status: tested
Goes with: CHECKLIST Step 3; Test 5 limits check

PASTE INTO AI STUDIO:

```
Task: correct the GitHub sync rule. This is a documentation task only. Do only this task.

1. In BUILD.md section 6, replace the whole "GitHub Sync File-Count and Size Lock" bullet with:
   - **GitHub Sync Rules**: Each sync (one task) changes fewer than 150 files and less than 15 MB, counting the full size of every added or changed file. These are cautious project numbers; the exact limit is not published. Split bigger work into more than one task and sync. The 150 file and 15 MB numbers do not apply to the whole repo. Keep the whole repo under 1,000 files (the reported AI Studio GitHub import limit), every file under 50 MB (GitHub blocks files over 100 MiB), and the published site under 1 GB. Project history: a 653 file commit failed; a 106 file, 9.0 MB commit worked.
2. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: the 150 file and 15 MB numbers apply to each sync, not to the whole repo. See the GitHub Sync Rules in section 6."
3. Search BUILD.md, README.md and docs/DESIGN.md for any other line that applies 150 files or 15 MB to the whole repo, and change it to match. Leave old docs/SESSION-LOG.md entries as they are.
4. Keep the Audio Sprite Packing Rule and the Image and Voice Compression Rule as they are.
5. From now on, at the end of each task, report how many files the task added or changed and their total size.
6. Change no code, art or audio.
7. Housekeeping: add a docs/SESSION-LOG.md entry.

Done when:
- BUILD.md says the 150 file and 15 MB numbers are per sync.
- No current rule applies them to the whole repo.
- Only documentation files changed.
```

CLAUDE TESTS AFTER:
- Diff shows only documentation changes; rule and decision lines match.

---

## S-07: Make Mr. Scott's difficulty numbers the standard

Status: tested (passed, Claude Test 5, Nov 27)
Goes with: CHECKLIST Step 2; Mr. Scott's dial test, Nov 27

His dial settings: Easy health 50, speed 90. Normal health 60, speed 90. Hard 100, 100. Expert health 100, speed 110, creatures 110. Extra words 0 on all four.

PASTE INTO AI STUDIO:

```
Task: Mr. Scott tested the difficulty dials and chose new standard numbers for every level. Build them into the difficulty presets, so the game plays his way with all dials at their default of 100. Do only this task.

1. In src/data/level1.ts add a countMult number to DifficultyConfig, then set DIFFICULTIES to exactly:
   - easy: hpMult 0.38, speedMult 0.828, countMult 1.0
   - normal: hpMult 0.504, speedMult 0.855, countMult 1.0
   - hard: hpMult 0.92, speedMult 0.98, countMult 1.0
   - expert: hpMult 1.0, speedMult 1.1, countMult 1.1
2. In startNextWave in src/game/CanvasBattleEngine.ts, apply the preset countMult together with the count dial, rounding once: for creatures that are not bosses, count = Math.max(1, Math.round(baseCount * preset countMult * dial countPct / 100)). Boss counts never change. Keep the existing local wave countMult for bonus and endless waves working as it does now (rename it if the names are confusing). This applies to every level and every wave, including bonus and endless waves.
3. Change the four desc texts to exactly:
   - easy: "Weakest creatures, so students can focus on reading."
   - normal: "Balanced for steady runs."
   - hard: "Tough waves that reward smart upgrades."
   - expert: "The most, fastest and strongest creatures for veteran Rift Runners."
4. Keep the Builder Mode dials. All of them stay at default 100 (extra words 0), and Reset to default returns to 100.
5. Do not change anything else: no level data, creature stats, defenders, crystals, words between waves, speech checking or save data.
6. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: standard difficulty for all levels is Easy health 0.38 and speed 0.828; Normal health 0.504 and speed 0.855; Hard health 0.92 and speed 0.98; Expert health 1.0, speed 1.1 and creature count 1.1. This replaces the earlier note to keep the Level 1 Hard and Expert numbers."
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- With every dial at 100, Easy and Normal creatures are clearly weaker and a little slower than before.
- Hard plays exactly as before.
- Expert creatures are a little faster, and bigger groups have more creatures.
- Boss counts are unchanged.
```

CLAUDE TESTS AFTER:
- Run commit b4049ab with his dial settings and the new build with default dials: counts, health and speed match on all four difficulties in several levels, including bonus waves (health may differ by 1 from rounding).
- Boss counts unchanged; dials still default to 100.

---

## S-06: Level names and the silent e rule get recorded voices

Status: tested (passed, Claude Test 5, Nov 27; Mr. Scott's listening check pending)
Goes with: CHECKLIST Step 4; Test 3 voice problem 3

PASTE INTO AI STUDIO:

```
Task: record the missing level name lines and the silent e rule line in the Leda voice. Do only this task.

1. Generate these clips with Leda, calm and clear. Say exactly this text, nothing added.
   - rule.magice.v1: "When a silent e sits at the end, it makes the vowel say its long name."
   - level.w1-l1: "Thornwood Edge"
   - level.w1-l2: "Bramble Crossing"
   - level.w1-l3: "Hollow Bridge"
   - level.w1-l4: "Sunless Ruins"
   - level.w1-l5: "Thornking's Heart"
   - level.w2-l1: "Ashgate Outpost"
   - level.w2-l2: "Smelter Causeway"
   - level.w2-l3: "Ironrift Crossing"
   - level.w2-l4: "Crucible Bastion"
   - level.w2-l5: "The Furnace Core"
   - level.w3-l1: "Dawnbreak Terrace"
2. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with entries under "en" in public/assets/audio/ui/manifest.json using those exact ids. Do not shift or change any existing clip.
3. Keep the repo under 150 files: add no loose audio files. Report the tracked file count and total size before and after.
4. This is not cutscene or story narration. Do not record the level story paragraph or touch any cutscene.
5. Do not change anything else.
6. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- The speaker on every level card says the level name in Leda's voice.
- The silent e Sound Rule card reads its rule line in Leda's voice.
- Older clips (Wave 1, Final wave, Mega Forge) still sound right.
- If you could not generate a clip, say which one. Do not substitute the computer voice or another voice.
```

CLAUDE TESTS AFTER:
- All 12 ids in the manifest, clips inside the sprite length, old entries unchanged.
- `robot_voice_check.py`, plus level card speaker and silent e card: no computer voice.
- File count and size.

---

## S-05: Walkthrough steps get a recorded voice

Status: tested (passed, Claude Test 5, Nov 27; Mr. Scott's listening check pending)
Goes with: CHECKLIST Step 4; Test 3 voice problem 2

PASTE INTO AI STUDIO:

```
Task: record the 7 Level 1 walkthrough steps in the Leda voice. Do only this task.

1. For each step in WALKTHROUGH_STEPS (src/App.tsx), record one clip with Leda, calm and clear. Say the title, pause briefly, then the body, using the exact words in the code today. Say "Rift Locks and Hero Powers" for the "&" in step 6. Do not rewrite any text.
2. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with ids walk.step1 through walk.step7 under "en" in public/assets/audio/ui/manifest.json. Do not shift or change any existing clip.
3. In src/components/BattleHUD.tsx, make the "Hear tutorial step" button call sound.speakUI with the id walk.step plus the step number, with the title and body as fallback text.
4. Keep the repo under 150 files: add no loose audio files. Report the tracked file count and total size before and after.
5. This is tutorial audio. It is not cutscene or story narration, so the cutscene pause does not block it. Touch no cutscene.
6. Do not change anything else: no walkthrough order, text, highlights or Spanish text.
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- All 7 speaker buttons play Leda's voice, and each clip matches the words on screen.
- No clip is cut off or runs into the next one.
- If you could not generate a clip, say which one. Do not substitute another voice.
```

CLAUDE TESTS AFTER:
- walk.step1 to 7 in the manifest, old entries unchanged.
- `robot_voice_check.py`: walkthrough speaker shows no computer voice.
- File count and size.

---

## S-04: Hero powers use the recorded voice

Status: tested (passed, Claude Test 4, Nov 27)
Goes with: CHECKLIST Step 4; Test 3 voice problem 1

PASTE INTO AI STUDIO:

```
Task: make the three hero powers play their recorded voice clips instead of the computer voice. Do only this task.

Cause: castHeroPower in src/game/CanvasBattleEngine.ts sends the speech ids power.rally, power.meteor and power.freeze. public/assets/audio/ui/manifest.json has the recordings under hero.rally, hero.meteor and hero.freeze, so the game never finds them.

1. Change the three ids in castHeroPower to hero.rally, hero.meteor and hero.freeze.
2. Keep the on-screen messages exactly as they are.
3. Tell me what words each of the three existing clips says, if you know from how they were made. If a clip says something that does not fit its power, tell me and do not re-record it yet.
4. Do not change anything else: no audio files, numbers, gameplay, speech checking or save data.
5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- Rally, Meteor and Time Freeze each play a recorded clip. No computer voice.
- The messages on screen look the same as before.
```

CLAUDE TESTS AFTER:
- `robot_voice_check.py`: all three hero powers show no computer voice.
- Diff: only the three ids and the session log changed.

---

## S-03: Top bar fits small Chromebook screens

Status: tested (passed, Claude Test 3, Nov 27)
Goes with: CHECKLIST Step 5; Test 1 problem 8

PASTE INTO AI STUDIO:

```
Task: stop the battle top bar from overlapping on small screens. Do only this task.

Problem: at a 1093 x 614 window (a Chromebook at 125% zoom), the pause button covers the "Send now" part of the wave button in the top bar of src/components/BattleHUD.tsx.

1. Make the top bar fit with no overlap at every window size from 1024 x 576 up to 1920 x 1080.
2. When the window is narrower than 1200 pixels, the hero power buttons (Rally, Meteor, Freeze) show only their icon and charge count (for example "12/15" or "GO!"), and their name moves into the button's title tooltip and aria-label. Wider windows look exactly as they do now.
3. Every top bar button keeps a tap target of at least 32 by 32 pixels.
4. Do not change anything else: no gameplay, numbers, text, Teacher Mode, speech or save data.
5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- At 1093 x 614 and at 1024 x 576, every top bar button is fully visible and none overlap, including "Send now", pause, speed, help, settings, Stop and the Teacher Mode badge.
- At 1366 x 768 the top bar looks the same as before.
```

CLAUDE TESTS AFTER:
- Screenshots and button-overlap check at 1024 x 576, 1093 x 614, 1366 x 768 (student view and Teacher Mode).

---

## S-02: Builder-only difficulty dials (replaces the earlier Easy and Normal balance prompt)

Status: tested (passed, Claude Test 3, Nov 27)
Goes with: CHECKLIST Step 2

Why it changed: Mr. Scott played Easy and Normal and is happy with all four difficulties as they are (Nov 27). He wants dials only for himself while building future levels. Teachers and students never see or change them.

PASTE INTO AI STUDIO:

```
Task: add a Builder Mode with difficulty dials, for the game builder only. Do only this task. With every dial at its default, the game must play exactly as it does now on all four difficulties.

1. Builder Mode
   - In src/lib/metrics.ts add a constant BUILDER_CODE = "runner-build". It is not a setting and is not shown or changeable anywhere in the game.
   - In the Teacher Tools code box (src/components/SettingsModal.tsx), typing BUILDER_CODE turns on Teacher Mode AND Builder Mode. The teacher code still turns on Teacher Mode only.
   - Builder Mode lives in React state in src/App.tsx only, like Teacher Mode. It is never saved and turns off on every page load.
   - While Builder Mode is on, the amber badge reads "Builder Mode on" instead of "Teacher Mode on".

2. Difficulty dials (shown only in Builder Mode)
   - In Settings, add a "Difficulty dials" panel with one row each for Easy, Normal, Hard and Expert.
   - Each row has 4 number fields: Creature health %, Creature speed %, Number of creatures %, Extra words between waves.
   - Defaults: 100, 100, 100, 0 for every row. These multiply on top of the current DIFFICULTIES values in src/data/level1.ts, which do not change.
   - Allowed ranges: health 25 to 300, speed 50 to 200, number 25 to 300, extra words -5 to 10.
   - A "Reset to default" button sets every row back to 100, 100, 100, 0.
   - A "Copy dial values" button copies a short text table of all four rows to the clipboard.
   - Dial values are kept in React state only. They are never saved, and they reset on page load. Do not add any localStorage keys.

3. Apply the dials in one place each, so they work on every level, now and future:
   - Health and speed: where creatures are spawned in src/game/CanvasBattleEngine.ts, multiply on top of the existing hpMult and speedMult.
   - Number of creatures: where wave groups are queued in src/game/CanvasBattleEngine.ts, multiply each group's count and round to the nearest whole number, minimum 1. Bosses are never removed or reduced.
   - Extra words: write one helper function that returns words between waves (the level's waveEvery plus the dial, never below 3 and never above 15). Use it everywhere waveEvery is read: the top bar wave counter, the Rune Forge and the engine. Rift Lock targets do not change.
   - Never change difficulty during a battle based on how the student is doing.

4. Do not change anything else: word lists, crystal rewards, speech checking, voice fits, Spanish supports, Runner Basic Training, defender stats, wave definitions in the level data, Teacher Mode tools, save data keys, Copy Teacher Note.

5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; add to "Mr. Scott's decisions" in BUILD.md: "Difficulty dials are a builder-only tool behind Builder Mode. Teachers and students never see them. Good dial values get written into the game as the real numbers, then dials go back to default. Builder Mode and the dials are removed before release."

Done when:
- A fresh page load shows no dials and no Builder Mode, and Teacher Mode with the teacher code shows no dials either.
- Code runner-build shows the "Builder Mode on" badge and the Difficulty dials panel.
- With all dials at default, Level 1 wave 1 on every difficulty has the same creatures as before (Hard: 10 Rift Wisps and 4 Thornbacks, 8 words to the first wave).
- Setting Normal "Number of creatures" to 50% gives half as many creatures in Level 1 on Normal and no change on the other three difficulties.
- Setting Normal "Extra words" to 2 makes the top bar count 2 more words to the first wave on Normal only.
- Reloading the page turns Builder Mode off and puts every dial back to default.
```

CLAUDE TESTS AFTER:
- Student view and Teacher Mode show no dials; builder code shows them.
- Wave counts and words-to-wave match the level data on all four difficulties at default, in Level 1 and one World 2 level.
- One dial change at a time affects only its own difficulty; reload clears everything; no new localStorage keys.

---

## S-01: Teacher lock for test and setup tools

Status: tested (passed, Claude Test 2, Nov 27)
Goes with: CHECKLIST Step 1; Test 1 problem 1

PASTE INTO AI STUDIO:

```
Task: put every test and setup tool behind a Teacher Mode, so students never see them. Do only this task.

Why: students can see the Playtest buttons (free crystals), the cutscene preview links, the lock Clear buttons, Unlock All Levels and Reset Placement. Students will find them in minutes, skip the reading, and the teacher data becomes meaningless.

1. Add Teacher Mode.
   - In src/lib/metrics.ts settings, add teacherCode (string, default "rift2026"). Do not add a saved "teacher mode on" flag.
   - Teacher Mode lives in React state in src/App.tsx only. It starts off every time the page loads, so a student never inherits it.
   - In src/components/SettingsModal.tsx, add a "Teacher Tools" button at the bottom. Tapping it asks for the teacher code. A right code turns Teacher Mode on. A wrong code shows "That code did not work." and nothing else.
   - While Teacher Mode is on, show a small amber badge "Teacher Mode on" in the top bar of the title screen and the battle screen, with a "Turn off" button.
   - In Teacher Mode, Settings shows a "Change teacher code" field (4 to 20 letters or numbers).

2. Hide these unless Teacher Mode is on (remove them from the page, do not just grey them out):
   - The Playtest panel (Fluent, Steady, Guided) in src/components/RuneForgePanel.tsx, about line 1223.
   - The Opening Scene, Victory Scene and Defeat Scene links in the title header, and the "Preview Opening / Victory / Defeat" links at the bottom of the title screen (src/components/TitleScreen.tsx, about lines 112 to 125 and 660), plus the "Preview" tags on level cards (about line 371).
   - Every lock Clear button: src/components/BattleHUD.tsx (about lines 659, 695 and 734) and src/components/TitleScreen.tsx (about line 571).
   - Unlock All Levels and Reset Placement in src/components/SettingsModal.tsx (about lines 311 to 346). The Unlock All Levels setting itself stays saved as it is now, so a teacher can open levels on a student's device and leave.
   - The "Load MP4" button in src/components/CutscenePlayer.tsx (about line 279).
   - Any other button whose only job is testing or previewing that you find while doing this. List each one in the session log.

3. Do not change anything else. These must keep working exactly as they do now: Rune Forge words and crystals, SAY IT and speech checking, Listen and Pick, Quick Voice Check and voice fits, Spanish and ELL supports, Sound Rule cards, the walkthrough, waves and balance numbers, difficulty choice, Runner Basic Training, save data (do not rename any localStorage keys), and Copy Teacher Note.

4. Housekeeping: run npm run lint and npm run build and fix any errors. Add a docs/SESSION-LOG.md entry. Add this rule to BUILD.md section 3: "Student screens show no test or setup tools. Every new test, preview or unlock tool goes behind Teacher Mode." Also add this rule to BUILD.md: "Cutscene pause: do not create or regenerate any cutscene images, narration or scripts until Mr. Scott says the rest of the build is finished. Cutscenes will be redone as static files as the last step." Keep the repo under 150 files; this task needs no new files.

Done when:
- A fresh page load shows no Playtest panel, no scene preview links, no Clear buttons, no Unlock All Levels, no Reset Placement and no Load MP4.
- Settings, Teacher Tools, code rift2026 shows all of them again plus the amber "Teacher Mode on" badge.
- Reloading the page turns Teacher Mode off.
- A wrong code shows "That code did not work."
- Level 1 still plays start to finish in both SAY IT and Listen and Pick.
```

CLAUDE TESTS AFTER:
- Fresh load at 1366 x 768 and 1093 x 614: none of the listed buttons in the page (search all visible buttons, including inside Settings and the cut scene player).
- Wrong code, right code, reload: Teacher Mode turns on and off as described.
- Scripted run of Level 1 still forges words, builds defenders and launches waves. No new console errors.
- Diff check: only the files named above changed, and no localStorage key was renamed.
- Repo still under 150 files and its size did not grow.

## S-42: Bot crystal estimate and wave length estimate use countScale

Status: tested (0e4519f, Dec 2, Test 29)
Goes with: Test 28 problem 1

```
Task S-42: make two estimates respect countScale. Do only this task.

Files to change: src/balance/bot.ts, src/components/RuneForgePanel.tsx, docs/SESSION-LOG.md.
Leave alone: all level data and balance numbers, CanvasBattleEngine.ts, sim.ts, words, speech, audio, the tutorial, save data.

1. In computeWaveShardsEstimate in src/balance/bot.ts, multiply the non-boss count by (level.countScale?.[difficulty] ?? 1), along with diffCfg.countMult and countPct.
2. In estimateAverageWaveSeconds in src/components/RuneForgePanel.tsx, multiply the non-boss count by (level.countScale?.[difficulty] ?? 1), along with diffCfg.countMult.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-42: bot crystal estimate and wave length estimate now use countScale."

Done when:
- Lint and build pass.
- Balance Lab, seed 101, shows about: W1-L4 Hard random wins 45%, best plan 90% wins / 74% Anchor; W2-L5 Normal 47%, 100% / 97%.
```

CLAUDE TESTS AFTER: diff touches only those files; those two Lab cells match; W2-L4 Normal rechecked on eight rolls.

---

---

## S-59: Stonewatch Pass waves and balance (Crag Troll and Granite Shellback join the fight)

Status: tested (passed Dec 3, Test 38)
Goes with: CHECKLIST "Stonewatch Pass rebuild", Test 37, docs/WORLD3-PLAN.md

Why: the new map made Stonewatch Pass harder (Expert went from about 20% of random plans winning to 0% with the old waves). This gives the level its own waves with the two new creatures and sets new health numbers. Claude tested this exact list on the Lab robot over 8 rolls.

PASTE INTO AI STUDIO:

```
Task S-59: give World 3 Level 2 (Stonewatch Pass) its own wave list and new balance numbers. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL2 only: waves, balance, enemiesSummary), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1 (including W3_LEVEL1.waves, which W3_LEVEL2 copies today), every other level, countScale, startCrystals, waveEvery, words, runes, the map, every creature and defender number, the Balance Lab code, EXPERT_CEILING, speech, audio, the tutorial, the victory finish, save data.

1. In W3_LEVEL2 replace "waves: W3_LEVEL1.waves" with its own list. Exactly these 7 waves (gap and delay in seconds; a group with no delay starts at 0):
   Wave 1, hp 1.12: shieldbearer 4 gap 2.7; galewraith 4 gap 2.1 delay 3.5; cragtroll 1 gap 1 delay 8; cinderimp 4 gap 0.72 delay 11.
   Wave 2, hp 1.3: galewraith 6 gap 1.75; shrieker 4 gap 1.85 delay 3; shieldbearer 5 gap 2.4 delay 6.5; shellback 1 gap 1 delay 10; cinderimp 8 gap 0.6 delay 13.
   Wave 3, hp 1.5: galewraith 8 gap 1.5; weaver 4 gap 3 delay 2.5; shrieker 6 gap 1.55 delay 5.5; cragtroll 2 gap 3 delay 8; splitter 5 gap 2.2 delay 10.
   Wave 4, hp 1.74: shieldbearer 6 gap 1.95; shellback 3 gap 2.6 delay 2.5; galewraith 9 gap 1.35 delay 4.5; weaver 4 gap 2.7 delay 7; shrieker 7 gap 1.4 delay 9; cinderimp 10 gap 0.5 delay 12.
   Wave 5, hp 2.0: galewraith 10 gap 1.2; shellback 4 gap 2.4 delay 2.2; cragtroll 3 gap 2.6 delay 5; weaver 5 gap 2.5 delay 7.5; shrieker 8 gap 1.3 delay 9.5; brute 3 gap 2.8 delay 12; splitter 5 gap 2 delay 14.
   Wave 6, hp 2.28: galewraith 12 gap 1.1; shieldbearer 8 gap 1.7 delay 2; shellback 5 gap 2.2 delay 4.5; weaver 6 gap 2.3 delay 7; shrieker 9 gap 1.2 delay 9; cragtroll 4 gap 2.2 delay 11.5; cinderimp 12 gap 0.44 delay 14.5.
   Wave 7, hp 2.55: galewraith 12 gap 1; shellback 6 gap 2 delay 2; shieldbearer 8 gap 1.6 delay 4; weaver 6 gap 2.1 delay 6.5; shrieker 10 gap 1.12 delay 8.5; brute 4 gap 2.35 delay 11; cinderimp 12 gap 0.4 delay 14; cragtroll 6 gap 1.1 delay 20.
   Write them in the same format as the other levels' waves ({ hp, groups: [{ type, count, gap, delay }] }), in this order.
2. Set W3_LEVEL2.balance to { easy: 0.20, normal: 0.44, hard: 0.28, expert: 0.30 }. countScale stays { normal: 0.77 }.
3. Set W3_LEVEL2.enemiesSummary to: "Crag Trolls, Granite Shellbacks, Gale Wraiths, Shieldbearers, Rift Shriekers, Forge Weavers, Cinder Imps, Rift Splitters, and Ironbark Brutes"
4. In BUILD.md, Mr. Scott's decisions, add: "Stonewatch Pass (W3-L2) has its own waves (S-59): a Crag Troll scouts alone in Wave 1, a Granite Shellback in Wave 2, and Wave 7 closes with a Crag Troll rush. Balance easy 0.20, normal 0.44, hard 0.28, expert 0.30 (Claude, Dec 2). The new Expert lands in the EXPERT_CEILING range. Do not change them without Claude."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-59: Stonewatch Pass waves with Crag Trolls and Granite Shellbacks; balance 0.20, 0.44, 0.28, 0.30."

Done when:
- Lint and build pass.
- World 3 Level 1 waves and numbers are unchanged.
- Stonewatch Pass Wave 1 sends one Crag Troll by itself after the first creatures, and Wave 2 sends one Granite Shellback by itself.
- Balance Lab, seed 101, Plays like Mr. Scott, W3-L2: Easy random plans about 93% (that seed is an unlucky roll for the Lab's own plan, about 80W / 75A); Normal about 58%, 100W / 92A; Hard about 43%, 100W / 100A; Expert about 23%, 100W / 83A. Within 5 points is fine.
```

CLAUDE TESTS AFTER: diff touches only W3_LEVEL2 fields, BUILD.md and the log; dump W3_LEVEL2 and compare to this list; W3_LEVEL1 waves byte-for-byte the same; allcells on w3-l2 seed 101 and 8 rolls on Hard and Expert; headless play to Wave 2 on Normal to see the two scouts walk the switchbacks.

---

## S-60: Acid Sprayer picture on its button (build bar and Loadout)

Status: tested (passed Dec 3, Test 38)
Goes with: Test 37 problem 1

Why: every defender button shows its picture except the Acid Sprayer, which shows an empty purple square. The picture list in App.tsx names each defender by hand and S-57 did not touch that file.

PASTE INTO AI STUDIO:

```
Task S-60: the Acid Sprayer button shows an empty square instead of its picture. Do only this task.

File to change: src/App.tsx (the setDefenderThumbs call inside loadGameSprites().then, about line 532), docs/SESSION-LOG.md.
Leave alone: everything else, including the sprites, the engine and the Balance Lab.

1. Today setDefenderThumbs lists archer, spike, golem, frost, ember, tesla, rail and gravity by hand. Build the object from ALL_DEFENDER_ORDER instead: for each defender id, if bank.sprites[id] exists, use bank.sprites[id].dataUrl. That way every future defender gets its picture without another change here. Import ALL_DEFENDER_ORDER from src/data/level1.ts if App.tsx does not already.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-60: defender button pictures come from ALL_DEFENDER_ORDER (Acid Sprayer picture fixed)."

Done when:
- Lint and build pass.
- On Stonewatch Pass the Acid Sprayer button in the build bar and in the Loadout shows the green tank picture.
- Every other defender button looks the same as before.
```

CLAUDE TESTS AFTER: screenshot of the build bar and Loadout on W3-L2 at both sizes; every button has a picture.

---

## S-61: Rift label moves below the Rift when it is near the top edge

Status: tested (passed Dec 3, Test 38)
Goes with: Test 37 problem 2

Why: on Stonewatch Pass the Rift sits near the top of the map. Its label ("The Rift · wave incoming") is drawn above it, so on a Chromebook (1093 x 614) it slides under the Pause and Stop buttons.

PASTE INTO AI STUDIO:

```
Task S-61: keep the Rift label clear of the top buttons. Do only this task.

File to change: src/game/CanvasBattleEngine.ts (drawLandmarkBadges only), docs/SESSION-LOG.md.
Leave alone: everything else, including the Rift Anchor label, the map data and the Balance Lab.

1. In drawLandmarkBadges the Rift pill is drawn at (riftPos.x + 28, riftPos.y - 62). If riftPos.y - 62 is less than 130 (world pixels), draw it at (riftPos.x + 28, riftPos.y + 74) instead, below the Rift. Every level whose Rift is lower on the map keeps the label where it is now.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-61: Rift label moves below the Rift when the Rift is near the top edge."
3. Remind Mr. Scott to sync now (end of the S-59 to S-61 batch).

Done when:
- Lint and build pass.
- On Stonewatch Pass the Rift label sits just below the Rift gate and does not touch the top buttons at 1366 x 768 or 1093 x 614.
- On World 3 Level 1 and World 1 Level 1 the Rift label is where it was.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: screenshots of W3-L2, W3-L1 and W1-L1 at both sizes.

---

## S-56b: Balance Lab robot spots for the new Stonewatch map

Status: tested (passed Dec 2, Test 37)
Goes with: S-56. Mr. Scott ran S-56 before step 5 (the robot spots) was added to it.

PASTE INTO AI STUDIO:

```
Task S-56b: one small Balance Lab fix that goes with S-56. Do only this task.

File to change: src/balance/bot.ts (one condition), docs/SESSION-LOG.md.
Leave alone: everything else, including the new Stonewatch Pass map from S-56 and EXPERT_CEILING.

1. In src/balance/bot.ts, augmentSpotsForMrScott uses MR_SCOTT_W3_EXACT_SPOTS when level.id is 'w3-l1' or 'w3-l2'. Those are Mr. Scott's tower spots on the Dawnbreak Terrace map, and Stonewatch Pass now has its own map. Change the condition to 'w3-l1' only.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-56b: Lab robot uses the Dawnbreak tower spots on W3-L1 only."
3. Remind Mr. Scott to sync now (this sync also carries S-56).

Done when:
- Lint and build pass.
- The Balance Lab runs W3-L1 and W3-L2 with no errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: tested together with S-56.

---

## S-57: Acid Sprayer (new defender for Stonewatch Pass)

Status: tested (passed Dec 2, Test 37)
Goes with: docs/WORLD3-PLAN.md (Stonewatch Pass), Mr. Scott approved the plan (Dec 2)

Why: Stonewatch Pass gets one new defender. The Acid Sprayer does little damage but strips armor for a few seconds, so other towers hit at full power. In S-58 its acid also stops the Crag Troll from healing.

PASTE INTO AI STUDIO:

```
Task S-57: add a new defender, the Acid Sprayer, unlocked in World 3 Level 2 (Stonewatch Pass). Do only this task.

Files to change: src/data/level1.ts (DefenderType, DEFENDERS, ALL_DEFENDER_ORDER, W3_LEVEL2.defenders), src/game/CanvasBattleEngine.ts (firing, the new damage type, drawing), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), src/game/sprites.ts (new sprite), one new sprite image in src/assets/images, src/data/ellSpanish.ts (Spanish name and descriptions), BattleHUD.tsx only if a defender list there needs the new type, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other defender and creature, every level's waves and balance numbers, W3_LEVEL1 and every level before Stonewatch Pass, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add DefenderType 'acid', named "Acid Sprayer", shortName "Acid", kind 'tower'. Add it to the end of ALL_DEFENDER_ORDER.
   desc: "Sprays acid that melts armor for a few seconds, so your other towers hit at full power. Ground creatures only."
2. Numbers (these are starting numbers; Claude retunes them after testing):
   - cost 115, up [80, 120]
   - Level 1: dmg 6, range 5.0, rate 1.2, splash 1.6, armorShred 2.5
   - Level 2: dmg 8, range 5.4, rate 1.3, splash 1.8, armorShred 3.0
   - Level 3: dmg 11, range 5.8, rate 1.4, splash 2.0, armorShred 3.5
   - Specialty a, "Caustic Cloud", cost 175: dmg 12, range 6.2, rate 1.4, splash 2.8, armorShred 4.0. desc: "A wide burst of acid that melts the armor of a whole pack."
   - Specialty b, "Melt Jet", cost 175: dmg 34, range 6.4, rate 1.1, no splash (one target), armorShred 6.0. desc: "A focused stream that melts one big creature's armor for a long time."
3. How it fires: like the Ember Cannon's lobbed shell (copy that code path), with these differences:
   - It never targets flying creatures.
   - A new damage type 'acid'. Acid damage ignores armor and has no resist.
   - Every creature in the splash gets armorShred for the listed seconds (use the existing armorShredTimer, the same one Rail Shatter Coil uses).
   - Also set a new creature timer, corrodeTimer, to the same seconds (in CreatureRuntime in the engine and in sim.ts). Count it down like armorShredTimer. Nothing reads it yet; S-58 uses it to stop healing.
   - Look: a bright green glob and a green splash. A corroded creature gets a faint green drip or tint while corrodeTimer is above 0. No effect in Focus Mode or Reduced Motion beyond the tint.
4. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a squat stone and brass tank with a nozzle on a swivel, green glowing liquid in glass panels. Under 120 KB. Use the same sprite for all levels of the tower, the way the other towers do.
5. Unlock: add 'acid' to the end of W3_LEVEL2.defenders. No other level gets it yet.
6. Spanish (ellSpanish.ts): nameEs "Rociador de Ácido", descEs "Rocía ácido que derrite la armadura por unos segundos, para que tus otras torres hagan daño completo. Solo criaturas de tierra." Specialty a: "Nube Cáustica", "Una ráfaga amplia de ácido que derrite la armadura de todo un grupo." Specialty b: "Chorro Derretidor", "Un chorro concentrado que derrite la armadura de una criatura grande por mucho tiempo."
7. Balance Lab: sim.ts plays the Acid Sprayer exactly like the game (same targeting, splash, shred, corrodeTimer, no fliers). In bot.ts, random plans may pick it whenever the level offers it. The counter-aware buyer treats it as a counter for armored creatures (armor 0.3 or more), the same way it treats the Rail Turret.
8. In BUILD.md, Mr. Scott's decisions, add: "Acid Sprayer (S-57): World 3 Level 2's new defender. Acid damage ignores armor, never hits fliers, strips armor (armorShredTimer) and sets corrodeTimer. Starting numbers; Claude tunes them. One new defender and two new creatures in every new level (Mr. Scott, Dec 2)."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-57: Acid Sprayer added to Stonewatch Pass."
10. This prompt adds art: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Stonewatch Pass shows the Acid Sprayer in the Loadout; World 3 Level 1 and earlier levels do not.
- It fires green globs at ground creatures only and never at fliers.
- Creatures it hits show the green tint, and an Archer then hits a Shieldbearer for clearly more damage while the tint lasts.
- Both specialties can be bought and work.
- Spanish captions show the Spanish name and description.
- The Balance Lab runs W3-L2 on all four difficulties with no errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless: place an Acid Sprayer, force-spawn Shieldbearers and Shriekers, check no shots at fliers, armorShredTimer and corrodeTimer set, damage with and without shred; compare the game and the Lab sim on one fixed wave; sprite size and white keying; Spanish text.

---

## S-58: Crag Troll and Granite Shellback (new creatures for Stonewatch Pass)

Status: tested (passed Dec 2, Test 37)
Goes with: docs/WORLD3-PLAN.md (Stonewatch Pass)

Why: Stonewatch Pass gets two new creatures that need the right defenders. The Crag Troll heals unless fire or acid stops it. The Granite Shellback has a thick stone shell that acid or the Rail Turret breaks. This prompt adds them to the game and the Lab with Intel cards. They do not go into any wave yet; S-59 does that after Claude tests the waves on the Lab robot.

PASTE INTO AI STUDIO:

```
Task S-58: add two new creatures, the Crag Troll and the Granite Shellback. Do only this task. Do not put them in any wave yet.

Files to change: src/data/level1.ts (CreatureType, CreatureDef, CREATURES), src/game/CanvasBattleEngine.ts (regen and burn timer, drawing), src/balance/sim.ts and src/balance/bot.ts (same rules), src/game/sprites.ts (two new sprites), two new sprite images in src/assets/images, src/data/intel.ts (two cards), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every existing creature and defender, every level's waves and balance numbers, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add to CreatureDef an optional field regen (share of max health healed per second).
2. Add to CreatureRuntime (engine and sim.ts) a burnTimer. Any hit with damageType 'fire' sets burnTimer to 2.0 seconds. Count it down every frame.
3. Regen rule (engine and sim.ts, same code): a creature with regen heals regen x maxHp x dt each frame, never above maxHp, unless corrodeTimer > 0 (acid, from S-57) or burnTimer > 0. While it is healing, show small green plus sparks rising from it (none in Focus Mode or Reduced Motion). While corroded or burning, no sparks.
4. Crag Troll: id 'cragtroll', name "Crag Troll", hp 210, speed 1.0, anchor 3, shards 6, hit 16, size 1.22, armor 0.15, slowResist 0.2, regen 0.06.
   Sprite: a hulking mossy mountain troll with gray stone skin and a club made of rock, hand-inked, 1:1 on pure white, facing the same way as the other walking creatures. Under 120 KB.
5. Granite Shellback: id 'shellback', name "Granite Shellback", hp 240, speed 0.85, anchor 3, shards 7, hit 18, size 1.2, armor 0.6, fireResist 0.4, electricResist 0.3, slowResist 0.3, gravityResist 0.6.
   Sprite: a low, wide beast like a giant armadillo or tortoise whose shell is cracked gray granite with glowing purple rift veins, hand-inked, 1:1 on pure white, same facing. Under 120 KB.
6. Intel cards in src/data/intel.ts (exact text):
   cragtroll:
     does: "The Crag Troll heals itself very fast. If you only hit it a little, it will be fine again in a few seconds."
     beats: "Fire and acid stop the healing, so spray it with an Acid Sprayer or burn it with an Ember Cannon first."
     esDoes: "El Crag Troll se cura muy rápido. Si solo lo golpeas un poco, en unos segundos estará bien otra vez."
     esBeats: "El fuego y el ácido detienen la curación, así que rocíalo con un Acid Sprayer o quémalo con un Ember Cannon primero."
   shellback:
     does: "This creature wears a thick stone shell. Arrows, fire and lightning barely scratch it."
     beats: "Acid melts the shell, so every tower hits it at full power. A Rail Turret can also punch right through it."
     esDoes: "Esta criatura lleva un caparazón grueso de piedra. Las flechas, el fuego y los rayos casi no le hacen daño."
     esBeats: "El ácido derrite el caparazón, así que todas las torres le hacen daño completo. Una Rail Turret también lo atraviesa."
   World 3 cards use tap-a-word audio. Every word on these cards must play in Leda's voice when tapped. If a word has no clip yet, record it in Leda's voice and run npm run check:audio (0 problem clips).
7. Balance Lab: sim.ts heals and burns exactly like the game. In bot.ts the counter-aware buyer treats a level with regen creatures as needing fire or acid, and a level with armor 0.5 or more as needing acid or rail.
8. In BUILD.md, Mr. Scott's decisions, add: "Crag Troll (regen 6% a second, stopped by fire or acid for 2 seconds after a hit) and Granite Shellback (armor 0.6, resists fire, shock and gravity) are Stonewatch Pass's new creatures (S-58). Starting numbers; Claude tunes them and places them in waves (S-59)."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-58: Crag Troll and Granite Shellback added (not in waves yet)."
10. This prompt adds art and audio: remind Mr. Scott to sync now.

Done when:
- Lint and build pass, and npm run check:audio shows 0 problem clips.
- No level's waves changed: every level plays exactly as before.
- In Teacher Mode, the Intel card text is correct for both creatures, and every word on the cards plays in Leda's voice when tapped.
- Both sprites show on a clean background (no white box).
- The Balance Lab runs W3-L2 with no errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless: force-spawn each creature on Stonewatch Pass, check troll healing on and off with Ember and Acid hits, sparks off in Reduced Motion, Shellback damage from Archer, Rail and Acid-then-Archer; game and Lab sim heal the same on one fixed setup; word clips on the cards; then design the S-59 waves on the Lab robot over 8 rolls.

---

## S-56: Stonewatch Pass gets its own map (switchbacks down the pass)

Status: tested (passed Dec 2, Test 37)
Goes with: docs/WORLD3-PLAN.md (Stonewatch Pass), Mr. Scott (Dec 2: "I don't like the repeat map")

Why: World 3 Level 2 reuses the Dawnbreak Terrace map from Level 1. This prompt gives it its own map only. Waves, creatures, words and balance stay as they are for now; new creatures, a new defender and new waves come in later prompts.

PASTE INTO AI STUDIO:

```
Task S-56: give World 3 Level 2 (Stonewatch Pass) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL2 map fields only), src/game/sprites.ts (the 'w3-l2' map entry only), src/balance/bot.ts (one condition, step 5), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1 and its map, every other level, W3_LEVEL2 waves, balance, countScale, words, runes, cutscenes, creatures, defenders, speech, audio, the tutorial, the victory finish, save data, and the Balance Lab code. Do not change EXPERT_CEILING in src/balance/labTypes.ts: it keeps the old Stonewatch Pass numbers (100% win, 78% Anchor) as the Expert reference.

1. Make a new battlefield image: src/assets/images/map_w3_l2_stonewatch_pass_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Style: the same World 3 look as map_w3_l1_dawnbreak_terrace (2.5D top-down hand-inked illustration, sunlit alpine terraces, pale cobblestone road the same width as Dawnbreak, clouds past the cliff edges). Open buildable grass, no painted tower pads.
   Layout (positions are fractions of width and height, measured from the top left):
   - The purple rift swirls inside the arch of a ruined stone watchtower gate at the upper right (about 0.84, 0.15).
   - The road leaves the gate heading left along a cliff ledge (about y 0.20), to a tight hairpin turn on the left side (about x 0.21, y 0.33).
   - It runs back right across a wide grassy terrace (about y 0.43), to a second tight hairpin on the right side (about x 0.77, y 0.56).
   - It turns left and down through a narrow rocky gorge between two tall carved stone watchtowers (about x 0.56 to 0.66, y 0.62 to 0.67).
   - It crosses a short stone arch bridge over a misty chasm (about x 0.48, y 0.72 to 0.78).
   - It ends at the Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) at the lower center (about 0.47, 0.85).
   - The grass inside both hairpins is open and wide enough for several towers.
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) plain grass or cliff with no road, so the Rift Locks bar stays clear.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l2' at the new image. 'w3-l1' stays on the Dawnbreak image.
3. In W3_LEVEL2 (src/data/level1.ts) give the level its own map fields instead of copying W3_LEVEL1:
   - pathUv: trace the center line of the painted road from the rift gate to the Anchor platform, 18 to 26 points, so creatures walk on the road.
   - riftUv at the gate arch, campUv on the Anchor platform, wardenUv on open ground just right of the Anchor.
   - riverUv: [].
   - noBuildPolys: the cliff drops and cloud edges, the watchtower gate, both gorge walls and the two watchtowers, and the chasm under the bridge. Label each one. Towers may still go on all open grass, including inside both hairpins.
   - backdropImage: the new image.
   - description: "Wind-carved watchtowers guard the switchbacks of Stonewatch Pass. Build inside the hairpin turns to cover two roads at once while you master silent-e long o (o_e) and keep your a_e and i_e skills sharp."
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must still snap to the road, including on the bridge and in the gorge. The existing rule stays: no trail defenders in the first quarter of the trail.
5. In src/balance/bot.ts, augmentSpotsForMrScott uses MR_SCOTT_W3_EXACT_SPOTS for both 'w3-l1' and 'w3-l2'. Those spots are Mr. Scott's tower spots on the Dawnbreak map. Change the condition so they apply to 'w3-l1' only. Change nothing else in the Balance Lab.
6. In BUILD.md, Mr. Scott's decisions, add: "Every level has its own map; no reused maps (Mr. Scott, Dec 2). Stonewatch Pass (W3-L2) map: switchbacks down the pass, two hairpins, a gorge and a bridge (S-56). EXPERT_CEILING keeps the old Stonewatch Pass numbers (100% win, 78% Anchor) as the Expert reference."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-56: Stonewatch Pass has its own switchback map; waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- World 3 Level 2 shows the new switchback map; World 3 Level 1 still shows Dawnbreak Terrace.
- Creatures walk on the painted road the whole way, from the gate to the Anchor.
- Towers cannot be placed on cliffs, the gorge walls, the watchtowers or the chasm; they can be placed inside both hairpins.
- Spike Pits snap onto the bridge and the gorge road.
- Nothing important sits under the Rift Locks bar in the bottom-left corner.
- The image is under 300 KB.
- Balance Lab: Expert ceiling still reads W3-L2, 100% win, 78% Anchor. The Lab runs W3-L2 without errors.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; overlay pathUv and noBuildPolys on the image at 1366 x 768 and 1093 x 614 and check the road match; force-spawn creatures and watch them walk it; try tower and trail placement on every no-build area and both hairpins; full Lab run on W3-L2 (all four difficulties, 8 rolls) to see how far the new map moves balance before S-59. Mr. Scott checks by hand: does the map look good and feel different from Level 1.

---

---

## S-62: Loadout and Intel always on screen (Chromebook at 125% zoom)

Status: tested (passed Dec 3, Test 40)
Goes with: Test 38 problem 1

Why: at 1093 x 614 the bottom bar is too wide. Loadout and Intel sit off the right edge until a student swipes the bar sideways, so most students will never find them.

PASTE INTO AI STUDIO:

```
Task S-62: keep the Loadout and Intel buttons on screen at 1093 x 614. Do only this task.

Files to change: src/App.tsx (the bottom defender bar footer only), docs/SESSION-LOG.md.
Leave alone: what every button does, the tutorial steps and data-tut names, the Loadout and Intel pop-ups, the engine, the top bar, the Rune Forge, save data.

1. Move the Loadout button out of the scrolling area. Only the defender cards scroll sideways (give that area min-w-0 and overflow-x-auto, and keep data-tut="defender-bar" on it). Loadout and Intel sit right after it with shrink-0, so they never scroll away. Give the left group min-w-0.
2. The placement hint on the right ("Tap a defender to place") shows only at xl width and up (hidden xl:flex instead of hidden lg:flex).
3. Below xl width, make the defender cards a little tighter: px-1.5 instead of px-2.5, gap-1 inside each card, gap-1.5 between cards. At xl and up they look as they do now.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-62: Loadout and Intel stay on screen on small Chromebook windows."

Done when:
- Lint and build pass.
- At 1093 x 614 on Stonewatch Pass, all six defender cards, Loadout and Intel are fully visible with Spanish captions off.
- With Spanish captions on, Loadout and Intel are still fully visible; only the defender cards scroll.
- At 1366 x 768 the bar looks as before, with the hint on the right.
- The Level 1 tutorial still spotlights the defender buttons and Intel correctly.
```

CLAUDE TESTS AFTER: tools/studio-tests/bar_check.py at both sizes, Spanish on and off; tutorial_end_check.py.

---

## S-63: Rift Anchor count stays on screen

Status: tested (passed Dec 3, Test 40)
Goes with: Test 38 problem 2

Why: at 1093 x 614 on World 2 Levels 3 to 5 the "Rift Anchor 20/20" label runs under the Rune Forge panel, so students cannot read how many lives are left.

PASTE INTO AI STUDIO:

```
Task S-63: keep the battlefield labels fully on screen. Do only this task.

File to change: src/game/CanvasBattleEngine.ts (drawWorldPill only), docs/SESSION-LOG.md.
Leave alone: everything else, including the camera, handleResize, the map data and the S-61 rule for the Rift label.

1. In drawWorldPill, after the pill width w is measured, keep the pill's center x inside the visible battlefield: no less than this.screenToWorld(0, 0).x + w / 2 + 8 and no more than this.screenToWorld(this.viewW, 0).x - w / 2 - 8. Use that x for both the pill and its text. A label that already fits does not move.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-63: battlefield labels stay inside the visible map."
3. Remind Mr. Scott to sync now (end of the S-62 and S-63 batch).

Done when:
- Lint and build pass.
- At 1093 x 614 on World 2 Levels 3, 4 and 5, the whole "Rift Anchor 20/20" label and the whole Rift label are readable.
- On World 3 Level 1 at 1366 x 768 the labels are where they were.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: screenshots of W2-L3, W2-L4, W2-L5 and W3-L1 at both sizes.

---

## S-67: Win badges for each difficulty on the level cards

Status: tested (passed, Test 41)
Goes with: Mr. Scott's choice Dec 3 (badges on today's title page instead of a world map for now; mockup Level-cards-with-wins.png)

Why: students can't see which difficulties they have beaten. A lit badge per difficulty gives a reason to replay a level on Hard or Expert. The game saves only one star score per level today, so it first needs to save wins by difficulty. This is also the first step if a painted world map is added later.

PASTE INTO AI STUDIO:

```
Task S-67: save wins by difficulty and show them on the title page level cards and difficulty buttons. Do only this task.

Files to change: src/lib/metrics.ts (StoredProgress, defaultProgress, loadProgress), src/App.tsx (the battle-finished progress update only), src/components/TitleScreen.tsx (level cards and the difficulty selector only), docs/SESSION-LOG.md, BUILD.md.
Leave alone: levelStars, levelWins, wins, losses, battles, unlock rules, the battle engine, the Balance Lab, words, Teacher Mode tools, and every other screen.

1. Save data (metrics.ts). Add to StoredProgress:
   levelDifficultyStars: Record<string, Partial<Record<DifficultyId, number>>>
   It holds the best stars for each level and difficulty the student has WON. Default {}.
   loadProgress: read it if present (keep only easy, normal, hard, expert with numbers 1 to 3). If it is missing (older saves), build it once: for every level with levelWins above 0 (or levelStars above 0), set { easy: that level's levelStars, at least 1 }. Older wins did not record a difficulty, so they count as Easy wins and nothing claims more than we know.

2. Saving a win (App.tsx, where levelStars and levelWins are updated after a battle). When res.win is true and the level is not the placement level, set levelDifficultyStars[lv.id][difficulty] to the higher of its old value and res.stars, using the difficulty the battle was played on (settings.difficulty, default 'normal'). A loss changes nothing.

3. Level cards (TitleScreen.tsx). Under the sounds line of every unlocked level card, add a row of four small badges in DIFFICULTY_ORDER, labeled E, N, H, EX. Size about 26 x 16 px, rounded, text 10 px extra bold.
   Won on that difficulty: filled in the difficulty's own color from the selector (easy emerald-400, normal cyan-400, hard amber-400, expert rose-400), dark text, a soft glow.
   Not won yet: dark fill (#151a2e), border slate-700, text slate-500.
   Each badge has a title and aria-label, for example "Hard: won, 2 stars" or "Expert: not won yet".
   Locked and Coming Soon cards show no badges. The stars at the top right stay as they are.

4. Difficulty selector (TitleScreen.tsx). Under each difficulty name, add a second small line (10 px, semibold) for the selected level: "✓ won" when levelDifficultyStars has that difficulty for the selected level, "not yet" otherwise. "✓ won" uses the difficulty's color when the button is not selected and dark text when it is selected; "not yet" is slate-500 (dark text when selected). Button sizes may grow to fit the second line; keep them in one row at 1093 x 614.

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-67: wins saved by difficulty; E N H EX badges on level cards and won/not yet under the difficulty buttons." Add to the Mr. Scott's decisions list in BUILD.md: "The title page shows which difficulties each level has been won on (E N H EX badges, won/not yet on the difficulty buttons). Wins from before Dec 3 count as Easy wins. A painted world map may replace the level cards later; it would read the same save data. (Mr. Scott, Dec 3, S-67)"
```

Done when (Mr. Scott checks):
1. On the title page, levels you already beat show a green E badge; the other badges are dark.
2. Pick a level, choose Hard, win it. Back on the title page that level's H badge is lit orange and the Hard button says "✓ won".
3. Lose a level on Expert: nothing new lights.
4. Reload the page: the badges are still there.
5. Sync (end of the S-64 to S-67 batch).

CLAUDE TESTS AFTER:
- Load an older save (no levelDifficultyStars) in headless Chrome: beaten levels show only E lit; nothing else in the save changes.
- Force a win on Hard through the engine: H lights, stars saved, reload keeps it; a forced loss lights nothing.
- Screenshots at 1366 x 768 and 1093 x 614: badges fit on every card in Worlds 1 to 3, difficulty buttons stay in one row.

---

## S-66: Free Placement is in every level now: remove the leftover "unlock" wording

Status: tested (passed, Test 41)
Goes with: Mr. Scott's report Dec 3 (World 3 Level 1 results screen says "Free Placement unlocked for World 3"); Test 40 problem 1 and 2

Why: Free Placement now works in every level, but World 3 Level 1 still tells students they just earned it (results screen, level card, opening scene, defeat tip), and World 2 Level 5 promises it as a reward. Students who placed towers freely since World 1 will be confused. Also, at 1366 x 768 with Spanish captions on, the placement hint pushes the newest defender card partly off the bar.

PASTE INTO AI STUDIO:

```
Task S-66: Free Placement is in every level now. Remove the leftover wording that calls it a World 3 unlock, and fix one bottom bar spacing case. Do only this task.

Files to change: src/data/level1.ts (the lines below only), src/data/ellSpanish.ts (the w3-l01-open-v1-2 captions only), src/App.tsx (the placement hint class only), docs/SESSION-LOG.md.
Leave alone: freePlacement flags and placement code, every word list, waves, balance, cutscene images, audio files, and everything else.

1. src/data/level1.ts:
   a. W2_LEVEL5.rewardSummary: change 'World 3: The Silver Spires + Free Placement unlock' to 'World 3: The Silver Spires Unlocked'.
   b. W3_LEVEL1.headline: change 'Free Placement at Dawnbreak Terrace' to 'Hold Dawnbreak Terrace'.
   c. W3_LEVEL1.rewardSummary: change 'Free Placement unlocked for World 3' to 'Stonewatch Pass road opens ahead'.
   d. W3-L1 opening cutscene, beat 'w3-l01-open-v1-2':
      voiceText becomes 'Watch for silent e in the Rune Forge. It makes the vowel say its long name. Lock in long a and long i to seal Dawnbreak Terrace.'
      captions become ['Watch for silent e in the Rune Forge.', 'Master silent-e long vowels (a_e and i_e) to seal Dawnbreak Terrace.']
      voiceStyle becomes 'Encouraging, energetic mentor.'
   e. W3-L1 defeat cutscene: in its voiceText, change 'With Free Placement, cluster a Frost Totem' to 'Cluster a Frost Totem'. Captions stay.
   f. WORLDS.w3.subtitle: remove ' · Free Placement' from the end, so it reads 'Silent-E Long Vowels (a_e, i_e, o_e, u_e, e_e)'.
   If any of these lines has a cached voice clip, delete only that clip's manifest entry so the new text is read instead. This is a correction of wrong text; it does not lift the cutscene pause.

2. src/data/ellSpanish.ts, key 'w3-l01-open-v1-2': the captions become
   ['Busca la e muda en la Forja de Runas.', 'Domina las vocales largas con e muda ("a_e" e "i_e") para sellar la Terraza del Alba.']

3. src/App.tsx, the placement hint at the right of the bottom bar ("Tap a defender to place"): when Spanish captions are on, show it only at 2xl width and up ('hidden 2xl:flex'); when they are off, keep 'hidden xl:flex' as now.

4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-66: removed leftover Free Placement unlock wording; Spanish bar fits at 1366."
```

Done when (Mr. Scott checks):
1. Win World 3 Level 1 (or check the level card on the World 3 map): no line says Free Placement was unlocked; the results screen says "Stonewatch Pass road opens ahead".
2. The World 2 Level 5 results screen says "World 3: The Silver Spires Unlocked".
3. At a normal laptop size with Spanish captions on, every defender card in Stonewatch Pass shows in full beside Loadout and Intel.

CLAUDE TESTS AFTER:
- grep the Studio data for "Free Placement unlock" and "You earned Free Placement": none left.
- tools/studio-tests (Test 40 script s62_63.py): at 1366 x 768 Spanish, the defender bar no longer scrolls.

---

## S-64: Teach the game two new silent e sounds (u_e and e_e)

Status: tested (passed, Test 41; Azure ju gap fixed in S-68)
Goes with: CHECKLIST "W3-L3 Skyreach Bridge"; DESIGN.md "World 3 Level 3"

Why: Skyreach Bridge teaches long u (cube, rule) and long e (these, theme) with silent e. The game only knows silent e for a, i and o. Today a long e word like "theme" would be checked as if any vowel were fine, "them" would not be caught as the dropped-e mistake, and "use" would be blended letter by letter. Long u also has two sounds: /yoo/ in cube and /oo/ in rule, so each word needs to play its own vowel sound. This prompt changes code only. The words, clips and level come in S-65.

PASTE INTO AI STUDIO:

```
Task S-64: teach the game silent e long u (u_e, two sounds) and silent e long e (e_e). Code only. Do only this task.

Files to change: src/lib/speech.ts, src/lib/audio.ts, src/data/level1.ts (the WordEntry and PatternRule types and PATTERN_RULES only), src/components/RuneForgePanel.tsx, src/components/SoundRuleModal.tsx, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, the engine, the Balance Lab, src/data/placement.ts, audio files, save data, every existing pattern rule and Spanish tip.

1. New optional field on WordEntry: vowelSound?: string. It names the sound clip the word's vowel tile plays. When it is missing, the vowel tile plays the word's pattern, exactly as today. Only long u words that say /oo/ will set it, to 'u_e_oo'.

2. New optional field on PatternRule: sound?: string, the sound clip the rule card plays for "/sound/ as in key word". When it is missing, use shortLabel as today.

3. PATTERN_RULES: add three entries.
   u_e:    label 'Long u (u_e)', shortLabel 'u_e', show '/ū/', word 'cube', ruleAudioId 'rule.magice.v1', ruleLine 'When a silent e sits at the end, it makes the vowel say its long name.'
   u_e_oo: label 'Long u (u_e)', shortLabel 'u_e', sound 'u_e_oo', show '/oo/', word 'rule', ruleAudioId 'rule.magice.uoo.v1', ruleLine 'With a silent e at the end, u can also say oo, like in rule.'
   e_e:    label 'Long e (e_e)', shortLabel 'e_e', show '/ē/', word 'these', ruleAudioId 'rule.magice.v1', ruleLine 'When a silent e sits at the end, it makes the vowel say its long name.'
   (The clips snd:u_e, snd:u_e_oo, snd:e_e, the key words and rule.magice.uoo.v1 arrive in S-65. Until then the game falls back to the computer voice for them. That is expected.)

4. Silent e now includes e. Change /^[aiou]_e$/ to /^[aeiou]_e$/ in all three places in SoundRuleModal.tsx and in RuneForgePanel.tsx.

5. Rule card and tiles use the word's own vowel sound.
   a. RuneForgePanel.tsx: add vowelSound?: string to the ruleModal state, set it from cur.vowelSound in openRuleForCurrent, and pass it to SoundRuleModal as a new prop.
   b. SoundRuleModal.tsx: rule = getPatternRule(vowelSound || pattern). The Spanish tip still uses pattern. The "/sound/ as in" step plays rule.sound || patternDisplay. In the sound-by-sound blend and on the tiles, the target tile plays vowelSound || pattern.
   c. RuneForgePanel.tsx word tiles: the target tile and the silent e tile play cur.vowelSound || curPat.

6. Slow blend (src/lib/audio.ts speakWordSlow):
   a. Add an optional fourth argument vowelSound?: string. RuneForgePanel passes cur.vowelSound.
   b. Treat a word as silent e when it has 3 or more parts (today 4 or more, so "use" was missed), the last part is e, the part two from the end is a, e, i, o or u (today a, i, o or u), and the part before the e is a consonant.
   c. The vowel tile plays vowelSound when given, otherwise `${vowel}_e` as today.
   d. In phonemeFallbackText add e_e: 'ee', u_e_oo: 'oo', and change u_e to 'you'.

7. Speech checking (src/lib/speech.ts). Use this pattern for a silent e word in all three places (inferWordPatterns, shortVowel, isVceTarget):
   /^[bcdfghjklmnpqrstvwxyz]*([aeiou])[bcdfghjklmnpqstvxz]e$/
   Changes from today: zero starting consonants are allowed (use), e counts as a silent e vowel (theme, these), and r, w and y never count as the consonant right before the final e (here and were are not silent e words). r, w and y still count as starting consonants (ride, rope, rule). In isVceTarget the vowel group can stay without parentheses.
   a. LONG_VCE: add e: 'i'. Keep u: 'u' (both /yoo/ and /oo/ have the vowel u).
   b. DEFAULT_PATTERN_FLOOR (the table with u_e): add e_e: { base: 52, min: 28, forbiddenSwaps: ['ɛ', 'ɪ', 'æ', 'eɪ', 'aɪ', 'ɑ', 'ʌ', 'oʊ'] }.
   c. Add 'e_e' to the vowel pattern list ['a', 'e', 'i', 'o', 'u', 'a_e', 'i_e', 'o_e', 'u_e'] in scoreAzureWord.
   d. acceptsWord (pin and pen support): skip a vowel that is part of a silent e word, so theme never also accepts "thime".
   e. The dropped silent e catch now also covers e: "them" heard for "theme" is a miss unless the long e scores 84 or more (74 with grace), the same numbers as a, i, o and u.

8. Lock color: in BattleHUD.tsx VOWEL_LOCK_STYLES add e_e: LOCK_STYLE_PALETTE[0].

9. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as o_e:
   u_e: label 'Long u (u_e)', soundTile 'u_e', anchor 'cube', contrast 'cub', contrastPattern 'u', tip 'Let the silent e make the u say its long name, "you", or "oo" like in rule. Round your lips.', swapHint 'Say "you" or "oo" instead of the short "u" in cub.'
   e_e: label 'Long e (e_e)', soundTile 'e_e', anchor 'theme', contrast 'them', contrastPattern 'e', tip 'Let the silent e make the e say its long name, "ee". Smile as you say it.', swapHint 'Stretch the vowel into "ee" instead of the short "e" in them.'

10. Spanish (ellSpanish.ts), same shape as o_e:
   u_e: labelEs 'Vocal larga "u_e" (e muda)'
        tipEs 'La "e" al final es muda. La "u" dice su nombre en inglés, "iu", como en "cube", o dice "u", como en "rule".'
        bridgeEs 'Compara "cub" (u corta) con "cube" (u larga). Practica con "cute", "tube" y "rule".'
   e_e: labelEs 'Vocal larga "e_e" (e muda)'
        tipEs 'La "e" al final es muda y hace que la primera "e" diga su nombre en inglés: "i", como la "i" de "sí".'
        bridgeEs 'Compara "them" (e corta) con "theme" (e larga). Practica con "these" y "theme".'

11. Must keep working: every a_e, i_e and o_e word in World 3 Levels 1 and 2 plays, blends and is checked exactly as before; short vowel words in Worlds 1 and 2 are checked exactly as before; tap mode, Spanish supports, voice fits, rift locks and saved progress.

12. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-64: silent e long u (two sounds) and long e added to speech checking, rule cards and blends." In BUILD.md section 4 C, change the Silent-E line to cover a_e, i_e, o_e, u_e and e_e (long e is IPA i), and say that long u may be /ju/ or /u/ and each word names its sound with vowelSound. Add to the Mr. Scott's decisions list: "Silent e long u has two sounds, /yoo/ (cube) and /oo/ (rule); each u_e word that says /oo/ sets vowelSound 'u_e_oo' so its tiles, blend and rule card play /oo/. Silent e long e (e_e) is checked like the other silent e vowels. (Claude, Dec 3, S-64)"
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play World 3 Level 1 for a minute: tap a word's tiles and the Slow button; a_e and i_e words sound and blend the same as before.
3. Miss an a_e word on purpose: the rule card looks and sounds the same as before.

CLAUDE TESTS AFTER:
- Diff touches only the listed files.
- A small script feeds scoreAzureWord made-up Azure results: "theme" read with i passes, "theme" heard as "them" with a weak long e misses, "cube" with j then u passes, "tube" with u passes, "cub" for "cube" misses; World 1 and World 3 Level 1 words score exactly as on the old build (same results on a fixed set of saved Azure results in tools/studio-tests/mic-fixtures).
- shortVowel and inferWordPatterns give e_e for these, theme, zede; u_e for use; nothing new for here, were, the.
- Slow blend splits "use" as u, s with the e silent.

---

## S-65: Skyreach Bridge words and clips (World 3 Level 3, u_e and e_e)

Status: tested (passed, Test 41; cub for cube gap fixed in S-68)
Goes with: CHECKLIST "W3-L3 Skyreach Bridge"; DESIGN.md "World 3 Level 3"

Why: the word list for World 3 Level 3. Claude chose and checked it (word_check.py: 0 flags). This prompt adds the words, 47 new clips and the level. The level borrows the Stonewatch Pass map, waves and creatures for now so the words can be heard and played; its own map (S-68), the Fire Foam Tower, the Rime Hound and the Spire Wyvern come in the next prompts, before any student reaches it.

PASTE INTO AI STUDIO:

```
Task S-65: add World 3 Level 3, "Skyreach Bridge", with the silent e long u (u_e) and long e (e_e) words below. Do only this task. S-64 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (one rule clip), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L3_REAL_WORDS exactly as listed (word, pattern, tiles, targetTileIdx, options, es). vowelSound is set only where shown. Mark cognate: true on cube, mule, fuse, use, tube, dune and theme.
   cube  u_e [c,u,b,e]  1 [cub, cab]    cubo
   cute  u_e [c,u,t,e]  1 [cut, cat]    lindo
   mule  u_e [m,u,l,e]  1 [mull, made]  mula
   mute  u_e [m,u,t,e]  1 [mutt, mat]   silenciar
   fuse  u_e [f,u,s,e]  1 [fuzz, fan]   fusible
   fume  u_e [f,u,m,e]  1 [fum, fin]    humo
   use   u_e [u,s,e]    0 [up, yes]     usar
   tube  u_e [t,u,b,e]  1 [tub, tab]    tubo      vowelSound 'u_e_oo'
   tune  u_e [t,u,n,e]  1 [tone, tan]   melodía   vowelSound 'u_e_oo'
   dune  u_e [d,u,n,e]  1 [den, dime]   duna      vowelSound 'u_e_oo'
   rude  u_e [r,u,d,e]  1 [rod, ride]   grosero   vowelSound 'u_e_oo'
   rule  u_e [r,u,l,e]  1 [role, rail]  regla     vowelSound 'u_e_oo'
   dude  u_e [d,u,d,e]  1 [dud, dig]    tipo      vowelSound 'u_e_oo'
   these e_e [th,e,s,e] 1 [those, this] estos
   theme e_e [th,e,m,e] 1 [them, thin]  tema
   Then add these six review words by copying their entries exactly from W3_L1_REAL_WORDS and W3_L2_REAL_WORDS (same options and Spanish): cake, bike, gate, time (a_e and i_e), hope, stone (o_e).
   Add W3_L3_RUNES (kind rune, azureRef = the rune itself):
   pume u_e [p,u,m,e] 1 [pum, pime]
   vune u_e [v,u,n,e] 1 [vun, vane]
   hube u_e [h,u,b,e] 1 [hub, hike]
   rupe u_e [r,u,p,e] 1 [rup, ripe]  vowelSound 'u_e_oo'
   zede e_e [z,e,d,e] 1 [zed, zade]
   kete e_e [k,e,t,e] 1 [ket, kite]
   vede e_e [v,e,d,e] 1 [ved, vade]
   zeme e_e [z,e,m,e] 1 [zem, zome]
   tepe e_e [t,e,p,e] 1 [tep, tape]
   Do not add, drop or swap any word or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all 47 there). The list:
   Words: cube, cute, mule, mute, fuse, fume, tube, tune, dune, rude, rule, dude, these, theme.
   Choices: mull, mutt, fuzz, yes, tone, role, dud, those.
   Runes: pume, vune, hube, rupe, zede, kete, vede, zeme, tepe.
   Rune choices: pum, pime, vun, vane, hub, ripe, zed, zade, ket, ved, vade, zome, tep.
   Sounds: snd:u_e (/ju/ as in cube), snd:u_e_oo (/u/ as in rule), snd:e_e (/i/ as in these). Pure sounds with no schwa, made the same way as snd:o_e (BUILD.md section 5).
   "use" already has a clip; keep it. Keep every existing clip exactly as it is.
   Watch these: cube, cute, mule, mute, fuse, fume and use start the vowel with a y sound (/kjub/); tube, tune, dune, rude, rule, dude and rupe do not (/tub/, not /tjub/). "these" starts with the buzzing th (/ð/); "theme" with the quiet th (/θ/).

3. One rule clip in the ui manifest, same voice and style as rule.magice.v1: rule.magice.uoo.v1, saying "With a silent e at the end, u can also say oo, like in rule."

4. Level. Add W3_LEVEL3 by copying W3_LEVEL2, then change only these:
   id 'w3-l3', num 3, name 'Skyreach Bridge'
   headline 'Cross Skyreach Bridge'
   description 'Rope bridges swing between three stone spires above the clouds. Hold the crossing while you master silent-e long u (u_e) and long e (e_e).'
   wordsSummary 'silent-e long u (u_e) and long e (e_e), with a_e, i_e and o_e review, plus runes'
   rewardSummary 'Long u and long e sealed'
   vowels ['u_e', 'e_e'] (the six review words have no lock)
   runeRate 0.30
   realWords W3_L3_REAL_WORDS, runes W3_L3_RUNES
   Keep the W3-L2 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them.
   Cutscenes: reuse W3-L2's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Skyreach Bridge. Master silent-e long u (u_e) and long e (e_e) to cross the spires."
     victory: "Skyreach Bridge is sealed. Long u and long e mastered."
     defeat: "The rift creatures took the bridge. Regroup and try again."
   Spanish for those three lines:
     "Puente del Alcance Celeste. Domina la u larga ("u_e") y la e larga ("e_e") con e muda para cruzar las agujas."
     "El Puente del Alcance Celeste está sellado. Dominaste la u larga y la e larga."
     "Las criaturas del rift tomaron el puente. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL2.nextLevelId = 'w3-l3'. Add 'w3-l3' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels (a_e, i_e, o_e, u_e, e_e) · Free Placement'. In MAP_URLS set 'w3-l3' to the W3-L2 map image for now.
   W3-L3 opens on the world map only after W3-L2 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 and 2 play exactly as before.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the 15 u_e and e_e words and the 9 runes, plus these swaps that must miss: cub for cube, cut for cute, tub for tube, them for theme, zed for zede. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-65: World 3 Level 3, Skyreach Bridge words (u_e, e_e)". Update docs/DESIGN.md with the new level row. Add to the Mr. Scott's decisions list in BUILD.md: "World 3 Level 3 (Skyreach Bridge) teaches silent-e long u (u_e, both /yoo/ and /oo/) and long e (e_e) as its two locks, with a_e, i_e and o_e review words that have no lock. Its word list is Claude's and must not change without Claude. It borrows the Stonewatch Pass map until its own map is built. (Dec 3)"

8. Sync now (this prompt adds audio).
```

Done when (Mr. Scott checks):
1. Teacher Mode, Unlock All Levels. Skyreach Bridge shows on the World 3 map after Stonewatch Pass.
2. In the level, the Forge shows two locks: u_e and e_e.
3. Tap the speaker on cube, tube, rule, these and the rune zede. cube says "kyoob", tube says "toob" (no y), these says "theez", zede says "zeed".
4. Tap the tiles of rule: the u tile says "oo". Tap the tiles of cube: the u tile says "you". Try the Slow button on use.
5. Miss "rule" on purpose: the card says the oo rule with key word rule. Miss "cube" on purpose: the card says long u, as in cube.
6. Spanish on: a word shows its Spanish meaning.
7. Synced to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L3 matches this list word for word (tools/studio-tests/w3l3_list.py).
- Every W3-L3 word and choice has a clip; snd:u_e, snd:u_e_oo, snd:e_e and rule.magice.uoo.v1 exist; check:audio passes.
- Play the level headless at both sizes; tiles and the rule card call the right sound keys.
- Read the Azure benchmark results in the Studio session log.
- Next prompts: Skyreach Bridge map (S-69, Sync now), Fire Foam Tower, Rime Hound and Spire Wyvern, then waves and balance on the robot.

---

---

## S-106: Teach the game soft c, soft g, three-letter blends, long vowels with no e and the other start blends

Status: tested (Test 56, Studio 11e7dcc: patterns, speech and Spanish match; follow-ups S-115, S-116, S-117)
Goes with: CHECKLIST "W3-L5 The Silver Crown"; docs/WORD-PLAN.md "W3-L5"; S-107 comes right after

Why: The Silver Crown (World 3 Level 5) locks four patterns the game has never taught: soft c (ice, fence), soft g (page, edge), three-letter blends (strike, scrape, throne) and long vowels with no silent e (kind, old, most). The other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) are taught with no lock. The game has rule cards, sounds and speech checks for none of them. Today a student who says "ike" for "ice" or "tring" for "string" would pass. This prompt changes code only. The words, clips and level come in S-107. Nothing a student sees in an existing level changes.

PASTE INTO AI STUDIO:

```
Task S-106: teach the game soft c, soft g, three-letter blends, long vowels with no silent e, and the other start blends. Code only. Do only this task. S-101 and S-103 must already be built.

Files to change: src/data/level1.ts (PATTERN_RULES only), src/lib/speech.ts, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/audio.ts, the battle engine, src/balance/, src/data/placement.ts, audio files, save data, every existing pattern rule, Spanish tip and speech rule.

1. PATTERN_RULES: add these entries with exactly this text. (The four rule clips named here arrive in S-107. Until then the game falls back to the computer voice for them. That is expected.)
   soft_c: label 'Soft c', shortLabel 'c', sound 's', show '/s/', word 'ice', ruleAudioId 'rule.softc.v1', ruleLine 'When c comes before e, i or y, it says s, like in ice and fence.'
   soft_g: label 'Soft g and dge', shortLabel 'g', sound 'j', show '/j/', word 'page', ruleAudioId 'rule.softg.v1', ruleLine 'When g comes before e, it often says j, like in page. After a short vowel, dge says j, like in edge.'
   blend3: label 'Three-letter blend', shortLabel 'str', show '/str/', word 'strike', ruleAudioId 'rule.blend3.v1', ruleLine 'Three consonants slide together at the start, and you hear all three sounds.'
   long_closed: label 'Long vowel, no silent e', shortLabel 'i o', show '/ī/ /ō/', word 'kind', ruleAudioId 'rule.longclosed.v1', ruleLine 'Before ld, nd, st and lt, the vowels i and o often say their names, like in kind and old.'
   Start blends, one entry each, same shape and same ruleAudioId ('rule.blend.v2') and ruleLine as the existing bl entry: br (word 'brave', show '/br/'), cr ('crab', '/kr/'), dr ('drip', '/dr/'), tr ('trip', '/tr/'), pr ('print', '/pr/'), gl ('glad', '/gl/'), pl ('plan', '/pl/'), sl ('slip', '/sl/'), sm ('smell', '/sm/'), sn ('snap', '/sn/'), sw ('swim', '/sw/'), sk ('skip', '/sk/'), sc ('scan', '/sk/'), fl ('flag', '/fl/'), tw ('twin', '/tw/'). label is 'xx blend' and shortLabel is the two letters, as for bl. The key sk means the start blend, as it does in inferWordPatterns today. Do not touch sk_end.
   A word whose soft c or soft g sits in a tile sets vowelSound to s or j (S-64 sends vowelSound to the rule card and to the target tile). A long vowel word with no silent e sets vowelSound to i_e (long i) or o_e (long o). Nothing else is needed for that.

2. Speech checking (src/lib/speech.ts). Change nothing that exists today.
   a. inferWordPatterns, for the target word t: soft_c when t has c followed by e, i or y. soft_g when t ends in dge, or in ge after a vowel or n. blend3 when t starts with str, spr, scr, spl, thr, shr or squ. Add tw to the start blend list. Do not infer long_closed (it comes only from a word's own pattern), because lost and cost are short.
   b. DEFAULT_PATTERN_FLOOR: add
      soft_c: { base: 50, min: 28, forbiddenSwaps: ['k'] },
      soft_g: { base: 50, min: 28, forbiddenSwaps: ['g'] },
      blend3: { base: 42, min: 24, forbiddenSwaps: [] },
      long_closed: { base: 52, min: 28, forbiddenSwaps: ['ɪ', 'ɑ', 'ɔ', 'ʌ', 'ɛ', 'æ'] },
      br, cr, dr, tr and pr: { base: 42, min: 26, forbiddenSwaps: ['w'] }, and gl, pl, sl, sm, sn, sw, sk, sc, fl and tw: { base: 42, min: 26, forbiddenSwaps: [] }.
   c. Soft c and soft g check. In scoreAzureWord, in the consonant loop that holds the sh, ch, th, wh, ck and final ng or nk branches, add one more branch right after them, modeled on the ck branch (same getDigraphProfile lookup, same grace handling, same observedDigraph and digraphDetail fields).
      It runs for the c in ce, ci and cy (expected /s/) and for the g in ge and the dg in dge (expected /dʒ/). swapped = the top heard phoneme for a soft c is k, or for a soft g is g, and it is not in the profile's allowedHeard.
      baseFloor = the profile's targetFloor, or 40 with grace, or 52. swapFloor = 66 with grace, or 70. A miss (digraphSwapMiss true) when the score is under baseFloor, or when swapped and under swapFloor.
      Result: "ike" for "ice", "kake" for "cake"-style hard swaps and "gage" for "page" now miss.
      If Azure does not give you the phoneme you need for a soft c or soft g, say so in the session log and leave the branch in place.
   d. Three-letter blends and the other start blends use the ordinary per-sound scoring plus the S-103 start-blend rules. A reading that drops the first letter of a three-letter blend (trike for strike, sing for string) must miss. Do not change the S-103 numbers; check this in step 5.
   e. long_closed uses the ordinary vowel check with its floor. "kin" for "kind" and "cot" for "cold" are caught by the final consonant and the vowel.

3. Lock colors: in BattleHUD.tsx VOWEL_LOCK_STYLES add soft_c: LOCK_STYLE_PALETTE[1], soft_g: LOCK_STYLE_PALETTE[3], blend3: LOCK_STYLE_PALETTE[0], long_closed: LOCK_STYLE_PALETTE[2].

4. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as nd:
   soft_c: label 'Soft c Sound', soundTile 'ce', anchor 'face', contrast 'fake', contrastPattern 'k', tip 'Say the s sound. A c before e, i or y does not say k.', swapHint 'Hiss the s of sun, so face does not turn into fake.'
   soft_g: label 'Soft g Sound', soundTile 'ge', anchor 'huge', contrast 'hug', contrastPattern 'g', tip 'Say the j sound of jump. A g before e does not say g.', swapHint 'Finish with the j of jump, so huge does not turn into hug.'
   blend3: label 'Three-Letter Blend', soundTile 'str', anchor 'string', contrast 'sting', contrastPattern 'r', tip 'Say all three sounds with no vowel between them: s, t, r.', swapHint 'Keep the r in there, so string does not turn into sting.'
   long_closed: label 'Long Vowel, No e', soundTile 'i', anchor 'kind', contrast 'kin', contrastPattern 'd', tip 'The vowel says its name. Finish with the n and the d.', swapHint 'Say the name of the vowel and finish the d, so kind does not turn into kin.'

5. Spanish (ellSpanish.ts), same shape as nd:
   soft_c: labelEs 'Sonido de la "c" suave'
        tipEs 'Cuando la "c" está antes de "e", "i" o "y", suena como "s". No suena como "k".'
        bridgeEs 'Es la misma "c" de "cena" y "cine" en Latinoamérica: suena como "s". En "ice" y "face" suena igual.'
   soft_g: labelEs 'Sonido de la "g" suave y "dge"'
        tipEs 'Cuando la "g" está antes de "e", suena como la "j" de "jump". Las letras "dge" también suenan así.'
        bridgeEs 'Cuidado: en español "ge" suena como en "gente". En inglés "ge" suena como la "ch" con voz, como en "page" y "edge".'
   blend3: labelEs 'Combinación inicial de tres letras'
        tipEs 'Junta las tres consonantes sin vocales entre ellas. No agregues una "e" al principio.'
        bridgeEs 'Di "strike", no "estrike". Lo mismo con "spring", "scratch" y "throne".'
   long_closed: labelEs 'Vocal larga sin "e" final'
        tipEs 'A veces la vocal dice su nombre aunque no haya una "e" al final, como en "kind", "old" y "most".'
        bridgeEs 'Pasa con "i" antes de "nd" y "ld", y con "o" antes de "ld", "st" y "lt".'
   Each new start blend (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw): labelEs 'Combinación inicial "xx"' (xx is the two letters), tipEs 'Di las dos consonantes juntas, sin una vocal entre ellas.', bridgeEs 'No agregues una "e" antes de la palabra: di "sm", no "esm".' (Use the word from step 1 in the bridgeEs, for example "smell".)

6. Must keep working: speech checking for every sh, ch, th, wh, ck, blend, short vowel, silent e, ng, nk and tch word that exists today (same scores as before on the saved Azure results in tools/studio-tests/mic-fixtures), tap mode, Spanish supports, voice fits, rift locks, saved progress, the Balance Lab and Builder Mode. World 1, World 2 and World 3 Levels 1 to 4 play exactly as before.

7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-106: soft c, soft g, three-letter blends, long vowels with no e and the other start blends added to rule cards, speech checking, voice checks and Spanish tips." In BUILD.md section 4 C add a line for the new patterns (soft c and soft g are checked for the k and g swap; three-letter blends use ordinary scoring plus the S-103 start-blend rules; long_closed is never inferred, only set by a word's own pattern). Add to Mr. Scott's decisions list: "Soft c, soft g, three-letter blends and long vowels with no silent e are taught in World 3 Level 5 (The Silver Crown). A soft c word sets vowelSound to s and a soft g word sets it to j; a long vowel with no e sets it to i_e or o_e. The other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) are taught there with no lock. (Claude, Dec 6, S-106)"
```

CLAUDE TESTS AFTER:
- Lint and build pass; the saved mic fixtures score the same as before (tools/studio-tests/mic-fixtures, s101_speech.mts style replay).
- The new keys exist in PATTERN_RULES, VOWEL_LOCK_STYLES, DEFAULT_PATTERN_FLOOR and the Spanish file; inferWordPatterns gives soft_c for face and ice, soft_g for page and edge, blend3 for strike, and nothing new for lost, cost, cube or cape.
- Every existing level plays as before (golden plans and word_check unchanged).

---

## S-107: The Silver Crown words and clips (World 3 Level 5, soft c and g, three-letter blends, long vowels with no e)

Status: tested (Test 56, Studio e34f25e: list and clips match; follow-ups S-115, S-116, S-117)
Goes with: CHECKLIST "W3-L5 The Silver Crown"; docs/WORD-PLAN.md "W3-L5"; DESIGN.md "World 3 Level 5". Sync now.

Why: the word list for World 3 Level 5. Claude chose and checked it (tools/studio-tests/w3l5_list.py: 0 flags in word_check.py, planned-level mode, choices included). Locks: soft c, soft g, three-letter blends and long vowels with no silent e. The other start blends (br dr gl sm fl and the rest) show up with no lock: five review words carry them, and place, price, space, twice, slice, bridge, plunge, troll and stage use them inside the locked words. Each tap choice is a near miss: the hard sound for a soft one (face: fake), the word without its first blend letter (strong: song), or the short vowel for a long one (kind: kin). The level borrows the Skyreach Bridge map, waves and creatures for now so the words can be heard and played. Its own map, the Flak Cannon, the Storm Hawk and the Ice Gargoyle come in later prompts, before any student reaches it. Battle orders start in this level, but they wait for the Lab rule that counts them as reads; this prompt adds none. The 199 new clips make this a big sync.

PASTE INTO AI STUDIO:

```
Task S-107: add World 3 Level 5, "The Silver Crown", with soft c, soft g, three-letter blends and long vowels with no silent e. Do only this task. S-106 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (four rule clips), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/lib/audio.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L5_REAL_WORDS and W3_L5_RUNES exactly as listed, one entry each: word, pattern, tiles, targetTileIdx, options, es. Each row reads: word, pattern, tiles, targetTileIdx, [two tap choices], Spanish, and vowelSound 'xx' where shown (set vowelSound to that value). Mark cognate: true on chance, space, dance, prince, page and globe. The pattern keys br, dr, gl, sm and fl on the last five rows are review only: they are not locks.
   since    soft_c       [s,i,n,ce]             3 [sink, sing]  desde que o puesto que   vowelSound 's'
   place    soft_c       [pl,a,c,e]             2 [plate, plan]  lugar   vowelSound 's'
   face     soft_c       [f,a,c,e]              2 [fake, fate]  cara   vowelSound 's'
   nice     soft_c       [n,i,c,e]              2 [nick, nine]  agradable   vowelSound 's'
   chance   soft_c       [ch,a,n,ce]            3 [chant, chin]  oportunidad   vowelSound 's'
   price    soft_c       [pr,i,c,e]             2 [prim, prize]  precio   vowelSound 's'
   space    soft_c       [sp,a,c,e]             2 [spade, spat]  espacio   vowelSound 's'
   race     soft_c       [r,a,c,e]              2 [rack, rate]  carrera   vowelSound 's'
   ice      soft_c       [i,c,e]                1 [it, ill]  hielo   vowelSound 's'
   dance    soft_c       [d,a,n,ce]             3 [dank, dash]  bailar   vowelSound 's'
   twice    soft_c       [tw,i,c,e]             2 [twig, twine]  dos veces   vowelSound 's'
   prince   soft_c       [pr,i,n,ce]            3 [prink, print]  príncipe   vowelSound 's'
   slice    soft_c       [sl,i,c,e]             2 [slick, slide]  rebanada   vowelSound 's'
   fence    soft_c       [f,e,n,ce]             3 [fend, fell]  cerca   vowelSound 's'
   age      soft_g       [a,g,e]                1 [ag, ate]  edad   vowelSound 'j'
   page     soft_g       [p,a,g,e]              2 [pag, pale]  página   vowelSound 'j'
   stage    soft_g       [st,a,g,e]             2 [stag, state]  escenario   vowelSound 'j'
   huge     soft_g       [h,u,g,e]              2 [hug, hut]  enorme   vowelSound 'j'
   judge    soft_g       [j,u,dge]              2 [jug, jut]  juez o juzgar   vowelSound 'j'
   bridge   soft_g       [br,i,dge]             2 [brig, brick]  puente   vowelSound 'j'
   edge     soft_g       [e,dge]                1 [egg, end]  borde   vowelSound 'j'
   cage     soft_g       [c,a,g,e]              2 [cag, cake]  jaula   vowelSound 'j'
   ridge    soft_g       [r,i,dge]              2 [rig, rim]  cresta   vowelSound 'j'
   badge    soft_g       [b,a,dge]              2 [bag, bat]  insignia   vowelSound 'j'
   ledge    soft_g       [l,e,dge]              2 [leg, led]  saliente o repisa   vowelSound 'j'
   wedge    soft_g       [w,e,dge]              2 [web, wet]  cuña   vowelSound 'j'
   plunge   soft_g       [pl,u,n,ge]            3 [plug, plum]  zambullirse   vowelSound 'j'
   strong   blend3       [str,o,ng]             0 [strung, song]  fuerte
   spring   blend3       [spr,i,ng]             0 [sprang, sing]  primavera o resorte
   strike   blend3       [str,i,k,e]            0 [stick, stride]  golpear o huelga
   split    blend3       [spl,i,t]              0 [spit, slit]  dividir o partir
   string   blend3       [str,i,ng]             0 [sting, strung]  cuerda o hilo
   strap    blend3       [str,a,p]              0 [trap, strip]  correa
   stretch  blend3       [str,e,tch]            0 [sketch, stitch]  estirar
   stroke   blend3       [str,o,k,e]            0 [stoke, stock]  caricia o trazo
   scratch  blend3       [scr,a,tch]            0 [scrap, catch]  rasguñar o rascar
   throne   blend3       [thr,o,n,e]            0 [thorn, throw]  trono
   splash   blend3       [spl,a,sh]             0 [slash, spat]  salpicar o chapoteo
   shrink   blend3       [shr,i,nk]             0 [shrunk, sink]  encoger
   stripe   blend3       [str,i,p,e]            0 [strip, stride]  raya
   scrape   blend3       [scr,a,p,e]            0 [scrap, strap]  raspar
   most     long_closed  [m,o,st]               1 [mist, must]  la mayoría   vowelSound 'o_e'
   find     long_closed  [f,i,nd]               1 [fin, fund]  encontrar   vowelSound 'i_e'
   old      long_closed  [o,ld]                 0 [odd, ill]  viejo   vowelSound 'o_e'
   told     long_closed  [t,o,ld]               1 [tell, toll]  dijo o contó   vowelSound 'o_e'
   kind     long_closed  [k,i,nd]               1 [kin, kid]  amable   vowelSound 'i_e'
   post     long_closed  [p,o,st]               1 [pot, past]  poste o publicar   vowelSound 'o_e'
   mind     long_closed  [m,i,nd]               1 [mint, mild]  mente   vowelSound 'i_e'
   child    long_closed  [ch,i,ld]              1 [chill, chip]  niño o niña   vowelSound 'i_e'
   hold     long_closed  [h,o,ld]               1 [hole, held]  sostener   vowelSound 'o_e'
   gold     long_closed  [g,o,ld]               1 [goat, golf]  oro   vowelSound 'o_e'
   cold     long_closed  [c,o,ld]               1 [cot, coal]  frío   vowelSound 'o_e'
   wild     long_closed  [w,i,ld]               1 [will, wind]  salvaje   vowelSound 'i_e'
   bolt     long_closed  [b,o,lt]               1 [belt, boat]  perno o rayo   vowelSound 'o_e'
   troll    long_closed  [tr,o,ll]              1 [trill, drill]  trol   vowelSound 'o_e'
   brave    br           [br,a,v,e]             0 [brag, crave]  valiente
   drive    dr           [dr,i,v,e]             0 [drip, dive]  conducir
   globe    gl           [gl,o,b,e]             0 [glob, glove]  globo terráqueo
   smile    sm           [sm,i,l,e]             0 [smell, mile]  sonreír o sonrisa
   flame    fl           [fl,a,m,e]             0 [flap, blame]  llama
   Runes (kind rune, azureRef = the rune itself), same row shape without Spanish:
   drence   soft_c       [dr,e,n,ce]            3 [drent, drend]   vowelSound 's'
   rence    soft_c       [r,e,n,ce]             3 [renk, rend]   vowelSound 's'
   brence   soft_c       [br,e,n,ce]            3 [brenk, brend]   vowelSound 's'
   prace    soft_c       [pr,a,c,e]             2 [prack, prake]   vowelSound 's'
   thace    soft_c       [th,a,c,e]             2 [thack, thate]   vowelSound 's'
   plince   soft_c       [pl,i,n,ce]            3 [plink, plind]   vowelSound 's'
   slince   soft_c       [sl,i,n,ce]            3 [slink, slind]   vowelSound 's'
   dadge    soft_g       [d,a,dge]              2 [dag, dab]   vowelSound 'j'
   clidge   soft_g       [cl,i,dge]             2 [clig, clib]   vowelSound 'j'
   tradge   soft_g       [tr,a,dge]             2 [trag, trat]   vowelSound 'j'
   smodge   soft_g       [sm,o,dge]             2 [smog, smod]   vowelSound 'j'
   spedge   soft_g       [sp,e,dge]             2 [speg, sped]   vowelSound 'j'
   thodge   soft_g       [th,o,dge]             2 [thog, thod]   vowelSound 'j'
   studge   soft_g       [st,u,dge]             2 [stug, stud]   vowelSound 'j'
   ludge    soft_g       [l,u,dge]              2 [lug, lud]   vowelSound 'j'
   vodge    soft_g       [v,o,dge]              2 [vog, vod]   vowelSound 'j'
   thramp   blend3       [thr,a,mp]             0 [thram, thrap]
   splud    blend3       [spl,u,d]              0 [spud, splug]
   sprid    blend3       [spr,i,d]              0 [spid, sprig]
   shrud    blend3       [shr,u,d]              0 [shud, shrug]
   shrab    blend3       [shr,a,b]              0 [shab, shrag]
   sprod    blend3       [spr,o,d]              0 [spod, sprog]
   thrip    blend3       [thr,i,p]              0 [thip, thrim]
   strup    blend3       [str,u,p]              0 [stup, strub]
   thrag    blend3       [thr,a,g]              0 [thag, thrab]
   Do not add, drop or swap any word, rune or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.
   Add a Spanish meaning and an English definition line to src/data/ellSpanish.ts for every new real word that is not already in it, same shape as the other entries. Use the Spanish in the rows above.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all of them there). Make them in batches of about 40 per TTS request (BUILD.md section 5, TTS quota hygiene). The list:
   Words (57): since, place, face, nice, chance, price, space, race, ice, dance, twice, prince, slice, fence, age, page, stage, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge, strong, spring, strike, split, string, strap, stretch, stroke, scratch, throne, splash, shrink, stripe, scrape, find, old, told, kind, post, mind, child, hold, gold, wild, bolt, troll, brave, drive, globe, smile, flame.
   Choices (75): plate, plan, fake, fate, nick, chant, prim, prize, spade, spat, rate, ill, dank, twig, twine, prink, print, slick, slide, fend, fell, ag, ate, pag, pale, state, brig, brick, egg, end, cag, rig, led, wet, plug, plum, strung, sprang, stride, slit, trap, strip, sketch, stoke, stock, scrap, thorn, throw, slash, shrunk, must, fund, odd, toll, past, mint, mild, hole, goat, golf, coal, belt, boat, trill, drill, brag, crave, drip, dive, glob, glove, smell, mile, flap, blame.
   Runes (25): drence, rence, brence, prace, thace, plince, slince, dadge, clidge, tradge, smodge, spedge, thodge, studge, ludge, vodge, thramp, splud, sprid, shrud, shrab, sprod, thrip, strup, thrag.
   Rune choices (42): drent, drend, renk, rend, brenk, brend, prack, prake, thack, thate, plink, plind, slink, slind, dab, clig, clib, trag, trat, smog, smod, speg, thod, stud, lud, vog, vod, thram, thrap, splug, spid, sprig, shud, shrug, shrag, spod, sprog, thrim, stup, strub, thag, thrab.
   Sounds, new pure sounds with no schwa, made the same way as snd:bl and snd:nd (BUILD.md section 5): snd:br, snd:cr, snd:dr, snd:tr, snd:pr, snd:gl, snd:pl, snd:sl, snd:sm, snd:sn, snd:sw, snd:sc (same sound as snd:sk), snd:fl, snd:tw, snd:str, snd:spr, snd:scr, snd:spl, snd:thr, snd:shr, snd:ld (/ld/ as in old), snd:lt (/lt/ as in bolt). Docs/word-ipa.json has each one.
   Sound aliases, no new audio: register snd:ce as a copy of snd:s, and snd:ge and snd:dge as copies of snd:j. A soft c tile that sits alone (the c in place) plays /s/ because the word sets vowelSound to s; the same goes for a lone soft g (vowelSound j).
   Keep every existing clip exactly as it is (huge, most and cold already have clips).
   Watch these:
   - Soft c says /s/ in since, place, face, nice, chance, price, space, race, ice, dance, twice, prince, slice, fence, drence, rence, brence, prace, thace, plince and slince. Soft g and dge say /dʒ/ in age, page, stage, huge, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge and the dge runes. The hard choices (prack, thack, renk, ag, pag, cag, stag, hug, jug, brig, rig, bag, leg, web, plug, clig, trag, smog, speg, thog, stug, lug, vog and the like) say a plain k or g.
   - Three-letter blends have all three sounds and no vowel between them: strike is /straɪk/, never "estrike". split, spring, scratch, throne, shrink, splash and the thr, shr, spr and spl runes the same.
   - Long vowels with no e: kind, find, mind, child and wild say the i of ice (/aɪ/). old, told, hold, gold, cold, bolt, most, post and troll say the o of go (/oʊ/). Their choices that look like near misses say the short sound: odd and ill, kin and kid, mint, will, fin, fund, cot, must and mist, pot and past, belt, tell, trill, drill. The long ones are mild (/maɪld/), hole, goat, coal, boat and toll (/oʊl/).
   - wind is /wɪnd/, the word for air that moves. Say dive, drive, crave and blame with the long vowel, and glob, brag, flap, smell and drip with the short one.
   - Every short o word, choice and rune says the short o of top (/ɑ/), including odd, stock, smog, smod, thog, thod, vog, vod, spod and sprog.
   - Every th in throne, thorn, throw, thramp, thrip, thrag, thram, thrap, thrim, thag, thrab, thace, thack, thate, thog, thod and thodge is the quiet th (/θ/).

3. Four rule clips in the ui manifest, same voice and style as rule.endblend.v2:
   rule.softc.v1: "When c comes before e, i or y, it says s, like in ice and fence."
   rule.softg.v1: "When g comes before e, it often says j, like in page. After a short vowel, d g e says j, like in edge."
   rule.blend3.v1: "Three consonants slide together at the start, and you hear all three sounds, like in strike."
   rule.longclosed.v1: "Before l d, n d, s t and l t, the vowels i and o often say their names, like in kind and old."

4. Level. Add W3_LEVEL5 by copying W3_LEVEL4, then change only these:
   id 'w3-l5', num 5, name 'The Silver Crown'
   headline 'Hold The Silver Crown'
   description 'A road climbs to a fortress of silver towers at the top of the world. Hold the summit while you master soft c and g, three-letter blends and long vowels with no silent e.'
   wordsSummary 'soft c and g, three-letter blends and long vowels with no silent e, with more start blends, plus runes'
   rewardSummary 'Silver Crown sealed'
   nextLevelId undefined
   vowels ['soft_c', 'soft_g', 'blend3', 'long_closed'] (the five review words have no lock)
   runeRate 0.33
   realWords W3_L5_REAL_WORDS, runes W3_L5_RUNES
   Keep the W3-L4 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them. Add no new creature or defender in this task.
   Cutscenes: add W3_L5_CUTSCENES by reusing W3-L4's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "The Silver Crown. Master soft c and g, three-letter blends and long vowels to hold the summit."
     victory: "The Silver Crown is sealed. The summit is yours."
     defeat: "The rift creatures swarmed the summit. Regroup and try again."
   Spanish for those three lines:
     "La Corona de Plata. Domina la c y la g suaves, las combinaciones de tres letras y las vocales largas para defender la cima."
     "La Corona de Plata está sellada. La cima es tuya."
     "Las criaturas del rift invadieron la cima. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL4.nextLevelId = 'w3-l5'. Add 'w3-l5' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E, Long Vowels, Blends and Endings · Free Placement'. In MAP_URLS set 'w3-l5' to the W3-L4 map image for now.
   W3-L5 opens on the world map only after W3-L4 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 to 4 play exactly as before. The Balance Lab and its golden plans must not change for any other level.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the new real words and runes, plus these swaps that must miss: nick for nice, rack for race, plate for place, hug for huge, jug for judge, brig for bridge, egg for edge, bag for badge, strung for strong, spit for split, sting for string, scrap for scratch, kin for kind, mint for mind, hole for hold, cot for cold, will for wild, odd for old, mist for most. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-107: The Silver Crown (W3-L5) added: 60 real words, 25 runes, 199 clips, 22 sounds." In BUILD.md, Mr. Scott's decisions, add one line: "The Silver Crown (W3-L5) locks soft c, soft g, three-letter blends and long vowels with no silent e. It borrows the W3-L4 map for now. Battle orders wait for the Lab rule. (Claude, Dec 6, S-107)" In docs/DESIGN.md add W3-L5 with the same locks and the review start blends.

Sync now (new clips and many files).
```

CLAUDE TESTS AFTER:
- The built level matches docs/word-plan.json and tools/studio-tests/w3l5_list.py word for word (dump the level, run word_check.py: 0 flags).
- Clip check: every word, choice, rune and sound resolves in the manifest; the 22 new sounds and 3 aliases play in Slow blend; a soft c word (place) plays /s/ for its c tile; dge plays /j/; rule cards for the four locks show the new lines and play the new clips.
- Play W3-L5 at 1366 x 768 and 1093 x 614: lock bar shows four locks, words and runes are tappable, Spanish supports show the new tips, console clean. W3-L1 to W3-L4 unchanged.
- Read the benchmark table from the session log; write follow-up fix prompts for any correct reading that fails or swap that passes.

---

---

## S-114: Clean up the background music buzz

Status: built (Studio e5f5c41) but the hum got worse on a laptop (Mr. Scott, Dec 6). Replaced by S-118. Do not run again.
Goes with: Test 55 problem 1 (buzz in the background music, reported by Mr. Scott Dec 6)

Run this on its own, before or after any batch. It touches one function in one file.

PASTE INTO AI STUDIO:

```
Task S-114: Remove the buzz from the background music. Touch only src/lib/audio.ts, and inside it only the functions setMusic and applyMusicGain. Do not touch sound effects (the sfx function, the noise buffer, the effects compressor), voice playback, phonics clips, speech checking, Spanish supports, the Settings sliders or save data. Do not change where setMusic is called from.

Why: the music is a drone built from very low tones (73 Hz triangle wave, plus 110, 147 and 175 Hz). A low triangle wave sounds buzzy by itself, and laptop and Chromebook speakers cannot play tones that low, so they rattle. The tones are also detuned against each other, which adds a wobble. Turning the music down hides it; we want it clean at every volume.

Make these exact changes in setMusic:
1. Every music oscillator is type 'sine'. No triangle, square or sawtooth.
2. Raise the notes one octave. Calm: [146.83, 220.00, 293.66]. Battle: [146.83, 220.00, 293.66, 349.23].
3. Remove the detune. Every oscillator has detune 0.
4. Give each oscillator its own gain node before the filter, at these levels: first note 1.0, second 0.7, third 0.5, fourth 0.35.
5. Add a highpass filter at 110 Hz (Q 0.7) in front of the existing lowpass filter. Change the lowpass to 900 Hz for calm and 1200 Hz for battle, Q 0.7. Chain: oscillators, their gain nodes, highpass, lowpass, music gain, ctx.destination.
6. Stopping old music must not click. When setMusic switches mood or turns music off, fade the old music gain to 0 with setTargetAtTime(0, now, 0.08), stop its oscillators at now + 0.4 seconds, and disconnect its nodes after they stop (use the oscillator onended event). The new music starts at gain 0.0001 and fades up through applyMusicGain as it does today.

In applyMusicGain:
7. Change the music ceiling from 0.085 to 0.06 (higher notes sound louder at the same level). Keep the ducking rules exactly as they are (duck level 1 = 30 percent, level 2 = silent).

Keep: music volume 0 means silent; the Music slider in Settings changes the music right away; ducking during voice lines still works; calm and battle music still switch at the same moments.

Housekeeping: run npm run lint and npm run build, and add an entry to docs/SESSION-LOG.md in your repo. No BUILD.md change is needed.

Done when:
- Background music plays on the title screen and in battle with no buzz or rattle, with Music at 10 and device volume high.
- Every music oscillator is a sine wave and the lowest music note is 146.83 Hz.
- No click or pop when a battle starts, when a battle ends, or when you leave to the map.
- Music slider at 0 is silent; at 10 it is clearly audible but softer than voice.
- Voice lines still lower the music while they play.
- Sound effects sound the same as before.
- npm run lint and npm run build pass.
```

CLAUDE TESTS AFTER:
- Read setMusic and applyMusicGain: all sines, notes and gains as listed, highpass 110 Hz, lowpass 900/1200, ceiling 0.06, fade-out then stop.
- Render the calm and battle music offline (OfflineAudioContext in headless Chrome) and check that nothing below 120 Hz carries real energy and nothing above 1.5 kHz either.
- Check no other function in audio.ts changed (diff).
- Mr. Scott checks by ear on a Chromebook: Music at 10, no buzz, no clicks between screens.

---

## Lab speed prompts S-108 to S-113 (from Fable review 2)

Source: `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md` (Fable, Dec 6) and Claude's repeat of its checks (Test 54 in `docs/STUDIO-TESTS.md`). Exact scratch edits are in `tools/lab-speed/fast_patch.py` and `tools/lab-speed/par_patch.py`.

The one rule for all six: **same inputs, same numbers.** These prompts make the Balance Lab faster. They must not move a single number the Lab prints. Claude checks every result field against the old code after each sync.

Order: run these after the W3-L5 prompts S-106 and S-107 are synced (they touch different files, so they cannot collide). **Batch A** is S-108, S-109, S-110 (all in `src/balance/sim.ts`). Sync once after S-110. Claude checks numbers. **Batch B** is S-111, S-112, S-113 (the Power Plan uses every processor core, and the tab stays awake). Run Batch B after Claude passes Batch A. Run both before fix round 3, so fix round 3's 8-seed runs are fast.

Not included (Claude's call, Dec 6): speedup F (trail search starts at the last piece; gain was within noise on Power Plan runs), the early stop for break-even health (prints the same label but plays fewer battles, so it breaks "same number of rolls"), exact-repeat battle lookup (1 to 2%), and splitting one robot search across workers (large change to bot.ts, little gain once S-112 is in). The main Lab tab (built levels) gets its own worker pool later if Mr. Scott wants it.

---


## S-115: Fix the Sound Rule card and the miss hint for soft c, soft g and long vowels

Status: tested (Test 58, Studio 0a93ae9)
Goes with: Test 56 problem 1

Why: when a student misses a soft c, soft g or long vowel word in The Silver Crown, the Sound Rule card shows the wrong rule. Soft c shows only the letter s with "Key word: s" and the generic line "Listen to each sound tile and blend the word together." Soft g shows only j. The long vowel card (kind) shows the silent e rule: "When a silent e sits at the end, it makes the vowel say its long name" with the key word bike, and kind has no silent e. The cause is that the card looks up the rule by the word's vowelSound (s, j, i_e, o_e), which was made for silent e words, instead of by the word's own pattern. The hint under the Forge also shows the game's inside names: 'Look at the "soft_c" sound, then try again.' and the same for soft_g, blend3 and long_closed. The three-letter blend card (strike) already works.

PASTE INTO AI STUDIO:

```
Task S-115: fix the Sound Rule card and the Forge miss hint for soft c, soft g and long vowels with no silent e. Do only this task.

Files to change: src/components/SoundRuleModal.tsx, src/components/RuneForgePanel.tsx (hintSoundName and the line that builds the hint text only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/data/level1.ts (the rules and words are right), speech checking, audio files, every existing pattern's card, the silent e cards, save data.

1. Rule lookup in SoundRuleModal.tsx. Today: const rule = getPatternRule(vowelSound || pattern). Change it so the rule comes from the word's own pattern when the pattern is soft_c, soft_g or long_closed, and stays exactly as it is for every other pattern:
   const useOwnPattern = pattern === 'soft_c' || pattern === 'soft_g' || pattern === 'long_closed';
   const rule = getPatternRule(useOwnPattern ? pattern : vowelSound || pattern);
   (The Spanish tip already uses the pattern.)

2. What each card shows:
   soft_c: the rule line "When c comes before e, i or y, it says s, like in ice and fence." plays its clip (rule.softc.v1). Top row: a c tile, then /s/, then Key word: ice with the c lit. Pressing the c tile or /s/ plays snd:s. Then the key word, then the student's word tiles, then the word.
   soft_g: the rule line plays rule.softg.v1. Top row: a g tile, then /j/, then Key word: page with the g lit. Pressing the g tile or /j/ plays snd:j.
   long_closed: the rule line plays rule.longclosed.v1. Top row: use the vowel in the student's word. For an i word (kind, find, mind, child, wild): an i tile, then /ī/, then Key word: kind with the i lit, and the tile plays snd:i_e. For an o word (old, told, hold, gold, cold, bolt, most, post, troll): an o tile, then /ō/, then Key word: old with the o lit, and the tile plays snd:o_e.
   blend3 already works; do not change it.
   Do this with the smallest change: for long_closed build the row from a small local object (letter, show, sound clip key, key word) chosen by the word's vowelSound (i_e or o_e); do not change PATTERN_RULES.
   In the play sequence, the sound step uses the same clip key as the tile in the top row (snd:s, snd:j, snd:i_e or snd:o_e), never the text "i o".

3. Forge miss hint in RuneForgePanel.tsx. Today it says: Look at the "soft_c" sound, then try again. Replace the text for these four patterns only:
   soft_c: Look at the soft c, then try again.
   soft_g: Look at the soft g, then try again.
   long_closed: Look at the long vowel, then try again.
   blend3: Look at the "str" sound, then try again. (use the word's target tile in the quotes, as the code does for floss and the end blends: spr, scr, spl, thr, shr or str)
   Every other pattern's hint stays exactly as it is.

4. Must keep working: the cards for every other pattern (a_e and the other silent e patterns, floss, ng, nk, tch, end blends, start blends, digraphs, short vowels), tap mode, speak mode, Spanish supports (the Spanish tip still shows under the card), every word can be tapped to hear it, save data. World 1, World 2 and World 3 Levels 1 to 4 show exactly the same cards as before.

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-115: Sound Rule card and miss hint fixed for soft c, soft g and long vowels." In BUILD.md Mr. Scott's decisions list, add: "The Sound Rule card for soft c, soft g and long vowels with no silent e looks up its rule by the word's pattern, not its vowelSound. (Claude, Dec 6, S-115)"
```

CLAUDE TESTS AFTER:
- Browser run at 1366 x 768 and 1093 x 614 (tools/studio-tests/s102_soundkeys.py 5 place judge kind old strike): after a miss, the card shows the new rule line, the c, g, i or o tile and the right key word with the right letter lit; the rule clip plays (rule.softc.v1, rule.softg.v1, rule.longclosed.v1); the hint text has no inside names. W3-L3 and W3-L4 cards unchanged.

---


## S-116: Say the right sounds for soft c, soft g and long vowels when a student taps a tile or plays Slow blend

Status: tested (Test 58, Studio 0a93ae9)
Goes with: Test 56 problem 2

Why: S-106 expected the game to play /s/ for the c in place and the long vowel in kind. It does not. In The Silver Crown today: Slow blend for place plays "pl, s, c, place" (the vowel tile says s, the c says k). Tapping the c in place plays the hard c. Tapping the i in kind plays short i, and Slow blend for kind plays short i too. This is the opposite of what the level teaches. Words with a silent e and a soft letter (place, face, nice, race, ice, price, space, twice, slice, age, page, stage, huge, cage, and the runes prace and thace) are hit hardest. The other silent e words in this level (strike, stroke, stripe, scrape, throne, brave, drive, globe, smile, flame) play the long vowel in Slow blend but a short vowel when the vowel tile is tapped.

PASTE INTO AI STUDIO:

```
Task S-116: fix the sounds that play for tiles in the Rune Forge and the Sound Rule card for soft c, soft g, long vowels with no silent e, and silent e words that are not in a silent e level. Do only this task. S-115 must already be built.

Files to change: src/lib/audio.ts (speakWordSlow only), src/components/RuneForgePanel.tsx (the tile button and the call to speakWordSlow only), src/components/SoundRuleModal.tsx (the tile sounds only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: speech checking, word lists, levels, audio files, every existing silent e pattern (a_e, i_e, o_e, u_e, e_e), every other pattern, save data, the Balance Lab.

The problem: the code that picks which clip a tile plays only uses a word's vowelSound when the word's pattern is a_e, i_e, o_e, u_e or e_e. In the new level the vowelSound of a soft c or soft g word is s or j (the sound of the c or g tile), and the vowelSound of a long vowel word is i_e or o_e (the sound of the vowel tile). Slow blend also treats any word shaped like consonant, vowel, consonant, e as a silent e word and puts the vowelSound on the vowel tile.

Add one helper, tileSoundKey, that returns the clip key for tile number idx of a word, and use it for all three places that play a tile (Slow blend in speakWordSlow, the tile buttons in the Rune Forge, and the tile buttons and the play sequence in the Sound Rule card). Rules, in this order:
1. If the word's pattern is a_e, i_e, o_e, u_e or e_e: exactly what the code does today.
2. Otherwise, a silent e shape is a word whose last tile is e, whose tile before it is one consonant tile (a tile that is not a vowel letter), and whose tile before that is one vowel letter (a, e, i, o or u). Examples: place (pl a c e), ice (i c e), age (a g e), huge (h u g e), strike (str i k e), brave (br a v e).
3. If the word's pattern is soft_c or soft_g: the tile at targetTileIdx plays the word's vowelSound (s for soft c, j for soft g). In a silent e shape word, the vowel tile plays the long vowel (a_e, i_e, o_e, u_e, e_e, by its letter) and the final e is silent (Slow blend skips it; tapping it plays the same long vowel, as for silent e words today). Every other tile plays its own sound.
4. If the word's pattern is long_closed: the tile at targetTileIdx plays the word's vowelSound (i_e for i words, o_e for o words). Every other tile plays its own sound.
5. If the word's pattern is blend3 or any start blend (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) and the word is a silent e shape: the vowel tile plays the long vowel by its letter, and the final e is silent.
6. Everything else: the tile plays its own sound, as today (ll plays l, ss plays s, ff plays f, zz plays z).

Expected clip keys, which the tests will check:
   place: snd:pl, snd:a_e, snd:s (the final e is silent)
   ice: snd:i_e, snd:s
   age: snd:a_e, snd:j
   huge: snd:h, snd:u_e, snd:j
   judge: snd:j, snd:u, snd:dge (unchanged)
   since: snd:s, snd:i, snd:n, snd:ce (unchanged)
   plunge: snd:pl, snd:u, snd:n, snd:ge (unchanged)
   kind: snd:k, snd:i_e, snd:nd
   old: snd:o_e, snd:ld
   most: snd:m, snd:o_e, snd:st
   troll: snd:tr, snd:o_e, snd:l
   strike: snd:str, snd:i_e, snd:k
   brave: snd:br, snd:a_e, snd:v
   Tapping a tile plays that tile's key from the same list. Tapping the silent e of place plays snd:a_e. After the tiles, Slow blend plays the whole word, as today.

Must keep working: Slow blend, tile taps and the Sound Rule card for every word in World 1, World 2 and World 3 Levels 1 to 4 sound exactly as before; tap mode; speak mode; Spanish supports; every word can be tapped to hear it; save data.

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-116: tile sounds for soft c, soft g, long vowels with no silent e, and silent e words in blend levels." In BUILD.md section 5 add one line: "Tile sounds come from tileSoundKey; vowelSound is the sound of the target tile (c or g for soft c and soft g, the vowel for long_closed). (Claude, Dec 6, S-116)"
```

CLAUDE TESTS AFTER:
- Browser run (tools/studio-tests/s102_soundkeys.py 5 with the 13 words above) at 1366 x 768 and 1093 x 614: the clip keys for Slow blend, Forge tiles and the rule card tiles match the expected list; W3-L1 to W3-L4 and W1-L1 words play the same keys as before.

---

---

## S-269: Shock Trap

Status: cancelled Dec 17 (Test 124): its code is inside S-268. Do not run.
Prewritten code: yes (studio-code/S-269)
Goes with: Run after S-268.

Why: The Shock Trap is the new answer: it sits on the road, hurts every ground creature in it, and stuns them every few seconds. A stun stops a charge.

PASTE INTO AI STUDIO:

```
Task S-269: Shock Trap. Do only this task. S-268 must already be built.

This is prewritten code: copy studio-code/S-269 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts, src/data/ellSpanish.ts, src/game/CanvasBattleEngine.ts, src/game/sprites.ts, src/balance/sim.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name. If a file sits in a different folder, find it by name.
Do not copy the .patch file.
Leave alone: every other file and every number. The Shock Trap picture (src/assets/images/sprite_shock_trap_1797476106988.jpg) is already in the project.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-269: Shock Trap (studio-code/S-269)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows on a level yet. That comes with S-270.
3. Do not sync yet.

CLAUDE TESTS AFTER:
Studio equals studio-code/S-269; Lab chargecheck (the trap stuns a charging beast); browser placement on both roads.


