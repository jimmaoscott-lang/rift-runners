# S-347 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/lib/audio.ts', "  private async checkStaticTtsCache(id: string, voiceName: string): Promise<string | null> {\n    const safeId = id.replace(/[^a-zA-Z0-9_-]/g, '_').slice(0, 64);\n    const base = assetUrl(`/assets/audio/tts-cache/${encodeURIComponent(voiceName)}_${encodeURIComponent(safeId)}`);\n    for (const ext of ['mp3', 'wav']) {\n      const staticPath = `${base}.${ext}`;\n      try {\n        const head = await fetch(staticPath, { method: 'HEAD' });\n        if (head.ok && head.headers.get('content-type')?.includes('audio')) {\n          return staticPath;\n        }\n      } catch {\n        // try next extension\n      }\n    }\n    return null;\n  }\n", "  // S-347: remember the answer for each line, so a line with no saved clip is looked up once, not on every tap.\n  private staticTtsFound = new Map<string, string | null>();\n\n  private async checkStaticTtsCache(id: string, voiceName: string): Promise<string | null> {\n    const key = `${voiceName}|${id}`;\n    if (this.staticTtsFound.has(key)) return this.staticTtsFound.get(key) ?? null;\n    const safeId = id.replace(/[^a-zA-Z0-9_-]/g, '_').slice(0, 64);\n    const base = assetUrl(`/assets/audio/tts-cache/${encodeURIComponent(voiceName)}_${encodeURIComponent(safeId)}`);\n    let requestFailed = false;\n    for (const ext of ['mp3', 'wav']) {\n      const staticPath = `${base}.${ext}`;\n      try {\n        const head = await fetch(staticPath, { method: 'HEAD' });\n        if (head.ok && head.headers.get('content-type')?.includes('audio')) {\n          this.staticTtsFound.set(key, staticPath);\n          return staticPath;\n        }\n      } catch {\n        // try next extension\n        requestFailed = true;\n      }\n    }\n    // A request that failed (offline) is not remembered, so the line is looked up again next time.\n    if (!requestFailed) this.staticTtsFound.set(key, null);\n    return null;\n  }\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
