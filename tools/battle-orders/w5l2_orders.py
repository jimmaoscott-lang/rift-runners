"""W5-L2 Lava Steps battle orders with keys (Claude, Dec 15, W5-L2 brief). Text is docs/W5-L2-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W5-L2 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w5l2_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('shrine', ['gate', 'ledge']), ('burst', ['shot', 'dart']), ('skin', ['shell', 'hide']),
    ('hurt', ['stop', 'slow']), ('herd', ['flock', 'pack']), ('bridge', ['road', 'step']),
    ('cliff', ['pool', 'gate']), ('edge', ['pool', 'path']), ('first', ['third', 'last']),
    ('third', ['first', 'last']), ('drake', ['slug', 'brute']), ('swirl', ['creep', 'dash']),
    ('herd', ['flock', 'pack']), ('curve', ['dive', 'glide']), ('firm', ['still', 'fast']),
    ('burn', ['melt', 'glow']), ('first', ['last', 'next']), ('frost', ['flame', 'zap']),
    ('fog', ['frost', 'flame']), ('bird', ['bat', 'hawk']), ('turn', ['run', 'hide']),
    ('dirt', ['rock', 'road']), ('imp', ['mite', 'drake']), ('harm', ['slow', 'stop']),
    ('start', ['end', 'top']), ('rune', ['note', 'card']), ('slick', ['hot', 'safe']),
    ('back', ['top', 'end']), ('turn', ['bridge', 'gate']), ('lurk', ['hide', 'wait']),
    ('churn', ['stir', 'dig']), ('shell', ['skin', 'hide']), ('pool', ['cliff', 'gate']),
    ('surge', ['storm', 'herd']), ('hurl', ['aim', 'lob']), ('third', ['first', 'last']),
    ('high', ['low', 'close']), ('burst', ['frost', 'flame']), ('storm', ['surge', 'wind']),
    ('fell', ['fled', 'sank']), ('shrine', ['gate', 'bridge']), ('burst', ['frost', 'zap']),
    ('slow', ['shoot', 'stop']), ('step', ['bridge', 'cliff']), ('first', ['last', 'big']),
    ('close', ['far', 'next']), ('cross', ['stand', 'wait']), ('safe', ['lost', 'hit']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W5-L2-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w5-l2 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'magma|cryo|runner|jelly|drift|barnacle|poison|\bgun|\bfire\b|lava|rocket|cinder|swarm', t.lower()), i
        out.append(('w5b%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W5_L2_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w5-l2 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
