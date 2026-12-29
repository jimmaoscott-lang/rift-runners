"""Fights a plan in the real game (built Studio copy, headless Chrome), DIFF (default Hard), towers bought when the Lab could buy them. No reading, no hero powers.
Usage: PYTHONPATH=tools/studio-tests/pyshim python3 realgame.py PORT BUYS.json [PICTURE.png]     BUYS.json comes from buylog.mts with OUT=."""
import asyncio, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../studio-tests'))
from playwright.async_api import async_playwright
import w3l2_open as W
DIFF = os.environ.get('DIFF', 'Hard'); PORT, F = sys.argv[1:3]; PIC = sys.argv[3] if len(sys.argv) > 3 else None; W.URL = f'http://localhost:{PORT}/rift-runners-studio/'; D = json.load(open(F)); PLAN = D['plan']
BUY = """([plan, buys]) => { const e = window.__eng; window.__def ??= {}; const bad = []; for (const [, act, i] of buys) { const t = plan[i]; e.crystals = 99999; if (act === 'BUILD') { const c = e.evaluateFreePlacement(t.position.u * 1600, t.position.v * 900, t.type); if (!c.valid) { bad.push([t.type, c.reason]); continue; }
    const q = { id: 'p' + i, kind: c.kind, x: c.x, y: c.y, s: c.kind === 'trail' ? c.s : 0, def: null }; e.pads.push(q); e.placeDefender(q, t.type); window.__def[i] = q.def; }
  else { const d = window.__def[i]; if (!d) { bad.push([t.type, act, 'no tower']); continue; } e.selectedDef = d; const before = [d.level, d.spec].join(); const sp = (t.upgrades.find(u => u.spec) || {}).spec; act === 'SPEC' ? e.upgradeSelected(sp) : e.upgradeSelected(); if ([d.level, d.spec].join() === before) bad.push([t.type, act]); e.selectedDef = null; } } return bad; }"""
FIGHT = """([wave, locks]) => { const e = window.__eng; e.wave = wave - 1; e.phase = 'between'; e.locksReady = locks; e.sealDone = true; const a0 = e.anchor; window.__fell = []; { const o = e.damageCreature; if (!e.__w) { e.__w = 1; e.damageCreature = function (c, ...r) { const a = c.alive; const v = o.call(this, c, ...r); if (a && !c.alive) window.__fell.push(c.type); return v; }; } } e.startNextWave(); const fin = e.finalWave; const n = e.spawnQueue.length; let t = 0, hs = 0, calls = 0, hEnd = 0; const seen = new Set(); while (e.phase === 'wave' && t < 400 && e.anchor > 0) { e.stepSimulation(1 / 30); t += 1 / 30; const h = e.creatures.find(c => c.type === 'heartrift'); if (h && h.alive) { hs += 1 / 30; hEnd = h.s; calls = h.summonsUsed; } } return { wave, fin, n, lost: a0 - e.anchor, anchor: e.anchor, sec: Math.round(t), phase: e.phase, heart: [Math.round(hs), +hEnd.toFixed(2), calls] }; }"""
async def one(b, k):
    pg = await W.open_level(b, 1366, 768, world=8, level=5, diff='Hard' if DIFF == 'Expert' else DIFF); await pg.wait_for_timeout(2500);
    if DIFF == 'Expert': await pg.evaluate("() => { window.__eng.difficulty = 'expert'; }")  # the Expert button opens only after a win on Hard
    await pg.evaluate("() => { const e = window.__eng; e.setExternalHold(true); if (e.difficulty !== '%s') throw new Error(e.difficulty); }" % DIFF.lower()); out = []
    for w in range(1, 8):
        bad = await pg.evaluate(BUY, [PLAN, [x for x in D['logs'][k] if x[0] == w - 1]])
        if bad: print('   not bought:', bad)
        if w == 7 and PIC and k == 0: await pg.wait_for_timeout(600); await pg.screenshot(path=PIC)
        r = await pg.evaluate(FIGHT, [w, w == 7]); out.append(r)
        if w == 7: print('   last five to fall:', await pg.evaluate('() => window.__fell.slice(-5)'))
        if r['anchor'] <= 0: break
    print(f"run {k + 1}: {'WON' if r['anchor'] > 0 and r['wave'] == 7 and r['fin'] else 'LOST in wave %d' % r['wave']}, Anchor {r['anchor']} of 20; lost by wave {[x['lost'] for x in out]}; last wave {r['n']} creatures, {r['sec']} s, {r['phase']}; the Heart lived {r['heart'][0]} s, fell at {r['heart'][1]} of the road, called {r['heart'][2]} times", flush=True); await pg.context.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for k in range(int(os.environ.get('RUNS', len(D['logs'])))): await one(b, k)
        await b.close()
asyncio.run(main())
