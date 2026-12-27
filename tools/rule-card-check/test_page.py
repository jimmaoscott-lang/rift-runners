"""Headless check of learning-card-check.html against a local copy of the Studio's sounds.
Usage: python3 -I tools/rule-card-check/test_page.py STUDIO_FOLDER SHOTS_FOLDER
Serves this repo and the Studio's public folder on port 8791, opens the page at 1366x768 and 1093x614,
checks loading, flags, playing, marks, filters, the copied list and the console."""
import functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
studio, shots = sys.argv[1], sys.argv[2]
os.makedirs(shots, exist_ok=True)
link = os.path.join(root, ".studio-public-test")
if not os.path.islink(link):
    os.symlink(os.path.join(studio, "public"), link)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8791), functools.partial(Q, directory=root))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = "http://127.0.0.1:8791/learning-card-check.html?base=/.studio-public-test/assets/audio/"
ok = True
def check(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" " + str(extra) if extra else ""))
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        for w, h in [(1366, 768), (1093, 614)]:
            print(f"--- {w}x{h}")
            pg = b.new_page(viewport={"width": w, "height": h})
            errs = []
            pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.add_init_script("""(()=>{const S=AudioBufferSourceNode.prototype.start;window.__plays=[];
              AudioBufferSourceNode.prototype.start=function(...a){window.__plays.push([this.buffer.duration.toFixed(1),...a.map(x=>+(+x).toFixed(3))]);return S.apply(this,a)}})()""")
            pg.goto(url)
            pg.wait_for_function("document.getElementById('status').textContent.startsWith('Ready')", timeout=60000)
            need = pg.evaluate("NEED")
            check("opens on only the cards to check, none marked", pg.locator(".card").count() == len(need), need)
            if need:
                for _ in need: pg.locator(".card:not(.ok) .marks .m-ok").first.click()
                pg.reload(); pg.wait_for_function("document.getElementById('status').textContent.startsWith('Ready')", timeout=60000)
                pg.click("button:has-text('Copy my list')"); o = pg.input_value("#out")
                check("the marks stay after a reload: All done, and the list asks for no older card", pg.locator(".card.ok").count() == len(need) and pg.inner_text("#need").startswith("All done") and "Not checked yet" not in o, o[:200])
                pg.screenshot(path=f"{shots}/lcc_need_{w}.png"); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_function("document.getElementById('status').textContent.startsWith('Ready')", timeout=60000)
            pg.select_option("#show", "all")
            lone = pg.evaluate("CARDS.filter(c=>/^rule\\.(mark_|phrase)/.test(c.id)).map(c=>c.pats.flatMap(p=>p.rows).length)")
            check("phrase and sentence cards have no example word", len(lone) == 6 and not any(lone), lone)
            n = pg.locator(".card").count()
            N = pg.evaluate("CARDS.length")
            check(f"all {N} boxes show", n == N and N >= 26, n)
            W = pg.evaluate("new Set(CARDS.map(c => c.world[0])).size")
            check(f"{W} world headings", W >= 5 and pg.locator("h2").count() == W, pg.locator("h2").all_inner_texts())
            lens = pg.locator(".clipinfo .len").all_inner_texts()
            check("every box has a clip length", len(lens) == N and all(t.endswith(" s") for t in lens), lens[:5])
            fl = pg.locator(".flag").all_inner_texts()
            print("     flags:", {t.split(':')[0]: fl.count(t) for t in fl})
            check("separate files load (sh, ch; blend moved into the sprite by S-179)", fl.count("Plays a separate file (not in the sound pack)") == 2)
            check("no missing clips", not any(t.startswith("Missing") for t in fl))
            # no page-wide sideways scroll, big rule text
            sw = pg.evaluate("document.documentElement.scrollWidth")
            check("no sideways scroll", sw <= w, sw)
            fs = pg.evaluate("getComputedStyle(document.querySelector('.line')).fontSize")
            check("rule line text is large", float(fs[:-2]) >= 22, fs)
            check("Lexend in use", "Lexend" in pg.evaluate("getComputedStyle(document.querySelector('.line')).fontFamily"))
            pg.locator(".card").nth(0).locator("text=Play line").click()
            pg.wait_for_timeout(400)
            plays = pg.evaluate("window.__plays")
            check("Play line starts the rule.cvc clip", plays and plays[-1][2] == 61.652, plays[-1:])
            pg.locator(".card").nth(1).locator("text=Play line").click()  # sh, separate file
            pg.wait_for_timeout(400)
            plays = pg.evaluate("window.__plays")
            check("Play line plays the separate sh file", plays[-1][2] == 0 and len(plays[-1]) == 3, plays[-1:])
            pg.wait_for_function("document.getElementById('wstatus').textContent.startsWith('Word sounds ready')", timeout=120000)
            check("word sounds load on their own", True)
            pg.evaluate("window.__plays=[]")
            pg.locator(".card").nth(20).locator(".chip button").first.click()  # ee: line, snd, as in, word
            pg.wait_for_function("window.__plays.length>=4", timeout=30000)
            plays = pg.evaluate("window.__plays")
            check("Play card plays line, sound, as in, word", len(plays) == 4, plays)
            pg.click("button.stop")
            # Dec 24: End and Word buttons, both word packs, word-part cards, words with no clip
            def press(card, label, n):
                pg.evaluate("window.__plays=[]"); card.locator(".chip").first.locator(f"button:has-text('{label}')").click()
                pg.wait_for_function(f"window.__plays.length>={n}", timeout=30000); pg.wait_for_timeout(2600)
                r = pg.evaluate("window.__plays"); pg.click("button.stop"); return r
            ee = pg.locator(".card").nth(20)
            check("End plays the sound, as in, the word (no rule line)", len(press(ee, "End", 3)) == 3)
            check("Word plays only the word", len(press(ee, "Word", 1)) == 1)
            idx = pg.evaluate("Object.fromEntries(['rule.multi3.v1','rule.compound.v1','rule.ed.v1'].map(id=>[id,CARDS.findIndex(c=>c.audioId===id)]))")
            fan = pg.locator(".card").nth(idx['rule.multi3.v1'])
            r = press(fan, "all", 2)
            check("fantastic (second word pack): the line, then the word, no as in", len(r) == 2 and r[1][0] != r[0][0], r)
            check("a word-part card has no End button and says how the game plays it", fan.locator("button:has-text('End')").count() == 0 and "part by part" in fan.inner_text())
            check("jumped (second word pack) plays with Word", len(press(pg.locator(".card").nth(idx['rule.ed.v1']), "Word", 1)) == 1)
            silent = pg.evaluate("CARDS.flatMap(c=>c.pats.flatMap(p=>p.rows.map(r=>r[2]))).filter(w=>!wMan[w])")
            tags = pg.locator(".chip .flag").count()
            print("     example words with no clip:", silent)
            check("every example word with no clip is tagged", tags == len(silent), (tags, len(silent)))
            sw = pg.evaluate("document.documentElement.scrollWidth"); check("still no sideways scroll", sw <= w, sw)
            # marks
            c0 = pg.locator(".card").nth(0)
            c0.locator(".marks .m-ok").click()
            pg.locator(".card").nth(1).locator("text=Redo audio").click()
            pg.locator(".card").nth(1).locator(".note").fill("voice sounds different")
            pg.locator(".card").nth(2).locator("text=Fix timing").click()
            pg.reload()
            pg.wait_for_function("document.getElementById('status').textContent.startsWith('Ready')", timeout=60000); pg.select_option("#show", "all")
            check("marks survive a reload", pg.locator(".card.ok").count() == 1 and pg.locator(".card.redo").count() == 1 and pg.locator(".card.timing").count() == 1)
            check("note survives a reload", pg.locator(".card").nth(1).locator(".note").input_value() == "voice sounds different")
            pg.select_option("#show", "marked"); check("filter: marked", pg.locator(".card").count() == 3)
            pg.select_option("#show", "fix"); check("filter: Redo or Fix timing", pg.locator(".card").count() == 2)
            pg.select_option("#show", "todo"); check("filter: not marked", pg.locator(".card").count() == N - 3)
            pg.select_option("#show", "flagged"); nf = pg.locator(".card").count(); check("filter: page flagged", 0 < nf < N, nf)
            pg.select_option("#show", "all"); pg.check("#hideOk"); check("hide OK", pg.locator(".card").count() == N - 1)
            pg.uncheck("#hideOk")
            pg.screenshot(path=f"{shots}/lcc_{w}.png")
            pg.locator(".card").nth(20).scroll_into_view_if_needed(); pg.screenshot(path=f"{shots}/lcc_{w}_w4.png")
            # one sound marked on its own inside the 21-blend card (Mr. Scott, Dec 24)
            pg.wait_for_function("wBuf!==null", timeout=60000)  # the page was reloaded above
            bl = "CARDS.findIndex(c=>c.audioId==='rule.blend.v2')"
            card = pg.locator("#c" + str(pg.evaluate(bl)))
            chips = card.locator(".chip"); cn = chips.count()
            check("each blend has Sound, OK and Bad", cn == 21 and card.locator(".chip button:has-text('Sound')").count() == cn and card.locator(".chip button:text-is('Bad')").count() == cn, cn)
            keys = pg.evaluate("CARDS[" + bl + "].pats.flatMap(p=>p.rows.map(r=>sndKey(p,r)))")
            di, bi = keys.index("snd:dr"), keys.index("snd:bl")
            pg.evaluate("window.__plays=[]"); chips.nth(di).locator("button:has-text('Sound')").click(); pg.wait_for_timeout(500)
            pl = pg.evaluate("window.__plays"); want = pg.evaluate("wMan['snd:dr']")
            check("Sound plays only that sound", len(pl) == 1 and abs(pl[0][2] - want[0]) < .01 and abs(pl[0][3] - want[1]) < .01, pl)
            chips.nth(di).locator("button:text-is('Bad')").click(); chips.nth(bi).locator("button:text-is('OK')").click()
            check("only the marked blends change color", card.locator(".chip.sbad").count() == 1 and card.locator(".chip.sok").count() == 1)
            pg.click("button:has-text('Copy my list')")
            snd_out = pg.input_value("#out")
            check("the copied list names single sounds", "Bad sounds (1): snd:dr" in snd_out and "OK sounds (6): snd:a, snd:i, snd:o, snd:u, snd:e, snd:bl" in snd_out)  # Dec 27: the OK on the rule.cvc card also marks its five sounds
            check("a re-recorded sound clears its mark", pg.evaluate("(()=>{const o=wMan['snd:dr'];wMan['snd:dr']=[1,1,0];const r=smk('snd:dr');wMan['snd:dr']=o;return r===''&&smk('snd:dr')==='bad'})()"))
            out = pg.input_value("#out")
            check("copied list has both fix marks and the note", "Redo audio:" in out and "rule.sh.v2" in out and "voice sounds different" in out and "Fix timing:" in out and "rule.ch.v2" in out, "")
            print(out[:600])
            # a re-recorded clip clears its mark
            pg.evaluate("localStorage.setItem('lccMarks', JSON.stringify(Object.assign(JSON.parse(localStorage.getItem('lccMarks')), {'rule.cvc': {s:'ok', note:'', fp:'9.99'}})))")
            pg.reload(); pg.wait_for_function("document.getElementById('status').textContent.startsWith('Ready')", timeout=60000); pg.select_option("#show", "all")
            check("a changed clip clears its mark and says so", pg.locator(".card").nth(0).get_attribute("class") == "card " and "Re-recorded since you marked it" in pg.locator(".card").nth(0).inner_text())
            pg.evaluate("localStorage.clear()")
            check("no console errors", not errs, errs)
            pg.close()
        b.close()
finally:
    srv.shutdown()
    os.unlink(link)
print("ALL PASS" if ok else "SOME FAILED")
