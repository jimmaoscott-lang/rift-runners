# S-164: Saltglass Shore's waves and draft health

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e11ea87 plus S-159 to S-163 (with a stand-in for S-162). Nothing was pushed to the Studio. One edit, placed after the level entry so it does not touch S-162's map lines.

## What it sets
- Start 580 crystals (World 4). Seven waves from the brief (`tools/power-plan/step8w4/waves_final.json`), each labeled for the Lab: Wave 1 from the west rift only, Wave 2 from the new rift only, Waves 3 to 7 from both (each group alternates). Flocks trimmed to 18% fliers. No boss, no breather.
- **Draft health:** Easy 0.11, Normal 0.23, Hard 0.265, **Expert 0.25** (the brief said 0.265). Final health comes at stage 6 on AI Studio's traced roads with the 16-seed rule 3 check and the Golem killbox check.

## Why Expert moved (stage 2 rebase, Test 82 problem 4)
The brief was measured before the Studio's Dec 10 Lab fix (bc558cd: the Flamethrower no longer counts as air cover). On the current Lab the real level gives exactly the brief's own setup result, and Expert at 0.265 came out well under target:

| Expert health | Mix score (target 0.79) | Random plans win | Good plan win / Anchor | Best plan win / Anchor |
|---|---|---|---|---|
| 0.265 | 0.46 | 4% | 60 / 26 | 100 / 99 |
| 0.25 | 0.84 | 5% | 100 / 59 | 100 / 100 |
| 0.24 | 0.90 | 6% | 100 / 69 | 100 / 95 |
| 0.22 | 1.05 | 10% | 100 / 89 | 100 / 97 |

The other three hold on the real level (2 Lab seeds): Easy 1.54 (target 1.74; brief 1.46), random 57%, good 100/93; Normal 1.23 (1.19), random 32%, best 100/100, Rail 56% of best-plan damage; Hard 0.70 (0.66), random 6%, good 80/47, best 100/95.

## Tests
- Lint passes; `s161_163_164.test.ts` checks the waves equal the brief file (paths and labels), the health, start 580, 7 waves, no per-difficulty waves or count scale.
- Browser (`s161_164_shore.py`): Wave 1 from the west only, Wave 2 from the new rift only, Wave 3 alternates in every group.
