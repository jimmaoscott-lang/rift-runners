# S-134: Sentinel Lens, camo rule, Mist Stalker, Avalanche Ram

Built and tested on a scratch copy of the Studio at commit 08c2f1a. Nothing was pushed. The real Studio checkout was not touched.

## What it does
- New defender `lens` (Sentinel Lens), added to World 3 Level 4. It shoots like an Archer (ground and air). Numbers are copied exactly from `plannedDefs.ts`: cost 90, upgrades 60 and 95, levels 6 / 8.64 / 12 damage at range 8.0, Beacon Lens 12 dmg range 10.5 (150), Hunter Lens 40 dmg range 10.0 rate 0.8 (150). It has `detects: true`.
- Camo rule. A creature with `camo: true` can only be TARGETED by a defender while it is inside the ring of at least one Lens (any Lens, not only the shooter). The ring equals that Lens's current attack range, so Beacon is bigger. Everything lives in one small helper file, `src/game/camo.ts` (`isTargetable`), reached through one engine method `canTarget(cr)`. Every place a tower picks a target calls `canTarget`: archer/lens, ember, acid, foam, Tesla beam (new pick and the kept lock), Tesla chain (first target and every hop), rail (first target).
- Hunter Lens: after the normal priority sort, camo targets move to the front (stable, so First/Last/Strong still applies inside each group).
- Mist Stalker `miststalker` (camo) and Avalanche Ram `avalancheram` use the planned numbers exactly. The Ram's `slowResist` 0.5, `gravityResist` 0.8 and `armor` 0.45 already had engine support (Frost, Spike, Gravity, foam, armor all read those fields). No new engine support was needed.
- Banked sprites wired in `sprites.ts` (same white-cutout path as foam and rime hound). Intel cards (English and Spanish) for both creatures, Spanish defender text for the Lens, Target buttons (First/Last/Strong) for the Lens in the popup.
- Placeholder look, all marked `// S-134 look: AI Studio may restyle`: camo creatures drawn at 35% opacity when outside every ring; a faint dashed ring around every placed Lens. The normal range circle that every tower already shows when selected or when hovering a pad while placing works for the Lens with no change.

## Files and edit counts (FIND/REPLACE files, each FIND verified to appear once)
- `src/game/CanvasBattleEngine.ts`: 17 edits
- `src/data/level1.ts`: 8 edits (types, `detects` and `camo` fields, DEFENDERS lens, ALL_DEFENDER_ORDER, CREATURES x2, W3_LEVEL4 defenders)
- `src/game/sprites.ts`: 4 edits
- `src/data/intel.ts`: 1 edit
- `src/data/ellSpanish.ts`: 1 edit
- `src/components/BattleHUD.tsx`: 1 edit
- New whole file: `src/game/camo.ts` (also in this folder as `camo.ts`)
- `S-134.patch` is the full git diff (includes camo.ts).
- Applying the edits programmatically to a fresh copy of the base reproduced the scratch result byte for byte for all six files.

## The Lab test plan line (decided by Claude, Dec 7)
`src/balance/testPlans.ts` needs a key for every defender, so S-134 includes `testPlans.ts.edits.txt` (one line: `lens: 'b',`). With it, `npm run lint` passes (checked by Claude on a fresh copy of 08c2f1a with every edit applied).

## Tests (scratch copy)
- `npm run lint`: passes with the testPlans.ts line included.
- `VITE_BASE_PATH=/rift-runners-studio/ npm run build`: passes.
- `tools`: `camo-engine.test.ts` (run with `BASE_JSON=<path> node_modules/.bin/tsx tools/camo-engine.test.ts` from the repo root; make the base JSON with `dump.ts` on the base commit). It builds the real `BattleEngine` with stubbed DOM and steps the real simulation. 21 checks, all PASS:
  - W3-L4 lists lens and keeps all old defenders; W3-L3 does not list lens.
  - Helper edge cases (no rings, exact ring edge, several rings).
  - Archer ignores a camo creature with no Lens; ignores it when it is in archer range but outside the only Lens ring; shoots it when it is inside another Lens's ring (the Lens shoots too); shoots normal creatures as before.
  - Lens ring equals range: 8.0, Beacon 10.5, Hunter 10.0 (times 26 px).
  - Ember splash from a shot at a normal creature damages a hidden camo creature next to it; Ember never aims at a hidden one.
  - Spike Pit damages a hidden camo creature; Golem holds it; Frost aura slows it.
  - Tesla chain skips hidden camo but hops to it when it is inside a ring.
  - Hunter Lens picks a camo creature over a normal creature further along the road; a base Lens still picks by First.
  - Freeze and Meteor affect camo creatures.
  - Avalanche Ram: Frost slow is `1 - slow * (1 - 0.5)`, a Wisp gets the full slow; Gravity slow uses max(gravityResist 0.8, slowResist*0.55); armor 0.45.
  - Lens and both creatures match the planned files field by field (no extra fields).
  - Every pre-existing DEFENDERS and CREATURES entry and every level is deep-equal to the base commit. Only the `defenders` list changes: W3-L4 gains `lens`.
  - Mutation check: with the helper forced to "always targetable" the tests fail, so they do test the rule.
- Headless Chromium (`pw_l4.py`, port 8771, 1366x768 and 1093x614): W3-L4 opens, tower bar shows "Sentinel Lens 90", placing a Lens and spawning a Mist Stalker works. Screenshots `l4_*.png`. Console errors were only the speech worker (`/api/speech/health` 404 and the Cloudflare worker unreachable), which happen on the base build too and are not from this change.

## Not tested
- Real play balance (the Lab and waves are untouched; no wave contains the new creatures yet, so the Stalker and Ram never appear in W3-L4 until a prompt adds them).
- Visual quality of the 35% fade and the faint ring beyond one screenshot each; the sprite art in the tower bar and on the field was seen only briefly.
- Audio, mic, touch input on a Chromebook.
- A Lens upgraded through the popup in a live game (upgrade path is the generic code, tested only via the stats lookups).
- Save/load: no save fields were added or changed; not run against an old save beyond the app loading fresh.

## Decisions
1. Chain lightning: each hop is a new target pick, so it never hops to a hidden camo creature (it does when the creature is inside a ring).
2. Rail piercing: the first target must be targetable. Extra creatures the beam passes through are treated like splash and ARE hit even if hidden (the beam is an area along a line, not a pick). Easy to flip if you want the opposite: add `&& this.canTarget(cand)` in the rail `extras` loop.
3. Tesla Overcharge Beam: an existing lock drops if the creature leaves every ring.
4. Projectiles already in flight still land if the creature leaves the ring after the shot.
5. Golem grabs, Spike Pit, Gravity, Frost, acid pools and foam coat are area or proximity effects, so they work on hidden creatures.
6. The Lens counts as a Lens for ring size using its current stats (level or specialty), recomputed every tick. A Lens does not need to see a creature itself.
7. `lens` also appears in W3-L5 and later World 3 levels because they spread W3-L4's config (`...W3_LEVEL4`) and do not set their own `defenders`. Their waves, words and maps are unchanged. If that is not wanted, those levels need an explicit `defenders` list.
8. `detects` and `camo` are optional fields on the types, so no other defender or creature changes.

## Claude's check (Dec 7)
Applied every edits file plus `camo.ts` to a fresh copy of 08c2f1a: lint and build pass; `camo-engine.test.ts` 21 of 21 (run from a `verify/` subfolder with `BASE_JSON` pointing at a `dump.ts` output of the base). Decisions accepted: chain hops skip hidden camo; Rail pierce still hits hidden camo after the first target (like splash); the Lens carries into W3-L5 and W3-L6 because they copy W3-L4's defender list.
