"""S-360 (Claude, Dec 22): Overlord Spire battle orders and the World 6 Rift Seal, "The Fortress Went Dark". Apply once
after S-359. Text source: docs/W6-L5-ORDERS-AND-SEAL.md. Usage: python3 -I s360_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w6l5_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
B = 'src/data/battleOrders.ts'
rep(R, B, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-360 (Claude, Dec 22): Overlord Spire battle orders, from docs/W6-L5-ORDERS-AND-SEAL.md (48, checked decodable for\n"
    "// W6-L5 with tools/word_plan/check_passages.py; keys from tools/battle-orders/w6l5_orders.py). The Skyport Overlord is\n"
    "// \"the overlord\", the Escort Gunship \"the escort\", the Orbital Laser \"the sky beam\", the Rift Anchor \"the beacon\",\n"
    "// the level \"the fortress\". Do not change an order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, B, "  'w6-l4': W6_L4_BATTLE_ORDERS,\n};", "  'w6-l4': W6_L4_BATTLE_ORDERS,\n  'w6-l5': W6_L5_BATTLE_ORDERS,\n};")

doc = open(f'{REPO}/docs/W6-L5-ORDERS-AND-SEAL.md', encoding='utf8').read()
sec = doc.split('## 4. ')[1]
sents = {}
for key in ('Short', 'Normal', 'Long'):
    b = re.search(rf'### {key}\n(.*?)(?=\n###|\n<!--)', sec, re.S).group(1)
    sents[key.lower()] = [l.strip() for l in b.split('\n') if l.strip()]
assert [len(sents[k]) for k in ('short', 'normal', 'long')] == [5, 8, 10]
checks = {'short': [], 'normal': [], 'long': []}
for ln, n, k, o in re.findall(r'^\| (Short|Normal|Long) \| (\d+) \| (\w+) \| ([\w, ]+) \|$', sec, re.M):
    s = sents[ln.lower()][int(n) - 1]
    words = re.findall(r"[a-z']+", s.lower()); o = [x.strip() for x in o.split(',')]
    assert k in words and not any(x in words for x in o), (s, k, o)
    checks[ln.lower()].append((int(n) - 1, k, o))
assert sum(map(len, checks.values())) == 10
ts = "// S-360 (Claude, Dec 22): the World 6 Seal. Text source: docs/W6-L5-ORDERS-AND-SEAL.md section 4.\nconst THE_FORTRESS_WENT_DARK: RiftSealPassage = {\n  id: 'w6-seal-fortress-dark',\n  title: 'The Fortress Went Dark',\n  sentences: {\n"
for k, v in sents.items():
    ts += f"    {k}: [\n" + ''.join(f"      '{x}',\n" for x in v) + "    ],\n"
ts += "  },\n  checks: {\n"
for k, v in checks.items():
    ts += f"    {k}: [\n" + ''.join(f"      {{ sentence: {n}, key: '{w}', others: ['{o[0]}', '{o[1]}'] }},\n" for n, w, o in v) + "    ],\n"
ts += "  },\n};\n\n"
assert ts.count("'") % 2 == 0
S = 'src/data/riftSeal.ts'
rep(R, S, "/** Which passage a boss level's Seal uses.", ts + "/** Which passage a boss level's Seal uses.")
rep(R, S, "  'w5-l5': THE_FORGE_WENT_DARK,\n};", "  'w5-l5': THE_FORGE_WENT_DARK,\n  'w6-l5': THE_FORTRESS_WENT_DARK,\n};")
print('S-360 applied')
