"""S-368 (Claude, Dec 22): Vault Gate reading code: endings -s and -es, -ed, -ing. Applies to a scratch Studio copy at 8f84675.
Usage: python3 -I s368_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l1_list as W
R = sys.argv[1]
real, runes = W.rows()

open(f'{R}/src/data/endingWords.ts', 'w', encoding='utf8').write("""// S-368 (Claude, Dec 22): words with an ending (-s and -es, -ed, -ing), from World 7. One row per word: its base word, the
// sound its ending makes, and the base word's own reading pattern (so the mic checks the base the way its earlier level did).
// rule: the spelling change its rule card teaches (dbl: stop, stopped. drop_e: hope, hoping).
// Built by Claude (tools/studio-tests/w7l1_list.py in the director's repo). Copy exactly; do not add or change a row.

export const ENDING_PATTERNS = ['s_es', 'ed', 'ing'];
/** Rule cards for the two spelling changes. They are never locks. */
export const ENDING_SPELLING_RULES = ['dbl', 'drop_e'];

export type EndingSound = 's' | 'z' | 'iz' | 't' | 'd' | 'id' | 'ing';

export interface EndingWord {
  base: string;
  end: EndingSound;
  basePattern?: string;
  baseSound?: string;
  rule?: 'dbl' | 'drop_e';
}

export const ENDING_WORDS: Record<string, EndingWord> = {
  // W7-L1 Vault Gate
""" + W.table(real, runes) + """};

export function endingOf(word?: string): EndingWord | null {
  return ENDING_WORDS[String(word || '').toLowerCase()] || null;
}

/** The sound key an ending tile plays: one sound (snd:s, snd:z, snd:t, snd:d) or a small part (syl:id, syl:iz, syl:ing). */
export function endingSoundKey(end: EndingSound): string {
  return end === 'id' || end === 'iz' || end === 'ing' ? `syl:${end}` : end;
}

export function isEndingPattern(pattern?: string): boolean {
  const p = String(pattern || '');
  return ENDING_PATTERNS.includes(p) || ENDING_SPELLING_RULES.includes(p);
}
""")

# audio.ts: base and ending tiles.
A = 'src/lib/audio.ts'
s = open(f'{R}/{A}', encoding='utf8').read()
first = next(l for l in s.split('\n') if l.startswith('import '))
rep(R, A, first + '\n', first + "\nimport { endingOf, endingSoundKey, isEndingPattern } from '../data/endingWords';\n")
rep(R, A, "export const SYLLABLE_PATTERNS = ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv', 'multi3', 'v_v'];",
"""// S-368 (Claude, Dec 22): Vault Gate adds endings. The tiles are the base and the ending (jump | s, stopp | ed, hop | ing).
// The base tile plays the base word (base:hope for hoping, the word's own clip); the ending tile plays its sound in that word.
export const SYLLABLE_PATTERNS = ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv', 'multi3', 'v_v', 's_es', 'ed', 'ing', 'dbl', 'drop_e'];""")
rep(R, A, "  return /^(syl|part):/.test(String(key || ''));", "  return /^(syl|part|base):/.test(String(key || '')); // S-368: base")
rep(R, A, """  if (isSyllablePattern(pat)) {
    // S-326:""", """  if (isSyllablePattern(pat)) {
    // S-368: base | ending.
    const ending = isEndingPattern(pat) ? endingOf(tiles.join('')) : null;
    if (ending) return idx === 0 ? `base:${ending.base}` : endingSoundKey(ending.end);
    // S-326:""")
rep(R, A, "    const m = /^(syl|part):(.+)$/.exec(k);", "    const m = /^(syl|part|base):(.+)$/.exec(k);")
rep(R, A, "    return map[`syl:${m[2]}`] || (m[1] === 'part' ? map[m[2]] : undefined);",
    "    if (m[1] === 'base') return map[m[2]]; // S-368: the base word's own clip, never a syl: clip\n    return map[`syl:${m[2]}`] || (m[1] === 'part' ? map[m[2]] : undefined);")
rep(R, A, "    const text = String(key).replace(/^(syl|part):/, '');", "    const text = String(key).replace(/^(syl|part|base):/, '');")

# Forge: ending words in the hint line, and the spelling card once the ending's own card has been seen.
F = 'src/components/RuneForgePanel.tsx'
rep(R, F, "import { TapCheck, tapCheckChoices } from '../lib/tapCheck';", "import { TapCheck, tapCheckChoices } from '../lib/tapCheck';\nimport { endingOf, isEndingPattern } from '../data/endingWords'; // S-368")
rep(R, F, "  if (isSyllablePattern(pat)) return 'split between the parts'; // S-287",
    "  if (isEndingPattern(pat)) return 'base word and its ending'; // S-368\n  if (isSyllablePattern(pat)) return 'split between the parts'; // S-287")
rep(R, F, """    const p = getWordPattern(cur, level.vowels[0]);
    const isFull = forceFull || !ruleSeenRef.current[p];""", """    const lockPat = getWordPattern(cur, level.vowels[0]);
    // S-368: the ending's own card first. Once that has been seen, a word that doubles a letter or drops an e shows that card.
    const spelling = isEndingPattern(lockPat) ? endingOf(cur.w)?.rule : undefined;
    const p: PatternKey = spelling && ruleSeenRef.current[lockPat] ? spelling : lockPat;
    const isFull = forceFull || !ruleSeenRef.current[p];""")

# speech.ts: base and ending scored apart.
S = 'src/lib/speech.ts'
rep(R, S, "import { decideTapCheck, TapCheck, AIR_EAR_PARTNERS } from './tapCheck';",
    "import { decideTapCheck, decideEndingCheck, TapCheck, AIR_EAR_PARTNERS } from './tapCheck';\nimport { endingOf, isEndingPattern, EndingWord } from '../data/endingWords'; // S-368")
rep(R, S, "'borderline' | 'consonant' | 'unclear';", "'borderline' | 'consonant' | 'unclear' | 'ending'; // S-368: base heard, ending not")
rep(R, S, "  if (TWO_SYLLABLE_KEYS.includes(explicit) || MULTI_PART_KEYS.includes(explicit)) return Array.from(keys);",
    "  if (TWO_SYLLABLE_KEYS.includes(explicit) || MULTI_PART_KEYS.includes(explicit) || isEndingPattern(explicit)) return Array.from(keys); // S-368")
rep(R, S, "export function scoreAzureWord(\n", """// S-368 (Claude, Dec 22): Vault Gate. A word with an ending (jumped, boxes, hoping) is scored in two pieces. The base's
// sounds go through the base word's own rule from its earlier level, so hoped and hopped are told apart by the vowel. The
// ending is one sound (s, z, t, d) or a beat (iz, id, ing). It counts as heard when it scores, or when the checker's first
// guess is its twin (t and d, s and z sound alike at the end of a word). In a beat, either sound is enough, so "runnin'"
// passes. A clear base with no ending heard is a miss of the kind 'ending', which the Forge turns into a Sound check: a
// quiet or dropped ending is often how a student talks, and the mic alone cannot call it a reading miss.
const ENDING_TAILS: Record<string, string[][]> = {
  s: [['s', 'z']],
  z: [['z', 's']],
  t: [['t', 'd']],
  d: [['d', 't']],
  iz: [['ɪ', 'ə', 'ɨ', 'ɛ'], ['z', 's']],
  id: [['ɪ', 'ə', 'ɨ', 'ɛ'], ['d', 't']],
  ing: [['ɪ', 'i', 'ə', 'ɨ'], ['ŋ', 'n']],
};
const ENDING_BEAT_ONE_SOUND = 60;

function scoreEndingWord(
  res: any,
  target: string,
  isRune: boolean,
  info: EndingWord,
  endMin: number,
  wordMin: number,
  graceActive: boolean,
  profile: PatternVoiceProfile | null,
  spanishL1?: boolean
): ReturnType<typeof scoreAzureWord> | null {
  const w = res.word;
  const raw: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = w.phonemes || [];
  const tail = ENDING_TAILS[info.end];
  const cut = raw.length - tail.length;
  if (cut < 2 || !tail.every((oks, i) => oks.includes(raw[cut + i].p))) return null; // the checker split the word another way
  const acc = Math.round(w.accuracy || 0);
  const end = raw.slice(cut);
  const avg = end.reduce((a, q) => a + (q.score || 0), 0) / end.length;
  const twin = tail.length === 1 && Boolean(end[0].best?.[0] && tail[0].includes(end[0].best[0].p));
  const endHeard = avg >= endMin || twin || (tail.length === 2 && end.some((q) => (q.score || 0) >= ENDING_BEAT_ONE_SOUND));
  // "hopping" heard for hoping is "hop" for hope: the base check already knows that slip.
  const suffix = target.toLowerCase().endsWith('ing') ? 'ing' : 'ed';
  const short = info.rule === 'drop_e' ? info.base.slice(0, -1) : '';
  const heard = short
    ? normTokens(res.heard || '').map((t) => (t === short + short.slice(-1) + suffix ? short : t)).join(' ')
    : '';
  const base = scoreAzureWord(
    { ...res, heard, word: { ...w, phonemes: raw.slice(0, cut) } },
    info.base,
    isRune,
    { pattern: info.basePattern, vowelSound: info.baseSound, spanishL1, ...(graceActive ? { grace: true } : {}), ...(profile ? { profile } : {}) }
  );
  const note = `base ${info.base} [${base.note}], ending ${info.end} ${end.map((q) => Math.round(q.score || 0)).join('/')}${endHeard ? '' : ' (ending not heard)'}, word ${acc}`;
  if (base.outcome !== 'match') return { ...base, note };
  if (!endHeard) {
    return { outcome: 'miss', note, diagnostic: { ...base.diagnostic, kind: 'ending', expected: target, heard: info.base, score: Math.round(avg) } };
  }
  if (acc < wordMin) return { outcome: 'miss', note, diagnostic: { ...base.diagnostic, kind: 'unclear', score: acc } };
  return { ...base, note };
}

export function scoreAzureWord(
""")
rep(R, S, "  // S-326: long words and two vowels that split are checked part by part.\n", """  // S-368: a word with an ending: its base by the base's own rule, then the ending.
  if (isEndingPattern(explicitKey)) {
    const info = endingOf(target);
    const scored = info ? scoreEndingWord(res, target, isRune, info, consAvgMin, wordMin, graceActive, activeProfile, opts?.spanishL1) : null;
    return scored || scoreMultiPartWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile));
  }
  // S-326: long words and two vowels that split are checked part by part.
""")
rep(R, S, """          const tapCheck =
            Array.isArray(options?.taughtPatterns) && getSpanishL1Mode()
              ? decideTapCheck({""", """          // S-368: a clear base with no ending heard is a Sound check for everyone, not only with the Spanish voice fit.
          const ending = isEndingPattern(word.pattern) ? endingOf(word.w) : null;
          const endingR = ending && ['er', 'ir', 'ur', 'w_rule'].includes(String(ending.basePattern)) ? ending : null;
          const endingMissed = scored.outcome === 'miss' && scored.diagnostic.kind === 'ending' && Boolean(ending);
          const endingConfirmed = endingMissed && chromeMatched && word.kind !== 'rune';
          const endingCheck =
            endingMissed && ending && !endingConfirmed && Array.isArray(options?.taughtPatterns)
              ? decideEndingCheck(word.w, ending.base, chromeHeard)
              : null;
          const tapCheck =
            endingCheck ||
            (Array.isArray(options?.taughtPatterns) && getSpanishL1Mode()
              ? decideTapCheck({""")
rep(R, S, """                  pattern: word.pattern,
                  // S-246: the word's own ar or or choice, for er, ir and ur words.""", """                  pattern: endingR ? endingR.basePattern : word.pattern, // S-368: turned is checked like turn
                  // S-246: the word's own ar or or choice, for er, ir and ur words.""")
rep(R, S, "                  partner: AIR_EAR_PARTNERS[word.w] ||", "                  partner: endingR?.base || AIR_EAR_PARTNERS[word.w] ||")
rep(R, S, """                      : null,
                })
              : null;
""", """                      : null,
                })
              : null);
""")
rep(R, S, "            (scored.alignmentDrop || scored.nasalSchwa)\n", "            (scored.alignmentDrop || scored.nasalSchwa || endingConfirmed)\n")

# tapCheck.ts: the ending Sound check.
T = 'src/lib/tapCheck.ts'
rep(R, T, "// Outside these cases the fit works as before.\n", """//   4. S-368, for every student (Spanish voice fit on or off): a word with an ending (jumped) whose base was clear but
//      whose ending was not heard. The student taps the word or its base (jump).
// Outside these cases the fit works as before.
""")
rep(R, T, "'short_i_e' | 'r_vowel';", "'short_i_e' | 'r_vowel' | 'ending';")
rep(R, T, "// Partner words Claude checked for this use", """// S-368 (Claude, Dec 22): the base was heard and the ending was not. When the browser clearly wrote the same base with a
// different ending (jumping for jumped), that is a reading miss, so there is no Sound check.
export function decideEndingCheck(target: string, base: string, heard: string[]): TapCheck | null {
  const t = String(target || '').toLowerCase();
  const b = String(base || '').toLowerCase();
  if (!t || !b || t === b) return null;
  const stems = [b, b + b.slice(-1), b.endsWith('e') ? b.slice(0, -1) : b];
  const forms = new Set(stems.flatMap((s) => ['s', 'es', 'd', 'ed', 'ing'].map((e) => s + e)));
  forms.delete(t);
  const words = heard.join(' ').toLowerCase().split(/[^a-z]+/).filter(Boolean);
  if (words.some((x) => forms.has(x))) return null;
  return { target, partner: base, reason: 'ending', expected: t, heard: b };
}

// Partner words Claude checked for this use""")
rep(R, T, "  if (PARTNER_SET.has(tc.partner) && hasClip(tc.partner)) return [tc.target, tc.partner];",
    "  // S-368: the base of an ending word is always one of Claude's checked words.\n  if ((tc.reason === 'ending' || PARTNER_SET.has(tc.partner)) && hasClip(tc.partner)) return [tc.target, tc.partner];")

# level1.ts: rule cards.
rep(R, 'src/data/level1.ts', """  br: {
    label: 'br blend',""", """  // S-368 (Claude, Dec 22): Vault Gate. Endings -s and -es, -ed, -ing, and the two spelling changes (cards only, no lock).
  s_es: {
    label: '-s and -es endings',
    shortLabel: '-s, -es',
    show: 'box | es',
    word: 'boxes',
    ruleAudioId: 'rule.s_es.v1',
    ruleLine: 'Add -s for more than one, or for what he or she does: plan, plans. If the base ends in s, x, z, ch or sh, add -es. It adds a beat: box, boxes.',
  },
  ed: {
    label: '-ed ending',
    shortLabel: '-ed',
    show: 'jump | ed',
    word: 'jumped',
    ruleAudioId: 'rule.ed.v1',
    ruleLine: 'The ending -ed means it has happened. It has three sounds. After t or d it says /id/ and adds a beat: landed. After a quiet sound like p, k, s, ch, sh or x it says /t/: jumped. After the rest it says /d/: played.',
  },
  ing: {
    label: '-ing ending',
    shortLabel: '-ing',
    show: 'jump | ing',
    word: 'jumping',
    ruleAudioId: 'rule.ing.v1',
    ruleLine: 'The ending -ing means it is going on now. It adds a beat: jumping.',
  },
  dbl: {
    label: 'Double the last letter',
    shortLabel: 'double',
    show: 'stopp | ed',
    word: 'stopped',
    ruleAudioId: 'rule.dbl.v1',
    ruleLine: 'One beat, one short vowel, one last letter: double that letter, then add -ed or -ing. Stop, stopped, stopping. The twin letters keep the vowel short.',
  },
  drop_e: {
    label: 'Drop the silent e',
    shortLabel: 'drop e',
    show: 'hop | ing',
    word: 'hoping',
    ruleAudioId: 'rule.drop_e.v1',
    ruleLine: 'If the base ends in a silent e, drop the e, then add -ed or -ing. Hope, hoped, hoping. One p: the o stays long.',
  },
  br: {
    label: 'br blend',""")

rep(R, 'src/components/BattleHUD.tsx', "  v_v: LOCK_STYLE_PALETTE[1], // S-326\n", """  v_v: LOCK_STYLE_PALETTE[1], // S-326
  s_es: LOCK_STYLE_PALETTE[1], // S-368
  ed: LOCK_STYLE_PALETTE[4], // S-368
  ing: LOCK_STYLE_PALETTE[2], // S-368
""")

rep(R, 'src/data/ellSpanish.ts', """    bridgeEs: 'En español "radio" e "idea" se dicen casi igual. En inglés "io" se separa: "ra-di-o", y la "i" suena como la "i" en español.',
  },
""", """    bridgeEs: 'En español "radio" e "idea" se dicen casi igual. En inglés "io" se separa: "ra-di-o", y la "i" suena como la "i" en español.',
  },
  // S-368 (Claude, Dec 22): endings. New lines for the Spanish teacher review.
  s_es: {
    labelEs: 'Terminaciones -s y -es',
    tipEs: 'La -s dice que hay más de uno: "plan", "plans". Después de s, x, z, ch o sh se escribe -es y se añade un golpe de voz: "box", "boxes".',
    bridgeEs: 'Como en español: plan, planes. En inglés la -s también se pone en el verbo con él o ella. Di la última consonante, aunque sea suave.',
  },
  ed: {
    labelEs: 'Terminación -ed',
    tipEs: 'La -ed dice que ya pasó. Tiene tres sonidos: "id" después de t o d ("landed"), "t" después de un sonido sordo ("jumped") y "d" en las demás ("played").',
    bridgeEs: 'La -ed marca el pasado, como -ó y -aba en español: saltó, jugaba. En "jumped" la e no suena: es un solo golpe de voz.',
  },
  ing: {
    labelEs: 'Terminación -ing',
    tipEs: 'La -ing dice que pasa ahora. Añade un golpe de voz: "jump", "jumping".',
    bridgeEs: 'Es como -ando y -iendo en español: saltando, corriendo.',
  },
  dbl: {
    labelEs: 'Doblar la última letra',
    tipEs: 'Un golpe de voz, una vocal corta y una consonante al final: dobla esa letra y añade -ed o -ing: "stop", "stopped", "stopping".',
    bridgeEs: 'Las letras dobles no se dicen dos veces. Solo avisan que la vocal es corta.',
  },
  drop_e: {
    labelEs: 'Quitar la e muda',
    tipEs: 'Si la palabra termina en e muda, quita la e y añade -ed o -ing: "hope", "hoped", "hoping".',
    bridgeEs: 'Con una sola p, la vocal es larga: "hoping" viene de "hope". Con dos, es corta: "hopping" viene de "hop".',
  },
""")
print('S-368 applied')
