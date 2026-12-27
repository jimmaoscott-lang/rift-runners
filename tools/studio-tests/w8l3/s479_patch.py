"""S-479 (Claude, Dec 27): sentence cards. A phrase card whose entry has a mark is a whole sentence with its capital letter and marks: it
shows the line for its own mark, the mic checks the words only, and after a right read on the mic the recorded sentence plays once.
Phrase cards of Rift Edge and Null Field do not change. Apply after S-478. Usage: python3 s479_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; DOC = open(os.path.join(HERE, '../../../docs/W8-L3-ORDERS.md'), encoding='utf8').read()
q = lambda s: "'" + s.replace("'", "\\'") + "'"
P = 'src/data/phrases.ts'
rows = {k: re.search(r'^\| %s \| (.*?) \| (.*?) \|$' % n, DOC.split('## Rule cards for the marks')[1], re.M).groups() for k, n in
        (('period', 'Period'), ('comma', 'Comma'), ('question', 'Question mark'), ('exclamation', 'Exclamation mark'), ('quote', 'Quotation marks'))}
rep(R, P, "  others: [string, string];\n}\n", """  others: [string, string];
  /** S-479: a sentence card. text and others are whole sentences with a capital letter and their marks. */
  mark?: SentenceMark;
}

// S-479 (Claude, Dec 27): sentence cards, from World 8 Level 3 (docs/W8-L3-ORDERS.md in the director's repo). The marks are taught and
// never scored. A sentence card shows the line for its own mark in place of the phrase line; a comma card also ends with a period, so
// it shows both. New Spanish lines for the Spanish teacher review. Do not change a line without Claude.
export type SentenceMark = 'comma' | 'question' | 'exclamation' | 'quote';
export interface MarkLine {
  id: string;
  line: string;
  es: string;
}
const PERIOD_LINE: MarkLine = {
  id: 'rule.mark_period.v1',
  line: %s,
  es: %s,
};
export const MARK_LINES: Record<SentenceMark, MarkLine[]> = {
""" % tuple(map(q, rows['period'])) + ''.join("  %s: [\n    {\n      id: 'rule.mark_%s.v1',\n      line: %s,\n      es: %s,\n    },\n%s  ],\n" % (k, k, q(rows[k][0]), q(rows[k][1]), '    PERIOD_LINE,\n' if k == 'comma' else '') for k in ('comma', 'question', 'exclamation', 'quote')) + "};\n")
C = 'src/lib/phraseCard.ts'
A = "/** Which words the mic missed (their places)."
rep(R, C, A, """/** S-479: the words as the card shows them, with the capital letter and the marks: "Explain it," the captain said. One for each word. */
export function phraseTokens(text: string): string[] {
  return String(text || '').split(/\\s+/).filter((t) => /[a-z]/i.test(t));
}

/** S-479: the name of a phrase's or a sentence's recorded clip: its words in small letters, no marks (explain it the captain said). */
export function phraseClip(text: string): string {
  return phraseWords(text).join(' ');
}

""" + A)
K = 'src/components/PhraseCard.tsx'
rep(R, K, "import { PHRASE_LINE, PHRASE_LINE_ES } from '../data/phrases';", "import { MARK_LINES, PHRASE_LINE, PHRASE_LINE_ES } from '../data/phrases';")
rep(R, K, "import { phraseMisses, PhraseQuiet, phraseWords } from", "import { phraseClip, phraseMisses, PhraseQuiet, phraseTokens, phraseWords } from")
rep(R, K, "// AI Studio may change how it looks. The rules, the words", """// S-479 (Claude, Dec 27): an entry with a mark is a sentence card. It shows the capital letter and the marks and the line for its mark.
// The mic checks the words and never the marks. After a right read aloud the recorded sentence plays once, so the student hears what
// the mark sounds like; one tap goes on. By tap the choices already play it.
// AI Studio may change how it looks. The rules, the words""")
rep(R, K, "  const words = useMemo(() => phraseWords(phrase.text), [phrase.text]);\n", """  const words = useMemo(() => phraseWords(phrase.text), [phrase.text]);
  const shown = useMemo(() => (phrase.mark ? phraseTokens(phrase.text) : words), [phrase, words]); // S-479
  const noun = phrase.mark ? 'sentence' : 'phrase'; // S-479
  const lines = phrase.mark ? MARK_LINES[phrase.mark] : [{ id: 'rule.phrase.v1', line: PHRASE_LINE, es: PHRASE_LINE_ES }]; // S-479
""")
rep(R, K, "useState<'idle' | 'opening' | 'reading' | 'checking'>('idle');", "useState<'idle' | 'opening' | 'reading' | 'checking' | 'model'>('idle'); // S-479: model, the recorded sentence plays")
rep(R, K, "  const doneRef = useRef(false);\n", "  const doneRef = useRef(false);\n  const modelRef = useRef(false); // S-479\n")
rep(R, K, "canMic ? 'Read the whole phrase aloud.' : 'Read the phrase. Tap each number to hear a phrase, and pick the match.'", "canMic ? `Read the whole ${noun} aloud.` : `Read the ${noun}. Tap each number to hear a ${noun}, and pick the match.`")
rep(R, K, "        sound.duck(0);\n      }\n      onBusy(false);", "        sound.duck(0);\n      }\n      if (modelRef.current) sound.stopSpeaking(); // S-479\n      onBusy(false);")
rep(R, K, "  const showAnswer = () => {", """  // S-479: the sentence was read right on the mic. Its recorded clip plays once, then the card is done. No clip: done at once.
  const hearModel = () => {
    const clip = phraseClip(phrase.text);
    if (!phrase.mark || !sound.hasWordClip(clip)) {
      finish('speak');
      return;
    }
    const goOn = () => {
      modelRef.current = false;
      finish('speak');
    };
    modelRef.current = true;
    setPhase('model');
    onFeedback('Right! Now hear how the marks sound.');
    void Promise.race([sound.speakWord(clip), new Promise((r) => window.setTimeout(r, 6000))]).then(goOn, goOn);
  };

  const showAnswer = () => {""")
rep(R, K, "canMic ? 'Listen to the phrase, then say it or tap Forge.' : 'Listen to the phrase, then tap Forge.'", "canMic ? `Listen to the ${noun}, then say it or tap Forge.` : `Listen to the ${noun}, then tap Forge.`")
s = open(f'{R}/{K}', encoding='utf8').read(); assert s.count("sound.speakWord(phrase.text)") == 2 and s.count("sound.speakWord(choices[i])") == 1
s = s.replace("sound.speakWord(phrase.text)", "sound.speakWord(phraseClip(phrase.text))").replace("sound.speakWord(choices[i])", "sound.speakWord(phraseClip(choices[i]))"); open(f'{R}/{K}', 'w', encoding='utf8').write(s)
rep(R, K, "    if (phase === 'reading') {\n      readerRef.current?.next();\n      return;\n    }\n", """    if (phase === 'reading') {
      readerRef.current?.next();
      return;
    }
    if (phase === 'model') {
      // S-479: a tap skips the rest of the recorded sentence.
      modelRef.current = false;
      sound.stopSpeaking();
      finish('speak');
      return;
    }
""")
rep(R, K, "'Read the whole phrase. Tap the button when you are done.'", "`Read the whole ${noun}. Tap the button when you are done.`")
rep(R, K, "'The mic caught no words. Press SAY IT and read the phrase.'", "`The mic caught no words. Press SAY IT and read the ${noun}.`")
rep(R, K, "        if (miss.length === 0) {\n          finish('speak');", "        if (miss.length === 0) {\n          hearModel(); // S-479")
rep(R, K, "'Look at the amber words. Then read the whole phrase again.'", "`Look at the amber words. Then read the whole ${noun} again.`")
rep(R, K, "'One word was different. Look at the amber word and read the phrase again.'", "`One word was different. Look at the amber word and read the ${noun} again.`")
rep(R, K, "text-cyan-200\">Phrase · {lockLabel}</div>", "text-cyan-200\">{phrase.mark ? 'Sentence' : 'Phrase'} · {lockLabel}</div>")
rep(R, K, "            title=\"Hear the phrase. You still get crystals.\"\n            aria-label=\"Hear the phrase\"", "            title={`Hear the ${noun}. You still get crystals.`}\n            aria-label={`Hear the ${noun}`}")
rep(R, K, "              {w}\n            </button>\n          ))}", "              {shown[i] ?? w}\n            </button>\n          ))}")
s = open(f'{R}/{K}', encoding='utf8').read(); a = s.index("        <button\n          type=\"button\"\n          onClick={() => void sound.speakUI('rule.phrase.v1', PHRASE_LINE)}"); b = s.index("        </button>\n", a) + len("        </button>\n")
s = s[:a] + """        {lines.map((l) => (
          <button
            key={l.id}
            type="button"
            data-phrase-line={l.id}
            disabled={phase === 'model'}
            onClick={() => void sound.speakUI(l.id, l.line)}
            className="mt-1.5 inline-flex cursor-pointer items-start gap-1.5 text-left text-[11px] leading-snug text-purple-100/90 hover:text-white"
          >
            <Volume2 className="mt-0.5 h-3 w-3 shrink-0 text-cyan-300" />
            <span>
              {l.line}
              {spanishRules && <span className="block text-cyan-200/95">{l.es}</span>}
            </span>
          </button>
        ))}
""" + s[b:]; open(f'{R}/{K}', 'w', encoding='utf8').write(s)
rep(R, K, "phase === 'opening' ? 'WAIT...' : 'SAY IT'}", "phase === 'opening' ? 'WAIT...' : phase === 'model' ? 'LISTEN (TAP TO GO ON)' : 'SAY IT'}")
rep(R, K, "            listening ? 'border-rose-300 bg-rose-600 text-white' :", "            phase === 'model' ? 'border-cyan-300 bg-cyan-700 text-white' : listening ? 'border-rose-300 bg-rose-600 text-white' :")
rep(R, K, "          {listening && (\n            <span className=\"mt-1.5", "          {listening && phase !== 'model' && (\n            <span className=\"mt-1.5")
rep(R, K, "aria-label={`Phrase ${i + 1}`}", "aria-label={`${phrase.mark ? 'Sentence' : 'Phrase'} ${i + 1}`}")
G = 'src/components/RuneForgePanel.tsx'
rep(R, G, "      setFeedback(clean ? 'Smooth. That phrase counts as two words.' : r.revealed ? 'Forged. You will see it again.' : 'Forged. That phrase counts as two words.');", "      const noun = phrase.mark ? 'sentence' : 'phrase'; // S-479\n      setFeedback(clean ? `Smooth. That ${noun} counts as two words.` : r.revealed ? 'Forged. You will see it again.' : `Forged. That ${noun} counts as two words.`);")
rep(R, G, "import { PHRASE_WORDS, PhraseDeck } from '../lib/phraseCard'; // S-449", "import { PHRASE_WORDS, phraseClip, PhraseDeck } from '../lib/phraseCard'; // S-449, S-479")
rep(R, G, "onClick={() => sound.speakWord(r.word)}", "onClick={() => sound.speakWord(/\\s/.test(r.word) ? phraseClip(r.word) : r.word)} // S-479: a sentence plays its own clip")
print('S-479 applied')
