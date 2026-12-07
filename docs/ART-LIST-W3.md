# World 3 Art List (the art bank)

Written December 7, 2026 (Claude, Sonnet). Serves the art bank in `docs/LEVEL-WORKFLOW.md`. Checked against the Studio build 8eddb92 (`src/game/sprites.ts`, `src/assets/images/`, `CanvasBattleEngine.ts`, `BUILD.md`) and the planned data in `src/balance/planned/`.

This list covers every picture still needed to finish World 3 Levels 4, 5 and 6: nine sprites (three towers, six creatures), three optional scenery plates, and three maps that must wait for Claude's level briefs.

## How to use this list (Mr. Scott)

1. Pick any unchecked sprite from the list below. Sprites can be made in any order. Do not make a map yet (see "Maps: what waits").
2. Open AI Studio. Paste the **Banking rules** (next section) once at the start of the sitting. Then paste the piece's **Art request**, one piece at a time.
3. Look at the result. Check it against that piece's **Check it** list. If it fails a check, ask AI Studio to redo only that piece, and say what to fix. Shrink the picture to a thumbnail on your screen: if you cannot tell what it is at about 64 pixels high, redo it.
4. Make sure the file is saved in the Studio under `src/assets/images/` with the file name pattern shown for that piece. AI Studio adds its own number to the end of the name. That is fine.
5. After a few pieces (three to five is a good rhythm), sync to GitHub. Every piece here is a 512 x 512 JPG of 30 to 120 KB, so even all nine sprites are about 1 MB and far under the limit of 150 files and 15 MB a sync. Sync often anyway so work is saved.
6. Tick the box in this file. Tell Claude at your next session which boxes are ticked. Claude then checks the files: size, white background and a clean cutout.
7. Banked art sits unused. The game does not show it until the World prompt for that level wires it in (stage 5 of the level workflow). Nothing changes for students when you bank a piece, and nothing in the Studio can break from it.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give. 
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

## What AI Studio should NOT do when banking art

- No code changes of any kind, and no wiring the picture into a level, tower bar, intel card or wave. The World prompt does that later.
- No replacing or "improving" existing art (the Acid Sprayer, Rift Crystal Launcher, Rime Hound, Spire Wyvern and every other file stay as they are).
- No new cutscene pictures (cutscenes are paused).
- No text, letters, numbers or logos inside any picture.
- No transparent PNGs. The game removes a pure white background by itself (see "How the Studio uses art").

## How the Studio uses art (what Claude found, and why the specs below look the way they do)

- **Sprites are white-background JPGs, 512 x 512.** Every existing tower and creature is a 512 x 512 RGB JPG, 23 to 68 KB, with a pure white background. The game cuts the white out in code (`cutoutWhiteBackground` in `sprites.ts`): it removes near-white pixels that connect to the picture's edge, then trims the margins. So a picture with a **closed dark outline** cuts out cleanly. A pale figure with a gap in its outline would lose pieces, because the white background leaks in. Use light blue-gray or cream for pale parts, never pure white next to the edge. No shadow or ground is wanted: the game draws its own shadow.
- **One picture does every job for a tower or creature.** The tower bar button (28 to 36 pixels square), the Loadout card (40 pixels), the Level Report row and the Rift Intel card (72 and 140 pixel portraits) all reuse the same sprite. A separate "button picture" or "intel card picture" does not exist, so a piece must read when shrunk to 28 pixels. That is why the checks below start with the tiny size.
- **Upgrades have no art.** The game draws a tower 8% bigger per upgrade level, 6% bigger again for a specialty, and adds gold star dots over it. Nothing to bank for upgrade looks.
- **Shots, hits, deaths, flames, beams and rings are drawn by code.** The engine has no effect images. Claude and AI Studio design those in the World prompt (as S-78 did with violet crystals). So there is no effect art on this list.
- **Facing.** Creatures are drawn facing right and the game flips them when they walk left. Towers are drawn without turning. Draw every tower as a front view that is the same on the left and right, with nothing pointing sideways. Then it needs no flip code.
- **Size on screen.** The game board is 1600 x 900 units, shown at about 68% on a Chromebook at 1093 x 614. Towers are drawn about 104 units tall (70 pixels on the Chromebook), creatures 58 to 98 units (40 to 67 pixels), bosses 124 to 136 units (85 to 93 pixels). A new creature or tower that nobody registers draws at a default 58 or 60 units, so each World prompt must give the size. The suggested size is listed under each piece.
- **Maps are one painting that includes the road.** The code does not draw the trail. Each map is a 1400 x 782 JPG (142 to 225 KB for World 3) stretched over the 1600 x 900 board. The trail the creatures follow (`pathUv`) and the no-build shapes (`noBuildPolys`) are traced by hand over the painted road and the painted cliffs and clouds. So the map and its path are the same job.
- **A hidden color rule in World 3 maps.** For World 3 the game also reads the map's pixels, and any ground that is bluish white (red 188 or more, green 200 or more, blue 212 or more, and blue not below red minus 8) counts as "Cliff drop" where no tower can go. That is how clouds block building. It also means a map with snowy ground painted pale blue-white would block towers on the snow. The road (cream, about 218, 212, 188) and the grass (about 154, 212, 125) pass. Snow on the buildable ground must be warm cream or gray, or sit only on areas that are meant to be no-build.
- **Where the files go and what they are called.** `src/assets/images/sprite_<name>_<number>.jpg` and `src/assets/images/map_<level>_<name>_<number>.jpg`. The build copies every file in that folder into the live site, so banked art ships but is never downloaded until the game asks for it. The code finds art by a hand-written list in `sprites.ts` (`SPRITE_URLS`, `MAP_URLS`) and the tower bar picture list in `App.tsx`; the World prompt will add the new entries there, which is why banking must not touch those files.
- **Sync limits.** `BUILD.md` rules: each sync under 150 files and 15 MB; maps max 1400 pixels wide; sprites max 512 pixels square. The whole repo is under 1,000 files (65 images today, 6.5 MB).
- **The look.** The cutscene "no thick black comic outline" ban does not apply to battlefield sprites. Battlefield sprites are hand-inked with a dark outline, rich color and a little glow, one bright "rift" accent each.

### The existing World 3 look (read from the real files)

- **Maps:** sunlit alpine terraces in 2.5D top-down hand-inked style. Emerald grass (about `#9AD47D`), pale cream cobblestone road (about `#DAD4BC`) with a thin darker edge, gray-tan rock cliffs, soft white-blue clouds (about `#E7F4FA`) past every edge. The rift is a purple swirl inside a stone arch or gate. The Rift Anchor is a tall dark stone obelisk with a glowing cyan orb on a round stone platform. No painted tower pads, no text.
- **Creatures:** dark outline, stone, moss and ice-blue bodies with a thin purple rift glow in the cracks, veins or eyes (Crag Troll, Granite Shellback, Rime Hound, Spire Wyvern).
- **Towers:** a stone base with brass bands and one glowing part, each in its own color so the bar reads at a glance: green acid, violet crystal, orange fire, blue-white electric, cyan rail, cyan ice crystal.
- **Honest note:** the World 3 maps are sunny and green, not snowy. The plan names are "Silver Spires" and "Frostfang". Claude's call (Dec 7): Levels 4 to 6 get colder step by step, starting from the same green and stone base, so World 3 still looks like one world. Snow stays on cliff tops and edges only (see the color rule above).

---

## Maps: what can be made now and what must wait

**Why a finished map must wait.** The painting contains the road, and the road decides the game's balance. The Power Plan says trail length and switchbacks change how long towers can hit creatures (the new Stonewatch Pass map alone moved Expert from on target to almost unwinnable). Claude designs each map's path in its level brief (stage 1), with a target coverage score of 0.9 to 1.1. Then AI Studio paints exactly that layout and traces the path over it, as it did in S-56 and S-69. A map painted now would have a random path that Claude cannot tune, and repainting a road onto a finished painting is unreliable. So **do not paint finished maps from this list.**

**What is safe to make now (optional, one plate per map).** A **scenery plate**: a 1400 x 782 painting of the level's scenery with **no road, no rift, no Anchor** in it. It is not used by the game. Its job is a look reference: when the brief arrives, the map prompt tells AI Studio to use the plate as the style reference, so the final map matches the look you chose. It lets you pick the mood and palette ahead of time. Plates are saved as `plate_...` so nobody mistakes them for maps.

**What must wait for the brief:** the road path and its width at each bend, where the rift arch and the Anchor sit, which ground is open for towers, the no-build areas, how many bridges or gates the road crosses, where the bottom-left clear zone and any other clear zone fall, and the final file name `map_w3_l4_...` (and so on).

**Map rules the brief will repeat** (so you know what is coming): 1400 x 782 JPG under 300 KB; the road is cream cobblestone the same width as Dawnbreak Terrace; open buildable ground with no painted pads; bottom-left 28% wide by 18% high free of road so the Rift Locks bar stays clear; no text; the bluish-white ground rule above; one purple rift swirl, one Anchor obelisk with a cyan orb.

---

## Level 4: Mistveil Gorge

Reading lesson: silent e contrast pairs. Theme from the plan: a deep gorge full of drifting mist, the road along the bottom past a waterfall. New tower: Sentinel Lens (a detector). New creatures: Mist Stalker (camo) and Avalanche Ram (fast and armored).

### [ ] W3-L4-A. Sentinel Lens (tower sprite)

- **Where used:** Mistveil Gorge's new defender (planned code id `lens`, first at w3-l4, cost 90, ground and air arrows, detects camo, specialties Beacon Lens and Hunter Lens). Shown on the tower bar, Loadout, Level Report and the map.
- **Must show:** a tall stone pillar holding one big round glass lens in a brass ring, tilted slightly upward, with a warm gold-white glint in the glass. A student should read "an eye that sees" and "light". The lens is the biggest shape, a little over half the sprite height.
- **Different from:** the Tesla Spire (a thin tower with a blue ball and copper coils), the Frost Totem (cyan crystal) and the Rift Crystal Launcher (violet crystal in a stone cradle). So the glow here is **warm gold**, the main shape is a **round ring**, and there is no crystal point and no coil.
- **Spec:** `src/assets/images/sprite_sentinel_lens_<number>.jpg`. 512 x 512, JPG, white `#FFFFFF` background, 30 to 90 KB (hard limit 120 KB). Front view, left and right the same. Fills about 85% of the square, nearly as tall as it is wide so the button picture stays large. Suggested size in game: 104 units tall like the other towers.
- **Style:** the World 3 tower look: gray stone base with brass bands, a few small carved runes, one purple rift gem on the base as the family accent.
- **Check it:** at 64 pixels you see a round lens on a pillar; gold glow, not cyan or violet; white background is pure white; the outline is closed all the way around.
- **Art request:**

```
Make a game sprite of a Sentinel Lens defender tower for a teen fantasy tower defense game. A short gray stone pillar with brass bands and a few carved runes, holding one large round glass lens in a thick brass ring, tilted slightly up, with a bright warm gold-white glint inside the glass. The lens is the biggest shape. Front view, the same on the left and right, nothing pointing sideways. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute, matching a stone-and-brass tower look. Roughly as tall as wide. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_sentinel_lens_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L4-B. Mist Stalker (creature sprite, camo)

- **Where used:** new creature in Mistveil Gorge (code id `miststalker`; 120 health, speed 1.5, camo: only visible and targetable inside a Sentinel Lens ring). Scouts alone in Wave 2, then packs. Also its Rift Intel card portrait.
- **Must show:** a lean, tall, hunched predator on two clawed legs with long arms, a horned narrow head and glowing teal-violet eyes. Its lower legs and tail fade into drifting mist, so it looks **half-hidden** but its head, shoulders and claws stay solid and clearly inked. It is a ground walker. The "camo" fade itself (see-through when no Lens is near) is drawn by code later, so the picture should be fully visible and sturdy: strong dark outline, one bright accent (the eyes). A fade of 40% must still leave a readable shape.
- **Different from:** the Rime Hound (pale blue four-legged icicle wolf), the Bramble Stalker (dark green four-legged beast, same word "Stalker" in the name, so keep the shape different: this one is **upright and two-legged**), the Gale Wraith (hooded floating ghost; this one has no hood and no flowing cloak) and the Rift Warden (a hero woman).
- **Spec:** `src/assets/images/sprite_mist_stalker_<number>.jpg`. 512 x 512 JPG, white background, 30 to 80 KB. Faces **right**. Fills 85% of the square. Suggested size in game: 72 units tall (a little taller than the Rime Hound's 72 is fine; speed 1.5 is a mid runner).
- **Style:** cool gray-teal body (not white, not pale blue; mid gray `#5F7F8C` range), darker charcoal armor-like patches along the back, wisps of lighter gray-teal mist at the feet. One thin purple rift glow at the joints. Never pure white in the mist.
- **Check it:** at 64 pixels you see a creature with eyes and claws, with a misty fade only below the knees; it does not look like a ghost sheet; the white background does not leak into the mist (mist is light gray-teal, closed by a dark outline).
- **Art request:**

```
Make a game sprite of a Mist Stalker, a camouflaged ambush creature for a teen fantasy tower defense game. A tall lean predator, hunched, walking on two clawed digitigrade legs with long arms, a narrow horned head and glowing teal-violet eyes. Its body is cool gray-teal with darker charcoal patches on the back. From the knees down its legs and tail dissolve into drifting mist, so it looks half hidden, but the head, shoulders and claws are solid with a strong dark outline. A thin purple rift glow at the joints. Not a ghost, no hood, no cloak, not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; make the mist light gray-teal, never pure white, with a dark closed outline around it. Save as src/assets/images/sprite_mist_stalker_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L4-C. Avalanche Ram (creature sprite, fast and armored)

- **Where used:** new creature in Mistveil Gorge (code id `avalancheram`; 230 health, speed 1.9, armor 0.45, resists slows and Gravity pulls). Also its Rift Intel card.
- **Must show:** a heavy ram in a head-down charge, with huge curled horns, overlapping gray granite armor plates on the shoulders and flanks (the **armor must be visible**: plates with edges and iron bands), pale ice crusted on the horns and back, and a few loose pebbles flying behind. It should read "fast and hard to stop".
- **Different from:** the Granite Shellback (a gray stone turtle with purple cracks and a round shell), the Thornback (a green spiked beast) and the Rime Hound (light blue wolf). The ram has a **horned head-down charging pose** and a lean, forward-leaning body; the shell-like round dome belongs to the Shellback, so keep the armor as separate plates.
- **Spec:** `src/assets/images/sprite_avalanche_ram_<number>.jpg`. 512 x 512 JPG, white background, 40 to 100 KB. Faces **right**. Fills 85% of the square. Suggested size in game: 84 units tall.
- **Style:** gray granite plates (about `#7C8794`), iron bands, ice that is light blue-gray (not white), dark brown-charcoal fur between plates, thin purple rift glow in the cracks of the plates and in the eyes.
- **Check it:** at 64 pixels you see a ram with big horns and plated sides, leaning forward; it is clearly not the turtle; the ice is blue-gray and has a closed outline.
- **Art request:**

```
Make a game sprite of an Avalanche Ram, a fast armored charging creature for a teen fantasy tower defense game. A heavy mountain ram charging head down, with huge curled horns, overlapping gray granite armor plates on its shoulders and sides held by iron bands, light blue-gray ice crusted on the horns and back, dark charcoal fur between the plates, loose pebbles kicked up behind it, and a faint purple glow in the cracks of the plates and in its eyes. Facing right, side view, leaning forward. It must not look like a turtle or a dome-shelled animal. Serious fantasy style, not cute, no blood. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; use light blue-gray instead of white for ice, with a closed dark outline. Save as src/assets/images/sprite_avalanche_ram_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L4-D. Scenery plate: Mistveil Gorge (optional, look reference only)

- **Where used:** nowhere in the game. It is the style reference for the Mistveil Gorge map prompt later.
- **Must show:** a deep canyon seen from above at an angle: tall mossy gray-blue cliff walls down both sides, a waterfall pouring from the top-left rim into a pool, soft ribbons of mist drifting low across the canyon floor, wide open green ground in the middle. **No road, no rift, no Anchor, no towers, no creatures.**
- **Keep clear of:** dense fog over the middle (the later road and the camo "mist patches" need to stay readable), blue-white ground (see the color rule), the bottom-left corner.
- **Spec:** `src/assets/images/plate_w3_l4_mistveil_gorge_<number>.jpg`. 1400 x 782 JPG, under 250 KB.
- **Style:** the same 2.5D hand-inked World 3 style as the Stonewatch Pass map, cooler: the green is deeper and a little teal, the cliffs lean gray-blue, light is cool morning light. Clouds and mist are the only bluish-white areas.
- **Check it:** it looks like the same world as Stonewatch Pass but colder and wetter; the middle ground is plain open grass; no road anywhere.
- **Art request:**

```
Make a scenery reference painting for a level called Mistveil Gorge in a teen fantasy tower defense game. A deep gorge seen from above at an angle, in a 2.5D top-down hand-inked illustrated style with sunlit alpine terraces. Tall mossy gray-blue cliff walls on the left and right, a waterfall pouring from the top-left rim into a pool, thin ribbons of mist drifting low along the edges, and a wide open area of deep green grass across the middle. Cool morning light, a little teal in the greens. No road, no portal, no obelisk, no towers, no creatures, no text. Leave the bottom-left corner as plain grass or cliff. Keep the middle free of heavy fog. Save as src/assets/images/plate_w3_l4_mistveil_gorge_<number>.jpg, 1400 x 782 JPG, under 250 KB.
```

### [ ] W3-L4-E. Map: Mistveil Gorge (WAITS for the level brief)

- **Waiting on:** Claude's path design (a winding road along the gorge floor past the waterfall, length and coverage tuned to the Power Plan), the rift and Anchor positions, the no-build shapes, and where the mist patches go. Mist patches are likely drawn by code over the map (the camo rule is not in the engine yet), so the painting should carry only light mist at the edges and never fog over the road.
- **Will be made in:** the World sitting for this level, from the brief, with the plate above as its look reference. Do not start it from this list.
- **File name when made:** `src/assets/images/map_w3_l4_mistveil_gorge_<number>.jpg`, 1400 x 782, under 300 KB.

---

## Level 5: The Silver Crown

Reading lesson: all silent e patterns mixed, plus soft c and g and three-letter blends. Theme from the plan: a summit fortress, a crown of silver towers, the longest road in the world, fliers coming over the walls. New tower: Flak Cannon (anti-air only). New creatures: Storm Hawk and Ice Gargoyle (both fliers).

### [ ] W3-L5-A. Flak Cannon (tower sprite)

- **Where used:** The Silver Crown's new defender (planned code id `flak`, first at w3-l5, cost 120, hits fliers only with a big splash, specialties Storm Flak and Seeker Flak).
- **Must show:** a squat steel gun on a stone base with a **quad of short barrels tilted straight up at the sky**, a round shell drum on one side, a ring-shaped anti-air sight, and yellow-orange brass shell casings. A student should read "gun that shoots up".
- **Different from:** the Ember Cannon (a tall dark tower with a big glowing orange mouth), the Rail Turret (long cyan rails on a tripod) and the Archer Tower. So: **gray steel and brass** with **yellow** accents, **several upright barrels**, no big glowing mouth, no cyan.
- **Spec:** `src/assets/images/sprite_flak_cannon_<number>.jpg`. 512 x 512 JPG, white background, 40 to 100 KB. Front view, the same on the left and right, barrels pointing up. Fills about 85% of the square, roughly as tall as wide. Suggested size in game: 104 units tall.
- **Style:** World 3 tower look: stone base, brass bands, steel gun, one purple rift gem on the base as the family accent.
- **Check it:** at 64 pixels you see upright barrels and a drum; gray and yellow, not orange fire; it does not look like the Ember Cannon.
- **Art request:**

```
Make a game sprite of a Flak Cannon, an anti-aircraft defender tower for a teen fantasy tower defense game. A squat gray steel gun on a short stone base with brass bands: a cluster of four short barrels tilted straight up at the sky, a round shell drum on one side, a ring-shaped anti-air sight, and yellow brass shell casings, with one small purple rift gem on the stone base. Front view, the same on the left and right, nothing pointing sideways. Serious fantasy style, not cute. Hand-inked dark outline, painterly color. Roughly as tall as wide. Use gray, brass and yellow, with no cyan and no big orange glow. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_flak_cannon_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L5-B. Storm Hawk (creature sprite, flier, flock)

- **Where used:** new creature in The Silver Crown (code id `stormhawk`; 55 health, speed 2.8, flying, comes in flocks of 8 to 10). Intel card portrait too.
- **Must show:** a lean bird of prey with wings wide open, a hooked beak, yellow talons and a crest of crackling yellow-white lightning on the head and wing tips. It must read as a **bird and a flier** at a glance, and as a **flock member**: a bold, simple silhouette, because ten of them overlap on screen.
- **Different from:** the Rift Bat (purple bat) and the Spire Wyvern (gray leather-winged dragon). The Hawk has **feathers**, a **beak**, and a **slate-blue and yellow** color scheme.
- **Spec:** `src/assets/images/sprite_storm_hawk_<number>.jpg`. 512 x 512 JPG, white background, 25 to 70 KB. Faces **right**, wings spread in a gliding pose. Fills 90% of the square (it is drawn small, so it must be bold). Suggested size in game: 60 units tall (it flies, so the game also lifts it above the road).
- **Style:** slate-blue and gray feathers (about `#4A6A8C`), pale blue-gray belly (not white), bright yellow talons, beak and lightning, thin purple glow in the eyes for the rift family look.
- **Check it:** at 40 pixels you see a hawk shape with a yellow spark; the lightning is yellow, not white; the wings do not merge into a blob.
- **Art request:**

```
Make a game sprite of a Storm Hawk, a fast flying creature for a teen fantasy tower defense game. A lean hawk gliding with wings wide open, slate-blue and gray feathers, a pale blue-gray belly, a hooked yellow beak, yellow talons, glowing purple eyes, and a crest and wing tips of crackling yellow lightning. Facing right, side view, a bold simple silhouette that stays readable when small. Serious fantasy style, not cute, no blood. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; use pale blue-gray, never pure white, on the belly and a closed dark outline all around. Save as src/assets/images/sprite_storm_hawk_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L5-C. Ice Gargoyle (creature sprite, armored flier)

- **Where used:** new creature in The Silver Crown (code id `icegargoyle`; 260 health, speed 1.1, flying, armor 0.4, drawn a little bigger, size 1.2). Intel card portrait too.
- **Must show:** a stone gargoyle in flight, wings spread, feet dangling, with a horned head, a heavy brow and a stout body covered in **visible gray stone armor plates**, with a fringe of ice along the wing edges. It must read as a **flier** (wings out, feet hanging) and as **armored** (plates with edges).
- **Different from:** the Spire Wyvern (lean, leathery, long tail, purple veins), the Granite Shellback (turtle) and the Crag Troll (moss giant). The Gargoyle is **stocky with stone wings and horns, no long tail**, and has **blue-gray stone with ice**.
- **Spec:** `src/assets/images/sprite_ice_gargoyle_<number>.jpg`. 512 x 512 JPG, white background, 40 to 100 KB. Faces **right**. Fills 88% of the square. Suggested size in game: 88 units tall, the same as the Wyvern.
- **Style:** blue-gray granite (about `#6F8396`), darker slate plates, ice that is light blue-gray, pale blue glow in the eyes with a thin purple rift crack in the chest.
- **Check it:** at 64 pixels you see a winged stone creature with plates; it does not look like the Wyvern; the ice edges are blue-gray with a closed outline.
- **Art request:**

```
Make a game sprite of an Ice Gargoyle, an armored flying creature for a teen fantasy tower defense game. A stocky stone gargoyle in flight, wings spread wide and feet dangling, a horned head with a heavy brow and glowing pale blue eyes, a body covered in overlapping blue-gray stone armor plates, ice along the edges of the stone wings, a thin purple glowing crack in the chest, no long tail. Facing right, side view. Serious fantasy style, not cute, no blood. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; use light blue-gray, never pure white, for ice, with a closed dark outline all around. Save as src/assets/images/sprite_ice_gargoyle_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L5-D. Scenery plate: The Silver Crown (optional, look reference only)

- **Where used:** nowhere in the game. Style reference for the Silver Crown map prompt later.
- **Must show:** the top of a mountain summit with a ring of tall slender silver-gray stone towers like a crown, battlements and a ruined wall, deep blue banners, frost on the cliff edges and wall tops, and open green and gray-green ground in the middle. Clouds below and beyond. **No road, no rift gate, no Anchor, no towers for defense, no creatures.**
- **Keep clear of:** snow or ice covering the open ground in the middle (use warm cream or gray patches if any), the bottom-left corner.
- **Spec:** `src/assets/images/plate_w3_l5_silver_crown_<number>.jpg`. 1400 x 782 JPG, under 250 KB.
- **Style:** the World 3 look with the green a little cooler and silver-gray stone everywhere; light is high and clear.
- **Check it:** it reads as a fortress on a summit, silver and blue; the middle ground is open grass; no road.
- **Art request:**

```
Make a scenery reference painting for a level called The Silver Crown in a teen fantasy tower defense game. A mountain summit fortress seen from above at an angle, in a 2.5D top-down hand-inked illustrated style with sunlit alpine terraces. A ring of tall slender silver-gray stone towers like a crown around the edges, battlements and a ruined stone wall, deep blue banners, light frost on the cliff edges and wall tops only, and a wide open area of cool green and gray-green grass in the middle. White clouds below and beyond the edges. High clear light. No road, no portal, no obelisk, no defense towers, no creatures, no text. Leave the bottom-left corner as plain grass or cliff. Save as src/assets/images/plate_w3_l5_silver_crown_<number>.jpg, 1400 x 782 JPG, under 250 KB.
```

### [ ] W3-L5-E. Map: The Silver Crown (WAITS for the level brief)

- **Waiting on:** Claude's path design (the longest road in the world, fliers follow the trail so trail length counts for them too), rift and Anchor positions, no-build shapes, where the walls and gates sit relative to the road.
- **Will be made in:** the World sitting for this level, from the brief, with the plate as a look reference.
- **File name when made:** `src/assets/images/map_w3_l5_silver_crown_<number>.jpg`, 1400 x 782, under 300 KB.

---

## Level 6: Stormspire Keep (the World 3 boss level)

Reading: the silent e capstone. New tower: Flamethrower (Mr. Scott's idea, Dec 2, approved). The boss creature and its helper are **not yet decided**; see the next box.

### What is decided and what is open for the boss level

- **Decided:** the level name Stormspire Keep (Mr. Scott, Dec 6). The new defender is the Flamethrower (WORLD3-PLAN, Dec 2). The Rift Seal passage is "The Rift Froze" (Dec 6), a short story about a rift that spun, froze and broke like ice, which fits a frost boss.
- **Planned, not approved by Mr. Scott:** `src/balance/planned/plannedCreatures.ts` and `docs/ARSENAL.md` plan **The Frostfang Wyrm** (a flying boss, 2200 health, speed 0.6, armor 0.4, resists slows) and the **Frost Witch** (a helper that shields other creatures, 180 health). These names and numbers exist only in the Balance Lab plan. `WORLD3-PLAN.md` says the boss and its map "get planned after Level 5 is built". `ARSENAL.md` also lists a "Frost Cannon" as the boss defender, but Mr. Scott chose the Flamethrower instead, so ignore the Frost Cannon.
- **Open:** whether the Wyrm and the Witch are the final choice. Two sprites (L6-B and L6-C) are written for them. Make them only after Mr. Scott says yes to the Wyrm and Witch (one line to Claude is enough). The art carries no names, so a yes costs nothing, and a no costs two sprites.
- **Also open:** the boss map's layout, and whether the Rift Seal needs any picture. Claude's view: **the Rift Seal needs no art.** It is a reading screen made from text (the passage and two questions) that freezes the battle. A decorative seal emblem can be added by code later if Mr. Scott wants one.

### [ ] W3-L6-A. Flamethrower (tower sprite)

- **Where used:** the boss level's new defender (planned code id `flame`, first at w3-l6, cost 125, short-range cone of fire, ground only, specialties Firestorm and Blue Flame). On the tower bar, Loadout, Level Report and map.
- **Must show:** a low steel platform on a stone base with **two upright fuel tanks** (red-brown with brass bands), a thick hose running to a **wide flared nozzle** pointing up and toward the viewer with a **small blue-and-orange pilot flame** at its tip. The tanks and the flared nozzle are what a student reads as "flame".
- **Different from:** the Ember Cannon, which is the biggest risk: it is a tall dark tower with a large glowing orange cannon mouth. So the Flamethrower must **not** have a round cannon barrel or a big orange glow. Use **two tanks, a hose and a flared nozzle**, with the flame small and bright, and keep the whole shape squat and wide-shouldered, not a tall tower. It must also differ from the Acid Sprayer (green tanks, brass spout): use red-brown tanks and a flame, not green liquid.
- **Spec:** `src/assets/images/sprite_flamethrower_<number>.jpg`. 512 x 512 JPG, white background, 40 to 100 KB. Front view, the same on the left and right, nozzle straight up. Fills 85% of the square and is made roughly as tall as wide (add tank height) so the 28 pixel button picture stays large. Suggested size in game: 100 units tall.
- **Style:** the World 3 tower look: stone base, brass bands, one purple rift gem on the base, red-brown tanks, small flame in orange, yellow and a blue core.
- **Check it:** at 64 pixels you see two tanks and a flared nozzle with a small flame; it does not look like the Ember Cannon or the Acid Sprayer; flame colors have a closed outline.
- **Art request:**

```
Make a game sprite of a Flamethrower defender tower for a teen fantasy tower defense game. A squat steel platform on a short stone base with brass bands: two upright red-brown fuel tanks with brass bands, a thick hose running to a wide flared brass nozzle pointing up toward the viewer, with a small bright pilot flame in orange and yellow with a blue core at the nozzle tip, and one small purple rift gem on the stone base. Front view, the same on the left and right, nothing pointing sideways. It must not look like a cannon: no round barrel and no big glowing orange mouth. Serious fantasy style, not cute. Hand-inked dark outline, painterly color. Roughly as tall as wide. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_flamethrower_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L6-B. The Frostfang Wyrm (boss sprite) (WAITS for Mr. Scott's yes on the boss)

- **Where used:** the World 3 boss (planned code id `frostwyrm`, flying boss). Shown big on the map, with a boss ring on its intel portrait. Frost-themed: its look is meant to fit the Rift Seal story of a rift that froze.
- **Must show:** a large flying serpent-dragon with a long body in a curve, huge ice-blue wings with dark navy edges, a **crown of ice spikes** on the head, large ice-crystal fangs and a visible cold breath. It must look **bigger and more dangerous than every regular creature**, with more detail, and it flies.
- **Different from:** the Spire Wyvern (gray-silver leathery, purple veins) and the Ice Gargoyle (stocky stone). The Wyrm is **long and serpent-like**, **blue and navy** with **ice**, and has the **crown of spikes**. It also differs from the older bosses (the Thorn King and the Iron Warden are ground giants).
- **Spec:** `src/assets/images/sprite_frostfang_wyrm_boss_<number>.jpg` (follows `sprite_thornking_boss_...` and `sprite_iron_warden_boss_...`). 512 x 512 JPG, white background, 60 to 120 KB. Faces **right**. Fills 92% of the square. Suggested size in game: 130 units tall, like the other bosses.
- **Style:** mid blue scales (about `#3E6EA8`) with dark navy edges and plates; ice and frost in light blue-gray, never pure white; purple rift glow in the eyes and a thin glow in the chest scales as the family accent.
- **Check it:** at 90 pixels you see a big winged serpent with a crown of spikes; it looks like a boss; it does not look like the Wyvern; frost areas are closed by dark outline so nothing white leaks.
- **Art request:**

```
Make a game sprite of the Frostfang Wyrm, the boss of a teen fantasy tower defense world, a large flying ice serpent-dragon. A long serpentine body in a graceful curve, huge ice-blue wings with dark navy edges, mid-blue scales with dark navy plates, a crown of tall ice spikes on its head, large ice-crystal fangs, a visible plume of cold breath, glowing purple eyes and a faint purple glow in the chest scales. Much bigger and more detailed than a normal creature, menacing and serious, not cute, no blood. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; use light blue-gray, never pure white, for frost, with a closed dark outline all around. Save as src/assets/images/sprite_frostfang_wyrm_boss_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L6-C. Frost Witch (creature sprite) (WAITS for Mr. Scott's yes on the boss)

- **Where used:** the boss level's helper creature (planned code id `frostwitch`; 180 health, speed 1.1, gives shields to other creatures). The shield bubble itself is drawn by code. Intel card portrait too.
- **Must show:** a tall, gaunt sorceress floating just above the ground in a long tattered pale-blue and indigo robe, a **silver ice mask** over her face, a tall crown of ice spikes, ice shards orbiting her, and one open palm raised with a glowing blue rune (the "I give shields" cue). **No staff.**
- **Different from, and this matters:** the **Rift Warden**, the player's hero, is also a hooded woman with a cyan crystal staff. So the Witch must look clearly like an enemy: ice mask, spiked crown, orbiting shards, no staff, no red hair, no teal coat, floating pose. She also must not look like the Shrieker (a dark hooded reaper with a staff and gold orb) or the Gale Wraith (a pale blue hooded ghost): this one has a **masked face and crown, and a solid robe**.
- **Spec:** `src/assets/images/sprite_frost_witch_<number>.jpg`. 512 x 512 JPG, white background, 40 to 100 KB. Faces **right**. Fills 90% of the square (tall, narrow is fine). Suggested size in game: 90 units tall, like the Shieldbearer.
- **Style:** indigo and slate-blue robe (about `#3B4A8A`) with light blue-gray trim (no pure white), silver mask, blue rune glow, thin purple rift glow in the eyes.
- **Check it:** at 64 pixels you see a masked, crowned floating figure with shards and a raised glowing hand; she does not look like the Warden; no staff; no white leaking from the robe trim.
- **Art request:**

```
Make a game sprite of a Frost Witch, an enemy support sorceress for a teen fantasy tower defense game. A tall gaunt figure floating just above the ground in a long tattered indigo and slate-blue robe with light blue-gray trim, a silver ice mask over her face, a tall crown of ice spikes, ice shards orbiting her, and one open palm raised with a glowing blue rune. No staff. No red hair, no teal coat, no hood. Menacing and serious, not cute, no blood, nothing childish. Facing right, side view. Hand-inked dark outline, painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text; use light blue-gray, never pure white, for trim and ice, with a closed dark outline all around. Save as src/assets/images/sprite_frost_witch_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W3-L6-D. Scenery plate: Stormspire Keep (optional, look reference only; WAITS for the boss yes)

- **Where used:** nowhere in the game. Style reference for the boss map prompt later.
- **Must show:** a ruined keep on a lightning-struck stone spire, seen from above at an angle: broken dark-gray battlements, tall thin spires with storm light on their tips, heavy purple-gray storm clouds with distant lightning, a faint ice-blue frost on the rock edges, and open ground in the middle that is a mid-tone gray-green, readable and not black. **No road, no rift gate, no Anchor, no creatures.**
- **Keep clear of:** a dark map where towers would be hard to see (the ground in the middle must stay a mid tone), snow-white or blue-white ground (color rule), the bottom-left corner.
- **Spec:** `src/assets/images/plate_w3_l6_stormspire_keep_<number>.jpg`. 1400 x 782 JPG, under 250 KB.
- **Style:** the World 3 look at dusk: the green is dim and gray, the stone is dark slate, the sky is purple-gray with lightning glow. It should feel like the end of the world, a step darker and more serious than Levels 4 and 5.
- **Check it:** moodier than the other plates but you can still see the ground plainly; no road.
- **Art request:**

```
Make a scenery reference painting for a boss level called Stormspire Keep in a teen fantasy tower defense game. A ruined keep on a lightning-struck stone spire seen from above at an angle, in a 2.5D top-down hand-inked illustrated style. Broken dark-gray battlements, tall thin spires with storm light on their tips, heavy purple-gray storm clouds with distant lightning, a faint ice-blue frost on the rock edges only, and a wide open area of dim gray-green ground in the middle that is a clear mid-tone, not black. No road, no portal, no obelisk, no defense towers, no creatures, no text. Leave the bottom-left corner as plain ground or cliff. Save as src/assets/images/plate_w3_l6_stormspire_keep_<number>.jpg, 1400 x 782 JPG, under 250 KB.
```

### [ ] W3-L6-E. Map: Stormspire Keep (WAITS for the level brief and the boss decision)

- **Waiting on:** the boss decision, Claude's path design (a boss level needs room for a long final fight and a clear spot for the boss to arrive; the Power Plan adds a closest-call measure on boss waves once the Rift Seal is in), rift and Anchor positions, and the no-build shapes.
- **Will be made in:** the World sitting for this level, from the brief, with the plate as a look reference.
- **File name when made:** `src/assets/images/map_w3_l6_stormspire_keep_<number>.jpg`, 1400 x 782, under 300 KB.

---

## Things that need no art (so nobody makes them by mistake)

| Item | Why none is needed |
|---|---|
| Tower upgrade looks | The game scales the tower and adds star dots. |
| Specialty looks (Beacon Lens, Hunter Lens, Storm Flak, Seeker Flak, Firestorm, Blue Flame) | No separate pictures. If Mr. Scott wants a visible difference later, the World prompt adds a code overlay or tint. |
| Shots, flames, beams, rings, hit sparks, death bursts, mist patches | Drawn by code in the World prompt. |
| Tower bar button, Loadout card and Level Report pictures | They reuse the tower sprite. |
| Rift Intel card pictures | They reuse the creature sprite. |
| Map thumbnails for the title cards | The title screen shows the level's own map as the backdrop. |
| Rift Seal screen | A text reading screen. No picture needed. |
| Cutscenes | Paused until the build is done. |

## Tally

| Kind | Count | Make now? |
|---|---|---|
| Tower sprites (Sentinel Lens, Flak Cannon, Flamethrower) | 3 | Yes |
| Creature sprites, decided (Mist Stalker, Avalanche Ram, Storm Hawk, Ice Gargoyle) | 4 | Yes |
| Boss level creature sprites, planned (Frostfang Wyrm, Frost Witch) | 2 | After a yes from Mr. Scott on the boss |
| Scenery plates (optional look references) | 3 | Levels 4 and 5 now; Level 6 after the boss yes |
| Finished maps | 3 | No, they wait for each level's brief |

Total in the bank when done: 9 sprites and 3 optional plates (12 files, about 1.5 MB), plus 3 maps made later.
