# S-297 (Claude, Dec 19): World 5 scout reports get their own questions (data only; the card code came in S-292).
# Rewrites the 'w5-l2' to 'w5-l5' entries of src/data/scoutReports.ts from reports.py. Report order follows the waves in
# waves_order.json (kinds in the order their groups start, the rule the scout pictures use).
# Usage: python3 -I s297_patch.py STUDIO_ROOT
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from reports import R, question
root = sys.argv[1]
waves = json.load(open(os.path.join(HERE, 'waves_order.json')))
p = os.path.join(root, 'src/data/scoutReports.ts')
s = open(p, encoding='utf8').read()

def q(t):
    return "'" + t.replace("\\", "\\\\").replace("'", "\\'") + "'"

def entry(lid, r):
    rid, wave, kind, ans, others, text = r
    named = list(waves[lid][wave - 1])
    if rid == 'w5v07':  # the report shown when the boss will not come: the wave without the forge lord
        named = [x for x in named if x != 'ashtitan']
    qt, qe = question(kind)
    fin = ' final: true,' if rid.endswith('b') else ''
    return (f"    {{ id: {q(rid)}, wave: {wave},{fin} question: {q(qt)}, questionEs: {q(qe)},\n"
            f"      answer: {q(ans)}, others: [{q(others[0])}, {q(others[1])}],\n"
            f"      text: {q(text)},\n"
            f"      named: [{', '.join(q(x) for x in named)}] }},\n")

start = s.index("  'w5-l2': [")
end = s.index("  // S-292 (Claude, Dec 18): Skyport Docks.")
old = s[start:end]
assert s.count(old) == 1
head = {
 'w5-l2': "",
 'w5-l3': "  // S-257 (Claude, Dec 16): Obsidian Hall. Text source: docs/W5-L3-ORDERS.md.\n",
 'w5-l4': "  // S-271 (Claude, Dec 17): Charger Ridge. Text source: docs/W5-L4-ORDERS.md.\n",
 'w5-l5': "  // S-280 (Claude, Dec 17): Titan Forge. Text source: docs/W5-L5-ORDERS-AND-SEAL.md.\n",
}
new = ("  // S-297 (Claude, Dec 19): World 5 reports ask their own questions (detail: what comes first, what comes last, what will\n"
       "  // not come, what does an action). No two in a row ask the same thing. The text never opens with the answer and never\n"
       "  // says \"first\" or \"last\". Text source: docs/W5-SCOUT-QUESTIONS.md.\n")
for lid in ['w5-l2', 'w5-l3', 'w5-l4', 'w5-l5']:
    new += head[lid] + f"  '{lid}': [\n" + ''.join(entry(lid, r) for r in R[lid]) + "  ],\n"
s = s.replace(old, new)
open(p, 'w', encoding='utf8').write(s)
print('patched', p)
