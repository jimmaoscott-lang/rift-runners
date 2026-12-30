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

---

## Level 3: Hydra Pools

Added December 27, 2026 (Claude), with the W8-L3 brief ([docs/BRIEF-W8-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md), sections 1, 3, 4 and 11). Checked against Studio 7abc826 (`src/assets/images/`): none of the four pieces exists yet.

The map: the same shelf of rock, deeper in, with a long pool of rift water in the middle. One rift and one road. The road runs three quarters of the way round the pool, hooks round in one bend and comes down to the camp. No tower can stand in the water. New tower: Starfall Array, which rains bolts of light from very far away. New creatures: Rift Hydra and Shade Lord.

**Order for W8-L3 (map first):** the map (W8-L3-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W8-L3-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W8-L3-A. Map: Hydra Pools (painted and synced Dec 27, Studio 7ba812d; traced, no redo)

- **Where used:** the battlefield of W8-L3. Claude traces the road, the pool and the tower ground on it (stage 1b), so the road shape must follow the layout below and the sketch [docs/W8-L3-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift, deep teal = the pool, tan = the road, small arrows = the way creatures walk).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The open rift** along the top edge, from the top down to 0.09 high: the rock ends in a broken edge and violet and dark red mist shows below.
  - **The rift** (one only) glows purple at the rock's edge at (0.36, 0.09).
  - **The pool:** one long oval of still, dark teal rift water with a faint violet glow, centre (0.45, 0.50). It reaches from 0.20 to 0.70 wide and from 0.38 to 0.62 high.
  - **The road, one piece, in this order:** from the rift south to the pool's north-west shore at (0.35, 0.34). West along the shore to the west bend at (0.17, 0.50). Back east along the south shore through (0.47, 0.67). Round the pool's east end at (0.73, 0.48) and up to (0.69, 0.35). One round bend over the top, from (0.72, 0.295) to (0.79, 0.295). Then south down the outside through (0.83, 0.56) to the camp at (0.79, 0.73).
  - **The road hugs the water.** From the north-west shore round to the east end, the pool's edge touches the road's inner edge the whole way. No strip of rock between the road and the water.
  - **The north shore** (from 0.38 to 0.66 wide, 0.20 to 0.37 high) is plain open rock with no road. It matters: only the new tower can reach across the water from there.
  - **Open rock** everywhere else, for towers. The most important ground is the strip between the pool's east end and the last run of road, around (0.78, 0.49), and the rock south-east of the pool around (0.71, 0.62).
  - **The Rift Anchor** at (0.79, 0.73): the explorers' camp beacon, the same as on Null Field (a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates). Keep the rock at (0.88, 0.83) open: the Warden stands there.
- **Must show:** cracked basalt plates, a broken wet rim of rock round the pool, a few crystal clusters near the picture's edges. Keep the rock open for towers (no painted pads, no crystals in the middle of open ground or close to the road).
- **Keep clear of:** road, rift, pool or camp in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is plain rock in this layout.
- **Spec:** `src/assets/images/map_w8_l3_hydra_pools_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** one rift and one road; one long pool in the middle; the road touches the water from the north-west shore round the west, south and east sides; the north shore has no road; one round bend at the top right, then the road comes down to the lamp; the road never crosses itself; the road is clearly paler than the rock and the water clearly darker; the rock is not black; no bridge, no island, no text.
- **Art request:**

```
Make a battle map painting for a level called Hydra Pools in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same place and colors as the Null Field map (the newest src/assets/images/map_w8_l2_null_field_ file): a shelf of dark volcanic rock that hangs over a huge glowing rift. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.09 of the height, the rock ends in a rough broken edge and below it there is only deep violet and dark red mist, the open rift. There is one purple swirling rift at the rock's edge at (0.36, 0.09). In the middle of the picture lies one long oval pool of still, dark teal water with a faint violet glow under the surface, centre (0.45, 0.50), reaching from 0.20 to 0.70 of the width and from 0.38 to 0.62 of the height, with a broken wet rim of rock. One dusty pale road, about 0.03 of the width across, runs in a single line: from the rift straight south to the pool's north-west shore at (0.35, 0.34); then west along the water's edge to a bend at (0.17, 0.50); then back east along the south edge of the water through (0.47, 0.67); then round the east end of the pool at (0.73, 0.48) and up to (0.69, 0.35); then one round bend over the top from (0.72, 0.295) to (0.79, 0.295); then south through (0.83, 0.56) to a camp beacon at (0.79, 0.73). From the north-west shore round the west, south and east sides the road's inner edge touches the water the whole way, with no strip of rock between road and water. The road never crosses itself. The rock north of the pool, from 0.38 to 0.66 of the width and 0.20 to 0.37 of the height, is plain open rock with no road. At (0.79, 0.73) stands the camp beacon: a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. Keep the rock at (0.88, 0.83) open and empty. All other ground is open cracked basalt for towers: no painted pads, no crystals in the middle of open ground or near the road. Keep the bottom-left corner (0.34 of the width by 0.20 of the height) plain rock with no road, water, rift or beacon. No bridge, no island in the pool, no creatures, no towers, no text.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a shelf of dark volcanic rock hanging over a glowing violet rift instead of a beach. A detailed hand-inked illustration with real texture everywhere: rough plates of grey brown basalt with chipped edges, thin cracks with dull red heat deep inside a few of them, small clusters of violet and pale blue crystal, loose stones and ash. Natural, slightly muted colors: grey brown rock, dusty pale roads, deep violet and dark red mist in the rift. The rock is a middle grey brown, never black, so that game pieces show up on it. Every edge of the rock is irregular (broken plates, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no neon, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w8_l3_hydra_pools_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W8-L3-B. Starfall Array (tower sprite)

- **Where used:** the new tower (code id `starfall`, cost 290). Tower bar, Loadout, Level Report, Intel and the map.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a low, wide crown of five short dark steel prongs that lean outward like an open hand and point at the sky, each tipped with a small pale gold point of light with a dark rim; above the crown, three short pale gold streaks pointing straight down, like falling stars.
- **Different from:** the Radar Tower (a brass dish on a stand), the Photon Spire (tall and thin with one star at its tip), the Photon Cannon (short and wide with a round mouth): this one is low and wide, a crown of five points open to the sky. No dish.
- **Spec:** `src/assets/images/sprite_starfall_array_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, turned a little to the right. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a low wide crown of points aimed up with small streaks above it; nobody would mix it up with the Radar Tower or the Photon Spire; closed dark outline; the pale points do not melt into the white background.
- **Art request:**

```
Make a game sprite of a Starfall Array defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg) and the Photon Spire sprite (the newest src/assets/images/sprite_photon_spire_ file). A wooden barrel base with iron bands and one small purple gem. On top, a low, wide crown of five short prongs of dark steel that lean outward like an open hand and point up at the sky. Each prong ends in a small point of pale gold light with a thin dark rim around it. Above the crown, three short streaks of pale gold light point straight down, like falling stars, each with a thin dark outline. No dish, no tall spire, no cannon mouth, no barrel pointing sideways, no copper coil. Front view, turned a little to the right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_starfall_array_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W8-L3-C. Rift Hydra (creature sprite)

- **Where used:** the new big ground creature (code id `rifthydra`, health 900, slow, drawn 1.2 times a normal creature). When it falls, three Null Swarm come out of it.
- **Must show:** one heavy serpent body on four short legs with three long necks and three narrow heads, in dark violet and black scales. Thin seams of pale blue white light run down the body between the necks, where it will come apart (the same pale light as the heart of the Null Swarm). Walking right, seen from the side and a little above.
- **Different from:** the Void Hulk (a four-legged beast with one head), the Leviathan and other sea creatures (blue green, wet): this one has three necks and the pale seams.
- **Spec:** `src/assets/images/sprite_rift_hydra_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 88% of the square.
- **Check it:** at 64 pixels you can count three heads; the pale seams show; closed mouths or small plain teeth only; no blood, no skull, no bones; not cute.
- **Art request:**

```
Make a game sprite of a Rift Hydra creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. One heavy serpent body on four short strong legs, with three long necks and three narrow heads, covered in dark violet and black scales. Thin seams of pale blue white light run down the body between the necks, as if the beast could come apart along them. The three heads look ahead with narrow pale eyes and closed mouths. Walking slowly to the right, seen from the side and a little above. Cold and heavy, not cute: no smile, no cartoon eyes. No blood, no skull, no bones, no wings, no fire, no water. Every scale plate has a dark ink outline, so no part fades into the background. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rift_hydra_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W8-L3-D. Shade Lord (creature sprite)

- **Where used:** the new hidden ground creature (code id `shadelord`, health 600, fairly quick, drawn 1.2 times a normal creature). It cannot be aimed at until a Radar Tower or Sentinel Lens shows it, and its shield cuts plain shots in half.
- **Must show:** a tall, upright figure in dull black violet plate armor (matte, no shine), a closed helmet with a crest of three tall shards and one thin slit that glows pale violet, a long ragged cape of shadow behind it, and a round dark shield with a thin pale violet rim held in front on its right side. No weapon. Striding right, seen from the side and a little above.
- **Different from:** the Smoke Shade (a hooded figure of grey smoke with orange eyes, no armor), the Mirror Knight (mirror bright plates, a tall shield, no cape), the Rift Wraith (thin and see-through): this one is armored, dull and dark, with a crest, a cape and a round shield.
- **Spec:** `src/assets/images/sprite_shade_lord_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 88% of the square.
- **Check it:** at 64 pixels you see an upright dark figure with a crest, a cape and a round shield; it is clearly not the Smoke Shade and not the Mirror Knight; one glow only (the helmet slit) plus the shield's thin rim; no hood, no skull, no bones; not cute.
- **Art request:**

```
Make a game sprite of a Shade Lord creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A tall figure that stands upright in dull, matte plate armor of black and deep violet with no shine. A closed helmet with a crest of three tall sharp shards and one thin slit that glows pale violet. A long ragged cape of dark shadow trails behind it. It holds a round dark shield with a thin pale violet rim in front of it and carries no weapon. Striding to the right, seen from the side and a little above. Cold and proud, not cute: no smile, no cartoon eyes, no face. No hood, no smoke body, no orange eyes, no mirror plates, no skull, no bones. Every plate has a dark ink outline, so no part of the figure fades into the background. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_shade_lord_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Starfall Array: thin pale gold streaks with a dark edge fall from above onto the patch of road, then a soft ring opens where they land and fades over about half a second. No flash, no white screen, no shake. Calm motion: the ring only.
- Rift Hydra: when it falls it fades in place and the three Null Swarm appear where it stood. No burst. Calm motion: the same.
- Shade Lord: the drawing rules the game already has for hidden creatures (faint until shown), and the Obsidian Knight's shield shimmer when its shield cuts a hit. Calm motion: no shimmer.

## Level 4: Blackout Hollow

Added December 27, 2026 (Claude), with the W8-L4 brief ([docs/BRIEF-W8-L4.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md), sections 1, 3, 4 and 11). Checked against Studio 9f75816 (`src/assets/images/`): none of the four pieces exists yet.

The map: the same shelf of rock, deeper in, where the ground has sunk into a hollow. One rift and one road. The road comes down through a gap in the slope and winds across the floor in an S to the camp, which stands inside the hollow. Towers stand on the floor or up on the rim; nothing stands on the steep slope between. New tower: Nova Bomb, one slow, very wide blast. New creatures: Gloom Moth and Prism Drake. (Mr. Scott renamed the level and the creature on Dec 27; they were Leech Hollow and the Rift Leech.)

**Order for W8-L4 (map first):** the map (W8-L4-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W8-L4-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W8-L4-A. Map: Blackout Hollow (painted and synced Dec 27, Studio d9b1085; traced, no redo)

- **Where used:** the battlefield of W8-L4. Claude traces the road, the floor, the slope and the rim on it (stage 1b), so the shapes must follow the layout below and the sketch [docs/W8-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L4-map-sketch.png) (light brown = the floor, dark red brown = the slope, grey = the rim, tan = the road, dark violet = the open rift, small arrows = the way creatures walk).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The open rift** along the top edge, from the top down to 0.09 high: the rock ends in a broken edge and violet and dark red mist shows below.
  - **The rift** (one only) glows purple at the rock's edge at (0.56, 0.09).
  - **The road, one piece, in this order:** from the rift straight south to (0.56, 0.19). One round bend to the east. East along 0.256 high to (0.775, 0.256). The east hairpin: round through (0.83, 0.35). Back west along 0.444 high, right across the picture, to (0.24, 0.444). The west hairpin: round through (0.18, 0.54). Then east along 0.633 high to the camp at (0.475, 0.633).
  - **The floor of the hollow:** the low, flat ground the road lies on. It reaches about 0.04 of the width past the road on every side and fills the two pockets between the road's legs: the east pocket around (0.70, 0.36) and the west pocket around (0.31, 0.53). It also makes a small yard round the camp, down to about 0.76 high.
  - **The slope:** one band of steep, broken rock, about 0.065 of the width across, that runs all the way round the floor like the wall of a bowl. It also fills the wedge between the first leg and the long middle road (around 0.35 wide, 0.33 high) and the wedge between the long middle road and the last leg (around 0.70 wide, 0.55 high). It is open in one place only: at the top, where the road comes down from the rift, from 0.53 to 0.60 wide.
  - **The rim:** all the rock outside the slope. It is higher than the floor. The most important rim ground is north-west of the hollow around (0.45, 0.27) and (0.30, 0.20), south-east around (0.74, 0.62), and west of the west hairpin around (0.09, 0.51).
  - **The Rift Anchor** at (0.475, 0.633), on the floor: the explorers' camp beacon, the same as on Hydra Pools (a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates). Keep the floor at (0.53, 0.66) open: the Warden stands there.
- **Must show:** three kinds of ground that look different at a glance. The floor is paler and dustier than the rim. The slope is darker, steep and rough, with scree and broken ledges, and clearly no place to stand. The rim is the usual cracked basalt. Keep the floor and the rim open for towers (no painted pads, no crystals in the middle of open ground or close to the road).
- **Keep clear of:** road, rift, floor, slope or camp in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is plain rim rock in this layout.
- **Spec:** `src/assets/images/map_w8_l4_blackout_hollow_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** one rift and one road; the road makes an S with one hairpin on the east and one on the west; the long middle road runs right across; the camp is at the end of the bottom leg, inside the hollow; a dark steep band runs all round the floor and is open only where the road comes in at the top; the floor is wide enough beside the road for a tower; the road never crosses itself; the road is the palest thing, the floor next, the slope the darkest rock; the rock is not black; no water, no bridge, no stairs, no text.
- **Art request:**

```
Make a battle map painting for a level called Blackout Hollow in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same place and colors as the Hydra Pools map (the newest src/assets/images/map_w8_l3_hydra_pools_ file): a shelf of dark volcanic rock that hangs over a huge glowing rift. Here the ground has sunk into a wide, shallow hollow shaped like a fat letter S. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.09 of the height, the rock ends in a rough broken edge and below it there is only deep violet and dark red mist, the open rift. There is one purple swirling rift at the rock's edge at (0.56, 0.09). One dusty pale road, about 0.03 of the width across, runs in a single line along the floor of the hollow: from the rift straight south to (0.56, 0.19); one round bend to the east; east along 0.256 of the height to (0.775, 0.256); a round hairpin on the east side through (0.83, 0.35); back west along 0.444 of the height, right across the picture, to (0.24, 0.444); a round hairpin on the west side through (0.18, 0.54); then east along 0.633 of the height to a camp beacon at (0.475, 0.633). The road never crosses itself. The floor of the hollow is low, flat, pale dusty ground. It reaches about 0.04 of the width past the road on every side, fills the pocket between the top leg and the middle leg around (0.70, 0.36), fills the pocket between the middle leg and the bottom leg around (0.31, 0.53), and makes a small yard round the beacon down to 0.76 of the height. All the way round the floor runs one band of steep, dark, broken slope, about 0.065 of the width across, like the wall of a bowl seen from above: scree, sharp ledges and deep shadow, clearly too steep to stand on. The slope also fills the wedge between the top leg and the middle leg around (0.35, 0.33) and the wedge between the middle leg and the bottom leg around (0.70, 0.55). The slope is open in one place only: at the top, from 0.53 to 0.60 of the width, where the road comes down from the rift. Outside the slope, all the other rock is the rim: higher, flat, open cracked basalt for towers. At (0.475, 0.633), on the floor, stands the camp beacon: a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. Keep the floor at (0.53, 0.66) open and empty. No painted pads, no crystals in the middle of open ground or near the road. Keep the bottom-left corner (0.34 of the width by 0.20 of the height) plain rim rock with no road, floor, slope, rift or beacon. No water, no pool, no bridge, no stairs, no creatures, no towers, no text.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a shelf of dark volcanic rock hanging over a glowing violet rift instead of a beach. A detailed hand-inked illustration with real texture everywhere: rough plates of grey brown basalt with chipped edges, thin cracks with dull red heat deep inside a few of them, small clusters of violet and pale blue crystal near the picture's edges, loose stones and ash. Natural, slightly muted colors: grey brown rim rock, paler dusty brown floor, dark red brown slope, dusty pale road, deep violet and dark red mist in the rift. The rim and the floor are middle tones, never black, so that game pieces show up on them. Every edge is irregular (broken plates, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no neon, no glossy toy look. No buildings except the ones named. The road and slope shapes must still follow the positions given exactly.
Save as src/assets/images/map_w8_l4_blackout_hollow_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W8-L4-B. Nova Bomb (tower sprite)

- **Where used:** the new tower (code id `nova`, cost 300). Tower bar, Loadout, Level Report, Intel and the map.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a short, thick launch cradle of dark steel, tilted up, holding one large round shell of dark glass. Inside the shell a small core of pale blue white light, with a thin dark rim round the shell. Two short steel clamps hold the shell at its sides.
- **Different from:** the Mortar and the Tide Mortar (a stubby open tube, no shell showing), the Ember Cannon (a long barrel with an orange glow), the Photon Cannon (short and wide with a round mouth), the Starfall Array (a low crown of five points): this one is a cradle that holds one big round glass shell you can see.
- **Spec:** `src/assets/images/sprite_nova_bomb_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, turned a little to the right. Fills about 85% of the square.
- **Check it:** at 64 pixels you see one big round shell sitting in a cradle; nobody would mix it up with the Mortar or the Photon Cannon; closed dark outline; the pale core does not melt into the white background; no fuse, no cartoon bomb, no skull.
- **Art request:**

```
Make a game sprite of a Nova Bomb defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg) and the Starfall Array sprite (the newest src/assets/images/sprite_starfall_array_ file). A wooden barrel base with iron bands and one small purple gem. On top, a short, thick launch cradle of dark steel, tilted up toward the right, with two short steel clamps. In the cradle sits one large round shell of dark smoky glass with a thin dark rim, and deep inside it a small core of pale blue white light. No barrel tube, no cannon mouth, no fuse, no cartoon bomb, no skull, no crown of prongs, no dish. Front view, turned a little to the right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_nova_bomb_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L4-C. Gloom Moth (creature sprite)

- **Where used:** the new ground creature that comes in swarms (code id `gloommoth`, health 380, quick, drawn 1.2 times a normal creature). A moth that passes close to a tower shuts that tower off for a few seconds. Named by Mr. Scott's choice on Dec 27; it was the Rift Leech.
- **Must show:** a large moth that crawls, with its wings folded back over its body like a cloak. Thick furred body in dark grey violet, six jointed legs, two feathered feelers. The wings are near black with dull violet bands and one pale blue white ring mark on each, and a faint pale glow along the wing edges, as if it had soaked up light. Crawling right, seen from the side and a little above.
- **Different from:** the Hornet Drone (a flying machine with clear wings), the Null Swarm (a tiny round mote with a pale heart), the Tomb Swarm (small beetles): this one is a single large moth on the ground with dark folded wings and a pale ring mark.
- **Spec:** `src/assets/images/sprite_gloom_moth_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 88% of the square.
- **Check it:** at 64 pixels you see a dark moth shape with folded wings and a pale ring mark; it is on the ground and its wings are not spread; nobody would call it a butterfly; no bright colors, no skull mark, no fangs; not cute, and not gross.
- **Art request:**

```
Make a game sprite of a Gloom Moth creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A large moth that crawls on the ground with its wings folded back over its body like a cloak. Thick furred body in dark grey violet, six jointed legs, two feathered feelers. The wings are near black with dull violet bands, one pale blue white ring mark on each wing, and a faint pale glow along the wing edges, as if it had soaked up light. Crawling to the right, seen from the side and a little above. Quiet and cold, not cute: no smile, no cartoon eyes, no big round eyes. Wings folded, never spread; not flying. No bright colors, no butterfly patterns, no skull mark, no fangs, no slime, no fire. Every part has a dark ink outline, so nothing fades into the background. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_gloom_moth_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L4-D. Prism Drake (creature sprite)

- **Where used:** the new flying creature (code id `prismdrake`, health 560, fairly quick, drawn 1.2 times a normal creature). It has plates, and a beam does nothing to it.
- **Must show:** a lean flying drake with a long neck and tail and two wide wings. Its body is dark violet, and its back, neck and the front edges of its wings are covered in flat, clear crystal plates with sharp facets, like cut glass, each with a dark outline. Thin lines of pale color (pale blue, pale gold, pale rose) run along the facet edges where light bends. Flying right, wings spread, seen from the side and a little above.
- **Different from:** the Vault Drake (stone and gold, heavy), the Lava Drake (red and orange, fire), the Mirror Knight (mirror bright plates on a walking knight): this one flies and its plates are clear cut crystal with thin pale color at the edges.
- **Spec:** `src/assets/images/sprite_prism_drake_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 88% of the square.
- **Check it:** at 64 pixels you see a winged drake with glassy faceted plates; it is clearly not the Vault Drake or the Lava Drake; the plates do not melt into the white background (each has a dark outline); no rainbow stripes, no fire, no blood; not cute.
- **Art request:**

```
Make a game sprite of a Prism Drake creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A lean flying drake with a long neck, a long tail and two wide wings, body in dark violet. Its back, its neck and the front edges of its wings are covered in flat plates of clear cut crystal with sharp facets, like cut glass. Thin lines of pale blue, pale gold and pale rose run along the facet edges, where light bends. Narrow pale eyes, closed mouth. Flying to the right with its wings spread, seen from the side and a little above. Cold and proud, not cute: no smile, no cartoon eyes. No fire, no smoke, no gold armor, no stone, no mirror shine, no rainbow stripes, no blood, no skull, no bones. Every crystal plate has a dark ink outline, so no part fades into the background. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_prism_drake_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Nova Bomb: the glass shell flies in a slow arc with a thin dark edge. Where it lands, one wide soft ring of pale blue white opens over the patch of road and fades over about half a second. No flash, no white screen, no shake. Calm motion: the ring only.
- Gloom Moth: when it shuts a tower off, one thin pale thread of light runs from the tower to the moth for a moment and the tower dims, the same dim look a tower has when a Hornet Drone stops it. Calm motion: the dim tower only.
- Prism Drake: none. Beam towers do not harm it.

---

## Level 5: Heart of the Rift (the last level)

Added December 28, 2026 (Claude), with the W8-L5 brief ([docs/BRIEF-W8-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md), sections 1, 3, 4 and 11). Checked against Studio eabd3b4 (`src/assets/images/`): none of the four pieces exists yet.

The map: the innermost shelf of rock, with a deep round pit in the middle. Two rifts open on the north edge, one on the west side and one on the east side. Their two roads run toward each other, meet at the top, and make one last road that winds round the pit to the camp. The last boss, the Heart of the Rift, comes up out of the pit. New tower: Photon Fortress. New creature: Rift Champion.

**Order for W8-L5 (map first):** the map (W8-L5-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W8-L5-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W8-L5-A. Map: Heart of the Rift (painted and synced Dec 28, Studio c1281ae; traced, no redo)

- **Where used:** the battlefield of W8-L5. Claude traces the roads, the pit and the tower ground on it (stage 1b), so the shapes must follow the layout below and the sketch [docs/W8-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L5-map-sketch.png) (grey brown = rock for towers, dark violet = the open rift and the pit, tan = the roads, small arrows = the way creatures walk; the short pale violet piece is the Heart's way out of the pit).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The open rift** along the top edge, from the top down to 0.09 high: the rock ends in a broken edge and violet and dark red mist shows below.
  - **The west rift** glows purple at the rock's edge at (0.21, 0.09). **The east rift** glows purple at the rock's edge at (0.79, 0.09).
  - **The two ways in:** from the west rift south to (0.21, 0.21), then east along 0.21 high to (0.50, 0.21). From the east rift south to (0.79, 0.21), then west along 0.21 high to the same spot, (0.50, 0.21). There the two roads meet.
  - **The last road, one piece, in this order:** from (0.50, 0.21) south to (0.50, 0.33); west to (0.31, 0.33); south to (0.31, 0.61); east to (0.69, 0.61); south to (0.69, 0.81); west to the camp at (0.45, 0.81).
  - **The pit:** one deep round hole in the rock, wider than it is high, centre (0.49, 0.48), reaching from 0.38 to 0.61 of the width and from 0.37 to 0.58 of the height, with a rough broken rim. Far down inside there is a soft pale violet light. The road does not touch it. At the pit's north rim, at (0.49, 0.37), a few broken steps of rock lead up to the road just above.
  - **The strongest tower ground** is between the pit and the road on the west side around (0.35, 0.42), and between the road's last two legs around (0.60, 0.71). Keep both open and plain.
  - **The Rift Anchor** at (0.45, 0.81): the explorers' camp beacon, the same as on Blackout Hollow (a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates). Keep the rock at (0.51, 0.87) open: the Warden stands there.
- **Must show:** this is the last place in the game. The rock is the same cracked basalt, with a few long cracks that run out from the pit and hold a dull red and violet glow. The pit is the first thing the eye goes to.
- **Keep clear of:** road, rift, pit or camp in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w8_l5_heart_of_the_rift_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two rifts at the top, one left and one right; their roads meet at the top middle and become one; the one road goes left, down, right across under the pit, down, and back left to the lamp; one round pit in the middle, inside the road's first bend; the road is clearly paler than the rock; the rock is not black; no creature in the pit; no heart shape anywhere; no text.
- **Art request:**

```
Make a battle map painting for the last level of a teen fantasy tower defense game, called Heart of the Rift. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same place and colors as the Blackout Hollow map (the newest src/assets/images/map_w8_l4_blackout_hollow_ file): a shelf of dark volcanic rock that hangs over a huge glowing rift. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.09 of the height, the rock ends in a rough broken edge and below it there is only deep violet and dark red mist, the open rift. There are two purple swirling rifts at the rock's edge: the west one at (0.21, 0.09) and the east one at (0.79, 0.09). The roads are dusty, pale, worn stone, about 0.03 of the width across. From the west rift a road runs south to (0.21, 0.21), turns east and runs straight along 0.21 of the height to (0.50, 0.21). From the east rift a second road runs south to (0.79, 0.21), turns west and runs straight along 0.21 of the height to the same spot, (0.50, 0.21). There the two roads meet and become one road. The one road runs south to (0.50, 0.33), turns west to (0.31, 0.33), turns south to (0.31, 0.61), turns east and runs straight to (0.69, 0.61), turns south to (0.69, 0.81), and turns west to a camp beacon at (0.45, 0.81), where it ends. The corners are a little rounded. In the middle of the picture, inside the road's first big bend, is one deep round pit in the rock, wider than it is high: centre (0.49, 0.48), reaching from 0.38 to 0.61 of the width and from 0.37 to 0.58 of the height, with a rough broken rim and steep dark sides. Far down inside the pit there is a soft pale violet light. The pit does not touch the road. At its north rim, at (0.49, 0.37), a few broken steps of rock lead up toward the road. A few long thin cracks with a dull red and violet glow run out from the pit through the rock. The rock between the pit and the road on the west side, around (0.35, 0.42), and the rock between the last two legs of the road, around (0.60, 0.71), is plain, open and empty. At (0.45, 0.81) stands the camp beacon: a short metal post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. Keep the rock at (0.51, 0.87) open and empty. All other ground is open cracked basalt for towers: no painted pads, no crystals in the middle of open ground or near the road, only a few small clusters of violet and pale blue crystal near the picture's edges. Keep the bottom-left corner (0.34 of the width by 0.20 of the height) plain rock with no road, rift, pit or beacon. No creature in the pit, no heart shape, no bridge, no water, no stairs down, no creatures, no towers, no text.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a shelf of dark volcanic rock hanging over a glowing violet rift instead of a beach. A detailed hand-inked illustration with real texture everywhere: rough plates of grey brown basalt with chipped edges, thin cracks with dull red heat deep inside a few of them, small clusters of violet and pale blue crystal, loose stones and ash. Natural, slightly muted colors: grey brown rock, dusty pale roads, deep violet and dark red mist in the rift. The rock is a middle grey brown, never black, so that game pieces show up on it. Every edge of the rock is irregular (broken plates, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no neon, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w8_l5_heart_of_the_rift_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W8-L5-B. Photon Fortress (tower sprite) (synced Dec 28, passes)

- **Where used:** the last new tower in the game (code id `fortress`, cost 360). Tower bar, Loadout, Level Report, Intel and the map.
- **Must show:** the usual barrel base with iron bands and one purple rift gem, wider than on any other tower; on top, a small round fortress of dark steel and pale stone with four short battlements, and in its middle one tall lamp of white gold light behind thin steel ribs, like a lighthouse.
- **Different from:** the Photon Cannon (short and wide with a round mouth), the Photon Spire (one tall thin mast), the Starfall Array (a low crown of five points), the Nova Bomb (a cradle with one glass shell): this one is a little castle with a lamp in the middle.
- **Spec:** `src/assets/images/sprite_photon_fortress_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view, turned a little to the right. Fills about 88% of the square.
- **Check it:** at 64 pixels you see a small round castle with a light in it; closed dark outline; the pale light does not melt into the white background; no flag, no people, no cannon barrel.
- **Art request:**

```
Make a game sprite of a Photon Fortress defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg) and the Photon Spire sprite (the newest src/assets/images/sprite_photon_spire_ file). A wide wooden barrel base with iron bands and one small purple gem. On top, a small round fortress wall of dark steel and pale stone with four short square battlements. In the middle of the fortress stands one tall lamp of white gold light behind thin dark steel ribs, like the lamp room of a lighthouse, with a small dark steel cap on top. Heavy, solid and calm, the strongest tower of all. No cannon barrel, no dish, no flag, no people, no windows with faces, no crown of prongs, no glass shell. Front view, turned a little to the right. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_photon_fortress_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L5-C. Rift Champion (creature sprite) (synced Dec 28, Studio 95635ad, passes)

- **Where used:** the last new creature (code id `riftchampion`, drawn 1.2 times a normal creature). It has a thick coat and a shell. The Heart calls champions when it is hurt.
- **Must show:** a tall, broad fighter from inside the rift, walking right. Heavy plates of dark violet metal over a body of black smoke, a tall closed helm with three short points like a plain crown, a round shield on one arm with a pale blue white ring on it, and a long heavy staff in the other hand. Thin pale blue white light shows in the gaps between the plates.
- **Different from:** the Mirror Knight (mirror bright plates), the Obsidian Knight (black glass, red glow), the Shade Lord (a thin hooded shape), the Vault Guardian (stone): this one is broad, dark violet and crowned, with a pale ring on its shield.
- **Spec:** `src/assets/images/sprite_rift_champion_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 88% of the square.
- **Check it:** at 64 pixels you see a broad crowned fighter with a round shield; nobody would mix it up with the Mirror Knight; no face, no skull, no blood, no sword raised at the viewer.
- **Art request:**

```
Make a game sprite of a Rift Champion creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A tall, broad fighter from inside a rift, walking to the right. Heavy plates of dark violet metal over a body of black smoke. A tall closed helm with three short points like a plain crown and one narrow eye slit with a pale light. A large round shield on the near arm with one pale blue white ring painted on it. A long heavy staff of dark metal in the far hand, held upright. Thin lines of pale blue white light show in the gaps between the plates. Slow, proud and strong, not cute, not gross: no face, no skull, no bones, no blood, no horns, no wings, no cape, no mirror shine, no red glow, no gold. Seen from the side and a little above. Every part has a dark ink outline, so no part fades into the background. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rift_champion_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L5-D. The Heart of the Rift, first look (boss sprite) (synced Dec 28; REPLACED by W8-L5-E: Mr. Scott, Dec 29, "a big black egg with a crack")

- **Where used:** the last boss of the game (code id `heartrift`, drawn 1.6 times a normal creature). The Rift Seal and the story cards describe it: "completely dark, with one bright crack down the middle".
- **Must show:** a huge rounded mass of black crystal and dark rock, taller than it is wide, like a giant closed geode that has got up and walks on four short thick legs of broken stone. One bright, jagged crack of white and pale violet light runs down its middle from top to bottom. A few loose shards float close around its top.
- **Not a body part:** it is called the Heart because it beats, and it must not look like one. No heart shape, no veins, no flesh.
- **Different from:** the Rune Golem (blocks with runes), the Void Hulk (a bulky beast with arms), the Ashfall Titan (a giant with fire): this one has no arms, no head and no face, only the crack.
- **Spec:** `src/assets/images/sprite_heart_of_the_rift_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 92% of the square.
- **Check it:** at 64 pixels you see one dark mass with one bright crack; no face, no heart shape, nothing that looks like flesh; the shards have dark outlines and do not melt into the white background.
- **Art request:**

```
Make a game sprite of the final boss of a teen fantasy tower defense game, in the same style as the other boss sprites in src/assets/images/ (the newest sprite_vault_keeper_ file). A huge rounded mass of black crystal and dark rock, taller than it is wide, like a giant closed geode that has stood up and walks on four short thick legs of broken stone. Its surface is sharp, dark facets of black and deep violet crystal. One bright jagged crack of white and pale violet light runs down its middle from top to bottom. Four or five loose shards of black crystal float close around its top. It has no head, no face, no eyes, no mouth and no arms. Very heavy, old and cold. It must not look like a body part: no heart shape, no veins, no flesh, nothing wet, no blood. No fire, no red glow, no runes, no metal, no skull. Moving to the right, seen from the side and a little above. Every part and every shard has a dark ink outline, so nothing fades into the background. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_heart_of_the_rift_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W8-L5-E. The Heart of the Rift, the Rift Behemoth look (boss sprite) (synced Dec 29, passes, Test 248)

Mr. Scott picked this look on December 29. The name in the game stays The Heart of the Rift.

- **Where used:** the last boss of the game (code id `heartrift`), drawn taller than any other boss (184, the Vault Keeper is 156). The Rift Seal and the story cards describe it: "completely dark, with one bright crack down the middle", and at the end it "broke like glass".
- **Must show:** a colossal four-legged beast of black crystal, head held high, walking right. Two huge horns that sweep forward and up. A great mane of long, sharp crystal blades that stands out round its head and shoulders like a dark sunburst. One wide, blazing crack of white and pale violet light that starts between the horns and runs down its forehead, throat and chest.
- **Different from three beasts the game already has:** the Rock Charger (a rock bull, head down, curled ram horns, orange cracks), the Void Hulk (a rounded rock beast with a low head and thin violet cracks all over; it walks on this same level) and the Ashfall Titan (stone and fire on two legs). This one has a high head, a mane of blades, long horns, smooth black glass, and only ONE crack.
- **Spec:** `src/assets/images/sprite_rift_behemoth_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 94% of the square.
- **Check it:** at 64 pixels the mane and the horns make a shape no other creature has; one bright crack, no net of small ones; it looks dangerous and proud, never like a rock or an egg; every blade and shard has a dark outline and does not melt into the white background; no blood, no skull, nothing cute.
- **If the first try is too round or looks like the Void Hulk:** tell AI Studio "Longer horns, a much bigger mane of long thin crystal blades, head higher, slimmer waist, and remove every crack but the one down its chest."
- **Art request:**

```
Make a game sprite of the final boss of a teen fantasy tower defense game, in the same hand-inked style as the other boss sprites in src/assets/images/ (the newest sprite_vault_keeper_ and sprite_ash_titan_ files), and grander than all of them. A colossal four-legged beast made of smooth, sharp black crystal, like a giant lion crossed with a war bull. It walks to the right with its head held high and its chest forward, proud and terrifying. Two enormous black crystal horns sweep forward and up from its brow. Around its head and shoulders stands a huge mane of long, thin, sharp crystal blades, black with deep violet edges, fanned out like a dark sunburst: the mane is the biggest part of its shape. Deep chest, slim waist, powerful legs with heavy crystal claws, and a long tail that ends in a cluster of crystal blades. Its body is polished black glass with large clean facets, very dark. ONE wide blazing crack of white and pale violet light starts between the horns and runs down its forehead, its throat and its chest, as if the light inside is breaking out. That is the only crack: no other glowing lines anywhere on the body. Two narrow eyes burn with the same pale violet light. Five or six loose crystal shards float close around the mane.
It must not look like two beasts that are already in the game: not a round body of rough boulders with a low head (sprite_void_hulk_), and not a rock bull with curled ram horns (sprite_rock_charger_). Not an egg, not a boulder. No rough rock, no fire, no orange, no red, no runes, no metal, no armor, no rider, no wings, no skull, no blood, no open mouth full of teeth, nothing wet, not cute.
Seen from the side, turned a little toward the viewer so the crack on its chest shows, and a little from above. The whole beast fits inside the picture, horns, mane and tail too, and fills about 94% of the square. Every blade, horn and shard has a dark ink outline, so nothing fades into the background. Rich painterly color, serious fantasy style. Single subject on a pure white #FFFFFF background, no glow outside the dark outline, no shadow, no ground, no text. Save as src/assets/images/sprite_rift_behemoth_<number>.jpg, 512 x 512 JPG, under 120 KB. Add only this one picture. Do not delete the old boss picture and do not change any code.
```

### Effects drawn by code (written with the World prompt)

- The rift that is open in a wave glows a little brighter from the moment that wave starts. The other one stays dim.
- The pit's pale light grows and fades slowly, about once every two seconds, a little faster after each lock fills. Calm motion: the light holds still.
- The Heart comes up out of the pit over about two seconds, a slow fade and rise. No shake, no flash.
- When the Heart calls, its crack brightens for one second and one thin pale line runs to each side rift.
- Photon Fortress: its lamp grows brighter while it loads. Then one wide soft ring of pale gold opens on the road and fades over half a second. The old idea of a flash across the whole screen is dropped (no flashes).

### [x] The boss win video (clips made Dec 29; S-556)

A short video plays after a boss win in place of a victory scene, as on the other boss levels. Mr. Scott makes the clips when convenient, and Claude makes the finished video. It is the last thing a student sees in the game, so it can show the rifts closing and the sun coming up on a quiet world, as the Rift Seal says.
