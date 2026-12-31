# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-593 (Batch 2 into the shop), then S-594 and S-595 (skin Batch 3, four pictures each). S-588 to S-592 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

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

# Ready: Batch 2 into the shop, and Batch 3's pictures

S-590, S-591 and S-592 pass ([Test 277](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)) and are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). Batch 1 is in the shop, and all eight Batch 2 skins are banked.

**Order:**
1. "Run S-593" (no pictures, so it uses no picture quota). Check the shop, sync.
2. "Run S-594", look at the four pictures, sync.
3. "Run S-595", look at the four pictures, sync. If the picture quota runs out partway, sync what is there and tell Claude.
4. Tell Claude "skin Batch 3 is synced". One last shop prompt follows.

## S-593: Skin Batch 2 goes in the shop

Status: ready
Prewritten code: yes ([studio-code/S-593](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-593); tested on Studio b03f8cb)
Goes with: [shop design](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SHOP-DESIGN.md), section 10; [Test 277](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)

PASTE INTO AI STUDIO:

```
Task S-593: put the eight Batch 2 skin pictures in the Skins shop. Looks only: no battle number changes. Do only this task. Files: src/data/skins.ts, src/game/sprites.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-593/. Read its README.md first.

1. Apply skins.ts.edits.txt to src/data/skins.ts (2 edits) and sprites.ts.edits.txt to src/game/sprites.ts (1 edit). Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: eight new skins for sale at 60 cogs each (Tesla Spire: Storm Cell; Acid Sprayer: Hazard; Rift Crystal Launcher: Jade; Sentinel Lens: Dragon Eye; Flak Cannon: Sand Storm; Harpoon Gun: Shark Bite; Laser Turret: Street Art; Tide Mortar: Kraken), and more closed white gaps on the SKIN_HOLES list so the map shows through seven skin pictures in battle.
2. In BUILD.md, after the Skin Batch 1 sentence, add: "Skin Batch 2 is in the shop (S-593, Dec 31): eight more for sale at 60 cogs each."

Leave alone: src/lib/shop.ts, src/components/SkinShopModal.tsx and the look of the shop, every price and feat already in skins.ts, the SKIN_HOLES entries of S-590, SPRITE_HOLES, the battle, the Balance Lab, every picture file. Do not add any other skin.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-593: skin Batch 2 in the shop (studio-code/S-593)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Skins on the title screen. Eight more towers have a new skin at 60 cogs: Storm Cell, Hazard, Jade, Dragon Eye, Sand Storm, Shark Bite, Street Art, Kraken.
3. Buy one, press Use, and start a level that has that tower. The tower on the map wears the skin.
4. With Dragon Eye on a Sentinel Lens, the map shows beside the eye, with no white patches.
5. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s593_shop.py` 36 of 36 at both sizes; `s590_shop.py` 29 of 29.

---

## S-594: Skin Batch 3, part 1: four skin pictures for the art bank. Sync now

Status: ready
Prewritten code: no (art only)
Goes with: [skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), SKIN-23 to SKIN-26

PASTE INTO AI STUDIO:

```
Task S-594: make four skin pictures for the art bank. Do only this task. Files: four new pictures in src/assets/images/, docs/SESSION-LOG.md.

This is an art bank task. Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, skins.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts, the shop or the Balance Lab. Do not add a picture to any level, defender list, shop list or loadout. Do not replace, rename or delete any existing picture. Do not make cutscene pictures.

THE RULE BEHIND EVERY SKIN: same tower, new materials. Students pick towers by shape, so the outline never changes. For each picture, pass the tower's own game picture (named in its request) as the reference and copy its shape exactly. Make the four pictures one at a time. After each one, compare it with its reference: if the outline, size or camera angle changed, or the background is not plain white, make it again before going on.

PICTURE 1 (SKIN-23, Cryo Cannon: Polar Night). Make a skin for the Cryo Cannon. Open src/assets/images/sprite_cryo_cannon_1797305271622.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: deep midnight blue ice and metal with tiny stars, soft green and violet bands of northern lights glowing across the barrel, pale blue frost on the rims, a glowing green tank on the side, dark blue wood on the base, and a green gem instead of the purple one. The curl of cold mist at the top stays pale blue. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_cryo_cannon_polarnight.jpg

PICTURE 2 (SKIN-24, Rocket Launcher: Race Day). Make a skin for the Rocket Launcher. Open src/assets/images/sprite_rocket_launcher_1797364207663.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: bright blue race car paint with two orange racing stripes on the launcher frame, a black and gray checkered band around the base, polished dark metal, and orange rocket tips. No race numbers, no sponsor marks. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rocket_launcher_raceday.jpg

PICTURE 3 (SKIN-25, Prism Tower: Stained Glass). Make a skin for the Prism Tower. Open src/assets/images/sprite_prism_tower_1797435515243.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: the clear crystal becomes a crystal made of many small stained glass panes in ruby red, amber, emerald green, sapphire blue and violet with thin black lines between them, lit from inside, blackened metal with gold edges for the holder, and more small colored glass panes set into the dark wood of the base. No clear or white panes. It costs the most in this batch, so it must look rich. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_prism_tower_stainedglass.jpg

PICTURE 4 (SKIN-26, Shock Trap: Arcade). Make a skin for the Shock Trap. Open src/assets/images/sprite_shock_trap_1797476106988.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: glossy black metal with thin glowing neon pink and neon blue lines in rings and straight paths, like a 1980s arcade machine, chrome bolts, four neon pink posts instead of the copper ones, pale blue sparks, and a bright neon blue gem in the center instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_shock_trap_arcade.jpg

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-594: art bank, added skin_cryo_cannon_polarnight.jpg, skin_rocket_launcher_raceday.jpg, skin_prism_tower_stainedglass.jpg, skin_shock_trap_arcade.jpg (not wired in)." Tell Mr. Scott each file name, its pixel size and its size in KB.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. AI Studio lists four files, each 512 x 512 and under 80 KB.
3. Each picture has the old tower's outline ([skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)), a plain white background and no letters. If one is off, tell AI Studio which one and what to fix.
4. Nothing looks different in the game or the shop.

CLAUDE TESTS AFTER:
No code file changed; `tools/skins-sheet/build.py` (sizes, outline 0.97 or more, white border); `gaps.py` for the shop prompt; no letters.

---

## S-595: Skin Batch 3, part 2: four skin pictures for the art bank. Sync now

Status: ready
Prewritten code: no (art only)
Goes with: [skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), SKIN-27 to SKIN-30

PASTE INTO AI STUDIO:

```
Task S-595: make four skin pictures for the art bank. Do only this task. Files: four new pictures in src/assets/images/, docs/SESSION-LOG.md.

This is an art bank task. Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, skins.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts, the shop or the Balance Lab. Do not add a picture to any level, defender list, shop list or loadout. Do not replace, rename or delete any existing picture. Do not make cutscene pictures.

THE RULE BEHIND EVERY SKIN: same tower, new materials. Students pick towers by shape, so the outline never changes. For each picture, pass the tower's own game picture (named in its request) as the reference and copy its shape exactly. Make the four pictures one at a time. After each one, compare it with its reference: if the outline, size or camera angle changed, or the background is not plain white, make it again before going on.

PICTURE 1 (SKIN-27, Plasma Cannon: Solar Flare). Make a skin for the Plasma Cannon. Open src/assets/images/sprite_plasma_cannon_1797526724037.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: deep navy blue metal with polished gold bands, a small bright yellow-gold sun with swirling fire on its surface glowing inside the barrel windows and the mouth, dark navy wood with small gold sun shapes on the base, and a yellow gem instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_plasma_cannon_solarflare.jpg

PICTURE 2 (SKIN-28, Sonic Cannon: Boom Box). Make a skin for the Sonic Cannon. Open src/assets/images/sprite_sonic_cannon_1797714828016.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a black speaker cone with a silver rim and a silver dome in the center instead of the brass horn, black metal floor plates, rows of small green, yellow and red level lights around the wide base, and a green gem instead of the purple one. The three sound rings above the cone stay in the same places, in bright lime green. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_sonic_cannon_boombox.jpg

PICTURE 3 (SKIN-29, Missile Silo: Retro Rocket). Make a skin for the Missile Silo. Open src/assets/images/sprite_missile_silo_1797795611966.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a 1950s comic book space rocket look: a shiny cherry red rocket tip on a polished chrome rocket body with one round blue window, turquoise painted doors, chrome bands, a turquoise and cream striped base with a dark outline, and a red gem instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_missile_silo_retrorocket.jpg

PICTURE 4 (SKIN-30, Nova Bomb: Eight Ball). Make a skin for the Nova Bomb. Open src/assets/images/sprite_nova_bomb_1798404861982.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: the big ball becomes a glossy black pool ball with one off-white circle on its front and a bold black number 8 inside the circle, a soft shine on the upper right, polished dark wood and green felt panels on the base, brass bands and claws, and a green gem instead of the purple one. The 8 is the only number or letter in the picture. No other words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_nova_bomb_eightball.jpg

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-595: art bank, added skin_plasma_cannon_solarflare.jpg, skin_sonic_cannon_boombox.jpg, skin_missile_silo_retrorocket.jpg, skin_nova_bomb_eightball.jpg (not wired in)." Tell Mr. Scott each file name, its pixel size and its size in KB.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. AI Studio lists four files, each 512 x 512 and under 80 KB.
3. Each picture has the old tower's outline ([skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)), a plain white background and no letters. If one is off, tell AI Studio which one and what to fix.
4. Nothing looks different in the game or the shop.

CLAUDE TESTS AFTER:
No code file changed; `tools/skins-sheet/build.py` (sizes, outline 0.97 or more, white border); `gaps.py` for the shop prompt; no letters.
