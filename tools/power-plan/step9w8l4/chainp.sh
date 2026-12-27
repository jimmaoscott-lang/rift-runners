#!/bin/bash
# chainp.sh: the plan searches that ran one after another beside the robot sweeps (one core): plan C (no Nova Bomb; start = the
# robot-line plan Ax_0.54 with its Novas taken out) and plan E (no Starfall Array; start = plan A with its Starfall taken out).
. ./env.sh
while pgrep -f "ladder.sh smart/tries/An2_0.70.json" > /dev/null; do sleep 5; done
NOT=nova SEED=72 ./ladder.sh smart/tries/C_start.json smart/tries/C expert 0.95 "0.46 0.50 0.54 0.58 0.62" 250 > results/opt/ladder_C.txt 2>&1
NOT=starfall MUST=nova SEED=73 ./ladder.sh smart/tries/E_start.json smart/tries/E expert 0.95 "0.62 0.66 0.70" 200 > results/opt/ladder_E.txt 2>&1
echo done > results/chainp.done
