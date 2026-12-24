"""W7-L4 Shifting Sands battle orders with keys (Claude, Dec 24, W7-L4 brief). Text is docs/W7-L4-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W7-L4 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w7l3_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('action', ['station', 'motion']), ('station', ['action', 'motion']), ('motion', ['action', 'tension']),
    ('direction', ['protection', 'prediction']), ('protection', ['direction', 'inspection']),
    ('inspection', ['information', 'construction']), ('construction', ['inspection', 'eruption']),
    ('prediction', ['protection', 'direction']), ('eruption', ['explosion', 'expansion']),
    ('information', ['inspection', 'construction']), ('invasion', ['explosion', 'version']),
    ('explosion', ['invasion', 'extension']),
    ('picture', ['mixture', 'texture']), ('future', ['nature', 'feature']), ('nature', ['future', 'culture']),
    ('capture', ['fracture', 'departure']), ('mixture', ['picture', 'moisture']), ('creature', ['feature', 'furniture']),
    ('adventure', ['departure', 'furniture']), ('structure', ['texture', 'fracture']),
    ('texture', ['structure', 'mixture']), ('fracture', ['capture', 'structure']), ('culture', ['nature', 'lecture']),
    ('feature', ['creature', 'future']),
    ('readable', ['washable', 'fixable']), ('fixable', ['readable', 'portable']),
    ('affordable', ['enjoyable', 'dependable']), ('predictable', ['portable', 'remarkable']),
    ('dependable', ['affordable', 'reasonable']), ('reasonable', ['remarkable', 'dependable']),
    ('visible', ['possible', 'flexible']), ('possible', ['visible', 'sensible']),
    ('invisible', ['incredible', 'enjoyable']), ('flexible', ['sensible', 'visible']),
    ('sensible', ['flexible', 'possible']), ('incredible', ['invisible', 'remarkable']),
    ('report', ['export', 'respect']), ('construct', ['instruct', 'inspect']), ('instruct', ['construct', 'inform']),
    ('reject', ['inject', 'respect']), ('erupt', ['interrupt', 'export']), ('interrupt', ['erupt', 'instruct']),
    ('inspect', ['respect', 'inject']), ('respect', ['inspect', 'reject']), ('predict', ['contradict', 'perform']),
    ('contradict', ['predict', 'construct']), ('subtract', ['distract', 'export']),
    ('distract', ['subtract', 'interrupt']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W7-L4-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w7-l4 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|phase|crystal', t.lower()), i
        out.append(('w7d%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W7_L4_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w7-l4 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
