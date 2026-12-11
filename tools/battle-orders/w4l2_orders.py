"""W4-L2 The Mirror Shoals battle orders with keys (Claude, Dec 11, S-167). Text is docs/W4-L2-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W4-L2 can decode. --ts prints the TypeScript bank; --check writes a check file of the keys and choices for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w4l2_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('road', ['coast', 'ground']), ('slow', ['hit', 'throw']), ('glass', ['big', 'gray']),
    ('south', ['east', 'west']), ('beam', ['light', 'flame']), ('gull', ['crow', 'hound']),
    ('east', ['west', 'south']), ('crowd', ['flock', 'load']), ('ground', ['road', 'coast']),
    ('high', ['low', 'out']), ('night', ['day', 'light']), ('mist', ['snow', 'cloud']),
    ('net', ['rock', 'rope']), ('boat', ['ship', 'dock']), ('hound', ['gull', 'crow']),
    ('scout', ['count', 'show']), ('town', ['house', 'coast']), ('right', ['left', 'south']),
    ('freeze', ['soak', 'slow']), ('load', ['show', 'throw']), ('zap', ['shout', 'throw']),
    ('rock', ['road', 'boat']), ('down', ['out', 'low']), ('light', ['beam', 'flame']),
    ('flock', ['crowd', 'load']), ('cloud', ['snow', 'mist']), ('count', ['scout', 'shout']),
    ('reach', ['load', 'show']), ('main', ['south', 'high']), ('soak', ['roast', 'toast']),
    ('crow', ['gull', 'hound']), ('dock', ['coast', 'road']), ('clean', ['bright', 'tight']),
    ('loud', ['proud', 'slow']), ('show', ['throw', 'count']), ('gate', ['house', 'town']),
    ('deep', ['brown', 'gray']), ('gap', ['mouth', 'bowl']), ('tight', ['low', 'proud']),
    ('coast', ['south', 'main']), ('spot', ['count', 'scout']), ('round', ['count', 'load']),
    ('shine', ['throw', 'load']), ('off', ['out', 'down']), ('stray', ['sway', 'grow']),
    ('snow', ['rain', 'mist']), ('proud', ['loud', 'slow']), ('sun', ['tide', 'light']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W4-L2-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w4-l2 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert 'crab' not in words and 'lurk' not in t.lower(), i
        out.append(('w4b%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W4_L2_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w4-l2 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
