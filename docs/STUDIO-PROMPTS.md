# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-590 (Batch 1 into the shop), then S-591 and S-592 (skin Batch 2, four pictures each). S-588 and S-589 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569, S-571 to S-587 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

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

# Ready: Batch 1 into the shop, and Batch 2's pictures

S-588 and S-589 pass ([Test 276](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)) and are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). All eight Batch 1 skins are banked.

**Order:**
1. "Run S-590" (no pictures, so it uses no picture quota). Check the shop, sync.
2. "Run S-591", look at the four pictures, sync.
3. "Run S-592", look at the four pictures, sync. If the picture quota runs out partway, sync what is there and tell Claude.
4. Tell Claude "skin Batch 2 is synced".

## S-590: Skin Batch 1 goes in the shop

Status: ready
Prewritten code: yes ([studio-code/S-590](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-590); tested on Studio 750a431)
Goes with: [shop design](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SHOP-DESIGN.md), section 10; [Test 276](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)

PASTE INTO AI STUDIO:

```
Task S-590: put the eight Batch 1 skin pictures in the Skins shop. Looks only: no battle number changes. Do only this task. Files: src/data/skins.ts, src/game/sprites.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-590/. Read its README.md first.

1. Apply skins.ts.edits.txt to src/data/skins.ts and sprites.ts.edits.txt to src/game/sprites.ts. Each file has 2 edits. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: six new skins for sale (Archer Tower: Night Watch 40 cogs; Frost Totem: Black Ice 40; Spike Pit: Dragon Teeth 40; Ember Cannon: Dragon Scale 60; Stone Golem: Steel Giant 60; Gravity Snare: Black Hole 60), the pictures of the two rare skins (Archer Tower: Runeforged; Ember Cannon: Warden's Iron), and a list of closed white gaps so the map shows through four skin pictures in battle.
2. In BUILD.md, on the "Skins and music" line, add: "Skin Batch 1 is in the shop (S-590, Dec 31): six more for sale and the pictures of Runeforged and Warden's Iron. Names, prices and feats live in src/data/skins.ts and are Claude's. A student who earned a rare skin before its picture existed owns it at once; no late banner."

Leave alone: src/lib/shop.ts, src/components/SkinShopModal.tsx and the look of the shop, every price and feat already in skins.ts, SPRITE_HOLES, the battle, the Balance Lab, every picture file. Do not add any other skin.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-590: skin Batch 1 in the shop (studio-code/S-590)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Skins on the title screen. The Archer Tower has Night Watch (40 cogs) and Runeforged (rare). The Ember Cannon has Dragon Scale (60) and Warden's Iron (rare). The Frost Totem, Spike Pit, Stone Golem and Gravity Snare each have one new skin.
3. Buy one, press Use, and start a level that has that tower. The tower on the map wears the skin.
4. With Steel Giant on a Stone Golem, the map shows under its arm, with no white patch.
5. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s590_shop.py` 29 of 29 at both sizes; `s214_215_shop.py` 36 of 37 (the old "no Warden's Iron" line).

---

## S-591: Skin Batch 2, part 1: four skin pictures for the art bank. Sync now

Status: ready
Prewritten code: no (art only)
Goes with: [skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), SKIN-15 to SKIN-18

PASTE INTO AI STUDIO:

```
Task S-591: make four skin pictures for the art bank. Do only this task. Files: four new pictures in src/assets/images/, docs/SESSION-LOG.md.

This is an art bank task. Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, skins.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts, the shop or the Balance Lab. Do not add a picture to any level, defender list, shop list or loadout. Do not replace, rename or delete any existing picture. Do not make cutscene pictures.

THE RULE BEHIND EVERY SKIN: same tower, new materials. Students pick towers by shape, so the outline never changes. For each picture, pass the tower's own game picture (named in its request) as the reference and copy its shape exactly. Make the four pictures one at a time. After each one, compare it with its reference: if the outline, size or camera angle changed, or the background is not plain white, make it again before going on.

PICTURE 1 (SKIN-15, Tesla Spire: Storm Cell). Make a skin for the Tesla Spire. Open src/assets/images/sprite_tesla_spire_1795474930821.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark blue-gray metal like a thundercloud, glossy electric-yellow coils instead of the copper ones, dark navy stone at the bottom with yellow trim, and a small dark storm cloud with blue lightning trapped inside the glass ball at the top. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tesla_spire_stormcell.jpg

PICTURE 2 (SKIN-16, Acid Sprayer: Hazard). Make a skin for the Acid Sprayer. Open src/assets/images/sprite_acid_sprayer_1796266374674.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: worn yellow and black diagonal warning stripes painted on the stone tank and the base, dark steel pipes and a dark steel nozzle instead of brass, small chips and rust on the paint. The bright green acid in the windows and the green drip stay. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_acid_sprayer_hazard.jpg

PICTURE 3 (SKIN-17, Rift Crystal Launcher: Jade). Make a skin for the Rift Crystal Launcher. Open src/assets/images/sprite_rift_crystal_launcher_1796407869317.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a clear green jade crystal instead of the purple one, small green crystals beside it, dark green carved stone with simple wave lines for the base, and polished gold bands. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rift_crystal_launcher_jade.jpg

PICTURE 4 (SKIN-18, Sentinel Lens: Dragon Eye). Make a skin for the Sentinel Lens. Open src/assets/images/sprite_sentinel_lens_1796656766483.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: the round glass becomes a giant golden dragon eye with a tall black slit pupil and fine amber lines around it, the round frame is covered in small dark green scales, and the base is dark stone with bronze bands. The eye fills the same round shape as the glass. No blood and no eyelid outside the frame. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_sentinel_lens_dragoneye.jpg

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-591: art bank, added skin_tesla_spire_stormcell.jpg, skin_acid_sprayer_hazard.jpg, skin_rift_crystal_launcher_jade.jpg, skin_sentinel_lens_dragoneye.jpg (not wired in)." Tell Mr. Scott each file name, its pixel size and its size in KB.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. AI Studio lists four files, each 512 x 512 and under 80 KB.
3. Each picture has the old tower's outline ([skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)), a plain white background and no letters. If one is off, tell AI Studio which one and what to fix.
4. Nothing looks different in the game or the shop.

CLAUDE TESTS AFTER:
No code file changed; `tools/skins-sheet/build.py` (sizes, outline 0.97 or more, white border); `gaps.py` for the shop prompt; no letters.

---

## S-592: Skin Batch 2, part 2: four skin pictures for the art bank. Sync now

Status: ready
Prewritten code: no (art only)
Goes with: [skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), SKIN-19 to SKIN-22

PASTE INTO AI STUDIO:

```
Task S-592: make four skin pictures for the art bank. Do only this task. Files: four new pictures in src/assets/images/, docs/SESSION-LOG.md.

This is an art bank task. Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, skins.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts, the shop or the Balance Lab. Do not add a picture to any level, defender list, shop list or loadout. Do not replace, rename or delete any existing picture. Do not make cutscene pictures.

THE RULE BEHIND EVERY SKIN: same tower, new materials. Students pick towers by shape, so the outline never changes. For each picture, pass the tower's own game picture (named in its request) as the reference and copy its shape exactly. Make the four pictures one at a time. After each one, compare it with its reference: if the outline, size or camera angle changed, or the background is not plain white, make it again before going on.

PICTURE 1 (SKIN-19, Flak Cannon: Sand Storm). Make a skin for the Flak Cannon. Open src/assets/images/sprite_flak_cannon_1796658262190.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: desert camouflage paint in tan, sand and brown patches on the gun body and the base, matte dark brown barrels, dusty worn edges, brass shells, and an amber gem instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_flak_cannon_sandstorm.jpg

PICTURE 2 (SKIN-20, Harpoon Gun: Shark Bite). Make a skin for the Harpoon Gun. Open src/assets/images/sprite_harpoon_gun_1796921119202.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: smooth blue-gray shark skin paint on the gun body with a pale gray underside, a painted shark mouth with a row of sharp teeth and one small painted eye on the side of the gun, a polished steel harpoon, dark blue painted wood on the base, and a sea-blue gem instead of the purple one. The mouth and eye are flat paint, like the nose of an old airplane. No blood, no fins and nothing added to the outline. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_harpoon_gun_sharkbite.jpg

PICTURE 3 (SKIN-21, Laser Turret: Street Art). Make a skin for the Laser Turret. Open src/assets/images/sprite_laser_turret_1796956696480.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: matte black metal and black wood covered in bright spray paint: splashes, drips, arrows and stars in hot pink, turquoise, yellow and orange, with a hot pink glowing lens at the top and a turquoise gem instead of the purple one. Paint shapes only. No tags, names or anything that looks like writing. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_laser_turret_streetart.jpg

PICTURE 4 (SKIN-22, Tide Mortar: Kraken). Make a skin for the Tide Mortar. Open src/assets/images/sprite_tide_mortar_1797046500113.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark teal metal with deep red octopus tentacles painted and carved flat around the barrel, rows of small round pale-orange suckers, blackened bronze bands, sea-green light inside the barrel, dark wet wood on the base, and a sea-green gem instead of the purple one. The tentacles stay flat on the metal and never stick out past the outline. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tide_mortar_kraken.jpg

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-592: art bank, added skin_flak_cannon_sandstorm.jpg, skin_harpoon_gun_sharkbite.jpg, skin_laser_turret_streetart.jpg, skin_tide_mortar_kraken.jpg (not wired in)." Tell Mr. Scott each file name, its pixel size and its size in KB.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. AI Studio lists four files, each 512 x 512 and under 80 KB.
3. Each picture has the old tower's outline ([skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)), a plain white background and no letters. If one is off, tell AI Studio which one and what to fix.
4. Nothing looks different in the game or the shop.

CLAUDE TESTS AFTER:
No code file changed; `tools/skins-sheet/build.py` (sizes, outline 0.97 or more, white border); `gaps.py` for the shop prompt; no letters.
