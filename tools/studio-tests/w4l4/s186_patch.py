# S-186 (Claude, Dec 12): World 4 Level 4 Barnacle Wreck words. oo with both sounds (moon, book), ew and ue (locks),
# ea saying short e (head, taught with no lock): rule cards, tile sounds, speech, voice checks, Spanish, the level
# (borrowing Siren Reef's map, towers, waves and health until the World sitting).
# Usage: python3 -I s186_patch.py STUDIO_ROOT   (reads studio-code/S-186/w4l4-words.ts from this repo)
import os, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
WORDS_TS = open(os.path.join(REPO, 'studio-code', 'S-186', 'w4l4-words.ts'), encoding='utf-8').read()

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, "| 'w4-l2' | 'w4-l3' | (string & {});", "| 'w4-l2' | 'w4-l3' | 'w4-l4' | (string & {});")
rep(L, """  kn_wr: {
    label: 'Silent k and w',
    shortLabel: 'kn wr',
    show: '/n/ and /r/',
    word: 'knot',
    ruleAudioId: 'rule.kn_wr.v1',
    ruleLine: 'In kn, the k is silent, like in knot. In wr, the w is silent, like in wrap.',
  },
""", """  kn_wr: {
    label: 'Silent k and w',
    shortLabel: 'kn wr',
    show: '/n/ and /r/',
    word: 'knot',
    ruleAudioId: 'rule.kn_wr.v1',
    ruleLine: 'In kn, the k is silent, like in knot. In wr, the w is silent, like in wrap.',
  },
  // S-186 (Claude, Dec 12): oo has two sounds (moon, book) and its card teaches "try the other sound", like ow. ew and ue
  // say oo, sometimes yoo. ea can also say short e (head; taught with no lock). The oo, ew and ue cards' sound row
  // follows the word's vowelSound (u_e_oo, oo_book or u_e); see SoundRuleModal.
  oo: {
    label: 'Vowel team oo',
    shortLabel: 'oo',
    sound: 'u_e_oo',
    show: '/oo/ or /ŏŏ/',
    word: 'moon',
    ruleAudioId: 'rule.oo.v1',
    ruleLine: 'The letters o and o can say oo, like in moon, or a short oo, like in book. Try one sound. If it is not a word you know, try the other.',
  },
  ew: {
    label: 'Vowel team ew',
    shortLabel: 'ew',
    sound: 'u_e_oo',
    show: '/oo/ or /yoo/',
    word: 'new',
    ruleAudioId: 'rule.ew.v1',
    ruleLine: 'The letters e and w say oo, like in new. Sometimes they say yoo, like in few. ew is usually at the end of a word.',
  },
  ue: {
    label: 'Vowel team ue',
    shortLabel: 'ue',
    sound: 'u_e_oo',
    show: '/oo/ or /yoo/',
    word: 'true',
    ruleAudioId: 'rule.ue.v1',
    ruleLine: 'The letters u and e say oo, like in true. Sometimes they say yoo, like in cue. ue comes at the end of a word.',
  },
  ea_short: {
    label: 'ea as in head',
    shortLabel: 'ea',
    sound: 'e',
    show: '/e/',
    word: 'head',
    ruleAudioId: 'rule.ea_short.v1',
    ruleLine: 'The letters e and a can also say short e, like in head. Try one sound. If it is not a word you know, try the other.',
  },
""")
# W4-L3 points to W4-L4.
rep(L, """  rewardSummary: 'Siren Reef sealed',
  nextLevelId: undefined,""", """  rewardSummary: 'Siren Reef sealed',
  nextLevelId: 'w4-l4',""")
CUTS = """
export const W4_L4_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'Barnacle Wreck',
    subtitle: 'World 4 · Level 4 Opening',
    beats: [
      {
        id: 'w4-l04-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Barnacle Wreck. Read every oo, ew and ue team to hold the ship\\'s bell.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'Barnacle Wreck Sealed',
    subtitle: 'World 4 · Level 4 Victory',
    beats: [
      {
        id: 'w4-l04-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Barnacle Wreck is sealed. The old bell rings clear.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Wreck Fell',
    subtitle: 'World 4 · Level 4 Defeat',
    beats: [
      {
        id: 'w4-l04-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the wreck. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W4_LEVEL4: LevelConfig = {
  ...W4_LEVEL3,
  id: 'w4-l4',
  num: 4,
  name: 'Barnacle Wreck',
  headline: 'Hold Barnacle Wreck',
  description:
    'A rocky cove at low tide, where a great ship lies wrecked on the sand. Hold the ship\\'s old bell while you read the vowel teams oo, ew and ue.',
  wordsSummary: 'vowel teams oo (two sounds), ew and ue, and ea as in head, with the blends and digraphs you know, plus runes',
  rewardSummary: 'Barnacle Wreck sealed',
  nextLevelId: undefined,
  vowels: ['oo', 'ew', 'ue'],
  runeRate: 0.32,
  realWords: W4_L4_REAL_WORDS,
  runes: W4_L4_RUNES,
  cutscenes: W4_L4_CUTSCENES,
};
"""
rep(L, """W4_LEVEL3.balance = { easy: 0.24, normal: 0.32, hard: 0.285, expert: 0.285 };
""", """W4_LEVEL3.balance = { easy: 0.24, normal: 0.32, hard: 0.285, expert: 0.285 };

// ---------------------------------------------------------------------------
// World 4 · Level 4: Barnacle Wreck (vowel teams oo with two sounds, ew, ue; ea as in head taught with no lock)
// Word list by Claude (S-186). Do not change a word, rune or choice without Claude.
// Until the World sitting it borrows Siren Reef's map, towers, waves and health (stand-in, like S-175).
// ---------------------------------------------------------------------------
""" + WORDS_TS + CUTS)
rep(L, """  'w4-l3': W4_LEVEL3,
};""", """  'w4-l3': W4_LEVEL3,
  'w4-l4': W4_LEVEL4,
};""")
rep(L, """  'w4-l3',
];""", """  'w4-l3',
  'w4-l4',
];""")
rep(L, "levelIds: ['w4-l1', 'w4-l2', 'w4-l3'],", "levelIds: ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4'],")

# Rule card: the team patterns use their own card; the sound row follows the word's sound.
S = 'src/components/SoundRuleModal.tsx'
rep(S, """    pattern === 'au' ||
    pattern === 'kn_wr';""", """    pattern === 'au' ||
    pattern === 'kn_wr' ||
    pattern === 'oo' ||
    pattern === 'ew' ||
    pattern === 'ue' ||
    pattern === 'ea_short';""")
rep(S, """        : { letter: 'kn', show: '/n/', sound: 'n', word: 'knot' }
      : null;""", """        : { letter: 'kn', show: '/n/', sound: 'n', word: 'knot' }
      : pattern === 'oo'
      ? vowelSound === 'oo_book'
        ? { letter: 'oo', show: '/ŏŏ/', sound: 'oo_book', word: 'book' }
        : { letter: 'oo', show: '/oo/', sound: 'u_e_oo', word: 'moon' }
      : pattern === 'ew' || pattern === 'ue'
      ? vowelSound === 'u_e'
        ? { letter: String(pattern), show: '/yoo/', sound: 'u_e', word: pattern === 'ew' ? 'few' : 'cue' }
        : { letter: String(pattern), show: '/oo/', sound: 'u_e_oo', word: pattern === 'ew' ? 'new' : 'true' }
      : null;""")

A = 'src/lib/audio.ts'
rep(A, """  // 4. long_closed: target vowel tile plays vowelSound (i_e or o_e).""", """  // S-186: oo, ew and ue play the word's own sound (vowelSound: u_e_oo moon, oo_book book, u_e yoo). A kn tile says n
  // (knew), a final s says z (news), a final ve says v (groove). ea as in head: the ea tile says short e.
  if (pat === 'oo' || pat === 'ew' || pat === 'ue') {
    if (targetIdx !== undefined && idx === targetIdx) return vowelSound || 'u_e_oo';
    if (rawTile === 'kn') return 'n';
    if (rawTile === 's' && idx === tiles.length - 1 && pat === 'ew') return 'z';
    if (rawTile === 've' && idx === tiles.length - 1) return 'v';
    return normalizeTileSound(rawTile);
  }
  if (pat === 'ea_short') {
    if (targetIdx !== undefined && idx === targetIdx) return vowelSound || 'e';
    return normalizeTileSound(rawTile);
  }

  // 4. long_closed: target vowel tile plays vowelSound (i_e or o_e).""")
rep(A, """      u_e_oo: 'oo',
      ow_cow: 'ow',""", """      u_e_oo: 'oo',
      ow_cow: 'ow',
      oo_book: 'oo',""")
rep(A, """      const key =
        rawKey === 'll' ? 'l' : rawKey === 'ss' ? 's' : rawKey === 'ff' ? 'f' : rawKey === 'zz' ? 'z' : rawKey;""", """      // S-186: the oo, ew and ue Voice Check buttons play the moon sound.
      const key =
        rawKey === 'll' ? 'l' : rawKey === 'ss' ? 's' : rawKey === 'ff' ? 'f' : rawKey === 'zz' ? 'z'
        : rawKey === 'oo' || rawKey === 'ew' || rawKey === 'ue' ? 'u_e_oo' : rawKey;""")

SP = 'src/lib/speech.ts'
rep(SP, """  au: { base: 52, min: 28, forbiddenSwaps: ['oʊ', 'aʊ', 'eɪ', 'æ'] },
};""", """  au: { base: 52, min: 28, forbiddenSwaps: ['oʊ', 'aʊ', 'eɪ', 'æ'] },
  // S-186: oo wants either oo sound (moon or book), never long o or short o; ew and ue want oo or yoo; ea as in head
  // wants short e, never long e.
  oo: { base: 52, min: 28, forbiddenSwaps: ['oʊ', 'ɑ', 'ʌ', 'aʊ'] },
  ew: { base: 52, min: 28, forbiddenSwaps: ['oʊ', 'aʊ', 'i', 'ɛ'] },
  ue: { base: 52, min: 28, forbiddenSwaps: ['oʊ', 'ʌ', 'i', 'ɛ'] },
  ea_short: { base: 52, min: 28, forbiddenSwaps: ['i', 'eɪ', 'æ', 'ɪ'] },
};""")
rep(SP, """  if (t.includes('ea')) keys.add('ea');""", """  if (t.includes('ea') && explicit !== 'ea_short') keys.add('ea');""")
rep(SP, """  if (/^(kn|wr)/.test(t)) keys.add('kn_wr');
  if (/[aeiou]st$/.test(t)) keys.add('st_end');
  const vceMatch = /^[bcdfghjklmnpqrstvwxyz]*([aeiou])[bcdfghjklmnpqstvxz]e$/.exec(t);
  if (vceMatch && vceMatch[1]) {
    keys.add(`${vceMatch[1]}_e`);
  } else {""", """  if (/^(kn|wr)/.test(t)) keys.add('kn_wr');
  // S-186: oo, ew, ue. Words of these patterns and of ea as in head get no single-vowel key (new is not short e).
  if (t.includes('oo')) keys.add('oo');
  if (t.includes('ew')) keys.add('ew');
  if (t.endsWith('ue')) keys.add('ue');
  if (/[aeiou]st$/.test(t)) keys.add('st_end');
  const vceMatch = /^[bcdfghjklmnpqrstvwxyz]*([aeiou])[bcdfghjklmnpqstvxz]e$/.exec(t);
  if (['oo', 'ew', 'ue', 'ea_short'].includes(explicit)) {
    // no single-vowel key
  } else if (vceMatch && vceMatch[1]) {
    keys.add(`${vceMatch[1]}_e`);
  } else {""")
rep(SP, """const VOWEL_TEAM_WANT: Record<string, string> = { ee: 'i', ea: 'i', ai: 'eɪ', ay: 'eɪ', igh: 'aɪ', oa: 'oʊ', ou: 'aʊ', oi: 'ɔɪ', oy: 'ɔɪ', aw: 'ɔ', au: 'ɔ' };""",
"""const VOWEL_TEAM_WANT: Record<string, string> = { ee: 'i', ea: 'i', ai: 'eɪ', ay: 'eɪ', igh: 'aɪ', oa: 'oʊ', ou: 'aʊ', oi: 'ɔɪ', oy: 'ɔɪ', aw: 'ɔ', au: 'ɔ', ew: 'u', ue: 'u', ea_short: 'ɛ' };
// S-186: oo has two sounds. The word's vowelSound names the one it wants (oo_book: the book sound, else the moon sound),
// and either sound passes, because many students say roof and room with the book sound and Spanish has no book sound.
function ooWant(vowelSound?: string): string {
  return vowelSound === 'oo_book' ? 'ʊ' : 'u';
}""")
rep(SP, """    activeProfile && ['a', 'e', 'i', 'o', 'u', 'a_e', 'i_e', 'o_e', 'u_e', 'e_e', 'long_closed', 'ee', 'ea', 'ai', 'ay', 'igh', 'oa', 'ow', 'ou', 'oi', 'oy', 'aw', 'au'].includes(activeProfile.pattern)""",
"""    activeProfile && ['a', 'e', 'i', 'o', 'u', 'a_e', 'i_e', 'o_e', 'u_e', 'e_e', 'long_closed', 'ee', 'ea', 'ai', 'ay', 'igh', 'oa', 'ow', 'ou', 'oi', 'oy', 'aw', 'au', 'oo', 'ew', 'ue', 'ea_short'].includes(activeProfile.pattern)""")
rep(SP, """      : explicitKey === 'kn_wr'
      ? knWrWant(target, opts?.vowelSound) || v.p""", """      : explicitKey === 'kn_wr'
      ? knWrWant(target, opts?.vowelSound) || v.p
      : explicitKey === 'oo'
      ? ooWant(opts?.vowelSound)""")
rep(SP, """  let ok = (SAME[want] || [want]).slice();
""", """  let ok = (SAME[want] || [want]).slice();
  if (explicitKey === 'oo') ok = ['u', 'ʊ'];
""")

Q = 'src/components/QuickVoiceCheckModal.tsx'
rep(Q, """    swapHint: 'Keep your mouth still, so haul does not turn into howl.',
  },
};""", """    swapHint: 'Keep your mouth still, so haul does not turn into howl.',
  },
  // S-186: oo, ew, ue, and ea as in head.
  oo: {
    label: 'Two Sounds Team (oo)',
    soundTile: 'oo',
    anchor: 'boot',
    contrast: 'boat',
    contrastPattern: 'oa',
    tip: 'oo says oo in moon and a short oo in book. Round your lips. Do not say long o.',
    swapHint: 'Keep your lips small and round, so boot does not turn into boat.',
  },
  ew: {
    label: 'oo Sound Team (ew)',
    soundTile: 'ew',
    anchor: 'grew',
    contrast: 'grow',
    contrastPattern: 'oa',
    tip: 'Round your lips small and tight: oo, like in new.',
    swapHint: 'Keep your lips tight, so grew does not turn into grow.',
  },
  ue: {
    label: 'oo Sound Team (ue)',
    soundTile: 'ue',
    anchor: 'blue',
    contrast: 'blow',
    contrastPattern: 'oa',
    tip: 'Round your lips small and tight: oo, like in true.',
    swapHint: 'Keep your lips tight, so blue does not turn into blow.',
  },
  ea_short: {
    label: 'Short e (ea)',
    soundTile: 'e',
    anchor: 'head',
    contrast: 'heed',
    contrastPattern: 'ee',
    tip: 'Here ea says short e. Open your mouth a little: e, like in head.',
    swapHint: 'Say the short e, so head does not turn into heed.',
  },
};""")

B = 'src/components/BattleHUD.tsx'
rep(B, """  au: LOCK_STYLE_PALETTE[4],
};""", """  au: LOCK_STYLE_PALETTE[4],
  oo: LOCK_STYLE_PALETTE[1],
  ew: LOCK_STYLE_PALETTE[2],
  ue: LOCK_STYLE_PALETTE[3],
};""")

SPR = 'src/game/sprites.ts'
rep(SPR, """  'w4-l2': '/src/assets/images/map_w4_l2_mirror_shoals_1796956548755.jpg',
""", """  'w4-l2': '/src/assets/images/map_w4_l2_mirror_shoals_1796956548755.jpg',
  'w4-l4': '', // S-186: set just below this list
""")
rep(SPR, """export const SPRITE_URLS: Record<SpriteKey, string> = {""", """// S-186: stand-in until the World sitting wires the Barnacle Wreck painting: the level card shows Siren Reef's map,
// whichever painting that is (S-185 may repaint it).
MAP_URLS['w4-l4'] = MAP_URLS['w4-l3'];

export const SPRITE_URLS: Record<SpriteKey, string> = {""")

E = 'src/data/ellSpanish.ts'
rep(E, """    bridgeEs: 'Es como la "h" en español, que se escribe pero no suena: "hola", "knot".',
  },""", """    bridgeEs: 'Es como la "h" en español, que se escribe pero no suena: "hola", "knot".',
  },
  // S-186 (Claude, Dec 12): oo, ew, ue, and ea as in head. New lines for the Spanish teacher review.
  oo: {
    labelEs: 'Equipo de vocales "oo"',
    tipEs: 'Las letras "oo" pueden sonar "u" larga, como en "moon", o una "u" corta, como en "book". Prueba un sonido. Si no es una palabra que conoces, prueba el otro.',
    bridgeEs: 'La "u" de "luna" ya la tienes: "moon" suena "mun". La "u" corta de "book" no existe en español; decir "buk" está bien.',
  },
  ew: {
    labelEs: 'Equipo de vocales "ew"',
    tipEs: 'Las letras "ew" suenan "u", como en "new". A veces suenan "iu", como en "few". "ew" casi siempre va al final de la palabra.',
    bridgeEs: 'Es la "u" del español, como en "luna": "new" suena "nu". No digas "eu".',
  },
  ue: {
    labelEs: 'Equipo de vocales "ue"',
    tipEs: 'Las letras "ue" suenan "u", como en "true". A veces suenan "iu", como en "cue". "ue" va al final de la palabra.',
    bridgeEs: 'Cuidado: en español "ue" suena como en "fuego", pero en inglés suena solo "u": "blue" suena "blu".',
  },
  ea_short: {
    labelEs: '"ea" con sonido de "e" corta',
    tipEs: 'Las letras "ea" también pueden sonar como una "e" corta, como en "head". Prueba un sonido. Si no es una palabra que conoces, prueba el otro.',
    bridgeEs: 'Es parecido a la "e" de "mesa": "head" suena "jed", no "jid".',
  },""")
GL = """  // S-186: World 4 Level 4, Barnacle Wreck (Claude, Dec 12).
  food: { es: 'comida', enDef: 'Things you eat.' },
  room: { es: 'cuarto o espacio', enDef: 'A space inside a building, or open space.' },
  soon: { es: 'pronto', enDef: 'In a short time.' },
  cool: { es: 'fresco', enDef: 'A little cold.' },
  moon: { es: 'luna', enDef: 'The big round light in the night sky.' },
  proof: { es: 'prueba', enDef: 'Facts that show something is true.' },
  pool: { es: 'piscina o charco', enDef: 'A small area of water.' },
  tool: { es: 'herramienta', enDef: 'Something you hold to do a job, like a hammer.' },
  roof: { es: 'techo', enDef: 'The top cover of a building.' },
  tooth: { es: 'diente', enDef: 'One of the hard white parts in your mouth.' },
  spoon: { es: 'cuchara', enDef: 'A tool for eating soup.' },
  scoop: { es: 'cucharón o recoger', enDef: 'To pick up with a cupped tool or hand.' },
  boot: { es: 'bota', enDef: 'A strong shoe that covers the ankle.' },
  bloom: { es: 'florecer', enDef: 'To open up into a flower.' },
  booth: { es: 'cabina o puesto', enDef: 'A small closed-in space or stand.' },
  smooth: { es: 'liso o suave', enDef: 'Flat and even, with no bumps.' },
  groove: { es: 'ranura o ritmo', enDef: 'A long narrow cut in a surface, or a steady beat.' },
  good: { es: 'bueno', enDef: 'Done well, or nice.' },
  look: { es: 'mirar', enDef: 'To use your eyes to see.' },
  took: { es: 'tomó o llevó', enDef: 'Grabbed or carried (past of take).' },
  book: { es: 'libro', enDef: 'Pages with words, bound together.' },
  foot: { es: 'pie', enDef: 'The part of your leg you stand on.' },
  wood: { es: 'madera', enDef: 'The hard part of a tree.' },
  cook: { es: 'cocinar o cocinero', enDef: 'To make food hot to eat, or a person who does it.' },
  stood: { es: 'se paró o estuvo de pie', enDef: 'Was up on your feet (past of stand).' },
  hood: { es: 'capucha', enDef: 'A cover for your head on a jacket.' },
  wool: { es: 'lana', enDef: 'Soft hair from sheep, made into cloth.' },
  shook: { es: 'sacudió o tembló', enDef: 'Moved fast back and forth (past of shake).' },
  new: { es: 'nuevo', enDef: 'Not old; just made or found.' },
  few: { es: 'pocos', enDef: 'Not many.' },
  news: { es: 'noticias', enDef: 'Facts about things that just happened.' },
  knew: { es: 'sabía o conocía', enDef: 'Had it in your mind (past of know).' },
  crew: { es: 'tripulación o equipo', enDef: 'A team that works on a ship.' },
  grew: { es: 'creció', enDef: 'Got bigger (past of grow).' },
  drew: { es: 'dibujó', enDef: 'Made a picture (past of draw).' },
  threw: { es: 'lanzó o tiró', enDef: 'Sent something through the air (past of throw).' },
  flew: { es: 'voló', enDef: 'Moved through the air (past of fly).' },
  blew: { es: 'sopló', enDef: 'Pushed air out (past of blow).' },
  chew: { es: 'masticar', enDef: 'To bite food again and again.' },
  stew: { es: 'guiso o estofado', enDef: 'A thick soup of meat and vegetables.' },
  dew: { es: 'rocío', enDef: 'Small drops of water on grass in the morning.' },
  true: { es: 'verdadero o cierto', enDef: 'Real; not made up.' },
  due: { es: 'para entregar o pendiente', enDef: 'Expected at a set time.' },
  blue: { es: 'azul', enDef: 'The color of a clear sky.' },
  clue: { es: 'pista', enDef: 'A fact that helps you solve something.' },
  glue: { es: 'pegamento', enDef: 'Sticky stuff that holds things together.' },
  cue: { es: 'señal', enDef: 'A sign that it is time to act.' },
  hue: { es: 'tono o matiz', enDef: 'A color or shade.' },
  head: { es: 'cabeza', enDef: 'The top part of your body.' },
  bread: { es: 'pan', enDef: 'A baked food made from flour.' },
  spread: { es: 'esparcir o untar', enDef: 'To open out, or to cover thinly.' },
  thread: { es: 'hilo', enDef: 'A thin string used to sew.' },
  breath: { es: 'aliento', enDef: 'The air you take in and let out.' },
  health: { es: 'salud', enDef: 'How well your body is.' },
  wealth: { es: 'riqueza', enDef: 'A lot of money or things of value.' },
  sweat: { es: 'sudor o sudar', enDef: 'Water that comes out of your skin when you are hot.' },
  meant: { es: 'quiso decir', enDef: 'Had in mind (past of mean).' },
  threat: { es: 'amenaza', enDef: 'Something that could cause harm.' },
  deaf: { es: 'sordo', enDef: 'Not able to hear.' },
  dread: { es: 'miedo o temor', enDef: 'A strong fear of what will come.' },
"""
rep(E, """  kneel: { es: 'arrodillarse', enDef: 'To rest on your knees.' },
""", """  kneel: { es: 'arrodillarse', enDef: 'To rest on your knees.' },
""" + GL)
rep(E, """  'w4-l03-def-v1-1': [
    'Las criaturas del rift tomaron el arrecife. Reagrúpate e inténtalo de nuevo.',
  ],""", """  'w4-l03-def-v1-1': [
    'Las criaturas del rift tomaron el arrecife. Reagrúpate e inténtalo de nuevo.',
  ],
  'w4-l04-open-v1-1': [
    'El Barco de Percebes. Lee cada equipo oo, ew y ue para defender la campana del barco.',
  ],
  'w4-l04-vic-v1-1': [
    'El Barco de Percebes está sellado. La vieja campana suena clara.',
  ],
  'w4-l04-def-v1-1': [
    'Las criaturas del rift tomaron el barco. Reagrúpate e inténtalo de nuevo.',
  ],""")
print('S-186 patch applied')
