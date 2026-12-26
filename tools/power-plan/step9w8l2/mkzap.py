# mkzap.py: three hand plans for the "is zap a trap on Easy" check (Dec 26). All at the crossing and inside the loop.
# zap_only: only towers whose harm is a zap (Tesla, Arc Lance, Drone Bay, Shock Trap). beam_only: only beams of light (Laser,
# Prism, Ion Beam, Orbital Laser). zap_beam: half of each. No Radar, no Photon Spire, no Gamma Ray. fixp.sh moves them to legal ground.
import json
def tw(i, t, u, v, w, up=True):
    ups = [{'level': 2, 'buyBeforeWave': w + 1, 'order': 100 + 3 * i}, {'level': 3, 'buyBeforeWave': w + 2, 'order': 101 + 3 * i}] if up else []
    return {'id': 't%d' % i, 'type': t, 'position': {'u': u, 'v': v}, 'buyBeforeWave': w, 'upgrades': ups, 'targetMode': 'first', 'order': i}
SP = [(.47, .50), (.43, .47), (.51, .47), (.47, .33), (.47, .57), (.40, .53), (.54, .53), (.44, .60)]
def plan(types): return [tw(i + 1, t, *SP[i], 1 + i // 2) for i, t in enumerate(types)]
Z = plan(['tesla', 'tesla', 'arclance', 'drone', 'tesla', 'arclance', 'drone', 'tesla']); Z.append(tw(9, 'shocktrap', .455, .397, 3)); Z.append(tw(10, 'shocktrap', .485, .423, 4))
json.dump(Z, open('smart/zap_only.json', 'w'))
json.dump(plan(['laser', 'prism', 'ion', 'laser', 'prism', 'orbital', 'ion', 'prism']), open('smart/beam_only.json', 'w'))
json.dump(plan(['tesla', 'laser', 'prism', 'arclance', 'tesla', 'ion', 'drone', 'prism']), open('smart/zap_beam.json', 'w'))
