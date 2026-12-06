import json,sys
for l in sys.stdin:
  try: d=json.loads(l)
  except: print(l.strip()); continue
  print(f"{d['level']} {d['diff']:6} {d['mode']:14} h{d["scale"]:.3f} ramp{d["ramp"]}{d["rampStatus"][0]} lab{d['lab']} good{d['good']} best{d['best']} | {d['share']} | {d['leaks']}", flush=True)
