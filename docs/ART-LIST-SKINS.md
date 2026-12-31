# Skins Art List (the art bank)

Updated December 29, 2026 (Claude), checked against Studio e979713. **24 new skins are ready to make: SKIN-7 to SKIN-30, in three batches of eight.** SKIN-1 to SKIN-6 are done and in the shop. Skins are looks only (Mr. Scott, Dec 11). A new picture changes nothing for students until Claude writes the prompt that puts it in the shop.

Prices, rare feats and what comes later: [shop design](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SHOP-DESIGN.md), section 10.

## Before you start

- **Finish S-534 and sync it first.** S-534 stopped partway, and a sync sends everything in AI Studio to the live game, half-done work included. Start the skins after that sync.
- Pictures use up the AI Studio daily limit too. If the limit is close, do the game prompts first.

## How to use this list (Mr. Scott)

**Faster way (Dec 31):** each batch is also written as two prompts, four skins each. Batch 1 is done (S-588, S-589). Batch 2: say "Run S-591", sync, then "Run S-592", sync ([prompts page](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-PROMPTS.md)). The steps below still work for one picture at a time.


1. Open AI Studio. Paste the **Banking rules** below once at the start of each sitting.
2. Copy one **Art request** (the gray box) and paste it. One picture at a time.
3. Compare it with the old tower on the [picture sheet of all 24](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg), then use **Check it**. Shrink it to about 64 pixels high: you must still tell which tower it is.
4. If it is off, say what to fix, for example: "Same tower shape as the original. You changed the outline."
5. Sync after each batch. You may stop partway through a batch and sync what you have. A batch is 8 files and under 1 MB.
6. Tell Claude which are done. Claude ticks the boxes and writes the prompt that puts them in the shop. You do not have to wait for all three batches.

Skip any skin you or your son do not like, and send his own ideas to Claude. Any idea works if it keeps the tower's outline.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give.
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

**The rules behind every skin:** same tower, new materials. Students pick towers by shape, so the outline never changes. A skin also never makes a tower look like a different kind of tower (no Frost Totem on fire). Shots and effects keep their normal colors.

## All 24 at a glance

| Piece | Batch | Tower | Skin | Price | File |
|---|---|---|---|---|---|
| SKIN-7 | 1 | Archer Tower | Night Watch | 40 cogs | `skin_archer_tower_nightwatch.jpg` |
| SKIN-8 | 1 | Frost Totem | Black Ice | 40 cogs | `skin_frost_totem_blackice.jpg` |
| SKIN-9 | 1 | Spike Pit | Dragon Teeth | 40 cogs | `skin_spike_pit_dragonteeth.jpg` |
| SKIN-10 | 1 | Ember Cannon | Dragon Scale | 60 cogs | `skin_ember_cannon_dragonscale.jpg` |
| SKIN-11 | 1 | Stone Golem | Steel Giant | 60 cogs | `skin_stone_golem_steelgiant.jpg` |
| SKIN-12 | 1 | Gravity Snare | Black Hole | 60 cogs | `skin_gravity_snare_blackhole.jpg` |
| SKIN-13 | 1 | Archer Tower | Runeforged | Rare: read 1,000 words in battles | `skin_archer_tower_runeforged.jpg` |
| SKIN-14 | 1 | Ember Cannon | Warden's Iron | Rare: win The Furnace Core on Expert | `skin_ember_cannon_wardensiron.jpg` |
| SKIN-15 | 2 | Tesla Spire | Storm Cell | 60 cogs | `skin_tesla_spire_stormcell.jpg` |
| SKIN-16 | 2 | Acid Sprayer | Hazard | 60 cogs | `skin_acid_sprayer_hazard.jpg` |
| SKIN-17 | 2 | Rift Crystal Launcher | Jade | 60 cogs | `skin_rift_crystal_launcher_jade.jpg` |
| SKIN-18 | 2 | Sentinel Lens | Dragon Eye | 60 cogs | `skin_sentinel_lens_dragoneye.jpg` |
| SKIN-19 | 2 | Flak Cannon | Sand Storm | 60 cogs | `skin_flak_cannon_sandstorm.jpg` |
| SKIN-20 | 2 | Harpoon Gun | Shark Bite | 60 cogs | `skin_harpoon_gun_sharkbite.jpg` |
| SKIN-21 | 2 | Laser Turret | Street Art | 60 cogs | `skin_laser_turret_streetart.jpg` |
| SKIN-22 | 2 | Tide Mortar | Kraken | 60 cogs | `skin_tide_mortar_kraken.jpg` |
| SKIN-23 | 3 | Cryo Cannon | Polar Night | 60 cogs | `skin_cryo_cannon_polarnight.jpg` |
| SKIN-24 | 3 | Rocket Launcher | Race Day | 60 cogs | `skin_rocket_launcher_raceday.jpg` |
| SKIN-25 | 3 | Prism Tower | Stained Glass | 100 cogs | `skin_prism_tower_stainedglass.jpg` |
| SKIN-26 | 3 | Shock Trap | Arcade | 60 cogs | `skin_shock_trap_arcade.jpg` |
| SKIN-27 | 3 | Plasma Cannon | Solar Flare | 60 cogs | `skin_plasma_cannon_solarflare.jpg` |
| SKIN-28 | 3 | Sonic Cannon | Boom Box | 60 cogs | `skin_sonic_cannon_boombox.jpg` |
| SKIN-29 | 3 | Missile Silo | Retro Rocket | 60 cogs | `skin_missile_silo_retrorocket.jpg` |
| SKIN-30 | 3 | Nova Bomb | Eight Ball | 60 cogs | `skin_nova_bomb_eightball.jpg` |

## Batch 1: the towers students meet first (do this batch first)

Six shop skins and the two rare skins that students can already earn but cannot see.

### [x] SKIN-7. Archer Tower: Night Watch

Price: 40 cogs

Art request:
```
Make a skin for the Archer Tower. Open src/assets/images/sprite_archer_tower_1795459978495.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark navy blue painted wood instead of the orange-brown wood, dull silver roof tiles instead of the blue ones, dark slate stone at the bottom, warm yellow lamplight glowing inside the windows and under the roof, and a plain dark blue flag with a silver edge instead of the red flag. The archer inside stays, in a dark hooded cloak. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_archer_tower_nightwatch.jpg
```
Check it: the outline matches the old Archer Tower; it looks like a tower at night with its lamps lit, and the lamplight shows at small size.

### [x] SKIN-8. Frost Totem: Black Ice

Price: 40 cogs

Art request:
```
Make a skin for the Frost Totem. Open src/assets/images/sprite_frost_totem_1795459978997.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: smoky black and deep blue ice instead of the bright cyan ice, with thin bright blue veins of light running through the crystals, a cold blue glow at the heart of the ice, and near-black stone steps with a dusting of blue-gray frost. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_frost_totem_blackice.jpg
```
Check it: the outline matches the old Frost Totem; it still reads as ice (dark, shiny, blue light inside) and does not look like rock or coal.

### [x] SKIN-9. Spike Pit: Dragon Teeth

Price: 40 cogs

Art request:
```
Make a skin for the Spike Pit. Open src/assets/images/sprite_spike_pit_1795459979609.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: curved ivory dragon fangs with dark tips instead of the cyan crystal spikes, standing in the same places in the same pit, a dark red stone border instead of the gray one, a blackened iron ring, and a faint red glow deep in the pit. No blood, no skulls, no gums. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_spike_pit_dragonteeth.jpg
```
Check it: the outline matches the old Spike Pit; the fangs stand out from the dark pit at small size, and there is no blood.

### [x] SKIN-10. Ember Cannon: Dragon Scale

Price: 60 cogs

Art request:
```
Make a skin for the Ember Cannon. Open src/assets/images/sprite_ember_cannon_1795467448994.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: overlapping deep red dragon scales covering the barrel, polished gold bands and rivets, dark red stone with gold trim for the tower base, and bright yellow-orange fire in the mouth of the barrel. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_ember_cannon_dragonscale.jpg
```
Check it: the outline matches the old Ember Cannon; the scales show on the barrel, and it is clearly redder and brighter than the standard Ember Cannon.

### [x] SKIN-11. Stone Golem: Steel Giant

Price: 60 cogs

Art request:
```
Make a skin for the Stone Golem. Open src/assets/images/sprite_stone_golem_1795459980272.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: riveted plates of brushed steel instead of stone, dark iron joints, a few worn streaks of orange paint on the shoulders and fists in the places where the moss grows now, small glowing orange vents where the chest and arm runes are now, and glowing orange eyes. It keeps the same face, pose and body, only made of steel. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_stone_golem_steelgiant.jpg
```
Check it: the outline matches the old Stone Golem; same pose and fists as the Stone Golem, clearly metal, no moss left.

### [x] SKIN-12. Gravity Snare: Black Hole

Price: 60 cogs

Art request:
```
Make a skin for the Gravity Snare. Open src/assets/images/sprite_gravity_snare_1795713153066.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a pure black circle in the center with a thin burning orange and gold ring of light bending around it, deep black space with small stars on the inner rings instead of the purple swirl, and dark gunmetal plates with orange lights on the outer frame. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_gravity_snare_blackhole.jpg
```
Check it: the outline matches the old Gravity Snare; the black center and the orange ring show at small size, with no purple left.

### [x] SKIN-13. Archer Tower: Runeforged

Price: Rare: read 1,000 words in battles

Art request:
```
Make a rare skin for the Archer Tower. Open src/assets/images/sprite_archer_tower_1795459978495.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark charcoal stone and blackened wood for the whole tower, glowing gold runes cut into the walls and the stone base (invented shapes made only of short straight lines and diamonds), gold-edged black roof tiles, a warm gold light inside, and a black flag with one gold diamond. It must look special and rare, clearly fancier than the shop skins. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_archer_tower_runeforged.jpg
```
Check it: the outline matches the old Archer Tower; the gold runes glow at small size, no rune looks like a real letter or symbol, and it looks fancier than Night Watch.

### [x] SKIN-14. Ember Cannon: Warden's Iron

Price: Rare: win The Furnace Core on Expert

Art request:
```
Make a rare skin for the Ember Cannon. Open src/assets/images/sprite_ember_cannon_1795467448994.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: cold gray-black hammered iron armor plates with heavy rivets instead of the brown stone, deep scratches and dents from battle, deep crimson red light (not orange) glowing in the seams between the plates and in the mouth of the barrel, and one small plain castle tower shape glowing red on the front of the base. Look at src/assets/images/sprite_iron_warden_boss_1795713149232.jpg for the armor style, but do not add horns, spikes or anything that changes the outline. It must look special and rare. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_ember_cannon_wardensiron.jpg
```
Check it: the outline matches the old Ember Cannon; it looks armored and battle-worn, and the glow is crimson, so nobody mixes it up with the standard orange one.

**After SKIN-14:** sync now, look for a new top line on the [Studio commits page](https://github.com/jimmaoscott-lang/rift-runners-studio/commits/main), and tell Claude "skin Batch 1 is synced."

## Batch 2: Worlds 1 to 4

Eight shop skins, 60 cogs each.

### [ ] SKIN-15. Tesla Spire: Storm Cell

Price: 60 cogs

Art request:
```
Make a skin for the Tesla Spire. Open src/assets/images/sprite_tesla_spire_1795474930821.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark blue-gray metal like a thundercloud, glossy electric-yellow coils instead of the copper ones, dark navy stone at the bottom with yellow trim, and a small dark storm cloud with blue lightning trapped inside the glass ball at the top. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tesla_spire_stormcell.jpg
```
Check it: the outline matches the old Tesla Spire; the yellow coils show at small size, and it does not look like the Glacier or Rift Shadow skin.

### [ ] SKIN-16. Acid Sprayer: Hazard

Price: 60 cogs

Art request:
```
Make a skin for the Acid Sprayer. Open src/assets/images/sprite_acid_sprayer_1796266374674.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: worn yellow and black diagonal warning stripes painted on the stone tank and the base, dark steel pipes and a dark steel nozzle instead of brass, small chips and rust on the paint. The bright green acid in the windows and the green drip stay. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_acid_sprayer_hazard.jpg
```
Check it: the outline matches the old Acid Sprayer; the yellow and black stripes and the green acid both show at small size.

### [ ] SKIN-17. Rift Crystal Launcher: Jade

Price: 60 cogs

Art request:
```
Make a skin for the Rift Crystal Launcher. Open src/assets/images/sprite_rift_crystal_launcher_1796407869317.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a clear green jade crystal instead of the purple one, small green crystals beside it, dark green carved stone with simple wave lines for the base, and polished gold bands. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rift_crystal_launcher_jade.jpg
```
Check it: the outline matches the old Rift Crystal Launcher; the big crystal is clearly green and the gold bands show.

### [ ] SKIN-18. Sentinel Lens: Dragon Eye

Price: 60 cogs

Art request:
```
Make a skin for the Sentinel Lens. Open src/assets/images/sprite_sentinel_lens_1796656766483.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: the round glass becomes a giant golden dragon eye with a tall black slit pupil and fine amber lines around it, the round frame is covered in small dark green scales, and the base is dark stone with bronze bands. The eye fills the same round shape as the glass. No blood and no eyelid outside the frame. No words, letters, numbers, logos or real-world symbols. Where the tower has small carved marks, use plain diamonds and short straight lines instead. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_sentinel_lens_dragoneye.jpg
```
Check it: the outline matches the old Sentinel Lens; it reads as an eye at small size and looks cool, not gross.

### [ ] SKIN-19. Flak Cannon: Sand Storm

Price: 60 cogs

Art request:
```
Make a skin for the Flak Cannon. Open src/assets/images/sprite_flak_cannon_1796658262190.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: desert camouflage paint in tan, sand and brown patches on the gun body and the base, matte dark brown barrels, dusty worn edges, brass shells, and an amber gem instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_flak_cannon_sandstorm.jpg
```
Check it: the outline matches the old Flak Cannon; the tan patches show at small size, and the barrels are still easy to see.

### [ ] SKIN-20. Harpoon Gun: Shark Bite

Price: 60 cogs

Art request:
```
Make a skin for the Harpoon Gun. Open src/assets/images/sprite_harpoon_gun_1796921119202.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: smooth blue-gray shark skin paint on the gun body with a pale gray underside, a painted shark mouth with a row of sharp teeth and one small painted eye on the side of the gun, a polished steel harpoon, dark blue painted wood on the base, and a sea-blue gem instead of the purple one. The mouth and eye are flat paint, like the nose of an old airplane. No blood, no fins and nothing added to the outline. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_harpoon_gun_sharkbite.jpg
```
Check it: the outline matches the old Harpoon Gun; the painted teeth show at small size, and the outline has no new fins.

### [ ] SKIN-21. Laser Turret: Street Art

Price: 60 cogs

Art request:
```
Make a skin for the Laser Turret. Open src/assets/images/sprite_laser_turret_1796956696480.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: matte black metal and black wood covered in bright spray paint: splashes, drips, arrows and stars in hot pink, turquoise, yellow and orange, with a hot pink glowing lens at the top and a turquoise gem instead of the purple one. Paint shapes only. No tags, names or anything that looks like writing. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_laser_turret_streetart.jpg
```
Check it: the outline matches the old Laser Turret; bright paint on black at small size, and nothing in the paint looks like a letter or a word.

### [ ] SKIN-22. Tide Mortar: Kraken

Price: 60 cogs

Art request:
```
Make a skin for the Tide Mortar. Open src/assets/images/sprite_tide_mortar_1797046500113.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: dark teal metal with deep red octopus tentacles painted and carved flat around the barrel, rows of small round pale-orange suckers, blackened bronze bands, sea-green light inside the barrel, dark wet wood on the base, and a sea-green gem instead of the purple one. The tentacles stay flat on the metal and never stick out past the outline. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tide_mortar_kraken.jpg
```
Check it: the outline matches the old Tide Mortar; you can see tentacles wrapped on the barrel at small size, and the outline has not changed.

**After SKIN-22:** sync now, look for a new top line on the [Studio commits page](https://github.com/jimmaoscott-lang/rift-runners-studio/commits/main), and tell Claude "skin Batch 2 is synced."

## Batch 3: Worlds 5 to 8

Eight shop skins, 60 cogs each, and Stained Glass at 100.

### [ ] SKIN-23. Cryo Cannon: Polar Night

Price: 60 cogs

Art request:
```
Make a skin for the Cryo Cannon. Open src/assets/images/sprite_cryo_cannon_1797305271622.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: deep midnight blue ice and metal with tiny stars, soft green and violet bands of northern lights glowing across the barrel, pale blue frost on the rims, a glowing green tank on the side, dark blue wood on the base, and a green gem instead of the purple one. The curl of cold mist at the top stays pale blue. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_cryo_cannon_polarnight.jpg
```
Check it: the outline matches the old Cryo Cannon; it still reads as cold, and the green and violet bands show at small size.

### [ ] SKIN-24. Rocket Launcher: Race Day

Price: 60 cogs

Art request:
```
Make a skin for the Rocket Launcher. Open src/assets/images/sprite_rocket_launcher_1797364207663.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: bright blue race car paint with two orange racing stripes on the launcher frame, a black and gray checkered band around the base, polished dark metal, and orange rocket tips. No race numbers, no sponsor marks. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rocket_launcher_raceday.jpg
```
Check it: the outline matches the old Rocket Launcher; the orange stripes and the checkered band show at small size.

### [ ] SKIN-25. Prism Tower: Stained Glass

Price: 100 cogs

Art request:
```
Make a skin for the Prism Tower. Open src/assets/images/sprite_prism_tower_1797435515243.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: the clear crystal becomes a crystal made of many small stained glass panes in ruby red, amber, emerald green, sapphire blue and violet with thin black lines between them, lit from inside, blackened metal with gold edges for the holder, and more small colored glass panes set into the dark wood of the base. No clear or white panes. It costs the most in this batch, so it must look rich. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_prism_tower_stainedglass.jpg
```
Check it: the outline matches the old Prism Tower; the crystal shows at least four colors at small size.

### [ ] SKIN-26. Shock Trap: Arcade

Price: 60 cogs

Art request:
```
Make a skin for the Shock Trap. Open src/assets/images/sprite_shock_trap_1797476106988.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: glossy black metal with thin glowing neon pink and neon blue lines in rings and straight paths, like a 1980s arcade machine, chrome bolts, four neon pink posts instead of the copper ones, pale blue sparks, and a bright neon blue gem in the center instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_shock_trap_arcade.jpg
```
Check it: the outline matches the old Shock Trap; the pink and blue lines glow at small size, and the four posts are still easy to see.

### [ ] SKIN-27. Plasma Cannon: Solar Flare

Price: 60 cogs

Art request:
```
Make a skin for the Plasma Cannon. Open src/assets/images/sprite_plasma_cannon_1797526724037.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: deep navy blue metal with polished gold bands, a small bright yellow-gold sun with swirling fire on its surface glowing inside the barrel windows and the mouth, dark navy wood with small gold sun shapes on the base, and a yellow gem instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_plasma_cannon_solarflare.jpg
```
Check it: the outline matches the old Plasma Cannon; the gold sun light and navy metal make it clearly different from the standard orange one.

### [ ] SKIN-28. Sonic Cannon: Boom Box

Price: 60 cogs

Art request:
```
Make a skin for the Sonic Cannon. Open src/assets/images/sprite_sonic_cannon_1797714828016.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a black speaker cone with a silver rim and a silver dome in the center instead of the brass horn, black metal floor plates, rows of small green, yellow and red level lights around the wide base, and a green gem instead of the purple one. The three sound rings above the cone stay in the same places, in bright lime green. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_sonic_cannon_boombox.jpg
```
Check it: the outline matches the old Sonic Cannon; it reads as a loudspeaker at small size, and the three rings are still there.

### [ ] SKIN-29. Missile Silo: Retro Rocket

Price: 60 cogs

Art request:
```
Make a skin for the Missile Silo. Open src/assets/images/sprite_missile_silo_1797795611966.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: a 1950s comic book space rocket look: a shiny cherry red rocket tip on a polished chrome rocket body with one round blue window, turquoise painted doors, chrome bands, a turquoise and cream striped base with a dark outline, and a red gem instead of the purple one. No words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_missile_silo_retrorocket.jpg
```
Check it: the outline matches the old Missile Silo; it looks like an old space comic, and the red tip is still easy to see.

### [ ] SKIN-30. Nova Bomb: Eight Ball

Price: 60 cogs

Art request:
```
Make a skin for the Nova Bomb. Open src/assets/images/sprite_nova_bomb_1798404861982.jpg and copy it exactly: same shape, outline, size, camera angle, framing and plain white background. Change only the materials and colors: the big ball becomes a glossy black pool ball with one off-white circle on its front and a bold black number 8 inside the circle, a soft shine on the upper right, polished dark wood and green felt panels on the base, brass bands and claws, and a green gem instead of the purple one. The 8 is the only number or letter in the picture. No other words, letters, numbers, logos or real-world symbols. Keep the dark ink outline unbroken all the way around, and keep white and very pale colors away from the outer edge. Match the hand-inked style of the original. Any gap you can see through stays plain white. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_nova_bomb_eightball.jpg
```
Check it: the outline matches the old Nova Bomb; the 8 reads clearly at small size and is not backward or crooked.

**After SKIN-30:** sync now, look for a new top line on the [Studio commits page](https://github.com/jimmaoscott-lang/rift-runners-studio/commits/main), and tell Claude "skin Batch 3 is synced."

# Done: the starter batch (in the shop since December 13)

Kept for the record. Do not run these again.

### [x] SKIN-1. Tesla Spire: Glacier

Art request:
```
Make a skin for the Tesla Spire. Open src/assets/images/sprite_tesla_spire_1795474930821.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: frosted blue ice instead of stone and wood, white frost on the edges, polished silver bands instead of brass and iron, an ice-blue gem instead of the purple one, and pale blue lightning at the top. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tesla_spire_glacier.jpg
```
Check it: side by side with the old Tesla Spire, the outline matches; it reads as ice at 64 px.

### [x] SKIN-2. Flamethrower: Molten Core

Art request:
```
Make a skin for the Flamethrower. Open src/assets/images/sprite_flamethrower_1796667916928.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: black obsidian with glowing orange lava cracks, dark iron bands, a glowing ember-orange gem instead of the purple one. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_flamethrower_molten.jpg
```
Check it: outline matches; the cracks glow; it doesn't look like a different tower.

### [x] SKIN-3. Rail Turret: Neon Circuit

Art request:
```
Make a skin for the Rail Turret. Open src/assets/images/sprite_rail_turret_1795606909483.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: matte black metal, thin glowing green circuit lines along the barrel and base, chrome bands, a glowing green gem instead of the purple one. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rail_turret_neon.jpg
```
Check it: outline matches; the green lines show at 64 px.

### [x] SKIN-4. Stone Golem: Abyssal

Art request:
```
Make a skin for the Stone Golem. Open src/assets/images/sprite_stone_golem_1795459980272.jpg and copy it exactly: same shape, outline, pose, size, camera angle, framing and background. Change only the materials and colors: deep navy stone covered in coral and barnacles, glowing cyan spots like deep-sea creatures, cyan glowing eyes and gem instead of purple. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_stone_golem_abyssal.jpg
```
Check it: same pose and outline; it reads as a sea golem at 64 px.

### [x] SKIN-5. Tesla Spire: Rift Shadow (rare)

Art request:
```
Make a rare skin for the Tesla Spire. Open src/assets/images/sprite_tesla_spire_1795474930821.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: a dark purple void surface with tiny stars inside it, like looking into space, crackling purple rift energy along the edges, a bright white-violet gem, and violet lightning at the top. It should look special and rare. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tesla_spire_riftshadow.jpg
```
Check it: outline matches; clearly fancier than the Glacier one.

### [x] SKIN-6. Rail Turret: Royal Gold

Art request:
```
Make a skin for the Rail Turret. Open src/assets/images/sprite_rail_turret_1795606909483.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: polished gold barrel and bands, white marble base, a deep blue sapphire gem instead of the purple one. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rail_turret_gold.jpg
```
Check it: outline matches; gold and marble read at 64 px.
