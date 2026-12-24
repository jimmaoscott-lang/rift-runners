"""Settings screen check (Test 180; prompts S-408, S-409, S-410).

Opens Settings as a new student, then in Teacher Mode, at one window size.
Usage: python3 -I settings_check.py WIDTH HEIGHT [TEACHER_CODE]
Needs the built Studio served at http://localhost:8765/rift-runners-studio/.
Prints PASS or FAIL per line. Screenshots go to /home/claude/tests/shots/.
"""
import asyncio, os, re, sys
from playwright.async_api import async_playwright

W, H = int(sys.argv[1]), int(sys.argv[2])
CODE = sys.argv[3] if len(sys.argv) > 3 else "rift2026"
URL = "http://localhost:8765/rift-runners-studio/"
OUT = "/home/claude/tests/shots"
os.makedirs(OUT, exist_ok=True)

STUDENT_SECTIONS = ["Reading", "Battle", "Sound", "Microphone", "Help"]
STUDENT_ROWS = ["Reading Font", "Text Size", "Spanish help (Ayuda en español)", "Difficulty",
                "Half Speed", "Less Motion", "Voice and words", "Background sound",
                "Battle effects", "Check a sound", "Replay the tutorial"]
# Text a student must never see in Settings.
STUDENT_GONE = ["Voice Audition", "Sample", "Azure", "Engine:", "Speak First Tries", "Spoken Runes",
                "Rune Tester", "Nonsense", "Reset All Voice Fits", "Saved Voice", "cumulative",
                "Voice Verification", "Ambient Music", "Focus Mode", "Reduced Motion", "Adapted",
                "Grace on", "PASS", "MISS"]
TEACHER_GROUPS = ["Class setup", "Reports", "Testing"]
TEACHER_ROWS = ["Tap only mode (no microphone)", "Chrome backup checker", "Speak First Tries",
                "Spoken Runes", "Rift Seal length", "Read intel cards aloud", "Teacher Level Access",
                "Teacher report", "Teacher Progress & Support Snapshot", "Rift Locks",
                "Microphone and made-up rune tester"]

fails = 0
def check(ok, label):
    global fails
    if not ok: fails += 1
    print(("PASS  " if ok else "FAIL  ") + label)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = await b.new_page(viewport={"width": W, "height": H})
        errs = []
        page.on("console", lambda m: errs.append(m.text[:120]) if m.type == "error" and "404" not in m.text else None)
        await page.goto(URL); await page.wait_for_timeout(2500)
        for name in ["No thanks", "I don't have a code"]:
            try:
                await page.locator("button", has_text=name).first.click(timeout=3000)
                await page.wait_for_timeout(500)
            except Exception:
                pass
        title_text = await page.inner_text("body")
        check("Voice:" not in title_text, "title screen has no Voice button")
        await page.locator("button", has_text=re.compile(r"^\s*Settings\s*$")).first.click()
        await page.wait_for_timeout(700)
        dlg = page.locator("[role=dialog]").last
        text = await dlg.inner_text()
        check((await dlg.locator("h2").inner_text()).strip().lower() == "settings", "title is Settings")
        heads = [h.strip() for h in await dlg.locator("h3").all_inner_texts()]
        check(heads == STUDENT_SECTIONS, f"student sections in order: {heads}")
        pos = [text.find(r) for r in STUDENT_ROWS]
        check(all(p >= 0 for p in pos), "all student rows present; missing: "
              + str([r for r, p in zip(STUDENT_ROWS, pos) if p < 0]))
        check(all(p >= 0 for p in pos) and pos == sorted(pos), "student rows in order")
        seen = [g for g in STUDENT_GONE if g in text]
        check(not seen, f"no teacher or developer text for students; seen: {seen}")
        sh = await dlg.evaluate("d => d.scrollHeight")
        print(f"INFO  student screen height {sh} px in a {H} px window ({sh / H:.1f} screens)")
        small = await dlg.evaluate("""d => [...d.querySelectorAll('p,div,span,button,label')]
            .filter(e => e.children.length === 0 && e.innerText && e.innerText.trim().length > 3
                    && e.getClientRects().length && parseFloat(getComputedStyle(e).fontSize) < 14)
            .map(e => e.innerText.trim().slice(0, 40))""")
        check(not small, f"no student text under 14 px; found {len(small)}: {small[:6]}")
        await page.screenshot(path=f"{OUT}/settings_{W}_student.png")

        await dlg.locator("button", has_text="Teacher Tools").first.click()
        await page.wait_for_timeout(300)
        inp = dlg.locator("input[type=password], input[type=text]").last
        await inp.fill(CODE); await inp.press("Enter"); await page.wait_for_timeout(600)
        text = await dlg.inner_text()
        check("Teacher Mode on" in text, "Teacher Mode opens with the code")
        heads = [h.strip() for h in await dlg.locator("h3").all_inner_texts()]
        check(heads[:5] == STUDENT_SECTIONS, "teacher view starts with the five student sections")
        up = text.upper(); gpos = [up.find('\n' + g.upper() + '\n') for g in TEACHER_GROUPS]  # the labels show in capitals
        help_pos = text.find("Replay the tutorial")
        check(all(p > help_pos >= 0 for p in gpos) and gpos == sorted(gpos),
              f"teacher groups below the student rows, in order: {gpos}")
        missing = [r for r in TEACHER_ROWS if r not in text]
        check(not missing, f"all teacher rows present; missing: {missing}")
        above = [r for r in TEACHER_ROWS if 0 <= text.find(r) < help_pos]
        check(not above, f"no teacher row above the Help section; above: {above}")
        check("Voice Audition" not in text and "Sample" not in text, "no voice picker in Teacher Mode")
        await page.screenshot(path=f"{OUT}/settings_{W}_teacher.png")
        check(not errs, f"no console errors: {errs[:3]}")
        await b.close()
    print(f"{fails} failed")

asyncio.run(main())
