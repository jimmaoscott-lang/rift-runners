"""S-492 on a scratch Studio copy (Dec 27, Test 222): the light first sound of autonomy passes on the mic; a battle order or scout
report never covers a word that is being read; a
sentence's recorded clip is fetched when its card opens and can never play over the next word. Usage: python3 s492_patch.py STUDIO_COPY"""
import os, sys
R = sys.argv[1]
def rep(f, a, b):
    p = os.path.join(R, f); t = open(p, encoding='utf-8').read(); assert t.count(a) == 1, (f, t.count(a), a[:70]); open(p, 'w', encoding='utf-8').write(t.replace(a, b))
rep('src/lib/speech.ts', "    if (i === 0 && clipped) return ['θ', 'b', 'v', 'h'].includes(top) ? itself(q) : blur(q); // f: photo-, t: tele-\n",
"""    if (i === 0 && clipped) return ['θ', 'b', 'v', 'h'].includes(top) ? itself(q) : blur(q); // f: photo-, t: tele-
    // S-492: the first beat of autonomy is weak, so people say it lightly (uh-TON-uh-mee). Any relaxed vowel there is right.
    if (i === 0 && t === 'autonomy' && ['ə', 'ʌ', 'ɑ', 'ɝ', 'ɚ'].includes(top)) return itself(q);
""")
P = 'src/components/PhraseCard.tsx'
rep(P, """      if (doneRef.current) return;
      doneRef.current = true;
      onDone({ mode, tries, usedHelp, revealed });""", """      if (doneRef.current) return;
      doneRef.current = true;
      sound.stopSpeaking(); // S-492: a slow clip of this card never plays over the next word
      onDone({ mode, tries, usedHelp, revealed });""")
rep(P, """    if (canMic) speech.prepareMic();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phrase.id, canMic]);
""", """    if (canMic) speech.prepareMic();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phrase.id, canMic]);

  // S-492: the recorded sentence is fetched while the student reads, so it starts at once after a right read.
  useEffect(() => {
    if (phrase.mark) void sound.preloadWords([phraseClip(phrase.text)]);
  }, [phrase]);
""")
F = 'src/components/RuneForgePanel.tsx'
rep(F, "  const wordBusy = listening || tapCheck !== null || tries > 0 || phraseBusy; // S-449\n", """  // S-492: a word that has been up for 0.7 seconds is being read, so a card waits for it too (at most 12 seconds). Right after a
  // word is forged the next one is brand new, and that is when a waiting card opens.
  const [reading, setReading] = useState(false);
  useEffect(() => {
    setReading(false);
    const on = window.setTimeout(() => setReading(true), 700);
    const off = window.setTimeout(() => setReading(false), 12000);
    return () => {
      window.clearTimeout(on);
      window.clearTimeout(off);
    };
  }, [cur, phrase]);
  const wordBusy = listening || tapCheck !== null || tries > 0 || phraseBusy || reading; // S-449, S-492
""")
rep(F, "    setListening(true);\n    setMicReady(false);\n    setMicLevel(0);\n    setFeedbackTone('default');\n    setFeedback('Opening mic...');\n", "    setListening(true);\n    onWordBusy?.(true); // S-492: told at once, so a card that is due in this same moment waits and never covers an open mic\n    setMicReady(false);\n    setMicLevel(0);\n    setFeedbackTone('default');\n    setFeedback('Opening mic...');\n")
