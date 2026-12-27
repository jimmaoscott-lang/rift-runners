#!/usr/bin/env python3
"""mkmap.py: writes map.json, the picked Leech Hollow sketch (round 4: S_900_230_170_170_1240_380_760, slope band 90 px, camp
yard 115 px). The road drops from the rift on the north edge into the hollow, runs east along the top of the floor, makes a
hairpin, runs the whole length of the floor back west, makes a second hairpin and runs east to the camp, which sits in a
round yard. The slope is one band round the floor, open at the rift. Env OUT, BAND, YARD, FLOOR."""
import json, os
from mkmaps import S
band = int(os.environ.get('BAND', 90)); yard = int(os.environ.get('YARD', 115)); floor = int(os.environ.get('FLOOR', 55))
m = S(900, 230, 170, 170, 1240, 380, 760, band=band, floor=floor, camp_r=yard, warden=[round(855 / 1600, 4), round(595 / 900, 4)])
m['name'] = 'hollow'
# one slope polygon: drop slivers smaller than a tower
m['noBuildPolys'] = [p for p in m['noBuildPolys'] if len(p['points']) > 6 or 'rift' in p['label']]
json.dump(m, open(os.environ.get('OUT', 'map.json'), 'w')); print(m['pathUv']); print([(p['label'], len(p['points'])) for p in m['noBuildPolys']])
