#!/bin/bash
# chain_traced1.sh: stage 1b plan searches on the painted map (four side by side): A, C (no Nova), E (no Starfall) for Expert, the Hard
# plan, and the floor-only and rim-only plans for Normal. Start = the sketch plans moved to legal ground (*_traced.json).
. ./env_traced.sh; export WAVES=./waves_traced.json; T=smart/tries_traced; O=results/traced/opt
run(){ n=$1; shift; env "${@:7}" ./ladder.sh $1 $T/$2 $3 $4 "$(echo $5 | tr , ' ')" $6 > results/traced/opt/ladder_$n.txt 2>&1; }; export -f run; export T
cat <<'J' | xargs -P4 -L1 bash -c 'run "$@"' _
A smart/A_traced.json A expert 0.95 0.60,0.64,0.68 200 SEED=71
C smart/C_traced.json C expert 0.95 0.48,0.52,0.56,0.60 250 NOT=nova SEED=72
E smart/E_traced.json E expert 0.95 0.60,0.64 200 NOT=starfall MUST=nova SEED=73
H smart/A_hard_traced.json H hard 0.80 0.60,0.66,0.72 200 SEED=74
F smart/floor_only_traced.json F normal 0.60 0.52,0.60 150 SPOTSET=floor SEED=75
R smart/rim_only_traced.json R normal 0.60 0.52,0.60 150 SPOTSET=rim SEED=76
J
echo done > results/traced/chain1.done
