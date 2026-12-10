# S-159 (stage 2, Dec 10): teach the game the vowel teams ee, ea, ai, ay and add World 4 Level 1 (Saltglass Shore)
# with its word list. The level borrows The Silver Crown's map, waves and health until S-161 to S-164.
# Usage: python3 -I p159.py STUDIO_ROOT   (applied to a scratch copy of Studio e11ea87; never the Studio repo)
import json, os, sys

R = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))


def edit(rel, pairs):
    p = os.path.join(R, rel)
    t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (rel, a[:90], t.count(a))
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)


# ---------------------------------------------------------------- level1.ts
words_ts = open(os.path.join(REPO, 'studio-code', 'S-159', 'w4l1-words.ts'), encoding='utf-8').read()

RULES = """  long_closed: {
    label: 'Long vowel, no silent e',
    shortLabel: 'i o',
    show: '/ī/ /ō/',
    word: 'kind',
    ruleAudioId: 'rule.longclosed.v1',
    ruleLine: 'Before ld, nd, st and lt, the vowels i and o often say their names, like in kind and old.',
  },
"""
TEAMS = """  // S-159 (Claude, Dec 10): vowel teams. sound is the long vowel clip the team plays (the same clip as silent e).
  ee: {
    label: 'Vowel team ee',
    shortLabel: 'ee',
    sound: 'e_e',
    show: '/ē/',
    word: 'tree',
    ruleAudioId: 'rule.ee.v1',
    ruleLine: 'Two e letters together say long e, the name of the letter e, like in tree.',
  },
  ea: {
    label: 'Vowel team ea',
    shortLabel: 'ea',
    sound: 'e_e',
    show: '/ē/',
    word: 'sea',
    ruleAudioId: 'rule.ea.v1',
    ruleLine: 'When e and a sit together, they usually say long e, like in sea. You do not hear the a.',
  },
  ai: {
    label: 'Vowel team ai',
    shortLabel: 'ai',
    sound: 'a_e',
    show: '/ā/',
    word: 'rain',
    ruleAudioId: 'rule.ai.v1',
    ruleLine: 'When a and i sit together, they say long a, like in rain. You do not hear the i.',
  },
  ay: {
    label: 'Vowel team ay',
    shortLabel: 'ay',
    sound: 'a_e',
    show: '/ā/',
    word: 'day',
    ruleAudioId: 'rule.ay.v1',
    ruleLine: 'At the end of a word, a and y say long a, like in day.',
  },
"""

l6 = open(os.path.join(R, 'src/data/level1.ts'), encoding='utf-8').read()
i = l6.index('export const W3_L6_CUTSCENES')
j = l6.index('\n};\n', i) + 4
cut = l6[i:j]
cut = cut.replace('W3_L6_CUTSCENES', 'W4_L1_CUTSCENES')
for a, b in [("'Stormspire Keep Sealed'", "'Saltglass Shore Sealed'"), ("'Stormspire Keep'", "'Saltglass Shore'"),
             ("World 3 · Level 6", "World 4 · Level 1"), ('w3-l06-', 'w4-l01-')]:
    assert a in cut, a
    cut = cut.replace(a, b)
caps = {
    'open': 'Saltglass Shore. Read every long e and long a team to hold the lighthouse.',
    'vic': 'Saltglass Shore is sealed. The Drowned Coast is waiting.',
    'def': 'Rift creatures took the shore. Regroup and try again.',
}
import re
blocks = re.findall(r"captions: \[\n\s+'[^\n]*',\n\s+\]", cut)
assert len(blocks) == 3, len(blocks)
for blk, key in zip(blocks, ['open', 'vic', 'def']):
    line = re.search(r"\n(\s+)'", blk)
    cut = cut.replace(blk, "captions: [\n" + line.group(1) + "'" + caps[key] + "',\n" + line.group(1)[:-2] + "]", 1)

LEVEL = """
// ---------------------------------------------------------------------------
// World 4 · Level 1: Saltglass Shore (vowel teams ee, ea, ai, ay)
// Word list by Claude (S-159). Do not change a word, rune or choice without Claude.
// Until S-161 to S-164 it borrows The Silver Crown's map, waves and health (stand-in, like S-120).
// ---------------------------------------------------------------------------
""" + words_ts.replace('// S-159: World 4 Level 1, Saltglass Shore. Long e and long a vowel teams (ee, ea, ai, ay). Claude, Dec 10.\n', '') + "\n" + cut + """
export const W4_LEVEL1: LevelConfig = {
  ...W3_LEVEL5,
  id: 'w4-l1',
  num: 1,
  worldId: 'w4',
  worldName: 'World 4: The Drowned Coast',
  name: 'Saltglass Shore',
  headline: 'Hold Saltglass Shore',
  description:
    'Two rifts tear open over a pale shore of salt flats and tide pools. Hold the old lighthouse while you read long e and long a vowel teams: ee, ea, ai and ay.',
  wordsSummary: 'long e and long a vowel teams (ee, ea, ai, ay) with the blends and digraphs you know, plus runes',
  rewardSummary: 'Saltglass Shore sealed',
  nextLevelId: undefined,
  vowels: ['ee', 'ea', 'ai', 'ay'],
  runeRate: 0.25,
  defenders: [...W3_LEVEL6.defenders],
  lockedSpecs: { ...W3_LEVEL6.lockedSpecs },
  realWords: W4_L1_REAL_WORDS,
  runes: W4_L1_RUNES,
  cutscenes: W4_L1_CUTSCENES,
};
"""

edit('src/data/level1.ts', [
    ("export type WorldId = 'training' | 'w1' | 'w2' | 'w3';", "export type WorldId = 'training' | 'w1' | 'w2' | 'w3' | 'w4';"),
    ("| 'w3-l5' | 'w3-l6' | (string & {});", "| 'w3-l5' | 'w3-l6' | 'w4-l1' | (string & {});"),
    (RULES, RULES + TEAMS),
    ("  rewardSummary: 'Stormspire Keep sealed',\n  nextLevelId: undefined,",
     "  rewardSummary: 'Stormspire Keep sealed',\n  nextLevelId: 'w4-l1',"),
    ("W3_LEVEL6.balance = { easy: 0.156, normal: 0.30, hard: 0.247, expert: 0.22 };\n",
     "W3_LEVEL6.balance = { easy: 0.156, normal: 0.30, hard: 0.247, expert: 0.22 };\n" + LEVEL),
    ("  'w3-l6': W3_LEVEL6,\n};", "  'w3-l6': W3_LEVEL6,\n  'w4-l1': W4_LEVEL1,\n};"),
    ("  'w3-l6',\n];", "  'w3-l6',\n  'w4-l1',\n];"),
    ("""    levelIds: ['w3-l1', 'w3-l2', 'w3-l3', 'w3-l4', 'w3-l5', 'w3-l6'],
  },
};""", """    levelIds: ['w3-l1', 'w3-l2', 'w3-l3', 'w3-l4', 'w3-l5', 'w3-l6'],
  },
  w4: {
    id: 'w4',
    num: 4,
    name: 'World 4: The Drowned Coast',
    subtitle: 'Vowel Teams (ee, ea, ai, ay and more) · Two Rifts',
    levelIds: ['w4-l1'],
  },
};"""),
    ("export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3'];", "export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4'];"),
])

# ---------------------------------------------------------------- sprites.ts (stand-in map until S-162)
edit('src/game/sprites.ts', [
    ("  'w3-l6': '/src/assets/images/map_w3_l6_stormspire_keep_1796879487496.jpg',\n",
     "  'w3-l6': '/src/assets/images/map_w3_l6_stormspire_keep_1796879487496.jpg',\n"
     "  // S-159: stand-in (The Silver Crown) until S-162 wires the Saltglass Shore painting.\n"
     "  'w4-l1': '/src/assets/images/map_w3_l5_silver_crown_1796817551972.jpg',\n"),
])

# ---------------------------------------------------------------- speech.ts
edit('src/lib/speech.ts', [
    ("  tw: { base: 42, min: 26, forbiddenSwaps: [] },\n};",
     "  tw: { base: 42, min: 26, forbiddenSwaps: [] },\n"
     "  // S-159: vowel teams. ee and ea want long e (i); ai and ay want long a (eI).\n"
     "  ee: { base: 52, min: 28, forbiddenSwaps: ['ɪ', 'ɛ', 'eɪ', 'æ', 'aɪ'] },\n"
     "  ea: { base: 52, min: 28, forbiddenSwaps: ['ɪ', 'ɛ', 'eɪ', 'æ', 'aɪ'] },\n"
     "  ai: { base: 52, min: 28, forbiddenSwaps: ['æ', 'ɛ', 'ɪ', 'i', 'aɪ'] },\n"
     "  ay: { base: 52, min: 28, forbiddenSwaps: ['æ', 'ɛ', 'ɪ', 'i', 'aɪ'] },\n};"),
    ("  if (t.endsWith('sk')) keys.add('sk_end');\n",
     "  if (t.endsWith('sk')) keys.add('sk_end');\n"
     "  // S-159: vowel teams (only words with no other vowel team; ea is long e here, ay only at the end).\n"
     "  if (t.includes('ee')) keys.add('ee');\n"
     "  if (t.includes('ea')) keys.add('ea');\n"
     "  if (t.includes('ai')) keys.add('ai');\n"
     "  if (t.endsWith('ay')) keys.add('ay');\n"),
    ("const LONG_VCE: Record<string, string> = { a: 'eɪ', e: 'i', i: 'aɪ', o: 'oʊ', u: 'u' };\n",
     "const LONG_VCE: Record<string, string> = { a: 'eɪ', e: 'i', i: 'aɪ', o: 'oʊ', u: 'u' };\n"
     "// S-159: the vowel a vowel team word wants. Set only by the word's own pattern (ee, ea, ai, ay).\n"
     "const VOWEL_TEAM_WANT: Record<string, string> = { ee: 'i', ea: 'i', ai: 'eɪ', ay: 'eɪ' };\n"),
    ("activeProfile && ['a', 'e', 'i', 'o', 'u', 'a_e', 'i_e', 'o_e', 'u_e', 'e_e', 'long_closed'].includes(activeProfile.pattern)",
     "activeProfile && ['a', 'e', 'i', 'o', 'u', 'a_e', 'i_e', 'o_e', 'u_e', 'e_e', 'long_closed', 'ee', 'ea', 'ai', 'ay'].includes(activeProfile.pattern)"),
    ("  const want = explicitKey === 'long_closed' ? (/[aeiou]/.exec(String(target).toLowerCase())?.[0] === 'i' ? 'aɪ' : 'oʊ') : shortVowel(target) || v.p;",
     "  const want =\n"
     "    explicitKey === 'long_closed'\n"
     "      ? (/[aeiou]/.exec(String(target).toLowerCase())?.[0] === 'i' ? 'aɪ' : 'oʊ')\n"
     "      : VOWEL_TEAM_WANT[explicitKey] || shortVowel(target) || v.p;"),
])

# ---------------------------------------------------------------- audio.ts (team tile plays the long vowel clip)
edit('src/lib/audio.ts', [
    ("  // 4. long_closed: target vowel tile plays vowelSound (i_e or o_e).\n",
     "  // S-159: vowel teams (ee, ea, ai, ay). The team tile plays the long vowel (vowelSound, e_e or a_e); a final se\n"
     "  // tile says z (please).\n"
     "  if (pat === 'ee' || pat === 'ea' || pat === 'ai' || pat === 'ay') {\n"
     "    if (targetIdx !== undefined && idx === targetIdx) {\n"
     "      return vowelSound || (pat === 'ee' || pat === 'ea' ? 'e_e' : 'a_e');\n"
     "    }\n"
     "    if (rawTile === 'se' && idx === tiles.length - 1) return 'z';\n"
     "    return normalizeTileSound(rawTile);\n"
     "  }\n\n"
     "  // 4. long_closed: target vowel tile plays vowelSound (i_e or o_e).\n"),
])

# ---------------------------------------------------------------- BattleHUD lock colors
edit('src/components/BattleHUD.tsx', [
    ("  long_closed: LOCK_STYLE_PALETTE[2],\n};",
     "  long_closed: LOCK_STYLE_PALETTE[2],\n  ee: LOCK_STYLE_PALETTE[0],\n  ea: LOCK_STYLE_PALETTE[1],\n"
     "  ai: LOCK_STYLE_PALETTE[3],\n  ay: LOCK_STYLE_PALETTE[4],\n};"),
])

# ---------------------------------------------------------------- SoundRuleModal: a team card shows the team
edit('src/components/SoundRuleModal.tsx', [
    ("  const useOwnPattern = pattern === 'soft_c' || pattern === 'soft_g' || pattern === 'long_closed';",
     "  const useOwnPattern =\n"
     "    pattern === 'soft_c' ||\n"
     "    pattern === 'soft_g' ||\n"
     "    pattern === 'long_closed' ||\n"
     "    pattern === 'ee' ||\n"
     "    pattern === 'ea' ||\n"
     "    pattern === 'ai' ||\n"
     "    pattern === 'ay';"),
])

# ---------------------------------------------------------------- QuickVoiceCheckModal
edit('src/components/QuickVoiceCheckModal.tsx', [
    ("    swapHint: 'Say the name of the vowel and finish the d, so kind does not turn into kin.',\n  },\n};",
     "    swapHint: 'Say the name of the vowel and finish the d, so kind does not turn into kin.',\n  },\n"
     "  ee: {\n    label: 'Long e Team (ee)',\n    soundTile: 'ee',\n    anchor: 'sleep',\n    contrast: 'slip',\n"
     "    contrastPattern: 'i',\n    tip: 'Say the name of the letter e. Smile a little and hold it: eee.',\n"
     "    swapHint: 'Stretch the long e, so sleep does not turn into slip.',\n  },\n"
     "  ea: {\n    label: 'Long e Team (ea)',\n    soundTile: 'ea',\n    anchor: 'heat',\n    contrast: 'hit',\n"
     "    contrastPattern: 'i',\n    tip: 'Say the name of the letter e. You do not hear the a.',\n"
     "    swapHint: 'Stretch the long e, so heat does not turn into hit.',\n  },\n"
     "  ai: {\n    label: 'Long a Team (ai)',\n    soundTile: 'ai',\n    anchor: 'pain',\n    contrast: 'pan',\n"
     "    contrastPattern: 'a',\n    tip: 'Say the name of the letter a. You do not hear the i.',\n"
     "    swapHint: 'Say the long a, so pain does not turn into pan.',\n  },\n"
     "  ay: {\n    label: 'Long a Team (ay)',\n    soundTile: 'ay',\n    anchor: 'tray',\n    contrast: 'trap',\n"
     "    contrastPattern: 'a',\n    tip: 'Say the name of the letter a at the end of the word.',\n"
     "    swapHint: 'Say the long a and stop, so tray does not turn into trap.',\n  },\n};"),
])

# ---------------------------------------------------------------- ellSpanish.ts
gl = json.load(open(os.path.join(HERE, 'w4l1_glosses.json'), encoding='utf-8'))
gl_lines = '\n'.join(
    "  %s: { es: %s, enDef: %s%s }," % (w, "'" + g['es'].replace("'", "\\'") + "'", "'" + g['en'].replace("'", "\\'") + "'",
                                       ', cognate: true' if g.get('c') else '')
    for w, g in gl.items())
edit('src/data/ellSpanish.ts', [
    ("""  long_closed: {
    labelEs: 'Vocal larga sin "e" final',""", """  // S-159 (Claude, Dec 10): vowel teams. New lines for the Spanish teacher review.
  ee: {
    labelEs: 'Equipo de vocales "ee"',
    tipEs: 'Dos letras "e" juntas suenan como una "i" larga del español: "ii".',
    bridgeEs: 'Es la "i" de "sí", pero más larga. Cuidado: "sheep" (ee) y "ship" (i corta) no suenan igual.',
  },
  ea: {
    labelEs: 'Equipo de vocales "ea"',
    tipEs: 'Las letras "ea" juntas casi siempre suenan como una "i" larga del español. No se oye la "a".',
    bridgeEs: 'En español "ea" tiene dos sonidos, como en "marea". En inglés es un solo sonido: "sea" suena "sii".',
  },
  ai: {
    labelEs: 'Equipo de vocales "ai"',
    tipEs: 'Las letras "ai" juntas suenan "ei", el nombre de la letra "a" en inglés. No se oye la "i".',
    bridgeEs: 'En español "ai" suena como en "aire". En inglés suena "ei", como en "rain" y "train".',
  },
  ay: {
    labelEs: 'Equipo de vocales "ay"',
    tipEs: 'Las letras "ay" al final de una palabra suenan "ei", el nombre de la letra "a" en inglés.',
    bridgeEs: 'En español "ay" suena como en "hay". En inglés suena "ei", como en "day" y "play".',
  },
  long_closed: {
    labelEs: 'Vocal larga sin "e" final',"""),
    ("  stove: { es: 'estufa', enDef: 'A kitchen machine with burners that heats pots and pans.' },\n};",
     "  stove: { es: 'estufa', enDef: 'A kitchen machine with burners that heats pots and pans.' },\n"
     "  // S-159: World 4 Level 1, Saltglass Shore (Claude, Dec 10).\n" + gl_lines + "\n};"),
    ("""  'w3-l06-def-v1-1': [
    'Las criaturas del rift asaltaron la fortaleza. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w3-l06-def-v1-1': [
    'Las criaturas del rift asaltaron la fortaleza. Reagrúpate e inténtalo de nuevo.',
  ],
  'w4-l01-open-v1-1': [
    'La Costa de Vidrio Salado. Lee cada equipo de vocales de e larga y a larga para defender el faro.',
  ],
  'w4-l01-vic-v1-1': [
    'La Costa de Vidrio Salado está sellada. La Costa Ahogada te espera.',
  ],
  'w4-l01-def-v1-1': [
    'Las criaturas del rift tomaron la costa. Reagrúpate e inténtalo de nuevo.',
  ],
"""),
])
print('S-159 applied')
