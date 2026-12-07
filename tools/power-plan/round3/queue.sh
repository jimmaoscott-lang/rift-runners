#!/bin/bash
# usage: queue.sh VARIANT TAG "cell cell ..."
cd /home/claude/tests/r3
v=$1; tag=$2; shift 2
for c in $@; do
  ROOT=$PWD/$v WORKERS=4 node out/pp_$v.mjs batch $c >> res/${tag}.jsonl 2>> res/${tag}.log
done
echo ALLDONE >> res/${tag}.log
