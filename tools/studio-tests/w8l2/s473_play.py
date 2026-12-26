# S-473 in the browser: python3 s473_play.py WIDTH HEIGHT PORT. Needs the built Studio served under /rift-runners-studio/.
import asyncio, os, re, sys
from playwright.async_api import async_playwright
W, H, PORT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; SH = os.environ.get('SHOTS', '/tmp'); K = 'rift_runners_gemini_w1l1_v1'
bad = 0
def ok(name, good, note=''):
    global bad; bad += 0 if good else 1; print('PASS' if good else 'FAIL', name, note)
KEYS = "()=>Object.keys(localStorage).sort()"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
        await pg.goto(f'http://localhost:{PORT}/rift-runners-studio/', wait_until='networkidle'); await pg.wait_for_timeout(600)
        ALL = "()=>{const o={};for(const k of Object.keys(localStorage))o[k]=localStorage.getItem(k).replace(/\"dev\":\"[A-Z0-9]+\"/,'');return o}"; new0 = await pg.evaluate(ALL)
        fresh_text = await pg.inner_text('body')
        await pg.evaluate("""k=>{localStorage.setItem(k,JSON.stringify({settings:{unlockAllLevels:true,languageAsked:true},cogsNote:1,levelDifficultyStars:{'w1-l1':{normal:3}}}));localStorage.setItem(k+'_runes_speak_v2','1');
          for (const n of ['shop_v1','voice_profiles_v1','word_voices_v1','mic_grace_v1','scout_dare_v1','lab_power_plan_v1_fr4','lab_power_plan_batch_v1_fr4','gemini_w1l1_v1_seal_reads_v1']) localStorage.setItem('rift_runners_'+n,'{}');
          localStorage.setItem('rift_runners_scan_v1',JSON.stringify({bossesDone:[],teacherAsked:false,doneCodes:['ZZTEST'],skippedCodes:[],parts:{}}));
          localStorage.setItem('rift_runners_report_v1',JSON.stringify({code:null,asked:true,dev:'ABCDEF',seq:2,queue:[{id:'a',kind:'level',code:'T'},{id:'b',kind:'level',code:'T'}],sent:[],scans:0,testAddress:'',lastTry:0,lastOk:0,lastError:'',failStreak:0,paused:true}));
          localStorage.setItem('rift_runners_spanish_l1_v1','1'); localStorage.setItem('other_page_key','keep me');}""", K)
        await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(600)
        async def settings():
            await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(300); await pg.get_by_role('button', name=re.compile('Teacher Tools')).first.click(); await pg.wait_for_timeout(300)
        async def code(v):
            await pg.get_by_placeholder('Teacher code').fill(v); await pg.get_by_role('button', name=re.compile('Unlock$')).first.click(); await pg.wait_for_timeout(400)
        await settings(); ok('no button before the teacher lock opens', await pg.get_by_text('Start fresh on this device').count() == 0)
        tc = re.search(r"STARTING_TEACHER_CODE = '([^']+)'", open(os.environ['STUDIO'] + '/src/lib/teacherCode.ts').read()).group(1)
        await code(tc); ok('Teacher Mode is on and has no button', 'Teacher Mode on' in await pg.inner_text('body') and await pg.get_by_text('Start fresh on this device').count() == 0)
        await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(500); await settings(); await code('runner-build')
        btn = pg.get_by_role('button', name='Start fresh', exact=True); ok('Builder Mode has one button', await btn.count() == 1)
        await btn.scroll_into_view_if_needed(); await btn.click(); await pg.wait_for_timeout(300); t = await pg.inner_text('body')
        ok('the confirm step tells what is erased and that 2 records wait', 'You cannot undo this.' in t and '2 records have not been sent to the Sheet. They will be lost.' in t)
        yes = pg.get_by_role('button', name='Erase and start fresh'); await yes.scroll_into_view_if_needed(); await pg.screenshot(path=f'{SH}/s473_confirm_{W}.png')
        await pg.get_by_role('button', name='Keep everything').click(); k0 = await pg.evaluate(KEYS); ok('Keep everything erases nothing', sum(k.startswith('rift_') for k in k0) >= 13, str(len(k0)))
        await btn.click(); await pg.wait_for_timeout(200)
        async with pg.expect_navigation(wait_until='networkidle'): await yes.click()
        await pg.wait_for_timeout(700); new1 = await pg.evaluate(ALL); other = new1.pop('other_page_key', None)
        ok("another page's key is kept", other == 'keep me'); ok('the saved data is the same as a brand new browser has', new1 == new0, ' '.join(sorted(new1)))
        rep = await pg.evaluate("()=>JSON.parse(localStorage.getItem('rift_runners_report_v1')||'{\"queue\":[]}').queue.length"); ok('no old record is left', rep == 0)
        now = await pg.inner_text('body'); await pg.screenshot(path=f'{SH}/s473_fresh_{W}.png'); ok('the screen is word for word the one a new browser shows', now == fresh_text)
        ok('no error in the console', not errs, str(errs[:2])); await b.close()
    print('FAILED' if bad else 'all passed', f'{W}x{H}')
asyncio.run(main())
