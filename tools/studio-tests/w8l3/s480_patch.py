"""S-480 (Claude, Dec 27): Hydra Pools (W8-L3) reading level: words, made-up words, four mixed locks, battle orders, 16 sentence cards,
scene captions, on Null Field's map as a stand-in. Applies after S-479. Usage: python3 s480_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l3_list as W
R = sys.argv[1]
back, real, runes = W.rows()
L = 'src/data/level1.ts'
g = open(f'{R}/src/data/ellSpanish.ts', encoding='utf8').read()
HAVE_GLOSS = [w for w in W.WORDS if re.search(r'^  %s: \{ es:' % w, g, re.M)]
assert all(re.search(r'^  %s: \{ es:' % w, g, re.M) for w in back)
print('meanings already in the Studio:', HAVE_GLOSS)

rep(R, L, "| 'w8-l1' | 'w8-l2' | (string & {});", "| 'w8-l1' | 'w8-l2' | 'w8-l3' | (string & {});")
rep(R, L, "  rewardSummary: 'Null Field held',\n  nextLevelId: undefined,", "  rewardSummary: 'Null Field held',\n  nextLevelId: 'w8-l3', // S-480")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 8 · Level 3 {sub}',
    beats: [
      {{
        id: '{bid}',
        image: '/src/assets/images/{img}',
        motion: '{motion}',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          '{cap}',
        ],
        accent: '{accent}',
      }},
    ],
  }},
"""
names = lambda ws: ''.join('    ' + ', '.join("'%s'" % w for w in ws[i:i + 8]) + ',\n' for i in range(0, len(ws), 8))
groups = ', '.join("%s: '%s'" % (b, a) for a, b, _, _ in W.LOCKS.values())
new = f"""// ---------------------------------------------------------------------------
// S-480 (Claude, Dec 27): World 8 · Level 3, Hydra Pools. No new word part. Four locks, each made of two older locks (lockGroups,
// lockNames): con-, com-, in-, im-; ex-, sub-, inter-, trans-; tele-, auto-, photo-, micro-; bio-, geo-, -ology, graph, -meter. 32 words
// come back from Rift Edge and Null Field, picked by name with their tiles, choices, cards and clips. 32 are new words made of the
// same parts. Every word keeps the pattern of its own older lock, so its rule card and mic rule are the built ones (S-447, S-465,
// S-478). Runes are tap only (noSpeak). Rows written by tools/studio-tests/w8l3_list.py in the director's repo: do not add, drop or
// change a row without Claude. Until the World batch it borrows Null Field's map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
export const W8_L3_REAL_WORDS: WordEntry[] = [
  ...pickWords([...W8_L1_REAL_WORDS, ...W8_L2_REAL_WORDS], [
{names(back)}  ]),
{W.ts_rows(real)}
];

export const W8_L3_RUNES: WordEntry[] = [
{W.ts_rows(runes)}
];

export const W8_L3_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Hydra Pools', 'Opening', 'w8-l03-open-v1-1', 'cutscene_w3_l3_opening_1797259813941.jpg', 'zoom', 'These are the Hydra Pools. One road runs round a long pool to our camp, and no tower can stand in the water. You know the word parts here, so you can read words you have not seen before. You will read whole sentences too. Let the marks tell your voice what to do. Hold the camp.', 'violet')}{scene('victory', 'Hydra Pools Held', 'Victory', 'w8-l03-vic-v1-1', 'cutscene_w3_l3_victory_1797259816588.jpg', 'lift', 'The water is still, and the camp is safe. The heart of the rift is close now.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w8-l03-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W8_LEVEL3: LevelConfig = {{
  ...W8_LEVEL2,
  id: 'w8-l3',
  num: 3,
  name: 'Hydra Pools',
  headline: 'Hold the Hydra Pools',
  description:
    'One road that runs round a long pool, where no tower can stand. Hold the camp while you read whole sentences and words built from parts you know.',
  wordsSummary: 'words built from parts you know: con|firm, trans|la|tion, tele|scop|ic, bio|tech, plus runes and whole sentences',
  rewardSummary: 'Hydra Pools held',
  nextLevelId: undefined,
  vowels: [{', '.join("'%s'" % v[0] for v in W.LOCKS.values())}],
  lockGroups: {{ {groups} }},
  lockNames: {{
{''.join("    %s: { label: '%s', shortLabel: '%s' }," % (a, n, s) + chr(10) for a, b, s, n in W.LOCKS.values())}  }},
  runeRate: 0.15,
  realWords: W8_L3_REAL_WORDS,
  runes: W8_L3_RUNES,
  cutscenes: W8_L3_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w8-l2': W8_LEVEL2,\n", "  'w8-l2': W8_LEVEL2,\n  'w8-l3': W8_LEVEL3,\n")
rep(R, L, "  'w8-l2',\n];", "  'w8-l2',\n  'w8-l3',\n];")
rep(R, L, "    levelIds: ['w8-l1', 'w8-l2'],", "    levelIds: ['w8-l1', 'w8-l2', 'w8-l3'],")
rep(R, L, "'Word Parts and Phrases (sub-, trans-, tele-, bio- and more) · The Last Rift'", "'Word Parts, Phrases and Sentences (sub-, tele-, bio- and more) · The Last Rift'")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-480: Hydra Pools (W8-L3) stands in on Null Field's map until the World batch, so it shares that ground.
BUILD_GROUND['w8-l3'] = BUILD_GROUND['w8-l2'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
a = re.search(r"^  'w8-l2': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', a.group(0), a.group(0) + f"  'w8-l3': '{a.group(1)}', // S-480: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
A = "  // S-466: World 8 Level 2, Null Field (Claude, Dec 26). New lines for the Spanish teacher review.\n"
rep(R, ES, A, "  // S-480: World 8 Level 3, Hydra Pools (Claude, Dec 27). New lines for the Spanish teacher review.\n" + W.gloss(HAVE_GLOSS) + "\n\n" + A)
A = "  // S-466 (Claude). New lines for the Spanish teacher review.\n  'w8-l02-open-v1-1': [\n"
rep(R, ES, A, """  // S-480 (Claude). New lines for the Spanish teacher review.
  'w8-l03-open-v1-1': [
    'Estas son las Pozas de la Hidra. Un camino rodea una poza larga hasta nuestro campamento, y ninguna torre puede estar en el agua. Ya conoces estas partes de palabras, así que puedes leer palabras que no has visto antes. También leerás oraciones completas. Deja que los signos le digan a tu voz qué hacer. Defiende el campamento.',
  ],
  'w8-l03-vic-v1-1': [
    'El agua está quieta y el campamento está a salvo. El corazón del rift ya está cerca.',
  ],
  'w8-l03-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""" + A)
out = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w8l3_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
bank, sent = out.split('\n\n// Sentence cards.'); sent = sent[sent.index('export const'):]
O = 'src/data/battleOrders.ts'
s = open(f'{R}/{O}', encoding='utf8').read(); A = re.search(r"^// S-466 .*$", s, re.M).group(0)
rep(R, O, A, "// S-480 (Claude, Dec 27): Hydra Pools battle orders, from docs/W8-L3-ORDERS.md (48, checked decodable for W8-L3 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w8l3_orders.py). 15 are dialogue. The Starfall Array is \"the star\n"
    "// tower\", the Rift Hydra \"the hydra\", the Rift Anchor \"the camp\". Do not change an order, key or choice without Claude.\n" + bank + "\n\n" + A)
rep(R, O, "  'w8-l2': W8_L2_BATTLE_ORDERS,\n", "  'w8-l2': W8_L2_BATTLE_ORDERS,\n  'w8-l3': W8_L3_BATTLE_ORDERS,\n")
P = 'src/data/phrases.ts'
rep(R, P, "export const PHRASE_BANKS", "// S-480 (Claude, Dec 27): Hydra Pools sentence cards (docs/W8-L3-ORDERS.md in the director's repo). Four for each lock, one of each mark.\n" + sent.rstrip() + "\n\nexport const PHRASE_BANKS")
rep(R, P, "  'w8-l2': W8_L2_PHRASES,\n", "  'w8-l2': W8_L2_PHRASES,\n  'w8-l3': W8_L3_SENTENCES,\n")
print('S-480 applied')
