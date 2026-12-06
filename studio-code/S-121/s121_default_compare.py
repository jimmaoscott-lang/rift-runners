"""S-121: with the setting at its default (OFF), startup must behave like the unpatched build.
Usage: python3 -I s121_default_compare.py PATCHED_URL UNPATCHED_URL
Loads each build in a fresh browser and records (a) every request to the speech worker with its time after
navigation, (b) the Voice Verification label on the title screen sampled every 100 ms for 6 s (the sequence of
distinct texts), (c) the mic words in Settings. Prints both and a verdict. The container proxy blocks the
speech worker, so the label ends on 'Browser Mic Ready' in both builds."""
import asyncio, re, sys, time
from playwright.async_api import async_playwright
SAMPLE = r"""() => { const t = document.body ? document.body.innerText : ''; const i = t.indexOf('Voice Verification'); return i < 0 ? '(not shown yet)' : t.slice(i + 18, i + 50).split('\n').map(s => s.trim()).filter(Boolean)[0] || ''; }"""
async def run(url):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = await (await b.new_context(viewport={"width": 1366, "height": 768})).new_page()
        t0 = {}
        reqs = []
        page.on("request", lambda r: reqs.append((time.time(), r.url)) if re.search(r"workers\.dev|/api/speech", r.url) else None)
        t0["go"] = time.time()
        await page.goto(url, wait_until="commit")
        seq = []
        for _ in range(60):
            try:
                s = await page.evaluate(SAMPLE)
            except Exception:
                s = "(loading)"
            if not seq or seq[-1] != s: seq.append(s)
            await page.wait_for_timeout(100)
        await page.get_by_role("button", name="Settings", exact=True).first.click(); await page.wait_for_timeout(700)
        body = (await page.inner_text("body")).lower().replace("recorded azure voice library", "")
        sect = await page.locator("h3", has_text="Voice Verification").count()
        await b.close()
        return {"requests": [(round(t - t0["go"], 1), re.sub(r"localhost:\d+", "localhost", u.split("//")[1][:60])) for t, u in reqs], "label_sequence": seq, "settings_voice_section": sect}
async def main():
    a = await run(sys.argv[1]); u = await run(sys.argv[2])
    print("patched  :", a); print("unpatched:", u)
    same_reqs = [x[1] for x in a["requests"]] == [x[1] for x in u["requests"]] and all(abs(x[0] - y[0]) <= 0.8 for x, y in zip(a["requests"], u["requests"]))
    same_seq = a["label_sequence"] == u["label_sequence"]
    ok = same_reqs and same_seq and a["settings_voice_section"] == u["settings_voice_section"] == 1
    print("same requests and timing (within 0.8 s):", same_reqs, "| same label sequence:", same_seq, "| Voice Verification section in Settings:", a["settings_voice_section"], u["settings_voice_section"])
    print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
asyncio.run(main())
