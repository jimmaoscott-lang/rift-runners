#!/bin/bash
# chain_traced1.sh: stage 1b plan searches on the painted map (four side by side): A (one Fortress at least), E (no Fortress), C (no Nova Bomb),
# F3 (the start with three Fortresses, no limit) and X (no Chrono Tower) for Expert; H (from A) and Hn (no Chrono Tower) for Hard.
# Start = the sketch plans moved to legal ground (smart/*_traced.json).
while [ ! -f results/traced/chain0.done ]; do sleep 2; done
. ./env_traced.sh; export WAVES=./waves_traced.json; T=smart/tries_traced; O=results/traced/opt; mkdir -p $T $O
run(){ n=$1; shift; env "${@:7}" ./ladder.sh $1 $T/$2 $3 $4 "$(echo $5 | tr , ' ')" $6 > results/traced/opt/ladder_$n.txt 2>&1; }; export -f run; export T
# ladder.sh writes its log to results/opt; the logs are moved after
cat <<'J' | xargs -P4 -L1 bash -c 'run "$@"' _
A smart/A_traced.json tA expert 0.95 0.40,0.42,0.44 250 MUST=fortress SEED=81
E smart/E_traced.json tE expert 0.95 0.40,0.42,0.44 250 NOT=fortress SEED=82
C smart/C_traced.json tC expert 0.95 0.39,0.41,0.43 300 NOT=nova SEED=83
F3 smart/F3_traced.json tF3 expert 0.95 0.40,0.42,0.44 250 SEED=84
X smart/H_nochrono_traced.json tX expert 0.95 0.33,0.35,0.37,0.39 300 NOT=chrono SEED=85
H smart/A_traced.json tH hard 0.80 0.44,0.50,0.56 200 SEED=86
Hn smart/H_nochrono_traced.json tHn hard 0.80 0.38,0.42,0.46 200 NOT=chrono SEED=87
J
mv results/opt/t{A,E,C,F3,X,H,Hn}_0.*.log $O/ 2>/dev/null
echo done > results/traced/chain1.done
