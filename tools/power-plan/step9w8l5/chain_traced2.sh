#!/bin/bash
# chain_traced2.sh: stage 1b, can Hard be won with one kind of slow tower that is neither Chrono nor Frost? A search round each (80% reader).
while [ ! -f results/traced/chain1.done ]; do sleep 2; done
. ./env_traced.sh; export WAVES=./waves_traced.json T=smart/tries_traced
run(){ t=$1; not=$2; NOT=$not MUST=$3 SEED=91 ./ladder.sh $T/slow_$t.json $T/s_$t hard 0.80 "0.26 0.30 0.33 0.36" 200 > results/traced/opt/ladder_slow_$t.txt 2>&1; }; export -f run
printf '%s\n' "cryo chrono,frost,foam,sonic cryo" "foam chrono,frost,cryo,sonic foam" "sonic chrono,frost,cryo,foam sonic" "none chrono,frost,cryo,foam,sonic nova" | xargs -P4 -L1 bash -c 'run "$@"' _
mv results/opt/s_*_0.*.log results/traced/opt/
echo done > results/traced/chain2.done
