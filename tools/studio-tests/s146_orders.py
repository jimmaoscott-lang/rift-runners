"""S-146 check (battle orders) in headless Chrome.
Usage: python3 -I s146_orders.py WIDTH HEIGHT TAG [PORT]   (serve dist under /rift-runners-studio/ first)
A: W3-L5 Normal: cards only before Waves 3, 5 and 7; read step (every word a tap target with a clip),
   no timer, Forge off while open; right pays 27 (mic) or 18 (Tap only), wrong shows the word, pays 5, Got it.
B: W3-L5 Expert with Tap only: wrong says Try again, right then pays 9; first-try pay is 18.
C: W3-L4: no card in the first 4 waves."""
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


KEYS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'w3_order_keys.json')))
CARD = "[data-testid=battle-order-card]"

async def card_text(pg):
    return await pg.evaluate("()=>{const c=document.querySelector('[data-testid=battle-order-card] p'); return c? c.innerText.replace(/\\s+/g,' ').trim():null}")

async def run_waves(pg, upto, on_card, tag):
    """Call waves and clear them until wave `upto` has been called. on_card(pg, wave) answers each card."""
    seen = []
    for _ in range(400):
        st = await pg.evaluate("()=>{const e=window.__eng; return {ph:e.phase, w:e.wave, n:e.creatures.length}}")
        if await pg.evaluate("()=>window.__eng.externalHold"):
            tip = pg.get_by_test_id("kill-cap-tip").get_by_role("button", name="OK")
            if await tip.count(): await tip.first.click(); await pg.wait_for_timeout(300); continue
        if st['ph'] in ('victory', 'done'): break
        if st['ph'] in ('build', 'between'):
            await pg.wait_for_timeout(500)
            if await pg.locator(CARD).count():
                seen.append(st['w'] + 1)
                await on_card(pg, st['w'] + 1)
                await pg.wait_for_timeout(1500)
                if await pg.locator(CARD).count(): LOG["notes"].append(f"{tag}: card still open after answer before wave {st['w']+1}")
                continue
            if st['w'] >= upto: break
            await pg.evaluate("()=>window.__eng.callWave()")
            await pg.wait_for_timeout(300)
        else:
            await pg.evaluate("()=>{const e=window.__eng; e.anchor=Math.max(e.anchor,999); for(const c of e.creatures){ if(c.alive) e.damageCreature(c, 1e6, {damageType:'true'}) }}")
            await pg.wait_for_timeout(250)
    return seen

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # A: Normal
        ctx = await new_ctx(b)
        pg = await open_level(ctx, 3, 5, 'Normal')
        ck("A opened W3-L5", await pg.evaluate("()=>window.__eng.level.id") == 'w3-l5', pg._picked)
        await pg.evaluate("()=>window.__eng.setSpeed(3, true)")
        res = []
        async def answer(pg, wave):
            txt = await card_text(pg); key = KEYS.get(txt)
            r = {"wave": wave, "text": txt, "known": key is not None}
            # read step: every word a button with a clip, no timer, forge disabled
            r["word_buttons"] = await pg.evaluate("()=>[...document.querySelectorAll('[data-testid=battle-order-card] p button')].length")
            r["forge_off"] = await pg.evaluate("()=>{const f=[...document.querySelectorAll('button')].filter(b=>b.offsetParent && /Forge/i.test(b.innerText) && !b.closest('[data-testid=battle-order-card]')); return f.length===0 || f.every(b=>b.disabled)}")
            if len(res) == 0:
                await pg.evaluate("()=>{window.__said=[]}")
                await pg.locator(CARD + " p button").first.click(); await pg.wait_for_timeout(1500)
                r["tap_fallback_tts"] = await pg.evaluate("()=>window.__said.slice()")
                await pg.wait_for_timeout(10000)
                r["still_open_after_12s"] = await pg.locator(CARD).count() == 1
                r["wave_not_started"] = await pg.evaluate("()=>window.__eng.phase") in ('build', 'between')
            await pg.get_by_test_id("battle-order-ready").click(); await pg.wait_for_timeout(300)
            r["blank"] = await pg.get_by_test_id("battle-order-blank").count()
            ch = await pg.evaluate("()=>[...document.querySelectorAll('[data-testid^=battle-order-choice-]')].map(e=>e.dataset.testid.replace('battle-order-choice-',''))")
            r["choices"] = ch
            cr0 = await pg.evaluate("()=>window.__eng.crystals")
            if len(res) == 1:
                wrong = [c for c in ch if c != key][0]
                await pg.get_by_test_id(f"battle-order-choice-{wrong}").click(); await pg.wait_for_timeout(400)
                r["try_again_shown"] = await pg.get_by_test_id("battle-order-try-again").count()
                r["pay_label"] = await pg.evaluate("()=>{const e=document.querySelector('[data-testid=battle-order-pay]'); return e? e.innerText:null}")
                r["shows_key"] = key.lower() in (await card_text(pg) or '').lower()
                await pg.get_by_test_id("battle-order-got-it").click(); await pg.wait_for_timeout(300)
            else:
                await pg.get_by_test_id(f"battle-order-choice-{key}").click(); await pg.wait_for_timeout(400)
                r["pay_label"] = await pg.evaluate("()=>{const e=document.querySelector('[data-testid=battle-order-pay]'); return e? e.innerText:null}")
            await pg.wait_for_timeout(1400)
            r["paid"] = round(await pg.evaluate("()=>window.__eng.crystals") - cr0, 2)
            res.append(r)
        seen = await run_waves(pg, 8, answer, "A")
        LOG["A"] = res
        ck("A cards only before Waves 3, 5, 7", seen == [3, 5, 7], seen)
        ck("A every order is from the bank", all(r["known"] for r in res), [r["text"] for r in res])
        ck("A each word is a tap target", all(r["word_buttons"] >= 3 for r in res), [r["word_buttons"] for r in res])
        ck("A tapping a word uses its clip (no robot voice)", res and res[0].get("tap_fallback_tts") == [], res and res[0].get("tap_fallback_tts"))
        ck("A no timer: card waits 12 s, wave does not start", res and res[0].get("still_open_after_12s") and res[0].get("wave_not_started"))
        ck("A Forge off while a card is open", all(r["forge_off"] for r in res))
        ck("A check step: one blank, 3 choices", all(r["blank"] == 1 and len(r["choices"]) == 3 for r in res))
        first = [r["paid"] for i, r in enumerate(res) if i != 1]
        ck("A right first try pays 27 or 18 (mic or Tap only)", first and all(x in (27, 18) for x in first), first)
        ck("A Normal wrong: no Try again, shows the word, pays 5", len(res) > 1 and res[1]["try_again_shown"] == 0 and res[1]["shows_key"] and res[1]["paid"] == 5, res[1] if len(res) > 1 else None)
        await pg.screenshot(path=f"{OUT}/s146_{TAG}_A_end.png")
        await close_pg(pg); await ctx.close()

        # B: Expert, Tap only
        ctx = await new_ctx(b, settings={"tapOnlyMode": True})
        pg = await open_level(ctx, 3, 5, 'Expert')
        await pg.evaluate("()=>window.__eng.setSpeed(3, true)")
        resB = []
        async def answerB(pg, wave):
            txt = await card_text(pg); key = KEYS.get(txt)
            if not resB: await pg.screenshot(path=f"{OUT}/s146_{TAG}_B_read.png")
            await pg.get_by_test_id("battle-order-ready").click(); await pg.wait_for_timeout(300)
            if not resB: await pg.screenshot(path=f"{OUT}/s146_{TAG}_B_check.png")
            ch = await pg.evaluate("()=>[...document.querySelectorAll('[data-testid^=battle-order-choice-]')].map(e=>e.dataset.testid.replace('battle-order-choice-',''))")
            cr0 = await pg.evaluate("()=>window.__eng.crystals"); r = {"wave": wave}
            if not resB:
                wrong = [c for c in ch if c != key][0]
                await pg.get_by_test_id(f"battle-order-choice-{wrong}").click(); await pg.wait_for_timeout(400)
                r["try_again"] = await pg.get_by_test_id("battle-order-try-again").count()
                await pg.screenshot(path=f"{OUT}/s146_{TAG}_B_tryagain.png")
            await pg.get_by_test_id(f"battle-order-choice-{key}").click(); await pg.wait_for_timeout(1700)
            r["paid"] = round(await pg.evaluate("()=>window.__eng.crystals") - cr0, 2); resB.append(r)
        seenB = await run_waves(pg, 6, answerB, "B")
        LOG["B"] = resB
        ck("B Expert wrong says Try again; right then pays 9", resB and resB[0].get("try_again") == 1 and resB[0]["paid"] == 9, resB)
        ck("B Tap only first try pays 18", len(resB) > 1 and all(r["paid"] == 18 for r in resB[1:]), resB)
        await close_pg(pg); await ctx.close()

        # C: W3-L4 has no orders
        ctx = await new_ctx(b)
        pg = await open_level(ctx, 3, 4, 'Normal')
        await pg.evaluate("()=>window.__eng.setSpeed(3, true)")
        async def none(pg, wave): pass
        seenC = await run_waves(pg, 4, none, "C")
        ck("C W3-L4 shows no card", seenC == [], seenC)
        await close_pg(pg); await ctx.close()
        await b.close()
    n = sum(v["ok"] for v in LOG["checks"].values())
    LOG["summary"] = f"{n} of {len(LOG['checks'])}"
    print(json.dumps(LOG, indent=1))

asyncio.run(main())
