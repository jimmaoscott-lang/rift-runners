"""W7-L3 Gilded Crypt battle orders with keys (Claude, Dec 23, W7-L3 brief). Text is docs/W7-L3-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W7-L3 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w7l3_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('unlock', ['unpack', 'unfold']), ('unsafe', ['unfair', 'unseen']), ('unclear', ['uneven', 'unhappy']),
    ('unseen', ['unsafe', 'unfair']), ('unpack', ['unlock', 'unfold']), ('uncommon', ['unbroken', 'unstable']),
    ('unexpected', ['unprotected', 'unlimited']), ('unfinished', ['unlimited', 'unexpected']),
    ('unprotected', ['unexpected', 'unfinished']), ('unlimited', ['unfinished', 'unprotected']),
    ('unbroken', ['uncommon', 'uneven']), ('unstable', ['unclear', 'unbroken']),
    ('restart', ['refill', 'return']), ('refill', ['repay', 'replay']), ('rewrite', ['reuse', 'return']),
    ('replay', ['repay', 'replace']), ('return', ['restart', 'rejoin']), ('rejoin', ['refill', 'reuse']),
    ('replace', ['recharge', 'restore']), ('recharge', ['reconnect', 'replace']),
    ('reconsider', ['reconstruct', 'reconnect']), ('reconstruct', ['reconsider', 'reinvent']),
    ('reappear', ['reinvent', 'restore']), ('restore', ['restart', 'reappear']),
    ('preset', ['prepaid', 'presale']), ('preteen', ['prewar', 'prepaid']), ('predate', ['precook', 'prepare']),
    ('predawn', ['presale', 'preseason']), ('prewar', ['preteen', 'preset']),
    ('preseason', ['prepayment', 'prehistoric']), ('prefix', ['prevent', 'precook']),
    ('prevent', ['prepare', 'prefix']), ('prepare', ['prevent', 'predate']), ('prejudge', ['prepay', 'predawn']),
    ('prehistoric', ['preseason', 'prepayment']), ('prepay', ['prejudge', 'preset']),
    ('dislike', ['distrust', 'disarm']), ('disagree', ['disappear', 'disarm']), ('distrust', ['dislike', 'disorder']),
    ('disorder', ['disconnect', 'disagree']), ('disappear', ['disagree', 'disrespect']),
    ('disrespect', ['disconnect', 'disorder']), ('mistake', ['misplace', 'mistreat']),
    ('misplace', ['mistake', 'misspell']), ('mislead', ['misjudge', 'misspell']),
    ('misjudge', ['mislead', 'mistreat']), ('misinform', ['misunderstand', 'mislead']),
    ('misunderstand', ['misinform', 'mistake']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W7-L3-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w7-l3 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|arrow|guard|\bhalf\b', t.lower()), i
        out.append(('w7c%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W7_L3_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w7-l3 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
