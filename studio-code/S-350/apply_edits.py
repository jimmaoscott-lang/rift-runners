# S-350 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/App.tsx', "      if (tutorialIdx !== null) return;\n      if (ev.key === 'Escape') {\n        if (snap.buildSel || snap.selectedDef) {\n", "      if (tutorialIdx !== null) return;\n      // S-350: no battle shortcut with Ctrl, Alt or the search key held (Ctrl+S is the browser's), or behind a card.\n      if (ev.ctrlKey || ev.metaKey || ev.altKey) return;\n      if (ellOpen || killCapTipOpen || activeOrder || activeScout) return;\n      if (ev.key === 'Escape') {\n        if (snap.buildSel || snap.selectedDef) {\n"), ('src/App.tsx', '    tutorialIdx,\n    snap.buildSel,\n    snap.selectedDef,\n    snap.paused,\n  ]);\n', '    tutorialIdx,\n    ellOpen,\n    killCapTipOpen,\n    activeOrder,\n    activeScout,\n    snap.buildSel,\n    snap.selectedDef,\n    snap.paused,\n  ]);\n')]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
