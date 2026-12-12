import json, sys
rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
order = {d: i for i, d in enumerate(['easy', 'normal', 'hard', 'expert'])}
rows.sort(key=lambda r: (r['levelId'], order[r['diff']]))
print(f"{'cell':18} {'cur':>6} {'base s':>7} {'new s@cur':>9} {'pick':>6} {'chg%':>5} {'pick s':>7}  base rnd/good/best -> new@cur rnd/good/best")
for r in rows:
    t = r['target']; c = r['tries'][0]; p = r['chosenScore']
    print(f"{r['levelId']+' '+r['diff']:18} {r['cur']:6} {t['s']:7} {c['s']:9} {r['chosen']:6} {r['change']:5} {p['s']:7}  {t['random']}/{t['good']}/{t['best']} -> {c['random']}/{c['good']}/{c['best']}  pick {p['random']}/{p['good']}/{p['best']}")
