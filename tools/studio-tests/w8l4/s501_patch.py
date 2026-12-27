"""S-501 (Claude, Dec 27): passage cards. Three new files (new/), two small changes in phraseCard.ts and the Forge. A level gets passage
cards when src/data/passages.ts has a bank for it, so nothing shows until S-502. Apply after S-500. Usage: python3 s501_patch.py ROOT"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
for f, d in (('passages.ts', 'src/data'), ('passageCard.ts', 'src/lib'), ('PassageCard.tsx', 'src/components')): shutil.copy(f'{HERE}/new/{f}', f'{R}/{d}/{f}')
C = 'src/lib/phraseCard.ts'
rep(R, C, "  private loud = 0; // S-463: the reader's own loudness\n", """  private loud = 0; // S-463: the reader's own loudness

  /** S-501: a passage card waits longer than a phrase card. */
  constructor(private quietMs: number = PHRASE_QUIET_MS) {}

  /** S-501: the next sentence of a passage begins. The quiet is counted again from its first voice; the room and the voice stay learned. */
  nextSentence(): void {
    this.lastVoice = 0;
  }
""")
rep(R, C, "now - this.lastVoice >= PHRASE_QUIET_MS)", "now - this.lastVoice >= this.quietMs)")
G = 'src/components/RuneForgePanel.tsx'
rep(R, G, "import { PhraseCard, type PhraseResult } from './PhraseCard'; // S-449\n", """import { PhraseCard, type PhraseResult } from './PhraseCard'; // S-449
import { PASSAGE_BANKS, type PassageEntry } from '../data/passages'; // S-501
import { PASSAGE_WORDS, passageClip, PassageDeck, type PassageTurn } from '../lib/passageCard'; // S-501
import { recordSealRead } from '../lib/sealReading'; // S-501
import { PassageCard, type PassageResult } from './PassageCard'; // S-501
""")
s = open(f'{R}/{G}', encoding='utf8').read(); i = s.index("logForgedWord"); j = s.index("}", i); assert "teacherReport'" in s[j:j + 60], s[i - 80:j + 60]
rep(R, G, s[s.rindex('import', 0, i):j + 1], s[s.rindex('import', 0, i):j].rstrip().rstrip(',') + ', logSealRead }')
rep(R, G, "  const phraseDeckRef = useRef(new PhraseDeck());\n", """  const phraseDeckRef = useRef(new PhraseDeck());
  // S-501: the passage on the card, or null. cur is then the word that names the passage's Rift Lock.
  const [passage, setPassage] = useState<PassageTurn | null>(null);
  const passageDeckRef = useRef(new PassageDeck());
  const passageLoggedRef = useRef<{ id: string; tap: boolean } | null>(null);
  const passagePaidRef = useRef<PassageTurn | null>(null); // each read pays once
""")
rep(R, G, "  }, [cur, phrase]);\n", "  }, [cur, phrase, passage]);\n")
rep(R, G, "    setPhrase(null); // S-449\n", "    setPhrase(null); // S-449\n    setPassage(null); // S-501\n")
rep(R, G, "    } else if (!pg && PHRASE_BANKS[level.id] && phraseDeckRef", """    } else if (!pg && PASSAGE_BANKS[level.id] && passageDeckRef.current.due(wordsLeftRef.current?.())) {
      // S-501: about 1 card in 4 is a read of a passage. A new passage leans toward the open locks the way a word does.
      const entryOf = (p: PassageEntry) => level.realWords.find((w) => w.w === p.word);
      const turn = passageDeckRef.current.take(
        PASSAGE_BANKS[level.id].filter((p) => entryOf(p)),
        (list) => {
          const keep = focusCandidates(
            list.map((p) => entryOf(p)!),
            unlockedPatternsRef.current,
            lockMissesRef.current,
            level.vowels.length,
            difficultyRef.current,
            (w) => lockKeyFor(getWordPattern(w, level.vowels[0]), level.lockGroups),
            Math.random
          );
          return list.filter((p) => keep.some((w) => w.w === p.word));
        }
      )!;
      loadWordEntry(entryOf(turn.passage)!);
      setPassage(turn);
      return;
    } else if (!pg && PHRASE_BANKS[level.id] && phraseDeckRef""")
rep(R, G, "    phraseDeckRef.current.noteWord(); // S-449\n", "    phraseDeckRef.current.noteWord(); // S-449\n    passageDeckRef.current.noteWord(); // S-501\n")
rep(R, G, "    phraseDeckRef.current.reset(); // S-449\n", "    phraseDeckRef.current.reset(); // S-449\n    passageDeckRef.current.reset(); // S-501\n    passageLoggedRef.current = null;\n")
rep(R, G, "  const playtestMode: 'speak' | 'tap' = canUseMic", """  // S-501: one read of a passage is right. It pays like three words of the same result, counts as three reads toward its lock and as
  // three pips of the Mega Forge streak. The card asks for the next word itself, because it can stay up to show the student's gain.
  const passagePay = (r: { mode: 'speak' | 'tap'; tries: number; usedHelp: boolean; revealed: boolean }) => PASSAGE_WORDS * calcPayout(r.mode, r);
  const completePassage = (r: PassageResult) => {
    if (!passage || passagePaidRef.current === passage) return;
    passagePaidRef.current = passage;
    const p = passage.passage;
    passageDeckRef.current.done(r.score);
    const clean = r.tries === 0 && !r.usedHelp && !r.revealed;
    let amount = passagePay(r);
    const pips = clean ? streak + PASSAGE_WORDS : 0;
    const mega = pips >= FORGE_CONFIG.megaPips;
    if (mega) amount += FORGE_CONFIG.mega;
    setStreak(mega ? pips - FORGE_CONFIG.megaPips : pips);
    const st = statsRef.current;
    st.forged += PASSAGE_WORDS;
    st.crystals += amount;
    st.misses += r.tries;
    if (clean) st.firstTry += PASSAGE_WORDS;
    if (r.usedHelp) st.help += 1;
    // Only words the student really missed go on the practice list, and only words of this level.
    for (const w of r.missedWords) if (level.realWords.some((e) => e.w === w) && !st.practice.includes(w)) st.practice.push(w);
    setRecent((prev) =>
      [
        { word: `${p.sentences[0].split(' ').slice(0, 4).join(' ')}...`, how: r.revealed ? 'shown' : r.usedHelp ? 'heard it first' : r.tries > 0 ? 'second try' : 'first try', amount, passage: p },
        ...prev,
      ].slice(0, 4)
    );
    onPay(amount);
    const pattern = getWordPattern(cur, level.vowels[0]);
    const logWord = r.missedWords[0] || cur.w;
    if (r.usedHelp) logHeardWord(logWord);
    logForgedWord({ w: logWord, pattern, kind: 'real', firstTry: r.tries === 0, checker: r.mode === 'tap' ? 'tap' : 'azure' });
    // Saved like a Rift Seal read. A record holds one passage: the first one of the battle (a first read aloud beats a tap read).
    const tap = r.mode === 'tap';
    const speed = r.score ? recordSealRead(p.id, 'passage', { wcpm: r.score.first.wcpm, wordsRight: r.score.first.right, wordsTotal: r.score.first.total }) : null;
    const was = passageLoggedRef.current;
    if (!was || was.id === p.id || (was.tap && !tap)) {
      passageLoggedRef.current = { id: p.id, tap };
      logSealRead(
        r.score
          ? { passage: p.id, length: 'passage', mode: 'aloud', right: r.score.first.right, total: r.score.first.total, wcpm: r.score.first.wcpm, missed: r.missedWords, cold: speed?.isFirst === true }
          : { passage: p.id, length: 'passage', mode: 'tap', right: r.tries === 0 ? 1 : 0, total: 1, wcpm: null }
      );
    }
    for (let i = 0; i < PASSAGE_WORDS; i++) onWordForged(pattern, clean, { ...st, practice: [...st.practice] });
    setFeedbackTone('default');
    if (mega) {
      setFeedback(`Mega Forge! Radiant light blasts every rift creature (+${FORGE_CONFIG.mega} crystals).`);
      sound.speakUI('forge.mega', 'Mega Forge! Light blasts the rift creatures.');
      onMegaForge();
    } else {
      sound.sfx(clean ? 'hit' : 'select');
      setFeedback(clean ? 'Smooth. That read counts as three words.' : 'Forged. That read counts as three words.');
    }
  };

  const playtestMode: 'speak' | 'tap' = canUseMic""")
rep(R, G, "    if (disabled || listening) return;\n    if (phrase) {\n", """    if (disabled || listening) return;
    if (passage) {
      completePassage({ mode: playtestMode, tries: outcome === 'first' ? 0 : outcome === 'second' ? 1 : 2, usedHelp: false, revealed: outcome === 'missed2', score: null, missedWords: [] }); // S-501
      pickNextWord();
      return;
    }
    if (phrase) {
""")
rep(R, G, "heatLeft > 0 || phrase) return; // S-449: the phrase card has its own keys", "heatLeft > 0 || phrase || passage) return; // S-449, S-501: the phrase card and the passage card have their own keys")
rep(R, G, "        {phrase ? (\n          <PhraseCard\n", """        {passage ? (
          <PassageCard
            key={`${passage.passage.id}-${passage.read}`}
            turn={passage}
            lockLabel={level.lockNames?.[lockKeyFor(getWordPattern(cur, level.vowels[0]), level.lockGroups)]?.shortLabel || getPatternRule(getWordPattern(cur, level.vowels[0])).label}
            disabled={disabled || ruleModal !== null || voiceCheckModal !== null}
            heat={heatLeft > 0}
            micAllowed={canUseMic}
            speakFirst={settings.speakFirst}
            textSize={settings.textSize}
            spanishRules={settings.spanishRules}
            payFor={passagePay}
            onBusy={setPhraseBusy}
            onFeedback={(line) => {
              setFeedbackTone('default');
              setFeedback(line);
            }}
            onDetail={setScoreDetail}
            onWrong={triggerOverheatIfSpamming}
            onRead={completePassage}
            onNext={pickNextWord}
          />
        ) : phrase ? (
          <PhraseCard
""")
rep(R, G, "  how: string;\n  amount: number;\n}\n", "  how: string;\n  amount: number;\n  /** S-501: a passage. Its first words show, and a tap plays the whole passage. */\n  passage?: PassageEntry;\n}\n")
rep(R, G, "onClick={() => sound.speakWord(/\\s/.test(r.word) ? phraseClip(r.word) : r.word)} // S-479: a sentence plays its own clip", "onClick={() => (r.passage ? sound.speakUI(passageClip(r.passage.id), r.passage.sentences.join(' ')) : sound.speakWord(/\\s/.test(r.word) ? phraseClip(r.word) : r.word))} // S-479: a sentence plays its own clip. S-501: a passage too")
print('S-501 applied')
