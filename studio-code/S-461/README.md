# S-461: the Loadout window in groups

Written and tested by Claude (Dec 26, 2026) on a scratch copy of Studio 0aa880a. Mr. Scott asked for the Loadout to be arranged by weapon type.

| File | What to do |
|---|---|
| `loadoutGroups.ts` | New file. Copy it whole to src/data/loadoutGroups.ts |

The groups, in order: Light (Laser Turret, Prism Tower, Orbital Laser, Ion Beam, Photon Cannon), Blast (Ember Cannon, Flak Cannon, Flamethrower, Tide Mortar, Rocket Launcher, Plasma Cannon, Missile Silo), Zap (Tesla Spire, Drone Bay, Arc Lance), Shots (Archer Tower, Rail Turret, Harpoon Gun, Phase Sniper), Slow (Frost Totem, Rift Crystal Launcher, Net Boat, Cryo Cannon, Chrono Tower), Acid (Acid Sprayer, Gamma Ray), On the road (Spike Pit, Stone Golem, Gravity Snare, Poison Fog, Shock Trap, Sonic Cannon), See hidden (Sentinel Lens, Radar Tower).

The look of the window (headings, spacing, colors) is AI Studio's. `groupLoadout(ids)` gives the groups to draw: empty groups are left out, and a defender with no group shows under "More" so it can never vanish.

Tests: lint passes with the file in; `tools/studio-tests/s461/s461.test.mts` 9 of 9 (all 34 defenders in exactly one group; every road defender in "On the road"; "Light" is exactly the defenders whose hit counts as light, plus the Photon Cannon).
