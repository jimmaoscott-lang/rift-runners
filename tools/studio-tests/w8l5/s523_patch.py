"""S-523 (Claude, Dec 29): Heart of the Rift (W8-L5), the last level: words, made-up words, four locks, the story "The Road So Far" and scene
captions, on Blackout Hollow's map as a stand-in. Apply after S-522. Usage: python3 s523_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..')); sys.path[:0] = [HERE, f'{REPO}/tools/battle-orders']
from rep import rep
sys.argv, R = [sys.argv[0]], sys.argv[1]
import w8l5_text as X
plan = next(l for l in json.load(open(f'{REPO}/docs/word-plan.json', encoding='utf8'))['levels'] if l['id'] == 'w8-boss')
KEYS = {'beats': 'multi3', 'ends': 're', 'latin': 'con_com', 'greek': 'tele_auto'}
JOIN = {'beats': 'vccv vcccv compound open flex v_v cle', 'ends': 'ed ing er_est ly ful_less ness_ment un dis_mis tion_sion ture able', 'latin': 'in_im ex_sub inter_trans', 'greek': 'photo_micro bio_geo graph_meter'}
NAMES = {'beats': ('words in beats', 'beats'), 'ends': ('endings and prefixes', 'endings'), 'latin': ('Latin parts', 'Latin'), 'greek': ('Greek parts', 'Greek')}
TITLES = {'beats': 'World 6: words in beats', 'ends': 'World 7: endings and prefixes', 'latin': 'World 8: Latin parts', 'greek': 'World 8: Greek parts'}
def banks(kind, lids): return ', '.join('...W%s_L%s_%s' % (*re.match(r'w(\d)-l(\d)', l).groups(), kind) for l in sorted(set(lids)))
def rows(key, kind):
    out = []
    for k in X.LOCKS:
        es = [e for e in plan[key] if e['pattern'] == k]; assert len(es) == (16 if key == 'realWords' else 2)
        ws = [e['w'] for e in es]; body = '\n'.join('    ' + ' '.join(f"'{w}'," for w in ws[i:i + 8]) for i in range(0, len(ws), 8))
        # a word that is in two of these banks must come from the level that taught it: its bank comes first
        out.append(f"  // {TITLES[k]}\n  ...pickWords([{banks(kind, [e['back'] for e in es])}], [\n{body}\n  ]),")
    return '\n'.join(out)
L = 'src/data/level1.ts'
rep(R, L, "| 'w8-l3' | 'w8-l4' | (string & {});", "| 'w8-l3' | 'w8-l4' | 'w8-l5' | (string & {});")
rep(R, L, "  rewardSummary: 'Blackout Hollow held',\n  nextLevelId: undefined,", "  rewardSummary: 'Blackout Hollow held',\n  nextLevelId: 'w8-l5', // S-523")
def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 8 · Level 5 {sub}',
    beats: [
      {{
        id: '{bid}',
        image: '/src/assets/images/{img}',
        motion: '{motion}',
        durationMs: {10000 if cid == 'opening' else 8000},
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
OPEN = 'This is the Heart of the Rift. Two rifts feed one road, and the road winds around a deep pit. A scout report tells you which rift opens next, so read it and build on that side. You know every word here. The story of your own road comes with you, one part at a time. Hold the camp.'
VIC = 'The heart is broken, and every rift is dark. You read your way across eight worlds to get here. The long road is quiet at last. Come home, runner.'
groups = ', '.join(f"{p}: '{KEYS[k]}'" for k in X.LOCKS for p in JOIN[k].split())
new = f"""// ---------------------------------------------------------------------------
// S-523 (Claude, Dec 29): World 8 · Level 5, Heart of the Rift, the last level of the game and the World 8 boss. The boss review: every
// way the game teaches to read a long word. Four locks (lockGroups, lockNames): words in beats (World 6), endings and prefixes (World 7),
// Latin parts and Greek parts (World 8). No new word: every word and rune comes from the level that taught it, with the same tiles, tap
// choices, card, speech rule and clip, so each is picked from that level's bank by name. Runes are tap only and 1 word in 10. The reading
// lesson is the story card (S-522, src/data/stories.ts). Do not add, drop or change a word without Claude. Until the World batch it
// borrows Blackout Hollow's map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
export const W8_L5_REAL_WORDS: WordEntry[] = [
{rows('realWords', 'REAL_WORDS')}
];

export const W8_L5_RUNES: WordEntry[] = [
{rows('runes', 'RUNES')}
];

export const W8_L5_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Heart of the Rift', 'Opening', 'w8-l05-open-v1-1', 'cutscene_opening_rift_1795457393659.jpg', 'zoom', OPEN, 'violet')}{scene('victory', 'The Last Rift Is Shut', 'Victory', 'w8-l05-vic-v1-1', 'cutscene_victory_seal_1795457393110.jpg', 'lift', VIC, 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w8-l05-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W8_LEVEL5: LevelConfig = {{
  ...W8_LEVEL4,
  id: 'w8-l5',
  num: 5,
  name: 'Heart of the Rift',
  headline: 'Hold the Heart of the Rift',
  description:
    'Two rifts and one last road that winds around a deep pit. The scout report tells you which rift is next. Hold the camp while you read long words from three worlds and the story of your own road, one part at a time.',
  wordsSummary: 'long words from three worlds: thun|der|storm, un|ex|pect|ed, in|ter|sec|tion, micro|scope, plus runes and a story in eight parts',
  rewardSummary: 'The last rift is shut. World 8 complete',
  nextLevelId: undefined,
  vowels: [{', '.join("'%s'" % KEYS[k] for k in X.LOCKS)}],
  lockGroups: {{ {groups} }},
  lockNames: {{
{''.join("    %s: { label: '%s', shortLabel: '%s' },%s" % (KEYS[k], *NAMES[k], chr(10)) for k in X.LOCKS)}  }},
  runeRate: {plan['runeShare']},
  realWords: W8_L5_REAL_WORDS,
  runes: W8_L5_RUNES,
  cutscenes: W8_L5_CUTSCENES,
}};

"""
A = "// Expert Wave 1 for World 2 (Claude, S-51):"; rep(R, L, A, new + A)
rep(R, L, "  'w8-l4': W8_LEVEL4,\n", "  'w8-l4': W8_LEVEL4,\n  'w8-l5': W8_LEVEL5,\n")
rep(R, L, "  'w8-l4',\n];", "  'w8-l4',\n  'w8-l5',\n];")
rep(R, L, "    levelIds: ['w8-l1', 'w8-l2', 'w8-l3', 'w8-l4'],", "    levelIds: ['w8-l1', 'w8-l2', 'w8-l3', 'w8-l4', 'w8-l5'],")
rep(R, L, "'Word Parts, Sentences and Passages (sub-, tele-, bio- and more) · The Last Rift'", "'Word Parts, Passages and a Story (sub-, tele-, bio- and more) · The Last Rift'")
rep(R, 'src/components/TitleScreen.tsx', "'w6-l5', 'w7-l5']);", "'w6-l5', 'w7-l5', 'w8-l5']);")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-523: Heart of the Rift (W8-L5) stands in on Blackout Hollow's map until the World batch, so it shares that ground.
BUILD_GROUND['w8-l5'] = BUILD_GROUND['w8-l4'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read(); a = re.search(r"^  'w8-l4': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', a.group(0), a.group(0) + f"  'w8-l5': '{a.group(1)}', // S-523: stand-in until the World batch\n")
A = "  // S-502 (Claude). New lines for the Spanish teacher review.\n  'w8-l04-open-v1-1': [\n"
rep(R, 'src/data/ellSpanish.ts', A, """  // S-523 (Claude). New lines for the Spanish teacher review.
  'w8-l05-open-v1-1': [
    'Este es el Corazón del Rift. Dos rifts llegan a un solo camino, y el camino da la vuelta a un pozo profundo. Un informe te dice qué rift se abre después: léelo y construye de ese lado. Ya conoces todas las palabras de aquí. La historia de tu propio camino viene contigo, una parte a la vez. Defiende el campamento.',
  ],
  'w8-l05-vic-v1-1': [
    'El corazón está roto y todos los rifts están apagados. Llegaste hasta aquí leyendo por ocho mundos. Por fin el largo camino está en silencio. Vuelve a casa, corredor.',
  ],
  'w8-l05-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""" + A)
q = lambda t: json.dumps(t, ensure_ascii=False)
WORD = ['battle', 'suddenly', 'impossible', 'biologist', 'volcano', 'invisible', 'explore', 'microphone']
CLUE = [4, 2, 1, 4, 4, 4, 2, 4]
lock = {e['w']: e['pattern'] for e in plan['realWords']}; out = []
for n, ((ti, lk, ss, kind, qu, ans, oth), w, c) in enumerate(zip(X.STORY, WORD, CLUE), 1):
    assert lock[w] == lk and w in X.low(' '.join(ss)), (n, w)
    out.append("    {\n      id: 'w8r%02d',\n      title: %s,\n      word: '%s',\n      sentences: [\n%s      ],\n      question: %s,\n      answer: '%s',\n      others: ['%s', '%s'],\n      clue: %d,\n    },\n"
               % (n, q(re.sub(r'^Part \d\. ', '', ti)), w, ''.join('        %s,\n' % q(s) for s in ss), q(qu), ans, *oth, c))
rep(R, 'src/data/stories.ts', "/** The story of each level that has one. */\nexport const STORIES: Record<string, Story> = {};", """// S-523 (Claude, Dec 29): Heart of the Rift. One part for each world of the game, two parts for each lock. Part 8 stops at the pit, and the
// Rift Seal tells the end.
export const THE_ROAD_SO_FAR: Story = {
  id: 'road-so-far',
  title: 'The Road So Far',
  parts: [
""" + ''.join(out) + """  ],
};

/** The story of each level that has one. */
export const STORIES: Record<string, Story> = {
  'w8-l5': THE_ROAD_SO_FAR,
};""")
print('S-523 applied')
