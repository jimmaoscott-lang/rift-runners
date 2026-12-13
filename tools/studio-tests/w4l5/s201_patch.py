# S-201 (Claude, Dec 13): World 4 Level 5 The Leviathan Deep (the World 4 boss level), words only. Locks ea, ow, oo; the
# ea lock counts both ea sounds (head words carry pattern ea_short and count toward lock ea). Level data, lock key,
# Spanish glosses, and the level borrowing Barnacle Wreck's map, towers, waves and health until the World sitting.
# Usage: python3 -I s201_patch.py STUDIO_ROOT   (reads studio-code/S-201/w4l5-words.ts from this repo)
import os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
WORDS_TS = open(os.path.join(REPO, 'studio-code', 'S-201', 'w4l5-words.ts'), encoding='utf-8').read()

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, "| 'w4-l3' | 'w4-l4' | (string & {});", "| 'w4-l3' | 'w4-l4' | 'w4-l5' | (string & {});")
rep(L, """  rewardSummary: 'Barnacle Wreck sealed',
  nextLevelId: undefined,""", """  rewardSummary: 'Barnacle Wreck sealed',
  nextLevelId: 'w4-l5',""")
CUTS = """
export const W4_L5_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'The Leviathan Deep',
    subtitle: 'World 4 · Level 5 Opening',
    beats: [
      {
        id: 'w4-l05-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The Leviathan Deep. Read every ea, ow and oo team to hold the sunken shrine.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'The Leviathan Deep Sealed',
    subtitle: 'World 4 · Level 5 Victory',
    beats: [
      {
        id: 'w4-l05-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The Leviathan Deep is sealed. The sea went still.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Deep Fell',
    subtitle: 'World 4 · Level 5 Defeat',
    beats: [
      {
        id: 'w4-l05-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the shrine. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W4_LEVEL5: LevelConfig = {
  ...W4_LEVEL4,
  id: 'w4-l5',
  num: 5,
  name: 'The Leviathan Deep',
  headline: 'Hold the Leviathan Deep',
  description:
    'A drowned sea shrine at low tide, where the rift opens on two shores. Hold the broken altar while you read the vowel teams ea, ow and oo, each with two sounds.',
  wordsSummary: 'vowel teams ea, ow and oo, each with two sounds, with every team you know, plus runes',
  rewardSummary: 'The Leviathan Deep sealed',
  nextLevelId: undefined,
  vowels: ['ea', 'ow', 'oo'],
  runeRate: 0.30,
  realWords: W4_L5_REAL_WORDS,
  runes: W4_L5_RUNES,
  cutscenes: W4_L5_CUTSCENES,
};
"""
rep(L, """W4_LEVEL4.balance = { easy: 0.16, normal: 0.30, hard: 0.28, expert: 0.30 }; // S-200: final, on the traced roads and ground (Dec 13)
""", """W4_LEVEL4.balance = { easy: 0.16, normal: 0.30, hard: 0.28, expert: 0.30 }; // S-200: final, on the traced roads and ground (Dec 13)

// ---------------------------------------------------------------------------
// World 4 · Level 5: The Leviathan Deep, the World 4 boss level (locks ea, ow, oo: the teams with two sounds)
// Word list by Claude (S-201). Do not change a word, rune or choice without Claude.
// The ea lock counts both ea sounds: the head words (pattern ea_short) count toward it (lockKeyFor, src/lib/lockRule.ts).
// Until the World sitting it borrows Barnacle Wreck's map, towers, waves and health (stand-in, like S-186).
// ---------------------------------------------------------------------------
""" + WORDS_TS + CUTS)
rep(L, """  'w4-l4': W4_LEVEL4,
};""", """  'w4-l4': W4_LEVEL4,
  'w4-l5': W4_LEVEL5,
};""")
rep(L, """  'w4-l4',
];""", """  'w4-l4',
  'w4-l5',
];""")
rep(L, "levelIds: ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4'],", "levelIds: ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4', 'w4-l5'],")

# The ea lock counts both ea sounds.
K = 'src/lib/lockRule.ts'
rep(K, """export interface LockRule {""", """/**
 * S-201 (Claude, Dec 13): the lock a word counts toward. The head words (pattern ea_short: head, breath, dread) keep
 * their own rule card and speech rule, and count toward the ea lock, as both ow sounds count toward the ow lock and both
 * oo sounds toward the oo lock. Every other pattern counts toward itself.
 */
export function lockKeyFor(pattern: PatternKey): PatternKey {
  return (pattern === 'ea_short' ? 'ea' : pattern) as PatternKey;
}

export interface LockRule {""")
rep(K, """  patternOf: (w: WordEntry) => PatternKey,
  rng: () => number
): WordEntry[] {
  const rule = FORGE_FOCUS[difficulty || 'normal'];""", """  patternOfRaw: (w: WordEntry) => PatternKey,
  rng: () => number
): WordEntry[] {
  const patternOf = (w: WordEntry): PatternKey => lockKeyFor(patternOfRaw(w));
  const rule = FORGE_FOCUS[difficulty || 'normal'];""")
M = 'src/lib/metrics.ts'
rep(M, """import { asSealLength, DEFAULT_SEAL_LENGTH, SealLength } from '../data/riftSeal';
""", """import { asSealLength, DEFAULT_SEAL_LENGTH, SealLength } from '../data/riftSeal';
import { lockKeyFor } from './lockRule';
""")
rep(M, """export function recordPatternRead(
  progress: StoredProgress,
  pattern: PatternKey,
  firstTryClean: boolean,
  levelId?: LevelId,
  mastery?: { window: number; need: number }
): StoredProgress {
  const prev""", """export function recordPatternRead(
  progress: StoredProgress,
  patternRaw: PatternKey,
  firstTryClean: boolean,
  levelId?: LevelId,
  mastery?: { window: number; need: number }
): StoredProgress {
  const pattern = lockKeyFor(patternRaw); // S-201: head words count toward the ea lock
  const prev""")
S = 'src/balance/sim.ts'
rep(S, "import { ComebackQueue, focusCandidates, lockRuleFor, usesComeback } from '../lib/lockRule';",
       "import { ComebackQueue, focusCandidates, lockKeyFor, lockRuleFor, usesComeback } from '../lib/lockRule';")
rep(S, """      const pattern = getWordPattern(entry, this.level.vowels[0]);
      if (this.patternReads.has(pattern)""", """      const pattern = lockKeyFor(getWordPattern(entry, this.level.vowels[0])); // S-201: head words count toward ea
      if (this.patternReads.has(pattern)""")

T = 'src/components/TitleScreen.tsx'
rep(T, "const BOSS_LEVEL_IDS = new Set(['w1-l5', 'w2-l5', 'w3-l6']);", "const BOSS_LEVEL_IDS = new Set(['w1-l5', 'w2-l5', 'w3-l6', 'w4-l5']);")

SPR = 'src/game/sprites.ts'
rep(SPR, """  'w4-l4': '/src/assets/images/map_w4_l4_barnacle_wreck_1797127991217.jpg',
};""", """  'w4-l4': '/src/assets/images/map_w4_l4_barnacle_wreck_1797127991217.jpg',
  'w4-l5': '', // S-201: set just below this list
};

// S-201: stand-in until the World sitting wires The Leviathan Deep's painting: the level shows Barnacle Wreck's map.
MAP_URLS['w4-l5'] = MAP_URLS['w4-l4'];""")
G = 'src/data/buildGround.ts'
rep(G, """    [],
  ],
};

// Painted build pads, centre in px on the 1600 x 900 map (W2-L5's twelve rune pads).""", """    [],
  ],
};

// The Leviathan Deep (W4-L5) uses Barnacle Wreck's map until its own painting is wired in; it shares Barnacle Wreck's ground.
BUILD_GROUND['w4-l5'] = BUILD_GROUND['w4-l4'];

// Painted build pads, centre in px on the 1600 x 900 map (W2-L5's twelve rune pads).""")

E = 'src/data/ellSpanish.ts'
GL = """  // S-201: World 4 Level 5, The Leviathan Deep (Claude, Dec 13).
  beast: { es: 'bestia', enDef: 'A big, wild animal.' },
  stream: { es: 'arroyo o corriente', enDef: 'A small river.' },
  seal: { es: 'foca o sello', enDef: 'A sea animal with flippers, or to close up tight.' },
  leak: { es: 'gotear o fuga', enDef: 'To let water or air out by mistake.' },
  glow: { es: 'brillar o brillo', enDef: 'To shine with a soft light.' },
  flow: { es: 'fluir o corriente', enDef: 'To move along like water.' },
  grown: { es: 'crecido', enDef: 'Bigger than before (from grow).' },
  owl: { es: 'búho', enDef: 'A night bird with big eyes.' },
  growl: { es: 'gruñir o gruñido', enDef: 'A low, angry sound.' },
  howl: { es: 'aullar o aullido', enDef: 'A long, loud cry, like a wolf.' },
  frown: { es: 'fruncir el ceño', enDef: 'To turn your mouth down when you are sad or mad.' },
  blown: { es: 'soplado', enDef: 'Pushed by the wind (from blow).' },
  gloom: { es: 'penumbra o tristeza', enDef: 'Darkness, or a sad feeling.' },
  doom: { es: 'perdición o destino', enDef: 'A terrible end that cannot be stopped.' },
  boom: { es: 'estruendo o auge', enDef: 'A loud, deep sound.' },
  loom: { es: 'asomarse', enDef: 'To rise up, big and dark.' },
  hook: { es: 'gancho', enDef: 'A bent piece of metal for catching or hanging.' },
  crook: { es: 'curva o gancho', enDef: 'A bend, or a bent hook.' },
  brook: { es: 'arroyo', enDef: 'A small stream.' },
  reef: { es: 'arrecife', enDef: 'A line of rock or coral near the top of the sea.' },
  foam: { es: 'espuma', enDef: 'Many small bubbles on water.' },
"""
rep(E, """  dread: { es: 'miedo o temor', enDef: 'A strong fear of what will come.' },
""", """  dread: { es: 'miedo o temor', enDef: 'A strong fear of what will come.' },
""" + GL)
rep(E, """  'w4-l04-def-v1-1': [
    'Las criaturas del rift tomaron el barco. Reagrúpate e inténtalo de nuevo.',
  ],""", """  'w4-l04-def-v1-1': [
    'Las criaturas del rift tomaron el barco. Reagrúpate e inténtalo de nuevo.',
  ],
  'w4-l05-open-v1-1': [
    'La Profundidad del Leviatán. Lee cada equipo ea, ow y oo para defender el santuario hundido.',
  ],
  'w4-l05-vic-v1-1': [
    'La Profundidad del Leviatán está sellada. El mar se quedó quieto.',
  ],
  'w4-l05-def-v1-1': [
    'Las criaturas del rift tomaron el santuario. Reagrúpate e inténtalo de nuevo.',
  ],""")
print('S-201 patch applied')
