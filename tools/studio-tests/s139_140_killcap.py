"""S-139 and S-140 check (kill crystal cap, gauge, one-time tip).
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

async def place(pg, typ, n, picked, near=None):
    spots = await pg.evaluate(SPOTS, typ)
    if near: spots = [s for s in spots if s[3] < near]
    got = 0; step = max(1, len(spots)//(n*2)) if spots else 1
    for s in [spots[i] for i in range(step//2, len(spots), step)]:
        if got >= n: break
        if any(abs(s[0]-q[0]) < 60 and abs(s[1]-q[1]) < 60 for q in picked): continue
        await pg.evaluate("(t)=>{const e=window.__eng; e.buildSel=null; e.selectBuild(t)}", typ)
        sx, sy = await pg.evaluate(TOSCREEN, s)
        await pg.mouse.move(sx, sy); await pg.wait_for_timeout(60); await pg.mouse.click(sx, sy); await pg.wait_for_timeout(120)
        if await pg.evaluate("([x,y])=>window.__eng.defenders.some(d=>Math.abs(d.pad.x-x)<2&&Math.abs(d.pad.y-y)<2)", s):
            got += 1; picked.append(s)
    await pg.evaluate("()=>{const e=window.__eng; e.buildSel=null; if(e.clearSelection) e.clearSelection()}")
    return got

GEOM = r"""() => { const g = document.querySelector('[data-testid=kill-crystal-gauge]'); if (!g) return null; const r = g.getBoundingClientRect();
  const hit = (a,b)=>!(a.right<=b.left||a.left>=b.right||a.bottom<=b.top||a.top>=b.bottom);
  const others = [...document.querySelectorAll('button,[role=button],input,select')].filter(e=>e!==g && !g.contains(e) && e.offsetParent && e.tagName!=='CANVAS').map(e=>({t:(e.innerText.trim()||e.getAttribute('aria-label')||e.title||'').replace(/\s+/g,' ').slice(0,40), r:e.getBoundingClientRect()})).filter(o=>o.r.width>0&&hit(r,o.r)).map(o=>o.t);
  const e = window.__eng; const cr = e.canvas.getBoundingClientRect(); let pathIn = 0, n = 0, minPathPx = 1e9;
  for (let s = 0; s <= 1.0001; s += 0.0025) { const p = e.path.pointAt(s); const q = e.worldToScreen(p.x, p.y); const x = cr.left+q.x, y = cr.top+q.y; n++;
    if (x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom) pathIn++;
    const dx = Math.max(r.left-x,0,x-r.right), dy = Math.max(r.top-y,0,y-r.bottom); minPathPx = Math.min(minPathPx, Math.hypot(dx,dy)); }
  const fs = [...g.querySelectorAll('span')].map(s=>({t:s.innerText.replace(/\s+/g,' ').trim(), px:parseFloat(getComputedStyle(s).fontSize), font:getComputedStyle(s).fontFamily.split(',')[0]}));
  return {rect:{x:Math.round(r.left),y:Math.round(r.top),w:Math.round(r.width),h:Math.round(r.height)}, inView:r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight, overlaps:others, pathPointsUnder:pathIn, pathGapPx:Math.round(minPathPx), fonts:fs, title:g.title}; }"""
COVERED = r"""(type) => { const g = document.querySelector('[data-testid=kill-crystal-gauge]').getBoundingClientRect(); const e = window.__eng; const cr = e.canvas.getBoundingClientRect(); let all = 0, under = 0;
  for (let y = 60; y < 900; y += 20) for (let x = 40; x < 1600; x += 20) { const c = e.evaluateFreePlacement(x, y, type); if (!c || !c.valid) continue; all++; const q = e.worldToScreen(c.x, c.y); const sx = cr.left+q.x, sy = cr.top+q.y; if (sx>=g.left&&sx<=g.right&&sy>=g.top&&sy<=g.bottom) under++; }
  return {all, under}; }"""
TIP = r"""() => { const t = document.querySelector('[data-testid=kill-cap-tip]'); if (!t) return null; const card = t.firstElementChild.getBoundingClientRect();
  const ps = [...t.querySelectorAll('p')].map(p=>({t:p.innerText.trim(), px:parseFloat(getComputedStyle(p).fontSize), font:getComputedStyle(p).fontFamily.split(',')[0]}));
  const b = (id)=>{const e=t.querySelector(`[data-testid=${id}]`); if(!e) return null; const r=e.getBoundingClientRect(); return {t:e.innerText.trim(), w:Math.round(r.width), h:Math.round(r.height), inView:r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth}};
  return {ps, speak:b('kill-cap-tip-speak'), ok:b('kill-cap-tip-ok'), cardInView: card.top>=0&&card.bottom<=innerHeight&&card.left>=0&&card.right<=innerWidth}; }"""
SAVED = f"()=>{{try{{return JSON.parse(localStorage.getItem('{KEY}')).seenKillCapTip}}catch(e){{return 'ERR'}}}}"

async def build_army(pg):
    await pg.evaluate("()=>window.__eng.grantCrystals(6000)")
    picked = []
    got = {}
    for typ, n in (("rail", 3), ("archer", 12), ("frost", 2)):
        try: got[typ] = await place(pg, typ, n, picked, near=140)
        except Exception as ex: got[typ] = f"ERR {ex}"
    return got

async def play_waves(pg, waves, handle_tip, max_s=260):
    """Poll while playing. Returns samples. handle_tip(pg, sample) is called when the tip is open."""
    samples = []; t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < max_s:
        st = await pg.evaluate(POLL); samples.append(st)
        if st["tip"]:
            await handle_tip(pg, st); continue
        if st["wave"] > waves or st["phase"] in ("victory", "done", "defeat", "lost"): break
        if st["phase"] in ("build", "between"): await pg.evaluate("()=>window.__eng.callWave()")
        if st["phase"] == "milestone": break
        await pg.wait_for_timeout(120)
    return samples

def cap_facts(samples, cap):
    over = [s for s in samples if s["wkc"] > cap + 1e-6]
    by_wave = {}
    for s in samples: by_wave.setdefault(s["wave"], []).append(s)
    reached = [w for w, ss in by_wave.items() if any(abs(x["wkc"] - cap) < 1e-6 for x in ss)]
    # kill pay stops: two samples in the same wave, both at the cap, more kills, same crystals
    frozen_pairs = 0; paid_after_cap = []
    for w, ss in by_wave.items():
        at = [x for x in ss if abs(x["wkc"] - cap) < 1e-6 and x["phase"] == ss[0]["phase"] and not x["tip"]]
        at = [x for x in ss if abs(x["wkc"] - cap) < 1e-6 and x["phase"] == "wave"]
        if len(at) >= 2 and at[-1]["kills"] > at[0]["kills"]:
            if abs(at[-1]["cr"] - at[0]["cr"]) < 0.01: frozen_pairs += 1
            else: paid_after_cap.append({"wave": w, "kills": [at[0]["kills"], at[-1]["kills"]], "cr": [at[0]["cr"], at[-1]["cr"]]})
    resets = []
    waves = sorted(by_wave)
    for a, b in zip(waves, waves[1:]):
        first = by_wave[b][0]["wkc"]; resets.append({"wave": b, "first_sample": first, "prev_max": max(x["wkc"] for x in by_wave[a])})
    # label against the engine
    lab_bad = []
    for i, s in enumerate(samples):
        if s["label"] is None:
            # the gauge leaves with the battle HUD when the level ends
            if s["phase"] in ("wave", "build", "between"): lab_bad.append({"i": i, "why": "no gauge"})
            continue
        full = s["wkc"] >= cap - 1e-6
        want = "Read to earn more!" if full else f"Kill crystals {round(s['wkc'])}/{cap}"
        if s["label"] != want:
            # the HUD gets a fresh snapshot a few times a second, so the label may trail by a few samples
            def lab(x): return "Read to earn more!" if x["wkc"] >= cap - 1e-6 else f"Kill crystals {round(x['wkc'])}/{cap}"
            if s["label"] not in [lab(x) for x in samples[max(0, i-6):i]]: lab_bad.append({"i": i, "label": s["label"], "engine": s["wkc"], "wave": s["wave"]})
    return {"over": len(over), "reached_waves": reached, "frozen_pairs": frozen_pairs, "paid_after_cap": paid_after_cap, "resets": resets, "label_bad": lab_bad[:6], "label_bad_n": len(lab_bad), "n": len(samples),
            "max_by_wave": {w: max(x["wkc"] for x in ss) for w, ss in by_wave.items()}}

PARTS = os.environ.get("PARTS", "ABCD")
async def part_a(b):

        # ---------- A: W2-L2 Normal, old save with no seenKillCapTip ----------
        ctx = await new_ctx(b)
        pg = await open_level(ctx, 2, 2)
        LOG["A_opened"] = pg._picked
        cap = await pg.evaluate("()=>{const e=window.__eng; return {world:e.level.worldId, id:e.level.id}}")
        LOG["A_level"] = cap
        ck("A_old_save_loads_flag_false", (await pg.evaluate(SAVED)) in (None, False), await pg.evaluate(SAVED))
        st0 = await pg.evaluate(POLL)
        ck("A_gauge_starts_0_of_40", st0["label"] == "Kill crystals 0/40", st0["label"])
        g = await pg.evaluate(GEOM); LOG["A_geom"] = g
        ck("A_gauge_in_view", g and g["inView"], g and g["rect"])
        ck("A_gauge_overlaps_no_button", g and not g["overlaps"], g and g["overlaps"])
        ck("A_gauge_not_on_path", g and g["pathPointsUnder"] == 0, f"path points under {g and g['pathPointsUnder']}, nearest path {g and g['pathGapPx']} px")
        ck("A_gauge_about_110_wide", g and 100 <= g["rect"]["w"] <= 125, g and g["rect"])
        LOG["A_spots_under_gauge"] = {t: await pg.evaluate(COVERED, t) for t in ("archer", "golem")}
        await pg.screenshot(path=f"{OUT}/s140_{TAG}_start.png")
        LOG["A_placed"] = await build_army(pg)
        await pg.evaluate("()=>window.__eng.setSpeed(2, true)")
        tipinfo = {}
        async def on_tip(pg, st):
            if "facts" not in tipinfo:
                tipinfo["at"] = st; tipinfo["facts"] = await pg.evaluate(TIP)
                await pg.screenshot(path=f"{OUT}/s140_{TAG}_tip.png")
                # battle is held: nothing moves for a second
                a = await pg.evaluate("()=>window.__eng.creatures.map(c=>Math.round(c.s*1e5))"); await pg.wait_for_timeout(900)
                c = await pg.evaluate("()=>window.__eng.creatures.map(c=>Math.round(c.s*1e5))"); tipinfo["held"] = (a == c, len(a))
                tipinfo["saved_before_ok"] = await pg.evaluate(SAVED)
                await pg.locator("[data-testid=kill-cap-tip-speak]").click(); await pg.wait_for_timeout(200)
                tipinfo["still_open_after_speak"] = await pg.evaluate("()=>!!document.querySelector('[data-testid=kill-cap-tip]')")
            await pg.locator("[data-testid=kill-cap-tip-ok]").click(); await pg.wait_for_timeout(300)
            tipinfo["opens"] = tipinfo.get("opens", 0) + 1
            tipinfo["saved_after_ok"] = await pg.evaluate(SAVED)
            tipinfo["hold_after_ok"] = await pg.evaluate("()=>window.__eng.externalHold")
        samples = await play_waves(pg, 7, on_tip)
        f = cap_facts(samples, 40); LOG["A_cap"] = f
        await pg.screenshot(path=f"{OUT}/s140_{TAG}_late.png")
        full = [s for s in samples if s["label"] == "Read to earn more!"]
        ck("A_never_over_cap", f["over"] == 0, f["max_by_wave"])
        ck("A_cap_reached", len(f["reached_waves"]) >= 1, f["max_by_wave"])
        ck("A_kill_pay_stops_at_cap", f["frozen_pairs"] >= 1 and not f["paid_after_cap"], f"waves with more kills and no pay {f['frozen_pairs']}; paid after cap {f['paid_after_cap']}")
        ck("A_resets_each_wave", f["resets"] and all(r["first_sample"] < 40 for r in f["resets"]), f["resets"])
        ck("A_label_follows_engine", f["label_bad_n"] == 0, f"{f['label_bad_n']} of {f['n']} samples off: {f['label_bad']}")
        ck("A_full_text_shown", len(full) >= 1, len(full))
        ck("A_tip_opened_once", tipinfo.get("opens") == 1, tipinfo.get("opens"))
        tf = tipinfo.get("facts") or {}
        LOG["A_tip"] = tipinfo
        want = "Kills pay up to 40 crystals each wave. Read words in the Forge to earn the rest."
        ck("A_tip_text_exact", tf.get("ps") and tf["ps"][0]["t"] == want, tf.get("ps"))
        ck("A_tip_no_spanish_when_off", tf.get("ps") and len(tf["ps"]) == 1, tf.get("ps"))
        ck("A_tip_at_first_fill", tipinfo.get("at") and abs(tipinfo["at"]["wkc"] - 40) < 1e-6, tipinfo.get("at"))
        ck("A_tip_holds_battle", tipinfo.get("held") and tipinfo["held"][0] and tipinfo["held"][1] > 0, tipinfo.get("held"))
        ck("A_tip_speaker_and_ok_44px", tf.get("speak") and tf.get("ok") and tf["speak"]["h"] >= 44 and tf["ok"]["h"] >= 44 and tf["speak"]["inView"] and tf["ok"]["inView"], f"{tf.get('speak')} {tf.get('ok')}")
        ck("A_tip_card_fits", tf.get("cardInView"))
        ck("A_speaker_keeps_tip_open", tipinfo.get("still_open_after_speak"))
        ck("A_flag_saved_on_ok", tipinfo.get("saved_before_ok") in (None, False) and tipinfo.get("saved_after_ok") is True, f"{tipinfo.get('saved_before_ok')} -> {tipinfo.get('saved_after_ok')}")
        ck("A_battle_resumes_after_ok", tipinfo.get("hold_after_ok") is False, tipinfo.get("hold_after_ok"))
        await close_pg(pg)
        # reload in the same browser profile: the tip must stay away
        pg = await open_level(ctx, 2, 2)
        ck("A2_flag_kept_after_reload", (await pg.evaluate(SAVED)) is True, await pg.evaluate(SAVED))
        await build_army(pg); await pg.evaluate("()=>window.__eng.setSpeed(2, true)")
        t2 = {"opens": 0}
        async def on_tip2(pg, st):
            t2["opens"] += 1; await pg.locator("[data-testid=kill-cap-tip-ok]").click(); await pg.wait_for_timeout(300)
        s2 = await play_waves(pg, 5, on_tip2); f2 = cap_facts(s2, 40)
        ck("A2_cap_reached_again", len(f2["reached_waves"]) >= 1, f2["max_by_wave"])
        ck("A2_no_tip_after_reload", t2["opens"] == 0, t2["opens"])
        await close_pg(pg); await ctx.close()

async def part_b(b):
        # ---------- B: Spanish help on ----------
        ctx = await new_ctx(b, settings={"spanishCaptions": True})
        pg = await open_level(ctx, 2, 2); await build_army(pg); await pg.evaluate("()=>window.__eng.setSpeed(2, true)")
        tb = {}
        async def on_tipb(pg, st):
            if "facts" not in tb: tb["facts"] = await pg.evaluate(TIP); await pg.screenshot(path=f"{OUT}/s140_{TAG}_tip_es.png")
            await pg.locator("[data-testid=kill-cap-tip-ok]").click(); await pg.wait_for_timeout(300)
        await play_waves(pg, 7, on_tipb)
        ps = (tb.get("facts") or {}).get("ps") or []
        LOG["B_tip"] = tb.get("facts")
        ck("B_spanish_line_shown", len(ps) == 2 and ps[1]["t"] == "Las bajas dan hasta 40 cristales por oleada. Lee palabras en la Forja para ganar el resto.", ps)
        ck("B_spanish_tip_fits", (tb.get("facts") or {}).get("cardInView"))
        await close_pg(pg); await ctx.close()

async def part_c(b):
        # ---------- C: Level 1 spotlight tutorial ----------
        ctx = await new_ctx(b)
        pg = await open_level(ctx, 1, 1, skip_tut=False)
        tut = await pg.evaluate("()=>!!document.querySelector('[role=dialog][aria-label^=\"Tutorial step\"]')")
        LOG["C_tutorial_showing"] = tut
        stc = await pg.evaluate(POLL); LOG["C_start"] = stc
        ck("C_tutorial_is_running", tut)
        ck("C_gauge_in_level_1", stc["label"] == "Kill crystals 0/40", stc["label"])
        gc = await pg.evaluate(GEOM); LOG["C_geom"] = gc
        await pg.screenshot(path=f"{OUT}/s140_{TAG}_tutorial.png")
        # fill the gauge by hand (the tutorial's wave pays far less than 40)
        await pg.evaluate("()=>{window.__eng.waveKillCrystals = 40}"); await pg.wait_for_timeout(900)
        a = await pg.evaluate(POLL)
        ck("C_no_tip_during_tutorial", not a["tip"], a)
        ck("C_full_label_during_tutorial", a["label"] == "Read to earn more!", a["label"])
        # leave the tutorial with the real buttons
        for _ in range(8):
            if not await pg.evaluate("()=>!!document.querySelector('[role=dialog][aria-label^=\"Tutorial step\"]')"): break
            for name in ["Yes, skip", "Skip tutorial"]:
                l = pg.get_by_role("button", name=name, exact=True)
                try:
                    if await l.count() and await l.first.is_visible(): await l.first.click(); break
                except Exception: pass
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{window.__eng.tutorialFreeze=false}"); await pg.wait_for_timeout(700)
        a2 = await pg.evaluate(POLL); LOG["C_after_skip"] = a2
        ck("C_no_tip_same_wave_after_tutorial", not a2["tip"], a2)
        w0 = a2["wave"]
        for _ in range(200):
            s = await pg.evaluate(POLL)
            if s["tip"] or s["wave"] > w0 + 1: break
            if s["phase"] in ("build", "between"): await pg.evaluate("()=>window.__eng.callWave()")
            elif s["phase"] == "wave" and s["wave"] == w0:
                await pg.evaluate("()=>{const e=window.__eng; e.spawnQueue=[]; for(const c of e.creatures) c.hp=0.01; if(!e.defenders.length){e.creatures=[]}}")
            await pg.wait_for_timeout(250)
        a3 = await pg.evaluate(POLL); LOG["C_next_wave"] = a3
        ck("C_tip_at_next_wave", a3["tip"] and a3["wave"] == w0 + 1, a3)
        await close_pg(pg); await ctx.close()

async def part_d(b):
        # ---------- D: other worlds ----------
        ctx = await new_ctx(b, progress_extra={"seenKillCapTip": True})
        for (w, l) in ((1, 3), (3, 4), (3, 6)):
            pg = await open_level(ctx, w, l)
            s = await pg.evaluate(POLL); g = await pg.evaluate(GEOM)
            cov = {t: await pg.evaluate(COVERED, t) for t in ("archer", "golem")}
            LOG[f"D_w{w}l{l}"] = {"label": s["label"], "geom": g, "spots_under": cov, "opened": pg._picked}
            ck(f"D_w{w}l{l}_gauge", s["label"] == "Kill crystals 0/40" and g and g["inView"] and not g["overlaps"], f"{s['label']} {g and g['overlaps']}")
            ck(f"D_w{w}l{l}_not_on_path", g and g["pathPointsUnder"] == 0, f"under {g and g['pathPointsUnder']}, gap {g and g['pathGapPx']} px")
            await pg.screenshot(path=f"{OUT}/s140_{TAG}_w{w}l{l}.png")
            if (w, l) == (3, 4):
                # tap the gauge: it speaks its label and the battle screen stays as it was
                try:
                    await pg.evaluate("()=>{window.__said=[]}")
                    await pg.locator("[data-testid=kill-crystal-gauge]").click(timeout=3000); await pg.wait_for_timeout(1500)
                    said = await pg.evaluate("()=>window.__said"); after = await pg.evaluate(POLL)
                    ck("D_gauge_tap_speaks_label", any("Kill crystals" in x for x in said) and after["phase"] == s["phase"] and after["label"] == s["label"], f"said {said}")
                except Exception as ex: ck("D_gauge_tap_speaks_label", False, ex)
            await close_pg(pg)
        await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        for name, fn in (("A", part_a), ("B", part_b), ("C", part_c), ("D", part_d)):
            if name not in PARTS: continue
            try: await fn(b)
            except Exception as ex:
                import traceback; ck(f"{name}_ran_to_end", False, traceback.format_exc()[-500:])
        await b.close()
    LOG["console_errors"] = sorted(set(LOG["console_errors"]))
    bad = [k for k, v in LOG["checks"].items() if not v["ok"]]
    LOG["summary"] = f"{len(LOG['checks']) - len(bad)} of {len(LOG['checks'])} pass; fails: {bad}"
    print(json.dumps(LOG, indent=1))

asyncio.run(main())
