# S-217 edits: (file, find, replace, note). Applied in order to a Studio copy.
EDITS = [
("src/App.tsx",
"import type { SkinId } from './data/skins';\n",
"import type { SkinId } from './data/skins';\nimport { cancelBattleLog, finishBattleLog, startBattleLog, startReportSender } from './lib/teacherReport';\n",
"Edit 1: add the import after the line `import type { SkinId } from './data/skins';`"),
("src/App.tsx",
"""  useEffect(() => {
    startShopOnLoad(progressRef.current.levelDifficultyStars);
  }, []);
""",
"""  useEffect(() => {
    startShopOnLoad(progressRef.current.levelDifficultyStars);
  }, []);

  // S-217: the teacher report sender: sends waiting records now, when the device comes back online, and on retries.
  useEffect(() => {
    startReportSender();
  }, []);
""",
"Edit 2: right after the S-213 back pay useEffect, add a second useEffect"),
("src/App.tsx",
"""    if (lv.isPlacement) {
      const initRun = createInitialPlacementRun();
      placementRunRef.current = initRun;
      setPlacementRun(initRun);
      setLastPlacementReport(null);
    } else {
      placementRunRef.current = null;
      setPlacementRun(null);
""",
"""    if (lv.isPlacement) {
      cancelBattleLog(); // S-217: Basic Training makes no level record
      const initRun = createInitialPlacementRun();
      placementRunRef.current = initRun;
      setPlacementRun(initRun);
      setLastPlacementReport(null);
    } else {
      startBattleLog(lv.id, battleDiff); // S-217: the teacher report log for this battle
      placementRunRef.current = null;
      setPlacementRun(null);
""",
"Edit 3: in the battle start, where Basic Training and levels split (`if (lv.isPlacement) { const initRun = ...`), add one line to each branch"),
("src/App.tsx",
"""            winsAfter
          );
        }

        sound.stopSpeaking();
        speech.stop();
""",
"""            winsAfter
          );
        }

        // S-217: the teacher report record for this level (src/lib/teacherReport.ts). Kept and sent only
        // when this device has a student code.
        if (!lv.isPlacement) {
          finishBattleLog({
            difficulty: countedDifficulty,
            win: res.win,
            stars: res.stars,
            waves: res.waves,
            anchor: res.anchor,
            words: forgeStatsRef.current.forged,
            firstTry: forgeStatsRef.current.firstTry,
            runes: forgeStatsRef.current.runes,
            runeFirst: forgeStatsRef.current.runeFirst,
            supports: buildAccommodationSnapshot(
              curProg.settings,
              speech.getAllVoiceProfiles(),
              speech.getAllWordVoiceOverrides()
            ),
            use: {
              slowBlendUsed: forgeStatsRef.current.slowBlendUsed,
              meaningTapped: forgeStatsRef.current.meaningTapped,
              voiceFitMatches: forgeStatsRef.current.voiceFitMatches,
              spanishFitMatches: forgeStatsRef.current.spanishFitMatches,
              tapChecks: forgeStatsRef.current.tapChecks,
              tapCheckRight: forgeStatsRef.current.tapCheckRight,
            },
          });
        }

        sound.stopSpeaking();
        speech.stop();
""",
"Edit 4: in onBattleEnd, right after the S-213 skin shop block (it ends with `winsAfter ); }`) and before `sound.stopSpeaking();`, add the S-217 block"),
# RuneForgePanel
("src/components/RuneForgePanel.tsx",
"__FIRST_IMPORT_LINE__",
None,
"Edit 1: add the import"),
("src/components/RuneForgePanel.tsx",
"""      const pattern = getWordPattern(cur, level.vowels[0]);
      onWordForged(pattern, firstClean, { ...st, practice: [...st.practice] });
""",
"""      const pattern = getWordPattern(cur, level.vowels[0]);
      // S-217: the teacher report log (which checker scored the word: the speech worker, Chrome, or a tap)
      logForgedWord({
        w: cur.w,
        pattern,
        kind: cur.kind,
        firstTry: firstClean,
        checker: mode === 'tap' ? 'tap' : lastCheckerRef.current,
      });
      onWordForged(pattern, firstClean, { ...st, practice: [...st.practice] });
""",
"Edit 2: in completeForge, before `onWordForged(pattern, firstClean, ...)`"),
("src/components/RuneForgePanel.tsx",
"""  const handleHearWord = () => {
    if (disabled || listening) return;
    setUsedHelp(true);
""",
"""  const handleHearWord = () => {
    if (disabled || listening) return;
    setUsedHelp(true);
    logHeardWord(cur.w); // S-217
""",
"Edit 3: handleHearWord"),
("src/components/RuneForgePanel.tsx",
"""  const handleHearWordSlow = () => {
    if (disabled || listening) return;
    setUsedHelp(true);
""",
"""  const handleHearWordSlow = () => {
    if (disabled || listening) return;
    setUsedHelp(true);
    logHeardWord(cur.w); // S-217
""",
"Edit 4: handleHearWordSlow"),
("src/components/RuneForgePanel.tsx",
"""    // Wrong choice: never lose crystals, teach with Sound Rule on first miss
    const nextTries = tries + 1;
""",
"""    // Wrong choice: never lose crystals, teach with Sound Rule on first miss
    logWrongPick(cur.w, picked); // S-217
    const nextTries = tries + 1;
""",
"Edit 5: handleForgeTap, the wrong choice branch"),
("src/components/RuneForgePanel.tsx",
"""      completeForge('speak', false);
      return;
    }
    const nextTries = tries + 1;
    setTries(nextTries);
    setSpeakTries((n) => n + 1);
""",
"""      completeForge('speak', false);
      return;
    }
    logWrongPick(cur.w, picked); // S-217
    const nextTries = tries + 1;
    setTries(nextTries);
    setSpeakTries((n) => n + 1);
""",
"Edit 6: handleTapCheckAnswer, the wrong sound branch"),
("src/components/RuneForgePanel.tsx",
"""    sound.duck(0);
    setListening(false);
    setMicReady(false);
    setMicLevel(0);
""",
"""    sound.duck(0);
    setListening(false);
    setMicReady(false);
    setMicLevel(0);
    if (res.engine === 'azure' || res.engine === 'chrome') lastCheckerRef.current = res.engine; // S-217
""",
"Edit 7: handleSpeak, right after the mic closes (`sound.duck(0); setListening(false); setMicReady(false); setMicLevel(0);`)"),
("src/components/RuneForgePanel.tsx",
"""  const practiceQueueRef = useRef<WordEntry[]>([]);
""",
"""  const practiceQueueRef = useRef<WordEntry[]>([]);
  const lastCheckerRef = useRef<'azure' | 'chrome'>('azure'); // S-217: the checker of the last read aloud
""",
"Edit 8: next to `const practiceQueueRef = useRef<WordEntry[]>([]);`"),
# RiftSealScreen
("src/components/RiftSealScreen.tsx",
"__FIRST_IMPORT_LINE__",
None,
"Edit 1: add the import"),
("src/components/RiftSealScreen.tsx",
"""        const speed = recordSealRead(seal.id, length, r);
""",
"""        const speed = recordSealRead(seal.id, length, r);
        logSealRead({ passage: seal.id, length, mode: 'aloud', right: r.wordsRight, total: r.wordsTotal, wcpm: r.wcpm }); // S-217
""",
"Edit 2: the read-aloud result, after `const speed = recordSealRead(seal.id, length, r);`"),
("src/components/RiftSealScreen.tsx",
"""      const result = sealTapResult(firstPickRight);
""",
"""      const result = sealTapResult(firstPickRight);
      logSealRead({ passage: seal.id, length, mode: 'tap', right: firstPickRight ? 1 : 0, total: 1, wcpm: null }); // S-217
""",
"Edit 3: the tap check, after `const result = sealTapResult(firstPickRight);`"),
]
IMPORTS = {
 "src/components/RuneForgePanel.tsx": "import { logForgedWord, logHeardWord, logWrongPick } from '../lib/teacherReport';\n",
 "src/components/RiftSealScreen.tsx": "import { logSealRead } from '../lib/teacherReport';\n",
}
