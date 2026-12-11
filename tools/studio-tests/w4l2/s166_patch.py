# S-166 (Claude, Dec 11): igh, oa, ow (two sounds), ou, and World 4 Level 2 The Mirror Shoals (words, runes, tiles,
# choices). Applies the change to a scratch copy of the Studio at c5ed3b8. Usage: python3 -I s166_patch.py ROOT
import os, sys, json, re
ROOT = sys.argv[1]
RR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:90])
    s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)

L = 'src/data/level1.ts'
rep(L, "'w3-l6' | 'w4-l1' | (string & {});", "'w3-l6' | 'w4-l1' | 'w4-l2' | (string & {});")
rep(L, """    ruleLine: 'At the end of a word, a and y say long a, like in day.',
  },
""", """    ruleLine: 'At the end of a word, a and y say long a, like in day.',
  },
  // S-166 (Claude, Dec 11): igh, oa, ow and ou. ow has two sounds (snow, cow); its card teaches "try the other sound".
  // The ow card's sound row follows the word's vowelSound (o_e or ow_cow); see SoundRuleModal.
  igh: {
    label: 'Vowel team igh',
    shortLabel: 'igh',
    sound: 'i_e',
    show: '/ī/',
    word: 'night',
    ruleAudioId: 'rule.igh.v1',
    ruleLine: 'When i, g and h sit together, they say long i, like in night. You do not hear the g or the h.',
  },
  oa: {
    label: 'Vowel team oa',
    shortLabel: 'oa',
    sound: 'o_e',
    show: '/ō/',
    word: 'boat',
    ruleAudioId: 'rule.oa.v1',
    ruleLine: 'When o and a sit together, they say long o, like in boat. You do not hear the a.',
  },
  ow: {
    label: 'Vowel team ow',
    shortLabel: 'ow',
    sound: 'o_e',
    show: '/ō/ or /ow/',
    word: 'snow',
    ruleAudioId: 'rule.ow.v1',
    ruleLine: 'The letters o and w can say long o, like in snow, or ow, like in cow. Try one sound. If it is not a word you know, try the other.',
  },
  ou: {
    label: 'Vowel team ou',
    shortLabel: 'ou',
    sound: 'ow_cow',
    show: '/ow/',
    word: 'out',
    ruleAudioId: 'rule.ou.v1',
    ruleLine: 'When o and u sit together, they usually say ow, like in out.',
  },
""")
rep(L, """  rewardSummary: 'Saltglass Shore sealed',
  nextLevelId: undefined,""", """  rewardSummary: 'Saltglass Shore sealed',
  nextLevelId: 'w4-l2',""")
words = open(os.path.join(RR, 'studio-code/S-166/w4l2-words.ts'), encoding='utf-8').read().rstrip('\n')
level = """

// ---------------------------------------------------------------------------
// World 4 · Level 2: The Mirror Shoals (vowel teams igh, oa, ow, ou)
// Word list by Claude (S-166). Do not change a word, rune or choice without Claude.
// Until the World sitting it borrows Saltglass Shore's map, towers, waves and health (stand-in, like S-159).
// ---------------------------------------------------------------------------
""" + words + """

export const W4_L2_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'The Mirror Shoals',
    subtitle: 'World 4 · Level 2 Opening',
    beats: [
      {
        id: 'w4-l02-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The Mirror Shoals. Read every long i, long o and ow team to hold the tide tower.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'The Mirror Shoals Sealed',
    subtitle: 'World 4 · Level 2 Victory',
    beats: [
      {
        id: 'w4-l02-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The Mirror Shoals are sealed. The tide is turning.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Shoals Fell',
    subtitle: 'World 4 · Level 2 Defeat',
    beats: [
      {
        id: 'w4-l02-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the shoals. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W4_LEVEL2: LevelConfig = {
  ...W4_LEVEL1,
  id: 'w4-l2',
  num: 2,
  name: 'The Mirror Shoals',
  headline: 'Hold the Mirror Shoals',
  description:
    'Glassy shallows at low tide, where still pools shine like mirrors. Hold the old tide tower while you read long i, long o and ow teams: igh, oa, ow and ou.',
  wordsSummary: 'vowel teams igh, oa, ow (two sounds) and ou, with the blends and digraphs you know, plus runes',
  rewardSummary: 'The Mirror Shoals sealed',
  nextLevelId: undefined,
  vowels: ['igh', 'oa', 'ow', 'ou'],
  runeRate: 0.28,
  realWords: W4_L2_REAL_WORDS,
  runes: W4_L2_RUNES,
  cutscenes: W4_L2_CUTSCENES,
};"""
anchor = "W4_LEVEL1.balance = { easy: 0.11, normal: 0.245, hard: 0.285, expert: 0.265 };"
rep(L, anchor, anchor + level)
rep(L, """  'w4-l1': W4_LEVEL1,
};""", """  'w4-l1': W4_LEVEL1,
  'w4-l2': W4_LEVEL2,
};""")
rep(L, """  'w4-l1',
];""", """  'w4-l1',
  'w4-l2',
];""")
rep(L, "    levelIds: ['w4-l1'],", "    levelIds: ['w4-l1', 'w4-l2'],")

S = 'src/lib/speech.ts'
rep(S, """  ay: { base: 52, min: 28, forbiddenSwaps: ['æ', 'ɛ', 'ɪ', 'i', 'aɪ'] },
};""", """  ay: { base: 52, min: 28, forbiddenSwaps: ['æ', 'ɛ', 'ɪ', 'i', 'aɪ'] },
  // S-166: igh wants long i (aI); oa long o (oU); ou the ow sound (aU); ow long o or ow by the word (see VOWEL_TEAM_WANT).
  igh: { base: 52, min: 28, forbiddenSwaps: ['ɪ', 'i', 'eɪ', 'æ'] },
  oa: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɔ', 'ʌ', 'aʊ', 'u'] },
  ow: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ʌ', 'u'] },
  ou: { base: 52, min: 28, forbiddenSwaps: ['oʊ', 'ɑ', 'ʌ', 'u'] },
};""")
rep(S, """  if (t.endsWith('ay')) keys.add('ay');
""", """  if (t.endsWith('ay')) keys.add('ay');
  // S-166: igh, oa, ow and ou.
  if (t.includes('igh')) keys.add('igh');
  if (t.includes('oa')) keys.add('oa');
  if (t.includes('ow')) keys.add('ow');
  if (t.includes('ou')) keys.add('ou');
""")
rep(S, """const VOWEL_TEAM_WANT: Record<string, string> = { ee: 'i', ea: 'i', ai: 'eɪ', ay: 'eɪ' };""",
"""const VOWEL_TEAM_WANT: Record<string, string> = { ee: 'i', ea: 'i', ai: 'eɪ', ay: 'eɪ', igh: 'aɪ', oa: 'oʊ', ou: 'aʊ' };
// S-166: ow has two sounds. The word's own vowelSound decides: ow_cow wants the ow sound (aU), any other ow word long o.
function owWant(vowelSound?: string): string {
  return vowelSound === 'ow_cow' ? 'aʊ' : 'oʊ';
}""")
rep(S, """    profile?: PatternVoiceProfile | null;
    spanishL1?: boolean;
  }
): {""", """    profile?: PatternVoiceProfile | null;
    spanishL1?: boolean;
    // S-166: the word's vowelSound (ow words: o_e or ow_cow).
    vowelSound?: string;
  }
): {""")
rep(S, """'long_closed', 'ee', 'ea', 'ai', 'ay'].includes(activeProfile.pattern)""",
    """'long_closed', 'ee', 'ea', 'ai', 'ay', 'igh', 'oa', 'ow', 'ou'].includes(activeProfile.pattern)""")
rep(S, """      : VOWEL_TEAM_WANT[explicitKey] || shortVowel(target) || v.p;""",
    """      : explicitKey === 'ow'
      ? owWant(opts?.vowelSound)
      : VOWEL_TEAM_WANT[explicitKey] || shortVowel(target) || v.p;""")
rep(S, """          const scored = scoreAzureWord(json, word.w, word.kind === 'rune', {
            pattern: word.pattern,
          });""", """          const scored = scoreAzureWord(json, word.w, word.kind === 'rune', {
            pattern: word.pattern,
            vowelSound: word.vowelSound,
          });""")
rep(S, """{ pattern: word.pattern, spanishL1: false }""", """{ pattern: word.pattern, spanishL1: false, vowelSound: word.vowelSound }""", count=2)

rep(S, """word: Pick<WordEntry, 'w' | 'sayAlso' | 'kind' | 'azureRef' | 'pattern'>,""",
    """word: Pick<WordEntry, 'w' | 'sayAlso' | 'kind' | 'azureRef' | 'pattern' | 'vowelSound'>,""", count=2)

A = 'src/lib/audio.ts'
rep(A, """    if (rawTile === 'se' && idx === tiles.length - 1) return 'z';
    return normalizeTileSound(rawTile);
  }
""", """    if (rawTile === 'se' && idx === tiles.length - 1) return 'z';
    return normalizeTileSound(rawTile);
  }

  // S-166: igh, oa, ow and ou. The team tile plays its sound (vowelSound: i_e, o_e or ow_cow); a final se tile says s
  // (house, mouse).
  if (pat === 'igh' || pat === 'oa' || pat === 'ow' || pat === 'ou') {
    if (targetIdx !== undefined && idx === targetIdx) {
      return vowelSound || (pat === 'igh' ? 'i_e' : pat === 'ou' ? 'ow_cow' : 'o_e');
    }
    if (rawTile === 'se' && idx === tiles.length - 1) return 's';
    return normalizeTileSound(rawTile);
  }
""")
rep(A, """      u_e_oo: 'oo',
    };""", """      u_e_oo: 'oo',
      ow_cow: 'ow',
    };""")

M = 'src/components/SoundRuleModal.tsx'
rep(M, """    pattern === 'ai' ||
    pattern === 'ay';""", """    pattern === 'ai' ||
    pattern === 'ay' ||
    pattern === 'igh' ||
    pattern === 'oa' ||
    pattern === 'ow' ||
    pattern === 'ou';""")
rep(M, """        : { letter: 'i', show: '/ī/', sound: 'i_e', word: 'kind' }
      : null;""", """        : { letter: 'i', show: '/ī/', sound: 'i_e', word: 'kind' }
      : pattern === 'ow'
      ? vowelSound === 'ow_cow'
        ? { letter: 'ow', show: '/ow/', sound: 'ow_cow', word: 'down' }
        : { letter: 'ow', show: '/ō/', sound: 'o_e', word: 'snow' }
      : null;""")

H = 'src/components/BattleHUD.tsx'
rep(H, """  ay: LOCK_STYLE_PALETTE[4],
};""", """  ay: LOCK_STYLE_PALETTE[4],
  igh: LOCK_STYLE_PALETTE[1],
  oa: LOCK_STYLE_PALETTE[2],
  ow: LOCK_STYLE_PALETTE[3],
  ou: LOCK_STYLE_PALETTE[4],
};""")

Q = 'src/components/QuickVoiceCheckModal.tsx'
rep(Q, """    swapHint: 'Say the long a and stop, so tray does not turn into trap.',
  },
};""", """    swapHint: 'Say the long a and stop, so tray does not turn into trap.',
  },
  igh: {
    label: 'Long i Team (igh)',
    soundTile: 'igh',
    anchor: 'night',
    contrast: 'nit',
    contrastPattern: 'i',
    tip: 'Say the name of the letter i. You do not hear the g or the h.',
    swapHint: 'Say the long i, so night does not turn into nit.',
  },
  oa: {
    label: 'Long o Team (oa)',
    soundTile: 'oa',
    anchor: 'coat',
    contrast: 'cot',
    contrastPattern: 'o',
    tip: 'Say the name of the letter o. Round your lips. You do not hear the a.',
    swapHint: 'Say the long o, so coat does not turn into cot.',
  },
  ow: {
    label: 'Two Sounds Team (ow)',
    soundTile: 'ow',
    anchor: 'snow',
    contrast: 'down',
    contrastPattern: 'ou',
    tip: 'ow says long o in snow and ow in down. Say the sound the word needs.',
    swapHint: 'Pick the ow sound that makes a real word: snow, down.',
  },
  ou: {
    label: 'ow Sound Team (ou)',
    soundTile: 'ou',
    anchor: 'loud',
    contrast: 'load',
    contrastPattern: 'oa',
    tip: 'Open your mouth wide, then round your lips: ow, like in out.',
    swapHint: 'Say ow, so loud does not turn into load.',
  },
};""")

P = 'src/game/sprites.ts'
rep(P, """  'w4-l1': '/src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg',
""", """  'w4-l1': '/src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg',
  // S-166: stand-in (Saltglass Shore) until the World sitting wires The Mirror Shoals painting.
  'w4-l2': '/src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg',
""")
print('patched')
