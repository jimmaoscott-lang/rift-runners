"""S-55 check: victory finish. Usage: python3 -I victory_finish_check.py WIDTH HEIGHT TAG MODE
MODE: milestone (Final Wave on a Bonus Surge level) | surge (finish all Bonus Surge waves)
      | nobonus (level forced to 0 Bonus Surge waves) | loss (Anchor falls) | calm (milestone with reduced motion)
Forces the ending through the engine found in React state. Serve dist on 8765 first (see README)."""
import asyncio, sys, json
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
OUT = "/home/claude/tests/shots"
W, H, TAG, MODE = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]

FIND = r"""() => {
  if (window.__eng) return true;
  const seen = new Set();
  for (const el of document.querySelectorAll('*')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber'));
    if (!k) continue;
    let f = el[k];
    while (f) {
      let h = f.memoizedState, n = 0;
      while (h && n < 300) {
        const v = h.memoizedState;
        const c = v && v.current;
        if (c && typeof c === 'object' && typeof c.acceptVictoryAndFinish === 'function') {
          window.__eng = c;
          window.__ends = 0;
          const orig = c.callbacks.onBattleEnd;
          c.callbacks.onBattleEnd = (r) => { window.__ends++; window.__lastEnd = r; return orig(r); };
          return true;
        }
        h = h.next; n++;
      }
      if (seen.has(f)) break; seen.add(f);
      f = f.return;
    }
  }
  return false;
}"""

CLEAR = r"""(bonus) => {
  const e = window.__eng;
  e.tutorialFreeze = false;
  e.phase = 'wave';
  e.spawnQueue = [];
  if (bonus) { e.bonusWave = e.level.bonusSurgeWaves; } else { e.finalWave = true; }
  // leave one weak creature so the last death plays
  e.creatures = e.creatures.slice(0, 1);
  if (e.creatures[0]) e.creatures[0].hp = 0.01;
  return {phase: e.phase, creatures: e.creatures.length, bonus: e.level.bonusSurgeWaves};
}"""

STATE = r"""() => { const e = window.__eng; return {phase: e.phase, ready: e.victoryReady, banked: e.bankedStars, anchor: e.anchor, anchorMax: e.level.anchor, proj: e.projectiles.length, ends: window.__ends, last: window.__lastEnd || null}; }"""

async def shot(page, name):
    await page.screenshot(path=f"{OUT}/s55_{TAG}_{name}.png")

async def buttons(page):
    return await page.eval_on_selector_all("button", "els=>els.filter(e=>e.offsetParent && !e.disabled).map(e=>e.innerText.trim().replace(/\\s+/g,' ')).filter(Boolean)")

async def main():
    log = {"mode": MODE, "size": f"{W}x{H}", "errors": []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        ctx = await b.new_context(viewport={"width": W, "height": H}, reduced_motion="reduce" if MODE == "calm" else "no-preference")
        page = await ctx.new_page()
        page.on("console", lambda m: log["errors"].append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: log["errors"].append(str(e)))
        await page.goto(URL, wait_until="networkidle")
        await page.get_by_role("button", name="Jump Straight to Battle").click()
        await page.wait_for_timeout(2500)
        found = False
        for _ in range(40):
            tut = await page.evaluate("() => !!document.querySelector('[role=dialog][aria-label^=\"Tutorial step\"]')")
            st = page.get_by_role("button", name="Skip tutorial", exact=True)
            sk = page.get_by_role("button", name="Skip", exact=True)
            ys = page.get_by_role("button", name="Yes, skip", exact=True)
            try:
                if await ys.count() and await ys.first.is_visible(): await ys.first.click()
                elif await st.count() and await st.first.is_visible(): await st.first.click()
                elif await sk.count() and await sk.first.is_visible(): await sk.first.click()
            except Exception: pass
            await page.wait_for_timeout(500)
            found = await page.evaluate(FIND)
            if found and not tut and not (await st.count()): break
        log["tutorial_open_after_skip"] = await page.evaluate("() => !!document.querySelector('[role=dialog][aria-label^=\"Tutorial step\"]')")
        log["engine_found"] = found
        if not found:
            await shot(page, "noengine")
            log["buttons"] = await buttons(page)
            print(json.dumps(log, indent=1)); return
        if MODE == "nobonus":
            await page.evaluate("() => { const e=window.__eng; e.level = Object.assign({}, e.level, {bonusSurgeWaves: 0}); }")
        if MODE == "loss":
            await page.evaluate("() => { const e=window.__eng; e.tutorialFreeze=false; e.callWave(); }")
            for _ in range(40):
                n = await page.evaluate("() => window.__eng.creatures.length")
                if n: break
                await page.wait_for_timeout(250)
            await page.evaluate("() => { const e=window.__eng; e.anchor = 1; e.creatures.forEach(c => { c.s = 0.999; }); }")
            await page.wait_for_timeout(400)
            log["loss_state_0.4s"] = await page.evaluate(STATE)
            await shot(page, "loss")
            log["loss_buttons"] = await buttons(page)
            await page.wait_for_timeout(1500)
            log["loss_state_1.9s"] = await page.evaluate(STATE)
            await shot(page, "loss_after")
            print(json.dumps(log, indent=1)); await b.close(); return

        if MODE == "surge":
            await page.evaluate(CLEAR, False)
            await page.wait_for_timeout(2300)
            log["milestone_state"] = await page.evaluate(STATE)
            await page.get_by_role("button", name="Bonus Surge", exact=False).first.click()
            await page.wait_for_timeout(600)
            await page.evaluate("() => { window.__eng.bonusWave = 1; }")
            log["clear"] = await page.evaluate(CLEAR, True)
        else:
            log["clear"] = await page.evaluate(CLEAR, False)

        log["timeline"] = await page.evaluate("""() => new Promise(r => { const out=[]; const t0=performance.now(); const id=setInterval(()=>{ const e=window.__eng; out.push([Math.round(performance.now()-t0), e.phase, e.victoryReady]); if (performance.now()-t0>2200){clearInterval(id); r(out.filter((x,i,a)=>i===0||x[1]!==a[i-1][1]||x[2]!==a[i-1][2]));} }, 50); })""")
        await page.evaluate("() => { const e=window.__eng; if (e.phase==='milestone' || e.victoryReady) { } }")
        log["hold_0.5s"] = await page.evaluate(STATE)
        log["hold_buttons"] = await buttons(page)
        await shot(page, "hold")
        # Pause test: the hold must wait while paused
        await page.evaluate("() => window.__eng.setPaused(true)")
        await page.wait_for_timeout(2000)
        log["paused_2s"] = await page.evaluate(STATE)
        await page.evaluate("() => window.__eng.setPaused(false)")
        await page.wait_for_timeout(500)
        log["after_unpause_0.5s"] = await page.evaluate(STATE)
        await page.wait_for_timeout(1300)
        log["panel_state"] = await page.evaluate(STATE)
        await shot(page, "panel_early")
        await page.wait_for_timeout(1400)
        await shot(page, "panel")
        log["panel_buttons"] = await buttons(page)
        log["panel_stars_lit"] = await page.evaluate("() => document.querySelectorAll('svg.fill-amber-400').length")

        btn = "Seal the Rift" if MODE in ("milestone", "calm") else "Continue"
        loc = page.get_by_role("button", name=btn, exact=False).first
        await loc.click()
        try: await loc.click(timeout=300, force=True)  # double press
        except Exception: pass
        await page.wait_for_timeout(300)
        await shot(page, "fade_out")
        log["fade_overlay"] = await page.evaluate("() => !!document.querySelector('.animate-victory-fade-out')")
        await page.wait_for_timeout(700)
        log["after_fade"] = await page.evaluate(STATE)
        log["cutscene_fadein"] = await page.evaluate("() => !!document.querySelector('.animate-victory-fade-in')")
        await page.wait_for_timeout(500)
        await shot(page, "cutscene")
        sk = page.get_by_role("button", name="Skip", exact=True)
        if await sk.count():
            await sk.first.click()
        await page.wait_for_timeout(1500)
        await shot(page, "results")
        txt = await page.evaluate("() => document.body.innerText")
        log["results_text"] = txt[:400].replace("\n", " | ")
        log["results_stars_lit"] = await page.evaluate("() => document.querySelectorAll('svg.fill-amber-400').length")
        log["ends"] = await page.evaluate("() => window.__ends")
        log["saved"] = await page.evaluate("() => Object.fromEntries(Object.keys(localStorage).map(k=>[k, localStorage.getItem(k).slice(0,300)]))")
        print(json.dumps(log, indent=1))
        await b.close()

asyncio.run(main())
