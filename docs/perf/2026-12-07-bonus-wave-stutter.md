# Stutter in Mistveil Gorge (W3-L4, Expert), bonus waves: findings

Build tested: Studio commit eee5484, scratch copy only (the real repo was not touched).
Setup used for every run: 1366x768, Expert, 2x speed, headless Chromium, canvas 1022x697.
Defense: 3 Rail (Lv3), 2 Frost (Lv3), 2 Tesla (Lv3), Acid, Archer, Lens (all Lv3).
The Gravity tower could not be placed by my script, so it is missing. Anchor HP was set very high so the wave could not end the level.
Waves were started by setting the engine's wave counter and calling `callWave()`. For bonus waves the script sets `bonusActive` and `bonusWave` first. "mid" is wave 4 and "last" is wave 7, the last regular wave.
"bonus1" and "bonus3" are Bonus Waves 1 and 3.

## Short answer

The stutter is a drawing cost, not a simulation, React or memory problem.
The biggest cause is `ctx.filter` on creature sprites. Every Frost-frozen creature, and every creature that was just hit, is drawn with a canvas colour filter, and that costs about 2 to 3 ms per creature per frame.
Frost Totems freeze most of the wave, and Rails hit up to 3 creatures per shot, so a winning build puts a large share of the creatures into a filtered state at the same moment.
Bonus waves have more and tougher creatures (count x1.16 to x1.48, HP x1.4 to x1.9), so more of them are on screen and filtered at once.
Replacing the per-draw filter with a one-time pre-tinted copy of each sprite changes nothing the player sees. It cut the worst render frame from about 100 ms to about 12 ms in the test.

Caveat: the headless machine rasterizes the canvas in software, so absolute numbers are worse than on a PC with a GPU. The ranking of causes and the before/after ratios are what to trust. I could not test a real GPU or a real Chromebook.

## Frame-time tables (requestAnimationFrame gaps, ms)

The test ran at 2x speed. A healthy frame is 16.7 ms (60 fps).
"Over 33" means a frame slower than 30 fps. "Over 50" means a visible hitch.
Counts are the maximum seen during the run.

### Original build

| CPU | Scenario | Run time | Frames | Median | p95 | Over 33 | Over 50 | Worst | Max creatures | Max particles | Max explosions |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | mid wave (4) | 10 s | 592 | 16.7 | 33.3 | 1 | 1 | 50 | 8 | 231 | 12 |
| none | last regular (7) | 16 s | 637 | 16.7 | 66.7 | 123 | 79 | 83 | 22 | 342 | 28 |
| none | bonus 1 | 13 s | 526 | 16.7 | 50.0 | 94 | 22 | 67 | 15 | 328 | 19 |
| none | bonus 3 | 47 s | 649 | 33.4 | 183.3 | 317 | 292 | 233 | 51 | 402 | 28 |
| 4x | mid | 17 s | 232 | 66.7 | 149.9 | 187 | 150 | 317 | 9 | 235 | 15 |
| 4x | last | 54 s | 321 | 100.1 | 383.4 | 281 | 242 | 533 | 23 | 343 | 27 |
| 4x | bonus 1 | 42 s | 295 | 133.4 | 283.3 | 271 | 253 | 367 | 17 | 340 | 23 |
| 4x | bonus 3 | 78 s | 227 | 266.6 | 766.6 | 208 | 203 | 933 | 48 | 381 | 28 |
| 6x | mid | 23 s | 229 | 100.0 | 183.3 | 218 | 190 | 417 | 9 | 253 | 12 |
| 6x | last | 73 s | 232 | 316.7 | 583.3 | 231 | 225 | 683 | 22 | 351 | 28 |
| 6x | bonus 1 | 61 s | 280 | 216.7 | 383.4 | 274 | 268 | 450 | 17 | 342 | 28 |
| 6x | bonus 3 | 86 s | 191 | 433.2 | 1000 | 189 | 182 | 1083 | 41 | 356 | 28 |

Other live counts at the peak of each run: rings 11 to 40, floating texts 25 to 80, lightning arcs 7 to 19, projectiles 1 to 3.
Craters, crystal decals and bloom shards stayed at 0.
The number of React state updates from the engine was about 6.5 per second when running smoothly and fell with the frame rate (3.1 per second in the worst unthrottled run, 0.7 per second at 6x).

### With the sprite-tint cache (scratch copy only)

| CPU | Scenario | Run time | Frames | Median | p95 | Over 33 | Over 50 | Worst |
|---|---|---|---|---|---|---|---|---|
| none | last | 14 s | 903 | 16.7 | 16.8 | 1 | 0 | 50 |
| none | bonus 3 | 20 s | 1266 | 16.7 | 16.7 | 1 | 1 | 50 |
| 4x | last | 16 s | 357 | 50.0 | 66.8 | 202 | 91 | 300 |
| 4x | bonus 3 | 29 s | 433 | 66.7 | 100.0 | 370 | 308 | 300 |
| 6x | last | 23 s | 319 | 66.7 | 116.7 | 297 | 233 | 467 |
| 6x | bonus 3 | 43 s | 420 | 116.6 | 150.0 | 418 | 402 | 500 |

Unthrottled, the stutter is gone: bonus 3 went from p95 183 ms to 16.7 ms, and frames over 50 ms went from 292 to 1.
At 4x and 6x it is 4 to 7 times better but still not smooth.
Medians of 50 to 117 ms are about 10 to 20 fps, which is playable but not good.
So a throttled Chromebook needs the second-tier fixes below as well.

Waves also finish about half as fast in wall-clock time with the fix (bonus 3 took 47 s, then 20 s).
In the original, the loop caps each step at 0.05 s (`const rawDt = Math.min(0.05, ...)`, line 2590).
Once a frame takes longer than 50 ms, the game runs slower than real time, so the wave drags on and the player sits in the lag longer. This makes the stutter feel worse.

## Where the time goes (evidence)

1. **JavaScript is not the problem.**
   The CDP profile during bonus 3 (unthrottled) showed 96.1% of time in "(program)" (native canvas rasterizing), 1.3% idle and no JS function over 0.2%.
   Timing wrappers around the engine calls gave an average of 0.43 ms for `stepSimulation`, 0.06 ms for `stepEffects`, 1.57 ms for the JS part of `render` and 0.01 ms for `emitSnapshot` (all averaged per frame).
   React re-renders from `setSnap` (App.tsx line 678, about 7 per second) did not appear in the profile at all.

2. **Frozen render benchmark** (the script stops the simulation at a peak moment: 30 creatures, 25 explosions, 330 particles, then re-renders the identical frame 40 times and forces a pixel readback so the raster cost is counted).
   Original build, bonus 3 peak, unthrottled, ms per frame:

   | Change | ms per frame |
   |---|---|
   | Baseline | 92 to 101 |
   | Ignore `ctx.filter` | 12 |
   | Skip all creature sprites | 10 |
   | Skip all effects together (explosions, particles, rings, arcs, floating text) | 100 (no change) |
   | Skip only explosions, particles, texts, rings, arcs, Lens ring, portal/camp, one at a time | 99 to 107 (no change) |
   | Ignore `shadowBlur` | 103 (no change) |
   | Ignore `'lighter'` blend | 106 (no change) |
   | Skip everything except the map | 1.9 |

3. **Which filter.** With 21 frozen, 22 slowed and 13 hit-flashing creatures on screen, ignoring only the hit-flash filter saved 45 ms, ignoring only the frozen filter saved 34 ms, and ignoring the slowed, corrode or dash filters saved about 0. The frozen and hit-flash filters (the two highest-priority ones) are the cost. Each filtered creature costs roughly 2.4 ms.

4. **After the fix** the same frame costs 12 ms. The remainder at 4x CPU (62 ms) breaks down as: map and base layers about 10, creature sprites about 18, effects about 22 (all effects together).
   Of the effects, explosions are about 6 ms, `shadowBlur` on lightning arcs about 10 ms (noisy, and about 0 unthrottled), particles about 3 ms, rings about 3 ms and arcs about 3 ms.

## Ranked causes

### 1. `ctx.filter` on creature sprites (very high confidence this is the main cause here, about 85% of frame cost)

Lines 5422 to 5436 of `src/game/CanvasBattleEngine.ts`, in `drawCreatureSprite`.
The code sets `ctx.filter` to `brightness(1.85) saturate(1.4)` (hit flash), `hue-rotate(155deg) brightness(1.35) saturate(1.5)` (frozen), the corrode filter, the slowed filter or the dash filter, then calls `ctx.drawImage(sprite.canvas, ...)` at line 5434 and resets the filter.
Chrome runs each filtered draw through a separate filter pass on the sprite, per creature, per frame, and the cost scales with the number of creatures that are frozen or just hit.
That explains why Frost-heavy and Rail-heavy builds suffer: nearly every creature is frozen, and Rails create 1 to 3 hit flashes per shot.
It also explains why the mid wave is fine and bonus waves are not, and why the bonus-3 wave (51 creatures) is the worst.
I am sure about the headless result. On the teacher's GPU PC the absolute cost is probably lower, but this is the only part of the draw code that is that expensive per creature, so I rate it likely (about 70%) to be the cause of the same stutter there, and certain for Chromebooks, which spend far more time on the CPU side.

**Fix (no change to what the player sees).** Pre-tint once. Add a cache keyed by (sprite canvas, filter string) holding an offscreen canvas made by drawing the sprite once with that filter. At line 5434, draw the cached canvas instead of setting `ctx.filter`.
There are only about 5 filter strings and about 20 sprites, so at most about 100 small canvases (each sprite is at most 320 px) and a one-time cost per combination.
My scratch change is in `/tmp/claude-0/s/054731097176/scratchpad/perf/tint_cache_experiment.diff` (about 40 lines: a `getTintedSprite(src, filter)` helper with a `WeakMap` cache, plus replacing the filter block).
The pixels differ only in anti-aliasing at sprite edges. Do the same for `drawCreatureCrystals` if it draws a filtered sprite (it takes `sprite.canvas` as a parameter and does not set a filter, so it needs nothing).
The preview-only filter at line 4807 (placement ghost) is a single draw and can stay.

Measured: bonus 3 unthrottled p95 183 ms to 16.7 ms, frames over 50 ms 292 to 1.

### 2. Frame-time spiral from the 0.05 s step cap (medium confidence as a contributor, certain it exists)

Line 2590: `rawDt = Math.min(0.05, ...)`, and the step is multiplied by speed (`stepSimulation(rawDt * this.speed)`).
When a frame takes more than 50 ms the game stops keeping up with real time, so a slow wave lasts longer and spawns overlap more. This lengthened bonus 3 from 20 s to 47 s of wall-clock time.
It is not a cause on its own. It makes cause 1 and cause 3 worse.
**Fix:** none needed once cause 1 is fixed. If frame times stay bad on weak devices, the "low graphics" mode below should remove the need.
Do not raise the cap: bigger steps could make towers skip creatures.

### 3. Effect drawing cost under load (second tier; matters mainly on throttled CPUs)

After cause 1 is fixed, effects are about a third of the remaining frame time at 4x CPU:
- `drawLightningArcs` (line 5826): two strokes per arc with `shadowBlur` 14 and 6 (lines 5840 and 5850). Up to 19 arcs live at once. Each Rail shot creates 2 arcs. `shadowBlur` is a known slow path in canvas. It measured about 10 ms at 4x CPU in a noisy test and 0 unthrottled.
- `drawExplosions` (line 6145): up to 28 explosions, each with 3 to 8 radial-gradient lobes drawn with `'lighter'` blending, plus a flash gradient. Cap is 28 at line 2393. Rail shots create 1 + one per hit target, so Rails with Pierce fill the cap quickly. About 6 ms at 4x CPU.
- `drawParticles` (line 6230): cap 340 (line 2358), one `save()`/`restore()` per particle. About 3 ms at 4x CPU. Could be cheaper by not calling `save`/`restore` per particle.
- `drawRings` (line 6209) and `drawFloatingTexts` (line 6315, `strokeText` plus `fillText` for up to 80 texts): about 3 ms each at 4x CPU.

**Fixes that change nothing the player sees:** (a) draw each arc glow as a wider translucent stroke instead of `shadowBlur` (nearly identical look); (b) remove `save()`/`restore()` per particle and set the state only when it changes.
**Fixes that need a "Low graphics" setting** (visibly different): cap explosions at about 10 and particles at about 120, skip the explosion flash bloom, use 1 to 2 lobes per explosion, turn off hit-flash rings for the 2nd and 3rd pierce targets. The engine already has `focusMode` (cap 90 particles, smaller and fewer lobes, no shake, no crystal decals), so the simplest route is to let "Low graphics" turn that on automatically.

Evidence: the skip tests in the frozen bench (at 4x, skipping all effects took the frame from 62 ms to 40 ms).

### 4. Things I checked and ruled out

- **Growing arrays or leaks:** none. Particles cap at 340, explosions at 28, craters at 14, crystal decals at 18. Rings, arcs and floating texts expire in under 1 s. The maxima I saw were 40 rings, 19 arcs, 80 floating texts. Craters, decals and shards stayed at 0 in this level.
- **Listeners added per frame:** none. `bindEvents` adds 5 listeners once (lines 658 to 662).
- **Offscreen canvas recreation per frame:** none in the draw path. The only `createElement('canvas')` calls are the one-time terrain mask (line 796) and sprite loading.
- **S-134 camo ring code:** `drawPads` Lens rings and the `canTarget` alpha: skipping `drawPads` changed nothing (about 0 ms). `getLensRings` runs once per simulation step with 1 Lens, which is trivial. The camo fade (`globalAlpha = 0.35`) is cheap.
- **Text measurement per frame:** `measureText` is only used in placement-preview and badge code, not in the wave hot path.
- **React:** about 7 `setSnap` updates per second, no measurable cost in the profile.
- **Simulation:** 0.43 ms per frame including 3 Rails with piercing beams and the target sorting.

## Proposed changes, in order

1. Pre-tinted sprite cache in `drawCreatureSprite` (cause 1). Invisible to the player. Biggest win by far. Needs one new prompt for AI Studio. Because it touches graphics code, AI Studio should write it, and the diff above can be pasted as a reference or described in plain words.
2. Replace `shadowBlur` in `drawLightningArcs` with a wider translucent stroke. Invisible (tiny look change at most).
3. Remove per-particle `save()`/`restore()` and cut cheap redundant state writes in `drawParticles` and `drawRings`. Invisible.
4. Add a "Low graphics" option (Settings, teacher-set or auto-detected from frame time) that turns on `focusMode`-style caps and trims explosions. This changes what the player sees, so it should be optional.
5. Consider auto-switching to "Low graphics" when the 30-frame average exceeds 40 ms, so students on weak Chromebooks are covered without any teacher action.

## What I could not check

- A real GPU or a real Chromebook. Absolute numbers on the teacher's PC will be smaller. The ranking and the before/after ratio are the evidence.
- Audio cost (the headless browser has no sound).
- The Gravity tower and the Rift Crystal Launcher, which my script did not place. Both draw an explosion or ring, which is already in the effects numbers.
- Whether a student's hit-flash filter looks identical after caching. I checked the build and counts, but I did not compare screenshots pixel by pixel.

## Files in this folder

- `measure.py` plays a scenario and records frame times and live counts. Usage: `python3 measure.py <cpu rate> <mid|last|bonus1|bonus3> <max seconds> [tag]`.
- `matrix.sh` and `matrix2.sh` run all the scenarios.
- `profile.py` runs the CDP profiler plus timing wrappers.
- `bench.py` and `bench2.py` are the frozen-frame render benchmarks (the one that isolates each cost).
- `w3l2_open.py` is the copy of the opening helper, with the port changed to 8772.
- `res_*.json` and `log*.txt` are the raw results.
- `tint_cache_experiment.diff` is the scratch fix.
