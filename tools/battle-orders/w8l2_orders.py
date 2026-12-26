"""W8-L2 Null Field battle orders with keys, and the 16 phrase cards (Claude, Dec 26, W8-L2 brief). The text is
docs/W8-L2-ORDERS.md word for word. Each order: (key, [two wrong choices]). The key is in the order; neither choice is.
All three choices fit the words next to the blank (DESIGN.md, S-413 rule). The key of every order is a pool word of the
lock the order belongs to (orders 1 to 12 tele- and auto-, 13 to 24 photo- and micro-, 25 to 36 bio- and geo-, 37 to 48
graph and -meter); the tool checks it against docs/word-plan.json. Phrases have 4 to 6 words.
--ts prints the TypeScript bank; --check OUT.md writes a check file of the keys and choices for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w8l2_orders.py [--ts | --check OUT.md]
"""
import json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('telescope', ['microscope', 'thermometer']), ('telephone', ['photograph', 'inspect']), ('telegraph', ['scout', 'photon']),
    ('telegram', ['report', 'autograph']), ('telephoto', ['microscopic', 'photographic']), ('teleport', ['explode', 'submerge']),
    ('telecast', ['telegraph', 'transport']), ('telepathic', ['automatic', 'magnetic']), ('auto', ['telescope', 'graph']),
    ('automatic', ['telepathic', 'photogenic']), ('autograph', ['photograph', 'telegraph']), ('autopilot', ['impulse', 'automatic']),
    ('photo', ['graph', 'photocopy']), ('photon', ['microbe', 'meter']), ('photograph', ['telegraph', 'intercept']),
    ('photocopy', ['photograph', 'graph']), ('photographic', ['telepathic', 'perfect']), ('photogenic', ['microscopic', 'bionic']),
    ('photography', ['geography', 'geometry']), ('microscope', ['telescope', 'speedometer']), ('microphone', ['telephone', 'phonograph']),
    ('microchip', ['microbe', 'meter']), ('microbe', ['photon', 'microchip']), ('microscopic', ['invisible', 'automatic']),
    ('biology', ['geology', 'zoology']), ('biography', ['photograph', 'graph']), ('biologist', ['geologist', 'scout']),
    ('bionic', ['telepathic', 'photogenic']), ('biometric', ['geometric', 'magnetic']), ('biodiversity', ['geography', 'biology']),
    ('geology', ['geography', 'geometry']), ('geography', ['geometry', 'geology']), ('geometry', ['biology', 'graphics']),
    ('geologist', ['biologist', 'crew']), ('geothermal', ['automatic', 'electric']), ('ecology', ['geology', 'biology']),
    ('graph', ['report', 'subtract']), ('graphic', ['photo', 'graph']), ('graphics', ['photos', 'runes']),
    ('graphite', ['ink', 'code']), ('phonograph', ['telephone', 'scout']), ('infographic', ['telegram', 'graph']),
    ('polygraph', ['telescope', 'biologist']), ('thermometer', ['speedometer', 'telescope']), ('speedometer', ['thermometer', 'graph']),
    ('kilometer', ['centimeter', 'meter']), ('centimeter', ['kilometer', 'millimeter']), ('perimeter', ['diameter', 'geography']),
]
LOCKS = ['tele_auto', 'photo_micro', 'bio_geo', 'graph_meter']
# Phrase cards: (lock, pool word, phrase, [two phrases that change one word]).
PHRASES = [
    ('tele_auto', 'telescope', 'a telescope on the camp wall', ['a telephone on the camp wall', 'a telescope on the camp hill']),
    ('tele_auto', 'telegram', 'send a telegram to the camp', ['send a telegraph to the camp', 'send a telegram to the crew']),
    ('tele_auto', 'automatic', 'an automatic lock on the gate', ['an electric lock on the gate', 'an automatic lock on the crate']),
    ('tele_auto', 'autograph', 'autograph the last scout report', ['photograph the last scout report', 'autograph the last scout record']),
    ('photo_micro', 'photon', 'a photon jumps to each beast', ['a spark jumps to each beast', 'a photon jumps to each knight']),
    ('photo_micro', 'photograph', 'photograph the knight up close', ['telegraph the knight up close', 'photograph the knight up high']),
    ('photo_micro', 'microscope', 'a microscope in the camp tent', ['a microphone in the camp tent', 'a microscope in the camp tank']),
    ('photo_micro', 'microphone', 'speak into the microphone', ['shout into the microphone', 'speak into the telephone']),
    ('bio_geo', 'biology', 'study the biology of a swarm', ['study the geology of a swarm', 'study the biology of a storm']),
    ('bio_geo', 'geography', 'the geography of the null zone', ['the geometry of the null zone', 'the geography of the next zone']),
    ('bio_geo', 'bionic', 'a bionic arm of steel', ['a biometric arm of steel', 'a bionic arm of stone']),
    ('bio_geo', 'ecology', 'the ecology of the rift', ['the geology of the rift', 'the ecology of the reef']),
    ('graph_meter', 'graph', 'graph the speed of each wave', ['check the speed of each wave', 'graph the speed of each beast']),
    ('graph_meter', 'thermometer', 'a thermometer in the cold wind', ['a speedometer in the cold wind', 'a thermometer in the cold wave']),
    ('graph_meter', 'kilometer', 'one kilometer from the camp', ['one centimeter from the camp', 'one kilometer from the cliff']),
    ('graph_meter', 'diameter', 'the diameter of the blast ring', ['the perimeter of the blast ring', 'the diameter of the blast zone']),
]
BAN = r'\bgun|\bfire\b|tower|shield|\bmech\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|phase|crystal|spire|mirror|field|armor|\barc\b|\bsmall|\bsix\b'

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W8-L2-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w8-l2 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS), (len(lines), len(KEYS))
    lv = next(x for x in json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json')))['levels'] if x['id'] == 'w8-l2')
    lock_of = {e['w']: e['pattern'] for e in lv['realWords']}
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        assert lock_of.get(k) == LOCKS[(i - 1) // 12], (i, k, 'is not a pool word of this lock')
        words = re.findall(r"[a-z']+", t.lower())
        assert words.count(k) == 1, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        before = words[words.index(k) - 1] if words.index(k) else ''
        if before in ('a', 'an'):
            assert len({x[0] in 'aeiou' for x in [k, *o]}) == 1, (i, 'a or an gives it away')
        assert not re.search(BAN, t.lower()), (i, t)
        out.append(('w8b%02d' % i, t, k, o))
    for (lock, w, p, o) in PHRASES:
        assert w in p.split() and len(p.split()) in (4, 5, 6) and '| %s |' % p in doc, p
        assert lock_of.get(w) == lock, (p, 'the pool word is not in this lock')
        for x in o:
            a, b = p.split(), x.split()
            assert len(a) == len(b) and sum(m != n for m, n in zip(a, b)) == 1, (p, x)
            assert '| %s |' % x in doc and '> %s\n' % x in doc, x
    assert [l for (l, _, _, _) in PHRASES] == [l for l in LOCKS for _ in range(4)]
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W8_L2_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        ph = [x for (_, _, a, o) in PHRASES for x in [a, *o]]
        open(p, 'w').write('<!-- check: w8-l2 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws + ph, 1)) + '\n<!-- end check -->\n')
        print(p, len(ws), 'words', len(ph), 'phrases')
    else:
        print(len(os_), 'orders ok', len(PHRASES), 'phrases ok')
