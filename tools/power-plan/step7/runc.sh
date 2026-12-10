#!/bin/bash
# runc.sh file.json : score each candidate in its own process (the sim caches paths per level)
n=$(python3 -c "import json,sys;print(len(json.load(open('$1'))))")
for i in $(seq 0 $((n-1))); do
  python3 -c "import json;d=json.load(open('$1'));json.dump([d[$i]],open('/tmp/claude-0/s/037524838230/scratchpad/one_$i.json','w'))"
  /home/claude/tests/node_modules/.bin/tsx mapcand.ts /tmp/claude-0/s/037524838230/scratchpad/one_$i.json 2>&1 | python3 -c "
import sys,json
for l in sys.stdin:
  try: r=json.loads(l)
  except: print(l.strip()); continue
  print(r['name'],'| trail',r['trail1400'],'| score',r['score'],'| med best',r['med']['best'],'dbl',r['med']['double'],'| long top8',r['long']['top8'],'| short top8',r['short']['top8'],'| straight',r['straight'],'| first',r['med']['firstZone'],'| spots',r['spots'])" &
done; wait
