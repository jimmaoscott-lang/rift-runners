# Robot test plans (draft, Mr. Scott and Claude, Dec 3)

Fixed plans the Balance Lab robot runs on every level, in place of judging a level only by its own random plans. Each plan prints pass or fail against its "Want" line. Not built yet; this list feeds the robot-fix prompts.

E, N, H, X = Easy, Normal, Hard, Expert.

## A. Strategy plans (where towers go)

| # | Plan | What it is | Want |
|---|---|---|---|
| 1 | Kill box | One Golem at a choke point, Teslas and Embers around it (Mr. Scott's play) | Wins E, N, H. Expert only with good placement. |
| 2 | Golem trap | Two Golems stacked at a choke, a Gravity Well pulling creatures in, Spike Pits under them, damage towers around | Wins E, N, H. Close on X. |
| 3 | Frost ambush | Frost Totem by the rift opening, damage towers packed next to it | Wins E, N, H. Close on X. |
| 4 | Gravity cluster | Gravity Well mid-road, towers clustered around it | Wins E, N. Close on H. |
| 5 | Rail sniper | Rails along straight stretches set to target Last, other towers elsewhere | Wins E, N. Must not win X alone. |
| 6 | Two lines | Half the towers near the rift, half near the Anchor | Beats plans 7 and 3 alone on H and X. |
| 7 | Last stand | Everything near the Anchor | Loses X. |
| 8 | Air heavy | Mostly towers that hit fliers | Loses H, X to ground waves. |
| 9 | Ground heavy | Mostly towers that cannot hit fliers | Loses H, X to flier waves. |
| 10 | Counter plan | For each creature, the tower that beats it | Wins E, N, H. Close on X. |
| 11 | Intel cards | Exactly what the creature cards suggest | Wins E, N. Close on H. |
| 12 | One of each | One of every tower, spread out | Wins E. Loses H, X. |
| 13 | Build only | Many level-1 towers, no upgrades | Loses from World 2 on. |
| 14 | Random | Truly random towers and spots | Wins E sometimes, rarely anything else. |
| 15 | Strong and weak pairs | Buy one strong tower (most expensive) and one weak tower (cheapest), upgrade both to max, repeat until the level ends | Wins E, N. Close on H. |
| 16 | Rift max stack | As many fully maxed towers as crystals allow, all right at the rift opening | Loses X. Wins E, N. |

## B. Tower checks (is any tower too strong or required)

| # | Check | What it is | Want |
|---|---|---|---|
| 17 | All one tower | Run once per tower type, only that tower | Loses H and X for every tower. |
| 18 | Leave one out | Best plan with one tower type banned, once per type | Still wins every difficulty. |
| 19 | Newest only | Only the towers new to this level | Cannot win H, X alone. |
| 20 | Old favorites | Only towers from earlier worlds | Loses H, X. |
| 21 | Best known plan | The strongest plan anyone has found for the level (robot, Mr. Scott or his son), saved in a file. When a stronger plan is found, it replaces the old one. Starts with Fable's six hand-placed Piercing Rails on Skyreach Bridge. | The robot's best plan is at least this strong on every level. |

## C. Settings every plan runs with

- **Spend everything:** every plan spends all its crystals on towers and upgrades as soon as it can afford them. No crystals left over at the end of a wave. The report shows crystals left unspent, which should be near zero.
- **Upgrade first (half the tries):** on half of each plan's tries, every turn the robot first upgrades its towers toward max wherever it can afford to, then buys new towers with whatever is left. The other half follow the plan's own build order. The report shows both halves.
- **Build order:** finish upgrading one tower before starting the next (Mr. Scott's way). Plans 1 to 12 also run once buying all towers first, to compare.
- **Targeting:** each plan runs with its set targeting, then again with targeting varied (First, Last, Strong) across its towers.
- **Reader:** the difficulty's own reader. Plans 10 and 11 also run with a struggling reader (60%) and should still win E and N.
- **Hero powers:** on. The best plan also runs with them off and should lose only a little Anchor.

## Merged from earlier drafts

- "Towers next to the rift" and "Frost Totem by the rift" became plan 3.
- "Cluster around Frost or Gravity" became plans 3 and 4.
- "Gravity and Spike with Golems" and "two Golems at a choke" became plan 2.
- "Upgrade one before the next" and "vary targeting" became settings that apply to every plan.
- Plan 16 differs from plan 3: plan 3 is a Frost Totem plus damage towers; plan 16 is every tower, fully maxed, at the rift.
- "Front stack" became plan 3. "Back stack" became plan 7.

## How the plans are built (December 4, prompts S-82 and S-83)

Claude's choices while drafting, tested on a scratch copy (tools/studio-tests/testPlans_proto.ts):

- Each plan is tried "tall" (3 openers, then finish one tower at a time) and "wide" (all towers, then upgrades), with set and varied targeting. The best of the four is picked on 4 rolls and reported on 8 other rolls.
- Plan 15 picks its strong and weak towers from towers without a field limit.
- Plan 9 is skipped on levels with no fliers.
- Plan 14 passes on Easy with any win in 40, elsewhere with 4 or fewer.
- Wins means 6 of 8 or better; loses means 2 or fewer.
- Plan 21 starts empty. Six Rails are no longer legal (limit 3), and Claude's copy of a 3 Rail layout lost on the robot. Saved layouts from Mr. Scott or his son get added later.

