# S-246 (Claude, Dec 15): W5-L2 Lava Steps, words only. Locks er, ir, ur (one sound, three spellings): rule cards,
# tile sounds, speech, the Spanish tap check for a clear vowel, voice checks, Spanish supports, and the level
# (borrowing Cinder Gate's map, towers, waves and health until the World sitting).
# Usage: python3 -I s246_patch.py STUDIO_ROOT   (reads studio-code/S-246/w5l2-words.ts and the list builder)
import os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
WORDS_TS = open(os.path.join(REPO, 'studio-code', 'S-246', 'w5l2-words.ts'), encoding='utf-8').read()
sys.path.insert(0, os.path.join(HERE, '..'))
import w5l2_list
GLOSS = w5l2_list.gloss()
real, runes, _ = w5l2_list.rows()
PARTNERS = sorted({next(o for o in e['options'] if 'ar' in o or 'or' in o) for e in real + runes})

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, "| 'w4-l5' | 'w5-l1' | (string & {});", "| 'w4-l5' | 'w5-l1' | 'w5-l2' | (string & {});")
CARD = """  %(k)s: {
    label: 'Vowel with r: %(k)s',
    shortLabel: '%(k)s',
    sound: 'er',
    show: '/er/',
    word: '%(word)s',
    ruleAudioId: 'rule.%(k)s.v1',
    ruleLine: 'When r comes after %(v)s, the two letters make one sound: %(k)s, like in %(word)s. er, ir and ur all say the same sound.',
  },
"""
CARDS = ''.join(CARD % dict(k=k, v=v, word=w) for k, v, w in (('er', 'e', 'her'), ('ir', 'i', 'bird'), ('ur', 'u', 'turn')))
rep(L, """    ruleLine: 'When r comes after o, the two letters make one sound: or, like in corn. You do not hear short o.',
  },
""", """    ruleLine: 'When r comes after o, the two letters make one sound: or, like in corn. You do not hear short o.',
  },
  // S-246 (Claude, Dec 15): er, ir and ur say one sound. Each spelling is its own tile, lock and card.
""" + CARDS)
rep(L, """  rewardSummary: 'Cinder Gate sealed',
  nextLevelId: undefined,""", """  rewardSummary: 'Cinder Gate sealed',
  nextLevelId: 'w5-l2',""")

def cut(kind, cid, title, subtitle, image, motion, caption, accent):
    return """  %s: {
    id: '%s',
    title: '%s',
    subtitle: '%s',
    beats: [
      {
        id: '%s',
        image: '%s',
        motion: '%s',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          '%s',
        ],
        accent: '%s',
      },
    ],
  },
""" % (kind, kind, title, subtitle, cid, image, motion, caption, accent)
IMG = '/src/assets/images/'
CUTS = '\nexport const W5_L2_CUTSCENES: Record<CutsceneId, CutsceneScript> = {\n' + (
    cut('opening', 'w5-l02-open-v1-1', 'Lava Steps', 'World 5 · Level 2 Opening', IMG + 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom',
        'The Lava Steps. Read every er, ir and ur word to hold the camp.', 'cyan')
    + cut('victory', 'w5-l02-vic-v1-1', 'Lava Steps Held', 'World 5 · Level 2 Victory', IMG + 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift',
          'The Lava Steps are held. The camp stands.', 'cyan')
    + cut('defeat', 'w5-l02-def-v1-1', 'The Steps Fell', 'World 5 · Level 2 Defeat', IMG + 'cutscene_defeat_breach_1795457392970.jpg', 'zoom',
          'Rift creatures took the steps. Regroup and try again.', 'crimson')
) + '};\n'
LEVEL = """
export const W5_LEVEL2: LevelConfig = {
  ...W5_LEVEL1,
  id: 'w5-l2',
  num: 2,
  name: 'Lava Steps',
  headline: 'Hold the Lava Steps',
  description:
    'Stone steps beside a falling river of lava, with one bridge across the pool. Hold the camp while you read words with er, ir and ur.',
  wordsSummary: 'er, ir and ur, three spellings of one sound, with the blends and digraphs you know, plus runes',
  rewardSummary: 'The Lava Steps held',
  nextLevelId: undefined,
  vowels: ['er', 'ir', 'ur'],
  runeRate: 0.28,
  realWords: W5_L2_REAL_WORDS,
  runes: W5_L2_RUNES,
  cutscenes: W5_L2_CUTSCENES,
  // Stand-in battle (S-246): Cinder Gate's map (spread above), towers, waves, health and start crystals, until the
  // World sitting gives Lava Steps its own.
};
"""
# The new level goes right after W5_LEVEL1.
p = os.path.join(ROOT, L)
s = open(p, encoding='utf-8').read()
i = s.index('export const W5_LEVEL1: LevelConfig = {')
j = s.index('\n};\n', i) + len('\n};\n')
block = """
// ---------------------------------------------------------------------------
// World 5 · Level 2: Lava Steps (locks er, ir, ur: one sound, three spellings)
// Word list by Claude (S-246). Do not change a word, rune or choice without Claude.
// No choice may sound like its word (her is never offered against hur, fur never against fir).
// Until the World sitting it borrows Cinder Gate's map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
""" + WORDS_TS + CUTS + LEVEL
s = s[:j] + block + s[j:]
open(p, 'w', encoding='utf-8').write(s)
rep(L, """  'w5-l1': W5_LEVEL1,
};""", """  'w5-l1': W5_LEVEL1,
  'w5-l2': W5_LEVEL2,
};""")
rep(L, """  'w5-l1',
];""", """  'w5-l1',
  'w5-l2',
];""")
rep(L, "levelIds: ['w5-l1'],", "levelIds: ['w5-l1', 'w5-l2'],")

# Tile sounds.
rep('src/lib/audio.ts', """  if (pat === 'ar' || pat === 'or') {""", """  // S-246: er, ir and ur tiles all play the one er sound (snd:er). A final se says s (nurse), a final ve says v
  // (curve). A final ge (merge, urge) plays its own clip, which says j.
  if (pat === 'ar' || pat === 'or' || pat === 'er' || pat === 'ir' || pat === 'ur') {""")

# Speech.
S = 'src/lib/speech.ts'
rep(S, """  or: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɝ', 'ɚ', 'ʌ', 'aʊ'] },
};""", """  or: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɝ', 'ɚ', 'ʌ', 'aʊ'] },
  // S-246: er, ir and ur want the one er sound, never ar, or or a short vowel.
  er: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɔ', 'oʊ', 'æ', 'ʌ'] },
  ir: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɔ', 'oʊ', 'æ', 'ʌ'] },
  ur: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɔ', 'oʊ', 'æ', 'ʌ'] },
};""")
rep(S, "if (['oo', 'ew', 'ue', 'ea_short', 'ar', 'or'].includes(explicit)) {", "if (['oo', 'ew', 'ue', 'ea_short', 'ar', 'or', 'er', 'ir', 'ur'].includes(explicit)) {")
rep(S, """const R_CONTROLLED_OK: Record<string, string[]> = { ar: ['ɑ', 'a'], or: ['ɔ', 'oʊ', 'o'] };""",
"""const R_CONTROLLED_OK: Record<string, string[]> = { ar: ['ɑ', 'a'], or: ['ɔ', 'oʊ', 'o'], er: ['ɝ'], ir: ['ɝ'], ur: ['ɝ'] };
// S-246: er, ir and ur say one sound. Azure may write it several ways; all of them are read as ɝ.
const ER_KEYS = ['er', 'ir', 'ur'];
const ER_VOWEL_AS: Record<string, string> = { 'ɚ': 'ɝ', 'ɜ': 'ɝ', 'ɜɹ': 'ɝ', 'ɝɹ': 'ɝ', 'əɹ': 'ɝ', 'ɚɹ': 'ɝ' };
// S-246: the clear vowels a Spanish speaker may say before a tapped r (bird said close to "beerd").
const CLEAR_VOWELS = ['ɛ', 'e', 'eɪ', 'i', 'ɪ', 'u', 'ʊ'];""")
rep(S, """  const rControlled = ['ar', 'or'].includes(normalizePatternKey(opts?.pattern));
  const juToU = (q: string) => (q === 'ju' ? 'u' : rControlled && R_VOWEL_AS[q] ? R_VOWEL_AS[q] : q);""",
"""  const erKey = ER_KEYS.includes(normalizePatternKey(opts?.pattern));
  const rControlled = erKey || ['ar', 'or'].includes(normalizePatternKey(opts?.pattern));
  const juToU = (q: string) =>
    q === 'ju' ? 'u' : erKey && ER_VOWEL_AS[q] ? ER_VOWEL_AS[q] : rControlled && R_VOWEL_AS[q] ? R_VOWEL_AS[q] : q;""")
rep(S, "'au', 'oo', 'ew', 'ue', 'ea_short', 'ar', 'or'].includes(activeProfile.pattern)", "'au', 'oo', 'ew', 'ue', 'ea_short', 'ar', 'or', 'er', 'ir', 'ur'].includes(activeProfile.pattern)")
rep(S, """      heard: rControlled ? (top && R_CONTROLLED_NAME[top]) || ipaToPlainSound(top) : ipaToPlainSound(top),""",
"""      // S-246: with the Spanish voice fit on, a clear vowel on an er, ir or ur word is named for the tap check.
      heard:
        erKey && spanishL1 && top && CLEAR_VOWELS.includes(top)
          ? 'clear vowel'
          : rControlled
          ? (top && R_CONTROLLED_NAME[top]) || ipaToPlainSound(top)
          : ipaToPlainSound(top),""")
rep(S, """                  isRune: word.kind === 'rune',
                  pattern: word.pattern,
                  taughtPatterns: options?.taughtPatterns,""", """                  isRune: word.kind === 'rune',
                  pattern: word.pattern,
                  // S-246: the word's own ar or or choice, for er, ir and ur words.
                  partner: word.options?.find((o) => /ar|or/.test(o)),
                  taughtPatterns: options?.taughtPatterns,""")

# The speak flow needs the word's tap choices to build the er, ir and ur tap check.
rep(S, "word: Pick<WordEntry, 'w' | 'sayAlso' | 'kind' | 'azureRef' | 'pattern' | 'vowelSound'>,",
    "word: Pick<WordEntry, 'w' | 'sayAlso' | 'kind' | 'azureRef' | 'pattern' | 'vowelSound'> & Partial<Pick<WordEntry, 'options'>>,", 2)

# Tap check.
T = 'src/lib/tapCheck.ts'
rep(T, """// Outside these cases the fit works as before.
""", """//   3. S-246: er, ir and ur words: Azure heard a clear vowel (the way Spanish says e, i or u before a tapped r).
//      The student taps the word or its ar or or choice. It is never a plain miss.
// Outside these cases the fit works as before.
""")
rep(T, "export type TapCheckReason = 'sh_ch' | 'th' | 'short_a_o' | 'short_i_e';", "export type TapCheckReason = 'sh_ch' | 'th' | 'short_a_o' | 'short_i_e' | 'r_vowel';")
rep(T, """  pattern?: string;
  taughtPatterns?: string[];
  spanishL1: boolean;""", """  pattern?: string;
  // S-246: the word's ar or or choice (er, ir and ur words only).
  partner?: string;
  taughtPatterns?: string[];
  spanishL1: boolean;""")
rep(T, """  // Case 2: a short a and o, or short i and e, vowel miss.
""", """  // Case 3 (S-246): an er, ir or ur word read with a clear vowel.
  const patternKey = String(input.pattern || '').toLowerCase();
  if (['er', 'ir', 'ur'].includes(patternKey)) {
    if (
      fit?.outcome === 'miss' &&
      fitDiag &&
      fitDiag.kind === 'vowel_swap' &&
      fitDiag.heard === 'clear vowel' &&
      input.partner &&
      input.partner !== target
    ) {
      return { target: input.target, partner: input.partner, reason: 'r_vowel', expected: patternKey, heard: 'clear vowel' };
    }
    return null;
  }

  // Case 2: a short a and o, or short i and e, vowel miss.
""")
wrapped, line = [], ' '
for w in PARTNERS:
    piece = " '%s'," % w
    if len(line) + len(piece) > 98: wrapped.append(line); line = ' '
    line += piece
wrapped.append(line)
rep(T, """  'vit', 'whep', 'whip', 'wib', 'will', 'yet', 'zat', 'zep', 'zip',
];""", """  'vit', 'whep', 'whip', 'wib', 'will', 'yet', 'zat', 'zep', 'zip',
  // S-246: the ar or or choice of every W5-L2 word and rune (Claude, Dec 15).
""" + '\n'.join(wrapped) + """
];""")

# Rule card, lock colours, voice check.
rep('src/components/SoundRuleModal.tsx', """    pattern === 'ar' ||
    pattern === 'or';""", """    pattern === 'ar' ||
    pattern === 'or' ||
    pattern === 'er' ||
    pattern === 'ir' ||
    pattern === 'ur';""")
rep('src/components/BattleHUD.tsx', """  or: LOCK_STYLE_PALETTE[4],
};""", """  or: LOCK_STYLE_PALETTE[4],
  er: LOCK_STYLE_PALETTE[0],
  ir: LOCK_STYLE_PALETTE[1],
  ur: LOCK_STYLE_PALETTE[2],
};""")
rep('src/components/QuickVoiceCheckModal.tsx', """    swapHint: 'Keep your lips round, so form does not turn into farm.',
  },
""", """    swapHint: 'Keep your lips round, so form does not turn into farm.',
  },
  // S-246: er, ir and ur.
  er: {
    label: 'Vowel with r (er)',
    soundTile: 'er',
    anchor: 'fern',
    contrast: 'farm',
    contrastPattern: 'ar',
    tip: 'Keep your mouth almost closed and pull your tongue back: er, like in her.',
    swapHint: 'Keep your mouth small, so fern does not turn into farm.',
  },
  ir: {
    label: 'Vowel with r (ir)',
    soundTile: 'ir',
    anchor: 'firm',
    contrast: 'farm',
    contrastPattern: 'ar',
    tip: 'Keep your mouth almost closed and pull your tongue back: ir, like in bird.',
    swapHint: 'Keep your mouth small, so firm does not turn into farm.',
  },
  ur: {
    label: 'Vowel with r (ur)',
    soundTile: 'ur',
    anchor: 'burn',
    contrast: 'barn',
    contrastPattern: 'ar',
    tip: 'Keep your mouth almost closed and pull your tongue back: ur, like in turn.',
    swapHint: 'Keep your mouth small, so burn does not turn into barn.',
  },
""")

# Spanish.
E = 'src/data/ellSpanish.ts'
TIP = """  %(k)s: {
    labelEs: 'Vocal con "r": "%(k)s"',
    tipEs: 'En inglés, "%(k)s" es un solo sonido, como en "%(word)s". No digas la "%(v)s" del español: la boca casi cerrada y la lengua hacia atrás, sin vibrar.',
    bridgeEs: '"er", "ir" y "ur" suenan igual. Cuidado: "burn" es quemar y "barn" es granero.',
  },
"""
TIPS = ''.join(TIP % dict(k=k, v=v, word=w) for k, v, w in (('er', 'e', 'her'), ('ir', 'i', 'bird'), ('ur', 'u', 'turn')))
rep(E, """    bridgeEs: 'La "o" es casi la de "por". Redondea los labios, para que "form" no suene como "farm".',
  },
""", """    bridgeEs: 'La "o" es casi la de "por". Redondea los labios, para que "form" no suene como "farm".',
  },
  // S-246 (Claude, Dec 15): er, ir and ur. New lines for the Spanish teacher review.
""" + TIPS)
rep(E, """  // S-233: World 5 Level 1, Cinder Gate (Claude, Dec 15).
""", """  // S-246: World 5 Level 2, Lava Steps (Claude, Dec 15).
""" + GLOSS + """
  // S-233: World 5 Level 1, Cinder Gate (Claude, Dec 15).
""")
rep(E, """  'w5-l01-def-v1-1': [
    'Las criaturas del rift tomaron la puerta. Reagrúpate e inténtalo de nuevo.',
  ],""", """  'w5-l01-def-v1-1': [
    'Las criaturas del rift tomaron la puerta. Reagrúpate e inténtalo de nuevo.',
  ],
  'w5-l02-open-v1-1': [
    'Los Escalones de Lava. Lee cada palabra con er, ir y ur para defender el campamento.',
  ],
  'w5-l02-vic-v1-1': [
    'Los Escalones de Lava están a salvo. El campamento sigue en pie.',
  ],
  'w5-l02-def-v1-1': [
    'Las criaturas del rift tomaron los escalones. Reagrúpate e inténtalo de nuevo.',
  ],""")

# Stand-in map picture and tower ground (Cinder Gate's), until the World sitting.
rep('src/game/sprites.ts', "// S-237: Cinder Gate's own painting\n", """// S-237: Cinder Gate's own painting
  'w5-l2': '/src/assets/images/map_w5_l1_cinder_gate_1797305116088.jpg', // S-246: stand-in until the World sitting
""")
G = 'src/data/buildGround.ts'
p = os.path.join(ROOT, G)
s = open(p, encoding='utf-8').read()
i = s.index("BUILD_GROUND['w5-l1'] = [")
j = s.index('\n  ];\n', i) + len('\n  ];\n')
s = s[:j] + """
// S-246: Lava Steps (W5-L2) stands in on Cinder Gate's map until the World sitting, so it shares Cinder Gate's ground.
BUILD_GROUND['w5-l2'] = BUILD_GROUND['w5-l1'];
""" + s[j:]
open(p, 'w', encoding='utf-8').write(s)
print('S-246 patch applied; partners', len(PARTNERS))
