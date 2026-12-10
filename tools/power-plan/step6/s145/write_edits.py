# Writes a studio-code edits file from chosen FIND/REPLACE pairs and proves it: applying them to BASE gives NEW.
# Usage: python3 -I write_edits.py BASE NEW STUDIO_PATH COMMIT OUT PAIRS_JSON   (PAIRS_JSON: [[find, replace, label], ...])
import sys, json
base, new, sp, commit, out, pj = sys.argv[1:7]
pairs = json.load(open(pj)); s = open(base).read()
for f, r, _ in pairs:
    assert s.count(f) == 1, f[:80]; s = s.replace(f, r)
assert s == open(new).read(), 'edits do not give NEW'
n = len(pairs)
o = [f'EDITS FOR {sp}  ({n} edit{"s" if n != 1 else ""})',
     f'Written and tested by Claude on Studio commit {commit}. Apply the edits in order. Each one says: find this text',
     '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
     'reorder. If any FIND text is not in the file, stop and tell Mr. Scott.', '']
for k, (f, r, lab) in enumerate(pairs, 1):
    o += [f'===== EDIT {k} of {n} ({lab}) =====', '----- FIND this exact text (it appears once; keep every space) -----', f,
          '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
open(out, 'w').write('\n'.join(o)); print(out, n, 'edits, verified')
