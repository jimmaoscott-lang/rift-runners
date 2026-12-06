#!/bin/bash
# lines on stdin: LEVEL DIFF MODE SCALE ; env passed through
xargs -P2 -L1 bash -c 'npx tsx pp.ts "$0" "$1" "$2" "$3" 2>/dev/null | tail -1'
