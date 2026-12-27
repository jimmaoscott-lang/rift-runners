#!/bin/bash
# Every part of w8l4_world_play.py, four at a time. Usage: world_all.sh WIDTH HEIGHT PORT LOGFOLDER [parts]
H=$(cd "$(dirname "$0")" && pwd); W=$1; T=$2; P=$3; L=$4; shift 4; export PYTHONPATH=$H/../pyshim
printf '%s\n' ${@:-a e m n r c v} | xargs -P 4 -I{} sh -c "timeout 280 python3 $H/w8l4_world_play.py $W $T $P {} > $L/wo_{}_$W.log 2>&1"
for p in ${@:-a e m n r c v}; do echo "== $p $(tail -1 $L/wo_${p}_$W.log)"; grep -v "^PASS" $L/wo_${p}_$W.log | cut -c1-700 | tail -8; done
