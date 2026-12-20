# S-344 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/game/CanvasBattleEngine.ts', '  private loop = (ts: number) => {\n    if (this.disposed || this.loopFrozen) return;\n    this.rafId = requestAnimationFrame(this.loop);\n\n    const rawDt = Math.min(0.05, Math.max(0.001, (ts - this.lastTs) / 1000));\n', "  // S-344: an error inside one frame must not freeze the battle with no message.\n  private loopErrorCount = 0;\n  private loopErrorToastAt = 0;\n\n  private loop = (ts: number) => {\n    if (this.disposed || this.loopFrozen) return;\n    this.rafId = requestAnimationFrame(this.loop);\n    try {\n      this.loopStep(ts);\n      this.loopErrorCount = 0;\n    } catch (err) {\n      this.loopErrorCount += 1;\n      if (this.loopErrorCount === 1) console.error('Battle loop error', err);\n      // A throw in the middle of drawing leaves saved canvas state behind. Start the next frame clean.\n      try {\n        this.handleResize();\n      } catch {\n        // ignore\n      }\n      // About half a second of failed frames in a row: tell the student how to get out. Repeat while it lasts.\n      if (this.loopErrorCount >= 30 && ts - this.loopErrorToastAt > 5000) {\n        this.loopErrorToastAt = ts;\n        this.callbacks.onToast('Something went wrong in this battle. Press Stop, then start the level again.');\n      }\n    }\n  };\n\n  private loopStep = (ts: number) => {\n    const rawDt = Math.min(0.05, Math.max(0.001, (ts - this.lastTs) / 1000));\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
