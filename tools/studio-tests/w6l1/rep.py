# Shared helper for the W6-L1 World batch patch scripts: replace text that appears exactly once.
import sys
def rep(root, path, old, new):
    p = f"{root}/{path}"
    s = open(p, encoding='utf8').read()
    n = s.count(old)
    if n != 1:
        sys.exit(f"{path}: FIND appears {n} times: {old[:80]!r}")
    open(p, 'w', encoding='utf8').write(s.replace(old, new))
