# mkmaps2.py: second round (m2.json). Round one scored 0.59 to 0.81: after the cross beam the two legs were too far
# apart for one tower to see both. Here the legs stand closer (a short cross beam), and each leg can step out and back
# (a bay) so there is tower ground that sees both legs.
import json, itertools
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for leg, jog, by, topin in itertools.product([0.40, 0.43, 0.46], [0, 1, 2], [0.36, 0.44], [0, 1]):
    L, R = leg, 1 - leg; ay = 0.88
    ty = 0.12
    a = [[0.03, ty]]; b = [[0.97, ty]]
    if topin:  # the top runs step down once on the way in
        a += [[0.20, ty], [0.20, 0.22], [L, 0.22]]; b += [[0.80, ty], [0.80, 0.22], [R, 0.22]]
    else:
        a += [[L, ty]]; b += [[R, ty]]
    a += [[L, by], [R, by]]; b += [[R, by], [L, by]]
    if jog == 0:
        a += [[R, ay]]; b += [[L, ay]]
    elif jog == 1:  # east leg steps out and back in; west leg straight
        a += [[R, 0.58], [R + 0.20, 0.58], [R + 0.20, ay]]; b += [[L, ay]]
    else:           # both legs step: east out, west in toward the middle and back
        a += [[R, 0.58], [R + 0.20, 0.58], [R + 0.20, ay]]
        b += [[L, 0.60], [L - 0.06, 0.60], [L - 0.06, 0.74], [L, 0.74], [L, ay]]
    camp = [0.50, ay]; a.append(camp); b.append(camp)
    A = [[round(u, 3), round(v, 3)] for u, v in a]; B = [[round(u, 3), round(v, 3)] for u, v in b]
    sky = [rect(0.0, 0.80, 0.30, 1.0, 'open sky: the low corner'), rect(0.86, 0.0, 1.0, 0.0001, 'x')][:1]
    cands.append({'name': f'Storm Gantry sketch 2: leg {leg}, jog {jog}, beam {by}, top step {topin}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': camp,
                  'wardenUv': [0.50, 0.96], 'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open('m2.json', 'w')); print(len(cands), 'candidates')
