# hpshare.py WAVES: wave health (creature health x wave hp), flier share, new-creature share. Planned creature numbers.
import json, sys
HP = {'tiderunner': 100, 'barnaclebrute': 360, 'magmaslug': 380, 'ashimp': 70, 'jellydrifter': 140, 'piratewraith': 190, 'reefcrab': 300, 'gullswarm': 40, 'mirrorcrab': 280, 'siren': 170, 'eelstrike': 150, 'deeplurker': 1100, 'rimehound': 80, 'stormhawk': 55, 'icegargoyle': 260, 'frostwitch': 180, 'cragtroll': 210, 'shellback': 240, 'wyvern': 150, 'galewraith': 165, 'avalancheram': 230}
FLY = {'ashimp', 'jellydrifter', 'piratewraith', 'gullswarm', 'stormhawk', 'icegargoyle', 'wyvern'}
FIREPROOF = {'magmaslug', 'ashimp'}
w = json.load(open(sys.argv[1]))['waves']
T = F = N = 0
for i, wv in enumerate(w):
    t = sum(HP[g['type']] * g['count'] for g in wv['groups']) * wv['hp']
    f = sum(HP[g['type']] * g['count'] for g in wv['groups'] if g['type'] in FLY) * wv['hp']
    n = sum(HP[g['type']] * g['count'] for g in wv['groups'] if g['type'] in FIREPROOF) * wv['hp']
    T += t; F += f; N += n
    print(i + 1, round(t), f'fliers {f / t:.0%}', f'fireproof {n / t:.0%}', ' '.join(f"{g['count']}{g['type'][:6]}{'' if g.get('path','both')=='both' else '('+str(g['path'])+')'}" for g in wv['groups']))
print('total', round(T), f'fliers {F / T:.0%}', f'fireproof {N / T:.0%}')
