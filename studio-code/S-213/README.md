# S-213: skin shop logic (cogs, buying, using skins, rare feats, saving)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 34ea773. Nothing was pushed to the Studio. Design: `docs/SHOP-DESIGN.md`. Students see no change from this prompt: cogs start counting quietly, and S-214 and S-215 add the screens.

## What it does
- `src/data/skins.ts` (new file): the catalog. Glacier (Tesla Spire, 60), Molten Core (Flamethrower, 60), Neon Circuit (Rail Turret, 60), Abyssal (Stone Golem, 60), Royal Gold (Rail Turret, 100), and three rare skins never sold: Rift Shadow (Tesla Spire; every World 4 level on Expert), Warden's Iron (Ember Cannon; The Furnace Core on Expert; no art yet) and Runeforged (Archer Tower; 1,000 words read; no art yet). Skins with no art are hidden in the shop but can still be earned.
- `src/lib/shop.ts` (new file): first win pays Easy 10, Normal 15, Hard 20, Expert 25, plus 10 for 90% or more right on the first try or 5 for 75 to 89% (at least 10 words); a repeat win pays 3; losses and Basic Training pay nothing. One-time back pay for wins saved before the shop. Buy, use, Standard, Teacher Mode "Try any skin", the battle picture for each tower, the Level Report line and rare banner text, card speech. Saved under its own key `rift_runners_shop_v1`, apart from progress. A damaged shop save loads as empty and never breaks the game.
- `src/App.tsx` (3 small edits): back pay when the game loads; cogs and words read at every battle end.
- `src/lib/metrics.ts` (3 small edits): Teacher setting `skinShop`, on by default.

Not changed: battle numbers, the Balance Lab, the robot, words, speech, progress save. Skins never touch battle numbers.

## Files
| File | What to do |
|---|---|
| `skins.ts` | copy whole to `src/data/skins.ts` |
| `shop.ts` | copy whole to `src/lib/shop.ts` |
| `App.tsx.edits.txt` | 3 edits to `src/App.tsx` |
| `metrics.ts.edits.txt` | 3 edits to `src/lib/metrics.ts` |
| `S-213.patch` | reference diff for the two edited files |
| `s213.test.mts` | unit check: `NEW=<studio copy> node_modules/.bin/tsx s213.test.mts` |
| `s213_browser.cjs` | browser check (serve dist under /rift-runners-studio/ on port 8765) |

## Tests (scratch copy of 34ea773)
- Lint and build pass.
- `s213.test.mts`: 49 of 49 (catalog and picture files; every pay case; back pay once; rare feats; buy, use, Try any skin, shop off; sections; card speech; save round trip and damaged saves).
- Browser at 1366 x 768 and 1093 x 614: 10 of 10 (fresh device saves an empty shop; an old save with three wins gets 50 cogs back pay and Warden's Iron; title loads; no console errors apart from the speech server, which Claude's computer cannot reach).
- Not tested: a full battle end in the browser (the battle-end call is covered by the unit test and compiles in place). Claude checks it after the sync.
