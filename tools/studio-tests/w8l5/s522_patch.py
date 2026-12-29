"""S-522 (Claude, Dec 29): story cards. Three new files (new/) and the Forge. A level gets story cards when src/data/stories.ts has a story
for it, so nothing shows until S-523. Applies to Studio 95635ad. Usage: python3 s522_patch.py ROOT"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
for f, d in (('stories.ts', 'src/data'), ('storyCard.ts', 'src/lib'), ('StoryCard.tsx', 'src/components')): shutil.copy(f'{HERE}/new/{f}', f'{R}/{d}/{f}')
G = 'src/components/RuneForgePanel.tsx'
rep(R, G, "import { PassageCard, type PassageResult } from './PassageCard'; // S-501\n", """import { PassageCard, type PassageResult } from './PassageCard'; // S-501
import { STORIES, type StoryPart } from '../data/stories'; // S-522
import { loadStoryPlace, nextStoryPlace, saveStoryPlace, STORY_WORDS, storyClip, StoryDeck, storyReads, type StoryResult, type StoryTurn } from '../lib/storyCard'; // S-522
import { StoryCard } from './StoryCard'; // S-522
""")
rep(R, G, "  passage?: PassageEntry;\n", "  passage?: PassageEntry;\n  /** S-522: a part of a story. Its title shows, and a tap plays the whole part. */\n  story?: StoryPart;\n")
rep(R, G, "  const passagePaidRef = useRef<PassageTurn | null>(null); // each read pays once\n", """  const passagePaidRef = useRef<PassageTurn | null>(null); // each read pays once
  // S-522: the part of the story on the card, or null. cur is then the word that names the part's Rift Lock.
  const [story, setStory] = useState<StoryTurn | null>(null);
  const storyDeckRef = useRef(new StoryDeck());
  const storyPaidRef = useRef<StoryTurn | null>(null); // each part pays once
""")
rep(R, G, "  }, [cur, phrase, passage]);\n", "  }, [cur, phrase, passage, story]);\n")
rep(R, G, "    setPassage(null); // S-501\n", "    setPassage(null); // S-501\n    setStory(null); // S-522\n")
rep(R, G, "    } else if (!pg && PASSAGE_BANKS[level.id] && passageDeckRef.current.due(wordsLeftRef.current?.())) {\n", """    } else if (!pg && STORIES[level.id] && storyDeckRef.current.due(wordsLeftRef.current?.())) {
      // S-522: the next part of the level's story. The parts come in order, so they do not lean toward the open locks.
      const turn = storyDeckRef.current.take(STORIES[level.id]);
      loadWordEntry(level.realWords.find((w) => w.w === turn.part.word) || level.realWords[0]);
      setStory(turn);
      return;
    } else if (!pg && PASSAGE_BANKS[level.id] && passageDeckRef.current.due(wordsLeftRef.current?.())) {
""")
rep(R, G, "    passageDeckRef.current.noteWord(); // S-501\n", "    passageDeckRef.current.noteWord(); // S-501\n    storyDeckRef.current.noteWord(); // S-522\n")
rep(R, G, "    passageDeckRef.current.reset(); // S-501\n", "    passageDeckRef.current.reset(); // S-501\n    storyDeckRef.current.reset(); // S-522\n")
rep(R, G, "  const playtestMode: 'speak' | 'tap' = canUseMic", """  // S-522: one part of the story is read and its question is answered. The part pays like four words of the same result, and a right
  // first answer like one more word read right. It counts as four or five reads (storyReads), so crystals a word stay the same as ever.
  const storyPay = (r: { mode: 'speak' | 'tap'; tries: number; usedHelp: boolean; revealed: boolean }) => STORY_WORDS * calcPayout(r.mode, r);
  const storyAnswerPay = calcPayout(canUseMic ? 'speak' : 'tap', { tries: 0, usedHelp: false, revealed: false });
  const completeStory = (r: StoryResult) => {
    if (!story || storyPaidRef.current === story) return;
    storyPaidRef.current = story;
    const p = story.part;
    saveStoryPlace(story.story, nextStoryPlace(story.story, loadStoryPlace(story.story)));
    const reads = storyReads(r);
    const clean = reads[0];
    let amount = storyPay(r) + (r.answerRight ? storyAnswerPay : 0);
    const pips = clean ? streak + reads.length : 0;
    const mega = pips >= FORGE_CONFIG.megaPips;
    if (mega) amount += FORGE_CONFIG.mega;
    setStreak(mega ? pips - FORGE_CONFIG.megaPips : pips);
    const st = statsRef.current;
    st.forged += reads.length;
    st.crystals += amount;
    st.misses += r.tries;
    st.firstTry += reads.filter(Boolean).length;
    if (r.usedHelp) st.help += 1;
    // Only words the student really missed go on the practice list, and only words of this level.
    for (const w of r.missedWords) if (level.realWords.some((e) => e.w === w) && !st.practice.includes(w)) st.practice.push(w);
    setRecent((prev) =>
      [
        { word: p.title, how: r.revealed ? 'shown' : r.usedHelp ? 'heard it first' : r.tries > 0 ? 'second try' : 'first try', amount, story: p },
        ...prev,
      ].slice(0, 4)
    );
    onPay(amount);
    const pattern = getWordPattern(cur, level.vowels[0]);
    const logWord = r.missedWords[0] || cur.w;
    if (r.usedHelp) logHeardWord(logWord);
    logForgedWord({ w: logWord, pattern, kind: 'real', firstTry: r.tries === 0, checker: r.mode === 'tap' ? 'tap' : 'azure' });
    // Saved like a Rift Seal read. A record holds one part: the first one of the battle (a first read aloud beats a tap answer).
    const tap = !r.score;
    const speed = r.score ? recordSealRead(p.id, 'passage', { wcpm: r.score.first.wcpm, wordsRight: r.score.first.right, wordsTotal: r.score.first.total }) : null;
    const was = passageLoggedRef.current;
    if (!was || (was.tap && !tap)) {
      passageLoggedRef.current = { id: p.id, tap };
      logSealRead(
        r.score
          ? { passage: p.id, length: 'passage', mode: 'aloud', right: r.score.first.right, total: r.score.first.total, wcpm: r.score.first.wcpm, missed: r.missedWords, cold: speed?.isFirst === true }
          : { passage: p.id, length: 'passage', mode: 'tap', right: r.answerRight ? 1 : 0, total: 1, wcpm: null }
      );
    }
    for (const ok of reads) onWordForged(pattern, ok, { ...st, practice: [...st.practice] });
    setFeedbackTone('default');
    const end = story.n === story.story.parts.length ? ' That was the last part of the story.' : ' The story goes on soon.';
    if (mega) {
      setFeedback(`Mega Forge! Radiant light blasts every rift creature (+${FORGE_CONFIG.mega} crystals).${end}`);
      sound.speakUI('forge.mega', 'Mega Forge! Light blasts the rift creatures.');
      onMegaForge();
    } else {
      sound.sfx(r.answerRight ? 'hit' : 'select');
      setFeedback(`${r.answerRight ? 'Right. That part counts as five words.' : 'Forged. That part counts as four words.'}${end}`);
    }
  };

  const playtestMode: 'speak' | 'tap' = canUseMic""")
rep(R, G, "    if (disabled || listening) return;\n    if (passage) {\n", """    if (disabled || listening) return;
    if (story) {
      completeStory({ mode: playtestMode, tries: outcome === 'first' ? 0 : outcome === 'second' ? 1 : 2, usedHelp: false, revealed: outcome === 'missed2', answerRight: outcome === 'first', score: null, missedWords: [] }); // S-522
      pickNextWord();
      return;
    }
    if (passage) {
""")
rep(R, G, "|| phrase || passage) return; // S-449, S-501: the phrase card and the passage card have their own keys", "|| phrase || passage || story) return; // S-449, S-501, S-522: these cards have their own keys")
rep(R, G, "        {passage ? (\n          <PassageCard\n", """        {story ? (
          <StoryCard
            key={`${story.part.id}-${story.startsOver}`}
            turn={story}
            lockLabel={level.lockNames?.[lockKeyFor(getWordPattern(cur, level.vowels[0]), level.lockGroups)]?.shortLabel || getPatternRule(getWordPattern(cur, level.vowels[0])).label}
            disabled={disabled || ruleModal !== null || voiceCheckModal !== null}
            heat={heatLeft > 0}
            micAllowed={canUseMic}
            speakFirst={settings.speakFirst}
            textSize={settings.textSize}
            spanishRules={settings.spanishRules}
            payFor={storyPay}
            answerPay={storyAnswerPay}
            onBusy={setPhraseBusy}
            onFeedback={(line) => {
              setFeedbackTone('default');
              setFeedback(line);
            }}
            onDetail={setScoreDetail}
            onWrong={triggerOverheatIfSpamming}
            onRead={completeStory}
            onNext={pickNextWord}
          />
        ) : passage ? (
          <PassageCard
""")
rep(R, G, "onClick={() => (r.passage ? sound", "onClick={() => (r.story ? sound.speakUI(storyClip(r.story.id), r.story.sentences.join(' ')) : r.passage ? sound")
rep(R, G, "S-501: a passage too\n", "S-501: a passage too. S-522: a part of a story too\n")
print('S-522 applied')
