# Difficulty tools (Dec 13, 2026)

The method is in `docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md`, Section 3. The mix score (`tools/power-plan/round4/retune_cell.mts`, `tools/placement/retune/at.mts`) is retired: its "good plan" part flips between 0 and 100 at one point.

| File | What it does |
|---|---|
| `score.mts` | `NEW=<studio copy> tsx score.mts LEVEL DIFF h1,h2`: winning plans (share of every plan the robot tried that won; the main number), random plans win, best plan [wins, Anchor left]. 8 Lab seeds on Hard and Expert, 4 on Easy and Normal. No health list = the level's own health. Env `EXCLUDE=fog,flame` takes towers off first (rule 3) |
| `dead_spots.mts` | Robot tower spots per map, and how many reach no road (195 px). After S-194: 0 on every map |
| `easy_focus.py` | S-195 model: words to close every lock with today's Forge picking against S-195's (focus, lean to misses, comeback), by rule and reader |
| `lock_length.py` | Rough words needed to close every Rift Lock, by reader accuracy and lock rule |

Targets (winning plans, repaired robot): Expert 25 to 30% (10 to 45 allowed, best plan 80%+), Hard 40 to 50% and above Expert (best plan 95%+), Normal 60 to 70% (random 30%+), Easy 85 to 95% (random 70%+). A played and approved cell is locked. Change health only when a cell is more than 10 points outside its range on 8 seeds.

Calibration against Mr. Scott's plays (repaired robot, Studio db7252d plus S-194):

| Cell | Health | Winning plans | Random | Best plan | Play |
|---|---|---|---|---|---|
| Furnace Core Expert | 0.22 | 8% | 0% | 95 / 57 | approved, several tries |
| Mistveil Gorge Expert | 0.213 | 50% | 14% | 100 / 99 | approved, several tries |
| Furnace Core Normal | 0.323 | 39% | 5% | 90 / 81 | about 8 losses, too hard |
| Furnace Core Normal | 0.27 | 55% | 18% | 95 / 91 | won first try, "challenging" |
| Mirror Shoals Easy | 0.22 | 67% | 40% | 95 / 99 | not played yet at 0.22 |
