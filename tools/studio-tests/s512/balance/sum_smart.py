import json,sys
rows=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]
d={}
for r in rows: d[(r['levelId'],r['diff'],r['mode'],r['n'],r.get('label'),r['h'] if len(sys.argv)>2 else 0,r['tag'])]=r
keys=sorted({k[:-1] for k in d})
print("level diff mode n label | wins B>A | anchor B>A | read+locks B>A (%) | total income B>A (%) | first3 B>A")
for k in keys:
    b=d.get(k+('before',)); a=d.get(k+('after',))
    if not b or not a: continue
    rb=b['read']+b['locks']; ra=a['read']+a['locks']
    print(f"{k[0]} {k[1]:6} {k[2]:5} {k[3]:3} {k[4]} | {b['wins']}>{a['wins']} | {b['anchor']}>{a['anchor']} | {rb}>{ra} ({100*(ra-rb)/rb:+.1f}%) | {b['total']}>{a['total']} ({100*(a['total']-b['total'])/b['total']:+.1f}%) | {b['readFirst3']}>{a['readFirst3']} | waves {b['wavesRun']}>{a['wavesRun']}")
