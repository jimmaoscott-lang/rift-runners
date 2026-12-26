import asyncio, sys, json, os
sys.path.insert(0, '/home/user/rift-runners/tools/studio-tests')
from playwright.async_api import async_playwright
import w3l2_open as W
INIT = open('/home/claude/tests/t206/scout_tap.py').read().split('INIT = """')[1].split('"""')[0]
UI = '/home/claude/studio/public/assets/audio/ui/'
man = json.load(open(UI + 'manifest.json')); en = man.get('en', man)
size = os.path.getsize(UI + 'sprite.mp3'); total = max(v[0] + v[1] for v in en.values() if isinstance(v, list))
def name(rng):
    a = int(rng.split('=')[1].split('-')[0]); t = a / size * total
    c = sorted((abs(v[0] - t), k) for k, v in en.items() if isinstance(v, list))[:1]
    return c[0][1] if c else '?'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        pg = await W.open_level(b, 1366, 768, world=8, level=1, diff='Normal', init_script=INIT); await pg.wait_for_timeout(600)
        async def step(label, js, wait=3500):
            await pg.evaluate("() => { window.__a.length = 0; }"); await pg.evaluate(js); await pg.wait_for_timeout(wait)
            a = await pg.evaluate("() => window.__a")
            print(label, [name(x[4]) for x in a if x[0] == 'fetch' and 'ui/sprite' in x[3] and x[4] and not x[4].startswith('bytes=0-')], [x[2] for x in a if x[0] == 'tts'], await pg.evaluate("() => { const e = window.__eng; return [e.phase, e.wave, e.bonusActive, e.bonusWave, e.finalWave]; }"))
        await step('milestone+surge', "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.wave = 8; e.locksReady = true; e.finalWave = true; e.bankedWin = true; e.phase = 'milestone'; e.startBonusSurge(); }")
        await step('bonus wave 1', "() => { const e = window.__eng; (e.sendWaveNow || e.startNextWave || e.startWave).call(e); }")
        await step('clear', "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; }", 5000)
        await step('bonus wave 2', "() => { const e = window.__eng; (e.sendWaveNow || e.startNextWave || e.startWave).call(e); }")
        await b.close()
asyncio.run(main())
