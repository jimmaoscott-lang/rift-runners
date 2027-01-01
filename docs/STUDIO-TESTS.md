# Studio Build Test Reports

Claude's tests of `jimmaoscott-lang/rift-runners-studio`. Newest at the top. Each report ranks problems by how much they hurt students or the project.

---

## Test 284: S-604 to S-607 pass; the game says so when something goes wrong (Studio 677882d, January 1, 2027)

Every file is byte for byte the code Claude tested, and the live site serves this build. No problem ranked 1 to 4.

| Check | Result |
|---|---|
| Source against the tested copy; lint; build; the live file name and tab name | the same; pass; pass; the same |
| `s604_play.py` at 1366 x 768, 1093 x 614 and 1093 x 500 (breaks the game on purpose, blocks and fills storage, walks the windows with Tab) | 27 of 27 each |
| `s602_play.py` fits | 16 of 16 |

**Not tested:** a real screen reader, a Chromebook that erases everything at sign-out.

---

## Test 283: S-601 to S-603 pass; voice fits stretch one close sound only (Studio 842830c, January 1, 2027)

All three prompts did what they said. Every source file is byte for byte the code Claude tested, and the live site serves this build. No problem ranked 1 to 4.

| Check | Result |
|---|---|
| Source against the tested copy; lint; build; the live file name | the same; pass; pass; the same |
| `s602.test.mts` (1,485 game words, made-up checker answers) | 26 of 26 |
| `s602_play.py` fits at 1366 x 768, 1093 x 614 and 1093 x 500 | 16 of 16 each |
| `s602_play.py` forge, slow | 3 of 3, 3 of 3 |
| **Mr. Scott's own voice:** "chimpanzee" for chip | refused, and it named the right part: "The end of chip did not match" |
| **Mr. Scott's own voice:** "ship" for chip, three times, like a student who struggles with ch | the real checker heard one close sound each time, and after the third the Save button showed: "sh for ch" |

**With the fit saved (Mr. Scott's voice and real Sheet):** "ship" passed for chip and "shop" was refused ("The middle of chip did not match"). The Voice fits tab got its row 3 seconds after the save: sh for ch, chip, Saved by the student, both boxes empty. He also tried wrong beginnings, wrong endings and a cuss word on three levels; none got through.

**Turn off in the real Sheet:** ticked, "ship" was refused again and the screen said his teacher turned it off; unticked, the fit came back, and Remove took it away.

**Not tested yet:** the Count in Rift Scan box in the real Sheet, a student Chromebook.

---

## Test 282: S-599 and S-600 pass; the mic follows the Sheet (Studio e997567, December 31)

Both prompts did what they said. All ten source files are byte for byte the code Claude tested, and the live site serves this build. Mr. Scott put script version 3 in his Sheet and says it works as described. One older fault came up on the way.

**Ranked**
1. **(Rank 3, older than this batch, fix not written) A slow first answer from the speech checker takes the mic away until the game is reloaded.** When the game loads it asks the checker "are you awake?" and waits 4 seconds, once. With an answer at 4.5 seconds, SAY IT never showed in 4 of 4 tries, on this build and on the build before. Tapping still works. A class loading the game together on school Wi-Fi could meet this. The fix is to ask again. Sure: seen in the browser; how often it happens at school is not known.

| Check | Result |
|---|---|
| Source against the tested copy; lint; build; the live file name | the same; pass; pass; the same |
| `s599_ready.py`: phrase, story, passage, Seal, Scan story | 7 of 7 each |
| `s600.test.mts` | 29 of 29 |
| `s600_play.py` at 1366 x 768, 1093 x 614, 1093 x 500 | 19 of 19 each. One check at 1093 x 500 failed on the first run, with nine tests running at once, and passed when run again; problem 1 is the likely reason |
| The live site on a new computer with no code | contacts only the game's own site |

**Not tested:** a student Chromebook, and how long its mic takes to open.

---

## Test 281: S-597 and S-598 pass; the Spanish is in the game (Studio 70e13b2, December 31)

Both prompts did what they said. Every changed source file is byte for byte the code Claude tested, and no other source, sound or picture file changed. No problem ranked 1 to 4.

**Ranked**
1. **(Rank 5, no change) Spanish audio still depends on the device.** 12 word meanings are recorded; everything else is the device's own voice. Decide on recordings only after a student Chromebook is heard.

| Check | Result |
|---|---|
| Source against the tested copy; lint; build | the same; pass; pass |
| `s597.test.mts`, `s598.test.mts` | 511 of 511, 687 of 687 |
| `s597_game.py` in the real game at 1366 x 768, 1093 x 614 and 1093 x 500 | 42 of 42 |
| `s598_cards.py` on the real card | 14 of 14 |
| Spanish pages rebuilt from 70e13b2; `check_complete.mjs`; `spanish_pages.py` | 0 lines waiting for a correction, 0 missing, 68 of 68 |

**Mr. Scott by ear, Dec 31, with Google Translate:** about the first third of the words on the [Spanish audio test](https://jimmaoscott-lang.github.io/rift-runners/spanish-audio-test.html). The ideas all match, with small differences in wording ("and" for "or", "luck" for "lock"). He says it is very good. The rest of the page is optional.

**Not tested:** a student Chromebook's voice.

---

## Test 280: every Spanish line checked, and the Spanish voice (Studio a97bf68, December 31)

All 2,597 Spanish lines were read back against their English, and each of the 1,495 word meanings against the meaning students see. **72 lines are corrected in S-597**, about 1 in 36. S-598 fixes the voice. Claude is not a Spanish speaker's ear: the doubtful lines go to the Spanish teacher.

**Ranked**
1. **(Rank 2, fixed in S-598) The Spanish voice reads the English example words.** Confirmed in `SoundRuleModal.tsx`: Escuchar sends the whole tip to the es-MX voice, so all 318 English example words ("ship", "rush") are read by Spanish rules. This is the model a student copies. Sure of the code; the sound itself needs an ear.
2. **(Rank 2, fixed in S-597) Fifteen word meanings are wrong or off.** scale is "escala" (a ruler's scale) for a tool that weighs; chip is a game token; shell is "concha", a crude word in some countries; sheer, claim, own, dorm, interject, coy and six more.
3. **(Rank 3, fixed in S-597) The "(cognate)" note is missing on 370 of 423 words.** The glossary line hides the word list's mark. Every cognate from World 5 on is unmarked.
4. **(Rank 3, fixed in S-597) Half the Spanish is missing in 11 scenes of Worlds 1 to 3.** These scenes have no English captions, so the second Spanish line never shows.
5. **(Rank 3, fixed in S-598) 71 meanings go to the voice with a slash.** Confirmed: "espalda / atrás" is sent as typed. Whether the voice says "barra" depends on the device.
6. **(Rank 3, fixed in S-597) The "air" tip teaches the wrong sound** (the er of "mercer"), four tower cards give wrong facts (4 enemies for 3, 4 seconds for 3), and one word, Sello, stood for both the Rift Lock and the Rift Seal.
7. **(Rank 4, fixed in S-597) Seven lines name a button that is not on the screen** ("toca Listo" when the button says Ready or Done), and five words had no meaning line.
8. **(Rank 5, no change) 40 of the 52 recorded Spanish clips never play.** The game uses 12, all word meanings, in the voice Jorge. Every other Spanish line is the device's voice, so a device with no Spanish voice is silent or reads Spanish with an English voice.

| Check | Result |
|---|---|
| Is the list complete? (`check_complete.mjs` reads the source itself) | 4,830 Spanish texts in the code, 0 missing. 218 are never shown to a student |
| S-597: `apply_edits_check.py`, lint, build | OK, pass, pass |
| S-597: `s597.test.mts` | 511 of 511; 143 of the same checks fail on today's Studio |
| S-598: `s598.test.mts`, `s598_cards.py` on the real card | 687 of 687, 14 of 14: right voice, speed 0.94, clips in place, Stop works, a second tap starts over |
| Both in the real game (`s597_game.py`), 1366 x 768, 1093 x 614, 1093 x 500 | 42 of 42. On the shortest screen with the meaning open, the note pushes the Forge button 2 pixels under the edge; the panel scrolls |
| The three pages in Chrome (`spanish_pages.py`), computer and phone width | 70 of 70: every sound file loads, the voice box turns red with no Spanish voice and yellow with no Mexican one |

**Not tested:** how any of it sounds (this computer has no Spanish voice), and a Chromebook. **Mr. Scott checks by hand:** the [Spanish audio test](https://jimmaoscott-lang.github.io/rift-runners/spanish-audio-test.html).

---

## Test 279: S-596 passes; the skins are finished (Studio a97bf68, December 31)

S-596 did what it said. The shop has 30 skins: 27 for sale for 1,640 cogs in all, and 3 rare ([skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)). No problem ranked 1, 2 or 3. No new prompt is needed.

**Ranked**
1. **(Rank 5, no change) The shop is a long scroll now:** 24 towers, 54 cards. On the shortest screen (1093 x 500) one row of cards shows at a time. Everything is reachable and nothing is cut off. A student sees only the towers met so far, so the list grows with the game.

| Check | Result |
|---|---|
| `skins.ts` and `sprites.ts` | equal to Claude's tested files byte for byte; BUILD.md and the Studio log line are in |
| Lint, build | pass |
| `s596_shop.py` on the real build, 1366 x 768 and 1093 x 614 | 35 of 35 each: the eight cards, a purchase, every skin in battle, the white patches gone (Boom Box, Race Day, Polar Night, Stained Glass) |
| `s593_shop.py` (1366 x 768), `s590_shop.py` (1093 x 614) | 36 of 36, 29 of 29 |
| The whole shop with every level open (`shop_all.py`), at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500 | 30 skin cards and 24 Standard cards, every picture loads, the list scrolls to the last card, no sideways scroll, no card off the side, no console errors |

**Not tested:** a Chromebook (the shop cuts out 30 pictures only when asked, one battle loads only the skins in use). **Mr. Scott checks by hand:** nothing new.

---

## Test 278: S-593, S-594 and S-595 pass; all 24 skin pictures are made (Studio 0488033, December 31)

All three prompts did what they said. Batches 1 and 2 are in the shop, and the [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg) shows all 24 new skins beside their towers. Mr. Scott: the skins all stay. No problem ranked 1, 2 or 3. S-596, the last skin prompt, puts Batch 3 in the shop (prewritten and tested).

**Ranked**
1. **(Rank 4, fixed in S-596) White patches would show through four Batch 3 skins in battle:** a white disc inside the Boom Box's sound rings (the largest so far), under the Race Day launcher's pod, between the Polar Night's tank and body, and two small spots beside the Stained Glass crystal. Sure: cut out on the scratch build.
2. **(Rank 5, no change) Eight Ball has the number 8,** as its request asked. It is the only number in any skin.

| Check | Result |
|---|---|
| S-593: `skins.ts` and `sprites.ts` | equal to Claude's tested files byte for byte; BUILD.md and the Studio log lines are in |
| S-593: `s593_shop.py` on the real build, 1366 x 768 and 1093 x 614 | 36 of 36 each; `s590_shop.py` still 29 of 29 |
| Lint, build | pass |
| S-594, S-595: what changed | eight new pictures and two Studio log lines; no code file |
| Sizes | all 512 x 512, 25 to 49 KB |
| Outline against the tower | Solar Flare 0.99, Retro Rocket 0.99, the other six 1.00; white to the border in all eight |
| Each skin reads as its request | Polar Night (navy with green northern lights), Race Day (blue and orange, checkered base), Stained Glass (colored glass crystal), Arcade (neon pink and cyan), Solar Flare (gold and navy), Boom Box (black speaker, green rings), Retro Rocket (teal, cream and chrome), Eight Ball |
| Letters, symbols | none but the 8 |
| S-596 on a scratch copy | `apply_edits_check.py` OK; lint and build; `s596_shop.py` 35 of 35 at both sizes; 30 skins, 27 for sale, 1,640 cogs in all, as the shop design planned |

**Not tested:** a Chromebook. **Mr. Scott checks by hand:** after S-596, the shop and one skin in battle.

---

## Test 277: S-590, S-591 and S-592 pass; Batch 1 is in the shop and Batch 2 is banked (Studio b03f8cb, December 31)

All three prompts did what they said. The [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg) shows the sixteen skins of Batches 1 and 2 beside their towers. No problem ranked 1, 2 or 3. S-593 puts Batch 2 in the shop (prewritten and tested); S-594 and S-595 paint Batch 3.

**Ranked**
1. **(Rank 4, fixed in S-593) White patches would show through four Batch 2 skins in battle,** and already show in the coil of the two older Tesla Spire skins: behind the Hazard sprayer's pipes, beside the Dragon Eye, under the Kraken mortar's barrel, between the Sand Storm's barrels. Sure: cut out on the scratch build.
2. **(Rank 5, Mr. Scott's eye) Street Art** is paint splashes, arrows and stars with no letters. Loud on purpose. **Shark Bite** has a painted shark mouth with teeth, no blood.

| Check | Result |
|---|---|
| S-590: `skins.ts` and `sprites.ts` | equal to Claude's tested files byte for byte; BUILD.md and the Studio log lines are in |
| S-590: `s590_shop.py` on the real build, 1366 x 768 and 1093 x 614 | 29 of 29 each: the eight cards, a purchase, every skin in battle, the white patches gone |
| Lint, build | pass |
| S-591, S-592: what changed | eight new pictures and two Studio log lines; no code file |
| Sizes | all 512 x 512, 23 to 39 KB |
| Outline against the tower | Storm Cell 0.99; the other seven 1.00; white to the border in all eight |
| Each skin reads as its request | Storm Cell (yellow coil, navy base), Hazard (warning stripes), Jade (green stone, gold), Dragon Eye (amber slit eye), Sand Storm (desert camouflage), Shark Bite, Street Art, Kraken (teal with red tentacles) |
| Letters, symbols | none |
| S-593 on a scratch copy | `apply_edits_check.py` OK; lint and build; `s593_shop.py` 36 of 36 at both sizes |

**Not tested:** a Chromebook. **Mr. Scott, Dec 31: the skins are all cool looking; all stay.**

---

## Test 276: S-589 passes, all eight Batch 1 skins are banked (Studio 750a431, December 31)

The last four Batch 1 skins are good, and the [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg) shows all eight beside their towers. No problem ranked 1, 2 or 3. S-590 puts the eight in the shop (prewritten and tested); S-591 and S-592 paint Batch 2.

**Ranked**
1. **(Rank 4, fixed in S-590) White patches show through four skins in battle.** The game cuts out the white around a picture, and a gap closed in by the tower's own parts stays white. Under the golem's arm (Steel Giant, and Abyssal since Dec 13), two small spots beside Black Ice, and eight large gaps between the Molten Core's tanks and hoses. Sure: measured the way the game does it, and cut out on the scratch build.
2. **(Rank 5, no change) The Tesla Spire and Rail Turret skins have small white spots too.** Some are highlights that must stay, so they are left alone.

| Check | Result |
|---|---|
| What changed | four new pictures and one Studio log line; no code file |
| Lint, build | pass |
| Sizes | all 512 x 512, 28 to 44 KB |
| Outline against the tower | Steel Giant 0.98, Black Hole 1.00, Runeforged 1.00, Warden's Iron 1.00; white to the border in all four |
| Steel Giant | riveted steel plates with rust, amber eyes; still the golem's pose |
| Black Hole | dark metal ring with a black center and a thin orange rim; reads at battle size |
| Runeforged | black wood with gold trim and gold diamonds; looks rare |
| Warden's Iron | gray-black iron plates, crimson light, one small castle shape as the request asked |
| Letters, symbols | none |
| S-590 on a scratch copy | `apply_edits_check.py` OK; lint and build; `s590_shop.py` 29 of 29 at 1366 x 768 and 1093 x 614; older `s214_215_shop.py` 36 of 37 (its old line "no Warden's Iron") |

**Not tested:** a Chromebook. **Mr. Scott checks by hand:** the eight skins on the sheet; after S-590, the shop and one skin in battle.

---

## Test 275: S-588 passes, the first four skins of Batch 1 (Studio d05a867, December 31)

S-588 is synced and its four skin pictures are good. **S-589 has not come in yet**, so Batch 1 is half done (SKIN-11 to SKIN-14 are still to make). No problem ranked 1, 2 or 3. The [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg) now shows each tower beside its new skin, at full size and at battle size.

**Ranked**
1. **(Rank 5, Mr. Scott's eye) Black Ice is very dark at battle size.** It still reads as ice (blue light inside, blue veins), and its outline is the Frost Totem's. **Mr. Scott, Dec 31: all four skins stay.** Do not ask again.

| Check | Result |
|---|---|
| What changed | four new pictures and one Studio log line; no code file |
| Sizes | all 512 x 512, 26 to 42 KB (limit 80 KB) |
| Outline against the tower (`tools/skins-sheet/build.py`; 1.00 is the same shape) | Night Watch 0.99, Black Ice 0.99, Dragon Teeth 1.00, Dragon Scale 1.00. The six older skins score 0.92 to 1.00 |
| Background | plain white to the border in all four |
| Night Watch | navy wood, silver roof, lamplight in the windows that shows at battle size, dark flag, the archer in a cloak |
| Dragon Teeth | ivory fangs stand out from the dark pit; a red glow of embers, no blood, no skulls, no gums |
| Dragon Scale | red scales on the barrel, gold bands, clearly redder than the standard Ember Cannon |
| Letters, symbols | none |

**Not done yet:** the white gap list for the shop prompt (measured when all eight are in). **Mr. Scott checks by hand:** look at the sheet and say if any skin should be painted again.

---

## Test 274: S-584, S-585 and S-574 pass; the cutscene pictures are finished (Studio 2f897c5, December 31)

All three prompts did what they said. All 50 World 4 to 8 cutscene pictures are now in the new look ([the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md), [World 8 pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-cutscenes-looks.jpg)), and the game saves everything the teacher page needs. No problem ranked 1, 2 or 3. No new prompt is needed.

**Ranked**
1. **(Rank 5, no change) The Studio log line for S-584 names five pictures.** The prompt painted two; the other three came in a day earlier. The game is right.
2. **(Rank 5, no change) Small art notes.** The defeat picture has the Runner's hand raised beside the Warden's shield, and the wristband glows with rune marks as in every other picture. No letters.

| Check | Result |
|---|---|
| Lint, build | pass |
| `level1.ts` | eight picture lines changed (Rift Edge opening, Blackout Hollow opening and victory, the defeat on all five levels); nothing else. No old picture deleted |
| The four pictures | 1280 x 714, 93 to 113 KB; no words, no extra people |
| Blackout Hollow victory | bright hollow with many small lanterns; both on the rim, Runner as tall and all black from behind, the Warden's face; two small round rifts and the pit with violet light far away |
| The defeat | an action picture: a huge, close Void Hulk smashes the lamp post, a Rift Wraith behind, one round rift, the Warden's staff raised and a cyan shield over both |
| The Warden's cheek, enlarged four times, all four pictures | clean. The pale brow scar only |
| `cutscenes_world.py`, W=8, PICS=1, 1366 x 768 and 1093 x 614 | 85 of 85 at each size |
| `cutscene_crop.py`, World 8 Levels 1 and 4, at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500 | 6 of 6 each |
| S-574: `apply_edits_check.py` against Studio 64e6f7c | OK in all five files (23 edits), nothing else changed |
| S-574: `s574.test.mts` | 19 of 19 |
| S-574: `s574_record.py`, a real battle, 1366 x 768 and 1093 x 614 | 9 of 9 each: the unfinished battle, the fixed word, what got past, the towers and the Battle Order all reach the record; no console errors |
| BUILD.md, Studio log | the S-574 decision and three log lines are in |

**Not tested:** the record reaching the real Sheet (the test uses a stand-in Sheet), a Chromebook. **Mr. Scott checks by hand:** nothing new. Still open from Test 273: win Rune Hall and hear that she speaks right away.

---

## Test 273: S-586 and S-587 pass; three more World 8 pictures came in (Studio 64e6f7c, December 30)

Both prompts did what they said. The same sync also brought three of the five S-584 pictures (painted before the picture quota ran out), and all three follow the seven rules of [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md). No problem ranked 1, 2 or 3.

**Ranked**
1. **(Rank 4, S-584 written again) Two World 8 pictures are still the old ones:** the Blackout Hollow victory (old look) and the defeat on all five levels (trial C-1). S-584 now paints only these two.
2. **(Rank 4, added to S-585) Blackout Hollow opening: two dark scratch lines on the Warden's cheek.** The rule is no mark on her cheek. Clear in a close look, small at game size. Sure. The Hydra Pools victory has a fainter line that does not show at game size; no change.
3. **(Rank 5, no change) Small art notes.** The Runner's backpack reads dark olive in the Hydra Pools victory and the boss opening. The Heart has no pit rim around its whole body; it stands in a glowing crack.

| Check | Result |
|---|---|
| S-586: the four clips | equal to Claude's files byte for byte (99,885, 79,725, 112,557 and 75,693 bytes) |
| S-587: `cutsceneCues.ts` | equal byte for byte |
| S-587: `apply_edits_check.py` on `CutscenePlayer.tsx` | OK, 2 edits, nothing else changed in the file |
| S-587: `s587.test.mts` | 9 of 9 |
| BUILD.md, Studio log | the caption decision and both log lines are in |
| Lint, build | pass |
| `s587_cues.py`, real sound in the browser: World 7 Levels 1 to 3 at 1366 x 768 | 30 of 30 |
| World 7 Levels 4 and 5, World 4 Levels 1 and 3, at 1093 x 614 | 15 of 15, 20 of 20 |
| World 8 Levels 3 to 5 at 1366 x 768 | 25 of 25 |
| `level1.ts` | three picture lines changed (Hydra Pools victory, Blackout Hollow opening, Heart of the Rift opening); nothing else |
| The three pictures | 1280 x 714, 75 to 123 KB; no words, no extra people; Runner as tall and all black, eye level, the Warden's face, dark with violet, round rifts (none where the rift is closed), big close creatures that match their game pictures |
| `cutscenes_world.py`, W=8, PICS=1, 1366 x 768 and 1093 x 500 | 85 of 85 and 62 of 62 (one earlier run at 1366 stopped while six browsers ran at once; alone it passes) |
| `cutscene_crop.py`, World 8 Levels 3, 4, 5, at 1093 x 500 and 1366 x 650 | 6 of 6 each; at most 7.3% cut at the top |

In every scene played, the second caption came up within 0.6 seconds after its time in the table, and the trimmed clips have the table's length.

**Not tested:** the voice by ear (Claude cannot hear), a Chromebook. **Mr. Scott checks by hand:** win Rune Hall (World 7, Level 2) and hear that the Rift Warden speaks right away in both victory scenes; watch three or four scenes anywhere and see that the caption changes as she starts its sentence.

---

## Test 272: S-577 to S-583 pass (35 pictures); silent clips and caption timing found (Studio 34a8f9a, December 30)

Worlds 5, 6 and 7 and the first five World 8 pictures follow the seven rules of [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md) and match their scene words. Pictures: [World 5](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W5-cutscenes-looks.jpg), [World 6](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-cutscenes-looks.jpg), [World 7](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-cutscenes-looks.jpg), [World 8](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-cutscenes-looks.jpg). S-584 did not run (picture quota), so **five** World 8 scenes still show older pictures. No problem ranked 1 or 2.

**Ranked**
1. **(Rank 3, fixed by S-586) Four World 7 victory clips have long silence.** Mr. Scott heard it. Three start with 2.8 to 3.9 seconds of faint hiss before the Rift Warden speaks (Rune Hall victory, both scenes; Gilded Crypt victory, scene 1), and three end with 2.2 to 2.8 seconds of it (Vault Gate victory scene 2 and both Rune Hall scenes). The other 186 clips start within 0.8 seconds. Sure. The earlier clip check looked for silence below a level this hiss sits above, so it missed them.
2. **(Rank 3, fixed by S-587) The second caption comes up at the wrong time in most scenes.** The player changes captions at the halfway point of the clip. Measured against the pauses in her speech on all 179 scenes with two captions: more than 1 second off in 95, more than 2 seconds in 40, more than 3 seconds in 14 (up to 5.5 seconds early). A student who reads along sees words she is not saying. Sure of the cause; the new times are confirmed two ways for 141 scenes and placed at the nearest pause for the other 38.
3. **(Rank 4, fixed by S-585) Rift Edge opening: red scratch marks on the Warden's cheek.** The rule is no mark on her cheek.
4. **(Rank 4, S-584 still to run) Five World 8 scenes show older pictures:** Hydra Pools victory, Blackout Hollow opening and victory, and Heart of the Rift opening in the old look, and the defeat from trial C-1.
5. **(Rank 5, no change) Small art notes.** The Runner's backpack reads dark olive in about half the pictures. The Vault Keeper and the Overlord are big and do not quite tower. The Hangar Nine victory shows one of its two doors.

| Check | Result |
|---|---|
| `level1.ts` | only 59 picture lines changed since Test 271; boss win lines and videos untouched |
| Pictures | 35 new, all 1280 x 714, 76 to 142 KB; no words, no extra people |
| The seven rules | hold in all 35: Runner as tall and all black, eye level, the Warden's face, action defeats (Worlds 5, 6, 7), one bright color (orange, gold, orange gold, violet), round rifts and none when closed, big close creatures that match their game pictures |
| Mr. Scott's kept choices | the gray statue (Vault Gate victory) and the door open a crack (Shifting Sands victory) are both there; nothing glows in the Hydra Pools water and the road runs around it |
| Lint, build | pass |
| `cutscenes_world.py`, PICS=1, Worlds 5, 6, 7, at 1366 x 768 and 1093 x 500 | 85 of 85, six times |
| `cutscenes_world.py`, World 8, 1366 x 768 | 62 of 62 |
| `cutscene_crop.py`, Worlds 5 to 8, Levels 1 and 3, 1093 x 500 and 1366 x 650 | 6 of 6, sixteen times |

**S-586 and S-587 on a scratch copy:** unit check 9 of 9; `apply_edits_check.py`; lint and build; `s587_cues.py` with the real sound in the browser: Rune Hall opening and victory 10 of 10 at 1366 x 768, Vault Gate and Gilded Crypt 20 of 20 at 1093 x 500, Mirror Shoals 10 of 10. In every scene the second caption shows within a quarter second of its time.

**Not tested:** the voice by ear (Claude cannot hear), a Chromebook. A speech reader that would confirm the 38 less sure caption times could not be installed here; Mr. Scott's eyes and ears on a few scenes are the check.

---

## Test 271: S-575 and S-576 pass, the ten World 4 pictures in the World 1 to 3 look (Studio adfdf61, December 30)

All ten follow the seven rules of [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md) and match their scene words ([the ten pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W4-cutscenes-looks.jpg)). No problem ranked 1 to 4. No picture needs painting again. Worlds 5 to 8 are released.

**Ranked**
1. **(Rank 5, no change) Small art notes.** The Runner's backpack reads dark olive in the Barnacle Wreck opening and the defeat. The shadow in the whirlpool (Barnacle Wreck victory) is small. The Barnacle Wreck opening has one small lightning bolt. On the shortest screen the smashed lamp in the defeat and the Net Boat in the boss opening are half cut at the bottom; the people, creatures and rifts stay in.

| Rule | Result in all ten |
|---|---|
| Runner as tall as the Warden, all black, from behind | yes; long sleeves, hood up, both wrist bands |
| Eye level camera, people big in front | yes |
| The Warden's face | yes, in every picture |
| Action defeat | yes: a Deep Lurker smashes the lamp, the Warden holds a cyan shield |
| One bright color through the dark | yes: storm, rain and the cyan lighthouse beam in every picture |
| Round swirling rifts; none when closed | yes; the four victories have no rift |
| Big close threats | yes; creatures match their game pictures (crabs, gulls, Lurker, Sirens, Tide Runners, Brutes, Drifters, Leviathan, eels, wraith) |

| Check | Result |
|---|---|
| `level1.ts` | only the 14 picture lines changed; the boss win line and video untouched |
| Pictures | ten, 1280 x 714, 77 to 142 KB; no words, no extra people |
| BUILD.md | the cutscene look decision is in |
| Lint, build | pass |
| `cutscenes_world.py`, W=4, PICS=1, 1366 x 768 and 1093 x 500 | 85 of 85 each, the World 4 video too |
| `cutscene_crop.py`, Levels 1, 4, 5, at 1093 x 500 and 1366 x 650 | 6 of 6 each; at most 6.3% cut at the top |

**Not tested:** a Chromebook. Whether the look is right is Mr. Scott's call; this report checks his rules.

---

## Test 270: trials C-1 and C-2, and the decision to paint Worlds 4 to 8 again (Studio 68c9eb9, December 30)

Two trial prompts from another chat are synced. Both did only what they said. No problem ranked 1, 2 or 3. [The trial sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/cutscene-trials-C1-C2-looks.jpg): top row the three trial pictures, bottom row what they replaced.

**Mr. Scott's decision (Dec 30):** all World 4 to 8 cutscene pictures are painted again in the World 1 to 3 look. The rules are on [the cutscene look page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md). World 4 stays stormy like his December 15 pictures, the maps stay, and the bright C-2 picture is replaced. Prompts S-575 to S-584.

**Ranked**
1. **(Rank 4, fixed by S-583 and S-584) The two C-1 pictures miss two of his rules.** The rifts are purple flames, and the defeat shows the two people standing with no action. The people, their sizes and the camera are right.
2. **(Rank 4, fixed by S-575) C-2 is a sunny beach.** It is the only bright picture in World 4. Mr. Scott: replace it.
3. **(Rank 5, note for the new prompts) What the old Worlds 4 to 8 pictures do that the new look does not:** the Runner is shorter than the Warden with a brown backpack and blue trousers, the camera looks down from above, the Warden often shows her back, and creatures are small and far.

| Check | Result |
|---|---|
| C-1 (2d0b420) | two new pictures, six picture lines in `level1.ts` (Rift Edge opening, five World 8 defeats), one log line. Nothing else |
| C-2 (68c9eb9) | one new picture, one picture line (Saltglass Shore opening), one log line. Nothing else |
| The three pictures | 1280 x 714, 85 to 117 KB; no words, no extra people |
| Lint, build | pass |
| `cutscenes_world.py`, W=8, PICS=1 | 1366 x 768 Level 1: 18 of 18. 1093 x 500 Levels 1 and 3: 36 of 36 |
| The ten new prompts | every creature, tower and reference picture named in them is in the Studio; every scene id is in `level1.ts` |

**Not tested:** the Saltglass Shore opening in the browser (its picture file is in the build), a Chromebook. S-574 is not in this build yet.

---

## Test 269: Batch 3 passes, the World 8 cutscenes and three small fixes (Studio 1edd2d5, December 30)

All 41 levels now have their cutscenes, voice and pictures ([the ten World 8 pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-cutscenes-looks.jpg)). No problem ranked 1, 2 or 3.

**Ranked**
1. **(Rank 5, no change) Small art notes.** In seven of the ten pictures the Runner wears short sleeves. In the Hydra Pools opening the road goes through the pool, and the words say it runs around it. Null Field's crossing, the wraith, the hydra, the moths and the Heart all match their words.

| Check | Result |
|---|---|
| S-571, S-572, S-573 | equal Claude's tested files; `s572.test.mts` 8 of 8; `s573_first_word.py` 5 of 5 |
| `level1.ts` | only the three word lines and the 14 picture lines changed |
| Lint, build, published site | pass; the site has this build |
| `s558.test.mts` with the clips | 3,054 of 3,054; all 190 cutscene clips are recorded |
| 23 clips, sound file check | 23 clean; -18.4 to -19.4 LUFS, peaks under -2 dB, 8.3 to 21.5 seconds |
| Pictures | ten, 1280 x 714, 85 to 122 KB; no words, no extra people |
| `cutscenes_world.py`, W=8, PICS=1, 1366 x 768 and 1093 x 500 | 85 of 85 each, the World 8 video too |
| `cutscene_crop.py`, 1093 x 500 and 1366 x 650 | 6 of 6 each |
| Battle Orders, `s234_orders.py` | 9 of 9. The script now waits longer for the card |

**S-574 on a scratch copy** (four more things in the teacher record): unit check 19 of 19; a real battle in the browser 9 of 9 at both sizes; five older record tests the same; the Sheet script takes the new record whole, so the Sheet needs no change.

**Not tested:** the World 8 voice through the speech checker (about 10 cents; Mr. Scott asked to be asked first), the voice by ear, a Chromebook. The Spanish teacher has not read the new lines.

---

## Test 268: Mr. Scott's full play is done, Worlds 7 and 8 and the end scan (Studio d1d4f74, December 29)

He sent the three Sheet tabs again. New since [Test 267](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md): eight battles (records 58 to 65) and one end scan (record 66). No Sheet row is in this repo. All 41 levels now have a win under his code.

**Ranked**
1. **(Rank 3, fairly sure, fixed by S-573) The Rift Scan can mark a right first word wrong.** In his two scans on this computer the only misses were cab (first word of part 1) and notch (first word of part 2, both times): 3 of the 6 first words, and 0 of the other 90. He reads notch right 6 of 6 on the test page and is 11 of 11 on tch in the game. The mic is cold for the first word, or he began before it opened (his own guess). It matters because each pattern has only two real words, so one false miss reads as "half of tch". S-573 gives that word one free redo.
2. **(Rank 5, no change) A passage read with a word or two missed does not say which.** His last battle shows 44 of 45 and an empty missed list. The game keeps the words only when a read has to be done again.
3. **(No fault) End scan part 3 came after the final boss.** Parts 2 and 3 each wait for a new battle. He had won Levels 3 and 4 earlier and went from Level 2 to the boss, so the boss was that battle. A student who plays the levels in order gets part 3 after Level 3.

**Closed:** the scan story "scan-mine", 44 of 52 before S-510, is 52 of 52.

**His play**

| Level (Hard) | Result | Anchor | First try |
|---|---|---|---|
| Vault Gate | Win | 20 | 53 of 55 |
| Rune Hall | Win | 2 | 55 of 57 |
| Gilded Crypt | Win | 11 | 51 of 51 |
| Shifting Sands | Win | 14 | 54 of 55 |
| Keeper Throne | Win | 19 | 54 of 54; Seal 93 of 93 |
| Rift Edge | Win | 20 | 57 of 58 |
| Null Field | Win | 16 | 51 of 53 |
| Heart of the Rift | Win | 20 | 54 of 54 |

- 429 of 437 right the first time (98%); 55 of 55 made-up words. Seven words were missed, once each: planned, getting, suddenly, agreement, predictable, import, photon. No pattern, no change. A phrase card counts as two words, so the counts differ by one on Null Field.
- Rune Hall was the closest win. One player is no reason to change it.

| Scan on this computer | First (Dec 26) | End (Dec 29) |
|---|---|---|
| Words right | 46 of 48 | 47 of 48 |
| Story words right | 145 of 153 | 150 of 153 |
| Words a minute, middle story | 209 | 235 |
| Questions right | 6 of 6 | 6 of 6 |

The new Sheet columns and wording from script version 2 work on real rows.

**Not tested:** a student voice, a Chromebook.

---

## Test 267: Mr. Scott's play data through World 6, every fix checked against the game (Studio d1d4f74, December 29)

He asked for a double check. The data is his three Sheet files of December 28: 57 records on his main device, Worlds 1 to 6 and Blackout Hollow (records 1 to 38 are in Tests 218, 228 and 229; 39 to 57 are written up here). Claude read each problem those reports raised and looked for its fix in the game's code. No Sheet row is in this repo.

**Ranked, still open**
1. **(Rank 4, sure, fixed by S-572) Minutes count while the tab is hidden.** One record says 180, the cap. A teacher page would show wrong minutes.
2. **(Rank 3, sure, fixed by S-571) whum, praif and glooch still use the mic,** and the mic refused right readings of them.
3. **(Rank 4, waits for his play) The scan story "scan-mine" scored 44 of 52 twice.** The likely cause was fixed (S-510), and no scan has been read aloud since. The scan parts after World 8 Levels 1, 2 and 3 will show it.
4. **(Watch) The mic took mumbles on some World 5 words.** The made-up ones are tap only now. No real word was named.

**Fixes that are in**

| What the data showed | Fix | In the game |
|---|---|---|
| Right readings of bl words refused (blast, blend) | S-488 | yes, 4 of 4 blocks |
| Seal and scan lost first and last words (36 of 40) | S-510 | yes, 12 of 12 blocks; later Seals 61 of 61 and 77 of 78 |
| grob, plaip, houn, thoab, doip heard the wrong way | S-511 | yes, all five |
| World 5 made-up words too hard to say (15 of his 17 misses) | S-515 | yes; 0 of the 262 made-up words in Worlds 5 to 8 use the mic |
| Choices that sound alike (fitsheg, leddond and others) | S-517 | yes, 14 of 14 blocks |
| gly with gry, fradmulesh with fradnulesh | S-541 | yes; now sly and gradmulesh |
| Weak Seal tap score shown as "right" | Sheet script version 2 | yes, and his Sheet runs it. Old rows keep the old words |
| "true" shown as TRUE | Sheet script version 2 | yes |

**His play, records 39 to 57**

| Play | Wins | Right the first time |
|---|---|---|
| World 5, Hard | 5 of 7 (Lava Steps took three tries, 6 left on the Anchor) | 320 of 337 (95%) |
| World 6, Hard | 5 of 5 (Skyport Docks ended with 2 on the Anchor) | 266 of 279 (95%) |
| Blackout Hollow | 1 of 6 on Hard, 0 of 1 on Expert | 323 of 324 |

- World 6: eight real words missed once each (fly, comet, fifty, partner, entry, cruel, protect, altitude). He says it was his reading and the TV. No change.
- No balance change from one player.

**S-572 on a scratch copy:** 8 of 8 (today's build 3 of 8); five older record tests the same before and after; lint and build pass. In the browser at 1366 x 768, World 6 Level 2 with its battles won and lost: 18 of 18, no console errors.

**Not tested:** a real mic, a real Sheet row with the new minutes, a Chromebook.

---

## Test 266: Batch 2 passes, the World 7 cutscenes (Studio d1d4f74, December 29)

S-568, S-569, S-562, S-563 and S-564 are built as asked, and the published site has them. Eight of the ten World 7 pictures match their words ([all ten, and the new Hangar Nine picture last](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-cutscenes-looks.jpg)). Claude flagged the other two (problems 1 and 2). **Mr. Scott, Dec 29: both pictures stay and S-570 is cancelled.** The open door is the last door she names in scene 2 ("Only one door is left"), and the gray figure is a statue. Do not flag them again. No rank 1 or 2 problem. Batch 3 may start.

**Ranked**
1. **(Closed, Mr. Scott: fine as it is) The Shifting Sands victory picture disagrees with the words.** The caption says "The door is shut" and the picture shows a huge door standing open with a throne inside. A student who checks the words against the picture gets the wrong answer. Claude's own prompt asked for the open door, so this is Claude's mistake.
2. **(Closed, Mr. Scott: fine as it is) The Vault Gate victory picture shows the wrong giant.** The caption says "The stone giants have stopped." The picture shows a gray man with bare skin and a torn skirt, who looks like a zombie. The game's Vault Guardian is built of stone blocks. Claude's prompt did not name the creature's picture there.
3. **(Closed, the clip stays) "Sand Wraiths" in the Shifting Sands opening, scene 1, may sound like "rates".** The speech checker hears a t in place of th (16 out of 100). The same word is right in the other clips (97 to 100). S-565 now tells AI Studio how to say it for the Rift Wraiths of World 8. Mr. Scott listened (Dec 29): he hears it only because it was pointed out, so the clip stays. Do not flag it again.
4. **(Rank 4, no change) On the smallest screen (1093 x 500) the Gilded Crypt picture loses the Crystal Spider's legs.** The spider stands low in the picture. The World 8 prompts now give a pixel band for creatures.
5. **(Rank 5, no change) Small art notes.** In the defeat picture the Warden has red marks on her cheek again. The creatures keep their dark game outline. Four pictures share the Vault Gate room. In the Gilded Crypt victory the statues hold swords. The World 8 prompts now cover the first three.

| Check | Result |
|---|---|
| S-568, the code | equals Claude's tested line; the BUILD.md rule is in |
| `level1.ts` | only the 15 picture lines changed, each to the right picture |
| Lint, build, published site | pass; the site has this build |
| `s558.test.mts` with the clips | 3,054 of 3,054 |
| 23 clips: sound file check | 23 clean; -18.4 to -19.4 LUFS, highest peak -1.6 dB, 10.3 to 20.7 seconds |
| 23 clips through the game's own speech checker (`cutscene_hear.py`, new) | every word of every line is there, in order; problem 3 is the one word to hear. One "and" was heard as "an" |
| Pictures | eleven, 1280 x 714, 79 to 134 KB; no words, no extra people, the Runner always from behind with the hood up |
| S-569 | both side doors are shut, and the sky shows through a broken wall |
| `cutscene_crop.py`, Worlds 6 and 7, at 1366 x 768, 1366 x 650, 1093 x 614 and 1093 x 500 | 6 of 6 each; the top loses 9 percent at most |
| `cutscenes_world.py`, W=7, PICS=1: every scene and the boss video, at 1366 x 768, 1093 x 614 and 1093 x 500 | 85 of 85 each. At 1366 x 768 a button click timed out once with six browsers open; run again with two, it passed |
| World 6 Level 2, all its scenes, 1366 x 768 | 18 of 18 |

**Not tested:** the voice by ear, a Chromebook. The Spanish teacher has not read the new Spanish lines.

---

## Test 265: S-558 to S-561 pass, the World 6 cutscenes (Studio ae48b69, December 29)

The words, the 23 voice clips and the ten pictures are in, and the published site has them. The look matches World 5 ([all ten pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-cutscenes-looks.jpg)). No rank 1 or 2 problem. Batch 2 may start.

**Ranked**
1. **(Rank 3, sure, older than this batch, fixed by S-568) Short screens cut the heads off.** The game cuts the same amount from the top and the bottom of every cutscene picture. At 1093 x 500 it cuts up to 24 percent off the top: the Skyport Overlord loses his crown, and only the Jet Trooper's legs show. At 1366 x 768 the Jet Trooper's helmet is already cut. This touches all 65 cutscene pictures of the game. With one changed line, the top loses 9 percent at most, and the floor is cut in its place.
2. **(Rank 3, sure, fixed by S-569) The Hangar Nine victory picture disagrees with the words.** The caption says "Both doors are sealed" and the picture shows a pair of doors wide open. A student who checks the words against the picture gets the wrong answer. One picture is painted again.
3. **(Rank 4, no change) The Sky Gliders in the first picture look like small dragons.** In the battle they have no legs. The picture is good otherwise, so it stays. The World 7 and 8 prompts now say to keep each creature's body shape.
4. **(Rank 5, no change) The World 6 voice clips are about 3 dB louder than World 5's** (-15.7 against -19.0 LUFS), and two touch full volume for one to three samples, which nobody can hear. The World 7 and 8 voice prompts now give numbers.
5. **(Rank 5, no change) In the defeat picture the Warden's scar is on her cheek and a little red.** The next prompts say old and pale.

| Check | Result |
|---|---|
| The words file | the same as Claude's, byte for byte |
| `level1.ts` | only the 14 picture lines changed, each to the right picture; the BUILD.md line is in |
| Lint, build, published site | pass; the site has this build |
| `s558.test.mts` with the clips | 3,054 of 3,054 |
| 23 clips: sound file check | 21 clean, 2 touch full volume (problem 4); none cut off, 9.8 to 19.3 seconds |
| 23 clips through the game's own speech checker | every word of every line heard, in order |
| Pictures | ten, 1280 x 714, 70 to 132 KB; no words, no extra people, the Runner always from behind with the hood up |
| `cutscenes_world.py`, W=6, PICS=1: every scene and the boss video | 85 of 85 at 1366 x 768, 1093 x 614 and 1093 x 500 |
| S-568 on a scratch copy: lint, build, `cutscene_crop.py` | 6 of 6 at 1366 x 768, 1366 x 650, 1093 x 614 and 1093 x 500 |
| S-568 on a scratch copy: every World 6 scene, 1366 x 650 | 85 of 85 |
| S-568: all 65 pictures cut the old and the new way, side by side | looked at on one sheet; the people and creatures show better, and some lose a campfire or a lamp at the bottom on the shortest screens |

**Not tested:** the voice by ear, a Chromebook. The Spanish teacher has not read the new Spanish lines.

---

## Test 264: the World 6, 7 and 8 cutscene words, on a scratch copy (S-558; Studio 6325804, December 29)

Mr. Scott asked for the missing cutscenes. 69 scenes are written: an opening, a victory and a defeat for each level, and no victory scene on the three boss levels, because their videos play.

| Check | Result |
|---|---|
| Worlds 1 to 5 | the same words; one comment line changed |
| Lint, build | pass |
| `s558.test.mts`: shapes, lengths, Spanish for every caption, and every tower and creature a script names is really in that level | 3,053 of 3,053; two wrong names planted on purpose were both caught |
| `cutscenes_world.py`, Worlds 6, 7 and 8, every scene of all 15 levels, and the three boss videos | 62 of 62 for each world at 1366 x 768, 1093 x 614 and 1093 x 500 |
| Spanish on, five of the longest scenes, 1093 x 500 | 5 of 5 fit |
| Example words in the lines (sunset, robot, jumped, telescope and the rest) | every one is a word of its level |
| Length | 41 words a scene on average, 53 at most (World 5 averaged 37) |

**Not tested:** the voice and the pictures, which are not made yet. The Spanish teacher has not read the new Spanish lines.

---

## Test 263: S-557 passes, captions on the World 8 boss video (Studio 6325804, December 29)

No problems found. Nothing needs a fix prompt.

| Check | Result |
|---|---|
| The code | equals Claude's tested files, every line; the BUILD.md decision line is in; no video, picture or sound changed |
| Lint, build | pass; the published site has this build |
| `video_captions.py`, Spanish on and off | 20 of 20 at 1366 x 768 and at 1093 x 500 |
| The video played at normal speed with no jumps | each line comes up within 0.2 seconds of its time and goes away by itself |
| All eight boss videos: win, video, Skip, results | 28 of 28 (Worlds 1 to 4, 1366 x 768) and 28 of 28 (Worlds 5 to 8, 1093 x 614) |

The first run at 1366 x 768 showed one failed check. It was the test's fault: it tried to jump in the video in the last second, after the video had ended. The test is fixed, and two more runs passed.

**From Mr. Scott:** the captions match her voice. Do not ask again.

**Not tested:** a Chromebook.

---

## Test 262: captions on the World 8 boss video, on a scratch copy (S-557; Studio c2a1040, December 29)

Fixes Test 260, problem 1.

| Check | Result |
|---|---|
| Lint, build; the edit files give exactly the tested files | pass |
| `video_captions.py`, Spanish on and off: each of the three lines at its time, nothing on the screen between them, inside the window, clear of Skip, gone at the end; no captions on the World 7 video | 20 of 20 at 1366 x 768 and at 1093 x 500 |

**From Mr. Scott, the same day:** the three scan part lines (S-555) are good, "cogs" is clear in all three. The Sheet shows version 2. In the World 8 video, "Runner" fades out with the picture; he can hear it and is fine with it. Do not re-flag.

**Not tested:** the line times by ear, a Chromebook.

---

## Test 261: S-554, S-555 and S-556 pass: the end scan and the World 8 boss video (Studio c2a1040, December 29)

No new problems. Nothing needs a fix prompt.

| Check | Result |
|---|---|
| The World 8 video and `riftScan.ts` in the Studio | the same as Claude's files, byte for byte |
| Other code | only the two lines the prompts asked for (`App.tsx`, `RiftScanScreen.tsx`); both BUILD.md decision lines are in |
| Published site | the new video and the new sound file are live, right sizes |
| Lint, build | pass |
| `s554.test.mts` | 40 of 40 |
| `s554.py` with CLIPS: all six scan parts read through on the tap path, 10 cogs a part, one record a scan | 79 of 79 at 1366 x 768 and at 1093 x 614 |
| Sound files | ui has 218 clips; the three part lines are new; no older clip changed; the `check:audio` problem list is the same as before |
| Heart of the Rift win plays its video, Skip, results; Keeper Throne unchanged | 14 of 14 at each size |
| No Skip: the World 8 video plays to its end, then the results | 3 of 3 |

**By ear, for Mr. Scott:** the three part lines, above all the word "cogs". The offline listener heard the rest of each line about right and missed "cogs" all three times. It is poor on single words, so this may mean nothing.

**Still open:** captions for the Rift Warden's words in the World 8 video (rank 3, Test 260); the "scan-mine" story, 44 of 52 (rank 4, Test 218), which needs a real scan read aloud.

**Not tested:** sound by ear, a real mic, a real Google Sheet, a Chromebook.

---

## Test 260: the World 8 boss video on a scratch copy (S-556; Studio 00ff49b, December 29)

| Check | Result |
|---|---|
| Lint, build with the file and its one line | pass |
| 1366 x 768 and 1093 x 614: the Heart of the Rift win plays the new video, Skip, results; Keeper Throne (W7-L5) unchanged | 14 of 14 at each size |
| No Skip, 1366 x 768: the video plays to its end, then the results come up by themselves | 3 of 3 |
| Flashes | biggest brightness jump 10.5 of 255 (limit 51); fast flashing on 12.7 percent of the screen at most (limit 25) |
| Loudness | -15.5 LUFS, like the other boss videos |

1. **(Rank 3, sure) The Rift Warden speaks and there are no captions.** The video player has no captions, and this is the first new boss video with a spoken message. A student with the sound off misses it. Needs her exact words from Mr. Scott, then a small prompt. It does not hold S-556.

**Not tested:** the sound by ear, a Chromebook, how long 8.9 MB takes to load on school Wi-Fi.

---

## Test 259: S-553 passes, the World 2 to 5 boss videos with new endings (Studio 00ff49b, December 29)

No problems found. Nothing needs a new prompt.

| Check | Result |
|---|---|
| The four videos in the Studio | the same as Claude's files, byte for byte |
| The four videos on the published site | the same files; the old ones are gone |
| Code | nothing changed in the game; the BUILD.md decision line is in |
| Lint, build | pass |
| 1366 x 768 and 1093 x 614: the Worlds 2, 3, 4 and 5 boss wins play their new files, Skip, results | 28 of 28 at each size |
| No Skip, 1366 x 768: each video plays to its end, then the results come up by themselves (new `boss_video_end.py`) | 12 of 12 |
| Last 2.7 seconds of each video, brightened, looked at twice a second | no Rift Warden, no staff, fades to black |
| Flashes | biggest brightness jump 29.4 of 255 (limit 51); fast flashing on 9.8 percent of the screen at most (limit 25) |

**Not tested:** the sound of any boss video by ear, a Chromebook.

---

## Test 258: S-552 passes, the new World 1 boss video (Studio 2b9f9c3, December 29); the World 2 to 5 videos with new endings on a scratch copy (S-553)

No problems found.

| Check | Result |
|---|---|
| S-552: the video in the Studio | the same as Claude's file, byte for byte; no code changed |
| Lint, build (Studio, and the scratch copy with S-553) | pass |
| Studio at 1366 x 768 and 1093 x 614: Thornking's Heart win plays the new video, Skip, results | 7 of 7 at each size |
| Scratch copy at both sizes: the Worlds 2, 3, 4 and 5 boss wins play the new files, Skip, results | 28 of 28 at each size |
| The Rift Warden in the closing frames, brightened | not there, and no staff |
| Flashes in the four files | biggest brightness jump 29.4 of 255 (limit 51); fast flashing on 9.8 percent of the screen at most (limit 25) |

**Not tested:** the sound of any boss video by ear, a Chromebook.

---

## Test 257: S-551 passes, the World 7 boss video (Studio f202ccb, December 29); the new World 1 video on a scratch copy (S-552)

No problems found.

| Check | Result |
|---|---|
| S-551: the video in the Studio | the same as Claude's file, byte for byte |
| S-551: code | one line in `src/App.tsx`, nothing else changed in the game |
| Lint, build (Studio, and the scratch copy with S-552) | pass |
| Studio at 1366 x 768 and 1093 x 614: Keeper Throne win plays its video, Skip, results; Overlord Spire unchanged | 14 of 14 at each size |
| Scratch copy at both sizes: Thornking's Heart win plays the new video, Skip, results; Keeper Throne unchanged | 14 of 14 at each size |
| New World 1 video, flashes | biggest brightness jump 6.7 of 255 (limit 51); fast flashing on 5.7 percent of the screen at most (the old one 9.2) |

**Not tested:** the sound of any boss video by ear, a Chromebook. Mr. Scott listens when he wins each level.

---

## Test 256: S-550 passes, the World 6 boss video (Studio 34151d8, December 29); the World 7 video on a scratch copy (S-551)

No problems found.

| Check | Result |
|---|---|
| S-550: the video in the Studio | the same as Claude's file, byte for byte |
| S-550: code | one line in `src/App.tsx`, nothing else changed in the game |
| Lint, build (Studio, and the scratch copy with S-551) | pass |
| Studio at 1366 x 768 and 1093 x 614: Overlord Spire win plays its video, Skip, results; Titan Forge unchanged | 14 of 14 at each size |
| Scratch copy at both sizes: Keeper Throne win plays the new video, Skip, results; Overlord Spire unchanged | 14 of 14 at each size |
| World 7 video, flashes | biggest brightness jump 4.9 of 255 (limit 51); fast flashing on 1.4 percent of the screen at most (World 6 video 6.6) |

**Not tested:** the sound of either video by ear, a Chromebook. Mr. Scott listens when he wins each level.

---

## Test 255: S-538 to S-541 pass; three sound pages rebuilt (Studio 3cea847, December 29)

Two syncs brought the four prompts, and the published site has them. No rank 1 or 2 problem is open. Nothing needs a new prompt.

**Ranked**
1. **(Rank 5, our miss, fixed here) gradmulesh was missing from our sound list.** AI Studio's audio check printed one extra FAIL line for it. The word is now in [word-ipa.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/word-ipa.json). The clip was never wrong.

The audio check prints 304 other lines, the same ones as on the last build: 199 older clips with tight endings, and the 105 Rift Scan sounds that are on hold.

| Check | Result |
|---|---|
| Code | `src/` is the same as the tested copy, every file |
| Lint, build | pass; the published game file has the same name as Claude's own build |
| Clips | four new, no older clip changed |
| The game's own speech checker on the new clips | all three gauge lines heard word for word; gradmulesh starts with a clear g (100), fradmulesh with a clear f (100) |
| Light against voice, all 122 learning cards, 697 steps, 0.1 s network | comes on within 0.054 seconds of the voice, goes off within 0.057 seconds after it |
| Taps on the card | only the tapped tile lights, only while it is heard; after the last word nothing is lit |
| Gauge tip at 1366 x 768 and 1093 x 614: over a voice, plain, paused | recorded voice, no overlap, no robot voice; opened after 7.5 to 9.9 seconds; shows once |
| A steady reader | the tip opened after the next forged word, 1.3 seconds |
| Mic open for 15 seconds; Level 1 walkthrough | the tip stays closed; it opens 0.3 seconds after the mic closes |
| A tap on the gauge | "Kill crystals", or "Read to earn more!" when full, recorded |
| gly, sly, glee, fradmulesh, fredmulesh, gradmulesh | each plays its own recording in the game's sound code |

**Pages rebuilt**
- [Sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html): New only shows the gly and fradmulesh rows.
- [Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html): opens on the three gauge lines, in a new section at the end called Battle messages. All page checks pass at both sizes.
- [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html): Changed only shows gradmulesh, and sunk from the last batch.
- The mic test page did not need it: both words are tap only and speech checking did not change.

**Not tested:** audio by ear, a real mic, a Chromebook, a student.

---

## Test 254: the learning card's light, the crystal gauge tip, and two wrong choices, on a scratch copy (Studio 412fd10, December 29); prompts S-538 to S-541

No new sync to test. This is Claude's own test of new code before Mr. Scott runs it. Both notes from his December 27 play were reproduced on today's build.

**Ranked**
1. **(Rank 2, sure, reproduced, fixed by S-539) The learning card's lights do not follow the voice.** The words and the voice are right; the lights are wrong in three ways, on every card. The light comes on when the game asks for a sound, so it is early by the time the download takes: up to 0.75 seconds on soft c with a 0.15 second network. It stays on about a quarter second after each sound, and through "as in". After the last word every tile stays lit, and a tap on one tile plays its sound while all of them stay lit.
2. **(Rank 2, sure, reproduced, fixed by S-538 and S-540) The first crystal gauge tip is a robot voice over Leda.** The tip has no recording, so the browser's voice says it, and nothing made that voice wait. In the test it talked over the wave line for its full 1.9 seconds.
3. **(Rank 3, his ear, fixed by S-538 and S-541) gly and gry, fradmulesh and fradnulesh sound the same.** Now sly (already recorded) and gradmulesh (one new clip).
4. **(Rank 4, sure, no change) On a long learning card the buttons work before the voice ends.** They open after 12 seconds, and soft c takes about 16. That lets a student leave early, so it stays. A tap in the middle now moves the light the right way.
5. **(Rank 5, watch) Three more made-up words have a wrong choice that changes a sound inside a cluster:** bly and bry, smy and swy, sny and sty. That breaks our own rule. Mr. Scott passed them by ear on December 28, so they stay unless he or a student mixes them up.

| Check | Before | With the new code |
|---|---|---|
| Light before the voice, soft c, 0.15 s network | 0.2 to 0.75 seconds on most steps | within 0.03 seconds |
| All 122 learning cards, 0.1 s network | not run on all | every step lights with its own sound; rows that looked wrong in the first run were run again and pass |
| After the last word | every tile lit | no tile lit |
| Tap one tile; two quick taps; a tap in the middle of the voice | the light does not move | only the tapped tile, only while it is heard |
| Gauge fills while a voice speaks | robot voice over Leda, 1.9 seconds | no overlap; opens after the word is forged, at most 12 seconds |
| A steady reader, one word every 2 seconds | not run | the tip opens after the next forged word |
| Mic open for 15 seconds | not run | the tip stays closed, then opens 0.4 seconds after the mic closes |
| Paused; Level 1 walkthrough running | not run | the tip stays closed |
| Lint and build; edit files against the tested copy | | pass; equal, all 7 files |
| Classroom-safe check on sly and gradmulesh | | pass |

**Not tested:** the four new clips (S-538 records them; a stand-in clip was used), audio by ear, a real mic, a Chromebook, a student. The voice tool does not accept this session's key, so nobody has heard Leda say gradmulesh yet. The mic check used the game's own "mic is open" mark.

---

## Test 253: S-533 and S-534 pass; Heart of the Rift (W8-L5) is closed, and all 41 levels are closed (Studio 412fd10, December 29)

One sync brought both prompts, and the published site has them. Mr. Scott played the level: "it is good". No rank 1 or 2 problem is open on it. Health does not change. [What the crack and the fall look like now](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-S534-looks.jpg).

**Ranked**
1. **(Rank 4, settled the same day, no change) His Expert board does not win in the Lab.** [His board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-winning-plan-expert.jpg) (17 towers, read off the picture) wins 0 of 160 buying orders in the Lab. With 3,000 more start crystals it wins 10 of 16. **His answer:** he used the playtest buttons only the way a fluent reader reads between waves, and did not touch the difficulty. The Lab's reader also reads only between waves, so his win is fair. The likely reason for the gap is his buying order, which the picture does not show. **Expert 0.45 is played and locked.**
2. **(Rank 5, sure, no prompt) Two small marks in the Heart's fall.** A hairline shows in its mane, and once it breaks apart the fading pieces have straight edges, for well under a second. Before it breaks there is no hole.

| Check | Result |
|---|---|
| What changed | only `CanvasBattleEngine.ts` (the end card line, the fall, the crack), `BUILD.md` and the log. No number of the battle moved |
| Lint, build | pass; the published game file has the same name as Claude's own build |
| `looks_all.sh` at 1366 x 768, normal and calm | 65 of 65 |
| `looks_all.sh` at 1093 x 614, normal and calm | 64 of 65; the ring check passes at a Chromebook's real pixel count, as in Test 251 |
| Holes in the falling Heart | 0 (989 to 2,584 before) |
| End card when the Heart falls last | after 2.7 seconds, the fall over and the pit dark |
| End card when a Rift Champion falls last, and on Keeper Throne (W7-L5) | after 1.5 seconds, as before |
| The crack under two thirds and one third | jagged, with pointed ends, and it widens slowly, once each time |
| Smart plans, 20 rolls | A: Normal 20, Hard 20, Expert 19. E: 20 and 20. F3: 20 and 19. H (Hard): 20. C (no Nova Bomb, Expert): 16. Careless B (Expert): 0 |

**Golden plans saved** (`tools/studio-tests/golden_412fd10_w8l5.json`). The robot's own best Easy plan wins only 3 of 20 there. It is a thin plan of seven towers that was lucky on five rolls. On Easy, 95% of the robot's plans win, so this is the tool and not the level.

**Not tested:** audio by ear, a real mic, a Chromebook, a student. He did not say which difficulties he played after the sync, or whether he read on the mic.

---

## Test 252: the grown Rift Scan and Sheet script version 2, on a scratch copy (Studio e979713, December 29); prompts S-535 to S-537

No new sync to test: the Studio still ends at S-532. This is Claude's own test of new code before Mr. Scott runs it. [The 64 words and the plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md).

**Found while testing**
1. **(Rank 2, sure in the test, fixed before shipping) Eight words the mic often refused when read correctly:** yip, clump, gust, bland, rung, clank, gruff, tome. Replaced by nix, blimp, jest, pond, ping, yank, buff, hone.
2. **(Rank 2, very likely, fixed in the Sheet script) The Missed words tab would stop at its last row, about 1,000.** The old script asks for a row outside the tab there. Google Sheets answers that with an error, so the game would keep sending the same records and the Levels tab would fill with copies. Seen in a stand-in Sheet, not in the real one.
3. **(Rank 3, very likely, fixed in the Sheet script) Scores such as 5/6 can turn into dates** in the Scans tab, the way "true" turned into TRUE. They are now "5 of 6" in plain text cells.
4. **(Rank 3, sure, fixed in S-535) A doubtful read counted as right in the scan.** The levels ask a Sound check there. The scan now shows the three sound buttons for that word.

| Check | Result |
|---|---|
| Word rules: never used, only taught patterns, one reading, classroom-safe, choices sound different | 64 words, 0 flags |
| Logic (`s535.test.mts`): parts, stop rules, story 4, end scan, record, older saved parts | 85 of 85 |
| Browser (`s535.py`), four parts, end scan, teacher rows, sure and unsure mic answers | 69 of 69 at 1366 x 768 and at 1093 x 614 |
| Computer voices, right readings (384) | 321 pass, 8 unsure, 55 refused (84% pass; Blackout Hollow's new words got 83%) |
| Computer voices, wrong readings (512) | 479 refused, 8 unsure, 25 pass |
| Story 4 read aloud by four voices | 357 of 360 words right |
| Sheet script version 2 | 25 of 25; the old script fails the same checks |
| Edit files against the tested copy | equal, all 8 |

**Not tested:** the new clips (S-536 and S-537 record them), a real mic, the real Google Sheet, a Chromebook, a student. Computer voices say little about how a student will do.

**Still passes by mistake sometimes:** wig for wick, shrug for shrub, dob for dub, hax for hex, crook for croak, pubble for pebble. The checker is as lenient in the levels.

---

## Test 251: S-532 passes, and Heart of the Rift stage 6 passes with three small repairs (Studio e979713, December 29)

S-526 to S-529 and S-532 are in, and the published site has them. No rank 1 problem is open. Health does not change. [What the looks look like, good and bad](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-S529-looks.jpg).

**Ranked**
1. **(Rank 2, sure, seen in the game, fixed by S-533) A win can cut off the end of the story.** When the Heart is the last to fall, the "Rift Sealed!" card comes up after 1.5 seconds. The fall lasts 1.85 seconds, and the light in the pit goes out after that. In the real game with Claude's plan the Heart is the very last to fall on Hard (2 of 2) and Expert; on Normal two champions fall after it. S-533 lets the card wait up to 2.7 seconds, only for this boss. Our miss: Claude asked for a longer fall in S-529 and did not check it against the end card.
2. **(Rank 3, sure, fixed by S-534) The falling Heart has holes.** From the first moment a square hole beside its head shows the ground, and a gap opens in its chest. The opening crack is a thick black rod with round ends.
3. **(Rank 4, sure, fixed by S-534) The crack turns into two smooth bars** under two thirds and under one third of its health. They cover the painted, jagged crack.

**S-532, the soft computer voice**

| Check | Result |
|---|---|
| What changed | only `audio.ts`, `BUILD.md` and the log |
| `s532/stale_tap.py` (the file's version tag changes in the middle of play) | PASS: every tap plays the recording. It failed on a417283 |
| Live site, Skyport Docks, three quick first taps | three recordings, 0 computer voice |

**The code**

| Check | Result |
|---|---|
| Lint, build | pass |
| S-526, S-527 and S-528 against studio-code | the same, byte for byte |
| S-529, the whole change read | drawing only, all in `CanvasBattleEngine.ts`; no damage, range, timing, target or number moved |
| `s526_528.test.mts`; `s522_524.test.mts` with clips | 7 of 7; 11 of 11 |
| The built level against the Lab level its health was set on | 96 battles, 0 different |
| Older levels, saved plans on 95635ad and this build | 40 levels, 674 battles, 0 different |
| Tower ground, game against trace | 1,477 spots, 0 differ |

**Played in the browser**

| Check | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, placement, waves, rifts, the Heart (a, g, h) | 32 of 32 | 32 of 32 | 32 of 32 | 32 of 32 |
| Easy and Expert waves, Fortress, champion, calm motion, scout report, last Seal (e, f, p, m, r, c, s) | 27 of 27 | 27 of 27 | not run | not run |
| Words, story cards by tap and by mic, text sizes | 98 of 98 | not run again | not run | not run |

**The looks (S-529)**, new test `s529_looks.py`, normal and calm motion

| Check | Result |
|---|---|
| Photon Fortress | the lamp is dark after a shot and grows brighter, once; one ring a shot to the exact edge of the blast, 0.8 seconds |
| The ring on the pale road | stands out by 3.1 to 4.0 at 1366 x 768 and 2.6 to 4.3 at a Chromebook's real pixel count (goal 2.4) |
| The Heart | climbs out of the pit in about one second; heavy four-legged walk; the call is two thin lines, gone in 0.5 seconds; its crack widens slowly, once each time |
| Rift Champion | steady march; one soft shield shine at most every 0.75 seconds; falls in 0.7 seconds |
| The two rifts | before a wave they are the same picture; the open one is clearly brighter |
| Flashes, shaking screen | none |
| Drawing time | ten champions, the Heart and three Fortresses 0.6 ms a frame here (older ones 0.5); a full Wave 7 0.5 |

**Balance, the two runs still owed after the call fix of Test 246**

| Check | Result |
|---|---|
| Rule 3 (15 towers, each left out, at Hard 0.26) | passes, the same picture as before the fix; the largest drop is 6 points (Arc Lance), and no tower is a must-have |
| Test Plans | Intel cards plan wins Easy 8 of 8, Normal 8 of 8, Hard 0 of 8, as on the last levels |
| Plan A in the real game, no hero powers, no reading in waves | Easy 1 of 1, Normal 2 of 2, Hard 2 of 2, each with 20 of 20 on the Anchor; Expert 2 of 4 |

Expert is tight: the Heart falls in the last tenth of the road. In the Lab, with hero powers, plan A wins 112 of 120 (Test 246).

**Not tested:** audio by ear, a real mic, a Chromebook, a student.

---

## Test 250: the soft computer voice on a first tap, found and fixed by S-532 (Studio a417283, December 29)

Mr. Scott: on tap only words in several worlds, a quick tap on the first choice sometimes plays a soft computer voice, and a moment later the same choice plays Leda.

**Ranked**
1. **(Rank 2, sure, reproduced, fixed by S-532) A word plays in the computer voice when the browser's saved copy of the sound file is out of date.** The game asks for a small slice of the big sound file. The browser adds the version tag of its saved copy. If the server's tag is different, the server sends the whole file, the game counts that as a failed download, and the backup voice of S-464 says the word at once. That answer also clears the old copy, so the next tap plays Leda. The wait has nothing to do with it. From the code, a sound tile or a rule line in the same spot plays nothing, because those have no backup voice.

**Why it looks random:** every sync changes the tag. GitHub also gave two tags for the same words file on December 29 (6b3324ad and 6b3324b0, same size, three seconds apart), so it may happen with no sync.

| Check | Result |
|---|---|
| Every word and tap choice in `level1.ts` has a clip | 6,621 of 6,621 |
| Live site, 18 quick first taps (Skyport Docks 12, World 7 Level 1 6) | 0 computer voice |
| Local server that acts like GitHub, tag changed, old code | the next new choice is said by the computer voice, the same choice again plays the clip |
| Same test, no tag change | every tap plays the clip |
| Same test with S-532 on a scratch copy | every tap plays the clip, also on a second visit; lint and build pass |

**S-526 to S-529 are synced (Studio 58a433c) and not tested here.** Not tested: audio by ear, a Chromebook.

---

## Test 249: S-531 passes, and Mr. Scott's listening lists are clean (Studio a417283, December 29)

- **S-531 passes.** "sunk" is in: words3 has 35 clips, no older clip changed, and the game's speech checker hears it right. Only the two words3 files and the Studio's log changed. Lint and build pass. `s522_524.test.mts` with CLIPS=1: 12 of 12, so every word, choice, order and story word of Heart of the Rift has its sound.
- **His lists:** no wrong sound on the listening page. On the learning card page 28 lines OK, the eight story parts and two card lines among them, and the five vowel sounds OK. He did not mark glowed, picked or famous, so the late starts of Test 248 stay as they are. "photocopies" and "thy" were on the same page and are closed too.
- **Pages rebuilt:** the listening page shows only "sunk" under Changed only, because his list may be from before the sync. The learning card page has nothing left to check.

**No open problem in Batch A.** Not tested: a real mic, a Chromebook, a student.

---

## Test 248: the Rift Behemoth is in and Batch A passes; one clip, "sunk", is missing (Studio c9ece64, December 29)

One sync brought the new boss picture and S-522 to S-525. Lint and build pass. [What the Behemoth looks like in the game](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-behemoth.jpg).

**The picture (W8-L5-E): passes, no second try.** 512 x 512, 59 KB, white background, one crack, high head, a mane and horns no other creature has, and easy to tell from the Void Hulk at 64 pixels. `sprite_holes.py` finds three closed pale spots: two are the glowing crack and stay, one is white background between the legs. S-526 now clears that one and names the new file. S-526 to S-528 and S-530 are packed again on Studio c9ece64. Only the picture line, that one spot and a comment changed.

**Ranked**
1. **(Rank 3, sure) "sunk" has no clip.** AI Studio left it out after five tries that failed its check. Students meet it in story part 4 ("whole towns had sunk under the sea"). The whole part reads it aloud, but a tap on the word has no recording of its own. Fixed by S-531: the word is cut from story part 4, in the game's own voice, with no voice credits. The game's checker scores the cut 98 and hears the u of "sun".
2. **(Rank 4, sure) Three new clips start a little late:** glowed (0.29 seconds of quiet first), picked (0.24) and famous (0.23). Nothing is cut. Mr. Scott's ear decides whether it bothers him.

| Check | Result |
|---|---|
| Studio against studio-code S-522 to S-525 | equal in every code file; the eight BUILD.md lines are in |
| `s522_524.test.mts` with CLIPS=1 | 11 of 12; the one FAIL is "sunk" |
| Clips | words3 34 new, ui 10 new; no older clip changed; words and words2 closed at the right size |
| The game's speech checker | 34 of 34 word clips heard right; the ten story and card lines word for word, none missing or changed |
| Batch A in the browser, 12 parts, 1366 x 768 and 1093 x 614 | all pass |
| Batch B on a scratch copy with the new picture | 11 parts at both sizes and the boss again at 1366 x 650 and 1093 x 500: all pass |
| `s526_528.test.mts` | 7 of 7 |
| "sunk" added on a scratch copy | words3 34 to 35 clips, no FAIL line for it |
| Sound pages rebuilt | listening page (36 under Changed only), learning card page (opens on the ten new lines), mic test page: load and work at 1366 x 768 and 1093 x 614 |

The health runs and the full battles of [Test 246](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) were not run again, because no number changed. On a short Chromebook screen (1093 x 500) the "Wave cleared" message can cover the top of the mane for a moment.

Not tested: audio by ear, a real mic, a Chromebook, a student. The walk, the call and the fall are still plain stand-ins until S-529.

---

## Test 247: Mr. Scott won Blackout Hollow on Expert, Anchor 1 of 20 (played December 29; Lab on Studio 95635ad)

[His board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-winning-plan-expert.jpg). His words: "after a bunch of tries, here is my plan that won expert, i had to stack decay and the ice towers that drain health and block with gollum on full power."

The star colors give the upgrades: three Blizzard Totems and one Glacier Totem, a Chrono Tower with Decay Field and a second one at Level 1, a Quake Golem, four Nova Bombs (one at Level 3, three at Level 2), an Arc Spear, a Radar Tower and a Harpoon Gun. All four locks were full.

- **Expert is locked at 0.58 (Claude).** All four health numbers of Blackout Hollow are now final: 0.30 / 0.40 / 0.56 / 0.58.
- **The Lab agrees that it is a close plan.** All 14 spots are legal where the picture shows them. The picture does not show his buying order, so 200 orders were tried: the best win 15 of 40 with a 95% reader. Claude's plan A wins 38 of 40.

| His board in the Lab, Expert 0.58 (the best order of each of four sets) | Wins of 40 |
|---|---|
| As he built it | 7, 5, 15, 15 |
| Without the four Frost Totems | 0, 0, 0, 0 |
| Without the Golem | 0, 1, 0, 0 |
| Without the four Nova Bombs | 0, 0, 0, 0 |
| Without the two Chrono Towers | 17, 7, 8, 9 |

- **What did the work:** the Frost Totems and the Golem held the creatures in place, and the Nova Bombs did about 80 to 85% of the harm. The drain itself is small: the Totems 1 to 6%, the Chrono Towers 5 to 10%. The Frost Totems already slow the same stretch, so the Chrono Towers added little here.
- **The game's own report, taken after the three bonus waves he played on past the win (his screen, same day; the counts cover the whole battle, and the list goes on below the picture):** Chrono Tower 345 slowed, Frost Totem 335 slowed, Nova Bomb 232 kills, Stone Golem 71 stopped, Phase Sniper 9 kills, Arc Lance 6 kills. Got past: 4 Null Swarm, 3 Gloom Moths, 3 Hornet Drones, 1 Prism Drake. It agrees with the Lab that the Novas did nearly all the killing. The two slow counts are about the same, which fits both towers covering the same creatures; a count does not say how much each one slowed them. The Phase Sniper is not on the board picture because he added it for the bonus waves (Mr. Scott). The board picture is from before Bonus 1, so it is the board that won, and the Lab runs above used it.
- **Nothing got past him in the bonus waves.** What got past costs 4 + 6 + 6 + 3 = 19 on the Anchor, exactly the 19 he had lost before Bonus 1. So the stronger board held three harder waves with 1 left on the Anchor.
- **Two ways to win Expert now:** plan A leans on Teslas and a Chrono Tower, his on cold, a Golem and Novas. Both need Nova Bombs, as the brief says.
- **The same stack does not hold Heart of the Rift.** On Expert there it wins 0 of 40 in all 120 orders tried, and cold towers with two Golems and nothing else win 0 of 40. Nothing to change before Batch B.

Limits: spots are read off a picture, his order is not known, and the Lab does not know how he used hero powers. Tools: `tools/power-plan/step9w8l4/his_expert/` (`board.mts`, `his_plan_expert.json`, `results.txt`).

---

## Test 246: the last level's code and prompts are written and tested; a Seal screen problem found (Studio 95635ad, December 29)

Stage 2 of Heart of the Rift (W8-L5). Everything ran on a scratch copy of the Studio; nothing is in the game yet. [Pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-preview.jpg), [prompts S-522 to S-530](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md) section 1c. The sync 95635ad holds Mr. Scott's last two pictures (Rift Champion and the Heart): 512 x 512, 38 and 45 KB, both match the art list.

**Ranked**
1. **(Rank 2, sure, fixed by S-524) A long Rift Seal hides its first sentences while a student reads aloud.** The student taps "Read it aloud" at the bottom of the page, so the page is scrolled down, and the lit sentence is off the top of the screen. Last Seal, long, at 1366 x 768: 4 of 12 sentences hidden. Normal length on a zoomed Chromebook (1093 x 614): 2 of 8. In the game today only the long setting has it: World 7, 3 of 12 sentences hidden at 1366 x 768. At normal length the World 3, 6 and 7 Seals are fine, also at 1093 x 614. After the fix every sentence and the Next button show at every size tried, on the World 3, 7 and 8 Seals.
2. **(Rank 3, sure, ours, fixed) The balance runs sent the Heart's helpers out of the wrong place.** Claude's stage 1 Lab patch used the east rift and the pit; the design and the card say the west rift and the east rift. Built the right way and measured again: health does not change (table below).
3. **(Rank 4, sure, ours, fixed) "It reaches the whole map" was wrong for the Photon Fortress.** Its reach is 780 pixels. From a spot near the middle it covers the whole road; from a corner it does not. The card is right as written. The balance was run with the real reach.
4. **(Rank 4, open, not from this work) Saved golden battles of Keeper Throne (3), Overlord Spire (5) and The Leviathan Deep (1) no longer match.** The untouched Studio gives the same answers, so an older change moved them. Look for the cause in a quiet session.

| Check | Result |
|---|---|
| Lint, build, edit files against the tested files | pass, all eight folders |
| `s522_524.test.mts`, `s526_528.test.mts` | 11 of 11, 7 of 7 |
| Story card, words and rule cards in the browser, 1366 x 768 and 1093 x 614 | all pass (90 checks a size) |
| Tower, champion, Heart, map, waves, rifts, reports, Seal, both sizes (badges also at 1366 x 650 and 1093 x 500) | all pass |
| Built level against the Lab level | 80 battles, 0 different |
| Tower ground, game against trace | 1,477 spots, 0 differ |
| **The real game in the browser, plan A** | Easy 1 of 1, Normal 2 of 2, Hard 2 of 2, Anchor 20 of 20 each time |
| Robot voices on the eight story parts | 48 of 48 right readings pass; 24 of 24 wrong words are marked |
| words3 (the third sound file) with a stand-in | 10 of 10 |
| Older levels | words, waves, orders, Seals and five test battles the same |

**Balance with the call fixed**

| | Health | Result | Band |
|---|---|---|---|
| Easy | 0.22 | careless plan B 112 of 120; robot 95.2% | as decided in stage 1b |
| Normal | 0.32 | robot 67.1% | 60 to 70 |
| Hard | 0.42 | plans A, E, F3 and X each 118 of 120 with an 80% reader; headroom 1.53, 1.51, 1.51 (A, E, F3) | 37 of 40; 1.35 to 1.55 |
| Expert | 0.45 | plan A 112 of 120, F3 112, E 111, C 82, X 81 | best plan 36 to 38 of 40 |
| Walls | Expert | 68 of 68 lose; top trap 20% | limit 35% |

**Does the Heart feel big enough on Normal?** With a very good plan it lives about 20 seconds and falls a quarter of the way down. Claude tried 1.5 times its health: the good plans still win every time, and the robot drops from 67% to 46%. So for an average player the Heart already decides the battle. Its health stays. If it feels small to Mr. Scott, that is his plan being strong.

**Not tested:** Claude's code in AI Studio's hands, any new clip by ear, a real mic, a Chromebook, a student. Rule 3 and the Test Plans were not run again after the call fix (stage 6 runs them). The looks of S-529 do not exist yet.

---

## Test 245: the Heart of the Rift map is painted and traced; health set on it (Studio c1281ae, December 28)

The sync holds two pictures and two log lines, no code. Stage 1b of W8-L5. Everything is in the [brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md), section 1b.

| Check | Result |
|---|---|
| Lint, build | pass |
| What changed since eabd3b4 | the map, the Photon Fortress picture, AI Studio's log. Nothing is wired in, as planned |
| The painting against the sketch | follows it; every road leg within about 20 px. No redo |
| Traced ground | 1,477 tower spots, none on the road, the pit, the rifts, crystals, lamp or crates ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-traced.jpg)) |
| Photon Fortress picture | passes its art list check |
| Health | Easy 0.22, Normal 0.32, Hard 0.42, Expert 0.45 |
| Ground-hold, Rule 3, Test Plans | pass |

**Found and fixed on our side:** two wide open cracks in the painting (not on the sketch) take no tower. One line of the Rift Seal said no light could reach the bottom of the pit, and the painted pit has a light in it: it now says "no rope".

**To watch at the play check (sure of the numbers, not of the feel):** on Normal a very good plan drops the Heart after 17 seconds, a fifth of the way down the road. If the last boss feels small on Normal, more health for the Heart is the first thing to try.

**Not tested:** the map in a browser (it is in no level yet), audio, the mic, a Chromebook.

---

## Test 244: S-521 and S-520 pass; Blackout Hollow (W8-L4) is closed (Studio eabd3b4, December 28)

Mr. Scott closed the level. He has not finished Expert and will come back if there is a problem. No rank 1 or 2 problem is open.

| Check | Result |
|---|---|
| Lint, build | pass |
| S-521 against the tested copy | the whole `src` folder is the same, byte for byte |
| Passage tests at 1366 x 768, all eight parts | pass (19, 19, 19, 5, 13, 8, 34 and 13) |
| Passage tests at 1093 x 614, parts again and again2 | 34 of 34, 13 of 13 |
| S-520, `clip_scan.py` against 7ab8eef | only photocopies changed; words2 has 1705 clips, 19.09 of 20 MB |
| photocopies on the speech checker, from the synced file | f 100 (60 before), word 97 |
| The published site | has the new photocopies clip |

**Decided (Mr. Scott):** the slow tip on the Gloom Moth card stays where it is. Do not raise it again.

**Open, not holding the level:** his Expert result (health 0.58, not confirmed by play; the Lab's best plan wins 38 of 40 with a 95% reader); photocopies and `syl:thy` by his ear; a read of one passage on the real mic.

---

## Test 243: Mr. Scott won Blackout Hollow on Hard, Anchor 20 of 20 (Studio 7ab8eef, December 28)

[His board](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-winning-plan-hard.jpg): three Nova Bombs, two Chrono Towers, four Harpoon Guns, a Radar Tower and what looks like one Tesla Spire. His words: "it was the chrono towers that i was not using, those made all the difference."

- **Hard is locked at 0.56 (Claude). S-509 is cancelled.** The five losses came from no slowing. Test 242's first guess (too few Nova Bombs) was wrong.
- **Does Hard hinge on one tower?** His rule of Nov 30 says Hard should not. Checked in the Lab: the 12-tower plan with the Chrono Tower swapped for one other slow tower, best of 15 spots.

| Slow tower in place of the Chrono Tower | Wins on Hard, 80% reader |
|---|---|
| Frost Totem (80 crystals), same spot | **38 of 40** |
| Two Frost Totems | 37 of 40 |
| Gravity Snare | 10 of 40 |
| Cryo Cannon | 0 of 40 |
| None | 0 of 40 |

- **The rule holds.** The level needs a tower that slows everything in a ring, and two towers do that. This answers the open question in the brief.
- **(Rank 4, his choice) The hint is there but late.** The Gloom Moth card says "A tower that slows the swarm gives the blast time to load" in its fourth sentence, and the Tomb Swarm card says "Slow them down, then blast them." He decided on Nov 30: no hint button and no loss hints. Claude makes no change unless he asks to move the slow line to the front of the Gloom Moth card.

Tool: `tools/power-plan/step9w8l4/short/swap.mts`. Left before closing: Expert, S-521, S-520.

---

## Test 242: Mr. Scott lost Blackout Hollow on Hard about five times, each time in the last wave (Studio 7ab8eef, December 28)

He asked for the plan that wins. [The plan, drawn on the map with a shopping list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-hard-plan.jpg): 12 towers in one fixed order, cut down from the Lab's 27.

**Ranked**
1. **(Rank 2, open) An experienced player loses Hard in the last wave.** Hard is not locked. His board is not known yet, so the cause is a guess: too few or no Nova Bombs. This plan without its Novas loses almost all of its Anchor in the last waves (28 of 40, and 8 of 20 left on the Anchor, against 39 of 40 and 19).
2. **S-509 (Hard 0.56 to 0.54) is not the answer by itself.** With this plan it moves a 70% reader from 75 to 76 of 80 and a 60% reader from 53 to 58. If he loses with the plan on the picture, Claude looks for a bigger change (health, or a clearer hint for the Nova Bomb and the Chrono Tower).

| The 12-tower plan on Hard 0.56 | Wins |
|---|---|
| **The real game in the browser,** four battles, no hero powers, no reading during waves | **4 of 4, Anchor 20 of 20 each time** |
| Lab, readers at 90%, 80%, 70% and 60% | 40, 39, 37 and 26 of 40 |
| Lab, 80% reader, tap answers only | 39 of 40 |
| Lab, no hero powers; buying only between waves | 39 and 39 of 40 |
| Lab, every tower a little off its spot, six tries | 39 or 40 of 40 |
| Lab, two Novas; one Nova; no Nova | 39; 37 or 38; 28 of 40 |
| Lab, no Chrono Tower | 0 of 40 |
| The real game with no Nova (a few upgrades missing) | 3 of 4 with 10 left on the Anchor; every loss is in the last wave |

Tools: `tools/power-plan/step9w8l4/short/` ([README](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/power-plan/step9w8l4/short/README.md)).

---

## Test 241: Mr. Scott clicked past a second or third read by accident (Studio 7ab8eef, December 28); prompt S-521

Found in his play of Blackout Hollow: twice he clicked past the second or third read of a passage without meaning to.

**Ranked**
1. **(Rank 2, seen in play, fixed by S-521) A read can be skipped by accident.** The repeated reads are the lesson of this level. What the code shows (Claude did not see his clicks): the same text came back with only 11-point print ("read 2 of 3"), the button had the same name as before, and it sat where the word buttons had been. In Tap mode one leftover tap on Done took the passage away. After a mic read the passage stayed up over "Next word", which can look like a read that is still waiting.

**S-521** ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/S-521-read-again.png)): a gold "Read it again" card with the passage put away, "Start read 2", three steps with check marks, new button names on reads 2 and 3, a 0.9 second wait on each new big button, and a line that says whether the passage comes back. The words "Read it again", "Second read" and "Third read" and their clips were already in the game, so no voice time is used.

| Check on a scratch copy | Result |
|---|---|
| Type check, build, edit files against the tested files | pass |
| New test, parts again and again2, 1366 x 768 and 1093 x 614 | 34 of 34 and 13 of 13 at each size |
| Quick taps and keys as a card shows (up to 19 taps and 57 keys) | nothing starts, nothing is skipped |
| A double tap on Start; extra taps after the last sentence | the passage stays; the result stays |
| Older parts tap, tap2, mic, mic2 | 19, 5, 13 and 8, all pass |
| 1093 x 500, largest text, Spanish on | tap buttons all on the screen (cut off before); the mic button is cut by 6 of 44 pixels, still easy to read and tap |

Not tested: a real mic, a Chromebook, a student.

---

## Test 240: S-518 and S-519 pass; his listening lists; prompt S-520 (Studio 7ab8eef, December 28)

Both prompts are in, and the published site has them. Mr. Scott's lists: all 18 learning card lines and passages are OK, the five vowel sounds are OK, and one of the 74 clips is wrong ("photocopies"). His play on Hard and Expert is still going, so **Blackout Hollow is not closed yet**. Limits: no audio by ear, no real mic, no Chromebook, no student.

**Ranked**
1. **(Rank 3, sure, fixed by S-520) "photocopies" lost its first sound.** The clip starts on the o. The speech checker hears a p (100) more than an f (60). It matters because this word is there to teach ph. S-520 joins "photo" from the photocopy clip to its own "copies" in the silence before the k; the f then scores 100. No voice credits.
2. **(His play decides) Hard and Expert.** Health stays 0.30 / 0.40 / 0.56 / 0.58. S-509 (Hard 0.54) stays on hold.
3. **(Rank 4, known) In a small window the calm ring is a little thin:** 2.1 for the plain bomb at 1093 x 614; the goal is 2.4. At 1366 x 768 every ring on the road passes. A real Chromebook at 125% draws as many pixels as the bigger one, so no change.

**Closed by his ear:** the two fast passages ("A scout sent a plan", "The camp trucks run") are OK (Test 239, problem 5).

| Check | Result |
|---|---|
| Lint, build | pass |
| S-518 against studio-code | the whole `src` folder is the same, byte for byte |
| `s508_looks.py` part n (S518=1) | 20 of 20 at 1366 x 768 and 1093 x 614; the ball goes from dark to bright once, and holds still in calm motion |
| `s508_looks.py` part g | 1366 x 768 passes (road 2.5 to 3.9); 1093 x 614 reads 2.1 on one ring, as in Test 239 |
| `w8l4_world_play.py` a, m, n, r at 1366 x 768 | 17, 5, 7 and 1, all pass |
| S-519, `clip_scan.py` against a7ee3c8 | one new clip (`syl:thy`), no older clip changed; words2 has 1705 clips, 19.07 of 20 MB |
| `s500_502.test.mts`; `s505_507.test.mts` | 16 of 17 (the clip line now passes; the "older levels" line still can not run cleanly, see Test 239); 8 of 8 |
| Golden plans | saved: `golden_7ab8eef_w8l4`, 8 robot plans and 7 smart plans; the Hydra Pools set replays with 0 moved |
| S-520 on a scratch copy | only photocopies changes; 1705 clips; no FAIL line for it |

**Pages rebuilt:** the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) (Changed only now shows `syl:thy`, and photocopies once S-520 is synced) and the [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) (nothing needs a check).

**A trap for the next tester:** build into the normal `dist` folder. With `--outDir` the pictures are not copied, every tower is a plain circle, and the looks tests fail for no reason.

---

## Test 239: Blackout Hollow stage 4 and stage 6 (Studio a7ee3c8, December 28); prompts S-518 and S-519

S-505 to S-508 are synced and pass. Health does not change. No rank 1 or 2 problem is open. His sound-alike list ("all sounds pass") closes the tagged rows on the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html). Limits: no audio by ear, no real mic, no Chromebook, no student.

**Ranked**
1. **(Rank 3, sure, fixed by S-518) A student can not see the Nova Bomb load.** S-508 asked for a core that grows brighter over the six seconds. It does, by almost nothing: the painted ball is bright all the time (brightness 95 right after a shot, 102 when loaded, out of 255). S-518 puts a dark shade on the ball after a shot and lifts it: 55, 83, 130.
2. **(Rank 3, sure, fixed by S-518) In calm motion the blast ring is too thin on the pale road.** It stands out by 1.8 to 2.3; the goal is 2.4. With S-518 it is 2.5 to 3.1 at 1366 x 768. In the smaller test window one version still reads 2.1; a real Chromebook at 125% draws as many pixels as the bigger one.
3. **(Rank 3, sure, fixed by S-519) One clip is missing: `syl:thy`,** the last tile of telepathy. The computer's own voice says it until then. S-519 cuts it from the game's own telepathy clip; no voice credits.
4. **(Rank 3, his play decides) Hard asks for a real plan.** The robot wins 0.5% of its Hard plans (2.5% at stage 1b) and a student who only follows the Intel cards wins 0 of 8. The best plan wins 40 of 40 with an 80% reader and its headroom is 1.42, inside the rule (1.35 to 1.55). Hard stays 0.56. S-509 (Hard 0.54) stays on hold.
5. **(Rank 4, his ear decides) Two passages are read fast:** "A scout sent a plan" (about 190 words a minute) and "The camp trucks run" (about 180). The other six are 159 to 173. The question is whether a student can follow along.
6. **(Rank 4) One old pair is still open:** fradmulesh and fradnulesh (World 6 and 7 list). It waits for a later voice sitting, with other choices.

**The code**

| Check | Result |
|---|---|
| Lint, build | pass |
| S-505, S-506, S-507 against studio-code | the same, byte for byte |
| S-508, the whole change read | drawing only, all in `CanvasBattleEngine.ts`; no damage, range, timing, target or number moved |
| `s505_507.test.mts`; `s500_502.test.mts` | 8 of 8; 15 of 17. One miss is `syl:thy`. The other is the "older levels" line, which can not run cleanly after S-511 to S-517 changed older words on purpose; the byte check and the replays below cover it |
| `word_gate.mts` | every game word passes both limits (1,979 words) |
| Older levels, saved plans on dc02442 and this build | 39 levels, 1,288 battles, 0 different |
| The built level against the Lab copy its health was set on | 64 battles, 0 different |
| Tower ground, the game against the traced map | 849 spots, 0 differ |

**Played in the browser**

| Check | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, placement, waves (a, e) | 19 of 19 | 19 of 19 | 19 of 19 | 19 of 19 |
| Nova Bomb, moth, drake, calm motion (m, n, r) | 13 of 13 | 13 of 13 | not run | not run |
| Scout report and Intel cards (c) | 6 of 6 | 6 of 6 | not run | not run |
| Words: cards, passage by tap, passage by mic | 38, 24 and 21, all pass | 40, 24 and 21, all pass (with clips) | not run | not run |

**The looks (S-508)**, `s508_looks.py`

| Check | Result |
|---|---|
| Shell and ring, three versions, normal and calm | one ring a shot to the exact edge of the blast, 0.7 seconds, no flash, no shake |
| A jam | one thin yellow line from the moth, gone in 0.3 seconds, no flash |
| Gloom Moth, Prism Drake: walk and fall | 14 of 14: no flash, no burst; falls take 0.5 and 0.6 seconds; ten moths do not step together |
| Drawing time | 0.7 ms a frame here for 16 new creatures and three Nova Bombs (older ones 0.5); a full Wave 7 takes 0.6 |

**Balance on the built level**

| Check | Result |
|---|---|
| Expert, 95% reader, 40 battles | A 38, E 36, C (no Nova Bomb) 0, careless B 0 |
| Hard, 80% reader, 40 battles | A 40, the Hard plan 39, E 40, C 32 |
| Normal, 40 battles | A 40, floor only 40, rim only 40 |
| Easy, careless plan B, 40 battles | 35 |
| Hard headroom | A 1.42, E 1.35, the Hard plan 1.33 |
| Ground-hold check | passes: all 38 walls lose, plan A 8 of 8, top tower Nova Bomb 41% |
| Robot, floor alarm only | Easy 94.0% (4 seeds; random plans 93.5%), Normal 62.2% (8), Hard 0.5% (8) |
| Intel cards plan, best build order, 8 battles | Normal 7, Hard 0, Expert 0 |
| Test Plan alarms | no tower is too strong and none is required; 14 unused towers (Archer, Spike Pit, Rail Turret, Acid Sprayer, Flak Cannon, Laser Turret, Poison Fog, Prism Tower, Shock Trap, Drone Bay, Missile Silo, Orbital Laser, Ion Beam, Starfall Array). Claude's smart plans do use seven of them |

**Stage 4, the sounds**

| Check | Result |
|---|---|
| New clips since b586a85 | 115 words and parts, 12 in the ui file; no older clip changed |
| The game's own speech checker | 109 of 109 word clips heard right; all 8 passages and 4 card lines heard word for word |
| Too long, or extra talking | none |
| `docs/word-ipa.json` | the 27 choices S-516 recorded are added, so the clip check stops naming them |

**Pages rebuilt**, each checked in a browser at both sizes, no console errors:
- [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html): Changed only shows the 74 Blackout Hollow clips he has not heard. The made-up words he just passed are not on it.
- [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html): opens on 12 lines, the eight passages first among them, with the three read lines and "Read it again".
- [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html): Blackout Hollow is on top. Nine saved robot readings gave the right answer, 9 of 9 at each size.
- [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html): the gold tags are gone.

**S-518 on a scratch copy:** type check and build pass; looks 20 of 20 at both sizes, creatures 12 of 12; parts m, n and r 13 of 13. **S-519 on a scratch copy:** `syl:thy` is on no FAIL line, and as the end of "sympathy" its two sounds score 100 and 98.

**Mr. Scott checks by hand:** S-518 and S-519, the 74 clips, the 12 lines, then his play ([his list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md)).

**New tools:** `tools/studio-tests/w8l4/s508_looks.py`, `s518_patch.py`, `cardwords.mts`; `tools/power-plan/step9w8l4/intel_built.mts`; raw numbers in `results/stage6/`.

---

## Test 238: S-510, S-511, S-515 and S-517 are in and match the tested code (Studio dc02442, December 28)

Checked while Mr. Scott runs Batch B. Changed since b586a85 in the code: `sealReading.ts`, `RiftSealScreen.tsx`, `RiftScanScreen.tsx`, `level1.ts`. No other code file.

| Prompt | Check | Result |
|---|---|---|
| S-510 | The three files equal the tested files, byte for byte | pass |
| S-510 | Rift Scan story in the browser, `s510_scan_play.py`, 1366 x 768 and 1093 x 614 | 8 of 8 at each size |
| S-510 | Rift Seal in the browser, `s298_s299.py` | 298 of 298 at 1366 x 768 and at 1093 x 614 |
| S-511, S-515, S-517 | `level1.ts` equals b586a85 with the three edit files applied, byte for byte | pass |
| S-515 | World 5 lists in the built data | 14, 18, 20 and 17 made-up words in Levels 1 to 4, 17 on the boss; every one tap only; every word and choice has a clip |
| S-517 | Every wrong choice of every made-up word in Worlds 6 to 8 has a clip | pass |
| All | Lint, build, the five decision lines in BUILD.md | pass |

**Open**
1. **(Rank 3) Not played: World 5 with the mic on.** The data says every made-up word is tap only, and Worlds 6 to 8 use the same switch. Mr. Scott's look: play Cinder Gate with the mic on; a made-up word must show tap choices and no mic.
2. **(His ear) The new choices.** The [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html) is rebuilt on this build: 213 words. A gold "new" tag marks the 23 rows with changed choices, gly and sny, and the 12 Blackout Hollow rows; "New only" shows just those.
3. Still open from before: mistivun and fridmulesh (Test 237), `syl:thy` (Test 235), praif and glooch (Test 229), the r-vowel weakness on World 5 real words (Test 232).

**Not tested:** a real mic, by ear, a Chromebook. The listening page, mic test page and learning card page are not rebuilt yet (stage 4, next session).

---

## Test 237: S-516 is in, 29 of 31 clips; S-517 changed to fit (Studio 5dd4ae0, December 28)

1. **(Pass) 29 of 31 keys are in words2, each once:** gly and sny (new takes, old keys gone from the first sound file) and 27 of the 29 new choices.
2. **(Rank 3, open) mistivun and fridmulesh failed after 5 tries.** S-517 no longer waits for them: mostivun gets dostivun and keeps mastivun for now; fradmulesh keeps both old choices. So 2 of his 49 pairs stay open (mostivun and mastivun, fradmulesh and fradnulesh). Next: new spellings to say for the voice, or other choices, in a later voice sitting.
3. **words2 is at 19.07 of 20 MB.** Start words3 before any more word clips beyond a handful.
4. The clip check names the 29 new keys as "extra key not in docs/word-ipa.json": the Studio's own list has not been told about them. Harmless; clear it when the word lists are brought in line.

**S-517 after the change:** 29 choices in 23 words; the edit file gives exactly the tested file on 5dd4ae0; lint and build pass; every choice of every made-up word has a clip.

Not tested: by ear by Claude.

---

## Test 236: S-504 is in, all 60 clips (Studio ff25af9, December 28)

Quick check while S-516 runs. Only the two sound files, their manifests and the Studio log changed.

1. **(Pass) All 48 word clips are in words2** (14 tap choices, 34 card words), each once.
2. **(Pass) All 12 clips are in the ui file:** the eight passages and the four card lines.
3. **(Still open) `syl:thy`**, from Test 235. The clip check names nothing else as missing.
4. **words2 is at 18.73 of 20 MB.** S-516 fits (about 19.1 MB after it).

Not tested: by ear by Claude; the stage 4 pages are not rebuilt yet.

---

## Test 235: S-503 is in, 38 of 39 clips (Studio 13f603f, December 28)

Quick check while S-504 runs. Only the words2 sound file, its manifest and the Studio log changed.

1. **(Pass) 38 of the 39 keys are in words2, each once.** All 20 real words, all 12 made-up words, 6 of 7 word parts. Mr. Scott heard no problem in them.
2. **(Rank 3, open) `syl:thy` is missing.** It is the last part of telepathy. The prompt let AI Studio leave a part out after 5 tries. Until it is in, that one part is silent when telepathy is broken into parts. Fix: Claude gives the cut points from the new telepathy clip and a small prompt adds the key.
3. **(Watch) The words2 sound file is 18.27 MB of its 20 MB limit.** S-504 adds about 0.54 MB and S-516 about 0.35 MB, which ends near 19.2 MB. A third sound file (words3) must be started before the last level's words.

Not tested: by ear by Claude; a browser play. Full stage 4 comes after S-504.

---

## Test 234: his bad-sound list; new wrong choices for Worlds 6 and 7 (Studio b586a85, December 28); prompts S-516 and S-517, S-515 updated

Mr. Scott sent his list again from the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html) with the Bad sound marks: the same 49 pairs, 176 rows clear, 10 bad sounds. He also heard no problem in the Blackout Hollow clips that are in.

**Ranked**
1. **(Rank 2, his ear, S-516 and S-517) Worlds 6 and 7: 31 wrong choices sound like the right word.** S-517 swaps each for a choice with a far-off vowel in the loud beat or a new first consonant (table in [studio-code/S-517](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-517)). 29 need a clip; blubble and chib have one. His list shows short vowels are easy to mix up in these recordings (fatsheg and fitsheg, chatchen and chetchen), so the new clips must be checked by ear before the level is called fixed.
2. **(Rank 2, his ear, S-515 and S-516) Ten bad sounds.** Eight are World 5 choices or words: thurch, tharth (twice), theeth, turch, and the three shairt sounds. S-515 now also removes thorch, thorth, thoarth and turch, which costs no voice time; shairt was going already. gly and sny get new takes in S-516.
3. **S-515 now:** 69 World 5 made-up words stay, all tap only; 20 are removed.

**Checks:** S-515 (5 blocks) and S-517 (14 blocks) each give exactly the tested file on b586a85; lint and build pass on both. They touch different lines, so either order works. No new choice is a real word, a blocked word or already a word of the game.

**Not tested:** by ear (the clips do not exist yet); a browser play.

---

## Test 233: Mr. Scott's sound-alike list; S-515 is the World 5 fix (Studio b586a85, December 28)

**Decided (Mr. Scott, Dec 28): from World 5 on, made-up words are tap only.** S-515 is the fix; S-512 to S-514 are cancelled.

He listened to every made-up word of Worlds 5 to 7 and W8-L1 to L3 on the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html): **49 pairs sound alike, 174 rows clear.** Rows he left with no mark had a bad sound (an extra d at the end, or cut off). The page could not name those rows, so it now has a Bad sound button and Copy my list names every row with no mark. His marks are still on his computer.

**Ranked**
1. **(Rank 2, his ear, fixed by S-515) World 5: 18 pairs in 15 words** (crart, prorl, grort, drarf, frerf, crurch, sherl, shoarl, troarsh, slare, cheerf, glairl, thairt, pleerb, crairch). All but slare were already on the hard-to-say list. S-515 now removes them with shairt: 73 made-up words stay, all tap only. No new clips.
2. **(Rank 2, his ear, open) Worlds 6 and 7: 31 pairs in 23 words.** Seven words have both choices alike (natfop, dopshob, leddond, chetchen, fitsheg, mostivun, plomperist). The pattern: a consonant changed inside a cluster or between two beats (b and d, p and f, sh and ch, m and n, p and t) and short a against short o. Each needs a new wrong choice and a new clip. World 8 Levels 1 to 3: none.
3. **(Rank 2, open, needs his list) Bad sounds.** About ten rows. Each needs a new take.
4. **The machine check was a fair guide and no more:** it tagged 78 choices; he marked 49 pairs, and about half of his were tagged. It missed most consonant pairs he could not hear (bibdig, natpop, dopchob, chetjen).

**New rule for tap choices of made-up words** ([DESIGN 42](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md)): change the vowel of the loud beat to one far from it (short i against short u or o, never short a against short o), or change the first consonant of the word. Never a consonant inside a cluster, and never an r-vowel for another r-vowel when r or l follows.

**Next:** his Copy my list with the bad sounds. Then one voice prompt (new choices and new takes together) and one data prompt.

**Checks:** S-515 edit file gives exactly the tested file (5 blocks: 73 flagged, 16 removed, the boss list); lint and build pass. The page at 1366 x 768 and 1093 x 614: old marks kept, Bad sound and the new list work, no error.

**Not tested:** a browser play of World 5 with S-515 in; by ear.

---

## Test 232: World 5, the simple fix: made-up words tap only (Studio b586a85, December 28); prompt S-515

Mr. Scott: "it might be an easier fix just to remove the speak option on World 5 for the made-up words."

**Ranked**
1. **(Rank 1, sure, fixed by S-515) The mic cannot tell the r-vowels of World 5 made-up words apart.** Claude sent the game's own clip of each wrong choice to the speech checker with the right word as the reference. For 48 of the 89 words it accepted the wrong choice ("lurm" as larm, "plar" as plore, "sheert" as shairt). This is the cause of the mumbled readings he saw accepted. A tap between ar, or and ur is a real check; the mic was not.
2. **(Rank 2, open) The same weakness likely reaches the real words of World 5** (part and port, far and fur). Not tested. It needs right and wrong readings by the computer voices, and maybe a stricter r-vowel rule.
3. **(Rank 3, his ear decides) Whether a person can hear the World 5 choices apart.** World 5 is now on the [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html) (232 words in Worlds 5 to 8; 77 choices tagged check first).

**Claude's pick: S-515 over S-512 to S-514.** No voice time, no balance change, one file, and it matches Worlds 6 to 8. It also fixes the mumble problem for made-up words, which removing words did not. S-512 to S-514 are on hold. The 24 real words can still be added later as extra words if he wants them; S-514 would need to be rebuilt on top of S-515.

**Checks:** S-515 edit file gives exactly the tested file (4 blocks, 88 words flagged, shairt removed); lint and build pass. The sound-alike page with World 5: 232 rows at 1366 x 768 and 1093 x 614, clips play, marks and Copy my list work.

**Not tested:** a browser play of World 5 with S-515 in (the flag is the one Worlds 6 to 8 use), a real mic, by ear.

---

## Test 231: tap choices that sound too much like the right word, Worlds 6 to 8 (Studio b586a85, December 28)

Mr. Scott: on fitsheg he could not tell which of two choices was right, and leddond was hard. Every made-up word of Worlds 6 to 8 is tap only, so the clips are the whole test. Claude cut the game's own clip of each of the 144 words and of its two wrong choices and sent all three to the speech checker with the right word as the reference (420 clips; the 12 Blackout Hollow words have no clips yet). Files: `tools/robot-voice-test/2026-12-28-choice-clips/`.

**The check found both of his words:** the checker hears "fitseg" as fitsheg and "legdond" as leddond.

**Ranked**
1. **(Rank 2, likely, his ear decides) Ten words have a wrong choice that differs by a sound nobody can hear in that spot.** leddond and legdond; fitsheg and fitseg; fliad and fliab; griom and grom; druen and dren; clugs and clug; chibbed and chibid; precraim and recraim; inshog and unshog; inzump and unzump.
2. **(Rank 3, possible) Five words have a wrong-choice clip that scores as high as the right word's own clip,** so the wrong clip may have been recorded with the right vowel: temfrop and tamfrop; trilstot and tralstot; blapful and blopful; fradmulesh and fredmulesh; plirimp and plarimp.
3. **(Rank 4, weak) Ten more vowel pairs are accepted by the checker** (vumfom and vimfom, jundig and jondig, natfop and notfop, vidramp and vodramp, blibble and blobble, smible and smoble, snindrid and snondrid, minplim and monplim, clugs and clogs, blapping and blopping). The checker is known to be easy on short vowels, so a person will likely hear these apart.
4. **(Note) The checker refuses the game's own clip of prufeg, glachab, lichib, smible and precraim.** These were on the Test 229 list of spellings the checker reads another way; the words are tap only, so no student meets it.

**Next (changed Dec 28, Mr. Scott):** saying the words is no longer the question, since students only hear and tap them. He listens to all 144 words and their choices on the new [sound-alike page](https://jimmaoscott-lang.github.io/rift-runners/sound-alike-check.html) (`tools/sound-alike-check/`; tested in headless Chrome at 1366 x 768 and 1093 x 614: 144 rows, clips play, marks and Copy my list work) and marks the pairs he cannot tell apart. Claude then writes new wrong choices (a clear vowel change in the stressed part, never a consonant inside a cluster) for the ones he cannot tell apart. New choices need new clips.

**Not tested:** by ear. A machine score is a hint about what a person hears, no more.

---

## Test 230: World 5 made-up words are too hard to say (Mr. Scott's play, December 27, night); prompts S-512, S-513 and S-514

Mr. Scott played World 5 on the mic. His words: the made-up words "are just too damn hard for a human to say", and "some of them took anything, even just mumbled nonsense, as ok." Studio b586a85, unchanged. No Sheet row is in this repo.

**Ranked**
1. **(Rank 1, sure, fixed by S-512) 65 of World 5's 89 made-up words are too hard to say.** Claude's rule found 46: an r on both sides of the r-vowel (crurch, grort), an l after it (prorl), a th at the end (thorth), or a consonant pair at both ends (blorsh). Mr. Scott agreed with all 46 and named 19 more by ear; one of them, shairt, sounds rude when said fast. The cause is Claude's: the word checks asked if a made-up word was decodable and safe, and never if a mouth can say it. The new rule is [DESIGN section 42](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/DESIGN.md).
2. **(Rank 2, open, not tested) The mic accepts mumbled nonsense for some World 5 words.** He did not name them. Likely cause: the r-vowel takes up most of a short word, so a blur with an r in it scores well. It needs a wrong-reading voice test of the 24 made-up words that stay and a sample of the real words. S-512 removes most of the words he met it on.
3. **(Rank 3, sure, S-513 and S-514) He asked for real words with academic value in their place.** 24 one-syllable words from science, social studies and literature, each with a meaning in the tap-for-meaning table. They need 36 clips.

**What S-512 does to balance** (the Lab, smart plan A of each level, 64 word rolls, before and after on the same seeds)
- A made-up word pays 25 crystals, a spoken real word 18, a tapped real word 12. At 15% made-up words a mic reader earns 2 to 4% less and a tap reader 4 to 12% less.
- Mic reader: Hard does not move (64 of 64 on four levels, 64 to 62 on the boss). Expert drops on Lava Steps (64 to 59) and Titan Forge (53 to 48).
- Tap reader: Hard drops on Lava Steps (57 to 49), Obsidian Hall (63 to 58) and Titan Forge (61 to 53). Expert drops on every level.
- Normal: 64 of 64 before and after, except Titan Forge by tap, 63 to 61. No change made.
- **Decided (Claude): Hard and Expert health go down 5% on all five levels.** With that, Expert by mic is back where it was (Lava Steps 64 of 64, Titan Forge 50 of 64 against 53). A tap reader on Hard and Expert is still a little worse off than before; a 10% cut would make the mic game too easy.
- Not run: the robot in tap mode, and Easy. Files: `tools/studio-tests/s512/balance/SUMMARY.txt`.

**Checks**

| Check | Result |
|---|---|
| S-512 edit file gives exactly the tested file (29 blocks); lint and build | pass |
| S-514 edit files give exactly the tested files (5 blocks and 1 block), on top of S-512; lint and build | pass |
| 24 new words: decodable at their level, common enough, classroom safe | 0 flags (arc, parch and jeer were dropped by the check; herb, worn, sworn and scarce for an odd spelling or sound) |
| 24 new words read right by nine computer voices to the live speech checker | 5 to 9 of 9 accepted on every word; 178 of 216 in all |
| Tap choices | 32 of 48 use clips the game already has; 16 are new |

**Words that stay (24):** larm, slarb, flark, shork, clorb, thord; sherb, plerk, smirb, virf, blurp, jurn, turch; plore, jore, zore, slore, smore; slare, plare, smare, thare, smeerk, veersh. He missed thord, smeerk and smare once each and did not ask to remove them.

**Words that come in (24):** sparse, starve, shard, barge, bark, yarn, ford; verge, terse, girth, quirk, mirth, purge, lurch, blurt, spurt, urn, spurn; pore, fore, hoarse; blare, pare, rear.

**Not tested:** a browser play of the changed levels (no screen changes; it is on the list for after the sync), a real mic, a student voice, a Chromebook, audio by ear. The Rift Scan has no World 5 group yet, so it is not touched. Worlds 1 to 4 and 6 to 8 were not screened with the easy-to-say rule.

---

## Test 229: Mr. Scott's World 4 play on Hard, and every made-up word checked (Studio b586a85, December 27, night); prompt S-511

Mr. Scott sent the Sheet rows of five World 4 battles. The Studio has not changed since Test 228, so S-510 is not in yet and nothing was built again. No Sheet row is in this repo.

**His play:** five wins on Hard, 285 words, 262 right the first time (92%). The Deep Still Seal: 61 of 61 words at 212 a minute, no word lost. Stars 3, 3, 3, 3 and 2 (Anchor 14 of 20 on the boss level). No balance change.

**Ranked**
1. **(Rank 2, cause proven with computer voices, fixed by S-511) The speech checker reads five made-up words the wrong way.** It gets a spelling for each made-up word and works out the sounds from it. It reads "houn" as "hoon" and "thoab" as "tho-ab", so a right reading is refused. He missed houn twice and thoab once. A sweep of all 476 made-up words found three more of the same kind in Worlds 2 and 4: grob, plaip and doip. S-511 gives the checker a spelling it reads right. On screen nothing changes.
2. **(Rank 3, open, needs his voice) "praif" was refused 5 times in 6, and three times he gave up and tapped.** The checker expects the right sounds and seven of nine computer voices pass, so the cause is in how his reading scores, which only his own readings can show. "glooch" (2 misses) is the same. Ask: say each a few times on the [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html) and send Copy my list.
3. **(Rank 3, sure, for a later session) The sweep flags single-syllable World 5 words the same way:** blorsh (read "blersh"), flirb and smirb (the b dropped), thoarth and joarf ("tho-arth"), keern and smeerk ("kern"), pleerb and reerm. (Dec 27, later: S-512 removes all of these but smirb and smeerk.) Each needs the nine-voice test and a new spelling. Long made-up words of Worlds 6 to 8 show a weak middle vowel in the checker's reading; those levels had their own voice runs and rules, so they are a check and no proven fault.
4. **(Rank 4, sure) The Sheet shows the word "true" as TRUE.** The Sheet turns the text into a yes or no value. The game's record is right. Fix it the next time the Sheet script is opened: write the Word column as plain text.

**No fix needed**
- rupe, vede and theng are read wrong by the checker too, and all three are tap only already (`noSpeak`). No spelling was found for theng: each one that accepts "theng" accepts "thing".
- stug, lufe, cloof, thaid and chot are fine with nine voices or are covered by a rule.
- The other 12 missed words came once each (speeth, grain, clouch, mouth, brown, shawl, true, smue, health, reef, dreesh, gloom). Each passes with most voices. One miss in about 20 words is the mic's normal rate after S-488.
- "brown" shows a wrong pick, "vrown": that was a Sound check answer, then he read it right.
- Do the waiting prompts fix any of this? No. S-510 changes only the Seal and Scan reader, and his Seal lost no word this time.

**S-511 on a scratch copy, nine voices, the live speech checker**

| Word | Checker spelling | Right reading accepted | Wrong readings accepted |
|---|---|---|---|
| houn | houn, now howne | 2 of 9, now 6 of 9 | hoon, hone, hon, han: 0 of 36 |
| thoab | thoab, now thobe | 1 of 9, now 7 of 9 | thob, thab, thoob: 0 of 27 |
| doip | doip, now doyp | 2 of 9, now 5 of 9 | dop, dope, dip: 0 of 27 |
| plaip | plaip, now plape | 3 of 9, now 5 of 9 | plap, plep: 0 of 18 |
| grob | grahb, now grob | 0 of 9, now 5 of 9 | grab 2, grub 1, grobe 0 of 9 |

These voices are refused about one time in four on any word, so 5 to 7 of 9 is a working word. Lint and build pass with the five changes in. Files: `tools/robot-voice-test/2026-12-27-w4-sheet/`. About 2,650 clips, about $1.50 of speech time.

**Not tested:** a real mic, a student voice, a Chromebook, audio by ear. The browser was not run: no screen changes.

---

## Test 228: new Sheet data, the World 5 pictures, and S-500 to S-502 (Studio b586a85, December 27); prompt S-510

Mr. Scott sent new rows from his teacher Sheet and synced twice. The rows up to 1:03 AM were in [Test 218](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) already; the 16 battles after them are new. No Sheet row and no code is in this repo.

**Ranked**
1. **(Rank 2, cause proven with computer voices, fixed by S-510) The Rift Seal and the Rift Scan lose the first and last words of a right read.** His first Seal record missed 4 of 40 words. All four fit one sentence: "**The last** troll fell at **the gate**." Two causes. After the mic opens, the game threw away half a second while it learned the room noise. And it stopped listening the moment Next was tapped. S-463 fixed the first one for sentence cards only. A student's fluency numbers come from these two screens, so eager readers would look worse than they are.
2. **(Rank 3, sure) S-503 saved none of its 39 clips.** The voice time ran out before anything was packed. Nothing is harmed: the sound file is the same as before, byte for byte. S-503 and S-504 now save after every 6 clips, skip what is already in, and start with what matters most.
3. **(Rank 4, open) "scan-mine", 44 of 52 words** (Test 218, problem 6). Problem 1 explains lost words at the start and end of a sentence, so it is a likely cause and not a proven one: the record does not name the words. Look at the next Scan after S-510.

**S-510 on a scratch copy, six computer voices, the live speech checker**

| One read of four sentences, 186 words | Today | With S-510 |
|---|---|---|
| Starts at once, taps Next a little early (0.2 seconds) | 135 right, last word lost 24 of 24 | 179 right, last word lost 1 of 24 |
| Waits, taps Next early (0.3 seconds) | 133 right | 177 right |
| Starts at once, taps early, no gap between sentences | 150 right | 177 right |
| Waits, taps Next late (the careful way) | 179 right | 180 right |

A single sentence read the moment the mic opens: first word lost 24 of 24 today, 2 of 24 when nothing is thrown away. It is no easier on wrong words: 18 of 24 wrong or missing words are marked, 17 of 24 today. The six it lets through are "fast" for last and "duck" for dock; today's build lets the same kinds through.

| Check of S-510 | Result |
|---|---|
| Lint, build, edit files give exactly the tested files | pass |
| Seal reading rules, `s153_seal_reading.mts` | 18 of 18 |
| Mic opening and closing, `s463_mic.test.mts` | 9 of 9 |
| Rift Seal in the browser, 1366 x 768 and 1093 x 614 | 298 of 298 at each size, the same as today |
| Rift Scan story in the browser, both sizes | 8 of 8; it listens 0.05 seconds after the press (0.55 today) |
| Blackout Hollow cards with S-510 in, 1093 x 614 | cards 38 of 38, tap 24 of 24, mic 21 of 21 |

**What his Sheet shows (16 new battles)**
- **The mic refuses far fewer right words: 4 of 485 spoken reads, against 39 of 826 before S-488.** The four are telethon, exclaim, strike and clidge. Each came once, so nothing changes. "thace" was missed by tap. No bl word came up in these levels, so blast and blend still need his quick try (M2 on [his list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md)).
- **All 92 sentence cards in Hydra Pools were right the first time.** A sentence counts as two words and one read, which is why the checker column adds up to less than the word column. Nothing is lost.
- **Hydra Pools on Expert: 1 win in 13 tries, reading 470 of 472 right.** Seven of the 12 losses came by Wave 3. Four losses came after his win. The win shows 9 waves because it holds two bonus rounds. Expert 0.56 is locked by his word, so nothing changes.
- **The Silver Crown on Hard:** a loss in Wave 6, then a win with the full Anchor. Stormspire Keep on Hard: a win with the full Anchor, 58 of 58 words.
- Record numbers run 10 to 33 with none missing.

**S-498 and S-499, the World 5 pictures: both pass.** Only the 14 picture lines changed. Ten pictures, 1280 x 720, 97 to 161 KB. Claude looked at each: the Warden and the Runner match, no letters, no extra people. Browser 85 of 85 at both sizes, and Titan Forge still plays its video.

**S-500, S-501 and S-502: all pass.** Every edit block is in the Studio and the two whole files are the same. Rules 17 of 17. Lint and build pass. Browser at 1366 x 768: cards 38 of 38, tap 24 of 24, mic 21 of 21.

**Not tested:** a real mic, a real student voice, a Chromebook, audio by ear. A very soft voice still loses words on both builds.

---

## Test 227: S-496 and S-497 pass; Blackout Hollow stage 2, the code and three prompt batches (Studio 0f2983e, December 27); prompts S-500 to S-509

Two things: a check of what was synced, and new code tested on Claude's own copy. Nothing of Blackout Hollow is in the Studio yet except its map and three pictures.

**Ranked**
1. **(Rank 3, not sure) Two new words may be refused when they are read right: "telepathy" and "subtotal".** "telepathy" starts with a weak beat (tuh-LEP). Natural computer voices were refused 2 of 6 times. S-500 fixes that (now 0 of 6), but rough voices are still refused 2 of 5. "subtotal" was refused 2 of 6 by natural voices and 0 of 5 by rough ones; nothing was changed for it, because one of the two voices really slurred it. Real voices decide.
2. **(Rank 3, sure of the Lab result, no change) Hard asks for a real plan** ([Test 226](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-509 (Hard 0.54) waits on hold for his play.
3. **(Rank 4, sure) The second word clip file is nearly full.** It holds 18.7 MB of the 20 MB the project allows. This level adds about 1 MB, so the boss level needs a third file. It is on the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md).
4. **(Rank 4) A passage takes most of the Forge at the largest text size.** Everything fits at 1093 x 614. With the browser bars showing (1093 x 500) a student at the largest size scrolls a little to reach Done.

**S-496 and S-497, the World 5 cutscene words and voice: both pass.** The file is the prewritten one, byte for byte. Unit check 1,876 of 1,876. Browser 62 of 62 at 1366 x 768 and at 1093 x 614. All 23 clips are there, the right length, loud enough and not cut off (measured; not heard by ear). S-498 and S-499, the pictures, are not run yet. The three Blackout Hollow pictures came with the sync and match the art list.

**Blackout Hollow, on a scratch copy of 0f2983e**

| Check | Result |
|---|---|
| Lint, build, edit files give exactly the tested files | pass |
| Word rules, `s500_502.test.mts` | 17 of 17 |
| World rules, `s505_507.test.mts` | 8 of 8 |
| 32,046 saved mic readings of older words, before and after | 0 different |
| Words in the browser, 1366 x 768 and 1093 x 614 | cards 38 of 38, passage by tap 24 of 24, passage by mic 21 of 21, at each size |
| World in the browser, both sizes | map and waves 19 of 19, tower and creatures 13 of 13, reports 6 of 6 |
| The built level against the Lab copy its health was set on | 64 of 64 battles the same |
| Tower ground, the game against the traced map | 849 spots, 0 differ |
| Hydra Pools sentence cards (they share code) | tap 16 of 16, mic 12 of 12 |

**The passage card by mic, with computer voices sent to the real speech checker:** 63 of 64 right readings of a whole passage pass. One wrong word in a sentence is marked 48 of 48 times. The new words read right by natural voices: 137 of 144 pass or open a Sound check. About 1,400 clips, about $1.

**Decided while building (Claude)**
- The gain line stays on the card until the student taps "Next word". Crystals come at once, before that tap. Read 1 and every tap read go straight to the next word.
- Hearing one or two words of a passage does not lower the pay. A third word, or the whole passage, counts as help, as on a sentence card.
- The mic waits 6 seconds of quiet before it goes on by itself (a phrase card waits 4), because a sentence here can hold 14 words.
- If one whole sentence was not heard, it is not a miss: the card says to tap the button after each sentence.
- The question hides the passage. "Look back at the passage" brings it back at no cost.
- A battle record holds one passage: the first one of the battle, with its first try. Missed words go on the practice list only when the student really missed them.

**Not tested:** audio by ear, a real mic, a real student voice, a Chromebook. The looks (S-508) and the clips (S-503, S-504) do not exist yet. The new Spanish lines were not read by a Spanish speaker. The Sheet was not sent a passage record.

---

## Test 226: the Blackout Hollow map is traced and its health set; World 5 cutscenes written (Studio d9b1085, December 27); prompts S-496 to S-499

The sync was art only: one picture, `map_w8_l4_blackout_hollow_1798404605990.jpg` (1400 x 782, 190 KB). Lint and build pass. Full write-up: [Blackout Hollow brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md). Picture of the trace: [traced map](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-traced.jpg).

**What passed**
- The painting follows the sketch; no redo. Coverage 0.99 (band 0.9 to 1.1). 849 tower spots, none on the slope or the road. No rim spot is in a moth's reach.
- Health on the painting: Easy 0.30, Normal 0.40, Hard 0.56, Expert 0.58 with 10% more creatures. Waves unchanged.
- The ground-hold check passes (38 of 38 walls lose). The best plan wins 38 of 40 on Expert and all 120 on Hard with an 80% reader.
- Rule 3 passes for the eight towers that were run (limit 15 under the control). At Hard 0.56 the robot wins too seldom for a missing tower to show, so it ran at Hard 0.42 on three seeds (control 32.0%): Chrono Tower 5.7 under, Frost Totem 4.3, Nova Bomb 2.3, Gamma Ray 1.3; Tesla, Golem, Starfall Array and Mortar at the control or over it. The other towers were not run on the painting.

**Ranked doubts**
1. **(Rank 3, sure of the Lab result) Expert cannot be won without the Nova Bomb** (0 of 40; on the sketch 17). It is the level's new tower and Mr. Scott allows one key tower on Expert (Nov 30), so nothing changes. Hard can be won without it, 34 of 40.
2. **(Rank 3, sure of the Lab result) Hard asks for a real plan.** The robot wins 2.5% (Hydra Pools 13.8%) and a student who only follows the Intel cards wins 0 of 8 (Normal 7 of 8). A good plan wins every time, so the number stands. His play of Hard decides; 0.54 is the next number down.
3. **(Rank 4) The rim sees less road than planned,** because the painted slope is wider. A rim-only plan still wins Normal 40 of 40.

**World 5 cutscenes (Mr. Scott's request).** 23 new beats for five levels ([scripts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md)), checked against the towers and creatures in the code at d9b1085. On a scratch copy: lint and build pass, `s496.test.mts` 1,875 of 1,875, `s496_w5_cutscenes.py` 62 of 62 at 1366 x 768 and 1093 x 614; Worlds 1 to 4 keep their words. Titan Forge still plays its Dec 18 video after a win.

**Not tested:** Blackout Hollow was not played in a browser (the picture is not wired into a level). The World 5 voice lines and pictures do not exist yet. The new Spanish captions were not read by a Spanish speaker. No audio by ear, mic or Chromebook.

---

## Test 225: S-495 passes (Studio 9f75816, December 27); the W8-L4 brief

A check of the files only. Limits: nothing was heard by ear and nothing was played; the Studio was not built again, because no code changed.

**Ranked:** nothing open.

**S-495, against its Done when list**
- Three files changed from 331c3d0 to 9f75816: the words2 sound sprite, its manifest, and the Studio session log. No code.
- In the manifest only `syl:bal` moved: it now starts at 2337.64 seconds and runs 0.69 seconds (the old clip ran 0.53). The sprite is 2338.63 seconds long, so the clip fits. No other clip moved.
- "bal" is accepted as it sounds (Mr. Scott, Dec 27). It is not raised again.

**Also this session:** the [Leech Hollow brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md). All of its numbers are Lab runs on a sketch; its section 12 lists what was not run.

---

## Test 224: S-491 to S-494 pass; Hydra Pools is closed (Studio 331c3d0, December 27); prompt S-495

All four prompts are in and work. Hydra Pools (World 8 Level 3) is **closed**. Limits: no audio by ear, no real mic, no Chromebook, no student; the mic was tested with stand-in answers.

**Ranked**
1. **(Rank 3, sure) One of the six sounds was not recorded: "bal", the middle tile of imbalance.** AI Studio stopped after 8 tries and kept the old clip, the one Mr. Scott marked wrong. The speech checker still hears a v more clearly than a b in it. **S-495** ([prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)) makes a new one from two good clips, the start of "bag" and the end of "pal". The checker scores it 100 on all three sounds. It does not hold the level open: one tile of one word, and the whole word plays right.
2. **(Rank 4, sure, no change) Three old Keeper Throne plans moved in the Lab.** They move the same way on the build before S-491, so today's prompts did not do it. That set was saved before the Lab's Mega Forge pay was fixed (S-460). New sets for Worlds 4 to 7 are already on the [checklist](https://github.com/jimmaoscott-lang/rift-runners/blob/main/CHECKLIST.md).

**The six sounds,** scored by the game's speech checker

| Clip | Before | Now |
|---|---|---|
| syl:pret | 84 | 98 |
| syl:val | 76 | 100 |
| syl:ted | 94 | 100 |
| syl:ance (as "unss") | 78 | 92 |
| The thermometer just fell! | "The" not heard, 0 | "The" heard, 94; all four words 94 or better |
| syl:bal | 89, v clearer than b | the same clip |

Mr. Scott heard all six: five are good, and "bal" is accepted as it is.

| Check | Result |
|---|---|
| Lint, build | pass |
| Studio against studio-code/S-491, S-492 and S-493 | `src/` the same, byte for byte |
| `s478_480.test.mts`, `s483_485.test.mts` | 13 of 13, 8 of 8 |
| Clips (`clip_scan.py` against a655d2b) | only the five changed; the same 199 old warnings before and after |
| Words in the browser, 1366 x 768 | cards 45 of 45, tap 16 of 16, mic 12 of 12 |
| Words in the browser, 1093 x 614 | cards 45 of 45, mic 12 of 12 |
| World in the browser, both sizes | map and waves 19 of 19, tower and beasts 17 of 17 |
| Hydra pictures and split | 10 of 10; three beasts in a line, no white between the necks |
| A battle order near an open mic, four timings | waits until the word is forged each time |
| A battle order when nobody reads | opens after about 12 seconds |
| A sentence clip that loads slowly | never plays after the card is gone |

**Golden plans saved** (wins of 20). Hydra Pools, `tools/studio-tests/golden_331c3d0_w8l3.json`: robot's best plan Easy 20, Normal 19, Hard 17, Expert 0. The robot is weak on Expert here, so the set also holds the smart plans: A on Normal 20, Hard 20 and Expert 19; C on Expert 10. Null Field had no set, so one is saved too, `golden_331c3d0_w8l2.json`: Easy 19, Normal 20, Hard 20, Expert 0; smart plan A on Hard 20 and Expert 19, C on Expert 13. The Rift Edge set: 0 moved. Mr. Scott's own Hard plan is not known, so the Lab keeps plan A as the saved best plan.

**Later the same day, Mr. Scott won Expert** with 10 of 20 on the Anchor: "that was tough but it is still beatable." **Expert 0.56 is locked.** His winning board is saved as a [picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-winning-plan-expert.jpg). What can be seen: two Stone Golems holding the last bend, three Frost Totems (one on the south shore, two near the camp), two Poison Fogs over the bend, at least three Prism Towers and two Starfall Arrays, and nothing on the first half of the road. The fog hides part of the board and the buying order is not known, so the Lab keeps plan A. It fits Test 221: slow them, hold them, then blast them.

**His word on the sounds:** the other five are good. "bal" still sounds a little like "bow" to him. After about five tries he accepts it. **Do not record or raise "bal" again,** whatever S-495 gives.

**Pages rebuilt:** the [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html) (new autonomy rule; right answers at both sizes) and the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) (every checked clip cleared, so after S-495 only "bal" shows under Changed only).

---

## Test 223: Mr. Scott's listening list and his Hard play of Hydra Pools (Studio a655d2b, December 27); prompts S-493 and S-494

**His play:** Hard felt right. **Hard 0.56 is locked and S-487 is cancelled.** He did not name Normal or Expert.

**His listening list:** 6 of the 148 new clips are wrong. The game's speech checker and the sound pictures show why:

| Clip | What is wrong | How sure |
|---|---|---|
| the thermometer just fell | "The" is missing to the ear; the checker hears "thermometer just fell" (Test 219 saw this and called it a quick "the") | sure |
| syl:ance (cut by S-489) | starts with the l of balance: "lence" | sure |
| syl:bal (cut by S-489) | starts with a buzz the checker hears as v, and the l is cut short | fairly sure |
| syl:pret, syl:val, syl:ted | recorded as prit, vull and tid, the weak way they sound inside the word. On a tile read alone they do not match the letters. val also has a weak v and is stretched to half a second | fairly sure |

**Decided (Claude):** a word part on a tile is read the way it is spelled (pret as in pretzel, Val, Ted), as World 6 parts are. The whole word then shows the relaxed sound. The ending -ance keeps its taught sound, "unss". **S-494** records all six fresh; nothing is cut from other words.

**The sentence read back** after a right read is turned off (Mr. Scott): **S-493**, prewritten. Hear, the sound choices and the second miss still play it. Scratch copy: build passes, mic part 12 of 12 at 1366 x 768 and 1093 x 614, tap part 16 of 16; the next word shows 0.2 seconds after the check, with no sound.

**The [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) kept asking for cards he had finished.** He did nothing wrong. The page listed all 102 cards, and the 97 older ones he accepted in chat had no mark, so they always showed as not checked. It now opens on only the five new mark lines, says how many are left, and says "All done" at the end. Page test: 0 fails at both sizes, marks stay after a reload. **Later that day he marked all five lines OK.** The word "connect" he heard after each one was a filler on the page and never plays in the game; it is gone from those five and from the phrase card, the only other one with it.

---

## Test 222: four things from Mr. Scott's play of Hydra Pools (Studio a655d2b, December 27); prompt S-492

He sent a picture and four notes. Three are bugs, all fixed by **S-492** ([prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)). One is a feature he approved. Limits: robot voices and a pretend mic; his own reading of autonomy was not recorded.

**Ranked**
1. **(Rank 2, cause fairly sure) The mic refuses "autonomy" said the normal way.** The checker expects a full "aw" at the start. That beat is weak, so people say uh-TON-uh-mee. On the live checker with robot voices, that reading was refused 3 of 3; with S-492 it passes 3 of 3, and 12 of 12 wrong readings (economy, automatic and two others) are still refused. If his reading still fails, the [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html) will show why.
2. **(Rank 2, sure it happens; fairly sure it is what he saw) A battle order can take a word away.** When SAY IT is pressed at the moment an order opens, the mic stays on behind the card, scores the word and puts a new one in its place. Reproduced. An order could also cover a word a student was still reading. With S-492 an order waits until the word is forged, at most 12 seconds.
3. **(Rank 3, sure) A recorded sentence can play over a later word.** If the clip takes more than 6 seconds to load, the card closes and the clip plays when it arrives. Reproduced: card gone at 6 seconds, sentence at 9. With S-492 the clip is fetched while the student reads, and it stops when the card closes.
4. **(Not a bug) The game reads the sentence back after a right read.** Mr. Scott said yes to this in the brief (question 3). It lets students hear what the mark sounds like. He is asked again whether to keep it.

| Check of S-492 on a scratch copy | Result |
|---|---|
| Lint, build; edit files with and without S-491 | pass, identical |
| Older words on the mic, 32,046 scored readings | 0 different |
| SAY IT pressed 0, 40, 900 and 3,500 thousandths of a second around an order | the order waits all four times |
| An order when nobody reads | opens after about 12 seconds, same word under it |
| Hydra Pools words in the browser, 1366 x 768 | cards 45 of 45, tap 16 of 16, mic 13 of 13; mic 13 of 13 at 1093 x 614 |

**New tool:** `tools/studio-tests/w8l3/s492_play.py`.

---

## Test 221: Hydra Pools stage 6, with the Net Boat, and the S-489 clips (Studio a655d2b, December 27); Build C is S-491

S-483 to S-486, S-489 and S-490 are synced, and all six pass. Health does not change. No rank 1 or 2 problem is open. Three small problems are fixed by one prompt, **S-491** ([prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)). Limits: no audio by ear, no real mic, no Chromebook, no student.

**Ranked**
1. **(Rank 3, sure, fixed by S-491) A fallen hydra's three small beasts look like one.** They stood 18 steps apart across the road, and each is drawn about 52 tall, so they covered each other the whole way. Only three health bars showed. The lesson of the hydra is that there are three. With S-491 they walk one behind the other, and all three can be counted on a flat and a steep road.
2. **(Rank 3, sure, fixed by S-491) The Hydra card leaves out the thing that wins.** This is the answer to the open doubt about Hard, below. The card now ends: "Then slow the three down and blast them."
3. **(Rank 3, sure, fixed by S-491) White background shows between the hydra's necks and behind its front leg.** Three closed-in gaps the background cutter could not reach.
4. **(Rank 4, sure, no change) Plan A wins 7 of the 8 set battles on Expert, not 8,** so one line of the ground-hold check reads FAIL. It wins 36 of 40 fresh battles, the same as when the health was set, and gives the same 7 of 8 without the boat. The line is a small sample, and all 30 trap walls lose.
5. **(Rank 4, sure, for a quiet session) The Radar Tower's dish has white in its gaps too.** Old picture, every level since it opened. Look only.

**The open doubt: can a careful student win Hard?** Yes, with two cheap towers the cards never named. A student who builds only what the Intel cards name has no slow tower, and loses Hard in Wave 3. The same kind of plan (towers set along the road with no clever spots, 80% reader) with a Frost Totem and a Stone Golem and fewer kinds of tower wins.

| Plan, 40 battles | Easy | Normal | Hard |
|---|---|---|---|
| Intel cards only | 40 | 28 | 0 |
| Intel cards and two Net Boats | 40 | 40 | 0 (falls in Wave 6, not Wave 3) |
| Eight towers with a Frost Totem and a Stone Golem | not run | 16 of 16 | 33 |

**Hard stays 0.56** and S-487 stays on hold for Mr. Scott's play. With S-491 the cards plan is a little better on Normal (8 of 8, was 7) and lasts to Wave 6 on Hard (8 battles); it still loses Hard, where a student has to plan.

**The Net Boat** helps a weaker plan most: Normal goes from 28 to 40 of 40. A strong plan does not need it (Expert plan A 36 without, 32 with two). The robot never picks it, so the Lab lists it as unused.

**The clips (S-489)**

| Check | Result |
|---|---|
| `clip_scan.py` against 337aab9 | four new clips, no older one changed; words2 has 1589 |
| check:audio | none of the four on a FAIL line; no other line changed |
| The game's own speech checker | imflotch and transclug heard right |
| syl:bal, syl:ance, imflotch against the samples in studio-code/S-489 | the same sounds (match 0.99, 0.998 below the hiss, 0.97) |
| `s478_480.test.mts` with clips | 13 of 13, the clip check among them |
| Hydra Pools words in the browser | cards 45 of 45, tap 16 of 16, mic 13 of 13, at 1366 x 768 and 1093 x 614 |

transclug is 1.74 seconds long, which is long for one word; the checker heard no extra talking. Mr. Scott's ear decides.

**The code**

| Check | Result |
|---|---|
| Lint, build | pass |
| S-483, S-484, S-485 and S-490 against studio-code | the same, byte for byte, but for the three picture names (as asked) and the engine, which S-486 restyled |
| S-486, the whole change read | drawing only; no damage, range, timing, target or number moved |
| `s483_485.test.mts`; `word_gate.mts` | 8 of 8; both limits pass (1,965 words) |
| Older levels, saved plans on 337aab9 and this build | 37 levels, 1,196 battles, 0 different |

**Played in the browser**

| Check | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, placement, waves (a) | 19 of 19 | 19 of 19 | 19 of 19 | 19 of 19 |
| Starfall Array, Rift Hydra, Shade Lord (b) | 17 of 17 | 17 of 17 | not run | not run |
| Scout report and Intel cards (c) | 6 of 6 | 6 of 6 | not run | not run |
| Net Boat (`s490_boat_play.py`) | 6 of 6 | 6 of 6 | not run | not run |

**The looks (S-486)**, 1366 x 768, `s486_looks.py`

| Check | Result |
|---|---|
| Starfall bolts and ring, three versions, normal and calm | 14 of 14: no flash, no shake, one ring for half a second |
| Shade Lord: faint, fades in smoothly under a Radar, walk, hits, fall | 10 of 10: the fall takes 0.63 seconds, no flash |
| Rift Hydra walk and fall | no flash, 0.53 seconds |
| How well the bolts stand out | 5.1 to 7.3 on the road, 2.9 to 5.2 on the rock, 5.9 to 9.2 on the pool (2.4 is the goal) |
| Drawing time against 16 older creatures | no slower (0.3 ms a frame here, older 0.5) |

**Balance on the built level**

| Check | Result |
|---|---|
| Expert, 95% reader, 40 battles | A 36, C 25, E 19, careless B 0 |
| Easy, Normal, Hard, 8 battles | A, the Hard plan, C and E 8 of 8 each; B wins Easy only (37 of 40) |
| Ground-hold check | all 30 walls lose; plan A 7 of 8 (problem 4) |
| Robot, floor alarm only | Easy 98.2% (4 seeds), Normal 62.2% (8), Hard 12.1% (8); 98.5, 65.9 and 13.8 at stage 1b |
| Test Plan alarms | no tower is too strong and none is required; nine unused towers (Archer, Rift Crystal Launcher, Shock Trap, Drone Bay, Sonic Cannon, Missile Silo, Orbital Laser, Ion Beam, Net Boat) |

**S-491 on a scratch copy:** type check and build pass; browser 42 of 42 at 1366 x 768, 36 of 36 (parts a and b) at 1093 x 614; the split 10 of 10; older levels 598 battles, 0 different; Expert A 36, C 23, E 17 of 40 (36, 25, 19 before), Hard the same.

**Mr. Scott checks by hand:** the 148 new clips on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), then S-491, then his play ([his list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md), H10).

**New tools:** `tools/studio-tests/w8l3/s486_looks.py`, `s491_patch.py`; `tools/power-plan/step9w8l3/slows.mts`, `intel_built.mts`; raw numbers in `results/stage6/`.

---

## Test 220: the Net Boat in Hydra Pools, prewritten as S-490 (scratch copy of Studio 174e909, December 27)

Mr. Scott asked why the Net Boat shows in only one level. It stands only on deep water, and The Leviathan Deep was the only map with any. World 5 left it off its tower list and every later level copied that list. **It is the only tower dropped this way** in the 38 built levels (the Nanite Hive was replaced by the Gamma Ray on purpose).

Limits: a scratch copy, headless Chrome, no Chromebook. This is not the stage 6 test. S-489 is synced with 1589 clips; its clip checks still have to be run.

**Ranked**
1. **(Rank 4, watch) The boat is a weak buy for a strong plan.** Searched plans with a boat win a little less than the same plans without it. It helps a careless plan on Easy. No change now; Mr. Scott's play decides.

| Check | Result |
|---|---|
| Lint, build, edit files against the tested files | pass, identical |
| Browser, 1366 x 768 and 1093 x 614 | 6 of 6 at both |
| Road reached by nets | best single boat 34%, best pair 57% (in The Leviathan Deep about 13% of one road) |
| Smart plans with no boat, before and after, Expert, 40 rolls | the same: A 36, C 25 |
| `s483_485.test.mts` on Studio 174e909 before S-490 | 8 of 8 (the test now expects S-490) |
| Battle order 7, new text | 0 flags |

Plans searched for eight minutes each with a boat required (`smart/*_boat.json`), 40 fresh rolls:

| Plan | With its boats | Boats taken out |
|---|---|---|
| A, Expert (95% reader) | 32 | 35 |
| C, Expert (95% reader) | 31 | 34 |
| Hard plan, Hard (80% reader) | 38 | 40 |

First look, boats added to finished plans on a pool drawn by eye: careless plan B on Easy 37 with none, 40 with one or two. **Health stays 0.28 / 0.42 / 0.56 / 0.56.**

---

## Test 219: S-488 and the Hydra Pools Words batch pass; four clips are missing; three sound pages rebuilt (Studio 337aab9, December 27)

S-488, S-478 to S-482 and the three Hydra Pools pictures are synced. All of `src/` is the same, byte for byte, as the prewritten code. Limits: no audio by ear, no real mic, no Chromebook.

**Ranked**
1. **(Rank 3, fix is S-489) Four clips are missing.** AI Studio left them out after all its tries: the made-up words imflotch and transclug, and the two parts "bal" and "ance" of imbalance. The computer's own voice says them until then and may say them wrong. Three can be made from clips the game has; transclug is recorded again with an easier check. Sure.
2. **(Rank 4, his ear decides) Two sentence clips to listen to closely.** "That plan is impossible!": the checker heard the p of plan as a k (14 of 100). "Did you write a telegram?": the voice goes up only a little at the end, and the other 11 questions rise clearly. Not sure either is wrong.
3. **(Rank 4, watch, same as Test 211) About 1 new clip in 6 has a quarter second of near silence before the word** (looked, instinct, profess). Nothing to do unless a tap feels slow.

| Check | Result |
|---|---|
| Lint, build | pass |
| Code against S-488, S-478, S-479 and S-480 | identical |
| `s488.test.mts`, 15,246 saved replies | 7 of 7 |
| S-488 in the browser (fake mic, his saved replies) at 1366 x 768, 1093 x 614 and 1093 x 500 | 60 of 60 |
| `s478_480.test.mts` with clips | 13 of 14; the one miss is the four clips |
| Older words on the mic, 32,046 scored readings | 0 different, apart from the S-488 blend words (116, by design) |
| `word_gate.mts` | every game word passes both limits |
| Hydra Pools in the browser, 1366 x 768 and 1093 x 614 | sentence by tap 16 of 16, by mic 13 of 13, cards 44 of 45 at both; the one miss is the clips |
| Sentence card, largest text, 1366 x 650 and 1093 x 500 | 16 of 16 at both |
| S-483, S-484 and S-485 on this build | every edit still fits |
| The three pictures against the art list | all match, 512 x 512 |

**The sounds**

| Check | Result |
|---|---|
| Clips in | 51 of 55, then 93 of 93, and all 5 mark lines |
| Older clips | none moved, none changed; words/ is closed |
| Too long, or extra talking | none |
| The game's own speech checker on the new clips | 84 of 84 words heard right, lowest score 92; 47 of 48 sentences heard word for word (it missed one quick "the"); 5 of 5 mark lines |
| Does the voice go up on a question? (measured pitch) | clearly in 11 of 12 |

**Pages rebuilt (stage 4)**, each checked in a browser at both sizes, no console errors:

- [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html): Hydra Pools sentences, word parts, card words and level words. Changed only shows exactly the 144 new clips. Sentences show with their capital letter and marks, so the reading can be judged. The four from S-489 will join by themselves.
- [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html): Hydra Pools is on top and the S-488 rule is in. Seven saved robot readings gave the right answer, 7 of 7.
- [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html): the five mark lines are on it.

**Script fixes, no game problem:** two stops in `w8l3_words_play.py` came from the script (it kept forging after the Forge rested on full crystals, and it did not wait for the recorded sentence).

**Not run:** map edges and balance. The level stands on the Null Field map until S-484.

**Mr. Scott checks by hand:** the 144 clips ([listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html)), the five mark lines ([learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html)), and blast and blend on the real mic in World 2 Level 5.

---

## Test 218: Mr. Scott's Sheet data and the blend rule on the mic (Studio 7ba812d, December 27)

Mr. Scott sent three tabs of his teacher Sheet (Levels, Missed words, Scans) and a mic test list. Nothing new was synced. Only his Dec 26 night sitting counts (one code, 15 battles on Hard and one scan, every word read right; his earlier rows hold misses made on purpose). The Sheet files are not in the repo. His marked mic tries are in [mic-fixtures/2026-12-27b.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/studio-tests/mic-fixtures/2026-12-27b.json).

**What the Sheet shows**

| Check | Result |
|---|---|
| Records | 15 battles and 1 scan; every record number is present, none lost |
| Checker | every spoken word went to the speech worker; none fell to Chrome |
| Right words refused by the mic | 39 of 826 (about 1 in 20) |
| Largest groups | bl 8 (blast 3, blend 3, blush, blip), th 5, wh 4 (whum 3), v with silent e 3 |
| Levels with no refusal | W1-L3, W1-L4, W1-L5, W3-L1 |
| Hard | 13 wins of 15; both losses are boss levels (W2-L5, W3-L5); the W2-L5 loss had 6 refused words |
| Scan passage "scan-mine" | 44 of 52 words, while the other two passages were 50 of 50 and 51 of 51 |
| Level length | 4 to 7 minutes, 43 to 57 words |
| Second device | labeled Re-scan, as designed |

**His mic test list (39 tries, Dec 27)**

| Word | Right readings | Accepted | Refused |
|---|---|---|---|
| blast | 5 | 3 | 2 |
| blend | 8 | 5 | 3 |
| whum | 5 | 1 | 4 |
| thin, clock, notch | 17 | 17 | 0 |

His planned wrong reading "last" for blast was accepted.

**Ranked problems**

1. **(Rank 2) The blend rule refuses a natural reading of a bl word.** In all 5 refusals the word scored 85 to 95 and only the b was weak (44 to 68), with the checker's first guess for it p, l or g. With a first guess of b at the same score the word passed. Mr. Scott had to stress the b. A struggling reader will not think to. Across all his saved right readings of blend words, 7 of 60 were refused, 6 by this rule. **Fix: S-488**, prewritten and tested ([studio-code/S-488](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-488)): such a reading passes and opens one Sound check. On 15,246 saved replies: his refusals 7 to 3, robot right readings 166 to 132 of 646, no wrong reading passes plainly that did not before, 6 of 1,242 wrong readings move to a Sound check, and a dropped first sound is still refused 24 times in 26. Browser test 60 of 60 at three sizes. Sure of the cause; the fix is tested on saved replies, not on a student.
2. **(Rank 3) The mic costs a perfect reader about 5 words in 100, and it cost a boss level.** The Lab's Expert reader is set at 95%, so a perfect reader on the mic plays like that reader. A student who reads 90 in 100 right would score about 85. Fairly sure; one adult voice. S-488 should take out the largest group. Look at the Sheet again after it is built.
3. **(Rank 3) "whum" is refused 4 times in 5.** The checker hears "one" or "womb" and scores the w at 39 to 45 (limit 50). His other wh words score 66 to 100, so it is this made-up word. Four checker spellings (whumm, whum, wum, wumm) score the same with robot voices. Open: take whum out of W2-L2, or give it its own limit. Needs the word count check first. Sure of the cause.
4. **(Rank 4) Misses bunch up in busy battles.** Eleven of the 39 are in the two W2-L5 battles. Thin, clock and notch pass 17 of 17 on the quiet test page and were refused in battles. His first test try picked up other voices in the room. Room sound reaching the mic is the likely cause. Not testable here. [Parked mic fix 4](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MIC-PARKED-FIXES.md) (a teacher-only list of the last 20 mic results) would show it.
5. **(Rank 4) Minutes are wrong when the tab stays open.** A Dec 25 battle shows 180 minutes (the cap). `teacherReport.ts` counts battle start to end. A "minutes this week" number on the hub would be too high. Fix when the hub is designed: stop the clock while the tab is hidden. Sure.
6. **(Rank 4, open) The scan passage "scan-mine"** scored 44 of 52 on two devices. Some of its words may be refused every time. The record does not say which. Not tested yet.

**Checked and fine:** the Wrong picks column. The mic never fills it; a tap or a Sound check does ("zup" for zump came from his one missed Sound check).

**Robot voices** ([2026-12-27-sheet-misses](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-27-sheet-misses), 306 clips, about $0.17): right readings of the 33 refused words pass 133 of 174. They did not reproduce blast and blend, so his own readings are the evidence. Cutting the first 50 thousandths of a second off a word turned 19 of 56 accepted clips into a miss.

**Not tested:** a student voice, a Chromebook, audio by ear, battle noise, Worlds 4 to 8 in the Sheet, a Rift Seal record, tap-only play.

---

## Test 217: Hydra Pools stage 2, the code and three prompt batches (scratch copy of Studio 7ba812d, December 27)

Nothing new was synced. Claude wrote and tested the code for World 8 Level 3 on its own copy. Prompts S-478 to S-487 are on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md); the write-up is [brief section 1c](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md).

**What passed**

| Check | Result |
|---|---|
| Lint and build, every step; edit files against the tested files | pass; the same, byte for byte |
| Rule tests: words, locks, orders, sentences (`s478_480.test.mts`) and tower, creatures, map, waves, reports (`s483_485.test.mts`) | 13 of 13; 8 of 8 |
| Older words on the mic, 31,434 saved readings | 0 different |
| Older levels: 37 levels, 1,196 battles; Null Field, 64 battles | 0 different |
| Built level against the level the health was set on | 64 of 64 the same before the hydra change below; the same wins after it |
| Tower ground, game against map | 1,348 spots each, 0 different |
| Ground-hold check on the built level | passes; all 30 walls lose 10 of 10; plan A wins 8 of 8 |
| Robot on Normal, 8 seeds | 61.9% (band 60 to 70; stage 1b read 65.9) |
| Headless Chrome at 1366 x 768 and 1093 x 614 | words: cards 44 of 44, tap 16 of 16, mic 13 of 13; world: 42 of 42 |
| Robot voices, 32 new words | right readings: 182 of 217 pass, 30 open the Sound check, 5 miss |
| Robot voices, 16 sentences | 60 of 64 right pass; 64 of 64 wrong caught |
| `word_gate.mts` | every game word passes both limits |

**Found and fixed before any prompt was written**
1. **A tile read "meth"** (methodology as meth | od | ology). It is method | ology now, and the word check blocks it. The World 8 Level 4 draft pool splits "method" the same way; its brief must not.
2. **Two question cards would have taught against themselves.** Who and how questions go down in natural speech, and the card says the voice goes up. All four are yes or no questions now.
3. **The mic failed every right reading of a sentence with "read".** It is not used.
4. **A fallen hydra showed two small beasts, not three.** The third stood exactly on the second.
5. **The Shade Lord card said the sniper shows it to other towers.** It does not. Fixed.
6. A tap on a sentence in the "Recent forged words" list would have looked for a clip that does not exist.
7. The Rift label covered creatures as they came out. It sits on the rock now.

**Ranked doubts**
1. **The Intel cards plan loses Hard** (Test 216). Not changed. S-487 (Hard 0.52) waits on hold for Mr. Scott's play.
2. **The sentence clips carry the lesson, and a computer voice may read a mark flat.** Mr. Scott's listening (stage 4) decides. Not sure.
3. telethon is the weakest new word on the mic: the th was heard as f or s in 3 of 5 right readings (two Sound checks, one miss). Computer voices make a poor th, so it is not changed.

**Not tested:** audio by ear, a real mic, a student voice, a Chromebook. The three new pictures are not made yet, so every look was judged with older pictures standing in. Rule 3, Easy and Hard were not run again with the robot, because the built level plays the same.

## Test 216: the Hydra Pools map is traced; health set on it (Studio 7ba812d, December 27)

The sync was art only: one picture, `map_w8_l3_hydra_pools_1798349751704.jpg` (1400 x 782, 142 KB). Lint and build pass. Full write-up: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md). Picture of the trace: [docs/W8-L3-map-traced.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-traced.jpg).

**What passed**
- The painting follows the sketch. Coverage 0.96 (band 0.9 to 1.1). 1,348 tower spots, all on open rock. No redo.
- Health on the painting: Easy 0.28, Normal 0.42, Hard 0.56, Expert 0.56 with 10% more creatures. Waves unchanged.
- Rule 3 at Hard 0.56 and the ground-hold check on Expert both pass. Expert can be won without the Starfall Array and without the Gamma Ray.

**Ranked doubts**
1. **A student who only follows the Intel cards loses Hard** (0 of 8; on Null Field 4 of 8). Matters because a careful student who does what the cards say should have a chance on Hard. Lighter early waves and other Intel lines were tried and did not fix it. Sure of the Lab result; not sure how it feels in play. Stage 6 looks again on the built level, and Mr. Scott's play decides.
2. **Hard sits at the top edge of its rule** (headroom 1.56 to 1.59; rule 1.55 or less) and the robot wins only 13.8%. Fairly sure 0.56 is right; 0.52 is the next number down if his play finds it too hard.
3. Rule 3 ran on a weak control and two seeds for 25 of the towers. Low risk.

**Not tested:** nothing of Hydra Pools was played in a browser (the picture is not wired into a level). No audio, mic or Chromebook.

## Test 215: S-476 and S-477 (Studio 7abc826, December 27); both pass

Both prompts came in one sync and both pass. Nothing is ranked: no problem was found. Limits: no audio by ear, no real mic, no Chromebook, and Claude cannot open the AI Studio preview itself.

| Check | Result |
|---|---|
| S-476 against studio-code | the same, byte for byte (2 edits, `src/game/CanvasBattleEngine.ts`) |
| S-477 against studio-code | the same, byte for byte (1 edit, `server.ts`) |
| Other files in the sync | only `BUILD.md` (the two decision lines, word for word) and the Studio's `docs/SESSION-LOG.md` (two entries) |
| Lint, build | pass |
| `word_gate.mts`: every game word against both word rules | live checker passes, preview server passes (1,923 words, up to 20 letters) |
| `s476_contrast.py`: the Photon Spire's light on the pale road | 2.41, 2.51 and 2.59 (plain, Web, Arc); 1.5 before. Calm motion 3.27 to 3.58 |
| The same on the rock | 2.53 to 3.72; calm motion 2.47 to 3.90 |
| `s472_looks.py` part p at 1366 x 768 | 14 of 14: a quarter second, no shake, no flash, console clean |

**For Mr. Scott to check by hand, only if he wants to:** in the AI Studio preview, a word of 13 letters or more (photoelectric, autobiography, misunderstand) is now scored on the mic. The published site already took them.

---

## Test 214: "photoelectric" on the mic, his play of Null Field, and S-473 (Studio 770787c, December 27); Null Field is closed

**Ranked**
1. **(Rank 2 for playtests in AI Studio, no effect on the published site; sure, fixed by S-477) The AI Studio preview refuses every word over 12 letters before it listens.** Mr. Scott read "photoelectric" nine times and got "azure: worker 400" each time. It has 13 letters. The three game words this long are photoelectric, autobiography and misunderstand. Test 194 raised the live checker's limit to 20 and Claude missed the same rule in the preview's own server (`server.ts`). His voice was fine.
2. **(Rank 3, sure) S-476 is not in the sync.** The newest Studio commit holds S-473 only, and there is no log entry for S-476. It still waits on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

| Check | Result |
|---|---|
| The preview server run for real, with a sound clip | photoelectric, autobiography and misunderstand: 400 "bad-word". microbiology (12 letters): scored |
| The same with S-477 | all four scored |
| Live checker (the published site) | takes all three; robot readings on Dec 26 got answers for photoelectric 52 of 52 and autobiography 44 of 44 |
| `word_gate.mts` (new): every game word against both rules | live checker passes; preview refuses only those three, and none with S-477 |
| S-473 against studio-code | the same, byte for byte; lint and build pass |

**His listening:** no wrong sounds among the seven clips. **His play:** he did not beat Expert himself; his son won it with 19 on the Anchor. He calls it good: beatable with the right plan. **Expert 0.56 is locked.** The screenshot does not show which site he was on. The 400 on a 13 letter word points to the preview, because the live checker takes the word.

**Null Field is closed.** S-476 and S-477 are small leftovers and hold nothing up.

---

## Test 213: Null Field stage 6, the seven clips and the World batch (Studio 2cacff6, December 27); Build C is S-473 and S-476

S-474, S-475 and S-469 to S-472 are synced, and all six pass. Health does not change. No rank 1 or 2 problem is open. The World code came in with commit 353e7e6, whose message only mentions audio. Limits: no audio by ear, no real mic, no Chromebook. Gemini still refuses Claude's sessions, so nothing could write down what the new clips say.

**Ranked**
1. **(Rank 3, sure, fixed by S-476) The Photon Spire's light is hard to see on the pale road.** The gold is nearly the road's color: contrast 1.5 (1 is invisible) against about 3 on the rock, and 1.3 in calm motion. The light running from creature to creature is what the tower is about. Claude's S-472 prompt asked for pale gold and did not ask for an edge. With a dark brown edge it is 2.4 to 2.6, and 3.3 or more in calm motion.
2. **(Rank 4, sure, watch) "microplish" has a quarter second of near silence before the word.** The same as the 26 clips in Test 211, problem 2.
3. **(Rank 4, sure, no change) Every hit makes a creature blink lighter for a moment.** That is an old rule for every creature. A walking Mirror Knight hit four times a second passes the three flashes a second mark on the knight itself; the screen as a whole changes by 0.4%. Many older creatures brighten more (Vault Drake, Rime Hound, Vault Guardian). Changing it would touch every level, so Claude leaves it unless Mr. Scott sees blinking that bothers him.

**The seven clips**

| Check | Result |
|---|---|
| Clips in | six new; only biovump changed; no other clip moved; none missing anywhere |
| check:audio | none of the seven on a FAIL line; 198 older ones as before |
| gra, ki, ther, li | the same sound as the samples in studio-code/S-474 (match 0.99 or better) |
| biovump, microplish, clugmeter | 1.09, 1.38 and 0.91 seconds, no clipped end. **Only Mr. Scott's ear can say they are right.** The offline listener could not tell the old wrong biovump from a good one, so its answer was thrown out |
| [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) | rebuilt: "Changed only" shows exactly these seven, at both sizes |

**The code**

| Check | Result |
|---|---|
| Lint, build | pass; the live site was published after this sync |
| S-469 to S-471 against studio-code | the same, byte for byte, in every file but the engine, which S-472 restyled |
| S-472, the whole change read | drawing only; no damage, range, timing, target or number moved |
| `s465_466.test.mts` with clips; `s469_471.test.mts` | 13 of 13; 9 of 9 |
| Road trap on the crossing (`later_pass.mts`) | Null Field only, of 38 levels |
| Older levels, saved plans on a6ea232 and this build | 37 levels, 1,196 battles, 0 different |

**Played in the browser**

| Check | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, placement, waves (a) | 19 of 19 | 19 of 19 | 19 of 19 | 19 of 19 |
| Photon Spire, Null Swarm, Mirror Knight, crossing trap (b) | 17 of 17 | 17 of 17 | not run | not run |
| Scout report and Intel cards (c) | 6 of 6 | 6 of 6 | not run | not run |
| Rule cards, tiles, battle order | 30 of 30 | 30 of 30 | not run | not run |
| Phrase cards by tap; by mic (a stand-in answers) | 11 of 11; 10 of 10 | 11 of 11; 10 of 10 | not run | not run |

**The looks (S-472)**, 1366 x 768

| Check | Result |
|---|---|
| The chain, plain, Web and Arc, normal and calm | 14 of 14: a quarter second, no shake, no flash |
| Null Swarm and Mirror Knight falls | 0.57 and 0.63 seconds, no shake, no flash; calm motion fades in place |
| Null Swarm walking | reads as one flash in 3.5 seconds; the older Tomb Swarm reads the same on that stretch, and a swarm standing still reads none. It is the road behind them |
| Drawing time, 16 new creatures and 3 spires against 16 older ones | the same (0.5 to 0.6 ms a frame here) |
| The swarm on the pale road and on the rock | easy to see |

**Balance on the built level** (the saved plans give exactly the stage 1b numbers)

| Check | Result |
|---|---|
| Expert, 95% reader, 40 rolls | A 36, C 26, E 21, careless B 0 |
| Easy, Normal, Hard, 8 rolls | A, C and E 8 of 8 each; B wins Easy only |
| Ground-hold check, 30 walls | passes |
| Intel cards plan | Easy 8, Normal 8, Hard 4 of 8 |
| Robot, floor alarm only | Easy 89.8% (4 seeds), Normal 66.8% (8 seeds), Hard 26.2% (8 seeds; 27.1 at stage 1b, accepted there) |
| Test Plan alarms | six "required tower" alarms on Hard, all answered: see below |

The six alarms come from one robot seed. Plans that win Hard 8 of 8 already do without the Frost Totem (A, C, E), the Flamethrower (A, E) and the Photon Cannon (C). With the tower taken out, the worst of plans A, C and E still wins 31 of 40 without the Stone Golem, 38 without the Tide Mortar and 40 without the Cryo Cannon.

**Build C on a scratch copy:** S-473 and S-476 go on together; lint and build pass; `s473_play.py` all pass, `s472_looks.py` p 14 of 14 and part b 17 of 17, each at 1366 x 768 and 1093 x 614.

**Mr. Scott checks by hand:** the seven clips on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html); then, after Build C, the play in N8 of [his list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md).

**New tools:** `tools/studio-tests/w8l2/s472_looks.py`, `tools/studio-tests/w8l2/s476_contrast.py`, `tools/studio-tests/old_new_plans.mts` (older levels, two builds, any number of shards).

---

## Test 212: Mr. Scott's listening and mic sample for Null Field (Studio a6ea232, December 27)

S-474 is not synced yet, so the game is the one from Test 211.

**Ranked**
1. **(Rank 3, fix is S-475) The clip for the made-up word "biovump" is wrong.** The other 173 new clips are good by his ear.
2. **(Rank 4, watch) Two of 14 right readings on the mic were not accepted**, one "telegram" and one "telepathic". Both words passed on his other tries. No rule change on two readings.

**His mic sample** (19 readings of nine tele- and auto- words, mic test page):

| Reading | Result |
|---|---|
| Said right (14; two telegram passes he did not mark) | 12 accepted, 2 not |
| Said wrong on purpose (telepone, telebrath, telenope, "eto", "itomatic") | 5 of 5 caught |

Saved in `tools/studio-tests/mic-fixtures/2026-12-27.json`. The other three locks were not in the sample.

**Learning cards:** the eight new lines are good. **The two-letter blend sounds are accepted as they are** (Mr. Scott, Dec 27: a little short, fixed several times already). Do not raise them again.

**Learning card page fixed.** The blend card has 21 sounds with their own OK buttons, and marking them never marked the card, so it stayed on "not marked". Now the card turns OK when every sound is OK, the card's own OK marks every sound that is left, and a line counts them. Marks already made are kept. Tested at 1366 x 768 and 1093 x 614.

---

## Test 211: the Null Field Words batch passes; six clips are missing; three sound pages rebuilt (Studio a6ea232, December 26)

S-465 to S-468 are synced. All of `src/` is the same, byte for byte, as the prewritten code. Limits: no audio by ear, no real mic, no Chromebook.

**Ranked**
1. **(Rank 2, fix is S-474) Six clips are missing.** AI Studio left them out after five tries: the made-up words microplish and clugmeter (clugmeter is also a tap choice on two others), and the parts gra, ki, ther and li. The computer's own voice says them until then, and it may say them wrong. The parts are heard in photography, biography, geography, autobiography, kilometer, thermometer, geothermal and millimeter. Sure.
2. **(Rank 4, watch) 26 of the 174 new clips have about a quarter second of near silence before the word** (photograph, auto, geology, film). The same share of older words2 and words clips has it (168 of 1,261 in words2), and Mr. Scott has not marked it wrong. If a tap ever feels slow, tell Claude: it can be fixed by changing numbers only, with no new recording. Sure of the measurement, not of how it feels.

| Check | Result |
|---|---|
| Lint, build | pass |
| Code against studio-code S-465 and S-466 | identical |
| `s465_466.test.mts` with clips | 13 of 14; the one miss is the six clips |
| Saved mic answers of older words | 25,946 scored, 0 different |
| Null Field in the browser, 1366 x 768 and 1093 x 614 | phrase by tap 11 of 11, mic 10 of 10, cards 29 of 30 at both; the one miss is the six clips |
| Phrase card, largest text, 1366 x 650 and 1093 x 500 | 11 of 11 at both |
| S-469, S-470, S-471, S-473 on this build | every edit still fits |

**The sounds**

| Check | Result |
|---|---|
| Clips in | 92 of 98, then 82 of 82, and all 8 rule lines |
| Older clips | none moved, none changed; words/ is closed |
| Extra talking | none; the longest word is 1.76 seconds, the longest phrase 3.4 |
| Offline listener, each phrase against the other choices on its card | 48 of 48 right |

**Pages rebuilt (stage 4)**, each checked in a browser at both sizes, no console errors:

- [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html): Null Field phrases, word parts, card words and level words. Changed only shows exactly the 174 new clips. The six from S-474 will join them by themselves.
- [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html): Null Field is on top. Seven saved robot readings gave the right answer, 7 of 7.
- [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html): the eight new cards are on it.

**Not run:** the map edges and balance. The level stands on the Rift Edge map until S-470.

**Mr. Scott checks by hand:** the new clips (listening page) and the eight new rule lines (learning card page).

---

## Test 210: Null Field stage 2, the code is written and tested; prompts S-465 to S-473 (Studio 9656c90, December 26)

Studio 9656c90 adds the three Null Field sprites (art only). All three match the [World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md). Lint and build pass. Everything below ran on a scratch copy; nothing is in the Studio yet. Limits: robot voices only, no audio by ear, no real mic, no Chromebook.

**Ranked**
1. **(Rank 3, fixed in S-470) A road trap could not stand on most of the crossing.** The game counts the nearest pass of the road, and the first pass is in the quarter of the road next to the rift, where no trap may go. A student who thinks "the crossing is the best spot" would have been told no. Sure (seen in the game and in the Lab).
2. **(Rank 4, worked around) Scout reports for Waves 3, 5 and 7 never open on a seven-wave level.** Battle orders take those waves. The same is true on Rift Edge and older levels. Null Field's three most useful reports sit on 2, 4 and 6. Sure (read in the code, seen in the browser).
3. **(Rank 4, left alone) The Arc Lance, Drone Bay and Shock Trap still aim at a Null Swarm** and waste the shot. The health was set that way.
4. **(Watch) One robot reading in six of a Greek word opens the Sound check** though it was right. These are the long words. Mr. Scott's own 10 words on the mic will say more than robots can.

| Check | Result |
|---|---|
| Lint, build, edit files against the tested files (S-465, 466, 469, 470, 471, 473) | pass |
| Words: decodable and classroom-safe, 76 words, 48 orders, 16 phrases, 6 reports | 0 flags |
| `s465_466.test.mts`; again on the finished level | 13 of 13; 12 of 12 |
| `s469_471.test.mts` | 9 of 9 |
| Robot voices, 64 words: right readings | 304 pass, 61 Sound check, 12 miss, of 377 |
| Another real word read instead; first part left off | 3 of 560 pass; 0 of 69 pass |
| Phrases: right readings pass; wrong readings caught | 55 of 64; 62 of 64 |
| Older mic readings, old code against new | 25,946, 0 different |
| Words in the browser (cards, tap, mic) | 29, 11 and 10, all pass at 1366 x 768 and 1093 x 614 |
| World in the browser (a, b, c) | 19, 17 and 6, all pass at both sizes |
| Rift label and Anchor badge at 1366 x 650 and 1093 x 500 | clear of the road |
| Built level against the level the health was set on | 64 battles, 0 different |
| Ground-hold check on the built level | passes |
| Older levels against their saved plans | 37 levels, 1,196 battles, 0 different |
| Tower ground: `spot_check.py`; `engine_grid.py` | 0 of 42 refused; 2 rounding points |
| `later_pass.mts`: where the crossing rule changes a trap spot | Null Field only, of 38 levels |
| Start fresh button (`s473_play.py`) | 11 of 11 at both sizes; the game is then the same as in a new browser |

**Mr. Scott checks by hand:** the Done when lists on the [prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

---

## Test 209: the Null Field map is synced and traced (Studio 19af795, December 26)

Art only: one picture (`map_w8_l2_null_field_1798314298586.jpg`, 1400 x 782, 146 KB) and a log line. It is not wired into a level, so nothing was played in a browser. Lint and build pass.

**Ranked: nothing open.** The painting matches every line of its check list on the [World 8 art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W8.md): one rift, one road, one flat crossing, a closed loop of open rock, the black glass clear of the road, a pale road on middle grey brown rock, no bridge, no text. Traced: [picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-traced.jpg). Health on it: [brief, section 1b](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md).

**Mr. Scott checks by hand:** nothing.

---

## Test 208: S-462, S-463 and S-464 are synced and pass (Studio e6c1ffb, December 26)

Mr. Scott ran the three prompts, synced, and reports they pass his listen test. Claude's check of the synced build agrees. Limits: no audio by ear, no real mic, no Chromebook.

**Ranked: nothing open from this batch.** Test 206 problems 3, 5, 8 and 9 are closed. Problem 10 (room talk) is better and stays on watch: a loud room still needs the tap on the button.

| Check | Result |
|---|---|
| Lint, build | pass |
| S-463 and S-464 against studio-code | `speech.ts`, `sealReading.ts`, `phraseCard.ts`, `PhraseCard.tsx` and `audio.ts` are the tested files, byte for byte; the scout report card has the preload effect |
| `s463_mic.test.mts` on the synced build | 9 of 9 |
| `s463_quiet.test.mts` | passes |
| Phrase card in headless Chrome, 1366 x 768 and 1093 x 614 | 8 of 8 at both |
| Hear with one download in four failing (`s464_hear.py`) | 38 of 38 words heard |
| S-462 (`s463_464/s462_look.py`) at 1366 x 768, 1093 x 614, 1366 x 650, 1093 x 500 | the report hint is 14 px, bold, with the speaker icon; the question has a Hear button and the hint under it; Hear reads the question and a second press stops it; no page scroll; also with the report hidden at 1093 x 500 |
| Console | clean (the one "not found" line is Claude's test server, which has no speech checker) |
| BUILD.md | the three new lines are in |

**Rift Edge is closed with no condition left.** No problem ranked 1 or 2 is open, so World 8 Level 2 can build when its batches are ready.

**Still open, low rank:** Test 206 problem 6 ("invent" on the word mic) and problem 12 ("Final wave" at a bonus wave). **Still to do:** golden plans for Worlds 4 to 7 with robot v3.3.

**Mr. Scott checks by hand:** nothing new. If a phrase read ever again loses its first word or ends with "The mic could not check that one", tell Claude what was on the screen.

---

## Test 207: the mic and sound fixes are written and tested, and Rift Edge is closed (Studio 7c82bbf, December 26); prompts S-463 and S-464

No new sync: the Studio is still 7c82bbf (lint and build pass). This test is about the fixes for Test 206, problems 5, 8, 9 and 10. The code was written and tested on a scratch copy and waits in [studio-code/S-463](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-463) and [studio-code/S-464](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-464). Limits: robot voices only, no real mic, no audio by ear, no Chromebook, no real TV. The speech checker was reached directly this time, so the robot readings were scored by the real checker.

**Ranked (all four have a fix written; none is in the game until S-463 and S-464 are run)**

1. **(Rank 2, cause proven with robot voices, fixed by S-463) A phrase read lost its first word when the reader spoke at the press** (Test 206, problem 5). Two robot voices read the 16 Rift Edge phrases through the game's own recorder and the live checker. Speaking at the press, the build in the game passes 0 of 32 and loses the first word 32 times. With the fix it passes 30 of 32 and loses the first word 0 times. The fix keeps the half second that was thrown away, and the card opens the mic when it shows, so the mic is ready before the press.
2. **(Rank 2, a real fault found and proven; likely the cause of his two cases; fixed by S-463) "phrase: no-mic" on a good read** (Test 206, problem 9). Test 206 said this note means the mic did not open in 10 seconds. That was wrong. The 10 second alarm also fired when the mic had opened, the read was over and the checker's answer came after the 10 second mark. A phrase read that waits 4 seconds of quiet and then sends itself ends 8 to 10 seconds after the press, so a slow answer lands right on the alarm. His internet was slow that day, which makes a late answer more likely. Shown in a test: read over at 8 seconds, answer at 12, the old build says no-mic and the new one scores the read. The Rift Seal and Rift Scan had the same fault and get the same fix. S-463 also makes the phrase read borrow the Forge's open mic (no close and reopen) and ask again when a mic request gets no answer in 4 seconds.
3. **(Rank 2, reproduced, fixed by S-464) A word whose sound fails to download was skipped in silence** (Test 206, problem 8). With the fix a failed download is tried twice more, a backup voice says the word if all three fail, and a scout report fetches its clips when the card opens. Hear on a 38 word report: one download in four failing, 38 of 38 words play (31 before); every other one failing, 38 of 38; every one failing, the browser's voice says all 38.
4. **(Rank 3, made better by S-463, not gone) Room talk keeps a phrase read from sending itself** (Test 206, problem 10). Quiet is now judged against the reader's own voice. In the test a second voice talked the whole time: the old build sent itself only when that voice was under about 5% of the reader's loudness, the new one up to 10%. A louder room still needs the tap on the button, which the card already asks for. Claude kept the line low on purpose: a higher one could cut off a student who goes quiet on a hard word. No test read was cut off (a 3 second stop, a knock on the desk, a reader who drops to a third of the loudness, a soft reader).

| Check | Result |
|---|---|
| Lint, build (scratch copy with both fixes) | pass |
| The edit files against the tested files | the same, all six files (`apply_edits_check.py`) |
| Robot voices, first word (`s463_first_word.mts`, 192 readings, about 11 cents) | at the press: old 0 of 32, new 30 of 32; 0.3 seconds after: old 1, new 30; 0.8 seconds after: old 30, new 30. The two misses are a robot's "a concrete wall" |
| Mic opening and closing (`s463_mic.test.mts`) | new 9 of 9; the old build passes 4 of the same 9 |
| Room talk (`s463_quiet.test.mts`) | passes; numbers in problem 4 |
| The Rift Seal read | unchanged (same recording length), apart from the alarm fix |
| Phrase card in headless Chrome, 1366 x 768 and 1093 x 614 | 8 of 8 at both, console clean |
| Hear with failing downloads (`s464_hear.py`) | 38 of 38 heard in all three cases |

**Decided (Claude):** when a clip cannot be downloaded after three tries, the browser's own voice says the word. A plain voice is better than a silent word, and it is the backup the game already uses for a word with no clip. The 4 second wait stays. The phrase button says "WAIT..." while the mic opens.

**Rift Edge is closed (stage 9).** Mr. Scott has played Normal, Hard and Expert and read phrases and words on the mic. Health 0.12 / 0.30 / 0.40 / 0.38 with 10% more creatures on Expert. Golden set saved on Studio 7c82bbf with robot v3.3 (`tools/studio-tests/golden_7c82bbf_w8l1.json`): robot's best plan Normal 20 of 20, Hard 18, Expert 19. His exact buy order is not known, so the Lab keeps plan A as the saved best plan. **One condition:** problems 1 to 3 above are ranked 2 and stay open until S-463 and S-464 are built and tested, so the World 8 Level 2 Words batch is not run before they pass. The brief does not wait for them.

**Not done:** new golden plans for Worlds 4 to 7 with robot v3.3 (the older sets were saved with the Lab's old Mega Forge pay). Test 206 problem 6 ("invent") and problem 12 ("Final wave" at a bonus wave) are open, rank 3 and 4.

**Mr. Scott checks by hand, after S-463 and S-464 are in:** the short Done when lists of both prompts, with a headset. They are the first real-voice test of these fixes.

---

## Test 206: S-459 to S-461, and Mr. Scott's Normal play on the published site (Studio 7c82bbf, December 26); prompt S-462

S-459, S-460 and S-461 are synced and all three pass. Mr. Scott is playing Rift Edge on Normal in Chrome on the published site and sent four things about a phrase card and a scout report. Limits: no audio by ear, no real mic, no Chromebook; Claude's browser cannot hear, it can only see that a sound was started.

**Ranked**

1. **(Rank 3, not reproduced, cause not known) The mic dropped one phrase read, and the first tap on "Jets" was silent.** On "the impact of a blast" his first read was scored (two words amber). His second ended with "The mic could not check that one" and the note "phrase: no-mic". In the code that note has one cause on a computer with a mic: **the mic did not open within 10 seconds.** The third read worked. Then on the scout report the first tap on "Jets" played nothing, and it played after he had used Hear. In Claude's browser the same tap starts the "jets" clip in about a tenth of a second, twice in a row, with no error, so the game's sound code is doing its job. Both troubles came right after the mic was used, and he also reported music stopping and weapon sounds going wrong "a wave or two in" (Test 205). **Claude's best guess: a wireless (Bluetooth) headset.** When a browser opens the mic, such a headset switches to its call mode: sound cuts out for a moment, music turns thin or stops, and the mic can be slow to open. A wired headset does not do this. Not proven; it needs his answer about the headset.
2. **(Rank 3, sure, Mr. Scott decides) The report's Hear button reads at about 75 words a minute, one word at a time.** It plays each word's own clip with a short gap: 38 clips, 27.6 seconds of sound and 2.9 seconds of gaps for this report. A person reading aloud runs near 150. It works, and the lit word helps a student track. As a model of reading it is the opposite of what the phrase cards teach (read the words in one group). The real fix is one recorded clip for each report, read the way a person would say it: 93 reports in the game, about 3,400 words, about 25 minutes of sound, in a new sound pack. That costs voice credits, so it is his call. Closing the gaps alone would gain about 10% and is not worth a prompt.
3. **(Rank 3, sure, fixed by S-462) The question screen does not say that words can be heard.** A tap on a question word works and each choice has a speaker button, but there is no hint line and no Hear button. The report's own hint line is small. S-462 makes the hint plain on both and adds a Hear button to the question.
4. **(Rank 4, sure, no change) After the mic fails to open, the card says "Use the sound choices below" while SAY IT still works.** He pressed it a third time and it did. Left alone until the cause of problem 1 is known.

| Check | Result |
|---|---|
| Lint, build | pass |
| S-459 | one line: Rift Edge Hard 0.4; the comment and the BUILD.md line are in. Played by Mr. Scott at this number (Test 205) |
| S-460 against studio-code | `sim.ts` and `labTypes.ts` the same, byte for byte; `s460.test.mts` 5 of 5 (base 0aa880a) |
| S-461 against studio-code | `loadoutGroups.ts` the same; `s461.test.mts` 9 of 9 |
| The Loadout on Rift Edge at 1366 x 768, 1093 x 614, 1366 x 650, 1093 x 500 | eight headings in order (Light, Blast, Zap, Shots, Slow, Acid, On the road, See hidden), 16 px Lexend; 27 defenders; the window stays on the screen and scrolls inside itself; no sideways scroll; no console error |
| A tap on a defender in the Loadout | picks it, closes the window, puts it on the bottom bar |
| A level with six or fewer defenders (W1-L1) | no Loadout button, as before |
| A tap on "Jets" in the scout report (fresh page) | two small fetches from words2 (both answered), the clip starts 0.12 seconds after the tap; a double tap restarts it; Hear starts a word every 0.6 to 0.9 seconds |

**Decided (Mr. Scott, Dec 26):** problem 2 is closed. Hear stays word by word; no recorded clips for the reports.

**Added later, Dec 26 (Mr. Scott's phrase reads; code read only, the speech checker cannot be reached from Claude's computer).** His headset is wired, so the wireless headset guess in problem 1 is ruled out. New report: three phrases marked amber words he read correctly, and every amber word was at the start of its phrase: "the impact" in "the impact of a blast", "a" in "a subway under the camp", "transmit" in "transmit the next report".

5. **(Rank 2, likely, not proven) A phrase read loses its first half second or more.** After SAY IT is pressed the mic opens, then `sealReading.ts` spends 0.5 seconds learning the room noise (`settleMs: 500`) and throws that sound away. Only then does the card say "Read the whole phrase." A reader who starts speaking at the press loses the first word or part of it. This fits all three reports. "a" can only go amber when the checker did not hear it at all (`phraseMisses` lets small words pass unless they are skipped), so saying it with a short or long a could make no difference. It matters for students: a correct read is marked wrong, and they will start speaking at the press just as he did. Fix to prewrite and test with robot voices: keep the settle sound as lead-in, or hold the button on "Wait" until listening starts. The hand check: wait for "Read the whole phrase." before speaking. If the first word stops going amber, this is the cause.
6. **(Rank 3, cause not known) The single word "invent" on the mic passed only when said with a pause, "in, vent".** This is the Forge's word check, a different path from phrases. Not tested.
7. **(Sure, no change) Slow internet is not the cause.** The whole recording is sent after the read ends. A slow or dropped connection gives "The checker missed that one" or a switch to the sound choices; it cannot turn a word amber.

8. **(Rank 2, sure, reproduced) A word whose sound does not download is skipped with no sound and no second try.** Mr. Scott: Hear read a report and dropped "faster" and "last". Both clips exist. Each word's sound is fetched from the internet at the moment it is needed (`loadSpriteClip` in `audio.ts`), and a failed fetch returns nothing, so Hear moves on to the next word and a tap plays silence. Claude's test (`tools/studio-tests/t206/hear_drop.py`): with one in four clip downloads made to fail, Hear played 31 of 38 words and dropped 7, with no error shown and no backup voice. This also explains the silent first tap on "Jets" (problem 1). His internet was slow that day; a classroom of Chromebooks on school Wi-Fi will see the same. Breaks the rule "every word can be heard" when the connection is weak. Fix to prewrite: try a failed download again (twice, a short wait between), and fetch a report's clips when the card opens so Hear does not wait on the network word by word.

9. **(Rank 2, seen twice, cause not proven) The mic does not open for a phrase read within 10 seconds ("phrase: no-mic").** Second time, Dec 26: "transport a big cannon", first press, wired mic. The next press opened and the phrase passed first try. Both times the mic had just been in use (a word read, or an earlier phrase read). `startSealRead` lets go of the Forge's open mic and asks the browser for a new one in the same moment; Claude's guess is that the browser sometimes stalls on that second request. Fix to prewrite: use the mic the Forge already holds open for the phrase read, with no close and reopen, and on a stall try once more before sending the student to the sound choices. **The hand check for problem 5:** on that second press he waited for "Read the whole phrase." and the first word "transport" was clean. One read, in favor of problem 5's cause.

**Problem 5 is confirmed by Mr. Scott's hand check (Dec 26).** He waited for the prompt on three phrases and all passed first try ("intersect at the camp", "intercept the last wraith", "connect the two roads"). He then spoke at the press on "a subway under the camp" and got "a (skipped)". He waited on the same phrase and it passed. Cause: the discarded half second. Now ranked 2, sure.

10. **(Rank 3, sure of the cause from the code, not tested) With a TV on, a phrase read does not send itself.** The card sends the recording after 4 seconds of quiet (`PHRASE_QUIET_MS`, `PhraseQuiet` in `phraseCard.ts`). TV talk counts as voice, so the quiet never comes and the reader must tap the button. A classroom has the same kind of noise. The button works, and the card says "Tap the button when you are done." Mr. Scott, later the same day: he had not known the wait was 4 seconds, so some of what he saw was the design at work. The 4 seconds stays (Claude's call: a reader who stops to work out a word must not be cut off). To look at with the other phrase fixes: judge quiet against the reader's own loudness, so sound far below the reader's voice counts as quiet.

11. **(Sure from the code, no change, Claude's call) A phrase read took "explode" said with a long e at the start ("ee-xplode").** `PSAME` in `sealReading.ts` counts the long e sound as a match for short i. That is on purpose: many Spanish speakers say short i that way, and the first vowel of "explode" is weak in everyday speech. Phrase cards check smooth reading of words already taught; the single word check in the Forge is the strict one. Reopen if a phrase takes a clearly different word (for example "bit" read as "beat" where both are real words in the list).

**Mr. Scott's Normal play, Rift Edge (Dec 26): a win, 3 stars, Anchor 20 of 20, all three bonus waves cleared with one upgrade and no reading.** 70 words, 81% on the first try, most on the mic. Build: Chrono, Prism, Ion Beam, Drone Bay, Radar, Orbital Laser, Sentinel Lens. He read like the Lab's Hard reader (80%); the Normal reader is 60%, so this play was easier than a Normal student's will be. **Normal stays 0.30 (Claude).** Normal is the forgiving setting by design (headroom above 2 on every level), and a full Anchor for a strong reader on Normal is the expected result. Stage 8 (Play) is done for Rift Edge: Normal, Expert and Hard are all played.

12. **(Rank 4, not found in the code, needs his answer) He heard "final wave" spoken as the bonus rounds began.** The recorded "Final wave" line is tied to the real Final Wave only (`battle.finalWave`); a bonus wave speaks "Wave" and its number (`battle.waveStart.N`), so Bonus Wave 1 is announced as "Wave 1", which is a small oddity of its own. Claude cannot hear the game. His answer: when the bonus wave launched. Claude's test (`tools/studio-tests/t206/bonus_voice.py`, launching with the Send path): Bonus Wave 1 fetched the clips "Wave" and "1", Bonus Wave 2 fetched "2", and "Final wave" was never fetched. Not reproduced. Not tried: a bonus wave launched by reading the last word, which is how he launched it.

**Not done:** new golden plans for Worlds 4 to 8 with robot v3.3. **New tools:** `tools/studio-tests/t206/scout_tap.py`, `tools/studio-tests/t206/loadout.py`.

**Mr. Scott checks by hand:** the answers Claude asked for (headset; Hear recording).

---

## Test 205: Mr. Scott's Hard win on Rift Edge, and a check for drift (Studio 0aa880a, December 26); prompts S-459 and S-460

Mr. Scott won Rift Edge on Hard with the Anchor at 20 of 20 and said the levels are drifting easy again, or at least this one was. S-458 is synced and passes. Nothing was played in a browser this time: this is all Lab work on a scratch copy. Limits: no audio by ear, no real mic, no Chromebook, and Claude does not know his exact buy order.

**Short answer.** He is right about Hard. A good build wins Hard with a full Anchor on every level of Worlds 5 to 8, and the room to spare has grown from World 5 to World 7. Rift Edge Hard goes from 0.36 to 0.40 (S-459). Expert has not drifted. A second find points the other way: the Lab pays more for a Mega Forge than the game does, so its Expert numbers in Worlds 7 and 8 were too kind (S-460 fixes the Lab).

**Ranked**

1. **(Rank 2, sure) The Lab pays a Mega Forge more than the game.** The game adds a flat 115 crystals in every world. The Lab multiplied it by the world's reading pay, so 231 in World 8. A reader at 95% gets about four Mega Forges a level, so the Lab's Expert reader had about 460 more crystals than a real student. Rift Edge Expert 0.38 with a 95% reader, 40 rolls: plans A, C, E win 39, 36, 38 in the Lab and **27, 9, 25 with the game's pay**. A reader who never misses (Mr. Scott) wins 37, 30, 39. Other levels hit: Overlord Spire 38 to 26, Titan Forge 37 to 33, Keeper Throne 40 to 35. Worlds 1 to 3 are not touched (their pay scale is 1). Hard and Normal barely move. Fix: S-460, Lab only. **No Expert number changes now**; Mr. Scott's own Expert plays stand, because he played the real game.
2. **(Rank 3, sure) Hard is a walkover for a good build, and more so in Worlds 6 and 7.** Hard is set so the robot's middling plans win 40 to 50%. That number has stayed steady, so the Lab never showed a drift. A new measure does: how many times harder the creatures could be before the level's best saved plan wins only half its rolls ("headroom", 80% reader). World 5: 1.47, 1.42, 1.36, 1.70, 1.51. World 6: 1.36, 1.73, 1.67, 1.80, 1.42. World 7: 1.56, over 2, 1.92, 1.60, 1.80. Rift Edge: 1.63. The robot has more towers to choose from each world and picks among them poorly, so holding its win share steady has let Hard slide for a player who plans well. Part of the rise is that World 7 plans were tuned by a search and World 5 plans by hand; Claude cannot split the two.
3. **(Rank 3, sure, fixed by S-459) Rift Edge Hard at 0.36 is too soft.** Claude set it at a 47% robot share; World 8 belongs at the low end of the Hard range (50 to 36%). At **0.40** the robot wins 38.2% (four seeds), smart plans A, C, E win 40, 39, 39 of 40 with the 80% reader (39, 39, 37 with the game's Mega Forge pay), the careless plan still wins 0, and Rule 3 holds (without the Ion Beam 12.2 under, limit 15; Photon Cannon 1 under). Headroom drops to 1.47, World 5's level. At 0.44 good builds lose 3 to 7 rolls of 40, which is too much for Hard.
4. **(Rank 4, sure, no change) Expert has not drifted.** Headroom for the best plan with a 95% reader: World 5 1.10 to 1.25, World 6 1.20 to 1.58, World 7 1.15 to 1.32, Rift Edge 1.21. With the game's pay and a reader who never misses, the best plan keeps the Anchor at 17 to 20 on most levels of Worlds 6 and 7 and at 14.8 on Rift Edge, which makes Rift Edge the tightest Expert since Cinder Gate.
5. **(Rank 4, read in the code, no change) Words read while a wave is running all pay in full**, even after the next wave is earned; the Lab reads none during a wave. Waves here last 20 to 30 seconds with a good build, so a student on the mic reads 3 to 5 words in that time and gains nothing extra. The Playtest button can add a word a second. With one press a second, Claude's guess at his build went from 0 wins of 40 to 29. If he presses during waves, his crystals run far ahead of a student's.

**His build.** Read from his picture: a Poison Fog and a Sonic Cannon at the first corner of each road, three Drone Bays, a Radar Tower, a Gamma Ray and an Ion Beam. Claude's guess at the buy order loses in the Lab, so the order matters. A search limited to those six towers found builds that win Hard 0.36 on 40 of 40 and 39 of 40 fresh rolls with the Anchor at 19 or more, at 80% and at 100% reading. The Lab agrees with him: that build is strong, and Hard gives it no trouble.

| Rift Edge Hard, 40 rolls | 0.36 | 0.40 | 0.44 |
|---|---|---|---|
| Plan A, 80% reader (game pay) | 40, Anchor 19.6 | 39, 17.5 | 37, 14.6 |
| Plan C | 40, 13.7 | 39, 12.2 | 35, 9.4 |
| Plan E | 40, 19.3 | 37, 17.1 | 34, 12.1 |
| Best six-tower build, 80% reader | 39, 18.6 | 36, 14.7 | 33, 9.8 |
| Best six-tower build, reader who never misses | 40, 20.0 | 40, 19.6 | 40, 16.1 |
| Robot's winning plans, four seeds (Lab pay) | 46.8% | 38.2% | 29.5% |

**Later the same day (Mr. Scott).** He won Rift Edge on **Expert with the Anchor at 2 of 20**: "that was tough so it is pretty good I think." **Expert 0.38 is played and locked.** His build in the picture: Stone Golem and Gravity Snare on the first road with Spike Pits and Poison Fog, four Ion Beams, a Prism Tower, a Radar Tower, a Chrono Tower. It matches the Lab with the game's pay (a reader who never misses wins, with little to spare). He also said he may have read during the wave on his Hard win, so that win had more crystals than a student would have (problem 5) and overstates how easy Hard is. The case for Hard 0.40 rests on the Lab rows above, which use no reading during a wave, so S-459 stands. He tries it first on his dials: Hard, Creature health 111%, with no reading while creatures are on the road. He asked for the Loadout window in groups: prompt S-461.

**Hard at 0.40, played (Mr. Scott, Dec 26).** With the Hard dial at 111% and no reading while creatures were on the road, he won with the Anchor at 1 of 20: "perfect, I could have done better but I was slow to put in anything to kill the spiders." **Hard 0.40 is played and locked.** His build: Prism Towers, Ion Beams, Rail Turrets, Laser Turrets, two Shock Traps, two Radar Towers. A close win at 0.40 with clean play also says most of the ease he felt came from the words read during waves. So Claude now advises leaving Hard alone on the eight Worlds 6 and 7 levels unless he plays one on Hard the same clean way and finds it easy. The headroom check stays for new levels.

**S-458:** passes. words2 has 1,261 clips (1,260 before), the one new clip is syl:ma at 0.49 seconds, no other clip moved, no code changed, lint and build pass. Moved to the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). Not heard by ear.

**Not done:** the Hard numbers of the eight levels in Worlds 6 and 7 with headroom over 1.55 are unchanged. That is a question for Mr. Scott (closed levels). Tools: `tools/difficulty/headroom/`, `tools/studio-tests/s460/`, `tools/power-plan/step9w8l1/` (README, Dec 26).

**Mr. Scott checks by hand:** the "ma" tile in "submarine"; Rift Edge on Expert, and tell Claude if it is too hard or too easy.

---

## Test 204: Rift Edge stage 7, S-456 and S-457 (Studio 0fd7bfc, December 25); prompt S-458

Both prompts are on GitHub and live. S-457 passes. S-456 passes for four of its five clips. **Rift Edge is ready for Mr. Scott to play (stage 8).** Limits: no audio by ear, no real mic, no Chromebook.

**Ranked**

1. **(Rank 4, sure, fixed by S-458) The "ma" tile in "submarine" has no clip.** The voice failed "muh" five more times. It is the only missing sound in the level, and until then the computer's own voice says that one tile. S-458 cuts "muh" from the game's own "mub" clip, with no credits. The vowel measures as a steady short u; Mr. Scott's ear decides ([sample](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-458/ma-sample.wav)).
2. **(Rank 4, known, no change) On a full screen the label still touches a hulk's shoulder** for 6.5% of the first road, as measured in Test 202. No health bar is covered.

| Check | Result |
|---|---|
| Lint, build | pass; the live site serves this build |
| S-457 against studio-code | the same, byte for byte; BUILD.md lines and log entries are in |
| Clips changed | "dispute" (now 0.84 s, was 6.37); new: insult 1.15 s, tents 0.92 s, transblap 1.12 s; no other clip moved |
| `s447_449.test.mts` with clips | 11 of 12; the miss is syl:ma |
| `s452_454.test.mts` | 7 of 7 |
| The Rift label over the roads | 0% on both roads at 1366 x 650 and 1093 x 500; 6.5% and 0% at the two full sizes |
| Edge color | Worlds 6, 7 and 8 have their own dark color; World 1 keeps its green |

| Played in the browser | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, placement, waves (a) | 19 of 19 | 19 of 19 | 19 of 19 | 19 of 19 |
| Photon Cannon, Rift Wraith, Void Hulk (b) | 15 of 15 | 15 of 15 | not run | not run |
| Scout report and Intel cards (c) | 6 of 6 | 6 of 6 | not run | not run |

The listening page plays the live sounds, so it needs no rebuild: "dispute" and the three new clips play there now. No speech code changed, so the mic test page stands. Balance was not run again; no number changed.

**Mr. Scott checks by hand:** "dispute", "insult", "tents" and "transblap" by ear; then Normal and Expert, 10 words and 5 phrases on the mic.

---

## Test 203: the Rift Edge looks, S-455 (Studio 788dbb5, December 25)

S-455 passes with nothing to fix, and it is live. S-456 and S-457 have not been run yet (Mr. Scott). Limits: no Chromebook.

| Check | Result |
|---|---|
| Lint, build | pass |
| The whole change, read | drawing only, one code file; no damage, range, timing, target or number moved |
| The light (plain, Burst, Lance; normal and calm motion) | 14 of 14: leaves the cannon mouth; the ring ends at the exact blast edge in half a second; calm motion is one thin still ring; no flash, no shake |
| Rift Wraith | 8 of 8: at most 4 wisps, none in calm motion; steady edge when solid; falls into mist in 0.63 seconds |
| Void Hulk | 6 of 6: dust at the foot, none in calm motion; crumbles in 0.63 seconds; no shake, no flash |
| Drawing time, 14 new creatures and 3 cannons against 14 older ones | the same (0.3 ms a frame here) |
| S-457 on top of S-455 (scratch copy) | the edits apply; lint and build pass; map and cards 25 of 25 at 1366 x 768; tower and creatures 15 of 15 at 1366 x 768 and 1093 x 614; the label is clear as in Test 202 |

Looked at by eye: right-facing cannon only. The left-facing start point is the same code mirrored.

**New tool:** `tools/studio-tests/w8l1/s455_looks.py`.

---

## Test 202: Rift Edge stage 6, and Build C (Studio 25f4324, December 25); prompt S-457

Rift Edge passes its stage 6 test for the map, waves, new tower and creatures (S-452 to S-454). Health does not change. **S-455 and S-456 are not on GitHub or on the live site, so they are not tested.** Build C is one small picture prompt, [S-457](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md). Limits: no audio by ear, no real mic, no Chromebook.

**Ranked**

1. **(Rank 2, sure) S-455 and S-456 did not arrive.** The newest Studio commit holds S-452 to S-454 only. There is no log entry for either one, and the word file is the same as before (1,257 clips). The "dispute" clip Mr. Scott marked wrong is the old six second take, and S-456 is its fix. No new prompt is needed for it. "tents" is now in a scout report, so until S-456 that word plays in the computer's own voice.
2. **(Rank 3, sure, fixed by S-457) The label "The Rift" covers creatures on the first road.** It hides part of every creature there for 18.5% of the road, and a hulk's health bar on the second road for the same share. Claude chose that spot in S-453. Moved to the bare rock left of the rift: 0% on both roads in the short windows. On a full screen 6.5% of the first road is left, a hulk's shoulder as it leaves the rift; no health bar is covered.
3. **(Rank 4, sure, fixed by S-457) Green strips above and below the map** on a full screen in Worlds 6, 7 and 8. They had no edge color of their own and used World 1's grass green.
4. **(Rank 4, sure, no change) On a full screen the second rift is almost off the left edge.** Only its glow shows. With the browser bars showing it is in full view. Older levels with a rift at the very edge do the same (Siren Reef, Hangar Nine, Rune Hall). Showing more of the map would move the view on every level.
5. **(Rank 4, sure, no change) At 1093 x 500 a hulk's health bar is behind the top bar** for its first steps out of the rift.
6. **(Rank 4, known) A student who follows only the Intel cards wins Hard 2 of 8** (Easy 8, Normal 7). The same as stage 2 and the same shape as Keeper Throne.

**Mr. Scott's listening list:** one wrong, "dispute". He did not mark "a complete wall", "commit" or the clips that start late, so Test 201 problems 3 to 6 are closed.

**The code**

| Check | Result |
|---|---|
| Lint, build | pass; the live site serves this build |
| S-452 to S-454 against studio-code | the same in all 10 code files, byte for byte |
| BUILD.md lines (8) and session log entries (3) | in |
| `s452_454.test.mts` | 7 of 7 |
| `s447_449.test.mts` with clips | 11 of 12; the miss is the clips S-456 records |
| Older levels, saved plans on 833e47f and this build | 36 levels, 1,164 battles, 0 different; level data the same |

**Played in the browser**

| Check | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, placement, waves (a) | 19 of 19 | 19 of 19 | 19 of 19 | 19 of 19 |
| Photon Cannon, Rift Wraith, Void Hulk (b) | 15 of 15 | 15 of 15 | not run | not run |
| Scout report and Intel cards (c) | 6 of 6 | 6 of 6 | not run | not run |
| Phrase cards by tap | 11 of 11 | 11 of 11 | not run | not run |
| Phrase cards by mic (a stand-in answers) | not run | 8 of 8 | not run | not run |
| Rule cards, tiles, battle order | not run | 26 of 26 | not run | not run |

The tap script stopped at first: a scout report now opens before Wave 2 and holds the Forge, as designed. The script is fixed; the game was right.

**Balance on the built level** (every number matches stage 2)

| Check | Result |
|---|---|
| Smart plans, Expert, 95% reader, 40 rolls | A 39, C (no Photon Cannon) 36, E (no Ion Beam) 38 |
| Plans A, C and E, Easy to Hard, 8 rolls | 8 of 8 each |
| Careless plan B | Easy 8 of 8 (Anchor 14); Normal and Hard 0 of 8, Expert 0 of 40 |
| Ground-hold check, 30 walls | passes |
| Test Plans | one alarm, "Photon Cannon on Hard", answered by plan C as before |
| Robot, floor alarm only | Normal 69% (4 seeds), Hard 39% (8 seeds, two of them low), a hair under its 40 to 50 band |

**S-457 on a scratch copy:** the edit file gives exactly the tested file; lint and build pass; part a 19 of 19 at 1366 x 768 and 1093 x 500, part c 6 of 6 at 1093 x 614.

**Still to test after the sync:** S-455 (flash measure, calm motion, drawing cost, the ring against the blast) and S-456 (`clip_scan.py`).

**New tool:** `tools/studio-tests/w8l1/s457_look.py`.

---

## Test 201: the Rift Edge Words batch, S-447 to S-451 (Studio 833e47f, December 25); W8-L1 stages 3 and 4

The code passes with nothing to fix. The sounds need one small prompt, **S-456**: one new clip is badly wrong and four are missing. Limits: no audio by ear, no real mic, no Chromebook.

**Ranked**

1. **(Rank 2, sure) The clip for "dispute" is six seconds of the voice talking.** It says it cannot fulfill the request, and then the word. AI Studio's own check passed it. "Dispute" is a tap choice on the "compute" card, so a student would hear it. No other clip in either word file is longer than 2.2 seconds. Fixed by S-456.
2. **(Rank 3, sure) Four clips are missing** because all five tries failed: insult (a choice for consult), transblap (a made-up word), the middle tile of submarine ("ma"), and tents (a scout report word, not in the game until S-454). The game falls back to the computer's own voice for these, so nothing is silent, but the voice changes. Three of the four failed on a check Claude set too strictly: both ways to say insult are fine, "tents" and "tense" sound the same in normal speech, and a z in transblap is fine. S-456 has the easier check.
3. **(Rank 3, half sure) "a complete wall" may say "a concrete wall."** A small offline listener heard "concrete" both times it was asked. Those two are choices on the same phrase card, so it matters. Mr. Scott's ear decides.
4. **(Rank 4, not sure) "commit" was heard as "command" once.** Same listener, which is weak on single words. Listen to it.
5. **(Rank 4, sure of the measurement) 27 clips, one tile part and one rule line start about a quarter second late.** Same as Test 192, where none bothered him. Re-record only the ones he marks.
6. **(Rank 4, sure) "an incredible beast" is slow** (3.1 seconds; its partners take 2.2). The slower voice could stand out among the three choices.

**The code**

| Check | Result |
|---|---|
| Lint, build | pass |
| Code against studio-code S-447, S-448 and S-449 | the same, all 17 files; no other code file changed |
| BUILD.md lines and session log entries | in |
| `s447_449.test.mts` with clips | 12 of 13; the one miss is the missing clips |
| Saved mic answers, 12,483 lines, 3 modes | 0 different |
| `w8l1_words_play.py`, tap and mic parts | 19 of 19 at 1366 x 768 and at 1093 x 614 |
| The cards part (rule cards, tiles, battle order) | 26 of 27 at both sizes; the one miss is the missing clips |
| Phrase card by tap on the short screens (largest text) | 11 of 11 at 1366 x 650 and 1093 x 500 |

**The sounds**

| Check | Result |
|---|---|
| Clips in | 167 of 171, and all 7 rule lines |
| Older clips | none moved, none changed; words/ is closed |
| check:audio | 199 older problem lines as before, plus the four missing |
| Offline listener, 48 phrases against the other choices on their card | 44 right, 1 wrong ("a complete wall"), 3 it could not judge ("wraith" is not in its list) |

**Pages rebuilt (stage 4)**, each checked in a browser at 1366 x 768 and 1093 x 614:

- [Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html): Rift Edge sections for phrases, word parts, card words and the level words. Changed only shows exactly the 167 new clips; all play, and Copy my list works.
- [Mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html): Rift Edge is on top. Seven saved readings gave the right answer, 7 of 7 (right readings accepted, "port" for import opens a Sound check, wrong ones not accepted). It has single words only; phrases are tried in the game.
- [Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html): the six new cards and the phrase line are on it.

**Not run:** the map edges at the short sizes and the balance runs. The level still stands on the Shifting Sands map until S-453.

**New tools:** `clip_scan.py` (run it after every Words batch; it finds clips that are too long), `w8l1/cardwords.mts`, `tools/mic-test/check_cases_w8l1.mts`.

---

## Test 200: Keeper Throne closed (Studio 41341d5, December 25); W7-L5 stage 9

Mr. Scott played Keeper Throne on Normal and Expert and read 10 words on the mic: no problems. The Studio has not changed since Test 199, so nothing was run again. No problem ranked 1 or 2 is open. World 7 is complete.

- Health stays 0.20 / 0.32 / 0.36 / 0.38, and the golden set from Test 199 stands.
- Smart plan A stays the saved best plan, because Claude has no record of his winning build.
- Open, not holding the level: the victory video (his clips) and the -ed endings on the mic.

---

## Test 199: S-446 and Build C pass (Studio 41341d5, December 25); W7-L5 stage 7

S-446 passes, and so does Build C (S-441 to S-443). No new problems found. Keeper Throne now waits only for Mr. Scott's play. The live site is on this build. Limits: no audio by ear, no live mic, no Chromebook.

**The code**

| Check | Result |
|---|---|
| S-441 to S-446 applied in order to 4c4a225 | every code file equals the Studio, byte for byte |
| BUILD.md decision lines and session log entries | in |
| Lint, build | pass |

**S-446 (long e before n or m) and S-443 (explainer)**

| Check | Result |
|---|---|
| 10,982 saved answers, three mic modes, before and after S-446 | only wrong readings changed, except the one right "pin" from Dec 6 that now opens a Sound check (known in Test 198) |
| The same answers, before and after S-443 | only "explainer" for explorer changed, 3 readings, all now misses |
| "Explainer" for explorer, ten robot voices | 10 of 10 are misses |
| [Mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html), rebuilt from 41341d5, 1366 x 768 and 1093 x 614, saved answers | 6 of 6 at both sizes: "seend", "feen" and "deen" not accepted, "peen" a Sound check, "pen" and "fin" accepted |

**S-441 and S-442 (the pictures)**

| Check | Result |
|---|---|
| White pixels left, before and after | Vault Keeper 1,403 and 8; Phase Sniper 559 and 35; Vault Drake 230 and 54 (lens shine and edges) |
| The Keeper's name clear of the top bar, four spots on the road | 4 of 4 at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500 |
| Map, waves, labels (part a) | 17 of 17 at 1093 x 614, 1366 x 650 and 1093 x 500 |
| Towers, drake, Keeper (part b) | 20 of 20 at 1366 x 768 and 1093 x 614 |
| Cards and the Rift Seal (part c) | 9 of 9 at 1093 x 500 |
| The Keeper turning to sand (`s440_looks.py` k) | 12 of 12 at both full sizes, no flash |
| Unit tests | `s437_439.test.mts` 8 of 8, `s434_435.test.mts` with clips 8 of 8 |

**Golden set saved** (`tools/studio-tests/golden_41341d5_w7l5.json`). Wins of 20, best plan and first try: Easy 15 and 20, Normal 20 and 20, Hard 20 and 16, Expert 3 and 0. The robot is weak on Expert here, so the set also holds the smart plans: plan A on Hard 20, plan A on Expert 20, plan C on Expert 20. Vault Gate to Shifting Sands sets: 0 plans moved. If Mr. Scott's play changes the health, save the set again.

**Mr. Scott checks by hand:** Normal and Expert, 10 words on the mic, and "misunderstand" once.

---

## Test 198: short e, o and u on the mic (Studio c9fefcf, December 25); prompt S-446

A second real voice read 12 words right and with the long vowel. The page was one build old (a5b1dcb), so Claude ran the saved answers through the newest code. Nothing had to be read again.

| Second real voice, newest code | Accepted | Not accepted |
|---|---|---|
| Read right, 28 | 27 | 1 (net) |
| Read with the long vowel, 24 | 2 (seend, stope) | 22 |

1. (Rank 3, sure, fixed by S-446) **A long e passes for short e and short i before n or m** ("peen" for pen, "feen" for fin). An old rule took a long e as close enough there. The checker does hear it.
2. (Rank 4, fairly sure, no change) **A right "net" was refused once in 4.** The checker heard a short u first. A robot voice saying "nut" gives almost the same answer, so a softer rule would let "nut" pass. Watch for it with students.
3. (Rank 4, sure, no change) "Stope" for stop passed 1 of 2, and "joamp" for jump passed 2 of 2. The checker's first guess was the right short vowel, so the game has nothing to go on. Tap mode is the firm check.

| Ten robot voices, 18 words with short e or i before n or m | Pass | Sound check | Miss |
|---|---|---|---|
| Said with a long e (180), now | 133 | 0 | 47 |
| Said with a long e (180), with S-446 | 43 | 35 | 102 |
| Read right (180), now and with S-446 | 150 | 0 | 30 |

S-446 against 10,923 saved answers in three mic modes: only wrong readings changed, except one right "pin" (Dec 6) that now opens a Sound check. That reading is why a close short vowel gets a Sound check in place of a miss. Lint and build pass. In the real mic page with saved answers: 5 of 5 as planned.

**Left as is:** ng and nk words, made-up words, and "pin" for pen. With the Spanish voice fit, a short i word said with a long e still passes. 30 of 180 right robot readings are refused with or without the fix; this may be the robot voices.

**Limits:** two real voices and robot voices. No students, no accents. The -ed ending is not tested yet. Build C is not part of this test.

---

## Test 197: AI Studio's mic ideas, checked against the code (Studio c9fefcf, December 25)

No game test and no change. Mr. Scott asked AI Studio for mic ideas and asked Claude to judge them. The verdict is on one page: [Parked Mic Fixes](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MIC-PARKED-FIXES.md).

| Rank | Finding | How sure |
|---|---|---|
| 3 | The Rift Seal does not use the Spanish voice fit or saved voice fits, so the Forge and the Seal judge the same student differently | Sure (read in the code) |
| 3 | The loudness step squashes samples above 0.85 and leaves those just below alone, which bends loud peaks | Sure of the code; its effect on scores is not measured |
| 4 | Seal reading speed counts noise after the sentence as reading time | Sure (read in the code) |
| 4 | Voice fits are saved per Chromebook, with no tie to the student code | Sure; whether it matters depends on shared devices |

**Decided (Mr. Scott, Dec 25):** record it, change nothing yet. If students have voice trouble once the site is unblocked, Claude brings up the parked list.

**Limits:** read from the code only. No audio was run through the changed steps and no student voices exist yet.

---

## Test 196: S-444 and S-445 are in and pass (Studio c9fefcf, December 25)

No new problems found.

| Check | Result |
|---|---|
| speech.ts against studio-code/S-444 and S-445 | the same, byte for byte |
| Files changed since a5b1dcb | speech.ts, BUILD.md (both decision lines), the session log (both entries) |
| Lint, build | pass; the live game serves this build |
| Mr. Scott's saved "matchees", "boxees" and "wishees" (9) | all 9 open a Sound check (before: all passed) |
| His saved long vowel readings of other words (24) | 23 misses, 1 pass (before: 21 and 3) |
| His saved right readings | no change |
| 10,423 saved answers for words in the game, three mic modes | only wrong readings changed; with the Spanish voice fit, "matchees" still passes as planned |
| [Mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html), rebuilt from c9fefcf, in a browser with his saved answers | "matchees" Sound check, "matches" accepted, "hained" not accepted, "hand" accepted |
| Game home screen at 1366 x 768 and 1093 x 614 | opens, no page errors |

**Not done:** Mr. Scott's short e, o and u file did not reach the session, so those vowels are still not judged.

**Limits:** no live mic and no audio by ear. The browser test used saved checker answers. Build C (S-441 to S-443) was not part of this test.

---

## Test 195: long vowels the mic lets through (Studio a5b1dcb, December 25); prompts S-444 and S-445

Mr. Scott read words right and then with the long vowel on the [mic test page](https://jimmaoscott-lang.github.io/rift-runners/mic-test.html).

1. (Rank 3, sure, fixed by S-444) **"Matchees" for matches passes.** All 9 long e readings of matches, boxes and wishes passed. The checker did hear a long e; the ending rule accepted it because the z sound was good.
2. (Rank 3, sure, fixed by S-445) **"Haind" for hand passes,** 2 of 3. The checker heard a long a first with short a close behind, and the vowel rule lets a close second through.
3. **Short a and short i in other words are fine:** 20 of 20 long vowel readings refused (map, pad, back, clap, fin, whip, dish, grin, split).

| Robot voices, real checker | Before | After |
|---|---|---|
| -es words with a long e, 80 | 72 pass, 8 miss | 12 pass, 60 Sound check, 8 miss |
| -es words read right, 160 | 146 pass, 14 miss | the same |
| Short a before n or m with a long a, 130 | 9 pass, 121 miss | 4 pass, 126 miss |
| The same words read right, 130 | 102 pass, 28 miss | the same |

(Four words in the robot set are not in the game's word lists and are not counted.) Both fixes against 10,934 saved answers in three mic modes: no right reading changed. Lint passes on both copies and the build passes. `s404.test.mts` 12 of 12 and `s381.test.mts` 18 of 20, the same as the Studio without the fixes. In the real mic test page with recorded clips: "matchees" opens a Sound check, "hand" passes, "haind" is a miss.

**Left as is, on purpose:** ng and nk words (hang, bank, thank). With a long a, 45 of 80 robot readings pass, before and after. The checker often hears no difference there, and 6 of 80 right readings also have a long a first, so a stricter rule would refuse right readers.

**Watch:** 28 of 130 right robot readings of short a before n or m are refused today, with or without these fixes. Mr. Scott's own right readings of hand pass 2 of 2 and his older saved ones 23 of 23, so this may be the robot voices.

**Limits:** one real voice and robot voices. No students, no accents. Short e, o and u and the -ed ending are not tested yet.

---

## Test 194: two mic problems from Mr. Scott's play (Studio 4c4a225, December 25); worker fix and prompt S-443

1. (Rank 1, sure, **fixed and live**) **"misunderstand" could never pass on the mic.** The speech checker refused every word over 12 letters before listening, and misunderstand has 13. It is the only game word that long (Gilded Crypt and Keeper Throne). Claude missed it in the tests of both levels: the robot voice samples did not include it. The limit is now 20 letters (`worker/speech-worker.js`).
2. (Rank 3, sure, fixed by S-443) **"Explainer" for explorer could open the Sound check or pass.** The rule for a vowel with r had no line for a long vowel in its place. Mr. Scott met it; the robot voices showed 1 Sound check and 2 passes in 10.

| Ten robot voices, real checker | Pass | Sound check | Miss |
|---|---|---|---|
| misunderstand read right (plain, slow, or with a soft last d) | 26 | 3 | 1 |
| misunderstand said "misunnerstand" (no first d) | 5 | 2 | 3 |
| "understand" for it | 0 | 10 | 0 |
| "misinform" for it | 0 | 0 | 10 |
| "explainer" for explorer, Studio now | 2 | 1 | 7 |
| "explainer" for explorer, with S-443 | 0 | 0 | 10 |
| explorer read right, both copies | 8 | 1 | 1 |

S-443 against 11,489 answers saved from earlier tests, in three mic modes: 0 different. Lint and build pass. `s404.test.mts` 12 of 12 (BASE ea4c66b). `s381.test.mts` 18 of 20 (BASE 0c465c4), the same on the Studio as it is: the other two checks expect the rule cards and the "torches" score from before later prompts changed them on purpose. Both need BASE to be that old Studio; with a new one the word list is empty and checks pass without testing anything.

**Left as is:** "explore" for explorer still passes for 6 of 10 robot voices, because the two sound almost the same to the checker (known since S-381). "Misunnerstand" is a miss for 3 of 10; watch for it with real students. Tap mode is the firm check for both.

**Limits:** robot voices only, no real mic. **Mr. Scott checks by hand:** misunderstand on the mic (now), and the S-443 Done when list.

---

## Test 193: Keeper Throne stage 6, and Build C (Studio 4c4a225, December 25); prompts S-441 and S-442

Keeper Throne passes its stage 6 test. S-437 to S-440 pass. No problem is ranked 1 or 2, and health does not change. Mr. Scott marked no wrong sounds, so there are no re-records. Build C is two small picture fixes ([S-441 and S-442](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)). Limits: no audio by ear, no real mic, no Chromebook.

**The code**

| Check | Result |
|---|---|
| Lint, build | pass |
| S-437 to S-439 against studio-code | the same in every file except the three picture lines, which point at Mr. Scott's pictures |
| BUILD.md lines (7) and session log entries | in |
| S-440 | I read the whole diff: drawing only, one file |
| `s437_439.test.mts` | 8 of 8 |
| Older levels, saved plans on 1a02511 and this build | 35 levels, 1,120 battles, 0 different; level data the same |

**Played in the browser**

| Check | 1366 x 768 | 1093 x 614 | 1366 x 650 | 1093 x 500 |
|---|---|---|---|---|
| Map, waves, labels (a) | 17 of 17 | 17 of 17 | 17 of 17 | 17 of 17 |
| Towers, drake, Keeper (b) | 20 of 20 | 20 of 20 | not run | not run |
| Cards and the Rift Seal (c) | 9 of 9 | 9 of 9 | not run | 9 of 9 |

**Balance on the built level**

| Check | Result |
|---|---|
| Smart plans, Expert, 95% reader, 40 fresh rolls | plan A 40, plan C 40, plan E 33: the same as stage 1b |
| Plan A, 8 rolls, Easy to Hard | 8 of 8 each, Anchor 19.3 or more |
| Careless plan B | Easy 8 of 8 (Anchor 14); Normal, Hard and Expert 0 |
| Ground-hold check | passes: 28 walls win 0 of 10 each, top trap share 17%, plan A's top tower 28% |
| Robot, floor alarm only | Easy 96% (2 seeds), Normal 72% (2 seeds), Hard 40% (4 seeds) |
| Test Plans | alarms list empty; see problem 3 |

**The S-440 looks** (new script `tools/studio-tests/w7l5/s440_looks.py`; brightness measured on every drawn frame)
- The sniper's line starts at the barrel tip facing left and right, plain and Void Round, and is gone in 0.24 seconds.
- The Keeper fades to sand in half a second and back in half a second. "TURNS TO SAND!" shows once. Up to 8 grains, each gone in 0.6 seconds; none with calm motion. No flash.
- The fall takes 1.08 seconds with no shake, no rings and no flash.
- The solid edge on the Keeper and on the drake is steady.
- 7 Keepers in sand, 7 drakes and three snipers draw as fast as older creatures (0.7 ms a frame here).
- These ran partly on the Studio build and partly on the Build C copy; the S-440 drawing code is the same in both.

**Ranked problems**
1. (Rank 3, sure, fixed by S-441) White patches in the three new pictures. The one beside the Keeper's left arm is easy to see. White pixels on the Keeper: 1,403 before, 8 after.
2. (Rank 3, sure, fixed by S-442) The Keeper's name and health bar sit behind the top bar when he walks in: about 3 seconds on a full screen, 12 seconds or more with the browser bars showing. A student cannot see the boss's health then. On the fixed copy the name is in sight at all four sizes.
3. (Rank 3, fairly sure, no change) **The brief said a student who follows the Intel cards wins on every difficulty. On the built level that is not true for Hard.** The card plan wins Easy 8 of 8. On 24 fresh rolls it wins Normal 18 (its better buying order) and Hard 2. The draft had no card for the Vault Drake yet; with the card in, the plan buys in another order. Hidden Shadow Twins and their wisps are what get through. Lower health does little: on the 8 report rolls Normal at 0.28 wins 7 and Hard at 0.32 wins 2. Shifting Sands has the same shape (Normal 6 of 8, Hard 2 of 8). The smart plans set health and they hold, so nothing changes; Mr. Scott's Normal play is the check that counts.
4. (Rank 4, sure) The robot's Hard number is 39.75%, a hair under its 40 to 50 band.
5. (Rank 4, sure, older) The white hit blink every creature has shows about twice a second on the Keeper under an Ion Beam. Under the limit of three, and Mr. Scott skipped the same fix before (S-405).
6. (Rank 4, sure) At 1093 x 500, when the wave label is long, the buttons wrap to a second row and cover part of "The Rift" label. Nothing a student needs is hidden.

**Build C, tested on a scratch copy:** both edit files give exactly the tested files; lint and build pass; part a (1093 x 614), part b (1366 x 768) and part c (1093 x 500) pass; `s437_439.test.mts` 8 of 8; the Keeper's looks 12 of 12 at both full sizes.

**Mr. Scott checks by hand:** the Done when lists of S-441 and S-442, then stage 8: Normal and Expert, and 10 words on the mic.

**New tools:** `s440_looks.py`, `s441_holes.py`, `s442_namebar.py` (tools/studio-tests/w7l5), `tp.mts` and `intelplan.mts` (tools/power-plan/step9w7l5; raw output in `results/built/`).

---

## Test 192: the Keeper Throne Words batch, S-434 to S-436 (Studio 1a02511, December 25); W7-L5 stages 3 and 4

All three prompts pass. No problem is ranked 1, 2 or 3. The live site is on this build. Limits: no audio by ear, no real mic, no Chromebook.

| Check | Result |
|---|---|
| Lint, build | pass |
| Code against studio-code S-434 and S-435 | the same, all 7 files; no other code file changed |
| BUILD.md lines and session log entries | in |
| `s434_435.test.mts` with clips | 9 of 9 |
| S-436 | all 26 clips are in words2 (1,090 now); every older word clip sounds the same as before; words/ is closed |
| check:audio | 199 old problem clips, the same as before; none of the 26 new ones |
| Saved mic answers, 11,036 lines, 3 modes | 0 different |
| `w7l5_words_play.py` with clips, three parts | 75 of 75 at 1366 x 768 and 75 of 75 at 1093 x 614 |
| The Rift Seal in the browser (`w7l5_play.py`, new part `s`) | 3 of 3 at both sizes: "The Last Throne" opens before the Final Wave |

**Ranked**

1. **(Rank 4, sure of the measurement) Four new clips have near silence before the word:** oldest (about a third of a second), dent and tried (a quarter), beats (a sixth). The sound is there; the word just comes late. Re-record only the ones that bother Mr. Scott when he listens.
2. **(Rank 4, for stage 6) The three new pictures have white areas the background cutter cannot reach.** They match the art list and look right. After S-437 each one needs its spots in SPRITE_HOLES (src/game/sprites.ts), or white patches show. From `sprite_holes.py`: Phase Sniper (0.469, 0.44); Vault Drake (0.678, 0.699); Vault Keeper (0.29, 0.46), (0.896, 0.619) and (0.887, 0.766). Check them in the game at stage 6 and put them in Build C.

**Page rebuilt (stage 4):** the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) has a Keeper Throne section. Changed only shows exactly the 26 new clips, all 26 play, and Copy my list works at both sizes. The level's own words and choices were heard on Levels 1 to 4. The [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) did not need a rebuild: this level adds no cards.

**Not run:** the map edges at the two short window sizes, because the level still stands on Shifting Sands' map until S-438.

---

## Test 191: Shifting Sands closed (Studio ae3b413, December 24); W7-L4 stage 9

- **Mr. Scott closed the level** and chose to leave the mic as it is (choice (a) in Test 190). He did not report his Normal and Expert results, so no winning plan of his is saved; if he finds a problem in play, it reopens as a fix prompt.
- **The changed-vowel problem (rank 2 in Test 190) is accepted by his decision.** Tap mode is the firm check. Do not flag it again.
- **Golden set saved** (`tools/studio-tests/golden_ae3b413_w7l4.json`). Wins of 20, best plan and first try: Easy 18 and 20, Normal 20 and 20, Hard 20 and 17, Expert 15 and 0.
- **No rank 1 or 2 problem is open.** The Studio has not changed since Test 190, so nothing else was replayed.
- **Open, not holding the level:** the two-letter blend card by ear, 10 words on the real mic, a Chromebook.

---

## Test 190: S-424, S-425 and S-431 to S-433 in the Studio, and the one-check look-alike trial (Studio ae3b413, December 24)

All five prompts pass. The look-alike mic trial is a **no-go**: it missed both numbers we set. No new problem was found, and no prompt is needed. Limits: robot voices only, no real mic, no student voice, no Chromebook, no audio by ear.

**The prompts**

| Check | Result |
|---|---|
| Lint, build | pass |
| Code against studio-code S-425, S-431, S-432, S-433 | the same, byte for byte |
| BUILD.md lines and session log entries, S-431 to S-433 | in |
| S-424 sounds | the sound file has the planned SHA-256; 10 clips added, 2 replaced, 8 old entries out, nothing else moved; check:audio 199 old problem clips, as planned |
| Unit tests, each on its own step | S-425 6 of 6, S-431 7 of 7, S-432 4 of 4, S-433 3 of 3 |
| Older words on the mic, 7,854 saved answers, 3 modes | 0 different |
| `s432_433_e2e.py`, three sizes | all pass (missed tile, tile goes dark, no mic check after three placed misses, the Battle Order waits) |
| `s430_e2e.py`, three sizes | 84 of 84 |
| `w7l4_play.py` | 39 of 39 at 1366 x 768 and 1093 x 614; 22 of 22 at 1366 x 650 and 1093 x 500 |
| `w7l4_words_play.py` with clips | 34 of 34 at both sizes (it was 33; flimption has its sound now) |
| `s234_orders.py` | 9 of 9 at both sizes |

S-425's and S-431's own tests must run on their own step. Run on the finished build they report one line for contradict, because S-432 adds the lit tile there on purpose.

**The trial: one check with look-alikes in the same question**

The numbers set in the Dec 24 chat: refuse no more right readings than today, and catch at least half of the wrong readings that still pass. Five robot voices read 177 Shifting Sands readings each. The checker answered 2,324 questions, about $1.29. Files: [look-alike-trial](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/look-alike-trial).

| | Right readings refused (of 245) | Caught, of the 80 wrong readings that pass today |
|---|---|---|
| Today | 9 | 0 |
| One check with look-alikes | **25** | **21** |
| Needed for a go | 9 or fewer | 40 or more |

- **Why the chat's number was better (100 of 120).** Claude's lists there held the exact mistakes the robot was about to make, and today's rules already refuse most of those mistakes. The chat also said the look-alikes would come from each word's tap choices. That was wrong for this level: export's choices are extract and report, and neither one is "expert". This trial made every list by rule.
- **A perfect list would not reach the number either.** Given the exact mistakes, the check named another word for 97 of 115 wrong readings, but only for 11 of the 26 that pass today.
- **Re-tuned, one version does reach both numbers on paper:** 8 refused, 40 caught. It gets there by asking a Sound check on 58 of 245 right readings (today 12). Making today's check that strict catches 36 with 49 Sound checks, so the look-alikes add almost nothing.

**Ranked problems**
1. (Rank 2, open, the mic only) A changed vowel in a Shifting Sands word can still pass: 80 of 625 wrong robot readings in this run. Tap mode is the firm check. Claude's advice is to leave the mic as it is, because the ways left to catch more all interrupt students who read the word right.
2. (Rank 4, open) A wrong tap in the Sound check opens the level's card even when the doubt was in an earlier tile.

**Mr. Scott's choice (from Test 189), with numbers now:**
- (a) Leave the mic as it is. Claude's pick.
- (b) One Sound check after every spoken root word: firm, one extra tap a word for every reader.
- (c) New: a slightly stricter doubt rule. It catches about 19 of the 80 slips and gives a Sound check to about 4 more right readings in 100. Claude would test it on his voice first.

**Pages:** the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) and the [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) are rebuilt with S-424's sounds. The learning card page passes its test at both sizes (68 checks).

**Mr. Scott checks by hand:** the S-433 list with a headset, if he has not yet (steps on [his list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/MR-SCOTT-LIST.md)).

---

## Test 189: Mr. Scott's mic testing of S-430, and three fixes (Studio 80d5231, December 24); prompts S-431 to S-433

Mr. Scott tested S-430 on his headset in Shifting Sands and sent screenshots. S-430 does its job when the mic refuses a word. The larger problem is how many wrong words the mic accepts. One problem is ranked 2, and three prompts answer what the mic can answer. Everything below ran on scratch copies. Files: [studio-code/S-431](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-431), [S-432](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-432), [S-433](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-433), [tools/robot-voice-test/w7l4-r-vowel](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/w7l4-r-vowel). Limits: no real mic, no student voice, no Chromebook, no audio by ear. His tries were made before S-425 was in the Studio.

**What Mr. Scott saw**

| He said | For | What the game did | What it means |
|---|---|---|---|
| inspocation | inspection | lit spec and played it | S-430 works |
| accorable | affordable | lit ford and played it | S-430 works |
| protected | protection | Sound check | right: a clear first part and another ending |
| taxture | texture | Sound check | the S-406 net caught it; the word had scored 90 |
| auction, frocture | action, fracture | "Check the first part", nothing lit, no sound | a gap in S-430: fixed by S-432 |
| inspection, second try | | Sound check with the spec tile still lit | a bug in S-430: fixed by S-432 |
| auction, a third miss | action | the Quick Sound Check opened | a misread word is treated as mic trouble: eased by S-432 |
| inspection, second try | | a Battle Order covered the Forge mid-try | in the game since S-146: fixed by S-433 |
| expert | export | accepted | a vowel with r: fixed by S-431 |
| preform | perform | accepted | partly fixed by S-431 |
| district | distract | accepted | S-425 (now in) refuses it in 5 of 5 robot voices |
| predaction | prediction | accepted | still passes in 3 of 5 robot voices |
| idventure | adventure | accepted | a weak first vowel; still passes in 3 of 5 |
| fracture, read right twice | | "network timeout" twice, then tap mode | the checker did not answer; it answered in under half a second three times when Claude tried |

**New robot voice run:** 35 readings in 5 voices, 175 clips, about 10 cents, 175 of 175 answered.

**The three prompts, on scratch copies**
- **S-431, the vowel with r.** "expert" for export: 5 of 5 voices a miss (it was 5 of 5 a pass). Wrong readings that pass, of 630: 100 before, 78 after. All 275 right robot readings give the same answer as before in four modes. Older words and Mr. Scott's 579 real voice lines: 0 different.
- **S-432, the missed tile.** "auction" lights ac in 5 of 5 voices, "frocture" lights frac in 4 and is a Sound check in 1. Across the three runs the right tile is named 170 times (it was 124), no tile 17 (it was 63), a wrong tile 3 (it was 2). The lit tile goes off when the mic opens. A miss placed before a heard ending no longer counts toward the mic check. Pass and miss the same on every saved answer.
- **S-433, the Battle Order waits.** A gap that comes while a word has one miss shows no card; the card opens when the word is forged.
- Unit tests 7 of 7, 4 of 4 and 3 of 3. Browser: `s432_433_e2e.py` all pass at 1366 x 768, 1093 x 614 and 1093 x 500; `s430_e2e.py` 84 of 84; `w7l4_play.py` 39 of 39; `w7l4_words_play.py` 33 of 33; `s234_orders.py` 9 of 9. Lint and build pass.

**Ranked problems**
1. (Rank 2) The mic accepts a changed vowel in a Shifting Sands word. Students are paid for a misread word on the level that teaches roots. Sure: Mr. Scott's voice on five words, and the robot voices. S-425 took out 11 passing wrong readings and S-431 takes out 22 more; 78 of 630 still pass. The rest cannot be caught from the mic: the checker gave the vowel a high score with the right sound as its first guess ("perfarm", "predaction", "tansion", "perdict"). Open question for Mr. Scott below.
2. (Rank 3, fixed by S-432) A one-tile first part lit nothing, and a lit tile stayed on.
3. (Rank 3, fixed by S-433) A Battle Order or scout report covers a word mid-try.
4. (Rank 3, eased by S-432) Three misread words open the mic check. Misses the mic cannot place still count.
5. (Rank 4, open) A wrong tap in the Sound check opens the level's card even when the doubt was in an earlier tile.
6. (Watch) Two network timeouts in a row on one word.

**Open question for Mr. Scott (game feel and his students):** the mic cannot catch every changed vowel. Two ways to firm it up, both his call: (a) leave it, since tap mode is the firm check; (b) on this level, ask one Sound check after every spoken pass of a root word, which costs every reader one tap a word.

**Mr. Scott checks by hand:** the Done when list of S-433, with a headset.

---

## Test 188: Shifting Sands stage 6, S-430 in the Studio, and Build C (Studio b196000, December 24); prompts S-424 and S-425

Shifting Sands passes its stage 6 test. S-430 passes. No problem is ranked 1 or 2, and health does not change. Build C is two prompts: Mr. Scott's eleven picked sounds as ready-made audio ([S-424](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)) and one mic rule ([S-425](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)). Limits: no audio by ear, no real mic, no student voice, no Chromebook.

**S-430 (the "espansion" fix), its Done when list**

| Check | Result |
|---|---|
| Lint and build | pass |
| The three Studio files against studio-code/S-430 | the same, all 15 edits |
| Both BUILD.md lines | in |
| `s430.test.mts` | 7 of 7 |
| Older words on the mic, 7,792 saved answers, 3 modes | 0 different |
| Browser, fake mic, `s430_e2e.py` at 1366 x 768, 1093 x 614 and 1093 x 500 | all pass: "espansion" keeps the card closed, shows the line and lights ex; a second miss shows the word; "protector" opens the card; a right read forges |

Left for Mr. Scott: the same list by ear, with a headset.

**Stage 6, the level**

| Check | Result |
|---|---|
| Code | S-420 to S-422 are the tested code (Test 186). S-423 changed drawing only; I read the whole diff |
| Played, `w7l4_play.py` | 39 of 39 at 1366 x 768 and 1093 x 614; map and cards 22 of 22 at 1366 x 650 and 1093 x 500. Console clean |
| Words, `w7l4_words_play.py` | 33 of 34 at both sizes; the one miss is flimption's clip, fixed by S-424 |
| Older levels | all 34 older levels, saved plans replayed on the Gilded Crypt build (dfa11ff) and this one: 0 different, level data the same |
| Smart plans, Expert, 95% reader, 40 fresh rolls | plan A 38, plan C 40, plan E 38 |
| Plan A, 8 rolls | Easy 8, Normal 8, Hard 8, Expert 8; Anchor left 20, 17, 18.5, 16.5. The same numbers as stage 1b |
| Careless plan B | Easy 6 of 8, Normal 0, Hard 0, Expert 0 |
| Ground-hold check | passes: 31 walls win 0 of 10 each, no road trap above 35%, plan A's top tower 52% |
| Test Plans | the same as stage 2, line for line |
| Robot, floor alarm only | Easy 94% of plans win (2 seeds), Normal 69% (2 seeds), Hard 55% (4 seeds) |

**The S-423 looks** (new script `tools/studio-tests/w7l4/s423_looks.py`, 39 of 39; brightness measured on every drawn frame)
- The beam is steady at 1x, 2x and with calm motion. The screen does not light up. A creature under four Ion Spears at 2x flashes 0 times a second by the whole-creature measure.
- A Sand Wraith as sand carries 1 to 4 grains, each gone in 0.6 seconds; none with calm motion.
- Under the beam it turns solid once, shows SOLID! once, keeps a steady edge, and is sand again about 3 seconds after the last hit.
- A Shadow Twin breaks into seven puffs, gone in half a second, one SPLIT!, two Glyph Wisps; no puffs with calm motion.
- A standing crowd under four Ion Spears: flickering spots add up to about 6,200 pixels; the same crowd with no towers 7,700. The web safety rule (WCAG 2.3.1) allows 21,824. My count is an estimate of that rule.
- Drawing time: 14 wraiths and twins with four beams draw as fast as older creatures (0.7 ms a frame here).

**Build C, tested on scratch copies**
- **S-424, the picked sounds.** The eleven sounds are the audio Mr. Scott heard on the pick page. After the append the older audio is the same, sample for sample. `check:audio` goes from 201 problem clips to 199 and flags none of the new ones. Words in the browser: 34 of 34.
- **S-425, the loud vowel.** 745 saved robot answers: every right reading is the same as before in all three modes. Wrong readings that pass: 73 before, 62 after. "constriction": 4 voices a miss, 1 a Sound check. Older words: 0 different.

**Ranked problems**
1. (Rank 3, fixed by S-424) Twelve sounds: eight blend sounds cut short, zhun and frac wrong, ni and flimption missing. Sure.
2. (Rank 3, partly fixed by S-425) A changed vowel before the ending often passes. S-425 catches the ones the checker can see. 62 of 510 wrong robot readings still pass, because the checker gave the loud vowel 100 ("tansion", "inspaction", "perdict", "expert" for export). Fairly sure; robot voices only. Tap mode stays the firm check.
3. (Rank 4, sure) An Ion Beam hit blinks the creature white 1.5 times a second and shows 2 damage numbers a second; four Ion Spears at 2x: about 3.5 blinks and 12 numbers a second on one creature. Small area, under the limit, and every tower's hit does it. Mr. Scott skipped the same fix for the Gamma Ray (S-405), so no prompt.
4. (Rank 4, fairly sure) The robot's Hard number is 55%, above its 40 to 50 band (stage 1b read 48.5% with other words in the level). The smart plans set health and they hold, so no change. Mr. Scott's Normal and Expert play is the final check.
5. (Rank 4, older) Eight Shifting Sands clips start a quarter second late (Test 186). He heard them and marked none.

**Mr. Scott checks by hand:** the Done when lists of S-424 and S-425, then stage 8: play Shifting Sands on Normal and Expert and read 10 words on the mic.

**Not tested:** audio by ear, a real mic, a student voice, a Chromebook.

**New tools:** `tools/blend-pick/append.py`, `tools/studio-tests/w7l4/s423_looks.py`, `s425_patch.py`, `studio-code/S-425/s425.test.mts`.

---

## Test 187: a miss before the ending, prompt S-430 (scratch copy of Studio 45606ff, December 24)

Mr. Scott read "espansion" for expansion in Shifting Sands. The mic refused it, which is right, but the Forge opened the -tion and -sion card, and he had read that ending correctly. No new Studio build: everything ran on a scratch copy with the new code in. Files: [studio-code/S-430](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-430), [tools/robot-voice-test/w7l4-first-part](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/w7l4-first-part). Limits: robot voices only; no real mic, no student voice, no Chromebook, no audio by ear.

**Cause.** The mic scores the ending apart from the rest of the word, so it knew the ending was heard. The Forge did not use that. Every first miss opened the level's card.

**Fix (prompt [S-430](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), ready).** When the ending was heard and the slip sits before it, the card stays closed. The line reads "You got the ending. Check this part, then read the word again." and the missed tile lights up and plays its sound. When the mic is not sure which tile, the line says "Check the first part" and no tile lights. A root word such as export says "You got the root." Pass and miss do not change.

**How it tested.**
- New robot voice run: 52 readings, 5 voices, 260 clips, about 14 cents, 260 of 260 answered.
- "espansion": 3 voices named the ex tile, 2 opened the Sound check. None opened the ending card.
- 185 clips with a slip before the ending: 97 were a miss. 66 named the right tile, 28 gave the line with no tile, 1 named a wrong tile, 2 opened the card.
- 35 clips with a wrong ending or root: 17 were a miss. 16 opened the card as they should, 1 named a tile.
- The earlier Shifting Sands run (485 answers): a tile was named 37 times, always the right one.
- 8,020 saved robot answers in four modes and Mr. Scott's 517 real voice lines: pass and miss the same on every line.
- Browser, fake mic: 84 of 84 at 1366 x 768, 1093 x 614 and 1093 x 500. Lint and build pass.

**Ranked problems**
1. (Rank 3, fixed by S-430) A miss before the ending opens the ending's card. Students get help for the part they read right. Sure: seen by Mr. Scott and repeated in the browser.
2. (Rank 3, new, for Build C) A changed vowel before the ending often passes. All 5 robot voices passed constriction for construction, rizzonable for reasonable, incrudible for incredible, perdict for predict, expert for export and destruct for distract. 57 of 185 slips before the ending passed and 31 more went to the Sound check. Fairly sure: robot voices only, and they show "accepts wrong words" well. S-430 does not touch this.
3. (Rank 4) The same wrong-card problem exists in older levels: a consonant slip in a silent e word opens the silent e card. Left for after Mr. Scott has played S-430.

**Mr. Scott checks by hand:** the Done when list of S-430, with a headset.

---

## Test 186: S-404, S-407 to S-410, S-412 to S-414 and the Shifting Sands Words batch (Studio 8670174, then 45606ff, December 24)

All of them pass, with 12 clips still to do. No problem is ranked 1 or 2. While Claude was testing, Mr. Scott synced the World batch too (S-420 to S-423, Studio 45606ff). It got a first look only; the full stage 6 test is next.

| Prompt | Result |
|---|---|
| S-404, S-412 to S-416 | Exactly the tested code in all 15 files. Unit tests all pass (12, 7, 7, 7, 6 of each); `s416.test.mts` fails only on the two missing clips below |
| S-404 on the mic | Rune test in Gilded Crypt 25 of 25 at both sizes ("lock" for unlock opens the Sound check) |
| Older words on the mic, saved answers, 3 modes | S-404 with S-412 to S-414: 7,552 lines, 0 different. S-415 and S-416: 7,792 lines, 0 different |
| S-407 | 4 new words and 8 of 18 sounds are new. 10 sounds kept the old clip |
| S-408 to S-410, Settings | `settings_check.py` all pass and the new `settings_behavior.py` 21 of 21, both sizes. The student screen is 1,258 px tall: 2.0 screens at 614 px |
| S-412, S-413, S-414 in the browser | 76 of 76, 42 of 42, 168 of 168, both sizes |
| S-417 | 87 of 89 clips and all 8 rule lines |
| S-418 | All 62 clips |
| Shifting Sands words in the browser | 33 of 34 at both sizes; the one miss is flimption's clip |
| Clips | No older clip moved, words/ is closed, no new check:audio failure |

**Ranked**

1. **(Rank 3, sure) Two Shifting Sands clips are missing:** the made-up word flimption, and the middle part "ni" of furniture. AI Studio gave up after 5 tries each. flimption falls back to the computer voice. Both go in the Build C batch; if flimption fails again, Claude swaps the word.
2. **(Rank 3, sure) 10 sounds on the learning cards are still the old short clips:** dr, tr, sl, sm, sn, sk, sc, fl, thr and the short o. So the vowel card sounds the same as before. Claude's plan: cut them from good recorded words instead of asking AI Studio a third time.
3. **(Rank 3, sure) A slow start on 8 clips,** about a quarter second of near silence first: fixable, inject, interject, invisible, plishible, the parts tex and zhun, and the look and say root line (spect, dict). Re-record only the ones that bother Mr. Scott.

**First look at the World batch (45606ff):** S-420 to S-422 are exactly the tested code, with the three real pictures wired in. S-423 changed only drawing in the battle engine. Lint and build pass, `s420_422.test.mts` 8 of 8, `w7l4_play.py` 39 of 39 at both sizes. Still to do in stage 6: smart plans in the Lab, older levels unchanged, flicker and drawing time, calm motion, the short window sizes.

**Pages rebuilt (stage 4):** the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) has Shifting Sands with its new clips under Changed only; the [learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) has the 8 new cards. Both load and play in headless Chrome at both sizes.

**S-406 and S-411:** the saved browser tests pass on this build (S-411: 84 checks at three sizes), and their unit tests pass (9 of 9, 8 of 8). Only Mr. Scott's headset check is left.

**Not tested:** audio by ear, a real mic, a Chromebook.

---

## Test 185: S-406 and S-411 in the Studio, and the Shifting Sands prewrite (Studio 1e670fa, December 24); prompts S-415 to S-423

**1. The newest Studio (1e670fa).** S-406 and S-411 are in. Both are exactly the tested code. No other prompt is synced yet.

**2. The Shifting Sands code, tested on a scratch copy of 1e670fa**, alone and together with the waiting S-404, S-412, S-413 and S-414.

| Check | Result |
|---|---|
| Lint and build | pass, both copies |
| Unit tests | words 6 of 6, level 4 of 4, world 8 of 8, both copies |
| Order of the prompts | any order gives the same code, with one rule: S-413 before S-416 |
| Older words on the mic (7,792 saved answers, 3 modes) | 0 different, with and without the waiting prompts |
| Older levels (34 level sets of saved plans, 1,088 battles on the old and the new build) | 0 different |
| The built level against the Lab draft from stage 1b (64 battles) | 0 different, so the health numbers hold |
| Robot voices, 180 right readings | 168 pass, 8 get the Sound check, 4 miss |
| Robot voices, 290 wrong readings | 6 pass, 166 miss, 118 get the Sound check |
| The same with the Spanish voice fit on | right: 171 pass, 5 Sound check, 4 miss; wrong: 6 pass, 161 miss, 123 Sound check |
| Played in headless Chrome, world part | 39 of 39 at 1366 x 768 and 1093 x 614; map and cards 22 of 22 at 1366 x 650 and 1093 x 500 |
| Played in headless Chrome, words part | 31 of 31 at 1366 x 768 and 1093 x 614 |

The Test Plans on the built level (a student who follows the Intel cards): Easy 8 of 8, Normal 6 of 8, Hard 2 of 8, Expert 0 of 8.

**Ranked, none of them holds the build**

1. **(Rank 3, sure) A few close readings pass in some voices:** "stricture" for structure and "pitcher" for picture, 2 of 5 voices each. The planned limit was fewer than 2. Azure's answer does not show the difference. Tap mode is the firm check.
2. **(Rank 3, likely) Normal is hard for plans that skip the Intel cards.** Gravity cluster wins 5 of 8, One of each 4 of 8, a random plan 1 of 40. Watch it when Mr. Scott plays.

**Not tested:** audio by ear (the clips are not recorded yet), a real mic, a Chromebook, the three real sprites (stand-in pictures were used).

---

## Test 184: can a Rift Seal question be answered without reading the passage? (Studio dfa11ff, December 24); prompt S-414

Yes, most of them. Claude checked all 40 tap path questions (four Seals, three lengths each). Blind AI readers saw first only the words next to each blank, as in Test 183, then the whole sentence with its three choices. They never saw the passage or its title.

**Problems found, ranked**

1. **(Rank 2, sure of the count; one reader) Common sense is enough.** The blind reader guessed 33 of 40 right. That earns the full read pay on 11 of the 12 sets with no reading. Pure luck gives about 13 of 40. Example: "The ash fell like ____" with snow, rain, dawn.
2. **(Rank 2, sure) The title gives the answer on 7 of 40.** It stays at the top of the screen during the questions: "The Rift Froze" sits above "The rift ____, then broke like thin ice."
3. **(Rank 3, sure) Only one choice fits the words next to the blank on 4 of 40.** Example: "we kept the silo ____ back" with far, close, high.
4. **(Rank 3, sure) One answer shows twice** ("The sky beam hit the ____, and the shell broke"), **and one "An" rules out a choice** ("An ____ flew next to it" with hornet).

**The fix: prompt [S-414](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten ([studio-code/S-414](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-414)).** All 40 questions get new choices; in 27 of them a different word is hidden. The passages and the pay stay the same, and no clip is recorded.

| Blind test, whole sentence | Right of 40 | Sets of 12 that would earn the full pay |
|---|---|---|
| Today (one reader) | 33 | 11 |
| S-414 (two readers) | 10 and 14 | 0 and 2 |

- In the new set, two or more choices fit the words next to every blank. One small swap came after the last run (stone for shell in "broke like thin ice"); that set of choices was in the run before it, and both readers guessed wrong there.
- **Tests on a scratch copy:** lint and build pass; `s414.test.mts` 7 of 7 (today's Studio fails three of its checks, as it should); `s414_play.py` 168 of 168 at 1366 x 768 and at 1093 x 614, every question of every Seal at every length. Every choice decodes at its level, is classroom-safe and has a clip.
- **Trade-off:** the questions now lean on remembering the passage, so they are harder for a student who read it but forgets details. A full read still needs only 2 of 3 (3 of 4 on long), and Back lets a student reread before finishing. Watch this with real students.
- Not tested: audio by ear, a Chromebook, students. The blind readers were AI, and the choices were tuned with readers of the same kind, so the counts are a guide.

---

## Test 183: can a battle order be answered without reading it all? (Studio dfa11ff, December 24); prompt S-413

Yes, some can. Claude read all 902 battle orders in the game, plus the 48 written for Shifting Sands. Blind AI readers then saw only the one or two words on each side of the blank and the three choices, with no answers.

**Problems found, ranked**

1. **(Rank 2, sure) Only one choice fits the words next to the blank.** The blind readers found 91 of 902. Example: "Short on ____?" with cash, cast, crash. Claude's own reading agreed on 85 and added more the readers let pass, such as "The jet will ____ in" with fly, try, cry.
2. **(Rank 3, sure) The answer shows twice on 4 cards.** Example: "The west road and the east road join. Hold the join."
3. **(Rank 3, sure) "a" or "an" rules out a choice on 15 cards.** Example: "An ____ can fix a cannon" with engineer, volunteer, pioneer.
4. **(Rank 3, sure) Stock lines hide the same word every time.** "Short on cash? Read a rune." hid rune in six levels.

| World | Orders | Blind readers: one choice fits | Changed by S-413 |
|---|---|---|---|
| 3 | 82 | 2 | 3 |
| 4 | 204 | 14 | 25 |
| 5 | 232 | 7 | 28 |
| 6 | 240 | 42 | 80 |
| 7 (Levels 1 to 3) | 144 | 26 | 37 |

Why Worlds 6 and 7 are worst: their wrong choices were picked because they look or sound like the answer (hold, cold, gold), so many are the wrong kind of word for the sentence.

**The fix: prompt [S-413](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten ([studio-code/S-413](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-413)).** 173 orders get new choices. The words of the orders stay the same and no clip is recorded. The blind test on the new choices (with the Shifting Sands ones) found 0 of 186 where only one choice fits; four small swaps came after that run and were checked by eye only (w6a18, w7d03, w7d11, w7d15). Six orders the readers flagged stay as they are, because Claude judged that a second choice fits ("Fight on all day").

- **Shifting Sands (not built yet):** 16 orders changed in its source, `tools/battle-orders/w7l4_orders.py`.
- **Tests on a scratch copy:** lint and build pass; `s413.test.mts` 7 of 7; `s413_play.py` 42 of 42 at 1366 x 768 and 1093 x 614 (six cards, one or more from each world). Every new choice decodes at its level, is classroom-safe and has a clip.
- **Trade-off:** choices that fit the sentence look less like the answer than before, so these checks test reading for meaning and memory more, and close spelling less. The Forge still covers close spelling.
- **Still true:** a student can tap Ready without reading and guess, right about 1 time in 3. A miss pays 5 crystals against 18 or 27 in World 3, so guessing pays poorly.
- Not checked: the Rift Seal checks use the same kind of blank. Not tested: audio by ear, a Chromebook, students. The blind readers were AI, so the counts are a guide.

---

## Test 182: scout reports, every question and line checked (Studio dfa11ff, December 24); prompt S-412

Mr. Scott asked for scout report questions that do not all ask "What will come first?", and for the older wording to be fixed. All 74 reports were read and checked against their waves on all four difficulties.

**Already in the game:** the "What will come first?" fix (S-292 and S-297, Dec 18 and 19). That question is left on 5 of 25 World 5 reports and on none in Worlds 6 and 7.

**Problems found, ranked**

1. **(Rank 3, sure) Sameness was left in World 6.** Hangar Nine, Cloud Deck, Storm Gantry and Overlord Spire all asked the same three kinds in the same order before Waves 2, 4 and 6: what it follows, what comes last, what will not come.
2. **(Rank 3, sure) Vault Gate Wave 6 is false on Easy.** It says a ray hides until light shines on it. On Easy a ray is plainly visible.
3. **(Rank 3, from the clip notes; not heard) "close it out" in 13 reports.** The recorded clip for close is the "near" word, so a tapped word sounds wrong.

**The fix: prompt [S-412](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten ([studio-code/S-412](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-412)).** It changes 22 reports and needs no new clip.

| World 6 level | Before Wave 2 | Before Wave 4 | Before Wave 6 |
|---|---|---|---|
| Skyport Docks (no change) | last | not in the wave | what X follows |
| Hangar Nine (no change) | what X follows | last | not in the wave |
| Cloud Deck | not in the wave | what follows X | last |
| Storm Gantry | what follows X | not in the wave | what X follows |
| Overlord Spire | last | what follows X | not in the wave |

- **Tests on a scratch copy:** lint and build pass; the edit file gives exactly the tested file; `s412.test.mts` 7 of 7 (every list follows its wave on every difficulty, one right answer each in World 6, every word has a clip); `s412_play.py` 76 of 76 at 1366 x 768 and 1093 x 614 (the 11 changed cards a student sees). World 6 and Vault Gate play checks updated for the new questions and passing at 1366 x 768. Word check 0 flags.
- One line of the older Cloud Deck unit test (`s316_318.test.mts`, Anchor badge) fails on the untouched Studio too, so S-412 did not cause it. Likely the test is out of date since S-393 moved the badge; not looked into.
- Not tested: audio by ear, a real mic, a Chromebook.

---

## Test 181: the mic rule for Worlds 1 and 5, a new robot voice run (Studio dfa11ff, December 24); prompt S-411

Mr. Scott asked for the open mic rules to be fixed: World 5 r vowels, sh for ch, and World 1 short vowels after j. New clips: 3,870 (236 words that the Dec 23 run did not use, each read right and wrong by 5 robot voices; 74.5 minutes of audio, about $2.07 (corrected Dec 24: Azure rounds each clip up to a whole second); 0 failed answers). Files and saved answers: [tools/robot-voice-test/2026-12-24-w1-w5](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-24-w1-w5). Half of the words were held back and used once, as the fair check. Not tested: a real student voice, a Chromebook, audio by ear. Robot voices show "accepts wrong words" well and "refuses right words" only roughly.

**How big the problem is today** (a wrong reading counts as passing when 2 or more of 5 voices pass it):

| Group | Wrong readings that pass |
|---|---|
| World 1, words not starting with j, ch, sh or y | 29 of 168 (17%) |
| Words starting with j, ch, sh or y, each wrong short vowel | 48 of 132 (36%) |
| World 5 | 68 of 318 (21%) |

Why after j, ch, sh and y: the game switches off its "the checker is sure it heard another vowel" rule after those sounds, because they blur the vowel that follows.

**The fix: prompt [S-411](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md), prewritten ([studio-code/S-411](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-411)).** Same idea as S-406. When a word passes but the checker's first guess for the vowel is plainly another vowel, the Forge asks one Sound check with the word's three choices. It is never a miss by itself. A second small rule covers or words read with a plain long o ("cone" for core). S-411 needs S-406 built first.

| Group | Before | After S-411 |
|---|---|---|
| World 1 | 29 of 168 | 22 |
| j, ch, sh, y words | 48 of 132 | 20 |
| World 5 | 68 of 318 | 28 |
| Held-back words, all groups (the fair check) | 81 of 396 | 39 |

- **Cost to right readers:** 55 of 1,295 right robot readings get the extra tap (4 in 100). Real words: 12 of 874. Made-up words: 43 of 421, mostly because the robot voices read made-up words poorly.
- **Mr. Scott's own voice** (all 466 of his saved passing tries): 5 new Sound checks. Two of them are his planned wrong readings, "job" for jab, which pass today. So about 3 right readings in 460 get the tap.
- Pass and miss do not change for any saved answer, with the Spanish voice fit on or off. With the fit on, the vowel pairs Spanish does not keep apart raise no Sound check.
- World 7 ending words gain from it too: the base word can raise the check ("blopping" for blapping: 7 of 13 passing wrong clips checked, 1 of 38 right clips).
- Browser, fake mic, saved answers: every line passes at 1366 x 768, 1093 x 614 and 1093 x 500 in Worlds 1, 2 and 5 (Sound check opens, right tap pays, wrong tap is a miss, a clean reading forges at once, no console errors).

### Problems, ranked

1. **Rank 2, mic only, still open: sh for ch and v for b in World 5.** After S-411, 28 of 318 wrong World 5 readings still pass: 11 are sh and ch swaps ("sharge" for charge, "chort" for short), 6 are v for b ("vird" for bird), 11 are vowels the checker scores as right. Azure's answer does not show most of these; "sharge" comes back as a perfect "charge". Trial rules cost about 3 more Sound checks per 100 right readings and caught 2 or 3 wrong readings, so Claude left them out. Tap mode is the firm check for these. Sure.
2. **Rank 3: World 1 improves least** (29 to 22). Close vowel pairs (short e and a, short e and i) come back with both vowels near 100. No rule on this data separates them. Sure.
3. **Rank 3: the Sound check's three choices may not hold the word the student said** (chap read as "chop" shows chap, map, tap). The student still has to pick the right word by sound, so it works as a check, and a wrong tap is a miss. Sure.
4. **Watch:** robot voices credited only 76 to 78 in 100 right readings in Worlds 1 and 5. Mr. Scott's real voice does far better (60 of 60 on Dec 24), so this is a limit of the robot voices. A student voice has not been tested.

By hand (Mr. Scott, after S-406 and S-411 are built): the Done when list of S-411, with a headset.

---

## Test 180: the Settings screen, student view (Studio dfa11ff, December 24)

Mr. Scott asked for a look at the Settings screen: it is confusing, and parts are no longer used. Read `src/components/SettingsModal.tsx` and opened the screen as a new student in headless Chrome at 1366 x 768 and 1093 x 614. Picture of the whole student screen: [settings-student-2026-12-24.jpg](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/settings-student-2026-12-24.jpg). Lint and build pass. Not tested: audio by ear, a real mic, a Chromebook. Points 2 and 3 come from reading the code; nothing was heard or spoken.

**Size.** The student screen is 1,581 pixels tall. A Chromebook at 125% zoom shows 551 of them, so it is almost three screens of scrolling. The first screen is filled by the voice picker; Reading Font, Text Size and Spanish help start below it.

**Ranked problems**

1. **(Rank 2) A student can teach the mic a wrong reading, with no teacher lock.** In "Microphone & Nonsense Rune Tester", after a miss the screen offers Save "heard" for "word". One tap and that wrong reading counts as right for that word from then on. Fairly sure (code read; not tried on a real mic). The tester also shows raw PASS and MISS lines with the engine name, which is a developer tool on a student screen.
2. **(Rank 3) The voice picker no longer does anything useful.** "Rift Warden Voice Audition" offers six voices. The game holds 189 recorded lines for Leda and one sample line for each of the other five. Choosing another voice still plays Leda in cutscenes and tips, and four intel lines would fall back to the computer voice. Its text also says "recorded Azure voice library"; the clips are recorded with Gemini. The title screen's "Voice: Leda" button belongs to the same dead feature.
3. **(Rank 3) Student rows that are support decisions or developer words.** "Speak First Tries", "Spoken Runes (Azure)" and "Engine: Azure Pronunciation Assessment (Connected)" sit on the student screen. The first two change how reading is checked and belong to the teacher. "Reset All Voice Fits" is also open to students.
4. **(Rank 3) Order and names.** The title is "Settings, Voices & Reading Support". Sections run: voice picker, "Gameplay & Reading Display" (seven mixed rows), "Voice Verification", "Audio Volumes". Reading supports, battle choices and the tutorial button share one section. In Teacher Mode the teacher tools sit in three places (top, middle, bottom) in four colors.
5. **(Rank 4) Out-of-date help lines.** Text Size says it scales "the target word inside the Rune Forge"; it also sizes battle orders and scout reports. Reduced Motion says it steadies cutscenes; it also calms battle effects. "Ambient Music" controls the hum (music is still on hold). "Nonsense" should read "made-up".
6. **(Rank 4) Small grey help text.** Every help line is 12 pixel grey text.

**Claude's plan (Mr. Scott said yes, Dec 24; prompts S-408, S-409 and S-410)**

Student screen, titled "Settings", in this order:
- **Reading:** Reading Font, Text Size, Spanish help.
- **Battle:** Difficulty, Half Speed, Less Motion.
- **Sound:** the three sliders ("Ambient Music" becomes "Background sound").
- **Microphone** (hidden in Tap only mode, as now): one plain status line and the "Check a sound" buttons.
- **Help:** Replay tutorial; My report when a runner code is saved.
- Bottom: Teacher Tools, Done.

Removed for everyone: the voice picker and the title screen's "Voice: Leda" button (the voice stays Leda).

Moved behind the teacher lock: Speak First Tries, Spoken Runes, the mic tester with its Save button, Reset All Voice Fits, the Engine line.

Teacher Mode: all teacher tools in one block under the student rows, in three groups: Class setup, Reports, Testing.

---

## Test 179: the S-404 robot voice test (Studio dfa11ff, December 24)

48 readings of Gilded Crypt words, 5 robot voices, 240 clips, 5.3 minutes of audio; 240 of 240 answered. Scored on the Studio with and without S-404 (scratch copies). Files: [tools/robot-voice-test/w7l3](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/w7l3). Robot voices only; no real mic, no Chromebook. The browser's own speech text, which the game also reads for the Sound check, is not part of this test.

| Result | Today | With S-404 |
|---|---|---|
| Base only: lock, safe, finished, turn, paid, like, agree, take, spell | miss | Sound check in 39 of 45 clips, miss in 6 |
| Base only: vent | miss | Sound check 2, miss 3 |
| Base only: play, start, zump, chib, plish | miss | miss |
| Another prefix, miss wanted: mislike, displish | miss 10 of 10 | miss 10 of 10 |
| relock, repaid, revent | miss (1 pass) | Sound check 12, miss 3 |
| Right readings credited in 4 or 5 of 5 voices (16 words) | all but prevump | all but prevump |

Also: all 3,165 older saved robot answers and the four mic fixtures score the same with S-404; `s404.test.mts` 12 of 12; lint and build pass; the three edit files applied to dfa11ff give exactly the tested files.

**Weak rows**
1. **"thislike" for dislike passes 5 of 5** (2 of 5 today). The checker often hears a plain "dislike" as starting with th too, so no rule tried on paper separates them without refusing right readings. Claude's call: accept it. It is a speech sound swap and students are unlikely to read dis- that way. Sure of the counts.
2. **"relock" for unlock gets the Sound check, not a miss**, unless the browser also wrote relock. A right tap there pays. The checker cannot hear the difference between a wrong prefix and none here.
3. **raystart passes 3 of 5, ristart 3 of 5 and prevump 2 of 5:** the same as today.

**Result:** S-404 is ready. This misses the test plan's own bar (under 2 of 5 wrong readings credited) on thislike and raystart.

---

## Test 178: the World 6 mic rule, second pass, on the saved answers (Studio dfa11ff, December 24); prompt S-406

No new Studio build. Everything ran on the saved checker answers and on a scratch copy of dfa11ff with S-406 in. Files: [studio-code/S-406](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-406), [tools/studio-tests/w6-mic](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/studio-tests/w6-mic). Limits: robot voices and Mr. Scott's voice only; no student voice, no Chromebook, no audio by ear.

**What the saved answers show.** Of the wrong readings that pass today, about half look the same as a right reading in Azure's answer. A stricter pass or fail rule would refuse about 1 right reading in 20 to catch a quarter of them. So a second miss rule is the wrong tool.

**The decision (Claude).** A clearly wrong sound stays a miss (S-390, unchanged). A doubtful sound opens the Sound check the game already has: the student taps one of the word's own three sounds. Right pays as a spoken read; wrong is a normal miss. A doubt is Azure's first guess naming another consonant in the middle or end of the word, or another vowel that is not close to the right one.

**Fair check.** Before setting any limit, half of the Test 177 words were held back (picked by a hash of the word).

| | Wrong readings that plainly pass (2 or more of 5 voices) | Right readings sent to a Sound check |
|---|---|---|
| Tuning words | 29 of 64, now 14 | 11 of 328 (3%) |
| Held-back words | 11 of 28, now 6 | 8 of 201 (4%) |
| All | 40 of 92, now 20 | 19 of 529 |

- Pass and miss change for 0 saved answers in any world. Worlds 1 to 5 get no Sound check from this.
- Mr. Scott's own 62 tries from Dec 24: 0 Sound checks. His 1,551 older lines: unchanged.
- World 7 ending words: 0 of 135 right readings checked.
- In the browser (fake mic, saved answers, 1366 x 768, 1093 x 614, 1093 x 500): 42 of 42. "Plamet" for planet opens the Sound check, and plamet is one of planet's own three choices. S-404 still fits with S-406 in either order.

**Ranked problems**

1. **20 of 92 wrong readings still pass with no check** (rank 2, mic only; was rank 1). Examples: quite for quiet, hondred for hundred, canstruct for construct, vorder for border. Azure's first guess is the right sound in these, so nothing in its answer shows the slip. This is the limit of the checker. Tap mode and the Rift Scan stay the firm checks. Sure.
2. **Made-up World 6 words: 5 of 41 right robot readings open a Sound check** (rank 3). Robot voices read made-up words poorly (Mr. Scott passed three that all five robots failed), so the real rate is likely lower. Cost: one tap. Fairly sure; Mr. Scott's hand check will show.
3. **At 1093 x 500 the last word of the Sound check line is cut off** (rank 3, old). The line is also spoken. Same as the Sound checks already in the game.

**For Mr. Scott by hand after S-406 is synced:** the Done when list of [S-406](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md).

## Test 177: Mr. Scott's 60 real-voice words, and the fair check of the World 6 mic rule (Studio dfa11ff, December 24)

Azure Speech moved to the Standard plan today (Mr. Scott). Files: [tools/robot-voice-test/2026-12-24](https://github.com/jimmaoscott-lang/rift-runners/tree/main/tools/robot-voice-test/2026-12-24). Nothing was played in a browser. Limits: robot voices are clean adult voices; no student voice was used.

**Mr. Scott's 60 words (mic test page, headset): 60 of 60 right readings accepted.** Every check was Azure. Three first tries did not count and passed on the second: job (Azure returned all zeros and the page said try again), cling (too quiet), froze (the f scored 34, a clipped first sound). The made-up words shib, bape and gloin passed, though all 5 robot voices had failed them. The words that robot voices were refused on (cling and the World 6 list) passed in a real voice. 10 Rune Hall words in the game: no problems.

**The other 635 World 6 clips (75 words never used to set S-390):**
- Right readings credited: 366 of 374 clips (98%). No word was refused by 2 or more voices.
- Wrong readings accepted by 2 or more of 5 voices: **29 of 53** (the tuning set of Test 169 showed 11 of 40).
- Checker health: 0 azure-400 in 635 clips sent one at a time, and 0 in his 62 checks.

**Ranked problems**

1. **The World 6 mic rule still credits about half of the wrong readings on new words.** Why it matters: a student who says quite for quiet, caple for cable or underspand for understand is told the reading was right. Two kinds pass: one changed consonant in the middle (plamet, fifky, hunbred, riok), where Azure still scores the right sound near 100 but its own first guess is the wrong sound; and a changed vowel (hondred, dacument, happigh). Azure's first guess is a signal the rule does not use yet for long words. Sure of the count; the fix needs design (Opus), and replays free on the saved answers. Some of this is the limit of Azure's scoring: tap mode stays the firm check.
2. **A correct first sound is now and then clipped (froze, f 34) or Azure returns zeros (job).** One miss and one try again in 63 real tries. Small; the grace rules already cover most of it. Watch only.
3. **Stray azure-400 (seen 3 times in 20 this morning, during bursts): not seen again in 697 single checks.** It looks tied to several clips arriving at once. Watch when a class first uses the mic.

## Test 176: Gilded Crypt closed (Studio dfa11ff, December 24); W7-L3 stage 9

- **Mr. Scott:** all 140 clips passed his listening, and his play test passed. He won Expert on his third try with the Rift Anchor at 13 of 20.
- **Golden set saved** (`tools/studio-tests/golden_dfa11ff_w7l3.json`). Wins of 20, best plan and first try: Easy 20 and 20, Normal 20 and 20, Hard 19 and 8, Expert 17 and 0.
- **His plan, one way to win** (he does not call it the best): two Gamma Rays with Core Ray, two Arc Lances (one with its second specialty), a Chrono Tower, an Orbital Laser, an Ember Cannon and a Radar Tower. Saved as `tools/power-plan/step9w7l3/smart/scott_*.json`.
- **The Balance Lab does not repeat his win:** 0 of 20 with each of three guessed buying orders, at 95% and at 100% reading. His picture does not show the buying order, the timing or his hero powers, and Builder Mode was on, so I cannot tell whether a dial was changed. This is no reason to change the level: plans A, C, D and E still win 35 to 40 of 40.
- **No rank 1 or 2 problem is open.** The Studio has not changed since Test 175, so nothing was replayed.
- **Open, not holding the level:** S-404 (the prefix mic rule) after the robot voice test about Jan 1, the five prefix cards, 10 words on the real mic, a Chromebook.

---

## Test 175: the Gilded Crypt clips, S-397 and S-398 (Studio dfa11ff, December 24); W7-L3 stage 4

All 140 word clips and 5 rule lines are in. The sync changed only sound files and the log.

- **Clips:** words2 went from 753 to 893 and the rule lines from 157 to 162. No older clip moved. Every word, choice, word part, card word and rule line has a clip. check:audio shows only the 199 older lines.
- **Lint and build** pass. s396 with clips 5 of 5. **Browser:** w7l3_words_play.py 24 of 24 at both sizes; w7l3_play.py parts b and c 18 of 18.
- **[Listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html) rebuilt:** 140 clips under Changed only, all Gilded Crypt.
- **[Learning card page](https://jimmaoscott-lang.github.io/rift-runners/learning-card-check.html) rebuilt** with the five prefix cards. Page test: all pass. The builder missed the "What a prefix is" card at first, because it belongs to no lock; fixed.
- **S-405 is skipped** (Mr. Scott, Dec 24: the looks are fine). Test 174 problems 1 to 3 are closed as they are.

**Ranked problems:** none found by the checks. AI Studio needed several tries for six clips, so listen closely to **preploon and misflotch** (6 tries), **misuse and healed** (4), **misjudge and disvump** (3).

- **Decided (Mr. Scott, Dec 24):** the white hit blink on every other tower stays (Test 174, problem 4).
- **Not tested:** how the clips sound. That is his listening check. No real mic, no Chromebook.

---

