"""W6-L1 Skyport Docks battle orders with keys (Claude, Dec 17, W6-L1 brief). Text is docs/W6-L1-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W6-L1 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w6l1_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('airport', ['market', 'garden']), ('west', ['east', 'north']), ('shell', ['wing', 'tail']),
    ('bridge', ['ledge', 'ridge']), ('west', ['north', 'south']), ('hub', ['top', 'end']),
    ('build', ['stand', 'sit']), ('attack', ['follow', 'forget']), ('drone', ['bot', 'wing']),
    ('target', ['signal', 'problem']), ('zap', ['dart', 'burn']), ('dart', ['zap', 'blast']),
    ('signal', ['target', 'button']), ('first', ['last', 'next']), ('reach', ['miss', 'stop']),
    ('forget', ['follow', 'collect']), ('slow', ['fast', 'quick']), ('short', ['low', 'light']),
    ('basket', ['bottom', 'cannon']), ('best', ['worst', 'last']), ('bottom', ['border', 'basket']),
    ('sunlight', ['moonlight', 'midnight']), ('plastic', ['silver', 'garden']), ('escape', ['attack', 'rescue']),
    ('hound', ['bot', 'wing']), ('hit', ['trap', 'stop']), ('shade', ['bot', 'wing']),
    ('frost', ['flame', 'zap']), ('follow', ['forget', 'attack']), ('wing', ['bot', 'shade']),
    ('midnight', ['sunset', 'sunlight']), ('storm', ['wind', 'rain']), ('airship', ['airport', 'spaceship']),
    ('collect', ['forget', 'connect']), ('cannon', ['magnet', 'basket']), ('common', ['normal', 'perfect']),
    ('kind', ['wave', 'spot']), ('border', ['bottom', 'pattern']), ('sunset', ['sunrise', 'midnight']),
    ('dive', ['crawl', 'sleep']), ('problem', ['contest', 'pattern']), ('crash', ['wait', 'nap']),
    ('magnet', ['cannon', 'helmet']), ('first', ['last', 'next']), ('dock', ['hub', 'bridge']),
    ('long', ['short', 'thin']), ('trap', ['drone', 'dart']), ('airport', ['dock', 'bridge']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W6-L1-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w6-l1 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|\bsky\b|tower|glider|hover|\bdeck\b|lighthouse', t.lower()), i
        out.append(('w6a%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W6_L1_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w6-l1 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
