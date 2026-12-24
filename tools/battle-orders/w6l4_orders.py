"""W6-L4 Storm Gantry battle orders with keys (Claude, Dec 20, W6-L4 brief). Text is docs/W6-L4-ORDERS.md word for word.
Each order: (key, [two wrong choices]). The key is in the order; neither choice is. Choices are words a student at
W6-L4 can decode, never a homophone of the key. --ts prints the TypeScript bank; --check writes a check file of the
keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w6l4_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('enemy', ['animal', 'energy']), ('giant', ['quiet', 'lion']), ('gigantic', ['fantastic', 'magnetic']),
    ('drop', ['drift', 'drag']), ('hornet', ['helmet', 'magnet']), ('jam', ['jet', 'jump']),
    ('over', ['open', 'robot']), ('silo', ['cannon', 'radar']), ('target', ['basket', 'market']),
    ('fantastic', ['gigantic', 'magnetic']), ('difficult', ['important', 'simple']),
    ('important', ['difficult', 'simple']), ('remember', ['understand', 'overhead']),
    ('generate', ['collect', 'send']), ('interrupt', ['intercept', 'internet']),
    ('intercept', ['target', 'attack']), ('propeller', ['helicopter', 'satellite']),
    ('skyscraper', ['helicopter', 'hurricane']), ('satellite', ['telescope', 'pilot']),
    ('altitude', ['energy', 'fuel']), ('hurricane', ['tornado', 'volcano']),
    ('understand', ['remember', 'follow']), ('underground', ['inside', 'long']),
    ('overhead', ['up', 'out']), ('afternoon', ['overhead', 'altitude']),
    ('animal', ['enemy', 'family']), ('family', ['team', 'party']), ('energy', ['enemy', 'family']),
    ('different', ['difficult', 'important']), ('benefit', ['document', 'basket']),
    ('establish', ['hold', 'defend']), ('navigate', ['calculate', 'generate']),
    ('calculate', ['navigate', 'altitude']), ('cannon', ['robot', 'radar']),
    ('volunteer', ['pioneer', 'hero']), ('disaster', ['problem', 'shock']),
    ('quiet', ['giant', 'cruel']), ('fuel', ['energy', 'cash']), ('neon', ['giant', 'single']),
    ('ruin', ['reach', 'topple']), ('react', ['radio', 'ruin']), ('idea', ['video', 'audio']),
    ('radio', ['studio', 'audio']), ('duel', ['battle', 'contest']), ('lion', ['giant', 'neon']),
    ('pioneer', ['volunteer', 'pilot']), ('cruel', ['fuel', 'quiet']), ('video', ['radio', 'idea']),
]

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W6-L4-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w6-l4 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS)
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert k in words, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        assert not re.search(r'\bgun|\bfire\b|tower|glider|\bdeck\b|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b', t.lower()), i
        out.append(('w6d%02d' % i, t, k, o))
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W6_L4_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        open(p, 'w').write('<!-- check: w6-l4 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) +
                           '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok')
