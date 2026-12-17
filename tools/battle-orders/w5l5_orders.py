"""W5-L5 Titan Forge battle orders with keys (Claude, Dec 17, stage 2). Text is docs/W5-L5-ORDERS-AND-SEAL.md section 1
word for word. Each order: (key, [two wrong choices]). The key is in the order; neither choice is.
Run: python3 -I tools/battle-orders/w5l5_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('flare', ['gate', 'wall']), ('stone', ['wood', 'ice']), ('frost', ['smoke', 'ash']), ('hurt', ['heal', 'help']),
    ('torch', ['trap', 'net']), ('scorch', ['skip', 'cool']), ('turn', ['top', 'stop']), ('curl', ['wall', 'hole']),
    ('heart', ['back', 'top']), ('rise', ['drop', 'sleep']), ('freeze', ['melt', 'heal']), ('road', ['gate', 'cliff']),
    ('slow', ['fast', 'quick']), ('big', ['thin', 'weak']), ('strike', ['skip', 'miss']), ('smoke', ['rain', 'snow']),
    ('spare', ['lost', 'wet']), ('rune', ['note', 'card']), ('firm', ['back', 'still']), ('share', ['skip', 'hoard']),
    ('past', ['back', 'home']), ('soar', ['sink', 'swim']), ('hide', ['sing', 'heal']), ('shell', ['wing', 'tail']),
    ('charge', ['sleep', 'crawl']), ('heal', ['sing', 'swim']), ('swarm', ['storm', 'cart']), ('watch', ['run', 'road']),
    ('plan', ['map', 'job']), ('safe', ['lost', 'hot']), ('roar', ['hiss', 'song']), ('spot', ['time', 'tool']),
    ('first', ['last', 'next']), ('spark', ['stone', 'bird']), ('win', ['flee', 'quit']), ('hurt', ['lost', 'well']),
    ('heat', ['frost', 'light']), ('near', ['far', 'west']), ('still', ['loud', 'red']), ('shut', ['grow', 'glow']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W5-L5-ORDERS-AND-SEAL.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w5-boss -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 40 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        out.append(('w5e%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W5_L5_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w5-boss -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
