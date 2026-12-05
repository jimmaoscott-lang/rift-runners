#!/bin/bash
# usage: s6rail.sh SPREAD PLAN FROM TO STEP
for b in $(python3 -c "import sys;f,t,st=map(float,sys.argv[1:]);print(' '.join(str(round(f+i*st,3)) for i in range(int(round((t-f)/st))+1)))" $3 $4 $5); do
  echo -n "$b "; HPSPREAD=$1 BAL=$b DIFF=expert PLANS=$2 SEEDS=$(seq -s, 1 24) scratch/node_modules/.bin/tsx rail_stack.ts | head -1 | cut -c1-60
done
