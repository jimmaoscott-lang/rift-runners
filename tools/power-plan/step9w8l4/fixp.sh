#!/bin/bash
# fixp.sh PLAN...: move illegal towers of each plan to legal ground (plan.mts FIX=1) and keep the result.
for p in "$@"; do FIX=1 FIXR=0.2 SEEDS=1 $TSX plan.mts $p easy 0.1 ${W:-./waves_draft.json} 2>/dev/null | grep '^\[' | head -1 > $p.f && [ -s $p.f ] && mv $p.f $p; done
