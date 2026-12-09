cd /tmp/claude-0/s/240228331861/scratchpad
export ALARMSEEDS=101,202,303,404,505,606,707,808,909,1111,1313,1515,1717,1919,2121,2323 MODES=no_newest,no_rail,control WORKERS=4
for v in "v52a w5-l2" "v52b w5-l2" "v71a w7-l1" "v71b w7-l1" "v84a w8-l4"; do set -- $v
  ROOT=$PWD/$1 node out/pp_$1.mjs batch $2:hard >> res/q2_$1.jsonl 2>> res/q2_$1.log
done
echo DONE > res/q2.done
