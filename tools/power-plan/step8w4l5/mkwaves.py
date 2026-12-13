# mkwaves.py OUT.json [variant]: W4-L5 waves from the locked planned waves, with every group alternating the two roads,
# the Leviathan only in the Final Wave on road B, and Eel Strikes (new, leap Golems and Spike Pits).
# variant 'plan' = planned waves only (no eels, boss on road B); 'v1' = with eels.
import json, sys
v = sys.argv[2] if len(sys.argv) > 2 else 'v1'
B = 'both'
def g(t, n, gap, delay=0, path=B, **kw):
    d = {'type': t, 'count': n, 'gap': gap, 'path': path}
    if delay: d['delay'] = delay
    d.update(kw); return d
plan = [
 (1.12, 'intro', [g('reefcrab',5,2.2), g('gullswarm',6,0.5,4), g('piratewraith',1,1,9,0)]),
 (1.30, 'intro', [g('mirrorcrab',5,2.2), g('piratewraith',3,2,3), g('barnaclebrute',2,3,6), g('tiderunner',5,0.6,10)]),
 (1.50, 'normal', [g('barnaclebrute',4,2.4), g('piratewraith',4,1.8,3), g('siren',3,2.4,6), g('jellydrifter',5,1.4,9)]),
 (1.74, 'test', [g('reefcrab',6,2), g('deeplurker',2,4,3), g('piratewraith',5,1.6,7), g('tiderunner',8,0.5,11)]),
 (2.00, 'normal', [g('mirrorcrab',7,1.8), g('barnaclebrute',5,2.2,3), g('piratewraith',6,1.5,6), g('siren',4,2,9), g('gullswarm',12,0.4,12)]),
 (2.28, 'spike', [g('barnaclebrute',6,2), g('jellydrifter',8,1.2,3), g('deeplurker',2,4,6), g('piratewraith',7,1.4,10), g('tiderunner',10,0.45,13)]),
 (2.55, 'spike', [g('leviathan',1,1,0,1,finalOnly=True), g('siren',4,2,4), g('barnaclebrute',6,2,7), g('piratewraith',8,1.3,10), g('deeplurker',2,4,14)]),
]
if v != 'plan':
    plan[1][2][3] = g('tiderunner',4,0.6,10); plan[1][2].append(g('eelstrike',1,1,15,1))
    plan[2][2].append(g('eelstrike',4,0.7,12))
    plan[3][2][3] = g('eelstrike',8,0.6,11)
    plan[4][2].append(g('eelstrike',4,0.6,15))
    plan[5][2][4] = g('tiderunner',6,0.45,13); plan[5][2].append(g('eelstrike',6,0.6,16))
    plan[6][2].append(g('eelstrike',6,0.6,12))
waves = [{'hp': hp, 'label': lab, 'groups': grp} for hp, lab, grp in plan]
json.dump({'waves': waves}, open(sys.argv[1], 'w'), indent=1)
