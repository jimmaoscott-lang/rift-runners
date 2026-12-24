"""Writes studio-code/S-##/<file>.edits.txt from a base Studio file and the changed file, one edit per changed block,
and checks that applying the edits to the base gives the changed file exactly.
Usage: python3 -I make_edits.py BASE_DIR NEW_DIR OUT_DIR COMMIT_NOTE relpath [relpath ...]"""
import sys, os, difflib
base_dir, new_dir, out_dir, note = sys.argv[1:5]
for rel in sys.argv[5:]:
    a = open(os.path.join(base_dir, rel)).read().split('\n'); b = open(os.path.join(new_dir, rel)).read().split('\n')
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    edits = []
    for tag, i1, i2, j1, j2 in ops:
        # A pure insertion needs only the line before it when that line is unique, so two prompts that add lines next to each
        # other can run in either order (Dec 24, S-413 and S-416).
        solo = tag == 'insert' and i1 > 0 and len(a[i1 - 1].strip()) > 12 and '\n'.join(a).count(a[i1 - 1]) == 1
        ctx = 1
        while True:
            s, e = (i1 - 1, i1) if solo else (max(0, i1 - ctx), min(len(a), i2 + ctx))
            find = '\n'.join(a[s:e])
            if '\n'.join(a).count(find) == 1 and find.strip(): break
            ctx += 1
        rep = '\n'.join(a[s:i1] + b[j1:j2] + a[i2:e])
        edits.append((s + 1, find, rep))
    text = '\n'.join(a)
    for _, f, r in edits:
        assert text.count(f) == 1, (rel, f[:80]); text = text.replace(f, r)
    assert text == '\n'.join(b), rel
    name = os.path.basename(rel)
    out = [f"EDITS FOR {rel}  ({len(edits)} edit{'s' if len(edits) > 1 else ''})",
           f"Written and tested by Claude on Studio commit {note}. Apply the edits in order. Each one says: find this text",
           "(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not",
           f"reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {len(edits)} edits to the file at that",
           "commit gives exactly the file Claude tested.", ""]
    for k, (line, f, r) in enumerate(edits, 1):
        out += [f"===== EDIT {k} of {len(edits)} (near line {line}) =====",
                "----- FIND this exact text (it appears once; keep every space) -----", f,
                "----- REPLACE it with this exact text -----", r, "----- END -----", ""]
    open(os.path.join(out_dir, name + '.edits.txt'), 'w').write('\n'.join(out))
    print(rel, len(edits), 'edits, applies cleanly')
