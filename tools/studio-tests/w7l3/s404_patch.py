"""S-404 (Claude, Dec 23): the mic on Gilded Crypt words reads the prefix and the base apart. A prefix left off opens the
two-choice Sound check (unlock or lock). Applies after S-396 (before or after the World batch).
WAITS for the robot voice test (after Jan 1): tools/robot-voice-test/w7l3/. Usage: python3 s404_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l3_list as W
R = sys.argv[1]
real, _ = W.rows()
P = 'src/data/prefixWords.ts'
rep(R, P, "/** The sound key a tile of a prefix word plays", """/** S-404: each real base word's own reading pattern (and vowel sound), as an earlier level has it. The mic checks the base by it. */
export const PREFIX_BASE_RULES: Record<string, { pattern: string; vowelSound?: string }> = {
""" + W.base_rules(real) + """};

/** The sound key a tile of a prefix word plays""")
S = 'src/lib/speech.ts'
rep(R, S, "import { isPrefixPattern } from '../data/prefixWords'; // S-395\n", "import { isPrefixPattern, prefixOf, PREFIX_BASE_RULES, type Prefix, type PrefixWord } from '../data/prefixWords'; // S-395, S-404\n")
rep(R, S, "import { decideTapCheck, decideEndingCheck", "import { decideTapCheck, decideEndingCheck, decidePrefixCheck")
rep(R, S, "export function scoreAzureWord(\n", """// S-404 (Claude, Dec 23): Gilded Crypt. A word with a prefix (unlock, restart) is scored in two pieces. The base goes through
// its own rule from its earlier level. The prefix is heard when enough of its sounds are there. re- and pre- have a clear long
// e (restart) and a quick weak sound (return); both are right in every word. un- may sound like "on", and its n may lean to
// the next sound ("umpack", "ung-clear"). A clear base with no prefix heard is a miss of the kind 'ending', which the Forge
// turns into a Sound check (unlock or lock). A clearly different prefix (relock, mislike for dislike) is a plain miss.
const PREFIX_WEAK_E = ['i', 'ɪ', 'ə', 'ɨ', 'ɛ', 'ʌ'];
const PREFIX_WEAK_I = ['ɪ', 'i', 'ə', 'ɨ', 'ɛ', 'ʌ'];
const PREFIX_SOUNDS: Record<Prefix, string[][]> = {
  un: [['ʌ', 'ə', 'ɑ', 'ʊ', 'ɔ', 'a', 'ɐ'], ['n', 'm', 'ŋ']],
  re: [['ɹ'], PREFIX_WEAK_E],
  pre: [['p', 'b'], ['ɹ'], PREFIX_WEAK_E],
  dis: [['d', 'ð', 't'], PREFIX_WEAK_I, ['s', 'z']],
  mis: [['m'], PREFIX_WEAK_I, ['s', 'z']],
};
const PREFIX_SOUNDS_ES: Record<Prefix, string[]> = { un: ['æ', 'u', 'o', 'oʊ'], re: ['e', 'eɪ'], pre: ['e', 'eɪ'], dis: ['e'], mis: ['e'] };
const PREFIX_ES_AT: Record<Prefix, number> = { un: 0, re: 1, pre: 2, dis: 1, mis: 1 };

/** How many sounds the prefix takes, whether it was heard, and a clearly different sound in its place. Null: another shape. */
export function readPrefix(
  raw: HeardSound[],
  prefix: Prefix,
  endMin: number,
  spanishL1: boolean
): { len: number; heard: boolean; onlyRe: boolean; wrong: { want: string; heard: string; vowel: boolean } | null } | null {
  const row = PREFIX_SOUNDS[prefix];
  if (raw.length < row.length + 1 || !row.every((oks, i) => oks.includes(raw[i].p))) return null;
  const own = raw.slice(0, row.length);
  const at = PREFIX_ES_AT[prefix];
  const oks = row.map((r, i) => (spanishL1 && i === at ? [...r, ...PREFIX_SOUNDS_ES[prefix]] : r));
  // A clear guess of another sound beats a middling score: "relock" can still score the n a little.
  const ok = own.map((q, i) => (oks[i].includes(topSound(q)) ? true : (q.score || 0) >= Math.max(endMin, topSound(q) ? 50 : 0)));
  const clear = (q: HeardSound, min: number) => ((q.best?.[0]?.score || 0) >= min ? topSound(q) : '');
  // Every sound of another prefix of the same length, each one clear: that prefix was read.
  const other = (Object.keys(PREFIX_SOUNDS) as Prefix[]).find(
    (k) => k !== prefix && PREFIX_SOUNDS[k].length === own.length && own.every((q, i) => PREFIX_SOUNDS[k][i].includes(clear(q, 85)))
  );
  let wrong: { want: string; heard: string; vowel: boolean } | null = null;
  if (other) {
    const i = own.findIndex((q, k) => !row[k].includes(topSound(q)));
    if (i >= 0) wrong = { want: own[i].p, heard: topSound(own[i]), vowel: i === at };
  }
  // The right consonants with a clear long i, long a or long o: "rye-start", "ray-start". (Long a is right in Spanish mode.)
  const v = own[at];
  if (!wrong && ok.every((x, i) => x || i === at) && !ok[at] && ['aɪ', 'eɪ', 'oʊ', 'aʊ'].includes(clear(v, 95)) && (v.score || 0) < 50) {
    wrong = { want: v.p, heard: topSound(v), vowel: true };
  }
  const n = ok.filter(Boolean).length;
  const onlyRe = prefix === 'pre' && !ok[0] && ok[1] && ok[2]; // "reset" for preset
  return { len: own.length, heard: !wrong && !onlyRe && n >= 2, onlyRe, wrong };
}

function scorePrefixWord(
  res: any,
  target: string,
  isRune: boolean,
  info: PrefixWord,
  endMin: number,
  wordMin: number,
  graceActive: boolean,
  profile: PatternVoiceProfile | null,
  spanishL1: boolean
): ReturnType<typeof scoreAzureWord> | null {
  const rule = PREFIX_BASE_RULES[info.base];
  const w = res.word;
  const raw: HeardSound[] = w.phonemes || [];
  const pre = readPrefix(raw, info.prefix, endMin, spanishL1);
  if (!rule || !pre) return null; // the checker split the word another way
  // misspell has one s sound for both letters: it belongs to spell too.
  const shared = info.prefix.endsWith('s') && info.base[0] === 's' && !['s', 'z'].includes(raw[pre.len]?.p);
  const sounds = raw.slice(shared ? pre.len - 1 : pre.len);
  const acc = Math.round(w.accuracy || 0);
  const heard = normTokens(res.heard || '').map((t) => (t.startsWith(info.prefix) ? t.slice(info.prefix.length) : t)).join(' ');
  const base = scoreAzureWord(
    { ...res, heard, word: { ...w, phonemes: sounds } },
    info.base,
    isRune,
    { pattern: rule.pattern, vowelSound: rule.vowelSound, spanishL1, ...(graceActive ? { grace: true } : {}), ...(profile ? { profile } : {}) }
  );
  const own = raw.slice(0, pre.len).map((q) => Math.round(q.score || 0)).join('/');
  const note = `prefix ${info.prefix} ${own}${pre.wrong ? ` (sounded like ${pre.wrong.heard})` : pre.onlyRe ? ' (re heard)' : pre.heard ? '' : ' (prefix not heard)'}, base ${info.base} [${base.note}], word ${acc}`;
  const check = (heardAs: string) =>
    ({ outcome: 'miss' as const, note, diagnostic: { ...base.diagnostic, kind: 'ending' as const, expected: target, heard: heardAs } });
  if (base.outcome !== 'match') {
    // A base with an ending of its own (unfinished): the ending alone was not heard. The word's own three choices show.
    return base.diagnostic.kind === 'ending' && pre.heard ? check('') : { ...base, note, diagnostic: base.diagnostic.kind === 'ending' ? { ...base.diagnostic, kind: 'unclear' } : base.diagnostic };
  }
  if (pre.wrong) {
    return { outcome: 'miss', note, diagnostic: { ...base.diagnostic, kind: pre.wrong.vowel ? 'vowel_swap' : 'consonant', expected: plainSwapSound(pre.wrong.want), heard: plainSwapSound(pre.wrong.heard) } };
  }
  if (pre.onlyRe) return check('re-');
  if (!pre.heard) return check(info.base);
  if (acc < wordMin) return { outcome: 'miss', note, diagnostic: { ...base.diagnostic, kind: 'unclear', score: acc } };
  return { ...base, note };
}

export function scoreAzureWord(
""")
rep(R, S, """  if (MULTI_PART_KEYS.includes(explicitKey) || isPrefixPattern(explicitKey)) {""", """  // S-404: a word with a prefix: the prefix, then the base by its own rule. Another shape falls back to the part check.
  const prefixed = isPrefixPattern(explicitKey) ? prefixOf(target) : null;
  const prefixScore = prefixed ? scorePrefixWord(res, target, isRune, prefixed, consAvgMin, wordMin, graceActive, activeProfile, opts?.spanishL1 ?? getSpanishL1Mode()) : null;
  if (prefixScore) return prefixScore;
  if (MULTI_PART_KEYS.includes(explicitKey) || isPrefixPattern(explicitKey)) {""")
rep(R, S, "scored.diagnostic.kind === 'ending' && Boolean(ending);", "scored.diagnostic.kind === 'ending' && Boolean(ending || prefixed);")
rep(R, S, "          const endingMissed = scored", "          const prefixed = isPrefixPattern(word.pattern) ? prefixOf(word.w) : null; // S-404: a prefix left off is a Sound check for everyone\n          const endingMissed = scored")
rep(R, S, "          const endingCheck = endingBase && estWord ? { ...endingBase, partner: estWord, heard: estWord } : endingBase;", """          const prefixCheck =
            endingMissed && prefixed && !endingConfirmed && Array.isArray(options?.taughtPatterns)
              ? decidePrefixCheck(word.w, prefixed, scored.diagnostic.heard || '', chromeHeard, word.options || [])
              : null;
          const endingCheck = endingBase && estWord ? { ...endingBase, partner: estWord, heard: estWord } : endingBase || prefixCheck;""")
T = 'src/lib/tapCheck.ts'
rep(R, T, "// Partner words Claude checked for this use", """// S-404 (Claude, Dec 23): the base was heard and the prefix was not (lock for unlock). When the browser clearly wrote the same
// base with another prefix (relock), that is a reading miss, so there is no Sound check. heardAs: the base; 're-' when pre-
// lost its p (reset for preset); '' when only the base's own ending was missed, and then the word's own choices show.
const PREFIX_LIST = ['un', 're', 'pre', 'dis', 'mis'];
export function decidePrefixCheck(
  target: string,
  info: { prefix: string; base: string },
  heardAs: string,
  heard: string[],
  options: string[]
): TapCheck | null {
  const t = String(target || '').toLowerCase();
  const others = PREFIX_LIST.filter((p) => p !== info.prefix && !(heardAs === 're-' && p === 're')).map((p) => p + info.base);
  const words = heard.join(' ').toLowerCase().split(/[^a-z]+/).filter(Boolean);
  if (words.some((x) => others.includes(x))) return null;
  const re = heardAs === 're-' ? options.find((o) => o === 're' + info.base) : undefined;
  const partner = heardAs === '' ? '' : re || info.base;
  return { target, partner, reason: 'ending', expected: t, heard: partner };
}

// Partner words Claude checked for this use""")
print('S-404 applied')
