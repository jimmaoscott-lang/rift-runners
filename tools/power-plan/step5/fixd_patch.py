#!/usr/bin/env python3
"""Power Plan step 5 (Dec 9, 2026): put fix D and Piercing Rail pierce 3 into the real game, in a scratch copy.

Usage: fixd_patch.py ROOT   (scratch copy of rift-runners-studio, never the real clone)

1. src/data/level1.ts: every built tower number the Lab's buildPowerPlanDefenders(true) cut with fix D
   (range over 8.6, damage divided by the reach ratio) gets the cut value, rounded to 0.1. Piercing Rail
   pierceCount 4 becomes 3 and its card text says 3. Values were read from Studio b21e770 with diffD.mts.
2. src/balance/planned/plannedLevels.ts: buildPowerPlanDefenders stops cutting built towers (they now carry
   D in the game data), so the Power Plan does not count D twice.
Fails loudly if any anchor is missing.
"""
import sys
root = sys.argv[1]
p = f'{root}/src/data/level1.ts'; s = open(p).read()
# (tower block start, old text, new text): each old text must appear once inside its tower's block
EDITS = [
    ('archer', "{ dmg: 15, range: 8.8, rate: 1.3 },", "{ dmg: 14.5, range: 8.8, rate: 1.3 },"),
    ('archer', "stats: { dmg: 32, range: 11.8, rate: 0.85 },", "stats: { dmg: 20.8, range: 11.8, rate: 0.85 },"),
    ('archer', "stats: { dmg: 11, range: 9.2, rate: 1.45, multi: 3 },", "stats: { dmg: 10, range: 9.2, rate: 1.45, multi: 3 },"),
    ('ember', "stats: { dmg: 50, ", "stats: { dmg: 36.5, "),
    ('tesla', "stats: { dmg: 31, ", "stats: { dmg: 30, "),
    ('tesla', "stats: { dmg: 25, ", "stats: { dmg: 22.7, "),
    ('rail', "{ dmg: 28.9, range: 9.6,", "{ dmg: 24.7, range: 9.6,"),
    ('rail', "{ dmg: 39.9, range: 10.6,", "{ dmg: 29.9, range: 10.6,"),
    ('rail', "punches through up to 4 enemies in a line.", "punches through up to 3 enemies in a line."),
    ('rail', "stats: { dmg: 52.7, range: 11.8, rate: 0.92, armorPierce: true, pierceCount: 4 },",
             "stats: { dmg: 34.3, range: 11.8, rate: 0.92, armorPierce: true, pierceCount: 3 },"),
    ('rail', "stats: { dmg: 69.7, ", "stats: { dmg: 49.7, "),
]
for tower, old, new in EDITS:
    start = s.index(f"\n  {tower}: {{\n    id: '{tower}',")
    end = s.index("\n  },\n  ", start + 10)  # end of this tower's block
    end = s.index("\n    id: '", end)  # next tower's id line
    block = s[start:end]
    assert block.count(old) == 1, (tower, old, block.count(old))
    s = s[:start] + block.replace(old, new) + s[end:]
open(p, 'w').write(s)

p = f'{root}/src/balance/planned/plannedLevels.ts'; s = open(p).read()
old_doc = """/**
 * Builds a fresh Lab-only defender map combining built towers (with Fix D applied
 * to towers with range > 8.6, plus Piercing Rail pierceCount 3 per w4_patch.py)
 * and planned towers (already sized with time-in-reach, never cut again).
 * Never mutates the game's DEFENDERS object.
 */"""
new_doc = """/**
 * Builds a fresh Lab-only defender map combining built towers and planned towers
 * (already sized with time-in-reach, never cut again).
 * Never mutates the game's DEFENDERS object.
 * Power Plan step 5 (Dec 9, 2026, S-142): Fix D and Piercing Rail pierceCount 3 now live in the
 * game's own DEFENDERS numbers, so built towers are copied as they are. applyFixD is kept so callers
 * do not change; it no longer cuts anything (cutting again would count D twice).
 */"""
assert s.count(old_doc) == 1
s = s.replace(old_doc, new_doc)
old_lv = """    const levels = src.levels.map((l) => {
      const copy = { ...l };
      if (applyFixD && copy.range && copy.range > 8.6 && copy.dmg != null) {
        copy.dmg = copy.dmg / reachRatio(copy.range);
      }
      return copy;
    }) as [typeof src.levels[0], typeof src.levels[1], typeof src.levels[2]];

    const cloneSpec = (sk: 'a' | 'b') => {
      const sp = src.spec[sk];
      const stats = { ...sp.stats };
      if (applyFixD) {
        const range = stats.range ?? rs[2];
        const f = reachRatio(range);
        if (f > 1) {
          if (stats.dmg != null) stats.dmg = stats.dmg / f;
          if (stats.burnDps != null) stats.burnDps = stats.burnDps / f;
        }
      }
      if (t === 'rail' && sk === 'a' && stats.pierceCount === 4) {
        stats.pierceCount = 3;
      }
      return { ...sp, stats };
    };"""
new_lv = """    const levels = src.levels.map((l) => ({ ...l })) as [
      typeof src.levels[0],
      typeof src.levels[1],
      typeof src.levels[2],
    ];

    const cloneSpec = (sk: 'a' | 'b') => {
      const sp = src.spec[sk];
      return { ...sp, stats: { ...sp.stats } };
    };"""
assert s.count(old_lv) == 1
s = s.replace(old_lv, new_lv)
old_rs = "    const rs = src.levels.map((l) => l.range);\n"
assert s.count(old_rs) == 1
s = s.replace(old_rs, "")
open(p, 'w').write(s)
print('fix D and pierce 3 written')
