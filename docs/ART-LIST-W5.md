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

## Later World 5 levels (added at each level's brief)

From the locked Power Plan (`docs/POWER-PLAN.md`, `docs/ARSENAL.md`). Names may change in the briefs.

| Level | Tower | Creatures |
|---|---|---|
| W5-L2 Lava Steps | Rocket Launcher | Lava Drake, Cinder Swarm |
| W5-L3 Obsidian Hall | Prism Tower | Obsidian Knight, Smoke Phantom |
| W5-L4 Charger Ridge | Shock Trap | Rock Charger, Ember Hound |
| W5 boss Titan Forge | Plasma Cannon | The Ashfall Titan, Fire Elemental |
