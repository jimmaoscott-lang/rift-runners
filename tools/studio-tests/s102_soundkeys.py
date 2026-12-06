"""S-102 test: which sound clips the Forge plays for Mistveil Gorge words (Slow blend, forge tiles, rule card after a miss),
the lock bar, console errors and screenshots at both sizes. Copy w3l2_open.py to /home/claude/tests first.
Usage: python3 -I s102_soundkeys.py [LEVEL] [word ...]   (LEVEL defaults to 4 in World 3; e.g. 3 rule for a W3-L3 regression run)"""
import asyncio, sys, json
sys.path.insert(0, '/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright

HOOK = r"""() => {
  if (window.__played) return;
  window.__played = [];
  const orig = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (when, offset, dur) {
    window.__played.push({off: offset, dur: this.buffer ? this.buffer.duration : 0});
    return orig.apply(this, arguments);
  };
  const ss = window.speechSynthesis && window.speechSynthesis.speak;
  if (ss) window.speechSynthesis.speak = function (u) { window.__played.push({tts: u.text}); try { return ss.call(window.speechSynthesis, u); } catch (e) {} };
}"""

SETWORD = r"""(w) => {
  const lv = window.__eng.level; const entry = [...lv.realWords, ...lv.runes].find(e => e.w === w);
  if (!entry) return 'no entry';
  for (const el of document.querySelectorAll('*')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el[k];
    while (f) {
      let h = f.memoizedState, n = 0;
      while (h && n < 200) {
        const v = h.memoizedState;
        if (v && typeof v === 'object' && !Array.isArray(v) && typeof v.w === 'string' && Array.isArray(v.options) && h.queue && h.queue.dispatch) {
          h.queue.dispatch(Object.assign({}, entry)); return 'ok';
        }
        h = h.next; n++;
      }
      f = f.return;
    }
  }
  return 'no hook';
}"""

CHOICES = r"""() => {
  for (const el of document.querySelectorAll('button[aria-label^="Sound "]')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); let f = el[k];
    while (f) { let h = f.memoizedState, n = 0;
      while (h && n < 200) { const v = h.memoizedState;
        if (Array.isArray(v) && v.length === 3 && v.every(x => typeof x === 'string')) return v;
        h = h.next; n++; }
      f = f.return; }
  }
  return null; }"""

LEVEL = int(sys.argv[1]) if len(sys.argv) > 1 else 4
WORDS = sys.argv[2:] or ['sing', 'hill', 'think', 'match', 'cliff', 'moss', 'still', 'help', 'freng', 'hope', 'length']
LOCKS = r"""() => { const t = [...document.querySelectorAll('div')].filter(d => d.offsetParent && /lock/i.test(d.getAttribute('aria-label') || d.title || '')).map(d => (d.getAttribute('aria-label') || d.title).replace(/\s+/g, ' ')); return [...new Set(t)].slice(0, 8); }"""

async def keys(pg, man):
    pl = await pg.evaluate("()=>{const p=window.__played; window.__played=[]; return p}")
    out = []
    for x in pl:
        if 'tts' in x: out.append('TTS:' + x['tts']); continue
        best = None
        for name, m in man.items():
            for k, v in m.items():
                if k == '__len': continue
                st, du = v
                if abs(st - (x['off'] or 0)) < 0.002 and abs(x['dur'] - m['__len']) < 2:
                    if best is None: best = (name + ':' if name == 'ui' else '') + k
        out.append(best or f"?{x['off']}")
    return [k for k in out if not k.startswith('?0') and k not in ('tap',)]

async def main():
    base = '/home/claude/jimmaoscott-lang/rift-runners-studio/public/assets/audio/'
    man = {}
    for name in ('words', 'ui'):
        m = json.load(open(base + name + '/manifest.json'))['en']
        last = max(st + du for st, du in m.values())
        m = dict(m); m['__len'] = last; man[name] = m
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        for W, H in [(1366, 768), (1093, 614)]:
            print(f"== {W}x{H}")
            for w in (WORDS if W == 1366 else WORDS[:2]):
                pg = await open_level(b, W, H, 3, LEVEL, extra_settings={"slowBlendAudio": True})
                print(' level', await pg.evaluate("()=>window.__eng.level.id"), 'lock bar:', await pg.evaluate(LOCKS))
                await pg.evaluate(HOOK); await pg.wait_for_timeout(1500)
                print(' set', w, await pg.evaluate(SETWORD, w)); await pg.wait_for_timeout(500)
                await keys(pg, man)
                shown = await pg.evaluate("()=>{const b=[...document.querySelectorAll('div')].find(d=>/RUNE FORGE/.test(d.innerText||'')); return b?b.innerText.split('\\n').slice(0,6).join(' | '):''}")
                slow = pg.locator('button[aria-label="Hear slow sound blend"]')
                if await slow.count():
                    await slow.first.click(); await pg.wait_for_timeout(4500)
                    print('   slow blend:', await keys(pg, man))
                tiles = pg.locator('button[title="Tap to hear this sound"], button[title="Silent e makes the vowel say its long name"], button[title*="one sound"], button[title*="together"]')
                n = await tiles.count(); tk = []
                for i in range(n):
                    try:
                        await tiles.nth(i).click(timeout=1500); await pg.wait_for_timeout(700); tk += await keys(pg, man)
                    except Exception: pass
                print('   forge tiles:', tk)
                ch = await pg.evaluate(CHOICES)
                wrong = [i for i, c in enumerate(ch or []) if c != w]
                if wrong:
                    await pg.locator(f'button[aria-label="Sound {wrong[0]+1}"]').click(); await pg.wait_for_timeout(500)
                    await keys(pg, man)
                    await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&/^Forge/.test(e.innerText.trim())); b&&b.click()}")
                    await pg.wait_for_timeout(int(__import__("os").environ.get("CARD_WAIT", "9000")))
                    modal = await pg.evaluate("()=>{const d=[...document.querySelectorAll('[role=dialog],.fixed')].find(x=>/as in|Key word|silent/i.test(x.innerText||'')); return d? d.innerText.replace(/\\s+/g,' ').slice(-400):null}")
                    print('   rule card text:', modal)
                    print('   rule card audio:', await keys(pg, man))
                    await pg.screenshot(path=f'/home/claude/tests/shots/s102_rule_{w}_{W}.png')
                    for nm in ['Got it', 'Close', 'Try again', 'Continue']:
                        l = pg.get_by_role('button', name=nm, exact=False)
                        if await l.count() and await l.first.is_visible(): await l.first.click(); break
                    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(600)
                else:
                    print('   choices not found', ch)
                if pg._errs: print('   console errors:', pg._errs[:5])
                await pg.context.close()

        await b.close()

asyncio.run(main())
