# Robot fix plan step 7, first part: World 3 Expert (December 4, 2026, Opus)

Studio 9fe0712 (S-88), robot v2.8, read only. Tool: `tools/studio-tests/w3x.ts` (the real Studio robot with test-plan starts, as the Lab runs, with a health override), `sweep.sh`. Lab seeds 101 to 808 (8 seeds). "Lab W / A" is the robot's best plan on fresh word rolls (the S-80 number), the honest one; "best" on its own rolls reads high.

Mr. Scott's input: W1 and W2 Expert feel good (about 3 tries) and stay. W3 Expert won on the first try every time with 3 Rail Turrets; Skyreach Bridge Expert 17 of 20 Anchor (85%) after the Rail limit.

| Cell | Health | Lab W / A, 8 seeds | Ramp target A | Random plans win |
|---|---|---|---|---|
| W3-L1 Dawnbreak Terrace | 0.40 (now) | 86 / 70 | 83 | 0 |
| | 0.41 | 79 / 59 | | 0 |
| | 0.42 | 69 / 50 | | 0 |
| W3-L2 Stonewatch Pass | 0.30 (now) | 99 / 81.5 | 81.5 | 3 |
| | **0.31** | **93 / 72** | | 2 |
| | 0.32 | 75 / 60 | | 1 |
| | 0.33 (2 seeds) | 50 / 48 | | 0 |
| W3-L3 Skyreach Bridge | 0.35 (now) | 97.5 / 91 | 80 | 1 |
| | **0.38** | **99 / 78** | | 0 |
| | 0.40 | 81 / 61 | | 0 |
| | 0.41 (2 seeds) | 90 / 64 | | 0 |

Seed noise is large on W3-L1 (seeds 101 and 202 alone gave 55 / 48 at 0.40).

## Calls (Claude)

1. **Skyreach Bridge Expert 0.35 to 0.38.** The robot agrees with Mr. Scott that it was too easy (91 against a ramp of 80, his own 85%). 0.38 lands on the ramp and the best plan still wins 99%.
2. **Stonewatch Pass Expert 0.30 to 0.31.** The robot reads it on target, Mr. Scott wins it first try, so his feel wins (BOT-FIX-PLAN step 7 rule). One step only: the best plan still wins 93% (rule: 90% on Expert); 0.32 drops to 75%. This crosses the old Expert ceiling line (78 Anchor, set on W3-L2 before the new map and the fixed robot); that line is retired and the Lab label will read "too hard" there until the targets are re-picked.
3. **Dawnbreak Terrace Expert stays 0.40.** The robot's best plan already wins only 86% here, so any rise breaks the 90% rule on the robot. Mr. Scott beats it on the first try, so the robot underplays this level. Wait for his Anchor on one more play before moving it.
4. **Any-plan targets.** Random plans win 0 to 4% on every World 3 Expert cell at every health tried, because nearly every random plan needs well-placed Rails. That number cannot grade Rail-era Expert cells, so World 3 Expert was tuned on the best-plan ramp plus the 90% win rule. The full re-pick of the any-plan targets for the clean pool goes with the rest of step 7 (Easy, Normal, Hard), where World 1 and 2 Expert numbers (31, 55, 14, 17, 28, 55 on non-Rail levels) give the anchor points for Mr. Scott's "feels good".
5. **Rail question (step 8) waits.** With the limit of 3, the Rail is a must-have piece on World 3 Expert (no plan without one wins), and health still bites through it (Skyreach Bridge best plan 91 to 78 Anchor for 0.03 of health). If step 8 later changes the Rail, redoing these two numbers is cheap. Mistveil Gorge (W3-L4) camo creatures that Rails cannot see without a Sentinel Lens test the Rail naturally.
