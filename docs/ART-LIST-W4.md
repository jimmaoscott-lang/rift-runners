# World 4 Art List (the art bank)

Written December 11, 2026 (Claude), at W4-L2 stage 2. Checked against Studio c5ed3b8 (`src/game/sprites.ts`, `src/assets/images/`, `CanvasBattleEngine.ts`). World 4 Level 1 (Saltglass Shore) was banked from its brief and is done; this list starts with Level 2. Level 3 (Siren Reef) and Level 4 (Barnacle Wreck) added December 12 at their stage 2. Later World 4 levels are added here at their own stage 2.

The how-to, the banking rules and "How the Studio uses art" are the same as World 3: read the first sections of `docs/ART-LIST-W3.md` once. The short version is below.

## How to use this list (Mr. Scott)

1. Open AI Studio. Paste the **Banking rules** below once at the start of the sitting.
2. Paste one piece's **Art request**. Look at the result and check it against **Check it**. Shrink it to a thumbnail: if you cannot tell what it is at about 64 pixels high, ask for a redo and say what to fix.
3. Make sure the file is saved under `src/assets/images/` with the name pattern shown. AI Studio adds its own number; that is fine.
4. Sync after the sitting. All four W4-L2 pieces together are under 0.6 MB and 4 files.
5. Tick the box here (or tell Claude which are done). Banked art changes nothing for students until the World prompts (S-168 and S-169) wire it in.

**Order for W4-L2:** bank all four pieces before you run S-168 (the map prompt). S-169 wires the three sprites.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give.
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

## The World 4 look (read from the Saltglass Shore files)

- **Map:** the same 2.5D top-down hand-inked style as Worlds 1 to 3. Warm beige sand, turquoise and teal water with white foam lines, gray sea cliffs, scattered dark rocks and tide pools. The road is cream with a thin darker edge, the same width as Saltglass Shore's. Each rift is a purple swirl. The Saltglass Shore Anchor is a lighthouse with a cyan glow on a round stone platform.
- **Creatures:** dark outline, sea colors (gray-green, teal, slate), one purple rift glow in the eyes or cracks (the Reef Crab has purple veins in a barnacled stone shell).
- **Towers:** a wooden or stone barrel base with brass and iron bands and one purple rift gem, then one main part on top in its own color. The Harpoon Gun is a sea-salvage launcher with a coiled rope.
- **Effects are drawn by code.** The laser beam (pink to orange as it heats, thicker with each step) is written in S-169; S-187 makes it, the Flamethrower and the Flak shots easier to see. Nothing to bank for them.

## World 4 style lock for maps (Mr. Scott, Dec 12; paste into every map request)

Mr. Scott, Dec 12: the Siren Reef map came out "a little too cartoon style, it has drifted that way a couple of times." Saltglass Shore (`map_w4_l1_saltglass_shore_1796921158440.jpg`) is the reference look. Claude's read of the drift on Siren Reef: flat single-color fills, coral drawn as neat geometric shapes that look like stickers (the diamond islands; our own layout words asked for "diamond-shaped", and AI Studio drew literal diamonds), candy pink, and big empty flat sand. Every map request from now on ends with this block, word for word:

```
Style lock: match the look of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg. A detailed hand-inked illustration with real texture everywhere: sand grain and ripples, darker wet sand near water, layered and cracked rock, foam lines, scattered pebbles, shells and seaweed across the whole map. Natural, slightly muted colors. Every shape is irregular and organic: rocks, coral, pools and islands have rough natural edges and are never neat geometric shapes (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. The road shapes must still follow the positions given exactly.
```

When Claude writes a map layout, it names shapes by what they are (a coral reef, a rock shelf, a tide pool) and never as a geometric figure.

---

## Level 2: The Mirror Shoals

Reading lesson: igh, oa, ow (snow and cow) and ou. Glassy shallows at low tide, a round still tide pool in the middle, both rifts open. New tower: Laser Turret. New creatures: Mirror Crab and Deep Lurker. Brief: `docs/BRIEF-W4-L2.md` (sections 1, 3, 4 and 10).

### [ ] W4-L2-A. Map: The Mirror Shoals

- **Where used:** the battlefield of W4-L2. S-168 traces the two roads on it, so the road shapes must follow the layout below and the sketch `docs/W4-L2-map-sketch.png` (gold road A, violet road B; in the painting both roads look the same).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **Rift A** in a sea cave in the west cliff at (0.04, 0.50). **Rift B** over the shallows in the east at (0.96, 0.50), a purple swirl among reef rocks.
  - **Road A** winds up and down across the sandbars: (0.04, 0.50), (0.10, 0.34), (0.20, 0.24), (0.30, 0.34), (0.24, 0.46), (0.32, 0.54), (0.42, 0.36), then the top of the pool at (0.50, 0.40).
  - **Road B** is road A's mirror image from the east: (0.96, 0.50), (0.90, 0.34), (0.80, 0.24), (0.70, 0.34), (0.76, 0.46), (0.68, 0.54), (0.58, 0.36), then the same point (0.50, 0.40).
  - **The Mirror Pool:** a round, still, glassy tide pool centered at about (0.50, 0.63), about 0.14 wide and 0.26 high (it looks round on the stretched board). A small flat glass-smooth island of pale sand and rock in its middle. Below the top point the two roads split: the west road runs down the pool's west shore (0.42, 0.54), (0.42, 0.70), (0.46, 0.78); the east road down the east shore (0.58, 0.54), (0.58, 0.70), (0.54, 0.78). They meet again at the bottom (0.50, 0.80).
  - **One road** then runs (0.50, 0.80), (0.60, 0.84) to the **Rift Anchor** at (0.72, 0.80): an old stone tide-gauge tower with a cyan glow at the top, on a round rock.
- **Must show:** sandbars, shallow glassy water that shines like mirrors, wrecked wooden posts, a few rocks. Open sand and shallows everywhere else, with no painted pads, so towers can go almost anywhere (the Lab scored the map that way). The island must look like a place you can stand.
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there); the top-right and top-left corners have nothing the student needs.
- **Spec:** `src/assets/images/map_w4_l2_mirror_shoals_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** both roads start inside their rifts, wind like the sketch, meet at the top of the round pool, split down its two sides, meet below it and end at the tide-gauge tower; the island is visible; the bottom-left corner is plain sand or water; no text.
- **Art request:**

```
Make a battle map painting for a level called The Mirror Shoals in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg): warm beige sand, turquoise and teal water, gray sea cliffs, cream road with a thin darker edge, the same road width. Scene: glassy shallows at low tide with sandbars, tide pools that shine like mirrors and a few wrecked wooden posts. Positions are fractions of the picture's width and height, from the top left. A purple swirling rift in a sea cave in the west cliff at (0.04, 0.50). A second purple swirling rift over the shallows among reef rocks in the east at (0.96, 0.50). Road A starts in the west rift and runs through (0.10, 0.34), (0.20, 0.24), (0.30, 0.34), (0.24, 0.46), (0.32, 0.54), (0.42, 0.36) to (0.50, 0.40). Road B is its mirror image from the east rift: (0.90, 0.34), (0.80, 0.24), (0.70, 0.34), (0.76, 0.46), (0.68, 0.54), (0.58, 0.36) to the same point (0.50, 0.40). Below that point lies a round, still, mirror-bright tide pool centered near (0.50, 0.63), with a small flat island of pale sand and smooth rock in its middle. The roads split around the pool: one down its west shore through (0.42, 0.54), (0.42, 0.70), (0.46, 0.78), one down its east shore through (0.58, 0.54), (0.58, 0.70), (0.54, 0.78); they meet again at (0.50, 0.80). One road then runs through (0.60, 0.84) to an old stone tide-gauge tower with a glowing cyan light on a round rock at (0.72, 0.80). Everything else is open sand and shallow water, with no tower pads. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and tower. No text, no creatures, no towers. Save as src/assets/images/map_w4_l2_mirror_shoals_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W4-L2-B. Laser Turret (tower sprite)

- **Where used:** the new tower (code id `laser`, cost 140). Tower bar, Loadout, Level Report, Intel and the map. S-169 draws the beam from a point near the top of the sprite.
- **Must show:** a squat sea-salvage tower: a round brass-banded barrel base, a short thick brass housing on top, and a short barrel pointing **straight up** that ends in a small glowing **rose-red** glass lens. Cooling fins or ribbed brass on the housing. One purple rift gem on the base like the other towers.
- **Different from:** the Sentinel Lens (a big round gold lens in a ring: keep this lens small and the glow rose-red), the Tesla Spire (thin tower, blue ball, copper coils: no coils, no ball), the Harpoon Gun (spear launcher with rope: no spear, no rope).
- **Spec:** `src/assets/images/sprite_laser_turret_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, left and right the same. Fills about 85% of the square. Drawn 104 units tall in game (set in S-169).
- **Check it:** at 64 pixels you see a squat tower with a red glowing tip; it is clearly not the Lens, Tesla or Harpoon; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Laser Turret defender tower for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A squat sea-salvage tower: a round wooden barrel base with brass and iron bands and one small purple gem, a short thick brass housing with ribbed cooling fins, and a short barrel pointing straight up that ends in a small glowing rose-red glass lens. No coils, no ball, no spear, no rope, no big round lens. Front view, the same on the left and right, nothing pointing sideways. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_laser_turret_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L2-C. Mirror Crab (creature sprite)

- **Where used:** new creature (code id `mirrorcrab`; 280 health, armor, lasers do nothing). Its Intel card says lasers bounce off its mirror shell.
- **Must show:** a big crab with a smooth, polished, mirror-like shell that reflects sky and water (silver with blue and teal reflections, a bright highlight streak), thick claws, legs in dark slate. A thin purple rift glow in the eyes.
- **Different from:** the Reef Crab (rough barnacled stone shell, gray-green, purple veins). This one is **smooth and shiny**, cooler in color, with no barnacles.
- **Spec:** `src/assets/images/sprite_mirror_crab_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Faces **right**. Fills 85% of the square. Drawn 98 units tall in game, the same as the Reef Crab.
- **Style note:** the shine must not be pure white at the edge or the cutout eats it. Use silver-blue and light gray for highlights, inside a closed dark outline.
- **Check it:** at 64 pixels it reads as a shiny silver crab, clearly not the Reef Crab; the shell keeps its outline after the white is removed.
- **Art request:**

```
Make a game sprite of a Mirror Crab, an armored sea creature for a teen fantasy tower defense game, in the same style as the Reef Crab sprite (src/assets/images/sprite_reef_crab_1796921121809.jpg). A big crab whose smooth, polished shell looks like a mirror: silver with blue and teal reflections of sky and water and one bright highlight streak. Thick claws, legs in dark slate, a faint purple glow in the eyes. No barnacles, no rough stone. Facing right, side view. Serious fantasy style, not cute, no blood. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; use silver-blue and light gray for highlights, never pure white at the edge, with a closed dark outline all around. Save as src/assets/images/sprite_mirror_crab_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L2-D. Deep Lurker (creature sprite)

- **Where used:** new creature (code id `deeplurker`; 1,100 health, slow, hard to slow or pull). The tank of the level; a Laser locked on it heats up.
- **Must show:** a huge, slow, dark sea beast crawling on four thick finned legs, low and heavy, with a broad armored head, small glowing teal eyes and a few faint glowing spots along its back. Deep navy and green-black skin with rough plates. A thin purple rift glow in the cracks.
- **Avoid:** tentacles near the face, open jaws with gore, anything that looks like a cartoon whale or a cute fish.
- **Different from:** the Granite Shellback (gray stone turtle), the Reef Crab and Mirror Crab, the Crag Troll. This is long and low, a heavy deep-sea crawler.
- **Spec:** `src/assets/images/sprite_deep_lurker_<number>.jpg`. 512 x 512, white background, 30 to 100 KB. Faces **right**. Fills 85% of the square, wider than tall is fine. Drawn 108 units tall in game, a little larger than the crabs.
- **Check it:** at 64 pixels it reads as a big dark heavy beast with glowing eyes; dark colors keep a clear shape against the field; no tentacles on the face.
- **Art request:**

```
Make a game sprite of a Deep Lurker, a huge slow sea beast for a teen fantasy tower defense game, in the same style as the Reef Crab sprite (src/assets/images/sprite_reef_crab_1796921121809.jpg). A long, low, heavy deep-sea creature crawling on four thick finned legs, with a broad armored head, small glowing teal eyes, rough plates on its back and a few faint glowing teal spots along its spine. Deep navy and green-black skin, a faint purple glow in the cracks between plates. Mouth closed. No tentacles on the face, no gore, not a whale, not cute. Facing right, side view. Hand-inked dark outline, painterly color, a lighter slate rim light on the back so the dark body reads. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_deep_lurker_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

---

## Level 3: Siren Reef

Reading lesson: oi, oy, aw and au, and silent k and w. A coral reef at low tide: two sand channels braid through pink and teal coral and cross four times. New tower: Tide Mortar. New creatures: Siren and Tide Runner. Brief: `docs/BRIEF-W4-L3.md` (sections 1, 3, 4 and 10). Map sketch: `docs/W4-L3-map-sketch.png`.

**Order for W4-L3:** bank all four pieces before you run S-182 (the map prompt). S-183 wires the three sprites. All four together are under 0.6 MB and 4 files.

### [ ] W4-L3-A. Map: Siren Reef

- **Where used:** the battlefield of W4-L3. S-182 traces the two roads on it, so the road shapes must follow the layout below and the sketch `docs/W4-L3-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The sea cave** in the west reef wall has two mouths, one above the other: **rift A** (upper) at (0.04, 0.43) and **rift B** (lower) at (0.04, 0.57). Each is a purple swirl.
  - **Road A** zigzags east from rift A: (0.04, 0.43), (0.16, 0.29), (0.28, 0.57), (0.40, 0.29), (0.52, 0.57), (0.64, 0.29), then the meeting point (0.72, 0.50).
  - **Road B** is its mirror image from rift B: (0.04, 0.57), (0.16, 0.71), (0.28, 0.43), (0.40, 0.71), (0.52, 0.43), (0.64, 0.71), then the same meeting point (0.72, 0.50).
  - **Four crossings** on the middle line, near (0.25, 0.50), (0.31, 0.50), (0.49, 0.50) and (0.55, 0.50). Each is a plain X: the two channels pass straight through each other, no roundabout, no bridge.
  - **Diamond coral islands** fill the loops of the braid: the two big diamonds between the second and third crossings (around (0.40, 0.50)) and between the fourth crossing and the meeting point (around (0.64, 0.50)), and the small ones between the first and second and the third and fourth crossings.
  - **One road** then runs from (0.72, 0.50) through (0.78, 0.66) to the **Rift Anchor** at (0.86, 0.80): an old bell buoy crusted with coral, with a cyan glow at the top, standing on a round rock.
- **Must show:** warm sand channels, pink and teal coral, a few tide pools and dark rocks. Both channels the same width as Saltglass Shore's, and both look the same (no color difference). Open sand and low coral everywhere else, with no painted pads, so towers can go almost anywhere (the Lab scored the map that way). The coral islands must look like places you can stand.
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w4_l3_siren_reef_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** both roads start inside their own cave mouth, zigzag like the sketch, cross four times on the middle line, meet once and end at the bell buoy; the crossings read as plain X crossings; the bottom-left corner is plain sand or water; no text.
- **Art request:**

```
Make a battle map painting for a level called Siren Reef in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg): warm beige sand, turquoise and teal water, cream road with a thin darker edge, the same road width. Scene: a coral reef at low tide, warm sand channels winding through pink and teal coral, a few tide pools and dark rocks. Positions are fractions of the picture's width and height, from the top left. In the west reef wall is one sea cave with two purple swirling rift mouths, one above the other: the upper one at (0.04, 0.43) and the lower one at (0.04, 0.57). Road A starts in the upper rift and zigzags east through (0.16, 0.29), (0.28, 0.57), (0.40, 0.29), (0.52, 0.57), (0.64, 0.29) to (0.72, 0.50). Road B starts in the lower rift and is its mirror image: (0.16, 0.71), (0.28, 0.43), (0.40, 0.71), (0.52, 0.43), (0.64, 0.71) to the same point (0.72, 0.50). The two roads cross each other four times on the middle line, near (0.25, 0.50), (0.31, 0.50), (0.49, 0.50) and (0.55, 0.50); each crossing is a plain X where the two sand channels pass straight through each other, with no bridge and no roundabout. Between the crossings are diamond-shaped coral islands. From (0.72, 0.50) one road runs through (0.78, 0.66) to an old bell buoy crusted with coral, with a glowing cyan light at the top, standing on a round rock at (0.86, 0.80). Both roads look the same. Everything else is open sand and low coral, with no tower pads. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and buoy. No text, no creatures, no towers. Save as src/assets/images/map_w4_l3_siren_reef_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W4-L3-B. Tide Mortar (tower sprite)

- **Where used:** the new tower (code id `mortar`, cost 135). Tower bar, Loadout, Level Report, Intel and the map. S-183 lobs the shell from a point near the top of the sprite.
- **Must show:** a squat, heavy sea-salvage mortar: the round wooden barrel base with iron bands and one purple rift gem like the other towers, a thick short iron mortar tube on top pointing **straight up**, with barnacles and a little seaweed on the iron. Dark iron, weathered brass, sea green.
- **Different from:** the Ember Cannon (no fire, no glowing orange, no long barrel), the Harpoon Gun (no spear, no rope), the Flak Cannon (no twin barrels). A wide, stubby tube pointing up is the key shape.
- **Spec:** `src/assets/images/sprite_tide_mortar_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, left and right the same. Fills about 85% of the square. Drawn 104 units tall in game (set in S-183).
- **Check it:** at 64 pixels you see a squat tower with a fat tube pointing up; it is clearly not the Ember Cannon; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Tide Mortar defender tower for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A squat, heavy sea-salvage mortar: a round wooden barrel base with iron bands and one small purple gem, and on top a thick, short, wide iron mortar tube pointing straight up, with barnacles and a little seaweed on the iron. Dark iron, weathered brass and sea green. No fire, no glow, no long barrel, no spear, no rope. Front view, the same on the left and right, nothing pointing sideways. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_tide_mortar_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L3-C. Siren (creature sprite)

- **Where used:** new creature (code id `siren`; 170 health, heals the creatures near it). When it heals, a teal ring pulses out (drawn in code, S-183).
- **Must show:** a sleek sea creature standing on the reef on two strong finned legs, with a long fin crest along its head and back, a long tail, and a softly glowing **teal** throat (its song). Blue-gray and deep teal skin with pale belly scales. A faint purple rift glow in the eyes.
- **Avoid (teen-appropriate):** no mermaid, no human face or body, no hair, nothing that looks like a woman or a cartoon fish.
- **Different from:** the Forge Weaver (cloaked figure with gold), the Gale Wraith (ghostly). This is a real animal-like sea beast.
- **Spec:** `src/assets/images/sprite_siren_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Faces **right**. Fills 85% of the square. Drawn 82 units tall in game, the same as a Gale Wraith.
- **Check it:** at 64 pixels it reads as a sleek sea creature with a glowing throat; nothing human-looking.
- **Art request:**

```
Make a game sprite of a Siren, a sea creature for a teen fantasy tower defense game, in the same style as the Reef Crab sprite (src/assets/images/sprite_reef_crab_1796921121809.jpg). A sleek sea beast standing on two strong finned legs, with a long fin crest along its head and back, a long tail, and a softly glowing teal throat. Blue-gray and deep teal skin with pale belly scales, a faint purple glow in the eyes. It is an animal: no mermaid, no human face or body, no hair, not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_siren_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L3-D. Tide Runner (creature sprite)

- **Where used:** new creature (code id `tiderunner`; 100 health, the fastest ground creature in World 4; frost slows it only half as much).
- **Must show:** a low, fast, streamlined sea creature, part eel and part lizard, mid-stride on four short legs, a long whipping tail, swept-back fins, smooth wet skin in sea green and slate with a pale stripe down its side. A faint purple glow in the eyes.
- **Different from:** the Rime Hound (furry wolf) and the Deep Lurker (huge and heavy). This one is small, thin and built for speed.
- **Spec:** `src/assets/images/sprite_tide_runner_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Faces **right**. Fills 85% of the square, wider than tall is fine. Drawn 74 units tall in game, a little smaller than a Gale Wraith.
- **Check it:** at 64 pixels it reads as a fast, low sea creature; clearly not the Rime Hound or the Deep Lurker.
- **Art request:**

```
Make a game sprite of a Tide Runner, a fast sea creature for a teen fantasy tower defense game, in the same style as the Reef Crab sprite (src/assets/images/sprite_reef_crab_1796921121809.jpg). A low, thin, streamlined creature, part eel and part lizard, mid-stride on four short legs, with a long whipping tail, swept-back fins, smooth wet skin in sea green and slate, a pale stripe down its side and a faint purple glow in the eyes. Built for speed, not heavy. Not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_tide_runner_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L3-A2. Map: Siren Reef repaint (optional, look only)

- **Why:** Mr. Scott, Dec 12: the Siren Reef painting is too cartoon. A repaint in the style lock, with the roads in exactly the same places. Optional; do it in spare AI Studio time. S-185 wires it in.
- **Spec:** `src/assets/images/map_w4_l3_siren_reef_<number>.jpg` (a new number), 1400 x 782 JPG, under 300 KB.
- **Check it:** put it next to the old painting: the rift mouths, the four crossings, the meeting point and the bell buoy sit in the same places; coral looks like natural reef, not diamonds; the bottom-left corner is plain sand or water; no text.
- **Art request:**

```
Make a battle map painting for a level called Siren Reef in a teen fantasy tower defense game. This replaces src/assets/images/map_w4_l3_siren_reef_1797046380961.jpg: keep every road, rift, crossing and the bell buoy in exactly the same place as in that picture (use it as the layout reference), and change only the look. Scene: a coral reef at low tide, warm sand channels winding through rough natural coral reef in muted rose, ochre and sea green, a few tide pools, dark wet rocks and seaweed. The sea cave in the west reef wall with its two purple swirling rift mouths, the two sand channels that zigzag and cross four times on the middle line as plain X crossings, the low coral reef patches between the crossings (natural reef clumps, not diamonds), the shared channel to the old coral-crusted bell buoy with a cyan light on a round rock. Both channels the same width and look as Saltglass Shore's road: cream with a thin darker edge. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and buoy. No text, no creatures, no towers.
Style lock: match the look of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg. A detailed hand-inked illustration with real texture everywhere: sand grain and ripples, darker wet sand near water, layered and cracked rock, foam lines, scattered pebbles, shells and seaweed across the whole map. Natural, slightly muted colors. Every shape is irregular and organic: rocks, coral, pools and islands have rough natural edges and are never neat geometric shapes (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w4_l3_siren_reef_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### Effects (drawn in code, nothing to bank)

The Mortar shell (a dark round shell on a high arc, a gray splash ring where it lands) and the Siren's heal (a soft teal ring, healed creatures flash teal, no sound) are already written in S-183.

---

## Level 4: Barnacle Wreck

Reading lesson: oo (moon and book), ew and ue, and ea as in head. A rocky cove at low tide: the two rift roads meet just past a sea cave, then one shared road folds up and down three times across the sand flats past a big wrecked sailing ship. New tower: Poison Fog. New creatures: Barnacle Brute and Jelly Drifter (the Mist Stalker comes back with its World 3 picture). Brief: `docs/BRIEF-W4-L4.md` (sections 1, 3, 4 and 10). Map sketch: `docs/W4-L4-map-sketch.png`.

**Order for W4-L4:** bank all four pieces before you run S-197 (the map prompt). S-198 wires the three sprites. All four together are under 0.6 MB and 4 files.

**Water (Claude's call, Dec 12):** from W4-L4 on, open deep water is no-build. This map is a sand cove, and the Lab scored it as all sand, so the painting keeps open sea to two thin edges (the top edge and the far right behind the wreck). Small tide pools and wet sand are fine; they stay buildable.

### [ ] W4-L4-A. Map: Barnacle Wreck

- **Where used:** the battlefield of W4-L4. The map prompt traces both roads on it, so the road shapes must follow the layout below and the sketch `docs/W4-L4-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The sea cave** in the west cliff has two mouths, one above the other: **rift A** (upper) at (0.04, 0.26) and **rift B** (lower) at (0.04, 0.70). Each is a purple swirl.
  - **Road A** runs from rift A through (0.15, 0.36) to the meeting point (0.20, 0.46). **Road B** runs from rift B through (0.15, 0.58) to the same meeting point.
  - **One shared road** then folds up and down: (0.20, 0.46), up to (0.305, 0.22), across to (0.38, 0.22), down to (0.455, 0.66), across to (0.53, 0.66), up to (0.605, 0.22), across to (0.68, 0.22), then down to the **Rift Anchor** at (0.775, 0.54): the ship's old brass bell hanging on a wooden post, with a cyan glow, on a low rock in front of the wreck's bow.
  - **The wreck:** a big wooden sailing ship lying broken on its side in the east, from about x 0.80 to the right edge, between about y 0.22 and 0.70. Barnacles and seaweed on the hull, a broken mast leaning out.
  - **Between the folds:** broken masts, curved ship ribs and half-buried crates in the sand, a few dark rocks and small tide pools. Keep the two areas inside the folds (around (0.49, 0.48) and (0.65, 0.40)) open sand with only small details: towers stand there.
  - **Sea:** only a thin strip along the top edge (above y 0.06) and along the right edge behind the wreck (x above 0.95). No other open water.
- **Must show:** sand flats at low tide with ripples and wet darker patches, tide pools, dark rocks, the cliff and cave in the west, the wreck in the east. Both roads the same width and look as Saltglass Shore's road (cream with a thin darker edge). No painted tower pads.
- **Keep clear of:** road, rift, Anchor or wreck in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w4_l4_barnacle_wreck_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** both roads start inside their own cave mouth and meet once near the cave; the shared road folds up, down and up again and ends at the bell; the wreck fills the east; the insides of the two folds are open sand; the bottom-left corner is plain sand; it looks like Saltglass Shore, not a cartoon (style lock); no text.
- **Art request:**

```
Make a battle map painting for a level called Barnacle Wreck in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg): warm beige sand, cream road with a thin darker edge, the same road width. Scene: a rocky cove at low tide. Sand flats with ripples and darker wet patches, small tide pools, dark rocks. Positions are fractions of the picture's width and height, from the top left. In the west cliff is one sea cave with two purple swirling rift mouths: the upper one at (0.04, 0.26) and the lower one at (0.04, 0.70). Road A runs from the upper rift through (0.15, 0.36) to (0.20, 0.46). Road B runs from the lower rift through (0.15, 0.58) to the same point (0.20, 0.46), where the two roads join. From there one road folds up and down: up to (0.305, 0.22), across to (0.38, 0.22), down to (0.455, 0.66), across to (0.53, 0.66), up to (0.605, 0.22), across to (0.68, 0.22), then down to (0.775, 0.54), where the ship's old brass bell hangs on a wooden post with a glowing cyan light, on a low rock. East of the bell, from about x 0.80 to the right edge, a big wooden sailing ship lies wrecked on its side on the sand, barnacles and seaweed on the hull, one broken mast leaning out. Between the folds of the road: broken masts, curved ship ribs and half-buried crates in the sand. Keep the sand inside the two folds open, with only small details. The sea shows only as a thin strip along the top edge and along the right edge behind the wreck; no other open water. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift, bell and wreck. Both roads look the same. No tower pads, no text, no creatures, no towers.
Style lock: match the look of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg. A detailed hand-inked illustration with real texture everywhere: sand grain and ripples, darker wet sand near water, layered and cracked rock, foam lines, scattered pebbles, shells and seaweed across the whole map. Natural, slightly muted colors. Every shape is irregular and organic: rocks, coral, pools and islands have rough natural edges and are never neat geometric shapes (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w4_l4_barnacle_wreck_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W4-L4-B. Poison Fog (trail piece)

- **Where used:** the new tower (code id `fog`, cost 110, at most 2). Like the Spike Pit, it sits on the road, not beside it. The fog cloud itself is drawn in code (bright yellow-green, slow bubbles; Mr. Scott, Dec 12), so the picture is only the thing the fog comes out of.
- **Must show:** a cracked, rusty iron vent or a broken sea-salvage barrel lying in the sand, with a few wisps of yellow-green fog seeping out of the cracks. Seen from above at the same angle as the Spike Pit sprite. Rust, dark iron, barnacles; the fog wisps are small.
- **Different from:** the Spike Pit (no spikes) and the Acid Sprayer (no nozzle, no tank on legs). Low and flat is the key shape.
- **Spec:** `src/assets/images/sprite_poison_fog_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Fills about 85% of the square.
- **Check it:** at 64 pixels it reads as a low rusty vent or barrel with green wisps; clearly not the Spike Pit; pure white background.
- **Art request:**

```
Make a game sprite of a Poison Fog trap for a teen fantasy tower defense game, in the same style and from the same top-down angle as the Spike Pit sprite (src/assets/images/sprite_spike_pit_1795459979609.jpg). A cracked, rusty iron vent or broken sea-salvage barrel lying low in the sand, with barnacles on the iron and a few small wisps of yellow-green fog seeping out of the cracks. Low and flat. No spikes, no nozzle, no skulls, no text. Hand-inked dark outline, painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no text, closed dark outline all around. Save as src/assets/images/sprite_poison_fog_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L4-C. Barnacle Brute (creature sprite)

- **Where used:** new creature (code id `barnaclebrute`; 360 health, slow, armored shell, heals itself fast). Fire, acid and the Poison Fog stop the healing (a green plus rises when it heals, drawn in code).
- **Must show:** a hulking, slow, heavy sea brute, part crab and part turtle, walking on four thick legs, its back a domed shell crusted with barnacles and overlapping shell plates, one big claw. Wet gray-green and slate with pale barnacles; a faint purple rift glow in the eyes and between the shell plates.
- **Different from:** the Reef Crab (small, low, stone shell) and the Crag Troll (a standing stone giant). Big, low and heavy, covered in barnacles.
- **Spec:** `src/assets/images/sprite_barnacle_brute_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Faces **right**. Fills 85% of the square, wider than tall is fine. Drawn larger than most creatures (size 1.2).
- **Check it:** at 64 pixels it reads as a big shelled brute covered in barnacles; clearly not the Reef Crab.
- **Art request:**

```
Make a game sprite of a Barnacle Brute, a creature for a teen fantasy tower defense game, in the same style as the Reef Crab sprite (src/assets/images/sprite_reef_crab_1796921121809.jpg). A hulking, slow, heavy sea brute, part crab and part turtle, walking on four thick legs, its back a domed shell crusted with barnacles and overlapping shell plates, with one big claw. Wet gray-green and slate, pale barnacles, a faint purple glow in the eyes and between the shell plates. Not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_barnacle_brute_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L4-D. Jelly Drifter (creature sprite)

- **Where used:** new creature (code id `jellydrifter`; 140 health, flies, zap does nothing to it).
- **Must show:** a floating jellyfish-like creature: a translucent blue-violet bell with darker veins, a faint inner glow, and long trailing tendrils that hang and curl below it. It floats; no legs.
- **Avoid:** cute faces, big eyes, bright candy pink. It should look eerie, not friendly.
- **Different from:** the Gale Wraith (a ghostly figure) and the Gull Swarm (birds). A bell with tendrils is the key shape.
- **Spec:** `src/assets/images/sprite_jelly_drifter_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Fills 85% of the square, taller than wide is fine.
- **Check it:** at 64 pixels it reads as a floating jellyfish beast; no face; the white background still looks white around the see-through bell.
- **Art request:**

```
Make a game sprite of a Jelly Drifter, a flying creature for a teen fantasy tower defense game, in the same style as the Reef Crab sprite (src/assets/images/sprite_reef_crab_1796921121809.jpg). A floating jellyfish-like beast: a translucent blue-violet bell with darker veins and a faint inner glow, and long trailing tendrils that hang and curl below it. It floats, no legs. Eerie, not cute: no face, no big eyes, no candy pink. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_jelly_drifter_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects (drawn in code, nothing to bank)

The fog cloud (bright yellow-green toxic cloud with slow bubbles on the road; creatures inside tinted yellow-green; no sound) and the Brute's regrowth (a small green plus rising, as the Crag Troll shows) are written in S-198 (prewritten; AI Studio may restyle the cloud). The weapon look prompt (S-187) makes the laser, the Flamethrower and the Flak shots easier to see.

---

## Level 5: The Leviathan Deep (the World 4 boss level)

Reading lesson: ea, ow and oo, each with two sounds. A drowned sea shrine at low tide: two roads that never meet, one from a sea cave in the west and one from a wrecked reef in the east, zigzag across the tidal flats to a broken altar in the middle. Two bays of dark deep water cut in from the top and bottom edges, north and south of the altar; only the new Net Boat can float there. New tower: Net Boat. New creatures: Eel Strike, Pirate Wraith and the boss, The Leviathan. Brief: `docs/BRIEF-W4-L5.md` (sections 1, 3, 4 and 10). Map sketch: `docs/W4-L5-map-sketch.png`.

**Order for W4-L5:** bank all five pieces before you run S-203 (the map prompt). S-204 and S-205 point the sprites at them. All five together are under 0.8 MB and 5 files.

**Water (Claude's call, Dec 13):** this map has two deep bays that the game treats as water: no ordinary tower can stand in them and the Net Boat can only stand there. Paint them as dark, clearly deeper water than the pools elsewhere, with a soft shore line, so a student can see where boats go. Small tide pools stay buildable sand.

### [ ] W4-L5-A. Map: The Leviathan Deep

- **Where used:** the battlefield of W4-L5. The map prompt traces both roads and both bays on it, so the shapes must follow the layout below and the sketch `docs/W4-L5-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **Rift A** in a sea cave in the west cliff at (0.04, 0.30). **Rift B** on a wrecked reef at the east edge at (0.96, 0.70), a rotting ship hull half sunk beside it. Each rift is a purple swirl.
  - **Road A (west)** zigzags: (0.04, 0.30), (0.10, 0.70), (0.187, 0.22), (0.273, 0.70), (0.36, 0.22), (0.42, 0.50), (0.485, 0.50), then the **Rift Anchor** at (0.50, 0.50).
  - **Road B (east)** is the same shape turned half a turn: (0.96, 0.70), (0.90, 0.30), (0.813, 0.78), (0.727, 0.30), (0.64, 0.78), (0.58, 0.50), (0.515, 0.50), the same Anchor.
  - **The two roads never touch** until the Anchor: the Anchor stands on the **broken altar of a drowned shrine** (round weathered stone with a cyan glow) in the middle, with cracked pillars and a few broken columns lying nearby.
  - **Deep bays:** one cuts in from the top edge, between x 0.42 and 0.58, reaching down to y 0.29 at its tip. The other is the mirror from the bottom edge, up to y 0.71. Dark open water, deeper and darker than any tide pool, with a foam line along the shore. No road crosses a bay.
  - **Between the folds:** wet sand flats, tide pools, broken pillars and a few dark rocks. Keep the sand inside the folds around (0.23, 0.47) and (0.77, 0.53) open, with only small details: towers stand there.
- **Must show:** a drowned sea shrine at low tide, the cave in the west, the wrecked reef in the east, both bays, the altar. Both roads the same width and look as Saltglass Shore's road (cream with a thin darker edge). No painted tower pads.
- **Keep clear of:** road, rift, Anchor or bay in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w4_l5_leviathan_deep_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** both roads start inside their own rift and zigzag the same way from opposite sides; they meet only at the altar; two dark bays, top and bottom middle, with no road in them; the insides of the folds are open sand; the bottom-left corner is plain sand; it looks like Saltglass Shore, not a cartoon (style lock); no text.
- **Art request:**

```
Make a battle map painting for a level called The Leviathan Deep in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg): warm beige sand, cream road with a thin darker edge, the same road width. Scene: a drowned sea shrine at low tide. Positions are fractions of the picture's width and height, from the top left. In the west cliff is a sea cave with one purple swirling rift mouth at (0.04, 0.30). On the east edge, on a wrecked reef beside a rotting half-sunk ship hull, is a second purple swirling rift at (0.96, 0.70). The west road zigzags from the cave through (0.10, 0.70), (0.187, 0.22), (0.273, 0.70), (0.36, 0.22), (0.42, 0.50) and (0.485, 0.50) to the middle of the map at (0.50, 0.50). The east road is the same shape turned half a turn: from the reef through (0.90, 0.30), (0.813, 0.78), (0.727, 0.30), (0.64, 0.78), (0.58, 0.50) and (0.515, 0.50) to the same middle point. The two roads never touch until the middle. At (0.50, 0.50) stands the broken altar of a drowned shrine: round weathered stone with a glowing cyan light, cracked pillars and a few broken columns lying near it. Two bays of dark, deep open water cut into the map: one from the top edge between x 0.42 and 0.58, reaching down to y 0.29, and one from the bottom edge between x 0.42 and 0.58, reaching up to y 0.71. The bays are much darker and deeper than any tide pool, with a foam line along the shore, and no road crosses them. Between the folds of the roads: wet sand flats, small tide pools, broken pillars and a few dark rocks. Keep the sand inside the folds, around (0.23, 0.47) and (0.77, 0.53), open with only small details. Keep the bottom-left corner (the left 28 percent of the width, the bottom 18 percent of the height) plain sand with no road, rift, bay or building. No text, no painted tower pads.
Style lock: match the look of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg. A detailed hand-inked illustration with real texture everywhere: sand grain and ripples, darker wet sand near water, layered and cracked rock, foam lines, scattered pebbles, shells and seaweed across the whole map. Natural, slightly muted colors. Every shape is irregular and organic: rocks, coral, pools and islands have rough natural edges and are never neat geometric shapes (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w4_l5_leviathan_deep_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W4-L5-B. Net Boat (tower sprite)

- **Where used:** the new tower (code id `net`, cost 88, at most 2). It floats anchored on deep water and never moves. Seen from above at the game's tower angle.
- **Must show:** a small wooden rowboat or skiff, patched planks, an iron-banded barrel and one purple rift gem in the stern, with a net launcher on the bow: a short iron tube or crossbow frame with a rolled fishing net loaded in it and a coiled rope. A little water ripple around the hull is fine (inside the picture, closed by the outline).
- **Different from:** every land tower (no stone base) and the Harpoon Gun (a salvage launcher on a barrel). The boat hull and the rolled net are the key shapes.
- **Spec:** `src/assets/images/sprite_net_boat_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Fills about 85% of the square. Front and back look the same enough to work facing either way.
- **Check it:** at 64 pixels it reads as a small boat with a net launcher; pure white background; clearly not a land tower.
- **Art request:**

```
Make a game sprite of a Net Boat, a tower for a teen fantasy tower defense game, in the same style and from the same angle as the Frost Totem tower sprite (src/assets/images/sprite_frost_totem_1795459978997.jpg). A small wooden rowboat or skiff with patched planks, an iron-banded barrel and one purple glowing rift gem in the stern, and on the bow a net launcher: a short iron tube or crossbow frame with a rolled fishing net loaded in it and a coiled rope. A little water ripple closed in by the outline around the hull. Serious fantasy style, not cute, no faces, no text. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no text, closed dark outline all around. Save as src/assets/images/sprite_net_boat_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L5-C. Eel Strike (creature sprite)

- **Where used:** new creature (code id `eelstrike`; 150 health, very fast; it leaps over Stone Golems and Spike Pits). Drawn about 70 units tall, wider than tall.
- **Must show:** a long, fast sea eel with short fins and **no legs**, caught in mid-leap: the body in a low arc, jaws open with sharp teeth, dark green-gray and slate with a pale belly and a faint purple glow along the lateral line and in the eyes.
- **Different from:** the Tide Runner (a four-legged eel-lizard). No legs is the key difference.
- **Spec:** `src/assets/images/sprite_eel_strike_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Faces **right**. Fills 85% of the square, wider than tall is fine.
- **Check it:** at 64 pixels it reads as a leaping eel, long and legless; clearly not the Tide Runner; pure white background.
- **Art request:**

```
Make a game sprite of an Eel Strike, a fast creature for a teen fantasy tower defense game, in the same style as the Tide Runner sprite (src/assets/images/sprite_tide_runner_1797046663491.jpg). A long, fast sea eel with short fins and no legs, caught in mid-leap with its body in a low arc and its jaws open showing sharp teeth. Dark green-gray and slate with a pale belly, and a faint purple glow along its side and in its eyes. Not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_eel_strike_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L5-D. Pirate Wraith (creature sprite)

- **Where used:** new creature (code id `piratewraith`; 190 health, flies, camo: only a Sentinel Lens reveals it on Normal and up; on Easy it shows as a faint shimmer and can be shot). The shimmer is drawn in code.
- **Must show:** the ghost of a drowned pirate flying: a torn long coat and a tricorn hat, a ragged cape trailing behind, no legs (the coat fades into tatters and mist), pale teal glowing eyes and a faint teal glow along the edges of the coat. One rusty cutlass in a hand.
- **Different from:** the Gale Wraith and the Mist Stalker (hooded shapes). The tricorn hat and the cutlass make it a pirate.
- **Spec:** `src/assets/images/sprite_pirate_wraith_<number>.jpg`. 512 x 512, white background, 30 to 90 KB. Faces **right**. Fills 85% of the square, taller than wide is fine.
- **Check it:** at 64 pixels it reads as a ghost with a pirate hat; not cute; pure white background (the mist is closed by a thin outline, not white).
- **Art request:**

```
Make a game sprite of a Pirate Wraith, a flying ghost creature for a teen fantasy tower defense game, in the same style as the Gale Wraith sprite (src/assets/images/sprite_gale_wraith_1795720707207.jpg). The ghost of a drowned pirate in flight: a torn long coat and a tricorn hat, a ragged cape trailing behind, no legs because the coat fades into tatters and mist, pale teal glowing eyes and a faint teal glow along the edges of the coat, one rusty cutlass in a bony hand. Eerie, not cute, no blood, no skull face. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; the mist is closed by a thin dark outline and never pure white. Save as src/assets/images/sprite_pirate_wraith_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W4-L5-E. The Leviathan (boss sprite)

- **Where used:** the World 4 boss (code id `leviathan`; 1,600 health, slow, armored; calls Eel Strikes when hurt). Shown big on the map, with a boss bar. Drawn 144 units tall, the same as the Frostfang Wyrm.
- **Must show:** a colossal armored sea beast as big as a ship, **heavy and wide, not a thin curled serpent** (Mr. Scott found the first Frostfang Wyrm looked like a seahorse). A broad crocodile-like head with a heavy jaw and big teeth, a thick neck, a back covered in overlapping barnacled shell plates like a sunken ship's hull, two big flippers, a thick straight tail with a fin, dark green-gray and slate with pale barnacles, a faint purple rift glow in the eyes and between the plates, a little seaweed hanging from it.
- **Different from:** the Frostfang Wyrm (blue ice, wings), the Barnacle Brute (a shelled crab on four legs) and the Eel Strike (a thin eel). Big, plated, ship-sized and sea-colored.
- **Spec:** `src/assets/images/sprite_leviathan_boss_<number>.jpg` (follows `sprite_frostfang_wyrm_boss_...`). 512 x 512 JPG, white background, 60 to 120 KB. Faces **right**. Fills 92% of the square.
- **Check it:** at 90 pixels it reads as a huge armored sea beast with a plated back; it looks like a boss; it is not a seahorse or a thin snake; no white leaks inside the outline.
- **Art request:**

```
Make a game sprite of the Leviathan, the boss of a teen fantasy tower defense world, a colossal armored sea beast as big as a ship. Heavy and wide, not a thin curled serpent and not a seahorse: a broad crocodile-like head with a heavy jaw and big teeth, a thick neck, a back covered in overlapping barnacled shell plates like the hull of a sunken ship, two big flippers, a thick straight tail with a fin, a little seaweed hanging from it. Dark green-gray and slate with pale barnacles, a faint purple rift glow in the eyes and between the plates. Much bigger and more detailed than a normal creature, menacing and serious, not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, with a closed dark outline all around so no white leaks inside it. Save as src/assets/images/sprite_leviathan_boss_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects (drawn in code, nothing to bank)

The Eel Strike's leap, the nets from the Net Boat (a green-white ripple ring), the boss's Deep Call ("DEEP CALL!" with a blue burst) and the Pirate Wraith's Easy shimmer are written in S-204 and S-205 (prewritten; AI Studio may restyle).

---

## Later World 4 levels

Added at each level's stage 2 (World 5). Every map request ends with the style lock above.
