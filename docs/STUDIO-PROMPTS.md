# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-588, then S-589 (skin Batch 1, four pictures each). S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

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

# Ready: skin Batch 1 in two prompts

Mr. Scott asked (Dec 31) for the skins in batches, the way the cutscene pictures were made. Each prompt paints four skins for the art bank and changes no code, so the shop stays the same until Claude writes the shop prompt. S-574, S-584 and S-585 pass ([Test 274](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) and are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

**Order:**
1. "Run S-588", look at the four pictures, sync.
2. "Run S-589", look at the four pictures, sync. If the picture quota runs out partway, sync what is there and tell Claude.
3. Tell Claude "skin Batch 1 is synced". Claude checks the eight pictures, writes the shop prompt, and writes Batches 2 and 3 the same way.

## S-588: Skin Batch 1, part 1: four skin pictures for the art bank. Sync now

Status: ready
Prewritten code: no (art only)
Goes with: [skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), SKIN-7 to SKIN-10; Mr. Scott asked for skins in batches, December 31

PASTE INTO AI STUDIO:

```
Task S-588: make four skin pictures for the art bank. Do only this task. Files: four new pictures in src/assets/images/, docs/SESSION-LOG.md.

This is an art bank task. Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts, the shop or the Balance Lab. Do not add a picture to any level, defender list, shop list or loadout. Do not replace, rename or delete any existing picture. Do not make cutscene pictures.

THE RULE BEHIND EVERY SKIN: same tower, new materials. Students pick towers by shape, so the outline never changes. For each picture, pass the tower's own game picture (named in its request) as the reference and copy its shape exactly. Make the four pictures one at a time. After each one, compare it with its reference: if the outline, size or camera angle changed, or the background is not plain white, make it again before going on.

PICTURE 1 (SKIN-7, Archer Tower: Night Watch). Make a skin for the Archer Tower. Open src/assets/images/sprite_archer_tower_1795459978495.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark navy blue painted wood instead of the orange-brown wood, dull silver roof tiles instead of the blue ones, dark slate stone at the bottom, warm yellow lamplight glowing inside the windows and under the roof, and a plain dark blue flag with a silver edge instead of the red flag. The archer inside stays, in a dark hooded cloak. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_archer_tower_nightwatch.jpg

PICTURE 2 (SKIN-8, Frost Totem: Black Ice). Make a skin for the Frost Totem. Open src/assets/images/sprite_frost_totem_1795459978997.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: smoky black and deep blue ice instead of the bright cyan ice, with thin bright blue veins of light running through the crystals, a cold blue glow at the heart of the ice, and near-black stone steps with a dusting of blue-gray frost. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_frost_totem_blackice.jpg

PICTURE 3 (SKIN-9, Spike Pit: Dragon Teeth). Make a skin for the Spike Pit. Open src/assets/images/sprite_spike_pit_1795459979609.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: curved ivory dragon fangs with dark tips instead of the cyan crystal spikes, standing in the same places in the same pit, a dark red stone border instead of the gray one, a blackened iron ring, and a faint red glow deep in the pit. No blood, no skulls, no gums. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_spike_pit_dragonteeth.jpg

PICTURE 4 (SKIN-10, Ember Cannon: Dragon Scale). Make a skin for the Ember Cannon. Open src/assets/images/sprite_ember_cannon_1795467448994.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: overlapping deep red dragon scales covering the barrel, polished gold bands and rivets, dark red stone with gold trim for the tower base, and bright yellow-orange fire in the mouth of the barrel. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_ember_cannon_dragonscale.jpg

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-588: art bank, added skin_archer_tower_nightwatch.jpg, skin_frost_totem_blackice.jpg, skin_spike_pit_dragonteeth.jpg, skin_ember_cannon_dragonscale.jpg (not wired in)." Tell Mr. Scott each file name, its pixel size and its size in KB.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. AI Studio lists four files, each 512 x 512 and under 80 KB.
3. Look at the four pictures next to the old towers on the [picture sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg). Each has the old tower's outline and a plain white background, and no letters. If one is off, tell AI Studio which one and what to fix, for example: "Paint SKIN-7 again. Same tower shape as the original. You changed the outline."
4. Nothing looks different in the game or the shop.

CLAUDE TESTS AFTER:
No code file changed; four files, 512 x 512, under 80 KB; each outline against its tower picture; white background and pale edges (the white gap list for the shop prompt); no letters.

---

## S-589: Skin Batch 1, part 2: four skin pictures for the art bank. Sync now

Status: ready
Prewritten code: no (art only)
Goes with: [skins art list](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), SKIN-11 to SKIN-14; Mr. Scott asked for skins in batches, December 31

PASTE INTO AI STUDIO:

```
Task S-589: make four skin pictures for the art bank. Do only this task. Files: four new pictures in src/assets/images/, docs/SESSION-LOG.md.

This is an art bank task. Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts, the shop or the Balance Lab. Do not add a picture to any level, defender list, shop list or loadout. Do not replace, rename or delete any existing picture. Do not make cutscene pictures.

THE RULE BEHIND EVERY SKIN: same tower, new materials. Students pick towers by shape, so the outline never changes. For each picture, pass the tower's own game picture (named in its request) as the reference and copy its shape exactly. Make the four pictures one at a time. After each one, compare it with its reference: if the outline, size or camera angle changed, or the background is not plain white, make it again before going on.

PICTURE 1 (SKIN-11, Stone Golem: Steel Giant). Make a skin for the Stone Golem. Open src/assets/images/sprite_stone_golem_1795459980272.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: riveted plates of brushed steel instead of stone, dark iron joints, a few worn streaks of orange paint on the shoulders and fists in the places where the moss grows now, small glowing orange vents where the chest and arm runes are now, and glowing orange eyes. It keeps the same face, pose and body, only made of steel. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_stone_golem_steelgiant.jpg

PICTURE 2 (SKIN-12, Gravity Snare: Black Hole). Make a skin for the Gravity Snare. Open src/assets/images/sprite_gravity_snare_1795713153066.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a pure black circle in the center with a thin burning orange and gold ring of light bending around it, deep black space with small stars on the inner rings instead of the purple swirl, and dark gunmetal plates with orange lights on the outer frame. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_gravity_snare_blackhole.jpg

PICTURE 3 (SKIN-13, Archer Tower: Runeforged). Make a rare skin for the Archer Tower. Open src/assets/images/sprite_archer_tower_1795459978495.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark charcoal stone and blackened wood for the whole tower, glowing gold runes cut into the walls and the stone base (invented shapes made only of short straight lines and diamonds), gold-edged black roof tiles, a warm gold light inside, and a black flag with one gold diamond. It must look special and rare, clearly fancier than the shop skins. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_archer_tower_runeforged.jpg

PICTURE 4 (SKIN-14, Ember Cannon: Warden's Iron). Make a rare skin for the Ember Cannon. Open src/assets/images/sprite_ember_cannon_1795467448994.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: cold gray-black hammered iron armor plates with heavy rivets instead of the brown stone, deep scratches and dents from battle, deep crimson red light (not orange) glowing in the seams between the plates and in the mouth of the barrel, and one small plain castle tower shape glowing red on the front of the base. Look at src/assets/images/sprite_iron_warden_boss_1795713149232.jpg for the armor style, but do not add horns, spikes or anything that changes the outline. It must look special and rare. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_ember_cannon_wardensiron.jpg

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-589: art bank, added skin_stone_golem_steelgiant.jpg, skin_gravity_snare_blackhole.jpg, skin_archer_tower_runeforged.jpg, skin_ember_cannon_wardensiron.jpg (not wired in)." Tell Mr. Scott each file name, its pixel size and its size in KB.
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. AI Studio lists four files, each 512 x 512 and under 80 KB.
3. Look at the four pictures next to the old towers on the [picture sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg). Each has the old tower's outline and a plain white background, and no letters. If one is off, tell AI Studio which one and what to fix, for example: "Paint SKIN-11 again. Same tower shape as the original. You changed the outline."
4. Nothing looks different in the game or the shop.

CLAUDE TESTS AFTER:
No code file changed; four files, 512 x 512, under 80 KB; each outline against its tower picture; white background and pale edges (the white gap list for the shop prompt); no letters.
