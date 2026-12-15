#!/bin/bash
# s2final.sh (Dec 15, stage 2): the checks at the final health (Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29) on
# waves_s2.json, traced map. Rule 3 for every tower on Hard 0.26 (control: results/s2/final_h.out), Test Plans, and the
# two smart plans. Output in results/s2/.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/s2; mkdir -p $O
export MAP=./map_traced.json
$T tp.mts waves_s2.json > $O/final_tp.out 2>&1 &
( ACC=0.95 $T plan.mts smart/A_traced.json expert 0.29,0.30 waves_s2.json; ACC=0.95 SEEDS=11,22,33,44,55,66,77,88 $T plan.mts smart/A_traced.json expert 0.29 waves_s2.json
  $T plan.mts smart/A_traced.json hard 0.26 waves_s2.json; $T plan.mts smart/B.json hard 0.26 waves_s2.json
  $T plan.mts smart/B.json normal 0.17 waves_s2.json; $T plan.mts smart/B.json easy 0.08 waves_s2.json ) > $O/final_plans.out 2>&1 &
for ex in cryo harpoon archer mortar flame laser golem; do echo "$ex"; done | \
  xargs -P 3 -I{} sh -c 'EXCLUDE={} '"$T"' score.mts w5-l1 hard 0.26 waves_s2.json > '"$O"'/final_r3_{}.out 2>&1'
wait
grep -H '^{' $O/final_r3_*.out
