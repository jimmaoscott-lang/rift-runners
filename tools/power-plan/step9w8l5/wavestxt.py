# wavestxt.py WAVES.json: the wave lists in plain words (Normal list, then the Easy list), total health and each creature's share.
import json, sys
N = {'riftchampion': 'Rift Champion', 'heartrift': 'The Heart of the Rift', 'gloommoth': 'Gloom Moth', 'prismdrake': 'Prism Drake', 'rifthydra': 'Rift Hydra', 'shadelord': 'Shade Lord', 'nullswarm': 'Null Swarm', 'mirrorknight': 'Mirror Knight', 'voidhulk': 'Void Hulk', 'tombswarm': 'Tomb Swarm', 'jettrooper': 'Jet Trooper', 'gundrone': 'Hornet Drone', 'crystalspider': 'Crystal Spider', 'shadowtwin': 'Shadow Twin', 'runegolem': 'Rune Golem', 'riftwraith': 'Rift Wraith'}
HP = {'riftchampion': 900, 'heartrift': 6000, 'gloommoth': 380, 'prismdrake': 560, 'rifthydra': 900 + 3 * 120, 'shadelord': 600, 'nullswarm': 120, 'mirrorknight': 700, 'riftwraith': 420, 'voidhulk': 1500, 'shadowtwin': 560, 'crystalspider': 500, 'runegolem': 700, 'tombswarm': 80, 'jettrooper': 200, 'gundrone': 220}
KILLS = {'rifthydra': 4, 'crystalspider': 4, 'shadowtwin': 3}
w = json.load(open(sys.argv[1]))
def show(title, waves, scale=1.0):
    print(title); tot = {}; al = 0
    for i, wv in enumerate(waves):
        parts = ['%s %d %s' % ('WEP'[g.get('path', 0)], round(g['count'] * scale), N[g['type']]) + (' (alone, %.1f s after the wave starts)' % g['delay'] if g['count'] == 1 and g.get('delay', 0) > 6 and i < 2 else '') for g in wv['groups']]
        h = sum(round(g['count'] * scale) * HP[g['type']] for g in wv['groups']) * wv['hp']; al += h
        for g in wv['groups']: tot[g['type']] = tot.get(g['type'], 0) + round(g['count'] * scale) * HP[g['type']] * wv['hp']
        print('  Wave %d (health x %.2f): %s. Kills %d, health %d' % (i + 1, wv['hp'], ', '.join(parts), sum(round(g['count'] * scale) * KILLS.get(g['type'], 1) for g in wv['groups']), round(h)))
    print('  Total health at health 1: %d. Shares: %s' % (round(al), ', '.join('%s %.1f%%' % (N[k], 100 * v / al) for k, v in sorted(tot.items(), key=lambda x: -x[1]))))
    print('  Counts: %s' % ', '.join('%d %s' % (sum(round(g['count'] * scale) for wv in waves for g in wv['groups'] if g['type'] == k), N[k]) for k in sorted(tot, key=lambda k: -tot[k])))
print('Heart of the Rift (W8-L5) draft waves. Start %s crystals. Health: %s. Count scale: %s. Level-only trap power: %s.' % (w.get('start'), w.get('balance'), w.get('countScale'), w.get('trapPower')))
print('W = west rift, E = east rift, P = the pit (the Heart, Final Wave with full locks only).')
print('Gaps inside a group: Rift Champion 1.6 s, Gloom Moth 0.6 s, Prism Drake 1.3 s, Rift Hydra 2.2 s, Shade Lord 1.4 s, Null Swarm 0.5 s. Each group starts 2.2 s after the one before it.')
show('Normal, Hard and Expert list (Expert sends 10% more of each, rounded):', w['waves'])
show('The same list as Expert sends it (counts x 1.1, rounded):', w['waves'], 1.1)
if w.get('wavesEasy'): show('Easy list:', w['wavesEasy'])
