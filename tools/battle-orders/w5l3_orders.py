"""W5-L3 Obsidian Hall battle orders with keys (Claude, Dec 16, W5-L3 brief). Text is docs/W5-L3-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W5-L3 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w5l2_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('throne', ['gate', 'wall']), ('beam', ['burst', 'dart']), ('smoke', ['ash', 'dust']),
    ('see', ['find', 'stop']), ('west', ['north', 'south']), ('dart', ['zap', 'beam']),
    ('jump', ['slip', 'hop']), ('wave', ['squad', 'shade']), ('west', ['east', 'north']),
    ('east', ['west', 'north']), ('swarm', ['skip', 'pass']), ('horn', ['bell', 'drum']),
    ('more', ['less', 'few']), ('score', ['miss', 'drop']), ('slow', ['quick', 'big']),
    ('quick', ['slow', 'big']), ('store', ['bit', 'scrap']), ('short', ['low', 'light']),
    ('worm', ['bug', 'snake']), ('read', ['run', 'hide']), ('soar', ['sink', 'crawl']),
    ('roar', ['hiss', 'growl']), ('burst', ['dart', 'zap']), ('slug', ['mite', 'drake']),
    ('mite', ['knight', 'drake']), ('glass', ['stone', 'sand']), ('swap', ['save', 'lock']),
    ('worst', ['best', 'last']), ('wore', ['chose', 'saw']), ('wall', ['pool', 'gate']),
    ('pool', ['wall', 'road']), ('mite', ['imp', 'beast']), ('three', ['two', 'five']),
    ('keep', ['make', 'hold']), ('slip', ['jump', 'stop']), ('join', ['bend', 'end']),
    ('wear', ['knock', 'bring']), ('war', ['bell', 'drum']), ('fell', ['fled', 'won']),
    ('beam', ['burst', 'dart']), ('move', ['shot', 'trap']), ('thick', ['thin', 'dim']),
    ('back', ['top', 'end']), ('knight', ['mite', 'drake']), ('win', ['quit', 'flee']),
    ('wasp', ['bat', 'hawk']), ('work', ['part', 'best']), ('throne', ['gate', 'road']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W5-L3-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w5-l3 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'magma|cryo|obsidian|phantom|prism|lens|\bhall\b|\bgun|\bfire\b|lava|rocket|cinder', t.lower()), i
        out.append(('w5c%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W5_L3_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w5-l3 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
