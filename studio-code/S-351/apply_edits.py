# S-351 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/game/CanvasBattleEngine.ts', "  private isCalmMotion(): boolean {\n    return (\n      this.focusMode ||\n      this.reducedMotion ||\n      (typeof window !== 'undefined' &&\n        Boolean(window.matchMedia?.('(prefers-reduced-motion: reduce)').matches))\n    );\n  }\n", "  // S-351: ask the browser for the reduced-motion setting once. The answer object stays up to date by itself.\n  private calmMotionQuery: MediaQueryList | null =\n    typeof window !== 'undefined' && typeof window.matchMedia === 'function'\n      ? window.matchMedia('(prefers-reduced-motion: reduce)')\n      : null;\n\n  private isCalmMotion(): boolean {\n    return this.focusMode || this.reducedMotion || Boolean(this.calmMotionQuery?.matches);\n  }\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
