"""W6-L2 Hangar Nine battle orders with keys (Claude, Dec 19, W6-L2 brief). Text is docs/W6-L2-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W6-L2 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w6l2_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('defend', ['attack', 'forget']), ('fly', ['try', 'cry']), ('heavy', ['tiny', 'happy']),
    ('sonic', ['solid', 'silent']), ('protect', ['forget', 'collect']), ('runway', ['railway', 'railroad']),
    ('open', ['broken', 'secret']), ('pilot', ['tiger', 'hero']), ('try', ['cry', 'fly']),
    ('metal', ['model', 'planet']), ('zap', ['dart', 'burn']), ('push', ['pull', 'lift']),
    ('begin', ['finish', 'forget']), ('final', ['first', 'next']), ('radar', ['music', 'robot']),
    ('silent', ['sunny', 'funny']), ('never', ['seven', 'river']), ('bonus', ['basket', 'button']),
    ('seven', ['twenty', 'fifty']), ('solid', ['silent', 'sunny']), ('visit', ['finish', 'limit']),
    ('focus', ['music', 'bonus']), ('second', ['seven', 'sixty']), ('twenty', ['sixty', 'fifty']),
    ('wing', ['bot', 'jet']), ('shell', ['wing', 'tail']), ('jump', ['stop', 'miss']),
    ('frost', ['flame', 'zap']), ('limit', ['level', 'model']), ('windy', ['sunny', 'dirty']),
    ('sunny', ['windy', 'funny']), ('dry', ['wet', 'damp']), ('why', ['who', 'what']),
    ('tiny', ['heavy', 'happy']), ('navy', ['army', 'party']), ('army', ['navy', 'party']),
    ('duty', ['party', 'plenty']), ('plenty', ['twenty', 'sixty']), ('crazy', ['funny', 'dirty']),
    ('broken', ['open', 'frozen']), ('secret', ['signal', 'second']), ('human', ['hero', 'tiger']),
    ('travel', ['level', 'model']), ('moment', ['model', 'metal']), ('comet', ['planet', 'cabin']),
    ('cabin', ['comet', 'planet']), ('finish', ['begin', 'visit']), ('hero', ['zero', 'robot']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W6-L2-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w6-l2 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|glider|hangar|shield|\bmech\b|\bits\b', t.lower()), i
        out.append(('w6b%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W6_L2_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w6-l2 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
