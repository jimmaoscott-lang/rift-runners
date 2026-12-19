"""W6-L3 Cloud Deck battle orders with keys (Claude, Dec 19, W6-L3 brief). Text is docs/W6-L3-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W6-L3 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w6l3_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('battle', ['bottle', 'table']), ('hide', ['seek', 'jump']), ('radar', ['robot', 'pilot']),
    ('middle', ['little', 'single']), ('open', ['broken', 'secret']), ('little', ['middle', 'simple']),
    ('zap', ['blast', 'dart']), ('simple', ['single', 'purple']), ('single', ['simple', 'little']),
    ('circle', ['cable', 'candle']), ('handle', ['candle', 'huddle']), ('purple', ['marble', 'simple']),
    ('rumble', ['tumble', 'puzzle']), ('tumble', ['rumble', 'huddle']), ('startle', ['sparkle', 'settle']),
    ('surprise', ['sandwich', 'sentry']), ('throttle', ['bottle', 'battle']), ('shuttle', ['settle', 'puzzle']),
    ('eagle', ['beetle', 'needle']), ('puzzle', ['battle', 'bottle']), ('able', ['idle', 'table']),
    ('idle', ['able', 'angle']), ('noble', ['stable', 'table']), ('stable', ['table', 'cable']),
    ('angle', ['eagle', 'table']), ('topple', ['settle', 'tumble']), ('scramble', ['struggle', 'startle']),
    ('struggle', ['scramble', 'shuttle']), ('settle', ['shuttle', 'sparkle']), ('hundred', ['seven', 'twenty']),
    ('monster', ['partner', 'fortress']), ('complete', ['complex', 'explain']), ('complex', ['complete', 'empty']),
    ('district', ['fortress', 'address']), ('extra', ['empty', 'entry']), ('partner', ['monster', 'sentry']),
    ('conflict', ['contrast', 'construct']), ('extreme', ['extra', 'empty']), ('empty', ['angry', 'hungry']),
    ('instant', ['inspect', 'instruct']), ('angry', ['hungry', 'empty']), ('hungry', ['angry', 'sentry']),
    ('explore', ['explode', 'explain']), ('explode', ['explore', 'extreme']), ('inspect', ['instruct', 'instant']),
    ('fortress', ['district', 'monster']), ('sentry', ['entry', 'empty']), ('transmit', ['construct', 'instruct']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W6-L3-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w6-l3 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|glider|\bdeck\b|shield|\bmech\b|\bits\b|\blens\b', t.lower()), i
        out.append(('w6c%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W6_L3_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w6-l3 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
