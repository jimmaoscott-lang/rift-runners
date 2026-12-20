# S-343 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/game/sprites.ts', "function loadImage(url: string): Promise<HTMLImageElement> {\n  return new Promise((resolve, reject) => {\n    const img = new Image();\n    img.crossOrigin = 'anonymous';\n    img.onload = () => resolve(img);\n    img.onerror = (err) => reject(err);\n    img.src = assetUrl(url);\n  });\n}\n", "function loadImageOnce(url: string): Promise<HTMLImageElement> {\n  return new Promise((resolve, reject) => {\n    const img = new Image();\n    img.crossOrigin = 'anonymous';\n    img.onload = () => resolve(img);\n    img.onerror = (err) => reject(err);\n    img.src = assetUrl(url);\n  });\n}\n\n// S-343: a picture that fails to load (a dropped request on school Wi-Fi) is tried two more times.\nfunction loadImage(url: string): Promise<HTMLImageElement> {\n  const attempt = (left: number): Promise<HTMLImageElement> =>\n    loadImageOnce(url).catch((err) => {\n      if (left <= 0) throw err;\n      return new Promise<void>((r) => setTimeout(r, 700)).then(() => attempt(left - 1));\n    });\n  return attempt(2);\n}\n"), ('src/game/sprites.ts', "    return {\n      map: maps['w1-l1'],\n      maps,\n      sprites,\n    };\n  })();\n  return cachedPromise;\n}\n", "    return {\n      map: maps['w1-l1'],\n      maps,\n      sprites,\n    };\n  })();\n  // S-343: a failed load is not remembered, so the next battle tries again.\n  const started = cachedPromise;\n  started.catch(() => {\n    if (cachedPromise === started) cachedPromise = null;\n  });\n  return cachedPromise;\n}\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
