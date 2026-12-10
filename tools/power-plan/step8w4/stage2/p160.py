# S-160 (stage 2, Dec 10): Saltglass Shore's own battle order bank (48, docs/W4-L1-ORDERS.md) with the hidden word and
# two wrong choices for each, and the bank wired to w4-l1. Usage: python3 -I p160.py STUDIO_ROOT [--choices-doc OUT.md]
import os, re, sys

R = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))

# order number: (key, other, other). key = the word hidden in the check (its first match in the order).
KEYS = {
    1: ('reef', 'bay', 'dock'), 2: ('east', 'west', 'main'), 3: ('west', 'east', 'main'), 4: ('gull', 'eel', 'beast'),
    5: ('seal', 'sweep', 'heal'), 6: ('beach', 'reef', 'dock'), 7: ('main', 'west', 'deep'), 8: ('wide', 'deep', 'green'),
    9: ('beast', 'gull', 'eel'), 10: ('eel', 'gull', 'squid'), 11: ('drain', 'seal', 'freeze'), 12: ('dock', 'reef', 'bay'),
    13: ('rock', 'reef', 'dock'), 14: ('team', 'beam', 'wave'), 15: ('wheel', 'chain', 'beam'), 16: ('close', 'deep', 'wide'),
    17: ('gray', 'green', 'main'), 18: ('side', 'trail', 'line'), 19: ('flame', 'beam', 'rain'), 20: ('sink', 'freeze', 'drain'),
    21: ('toss', 'heal', 'seal'), 22: ('heal', 'seal', 'drain'), 23: ('wave', 'beam', 'gull'), 24: ('clean', 'sweep', 'keep'),
    25: ('sea', 'bay', 'reef'), 26: ('wind', 'tide', 'rain'), 27: ('spot', 'meet', 'reach'), 28: ('green', 'gray', 'main'),
    29: ('tide', 'wave', 'rain'), 30: ('chain', 'wheel', 'beam'), 31: ('wait', 'stay', 'play'), 32: ('chase', 'feed', 'meet'),
    33: ('beam', 'chain', 'wheel'), 34: ('deep', 'green', 'gray'), 35: ('soft', 'main', 'deep'), 36: ('bay', 'reef', 'dock'),
    37: ('rain', 'tide', 'steam'), 38: ('safe', 'clean', 'free'), 39: ('pay', 'play', 'stay'), 40: ('speak', 'reach', 'sweep'),
    41: ('speed', 'heat', 'steam'), 42: ('trap', 'dock', 'reef'), 43: ('hot', 'free', 'deep'), 44: ('squid', 'eel', 'gull'),
    45: ('sand', 'bay', 'sea'), 46: ('reach', 'speak', 'sweep'), 47: ('trust', 'reach', 'feed'), 48: ('day', 'wave', 'team'),
}


def orders():
    doc = open(os.path.join(REPO, 'docs', 'W4-L1-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('<!-- check: w4-l1 -->')[1].split('<!-- end check -->')[0]
    return [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]


def ts():
    lines = ["// S-160 (Claude, Dec 10, 2026): Saltglass Shore's own battle orders, from docs/W4-L1-ORDERS.md (48, checked",
             "// decodable for W4-L1 with tools/word_plan/check_passages.py). The Reef Crab is \"the beast\" (crab fails the",
             "// classroom-safe check) and the two rifts are east and west. Do not change an order, key or choice without Claude.",
             "export const W4_L1_BATTLE_ORDERS: BattleOrder[] = ["]
    for i, text in enumerate(orders(), 1):
        k, a, b = KEYS[i]
        words = re.findall(r"[a-z']+", text.lower())
        assert k in words, (i, k)
        assert a not in words and b not in words, (i, a, b)
        assert len({k, a, b}) == 3
        q = '"' + text + '"'
        lines.append("  { id: 'w4a%02d', text: %s, key: '%s', others: ['%s', '%s'] }," % (i, q, k, a, b))
    lines.append('];')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    body = ts()
    p = os.path.join(R, 'src/data/battleOrders.ts')
    t = open(p, encoding='utf-8').read()
    a = "/** Which orders a level draws from. Stormspire Keep has its own bank since S-149. */"
    assert t.count(a) == 1
    t = t.replace(a, body + "\n" + a.replace("since S-149. */", "since S-149, Saltglass Shore since S-160. */"))
    a = "  'w3-l6': W3_L6_BATTLE_ORDERS,\n};"
    assert t.count(a) == 1
    t = t.replace(a, "  'w3-l6': W3_L6_BATTLE_ORDERS,\n  'w4-l1': W4_L1_BATTLE_ORDERS,\n};")
    open(p, 'w', encoding='utf-8').write(t)
    if '--choices-doc' in sys.argv:
        out = sys.argv[sys.argv.index('--choices-doc') + 1]
        open(out, 'w').write('\n'.join(f"{i}. {o} | hidden: {KEYS[i][0]} | choices: {KEYS[i][1]}, {KEYS[i][2]}"
                                       for i, o in enumerate(orders(), 1)) + '\n')
    print('S-160 applied')
