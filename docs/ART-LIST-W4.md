# World 4 Art List (the art bank)

Written December 11, 2026 (Claude), at W4-L2 stage 2. Checked against Studio c5ed3b8 (`src/game/sprites.ts`, `src/assets/images/`, `CanvasBattleEngine.ts`). World 4 Level 1 (Saltglass Shore) was banked from its brief and is done; this list starts with Level 2. Later World 4 levels are added here at their own stage 2.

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
- **Effects are drawn by code.** The laser beam (thin, pink to orange as it heats, thicker with each step) is already written in S-169. Nothing to bank for it.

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

## Later World 4 levels

Added at each level's stage 2 (W4-L3, W4-L4, W4-L5).
