"""S-435 (Claude, Dec 24): Keeper Throne battle orders and the World 7 Rift Seal, "The Last Throne". Apply once after S-434.
Text source: docs/W7-L5-ORDERS-AND-SEAL.md. Usage: python3 s435_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w7l5_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
B = 'src/data/battleOrders.ts'
A = "// S-416 (Claude, Dec 24): Shifting Sands battle orders, from docs/W7-L4-ORDERS.md"
rep(R, B, A,
    "// S-435 (Claude, Dec 24): Keeper Throne battle orders, from docs/W7-L5-ORDERS-AND-SEAL.md (48, checked decodable for the boss\n"
    "// level with tools/word_plan/check_passages.py; keys from tools/battle-orders/w7l5_orders.py). The Vault Keeper is \"the\n"
    "// keeper\", the Vault Drake \"the drake\", the Phase Sniper \"the sniper\", the Rift Anchor \"the camp\". Do not change an order,\n"
    "// key or choice without Claude.\n"
    + bank + "\n" + A)
rep(R, B, "  'w7-l4': W7_L4_BATTLE_ORDERS,\n", "  'w7-l4': W7_L4_BATTLE_ORDERS,\n  'w7-l5': W7_L5_BATTLE_ORDERS,\n")

doc = open(f'{REPO}/docs/W7-L5-ORDERS-AND-SEAL.md', encoding='utf8').read()
sec = doc.split('## 4. ')[1]
sents = {}
for key in ('Short', 'Normal', 'Long'):
    b = re.search(rf'### {key}\n(.*?)(?=\n###|\n<!--)', sec, re.S).group(1)
    sents[key.lower()] = [l.strip() for l in b.split('\n') if l.strip()]
assert [len(sents[k]) for k in ('short', 'normal', 'long')] == [6, 9, 12]
checks = {'short': [], 'normal': [], 'long': []}
for ln, n, k, o in re.findall(r'^\| (Short|Normal|Long) \| (\d+) \| (\w+) \| ([\w, ]+) \|$', sec, re.M):
    s = sents[ln.lower()][int(n) - 1]
    words = re.findall(r"[a-z']+", s.lower()); o = [x.strip() for x in o.split(',')]
    assert k in words and not any(x in words for x in o), (s, k, o)
    checks[ln.lower()].append((int(n) - 1, k, o))
assert [len(checks[k]) for k in checks] == [3, 3, 4]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
ts = "// S-435 (Claude, Dec 24): the World 7 Seal. Text source: docs/W7-L5-ORDERS-AND-SEAL.md section 4.\nconst THE_LAST_THRONE: RiftSealPassage = {\n  id: 'w7-seal-last-throne',\n  title: 'The Last Throne',\n  sentences: {\n"
for k, v in sents.items():
    ts += f"    {k}: [\n" + ''.join(f"      {q(x)},\n" for x in v) + "    ],\n"
ts += "  },\n  checks: {\n"
for k, v in checks.items():
    ts += f"    {k}: [\n" + ''.join(f"      {{ sentence: {n}, key: '{w}', others: ['{o[0]}', '{o[1]}'] }},\n" for n, w, o in v) + "    ],\n"
ts += "  },\n};\n\n"
S = 'src/data/riftSeal.ts'
rep(R, S, "/** Which passage a boss level's Seal uses.", ts + "/** Which passage a boss level's Seal uses.")
s = open(f'{R}/{S}', encoding='utf8').read()
row = re.search(r"^  'w6-l5': \w+,.*\n", s, re.M).group(0)
rep(R, S, row, row + "  'w7-l5': THE_LAST_THRONE,\n")
print('S-435 applied')
