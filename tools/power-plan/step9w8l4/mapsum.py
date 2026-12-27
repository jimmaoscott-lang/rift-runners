# mapsum.py RESULTS.txt: one line a candidate from runc.sh output, with a mark for each target of the brief it meets.
import json, sys
rows = [json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]
def ok(r):
    f, m = r['floor'], r['rim']
    return [0.9 <= r['score'] <= 1.1, f['med'] and f['med'][2] >= 0.35, m['nova'] and 0.15 <= m['nova'][2] <= 0.30, m['star'] and 0.35 <= m['star'][2] <= 0.50, r['star']['best'] < 0.60, 1900 <= r['roads'][0] <= 2200, m['inJam'] == 0]
print('name | road px | spots floor/rim | score | floor med best | rim: min road px, reach 9 best, Starfall best | Starfall best anywhere | floor in jam range of 1 / 2 passes | targets met (score, floor35, rim9, rimStar, star<60, length, rim safe)')
for r in sorted(rows, key=lambda r: -sum(ok(r))):
    f, m = r['floor'], r['rim']
    print(r['name'], r['roads'][0], '%d/%d' % (f['spots'], m['spots']), r['score'], f['med'][2] if f['med'] else None, '|', m['minRoad'], m['nova'][2], m['star'][2], '|', r['star']['best'], '|', f['jam1'], f['jam2'], '|', ''.join('Y' if x else '-' for x in ok(r)))
