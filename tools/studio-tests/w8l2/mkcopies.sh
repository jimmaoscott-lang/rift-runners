#!/bin/bash
# Fresh scratch copies of the Studio, one per prompt, each on top of the one before. Usage: mkcopies.sh BASE OUT step...
# steps: 465 466 469 470 471 473 474 475
set -e
B=$1; O=$2; shift 2; H=$(cd "$(dirname "$0")" && pwd); prev=$B
for s in "$@"; do rm -rf $O/s$s; mkdir -p $O/s$s; (cd $prev; tar cf - --exclude=node_modules --exclude=dist --exclude=.git .) | tar xf - -C $O/s$s; ln -s $(readlink -f $B/node_modules) $O/s$s/node_modules; python3 $H/s${s}_patch.py $O/s$s; prev=$O/s$s; done
