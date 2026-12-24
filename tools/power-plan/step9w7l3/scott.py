"""Mr. Scott's winning Expert plan on Gilded Crypt (Dec 24, his screenshot: Expert, third try, Anchor 13 of 20). Towers, spots and
specialties are read from the picture; it does not show the buying order, so three guesses are written. Usage: python3 scott.py OUTDIR"""
import json, sys
T = [('ember',1053,425,'b',3),('arclance',930,332,None,3),('gammaray',482,424,'b',3),('gammaray',1143,287,'b',3),('chrono',865,483,'b',3),('arclance',1003,526,'b',3),('orbital',729,447,'a',3),('radar',1005,622,None,1)]
ORD = {'spread': [0,1,2,3,4,5,6,7], 'ray_first': [2,0,3,1,4,5,6,7], 'lance_first': [1,5,0,2,4,3,6,7]}
for name, o in ORD.items():
  P, n = [], 0
  for i, k in enumerate(o):
    t, x, y, sp, lv = T[k]; w = 1 if i < 4 else 2 + (i - 4) // 2; n += 1; up = []
    for q in ([{'level': 2}, {'level': 3}] if lv == 3 else []) + ([{'spec': sp}] if sp else []): up.append({**q, 'buyBeforeWave': min(7, w + 1 + len(up)), 'order': 10 + i * 4 + len(up)})
    P.append({'id': f'scott-{i+1}', 'type': t, 'position': {'u': round((x - 54) / 1359, 4), 'v': round((y - 7) / 764.4, 4)}, 'buyBeforeWave': w, 'upgrades': up, 'targetMode': 'first', 'order': n})
  json.dump(P, open(f'{sys.argv[1]}/scott_{name}.json', 'w'))
