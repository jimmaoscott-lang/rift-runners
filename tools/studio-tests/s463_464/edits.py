"""Shared by the S-463 and S-464 patch scripts: apply (find, replace) pairs to a Studio copy and write the .edits.txt file for studio-code.
Each find must appear exactly once."""
import os, sys
def apply(root, rel, pairs, out_dir=None, base='7c82bbf'):
    p = os.path.join(root, rel); s = open(p, encoding='utf8').read(); src = s
    for old, new in pairs:
        n = s.count(old)
        if n != 1: sys.exit(f"{rel}: FIND appears {n} times: {old[:90]!r}")
        s = s.replace(old, new)
    open(p, 'w', encoding='utf8').write(s)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True); k = len(pairs)
        t = [f"EDITS FOR {rel}  ({k} edits)",
             f"Written and tested by Claude on Studio commit {base}. Apply the edits in order. Each one says: find this text",
             "(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not",
             f"reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {k} edits to the file at that",
             "commit gives exactly the file Claude tested.", ""]
        for i, (old, new) in enumerate(pairs):
            line = src[:src.index(old.split('\n')[0])].count('\n') + 1 if old.split('\n')[0] in src else 0
            t += [f"===== EDIT {i + 1} of {k} (near line {line}) =====", "----- FIND this exact text (it appears once; keep every space) -----", old,
                  "----- REPLACE it with this exact text -----", new, "----- END EDIT -----", ""]
        open(os.path.join(out_dir, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf8').write('\n'.join(t))
    print(rel, len(pairs), 'edits')
