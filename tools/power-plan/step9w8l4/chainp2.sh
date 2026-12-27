#!/bin/bash
# chainp2.sh: a deeper search for plan C (no Nova Bomb), after the first C ladder stopped at Expert 0.58 with 4 wins of 8:
# two more lines, one from C_0.54 and one from plan A with its Novas taken out, 400 steps a rung.
. ./env.sh
NOT=nova SEED=81 ./ladder.sh smart/tries/C_0.54.json smart/tries/C2 expert 0.95 "0.56 0.58 0.60 0.62" 400 > results/opt/ladder_C2.txt 2>&1
NOT=nova SEED=82 ./ladder.sh smart/A_nonova.json smart/tries/C3 expert 0.95 "0.50 0.54 0.58 0.62" 300 > results/opt/ladder_C3.txt 2>&1
echo done > results/chainp2.done
