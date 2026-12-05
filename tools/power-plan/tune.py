"""Size planned towers on one yardstick (Power Plan, Claude). Writes /home/claude/tests/scale.json.
Yardstick: best form's power per 100 crystals on the reference mix (60% ground, 20% fliers, 20% armored), time in reach
counted, middle map. 15.5 at W3-L4, plus 8% a world and 1.5% a level. Was 17 before fix D (Dec 5): under D the best
built towers on the same mix (Piercing Rail left out, it is a reward) dropped from 18.0 to 16.3 (x0.91), so the
yardstick moves with them and planned towers stay level with the best built ones. Air-only towers use a flier-only mix.
Utility towers (Lens, Net, Chrono, Radar, Sonic) are not sized here."""
import io, contextlib, os, json, sys
os.chdir('/home/claude/tests')
if os.path.exists('scale.json'): os.rename('scale.json', 'scale.old.json')
with contextlib.redirect_stdout(io.StringIO()): import power_plan as pp
BASE = float(os.environ.get('YARD', '15.5'))
def yard(lid):
    w, n = pp.world_num(lid), pp.lvl_num(lid)
    return BASE * (1 + 0.08 * (w - 3)) * (1 + 0.015 * ((n - 4) if w == 3 else (n - 1)))
FLIER = {'reff': 1.0}
out = {}
for k, d in pp.NEW_DEF.items():
    if k in pp.UTILITY: continue
    owned = list(pp.defs)
    mixv = FLIER if d.get('air_only') else pp.REF
    e = max(pp.eff_plan(k, mixv, s, owned, None) for s in (None, 'a', 'b'))
    out[k] = round(yard(d['first']) / e, 3)
json.dump(out, open('scale.json', 'w'))
if os.path.exists('scale.old.json'): os.remove('scale.old.json')
print(out)
