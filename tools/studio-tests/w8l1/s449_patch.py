"""S-449 (Claude, Dec 25): phrase cards in the Rune Forge, from Rift Edge. Applies after S-448. Usage: python3 s449_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [HERE, f'{REPO}/tools/battle-orders']
from rep import rep
import w8l1_orders as O
R = sys.argv[1]
rd = lambda n: open(f'{HERE}/{n}', encoding='utf8').read()
open(f'{R}/src/lib/phraseCard.ts', 'w', encoding='utf8').write(rd('phraseCard.lib.ts.txt'))
open(f'{R}/src/components/PhraseCard.tsx', 'w', encoding='utf8').write(rd('PhraseCard.tsx.txt'))
rows = ''.join(f"  {{ id: 'w8p{i:02d}', word: '{w}', text: '{p}', others: ['{o[0]}', '{o[1]}'] }},\n" for i, (_, w, p, o) in enumerate(O.PHRASES, 1))
open(f'{R}/src/data/phrases.ts', 'w', encoding='utf8').write(f"""// S-449 (Claude, Dec 25): the phrases of the phrase cards, by level (docs/W8-L1-ORDERS.md in the director's repo). word: the word of the
// level that is in the phrase; the phrase counts toward that word's Rift Lock. others: the two wrong phrases a student hears in tap
// mode. Each one changes a single word. Every phrase has its own recorded clip, named by its text.
// Do not add, drop or change a phrase without Claude.

export interface PhraseEntry {{
  id: string;
  word: string;
  text: string;
  others: [string, string];
}}

export const PHRASE_LINE = 'Read the words in one group, the way you would say them.';
export const PHRASE_LINE_ES = 'Lee las palabras juntas, en un solo grupo, como las dices al hablar.';

export const W8_L1_PHRASES: PhraseEntry[] = [
{rows}];

export const PHRASE_BANKS: Record<string, PhraseEntry[]> = {{
  'w8-l1': W8_L1_PHRASES,
}};
""")
F = 'src/components/RuneForgePanel.tsx'
rep(R, F, "import { isLatinPattern, latinCardOf } from '../data/latinWords'; // S-447\n", """import { isLatinPattern, latinCardOf } from '../data/latinWords'; // S-447
import { PHRASE_BANKS, type PhraseEntry } from '../data/phrases'; // S-449
import { PHRASE_WORDS, PhraseDeck } from '../lib/phraseCard'; // S-449
import { PhraseCard, type PhraseResult } from './PhraseCard'; // S-449
""")
rep(R, F, "  const [cur, setCur] = useState<WordEntry>(() => placementGuide?.forcedWord || level.realWords[0]);\n", """  const [cur, setCur] = useState<WordEntry>(() => placementGuide?.forcedWord || level.realWords[0]);
  // S-449: the phrase on the card, or null for a single word. cur is then the word of the level inside the phrase.
  const [phrase, setPhrase] = useState<PhraseEntry | null>(null);
  const [phraseBusy, setPhraseBusy] = useState(false);
  const phraseDeckRef = useRef(new PhraseDeck());
""")
rep(R, F, "  const wordBusy = listening || tapCheck !== null || tries > 0;\n", "  const wordBusy = listening || tapCheck !== null || tries > 0 || phraseBusy; // S-449\n")
rep(R, F, "    setCur(next);\n    setChoices(shuffle([next.w, next.options[0], next.options[1]]));\n", "    setCur(next);\n    setPhrase(null); // S-449\n    setChoices(shuffle([next.w, next.options[0], next.options[1]]));\n")
rep(R, F, """      // S-195: a missed word comes back 3 words later (Easy and Normal).
      next = comeback;
""", """      // S-195: a missed word comes back 3 words later (Easy and Normal).
      next = comeback;
    } else if (!pg && PHRASE_BANKS[level.id] && phraseDeckRef.current.due() && wordsLeftRef.current?.() !== PHRASE_WORDS) {
      // S-449: about 1 card in 4 is a phrase. With two words left before a wave it waits, so the last-word warning always shows. It leans toward the open locks the way a word does.
      const entryOf = (p: PhraseEntry) => level.realWords.find((w) => w.w === p.word);
      const picked = phraseDeckRef.current.take(
        PHRASE_BANKS[level.id].filter((p) => entryOf(p)),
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
      loadWordEntry(entryOf(picked)!);
      setPhrase(picked);
      return;
""")
rep(R, F, """      next = candidates[Math.floor(Math.random() * candidates.length)];
    }

    loadWordEntry(next);
""", """      next = candidates[Math.floor(Math.random() * candidates.length)];
    }

    phraseDeckRef.current.noteWord(); // S-449
    loadWordEntry(next);
""")
rep(R, F, "    comebackRef.current.clear();\n    spokenMissCountRef.current = {};\n", "    comebackRef.current.clear();\n    phraseDeckRef.current.reset(); // S-449\n    spokenMissCountRef.current = {};\n")
rep(R, F, "  const playtestMode: 'speak' | 'tap' = canUseMic ? 'speak' : 'tap';\n", """  // S-449: a phrase is done. It pays like two words of the same result, counts as two reads toward its word's lock and as two
  // pips of the Mega Forge streak.
  const phrasePay = (r: PhraseResult) => PHRASE_WORDS * calcPayout(r.mode, r);
  const completePhrase = (r: PhraseResult) => {
    if (!phrase) return;
    const clean = r.tries === 0 && !r.usedHelp && !r.revealed;
    let amount = phrasePay(r);
    const pips = clean ? streak + PHRASE_WORDS : 0;
    const mega = pips >= FORGE_CONFIG.megaPips;
    if (mega) amount += FORGE_CONFIG.mega;
    setStreak(mega ? pips - FORGE_CONFIG.megaPips : pips);
    const st = statsRef.current;
    st.forged += PHRASE_WORDS;
    st.crystals += amount;
    st.misses += r.tries;
    if (clean) st.firstTry += PHRASE_WORDS;
    if (r.usedHelp) st.help += 1;
    if (!clean && !st.practice.includes(cur.w)) st.practice.push(cur.w);
    setRecent((prev) =>
      [{ word: phrase.text, how: r.revealed ? 'shown' : r.usedHelp ? 'heard it first' : r.tries > 0 ? 'second try' : 'first try', amount }, ...prev].slice(0, 4)
    );
    onPay(amount);
    const pattern = getWordPattern(cur, level.vowels[0]);
    logForgedWord({ w: cur.w, pattern, kind: 'real', firstTry: clean, checker: r.mode === 'tap' ? 'tap' : 'azure' });
    for (let i = 0; i < PHRASE_WORDS; i++) onWordForged(pattern, clean, { ...st, practice: [...st.practice] });
    setFeedbackTone('default');
    if (mega) {
      setFeedback(`Mega Forge! Radiant light blasts every rift creature (+${FORGE_CONFIG.mega} crystals).`);
      sound.speakUI('forge.mega', 'Mega Forge! Light blasts the rift creatures.');
      onMegaForge();
    } else {
      sound.sfx(clean ? 'hit' : 'select');
      setFeedback(clean ? 'Smooth. That phrase counts as two words.' : r.revealed ? 'Forged. You will see it again.' : 'Forged. That phrase counts as two words.');
    }
    pickNextWord();
  };

  const playtestMode: 'speak' | 'tap' = canUseMic ? 'speak' : 'tap';
""")
rep(R, F, "  const handlePlaytestWord = (outcome: 'first' | 'second' | 'missed2') => {\n    if (disabled || listening) return;\n", """  const handlePlaytestWord = (outcome: 'first' | 'second' | 'missed2') => {
    if (disabled || listening) return;
    if (phrase) {
      completePhrase({ mode: playtestMode, tries: outcome === 'first' ? 0 : outcome === 'second' ? 1 : 2, usedHelp: false, revealed: outcome === 'missed2' }); // S-449
      return;
    }
""")
rep(R, F, "      if (disabled || ruleModal || voiceCheckModal || heatLeft > 0) return;\n", "      if (disabled || ruleModal || voiceCheckModal || heatLeft > 0 || phrase) return; // S-449: the phrase card has its own keys\n")
rep(R, F, """        <div data-tut="forge-controls" className="shrink-0">
""", """        <div data-tut="forge-controls" className="shrink-0">
        {phrase ? (
          <PhraseCard
            key={phrase.id}
            phrase={phrase}
            lockLabel={getPatternRule(getWordPattern(cur, level.vowels[0])).label}
            disabled={disabled || ruleModal !== null || voiceCheckModal !== null}
            heat={heatLeft > 0}
            micAllowed={canUseMic}
            speakFirst={settings.speakFirst}
            textSize={settings.textSize}
            spanishRules={settings.spanishRules}
            payFor={phrasePay}
            onBusy={setPhraseBusy}
            onFeedback={(line) => {
              setFeedbackTone('default');
              setFeedback(line);
            }}
            onDetail={setScoreDetail}
            onHelp={() => logHeardWord(cur.w)}
            onWrong={triggerOverheatIfSpamming}
            onDone={completePhrase}
          />
        ) : (
          <>
""")
rep(R, F, """              <span className="font-tabular text-xs">+{currentPayout(tapCheck ? 'speak' : 'tap')}</span>
            </button>
          </div>
        )}
        </div>
""", """              <span className="font-tabular text-xs">+{currentPayout(tapCheck ? 'speak' : 'tap')}</span>
            </button>
          </div>
        )}
          </>
        )}
        </div>
""")
rep(R, F, "  onWordBusy?: (busy: boolean) => void;", "  onWordBusy?: (busy: boolean) => void;\n  /** S-449: words left before the next wave, read at the moment a card is picked. */\n  wordsLeft?: () => number;")
rep(R, F, "  onWordBusy,\n", "  onWordBusy,\n  wordsLeft,\n")
rep(R, F, "  const phraseDeckRef = useRef(new PhraseDeck());\n", "  const phraseDeckRef = useRef(new PhraseDeck());\n  const wordsLeftRef = useRef(wordsLeft);\n  wordsLeftRef.current = wordsLeft;\n")
rep(R, 'src/App.tsx', "                  onWordBusy={setForgeWordBusy}\n", "                  onWordBusy={setForgeWordBusy}\n                  wordsLeft={() => engineRef.current?.wordsLeft() ?? 0}\n")
rep(R, 'src/game/CanvasBattleEngine.ts', "  public onWordRead(\n", "  /** S-449: words left before the next wave starts (0 during a wave). */\n  public wordsLeft(): number {\n    return this.phase === 'build' || this.phase === 'between' ? this.wordsUntilWave : 0;\n  }\n\n  public onWordRead(\n")
print('S-449 applied')
