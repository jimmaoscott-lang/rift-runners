# patch_locks.py ROOT: W5-L5 brief (Dec 17, Claude). Scratch only. Locks by sound on one level: the scratch lockKeyFor reads
# an optional map from globalThis.__LOCK_GROUPS (set by setup.mts for w5-l5): ore and oar count toward or, ir and ur toward
# er, are toward air. Stage 2 writes the real per-level rule (a lockGroups field on the level).
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'src/lib/lockRule.ts'
s = p.read_text()
old = "  return (pattern === 'ea_short' ? 'ea' : pattern) as PatternKey;"
assert s.count(old) == 1
s = s.replace(old, "  const g = (globalThis as any).__LOCK_GROUPS as Record<string, string> | undefined;\n  if (g && g[pattern]) return g[pattern] as PatternKey;\n" + old)
p.write_text(s); print('patched')
