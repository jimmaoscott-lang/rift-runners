"""W7-L2 Rune Hall battle orders with keys (Claude, Dec 22, W7-L2 brief). Text is docs/W7-L2-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W7-L2 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w7l2_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('slower', ['faster', 'safer']), ('fastest', ['biggest', 'easiest']), ('safely', ['sadly', 'slowly']),
    ('useless', ['useful', 'endless']), ('quickly', ['sadly', 'lately']), ('harmless', ['helpless', 'careless']),
    ('helpless', ['hopeful', 'harmless']), ('darkness', ['sickness', 'kindness']), ('clearly', ['nearly', 'slowly']),
    ('careful', ['painful', 'thankful']), ('careless', ['fearless', 'endless']), ('middle', ['candle', 'little']),
    ('useful', ['painful', 'hopeful']), ('stone', ['store', 'stole']), ('west', ['nest', 'vest']),
    ('north', ['forth', 'porch']), ('darker', ['harder', 'deeper']), ('strongest', ['longest', 'fastest']),
    ('line', ['lane', 'lime']), ('harder', ['darker', 'faster']), ('zap', ['zip', 'tap']),
    ('thankful', ['careful', 'helpful']), ('safest', ['fastest', 'deepest']), ('sadly', ['badly', 'safely']),
    ('treatment', ['shipment', 'payment']), ('shipment', ['statement', 'payment']),
    ('statement', ['settlement', 'agreement']), ('settlement', ['punishment', 'statement']),
    ('weakness', ['sickness', 'sadness']), ('kindness', ['darkness', 'weakness']),
    ('happiness', ['emptiness', 'sickness']), ('easily', ['happily', 'safely']), ('happily', ['easily', 'sadly']),
    ('slowly', ['safely', 'deeply']), ('suddenly', ['exactly', 'directly']), ('directly', ['instantly', 'perfectly']),
    ('instantly', ['suddenly', 'exactly']), ('perfectly', ['completely', 'directly']),
    ('completely', ['perfectly', 'suddenly']), ('powerful', ['respectful', 'successful']),
    ('powerless', ['regardless', 'fearless']), ('fearless', ['careless', 'helpless']),
    ('regardless', ['powerless', 'endless']), ('successful', ['respectful', 'powerful']),
    ('defender', ['invader', 'explorer']), ('explorer', ['defender', 'teacher']), ('invader', ['leader', 'defender']),
    ('endless', ['helpless', 'harmless']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W7-L2-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w7-l2 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|arrow|guard|\bhalf\b', t.lower()), i
        out.append(('w7b%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W7_L2_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w7-l2 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
