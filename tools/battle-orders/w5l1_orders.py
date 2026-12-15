"""W5-L1 Cinder Gate battle orders with keys (Claude, Dec 15, W5-L1 brief). Text is docs/W5-L1-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W5-L1 can decode. --ts prints the TypeScript bank; --check writes a check file of the keys and choices for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w5l1_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('arch', ['cliff', 'peak']), ('frost', ['ice', 'mist']), ('heal', ['grow', 'hide']),
    ('flew', ['ran', 'crept']), ('hook', ['net', 'rope']), ('bridge', ['road', 'gate']),
    ('cross', ['split', 'bend']), ('charge', ['march', 'dash']), ('spark', ['flash', 'coal']),
    ('slow', ['stop', 'trap']), ('rock', ['ledge', 'hill']), ('ash', ['smoke', 'dust']),
    ('pit', ['hole', 'cave']), ('north', ['south', 'east']), ('south', ['north', 'west']),
    ('fast', ['slow', 'weak']), ('slug', ['brute', 'beast']), ('grew', ['flew', 'drew']),
    ('weak', ['slow', 'sick']), ('zap', ['flame', 'frost']), ('dead', ['lost', 'sea']),
    ('see', ['find', 'spot']), ('shell', ['skin', 'hide']), ('hard', ['fast', 'quick']),
    ('forge', ['torch', 'stove']), ('storm', ['cloud', 'wind']), ('mark', ['find', 'pick']),
    ('lord', ['king', 'boss']), ('strong', ['still', 'bold']), ('quick', ['big', 'float']),
    ('think', ['plan', 'pick']), ('hot', ['cold', 'wet']), ('cross', ['pass', 'stop']),
    ('spend', ['save', 'keep']), ('rune', ['note', 'coin']), ('back', ['end', 'top']),
    ('red', ['black', 'gray']), ('part', ['bend', 'end']), ('horn', ['drum', 'bell']),
    ('torch', ['lamp', 'flame']), ('keep', ['set', 'aim']), ('wind', ['smoke', 'rain']),
    ('fell', ['fled', 'sank']), ('far', ['next', 'west']), ('yard', ['camp', 'ledge']),
    ('fast', ['slow', 'late']), ('sharp', ['flat', 'big']), ('job', ['run', 'shot']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W5-L1-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w5-l1 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'magma|cryo|runner|jelly|drift|barnacle|poison|\bgun|\bfire\b|burn|hurt', t.lower()), i
        out.append(('w5a%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W5_L1_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w5-l1 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
