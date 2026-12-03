"""S-67 test: old save migration, forced Hard win (2 stars), forced Expert loss, reload, screenshots at both sizes."""
import asyncio, sys, json, re
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
FIND = open('/home/claude/tests/w3l2_open.py').read().split('FIND = r"""')[1].split('"""')[0]

OLD_SAVE = {
    "settings": {"unlockAllLevels": True},
    "levelWins": {"w1-l1": 2, "w1-l2": 1, "w2-l1": 1},
    "levelStars": {"w1-l1": 3, "w1-l2": 2, "w2-l1": 1},
    "wins": 4, "losses": 1, "battles": 5,
}
SEED = f"""if (!localStorage.getItem('__seeded')) {{
  localStorage.setItem('{KEY}', {json.dumps(json.dumps(OLD_SAVE))});
  localStorage.setItem('{KEY}_runes_speak_v2','1'); localStorage.setItem('__seeded','1'); }}"""

BADGES = r"""() => [...document.querySelectorAll('span[aria-label]')]
  .filter(s => /: (won|not won yet)/.test(s.getAttribute('aria-label')) && s.offsetParent)
  .map(s => { const card = s.closest('button') || s.parentElement.parentElement;
              const r = s.getBoundingClientRect(), c = card.getBoundingClientRect();
              return {card: (card.innerText||'').split('\n').slice(0,2).join(' ').slice(0,40), label: s.getAttribute('aria-label'),
                      inside: r.left >= c.left - 1 && r.right <= c.right + 1 && r.bottom <= c.bottom + 1,
                      onScreen: r.right <= innerWidth && r.bottom <= innerHeight}; })"""
DIFFBTNS = r"""() => [...document.querySelectorAll('button')].filter(b => b.offsetParent && /^(Easy|Normal|Hard|Expert)\b/.test(b.innerText.trim()))
  .map(b => { const r = b.getBoundingClientRect(); return [b.innerText.replace(/\s+/g,' ').trim(), Math.round(r.top), Math.round(r.right)]; })"""

def save(pg): return pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{KEY}'))")

async def to_title(pg):
    await pg.goto(URL, wait_until="networkidle"); await pg.wait_for_timeout(600)

async def pick(pg, world, level, diff):
    await pg.get_by_role("button", name=f"World {world}:", exact=False).first.click(); await pg.wait_for_timeout(300)
    await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); b && b.click();}", str(level))
    await pg.wait_for_timeout(300)
    await pg.get_by_role("button", name=re.compile("^" + diff + r"\b")).first.click(); await pg.wait_for_timeout(300)

async def battle_end(pg, world, level, diff, win, anchor_ratio=1.0):
    await to_title(pg); await pick(pg, world, level, diff)
    await pg.get_by_role("button", name="Jump Straight to Battle").click()
    for _ in range(40):
        await pg.wait_for_timeout(400)
        for name in ["Yes, skip", "Skip tutorial", "Skip"]:
            l = pg.get_by_role("button", name=name, exact=True)
            try:
                if await l.count() and await l.first.is_visible(): await l.first.click(); break
            except Exception: pass
        if await pg.evaluate("()=>{" + "return (" + FIND + ")()}"):
            if await pg.evaluate("()=>window.__eng.level && window.__eng.level.id"): break
    lid = await pg.evaluate("()=>window.__eng.level.id")
    d = await pg.evaluate("()=>window.__eng.difficulty || window.__eng.diff || null")
    await pg.evaluate("([w,r])=>{const e=window.__eng; e.anchor=Math.round(e.level.anchor*r); e.finishBattle(w,false);}", [win, anchor_ratio])
    await pg.wait_for_timeout(1500)
    return lid, d

async def main():
    out = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={"width": 1366, "height": 768})
        await ctx.add_init_script(SEED)
        pg = await ctx.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        await to_title(pg)
        s = await save(pg)
        print("1. Old save after load: levelDifficultyStars =", s.get("levelDifficultyStars"))
        print("   other fields kept:", {k: s.get(k) for k in ("wins", "losses", "battles")}, "levelWins", {k: v for k, v in s["levelWins"].items() if v}, "levelStars", {k: v for k, v in s["levelStars"].items() if v})
        await pick(pg, 1, 2, "Normal")
        lit = [x for x in await pg.evaluate(BADGES) if ": won" in x["label"]]
        print("   lit badges on W1 cards:", [(x["card"], x["label"]) for x in lit])
        print("   difficulty buttons (W1-L2 selected):", await pg.evaluate(DIFFBTNS))
        await pg.screenshot(path="/home/claude/tests/shots/s67_title_old_1366.png")

        lid, d = await battle_end(pg, 1, 3, "Hard", True, 0.5)
        print("2. Forced Hard win on", lid, "engine difficulty", d, "-> save", (await save(pg))["levelDifficultyStars"].get(lid))
        lid2, d2 = await battle_end(pg, 1, 4, "Expert", False)
        print("3. Forced Expert loss on", lid2, "-> save", (await save(pg))["levelDifficultyStars"].get(lid2))
        lid3, d3 = await battle_end(pg, 1, 3, "Hard", True, 1.0)
        print("   Second Hard win on", lid3, "3 stars -> save", (await save(pg))["levelDifficultyStars"].get(lid3))
        lid4, d4 = await battle_end(pg, 1, 3, "Hard", True, 0.2)
        print("   Third Hard win 1 star (keeps best) ->", (await save(pg))["levelDifficultyStars"].get(lid4))

        await to_title(pg)
        await pick(pg, 1, 3, "Normal")
        print("4. After reload, W1-L3 badges:", [x["label"] for x in await pg.evaluate(BADGES) if x["card"].startswith("3") or "Hollow" in x["card"]][:4])
        print("   difficulty buttons (W1-L3 selected):", await pg.evaluate(DIFFBTNS))
        print("   full save map:", (await save(pg))["levelDifficultyStars"])
        print("   errors:", [e for e in errs if "fonts.g" not in e and "worker" not in e.lower()][:5])
        await ctx.close()

        for W, H in [(1366, 768), (1093, 614)]:
            c = await b.new_context(viewport={"width": W, "height": H})
            await c.add_init_script(SEED)
            p = await c.new_page()
            await to_title(p)
            for world in (1, 2, 3):
                await p.get_by_role("button", name=f"World {world}:", exact=False).first.click(); await p.wait_for_timeout(400)
                bs = await p.evaluate(BADGES)
                bad = [x for x in bs if not x["inside"]]
                print(f"5. {W}x{H} World {world}: {len(bs)} badges, outside card: {len(bad)}", bad[:2])
                await p.screenshot(path=f"/home/claude/tests/shots/s67_w{world}_{W}.png", full_page=True)
            db = await p.evaluate(DIFFBTNS)
            print(f"   {W} difficulty buttons one row:", len({t for _, t, _ in db}) == 1, "right edge max", max(r for *_, r in db), db)
            await c.close()
        await b.close()

asyncio.run(main())
