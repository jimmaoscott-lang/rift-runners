"""Every tower and upgrade against still creatures. Usage: python3 -I tower_audit.py WORLD LEVEL types,comma wisp SECONDS SPEED (serve dist on 8765)."""
import asyncio, sys, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
W.URL = "http://localhost:8765/rift-runners-studio/"
RUN = """async ([type, spec, kinds, secs, speed]) => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.paused = false; e.crystals = 999999; e.anchorHp = 99999; e.phase = 'wave';
  const path = e.paths[0]; let pad = null;
  const tries = [];
  for (const s of [0.5,0.4,0.6,0.3,0.7,0.2,0.8]) { const t = path.pointAt(s);
    for (let r = 0; r < 420 && !pad; r += 8) for (let a = 0; a < 6.3; a += 0.25) { const x = t.x + r*Math.cos(a), y = t.y + r*Math.sin(a); if (e.evaluateFreePlacement(x,y,type).valid) { pad = {x,y,s}; break; } if (pad) break; }
    if (pad) break; }
  if (!pad) return {err:'no spot'};
  let best = 1e9; for (let s = 0.02; s < 0.98; s += 0.004) { const t = path.pointAt(s), dd = Math.hypot(t.x-pad.x, t.y-pad.y); if (dd < best) { best = dd; pad.s = s; } }
  const q = {id:'q'+Math.random(), kind: ['spike','golem','gravity','fog'].includes(type)?'trail':'tower', x:pad.x, y:pad.y, s:pad.s, def:null}; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[0]; if (!d) return {err:'not placed'};
  e.selectedDef = d; e.upgradeSelected(); e.upgradeSelected(); if (spec) e.upgradeSelected(spec); e.selectedDef = null;
  const cs = kinds.map((ty,i) => { e.spawnCreature(ty, 1, pad.s + (i - 1) * 0.008, 0, false, 0); const c = e.creatures[e.creatures.length-1]; c.speed = c.speed * speed; c.maxHp = 1e6; c.hp = 5e5; c.shieldTimer = 0; return c; });
  const rec = cs.map(c => ({ty:c.type, start:c.hp, slow:1, freeze:0, shred:0, corrode:0, burn:0, pin:0, maxStep:0, prevS:c.s, back:0, last:c.hp}));
  const t0 = performance.now();
  await new Promise(res => { const tick = () => { cs.forEach((c,i) => { const r = rec[i]; r.slow = Math.min(r.slow, c.slowMult); r.freeze = Math.max(r.freeze, c.freezeTimer); r.shred = Math.max(r.shred, c.armorShredTimer); r.corrode = Math.max(r.corrode, c.corrodeTimer); r.burn = Math.max(r.burn, c.burnTimer); r.pin = Math.max(r.pin, c.pinTimer||0); if (c.s < r.prevS - 1e-6) r.back += r.prevS - c.s; r.prevS = c.s; });
      if (performance.now() - t0 > secs*1000) res(); else requestAnimationFrame(tick); }; tick(); });
  return { level:d.level, spec:d.spec, down:d.downTimer, lost: rec.map((r,i) => Math.round(r.start - cs[i].hp)), slow: rec.map(r => +r.slow.toFixed(2)), freeze: rec.map(r => +r.freeze.toFixed(2)), shred: rec.map(r => +r.shred.toFixed(1)), corrode: rec.map(r=>+r.corrode.toFixed(1)), burn: rec.map(r => +r.burn.toFixed(1)), pin: rec.map(r=>+r.pin.toFixed(1)), back: rec.map(r => +r.back.toFixed(3)), held: d.holding.length, specNow: d.spec, paused:e.paused, phase:e.phase, n:e.creatures.length };
}"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    world, level = int(sys.argv[1]), int(sys.argv[2])
    pg = await W.open_level(b, 1366, 768, world=world, level=level, diff='Normal'); await pg.wait_for_timeout(1200)
    print("open", await pg.evaluate("()=>window.__eng.level.id"), flush=True)
    for type_ in sys.argv[3].split(','):
      for spec in [None,'a','b']:
        r = await pg.evaluate(RUN, [type_, spec, [sys.argv[4]]*5, float(sys.argv[5]), float(sys.argv[6])])
        print(type_, spec or 'L3', json.dumps(r), flush=True)
    print("ERRS", [x[:200] for x in pg._errs][:5])
    await b.close()
asyncio.run(main())
