"""W6-L5 Overlord Spire battle orders with keys (Claude, Dec 22, stage 2). Text is docs/W6-L5-ORDERS-AND-SEAL.md section 1,
word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W6-L5 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w6l5_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('beacon', ['basket', 'hornet']), ('huge', ['heavy', 'angry']), ('metal', ['solid', 'plastic']),
    ('shell', ['shed', 'smell']), ('target', ['magnet', 'basket']), ('burn', ['turn', 'born']),
    ('escort', ['airship', 'enemy']), ('protect', ['program', 'pilot']), ('hold', ['keep', 'lock']),
    ('fortress', ['monster', 'hundred']), ('swarm', ['storm', 'sharp']), ('strong', ['single', 'second']),
    ('zigzag', ['bend', 'circle']), ('twice', ['first', 'hard']), ('cannon', ['cabin', 'helmet']),
    ('far', ['back', 'down']), ('radar', ['radio', 'robot']), ('brute', ['robot', 'ray']),
    ('crack', ['black', 'crash']), ('airship', ['spaceship', 'takeoff']), ('far', ['back', 'down']),
    ('slip', ['run', 'fly']), ('float', ['drift', 'stop']), ('robot', ['radar', 'zero']),
    ('remember', ['understand', 'important']), ('share', ['finish', 'begin']), ('cash', ['time', 'fuel']),
    ('spare', ['secret', 'bonus']), ('scout', ['final', 'next']), ('giant', ['lion', 'quiet']),
    ('skyscraper', ['helicopter', 'satellite']), ('robot', ['monster', 'pilot']), ('enemy', ['energy', 'animal']),
    ('propeller', ['helicopter', 'gigantic']), ('hope', ['hop', 'home']), ('sharp', ['silent', 'strong']),
    ('hurt', ['hunt', 'hot']), ('brave', ['grave', 'brain']), ('quiet', ['quick', 'giant']),
    ('coat', ['shell', 'skin']), ('melt', ['crack', 'pass']), ('rift', ['lift', 'raft']),
    ('wave', ['cave', 'save']), ('duel', ['battle', 'puzzle']), ('fantastic', ['gigantic', 'magnetic']),
    ('near', ['over', 'by']), ('end', ['beacon', 'rift']), ('shut', ['end', 'drop']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W6-L5-ORDERS-AND-SEAL.md'), encoding='utf-8').read()
    blk = doc.split('## 1. Battle orders')[1].split('<!-- check: w6-boss -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|glider|\bdeck\b|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|orbital', t.lower()), i
        out.append(('w6e%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W6_L5_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w6-boss -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
