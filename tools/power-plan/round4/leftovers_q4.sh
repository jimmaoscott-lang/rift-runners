cd /tmp/claude-0/s/240228331861/scratchpad
export WORKERS=4
A16=101,202,303,404,505,606,707,808,909,1111,1313,1515,1717,1919,2121,2323
for c in v71f v71g; do ALARMSEEDS=$A16 MODES=no_newest,no_rail,control ROOT=$PWD/$c node out/pp_$c.mjs batch w7-l1:hard >> res/q4_$c.jsonl 2>> res/q4_$c.log; done
# final checks, other changed levels: W4 (lens) all, W5-L2 and W8-L4 expert (hard done in q2), W6-L2 hard newest on 16 seeds
ROOT=$PWD/fb node out/pp_fb.mjs batch w4-l1:hard,w4-l1:expert,w4-l2:hard,w4-l2:expert,w4-l3:hard,w4-l3:expert,w4-l4:hard,w4-l4:expert,w5-l2:expert,w8-l4:expert >> res/q4_fb.jsonl 2>> res/q4_fb.log
ALARMSEEDS=$A16 MODES=no_newest,control SCALES=w6-l2:hard=0.314 ROOT=$PWD/fb node out/pp_fb.mjs batch w6-l2:hard >> res/q4_w62.jsonl 2>> res/q4_w62.log
echo DONE > res/q4.done
