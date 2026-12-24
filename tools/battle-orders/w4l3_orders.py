"""W4-L3 Siren Reef battle orders with keys (Claude, Dec 12, S-176). Text is docs/W4-L3-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W4-L3 can decode. --ts prints the TypeScript bank; --check writes a check file of the keys and choices for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w4l3_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('reef', ['coast', 'road']), ('shell', ['net', 'rock']), ('heal', ['slow', 'stop']),
    ('join', ['meet', 'help']), ('frost', ['flame', 'zap']), ('crowd', ['flock', 'hawk']),
    ('dawn', ['night', 'day']), ('pause', ['haul', 'cause']), ('knock', ['knot', 'kneel']),
    ('hawk', ['crow', 'gull']), ('choice', ['voice', 'noise']), ('voice', ['choice', 'noise']),
    ('crawl', ['run', 'swim']), ('past', ['cast', 'last']), ('back', ['side', 'top']),
    ('wreck', ['wrap', 'write']), ('write', ['set', 'note']), ('kneel', ['knock', 'crawl']),
    ('raw', ['wet', 'strong']), ('long', ['strong', 'wrong']), ('glass', ['big', 'song']),
    ('slip', ['get', 'run']), ('haul', ['crawl', 'draw']), ('boil', ['spoil', 'join']),
    ('weak', ['strong', 'quick']), ('spoil', ['drop', 'keep']), ('draw', ['haul', 'crawl']),
    ('claw', ['paw', 'jaw']), ('joy', ['toy', 'boy']), ('toy', ['play', 'fight']),
    ('wrong', ['long', 'strong']), ('knot', ['knock', 'rope']), ('launch', ['haul', 'pause']),
    ('thaw', ['melt', 'crack']), ('hoist', ['point', 'join']), ('noise', ['voice', 'choice']),
    ('east', ['south', 'main']), ('dive', ['hunt', 'wind']), ('boat', ['ship', 'dock']),
    ('strong', ['weak', 'quick']), ('proud', ['still', 'strong']), ('point', ['run', 'crawl']),
    ('hunt', ['dive', 'crawl']), ('quick', ['weak', 'big']), ('fault', ['job', 'plan']),
    ('song', ['quick', 'glass']), ('bunch', ['crowd', 'flock']), ('sun', ['tide', 'light']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W4-L3-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w4-l3 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'crab|lurk|siren|runner|\bgun', t.lower()), i
        out.append(('w4c%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W4_L3_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w4-l3 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
