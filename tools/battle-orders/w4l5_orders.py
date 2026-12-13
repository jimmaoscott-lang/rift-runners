"""W4-L5 The Leviathan Deep battle orders and the World 4 Rift Seal, with keys (Claude, Dec 13, S-202). Text is
docs/W4-L5-ORDERS-AND-SEAL.md word for word. Orders: 12 own cards (ids w4e01 to w4e12) plus 36 reused from the four
World 4 banks (9 each), 48 in all; the first order of a battle always comes from the 12 own cards.
Run: python3 -I tools/battle-orders/w4l5_orders.py [--ts | --seal-ts | --check OUT.md]
  --ts       prints the TypeScript for the orders
  --seal-ts  prints the TypeScript for the Seal passage
  --check    writes a check file of the own cards' keys and choices and the Seal's keys and choices
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DOC = os.path.join(ROOT, 'docs', 'W4-L5-ORDERS-AND-SEAL.md')
KEYS = [
    ('east', ['west', 'south']), ('bell', ['boat', 'reef']), ('flew', ['grew', 'threw']), ('see', ['spot', 'find']),
    ('deep', ['cool', 'slow']), ('drag', ['sink', 'toss']), ('leap', ['seal', 'loop']), ('quick', ['slow', 'weak']),
    ('west', ['south', 'main']), ('pack', ['crew', 'wave']), ('next', ['last', 'then']), ('line', ['gate', 'post']),
]
REUSED = [
    'w4a02', 'w4a04', 'w4a09', 'w4a10', 'w4a19', 'w4a23', 'w4a26', 'w4a29', 'w4a32',
    'w4b03', 'w4b05', 'w4b07', 'w4b13', 'w4b19', 'w4b21', 'w4b25', 'w4b30', 'w4b37',
    'w4c02', 'w4c03', 'w4c05', 'w4c15', 'w4c22', 'w4c25', 'w4c33', 'w4c44', 'w4c46',
    'w4d02', 'w4d03', 'w4d04', 'w4d05', 'w4d14', 'w4d15', 'w4d17', 'w4d29', 'w4d34',
]
SEAL_ID, SEAL_TITLE = 'w4-seal-deep-still', 'The Deep Went Still'


def doc():
    return open(DOC, encoding='utf-8').read()


def own_orders():
    blk = doc().split('<!-- check: w4-boss -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 12 == len(KEYS), len(lines)
    table = {}
    for m in re.finditer(r'^\| (\d+) \| (\w+) \| (\w+), (\w+) \|$', doc(), re.M):
        table[int(m.group(1))] = (m.group(2), [m.group(3), m.group(4)])
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        assert table[i] == (k, o), (i, table.get(i), (k, o))
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'crab|lurk|siren|runner|jelly|drift|stalk|barnacle|poison|wraith|leviathan|\bgun', t.lower()), i
        out.append(('w4e%02d' % i, t, k, o))
    return out


def seal():
    d = doc()
    blk = d.split('<!-- check: w4-boss -->')[2].split('<!-- end check -->')[0]
    parts = re.split(r'^### (Short|Normal|Long)\n', blk, flags=re.M)
    sent = {}
    for name, body in zip(parts[1::2], parts[2::2]):
        sent[name.lower()] = [l.strip() for l in body.strip().split('\n') if l.strip()]
    checks = {'short': [], 'normal': [], 'long': []}
    for m in re.finditer(r'^\| (Short|Normal|Long) \| (\d+) \| (\w+) \| (\w+), (\w+) \|$', d, re.M):
        n = int(m.group(2)) - 1
        key, o = m.group(3), [m.group(4), m.group(5)]
        s = sent[m.group(1).lower()][n]
        words = re.findall(r"[a-z']+", s.lower())
        assert key in words and not any(x in words for x in o), (m.group(0), s)
        checks[m.group(1).lower()].append((n, key, o))
    assert [len(sent[k]) for k in ('short', 'normal', 'long')] == [4, 7, 10], [len(sent[k]) for k in sent]
    assert [len(checks[k]) for k in ('short', 'normal', 'long')] == [3, 3, 4]
    return sent, checks


def seal_words(sent):
    return {k: sum(len(re.findall(r"[A-Za-z']+", s)) for s in v) for k, v in sent.items()}


def ts_orders():
    os_ = own_orders()
    out = ['// S-202 (Claude, Dec 13): The Leviathan Deep (W4-L5), the World 4 boss level. Its own 12 cards come from',
           '// docs/W4-L5-ORDERS-AND-SEAL.md in the rift-runners repo (0 flags); 36 more are reused from the four World 4 banks (9 each).',
           '// The first order of a battle always comes from the 12 own cards (BOSS_OWN_ORDER_COUNT). Do not change without Claude.',
           'export const W4_L5_OWN_ORDERS: BattleOrder[] = [']
    for (i, t, k, o) in os_:
        out.append('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
    out.append('];')
    out.append('')
    out.append('/** The earlier World 4 orders the boss level reuses (ids from the four World 4 banks). */')
    out.append('export const W4_BOSS_REUSED_IDS = [')
    for i in range(0, len(REUSED), 9):
        out.append('  ' + ', '.join("'%s'" % x for x in REUSED[i:i + 9]) + ',')
    out.append('] as const;')
    out.append('')
    out.append('const W4_EARLIER_ORDERS: BattleOrder[] = [')
    out.append('  ...W4_L1_BATTLE_ORDERS,')
    out.append('  ...W4_L2_BATTLE_ORDERS,')
    out.append('  ...W4_L3_BATTLE_ORDERS,')
    out.append('  ...W4_L4_BATTLE_ORDERS,')
    out.append('];')
    out.append('')
    out.append('export const W4_L5_BATTLE_ORDERS: BattleOrder[] = [')
    out.append('  ...W4_L5_OWN_ORDERS,')
    out.append('  ...W4_BOSS_REUSED_IDS.map((id) => W4_EARLIER_ORDERS.find((o) => o.id === id) as BattleOrder),')
    out.append('];')
    out.append('')
    out.append('/** Levels whose bank starts with their own cards: the first order of a battle comes from these (the boss level). */')
    out.append('export const BOSS_OWN_ORDER_COUNT: Partial<Record<LevelId, number>> = { \'w4-l5\': W4_L5_OWN_ORDERS.length };')
    return '\n'.join(out) + '\n'


def ts_seal():
    sent, checks = seal()
    q = lambda s: "'" + s.replace("'", "\\'") + "'"
    out = ['// World 4, The Leviathan Deep: "The Deep Went Still" (Claude, Dec 13; S-202). Short %d words, normal %d, long %d.' %
           tuple(seal_words(sent)[k] for k in ('short', 'normal', 'long')),
           '// One-syllable words only, no endings (World 4 patterns and heart words). Text: docs/W4-L5-ORDERS-AND-SEAL.md.',
           'const THE_DEEP_WENT_STILL: RiftSealPassage = {', "  id: '%s'," % SEAL_ID, "  title: '%s'," % SEAL_TITLE,
           '  sentences: {']
    for k in ('short', 'normal', 'long'):
        out.append('    %s: [' % k)
        out += ['      %s,' % q(s) for s in sent[k]]
        out.append('    ],')
    out.append('  },')
    out.append('  checks: {')
    for k in ('short', 'normal', 'long'):
        out.append('    %s: [' % k)
        for (n, key, o) in checks[k]:
            out.append("      { sentence: %d, key: '%s', others: ['%s', '%s'] }," % (n, key, o[0], o[1]))
        out.append('    ],')
    out.append('  },')
    out.append('};')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    if '--ts' in sys.argv:
        print(ts_orders(), end='')
    elif '--seal-ts' in sys.argv:
        print(ts_seal(), end='')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        sent, checks = seal()
        ws = sorted({w for (_, _, k, o) in own_orders() for w in [k, *o]} |
                    {w for k in checks for (_, key, o) in checks[k] for w in [key, *o]})
        open(p, 'w').write('<!-- check: w4-boss -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        own_orders(); sent, checks = seal()
        print(len(own_orders()), 'own orders and', len(REUSED), 'reused ok; Seal words', seal_words(sent))
