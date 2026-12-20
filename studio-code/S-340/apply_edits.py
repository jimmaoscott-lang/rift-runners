# S-340 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/components/RiftScanScreen.tsx', '  const [forceTapForWord, setForceTapForWord] = useState(false);\n', '  const [forceTapForWord, setForceTapForWord] = useState(false);\n  // S-340: how many times the mic gave no usable answer on this word. At 2 the tap choices show.\n  const againCountRef = useRef(0);\n'), ('src/components/RiftScanScreen.tsx', '    setForceTapForWord(false);\n    setSelectedWordChoiceIdx(null);\n    setAgainNotice(false);\n', '    setForceTapForWord(false);\n    againCountRef.current = 0;\n    setSelectedWordChoiceIdx(null);\n    setAgainNotice(false);\n'), ('src/components/RiftScanScreen.tsx', "      } else if (out === 'again') {\n        sound.sfx('tap');\n        setAgainNotice(true);\n      } else {", "      } else if (out === 'again') {\n        sound.sfx('tap');\n        againCountRef.current += 1;\n        if (againCountRef.current >= 2) {\n          // S-340: speech is never required. After two tries with no usable answer, show the tap choices.\n          setForceTapForWord(true);\n        } else {\n          setAgainNotice(true);\n        }\n      } else {")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
