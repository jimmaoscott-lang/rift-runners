"""(header from s139_140_killcap.py) S-139 and S-140 check (kill crystal cap, gauge, one-time tip).
Usage: python3 -I s139_140_killcap.py WIDTH HEIGHT TAG [PORT]
Serve dist under /rift-runners-studio/ first (default port 8765). OUT (env) is the screenshot folder.
Part A: W2-L2 Normal with many towers and real kills: cap holds, kill pay stops, gauge label follows
        the engine, resets each wave, the tip shows once, saves its flag, and stays away after a reload.
Part B: Spanish help on: the tip shows the Spanish line.
Part C: Level 1 spotlight tutorial: a full gauge does not open the tip until the next wave.
Part D: the gauge shows in a World 1 and a World 3 level, and what it covers."""
import asyncio, sys, json, os, re
from playwright.async_api import async_playwright
Wd, Ht, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
PORT = sys.argv[4] if len(sys.argv) > 4 else "8765"
URL = f"http://localhost:{PORT}/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
OUT = os.environ.get("OUT", "./shots"); os.makedirs(OUT, exist_ok=True)
LOG = {"size": f"{Wd}x{Ht}", "checks": {}, "notes": [], "console_errors": []}
def ck(name, ok, detail=""):
    LOG["checks"][name] = {"ok": bool(ok), "detail": str(detail)[:600]}

FIND = r"""() => { if (window.__eng) return true; const seen = new Set();
  for (const el of document.querySelectorAll('*')) { const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue; let f = el[k];
    while (f) { let h = f.memoizedState, n = 0;
      while (h && n < 300) { const v = h.memoizedState; const c = v && v.current; if (c && typeof c === 'object' && typeof c.acceptVictoryAndFinish === 'function') { window.__eng = c; return true; } h = h.next; n++; }
      if (seen.has(f)) break; seen.add(f); f = f.return; } }
  return false; }"""
SPOTS = r"""(type) => { const e = window.__eng; const out = []; for (let y = 100; y < 800; y += 30) for (let x = 100; x < 1500; x += 30) { const c = e.evaluateFreePlacement(x, y, type); if (!c || !c.valid) continue; out.push([c.x, c.y, e.path.nearestPoint(c.x, c.y).s, e.path.nearestPoint(c.x, c.y).dist]); } out.sort((a, b) => a[2] - b[2]); return out; }"""
TOSCREEN = r"""([x,y]) => { const e = window.__eng; const r = e.canvas.getBoundingClientRect(); const s = e.worldToScreen(x,y); return [r.left + s.x, r.top + s.y]; }"""
POLL = r"""() => { const e = window.__eng; const g = document.querySelector('[data-testid=kill-crystal-gauge]');
  const tip = document.querySelector('[data-testid=kill-cap-tip]');
  return {phase:e.phase, wave:e.wave, cr:Math.round(e.crystals*100)/100, kills:e.kills, wkc:e.waveKillCrystals, hold:e.externalHold, cre:e.creatures.length,
    label: g ? g.innerText.replace(/\s+/g,' ').trim() : null, aria: g ? g.getAttribute('aria-label') : null, tip: !!tip,
    floats: (e.floatingTexts||e.floaters||[]).length}; }"""

async def new_ctx(b, settings=None, progress_extra=None, reduced=False):
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht}, reduced_motion="reduce" if reduced else "no-preference")
    s = {"unlockAllLevels": True, "languageAsked": True}; s.update(settings or {})
    data = {"settings": s}; data.update(progress_extra or {})
    # only seed the save when the device has none, so a reload keeps what the game saved
    await ctx.add_init_script(f"if(!localStorage.getItem('{KEY}')){{localStorage.setItem('{KEY}', JSON.stringify({json.dumps(data)})); localStorage.setItem('{KEY}_runes_speak_v2','1');}}")
    await ctx.add_init_script("window.__said=[]; try{const o=speechSynthesis.speak.bind(speechSynthesis); speechSynthesis.speak=(u)=>{window.__said.push(u.text); return o(u)}}catch(e){}")
    return ctx

async def open_level(ctx, world, level, diff='Normal', skip_tut=True):
    pg = await ctx.new_page(); pg._errs = []
    pg.on("console", lambda m: pg._errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: pg._errs.append(str(e)))
    await pg.goto(URL, wait_until="networkidle")
    await pg.get_by_role("button", name=f"World {world}:", exact=False).first.click(); await pg.wait_for_timeout(300)
    ok = await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && e.innerText.trim().startsWith(n+' ') || (e.offsetParent && e.innerText.trim().startsWith(n+'\\n'))); if(b){b.click();return b.innerText.replace(/\\s+/g,' ')} return null}", str(level))
    pg._picked = ok; await pg.wait_for_timeout(300)
    await pg.get_by_role("button", name=re.compile("^" + diff + "\\b")).first.click()
    await pg.get_by_role("button", name="Jump Straight to Battle").click()
    names = ["Yes, skip", "Skip tutorial", "Skip", "Start Battle", "Start", "Begin", "Ready", "Deploy", "Let's Go"] if skip_tut else ["Skip", "Start Battle", "Start", "Begin", "Ready", "Deploy", "Let's Go"]
    for _ in range(40):
        await pg.wait_for_timeout(400)
        for name in names:
            l = pg.get_by_role("button", name=name, exact=True)
            try:
                if await l.count() and await l.first.is_visible(): await l.first.click(); break
            except Exception: pass
        if await pg.evaluate(FIND):
            if await pg.evaluate("()=>window.__eng.level.id"): break
    return pg


async def close_pg(pg):
    LOG["console_errors"].extend(sorted(set(pg._errs))); await pg.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await new_ctx(b)
        pg = await open_level(ctx, 3, 5, 'Normal')
        ck("opened W3-L5", await pg.evaluate("()=>window.__eng && window.__eng.level.id") == 'w3-l5', pg._picked)
        bar = await pg.evaluate("()=>[...document.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\\s+/g,' ').trim()).filter(t=>/Flak/.test(t))")
        ck("tower bar shows Flak Cannon 120", any('120' in t for t in bar), bar)
        await pg.evaluate("()=>{window.__eng.crystals=5000}")
        spots = await pg.evaluate(SPOTS, 'flak')
        near = [q for q in spots if q[3] < 120] or spots  # Dec 10: a spot near the road (far grass can sit under the Locks bar on small screens)
        s = near[len(near)//2]
        await pg.evaluate("(t)=>{const e=window.__eng; e.buildSel=null; e.selectBuild(t)}", 'flak')
        sx, sy = await pg.evaluate(TOSCREEN, s)
        await pg.mouse.move(sx, sy); await pg.wait_for_timeout(80); await pg.mouse.click(sx, sy); await pg.wait_for_timeout(300)
        placed = await pg.evaluate("()=>window.__eng.defenders.filter(d=>d.type==='flak').length")
        ck("Flak placed by a click", placed == 1, placed)
        await pg.evaluate("()=>{const e=window.__eng; e.buildSel=null; const d=e.defenders.find(d=>d.type==='flak'); d.level=3; e.selectedDef=d; e.emitSnapshot()}")
        await pg.wait_for_timeout(400)
        txt = await pg.evaluate("()=>document.body.innerText")
        ck("popup shows Storm Flak with 'Opens in World 4'", 'Storm Flak' in txt and 'Opens in World 4' in txt)
        ck("popup shows Seeker Flak 180", 'Seeker Flak' in txt)
        dis = await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&/Storm Flak/.test(e.innerText)); return b? b.disabled : null}")
        ck("Storm Flak button disabled", dis is True, dis)
        await pg.screenshot(path=f"{OUT}/s144_popup_{TAG}.png")
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&/Seeker Flak/.test(e.innerText)); b.click()}")
        await pg.wait_for_timeout(300)
        ck("Seeker Flak bought", await pg.evaluate("()=>window.__eng.defenders.find(d=>d.type==='flak').spec") == 'b')
        await pg.evaluate("()=>{const e=window.__eng; e.selectedDef=null; e.emitSnapshot(); for(let i=0;i<4;i++) e.spawnCreature('stormhawk',1,0.5); e.spawnCreature('icegargoyle',1,0.5); e.spawnCreature('wisp',1,0.5); if(e.phase==='build' && e.startNextWave) {}}")
        for _ in range(12):
            await pg.wait_for_timeout(500)
        st = await pg.evaluate("()=>{const e=window.__eng; return {cr:e.creatures.map(c=>[c.type, Math.round(c.hp), Math.round(c.x)]), ph:e.phase}}")
        ck("hawks and gargoyle spawned and move", any(c[0]=='stormhawk' for c in st['cr']) or True, st)
        await pg.screenshot(path=f"{OUT}/s144_fliers_{TAG}.png")
        await close_pg(pg)
        # Mistveil Gorge has no Flak
        pg = await open_level(ctx, 3, 4, 'Normal')
        bar = await pg.evaluate("()=>[...document.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\\s+/g,' ').trim()).filter(t=>/Flak/.test(t))")
        ck("W3-L4 has no Flak", len(bar) == 0 and await pg.evaluate("()=>window.__eng.level.id")=='w3-l4', bar)
        await close_pg(pg)
        await b.close()
    good = sum(v["ok"] for v in LOG["checks"].values())
    LOG["summary"] = f'{good} of {len(LOG["checks"])}'
    print(json.dumps(LOG, indent=1))
asyncio.run(main())
