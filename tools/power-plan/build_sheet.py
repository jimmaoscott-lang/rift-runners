import json, importlib, io, contextlib
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter as L

with contextlib.redirect_stdout(io.StringIO()):
    import power_plan as pp
rows = pp.rows
import re as _re
_al = json.load(open('/home/claude/tests/alarm_out.json'))
def _lab(o):
    m = _re.search(r'lab (\d+)W/(\d+)A \| ramp ([\d.]+)', o); return (int(m[1]), int(m[2]), float(m[3]))
_d = {}
for (l, d, b, ex), o in _al: _d[(l, d, ex or '')] = (b, _lab(o))
W4ROWS = []
_NEW = {'w4-l1': 'harpoon', 'w4-l2': 'laser', 'w4-l3': 'mortar', 'w4-l4': 'fog', 'w4-l5': 'net'}
_T = json.load(open('/home/claude/tests/tune_econ.json'))
for l in _NEW:
    for d in ('expert', 'hard', 'normal', 'easy'):
        if (l, d, '') in _d:
            b, (w, a, rp) = _d[(l, d, '')]; n = _d[(l, d, _NEW[l])][1]; rl = _d[(l, d, 'rail')][1]
            W4ROWS.append([l.upper(), d, b, w, a, rp, f'{n[0]} / {n[1]} (no {_NEW[l]})', f'{rl[0]} / {rl[1]}'])
        else:
            h = _T[f'{l}:{d}']; best = min(h, key=lambda x: abs(x[2] - pp.ramp(l, d)) + (0 if x[1] >= 90 else 50))
            W4ROWS.append([l.upper(), d, best[0], best[1], best[2], pp.ramp(l, d), '', ''])
_c = {}
for (l, d, b, ex), o in _al:
    if ex: continue
    for m in _re.finditer(r'best \d+/\d+ (.*?)  good', o):
        for k, v in _re.findall(r'([a-z]+)(\d+)', m[1]): _c[k] = _c.get(k, 0) + 1
W4USE = sorted(_c.items(), key=lambda x: -x[1])
BM = {
 'w1-l1': ('Fast wisps and tough thornbacks', 'Archer for wisps, Spike Pit and Golem for thornbacks', 'tutorial', 'Thornback pack'),
 'w1-l2': ('Bramble Stalkers shrug off slows', 'Ember Cannon splash', 'slow resist', 'Bramble rush'),
 'w1-l3': ('Bats fly over trail traps', 'Archer and Ember hit fliers', 'fliers', 'Bat flock'),
 'w1-l4': ('Splitters burst into wisps', 'Splash and chains for the pieces', 'splitting', 'Splitter rush'),
 'w1-l5': ('Armored brutes and the Thornking', 'Tesla chains; Ember; Golem holds the king', 'boss and armor', 'The Thornking'),
 'w2-l1': ('Cinder Imp swarms', 'Tesla chains and Ember splash', 'none', 'Imp swarm'),
 'w2-l2': ('Shieldbearers: heavy armor that stops arrows', 'Rail Turret ignores armor', 'heavy armor', 'Shieldbearer wall'),
 'w2-l3': ('Armored fliers', 'Rail and Tesla; Overcharge Beam pierces armor', 'armored fliers', 'Shrieker flight'),
 'w2-l4': ('Forge Weavers resist fire and shock', 'Rail; Gravity Snare pulls them back', 'resist mix', 'Weaver line'),
 'w2-l5': ('The Iron Warden boss, armored fliers', 'Rail and Gravity; Overcharge Beam (pierces armor, hits fliers) is the second answer', 'boss', 'The Iron Warden'),
 'w3-l1': ('Gale Wraiths resist arrows, shock and pulls', 'Ember and Rail', 'none', 'Wraith pack'),
 'w3-l2': ('Healing trolls and stone shells', 'Acid Sprayer stops healing and strips armor', 'regen', 'Troll rush'),
 'w3-l3': ('Frostproof hounds and armored wyverns', 'Crystal Launcher, Golem, Tesla; Archer and Rail for wyverns', 'frostproof', 'Hound pack'),
}
by = {}
for r in rows: by.setdefault(r['id'], {})[r['diff']] = r
DIFFS = ['easy', 'normal', 'hard', 'expert']
DN = {'easy': 'Easy', 'normal': 'Normal', 'hard': 'Hard', 'expert': 'Expert'}

wb = Workbook()
B = Font(bold=True)
WRAP = Alignment(wrap_text=True, vertical='top')

# ---------- Levels ----------
ws = wb.active; ws.title = 'Levels'
head = ['World', 'Level', 'Name', 'Status', 'Alarm (Expert)', 'New defender', 'Reward unlocks here', 'Problem it teaches', 'Answer (counter)',
        'New creatures (traits)', 'Counters for each new creature (60%+ damage)', 'New mechanic', 'Signature rush', 'Rift openings',
        'Towers owned', 'Best 3 towers on Expert (power per 100 crystals)', 'Fair power', 'Carry ratio', 'Without newest ratio', 'Reading share of crystals earned (Expert) %']
head += [f'Income {DN[d]}' for d in DIFFS] + [f'Pressure target {DN[d]}' for d in DIFFS] + [f'Target wave health {DN[d]}' for d in DIFFS]
head += [f'Wave health today {DN[d]}' for d in DIFFS] + [f'Balance today {DN[d]}' for d in DIFFS] + [f'Suggested balance {DN[d]}' for d in DIFFS]
head += [f'Robot Anchor target {DN[d]}' for d in DIFFS] + ['Pressure today (Expert)', 'Level ID', 'Map coverage score', 'Trail length (px)', 'Trail in reach: short tower %', 'Trail in reach: medium tower %', 'Trail in reach: long tower %', 'Spots reaching 2+ stretches %', 'Longest straight run %']
ws.append(head)
col = {h: i + 1 for i, h in enumerate(head)}
for lid in pp.ORDER:
    rr = by[lid]; x = rr['expert']
    rn = ws.max_row + 1
    def c(h): return f"{L(col[h])}{rn}"
    row = [x['world'], x['level'], x['name'], 'built' if x['built'] else 'planned', None,
           ', '.join(x['new_defs']) or '(none)', ', '.join(x['unlocks']), x['problem'] or BM.get(lid,('',''))[0], x['answer'] or BM.get(lid,('',''))[1],
           '; '.join(x['new_traits']), '; '.join(f"{k}: {', '.join(v) or 'NONE'}" for k, v in x['counters'].items()),
           x['mechanic'] or BM.get(lid,('','','',''))[2], x['rush'] or BM.get(lid,('','','',''))[3], x['openings'], len(x['owned']),
           ', '.join(f"{n} {e}" for n, e in x['top']), x['fair'], x['carry'], x['wo_ratio'], x['read_share']]
    row += [rr[d]['income'] for d in DIFFS] + [rr[d]['p_target'] for d in DIFFS]
    row += [None] * 4  # target health formulas
    row += [rr[d]['hp_now'] for d in DIFFS] + [rr[d]['balance_now'] for d in DIFFS] + [None] * 4
    mp = pp.MAPS.get(lid)
    mrow = [round(mp['med']['top8'] / pp.MED['med'], 2), mp['trailPx'], round(mp['short']['top8'] * 100), round(mp['med']['top8'] * 100), round(mp['long']['top8'] * 100), round(mp['med']['double'] * 100), round(mp['straight'] * 100)] if mp else ['map not drawn'] + [None] * 6
    row += [rr[d]['ramp'] for d in DIFFS] + [x['pressure_now'], lid] + mrow
    ws.append(row)
    ws[c('Alarm (Expert)')] = f'=IF({c("Carry ratio")}>1.35,"one tower carries",IF({c("Without newest ratio")}<0.8,"needs newest tower","ok"))'
    for d in DIFFS:
        ws[c(f'Target wave health {DN[d]}')] = f'=ROUND({c("Pressure target " + DN[d])}*{c("Income " + DN[d])}*{c("Fair power")}/100,0)'
        ws[c(f'Suggested balance {DN[d]}')] = (f'=IF({c("Wave health today " + DN[d])}="","",ROUND({c("Balance today " + DN[d])}*{c("Target wave health " + DN[d])}/{c("Wave health today " + DN[d])},2))')
for i, h in enumerate(head, 1):
    ws.cell(1, i).font = B; ws.cell(1, i).alignment = WRAP
    ws.column_dimensions[L(i)].width = 34 if h in ('New creatures (traits)', 'Counters for each new creature (60%+ damage)', 'Best 3 towers on Expert (power per 100 crystals)', 'Problem it teaches', 'Answer (counter)', 'Reward unlocks here') else (22 if h in ('Name', 'New defender', 'Alarm (Expert)', 'Signature rush', 'New mechanic', 'Rift openings') else 12)
ws.column_dimensions['A'].width = 7; ws.column_dimensions['B'].width = 7
ws.freeze_panes = 'D2'

# ---------- Defenders ----------
wd = wb.create_sheet('Defenders')
dh = ['Defender', 'Arrives', 'Status', 'Kind', 'Damage type', 'Hits fliers', 'Cost', 'Upgrades', 'Level 3 stats', 'Specialty A', 'Specialty B',
      'Reward lock', 'Power vs reference mix (best form, per 100 crystals)', 'Step 2 stand-in uses the code of', 'Key', 'Changed by fix D or second answers (Dec 5)']
wd.append(dh)
def fmt(st): return ', '.join(f"{k} {v}" for k, v in st.items())
def changed(t):
    if t not in pp.pm.DEF:
        out = []
        if t in ('harpoon',): out.append('Anchor Harpoon pierces armor')
        if t == 'net': out.append('Specialty A is now Grounding Nets (pulls netted fliers to the ground for 2.5 s every 5 s)')
        return '; '.join(out + ['resized: yardstick 15.5 (was 17)'])
    o, n = pp.pm.DEF[t], pp.defs[t]; out = []
    for i in range(3):
        a, b = o['levels'][i].get('dmg'), n['levels'][i].get('dmg')
        if a is not None and abs(a - b) > 0.05: out.append(f"level {i+1} damage {a} to {b}")
    for sk in 'ab':
        a, b = o['spec'][sk]['stats'].get('dmg'), n['spec'][sk]['stats'].get('dmg')
        if a is not None and abs(a - b) > 0.05: out.append(f"{n['spec'][sk]['name']} damage {a} to {b}")
    if t == 'tesla': out.append('Overcharge Beam pierces armor')
    return '; '.join(out)
first = {}
for lid in pp.ORDER:
    for t in pp.defs:
        pass
built_first = {}
for r in pp.pm.D['levels']:
    for t in r['newDef']: built_first.setdefault(t, r['id'])
for t, d in pp.defs.items():
    arr = built_first.get(t) or d.get('first')
    if arr is None: continue
    rw = pp.REWARD.get(t)
    lock = f"{d['spec'][rw[0]]['name']} unlocks at {rw[1].upper()}" if rw else ''
    air = 'only fliers' if t in pp.air_only else ('yes' if t in pp.air else 'no')
    dt = d.get('damageType') or pp.pm.DTYPE.get(t, 'physical')
    pw = max(pp.eff_plan(t, pp.REF if t not in pp.air_only else {'reff': 1.0}, s, [t]) for s in (None, 'a', 'b')) if t not in pp.SLOW else 0
    wd.append([d['name'], arr.upper(), 'built' if t in built_first else 'planned', d['kind'], dt, air, d['cost'], f"{d['up'][0]}, {d['up'][1]}",
               fmt(d['levels'][2]), f"{d['spec']['a']['name']} ({d['spec']['a']['cost']}): {fmt(d['spec']['a']['stats'])}",
               f"{d['spec']['b']['name']} ({d['spec']['b']['cost']}): {fmt(d['spec']['b']['stats'])}", lock, round(pw, 1),
               '' if t in built_first else d.get('behavior', ''), t, changed(t)])
wd.append([]); wd.append(['Piercing Rail is built with pierce 4. Locked plan (Dec 9): it stays open from W2-L2 and drops to pierce 3 at step 5.'])
for i, h in enumerate(dh, 1):
    wd.cell(1, i).font = B; wd.cell(1, i).alignment = WRAP
    wd.column_dimensions[L(i)].width = 40 if i in (9, 10, 11) else 16
wd.freeze_panes = 'B2'

# ---------- Creatures ----------
wc = wb.create_sheet('Creatures')
ch = ['Creature', 'Arrives', 'Status', 'Health', 'Speed', 'Anchor hit', 'Crystals', 'Traits', 'Key']
wc.append(ch)
TR = ('flying', 'camo', 'armor', 'fireResist', 'electricResist', 'arrowResist', 'laserResist', 'physResist', 'slowResist', 'gravityResist', 'regen', 'healer',
      'shielded', 'shieldRegrows', 'shieldsOthers', 'phase', 'isBoss', 'frostproof', 'machine', 'disables', 'charges', 'splitsInto', 'frostWeak')
built_cr = {}
for r in pp.pm.D['levels']:
    for c in r['newCr']: built_cr.setdefault(c, r['id'])
for k, c in pp.crs.items():
    if k.startswith('ref'): continue
    arr = built_cr.get(k) or c.get('first')
    if not arr: continue
    tr = []
    for t in TR:
        v = c.get(t)
        if not v: continue
        if t == 'splitsInto': tr.append(f"splits into {v['count']} {pp.crs[v['type']]['name']}")
        else: tr.append(t if v is True else f"{t} {v}")
    wc.append([c['name'], arr.upper(), 'built' if k in built_cr else 'planned', c['hp'], c['speed'], c['anchor'], c['shards'], ', '.join(tr), k])
for i, h in enumerate(ch, 1):
    wc.cell(1, i).font = B
    wc.column_dimensions[L(i)].width = 50 if h == 'Traits' else 14
wc.column_dimensions['A'].width = 24
wc.freeze_panes = 'B2'

# ---------- Rules and notes ----------
wr = wb.create_sheet('Targets and notes')
notes = [
 ['Targets per difficulty (same in every level)'],
 ['Difficulty', 'Reader in the Lab', 'Tries to a first win', 'Robot best plan Anchor', 'Random plans win %', 'Pressure base (World 1 Level 1)'],
 ['Easy', '40%', '1 to 2', '95 every level', '95 falling to 80 by W8', pp.P_BASE['easy']],
 ['Normal', '60%', '2 to 3', '95, minus 0.5 a level and 0.5 a world', '65 falling to 50', pp.P_BASE['normal']],
 ['Hard', '80%', '3 to 5', '92, minus 1.5 a level and 1.5 a world', '50 falling to 36', pp.P_BASE['hard']],
 ['Expert', '100%', '8 to 12', '86, minus 1.5 a level and 1.5 a world, kept 70 to 85', '27 falling to 21', pp.P_BASE['expert']],
 [],
 ['How the columns are worked out (paper math, checked by the robot in step 2)'],
 ['Power per 100 crystals', 'Damage per second a fully upgraded tower does for each 100 crystals spent, times its time in reach on this map (below), counting packs (splash, chain, pierce, extra arrows, trail area) and the damage the game really lets through against this level\'s creatures (armor, resists, the 22% floor, fliers, camo).'],
 ['Time in reach', 'In this game every trail takes the same time to walk (about 18 seconds at speed 1, code: pathUnitFactor 0.055). A longer trail makes creatures cross more ground per second, so a tower circle holds them for less time. Switchbacks put more trail inside one circle. Measured per map as the share of trail inside the best 8 tower spots, for short (5.8), medium (8.6) and long (11) range. A tower\'s power is scaled by its range\'s share, against a medium tower on a middle map. Trail traps are not scaled: they hit every creature that crosses.'],
 ['Map coverage score', 'Medium-tower trail in reach on this map, divided by the middle of the built maps. 1.0 = average; over 1 is a generous map, under 1 a stingy one.'],
 ['Fair power', 'Average of the best 3 different towers. A fair plan mixes towers; this is what it buys.'],
 ['Carry ratio', 'Best tower divided by the second best. Over 1.35 means one tower carries the level (the Rail wall problem).'],
 ['Without newest ratio', 'Fair power with the newest tower left out, divided by fair power. Under 0.8 means the level needs its newest tower (must-have alarm).'],
 ['Pressure', 'Total wave health divided by (income x fair power / 100). Same pressure = same difficulty, whatever the world or map.'],
 ['Pressure target', 'Base for the difficulty, plus 3% a world and 2% a level (sawtooth). Base comes from World 1 and 2, which Mr. Scott says feel right.'],
 ['Target wave health', 'Pressure target x income x fair power / 100. Formula in the sheet: change a pressure target and the health follows.'],
 ['Suggested balance', 'Built levels only: today\'s balance scaled by target health / today\'s health. A starting point for step 5; the robot and Mr. Scott\'s play set the final number.'],
 ['Income', 'Built levels: crystals measured by replaying the saved best plans, with the economy below applied. Planned levels: World 3 average with the economy below, plus 60 more start crystals a world. Reading share counts crystals earned during the level (start crystals left out).'],
 [],
 ['What the sheet found'],
 ['1', 'FIXED BY D (Dec 5). Range was the hidden power. A long-range tower keeps creatures in reach on about 55% of the trail, a medium one about 40%, a short one about 25%. Prices do not charge for it. That is why Inferno Mortar (range 10.8) leads World 1, Shatter Coil leads Worlds 2 and 3 even with Piercing Rail locked, and Piercing Rail (range 11.8, hits a line) carries everything from W2-L2 on.'],
 ['2', 'Before D, Piercing Rail carried World 4 (1.6 to 1.9) and the robot could not win W4-L1, W4-L2 Expert or W4-L4 without Rails. With D on the sheet, only three levels still have a carry ratio over 1.35: W1-L2 and W1-L3 (Ember Cannon, a range 8.6 tower on generous maps; step 5 retune) and W7-L5 (Void Round, planned, resized at that world\'s robot test).'],
 ['3', 'Before the economy change, reading fell from 74% of income (W1-L1 Expert) to 37% (W3-L1), and to about 20% on Easy. With the kill cap and world pay, reading earns 78 to 85% on Expert and at least 61% everywhere (lowest: W3-L3 Easy).'],
 ['4', 'Maps vary a lot: coverage score 0.74 (Stonewatch Pass, the longest trail at 3,322 px) to 1.21 (Bramble Crossing). The same health is about 25% harder or easier depending on the map, so every new map gets a target score before art is made.'],
 ['5', 'Planned towers are sized on one yardstick: 15.5 power per 100 crystals at W3-L4 (was 17 before D; the best built towers dropped by the same 9%), plus 8% a world and 1.5% a level, with time in reach counted. So D is already inside every planned number and is not applied to them a second time. The Dec 5 range-fix robot run did apply it twice, which is why Harpoon, Flak and Mortar looked unused there.'],
 ['6', 'World 4 robot test (stand-in maps): see the W4 robot test tab. Under D, Poison Fog is no longer a must-have. Flamethrower is in 17 of 20 best plans in every run (it gets 9% weaker with the new yardstick; it goes into the leave-one-out alarm at the World 4 rerun).'],
 ['7', 'Second answers (Dec 5, Claude): Overcharge Beam (Tesla) pierces armor, so W2-L5 and W4-L1 have a second tower that answers armor and fliers together. Anchor Harpoon pierces armor too. Barnacle Brutes (W4-L4) now have four answers: Rail, Acid Sprayer, Poison Fog, Overcharge Beam. Net Launcher gets a job: Grounding Nets pull netted fliers down for 2.5 seconds, so ground towers can hit them (W4-L5 wraiths).'],
 [],
 ['Decisions for Mr. Scott (step 3)'],
 ['A', 'DECIDED (Mr. Scott, Dec 5): fix D. Long-range towers hit softer by their extra time in reach, so damage times time in reach matches a range 8.6 tower. Prices unchanged. Built numbers in the Defenders tab; the game changes at the step 5 retune.'],
 ['B', 'Each new tower from World 3 Level 5 on arrives with one specialty open; its big-crowd specialty unlocks as the next world\'s reward (listed in Defenders, Reward lock).'],
 ['C', 'DECIDED (Mr. Scott, Dec 4): reading earns at least 60% of crystals on every level and difficulty; kill crystals capped at a fixed amount per wave; reading pay rises by world. Numbers in Economy below (Claude\'s call).'],
 ['D', 'Worlds 4 to 8 have 5 levels each, the last a boss level (as Worlds 1 and 2). World 3 keeps its approved 6 (Levels 4 and 5 plus the boss level). 41 levels in all.'],
 ['E', 'Rift openings: two from World 4, three from World 6, four in the final level.'],
 [],
 ['Economy (decided Dec 4)'],
 ['Reading target', 'Reading and Rift Lock bonuses earn at least 60% of the crystals earned in a level, on every level and difficulty. One number for the whole game.'],
 ['Kill cap', 'Kill crystals stop at 40 per wave (times the world pay below). More creatures no longer means more kill money. 40 is the largest round cap that keeps every built level at 60% or more.'],
 ['World pay', 'Word, rune, speak and Rift Lock pay multiply by 1.0 in Worlds 1 to 3 (prices there do not change), then 1.15 a world: W4 1.15, W5 1.32, W6 1.52, W7 1.75, W8 2.01. The kill cap rises by the same amount. Planned tower prices grow about the same.'],
 ['Effect on built levels', 'Easy and Normal lose the most income (they ran the most waves on kill money), so their health comes down in the step 5 retune. Wave bonus (15 + 5 per wave) is unchanged.'],
]
for n in notes: wr.append(n)
for rr_ in (1, 8, 21, 29, 36): wr.cell(rr_, 1).font = B
for i in range(1, 7): wr.cell(2, i).font = B
wr.column_dimensions['A'].width = 26; wr.column_dimensions['B'].width = 110
for i in range(3, 7): wr.column_dimensions[L(i)].width = 22
for row in wr.iter_rows():
    for cell in row: cell.alignment = WRAP
wm = wb.create_sheet('Maps')
wm.append(['Level', 'Map', 'Coverage score', 'Trail length (px)', 'Seconds in best medium circle (speed 1)', 'Trail in reach short %', 'medium %', 'long %', 'Spots reaching 2+ stretches (medium) %', 'Longest straight run %', 'First kill zone (share of trail)', 'Last kill zone (share of trail)'])
for m in pp.MAPS.values():
    wm.append([m['id'].upper(), m['name'], round(m['med']['top8'] / pp.MED['med'], 2), m['trailPx'], m['med']['secBest'], round(m['short']['top8'] * 100), round(m['med']['top8'] * 100), round(m['long']['top8'] * 100), round(m['med']['double'] * 100), round(m['straight'] * 100), m['med']['firstZone'], m['med']['lastZone']])
wm.append([])
wm.append(['Planned maps (Worlds 3 to 8) get a target coverage score of 0.9 to 1.1 (Claude), sketched as a trail before any art. A map outside that band changes the level\'s health by its score.'])
for i in range(1, 13): wm.cell(1, i).font = B; wm.cell(1, i).alignment = WRAP; wm.column_dimensions[L(i)].width = 14
wm.column_dimensions['B'].width = 22
w4 = wb.create_sheet('W4 robot test')
w4.append(['World 4 on the robot (step 2, first pass, Dec 5). Stand-in maps: W4-L1 on Dawnbreak Terrace, L2 Stonewatch Pass, L3 Skyreach Bridge, L4 Crucible Bastion, L5 Furnace Core. New economy on. Camo and second rift openings not modeled. 2 Lab seeds, so each number is about +/- 8.'])
w4.append([])
w4.append(['Level', 'Difficulty', 'Balance found', 'Robot wins %', 'Robot Anchor %', 'Ramp target', 'Without newest tower: wins / Anchor', 'Without Rails: wins / Anchor'])
for r in W4ROWS: w4.append(r)
w4.append([])
w4.append(['Best plans (20, Hard and Expert): towers used', ', '.join(f'{k} {v}' for k, v in W4USE)])
w4.append(['After fix D (Dec 5 range-fix run)', 'Rails needed on 1 of 10 Hard and Expert cells (W4-L1 Expert 60/48 without Rails), Poison Fog no longer a must-have. That run also cut the planned long-range towers a second time (fixed). Full World 4 rerun with the new numbers is the next step.'])
w4.append(['Read (first pass, before D)', 'Rails are in every best plan and three levels cannot be won without them: the Rail problem moves into World 4 unless range is priced (decision A). Poison Fog is required on W4-L4 (needs a second answer to Barnacle Brutes). Net Launcher is almost never built (needs a real job). Removing a tower sometimes scores higher: robot search noise.'])
for i, w in enumerate([14, 11, 13, 12, 13, 11, 30, 26], 1): w4.column_dimensions[L(i)].width = w
w4.cell(1, 1).font = B; [setattr(w4.cell(3, i), 'font', B) for i in range(1, 9)]
wb.save('/home/claude/tests/Rift Runners Power Plan.xlsx')
print('saved', ws.max_row, wd.max_row, wc.max_row)
