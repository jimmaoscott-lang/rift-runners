# S-345 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
# Run: python3 apply_edits.py PATH_TO_STUDIO
EDITS = [('src/lib/speech.ts', "        } catch {\n          if (chromeMatched && word.kind !== 'rune') {\n            finish({ outcome: 'match', engine: 'chrome', heard: chromeHeard.join(', '), note: 'Chrome timeout backup' });\n", "        } catch {\n          // S-345: a request that fails or times out (Wi-Fi drop, scorer down) counts like a server error.\n          // Two in a row rest the scorer for 30 seconds, so the next words do not each wait on it.\n          this.azureFailures++;\n          if (this.azureFailures >= 2) {\n            this.azureCooldownUntil = performance.now() + 30000;\n            this.azureFailures = 0;\n          }\n          if (chromeMatched && word.kind !== 'rune') {\n            finish({ outcome: 'match', engine: 'chrome', heard: chromeHeard.join(', '), note: 'Chrome timeout backup' });\n")]

if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        p = f"{root}/{f}"
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, s.count(a), a[:60])
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
    print("applied", len(EDITS))
