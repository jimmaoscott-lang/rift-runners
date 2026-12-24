"""S-420 (Claude, Dec 24): Ion Beam, Sand Wraith and Shadow Twin in the game and the Lab, and the sand rule: only light or true
damage hurts a Sand Wraith, and an Ion Beam hit makes it solid for 3 seconds, when everything can hit it. Apply once after S-416.
The three pictures are stand-ins (Prism Tower, Gale Wraith, Glyph Wisp) until Mr. Scott's are banked.
Usage: python3 s420_patch.py ROOT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'arclance'\n  | 'gammaray';", "  | 'arclance'\n  | 'gammaray'\n  | 'ion';")
rep(R, L, "  | 'gildedbeetle'\n  | 'crystalspider';", "  | 'gildedbeetle'\n  | 'crystalspider'\n  | 'sandwraith'\n  | 'shadowtwin';")
rep(R, L, "  damageType?: 'arrow' | 'fire' | 'electric' | 'frost' | 'gravity' | 'physical' | 'rail' | 'acid' | 'laser' | 'true';\n",
    "  damageType?: 'arrow' | 'fire' | 'electric' | 'frost' | 'gravity' | 'physical' | 'rail' | 'acid' | 'laser' | 'true';\n  // S-420: a hit from this tower makes a creature of sand (phase) solid for this many seconds (the Ion Beam).\n  breaksPhase?: number;\n")
rep(R, L, "  camoEasyVisible?: boolean;\n", "  camoEasyVisible?: boolean;\n  // S-420: made of sand (the Sand Wraith). Only light or true damage hurts it until an Ion Beam makes it solid (phaseStops).\n  phase?: boolean;\n")
s = open(f'{R}/{L}', encoding='utf8').read()
i = s.index("        name: 'Core Ray',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-420: Ion Beam (World 7 Level 4). A beam of light that stays on one creature, ground or air. Each hit in a row on the same
  // creature is stronger (beamRamp, up to 7 steps); a new creature starts cold. A hit makes a Sand Wraith solid for breaksPhase
  // seconds. Light damage, so a creature lasers cannot hurt is never aimed at. Ion Storm is locked on Shifting Sands (lockedSpecs)
  // and opens in World 8. The Balance Lab fights it as behavior 'tesla' with laser damage. Do not change without Claude.
  ion: {
    id: 'ion',
    name: 'Ion Beam',
    shortName: 'Ion',
    desc: 'It locks a beam of light on one beast. The beam gets stronger the longer it stays on that beast. A sand wraith it hits turns solid for a moment. It can hit a jet, too.',
    kind: 'tower',
    cost: 210,
    up: [140, 210],
    behavior: 'tesla',
    damageType: 'laser',
    breaksPhase: 3,
    levels: [
      { dmg: 14.1, range: 10, rate: 1.4, chain: 1, beamRamp: 0.45, hitsAir: true },
      { dmg: 20.3, range: 10, rate: 1.4, chain: 1, beamRamp: 0.45, hitsAir: true },
      { dmg: 28.1, range: 10, rate: 1.4, chain: 1, beamRamp: 0.45, hitsAir: true },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Ion Storm',
        desc: 'The beam jumps on to two more beasts.',
        cost: 280,
        stats: { dmg: 28.1, range: 10.5, rate: 1.4, chain: 3, chainRange: 4.5, beamRamp: 0.45, hitsAir: true },
      },
      b: {
        id: 'b',
        name: 'Ion Spear',
        desc: 'A much stronger beam with a longer reach.',
        cost: 280,
        stats: { dmg: 36.3, range: 11, rate: 1.5, chain: 1, beamRamp: 0.75, hitsAir: true },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'arclance',\n  'gammaray',\n];", "  'arclance',\n  'gammaray',\n  'ion',\n];")
rep(R, L, "  gammaray: 'World 8', // S-400\n", "  gammaray: 'World 8', // S-400\n  ion: 'World 8', // S-420\n")
rep(R, L, "// S-400 (Claude, W7-L3 brief): the Gamma Ray aims first at a creature whose glow", """// S-420 (Claude, W7-L4 brief): the sand rule. A creature made of sand (phase) that is not solid is hurt only by light or true
// damage (Meteor, the Mega Rune Forge). Other towers do not aim at it. The game engine and the Balance Lab both read this.
// Do not change without Claude.
export function phaseStops(c: { phase?: boolean } | undefined, damageType: string | undefined, solid: boolean): boolean {
  return Boolean(c?.phase) && !solid && damageType !== 'laser' && damageType !== 'true';
}

// S-400 (Claude, W7-L3 brief): the Gamma Ray aims first at a creature whose glow""")
p = open(f'{R}/src/balance/planned/plannedCreatures.ts', encoding='utf8').read()
def plan(id_):
    blk = re.search(r'"%s": \{(.*?)\n  \}' % id_, p, re.S).group(1)
    return '\n'.join(f"    {k}: {v}," for k, v in re.findall(r'^    "(\w+)": ([^,\n{]+),?$', blk, re.M) if k not in ('id', 'name', 'first'))
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("  crystalspider: {\n    id: 'crystalspider',"); j = s.index('\n  },\n};', i)
s = s[:j] + f"""
  }},
  // S-420: World 7 Level 4 creatures, the planned numbers (Power Plan, locked Dec 9). The Sand Wraith is sand (phase): only light
  // or true damage hurts it until an Ion Beam makes it solid. The Shadow Twin is hidden outside a ring of light (plain to see on
  // Easy) and splits into two Glyph Wisps. Do not change without Claude.
  sandwraith: {{
    id: 'sandwraith',
    name: 'Sand Wraith',
{plan('sandwraith')}
  }},
  shadowtwin: {{
    id: 'shadowtwin',
    name: 'Shadow Twin',
{plan('shadowtwin')}
    camoEasyVisible: true,
    splitsInto: {{ type: 'glyphwisp', count: 2 }},""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, 'src/components/BattleHUD.tsx', "'arclance', 'gammaray'].includes(snap.selectedDef.type)", "'arclance', 'gammaray', 'ion'].includes(snap.selectedDef.type)")

# ---- the Lab
SIM = 'src/balance/sim.ts'
rep(R, SIM, "  GLOW_RULES,\n", "  GLOW_RULES,\n  phaseStops,\n")
rep(R, SIM, "  private canTarget(cr: CreatureRuntime): boolean {\n", """  /** S-420: the tower whose turn it is, so canTarget can skip a creature of sand that this tower cannot hurt. */
  private aimingDef: DefenderRuntime | null = null;

  private canTarget(cr: CreatureRuntime): boolean {
    if (cr.cfg.phase && this.aimingDef && phaseStops(cr.cfg, this.getDefenderDef(this.aimingDef.type)?.damageType, cr.phaseBrokenUntil > this.simClock)) return false;
""")
rep(R, SIM, """    for (const def of this.defenders) {
      const st = this.getDefenderStats(def);
      this.mergeSplitChildren(allCreatures);""", """    for (const def of this.defenders) {
      this.aimingDef = def;
      const st = this.getDefenderStats(def);
      this.mergeSplitChildren(allCreatures);""")
rep(R, SIM, """    if (
      this.powerPlanRules &&
      cfg.phase &&
      dType !== 'laser' &&
      dType !== 'true' &&
      !(cr.phaseBrokenUntil > this.simClock)
    ) {
      return;
    }""", """    // S-420: only light or true damage hurts a creature of sand until it is solid, as in the game.
    if (phaseStops(cfg, dType, cr.phaseBrokenUntil > this.simClock)) return;""")
rep(R, SIM, "    if (this.powerPlanRules && cfg.phase && ownerCfg?.breaksPhase) {", "    if (cfg.phase && ownerCfg?.breaksPhase) {")
rep(R, SIM, "            for (const cr of hits) {\n              this.damageCreature(cr, p.dmg, { damageType: 'acid' });\n", "            for (const cr of hits) {\n              if (phaseStops(cr.cfg, 'acid', cr.phaseBrokenUntil > this.simClock)) continue; // S-420: no glow on sand\n              this.damageCreature(cr, p.dmg, { damageType: 'acid' });\n")
rep(R, SIM, "                isLaser && def.type !== 'orbital' && def.spec === 'a'", "                isLaser && def.type !== 'orbital' && def.type !== 'ion' && def.spec === 'a'")
rep(R, SIM, "              if (def.type === 'orbital' && (st.chain || 1) > 1) {", "              // S-420: Ion Storm hops the same way.\n              if ((def.type === 'orbital' || def.type === 'ion') && (st.chain || 1) > 1) {")
B = 'src/balance/bot.ts'
rep(R, B, "  if (activePowerPlanCtx && cfg.phase && dType !== 'laser' && dType !== 'true') return 0;", "  if (cfg.phase && dType !== 'laser' && dType !== 'true') return 0; // S-420: on built levels too")
rep(R, B, "    if (m > 0 && activePowerPlanCtx && cfg.phase && (getDef(t) as any)?.breaksPhase) v *= 2;", "    if (m > 0 && cfg.phase && (getDef(t) as any)?.breaksPhase) v *= 2;")
T = 'src/balance/testPlans.ts'
rep(R, T, "  gammaray: 'b',\n", "  gammaray: 'b',\n  ion: 'b',\n")
rep(R, T, "  crystalspider: ['rocket', 'mortar', 'gammaray'],\n", "  crystalspider: ['rocket', 'mortar', 'gammaray'],\n  // S-420: the Wraith's card says light and the ion beam; the Twin's says a ring of light.\n  sandwraith: ['ion', 'laser', 'prism'],\n  shadowtwin: ['lens', 'radar', 'ion'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'arclance' && t !== 'gammaray'\n", "t !== 'arclance' && t !== 'gammaray' && t !== 'ion'\n")

# ---- cards
rep(R, 'src/data/intel.ts', "  // S-400 (Claude, W7-L3 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-420 (Claude, W7-L4 brief). New Spanish lines for the Spanish teacher review.
  sandwraith: {
    id: 'sandwraith',
    does: 'A fast wraith made of sand. Shots and blasts go right past it.',
    beats: 'Light can hurt it. The ion beam makes it solid for a moment, and then each cannon can hit it.',
    esDoes: 'Un espectro rápido hecho de arena. Los disparos y las explosiones lo atraviesan sin hacerle daño.',
    esBeats: 'La luz sí le hace daño. El rayo de iones lo vuelve sólido por un momento, y entonces todos los cañones le dan.',
  },
  shadowtwin: {
    id: 'shadowtwin',
    does: 'A fast shadow that is hidden in the darkness. You can not hit it until it is inside a ring of light.',
    beats: 'When it breaks, it splits into two wisps.',
    esDoes: 'Una sombra rápida escondida en la oscuridad. No puedes darle hasta que esté dentro de un anillo de luz.',
    esBeats: 'Cuando se rompe, se divide en dos fuegos fatuos.',
  },
  // S-400 (Claude, W7-L3 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-400 (Claude). New lines for the Spanish teacher review.\n  gammaray: {", """  // S-420 (Claude). New lines for the Spanish teacher review.
  ion: {
    nameEs: 'Rayo de Iones',
    descEs: 'Fija un rayo de luz en una sola bestia. El rayo se hace más fuerte mientras más tiempo sigue en esa bestia. Un espectro de arena que toca se vuelve sólido por un momento. También les da a las bestias que vuelan.',
    spec: {
      a: {
        nameEs: 'Tormenta de Iones',
        descEs: 'El rayo salta a dos bestias más.',
      },
      b: {
        nameEs: 'Lanza de Iones',
        descEs: 'Un rayo mucho más fuerte y con más alcance.',
      },
    },
  },
  // S-400 (Claude). New lines for the Spanish teacher review.
  gammaray: {""")

# ---- the game
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  GLOW_RULES,\n", "  GLOW_RULES,\n  phaseStops,\n")
rep(R, E, "  /** S-400 Gamma Ray: seconds of glow left, its harm a second, and the tower that made it. */\n", "  /** S-420: seconds a creature of sand stays solid after an Ion Beam hit (0 or none = sand). solidVis is the look, 0 to 1. */\n  solidT?: number;\n  solidVis?: number;\n  /** S-400 Gamma Ray: seconds of glow left, its harm a second, and the tower that made it. */\n")
rep(R, E, "  skyBeamIds?: string[];\n", "  skyBeamIds?: string[];\n  /** S-420 Ion Beam: the creatures the beam is on now, in hop order. */\n  ionBeamIds?: string[];\n")
rep(R, E, "  private canTarget(cr: CreatureRuntime): boolean {\n", """  // S-420: the tower whose turn it is, or null outside the tower loop. A tower that cannot hurt a creature of sand skips it.
  private aimingDef: DefenderRuntime | null = null;

  private canTarget(cr: CreatureRuntime): boolean {
    if (this.aimingDef && phaseStops(CREATURES[cr.type], DEFENDERS[this.aimingDef.type]?.damageType, (cr.solidT || 0) > 0)) return false;
""")
rep(R, E, """    this.lensRings = this.getLensRings();
    for (const def of this.defenders) {
      def.pulsePhase += dt * 3;""", """    this.lensRings = this.getLensRings();
    for (const def of this.defenders) {
      this.aimingDef = def;
      def.pulsePhase += dt * 3;""")
# the end of the tower loop: found by its closing brace at four spaces
s = open(f'{R}/{E}', encoding='utf8').read(); i = s.index("      this.aimingDef = def;\n"); j = s.index("\n    }\n", i)
assert not re.search(r'^ {6,12}return;', s[i:j], re.M), 'a return inside the tower loop'
tail = s[j + 7:j + 7 + 200]
s = s[:j] + "\n    }\n    this.aimingDef = null; // S-420\n" + s[j + 7:]
open(f'{R}/{E}', 'w', encoding='utf8').write(s)
rep(R, E, "      (dType === 'rail' && railCannotHurt(cfg))\n    ) {", "      (dType === 'rail' && railCannotHurt(cfg)) ||\n      phaseStops(cfg, dType, (cr.solidT || 0) > 0) // S-420: sand\n    ) {")
rep(R, E, "    let typeResist = 0;\n    let resistLabel = '';\n", """    // S-420: an Ion Beam hit makes a creature of sand solid for a few seconds. The Balance Lab does the same.
    const breaksPhase = cfg.phase && opts?.sourceDef ? DEFENDERS[opts.sourceDef.type]?.breaksPhase : undefined;
    if (breaksPhase) {
      if (!((cr.solidT || 0) > 0)) this.spawnFloatingText(cr.x, cr.y - 74, 'SOLID!', '#ddd6fe', 0.95);
      cr.solidT = Math.max(cr.solidT || 0, breaksPhase);
    }

    let typeResist = 0;
    let resistLabel = '';
""")
rep(R, E, "      // S-386: the broken rune shell grows back.", """      // S-420: a solid creature of sand turns back to sand. The look follows in about 0.3 s, so nothing blinks.
      if (CREATURES[cr.type].phase) {
        if ((cr.solidT || 0) > 0) cr.solidT = Math.max(0, (cr.solidT || 0) - dt);
        cr.solidVis = Math.max(0, Math.min(1, (cr.solidVis || 0) + ((cr.solidT || 0) > 0 ? dt / 0.3 : -dt / 0.3)));
      }
      // S-386: the broken rune shell grows back.""")
rep(R, E, "              this.damageCreature(cr, st.dmg || 16, { damageType: 'acid', source: def.type, sourceDef: def });\n", "              this.damageCreature(cr, st.dmg || 16, { damageType: 'acid', source: def.type, sourceDef: def });\n              if (phaseStops(CREATURES[cr.type], 'acid', (cr.solidT || 0) > 0)) continue; // S-420: no glow on sand\n")
rep(R, E, "      } else if (def.type === 'gammaray') {\n", """      } else if (def.type === 'ion') {
        // S-420 Ion Beam: it holds one creature, ground or air; each hit in a row on the same creature adds beamRamp (up to 7
        // steps); a new creature starts cold. Ion Storm hops to the closest creature within chainRange, up to chain creatures,
        // each hop 86% of the one before. Light damage; it makes a Sand Wraith solid (damageCreature). The beam is drawn every
        // frame in drawIonBeams. The Balance Lab fights the same way (sim.ts). Change no number here without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 10) * this.RANGE_UNIT_PX;
          const canHit = (cr: CreatureRuntime) => cr.alive && this.canTarget(cr) && !laserCannotHurt(CREATURES[cr.type]);
          const inRange = (cr: CreatureRuntime) => canHit(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx;
          const held = def.beamTargetId ? this.creatures.find((cr) => cr.id === def.beamTargetId && inRange(cr)) : undefined;
          const target = held || this.sortTargetsByPriority(this.creatures.filter(inRange), def.targetMode)[0] || null;
          if (!target) {
            def.beamTargetId = null;
            def.beamStacks = 0;
            def.ionBeamIds = [];
          } else {
            def.beamStacks = def.beamTargetId === target.id ? Math.min(7, (def.beamStacks || 0) + 1) : 0;
            def.beamTargetId = target.id;
            def.cd = 1 / (st.rate || 1.4);
            def.recoil = 0.12;
            def.facingLeft = target.x < def.pad.x;
            const hitDmg = Math.round((st.dmg || 14.1) * (1 + (def.beamStacks || 0) * (st.beamRamp || 0.45)));
            const struck: CreatureRuntime[] = [target];
            const hopPx = (st.chainRange || 4.5) * this.RANGE_UNIT_PX;
            while (struck.length < Math.max(1, st.chain || 1)) {
              const prev = struck[struck.length - 1];
              let next: CreatureRuntime | null = null;
              let best = hopPx;
              for (const cand of this.creatures) {
                if (struck.includes(cand) || !canHit(cand)) continue;
                const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);
                if (d <= best) {
                  best = d;
                  next = cand;
                }
              }
              if (!next) break;
              struck.push(next);
            }
            def.ionBeamIds = struck.map((cr) => cr.id);
            struck.forEach((cr, hop) => {
              this.damageCreature(cr, Math.round(hitDmg * Math.max(0.55, Math.pow(0.86, hop))), { damageType: 'laser', source: def.type, sourceDef: def });
            });
            sound.sfx('zap', 35);
          }
        }
      } else if (def.type === 'gammaray') {
""")
rep(R, E, "    this.drawSkyBeams(ctx);\n", "    this.drawSkyBeams(ctx);\n    this.drawIonBeams(ctx);\n")
rep(R, E, "  private drawSkyBeams(ctx: CanvasRenderingContext2D) {\n", """  // S-420 look: AI Studio may restyle. The Ion Beam's steady violet-white beam from its rings to the creature it is on, drawn
  // every frame so it follows the creature. It gets a little wider as it gets stronger. It never blinks and has no flash.
  private drawIonBeams(ctx: CanvasRenderingContext2D) {
    for (const def of this.defenders) {
      if (def.type !== 'ion' || !def.ionBeamIds?.length || (def.frozenTimer || 0) > 0 || (def.jamTimer || 0) > 0) continue;
      const reach = ((this.getDefenderStats(def).range || 10) + 0.6) * this.RANGE_UNIT_PX;
      let px = def.pad.x + (def.facingLeft ? -26 : 26);
      let py = def.pad.y - 84;
      const width = (def.spec === 'b' ? 3.4 : 2.4) + (def.beamStacks || 0) * 0.35;
      for (let hop = 0; hop < def.ionBeamIds.length; hop++) {
        const cr = this.creatures.find((c) => c.id === def.ionBeamIds![hop] && c.alive);
        if (!cr || (hop === 0 && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) > reach)) break;
        const vis = this.getCreatureVisualOffset(cr);
        const tx = cr.x + vis.ox;
        const ty = cr.y + vis.oy - (this.isFlying(cr) ? 34 : 24);
        const w = Math.max(1.8, width * Math.pow(0.8, hop));
        ctx.save();
        ctx.lineCap = 'round';
        for (const [color, k, alpha] of [['#7c3aed', 2.8, 0.2], ['#a78bfa', 1.5, 0.55], ['#faf5ff', 0.6, 0.95]] as const) {
          ctx.globalAlpha = alpha;
          ctx.strokeStyle = color;
          ctx.lineWidth = w * k;
          ctx.beginPath();
          ctx.moveTo(px, py);
          ctx.lineTo(tx, ty);
          ctx.stroke();
        }
        ctx.restore();
        px = tx;
        py = ty;
      }
    }
  }

  private drawSkyBeams(ctx: CanvasRenderingContext2D) {
""")
# hidden twins fade in and out like the wisps; sand is part see-through until it is solid
rep(R, E, "      if (cr.type === 'cloudray' || cr.type === 'glyphwisp') {\n        const canSee", "      if (cr.type === 'cloudray' || cr.type === 'glyphwisp' || cr.type === 'shadowtwin') {\n        const canSee")
rep(R, E, """    if (cr.type === 'cloudray' || cr.type === 'glyphwisp') {
      if (!(CREATURES[cr.type].camoEasyVisible""", """    if (CREATURES[cr.type].phase) {
      // S-420 look: AI Studio may restyle. Sand is a little see-through; a solid wraith is plain.
      ctx.globalAlpha = 0.66 + 0.34 * (cr.solidVis || 0);
    } else if (cr.type === 'cloudray' || cr.type === 'glyphwisp' || cr.type === 'shadowtwin') {
      if (!(CREATURES[cr.type].camoEasyVisible""")
rep(R, E, "        : cr.type === 'crystalspider'\n        ? 28\n", "        : cr.type === 'crystalspider'\n        ? 28\n        : cr.type === 'sandwraith' || cr.type === 'shadowtwin'\n        ? 24\n")
G = "      : cr.type === 'gildedbeetle'\n      ? calmLocomotion\n        ? 0\n        : "
rep(R, E, G + "2.4 - ", """      : cr.type === 'sandwraith'
      ? calmLocomotion
        ? 0
        : -3 + Math.sin(cr.animPhase * 0.6) * 2.6
      : cr.type === 'shadowtwin'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 1.2)) * 3
""" + G + "2.4 - ")
rep(R, E, G + "Math.sin(cr.animPhase * 0.46)", """      : cr.type === 'sandwraith' || cr.type === 'shadowtwin'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.6) * 0.035
""" + G + "Math.sin(cr.animPhase * 0.46)")
rep(R, E, "        : cr.type === 'crystalspider'\n        ? 72\n", "        : cr.type === 'crystalspider'\n        ? 72\n        : cr.type === 'sandwraith'\n        ? 88\n        : cr.type === 'shadowtwin'\n        ? 80\n")
rep(R, E, "this.buildSel === 'arclance' || this.buildSel === 'gammaray'\n", "this.buildSel === 'arclance' || this.buildSel === 'gammaray' || this.buildSel === 'ion'\n")
rep(R, E, "def.type === 'arclance' || def.type === 'gammaray'\n        ? 104", "def.type === 'arclance' || def.type === 'gammaray' || def.type === 'ion'\n        ? 104")
rep(R, E, "def.type === 'arclance' || def.type === 'gammaray' || def.type === 'foam'", "def.type === 'arclance' || def.type === 'gammaray' || def.type === 'ion' || def.type === 'foam'")
SP = 'src/game/sprites.ts'
t = open(f'{R}/{SP}', encoding='utf8').read()
rep(R, SP, "  | 'gammaray'\n", "  | 'gammaray'\n  | 'ion'\n  | 'sandwraith'\n  | 'shadowtwin'\n")
g = re.search(r"^  crystalspider: '.*\n", t, re.M).group(0)
pic = lambda k: re.search(r"^  %s: '([^']+)'" % k, t, re.M).group(1)
rep(R, SP, g, g + f"  // S-420 stand-ins until Mr. Scott's three pictures are in: point each one at its own file then.\n  ion: '{pic('prism')}', // S-420 stand-in for sprite_ion_beam_\n  sandwraith: '{pic('galewraith')}', // S-420 stand-in for sprite_sand_wraith_\n  shadowtwin: '{pic('glyphwisp')}', // S-420 stand-in for sprite_shadow_twin_\n")
print('S-420 applied')
