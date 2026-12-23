"""S-400 (Claude, Dec 23): Gamma Ray (the glow), Gilded Beetle and Crystal Spider in the game and the Lab, and the Chrono Tower's
harm reads the level's trapPower. Apply once to a scratch Studio copy after S-395 and S-396. Mr. Scott's three pictures are
already in the Studio (ea4c66b). Usage: python3 s400_patch.py ROOT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'chrono'\n  | 'arclance';", "  | 'chrono'\n  | 'arclance'\n  | 'gammaray';")
rep(R, L, "  | 'runegolem'\n  | 'glyphwisp';", "  | 'runegolem'\n  | 'glyphwisp'\n  | 'gildedbeetle'\n  | 'crystalspider';")
rep(R, L, "  burnDps?: number;\n  // S-205: Net Boat.", "  burnDps?: number;\n  // S-400: Gamma Ray. A creature it hits glows: it loses glowDps health a second for glowSec seconds, wherever it walks.\n  glowDps?: number;\n  glowSec?: number;\n  // S-205: Net Boat.")
s = open(f'{R}/{L}', encoding='utf8').read()
i = s.index("        name: 'Breaker Lance',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-400: Gamma Ray (World 7 Level 3), in the place of the planned Nanite Hive (Mr. Scott, Dec 12 and 23). One straight
  // ray at one creature, ground or air. The hit and the glow both pass armor in full; the ray strips no armor. The glow
  // hurts the creature for glowSec seconds wherever it walks. A second ray does not stack: the strongest glow and the
  // longest time count. The ray aims first at a creature that is not glowing. Gamma Burst is locked on Gilded Crypt
  // (lockedSpecs) and opens in World 8. The Balance Lab fights it as behavior 'acid' with a glow. Do not change without Claude.
  gammaray: {
    id: 'gammaray',
    name: 'Gamma Ray',
    shortName: 'Gamma',
    desc: 'It shoots a ray that no coat can stop. A beast it hits keeps glowing, and the glow keeps hurting the beast while it runs on. A second ray will not make the glow stronger. It can hit a jet, too.',
    kind: 'tower',
    cost: 180,
    up: [120, 180],
    behavior: 'acid',
    damageType: 'acid',
    levels: [
      { dmg: 16, range: 8.0, rate: 1.0, glowDps: 14, glowSec: 5, hitsAir: true },
      { dmg: 23, range: 8.0, rate: 1.0, glowDps: 20, glowSec: 5, hitsAir: true },
      { dmg: 32, range: 8.0, rate: 1.0, glowDps: 28, glowSec: 5, hitsAir: true },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Gamma Burst',
        desc: 'The ray bursts. Each beast near the hit starts glowing, too.',
        cost: 250,
        stats: { dmg: 32, range: 8.5, rate: 1.0, splash: 2.5, glowDps: 28, glowSec: 5, hitsAir: true },
      },
      b: {
        id: 'b',
        name: 'Core Ray',
        desc: 'A much stronger ray. The glow lasts longer.',
        cost: 250,
        stats: { dmg: 52, range: 8.5, rate: 1.0, glowDps: 42, glowSec: 6, hitsAir: true },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'chrono',\n  'arclance',\n];", "  'chrono',\n  'arclance',\n  'gammaray',\n];")
rep(R, L, "  arclance: 'World 8', // S-386\n", "  arclance: 'World 8', // S-386\n  gammaray: 'World 8', // S-400\n")
rep(R, L, """// S-386 (Claude, W7-L2 brief; Mr. Scott, Dec 22: only a zap breaks it): the rune shell""", """// S-400 (Claude, W7-L3 brief): the Gamma Ray aims first at a creature whose glow has this many seconds or less left. The game
// engine and the Balance Lab both read this. Do not change without Claude.
export const GLOW_RULES = { aimAgainSeconds: 0.5 } as const;

// S-386 (Claude, W7-L2 brief; Mr. Scott, Dec 22: only a zap breaks it): the rune shell""")
rep(R, L, "  // S-284: road trap power on this level. Multiplies the damage over time of a road trap (Spike Pit, Poison Fog, Shock\n  // Trap) on this level only.",
    "  // S-284: road trap power on this level. Multiplies the damage over time of a road trap (Spike Pit, Poison Fog, Shock\n  // Trap) on this level only. S-400: a 'chrono' row does the same to the Chrono Tower's harm; its slow never changes.")
p = open(f'{R}/src/balance/planned/plannedCreatures.ts', encoding='utf8').read()
def plan(id_):
    blk = re.search(r'"%s": \{(.*?)\n  \}' % id_, p, re.S).group(1)
    return '\n'.join(f"    {k}: {v}," for k, v in re.findall(r'^    "(\w+)": ([^,\n{]+),?$', blk, re.M) if k not in ('id', 'name', 'first'))
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("  glyphwisp: {\n    id: 'glyphwisp',"); j = s.index('\n  },\n};', i)
s = s[:j] + f"""
  }},
  // S-400: World 7 Level 3 creatures, the planned numbers (Power Plan, locked Dec 9). The Gilded Beetle's coat of gold is
  // plain armor, the most the game allows. The Crystal Spider is glass: light does nothing to it, and it splits into three
  // Tomb Swarm. Do not change without Claude.
  gildedbeetle: {{
    id: 'gildedbeetle',
    name: 'Gilded Beetle',
{plan('gildedbeetle')}
  }},
  crystalspider: {{
    id: 'crystalspider',
    name: 'Crystal Spider',
{plan('crystalspider')}
    splitsInto: {{ type: 'tombswarm', count: 3 }},""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)

rep(R, 'src/components/BattleHUD.tsx', "'orbital', 'arclance'].includes(snap.selectedDef.type)", "'orbital', 'arclance', 'gammaray'].includes(snap.selectedDef.type)")

# ---- the Lab
SIM = 'src/balance/sim.ts'
rep(R, SIM, "  RUNE_RULES,\n", "  RUNE_RULES,\n  GLOW_RULES,\n")
rep(R, SIM, "  burnTimer: number;\n  foamTimer: number;", "  burnTimer: number;\n  /** S-400 Gamma Ray: seconds of glow left, and its harm a second. */\n  glowT?: number;\n  glowDps?: number;\n  glowOwner?: string;\n  foamTimer: number;")
rep(R, SIM, "  burnDps?: number;\n  // S-235: a Cryo", "  burnDps?: number;\n  glowDps?: number;\n  glowSec?: number;\n  // S-235: a Cryo")
rep(R, SIM, """                cr.alive &&
                this.canTarget(cr) &&
                !this.isCreatureFlying(cr) &&
                within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
            ),
            def.targetMode
          );
          const target = inRange[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 1.2);""", """                cr.alive &&
                this.canTarget(cr) &&
                (Boolean(st.glowDps) || !this.isCreatureFlying(cr)) &&
                within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
            ),
            def.targetMode
          );
          // S-400: the Gamma Ray hits ground and air, and aims first at a creature that is not glowing.
          const target =
            (st.glowDps ? inRange.find((c) => (c.glowT || 0) <= GLOW_RULES.aimAgainSeconds) : undefined) || inRange[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 1.2);""")
rep(R, SIM, """              progress: 0,
              duration: Math.max(
                0.28,
                Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)
              ),
              dmg: st.dmg || 6,
              splashRadius: st.splash ? st.splash * RANGE_UNIT_PX : undefined,
              armorShred: st.armorShred || 2.5,
            });""", """              progress: 0,
              duration: st.glowDps
                ? 0.01 // S-400: a ray lands at once
                : Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              dmg: st.dmg || 6,
              splashRadius: st.splash ? st.splash * RANGE_UNIT_PX : undefined,
              armorShred: st.glowDps ? 0 : st.armorShred || 2.5,
              ...(st.glowDps ? { glowDps: st.glowDps, glowSec: st.glowSec || 5, owner: def } : {}),
            });""")
rep(R, SIM, """          const shredSec = p.armorShred || 2.5;
          if (p.splashRadius) {
            for (const cr of this.creatures) {
              if (!cr.alive || this.isCreatureFlying(cr)) continue;""", """          const shredSec = p.glowDps ? 0 : p.armorShred || 2.5;
          if (p.glowDps) {
            // S-400: the ray's hit, then the glow. One glow at a time: the strongest harm and the longest time count.
            const hits = p.splashRadius
              ? this.creatures.filter((cr) => cr.alive && within(cr.x - p.tx, cr.y - p.ty, p.splashRadius!))
              : p.target.alive
              ? [p.target]
              : [];
            for (const cr of hits) {
              this.damageCreature(cr, p.dmg, { damageType: 'acid' });
              if (!cr.alive) continue;
              cr.glowDps = Math.max((cr.glowT || 0) > 0 ? cr.glowDps || 0 : 0, p.glowDps);
              cr.glowT = Math.max(cr.glowT || 0, p.glowSec || 5);
              cr.glowOwner = p.owner?.type;
            }
          } else if (p.splashRadius) {
            for (const cr of this.creatures) {
              if (!cr.alive || this.isCreatureFlying(cr)) continue;""")
rep(R, SIM, """      if (cr.burnTimer > 0) {
        cr.burnTimer = Math.max(0, cr.burnTimer - dt);
      }
""", """      if (cr.burnTimer > 0) {
        cr.burnTimer = Math.max(0, cr.burnTimer - dt);
      }
      // S-400: the Gamma Ray's glow goes on hurting a creature wherever it walks. No armor stops it.
      if ((cr.glowT || 0) > 0) {
        cr.glowT = Math.max(0, (cr.glowT || 0) - dt);
        this.damageCreature(cr, (cr.glowDps || 0) * dt, { damageType: 'true', isDot: true, source: cr.glowOwner });
        if (!cr.alive) continue;
      }
""")
rep(R, SIM, "              this.damageCreature(cr, st.dps * rateBoost * dt, {\n                damageType: 'frost',", "              // S-400: a level may weaken the Chrono Tower's harm (trapPower.chrono). Its slow stays.\n              const harm = def.type === 'chrono' ? trapPowerFor(this.level, 'chrono') : 1;\n              this.damageCreature(cr, st.dps * harm * rateBoost * dt, {\n                damageType: 'frost',")
rep(R, 'src/balance/bot.ts', "  if (st.burnDps) dps += st.burnDps * 0.5;\n", "  if (st.burnDps) dps += st.burnDps * 0.5;\n  // S-400: the Gamma Ray's glow, worth more against a pack (it marks one creature after another).\n  if (st.glowDps) dps += st.glowDps * (st.glowSec || 5) * (st.rate || 1) * (pack ? 0.4 : 0.3);\n")
T = 'src/balance/testPlans.ts'
rep(R, T, "  arclance: 'b',\n", "  arclance: 'b',\n  gammaray: 'b',\n")
rep(R, T, "  glyphwisp: ['lens', 'radar', 'tesla'],\n", "  glyphwisp: ['lens', 'radar', 'tesla'],\n  // S-400: the Beetle's card says the ray goes past its coat; the Spider's says light does nothing and it splits.\n  gildedbeetle: ['gammaray', 'acid', 'fog'],\n  crystalspider: ['rocket', 'mortar', 'gammaray'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'chrono' && t !== 'arclance'\n", "t !== 'chrono' && t !== 'arclance' && t !== 'gammaray'\n")

# ---- cards
rep(R, 'src/data/intel.ts', "  // S-386 (Claude, W7-L2 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-400 (Claude, W7-L3 brief). New Spanish lines for the Spanish teacher review.
  gildedbeetle: {
    id: 'gildedbeetle',
    does: 'A big, slow beetle in a thick coat of gold. The coat stops most of each hit.',
    beats: 'The ray goes right past the coat.',
    esDoes: 'Un escarabajo grande y lento con una gruesa capa de oro. La capa detiene casi todo cada golpe.',
    esBeats: 'El rayo gamma atraviesa la capa.',
  },
  crystalspider: {
    id: 'crystalspider',
    does: 'A fast spider made of glass. A beam of light bounces off it and does no harm.',
    beats: 'When it breaks, it splits into three little beasts.',
    esDoes: 'Una araña rápida hecha de cristal. Los rayos de luz rebotan en ella y no le hacen daño.',
    esBeats: 'Cuando se rompe, se divide en tres bestias pequeñas.',
  },
  // S-386 (Claude, W7-L2 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-386 (Claude). New lines for the Spanish teacher review.\n  arclance: {", """  // S-400 (Claude). New lines for the Spanish teacher review.
  gammaray: {
    nameEs: 'Rayo Gamma',
    descEs: 'Dispara un rayo que ninguna capa puede detener. La bestia que toca se queda brillando, y el brillo le sigue haciendo daño mientras corre. Un segundo rayo no hace más fuerte el brillo. También les da a las bestias que vuelan.',
    spec: {
      a: {
        nameEs: 'Explosión Gamma',
        descEs: 'El rayo estalla. Cada bestia cerca del golpe también empieza a brillar.',
      },
      b: {
        nameEs: 'Rayo Central',
        descEs: 'Un rayo mucho más fuerte. El brillo dura más.',
      },
    },
  },
  // S-386 (Claude). New lines for the Spanish teacher review.
  arclance: {""")

# ---- the game
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  RUNE_RULES,\n", "  RUNE_RULES,\n  GLOW_RULES,\n")
rep(R, E, "  /** S-386: seconds the Rune Golem's shell stays broken (0 or none = the shell is up). */\n", "  /** S-400 Gamma Ray: seconds of glow left, its harm a second, and the tower that made it. */\n  glowT?: number;\n  glowDps?: number;\n  glowSource?: DefenderRuntime | null;\n  /** S-386: seconds the Rune Golem's shell stays broken (0 or none = the shell is up). */\n")
rep(R, E, """      // S-236: a cooled Magma Slug cannot heal.
      if ((cr.cooledTimer || 0) > 0) {""", """      // S-400: the Gamma Ray's glow goes on hurting a creature wherever it walks. No armor stops it. The Lab does the same.
      if ((cr.glowT || 0) > 0) {
        cr.glowT = Math.max(0, (cr.glowT || 0) - dt);
        this.damageCreature(cr, (cr.glowDps || 0) * dt, { damageType: 'true', isDot: true, source: 'gammaray', sourceDef: cr.glowSource || undefined });
        if (!cr.alive) continue;
      }
      // S-236: a cooled Magma Slug cannot heal.
      if ((cr.cooledTimer || 0) > 0) {""")
rep(R, E, "      } else if (def.type === 'arclance') {\n", """      } else if (def.type === 'gammaray') {
        // S-400 Gamma Ray: one ray at one creature, ground or air, aimed first at one that is not glowing. The hit passes armor
        // and strips none. Then the creature glows (glowDps for glowSec seconds). One glow at a time: the strongest harm and
        // the longest time count. Gamma Burst does the same to every creature near the hit. The Balance Lab fights the same
        // way (behavior 'acid' with glowDps). Change no number here without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 8) * this.RANGE_UNIT_PX;
          const inRange = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode
          );
          const target = inRange.find((c) => (c.glowT || 0) <= GLOW_RULES.aimAgainSeconds) || inRange[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 1);
            def.recoil = 0.4;
            def.facingLeft = target.x < def.pad.x;
            const aimY = (c: CreatureRuntime) => c.y - (this.isFlying(c) ? 34 : 24);
            const splashPx = st.splash ? st.splash * this.RANGE_UNIT_PX : 0;
            const hits = splashPx
              ? this.creatures.filter((c) => c.alive && Math.hypot(c.x - target.x, c.y - (target.y - 16)) <= splashPx)
              : [target];

            // S-400 look: AI Studio may restyle. A thin yellow-green ray from the lamp to the creature; no screen flash.
            this.lightningArcs.push({
              points: [
                { x: def.pad.x + (def.facingLeft ? -30 : 30), y: def.pad.y - 82 },
                { x: target.x, y: aimY(target) },
              ],
              color: '#bef264',
              coreColor: '#f7fee7',
              width: def.spec === 'b' ? 3 : 1.8 + def.level * 0.25,
              age: 0,
              life: 0.3,
              style: 'gammaray',
            });
            if (splashPx) {
              this.rings.push({ x: target.x, y: target.y - 16, r0: splashPx * 0.45, r1: splashPx, color: '#bef264', lineWidth: 2.4, age: 0, life: 0.45, fillAlpha: 0.12, still: this.isCalmMotion() });
            }
            for (const cr of hits) {
              this.damageCreature(cr, st.dmg || 16, { damageType: 'acid', source: def.type, sourceDef: def });
              if (!cr.alive) continue;
              const stronger = !((cr.glowT || 0) > 0) || (st.glowDps || 0) >= (cr.glowDps || 0);
              if (stronger) {
                cr.glowDps = st.glowDps || 14;
                cr.glowSource = def;
              }
              cr.glowT = Math.max(cr.glowT || 0, st.glowSec || 5);
            }
            sound.sfx('zap', 90);
          }
        }
      } else if (def.type === 'arclance') {
""")
rep(R, E, "'laser' | 'gravity_tug' | 'hornet_jam' | 'arclance';", "'laser' | 'gravity_tug' | 'hornet_jam' | 'arclance' | 'gammaray';")
rep(R, E, "      if (arc.style === 'arclance') {\n", "      if (arc.style === 'arclance' || arc.style === 'gammaray') {\n")
rep(R, E, "        // Soft blue outer edge\n        ctx.globalAlpha = alpha * 0.24;\n        ctx.strokeStyle = '#38bdf8';", "        // Soft blue outer edge (yellow-green for the Gamma Ray, S-400)\n        ctx.globalAlpha = alpha * 0.24;\n        ctx.strokeStyle = arc.style === 'gammaray' ? '#84cc16' : '#38bdf8';")
# Chrono harm
s = open(f'{R}/{E}', encoding='utf8').read(); i = s.index("      } else if (def.type === 'chrono') {"); a = "              this.damageCreature(cr, st.dps * rateBoost * dt, {"
j = s.index(a, i); assert j - i < 6000
s = s[:j] + "              // S-400: a level may weaken the Chrono Tower's harm (trapPower.chrono). Its slow stays.\n              this.damageCreature(cr, st.dps * trapPowerFor(this.level, def.type) * rateBoost * dt, {" + s[j + len(a):]
open(f'{R}/{E}', 'w', encoding='utf8').write(s)
# three swarms from one spider: left, middle, right
rep(R, E, "          const offset = count === 1 ? 0 : (i === 0 ? -18 : 18);", "          const offset = cr.type === 'crystalspider' ? (i - 1) * 18 : count === 1 ? 0 : (i === 0 ? -18 : 18); // S-400: left, middle, right")
rep(R, SIM, "          const offset = count === 1 ? 0 : i === 0 ? -18 : 18;", "          const offset = cr.type === 'crystalspider' ? (i - 1) * 18 : count === 1 ? 0 : i === 0 ? -18 : 18; // S-400, as in the game")
# sizes, shadow, walk, bar
rep(R, E, "cr.type === 'vaultguardian' || cr.type === 'runegolem'\n        ? 34\n", "cr.type === 'vaultguardian' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'\n        ? 34\n        : cr.type === 'crystalspider'\n        ? 28\n")
rep(R, E, "cr.type === 'vaultguardian' || cr.type === 'runegolem'\n        ? 'rgba(15, 10, 24, 0.56)'", "cr.type === 'vaultguardian' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'\n        ? 'rgba(15, 10, 24, 0.56)'")
rep(R, E, """      : cr.type === 'runegolem'
      ? calmLocomotion
        ? 0
        : 3.0""", """      : cr.type === 'crystalspider'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 1.5)) * 2.4
      : cr.type === 'gildedbeetle'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 0.7)) * 2.2
      : cr.type === 'runegolem'
      ? calmLocomotion
        ? 0
        : 3.0""")
rep(R, E, """      : cr.type === 'runegolem'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.34) * 0.032""", """      : cr.type === 'crystalspider'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 1.5) * 0.045
      : cr.type === 'gildedbeetle'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.7) * 0.03
      : cr.type === 'runegolem'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.34) * 0.032""")
rep(R, E, "        : cr.type === 'runegolem'\n        ? 106\n", "        : cr.type === 'runegolem'\n        ? 106\n        : cr.type === 'gildedbeetle'\n        ? 86\n        : cr.type === 'crystalspider'\n        ? 72\n")
rep(R, E, "cr.type === 'stormmech' || cr.type === 'runegolem'\n      ? 60\n", "cr.type === 'stormmech' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'\n      ? 60\n")
# the glow round a creature: a soft, steady outline
rep(R, E, """      } else {
        ctx.drawImage(tintedCanvas, -drawW * 0.5, -drawH * 0.9, drawW, drawH);
      }

      // S-365 look: Escort Gunship's two turbine""", """      } else {
        // S-400 look: a creature hit by the Gamma Ray has a soft, steady yellow-green outline. It never blinks; it only fades
        // in the last second. AI Studio may restyle.
        if ((cr.glowT || 0) > 0) {
          const rim = this.getTintedSprite(sprite.canvas, 'brightness(0) invert(0.86) sepia(1) saturate(7) hue-rotate(28deg)');
          const baseAlpha = ctx.globalAlpha;
          ctx.globalAlpha = baseAlpha * 0.62 * Math.min(1, cr.glowT || 0);
          for (const [ox, oy] of [[-3, 0], [3, 0], [0, -3], [0, 3]]) {
            ctx.drawImage(rim, -drawW * 0.5 + ox, -drawH * 0.9 + oy, drawW, drawH);
          }
          ctx.globalAlpha = baseAlpha;
        }
        ctx.drawImage(tintedCanvas, -drawW * 0.5, -drawH * 0.9, drawW, drawH);
      }

      // S-365 look: Escort Gunship's two turbine""")
# tower picture size and facing
rep(R, E, "this.buildSel === 'laser' || this.buildSel === 'arclance'\n", "this.buildSel === 'laser' || this.buildSel === 'arclance' || this.buildSel === 'gammaray'\n")
rep(R, E, "def.type === 'laser' || def.type === 'arclance'\n        ? 104", "def.type === 'laser' || def.type === 'arclance' || def.type === 'gammaray'\n        ? 104")
rep(R, E, "def.type === 'rail' || def.type === 'arclance' || def.type === 'foam'", "def.type === 'rail' || def.type === 'arclance' || def.type === 'gammaray' || def.type === 'foam'")
S = 'src/game/sprites.ts'
rep(R, S, "  | 'arclance'\n  | 'runegolem'\n  | 'glyphwisp'\n", "  | 'arclance'\n  | 'runegolem'\n  | 'glyphwisp'\n  | 'gammaray'\n  | 'gildedbeetle'\n  | 'crystalspider'\n")
g = "  glyphwisp: '/src/assets/images/sprite_glyph_wisp_1798033017423.jpg', // S-386\n"
rep(R, S, g, g + "  gammaray: '/src/assets/images/sprite_gamma_ray_1798047890041.jpg', // S-400\n  gildedbeetle: '/src/assets/images/sprite_gilded_beetle_1798048031098.jpg', // S-400\n  crystalspider: '/src/assets/images/sprite_crystal_spider_1798048180983.jpg', // S-400\n")
rep(R, 'src/game/CanvasBattleEngine.ts', "        if (hitBy !== 'chrono') cr.hitFlash = Math.max(cr.hitFlash, 0.08);", "        // S-400: nor from the Gamma Ray's glow (it would blink up to seven times a second).\n        if (hitBy !== 'chrono' && hitBy !== 'gammaray') cr.hitFlash = Math.max(cr.hitFlash, 0.08);")
print('S-400 applied')
