# Fix round 3: write an exact FIND and REPLACE edits file (studio-code style) from a base file and a patched file,
# then prove it: apply the edits to the base text in order and check the result equals the patched file byte for byte.
# Usage: python3 -I make_edits.py BASE_FILE PATCHED_FILE STUDIO_PATH COMMIT OUT_TXT
import difflib, re, sys

base_p, new_p, studio_path, commit, out_p = sys.argv[1:6]
a = open(base_p).read().split('\n')
b = open(new_p).read().split('\n')
base_text = '\n'.join(a)

sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
ops = [op for op in sm.get_opcodes() if op[0] != 'equal']
# merge changes closer than 6 lines
groups = []
for op in ops:
    if groups and op[1] - groups[-1][-1][2] <= 6:
        groups[-1].append(op)
    else:
        groups.append([op])

edits = []
for g in groups:
    i1, i2 = g[0][1], g[-1][2]
    j1, j2 = g[0][3], g[-1][4]
    ctx = 3
    while True:
        s1, s2 = max(0, i1 - ctx), min(len(a), i2 + ctx)
        find = '\n'.join(a[s1:s2])
        if base_text.count(find) == 1 and find.strip():
            break
        ctx += 2
        if ctx > 60:
            sys.exit('could not make a unique FIND')
    rep = '\n'.join(a[s1:i1] + b[j1:j2] + a[i2:s2])
    # function name hint: nearest line above that looks like a declaration
    hint = ''
    for k in range(s1, -1, -1):
        if re.match(r'^(export )?(async )?(function|const|interface|type|class) |^  [a-zA-Z]+\(.*\) ?\{$|^  "[a-z]+": \{$', a[k]):
            hint = a[k].strip()[:80]
            break
    edits.append((s1 + 1, hint, find, rep))

# prove it
txt = base_text
for _, _, f, r in edits:
    assert txt.count(f) == 1, 'FIND not unique while applying'
    txt = txt.replace(f, r)
assert txt == '\n'.join(b), 'applying the edits does not give the patched file'

n = len(edits)
out = [f'EDITS FOR {studio_path}  ({n} edit{"s" if n != 1 else ""})',
       f'Written and tested by Claude on Studio commit {commit}. Apply the edits in order. Each one says: find this text',
       '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
       f'reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {n} edits to the file at that',
       'commit gives exactly the file Claude tested.', '']
for k, (line, hint, f, r) in enumerate(edits, 1):
    out.append(f'===== EDIT {k} of {n} (near line {line}{"; inside: " + hint if hint else ""}) =====')
    out.append('----- FIND this exact text (it appears once; keep every space) -----')
    out.append(f)
    out.append('----- REPLACE it with this exact text -----')
    out.append(r)
    out.append('----- END EDIT -----')
    out.append('')
open(out_p, 'w').write('\n'.join(out))
print(out_p, n, 'edits, verified')
