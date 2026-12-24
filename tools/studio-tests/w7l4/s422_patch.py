"""S-422 (Claude, Dec 24): Shifting Sands scout reports (cause and effect). Apply once after S-421. Text source:
docs/W7-L4-ORDERS.md. Usage: python3 s422_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
doc = open(os.path.join(HERE, '../../../docs/W7-L4-ORDERS.md'), encoding='utf8').read()
text = {int(a): b for a, b in re.findall(r'^> Wave (\d)\. (.*)$', doc, re.M)}
B, C, G, W, S, H, J, D, T = 'gildedbeetle', 'crystalspider', 'runegolem', 'glyphwisp', 'tombswarm', 'gundrone', 'jettrooper', 'sandwraith', 'shadowtwin'
ROWS = [
    (2, 'Why must you plan for more beasts than you see? A shadow twin ...', '¿Por qué debes prepararte para más bestias de las que ves?', 'splits', ['shrinks', 'sleeps'], [B, H, W, T]),
    (3, 'Which one can hurt a sand wraith?', '¿Cuál le hace daño a «a sand wraith»?', 'light', ['blasts', 'spikes'], [D, G, J, T]),
    (4, 'What will happen to a wraith that the ion beam hits? It turns ...', '¿Qué le pasa a «a wraith» cuando «the ion beam» le da?', 'solid', ['invisible', 'faster'], [T, D, B, H]),
    (5, 'Why do you need more than one kind of cannon? Light can not hurt a glass ...', '¿Por qué necesitas más de un tipo de cañón?', 'spider', ['wraith', 'twin'], [D, S, C, G, J, T]),
    (6, 'How many roads must you protect after the fork?', '¿Cuántos caminos debes proteger después de «the fork»?', 'two', ['one', 'three'], [T, D, B, W, H]),
    (7, 'Which cannon makes a wraith solid?', '¿Qué cañón hace que «a wraith» se vuelva sólido?', 'beam', ['bow', 'ray'], [D, T, C, G, B, J, H, S]),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-422 (Claude, Dec 24): Shifting Sands. Text source: docs/W7-L4-ORDERS.md. Cause and effect, as at Gilded Crypt. True on every",
       "  // difficulty.",
       "  'w7-l4': ["]
for w, qu, es, ans, oth, named in ROWS:
    assert '> ' + qu.replace(' ...', '') in doc, qu
    assert re.search(r'\| %d \| [^|]+ \| %s \| %s \| %s \|' % (w, re.escape(qu), ans, ', '.join(oth)), doc), qu
    out += [f"    {{ id: 'w7e{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},",
            f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],",
            f"      text: {q(text[w])},",
            f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],')
F = 'src/data/scoutReports.ts'
rep(R, F, "  beetle: 'gildedbeetle',\n  spider: 'crystalspider',\n};", "  beetle: 'gildedbeetle',\n  spider: 'crystalspider',\n  // S-422: World 7 Level 4.\n  wraith: 'sandwraith',\n  twin: 'shadowtwin',\n};")
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w7-l3': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-422 applied')
