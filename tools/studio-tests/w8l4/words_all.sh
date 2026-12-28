#!/bin/bash
# Every part of w8l4_words_play.py, six at a time (they mostly wait). Usage: words_all.sh WIDTH HEIGHT PORT LOGFOLDER [parts]
H=$(cd "$(dirname "$0")" && pwd); W=$1; T=$2; P=$3; L=$4; shift 4; export PYTHONPATH=$H/../pyshim
printf '%s\n' ${@:-cards cards2 tap tap2 mic mic2 again again2} | xargs -P 6 -I{} sh -c "PART={} timeout 280 python3 $H/w8l4_words_play.py $W $T $P > $L/wp_{}_$W.log 2>&1"
for p in ${@:-cards cards2 tap tap2 mic mic2 again again2}; do echo "== $p $(tail -1 $L/wp_${p}_$W.log)"; grep -v "^PASS" $L/wp_${p}_$W.log | cut -c1-600 | tail -12; done
