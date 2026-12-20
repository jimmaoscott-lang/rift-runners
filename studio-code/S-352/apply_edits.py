# S-352 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/game/CanvasBattleEngine.ts', '    this.callbacks.onSnapshot({\n      phase: this.phase,\n      crystals: this.crystals,\n', '    // S-352: build the battle numbers first, and tell the screen only when one of them changed.\n    const nextSnapshot: BattleSnapshot = {\n      phase: this.phase,\n      crystals: this.crystals,\n'), ('src/game/CanvasBattleEngine.ts', '      labels: [], // Health bars are rendered crisply in-canvas for zero lag\n    });\n  }\n', "      labels: [], // Health bars are rendered crisply in-canvas for zero lag\n    };\n    const signature = JSON.stringify(nextSnapshot);\n    if (signature === this.lastSnapshotSignature) return;\n    this.lastSnapshotSignature = signature;\n    this.callbacks.onSnapshot(nextSnapshot);\n  }\n\n  private lastSnapshotSignature = '';\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
