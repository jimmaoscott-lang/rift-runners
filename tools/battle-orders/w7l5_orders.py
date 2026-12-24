"""W7-L5 Keeper Throne battle orders with keys (Claude, Dec 24, W7-L5 brief). Text is docs/W7-L5-ORDERS-AND-SEAL.md word
for word. Each order: (key, [two wrong choices]). The key is in the order; neither choice is. All three choices fit the
words next to the blank (DESIGN.md, "Battle order choices"). Choices are words a student at the World 7 boss can decode,
never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the keys and choices for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w7l5_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('stopped', ['landed', 'rested']), ('planned', ['hoped', 'waited']), ('attacked', ['dropped', 'jumped']),
    ('finished', ['stopped', 'solid']), ('protected', ['saved', 'helped']), ('collected', ['saved', 'wanted']),
    ('matches', ['follows', 'fits']), ('signals', ['reports', 'cards']), ('limits', ['reach', 'strength']),
    ('planning', ['reading', 'thinking']), ('expanding', ['glowing', 'opening']), ('hoping', ['waiting', 'wishing']),
    ('strongest', ['biggest', 'slowest']), ('defender', ['leader', 'helper']), ('explorer', ['invader', 'teacher']),
    ('suddenly', ['slowly', 'quickly']), ('exactly', ['quickly', 'directly']), ('instantly', ['clearly', 'easily']),
    ('completely', ['safely', 'quickly']), ('powerful', ['useful', 'helpful']), ('successful', ['careful', 'useful']),
    ('fearless', ['careful', 'thankful']), ('darkness', ['rift', 'sky']), ('happier', ['safer', 'stronger']),
    ('unexpected', ['unseen', 'unfair']), ('unfinished', ['unfair', 'unsafe']), ('unlimited', ['uncommon', 'unbroken']),
    ('unstable', ['uneven', 'unsafe']), ('recharge', ['restart', 'reuse']), ('reconstruct', ['replace', 'restore']),
    ('reappear', ['rejoin', 'return']), ('prevent', ['stop', 'keep']), ('prepare', ['plan', 'wait']),
    ('prehistoric', ['giant', 'sleeping']), ('disappear', ['slip', 'escape']), ('mislead', ['fool', 'trick']),
    ('protection', ['cannon', 'plan']), ('explosion', ['cannon', 'blast']), ('structure', ['creature', 'picture']),
    ('adventure', ['creature', 'battle']), ('creature', ['picture', 'mixture']), ('fracture', ['crack', 'dent']),
    ('predictable', ['remarkable', 'flexible']), ('remarkable', ['incredible', 'reasonable']),
    ('invisible', ['visible', 'remarkable']), ('flexible', ['sensible', 'dependable']),
    ('inspect', ['respect', 'protect']), ('distract', ['interrupt', 'drag']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W7-L5-ORDERS-AND-SEAL.md'), encoding='utf-8').read()
    blk = doc.split('## 1. Battle orders')[1].split('<!-- check: w7-boss -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert words.count(k) == 1, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|phase|crystal', t.lower()), i
        out.append(('w7e%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W7_L5_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w7-boss -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
