# World 5 Art List (the art bank)

Written December 15, 2026 (Claude, Opus), with the W5-L1 brief (`docs/BRIEF-W5-L1.md`). Checked against Studio 5a8080d (`src/assets/images/`). This list starts with Level 1 (Cinder Gate). Later World 5 levels are added here at their own brief.

The how-to, the banking rules and "How the Studio uses art" are the same as Worlds 3 and 4: read the first sections of `docs/ART-LIST-W3.md` once. The short version is below.

## How to use this list (Mr. Scott)

1. Open AI Studio. Paste the **Banking rules** below once at the start of the sitting.
2. Paste one piece's **Art request**. Look at the result and check it against **Check it**. Shrink it to a thumbnail: if you cannot tell what it is at about 64 pixels high, ask for a redo and say what to fix.
3. Make sure the file is saved under `src/assets/images/` with the name pattern shown. AI Studio adds its own number; that is fine.
4. Sync after the sitting. All four W5-L1 pieces together are under 0.7 MB and 4 files.
5. Tick the box here (or tell Claude which are done). Banked art changes nothing for students until the World prompts wire it in.

**Order for W5-L1 (map first, Dec 13 workflow):** the map (W5-L1-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites can be banked any time before the World sitting.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give.
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

## The World 5 look (Ashfall)

World 2 already has forges, smelters and lava channels (The Furnace Core). World 5 must look different: a living volcano, not a factory.

- **Map:** the same 2.5D top-down hand-inked style as every world. Black and dark gray basalt, cracked into plates, with glowing orange and red seams in the cracks. Gray ash lying in drifts and falling in light flakes. Obsidian (black glass) outcrops with a faint shine. Lava pools are bright orange in the middle, darkening to red and a black crust at the edges. Thin smoke. A few dead, ash-coated trees. The road is pale ash-gray stone with a thin darker edge, the same width as World 4's roads. Each rift is the usual purple swirl (purple against orange and black is the World 5 contrast).
- **Creatures:** dark outline; volcano colors (black, charcoal, ember orange, ash gray); one purple rift glow in the eyes or cracks, as in every world.
- **Towers:** the usual barrel base with iron bands and one purple rift gem, with a main part on top in its own color. The Cryo Cannon is the first ice tower in a fire world: pale blue and white against the dark map.
- **Effects are drawn by code** (written with the World prompt): the Cryo shell (a pale blue ball that bursts in a frost puff), a Magma Slug that a frost hit has cooled (its glow turns dark blue-gray for 2 seconds), and the "no traps on the bridge" message.

## World 5 style lock for maps (paste into every World 5 map request)

The World 4 lock (Mr. Scott, Dec 12: maps drifted toward a cartoon look) carries into World 5, with volcano words. Every World 5 map request ends with this block, word for word:

```
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a volcano instead of a beach. A detailed hand-inked illustration with real texture everywhere: cracked basalt plates, ash drifts and falling ash flakes, glowing orange seams in the rock cracks, crusted lava edges, scattered pebbles and obsidian shards across the whole map. Natural, slightly muted colors except the glowing lava. Every shape is irregular and organic: rocks, pools and ledges have rough natural edges and are never neat geometric shapes (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. Not a factory or forge: no machines, pipes or buildings except the ones named. The road shapes must still follow the positions given exactly.
```

From W5-L5 on (Dec 17, after the Charger Ridge roads drifted with the lock likely left out), Claude writes the lock into each map request itself, so there is nothing to paste.

When Claude writes a map layout, it names shapes by what they are (a lava pool, a basalt ledge, a stone bridge) and never as a geometric figure.

---

## Level 1: Cinder Gate

Reading lesson: ar and or. The first crossing map: two roads from two rifts cross each other twice, each time on a stone platform in the middle of a lava pool, then reach the Rift Anchor (an ancient obsidian gate) from opposite sides. New tower: Cryo Cannon. New creatures: Magma Slug and Ash Imp. Brief: `docs/BRIEF-W5-L1.md` (sections 1, 3, 4 and 10).

### [x] W5-L1-A. Map: Cinder Gate

**Banked Dec 14 (Studio d8e5568): `map_w5_l1_cinder_gate_1797305116088.jpg`, 1400 x 782, 182 KB. Traced Dec 15 (stage 1b): follows the sketch; roads, lava pools, bridges and tower ground in `tools/placement/w5l1/`.**

- **Where used:** the battlefield of W5-L1. Claude traces the two roads, the two lava pools and the tower ground on it (stage 1b), so the road shapes must follow the layout below and the sketch `docs/W5-L1-map-sketch.png` (gold road A, violet road B; in the painting both roads look the same).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **Rift A** in a cleft of black rock on the west edge at (0.04, 0.30). **Rift B** in a cleft on the east edge at (0.96, 0.30). Both purple swirls.
  - **Road A** starts in rift A and runs through (0.16, 0.20), (0.42, 0.25), across the upper lava pool through (0.50, 0.34) to (0.58, 0.43), then (0.68, 0.36), (0.68, 0.58), (0.58, 0.51), across the lower lava pool through (0.50, 0.60) to (0.42, 0.69), then (0.36, 0.76), (0.44, 0.86) to the Anchor at (0.50, 0.86).
  - **Road B** is road A's mirror image from rift B: (0.84, 0.20), (0.58, 0.25), through (0.50, 0.34) to (0.42, 0.43), (0.32, 0.36), (0.32, 0.58), (0.42, 0.51), through (0.50, 0.60) to (0.58, 0.69), (0.64, 0.76), (0.56, 0.86) to the Anchor.
  - **Two lava pools**, each with irregular crusted edges: the upper one centered at (0.50, 0.34), the lower one at (0.50, 0.60), each about 0.10 of the width across and 0.17 of the height tall (they look round on the stretched board). In the middle of each pool sits a flat basalt platform where the two roads cross; short stone bridges join it to the shore along each road. The roads must visibly cross on the platform.
  - **The eye:** the patch of dark ground between the two pools and inside the two road loops (around (0.50, 0.47)) is solid open ground where towers can stand. Keep it clear of big rocks.
  - **The Rift Anchor** at (0.50, 0.86): the Cinder Gate itself, an ancient arch of black obsidian with a glowing amber core in the keystone, on a low basalt step.
- **Must show:** cracked basalt, ash drifts, glowing seams, a few obsidian outcrops and dead ash-coated trees, thin smoke rising from the pools. Open dark ground everywhere else, with no painted pads, so towers can go almost anywhere off the road and out of the lava (the Lab scored the map that way).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w5_l1_cinder_gate_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** both roads start inside their rifts and wind like the sketch; the roads cross twice, each time on a platform in a lava pool; both end at the obsidian gate; the eye between the pools is open ground; the bottom-left corner has no road; no text.
- **Art request:**

```
Make a battle map painting for a level called Cinder Gate in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg), but the land is a volcano slope: black and dark gray cracked basalt with glowing orange seams, gray ash drifts and falling ash, a few obsidian outcrops and dead ash-coated trees, thin smoke. The road is pale ash-gray stone with a thin darker edge, the same width as Saltglass Shore's road. Positions are fractions of the picture's width and height, from the top left. A purple swirling rift in a cleft of black rock on the west edge at (0.04, 0.30), and a second purple swirling rift on the east edge at (0.96, 0.30). Two lava pools with crusted, irregular edges: one centered at (0.50, 0.34), one at (0.50, 0.60), each about 0.10 of the width across and 0.17 of the height tall. In the middle of each pool is a flat basalt platform joined to the shore by short stone bridges. Road A starts in the west rift and runs through (0.16, 0.20), (0.42, 0.25), over the upper pool's platform at (0.50, 0.34), to (0.58, 0.43), (0.68, 0.36), (0.68, 0.58), (0.58, 0.51), over the lower pool's platform at (0.50, 0.60), to (0.42, 0.69), (0.36, 0.76), (0.44, 0.86) and the gate at (0.50, 0.86). Road B is its mirror image from the east rift: (0.84, 0.20), (0.58, 0.25), over the upper platform at (0.50, 0.34), to (0.42, 0.43), (0.32, 0.36), (0.32, 0.58), (0.42, 0.51), over the lower platform at (0.50, 0.60), to (0.58, 0.69), (0.64, 0.76), (0.56, 0.86) and the gate. The two roads cross each other on each platform. The ground between the two pools, inside the road loops, is open dark ground. At (0.50, 0.86) stands the Cinder Gate: an ancient arch of black obsidian with a glowing amber core in its keystone, on a low basalt step. Everything else is open volcanic ground, with no tower pads. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and gate. No text, no creatures, no towers.
(paste the World 5 style lock here)
Save as src/assets/images/map_w5_l1_cinder_gate_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W5-L1-B. Cryo Cannon (tower sprite)

**Banked Dec 14: `sprite_cryo_cannon_1797305271622.jpg`, 512 x 512, 26 KB. Checked Dec 15: matches.**

- **Where used:** the new tower (code id `cryo`, cost 150). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws the frost shell from a point near the top of the sprite.
- **Must show:** a sturdy cannon tower: the usual barrel base with iron bands and one purple rift gem, a thick round housing of frosted steel on top, and a short wide barrel pointing **straight up**, crusted with ice, with pale blue frost vapor at the mouth. A small glass tank of glowing pale-blue liquid on one side of the housing. Pale blue and white against dark iron.
- **Different from:** the Frost Totem (a carved ice pillar with no barrel: this one is a machine with a barrel), the Tide Mortar (a stubby bronze mortar: this one is steel and ice), the Ember Cannon (fire colors).
- **Spec:** `src/assets/images/sprite_cryo_cannon_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, left and right nearly the same. Fills about 85% of the square.
- **Check it:** at 64 pixels you see an icy blue cannon pointing up; clearly not the Frost Totem or the Tide Mortar; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Cryo Cannon defender tower for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem, a thick round housing of frosted steel on top, and a short wide cannon barrel pointing straight up, crusted with ice, with pale blue frost vapor curling from its mouth. A small glass tank of glowing pale-blue liquid on one side of the housing. Pale blue, white and dark iron. Front view, nothing pointing sideways. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_cryo_cannon_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W5-L1-C. Magma Slug (creature sprite)

**Banked Dec 14: `sprite_magma_slug_1797305456277.jpg`, 512 x 512, 41 KB. Checked Dec 15: matches.**

- **Where used:** the new ground creature (code id `magmaslug`, health 380, slow, drawn 1.2 times a normal creature). Fire does nothing to it; frost stops it from healing.
- **Must show:** a big low slug made of cooling lava: a black crusted back split by glowing orange cracks, a soft molten glowing underside, two short eye stalks with purple rift-glow tips. Drips of lava on the ground behind it. Seen from the side and a little above, facing right.
- **Different from:** the Barnacle Brute (shelled sea beast) and the Deep Lurker (huge sea creature): this one is a slug, low and long, with no legs and no shell plates.
- **Spec:** `src/assets/images/sprite_magma_slug_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a glowing lava slug; it reads as heavy and slow; not cute (no big round eyes, no smile).
- **Art request:**

```
Make a game sprite of a Magma Slug creature for a teen fantasy tower defense game, in the same style as the Barnacle Brute sprite in src/assets/images/. A big, low, long slug made of cooling lava: a black crusted back split by glowing orange cracks, a molten glowing underside, two short eye stalks tipped with a faint purple glow, a few drips of lava behind it. No legs, no shell plates. Seen from the side and a little above, facing right. Menacing and heavy, not cute: no big round eyes, no smile. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_magma_slug_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W5-L1-D. Ash Imp (creature sprite)

**Banked Dec 14: `sprite_ash_imp_1797305663455.jpg`, 512 x 512, 33 KB. Checked Dec 15: gray and winged, clearly different from the red Cinder Imp.**

- **Where used:** the new flier (code id `ashimp`, health 70, very fast, comes in flocks). Fire does nothing to it.
- **Must show:** a small, wiry, winged imp made of ash and ember: charcoal-gray skin flaking like ash, bat-like wings with glowing ember edges, a thin tail, small horns, purple glowing eyes. Mid-flight, wings spread, facing right.
- **Different from:** the Cinder Imp from World 2 (`sprite_cinder_imp`, a red imp that runs on the ground): this one is ash gray and has wings. Different from the Rift Bat (no arms or tail) and the Storm Hawk (a bird).
- **Spec:** `src/assets/images/sprite_ash_imp_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn at normal creature size.
- **Check it:** at 64 pixels you see a gray winged imp, clearly not the red Cinder Imp; not cute.
- **Art request:**

```
Make a game sprite of an Ash Imp creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A small, wiry, winged imp made of ash and ember: charcoal-gray skin that flakes like ash, bat-like wings with glowing orange ember edges, a thin tail, small horns, purple glowing eyes. Mid-flight with wings spread, facing right. It must look clearly different from the red ground-running Cinder Imp: gray, winged, flying. Menacing, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_ash_imp_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

---

## Level 2: Lava Steps

Reading lesson: er, ir and ur (one sound, three spellings). One rift. The road steps down a volcano slope in four terraces to the east cliff, turns, and steps back down in four terraces to the Rift Anchor (an old black-stone shrine). A lava fall runs down the slope under one bridge and pools inside the bend. New tower: Rocket Launcher. New creatures: Lava Drake and Spark Mite (code id `cinderswarm`; renamed by Mr. Scott, Dec 15). Brief: `docs/BRIEF-W5-L2.md` (sections 1, 3, 4 and 10).

**Order (map first):** the map (W5-L2-A) in its own short sitting, synced, so Claude can trace it (stage 1b). The three sprites any time before the World sitting. All four together: under 0.5 MB, 4 files.

### [ ] W5-L2-A. Map: Lava Steps

- **Where used:** the battlefield of W5-L2. Claude traces the road, the lava fall, the lava pool, the bridge and the tower ground on it (stage 1b), so the road must follow the layout below and the sketch `docs/W5-L2-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The rift** in a cleft of black rock on the west edge at (0.04, 0.16). A purple swirl.
  - **The road** is a staircase. It starts in the rift and runs level east to (0.24, 0.16), drops to (0.24, 0.245), runs east to (0.44, 0.245), drops to (0.44, 0.33), runs east to (0.64, 0.33), drops to (0.64, 0.415), runs east to (0.84, 0.415), then turns south along the foot of the east cliff to (0.84, 0.585). From there it steps back down to the west: to (0.755, 0.585), drop to (0.755, 0.67), west to (0.67, 0.67), drop to (0.67, 0.755), west to (0.585, 0.755), drop to (0.585, 0.84), west to the shrine at (0.50, 0.86). Each level run is a basalt terrace; each drop is a short flight of rough stone stairs cut into the ledge.
  - **The lava fall** comes in at the top edge around (0.53, 0.0), runs down the slope (a channel about 0.04 of the width wide, leaning a little east) and passes under the road on the third terrace at about (0.57, 0.33), where a short stone bridge carries the road over it. Below the bridge it pours into **the lava pool** centered at (0.68, 0.53), inside the bend, about 0.11 of the width across and 0.20 of the height tall (it looks round on the stretched board), with a crusted, irregular edge.
  - **The ledge:** between the pool's east edge and the road at the east cliff (around (0.75, 0.49)) is a narrow strip of solid open ground. Keep it clear of big rocks.
  - **The Rift Anchor** at (0.50, 0.86): the Ember Shrine, a squat old shrine of black stone with a glowing amber core, on a low basalt step at the foot of the stairs.
- **Must show:** the terraces clearly stepping down (each lower terrace a little darker, the stair flights visible), cracked basalt with glowing seams, ash drifts, a few obsidian outcrops and dead ash-coated trees, thin smoke over the pool. Open dark ground everywhere else (the big slope west and south of the stairs too), with no painted pads.
- **Different from:** Cinder Gate (two rifts, two roads crossing on platforms in two pools). This map has one rift, one road, one bridge and one pool.
- **Keep clear of:** road, rift or shrine in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w5_l2_lava_steps_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** the road starts inside the rift, steps down east in four terraces, turns at the east cliff, steps back west in four terraces and ends at the shrine; the lava fall passes under one bridge; the pool sits inside the bend; the ledge east of the pool is open; the bottom-left corner has no road; no text.
- **Art request:**

```
Make a battle map painting for a level called Lava Steps in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Cinder Gate map (src/assets/images/map_w5_l1_cinder_gate_1797305116088.jpg): a volcano slope of black and dark gray cracked basalt with glowing orange seams, gray ash drifts and falling ash, a few obsidian outcrops and dead ash-coated trees, thin smoke. The road is pale ash-gray stone with a thin darker edge, the same width as Cinder Gate's road. Positions are fractions of the picture's width and height, from the top left. A purple swirling rift in a cleft of black rock on the west edge at (0.04, 0.16). The road is a staircase down the slope. From the rift it runs level east to (0.24, 0.16), drops to (0.24, 0.245), runs east to (0.44, 0.245), drops to (0.44, 0.33), runs east to (0.64, 0.33), drops to (0.64, 0.415), runs east to (0.84, 0.415), then turns south along the foot of a dark cliff on the east side to (0.84, 0.585). Then it steps back down to the west: to (0.755, 0.585), drop to (0.755, 0.67), west to (0.67, 0.67), drop to (0.67, 0.755), west to (0.585, 0.755), drop to (0.585, 0.84), west to the shrine at (0.50, 0.86). Each level run is a basalt terrace and each drop is a short flight of rough stone stairs cut into the ledge, so the steps are easy to see. A narrow lava fall comes in at the top edge near (0.53, 0.0), runs down the slope leaning slightly east, passes under the road on a short stone bridge at about (0.57, 0.33), and pours into a lava pool with a crusted irregular edge centered at (0.68, 0.53), about 0.11 of the width across and 0.20 of the height tall, inside the bend of the road. The ground between the pool and the east cliff road, around (0.75, 0.49), is a narrow strip of open dark ground. At (0.50, 0.86) stands the Ember Shrine: a squat old shrine of black stone with a glowing amber core, on a low basalt step. Everything else is open volcanic ground, with no tower pads. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and shrine. No text, no creatures, no towers.
(paste the World 5 style lock here)
Save as src/assets/images/map_w5_l2_lava_steps_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W5-L2-B. Rocket Launcher (tower sprite)

- **Where used:** the new tower (code id `rocket`, cost 155). Tower bar, Loadout, Level Report, Intel and the map. It hits ground and fliers; the World prompt draws a small rocket with a smoke trail that curves onto its target.
- **Must show:** the usual barrel base with iron bands and one purple rift gem, a turning iron mount on top, and a pod of four short stubby rockets in a box rack, tilted up. Dark iron and soot, with brass caps and red-orange rocket tips.
- **Different from:** the Flak Cannon (twin anti-air barrels: this one is a box of rockets), the Tide Mortar (a stubby bronze bowl), the Ember Cannon (one fat fire barrel), the Cryo Cannon (icy blue).
- **Spec:** `src/assets/images/sprite_rocket_launcher_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, nearly the same left and right. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a box of rockets on a tower; clearly not the Flak Cannon; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Rocket Launcher defender tower for a teen fantasy tower defense game, in the same style as the Cryo Cannon sprite (src/assets/images/sprite_cryo_cannon_1797305271622.jpg). A wooden barrel base with iron bands and one small purple gem, a turning iron mount on top, and a box rack holding four short stubby rockets, tilted up, with brass caps and red-orange tips. Dark iron and soot. Front view, nearly the same left and right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute, not modern military. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rocket_launcher_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W5-L2-C. Lava Drake (creature sprite)

- **Where used:** the new flier (code id `lavadrake`, health 320, armored, drawn 1.2 times a normal creature). Fire hurts it less.
- **Must show:** a lean winged drake (a small dragon) covered in thick black plates like cooled lava, with glowing orange cracks between the plates, leathery dark wings with ember-red edges, a long tail, purple rift-glow eyes. In flight, wings spread, facing right.
- **Different from:** the Frostfang Wyrm (the ice boss), the Storm Hawk (a bird), the Ash Imp (small, gray, with arms): this one is a heavy armored dragon.
- **Spec:** `src/assets/images/sprite_lava_drake_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see an armored black and orange flying dragon; not the Ash Imp; not cute.
- **Art request:**

```
Make a game sprite of a Lava Drake creature for a teen fantasy tower defense game, in the same style as the Ash Imp sprite (src/assets/images/sprite_ash_imp_1797305663455.jpg). A lean winged drake, like a small dragon, covered in thick black armor plates like cooled lava, with glowing orange cracks between the plates, leathery dark wings with ember-red edges, a long tail and purple glowing eyes. In flight with wings spread, facing right. Heavy and menacing, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_lava_drake_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W5-L2-D. Spark Mite (creature sprite)

- **Where used:** the new ground creature (code id `cinderswarm`, health 60, fast, comes 12 to 22 at a time). Fire does nothing to it.
- **Must show:** one small six-legged mite or beetle made of glowing cinders: a round body of black crust with bright orange glowing cracks, thin ash-gray legs, small mandibles. Running, facing right. One creature per sprite; the game draws many of them.
- **Different from:** the Cinder Imp from World 2 (a red imp on two legs) and the Ash Imp (winged): this one is a bug.
- **Spec:** `src/assets/images/sprite_spark_mite_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn at normal creature size.
- **Check it:** at 64 pixels you see a glowing ember bug; not an imp; not cute.
- **Art request:**

```
Make a game sprite of a Spark Mite creature for a teen fantasy tower defense game, in the same style as the Magma Slug sprite (src/assets/images/sprite_magma_slug_1797305456277.jpg). One small six-legged mite like a beetle, made of glowing cinders: a round body of black crust with bright orange glowing cracks, thin ash-gray legs, small mandibles, a faint purple glow in its eyes. Running, facing right. Menacing, not cute: no big round eyes, no smile. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_spark_mite_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- The rocket: a short dark rocket with a smoke trail that curves onto its target (ground or air) and bursts in a small orange blast.
- A drake hit by a rocket flashes; a Bunker Buster hit shows its plates cracking for the armor-off seconds.

---

## Level 3: Obsidian Hall

Reading lesson: ore, oar and the w rule (want, war, word). Two rifts high on the west and east walls of an old roofless hall cut into the volcano. Each road loops through its own side gallery; the two roads join at the head of the nave and wind down it, around black glass pillars, to the Rift Anchor (an obsidian throne on a dais). New tower: Prism Tower. New creatures: Obsidian Knight and the Smoke Shade (code id `smokephantom`; renamed by Mr. Scott, Dec 16). Brief: `docs/BRIEF-W5-L3.md` (sections 1, 3, 4 and 10).

**Order (map first):** the map (W5-L3-A) in its own short sitting, synced, so Claude can trace it (stage 1b). The three sprites any time before the World sitting. All four together: under 0.5 MB, 4 files.

### [x] W5-L3-A. Map: Obsidian Hall

- **Where used:** the battlefield of W5-L3. Claude traces the two roads, the pillars and the tower ground on it (stage 1b), so the roads must follow the layout below and the sketch `docs/W5-L3-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **Rift A** on the west wall at (0.04, 0.22) and **rift B** on the east wall at (0.96, 0.22). Purple swirls in cracks of black rock.
  - **Road A (west gallery):** from rift A east to (0.18, 0.22), north to (0.18, 0.10), east to (0.34, 0.10), south to (0.34, 0.34), east to the join at (0.50, 0.34).
  - **Road B (east gallery)** is its mirror: from rift B west to (0.82, 0.22), north to (0.82, 0.10), west to (0.66, 0.10), south to (0.66, 0.34), west to the join at (0.50, 0.34).
  - **The nave (one road from the join):** south to (0.50, 0.44), west to (0.35, 0.44), south to (0.35, 0.64), east to (0.65, 0.64), south to (0.65, 0.78), west to (0.50, 0.78), south to the throne at (0.50, 0.86).
  - **Obsidian pillars** (no towers; each about 0.04 of the width across): (0.50, 0.20) between the galleries; (0.44, 0.56) and (0.56, 0.56) inside the nave's first bend; (0.26, 0.40) and (0.74, 0.40) below the galleries; (0.42, 0.71), (0.26, 0.70) and (0.74, 0.56). Round black glass columns seen from above, with a faint purple shine.
  - **The Rift Anchor** at (0.50, 0.86): the Obsidian Throne, a tall throne of black glass with a glowing amber core in its back, on a low three-step dais.
- **Must show:** a floor of big cracked black and dark gray stone slabs with glowing orange seams, the outline of the old hall (low broken walls along the top edge and both side edges, no roof), ash drifts in the corners, a few fallen pillar pieces, thin smoke. Open floor everywhere else between the pillars, with no painted pads.
- **Different from:** Cinder Gate (two roads that cross over lava pools) and Lava Steps (one stair road, a lava fall). This map has no lava on the floor: two roads that meet and become one, and pillars.
- **Keep clear of:** road, rift or throne in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w5_l3_obsidian_hall_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** each road starts inside its rift and loops up through its gallery; the two roads meet at (0.50, 0.34) and only one road goes on; the nave winds around the two middle pillars to the throne; every pillar sits off the road; the bottom-left corner has no road; no text.
- **Art request:**

```
Make a battle map painting for a level called Obsidian Hall in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Lava Steps map (src/assets/images/map_w5_l2_lava_steps_1797363845398.jpg). The place is an old roofless great hall cut into a volcano, seen from above: a floor of big cracked black and dark gray stone slabs with glowing orange seams, low broken walls along the top and side edges, ash drifts in the corners, a few fallen pillar pieces, thin smoke. The road is pale ash-gray stone with a thin darker edge, the same width as Lava Steps' road. Positions are fractions of the picture's width and height, from the top left. A purple swirling rift in a crack of black rock on the west wall at (0.04, 0.22), and a second one on the east wall at (0.96, 0.22). Road A starts in the west rift and runs east to (0.18, 0.22), north to (0.18, 0.10), east to (0.34, 0.10), south to (0.34, 0.34) and east to (0.50, 0.34). Road B is its mirror from the east rift: west to (0.82, 0.22), north to (0.82, 0.10), west to (0.66, 0.10), south to (0.66, 0.34) and west to (0.50, 0.34). The two roads meet at (0.50, 0.34) and become one road, which runs south to (0.50, 0.44), west to (0.35, 0.44), south to (0.35, 0.64), east to (0.65, 0.64), south to (0.65, 0.78), west to (0.50, 0.78) and south to the throne at (0.50, 0.86). Round black glass pillars seen from above, each about 0.04 of the picture's width across, with a faint purple shine, stand at (0.50, 0.20), (0.44, 0.56), (0.56, 0.56), (0.26, 0.40), (0.74, 0.40), (0.42, 0.71), (0.26, 0.70) and (0.74, 0.56), all off the road. At (0.50, 0.86) stands the Obsidian Throne: a tall throne of black glass with a glowing amber core in its back, on a low three-step dais. Everything else is open stone floor, with no tower pads and no lava pools. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and throne. No text, no creatures, no towers.
(paste the World 5 style lock here)
Save as src/assets/images/map_w5_l3_obsidian_hall_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W5-L3-B. Prism Tower (tower sprite)

- **Where used:** the new tower (code id `prism`, cost 165). Tower bar, Loadout, Level Report, Intel and the map. It fires a beam of light that splits and jumps to two more creatures.
- **Must show:** the usual barrel base with iron bands and one purple rift gem, a short stone column on top, and a large clear crystal prism held in a brass claw at the top, with a faint rainbow glint on one face.
- **Different from:** the Laser Turret (a metal lens barrel), the Sentinel Lens (a ring with an eye), the Tesla Tower (a copper coil): this one is a big glass prism.
- **Spec:** `src/assets/images/sprite_prism_tower_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, nearly the same left and right. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a crystal prism on a tower; clearly not the Laser Turret or the Lens; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Prism Tower defender for a teen fantasy tower defense game, in the same style as the Rocket Launcher sprite (src/assets/images/sprite_rocket_launcher_1797364207663.jpg). A wooden barrel base with iron bands and one small purple gem, a short stone column on top, and a large clear three-sided crystal prism held upright in a brass claw at the top, with a faint rainbow glint on one face. Front view, nearly the same left and right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_prism_tower_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W5-L3-C. Obsidian Knight (creature sprite)

- **Where used:** the new heavy ground creature (code id `obsidianknight`, health 420, slow, armored and shielded, drawn 1.2 times a normal creature). Arrows do nothing to it.
- **Must show:** a tall walking knight in full armor of black volcanic glass, sharp-edged plates with a glassy shine and thin glowing orange cracks, a tall black glass tower shield, a jagged glass sword, purple rift-glow through the helmet slit. Walking, facing right.
- **Different from:** the Barnacle Brute (a hulking sea beast) and the Shieldbearer from World 2 (bronze and iron): this one is black glass.
- **Spec:** `src/assets/images/sprite_obsidian_knight_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a black glass knight with a big shield; not the Shieldbearer; menacing.
- **Art request:**

```
Make a game sprite of an Obsidian Knight creature for a teen fantasy tower defense game, in the same style as the Lava Drake sprite (src/assets/images/sprite_lava_drake_1797364416877.jpg). A tall knight in full armor of black volcanic glass: sharp-edged plates with a glassy shine and thin glowing orange cracks, a tall black glass tower shield, a jagged glass sword, purple glow through the helmet slit, no face showing. Walking, facing right. Heavy and menacing. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_obsidian_knight_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W5-L3-D. Smoke Shade (creature sprite)

- **Where used:** the new camo creature (code id `smokephantom`, health 170, fast). Towers can target it only inside a Sentinel Lens ring; outside, the game draws it faint (the Pirate Wraith rule).
- **Must show:** a hooded figure made of drifting gray-black smoke, no legs (the body trails into wisps), two ember-orange eyes in the hood, thin smoky arms with claws. Gliding, facing right. Partly see-through at the edges.
- **Different from:** the Pirate Wraith (a pale blue-green ghost sailor) and the Ash Imp (winged): this one is a hooded smoke shape.
- **Spec:** `src/assets/images/sprite_smoke_shade_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a smoky hooded shape with orange eyes; not the Pirate Wraith; not cute.
- **Art request:**

```
Make a game sprite of a Smoke Shade creature for a teen fantasy tower defense game, in the same style as the Ash Imp sprite (src/assets/images/sprite_ash_imp_1797305663455.jpg). A hooded figure made of drifting gray-black smoke, with no legs (the lower body trails away into wisps), two glowing ember-orange eyes inside the hood, thin smoky arms with clawed hands. Gliding, facing right. Partly see-through at the edges, but with a clear dark outline so it reads on any background. Menacing, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Save as src/assets/images/sprite_smoke_shade_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- The prism beam: a thin bright beam from the prism to its target, splitting into two more short beams that jump to nearby creatures, with a faint rainbow edge.
- An Obsidian Knight's shield: a glassy shimmer on hits that it halves; a small gray NO HARM puff when an arrow hits it (the fireproof look).
- The Smoke Shade outside every Lens ring is drawn faint, as the Pirate Wraith already is.

---

## Level 4: Charger Ridge

Reading lesson: air, are, ear (near) and eer. A high volcanic ridge split down the middle by a deep gorge. Two rifts at the top, one on each side of the gorge. Each road runs straight down its own ridge (the charge run), turns out to the edge, zigzags down, and comes back in to the Rift Anchor (a beacon fire on the saddle where the two ridges join). The two roads meet only at the Anchor. New tower: Shock Trap (a trail tower). New creatures: Rock Charger and Ember Hound. Brief: `docs/BRIEF-W5-L4.md` (sections 1, 3, 4 and 6).

**Order (map first):** the map (W5-L4-A) in its own short sitting, synced, so Claude can trace it (stage 1b). The three sprites any time before the World sitting. All four together: under 0.5 MB, 4 files.

### [x] W5-L4-A. Map: Charger Ridge

**Banked Dec 17: `map_w5_l4_charger_ridge_1797475931697.jpg`, 1400 x 782, 146 KB (Studio 0ae08ce). Checked and traced Dec 17: the roads are S-shaped (two bends) instead of one long run; kept (brief section 1b). The style lock was probably not pasted; the look is still fine.**

- **Where used:** the battlefield of W5-L4. Claude traces the two roads, the gorge and the tower ground on it (stage 1b), so the roads must follow the layout below and the sketch `docs/W5-L4-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **Rift A** at (0.22, 0.03) and **rift B** at (0.78, 0.03), at the top edge, one on each ridge, just beside the gorge. Purple swirls in cracks of black rock.
  - **Road A (west ridge):** from rift A down to (0.22, 0.10), east to (0.32, 0.10), then the long straight charge run south down the ridge crest to (0.32, 0.54), west to (0.14, 0.54), south to (0.14, 0.76), east to (0.44, 0.76) and on to the Anchor at (0.50, 0.86).
  - **Road B (east ridge)** is its mirror: from rift B down to (0.78, 0.10), west to (0.68, 0.10), the charge run south to (0.68, 0.54), east to (0.86, 0.54), south to (0.86, 0.76), west to (0.56, 0.76) and on to the Anchor at (0.50, 0.86).
  - **The gorge** (no towers): a deep dark crack between the ridges, from the top edge down to about (0.50, 0.74), between x 0.42 and 0.58 at its widest, narrowing to a point at the bottom. Dark depths with a faint orange glow far below and wisps of smoke rising. The roads never cross it.
  - **The Rift Anchor** at (0.50, 0.86): a beacon fire on a stone cairn on the saddle where the two ridges join, a tall bright flame in an iron basket.
- **Must show:** two broad ridge tops of cracked black basalt with glowing orange seams and gray ash drifts, steep rocky slopes down toward the gorge, a few ash-coated dead trees and obsidian outcrops on the outer ground, thin smoke. Open rough ground beside each road for towers, with no painted pads.
- **Different from:** Cinder Gate (roads that cross over lava pools), Lava Steps (one stair road) and Obsidian Hall (a hall floor with pillars). This map is outdoors on a mountain ridge, with a gorge down the middle and two roads that stay apart.
- **Keep clear of:** road, rift or beacon in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w5_l4_charger_ridge_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** each road starts inside its rift; each has one long straight run down its ridge, then turns out, zigzags down and comes back in; the two roads meet only at the beacon; nothing crosses the gorge; the bottom-left corner has no road; no text.
- **Art request:**

```
Make a battle map painting for a level called Charger Ridge in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Obsidian Hall map (src/assets/images/map_w5_l3_obsidian_hall_1797435344191.jpg). The place is the top of a volcanic mountain ridge seen from above, split down the middle by a deep gorge: two broad ridge tops of cracked black basalt with glowing orange seams and gray ash drifts, steep rocky slopes down into the gorge, a few ash-coated dead trees and obsidian outcrops on the outer ground, thin smoke. The road is pale ash-gray stone with a thin darker edge, the same width as Obsidian Hall's road. Positions are fractions of the picture's width and height, from the top left. The gorge is a deep dark crack from the top edge down to about (0.50, 0.74), between 0.42 and 0.58 of the width at its widest and narrowing to a point at the bottom, with a faint orange glow far below and wisps of smoke rising; no road crosses it. A purple swirling rift in a crack of black rock at the top edge at (0.22, 0.03), and a second one at (0.78, 0.03). Road A starts in the west rift and runs south to (0.22, 0.10), east to (0.32, 0.10), then straight south down the west ridge crest to (0.32, 0.54), west to (0.14, 0.54), south to (0.14, 0.76), east to (0.44, 0.76) and on to the beacon at (0.50, 0.86). Road B is its mirror from the east rift: south to (0.78, 0.10), west to (0.68, 0.10), straight south to (0.68, 0.54), east to (0.86, 0.54), south to (0.86, 0.76), west to (0.56, 0.76) and on to the beacon at (0.50, 0.86). The two roads meet only at the beacon. At (0.50, 0.86), on the saddle where the ridges join, stands a beacon fire: a tall bright flame in an iron basket on a stone cairn. Everything else is open rough ground, with no tower pads and no lava pools. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and beacon. No text, no creatures, no towers.
(paste the World 5 style lock here)
Save as src/assets/images/map_w5_l4_charger_ridge_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W5-L4-B. Shock Trap (trail tower sprite)

**Banked Dec 17: `sprite_shock_trap_1797476106988.jpg`, 512 x 512, 42 KB. Checked: matches.**

- **Where used:** the new trail tower (code id `shocktrap`, cost 120). It sits on the road like the Spike Pit. Tower bar, Loadout, Level Report, Intel and the map. It zaps ground creatures on it and stuns them every few seconds.
- **Must show:** seen from above at a slight angle, a round iron plate set into the road with four short copper prongs at the edge, a purple rift gem in the middle, and small blue-white sparks jumping between the prongs.
- **Different from:** the Spike Pit (a pit of spikes) and the Tesla Tower (a tall copper coil): this one is a flat plate on the ground with sparks.
- **Spec:** `src/assets/images/sprite_shock_trap_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Fills about 85% of the square.
- **Check it:** at 64 pixels you see a flat trap with sparks; clearly not the Spike Pit or the Tesla; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Shock Trap for a teen fantasy tower defense game, in the same style as the Spike Pit sprite (src/assets/images/sprite_spike_pit_1795459979609.jpg). Seen from above at a slight angle: a round iron plate meant to sit flat in a road, with four short copper prongs around its edge, a small purple gem in the middle, and thin blue-white sparks jumping between the prongs. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_shock_trap_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W5-L4-C. Rock Charger (creature sprite)

**Banked Dec 17: `sprite_rock_charger_1797476193174.jpg`, 512 x 512, 34 KB. Checked: matches.**

- **Where used:** the new heavy ground creature (code id `rockcharger`, health 340, armored, drawn 1.2 times a normal creature). When hit, it charges at double speed.
- **Must show:** a big four-legged beast made of black and gray rock plates, like a rhino or bull of stone, with two thick curved horns, glowing orange cracks between the plates, purple rift glow in the eyes, head lowered, mid-charge. Facing right.
- **Different from:** the Stone Golem (a standing stone man, our tower) and the Obsidian Knight (black glass armor): this one is a charging four-legged rock beast.
- **Spec:** `src/assets/images/sprite_rock_charger_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a horned rock beast charging; menacing, not cute.
- **Art request:**

```
Make a game sprite of a Rock Charger creature for a teen fantasy tower defense game, in the same style as the Obsidian Knight sprite (src/assets/images/sprite_obsidian_knight_1797436005229.jpg). A big four-legged beast made of black and gray rock plates, built like a rhino or a bull of stone, with two thick curved stone horns, thin glowing orange cracks between the plates and purple glowing eyes. Head lowered, mid-charge, facing right. Heavy and menacing. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rock_charger_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W5-L4-D. Ember Hound (creature sprite)

- **Where used:** the new fast pack creature (code id `emberhound`, health 110, comes 6 to 12 at a time). Fire does only a little to it.
- **Must show:** a lean, long-legged hound of charcoal-black ash with glowing ember-orange cracks along its body, a smoking ember tail, sharp ears, purple rift glow in the eyes, running fast. Facing right.
- **Different from:** the Magma Slug (slow, low) and the Ash Imp (winged): this one is a lean running dog shape.
- **Spec:** `src/assets/images/sprite_ember_hound_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a running ash hound; menacing, not a pet.
- **Art request:**

```
Make a game sprite of an Ember Hound creature for a teen fantasy tower defense game, in the same style as the Lava Drake sprite (src/assets/images/sprite_lava_drake_1797364416877.jpg). A lean, long-legged hound made of charcoal-black ash with glowing ember-orange cracks along its body, a smoking ember tail, sharp ears and purple glowing eyes, running fast, facing right. Fierce, not a pet. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_ember_hound_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- The Shock Trap's field: a faint blue ring on the road; every 4 seconds a bright blue-white crackle flashes across it, and each stunned creature shows small sparks for the stun time.
- The Rock Charger's charge: when it starts a sprint, a short dust trail and the beast tilts forward; the trail stops the moment a stun ends the charge.
- The Ember Hound: no special effect (the pack and the speed are the look).

---

## Level 5: Titan Forge (World 5 boss level)

Reading lesson: every r sound together (the boss review). The first spiral map: the rift opens in the great forge in the middle of the caldera, and one road winds out around the forge one and a quarter times, then runs to the Rift Anchor on a ledge at the upper west edge. New tower: Plasma Cannon. New creatures: the Ashfall Titan (boss) and the Fire Elemental. Brief: `docs/BRIEF-W5-L5.md` (sections 1, 3, 4 and 10).

**Order (map first):** the map (W5-L5-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites can be banked any time before the World sitting. The style lock is already inside the map request below: paste the request as it is.

### [ ] W5-L5-A. Map: Titan Forge

- **Where used:** the battlefield of W5-L5. Claude traces the road, the forge and the tower ground on it (stage 1b), so the road must follow the layout below and the sketch `docs/W5-L5-map-sketch.png`.
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The great forge** in the middle: a huge anvil of black iron and basalt on a rock dais, with a pool of white-hot molten metal, between x 0.455 and 0.565 and y 0.40 and 0.485. No road crosses it.
  - **The rift** at (0.51, 0.51), a purple swirl opening in the front of the forge, just below it.
  - **The road** starts in the rift and winds out clockwise in a square spiral with cut corners: east to (0.58, 0.51), south to (0.58, 0.64), west to (0.44, 0.64), north to (0.44, 0.38), east to (0.66, 0.38), south to (0.66, 0.78), west to (0.36, 0.78), north to (0.36, 0.21), west along the top to (0.09, 0.21), then south to the Rift Anchor at (0.09, 0.33). Every corner is cut short, so the road turns in two small bends.
  - **The Rift Anchor** at (0.09, 0.33): a beacon fire in an iron basket on a stone cairn on a basalt ledge (the same beacon as Charger Ridge).
- **Must show:** the floor of a volcano caldera: cracked black basalt plates with glowing orange seams, ash drifts, a few lava pools well away from the road (the east third of the map, x above 0.72, and the south-west below the top run), obsidian outcrops, a few ash-coated dead trees, thin smoke, molten light from the forge. Open rough ground between the laps of the road for towers, with no painted pads.
- **Different from:** The Furnace Core (World 2: a factory with machines) and the other World 5 maps: this one is one road winding out of a giant forge, the Titan's own forge.
- **Keep clear of:** road, rift or beacon in the bottom-left corner (33% wide by 18% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w5_l5_titan_forge_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** the road starts inside the rift by the forge and winds out clockwise around it one and a quarter times; the laps never touch; the road ends at the beacon on the west ledge; nothing crosses the forge; the bottom-left corner has no road; no text.
- **Art request:**

```
Make a battle map painting for a level called Titan Forge in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Charger Ridge map (src/assets/images/map_w5_l4_charger_ridge_1797475931697.jpg). The place is the floor of a volcano caldera seen from above: cracked black basalt plates with glowing orange seams, gray ash drifts, a few lava pools far from the road, obsidian outcrops, a few ash-coated dead trees and thin smoke. In the middle stands the great forge of a giant: a huge anvil of black iron and basalt on a rock dais beside a pool of white-hot molten metal, between 0.455 and 0.565 of the width and between 0.40 and 0.485 of the height. Positions are fractions of the picture's width and height, from the top left. A purple swirling rift opens at (0.51, 0.51), at the front of the forge. The road is pale ash-gray stone with a thin darker edge, the same width as Charger Ridge's road. It starts in the rift and winds out clockwise around the forge in a square spiral with every corner cut short: east to (0.58, 0.51), south to (0.58, 0.64), west to (0.44, 0.64), north to (0.44, 0.38), east to (0.66, 0.38), south to (0.66, 0.78), west to (0.36, 0.78), north to (0.36, 0.21), west to (0.09, 0.21), then south to the beacon at (0.09, 0.33). The laps of the road never touch each other, and no road crosses the forge. At (0.09, 0.33), on a basalt ledge, stands a beacon fire: a tall bright flame in an iron basket on a stone cairn. Lava pools only in the east third of the map (right of 0.72 of the width) and below the top run of road in the south-west, never on the road. Everything else is open rough ground with no tower pads. Keep the bottom-left corner (33% of the width, 18% of the height) free of road, rift and beacon. No text, no creatures, no towers.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a volcano instead of a beach. A detailed hand-inked illustration with real texture everywhere: cracked basalt plates, ash drifts and falling ash flakes, glowing orange seams in the rock cracks, crusted lava edges, scattered pebbles and obsidian shards across the whole map. Natural, slightly muted colors except the glowing lava. Every shape is irregular and organic: rocks, pools and ledges have rough natural edges and are never neat geometric shapes (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. Not a factory or forge: no machines, pipes or buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w5_l5_titan_forge_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W5-L5-B. Plasma Cannon (tower sprite)

- **Where used:** the new tower (code id `plasma`, cost 190, long range, a big fire blast with a wide splash). Tower bar, Loadout, Level Report, Intel and the map.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a heavy short cannon with a glowing white-orange plasma chamber in rings of dark iron, the muzzle glowing.
- **Different from:** the Ember Cannon (a small fire cannon), the Rocket Launcher (rocket tubes) and the Cryo Cannon (pale blue): this one is big and heavy, with a white-hot glowing chamber.
- **Spec:** `src/assets/images/sprite_plasma_cannon_<number>.jpg`. 512 x 512, white `#FFFFFF` background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a heavy cannon with a glowing chamber; clearly not the Ember Cannon.
- **Art request:**

```
Make a game sprite of a Plasma Cannon tower for a teen fantasy tower defense game, in the same style as the Cryo Cannon sprite (src/assets/images/sprite_cryo_cannon_1797305271622.jpg). A wooden barrel base with iron bands and one small purple gem, and on top a heavy short cannon of dark iron with a glowing white-orange plasma chamber held in thick iron rings, the muzzle glowing hot. Serious fantasy style, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_plasma_cannon_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W5-L5-C. The Ashfall Titan (boss sprite)

- **Where used:** the World 5 boss (code id `ashtitan`, health 4,600 before the level's health number, armored, drawn 1.6 times a normal creature). It walks slowly up the road in the Final Wave.
- **Must show:** a giant made of black basalt and cooled lava plates, broad shoulders, glowing orange cracks all over, a smoldering ash cloud rising off its back, a huge stone hammer or a forge-anvil fist, purple rift glow in the eyes and the chest crack. Walking, facing right. As impressive as the Frostfang Wyrm and the Leviathan.
- **Different from:** the Stone Golem (our small tower) and the Obsidian Knight (a knight in black glass armor): this one is a towering stone and lava giant.
- **Spec:** `src/assets/images/sprite_ash_titan_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 90% of the square.
- **Check it:** at 64 pixels it reads as a huge lava giant, clearly a boss; menacing, not cute.
- **Art request:**

```
Make a game sprite of the Ashfall Titan, the boss of the volcano world in a teen fantasy tower defense game, in the same style as the Leviathan sprite (src/assets/images/sprite_leviathan_boss_1797142791869.jpg). A towering giant built of black basalt and cooled lava plates, with broad shoulders, glowing orange cracks all over its body, a cloud of smoldering ash rising off its back, one fist like a forge anvil, and purple glowing eyes and a purple glow in a crack in its chest. Walking, facing right. Huge, heavy and menacing, an epic boss. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_ash_titan_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W5-L5-D. Fire Elemental (creature sprite)

- **Where used:** the new creature (code id `fireelemental`, health 260, fireproof, frost hurts it twice as much). It also bursts out beside the Titan when the Titan is hurt.
- **Must show:** a walking shape made of living flame around a dark core of glowing coal, flame arms, bright yellow-orange in the middle and red at the edges, purple glow in the eyes. A beast shape on two legs, facing right.
- **Different from:** the Ember Hound (a running ash hound) and the Ash Imp (a small gray flier): this one is made of flame itself.
- **Spec:** `src/assets/images/sprite_fire_elemental_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a walking creature made of fire; menacing, not cute.
- **Art request:**

```
Make a game sprite of a Fire Elemental creature for a teen fantasy tower defense game, in the same style as the Ember Hound sprite (src/assets/images/sprite_ember_hound_1797513833295.jpg). A creature made of living flame walking on two legs around a dark core of glowing coal, with flame arms, bright yellow-orange in the middle and deep red at the edges, and purple glowing eyes. Facing right. Fierce, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_fire_elemental_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- The Plasma Cannon's shot: a white-orange ball with a short trail that bursts in a wide orange ring.
- The Titan's Eruption: a ground slam (a short shake of the Titan and a ring of sparks), then two Fire Elementals climb out beside it.
- The Fire Elemental: a faint flicker; a "NO HARM" puff when fire hits it (the same puff fireproof creatures already use).

---

## Later World 5 levels (added at each level's brief)

From the locked Power Plan (`docs/POWER-PLAN.md`, `docs/ARSENAL.md`). Names may change in the briefs.

| Level | Tower | Creatures |
|---|---|---|
| W5-L2 Lava Steps | Rocket Launcher | Lava Drake, Spark Mite |
| W5-L3 Obsidian Hall | Prism Tower | Obsidian Knight, Smoke Shade |
| W5-L4 Charger Ridge | Shock Trap | Rock Charger, Ember Hound |
| W5-L5 Titan Forge (boss) | Plasma Cannon | The Ashfall Titan, Fire Elemental (written above, Dec 17) |
