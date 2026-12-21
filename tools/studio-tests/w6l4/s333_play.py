"""S-333 in headless Chrome: the nine Storm Gantry card words play their recorded clips from words2. Usage:
python3 -I s333_play.py WIDTH HEIGHT [BASE_URL]. Opens the Wave 2 scout report on Storm Gantry (Normal), taps "hornet"
and "buzz" in the report text, and checks each plays the right clip, sample for sample, from words2 with no robot voice.
Then fetches each of the nine clips by byte range (the way the game does since S-336) and checks it equals the full
decode and is not silent. Needs a server that answers byte ranges (vite preview) and s337_play.py beside it."""
import asyncio, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(os.path.dirname(HERE), 's337', 's337_play.py')).read()
exec(src[src.index('R = []'):src.index('async def tap')])  # FORCE, HOOK, COMPARE, OWNER, ck, errs_of
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
W.URL = sys.argv[3] if len(sys.argv) > 3 else "http://localhost:8765/rift-runners-studio/"
NINE = ['buzz', 'disaster', 'fix', 'gantry', 'hornet', 'lose', 'silo', 'until', 'whole']
RANGE = r"""async (keys) => {
  const rate = 24000, ctx = new OfflineAudioContext(1, 1, rate), out = {};
  const url = 'assets/audio/words2/sprite.mp3', m = (await (await fetch('assets/audio/words2/manifest.json')).json()).en;
  const fullAb = await (await fetch(url)).arrayBuffer(), total = fullAb.byteLength, hb = new Uint8Array(fullAb.slice(0, 4096));
  let p = 0; if (hb[0] === 0x49 && hb[1] === 0x44 && hb[2] === 0x33) p = 10 + (((hb[6] & 0x7f) << 21) | ((hb[7] & 0x7f) << 14) | ((hb[8] & 0x7f) << 7) | (hb[9] & 0x7f));
  const ds = p + 192, fd = (await ctx.decodeAudioData(fullAb)).getChannelData(0);
  for (const k of keys) {
    if (!m[k]) { out[k] = {missing: true}; continue; }
    const [st, du] = m[k];
    const k0 = Math.max(0, Math.floor((st + 1105 / rate) / 0.024) - 4), k1 = Math.ceil((st + du + 1105 / rate) / 0.024) + 2;
    const r = await fetch(url, {headers: {Range: `bytes=${ds + 192 * k0}-${Math.min(total, ds + 192 * k1) - 1}`}});
    const sd = (await ctx.decodeAudioData(await r.arrayBuffer())).getChannelData(0);
    const a = Math.round(st * rate), b = Math.round((st + 1105 / rate - k0 * 0.024) * rate), len = Math.min(Math.round(du * rate), sd.length - b);
    let e = 0, s = 0, pk = 0; for (let j = 0; j < len; j++) { const d = sd[b + j] - fd[a + j]; e += d * d; s += fd[a + j] * fd[a + j]; pk = Math.max(pk, Math.abs(fd[a + j])); }
    out[k] = {rel: Math.sqrt(e / Math.max(1e-12, s)), peakDb: 20 * Math.log10(Math.max(1e-9, pk)), dur: du};
  }
  return out; }"""

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Normal', init_script=FORCE)
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    ck("the Wave 2 scout report opens", await pg.locator('[data-testid="scout-report-card"]').count() == 1)
    await pg.evaluate(HOOK)  # once: hooking twice would count every clip twice
    for w in ['hornet', 'buzz']:
      await pg.evaluate("() => { window.__played = []; }")
      btn = pg.locator('[data-testid="scout-report-text"] button', has_text=w).first
      await btn.click(); await pg.wait_for_timeout(1800)
      tts = await pg.evaluate("() => window.__played.filter(x => x.tts).map(x => x.tts)")
      res = await pg.evaluate(COMPARE)
      ck(f"tap '{w}': its recorded clip from words2, sample for sample, no robot voice",
         len(res) == 1 and res[0].get('key') == w and res[0].get('sprite') == 'words2' and res[0].get('rel', 9) < 0.01 and not tts,
         [(x.get('key'), x.get('sprite'), round(x.get('rel', 9), 4)) for x in res] + tts[:2])
    await pg.screenshot(path=os.path.join(os.environ.get('SHOTS', '/tmp'), f"s333_card_{Wd}.png"))
    r = await pg.evaluate(RANGE, NINE)
    for k in NINE:
      x = r.get(k, {})
      ck(f"{k}: in words2, byte-range piece equals the full decode, not silent",
         not x.get('missing') and x.get('rel', 9) < 1e-3 and x.get('peakDb', -99) > -12 and 0.3 < x.get('dur', 0) < 2.0, x)
    ck("console clean", not errs_of(pg), errs_of(pg)[:3])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
