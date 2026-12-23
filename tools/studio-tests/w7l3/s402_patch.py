"""S-402 (Claude, Dec 23): Gilded Crypt scout reports (cause and effect). Apply once after S-401. Text source:
docs/W7-L3-ORDERS.md. Usage: python3 -I s402_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
doc = open(os.path.join(HERE, '../../../docs/W7-L3-ORDERS.md'), encoding='utf8').read()
text = {int(a): b for a, b in re.findall(r'^> Wave (\d)\. (.*)$', doc, re.M)}
B, C, G, W, V, S, H, J = 'gildedbeetle', 'crystalspider', 'runegolem', 'glyphwisp', 'vaultguardian', 'tombswarm', 'gundrone', 'jettrooper'
ROWS = [
    (2, 'Why will a beam of light not hurt a glass spider? The light ...', '¿Por qué un rayo de luz no le hace daño a «a glass spider»?', 'bounces', ['burns', 'sticks'], [V, H, W, C]),
    (3, 'Which cannon goes right past the coat of gold?', '¿Qué cañón atraviesa «the coat of gold»?', 'ray', ['bow', 'lance'], [B, C, G, J]),
    (4, 'What will happen to a glowing beast after it leaves the ray behind? It is still ...', '¿Qué le pasa a una bestia que brilla después de alejarse de «the ray»?', 'hurt', ['healed', 'hidden'], [C, B, V, H, W]),
    (5, 'Why must you set your rays apart? A second ray will not make the glow ...', '¿Por qué debes separar tus «rays»?', 'stronger', ['weaker', 'darker'], [B, S, C, G, J]),
    (6, 'What must you keep on the gold beetles?', '¿Qué debes mantener sobre «the gold beetles»?', 'ray', ['bow', 'net'], [C, B, W, V, H]),
    (7, 'Which beast splits when it breaks?', '¿Qué bestia se divide cuando se rompe?', 'spiders', ['beetles', 'golems'], [B, C, G, J, H, W, S, V]),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-402 (Claude, Dec 23): Gilded Crypt. Text source: docs/W7-L3-ORDERS.md. Cause and effect, as at Rune Hall. True on every",
       "  // difficulty.",
       "  'w7-l3': ["]
for w, qu, es, ans, oth, named in ROWS:
    assert '> ' + qu.replace(' ...', '') in doc, qu
    assert re.search(r'\| %d \| [^|]+ \| %s \| %s \| %s \|' % (w, re.escape(qu), ans, ', '.join(oth)), doc), qu
    out += [f"    {{ id: 'w7c{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},",
            f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],",
            f"      text: {q(text[w])},",
            f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],')
F = 'src/data/scoutReports.ts'
rep(R, F, "  golem: 'runegolem',\n  wisp: 'glyphwisp',\n};", "  golem: 'runegolem',\n  wisp: 'glyphwisp',\n  // S-402: World 7 Level 3.\n  beetle: 'gildedbeetle',\n  spider: 'crystalspider',\n};")
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w7-l2': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-402 applied')
