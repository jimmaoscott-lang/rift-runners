"""Headless check of blend-sound-pick.html. Usage: python3 tools/blend-pick/test_page.py SHOTS_FOLDER"""
import os, sys
from playwright.sync_api import sync_playwright
root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
bad = 0
def check(n, c, x=""):
    global bad; bad += not c; print("PASS" if c else "FAIL", n, x)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for w, h in [(1366, 768), (1093, 614)]:
        pg = b.new_page(viewport={"width": w, "height": h}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + root + "/blend-sound-pick.html")
        check("11 sounds", pg.locator(".sound").count() == 11)
        durs = pg.evaluate("""Promise.all(Object.entries(CLIPS).map(([k,u])=>new Promise(r=>{const a=new Audio(u);a.onloadedmetadata=()=>r([k,a.duration]);a.onerror=()=>r([k,0])})))""")
        check("every clip loads", all(d > .1 for _, d in durs), len(durs))
        ids = pg.evaluate("SOUNDS.flatMap(s=>[s.now,'w_'+s.word,...s.cands.map(c=>c.id)]).filter(Boolean)")
        check("every button has its clip", set(ids) <= {k for k, _ in durs})
        pg.evaluate("window.pl=[];const o=playOne;playOne=i=>{pl.push(i);return o(i)};0")
        s0 = pg.locator(".sound").first
        s0.locator(".row").nth(1).locator("button").nth(1).click(); pg.wait_for_timeout(1800)
        check("With the word plays the sound, then the word", pg.evaluate("pl") == ["sl1", "w_slip"], pg.evaluate("pl"))
        s0.locator("button:text-is('Pick')").first.click(); pg.locator(".sound").nth(1).locator("button:has-text('None of these')").click()
        pg.click("text=Copy my picks >> nth=-1"); out = pg.input_value("#out")
        check("copied list", "sl: Choice 1 [sl1]" in out and "sm: None of these" in out and "flimption: not picked" in out)
        check("no sideways scroll", pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        check("no errors", not errs, errs); pg.screenshot(path=f"{sys.argv[1]}/pick{w}.png"); pg.close()
sys.exit(bad > 0)
