#!/bin/bash
# s529_looks.py, one part a process, three at a time; the drawing cost runs last, alone. Usage: looks_all.sh WIDTH HEIGHT PORT LOGFOLDER [part or part:calm ...]
H=$(cd "$(dirname "$0")" && pwd); W=$1; T=$2; P=$3; L=$4; shift 4; export PYTHONPATH=$H/../pyshim; A=${@:-n n:calm h h:calm f f:calm w w:calm m m:calm r r:calm g c}
printf '%s\n' $A | grep -v '^c$' | xargs -P ${JOBS:-3} -I{} sh -c "x={}; timeout 200 python3 $H/s529_looks.py $W $T $P \$(echo \$x | tr ':' ' ') > $L/lk_{}_${W}x$T.log 2>&1"
case " $A " in *" c "*) timeout 200 python3 $H/s529_looks.py $W $T $P c > $L/lk_c_${W}x$T.log 2>&1;; esac
for p in $A; do echo "== $p $(tail -1 $L/lk_${p}_${W}x$T.log)"; grep -v "^PASS" $L/lk_${p}_${W}x$T.log | cut -c1-600 | head -12; done
