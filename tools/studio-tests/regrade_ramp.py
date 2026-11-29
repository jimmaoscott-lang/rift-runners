"""Grade a pasted Balance Lab run against the 40-level ramp (Claude, Nov 29, 2026).

Usage: python3 regrade_ramp.py pasted_results.txt

Best-plan Anchor target per level (same numbers S-26 puts in the Studio Lab):
  Easy 95 flat. Normal 95, -0.5 per level and per world.
  Hard 92, -1.5 per level and per world. Expert 86, -1.5 per level and per world,
  kept inside 70 to 85 (Mr. Scott: every Expert level about as hard as W3-L2).
Grades: G within 5 points, Y within 10, R beyond, or R when wins are under 90%.
"""
import re
import sys

START = {'Easy': 95.0, 'Normal': 95.0, 'Hard': 92.0, 'Expert': 86.0}
STEP = {'Easy': 0.0, 'Normal': 0.5, 'Hard': 1.5, 'Expert': 1.5}
COL = {'Easy': 0, 'Normal': 1, 'Hard': 2, 'Expert': 3}


def target(diff, world, num):
    t = START[diff] - STEP[diff] * (num - 1) - STEP[diff] * (world - 1)
    if diff == 'Expert':
        t = max(70.0, min(85.0, t))
    return t


def main(path):
    lvl = None
    for line in open(path):
        m = re.match(r'W(\d)-L(\d) ', line)
        if m:
            lvl = (int(m.group(1)), int(m.group(2)))
            print(f"\nW{lvl[0]}-L{lvl[1]}")
            continue
        m = re.match(r'(Easy|Normal|Hard|Expert)\s+(.*)', line)
        if not m or not lvl:
            continue
        cells = re.findall(r'(\d+)%W / (\d+)%A', m.group(2))
        if len(cells) < 4:
            continue
        d = m.group(1)
        w, a = map(int, cells[COL[d]])
        t = target(d, *lvl)
        off = a - t
        if w < 90:
            tag, why = 'R', 'too hard (wins under 90%)'
        elif abs(off) <= 5:
            tag, why = 'G', ''
        else:
            tag = 'Y' if abs(off) <= 10 else 'R'
            why = 'too hard' if off < 0 else 'too easy'
        print(f"  {d:7}{w:4}%W {a:4}%A  target {t:5.1f}  [{tag}] {why}")


if __name__ == '__main__':
    main(sys.argv[1])
