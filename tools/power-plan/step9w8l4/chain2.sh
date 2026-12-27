#!/bin/bash
# chain2.sh: Rule 3 at the draft Hard (0.52): the control on eight seeds, then nine towers on the four seeds where the robot did
# best at Hard 0.50 (808, 606, 101, 505).
. ./env.sh; export P=3
while pgrep -f "sw.sh waves_draft.json results/s4 " > /dev/null; do sleep 5; done
./r3q.sh waves_draft.json results/r3 hard 0.52 < results/r3_jobs.txt > results/r3.txt 2>&1
echo done > results/chain2.done
