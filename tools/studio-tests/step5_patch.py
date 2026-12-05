"""Robot fix plan step 5 (Dec 4): patch a SCRATCH copy of the Studio bot.ts and sim.ts (never the Studio repo).
Every habit sits behind a flag in globalThis.__H (a Set). No flags = today's robot (S-84).
Flags:
  ctr      ideas 21+22: counters from the damage code (stats x the sim's armor and resist math); no Rail/Acid bonus;
           armor, swarm, fast pack and regen answers worked out from stats, softer pick among good counters
  finish   idea 18: finish the newest tower (to level 3) before buying the next
  leftover spend leftovers: plans carry 3 reserve towers; the sim builds the next one early once every built tower is maxed
  slow     idea 19: Frost, Crystal and Gravity go just ahead of (before) the kill zone
  kz       idea 20: kill zone first (first damage towers at the kill zone, kill zone in 90% of plans)
  spec     ideas 23+24: search mutations flip specialties and change targeting
  spots100 idea 31: about 100 placement spots (free placement levels only; harness flag)
  seedtp   idea 33: the search also starts from the 16 test plans (tall and wide)
  style    idea 34: report the best plan without Rails (globalThis.__STYLE)
Usage: python3 -I step5_patch.py /home/claude/tests/scratch/src/balance
"""
import sys
d = sys.argv[1]
bp = d + '/bot.ts'; sp = d + '/sim.ts'
s = open(bp).read()

def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, (s.count(old), old[:80])
    s = s.replace(old, new)

# ---------- helpers ----------
rep("function isMultiTargetGene(g: InternalTowerGene): boolean {",
r"""const __H = (k: string): boolean => Boolean((globalThis as any).__H?.has(k));

// Step 5 data counters: damage type per tower, read the way sim.ts damageCreature reads it.
const S5_DMG_TYPE: Record<string, string> = {
  archer: 'arrow', ember: 'fire', tesla: 'electric', rail: 'rail', spike: 'physical', golem: 'physical',
  frost: 'frost', gravity: 'gravity', acid: 'acid', foam: 'physical',
};
function s5Top(t: DefenderType): any { const L = DEFENDERS[t].levels; return L[L.length - 1] as any; }
function s5Cost(t: DefenderType): number { const d = DEFENDERS[t]; return d.cost + d.up[0] + d.up[1]; }
function s5HitsAir(t: DefenderType): boolean { return canTowerDamageAir(t) || Boolean((DEFENDERS[t].levels[0] as any).hitsAir); }
/** Damage multiplier the sim applies (armor, resist, floor 0.22). 0 when the tower cannot hit the creature. */
function s5Mult(t: DefenderType, c: CreatureType): number {
  const cfg: any = CREATURES[c];
  if (cfg.flying && !s5HitsAir(t)) return 0;
  const dType = S5_DMG_TYPE[t] ?? 'physical';
  const pierce = Boolean((DEFENDERS[t].levels[0] as any).armorPierce) || dType === 'acid';
  const armor = Math.min(0.65, cfg.armor || 0);
  const armorFactor = pierce ? 1 : 1 - armor;
  const res = dType === 'fire' ? cfg.fireResist : dType === 'electric' ? cfg.electricResist : dType === 'arrow' ? cfg.arrowResist
    : dType === 'frost' ? cfg.slowResist : dType === 'gravity' ? cfg.gravityResist : 0;
  const typeFactor = dType === 'acid' ? 1 : 1 - (res || 0);
  return Math.max(0.22, armorFactor * typeFactor);
}
/** Level 3 damage per second per crystal spent, from the stats. Packs count splash, chain and trail areas. */
function s5Power(t: DefenderType, pack: boolean): number {
  const st = s5Top(t);
  let dps = 0;
  if (st.dps) dps = st.dps * (DEFENDERS[t].kind === 'trail' ? 0.5 : 1);
  else if (st.dmg && st.rate) dps = st.dmg * st.rate;
  if (st.burnDps) dps += st.burnDps * 0.5;
  let area = 1;
  if (pack) {
    if (st.chain && st.chain > 1) area = 1 + (st.chain - 1) * 0.35;
    else if (st.splash) area = 1 + Math.min(1.2, st.splash * 0.4);
    else if (st.maxHits) area = 1 + (st.maxHits - 1) * 0.3;
    else if (DEFENDERS[t].kind === 'trail') area = 2;
    else if (st.hold && st.hold > 1) area = 1.5;
  }
  return (dps * area) / s5Cost(t);
}
function s5Shreds(t: DefenderType): boolean { return Boolean(s5Top(t).armorShred); }
function s5Effect(t: DefenderType, creatures: CreatureType[], pack: boolean): number {
  if (creatures.length === 0) return s5Power(t, pack);
  let sum = 0; let wsum = 0;
  for (const c of creatures) {
    const cfg: any = CREATURES[c];
    const w = Math.max(20, cfg.hp);
    const m = s5Mult(t, c);
    let v = m > 0 ? s5Power(t, pack) * m : 0;
    // Armor shred lets every other tower hit at full power: worth the armor share of an average tower.
    if (m > 0 && s5Shreds(t)) v += 0.09 * Math.min(0.65, cfg.armor || 0);
    // Regen stops under fire or acid (sim rule): damage that stops healing counts extra.
    if (m > 0 && (cfg.regen || 0) > 0 && (S5_DMG_TYPE[t] === 'fire' || S5_DMG_TYPE[t] === 'acid' || s5Top(t).burnDps)) v *= 1 + cfg.regen * 8;
    sum += v * w; wsum += w;
  }
  return wsum > 0 ? sum / wsum : 0;
}
function s5IsDamage(t: DefenderType): boolean { const st = s5Top(t); return Boolean(st.dmg || st.dps); }
function s5IsPack(t: DefenderType): boolean { return s5Power(t, true) > s5Power(t, false) * 1.25; }
function s5IsFastAnswer(t: DefenderType): boolean { const st = s5Top(t); return Boolean(st.hold || st.foam || (st.chain && st.chain > 1)); }
function s5StopsRegen(t: DefenderType): boolean { return S5_DMG_TYPE[t] === 'fire' || S5_DMG_TYPE[t] === 'acid'; }
function s5Support(t: DefenderType): boolean { const st = s5Top(t); return Boolean(st.slow) && !st.dmg || t === 'gravity'; }

function isMultiTargetGene(g: InternalTowerGene): boolean {""")

# getTowerEffectiveness -> data when ctr
rep("""  if (creatures.length === 0) return 1;
  let sum = 0;
  let weightSum = 0;
  for (const crType of creatures) {
    const cfg = CREATURES[crType];
    const w = Math.max(20, cfg.hp);
    const resist = getTowerResistAgainst(type, crType);""",
"""  if (__H('ctr')) return s5Effect(type, creatures, preferMulti) * 10;
  if (creatures.length === 0) return 1;
  let sum = 0;
  let weightSum = 0;
  for (const crType of creatures) {
    const cfg = CREATURES[crType];
    const w = Math.max(20, cfg.hp);
    const resist = getTowerResistAgainst(type, crType);""")

# softer pick among good counters
rep("""  if (scored.length === 0) return pick(rng, candidates);
  const topScore = scored[0].score;""",
"""  if (scored.length === 0) return pick(rng, candidates);
  if (__H('ctr')) {
    const top = scored[0].score;
    const soft = __H('soft');
    const good = scored.filter((x) => x.score >= top * (soft ? 0.45 : 0.55));
    const wt = (v: number) => (soft ? v : v * v);
    const tot = good.reduce((a, x) => a + wt(x.score), 0);
    let r = rng() * tot;
    for (const x of good) { r -= wt(x.score); if (r <= 0) return x.type; }
    return good[0].type;
  }
  const topScore = scored[0].score;""")

# ---------- generator: kill zone, slows ahead, finish, reserve ----------
rep("  const useKillbox = rng() < 0.7;", "  const useKillbox = rng() < (__H('kz') ? 0.9 : 0.7);")

rep("""  const addTower = (
    type: DefenderType,
    buyBeforeWave: number,
    forcedSpec?: 'a' | 'b'
  ): InternalTowerGene | null => {
    const spot =
      genes.length < 2 && DEFENDERS[type].kind === 'tower' && rng() < 0.55
        ? pickDiverseRailSpot(false)
        : pickSpot(DEFENDERS[type].kind);""",
"""  const pickSlowSpot = (kind: 'tower' | 'trail'): PlacementSpot | null => {
    // Slows just ahead of the damage: a little before the kill zone on the trail.
    const dmgGenes = genes.filter((g) => !s5Support(g.type));
    const zoneS = dmgGenes.length > 0
      ? dmgGenes.reduce((a, g) => a + g.spot.pathS, 0) / dmgGenes.length
      : anchor1?.pathS ?? 0.5;
    const pool = (kind === 'trail' ? trailSpots : towerSpots).filter(
      (s) => canPlaceAtSpot(s, genes) && (kind !== 'trail' || s.pathS >= TRAIL_MIN_PROGRESS)
    );
    if (pool.length === 0) return null;
    const ahead = pool.filter((s) => s.pathS <= zoneS - 0.02 && s.pathS >= zoneS - 0.2);
    const use = ahead.length > 0 ? ahead : pool;
    const ranked = [...use].sort((a, b) => Math.abs(a.pathS - (zoneS - 0.08)) - Math.abs(b.pathS - (zoneS - 0.08)) || b.coverage - a.coverage);
    return ranked[Math.floor(rng() * Math.min(3, ranked.length))];
  };

  const addTower = (
    type: DefenderType,
    buyBeforeWave: number,
    forcedSpec?: 'a' | 'b'
  ): InternalTowerGene | null => {
    const spot =
      __H('slow') && s5Support(type) && genes.length > 0
        ? pickSlowSpot(DEFENDERS[type].kind)
        : __H('kz') && useKillbox
          ? pickSpot(DEFENDERS[type].kind)
          : genes.length < 2 && DEFENDERS[type].kind === 'tower' && rng() < 0.55
            ? pickDiverseRailSpot(false)
            : pickSpot(DEFENDERS[type].kind);""")

# Armor rules under ctr
rep("""    // 2. Armor answer (heavy armor >= 0.5 needs Rail or Acid)
    if (threat.hasHeavyArmor) {""",
"""    // 2. Armor answer (heavy armor >= 0.5 needs Rail or Acid)
    if (__H('ctr')) {
      // Step 5: an armored creature is answered when some owned damage tower hits it at 60% or more
      // (the sim's own armor and resist math), or something cracks its armor.
      const dmgPool = allAvailable.filter((t) => s5IsDamage(t) && canAddDefenderType(t, genes));
      for (const [list, need] of [[threat.heavyArmorTypes, __H('arm5') ? 0.5 : 0.6], [threat.armoredTypes, __H('arm5') ? 0.5 : 0.6]] as Array<[CreatureType[], number]>) {
        if (list.length === 0) continue;
        const ok = ownedByWave().some((g) => s5Shreds(g.type) && (g.type !== 'gravity' || g.spec === 'a')
          || list.every((c) => s5Mult(g.type, c) >= need && s5IsDamage(g.type)));
        if (!ok) {
          const chosen = pickWeightedCounterType(rng, dmgPool, list, false);
          if (chosen) addTower(chosen, w);
        }
      }
    }
    if (!__H('ctr') && threat.hasHeavyArmor) {""")
rep("""    if (threat.hasArmored) {
      const hasArmorAnswer = ownedByWave().some((g) => isArmorAnswerGene(g));""",
"""    if (!__H('ctr') && threat.hasArmored) {
      const hasArmorAnswer = ownedByWave().some((g) => isArmorAnswerGene(g));""", 2)

# Regen, swarm, fast pack pools from stats under ctr
rep("""        const regenPool = allAvailable.filter(
          (t) => (t === 'ember' || t === 'acid' || t === 'foam') && canAddDefenderType(t, genes)
        );""",
"""        const regenPool = allAvailable.filter(
          (t) => (__H('ctr') ? s5StopsRegen(t) || Boolean(s5Top(t).burnDps) || Boolean(DEFENDERS[t].spec.a.stats && (DEFENDERS[t].spec.a.stats as any).burnDps) : t === 'ember' || t === 'acid' || t === 'foam') && canAddDefenderType(t, genes)
        );""")
rep("""        const multiPool = allAvailable.filter(
          (t) =>
            (t === 'tesla' || t === 'ember' || t === 'spike' || t === 'archer') &&
            canAddDefenderType(t, genes)
        );""",
"""        const multiPool = allAvailable.filter(
          (t) =>
            (__H('ctr') ? s5IsPack(t) && s5IsDamage(t) : t === 'tesla' || t === 'ember' || t === 'spike' || t === 'archer') &&
            canAddDefenderType(t, genes)
        );""")
rep("""        const fastPool = allAvailable.filter(
          (t) =>
            (t === 'foam' || t === 'golem' || t === 'tesla') &&
            canAddDefenderType(t, genes)
        );""",
"""        const fastPool = allAvailable.filter(
          (t) =>
            (__H('ctr') ? s5IsFastAnswer(t) : t === 'foam' || t === 'golem' || t === 'tesla') &&
            canAddDefenderType(t, genes)
        );""")

# finish one tower before the next
rep("""      const wantUpgrade =
        upgradeable.length > 0 &&""",
"""      if (__H('finish')) {
        const newest = [...ownedByWave()].sort((a, b) => (b.buildOrder ?? 0) - (a.buildOrder ?? 0))[0];
        if (newest && (newest.lv2Wave === null || newest.lv3Wave === null) && rng() < 0.8) {
          if (newest.lv2Wave === null) { newest.lv2Wave = w; newest.lv2Order = nextSeq(); }
          else { newest.lv3Wave = w; newest.lv3Order = nextSeq(); }
          normalizeGeneTiming(newest, maxPlanWave);
          continue;
        }
      }
      const wantUpgrade =
        upgradeable.length > 0 &&""")

# reserve towers for leftovers
rep("""  return { genes, saveHeroPowers: rng() < 0.5 };
}

function mutateGenes(""",
"""  if (__H('leftover')) {
    // Reserve towers: built only when every built tower is maxed (the sim pulls them forward).
    const allCreatures = Array.from(new Set(levelThreats.flatMap((t) => t.entries.map((e) => e.type))));
    for (let k = 0; k < 3; k++) {
      const pool = allAvailable.filter((t) => s5IsDamage(t) && canAddDefenderType(t, genes));
      const chosen = pickWeightedCounterType(rng, pool, allCreatures, levelThreats.some((t) => t.hasSwarm));
      if (!chosen) break;
      const before = genes.length;
      const spot = pickSpot(DEFENDERS[chosen].kind);
      const g = addTowerAtSpot(chosen, spot, planHorizon, {
        lv2Wave: planHorizon, lv3Wave: planHorizon, spec: chooseSmartSpec(rng, chosen, levelThreats), specWave: planHorizon,
        interleaveImmediate: true,
      });
      if (g) (g as any).reserve = true;
      if (genes.length === before && genes.length >= maxTowers) break;
    }
  }

  return { genes, saveHeroPowers: rng() < 0.5 };
}

function mutateGenes(""")
# allow reserve beyond maxTowers: bump maxTowers by 3 when leftover
rep("""    archetypeRoll < 0.35 ? 12 : archetypeRoll < 0.78 ? 14 : 16
  );""", """    (archetypeRoll < 0.35 ? 12 : archetypeRoll < 0.78 ? 14 : 16) + (__H('leftover') ? 3 : 0)
  );
  let __capBuild = __H('leftover') ? -3 : 0;""")
rep("""      } else if (genes.length < maxTowers) {
        const frostUseless =""", """      } else if (genes.length < maxTowers + __capBuild) {
        const frostUseless =""")
# mark reserve in plan items so the sim can pull them forward
rep("""    if (preservePlanOrder && g.buildOrder !== undefined) {
      item.order = g.buildOrder;
    }
    return item;""", """    if (preservePlanOrder && g.buildOrder !== undefined) {
      item.order = g.buildOrder;
    }
    if ((g as any).reserve) (item as any).reserve = true;
    return item;""")

# ---------- mutations: specialty and targeting ----------
rep("""  for (let m = 0; m < numMutations; m++) {
    const op = rng();
""", """  for (let m = 0; m < numMutations; m++) {
    if (__H('spec') && rng() < 0.18) {
      const idx = Math.floor(rng() * child.length);
      const g = child[idx];
      if (rng() < 0.5) {
        if (g.spec === null) {
          g.spec = rng() < 0.5 ? 'a' : 'b';
          g.lv2Wave = g.lv2Wave ?? g.buyBeforeWave;
          g.lv3Wave = g.lv3Wave ?? g.lv2Wave;
          g.specWave = Math.min(maxPlanWave, (g.lv3Wave ?? g.buyBeforeWave) + 1);
        } else g.spec = g.spec === 'a' ? 'b' : 'a';
        normalizeGeneTiming(g, maxPlanWave);
      } else {
        const modes: TargetPriority[] = ['first', 'strong', 'last'];
        g.targetMode = modes[(modes.indexOf(g.targetMode) + 1 + Math.floor(rng() * 2)) % 3];
      }
      continue;
    }
    const op = rng();
""")

# ---------- search: seeds from test plans, styles, expose ----------
rep("""  candidates.sort((a, b) => b.evalPlan.score - a.evalPlan.score);
  let elite = candidates.slice(0, topK);""",
"""  if (isMrScott && __H('seedtp')) {
    const tp = (globalThis as any).__TP_PLANS?.(input.levelId, input.difficulty) as TowerPlanItem[][] | undefined;
    for (const plan of tp ?? []) {
      const genes: InternalTowerGene[] = [];
      for (const it of plan) {
        const pos: any = it.position;
        let spot = spots.find((s) => (typeof pos === 'string' ? s.padId === pos : Math.abs(s.u - pos.u) < 1e-6 && Math.abs(s.v - pos.v) < 1e-6));
        if (!spot) {
          const s50 = samplePlacementSpots(input.levelId, 50).find((s) => (typeof pos === 'string' ? s.padId === pos : Math.abs(s.u - pos.u) < 1e-6 && Math.abs(s.v - pos.v) < 1e-6));
          if (!s50) continue;
          spot = { ...s50, id: 'tp-' + s50.id };
          (s50.kind === 'trail' ? trailSpots : towerSpots).push(spot);
        }
        const ups = it.upgrades ?? [];
        const l2 = ups.find((u: any) => u.level === 2) as any; const l3 = ups.find((u: any) => u.level === 3) as any; const sp = ups.find((u: any) => u.spec) as any;
        genes.push({ type: it.type, spot, buyBeforeWave: it.buyBeforeWave ?? 1, lv2Wave: l2 ? l2.buyBeforeWave : null, lv3Wave: l3 ? l3.buyBeforeWave : null,
          spec: sp ? sp.spec : null, specWave: sp ? sp.buyBeforeWave : null, targetMode: it.targetMode ?? 'first',
          buildOrder: (it as any).order, lv2Order: l2?.order, lv3Order: l3?.order, specOrder: sp?.order });
      }
      if (genes.length === 0) continue;
      const entry = evaluateGenes(genes, 'opening', false);
      candidates.push(entry);
    }
  }
  candidates.sort((a, b) => b.evalPlan.score - a.evalPlan.score);
  let elite = candidates.slice(0, topK);""")

rep("""  const goodMulti = evalMultiSeed(good);
  const optimal = bestOptMulti.ep;""",
"""  const goodMulti = evalMultiSeed(good);
  const optimal = bestOptMulti.ep;
  if (__H('style')) {
    const noRail = [...allEvaluated, ...candidates.map((c) => c.evalPlan)].filter((e) => !e.plan.some((p) => p.type === 'rail'))
      .sort((a, b) => b.score - a.score)[0];
    if (noRail && level.defenders.includes('rail')) {
      const m = evalMultiSeed(noRail);
      (globalThis as any).__STYLE = `noRailBest ${Math.round(m.winRate * 100)}/${Math.round(m.avgAnchorPct * 100)}`;
    } else (globalThis as any).__STYLE = '';
  }""")
open(bp, 'w').write(s)

# ---------- sim: pull reserve builds forward when every built tower is maxed ----------
t = open(sp).read()
old = """      if (!best) break;

      if (best.tier === 3 && best.specChoice) {"""
new = """      if (!best) {
        // Step 5 leftover habit: every built tower is maxed, so build the next reserve tower early.
        if (!this.defenders.every((d) => d.spec)) break;
        const idx = this.pendingActions.findIndex(
          (a) => a.kind === 'build' && (this.plan[a.planIndex] as any)?.reserve
        );
        if (idx < 0) break;
        const act = this.pendingActions[idx];
        const item = this.plan[act.planIndex];
        const cfg = DEFENDERS[item.type];
        const lim = DEFENDER_FIELD_LIMITS[item.type];
        if (lim !== undefined && this.defenders.filter((d) => d.type === item.type).length >= lim) { this.pendingActions.splice(idx, 1); continue; }
        if (this.crystals < cfg.cost) break;
        const pad = this.resolvePadForPlan(item);
        this.pendingActions.splice(idx, 1);
        if (!pad) continue;
        const def = this.placeDefender(pad, item.type, act.planIndex, item.targetMode);
        this.defendersByPlan.set(act.planIndex, def);
        spent += cfg.cost;
        // its upgrades stay queued at their wave; leftover spending upgrades it next pass
        continue;
      }

      if (best.tier === 3 && best.specChoice) {"""
assert t.count(old) == 1
t = t.replace(old, new)
open(sp, 'w').write(t)
print('patched', bp, sp)
