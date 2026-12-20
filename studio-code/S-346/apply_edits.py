# S-346 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/components/RuneForgePanel.tsx', '  const [listening, setListening] = useState(false);\n', '  const [listening, setListening] = useState(false);\n  // S-346: when the word changes or the Forge closes while the mic is open, the listen is cancelled\n  // and its result is dropped, so game sound comes back and the old word is never scored.\n  const curWordRef = useRef(cur.w);\n  curWordRef.current = cur.w;\n  const micOpenRef = useRef(false);\n  useEffect(() => {\n    return () => {\n      if (micOpenRef.current) {\n        micOpenRef.current = false;\n        speech.stop();\n        sound.duck(0);\n      }\n    };\n  }, [cur.w]);\n'), ('src/components/RuneForgePanel.tsx', "    setFeedback('Opening mic...');\n\n    const res = await speech.listen(\n", "    setFeedback('Opening mic...');\n    const startedWord = cur.w; // S-346\n    micOpenRef.current = true;\n\n    const res = await speech.listen(\n"), ('src/components/RuneForgePanel.tsx', "    if (res.engine === 'azure' || res.engine === 'chrome') lastCheckerRef.current = res.engine; // S-217\n", "    micOpenRef.current = false;\n    // S-346: the word changed while the mic was open. Drop this result.\n    if (curWordRef.current !== startedWord) return;\n    if (res.engine === 'azure' || res.engine === 'chrome') lastCheckerRef.current = res.engine; // S-217\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
