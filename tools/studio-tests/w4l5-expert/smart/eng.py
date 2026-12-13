"""Copy of docs/fable-w4l5-expert/tools/eng.py for the smart-plan trial (Dec 13): env PLANS points at a plans.json ({name: plan}); DEFS at defs.json.
Run a fixed tower plan in the REAL game engine (built Studio, headless Chrome), stepping the engine's own clock by hand.
Usage: python3 -I eng.py PLAN DIFF HEALTH MODE [RUNS]   MODE: pre (all words between waves, as the Lab reads) | during (words read while the wave runs)
Env: NOBLAST=1 (Mega Forge pays but does not blast), NOHERO=1, WORDGAP=6 (game seconds per word in 'during'), BONUS=1"""
import asyncio, sys, os, json
sys.path.insert(0, '/home/user/rift-runners/tools/studio-tests')
from playwright.async_api import async_playwright
import w3l2_open as W
PLAN, DIFF, HEALTH, MODE = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
RUNS = int(sys.argv[5]) if len(sys.argv) > 5 else 3
plans = json.load(open(os.environ.get('PLANS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plans.json'))))
JS = r"""(cfg) => { const e = window.__eng; const L = e.level; const out = { log: [] }; e.setDifficulty(cfg.diff);
  let seed = cfg.seed; const rnd = () => { seed = (seed + 0x6d2b79f5) >>> 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  L.balance = { ...L.balance, [e.difficulty]: cfg.health };
  e.paused = true;  // the page's own loop stops stepping; this script steps the engine
  // actions in plan order
  const acts = []; cfg.plan.forEach((t, i) => { acts.push({ w: t.buyBeforeWave || 1, i, kind: 'build', t }); (t.upgrades || []).forEach((u) => acts.push({ w: u.buyBeforeWave || t.buyBeforeWave || 1, i, kind: 'up', t, spec: u.spec })); });
  acts.sort((a, b) => a.w - b.w); const built = {}; let ai = 0;
  const DEF = cfg.defs;
  function buy() { let n = 0; while (ai < acts.length && n < 20) { const a = acts[ai]; if (a.w > e.wave + 1) break;
      if (a.kind === 'build') { const c = DEF[a.t.type].cost; if (e.crystals < c) break; let x = a.t.position.u * 1600, y = a.t.position.v * 900; let ck = e.evaluateFreePlacement(x, y, a.t.type);
        for (let r = 1; r <= 14 && !ck.valid; r++) for (let k = 0; k < 16 && !ck.valid; k++) ck = e.evaluateFreePlacement(x + r * 6 * Math.cos(k * Math.PI / 8), y + r * 6 * Math.sin(k * Math.PI / 8), a.t.type);
        if (!ck.valid) { out.log.push('cannot place ' + a.t.type + ' ' + ck.reason); ai++; continue; }
        const pad = { id: 'free-x' + a.i, kind: ck.kind, x: ck.x, y: ck.y, s: ck.kind === 'trail' ? ck.s : 0, def: null }; e.pads.push(pad); const before = e.defenders.length; e.placeDefender(pad, a.t.type);
        if (e.defenders.length === before) { out.log.push('place refused ' + a.t.type); ai++; continue; } built[a.i] = e.defenders[e.defenders.length - 1]; ai++; n++; }
      else { const d = built[a.i]; if (!d) { ai++; continue; } const c = a.spec ? DEF[a.t.type].spec[a.spec].cost : DEF[a.t.type].up[d.level - 1]; if (e.crystals < c) break; const b4 = e.crystals; e.selectedDef = d; e.upgradeSelected(a.spec); e.selectedDef = null; if (e.crystals === b4) out.log.push('upgrade refused ' + a.t.type + ' ' + (a.spec || d.level)); ai++; n++; } } }
  let words = 0, streak = 0, megas = 0, readPay = 0; const lockAt = cfg.lockAt; const vow = L.vowels; let sealPaid = false;
  function readWord() { words++; let pay = rnd() < L.runeRate ? 29 : 21; streak++; let blast = false; if (streak >= 8) { streak = 0; pay += 115; megas++; blast = true; }
    e.crystals += pay; readPay += pay; const newly = []; lockAt.forEach((n, k) => { if (words === n && vow[k]) newly.push({ vowel: vow[k], label: vow[k] }); });
    const all = words >= lockAt[lockAt.length - 1]; e.onWordRead(all, newly); if (blast && !cfg.noBlast) e.triggerMegaBlast(); }
  function hero() { if (cfg.noHero) return; const alive = e.creatures.filter((c) => c.alive).length; if (alive < 3) return; for (const id of ['meteor', 'freeze', 'rally']) e.castHeroPower(id); }
  const dt = 0.05; let t = 0, lastWord = 0, lastBuy = 0, guard = 0; const waves = []; let curWave = 0, waveStart = 0; let result = null; let bonusStarted = false;
  while (guard++ < 400000) { const ph = e.phase;
    if (ph === 'done') { result = result || { win: false }; break; }
    if (ph === 'victory' || ph === 'milestone') { if (!result) result = { win: true, anchor: e.anchor, wave: e.wave, t: Math.round(t) };
      if (cfg.bonus && !bonusStarted && L.bonusSurgeWaves > 0 && !e.bankedBonusDone) { bonusStarted = true; e.phase = 'milestone'; e.victoryReady = false; e.startBonusSurge(); continue; } break; }
    if (e.wave !== curWave) { curWave = e.wave; waves.push({ w: curWave, anchor0: e.anchor, crys: e.crystals, def: e.defenders.map((d) => d.type[0] + d.type[1] + d.level + (d.spec || '')).join(','), leak: JSON.stringify(e.leakedByCreature), n: e.spawnQueue.length + e.creatures.length, hp: e.creatures[0] ? Math.round(e.creatures[0].maxHp) : (e.spawnQueue[0] ? e.spawnQueue[0].type + '*' + e.spawnQueue[0].hpMult.toFixed(3) : ''), t: Math.round(t) }); }
    if (ph === 'build' || ph === 'between') { buy();
      if (e.sealWaiting && e.sealWaiting()) { if (!sealPaid) { sealPaid = true; e.crystals += 126; } e.completeRiftSeal(); }
      if (e.autoWaveTimer > 0) { e.stepSimulation(dt); t += dt; continue; }
      if (cfg.bonusStop && e.bonusActive) { e.callWave(); continue; }   // bonus rounds: no reading, no buying (as Mr. Scott played them)
      readWord(); continue; }
    // wave
    if (cfg.mode === 'during' && t - lastWord >= cfg.wordGap && !(cfg.bonusStop && e.bonusActive)) { lastWord = t; readWord(); }
    if (t - lastBuy >= 0.5) { lastBuy = t; if (!(cfg.bonusStop && e.bonusActive)) buy(); hero(); }
    e.stepSimulation(dt); t += dt; }
  out.result = result; out.final = { phase: e.phase, anchor: e.anchor, wave: e.wave, bonusCleared: e.bonusWavesCleared, words, megas, readPay, crystals: e.crystals, t: Math.round(t), kills: e.killsByWeapon, leaked: e.leakedByCreature, towers: e.defenders.map((d) => d.type + d.level + (d.spec || '')).join(' '), actsLeft: acts.length - ai };
  out.waves = waves.map((w) => [w.w, w.anchor0, w.crys, w.def, w.leak, w.n, w.hp, w.t]); return out; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for run in range(RUNS):
      pg = await W.open_level(b, 1366, 768, world=4, level=5, diff='Normal')
      await pg.wait_for_timeout(800)
      defs = json.load(open(os.environ.get('DEFS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'defs.json'))))
      cfg = dict(diff=DIFF.lower(), plan=plans[PLAN], health=HEALTH, mode=MODE, seed=1000 + run * 77, defs=defs, lockAt=json.loads(os.environ.get("LOCKAT", "[22, 40, 56]")), noBlast=os.environ.get('NOBLAST') == '1', noHero=os.environ.get('NOHERO') == '1',
                 wordGap=float(os.environ.get('WORDGAP', '6')), bonus=os.environ.get('BONUS') == '1', bonusStop=True)
      r = await pg.evaluate(JS, cfg)
      f = r['final']; res = r['result'] or {}
      print(json.dumps(dict(plan=PLAN, h=HEALTH, mode=MODE, run=run, win=res.get('win'), anchorAtWin=res.get('anchor'), waveAtWin=res.get('wave'), end=f['phase'], anchorEnd=f['anchor'], bonus=f['bonusCleared'], words=f['words'], megas=f['megas'],
                            kills=f['kills'], leaked=f['leaked'], towers=f['towers'], actsLeft=f['actsLeft'], log=r['log'][:4], waves=r['waves'] if os.environ.get('V') else None)), flush=True)
      errs = [x for x in pg._errs if 'speech' not in x.lower() and 'workers.dev' not in x and 'Failed to load' not in x]
      if errs: print('ERR', errs[:3])
      await pg.context.close()
    await b.close()
asyncio.run(main())
