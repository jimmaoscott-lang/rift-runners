#!/bin/bash
# chain_traced2c.sh: round 2 on 16 rolls for the plans that leave one tower out (after chain 2): L0 no Photon Fortress, C no Nova Bomb,
# X no Chrono Tower (Expert), and H the Hard plan. L1 holds the Fortress to one (LIMS).
while [ ! -f results/traced/chain2.done ]; do sleep 2; done
T=smart/tries_traced
( LIMS='{"fortress":1}' ./chain_traced2b.sh u3L1 $T/st_L1.json "0.46 0.48" "" 111 ) &
( ./chain_traced2b.sh u3L0 $T/st_L0.json "0.44 0.46" fortress 112 ) &
( ./chain_traced2b.sh u3C $T/st_C.json "0.42 0.44" nova 113 ) &
( ./chain_traced2b.sh u3X $T/st_X.json "0.38 0.42" chrono 114 ) &
wait
( DIFF=hard ACC=0.8 ./chain_traced2b.sh u3H $T/tH_0.56.json "0.56" "" 115 ) &
( ./chain_traced2b.sh u3A $T/u2F_0.48.json "0.48" "" 116 ) &
wait
echo done > results/traced/chain2c.done
