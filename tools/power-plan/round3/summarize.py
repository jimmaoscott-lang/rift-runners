# Fix round 3: reads the .jsonl lines written by pp_par.mts "batch" runs and prints one row per cell.
# Usage: python3 -I summarize.py FILE.jsonl [FILE2.jsonl ...]
# Hard fails rule 3 when "good" (75th plan) without a tower is 15 or more under the control run.
# Expert reads the best plan (best[0]) without the tower: it fails when that is under 60.
import json, sys
cells = {}
for fn in sys.argv[1:]:
    for l in open(fn):
        l = l.strip()
        if not l.startswith('{'):
            continue
        d = json.loads(l)
        cells.setdefault((d['level'], d['diff']), {})[d['mode']] = d
print(f"{'cell':14}{'health':>7} {'lab W/A':>8} {'ramp':>5} {'status':>7} | " + ' '.join(f'{m:>10}' for m in ['no_newest', 'no_rail', 'no_flame', 'control']) + ' | verdict')
for (lv, df), m in sorted(cells.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    t = m.get('tune') or m.get('control')
    if not t:
        continue
    ctl = m.get('control')
    row = f"{lv+' '+df:14}{t['scale']:>7} {round(t['lab'][0]*100):>3}/{round(t['lab'][1]*100):<4} {t['ramp']:>5} {t['status']:>7} | "
    fails = []
    for mode in ['no_newest', 'no_rail', 'no_flame', 'control']:
        d = m.get(mode)
        if not d:
            row += f"{'-':>11}"
            continue
        if df == 'hard':
            v = round(d['good'][0] * 100)
            row += f"{v:>11}"
            if ctl and mode != 'control':
                gap = round(ctl['good'][0] * 100) - v
                if gap >= 15:
                    fails.append(f"{mode} -{gap}")
        else:
            v = round(d['best'][0] * 100)
            row += f"{v:>11}"
            if mode != 'control' and v < 60:
                fails.append(f"{mode} best {v}")
    print(row + ' | ' + ('FAIL ' + ', '.join(fails) if fails else 'ok'))
