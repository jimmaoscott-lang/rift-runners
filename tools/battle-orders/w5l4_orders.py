"""W5-L4 Charger Ridge battle orders with keys (Claude, Dec 17, W5-L4 brief). Text is docs/W5-L4-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W5-L4 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w5l4_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('flare', ['gate', 'wall']), ('charge', ['crawl', 'sleep']), ('shock', ['blast', 'burn']),
    ('stun', ['heal', 'feed']), ('care', ['hold', 'charge']), ('fast', ['slow', 'late']),
    ('burn', ['zap', 'shock']), ('near', ['far', 'lost']), ('west', ['east', 'north']),
    ('east', ['west', 'north']), ('long', ['short', 'steep']), ('bend', ['end', 'top']),
    ('care', ['luck', 'speed']), ('hide', ['horn', 'tail']), ('stare', ['sleep', 'sit']),
    ('spare', ['last', 'big']), ('read', ['find', 'get']), ('air', ['smoke', 'dust']),
    ('bear', ['deer', 'hare']), ('dash', ['crawl', 'creep']), ('cheer', ['groan', 'sneer']),
    ('soar', ['sink', 'crawl']), ('herd', ['flock', 'pack']), ('fear', ['hope', 'pain']),
    ('deep', ['flat', 'wide']), ('smoke', ['ash', 'dust']), ('dart', ['zap', 'beam']),
    ('clear', ['dim', 'lost']), ('share', ['hoard', 'skip']), ('glare', ['roar', 'charge']),
    ('slip', ['jump', 'stop']), ('snare', ['net', 'pit']), ('sharp', ['dull', 'soft']),
    ('road', ['ridge', 'bend']), ('veer', ['stop', 'spin']), ('hope', ['wish', 'plan']),
    ('pack', ['herd', 'flock']), ('freeze', ['melt', 'run']), ('steep', ['flat', 'low']),
    ('strike', ['miss', 'skip']), ('trap', ['beam', 'dart']), ('first', ['next', 'best']),
    ('quick', ['slow', 'big']), ('first', ['last', 'next']), ('hold', ['light', 'watch']),
    ('deer', ['bear', 'hare']), ('air', ['road', 'ground']), ('flare', ['ridge', 'road']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W5-L4-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w5-l4 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'magma|cryo|obsidian|phantom|prism|lens|\bhall\b|\bgun|\bfire\b|lava|rocket|cinder|charger|ember|guard', t.lower()), i
        out.append(('w5d%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W5_L4_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w5-l4 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
