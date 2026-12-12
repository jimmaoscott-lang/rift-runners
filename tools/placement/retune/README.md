# Health retune after the tower ground fix (Dec 12, 2026)

Keeps each level and difficulty as hard as it was before S-189 and S-190, using `tools/power-plan/round4/retune_cell.mts` (mix score: random plans win plus half of the good plan's win and Anchor, 4 Lab seeds, tolerance 0.06).

- `run.sh LEVEL DIFF`: one cell. Set `RT` (a folder with `retune_cell.mts` and a `node_modules` link) and `BASE` (a Studio copy at da28daf, before the fix). NEW is the synced Studio. `cells.txt` lists the 76 cells (W1-L1 to W4-L3; W4-L4 has no tuned health yet). Run with `xargs -P4 -L1 ./run.sh < cells.txt`.
- `retune_68420c7.jsonl`: every cell on Studio 68420c7 (the first ground maps). `summary_68420c7.txt`: `python3 summ.py FILE`.
- `at.mts LEVEL DIFF h1,h2`: mix score on the new copy at chosen health values (to refine a pick the bisection reached in one big step).

Not shipped: Mr. Scott's Dec 12 placement check found ground to fix on W1-L4, W2-L3, W3-L1 and W3-L4 first. The base scores stay valid (da28daf does not change); rerun the NEW side after the ground fix.

## After the S-191 ground (Dec 12, Studio db7252d)
- `retune_db7252d.jsonl`, `summary_db7252d.txt`: all 76 cells on the final ground (run with `NEW=` the Studio clone; `run.sh` now points at `/home/claude/jimmaoscott-lang/rift-runners-studio`). It took about 2 hours on 4 cores.
- `final_s192.json`: the health shipped in S-192. A cell moves only when its score at today's health is more than 0.06 away from the old one. Six steep cells (W3-L2 Expert, W4-L2 Normal and Hard, W4-L3 Normal and Hard, W2-L3 Expert) were refined with `at.mts` at nearby values. Result: 37 hold, 39 move (W4-L2 Easy 0.25 to 0.114 is the largest cut).
