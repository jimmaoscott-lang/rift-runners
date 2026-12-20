"""S-336 in headless Chrome: tapping words plays them from small pieces of the sound files, never the whole file.
Taps "Hear the word" on four levels (World 1, World 4, Cloud Deck, Storm Gantry), the Slow blend on Cloud Deck, and
compares every played piece with the same clip cut from a full decode (sample by sample). Needs a server that answers
byte ranges (vite preview). RATE=24000 (default) runs the game's sound at the files' own rate so the comparison is exact;
RATE=0 keeps the browser's own rate (only "plays" and "small pieces" are judged then).
Storm Gantry is expected silent until S-335 syncs its clips (set W6L4_SYNCED=1 after that).
Usage: python3 -I s336_play.py WIDTH HEIGHT [BASE_URL]"""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
W.URL = sys.argv[3] if len(sys.argv) > 3 else "http://localhost:8766/rift-runners-studio/"
R = []
RATE = int(os.environ.get('RATE', '24000')); SYNCED = os.environ.get('W6L4_SYNCED') == '1'
FORCE = """(() => { const A = window.AudioContext; window.AudioContext = class extends A { constructor(o) { super(Object.assign({}, o || {}, {sampleRate: %d})); } }; })()""" % RATE
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
HOOK = r"""() => { window.__played = []; window.__sprite = [];
  const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push({buf: this.buffer, off, d}); return o.apply(this, arguments); };
  const ss = speechSynthesis.speak.bind(speechSynthesis); speechSynthesis.speak = u => { window.__played.push({tts: u.text}); try { ss(u) } catch (e) {} }; }"""
COMPARE = r"""async () => {
  const P = window.__played.filter(x => x.buf); const out = [];
  if (!P.length) return out;
  const rate = P[0].buf.sampleRate;
  const ctx = new OfflineAudioContext(1, 1, rate);
  const full = {};
  for (const name of ['words', 'ui']) {
    const m = await (await fetch('assets/audio/' + name + '/manifest.json')).json();
    full[name] = { m: m.en, data: null };
  }
  const getFull = async name => { if (!full[name].data) full[name].data = (await ctx.decodeAudioData(await (await fetch('assets/audio/' + name + '/sprite.mp3')).arrayBuffer())).getChannelData(0); return full[name].data; };
  for (const p of P) {
    if (p.buf.duration > 60) { out.push({whole: true, dur: p.buf.duration}); continue; }
    let hit = null;
    for (const name of ['words', 'ui']) for (const [k, v] of Object.entries(full[name].m)) if (Array.isArray(v) && Math.abs(v[1] - p.d) < 1e-6) {
      const fd = await getFull(name); const sd = p.buf.getChannelData(0);
      const a = Math.round(v[0] * rate), b = Math.round(p.off * rate), n = Math.min(Math.round(v[1] * rate), sd.length - b);
      let rel = 9; for (let L = -2; L <= 2; L++) { let e = 0, s = 0; for (let i = 2; i < n - 2; i++) { const d = sd[b + i + L] - fd[a + i]; e += d * d; s += fd[a + i] * fd[a + i]; } rel = Math.min(rel, Math.sqrt(e / Math.max(1e-12, s))); }
      if (!hit || rel < hit.rel) hit = {key: k, sprite: name, rel, pieceSec: p.buf.duration};
    }
    out.push(hit || {unknown: p.d});
  }
  return out; }"""
BULK = r"""async (n) => {
  const rate = 24000, ctx = new OfflineAudioContext(1, 1, rate), out = {checked: 0, worst: 0, worstKey: '', over1pct: 0};
  for (const name of ['words', 'ui']) {
    const m = (await (await fetch('assets/audio/' + name + '/manifest.json')).json()).en;
    const url = 'assets/audio/' + name + '/sprite.mp3';
    const fullAb = await (await fetch(url)).arrayBuffer(); const total = fullAb.byteLength;
    const fd = (await ctx.decodeAudioData(fullAb)).getChannelData(0);
    const ents = Object.entries(m).filter(([k, v]) => Array.isArray(v) && (v[0] + v[1]) * rate < fd.length);
    for (let i = 0; i < Math.min(n, ents.length); i++) {
      const [k, [st, du]] = ents[Math.floor((i * 7919) % ents.length)];
      const k0 = Math.max(0, Math.floor((st + 1105 / rate) / 0.024) - 4), k1 = Math.ceil((st + du + 1105 / rate) / 0.024) + 2;
      const r = await fetch(url, {headers: {Range: `bytes=${237 + 192 * k0}-${Math.min(total, 237 + 192 * k1) - 1}`}});
      const sd = (await ctx.decodeAudioData(await r.arrayBuffer())).getChannelData(0);
      const a = Math.round(st * rate), b = Math.round((st + 1105 / rate - k0 * 0.024) * rate), len = Math.min(Math.round(du * rate), sd.length - b);
      let e = 0, s = 0; for (let j = 0; j < len; j++) { const d = sd[b + j] - fd[a + j]; e += d * d; s += fd[a + j] * fd[a + j]; }
      const rel = Math.sqrt(e / Math.max(1e-12, s)); out.checked++;
      if (rel > out.worst) { out.worst = rel; out.worstKey = name + ':' + k; } if (rel > 0.01) out.over1pct++;
    }
  }
  return out; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for wd, lv in [(1, 2), (4, 1), (6, 3), (6, 4)]:
      pg = await W.open_level(b, Wd, Ht, world=wd, level=lv, diff='Normal', init_script=FORCE if RATE else None)
      reqs = []
      pg.on('request', lambda r: reqs.append((r.url, r.headers.get('range'))) if 'sprite.mp3' in r.url else None)
      await pg.evaluate(HOOK); await pg.wait_for_timeout(1200)
      await pg.locator('button[aria-label="Hear the word"]').first.click(); await pg.wait_for_timeout(2500)
      if (wd, lv) == (6, 3):
        sl = pg.locator('button[aria-label="Hear slow sound blend"]')
        if await sl.count(): await sl.first.click(); await pg.wait_for_timeout(6000)
      lid = await pg.evaluate("() => window.__eng.level.id")
      game_reqs = list(reqs)
      n_played = await pg.evaluate("() => window.__played.filter(x => x.buf).length")
      whole = [u for u, r in game_reqs if not r]
      ck(f"{lid}: only small pieces fetched, never the whole sound file", game_reqs and not whole, (len(game_reqs), whole[:2]))
      if lid == 'w6-l4' and not SYNCED:
        ck(f"{lid}: silent until S-335 (its clips are past the end of the file); no big download instead", n_played == 0)
      else:
        res = await pg.evaluate(COMPARE) if RATE else []
        ck(f"{lid}: tapping plays sound ({n_played} clip(s) started)", n_played >= 1)
        if RATE: ck(f"{lid}: every piece is the right clip, sample for sample", res and all(x.get('rel', 9) < 0.01 and x.get('pieceSec', 99) < 5 for x in res), res[:4])
      errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
      ck(f"{lid}: console clean", not errs, errs[:3])
      await pg.context.close()
    if Wd == 1366:
      pg = await b.new_page(); await pg.goto(W.URL)
      r = await pg.evaluate(BULK, 200)
      ck(f"bulk: {r['checked']} clips from both sound files, each piece equals the full decode (worst {r['worst']:.2e} at {r['worstKey']})", r['checked'] >= 300 and r['worst'] < 1e-3, r)
      await pg.close()
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
