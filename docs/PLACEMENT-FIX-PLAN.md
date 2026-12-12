# Tower Placement Fix Plan

Decided by Mr. Scott, December 12, 2026. Start after S-188 is synced, before the W4-L4 World prompts.

## The problem

Mr. Scott's play (Dec 12, Barnacle Wreck Words build on the Siren Reef stand-in): towers can stand on the trail, on rocks, on water and on ground outside the painted map. Several built levels are loose this way. Students notice it, and the Lab plans on ground students should not have.

## Causes (Claude read the Studio code at 6bd9bff, Dec 12)

1. **Trail gap too small.** `evaluateFreePlacement` in `src/game/CanvasBattleEngine.ts` allows a tower when its center is 36 px from the road's center line. The painted road plus the tower base need more than that, so a base can sit half on the road.
2. **Terrain color check is partial.** `sampleTerrainHazard` blocks only World 1 water, World 2 lava and World 3 sky by pixel color. Rocks are never checked, and World 4 has no check at all.
3. **Game and Lab differ.** `src/balance/sim.ts` and `src/balance/bot.ts` use the zones and polygons but not the pixel check, so in Worlds 1 to 3 the Lab can use spots the game blocks.

## Procedure

1. **Audit (Claude, Opus, one session).** For all 20 built maps (W1 6, W2 5, W3 6, W4 3), draw every spot the game allows over the painting and mark bad ones (on the road, rocks, cliffs, deep water, off the painted ground). One overlay picture per map for Mr. Scott.
2. **Prewrite (Claude, same session, scratch copy, `studio-code/S-##/`).**
   - One trail gap for every level, measured so a tower base never touches the painted road.
   - No-build outlines (`noBuildPolys`) on each map for rocks, cliffs, deep water and edges, traced from the painting and checked on the overlay.
   - Replace the pixel color check with the outlines, so the game and the Lab read the same ground.
   - Tests: overlay pictures after the fix; the Lab's same-numbers checks; lint and build.
3. **Balance check (Claude, Sonnet).** Rerun the Lab on every level and difficulty with the new spots, compare with the saved golden plans, retune only cells that move past tolerance. Expect little change; tight folds may get a little harder.
4. **Prompts (Mr. Scott).** About 3 or 4: the rule change plus World 1 and 2 outlines, World 3 and 4 outlines (Sync now on each), and a retune if needed.
5. **Test (Claude)** against each "Done when" list. **Mr. Scott spot checks** 3 or 4 levels: tap around rocks, water and road bends.
6. **From then on,** every new map's World prompt carries its no-build outlines (Barnacle Wreck first).

## Time estimate

- Mr. Scott: about 1 to 1.5 hours (prompts and syncs about 45 minutes, spot check about 20 minutes), plus a short replay of any level whose health changes.
- Claude: 2 to 3 sessions. Calendar: about 2 to 3 days next to normal level work.

## Order around Barnacle Wreck

1. S-188 synced (end of the W4-L4 Words sitting).
2. Placement audit and prewrite. Mr. Scott does the W4-L4 listening page meanwhile.
3. Placement prompts run, synced, tested.
4. Then the W4-L4 World prompts, written on the fixed code; final health set on the new rules.

Only one Claude session writes to the repo at a time: the W4-L4 World prewrite waits for the placement session.

## Progress

- Dec 12 (Test 92): audit done (placement-check.html). S-189 and S-190 prewritten and tested; they replace the planned outlines with one traced ground map per map (10 px cells), which the game and the Lab share. Next: Mr. Scott runs S-189, S-190, syncs; Claude (Sonnet) tests and writes S-191 (retune).

- Dec 12 (Test 93): S-189 and S-190 passed on 68420c7. Lab run on the new ground saved (tools/placement/retune/). Mr. Scott's check: retrace W2-L3, W1-L4, W3-L1, W3-L4 (S-191), then health (S-192).

- Dec 12 (S-191 prewritten): four maps retraced, two W3-L1 outlines pulled back; studio-code/S-191; pictures on placement-check.html. Next: Mr. Scott runs S-191 and syncs; Claude tests and reruns the Lab for S-192.

- Dec 12 (S-192 prewritten, Sonnet): Lab after side on db7252d, 76 cells; 37 hold, 39 move; W4-L2 keeps its closed water and takes a health cut. studio-code/S-192, prompt ready. Next: Mr. Scott runs S-192 and syncs; Claude tests, then the W4-L4 World prompts (Opus).

## Related

- Tide Runners look too big (Mr. Scott, Dec 12). Looks only, no balance effect; Mr. Scott may give AI Studio a direct change (for example, about 60% of the current drawing size).
