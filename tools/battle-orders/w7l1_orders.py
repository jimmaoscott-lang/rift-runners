"""W7-L1 Vault Gate battle orders with keys (Claude, Dec 22, W7-L1 brief). Text is docs/W7-L1-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W7-L1 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w7l1_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('opened', ['locked', 'landed']), ('marched', ['jumped', 'melted']), ('bounces', ['branches', 'matches']),
    ('beams', ['boxes', 'stones']), ('running', ['standing', 'sleeping']), ('splits', ['steps', 'stops']),
    ('forks', ['locks', 'flashes']), ('takes', ['makes', 'saves']), ('slows', ['stops', 'saves']),
    ('slowed', ['saved', 'stopped']), ('stopped', ['started', 'dropped']), ('roads', ['rules', 'rings']),
    ('ticking', ['taking', 'thinking']), ('sunken', ['silver', 'sister']), ('torches', ['matches', 'branches']),
    ('stones', ['steps', 'plans']), ('rushes', ['wishes', 'flashes']), ('marching', ['making', 'jumping']),
    ('jammed', ['jumped', 'planned']), ('planned', ['finished', 'played']), ('saved', ['named', 'started']),
    ('getting', ['standing', 'running']), ('helps', ['hands', 'steps']), ('standing', ['landing', 'planning']),
    ('driving', ['saving', 'hoping']), ('dropped', ['stopped', 'jumped']), ('turned', ['played', 'named']),
    ('jumping', ['landing', 'planning']), ('wanted', ['landed', 'melted']), ('melted', ['planned', 'invented']),
    ('locked', ['hoped', 'helped']), ('locks', ['boxes', 'plans']), ('plans', ['hands', 'points']),
    ('rules', ['plans', 'days']), ('days', ['boxes', 'steps']), ('things', ['plans', 'rings']),
    ('traps', ['steps', 'classes']), ('uses', ['boxes', 'wishes']), ('started', ['wanted', 'opened']),
    ('boxes', ['torches', 'classes']), ('attacked', ['helped', 'collected']), ('blasting', ['landing', 'writing']),
    ('attacking', ['marching', 'sleeping']), ('planning', ['playing', 'standing']),
    ('sleeping', ['thinking', 'standing']), ('writing', ['taking', 'using']), ('finished', ['jumped', 'marched']),
    ('flashes', ['branches', 'classes']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W7-L1-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w7-l1 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|arrow|guard|\bhalf\b', t.lower()), i
        out.append(('w7a%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W7_L1_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w7-l1 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
