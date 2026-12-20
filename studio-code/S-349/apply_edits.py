# S-349 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/components/ResultsScreen.tsx', '        {result.win &&\n          result.bonusTotal &&\n          result.bonusTotal > 0 &&\n', '        {result.win &&\n          (result.bonusTotal ?? 0) > 0 &&\n')]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
