#!/bin/bash
# sweep.sh OUT < lines "ENV... | LEVEL PLAN DIFF HS": runs run.mts jobs 4 at a time; each output line is prefixed by its job.
T=/home/claude/rift-runners-studio/node_modules/.bin/tsx
cat | xargs -P 4 -I{} sh -c 'J="{}"; E="${J%%|*}"; A="${J#*|}"; env $E '$T' run.mts $A 2>&1 | grep "^{" | sed "s~^~$E |$A ~"' > $1
