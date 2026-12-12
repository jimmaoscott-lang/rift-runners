"""W4-L4 Barnacle Wreck battle orders with keys (Claude, Dec 12, S-188). Text is docs/W4-L4-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W4-L4 can decode. --ts prints the TypeScript bank; --check writes a check file of the keys and choices for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w4l4_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('hull', ['mast', 'keel']), ('fog', ['flame', 'frost']), ('crack', ['hole', 'gap']),
    ('flew', ['grew', 'drew']), ('hook', ['net', 'rope']), ('soon', ['now', 'next']),
    ('see', ['spot', 'find']), ('head', ['hand', 'foot']), ('spread', ['set', 'drop']),
    ('grew', ['flew', 'drew']), ('east', ['west', 'south']), ('stood', ['shook', 'took']),
    ('bend', ['gate', 'hill']), ('due', ['true', 'blue']), ('breath', ['bread', 'thread']),
    ('melt', ['crack', 'split']), ('wind', ['tide', 'rain']), ('bell', ['ship', 'boat']),
    ('road', ['reef', 'hull']), ('slow', ['quick', 'weak']), ('flame', ['frost', 'zap']),
    ('heal', ['help', 'feed']), ('threat', ['thread', 'treat']), ('need', ['keep', 'find']),
    ('roof', ['mast', 'hull']), ('wood', ['wool', 'rope']), ('crew', ['team', 'band']),
    ('chew', ['chop', 'chase']), ('last', ['next', 'main']), ('gap', ['hole', 'crack']),
    ('shift', ['drop', 'rise']), ('green', ['blue', 'gray']), ('took', ['shook', 'stood']),
    ('bunch', ['crowd', 'line']), ('quick', ['weak', 'big']), ('drew', ['flew', 'grew']),
    ('pack', ['crowd', 'flock']), ('moon', ['sun', 'tide']), ('clue', ['note', 'map']),
    ('fell', ['fled', 'sank']), ('post', ['spot', 'place']), ('set', ['spread', 'lit']),
    ('blue', ['green', 'gray']), ('lob', ['drop', 'toss']), ('map', ['plan', 'list']),
    ('hook', ['net', 'spike']), ('health', ['wealth', 'breath']), ('safe', ['still', 'free']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W4-L4-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w4-l4 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'crab|lurk|siren|runner|jelly|drift|stalk|barnacle|poison|\bgun', t.lower()), i
        out.append(('w4d%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W4_L4_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w4-l4 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
