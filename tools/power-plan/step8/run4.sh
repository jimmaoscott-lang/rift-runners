#!/bin/bash
# run4.sh TAG WAVES "easy:0.156 normal:0.30 ..." : score8 on each cell, two at a time; env passes through (LABSEEDS, MAP, EXCLUDE)
TAG=$1; WAVES=$2; shift 2
T=/home/claude/studio/node_modules/.bin/tsx
mkdir -p out
printf '%s\n' $1 | xargs -P ${PAR:-2} -I{} bash -c 'c={}; d=${c%%:*}; b=${c##*:}; ROOT=${ROOT:-/home/claude/work} '$T' score8.mts w3-l6 $d $b '$WAVES' > out/'$TAG'_${d}_${b}.json 2>out/'$TAG'_${d}.err'
echo done $TAG
