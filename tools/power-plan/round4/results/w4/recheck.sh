#!/bin/bash
cd /tmp/r4
export ALARMSEEDS=909,1111,1313,1515,1717,1919,2121,2323 MODES=no_newest,no_rail,control WORKERS=4
ROOT=/tmp/r4/r0.9 SCALES=w4-l1:hard=0.306,w4-l2:hard=0.321,w4-l3:hard=0.292,w4-l5:hard=0.088 node out/pp_r0.9.mjs batch w4-l1:hard,w4-l2:hard,w4-l3:hard,w4-l5:hard > res/w4_r0.9_re16.jsonl 2> res/w4_r0.9_re16.log
ROOT=/tmp/r4/r0.85 SCALES=w4-l5:hard=0.088 node out/pp_r0.85.mjs batch w4-l5:hard > res/w4_r0.85_re16.jsonl 2> res/w4_r0.85_re16.log
echo RECHECKDONE > res/recheck.done
