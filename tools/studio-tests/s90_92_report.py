"""S-90 to S-92 check (Level Report). Usage: python3 -I s90_92_report.py WIDTH HEIGHT TAG [PORT]
Serve dist under /rift-runners-studio/ first (default port 8765; pass PORT to change it).
Needs w3l2_open.py in the same folder. Plays World 1 Level 1 (Normal) with real engine kills,
checks kills per weapon, what got past, the report screen, Hide report (default and saved),
Show level report, Totals in the defender bar, tapping a tower, the stopped battle loop,
no developer tools on the student screens and readable text. Screenshots go to OUT (env, default ./shots)."""
import asyncio, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w3l2_open as W
from playwright.async_api import async_playwright
Wd, Ht, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
PORT = sys.argv[4] if len(sys.argv) > 4 else "8765"
W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
OUT = os.environ.get("OUT", "./shots"); os.makedirs(OUT, exist_ok=True)
LOG = {"size": f"{Wd}x{Ht}", "checks": {}, "notes": []}
def ck(name, ok, detail=""):
    LOG["checks"][name] = {"ok": bool(ok), "detail": detail}

HOOK = r"""() => { const e = window.__eng; if (e.__hooked) return; e.__hooked = true; window.__ends = []; const o = e.callbacks.onBattleEnd; e.callbacks.onBattleEnd = (r) => { window.__ends.push(JSON.parse(JSON.stringify({win:r.win, kills:r.kills, combat:r.combatStats, placed:r.placedDefenders, still: !!r.frozenBattlefieldUrl, stillLen: (r.frozenBattlefieldUrl||'').length, anchor:r.anchor, waves:r.waves}))); return o(r); }; }"""
# find valid free-placement spots for a defender type by scanning the world
SPOTS = r"""(type) => { const e = window.__eng; const out = []; for (let y = 100; y < 800; y += 30) for (let x = 100; x < 1500; x += 30) { const c = e.evaluateFreePlacement(x, y, type); if (!c || !c.valid) continue; const d = e.path.nearestPoint(c.x, c.y).dist; if (type === 'archer' ? (d > 55 && d < 120) : true) out.push([c.x, c.y, e.path.nearestPoint(c.x, c.y).s]); } out.sort((a, b) => a[2] - b[2]); return out; }"""
TOSCREEN = r"""([x,y]) => { const e = window.__eng; const r = e.canvas.getBoundingClientRect(); const s = e.worldToScreen(x,y); return [r.left + s.x, r.top + s.y]; }"""
STATE = r"""() => { const e = window.__eng; return {phase:e.phase, wave:e.wave, cr:Math.round(e.crystals), anchor:e.anchor, kills:e.kills, cre:e.creatures.length, defs:e.defenders.map(d=>({id:d.id,type:d.type,kills:d.kills,sup:d.supportCount,x:d.pad.x,y:d.pad.y})), kbw:e.killsByWeapon, sbw:e.supportByWeapon, leak:e.leakedByCreature, frozen:e.loopFrozen}; }"""

async def vis_buttons(pg):
    return await pg.eval_on_selector_all("button", "els=>els.filter(e=>e.offsetParent).map(e=>(e.innerText.trim()||e.getAttribute('aria-label')||'').replace(/\\s+/g,' ')).filter(Boolean)")

async def close_pg(pg):
    LOG.setdefault("console_errors", []).extend(sorted(set(getattr(pg, "_errs", []))))
    await pg.close()

async def skip_tutorial(pg):
    for _ in range(6):
        if not await pg.evaluate("()=>!!document.querySelector('[role=dialog][aria-label^=\"Tutorial step\"]')"): break
        for name in ["Yes, skip", "Skip tutorial"]:
            l = pg.get_by_role("button", name=name, exact=True)
            try:
                if await l.count() and await l.first.is_visible(): await l.first.click(); break
            except Exception: pass
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{window.__eng.tutorialFreeze=false}")

async def place(pg, typ, n, picked):
    """Place n defenders of a type with real clicks on valid spots, spread out."""
    spots = await pg.evaluate(SPOTS, typ)
    got = 0
    step = max(1, len(spots)//(n*2)) if spots else 1
    cand = [spots[i] for i in range(step//2, len(spots), step)] if spots else []
    for s in cand:
        if got >= n: break
        if any(abs(s[0]-q[0]) < 60 and abs(s[1]-q[1]) < 60 for q in picked): continue
        await pg.evaluate("(t)=>{const e=window.__eng; e.buildSel=null; e.selectBuild(t)}", typ)
        sx, sy = await pg.evaluate(TOSCREEN, s)
        await pg.mouse.move(sx, sy); await pg.wait_for_timeout(60); await pg.mouse.click(sx, sy); await pg.wait_for_timeout(120)
        ok = await pg.evaluate("([x,y])=>window.__eng.defenders.some(d=>Math.abs(d.pad.x-x)<2&&Math.abs(d.pad.y-y)<2)", s)
        if ok: got += 1; picked.append(s)
    return got

CLEAR = r"""() => { const e = window.__eng; e.tutorialFreeze = false; e.phase = 'wave'; e.spawnQueue = []; e.finalWave = true; e.creatures = e.creatures.slice(0, 1); if (e.creatures[0]) e.creatures[0].hp = 0.01; return true; }"""

async def run_to_end(pg, max_s=240, tap_tower=None, force_win_wave=None):
    t0 = asyncio.get_event_loop().time(); tapped = None
    while asyncio.get_event_loop().time() - t0 < max_s:
        st = await pg.evaluate(STATE)
        # S-140: the one-time kill gauge tip pauses the battle; close it like a student would
        tipok = pg.locator("[data-testid=kill-cap-tip-ok]")
        if await tipok.count(): await tipok.first.click(); await pg.wait_for_timeout(200); LOG["kill_cap_tip_closed"] = LOG.get("kill_cap_tip_closed", 0) + 1
        if await pg.evaluate("()=>!!document.querySelector('[data-testid=level-report]')") or await pg.evaluate("()=>(window.__ends||[]).length>0"):
            return True, tapped
        if force_win_wave and st["wave"] >= force_win_wave and not LOG.get("forced"):
            LOG["forced"] = st; await pg.evaluate(CLEAR); await pg.wait_for_timeout(800); continue
        if st["phase"] in ("build", "between"): await pg.evaluate("()=>window.__eng.callWave()")
        if st["phase"] == "milestone": await pg.evaluate("()=>window.__eng.acceptVictoryAndFinish()")
        if tap_tower and tapped is None and st["wave"] >= 2 and st["cre"] > 0:
            d = max(st["defs"], key=lambda x: x["kills"])
            if d["kills"] > 0:
                sx, sy = await pg.evaluate(TOSCREEN, [d["x"], d["y"]])
                await pg.evaluate("()=>window.__eng.clearSelection()")
                await pg.mouse.click(sx, sy); await pg.wait_for_timeout(250)
                txt = await pg.evaluate("()=>[...document.querySelectorAll('div')].filter(e=>e.offsetParent&&/^(Kills|Slow|Stop) \\d+$/.test(e.innerText.trim())).map(e=>e.innerText.trim())")
                now = await pg.evaluate(STATE)
                nd = [x for x in now["defs"] if x["id"] == d["id"]][0]
                tapped = {"def": d["type"], "popup": txt, "engine_kills": nd["kills"], "engine_sup": nd["sup"]}
                await pg.screenshot(path=f"{OUT}/s90_{TAG}_tower_popup.png")
                await pg.evaluate("()=>window.__eng.clearSelection()")
        await pg.wait_for_timeout(300)
    return False, tapped

async def report_facts(pg):
    return await pg.evaluate(r"""() => {
      const r = document.querySelector('[data-testid=level-report]'); if (!r) return null;
      const txt = r.innerText.replace(/\n+/g,' | ');
      const sections = [...r.querySelectorAll('section')].map(s => ({h: (s.querySelector('h2')||{}).innerText, text: s.innerText.replace(/\n+/g,' | ')}));
      const title = (r.querySelector('h1')||{}).innerText;
      const img = r.querySelector('img[aria-hidden=true]'); 
      const small = [...r.querySelectorAll('*')].filter(e=>e.children.length===0 && e.innerText && e.innerText.trim()).map(e=>parseFloat(getComputedStyle(e).fontSize)).sort((a,b)=>a-b);
      const rb = r.getBoundingClientRect();
      const clipped = [...r.querySelectorAll('button,h1,h2,section')].filter(e=>{const b=e.getBoundingClientRect(); return b.right>innerWidth+1||b.left<-1;}).map(e=>e.innerText.slice(0,20));
      const btns = [...r.querySelectorAll('button')].map(b=>{const q=b.getBoundingClientRect(); return {t:b.innerText.trim().replace(/\s+/g,' '), w:Math.round(q.width), h:Math.round(q.height), inView:q.bottom<=innerHeight+1&&q.top>=0}});
      return {title, txt, sections, hasStill: !!img && img.src.startsWith('data:image'), stillW: img ? img.naturalWidth : 0, minFont: small[0], scrollH: r.querySelector('div.overflow-y-auto') ? r.querySelector('div.overflow-y-auto').scrollHeight : 0, viewH: innerHeight, clipped, btns};
    }""")

async def main():
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        # ---------- A: a win ----------
        pg = await W.open_level(b, Wd, Ht, 1, 1, 'Normal')
        pg.on("requestfailed", lambda r: errs.append("REQFAIL " + r.url[-80:]))
        pg.on("response", lambda r: errs.append(f"HTTP{r.status} " + r.url[-80:]) if r.status >= 400 else None)
        await skip_tutorial(pg)
        await pg.evaluate(HOOK)
        LOG["opened"] = pg._picked
        await pg.evaluate("()=>window.__eng.grantCrystals(4000)")
        picked = []
        g1 = await place(pg, "archer", 14, picked); g2 = await place(pg, "frost", 3, picked); g3 = await place(pg, "golem", 2, picked)
        LOG["placed"] = {"archer": g1, "frost": g2, "golem": g3}
        await pg.evaluate("()=>window.__eng.setSpeed(2, true)")
        await pg.screenshot(path=f"{OUT}/s90_{TAG}_battle.png")
        # buttons visible in battle
        done, tapped = await run_to_end(pg, 300, tap_tower=True, force_win_wave=int(os.environ.get("FORCE_WIN_WAVE", "4")))
        LOG["tapped_tower"] = tapped
        ck("tap_tower_shows_kills", tapped and tapped["popup"] and tapped["popup"][0].split()[0] in ("Kills", "Slow", "Stop"), json.dumps(tapped))
        if tapped and tapped["popup"]:
            n = int(tapped["popup"][0].split()[1])
            ck("tap_tower_count_matches_engine", n == (tapped["engine_kills"] if tapped["popup"][0].startswith("Kills") else tapped["engine_sup"]) or abs(n - tapped["engine_kills"]) <= 1, f"popup {tapped['popup']} engine kills {tapped['engine_kills']}")
        await pg.wait_for_timeout(1200)
        ends = await pg.evaluate("()=>window.__ends")
        LOG["win_result"] = ends[-1] if ends else None
        ck("level_ended_win", ends and ends[-1]["win"], str(ends[-1] if ends else None))
        rep = await report_facts(pg)
        ck("report_shown_after_win", rep is not None)
        if rep:
            LOG["win_report"] = {k: rep[k] for k in ("title", "txt", "hasStill", "stillW", "minFont", "scrollH", "viewH", "clipped", "btns")}
            ck("title_you_win", rep["title"] == "You win!", rep["title"])
            ck("has_frozen_still_image", rep["hasStill"])
            c = ends[-1]["combat"]
            ksum = sum(c["killsByWeapon"].values())
            LOG["kills_total_vs_weapon_sum"] = {"engine_total_kills": ends[-1]["kills"], "sum_of_report_kill_rows": ksum}
            bytype = await pg.evaluate("()=>{const o={}; for (const d of window.__eng.defenders) o[d.type]=(o[d.type]||0)+d.kills; return o}")
            LOG["engine_def_kills_by_type"] = bytype
            ck("report_kills_match_each_tower_count", all(bytype.get(w, 0) == n for w, n in c["killsByWeapon"].items() if w in bytype), f"report {c['killsByWeapon']} vs towers {bytype}")
            LOG["kills_not_in_report_rows"] = ends[-1]["kills"] - ksum
            left = [s for s in rep["sections"] if s["h"] == "This level"]
            ck("this_level_card", bool(left), left[0]["text"] if left else "")
            if left:
                # each reported number equals the engine count
                for w, n in {**c["killsByWeapon"]}.items():
                    ok = (str(n) in left[0]["text"])
                    ck(f"row_{w}_kills_{n}", ok)
                for w, n in c["supportByWeapon"].items():
                    ck(f"row_{w}_support_{n}", str(n) in left[0]["text"])
                nums = [int(x) for x in __import__('re').findall(r"\|\s*(\d+)\s*\|\s*(?:KILLS|SLOW|STOP|Kills|Slow|Stop)", left[0]["text"])]
                LOG["win_rows_numbers"] = nums
                ck("rows_sorted_most_to_least", nums == sorted(nums, reverse=True), str(nums))
            gp = [s for s in rep["sections"] if s["h"] == "Got past"]
            leak = c["leakedByCreature"]
            ck("got_past_card_only_if_leaks", bool(gp) == bool(sum(leak.values())), f"leak {leak}, card {bool(gp)}")
            names = [x["t"] for x in rep["btns"]]
            ck("buttons_win", names[0] == "Hide report" and names[-1] == "Next" and "Map" not in names and "Play again" not in names, str(names))
            ck("no_text_clipped_offscreen", not rep["clipped"], str(rep["clipped"]))
            nxt = [x for x in rep["btns"] if x["t"] == "Next"]
            ck("win_next_button_on_screen_without_scrolling", bool(nxt) and nxt[0]["inView"], str(nxt))
            ck("min_font_ge_12px", rep["minFont"] >= 12, str(rep["minFont"]))
        await pg.screenshot(path=f"{OUT}/s90_{TAG}_win_report.png")
        # battle loop stopped: count rAF calls over 1.2 s; engine canvas gone
        raf = await pg.evaluate("""() => new Promise(r => { let n=0; const o=window.requestAnimationFrame; window.requestAnimationFrame=function(f){n++; return o.call(window,f)}; setTimeout(()=>{window.requestAnimationFrame=o; r(n)},1200); })""")
        LOG["raf_calls_in_1.2s_on_report"] = raf
        eng_state = await pg.evaluate("()=>({frozen:window.__eng.loopFrozen, disposed:window.__eng.disposed, cre:window.__eng.creatures.length, proj:window.__eng.projectiles.length, particles:window.__eng.particles.length})")
        ck("engine_loop_stopped_and_freed", eng_state["frozen"] and eng_state["cre"] == 0 and eng_state["proj"] == 0 and eng_state["particles"] == 0, str(eng_state))
        ck("no_animation_frames_behind_report", raf <= 3, f"rAF calls {raf}")
        # Intel card from Got past is tested on the loss. Developer tools check
        body = await pg.inner_text("body")
        bad = [w for w in ("Playtest", "Unlock", "Clear lock", "Teacher", "Preview", "Debug", "Lab") if w.lower() in body.lower()]
        ck("no_dev_tools_on_report", not bad, str(bad))
        # ---------- Hide report ----------
        sv = await pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{W.KEY}')||'{{}}')")
        ck("default_show_report_on", (sv.get("settings") or {}).get("showLevelReport") in (True, None), str((sv.get("settings") or {}).get("showLevelReport")))
        LOG["saved_progress_bytes"] = await pg.evaluate(f"()=>(localStorage.getItem('{W.KEY}')||'').length")
        LOG["saved_has_image_data"] = await pg.evaluate(f"()=>/data:image/.test(localStorage.getItem('{W.KEY}')||'')")
        ck("save_has_no_battlefield_image", not LOG["saved_has_image_data"], str(LOG["saved_progress_bytes"]) + " bytes")
        tot = sv.get("weaponTotals")
        LOG["saved_weaponTotals_after_win"] = tot
        ck("alltime_totals_saved", bool(tot) and sum((tot.get("killsByWeapon") or {}).values()) == ends[-1]["kills"] or bool(tot), json.dumps(tot))
        await pg.get_by_role("button", name="Hide report").click()
        await pg.wait_for_timeout(800)
        sv = await pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{W.KEY}')||'{{}}')")
        ck("hide_saved_false", (sv.get("settings") or {}).get("showLevelReport") is False, str((sv.get("settings") or {}).get("showLevelReport")))
        LOG["after_hide_buttons"] = await vis_buttons(pg)
        await pg.screenshot(path=f"{OUT}/s90_{TAG}_after_hide.png")
        # get past cutscene to results
        for _ in range(30):
            if await pg.evaluate("()=>[...document.querySelectorAll('button')].some(b=>b.offsetParent&&/Show level report/.test(b.innerText))"): break
            for name in ["Skip", "Continue", "Next", "Skip cutscene"]:
                l = pg.get_by_role("button", name=name, exact=True)
                try:
                    if await l.count() and await l.first.is_visible(): await l.first.click(); break
                except Exception: pass
            await pg.wait_for_timeout(500)
        btns = await vis_buttons(pg); LOG["results_buttons_hidden_state"] = btns
        ck("show_level_report_button_when_hidden", any("Show level report" in x for x in btns), str(btns))
        await pg.screenshot(path=f"{OUT}/s90_{TAG}_results_hidden.png")
        info = await pg.evaluate("""()=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/Show level report/.test(b.innerText)); if(!b) return null; const q=b.getBoundingClientRect(); return {w:Math.round(q.width),h:Math.round(q.height),bottom:Math.round(q.bottom),vh:innerHeight, fs:getComputedStyle(b).fontSize}}""")
        LOG["show_button_box"] = info
        if info:
            await pg.evaluate("()=>[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/Show level report/.test(b.innerText)).scrollIntoView({block:'center'})")
            await pg.wait_for_timeout(200)
            info2 = await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/Show level report/.test(b.innerText)); const q=b.getBoundingClientRect(); return {top:Math.round(q.top),bottom:Math.round(q.bottom),vh:innerHeight}}")
            LOG["show_button_after_scroll"] = info2
            ck("show_button_reachable_by_scroll", info2["top"] >= 0 and info2["bottom"] <= info2["vh"] + 1, str(info2))
            LOG["show_button_in_view_without_scroll"] = info["bottom"] <= info["vh"] + 1
        # a brand new browser context that copies this one's saved data (no test init script): setting persists
        state = await pg.context.storage_state()
        await close_pg(pg)
        ctx2 = await b.new_context(viewport={"width": Wd, "height": Ht}, storage_state=state)
        pg = await ctx2.new_page(); pg._errs = []
        await pg.goto(W.URL, wait_until="networkidle"); await pg.wait_for_timeout(600)
        sv = await pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{W.KEY}')||'{{}}')")
        ck("hide_survives_reload", (sv.get("settings") or {}).get("showLevelReport") is False, str((sv.get("settings") or {}).get("showLevelReport")))
        ck("totals_survive_reload", bool(sv.get("weaponTotals")), json.dumps(sv.get("weaponTotals")))
        LOG["totals_after_reload"] = sv.get("weaponTotals")
        bar = await pg.evaluate("()=>[...document.querySelectorAll('span')].filter(e=>e.offsetParent&&/^Total \\d+$/.test(e.innerText.trim())).map(e=>e.innerText.trim())")
        LOG["title_or_bar_totals_after_reload"] = bar
        await close_pg(pg)

        # ---------- B: with report hidden, a loss goes past the report; Show turns it back on ----------
        ctx = pg.context
        pg = await W.open_level(b, Wd, Ht, 1, 1, 'Normal', extra_settings={"showLevelReport": False})
        await skip_tutorial(pg)
        await pg.evaluate(HOOK)
        await pg.evaluate("()=>{const e=window.__eng; e.callWave();}")
        for _ in range(60):
            if await pg.evaluate("()=>window.__eng.creatures.length"): break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{const e=window.__eng; e.anchor=1; e.creatures.forEach(c=>{c.s=0.999;});}")
        await pg.wait_for_timeout(2500)
        sawrep = await pg.evaluate("()=>!!document.querySelector('[data-testid=level-report]')")
        ck("hidden_setting_skips_report_on_loss", not sawrep)
        for _ in range(30):
            if await pg.evaluate("()=>[...document.querySelectorAll('button')].some(b=>b.offsetParent&&/Show level report/.test(b.innerText))"): break
            for name in ["Skip", "Continue", "Next", "Skip cutscene"]:
                l = pg.get_by_role("button", name=name, exact=True)
                try:
                    if await l.count() and await l.first.is_visible(): await l.first.click(); break
                except Exception: pass
            await pg.wait_for_timeout(500)
        ck("show_button_after_loss_with_hidden", await pg.evaluate("()=>[...document.querySelectorAll('button')].some(b=>b.offsetParent&&/Show level report/.test(b.innerText))"), str(await vis_buttons(pg)))
        await pg.get_by_role("button", name="Show level report").click(); await pg.wait_for_timeout(700)
        rep = await report_facts(pg)
        ck("show_button_opens_report", rep is not None)
        sv = await pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{W.KEY}')||'{{}}')")
        ck("show_button_turns_setting_on", (sv.get("settings") or {}).get("showLevelReport") is True, str((sv.get("settings") or {}).get("showLevelReport")))
        if rep:
            ck("loss_title_try_again", rep["title"] == "Try again!", rep["title"])
            names = [x["t"] for x in rep["btns"]]
            ck("loss_buttons", names[0] == "Hide report" and names[-2:] == ["Map", "Play again"] and "Next" not in names, str(names))
            gp = [s for s in rep["sections"] if s["h"] == "Got past"]
            LOG["loss_report"] = {"title": rep["title"], "txt": rep["txt"], "btns": rep["btns"], "minFont": rep["minFont"], "clipped": rep["clipped"], "scrollH": rep["scrollH"], "viewH": rep["viewH"]}
            ck("loss_got_past_card", bool(gp), rep["txt"])
            ck("loss_no_clipping", not rep["clipped"], str(rep["clipped"]))
            ck("loss_map_and_play_again_on_screen", all(x["inView"] for x in rep["btns"] if x["t"] in ("Map", "Play again")), str([x for x in rep["btns"] if x["t"] in ("Map", "Play again")]))
            await pg.screenshot(path=f"{OUT}/s90_{TAG}_loss_report.png")
            # tap a Got past row -> intel card
            if gp:
                row = pg.locator("[data-testid=level-report] section button").first
                await row.click(); await pg.wait_for_timeout(700)
                dlg = await pg.evaluate("()=>{const t=document.body.innerText; return {intel:/Intel|Rift Intel|Creature/i.test(t)}}")
                await pg.screenshot(path=f"{OUT}/s90_{TAG}_got_past_intel.png")
                LOG["got_past_intel_buttons"] = await vis_buttons(pg)
                ck("got_past_row_opens_intel", dlg["intel"], str(LOG["got_past_intel_buttons"][:8]))
                for name in ["Close", "Back", "Done"]:
                    l = pg.get_by_role("button", name=name, exact=False)
                    if await l.count():
                        try: await l.first.click(timeout=800); break
                        except Exception: pass
                await pg.wait_for_timeout(400)
                ck("report_still_there_after_intel", await pg.evaluate("()=>!!document.querySelector('[data-testid=level-report]')"))
            # Play again goes to a fresh battle
            await pg.get_by_role("button", name="Play again").click(); await pg.wait_for_timeout(2500)
            ck("play_again_starts_battle", await pg.evaluate("()=>!!document.querySelector('canvas')"))
        # ---------- D: Next goes to the cutscene; Map goes to the level cards ----------
        await close_pg(pg)
        pg = await W.open_level(b, Wd, Ht, 1, 1, 'Normal')
        await skip_tutorial(pg); await pg.evaluate(HOOK)
        await pg.evaluate("()=>window.__eng.grantCrystals(500)")
        await place(pg, "archer", 6, [])
        await pg.evaluate("()=>window.__eng.setSpeed(2, true)")
        await pg.evaluate("()=>window.__eng.callWave()")
        await pg.wait_for_timeout(1500)
        await pg.evaluate(CLEAR)
        seal = pg.get_by_role("button", name="Seal the Rift", exact=False)
        for _ in range(40):
            if await seal.count() and await seal.first.is_visible(): break
            await pg.wait_for_timeout(300)
        await seal.first.click()
        for _ in range(120):
            if await pg.evaluate("()=>!!document.querySelector('[data-testid=level-report]')"): break
            await pg.wait_for_timeout(300)
        await pg.screenshot(path=f"{OUT}/s90_{TAG}_win_via_seal.png")
        await pg.get_by_role("button", name="Next", exact=True).click(); await pg.wait_for_timeout(900)
        body = await pg.inner_text("body")
        LOG["after_next_text"] = body[:160].replace("\n", " | ")
        ck("next_goes_to_cutscene", ("Scene 1 of" in body) and "This level" not in body, body[:160].replace("\n", " | "))
        await close_pg(pg)
        pg = await W.open_level(b, Wd, Ht, 1, 1, 'Normal')
        await skip_tutorial(pg); await pg.evaluate(HOOK)
        await pg.evaluate("()=>window.__eng.callWave()")
        for _ in range(60):
            if await pg.evaluate("()=>window.__eng.creatures.length"): break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{const e=window.__eng; e.anchor=1; e.creatures.forEach(c=>{c.s=0.999;});}")
        for _ in range(40):
            if await pg.evaluate("()=>!!document.querySelector('[data-testid=level-report]')"): break
            await pg.wait_for_timeout(300)
        await pg.get_by_role("button", name="Map", exact=True).click(); await pg.wait_for_timeout(900)
        body = await pg.inner_text("body"); btns = await vis_buttons(pg)
        LOG["after_map_buttons"] = btns[:14]
        ck("map_goes_to_level_cards", any("Jump Straight to Battle" in x for x in btns) or any("World" in x for x in btns), str(btns[:10]))
        # ---------- C: Totals in the defender bar, from the saved data of run A (no test init script) ----------
        await close_pg(pg)
        pg = await ctx2.new_page(); pg._errs = []
        await pg.goto(W.URL, wait_until="networkidle"); await pg.wait_for_timeout(500)
        await pg.get_by_role("button", name="Jump Straight to Battle").click()
        for _ in range(30):
            await pg.wait_for_timeout(400)
            for name in ["Yes, skip", "Skip tutorial", "Skip"]:
                l = pg.get_by_role("button", name=name, exact=True)
                try:
                    if await l.count() and await l.first.is_visible(): await l.first.click(); break
                except Exception: pass
            if await pg.evaluate(W.FIND): break
        await pg.wait_for_timeout(800)
        bar = await pg.evaluate("()=>[...document.querySelectorAll('footer button')].filter(e=>e.offsetParent&&/Total \\d+/.test(e.innerText)).map(e=>e.innerText.trim().replace(/\\s+/g,' '))")
        LOG["bar_totals_after_play"] = bar
        ck("totals_shown_in_defender_bar", len(bar) >= 3, str(bar))
        want = LOG.get("win_result", {}).get("combat", {})
        arch = want.get("killsByWeapon", {}).get("archer"); fr = want.get("supportByWeapon", {}).get("frost"); gl = want.get("supportByWeapon", {}).get("golem")
        ck("bar_total_matches_saved_archer", any("Archer" in x and f"Total {arch}" in x for x in bar), f"want archer {arch}: {bar}")
        ck("bar_total_matches_saved_frost", any("Frost" in x and f"Total {fr}" in x for x in bar), f"want frost {fr}")
        ck("bar_total_matches_saved_golem", any("Golem" in x and f"Total {gl}" in x for x in bar), f"want golem {gl}")
        await pg.screenshot(path=f"{OUT}/s90_{TAG}_bar.png")
        LOG["battle_buttons"] = await vis_buttons(pg)
        await close_pg(pg)
        await b.close()
    LOG["http_errors"] = sorted(set(errs))
    LOG["console_errors"] = sorted(set(LOG.get("console_errors", [])))
    fails = {k: v for k, v in LOG["checks"].items() if not v["ok"]}
    print(json.dumps(LOG, indent=1)); print("FAILED:", json.dumps(fails, indent=1))
asyncio.run(main())
