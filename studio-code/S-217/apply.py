import sys, re, importlib.util
spec = importlib.util.spec_from_file_location('e', sys.argv[2]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
root = sys.argv[1]
for f, old, new, note in m.EDITS:
    p = f"{root}/{f}"; s = open(p).read()
    if old == "__FIRST_IMPORT_LINE__":
        # insert after the last top-level import statement block
        idx = [mm.end() for mm in re.finditer(r"^import [^;]*;\n", s, re.M)][-1]
        s = s[:idx] + m.IMPORTS[f] + s[idx:]
    else:
        n = s.count(old)
        if n != 1: sys.exit(f"FAIL {f}: {note}: found {n} times")
        s = s.replace(old, new)
    open(p, 'w').write(s)
print("applied", len(m.EDITS))
