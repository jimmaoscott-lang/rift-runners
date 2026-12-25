"""S-439 (Claude, Dec 24): Keeper Throne scout reports. Apply once after S-438. Text source: docs/W7-L5-ORDERS-AND-SEAL.md section 2.
Usage: python3 s439_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
doc = open(os.path.join(HERE, '../../../docs/W7-L5-ORDERS-AND-SEAL.md'), encoding='utf8').read()
T = re.findall(r'^> Wave (\d)\. (.*)$', doc, re.M); assert [a for a, _ in T] == list('2345677')
fin = [b for a, b in T if a == '7']; assert 'the keeper' in fin[0] and 'the keeper' not in fin[1]
text = {int(a): b for a, b in T if a != '7'}; text[7] = fin[1]
D, K, G, C, B, W, V, S, H, J, N, X = 'vaultdrake', 'vaultkeeper', 'runegolem', 'crystalspider', 'gildedbeetle', 'glyphwisp', 'vaultguardian', 'tombswarm', 'gundrone', 'jettrooper', 'sandwraith', 'shadowtwin'
Q7 = ('Which one can hurt a beast when it is sand?', '¿Cuál le hace daño a una bestia cuando es arena?', 'light', ['blasts', 'spikes'])
ROWS = [
    ('w7f02', 2, 'Why will you not see a wisp without a ring of light? It is ...', '¿Por qué no vas a ver «a wisp» sin un anillo de luz?', 'hidden', ['solid', 'slow'], [N, J, W, B]),
    ('w7f03', 3, 'Which one can hurt a vault drake?', '¿Cuál le hace daño a «a vault drake»?', 'sniper', ['spikes', 'blasts'], [G, X, D, B]),
    ('w7f04', 4, 'What will happen to a drake that the ion beam hits? It turns ...', '¿Qué le pasa a «a drake» cuando «the ion beam» le da?', 'solid', ['invisible', 'faster'], [N, C, H, V, D]),
    ('w7f05', 5, 'Why do you have little time to hit the drakes? They fly ...', '¿Por qué tienes poco tiempo para darles a «the drakes»?', 'fast', ['low', 'last'], [D, X, B, S, G, J]),
    ('w7f06', 6, 'Where can a cannon reach a lot of the road? In the ...', '¿Desde dónde alcanza un cañón una gran parte del camino?', 'middle', ['corner', 'end'], [N, X, C, D, V, H]),
    ('w7f07', 7, *Q7, [B, N, G, X, D, J]),
    ('w7f07b', 7, *Q7, [B, N, G, X, K, D, J]),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-439 (Claude, Dec 24): Keeper Throne. Text source: docs/W7-L5-ORDERS-AND-SEAL.md section 2. Cause and effect, as in the rest of",
       "  // World 7. True on every difficulty. Wave 7 has two texts that share one question and one answer: the keeper comes only when the",
       "  // locks are full (final: true).",
       "  'w7-l5': ["]
for i, w, qu, es, ans, oth, named in ROWS:
    f = i.endswith('b'); tx = fin[0] if f else text[w]
    assert '> ' + qu.replace(' ...', '') in doc, qu
    assert re.search(r'\| %d[^|]* \| [^|]+ \| %s \| %s \| %s \|' % (w, re.escape(qu), ans, ', '.join(oth)), doc), qu
    out += [f"    {{ id: '{i}', wave: {w}, {'final: true, ' if f else ''}question: {q(qu)}, questionEs: {q(es)},",
            f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],",
            f"      text: {q(tx)},",
            f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],')
F = 'src/data/scoutReports.ts'
rep(R, F, "  twin: 'shadowtwin',\n};", "  twin: 'shadowtwin',\n  // S-439: World 7 Level 5. On Keeper Throne \"the drake\" is the Vault Drake; the key above still names the World 5 Lava Drake.\n  // Nothing reads this list (the pictures come from each report's own named list).\n  keeper: 'vaultkeeper',\n};")
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w7-l4': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-439 applied')
