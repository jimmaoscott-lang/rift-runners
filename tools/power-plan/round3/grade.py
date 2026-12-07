# Fix round 3: grade Power Plan batch results (pp_par.mts JSON lines) against the Power Plan rules.
# Usage: python3 -I grade.py FILE.jsonl [FILE.jsonl ...]   -> markdown tables on stdout
#   Ramp: Lab W/A of the tune run against the ramp target (green within 5, yellow within 10, red beyond or W under 90).
#   Rule 3 Hard (strict, fix round 2 grading): the 75th plan without the tower is 15 or more points under the control
#   run (without Archer) -> FAIL; 10 to 14 -> watch.
#   Rule 3 Expert (Mr. Scott, Dec 5): the best plan without the tower still wins (best W 90 or more) -> pass.
import json, sys
from collections import defaultdict

cells = defaultdict(dict)
order = []
for f in sys.argv[1:]:
    for line in open(f):
        d = json.loads(line)
        k = (d['level'], d['diff'])
        if k not in cells:
            order.append(k)
        cells[k][d['mode']] = d

P = lambda x: round(x * 100)


def ts(w, a):
    return a if w >= 90 else min(a, w - 40)


print('| Cell | Health | Lab W/A | Ramp | Grade | Tries | Without newest (75th / best W) | Without Rail | Without Flame | Control (75th / best W) | Rule 3 |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
summary = defaultdict(int)
for k in order:
    c = cells[k]
    t = c.get('tune') or c.get('all')
    if not t:
        continue
    lw, la = P(t['lab'][0]), P(t['lab'][1])
    s = ts(lw, la)
    dist = abs(s - t['ramp'])
    grade = 'green' if dist <= 5 and lw >= 90 else ('yellow' if dist <= 10 and lw >= 90 else 'red')
    side = '' if grade == 'green' else (' easy' if s > t['ramp'] else ' hard')
    summary[f"{k[1]} ramp {grade}"] += 1

    def m(mode):
        x = c.get(mode)
        return f"{P(x['good'][0])} / {P(x['best'][0])}" if x else '-'

    verdict = ''
    if k[1] == 'hard' and 'control' in c:
        ctl = P(c['control']['good'][0])
        gaps = []
        for mode in ('no_newest', 'no_rail', 'no_flame'):
            if mode in c:
                g = ctl - P(c[mode]['good'][0])
                tag = {'no_newest': 'newest', 'no_rail': 'Rail', 'no_flame': 'Flame'}[mode]
                if g >= 15:
                    gaps.append(f'FAIL {tag} ({g})')
                elif g >= 10:
                    gaps.append(f'watch {tag} ({g})')
        verdict = ', '.join(gaps) or 'pass'
        summary[f"hard rule3 {'fail' if 'FAIL' in verdict else 'pass'}"] += 1
    elif k[1] == 'hard':
        # World 4 style (no control run): strict 75th plan without the tower must win 75%+
        fails = [mode for mode in ('no_newest', 'no_rail', 'no_flame') if mode in c and P(c[mode]['good'][0]) < 75]
        verdict = ('75th under 75: ' + ', '.join(fails)) if fails else 'pass (75th 75+)'
        summary[f"hard rule3 {'fail' if fails else 'pass'}"] += 1
    elif k[1] == 'expert':
        fails = [mode for mode in ('no_newest', 'no_rail', 'no_flame') if mode in c and P(c[mode]['best'][0]) < 90]
        verdict = ('best plan loses: ' + ', '.join(fails)) if fails else 'pass'
        summary[f"expert rule3 {'fail' if fails else 'pass'}"] += 1
    print(f"| {k[0].upper()} {k[1].title()} | {t['scale']:.3f} | {lw}/{la} | {t['ramp']} | {grade}{side} | {len(t['tune'])} | {m('no_newest')} | {m('no_rail')} | {m('no_flame')} | {m('control')} | {verdict} |")

print()
for k2 in sorted(summary):
    print(f'- {k2}: {summary[k2]}')

# Tower use: share of best-plan damage in the tune (or all) run, newest tower of each level
print()
print('| Cell | Top damage shares (tune run, best plans) |')
print('|---|---|')
for k in order:
    t = cells[k].get('tune') or cells[k].get('all')
    if t:
        print(f"| {k[0].upper()} {k[1].title()} | " + ', '.join(f'{w} {sh}% ({u})' for w, sh, u in t['weapons'][:6]) + ' |')
