"""S-381 (Claude, Dec 23): Rune Hall reading code: endings -er and -est, -ly, -ful and -less, -ness and -ment, and change y to i.
Applies to a scratch Studio copy at 0c465c4. Usage: python3 s381_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', 'w7l1'), os.path.dirname(HERE)]
from rep import rep
import w7l2_list as W
R = sys.argv[1]
real, runes = W.rows()

D = 'src/data/endingWords.ts'
rep(R, D, "export const ENDING_PATTERNS = ['s_es', 'ed', 'ing'];\n/** Rule cards for the two spelling changes. They are never locks. */\nexport const ENDING_SPELLING_RULES = ['dbl', 'drop_e'];",
"""// S-381 (Claude, Dec 23): Rune Hall adds -er and -est, -ly, -ful and -less, -ness and -ment.
export const ENDING_PATTERNS = ['s_es', 'ed', 'ing', 'er_est', 'ly', 'ful_less', 'ness_ment'];
/** Rule cards for the spelling changes. They are never locks. S-381: big, bigger; safe, safer; happy, happier. */
export const ENDING_SPELLING_RULES = ['dbl', 'drop_e', 'dbl_er', 'drop_e_er', 'y_to_i'];
/** S-381: the endings that are a whole beat, spelled as they are. */
export const BEAT_ENDINGS = ['er', 'est', 'ly', 'ful', 'less', 'ness', 'ment'];""")
rep(R, D, "'t' | 'd' | 'id' | 'ing';", "'t' | 'd' | 'id' | 'ing' | 'er' | 'est' | 'ly' | 'ful' | 'less' | 'ness' | 'ment';")
rep(R, D, "  rule?: 'dbl' | 'drop_e';", "  rule?: 'dbl' | 'drop_e' | 'dbl_er' | 'drop_e_er' | 'y_to_i';")
rep(R, D, "  zocking: { base: 'zock', end: 'ing' },\n", "  zocking: { base: 'zock', end: 'ing' },\n  // S-381: W7-L2 Rune Hall (tools/studio-tests/w7l2_list.py)\n" + W.table(real, runes))
rep(R, D, "  return end === 'id' || end === 'iz' || end === 'ing' ? `syl:${end}` : end;",
    "  return end === 'id' || end === 'iz' || end === 'ing' || BEAT_ENDINGS.includes(end) ? `syl:${end}` : end;")

rep(R, 'src/lib/audio.ts', "'s_es', 'ed', 'ing', 'dbl', 'drop_e'];",
    "'s_es', 'ed', 'ing', 'dbl', 'drop_e', 'er_est', 'ly', 'ful_less', 'ness_ment', 'dbl_er', 'drop_e_er', 'y_to_i']; // S-381: Rune Hall (dark | ness)")
rep(R, 'src/components/BattleHUD.tsx', "  ing: LOCK_STYLE_PALETTE[2], // S-368\n", """  ing: LOCK_STYLE_PALETTE[2], // S-368
  er_est: LOCK_STYLE_PALETTE[1], // S-381
  ly: LOCK_STYLE_PALETTE[4], // S-381
  ful_less: LOCK_STYLE_PALETTE[2], // S-381
  ness_ment: LOCK_STYLE_PALETTE[0], // S-381
""")

# --- speech.ts
S = 'src/lib/speech.ts'
rep(R, S, "import { endingOf, isEndingPattern, EndingWord } from", "import { endingOf, isEndingPattern, EndingWord, BEAT_ENDINGS } from")
rep(R, S, "const ENDING_BEAT_ONE_SOUND = 60;\n", """const ENDING_BEAT_ONE_SOUND = 60;

// S-381 (Claude, Dec 23): Rune Hall. -er, -est, -ly, -ful, -less, -ness and -ment are beats with a weak vowel, which English
// speakers say in more than one way (darkness with "niss" or "nuss", careful with "ful" or "full"), so that vowel is never
// judged by itself. What decides is the ending's own sound: the r vowel of -er (see erHeard), the s of -est, the l and long e of -ly, the f,
// l, n or m that starts the rest. Each row lists the shapes the checker may write, longest first. key: the place of the sound
// that must be heard. A soft last t (-est, -ment) or l (-ful) is how many people talk, so it is never asked for alone.
const ER_FORMS = ['ɚ', 'ɝ', 'ɜ', 'əɹ', 'ɜɹ', 'ɝɹ', 'ɚɹ'];
const WEAK_VOWELS = ['ə', 'ɪ', 'ɨ', 'ɛ', 'ʌ', 'ʊ', 'e', 'i'];
const BEAT_TAILS: Record<string, Array<{ shape: string[][]; key: number }>> = {
  er: [{ shape: [['ə', 'ɛ', 'ɪ'], ['ɹ']], key: 0 }, { shape: [[...ER_FORMS, 'ə']], key: 0 }],
  est: [{ shape: [WEAK_VOWELS, ['s'], ['t']], key: 1 }],
  ly: [{ shape: [['l'], ['i', 'ɪ']], key: 0 }],
  ful: [{ shape: [['f'], [...WEAK_VOWELS, 'u'], ['l']], key: 0 }, { shape: [['f'], ['l']], key: 0 }],
  less: [{ shape: [['l'], WEAK_VOWELS, ['s']], key: 0 }],
  ness: [{ shape: [['n'], WEAK_VOWELS, ['s']], key: 0 }],
  ment: [{ shape: [['m'], WEAK_VOWELS, ['n'], ['t']], key: 0 }],
};
type HeardSound = { p: string; score: number; best?: Array<{ p: string; score: number }> };
const topSound = (q?: HeardSound) => (q?.best?.[0] ? q.best[0].p : '');
// -er against -est. The checker listens for "faster", writes "faster" and can score the last sound 60 when the student read
// "fastest". Its own guesses tell the two apart: a real -er is an r vowel first, or a plain "uh" with nothing else close; -est
// (and -ly) puts a front vowel or an s, t or l first, or "uh" with a front vowel or s right behind it.
const FRONT_VOWELS = ['ɪ', 'ɨ', 'ɛ', 'i', 'e', 'eɪ', 'æ'];
const ER_RIVAL_CLOSE = 60;
// "explore" for explorer: the base ends in r, so an r there proves nothing. The er vowel itself must be among the guesses.
// The easier mic modes lower endMin; a score alone, with a consonant guessed first ("big" for bigger), still needs the full 35.
const ER_SCORE_ALONE = 35;
const soundGuess = (q: HeardSound, p: string) => (q.best || []).some((b) => b.p === p && b.score >= ER_RIVAL_CLOSE);
function erHeard(q: HeardSound, endMin: number, afterR: boolean): boolean {
  const top = topSound(q);
  if (afterR && !['ə', 'ʌ'].includes(top)) return soundGuess(q, 'ɚ') || soundGuess(q, 'ɝ');
  if (/[ɹɚɝɜ]$/.test(top)) return true;
  if ([...FRONT_VOWELS, 's', 'z', 't', 'l'].includes(top)) return false;
  if ((q.best || []).some((b) => [...FRONT_VOWELS, 's'].includes(b.p) && b.score >= ER_RIVAL_CLOSE)) return false;
  return ['ə', 'ʌ'].includes(top) || (q.score || 0) >= (VOWELS.includes(top) ? endMin : Math.max(endMin, ER_SCORE_ALONE));
}

/** S-381: how many sounds the ending takes, whether it was heard, and whether -ly was read "lie". Null: another shape. */
function readBeatEnding(raw: HeardSound[], end: string, endMin: number): { len: number; heard: boolean; lie: boolean } | null {
  const row = (BEAT_TAILS[end] || []).find(
    ({ shape }) => raw.length - shape.length >= 2 && shape.every((oks, i) => oks.includes(raw[raw.length - shape.length + i].p))
  );
  if (!row) return null;
  const tail = raw.slice(raw.length - row.shape.length);
  const ok = (q: HeardSound, also: string[] = []) => (q.score || 0) >= endMin || topSound(q) === q.p || also.includes(topSound(q));
  const key = tail[row.key];
  let heard = end === 'er' ? erHeard(key, endMin, /ɹ$/.test(raw[raw.length - tail.length - 1].p)) || (tail.length === 2 && /[ɹɚɝ]$/.test(topSound(tail[1]))) : ok(key);
  let lie = false;
  if (end === 'est') {
    // "fast" for fastest: the s can be the base word's own s, so the beat before it must be there too.
    heard = heard && ok(tail[0], WEAK_VOWELS);
  } else if (end === 'ly') {
    // "quick-lie": the checker can score the long e up to 79 there. A right -ly never brings a long i guess, so the guess decides.
    lie = soundGuess(tail[1], 'aɪ');
    heard = heard && !lie && ok(tail[1], ['i', 'ɪ', 'e', 'eɪ']);
  } else if (end !== 'er') {
    // The rest of the beat: its vowel or its next consonant, so a base that ends in the same sound is not enough.
    heard = heard && tail.slice(1).some((q, i) => ok(q, VOWELS.includes(row.shape[i + 1][0]) ? WEAK_VOWELS : []));
  }
  return { len: tail.length, heard, lie };
}

/** S-381: the base's sounds as its own level's check expects them. */
function baseSoundsBeforeBeat(sounds: HeardSound[], info: EndingWord): HeardSound[] {
  const out = sounds.map((q) => ({ ...q }));
  const lift = (q: HeardSound, to: number) => { q.score = Math.max(q.score || 0, to); q.best = [{ p: q.p, score: 100 }]; };
  const last = () => out[out.length - 1];
  // longer and strongest say a g that long and strong do not.
  if (/ng$/.test(info.base) && out.length > 2 && ['g', 'ɡ'].includes(last().p) && out[out.length - 2].p === 'ŋ') out.pop();
  // happily and happiness: the changed y is a weak vowel (hap-uh-lee, hap-ee-ness). Any weak vowel there is a right reading.
  if (info.rule === 'y_to_i' && VOWELS.includes(last().p) && WEAK_VOWELS.includes(topSound(last()))) lift(last(), 75);
  // exactly, kindness, endless: people drop the t or d between two consonants when they talk.
  const before = out[out.length - 2];
  if (/^[lfnm]/.test(info.end) && before && ['t', 'd'].includes(last().p) && !VOWELS.includes(before.p) && !/ɹ$/.test(before.p)) lift(last(), 75);
  return out;
}
""")
rep(R, S, "  const tail = ENDING_TAILS[info.end];\n  const cut = raw.length - tail.length;\n  if (cut < 2 || !tail.every((oks, i) => oks.includes(raw[cut + i].p))) return null; // the checker split the word another way\n",
"""  // S-381: a beat ending (-er, -est, -ly, -ful, -less, -ness, -ment) has its own reader.
  const isBeat = BEAT_ENDINGS.includes(info.end);
  const beat = isBeat ? readBeatEnding(raw, info.end, endMin) : null;
  if (isBeat && !beat) return null;
  const tail = ENDING_TAILS[info.end] || [];
  const cut = raw.length - (beat ? beat.len : tail.length);
  if (cut < 2 || !tail.every((oks, i) => oks.includes(raw[cut + i].p))) return null; // the checker split the word another way
""")
rep(R, S, "  const endHeard = avg >= endMin || twin ||", "  const endHeard = beat ? beat.heard : avg >= endMin || twin ||")
rep(R, S, "  const suffix = target.toLowerCase().endsWith('ing') ? 'ing' : 'ed';\n  const short = info.rule === 'drop_e' ?",
    "  const suffix = isBeat ? info.end : target.toLowerCase().endsWith('ing') ? 'ing' : 'ed';\n  const short = info.rule === 'drop_e' || info.rule === 'drop_e_er' ?")
rep(R, S, "    { ...res, heard, word: { ...w, phonemes: raw.slice(0, cut) } },", "    { ...res, heard, word: { ...w, phonemes: beat ? baseSoundsBeforeBeat(raw.slice(0, cut), info) : raw.slice(0, cut) } },")
rep(R, S, "  if (base.outcome !== 'match') return { ...base, note };\n  if (!endHeard) {", """  if (base.outcome !== 'match') return { ...base, note };
  // S-381: quickly read "quick-lie" is a reading slip, so it is a plain miss.
  if (beat?.lie) return { outcome: 'miss', note, diagnostic: { ...base.diagnostic, kind: 'vowel_swap', expected: 'long e', heard: 'long i' } };
  // S-381: when -er sounded like -est, the Sound check offers the -est word if the word has one (faster or fastest).
  // "happy" for happier leaves a long e there: that is the base, so the choice is happy.
  const baseY = info.rule === 'y_to_i' && topSound(end[0]) === 'i';
  if (!endHeard && info.end === 'er' && !baseY && [...FRONT_VOWELS, 'ə', 'ʌ', 's'].includes(topSound(end[0]))) {
    return { outcome: 'miss', note, diagnostic: { ...base.diagnostic, kind: 'ending', expected: target, heard: '-est', score: Math.round(avg) } };
  }
  if (!endHeard) {""")
rep(R, S, "const endingR = ending && ['er', 'ir', 'ur', 'w_rule'].includes(String(ending.basePattern)) ? ending : null;",
    "const endingR = ending && ['er', 'ir', 'ur', 'w_rule', 'are', 'ear'].includes(String(ending.basePattern)) ? ending : null; // S-381: careful, nearly")

rep(R, S, """          const endingCheck =
            endingMissed && ending && !endingConfirmed && Array.isArray(options?.taughtPatterns)
              ? decideEndingCheck(word.w, ending.base, chromeHeard)
              : null;
""", """          const endingBase =
            endingMissed && ending && !endingConfirmed && Array.isArray(options?.taughtPatterns)
              ? decideEndingCheck(word.w, ending.base, chromeHeard)
              : null;
          // S-381: faster read as "fastest": the choices are faster and fastest, when fastest is one of the word's own choices.
          const estWord = scored.diagnostic.heard === '-est' ? word.options?.find((o) => o.endsWith('est')) : undefined;
          const endingCheck = endingBase && estWord ? { ...endingBase, partner: estWord, heard: estWord } : endingBase;
""")

# --- tapCheck.ts
T = 'src/lib/tapCheck.ts'
rep(R, T, "// S-368 (Claude, Dec 22): the base was heard and the ending was not.", """// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).
const MORE_ENDINGS = ['er', 'est', 'ly', 'ful', 'less', 'ness', 'ment'];

// S-368 (Claude, Dec 22): the base was heard and the ending was not.""")
rep(R, T, "  const forms = new Set(stems.flatMap((s) => ['s', 'es', 'd', 'ed', 'ing'].map((e) => s + e)));",
"""  const more = MORE_ENDINGS.some((e) => t.endsWith(e) && !b.endsWith(e));
  if (more && b.endsWith('y')) stems.push(b.slice(0, -1) + 'i');
  const forms = new Set(stems.flatMap((s) => ['s', 'es', 'd', 'ed', 'ing', ...(more ? MORE_ENDINGS : [])].map((e) => s + e)));""")

# --- rule cards
rep(R, 'src/data/level1.ts', """  br: {
    label: 'br blend',""", """  // S-381 (Claude, Dec 23): Rune Hall. Endings that build longer words, and three spelling cards (cards only, no lock).
  er_est: {
    label: '-er and -est endings',
    shortLabel: '-er, -est',
    show: 'fast | er',
    word: 'faster',
    ruleAudioId: 'rule.er_est.v1',
    ruleLine: 'Add -er for more and -est for most: fast, faster, fastest. The ending -er can also name one who does it: teach, teacher.',
  },
  ly: {
    label: '-ly ending',
    shortLabel: '-ly',
    show: 'quick | ly',
    word: 'quickly',
    ruleAudioId: 'rule.ly.v1',
    ruleLine: 'The ending -ly tells how. It adds a beat, and the y says long e: quick, quickly.',
  },
  ful_less: {
    label: '-ful and -less endings',
    shortLabel: '-ful, -less',
    show: 'care | ful',
    word: 'careful',
    ruleAudioId: 'rule.ful_less.v1',
    ruleLine: 'The ending -ful means full of. The ending -less means with none. Care, careful, careless. Each one adds a beat.',
  },
  ness_ment: {
    label: '-ness and -ment endings',
    shortLabel: '-ness, -ment',
    show: 'dark | ness',
    word: 'darkness',
    ruleAudioId: 'rule.ness_ment.v1',
    ruleLine: 'The endings -ness and -ment turn a word into a thing you can name: dark, darkness. Pay, payment. Each one adds a beat.',
  },
  dbl_er: {
    label: 'Double the last letter',
    shortLabel: 'double',
    show: 'bigg | er',
    word: 'bigger',
    ruleAudioId: 'rule.dbl_er.v1',
    ruleLine: 'One beat, one short vowel, one last letter: double that letter, then add -er or -est. Big, bigger, biggest. The twin letters keep the vowel short.',
  },
  drop_e_er: {
    label: 'Drop the silent e',
    shortLabel: 'drop e',
    show: 'saf | er',
    word: 'safer',
    ruleAudioId: 'rule.drop_e_er.v1',
    ruleLine: 'If the base ends in a silent e, drop the e, then add -er or -est. Safe, safer, safest. Keep the e when you add -ly, -ful or -less: safely, hopeful, careless.',
  },
  y_to_i: {
    label: 'Change y to i',
    shortLabel: 'y to i',
    show: 'happi | er',
    word: 'happier',
    ruleAudioId: 'rule.y_to_i.v1',
    ruleLine: 'If the base ends in a consonant and y, change the y to i, then add the ending. Happy, happier, happily, happiness.',
  },
  br: {
    label: 'br blend',""")
rep(R, 'src/data/ellSpanish.ts', """    bridgeEs: 'Con una sola p, la vocal es larga: "hoping" viene de "hope". Con dos, es corta: "hopping" viene de "hop".',
  },
""", """    bridgeEs: 'Con una sola p, la vocal es larga: "hoping" viene de "hope". Con dos, es corta: "hopping" viene de "hop".',
  },
  // S-381 (Claude, Dec 23): Rune Hall. New lines for the Spanish teacher review.
  er_est: {
    labelEs: 'Terminaciones -er y -est',
    tipEs: 'La -er quiere decir "más" y la -est "el más": "fast", "faster", "fastest". La -er también nombra a quien hace algo: "teach", "teacher".',
    bridgeEs: 'En español usamos otra palabra: más rápido, el más rápido. Y -er es como -dor: defender, defensor; explorar, explorador.',
  },
  ly: {
    labelEs: 'Terminación -ly',
    tipEs: 'La -ly dice cómo se hace algo. Añade un golpe de voz que suena "li": "quick", "quickly".',
    bridgeEs: 'Es como -mente en español: rápida, rápidamente.',
  },
  ful_less: {
    labelEs: 'Terminaciones -ful y -less',
    tipEs: 'La -ful quiere decir "lleno de" y la -less "sin": "careful" (con cuidado), "careless" (sin cuidado).',
    bridgeEs: 'La -ful se parece a -oso: "painful", doloroso. Para -less, en español usamos la palabra sin: "endless", sin fin.',
  },
  ness_ment: {
    labelEs: 'Terminaciones -ness y -ment',
    tipEs: 'Convierten una palabra en el nombre de una cosa: "dark", "darkness"; "pay", "payment". Cada una añade un golpe de voz.',
    bridgeEs: 'La -ness es como -dad o -eza: oscuridad, tristeza. La -ment es como -miento: tratamiento.',
  },
  dbl_er: {
    labelEs: 'Doblar la última letra',
    tipEs: 'Un golpe de voz, una vocal corta y una consonante al final: dobla esa letra y añade -er o -est: "big", "bigger", "biggest".',
    bridgeEs: 'Las letras dobles no se dicen dos veces. Solo avisan que la vocal es corta.',
  },
  drop_e_er: {
    labelEs: 'Quitar la e muda',
    tipEs: 'Si la palabra termina en e muda, quita la e y añade -er o -est: "safe", "safer". Con -ly, -ful y -less la e se queda: "safely", "hopeful".',
    bridgeEs: 'La vocal sigue siendo larga aunque quites la e: "safer" viene de "safe".',
  },
  y_to_i: {
    labelEs: 'Cambiar la y por i',
    tipEs: 'Si la palabra termina en consonante e y, cambia la y por i y añade la terminación: "happy", "happier", "happily", "happiness".',
    bridgeEs: 'En español también cambia una letra a veces: feliz, felices.',
  },
""")
print('S-381 applied')
