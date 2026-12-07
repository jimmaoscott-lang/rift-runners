# S-137: Mistveil Gorge waves and balance (prewritten data)

Written and tested by Claude on Studio ff62a62 (S-135 map synced) with S-134 and S-136 applied. Apply after S-134.

## What it does
- Mistveil Gorge (W3-L4) gets its own seven waves. They start from Skyreach Bridge's tuned waves; Rime Hound packs and Crag Trolls become Mist Stalkers and Avalanche Rams. Wave 2 ends with one Mist Stalker alone (the scout). Waves 3 to 6 add 3, 5, 6 and 8 Stalkers and 2 or 3 Rams. Wave 7 closes with a rush of 6 Stalkers at 20 seconds.
- Health scale: Easy 0.32, Normal 0.44, Hard 0.33, Expert 0.355 (was 0.34, 0.49, 0.31, 0.38, borrowed). Start crystals stay 520.
- The Silver Crown and Stormspire Keep copy Mistveil Gorge's settings, so edit 2 pins them to the waves and balance they already had. Checked: every level other than W3-L4 has the same data as before except the Lens in the World 3 tower lists (S-134).

## Robot results (Lab rules with S-136 camo, 4 rolls: seeds 101, 202, 303, 404)

| Difficulty | Scale | Lab best plan wins | Lab Anchor | Ramp Anchor target | Random plans win |
|---|---|---|---|---|---|
| Easy | 0.32 | 100, 100, 100, 100 | 100, 82, 94, 100 (avg 94) | 95 | 74 |
| Normal | 0.44 | 100, 100, 100, 100 | 98, 100, 88, 100 (avg 96.5) | 92.5 | 31 |
| Hard | 0.33 | 100, 80, 100, 100 | 94, 72, 92, 95 (avg 88) | 84.5 | 6 |
| Expert | 0.355 | 100, 100, 100, 80 | 90, 92, 91, 68 (avg 85) | 78.5 | 2 |

Normal at 0.46 gave a wider spread (Anchor 65 to 95), so 0.44 stays: a little easy for a first play. Hard and Expert sit a few points easy of the ramp on purpose for the first playtest.

**Random plans win is far below the old Lab targets** on every difficulty. Skyreach Bridge (W3-L3, built and tuned) shows the same gap on this build (24 vs 60 on Normal, 10 vs 46 on Hard), so it is the old target, not this level. Camo makes unplanned defenses lose: a defense with no Lens cannot touch the Stalkers. That is the lesson of the level. Fix round 4 and the Power Plan lock decide the targets.

Seed 101 (what Mr. Scott's Lab shows): Easy 100W/100A, Normal 100W/98A, Hard 100W/94A, Expert 100W/90A.

## Tested
- Lint and build pass with S-134, S-136 and this applied to ff62a62.
- The level's waves equal the tested wave file (`tools/studio-tests/w3l4_waves_s137.js`) exactly.
- Every other level's data unchanged (compared with 08c2f1a, map and tower-list fields aside).

## Not tested
- A person playing it. Audio. The look of hidden Stalkers in a full wave.
