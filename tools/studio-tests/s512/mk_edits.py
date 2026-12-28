"""Writes a FIND and REPLACE edit file from two versions of one file. Each FIND is grown until it appears once in the old file.
Usage: python3 mk_edits.py OLD NEW STUDIO_PATH COMMIT OUT   (then it applies the edits to OLD and checks the result equals NEW)"""
import difflib, sys
old, new, spath, commit, out = sys.argv[1:6]
A = open(old).read().split('\n'); B = open(new).read().split('\n')
ops = [o for o in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if o[0] != 'equal']
text = '\n'.join(A); eds = []
for _, i1, i2, j1, j2 in ops:
    a, b = (i1 - 1 if j1 == j2 and i1 > 0 else i1), i2  # a pure removal keeps one line above it, so no empty line is left
    while True:
        find = '\n'.join(A[a:b])
        if find and text.count(find) == 1: break
        if a > 0: a -= 1
        elif b < len(A): b += 1
        if b < len(A) and text.count('\n'.join(A[a:b])) != 1 and b - i2 < i1 - a: b += 1
    eds.append((a, find, '\n'.join(A[a:i1] + B[j1:j2] + A[i2:b])))
H = [f"EDITS FOR {spath}  ({len(eds)} edits)", f"Written and tested by Claude on Studio commit {commit}. Apply the edits in order. Each one says: find this text",
     "(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not",
     "reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all the edits to the file at that",
     "commit gives exactly the file Claude tested.", ""]
cur = text
for n, (a, f, r) in enumerate(eds, 1):
    H += [f"===== EDIT {n} of {len(eds)} (near line {a + 1}) =====", "----- FIND this exact text (it appears once; keep every space) -----", f, "", "----- REPLACE it with this exact text -----", r, "", "----- END EDIT -----", ""]
    assert cur.count(f) == 1, n; cur = cur.replace(f, r)
assert cur == '\n'.join(B), 'edits do not give the new file'
open(out, 'w').write('\n'.join(H)); print(len(eds), 'edits, result equals the tested file')
