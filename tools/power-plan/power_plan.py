"""Power Plan step 1: one row per level and difficulty for all 8 worlds. Writes power_rows.json."""
import json, copy, os
import power_model as pm
from power_plan_spec import NEW_DEF, NEW_CR, LEVELS, mix

DIFFS = [('easy', '0.4'), ('normal', '0.6'), ('hard', '0.8'), ('expert', '1')]
# Locked plan (Mr. Scott, Dec 9): Piercing Rail stays open from W2-L2, so it is not a reward.
REWARD = {}
for k, d in NEW_DEF.items():
    if d.get('reward'): REWARD[k] = tuple(d['reward'])

ORDER = [r['id'] for r in pm.D['levels'] if r['diff'] == 'easy'] + [l[0] for l in LEVELS]
IDX = {k: i for i, k in enumerate(ORDER)}

defs = copy.deepcopy(pm.DEF)
# Fix D (Mr. Scott approved decision A, Dec 5): long-range towers hit softer by their extra time in reach, so damage
# times time in reach matches a range 8.6 tower on a middle map. Built towers only: planned towers are already sized
# with time in reach counted (yardstick below), so applying D to them again would count it twice.
FIX_D = os.environ.get('FIX_D', '1') == '1'
def reach_ratio(r):
    if not r or r <= 8.6: return 1.0
    v = 0.414 + (0.581 - 0.414) * (r - 8.6) / 2.4 if r <= 11 else 0.581 + (0.581 - 0.414) * (r - 11) / 2.4
    return min(v, 1.0) / 0.414
def apply_d(d):
    if d.get('kind') != 'tower' or not d['levels'][0].get('range'): return
    rs = [l.get('range') for l in d['levels']]
    for l in d['levels']:
        f = reach_ratio(l.get('range'))
        for k in ('dmg', 'damage'):
            if l.get(k) is not None: l[k] = round(l[k] / f, 1)
    for sk in ('a', 'b'):
        st = d.get('spec', {}).get(sk, {}).get('stats')
        if not st: continue
        f = reach_ratio(st.get('range', rs[2]))
        for k in ('dmg', 'burnDps'):
            if st.get(k) is not None: st[k] = round(st[k] / f, 1)
if FIX_D:
    for d in defs.values(): apply_d(d)
# Second armor plus flier answer (Claude, Dec 5): Overcharge Beam (Tesla) burns through armor.
defs['tesla']['spec']['b']['stats']['armorPierce'] = True
defs.update(copy.deepcopy(NEW_DEF))
# Piercing Rail hits 3 in a line (was 4); the real game gets this at step 5.
defs['rail']['spec']['a']['stats']['pierceCount'] = 3
UTILITY = {'lens', 'net', 'chrono', 'radar', 'sonic'}
SCALE = json.load(open('/home/claude/tests/scale.json')) if os.path.exists('/home/claude/tests/scale.json') else {}
for k, f in SCALE.items():
    d = defs[k]
    for st in d['levels'] + [d['spec']['a']['stats'], d['spec']['b']['stats']]:
        for key in ('dmg', 'dps', 'burnDps'):
            if key in st: st[key] = round(st[key] * f, 1)
crs = copy.deepcopy(pm.CR); crs.update(NEW_CR)
for k, v in crs.items():
    if isinstance(v.get('splitsInto'), (list, tuple)): v['splitsInto'] = {'type': v['splitsInto'][0], 'count': v['splitsInto'][1]}
crs['refg'] = dict(name='ref ground', hp=200, speed=1.2)
crs['reff'] = dict(name='ref flier', hp=120, speed=1.5, flying=True)
crs['refa'] = dict(name='ref armored', hp=300, speed=1.0, armor=0.3)
REF = {'refg': 0.6, 'reff': 0.2, 'refa': 0.2}
air = set(pm.AIR); air_only = set()
for k, d in NEW_DEF.items():
    if d['air'] or d['air_only']: air.add(k)
    if d['air_only']: air_only.add(k)
SLOW = {'frost', 'net', 'chrono'}


def world_num(lid): return int(lid[1])
def lvl_num(lid): return int(lid.split('-l')[1])


def ramp(lid, diff):
    w, n = world_num(lid), lvl_num(lid)
    if diff == 'easy': return 95
    if diff == 'normal': return 95 - 0.5 * (n - 1) - 0.5 * (w - 1)
    if diff == 'hard': return 92 - 1.5 * (n - 1) - 1.5 * (w - 1)
    return max(70, min(85, 86 - 1.5 * (n - 1) - 1.5 * (w - 1)))


TRIES = {'easy': '1 to 2', 'normal': '2 to 3', 'hard': '3 to 5', 'expert': '8 to 12'}
ANYWIN = {'easy': (95, 80), 'normal': (65, 50), 'hard': (50, 36), 'expert': (27, 21)}
# Pressure target: wave health / (income x fair power). Base from built World 1 and 2 levels Mr. Scott says feel right,
# rising 3% per world and 2% per level (sawtooth: Level 1 of a world sits below Level 5 of the last).
P_BASE = {'easy': 10.0, 'normal': 25.0, 'hard': 36.0, 'expert': 47.0}
def p_target(lid, diff):
    w, n = world_num(lid), lvl_num(lid)
    return P_BASE[diff] * (1 + 0.03 * (w - 1) + 0.02 * (n - 1))


def mult_plan(t, c, owned, spec=None):
    cfg = crs[c]; d = defs[t]
    if t in SLOW: return 0
    fly = cfg.get('flying')
    if fly and t not in air: return 0
    if not fly and t in air_only: return 0
    dt = d.get('damageType') or pm.DTYPE.get(t, 'physical')
    if cfg.get('phase') and dt not in ('laser', 'true'): return 0
    if dt == 'laser' and cfg.get('laserResist', 0) >= 1: return 0
    camo = 1.0
    if cfg.get('camo') and not d.get('detects'):
        camo = 0.75 if any(defs[o].get('detects') for o in owned) else 0.15
    pierce = any(l.get('armorPierce') for l in d['levels']) or dt in ('acid', 'true') or t in ('rail',) or bool(spec and d['spec'][spec]['stats'].get('armorPierce'))
    armor = min(0.65, cfg.get('armor', 0))
    af = 1 if pierce else 1 - armor
    res = {'fire': cfg.get('fireResist'), 'electric': cfg.get('electricResist'), 'arrow': cfg.get('arrowResist'),
           'laser': cfg.get('laserResist'), 'physical': cfg.get('physResist'), 'frost': cfg.get('slowResist')}.get(dt) or 0
    tf = 1 if dt in ('acid', 'true') else 1 - res
    m = max(0.22, af * tf) if tf > 0 else 0
    if dt == 'frost' and cfg.get('frostWeak'): m *= cfg['frostWeak']
    if cfg.get('shielded') and dt not in ('electric', 'true') and not d['levels'][2].get('splash'): m *= 0.5
    if fly and d.get('airBonus'): m *= d['airBonus']
    if cfg.get('healer'): m *= 0.85
    return m * camo


MAPS = {m['id']: m for m in json.load(open('/home/claude/tests/mapscore.json'))}
import statistics as _st
MED = {k: _st.median(m[k]['top8'] for m in MAPS.values()) for k in ('short', 'med', 'long')}
MED_TRAIL = _st.median(m['trailPx'] for m in MAPS.values())
CUR_MAP = {'id': None}
def reach(rng, kind, lid=None):
    # Share of the trail inside one tower's reach (best 8 spots), from the map measures (step 1b).
    m = MAPS.get(lid) if lid else None
    pts = [(5.8, (m or {}).get('short', {}).get('top8', MED['short'])), (8.6, (m or {}).get('med', {}).get('top8', MED['med'])), (11.0, (m or {}).get('long', {}).get('top8', MED['long']))]
    if kind == 'trail':
        return min(1.0, 2 * rng * 26 / ((m or {}).get('trailPx', MED_TRAIL)))
    if rng >= 20: return 1.0
    if rng <= pts[0][0]: return pts[0][1] * rng / pts[0][0]
    for (r0, c0), (r1, c1) in zip(pts, pts[1:]):
        if rng <= r1: return c0 + (c1 - c0) * (rng - r0) / (r1 - r0)
    return min(1.0, pts[2][1] + (pts[2][1] - pts[1][1]) * (rng - 11.0) / 2.4)

def eff_plan(t, hp, spec, owned, lid=None):
    d = defs[t]; st = dict(d['levels'][2]); cost = d['cost'] + sum(d['up'])
    if spec: st.update(d['spec'][spec]['stats']); cost += d['spec'][spec]['cost']
    dps = (st.get('dps', 0) * (0.5 if d['kind'] == 'trail' else 1)) or st.get('dmg', 0) * st.get('rate', 0)
    dps += st.get('burnDps', 0) * 0.5
    if st.get('beamRamp'): dps *= 1 + st['beamRamp'] * 2
    rng = st.get('radius') if d['kind'] == 'trail' else st.get('range', 8.6)
    if d['kind'] == 'tower': dps *= reach(rng or 8.6, 'tower', lid) / MED['med']  # time in reach (towers only; traps hit every creature that crosses), relative to a medium tower on a middle map
    pf = pm.pack_factor(t, st, defs)
    tot = sum(hp.values()) or 1; v = 0
    for c, h in hp.items():
        m = mult_plan(t, c, owned, spec)
        x = dps * m * (1 if crs[c].get('isBoss') else pf)
        dt = d.get('damageType') or pm.DTYPE.get(t)
        if crs[c].get('regen') and dt in ('fire', 'acid') and m > 0: x *= 1.4
        if st.get('armorShred') and crs[c].get('armor') and m > 0: x += 20 * crs[c]['armor']
        v += x * h / tot
    return 100 * v / cost


def forms(t, lid):
    out = [None]
    for s in 'ab':
        rw = REWARD.get(t)
        if rw and rw[0] == s and IDX[lid] < IDX[rw[1]]: continue
        out.append(s)
    return out


def rank(hp, owned, lid, exclude=()):
    res = []
    for t in owned:
        if t in SLOW or t in exclude: continue
        for s in forms(t, lid):
            res.append((eff_plan(t, hp, s, owned, lid), t, s))
    res.sort(key=lambda x: x[0], reverse=True)
    picks = []
    for e, t, s in res:
        if t not in [p[1] for p in picks]: picks.append((e, t, s))
        if len(picks) == 3: break
    return picks


def name(t, s):
    d = defs[t]
    return d['spec'][s]['name'] if s else d['name']


# Income: built levels use the measured replay; planned levels use World 3 averages plus start crystals.
w3 = {d: [r for r in pm.D['levels'] if r['diff'] == d and r['world'] == 'w3'] for d, _ in DIFFS}
KILL_CAP = 40  # crystals per wave, times the world's pay multiplier (Mr. Scott, Dec 4)
def pay_mult(w): return 1.0 if w <= 3 else 1.15 ** (w - 3)
def inc_parts(r, acc, w=1):
    i = r['inc'][acc]; m = pay_mult(w)
    return dict(start=i['start'], read=i['read'] * m, locks=i['locks'] * m, kills=min(i['kills'], KILL_CAP * m * i['waves']), bonus=i['bonus'], waves=i['waves'])
def planned_income(lid, diff, acc):
    w, n = world_num(lid), lvl_num(lid)
    rs = w3[diff]; avg = {k: sum(inc_parts(r, acc, w)[k] for r in rs) / len(rs) for k in ('read', 'locks', 'kills', 'bonus', 'waves')}
    start = 520 + 60 * (w - 3) + (120 if 'boss' in dict((l[0], l[1]) for l in LEVELS)[lid].lower() else 0)
    return dict(start=start, **avg)


rows = []
owned = []; recent = []
built = {(r['id'], r['diff']): r for r in pm.D['levels']}
plan_meta = {l[0]: l for l in LEVELS}
for lid in ORDER:
    is_built = (lid, 'easy') in built
    if is_built:
        b = built[(lid, 'easy')]
        new_defs = b['newDef']; new_crs = b['newCr']; lname = b['name']
        owned = list(b['defenders'])
    else:
        new_defs = [k for k, d in NEW_DEF.items() if d['first'] == lid]
        new_crs = [k for k, c in NEW_CR.items() if c['first'] == lid]
        lname = plan_meta[lid][1]
        owned = owned + [d for d in new_defs if d not in owned]
    unlocks = [f"{name(t, s)} (reward)" for t, (s, at) in REWARD.items() if at == lid]
    for diff, acc in DIFFS:
        if is_built:
            r = built[(lid, diff)]; hp = r['hp']['byType']; inc = inc_parts(r, acc, world_num(lid)); total_hp = r['hp']['total']
        else:
            m = mix(lid, recent); inc = planned_income(lid, diff, acc); hp = m; total_hp = None
        income = inc['start'] + inc['read'] + inc['locks'] + inc['kills'] + inc['bonus']
        picks = rank(hp, owned, lid)
        fair = sum(p[0] for p in picks) / 3
        carry = picks[0][0] / picks[1][0]
        newest = new_defs[-1] if new_defs else None
        no_new = rank(hp, owned, lid, exclude=(newest,)) if newest else picks
        fair_wo = sum(p[0] for p in no_new) / 3
        # counters for each new creature: owned towers (any form) at 60%+ damage and not a slow-only tower
        counters = {}
        for c in new_crs:
            cs = [t for t in owned if t not in SLOW and max(mult_plan(t, c, owned, s2) for s2 in forms(t, lid)) >= 0.6]
            counters[crs[c]['name']] = [defs[t]['name'] for t in cs]
        nb = max((eff_plan(newest, hp, s2, owned, lid) for s2 in forms(newest, lid)), default=0) if newest else 0
        pt = p_target(lid, diff)
        target_hp = pt * income * fair / 100
        pressure_now = total_hp / (income * fair / 100) if total_hp else None
        rows.append(dict(
            id=lid, world=world_num(lid), level=lvl_num(lid), name=lname, built=is_built, diff=diff, acc=float(acc),
            new_defs=[defs[t]['name'] for t in new_defs], owned=[defs[t]['name'] for t in owned], unlocks=unlocks,
            new_crs=[crs[c]['name'] for c in new_crs],
            new_traits=['%s: %s' % (crs[c]['name'], ', '.join(k + ('' if v is True else '=' + str(v)) for k, v in crs[c].items()
                        if k in ('flying', 'camo', 'armor', 'fireResist', 'electricResist', 'arrowResist', 'laserResist', 'regen', 'healer', 'shielded', 'phase', 'isBoss', 'frostproof', 'slowResist', 'machine', 'disables', 'charges', 'splitsInto') and v)) +
                        f" (hp {crs[c]['hp']}, speed {crs[c]['speed']})" for c in new_crs],
            problem=plan_meta[lid][2] if lid in plan_meta else None, answer=plan_meta[lid][3] if lid in plan_meta else None,
            mechanic=plan_meta[lid][4] if lid in plan_meta else None, rush=plan_meta[lid][5] if lid in plan_meta else None,
            openings=plan_meta[lid][6] if lid in plan_meta else 'one opening',
            income=round(income), inc=inc, read_share=round((inc['read'] + inc['locks']) / (income - inc['start']) * 100), read_share_min=None,
            top=[(name(t, s), round(e, 1)) for e, t, s in picks], fair=round(fair, 1), carry=round(carry, 2),
            newest=defs[newest]['name'] if newest else None, fair_wo_newest=round(fair_wo, 1), wo_ratio=round(fair_wo / fair, 2),
            counters=counters, p_target=round(pt, 1), target_hp=round(target_hp), hp_now=round(total_hp) if total_hp else None,
            newest_eff=round(nb, 1), newest_vs_fair=round(nb / fair, 2) if fair else 0,
            pressure_now=round(pressure_now, 1) if pressure_now else None,
            balance_now=built[(lid, diff)]['bal'] if is_built else None,
            ramp=ramp(lid, diff), tries=TRIES[diff],
            golden=built[(lid, diff)]['golden'] if is_built else None,
        ))
    recent = (recent + [c for c in new_crs if not crs[c].get('isBoss')])[-6:]

json.dump(rows, open('/home/claude/tests/power_rows.json', 'w'), indent=1)
for r in rows:
    if r['diff'] != 'expert': continue
    flag = ' CARRY' if r['carry'] > 1.35 else ''
    flag += ' NEEDS-NEWEST' if r['wo_ratio'] < 0.8 else ''
    flag += f" new {r['newest_vs_fair']}" if r['newest_vs_fair'] < 0.8 and r['newest_eff'] > 0 else ''
    thin = [k for k, v in r['counters'].items() if len(v) < 2]
    if thin: flag += ' THIN:' + ','.join(thin)
    print(f"{r['id']:6} {r['name'][:22]:22} fair {r['fair']:5.1f} carry {r['carry']:4.2f} wo {r['wo_ratio']:4.2f} inc {r['income']:5} read {r['read_share']:2}% P {r['pressure_now'] or '':>5}/{r['p_target']:4.1f} HP {r['hp_now'] or '':>6}/{r['target_hp']:6} | {r['top'][0][0]} {r['top'][0][1]}, {r['top'][1][0]} {r['top'][1][1]}{flag}")
