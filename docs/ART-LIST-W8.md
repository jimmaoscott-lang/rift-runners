# World 8 Art List (the art bank)

Written December 25, 2026 (Claude, Opus), with the W8-L1 brief ([docs/BRIEF-W8-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md)). Checked against Studio 41341d5 (`src/assets/images/`). Level 1 (Rift Edge) is here. Later World 8 levels are added at their own brief.

The how-to and the banking rules are the same as Worlds 5 to 7.

## How to use this list (Mr. Scott)

1. Open AI Studio. Paste the **Banking rules** below once at the start of the sitting.
2. Paste one piece's **Art request**. Check the result against **Check it**. Shrink it to a thumbnail: if you cannot tell what it is at about 64 pixels high, ask for a redo and say what to fix.
3. Make sure the file is saved under `src/assets/images/` with the name pattern shown. AI Studio adds its own number; that is fine.
4. Sync after the sitting. All four W8-L1 pieces together are under 0.7 MB and 4 files.
5. Tell Claude which are done. Banked art changes nothing for students until the World prompts wire it in.

**Order for W8-L1 (map first):** the map (W8-L1-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W8-L1-B to D) can be banked any time before the World sitting.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give.
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

## The World 8 look (The Rift Core)

The place where every rift begins. The ground is a shelf of dark basalt that has broken loose and hangs over the open rift. Glowing crystal spires grow where trees would. Past the edge there is only deep violet and red, like a sunset seen from above. It must look like nothing before it: no vault stone, no water, no bronze, no torches.

- **Map:** the same 2.5D top-down hand-inked style as every world. Dark grey and brown basalt, cracked into rough plates, with dull red heat deep in a few thin cracks and small clusters of violet and pale blue crystal. The open rift past the edge is deep violet and dark red mist. Roads are paler, dusty, worn stone, the same width as World 7's roads, and must stand out clearly from the dark ground. The camp lamp glows amber.
- **Keep the ground readable.** World 8 is the darkest world, so the tower ground is a middle grey brown, never black. Towers and creatures have dark outlines and must show up on it.
- **Creatures:** things from inside the rift: dark outline, black and deep violet bodies with one pale glow (blue white), so they differ from World 7's stone, bronze and sand.
- **Towers:** the usual barrel base with iron bands and one purple rift gem, with a main part on top in its own color. World 8 towers look like captured starlight: white, pale gold and dark steel.
- **Effects are drawn by code** (written with the World prompt). No flashes anywhere.

## World 8 style lock for maps

Claude writes this block into every World 8 map request, so there is nothing to paste:

```
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a shelf of dark volcanic rock hanging over a glowing violet rift instead of a beach. A detailed hand-inked illustration with real texture everywhere: rough plates of grey brown basalt with chipped edges, thin cracks with dull red heat deep inside a few of them, small clusters of violet and pale blue crystal, loose stones and ash. Natural, slightly muted colors: grey brown rock, dusty pale roads, deep violet and dark red mist in the rift. The rock is a middle grey brown, never black, so that game pieces show up on it. Every edge of the rock is irregular (broken plates, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no neon, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
```

---

## Level 1: Rift Edge

Reading lesson: the Latin prefixes con- and com-, in- and im-, ex- and sub-, inter- and trans-, and reading short phrases. The map: the edge of the last world. Two rifts. Two roads run side by side, one outside and one inside, with a glowing crack between them, all the way to the camp. New tower: Photon Cannon, whose wide blast can reach both roads. New creatures: Rift Wraith and Void Hulk. Brief: [docs/BRIEF-W8-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md) (sections 1, 3, 4 and 11).

### [x] W8-L1-A. Map: Rift Edge (painted and synced Dec 25, Studio e877b5f; traced, no redo)

- **Where used:** the battlefield of W8-L1. Claude traces the two roads, the crack and the tower ground on it (stage 1b), so the road shapes must follow the layout below and the sketch [docs/W8-L1-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L1-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift, tan = the two roads, thin violet line = the crack).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The open rift** along the top edge, from the top down to 0.09 high: the rock ends in a broken edge and violet and dark red mist shows below. **It also fills the bottom-left corner**, from the left edge to 0.34 wide and from 0.80 high to the bottom.
  - **The north rift** glows purple at the rock's edge at (0.24, 0.09). **The west rift** glows purple at the left edge at (0.03, 0.34).
  - **Outside road:** from the north rift south to (0.24, 0.26), east to (0.58, 0.26), south to (0.58, 0.52), east to (0.80, 0.52), south to (0.80, 0.86), west to (0.60, 0.86), then a short curve to the camp at (0.52, 0.82).
  - **Inside road:** from the west rift east to (0.54, 0.34), south to (0.54, 0.60), east to (0.76, 0.60), south to (0.76, 0.78), west to (0.60, 0.78), then a short curve to the same camp at (0.52, 0.82).
  - **The crack** runs between the two roads the whole way they are side by side, from (0.24, 0.30) to (0.60, 0.82): a narrow split in the rock with a soft violet glow, never wider than half a road. The two roads never touch until the camp.
  - **Open rock** everywhere else, for towers. The most important ground is the pocket inside the last bend, from 0.61 to 0.72 wide and from 0.65 to 0.73 high.
  - **The Rift Anchor** at (0.52, 0.82): the explorers' camp beacon, a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates on its south side.
- **Must show:** cracked basalt plates, a few crystal clusters near the picture's edges, the broken edge of the shelf. Keep the rock open for towers (no painted pads, no crystals in the middle of open ground, and none close to a road).
- **Keep clear of:** road, rift or camp in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is open rift in this layout.
- **Spec:** `src/assets/images/map_w8_l1_rift_edge_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two separate roads, side by side, with a violet crack between them; three bends each; they meet only at the lamp; the roads are clearly paler than the rock; the rock is not black; no text.
- **Art request:**

```
Make a battle map painting for a level called Rift Edge in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg), but the place is a shelf of dark volcanic rock that hangs over a huge glowing rift. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.09 of the height, the rock ends in a rough broken edge and below it there is only deep violet and dark red mist, the open rift. The same open rift fills the bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge, with a rough broken rock edge. No road, rift swirl or beacon in that corner. There are two purple swirling rift openings: the north one on the rock's edge at (0.24, 0.09), and the west one at the left edge of the picture at (0.03, 0.34). Two separate roads of paler, dusty, worn stone, each the same width as Saltglass Shore's road, run side by side like the two lanes of one highway. The outside road starts at the north rift and runs south to (0.24, 0.26), east to (0.58, 0.26), south to (0.58, 0.52), east to (0.80, 0.52), south to (0.80, 0.86), west to (0.60, 0.86), then curves up to the camp at (0.52, 0.82). The inside road starts at the west rift and runs east to (0.54, 0.34), south to (0.54, 0.60), east to (0.76, 0.60), south to (0.76, 0.78), west to (0.60, 0.78), then curves down to the same camp at (0.52, 0.82). Between the two roads, all the way along where they run side by side, a narrow crack splits the rock and glows softly violet. The crack is never wider than half a road. The two roads never touch, cross or join until they reach the camp. The camp at (0.52, 0.82) is a short metal beacon post with a glass lamp that glows amber, on a round stone base, with two supply crates on its south side. Everywhere else is open, dry volcanic rock: keep it clear, with only a few small clusters of violet and pale blue crystal near the picture's edges, none in the middle of open ground and none close to a road. No text, no labels, no arrows, no grid, no towers, no creatures.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a shelf of dark volcanic rock hanging over a glowing violet rift instead of a beach. A detailed hand-inked illustration with real texture everywhere: rough plates of grey brown basalt with chipped edges, thin cracks with dull red heat deep inside a few of them, small clusters of violet and pale blue crystal, loose stones and ash. Natural, slightly muted colors: grey brown rock, dusty pale roads, deep violet and dark red mist in the rift. The rock is a middle grey brown, never black, so that game pieces show up on it. Every edge of the rock is irregular (broken plates, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no neon, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w8_l1_rift_edge_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] (Done Dec 25, Studio 02faa1d) W8-L1-B. Photon Cannon (tower sprite)

- **Where used:** the new tower (code id `photon`, cost 260). Tower bar, Loadout, Level Report, Intel and the map. Called "the light cannon" on the cards.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a short, very wide cannon of dark steel with a big round mouth, and inside the mouth a ball of white gold light. Three pale gold rings around the barrel.
- **Different from:** the Laser Turret and the Ion Beam (long and thin), the Prism Tower (a glass prism), the Ember Cannon (orange, iron): this one is short and wide with a round white gold light in its mouth.
- **Spec:** `src/assets/images/sprite_photon_cannon_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, turned a little to the right. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a short, wide cannon with a round pale light; closed dark outline; the light does not melt into the white background (there is a dark rim around it).
- **Art request:**

```
Make a game sprite of a Photon Cannon defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem. On top, a short, very wide cannon of dark steel with a big round mouth and a thick dark rim. Inside the mouth sits a round ball of white and pale gold light. Three pale gold rings go around the cannon's body. No long barrel, no glass prism, no orange fire. Front view, turned a little to the right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_photon_cannon_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] (Done Dec 25, Studio 02faa1d) W8-L1-C. Rift Wraith (creature sprite)

- **Where used:** the new fast ground creature (code id `riftwraith`, health 420). Shots and blasts pass through it, the Sand Wraith rule with a new face.
- **Must show:** a tall, thin figure made of black and deep violet mist, long torn edges trailing behind it, two pale blue white eyes, and one thin jagged line of pale blue light down its chest like a small open rift. Drifting to the right, leaning forward.
- **Different from:** the Sand Wraith (gold sand), the Shadow Twin (a double shape), the Glyph Wisp (a small ball): this one is dark, tall and thin with a line of light down the middle.
- **Spec:** `src/assets/images/sprite_rift_wraith_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a dark, thin shape with a pale line down its middle; nobody would mix it up with the Sand Wraith; no skull, no bones, nothing grim.
- **Art request:**

```
Make a game sprite of a Rift Wraith creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A tall, thin figure made of black and deep violet mist with long torn edges trailing behind it, two pale blue white glowing eyes, and one thin jagged line of pale blue light down its chest like a small open rift. It drifts to the right and leans forward, seen from the side and a little above. Eerie and fast, not cute. No skull, no bones, no blood, no weapon, no sand. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rift_wraith_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] (Done Dec 25, Studio 02faa1d) W8-L1-D. Void Hulk (creature sprite)

- **Where used:** the new heavy ground creature (code id `voidhulk`, health 1,500, very slow, drawn 1.35 times a normal creature). It is the biggest regular creature in the game.
- **Must show:** a huge, hunched beast that walks on four thick legs, covered in overlapping plates of black rock from head to foot, with deep violet light in the gaps between the plates, a low wide head like a ram, and two small pale blue white eyes. Walking right, seen from the side and a little above.
- **Different from:** the Vault Guardian (a pale standing statue), the Rune Golem (carved runes), the Riot Mech (a machine): this one is a black, plated beast on four legs.
- **Spec:** `src/assets/images/sprite_void_hulk_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 90% of the square.
- **Check it:** at 64 pixels you see a very heavy, plated four-legged beast; clearly not a statue or a machine; not cute.
- **Art request:**

```
Make a game sprite of a Void Hulk creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A huge, hunched beast that walks on four thick legs, covered from head to foot in overlapping plates of black volcanic rock, with deep violet light glowing in the gaps between the plates, a low wide head built like a ram, and two small pale blue white glowing eyes. Walking slowly to the right, seen from the side and a little above. Enormous and heavy, not cute: no smile, no cartoon eyes. No rider, no weapon, no carved runes, no machine parts. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_void_hulk_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Photon Cannon: a slow ball of pale gold light, then a soft ring that opens to the size of the blast and fades over about half a second. No flash, no white screen, no shake. Calm motion: a plain thin ring.
- Rift Wraith: the Sand Wraith's drawing rules (see-through until it is solid) in violet.
- Void Hulk: a soft puff of dust at each step. Calm motion: none.
- The crack: painted, with no animation.

---

## Level 2: Null Field

Added December 26, 2026 (Claude), with the W8-L2 brief ([docs/BRIEF-W8-L2.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L2.md), sections 1, 3, 4 and 11). Checked against Studio 7c82bbf (`src/assets/images/`): none of the four pieces exists yet.

The map: a flat field of rock deeper inside the Rift Core, with one rift and one long road. The road crosses over itself once in the middle of the field and makes a closed loop below the crossing, so every creature walks through the crossing twice. A pool of still black "null glass" lies above the crossing. New tower: Photon Spire, whose light jumps from creature to creature. New creatures: Null Swarm and Mirror Knight.

**Order for W8-L2 (map first):** the map (W8-L2-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W8-L2-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W8-L2-A. Map: Null Field (painted and synced Dec 26, Studio 19af795; traced, no redo)

- **Where used:** the battlefield of W8-L2. Claude traces the road, the null glass and the tower ground on it (stage 1b), so the road shape must follow the layout below and the sketch [docs/W8-L2-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift, black with a pale edge = the null glass, tan = the road, small arrows = the way creatures walk).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The open rift** along the top edge, from the top down to 0.09 high: the rock ends in a broken edge and violet and dark red mist shows below. **It also fills the bottom-left corner**, from the left edge to 0.34 wide and from 0.80 high to the bottom.
  - **The rift** (one only) glows purple at the rock's edge at (0.30, 0.09).
  - **The road, one piece, in this order:** from the rift south to (0.30, 0.26). Then a long slanted run down and to the right to (0.64, 0.56). South to (0.64, 0.68). West along the south road to (0.30, 0.68). North to (0.30, 0.56). Then a second long slanted run up and to the right to (0.64, 0.26). East to (0.76, 0.26). Then down and to the right to the camp at (0.82, 0.48).
  - **The crossing** at (0.47, 0.41): the two slanted runs cross here like the two strokes of an X. It is a flat crossing on the ground. No bridge, no tunnel, no steps: the game draws creatures on top of the picture, so one road cannot pass under the other.
  - **The null glass:** a pool of smooth, still black glass in the wedge of rock above the crossing. Its top edge runs along the open rift from 0.40 to 0.54 wide, and it narrows to a point at (0.47, 0.29). A thin pale blue white line runs around its edge. It stays clear of both slanted runs by at least one road width.
  - **Open rock** everywhere else, for towers. The most important ground is inside the loop, the three-sided patch below the crossing: from 0.38 to 0.56 wide and from 0.47 to 0.63 high. Next most important: the rock between the two arms of the X on its west side, around (0.34, 0.41), and on its east side, around (0.60, 0.41).
  - **The Rift Anchor** at (0.82, 0.48): the explorers' camp beacon, a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates on its north-east side. Keep the rock at (0.88, 0.56) open: the Warden stands there.
- **Must show:** cracked basalt plates, a few crystal clusters near the picture's edges, the broken edge of the shelf, the black glass pool. Keep the rock open for towers (no painted pads, no crystals in the middle of open ground, none inside the loop and none close to the road).
- **Keep clear of:** road, rift or camp in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is open rift in this layout.
- **Spec:** `src/assets/images/map_w8_l2_null_field_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** one rift and one road; the road crosses itself once, in the middle, as a flat X; a closed three-sided loop below the crossing; the loop's inside is plain open rock; a black glass pool above the crossing that touches no road; the road is clearly paler than the rock; the rock is not black; no bridge; no text.
- **Art request:**

```
Make a battle map painting for a level called Null Field in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same place and colors as the Rift Edge map (the newest src/assets/images/map_w8_l1_rift_edge_ file): a shelf of dark volcanic rock that hangs over a huge glowing rift. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.09 of the height, the rock ends in a rough broken edge and below it there is only deep violet and dark red mist, the open rift. The same open rift fills the bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge, with a rough broken rock edge. No road, rift swirl or beacon in that corner. There is one purple swirling rift opening, on the rock's edge at (0.30, 0.09). There is one road of paler, dusty, worn stone, the same width as Saltglass Shore's road. It is one unbroken road and it crosses over itself once. Follow these points in order. It starts at the rift and runs south to (0.30, 0.26). It turns and runs in a long straight slanted line down and to the right to (0.64, 0.56). It runs south to (0.64, 0.68). It runs west in a straight line to (0.30, 0.68). It runs north to (0.30, 0.56). It turns and runs in a second long straight slanted line up and to the right to (0.64, 0.26). It runs east to (0.76, 0.26). It runs down and to the right to the camp at (0.82, 0.48), where it ends. The two slanted lines cross each other at (0.47, 0.41), in the middle of the field, like the two strokes of a letter X. The crossing is flat on the ground, with both roads at the same height: no bridge, no tunnel, no ramp, no steps. Below the crossing the road makes one closed three-sided loop, and the rock inside the loop is plain, open and empty. Above the crossing, in the wedge of rock between the two upper arms of the X, lies a pool of smooth, still, black glass. Its top edge runs along the open rift from 0.40 to 0.54 of the width, and it narrows to a point at (0.47, 0.29). A thin pale blue white line runs around the pool's edge. The pool does not touch the road and stays at least one road width away from it. The camp at (0.82, 0.48) is a short metal beacon post with a glass lamp that glows amber, on a round stone base, with two supply crates on its north-east side. Keep the rock at (0.88, 0.56) open and empty. Everywhere else is open, dry volcanic rock: keep it clear, with only a few small clusters of violet and pale blue crystal near the picture's edges, none in the middle of open ground, none inside the loop and none close to the road. No text, no labels, no arrows, no grid, no towers, no creatures.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a shelf of dark volcanic rock hanging over a glowing violet rift instead of a beach. A detailed hand-inked illustration with real texture everywhere: rough plates of grey brown basalt with chipped edges, thin cracks with dull red heat deep inside a few of them, small clusters of violet and pale blue crystal, loose stones and ash. Natural, slightly muted colors: grey brown rock, dusty pale roads, deep violet and dark red mist in the rift. The rock is a middle grey brown, never black, so that game pieces show up on it. Every edge of the rock is irregular (broken plates, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no neon, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w8_l2_null_field_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W8-L2-B. Photon Spire (tower sprite)

- **Where used:** the new tower (code id `photonspire`, cost 270). Tower bar, Loadout, Level Report, Intel and the map.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a tall, thin spire of dark steel that ends in three pale gold prongs, and held between the prongs a small star of white gold light with a dark rim. Two thin pale gold rings around the spire.
- **Different from:** the Tesla Spire (a copper coil with blue sparks), the Prism Tower (a glass prism), the Photon Cannon (short and wide with a round mouth), the Ion Beam (a long barrel): this one is tall and thin with a star of light held at its tip.
- **Spec:** `src/assets/images/sprite_photon_spire_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, turned a little to the right. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tall thin tower with a pale star at its tip; nobody would mix it up with the Tesla Spire or the Photon Cannon; closed dark outline; the star does not melt into the white background (there is a dark rim around it).
- **Art request:**

```
Make a game sprite of a Photon Spire defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem. On top, a tall, thin spire of dark steel that ends in three pale gold prongs. Between the prongs, at the very tip, sits a small star of white and pale gold light with a thin dark rim around it. Two thin pale gold rings go around the spire. No copper coil, no blue sparks, no glass prism, no cannon mouth, no barrel pointing sideways. Front view, turned a little to the right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_photon_spire_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L2-C. Null Swarm (creature sprite)

- **Where used:** the new fast ground creature (code id `nullswarm`, health 120, drawn at normal size). It comes in big groups. A zap does nothing to it.
- **Must show:** one tight cloud of many small, sharp shards and motes, black and deep violet, flying close together in the shape of an arrowhead that points right, with one pale blue white glow at the heart of the cloud that shows between the shards. No body, no face, no wings, no legs.
- **Different from:** the Tomb Swarm (a bronze green scarab beetle), the Glyph Wisp (one small glowing ball), the Rift Wraith (one tall thin figure): this one is a dark cloud of sharp pieces with a pale light inside.
- **Spec:** `src/assets/images/sprite_null_swarm_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 80% of the square.
- **Check it:** at 64 pixels you see one dark, pointed cloud with a pale light in the middle (a single shape, not scattered dots); it is clearly not a group of insects; no eyes, no skull, no bones, nothing grim.
- **Art request:**

```
Make a game sprite of a Null Swarm creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. One tight cloud of many small, sharp shards and motes of black and deep violet glass, flying close together in the shape of an arrowhead that points to the right, seen from the side and a little above. At the heart of the cloud there is one pale blue white glow that shows through the gaps between the shards. The shards are packed so closely that the cloud reads as a single dark shape with a ragged edge. Cold and fast, not cute. No body, no face, no eyes, no wings, no legs, no insects, no skull, no bones. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, dark outline around the whole cloud. Save as src/assets/images/sprite_null_swarm_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L2-D. Mirror Knight (creature sprite)

- **Where used:** the new heavy ground creature (code id `mirrorknight`, health 700, slow, drawn 1.2 times a normal creature). Beams of light do nothing to it, and its shield cuts most other hits in half.
- **Must show:** a tall, broad figure in a full suit of polished mirrored plates over black and deep violet, each plate with a hard bright edge and a streak of reflected violet sky, a closed helmet with one thin slit that glows pale blue white, and a tall mirrored shield held in front on its right side (the side it walks toward). No sword. Walking right, seen from the side and a little above.
- **Different from:** the Obsidian Knight (rough black glass, World 5), the Vault Guardian (a pale stone statue), the Void Hulk (a four-legged beast): this one stands upright and its plates shine like mirrors.
- **Spec:** `src/assets/images/sprite_mirror_knight_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 88% of the square.
- **Check it:** at 64 pixels you see an upright armored figure with a big shield and bright streaks on its plates, so "mirror" comes to mind before "stone" or "glass"; one pale glow only (the slit in the helmet); the mirrored plates do not melt into the white background (each has a dark outline); no skull, no bones; not cute.
- **Art request:**

```
Make a game sprite of a Mirror Knight creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A tall, broad figure that stands upright in a full suit of polished mirrored plates over black and deep violet. Each plate has a hard bright edge and a streak of reflected violet sky across it, so the plates read as mirrors. A closed helmet with one thin slit that glows pale blue white. It holds a tall mirrored shield in front of it and carries no sword. Walking slowly to the right, seen from the side and a little above. Cold and proud, not cute: no smile, no cartoon eyes, no face. No skull, no bones, no cape, no rough black glass, no stone, no machine parts. Every plate has a dark ink outline, so no part of the figure fades into the background. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_mirror_knight_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Photon Spire: a thin line of pale gold light from the star to the first creature, then on to the next ones, each line fading over about a quarter of a second. No flash, no white screen, no shake. Calm motion: plain thin lines with no fade.
- Null Swarm: a zap that reaches it shows the game's "no effect" mark, the one the Jelly Drifter already has. The shards drift a little inside the cloud. Calm motion: a still cloud.
- Mirror Knight: the Obsidian Knight's shield shimmer when its shield cuts a hit. Calm motion: none.
- The null glass: painted, with no animation.
