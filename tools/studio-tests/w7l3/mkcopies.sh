#!/bin/bash
# Fresh scratch copies of the Studio, one per prompt, each on top of the one before. Usage: mkcopies.sh BASE OUT step...
# steps: 395 396 400 401 402 404
set -e
B=$1; O=$2; shift 2; H=$(cd "$(dirname "$0")" && pwd); prev=$B
for s in "$@"; do rm -rf $O/s$s; cp -r $prev $O/s$s; python3 $H/s${s}_patch.py $O/s$s; prev=$O/s$s; done
