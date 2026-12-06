#!/usr/bin/env python3
"""Measurement only: export buildContext from a scratch copy's powerPlanRunner.ts so pp_extras.mts
can replay each seed's best plan. Changes no number. Usage: measure_patch.py COPY/src/balance/powerPlanRunner.ts"""
import sys
p = sys.argv[1]
t = open(p).read()
if 'export function buildContext(' not in t:
    assert t.count('\nfunction buildContext(') == 1
    open(p, 'w').write(t.replace('\nfunction buildContext(', '\nexport function buildContext('))
print('measure: buildContext exported in', p)
