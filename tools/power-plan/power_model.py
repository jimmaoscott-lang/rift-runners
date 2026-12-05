"""Power Plan model. Paper math for the power sheet (not the robot).

eff(tower, level) = damage per second per 100 crystals at level 3 (or a specialty), counting packs
(splash, chain, pierce, multi, trail area) and the damage multiplier the sim applies against each creature
(armor, type resist, 0.22 floor, can it hit fliers), weighted by each creature's share of the level's wave health.
"""
import json, math

D = json.load(open('/home/claude/tests/power_dump.json'))
DEF = D['defenders']; CR = D['creatures']

DTYPE = {'archer': 'arrow', 'ember': 'fire', 'tesla': 'electric', 'rail': 'rail', 'spike': 'physical', 'golem': 'physical',
         'frost': 'frost', 'gravity': 'gravity', 'acid': 'acid', 'foam': 'physical'}
AIR = {'archer', 'ember', 'tesla', 'rail', 'gravity'}
AIR_ONLY = set()
SLOW_ONLY = {'frost'}


def stats(t, spec=None, defs=DEF):
    d = defs[t]; st = dict(d['levels'][2]); cost = d['cost'] + sum(d['up'])
    if spec:
        st.update(d['spec'][spec]['stats']); cost += d['spec'][spec]['cost']
    return st, cost


def pack_factor(t, st, defs=DEF):
    if st.get('multi'):
        return st['multi'] * 0.8
    if st.get('pierceCount'):
        return 1 + (st['pierceCount'] - 1) * 0.45
    if st.get('chain') and st['chain'] > 1:
        return 1 + (st['chain'] - 1) * 0.35
    if st.get('splash'):
        return 1 + min(1.4, st['splash'] * 0.45)
    if st.get('maxHits'):
        return 1 + (min(st['maxHits'], 6) - 1) * 0.3
    if defs[t]['kind'] == 'trail':
        return 1.8
    if st.get('cleave'):
        return 2.0
    return 1.0


def mult(t, c, defs=DEF, crs=CR, dtype=DTYPE, air=AIR, air_only=AIR_ONLY):
    cfg = crs[c]
    fly = cfg.get('flying')
    if fly and t not in air: return 0
    if not fly and t in air_only: return 0
    if cfg.get('camo') and not defs[t].get('detects'): return 0.15  # only inside a Lens ring or by splash
    dt = defs[t].get('damageType') or dtype.get(t, 'physical')
    pierce = any(l.get('armorPierce') for l in defs[t]['levels']) or dt in ('acid', 'true')
    armor = min(0.65, cfg.get('armor', 0))
    af = 1 if pierce else 1 - armor
    res = {'fire': cfg.get('fireResist'), 'electric': cfg.get('electricResist'), 'arrow': cfg.get('arrowResist'),
           'laser': cfg.get('laserResist'), 'physical': cfg.get('physResist')}.get(dt) or 0
    tf = 1 if dt in ('acid', 'true') else 1 - res
    if dt == 'laser' and cfg.get('laserResist', 0) >= 1: return 0
    if cfg.get('phase') and dt not in ('laser', 'true'): return 0
    m = max(0.22, af * tf)
    if fly and defs[t].get('airBonus'): m *= defs[t]['airBonus']
    return m


def eff(t, hp_by_type, spec=None, **kw):
    defs = kw.get('defs', DEF)
    st, cost = stats(t, spec, defs)
    dps = (st.get('dps', 0) * (0.5 if defs[t]['kind'] == 'trail' else 1)) or st.get('dmg', 0) * st.get('rate', 0)
    dps += st.get('burnDps', 0) * 0.5
    if st.get('beamRamp'): dps *= 1 + st['beamRamp'] * 2
    pf = pack_factor(t, st, defs)
    tot = sum(hp_by_type.values()) or 1
    v = 0
    crs = kw.get('crs', CR)
    for c, h in hp_by_type.items():
        m = mult(t, c, **kw)
        x = dps * m * (pf if not crs[c].get('isBoss') else 1)
        if crs[c].get('regen') and defs[t].get('damageType', DTYPE.get(t)) in ('fire', 'acid'): x *= 1.4
        if st.get('armorShred') and crs[c].get('armor'): x += 2.0 * crs[c]['armor'] * 10  # helps every other tower
        v += x * h / tot
    return 100 * v / cost


def best_forms(t, hp, **kw):
    defs = kw.get('defs', DEF)
    forms = [(None, eff(t, hp, None, **kw))]
    for s in 'ab':
        forms.append((s, eff(t, hp, s, **kw)))
    return forms


if __name__ == '__main__':
    rows = []
    for r in D['levels']:
        if r['diff'] != 'expert': continue
        hp = r['hp']['byType']
        res = []
        for t in r['defenders']:
            if t in SLOW_ONLY: continue
            for s, e in best_forms(t, hp):
                res.append((e, t, s))
        res.sort(reverse=True)
        top = res[0]
        second = next(x for x in res if x[1] != top[1])
        third = next(x for x in res if x[1] not in (top[1], second[1]))
        fair = (top[0] + second[0] + third[0]) / 3
        acc = '1'
        i = r['inc'][acc]; inc = i['start'] + i['read'] + i['locks'] + i['kills'] + i['bonus']
        pressure = r['hp']['total'] / (inc * fair / 100)
        print(f"{r['id']} top {top[1]}{top[2] or ''} {top[0]:5.1f} 2nd {second[1]}{second[2] or ''} {second[0]:5.1f} 3rd {third[1]}{third[2] or ''} {third[0]:5.1f}  carry {top[0]/second[0]:4.2f} fair {fair:5.1f}  inc {inc:5.0f} HP {r['hp']['total']:6.0f}  pressure {pressure:5.1f}")
