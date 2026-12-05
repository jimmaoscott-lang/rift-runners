#!/bin/bash
# usage: s5run.sh TAG FLAGS
cd /home/claude/tests
LEVELS=${LEVELS:-w1-l5,w2-l3,w3-l1,w3-l2,w3-l3} H="$2" scratch/node_modules/.bin/tsx step5.ts > s5out/$1.txt 2>&1
