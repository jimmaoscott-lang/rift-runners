"""S-285 in headless Chrome: the hop over road traps is drawing only. Checks the hop amount the engine computes for the
Ember Hound, Eel Strike and a plain creature over each trap and a Golem, that the creature's real place does not move,
Reduced Motion, and frame time for an 18 hound pack with and without the hop. Screenshots: shots/s285_*.png.
Usage: python3 -I s285_hop.py WIDTH HEIGHT"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
OUT = '/home/claude/tests/shots'; R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d != "" else ""), flush=True)
SETUP = """async ([trap, types]) => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999;
  const t = e.paths[0].pointAt(0.5); const q = { id: 'qt' + Math.random(), kind: 'trail', x: t.x, y: t.y, s: 0.5, def: null }; e.pads.push(q); e.placeDefender(q, trap);
  const out = {};
  for (const type of types) { e.spawnCreature(type, 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.maxHp = c.hp = 100000; c.speed = 0;
    const x0 = c.x, y0 = c.y; await new Promise(r => setTimeout(r, 400));
    out[type] = { hop: +e.computeTrapHop(c, window.__CRE ? window.__CRE[type] : e.constructor.prototype && c.cfg || {leapsTraps: undefined}).toFixed(2), moved: Math.hypot(c.x - x0, c.y - y0) < 0.01, near: Math.hypot(c.x - t.x, c.y - t.y) < 6, hp: c.hp }; }
  return { out, calm: e.isCalmMotion(), box: (() => { const r = e.canvas.getBoundingClientRect(); const sx = r.width / e.canvas.width, sy = r.height / e.canvas.height; return { x: r.left + t.x * sx * (e.canvas.width / (e.W || e.width || e.canvas.width)), y: r.top + t.y * sy * (e.canvas.height / (e.H || e.height || e.canvas.height)) }; })() }; }"""
FRAMES = """async (hop) => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.phase = 'wave';
  if (!e.__origHop) e.__origHop = e.computeTrapHop; e.computeTrapHop = hop ? e.__origHop : function () { this.hopOverFogTmp = false; this.hopSortYTmp = arguments[0].y; return 0; };
  for (let i = 0; i < 18; i++) { e.spawnCreature('emberhound', 1, 0.44 + i * 0.004, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.maxHp = c.hp = 100000; }
  const ts = []; await new Promise(res => { let n = 0; const f = (t) => { ts.push(t); if (++n < 150) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
  const d = ts.slice(1).map((t, i) => t - ts[i]).sort((a, b) => a - b); e.computeTrapHop = e.__origHop;
  return { avg: +(d.reduce((a, b) => a + b, 0) / d.length).toFixed(2), p95: +d[Math.floor(d.length * 0.95)].toFixed(2), alive: e.creatures.filter(c => c.alive).length }; }"""
async def run(b, reduced):
    tag = f"{Wd}{'_calm' if reduced else ''}"
    pg = await W.open_level(b, Wd, Ht, world=5, level=4, diff='Normal', reduced=reduced); await pg.wait_for_timeout(5000)
    cfgprobe = await pg.evaluate("() => { const e = window.__eng; e.spawnCreature('emberhound', 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length-1]; return Object.keys(c).filter(k => typeof c[k] === 'object' && c[k] && 'leapsTraps' in c[k]); }")
    res = {}
    for trap in ['shocktrap', 'fog', 'spike', 'golem']:
        r = await pg.evaluate(SETUP.replace("window.__CRE ? window.__CRE[type] : e.constructor.prototype && c.cfg || {leapsTraps: undefined}", "({emberhound:{leapsTraps:true,leapsFog:true},eelstrike:{leapsTraps:true},cinderswarm:{}})[type]"), [trap, ['emberhound', 'eelstrike', 'cinderswarm']])
        res[trap] = r; await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}/s285_{trap}_{tag}.png")
    o = {t: res[t]['out'] for t in res}
    ck(f"[{tag}] Reduced Motion state is {reduced}", res['spike']['calm'] == reduced)
    for trap in ['shocktrap', 'spike', 'golem']:
        ck(f"[{tag}] {trap}: hound and eel hop, plain creature does not", o[trap]['emberhound']['hop'] > 0.8 and o[trap]['eelstrike']['hop'] > 0.8 and o[trap]['cinderswarm']['hop'] == 0, {k: v['hop'] for k, v in o[trap].items()})
    ck(f"[{tag}] fog: hound hops, eel and plain creature do not", o['fog']['emberhound']['hop'] > 0.8 and o['fog']['eelstrike']['hop'] == 0 and o['fog']['cinderswarm']['hop'] == 0, {k: v['hop'] for k, v in o['fog'].items()})
    ck(f"[{tag}] real place never moves (every creature stays on its road point)", all(v['moved'] and v['near'] for t in o.values() for v in t.values()))
    ck(f"[{tag}] hound unhurt by all three traps", all(o[t]['emberhound']['hp'] == 100000 for t in ['shocktrap', 'fog', 'spike']), {t: o[t]['emberhound']['hp'] for t in o})
    ck(f"[{tag}] eel is still hurt by fog and leaps the Spike Pit", o['fog']['eelstrike']['hp'] < 100000 and o['spike']['eelstrike']['hp'] == 100000, [o['fog']['eelstrike']['hp'], o['spike']['eelstrike']['hp']])
    if not reduced:
        await pg.evaluate("() => { const e = window.__eng; e.defenders = []; for (const s of [0.47, 0.5, 0.53]) { const t = e.paths[0].pointAt(s); const q = { id: 'f' + s, kind: 'trail', x: t.x, y: t.y, s, def: null }; e.pads.push(q); e.placeDefender(q, s === 0.5 ? 'fog' : 'shocktrap'); } }")
        a = []; 
        for hop in [True, False, True, False]: a.append(await pg.evaluate(FRAMES, hop))
        on = min(a[0]['avg'], a[2]['avg']); off = min(a[1]['avg'], a[3]['avg'])
        ck(f"[{tag}] 18 hound pack: frame time with the hop within 1.5 ms of without", on - off < 1.5, a)
        await pg.evaluate("() => { const e = window.__eng; e.creatures = []; for (let i = 0; i < 18; i++) e.spawnCreature('emberhound', 1, 0.44 + i * 0.006, 0, false, 0); }")
        await pg.wait_for_timeout(250); await pg.screenshot(path=f"{OUT}/s285_pack_{tag}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck(f"[{tag}] console clean", not errs, errs[:3])
    await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    await run(b, False); await run(b, True)
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
