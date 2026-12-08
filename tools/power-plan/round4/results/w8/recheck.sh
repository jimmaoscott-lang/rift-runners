#!/bin/bash
cd /tmp/r4
export ALARMSEEDS=909,1111,1313,1515,1717,1919,2121,2323 MODES=no_newest,no_flame,control WORKERS=$(nproc)
ROOT=/tmp/r4/r0.9 SCALES="w8-l2:hard=0.347,w8-l3:hard=0.472,w8-l4:hard=0.526,w8-l5:hard=0.296" node out/pp_r0.9.mjs batch w8-l2:hard,w8-l3:hard,w8-l4:hard,w8-l5:hard >> res/w8_recheck_r0.9.jsonl 2>> res/w8_recheck_r0.9.log
ROOT=/tmp/r4/r0.85 SCALES="w8-l2:hard=0.342,w8-l3:hard=0.475,w8-l4:hard=0.475" node out/pp_r0.85.mjs batch w8-l2:hard,w8-l3:hard,w8-l4:hard >> res/w8_recheck_r0.85.jsonl 2>> res/w8_recheck_r0.85.log
echo RECHECKDONE > res/recheck_done.txt
