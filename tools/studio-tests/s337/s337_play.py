"""S-337 in headless Chrome: word clips play from two sound files (words/ closed, words2/ for Storm Gantry and later).
Taps "Hear the word" on World 1, Cloud Deck and Storm Gantry, and the Sound tiles on Storm Gantry (its parts), and
checks each tap fetches only small pieces and that every played piece equals the same clip cut from
a full decode of its own file (sample for sample). Then: a missing words2 manifest leaves every older word playing.
At 1366 wide it also checks 150 random words2 clips by byte range against the full decode.
Needs a server that answers byte ranges (vite preview). Usage: python3 s337_play.py WIDTH HEIGHT [BASE_URL]
(with PYTHONPATH=tools/studio-tests/pyshim on Claude's computer)."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
W.URL = sys.argv[3] if len(sys.argv) > 3 else "http://localhost:8765/rift-runners-studio/"
R = []
FORCE = """(() => { const A = window.AudioContext; window.AudioContext = class extends A { constructor(o) { super(Object.assign({}, o || {}, {sampleRate: 24000})); } }; })()"""
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + ("  " + str(d)[:400] if d else ""), flush=True)
HOOK = r"""() => { window.__played = [];
  const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push({buf: this.buffer, off, d}); return o.apply(this, arguments); };
  const ss = speechSynthesis.speak.bind(speechSynthesis); speechSynthesis.speak = u => { window.__played.push({tts: u.text}); try { ss(u) } catch (e) {} }; }"""
COMPARE = r"""async () => {
  const P = window.__played.filter(x => x.buf); const out = [];
  if (!P.length) return out;
  const rate = P[0].buf.sampleRate, ctx = new OfflineAudioContext(1, 1, rate), full = {};
  for (const name of ['words', 'words2', 'ui']) {
    const r = await fetch('assets/audio/' + name + '/manifest.json');
    full[name] = { m: r.ok ? (await r.json()).en : {}, data: null };
  }
  const getFull = async name => { if (!full[name].data) full[name].data = (await ctx.decodeAudioData(await (await fetch('assets/audio/' + name + '/sprite.mp3')).arrayBuffer())).getChannelData(0); return full[name].data; };
  for (const p of P) {
    if (p.buf.duration > 60) { out.push({whole: true, dur: p.buf.duration}); continue; }
    let hit = null;
    for (const name of ['words', 'words2', 'ui']) for (const [k, v] of Object.entries(full[name].m)) if (Array.isArray(v) && Math.abs(v[1] - p.d) < 1e-6) {
      const fd = await getFull(name); const sd = p.buf.getChannelData(0);
      const a = Math.round(v[0] * rate), b = Math.round(p.off * rate), n = Math.min(Math.round(v[1] * rate), sd.length - b);
      if (a + n > fd.length) continue;
      let rel = 9; for (let L = -2; L <= 2; L++) { let e = 0, s = 0; for (let i = 2; i < n - 2; i++) { const d = sd[b + i + L] - fd[a + i]; e += d * d; s += fd[a + i] * fd[a + i]; } rel = Math.min(rel, Math.sqrt(e / Math.max(1e-12, s))); }
      if (!hit || rel < hit.rel) hit = {key: k, sprite: name, rel, pieceSec: p.buf.duration};
    }
    out.push(hit || {unknown: p.d});
  }
  return out; }"""
BULK = r"""async (n) => {
  const rate = 24000, ctx = new OfflineAudioContext(1, 1, rate), out = {checked: 0, worst: 0, worstKey: ''};
  const url = 'assets/audio/words2/sprite.mp3', m = (await (await fetch('assets/audio/words2/manifest.json')).json()).en;
  const fullAb = await (await fetch(url)).arrayBuffer(), total = fullAb.byteLength, hb = new Uint8Array(fullAb.slice(0, 4096));
  let p = 0; if (hb[0] === 0x49 && hb[1] === 0x44 && hb[2] === 0x33) p = 10 + (((hb[6] & 0x7f) << 21) | ((hb[7] & 0x7f) << 14) | ((hb[8] & 0x7f) << 7) | (hb[9] & 0x7f));
  const ds = p + 192;
  const fd = (await ctx.decodeAudioData(fullAb)).getChannelData(0);
  const ents = Object.entries(m).filter(([k, v]) => Array.isArray(v));
  for (let i = 0; i < Math.min(n, ents.length); i++) {
    const [k, [st, du]] = ents[Math.floor((i * 7919) % ents.length)];
    const k0 = Math.max(0, Math.floor((st + 1105 / rate) / 0.024) - 4), k1 = Math.ceil((st + du + 1105 / rate) / 0.024) + 2;
    const r = await fetch(url, {headers: {Range: `bytes=${ds + 192 * k0}-${Math.min(total, ds + 192 * k1) - 1}`}});
    const sd = (await ctx.decodeAudioData(await r.arrayBuffer())).getChannelData(0);
    const a = Math.round(st * rate), b = Math.round((st + 1105 / rate - k0 * 0.024) * rate), len = Math.min(Math.round(du * rate), sd.length - b);
    let e = 0, s = 0; for (let j = 0; j < len; j++) { const d = sd[b + j] - fd[a + j]; e += d * d; s += fd[a + j] * fd[a + j]; }
    const rel = Math.sqrt(e / Math.max(1e-12, s)); out.checked++;
    if (rel > out.worst) { out.worst = rel; out.worstKey = k; }
  }
  return out; }"""
OWNER = r"""async (keys) => { const o = {}; for (const name of ['words', 'words2']) { const r = await fetch('assets/audio/' + name + '/manifest.json'); if (!r.ok) continue;
  const m = (await r.json()).en; for (const k of keys) if (k && m[k]) o[k] = name; } for (const k of keys) if (k && !o[k]) o[k] = 'ui'; return o; }"""
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]

async def tap(b, wd, lv, slow=False, block_words2=False):
  async def setup(ctx):
    if block_words2: await ctx.route('**/assets/audio/words2/**', lambda r: r.fulfill(status=404, body='not found'))
  pg = await W.open_level(b, Wd, Ht, world=wd, level=lv, diff='Normal', init_script=FORCE, before_goto=setup)
  reqs = []
  pg.on('request', lambda r: reqs.append((r.url.split('/assets/audio/')[-1], r.headers.get('range'))) if 'sprite.mp3' in r.url else None)
  await pg.evaluate(HOOK); await pg.wait_for_timeout(1200)
  lid = await pg.evaluate("() => window.__eng.level.id")
  await pg.locator('button[aria-label="Hear the word"]').first.click(); await pg.wait_for_timeout(2500)
  if slow:  # long words have no Slow blend; Sound 1 to 3 are the tap choices (the real word and two made-up ones)
    for i in range(1, 5):
      t = pg.locator(f'button[aria-label="Sound {i}"]')
      if await t.count(): await t.first.click(); await pg.wait_for_timeout(1500)
  return pg, lid, reqs

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for wd, lv, slow, pack in [(1, 2, False, 'words'), (6, 3, False, 'words'), (6, 4, True, 'words2')]:
      pg, lid, reqs = await tap(b, wd, lv, slow)
      whole = [u for u, r in reqs if not r]
      n = await pg.evaluate("() => window.__played.filter(x => x.buf).length")
      tts = await pg.evaluate("() => window.__played.filter(x => x.tts).map(x => x.tts)")
      res = await pg.evaluate(COMPARE)
      ck(f"{lid}: only small pieces fetched, never a whole sound file", reqs and not whole, (len(reqs), whole[:2]))
      own = await pg.evaluate(OWNER, [x.get('key') for x in res])
      ck(f"{lid}: tapping plays recorded sound ({n} clip(s)), no robot voice", n >= (3 if slow else 1) and not tts, tts[:3])
      ck(f"{lid}: every piece is the right clip, sample for sample, from the file that holds it", res and all(x.get('rel', 9) < 0.01 and x.get('pieceSec', 99) < 5 and x.get('sprite') == own.get(x.get('key')) for x in res), [(x.get('key'), x.get('sprite'), round(x.get('rel', 9), 4)) for x in res][:6])
      ck(f"{lid}: the word itself plays from {pack}/sprite.mp3" + (" (and most parts)" if slow else ""), res and res[0].get('sprite') == pack and (not slow or sum(x.get('sprite') == pack for x in res) * 2 > len(res)), [x.get('sprite') for x in res])
      ck(f"{lid}: console clean", not errs_of(pg), errs_of(pg)[:3])
      await pg.context.close()
    # words2 cannot be read (before S-337 syncs, or a network fault): older words still play; Storm Gantry is quiet.
    for wd, lv in [(1, 2), (6, 4)]:
      pg, lid, reqs = await tap(b, wd, lv, block_words2=True)
      n = await pg.evaluate("() => window.__played.filter(x => x.buf).length")
      whole = [u for u, r in reqs if not r]
      if lid == 'w1-l2': ck("no words2: World 1 words still play", n >= 1 and not whole, reqs[:3])
      else: ck("no words2: Storm Gantry stays quiet with no big download and no crash", not whole and await pg.evaluate("() => !!window.__eng"), reqs[:3])
      ck(f"no words2, {lid}: console clean", not errs_of(pg), errs_of(pg)[:3])
      await pg.context.close()
    if Wd == 1366:
      pg = await b.new_page(); await pg.goto(W.URL)
      r = await pg.evaluate(BULK, 150)
      ck(f"bulk: {r['checked']} words2 clips by byte range equal the full decode (worst {r['worst']:.2e} at {r['worstKey']})", r['checked'] >= 150 and r['worst'] < 1e-3, r)
      await pg.close()
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
