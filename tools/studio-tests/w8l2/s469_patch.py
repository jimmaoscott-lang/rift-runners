"""S-469 (Claude, Dec 26): the Photon Spire, the Null Swarm and the Mirror Knight, in the game and the Balance Lab. Apply after S-466.
The numbers are the Power Plan's (locked Dec 9). Usage: python3 s469_patch.py ROOT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]; L = 'src/data/level1.ts'; E = 'src/game/CanvasBattleEngine.ts'
def repn(path, old, new, n):
    p = f'{R}/{path}'; s = open(p, encoding='utf8').read(); assert s.count(old) == n, (path, s.count(old), old[:90]); open(p, 'w', encoding='utf8').write(s.replace(old, new))
rep(R, L, "  | 'phasesniper'\n  | 'photon';", "  | 'phasesniper'\n  | 'photon'\n  | 'photonspire';")
rep(R, L, "  | 'riftwraith'\n  | 'voidhulk';", "  | 'riftwraith'\n  | 'voidhulk'\n  | 'nullswarm'\n  | 'mirrorknight';")
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("        name: 'Photon Lance',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-469: Photon Spire (World 8 Level 2). A photon that jumps from creature to creature, ground and air, each jump 86% of the one
  // before (the Tesla chain's steps). Its damage is true damage: no coat, shell, glass or sand takes anything off it, so its chain
  // aims at and jumps to every creature. Both specialties open with the tower. The planned numbers (Power Plan, locked Dec 9). The
  // Balance Lab fights it as behavior 'tesla' with true damage. Do not change without Claude.
  photonspire: {
    id: 'photonspire',
    name: 'Photon Spire',
    shortName: 'Spire',
    desc: 'It sends out a photon that jumps from beast to beast in a chain. Plates do not stop it, and glass does not bounce it back. Set it where beasts bunch up.',
    kind: 'tower',
    cost: 270,
    up: [180, 270],
    behavior: 'tesla',
    damageType: 'true',
    levels: [
      { dmg: 16.2, range: 10, rate: 1.2, chain: 4, chainRange: 4.5 },
      { dmg: 23.3, range: 10, rate: 1.2, chain: 4, chainRange: 4.5 },
      { dmg: 32.3, range: 10, rate: 1.2, chain: 4, chainRange: 4.5 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Photon Web',
        desc: 'A longer chain that can reach more beasts.',
        cost: 350,
        stats: { dmg: 33.3, range: 10.5, rate: 1.25, chain: 6, chainRange: 5 },
      },
      b: {
        id: 'b',
        name: 'Photon Arc',
        desc: 'A short chain with much harder hits.',
        cost: 350,
        stats: { dmg: 50.8, range: 11, rate: 1.3, chain: 2, chainRange: 3.4 },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'phasesniper',\n  'photon',\n];", "  'phasesniper',\n  'photon',\n  'photonspire',\n];")
rep(R, L, "    slowResist: 0.5,\n    armor: 0.55,\n  },\n};\n\nexport const HERO_POWERS", """    slowResist: 0.5,
    armor: 0.55,
  },
  // S-469: World 8 Level 2 creatures, the planned numbers (Power Plan, locked Dec 9). A zap does nothing to a Null Swarm (the Jelly
  // Drifter rule). A beam does nothing to a Mirror Knight (the Mirror Crab rule); it wears plates and a shield (the Obsidian Knight
  // rule). Do not change without Claude.
  nullswarm: {
    id: 'nullswarm',
    name: 'Null Swarm',
    hp: 120,
    speed: 2.3,
    anchor: 1,
    shards: 2,
    hit: 10,
    size: 1.0,
    electricResist: 1,
  },
  mirrorknight: {
    id: 'mirrorknight',
    name: 'Mirror Knight',
    hp: 700,
    speed: 0.9,
    anchor: 4,
    shards: 14,
    hit: 18,
    size: 1.2,
    armor: 0.4,
    laserResist: 1,
    shielded: true,
  },
};

export const HERO_POWERS""")
# the level setting that scales the Gamma Ray's glow (Null Field uses it from S-470)
rep(R, L, "a 'chrono' row does the same to the Chrono Tower's harm; its slow never changes.", "a 'chrono' row does the same to the Chrono Tower's harm; its slow never changes. S-469: a 'gammaray' row does the same to the Gamma Ray's glow; its own ray never changes.")
rep(R, 'src/components/BattleHUD.tsx', "'phasesniper', 'photon'].includes(snap.selectedDef.type)", "'phasesniper', 'photon', 'photonspire'].includes(snap.selectedDef.type)")
rep(R, 'src/data/loadoutGroups.ts', "['laser', 'prism', 'orbital', 'ion', 'photon']", "['laser', 'prism', 'orbital', 'ion', 'photon', 'photonspire']")
# ---- the Lab
S = 'src/balance/sim.ts'
rep(R, S, "            const cannot = this.getDefenderDef(def.type)?.damageType === 'laser' ? laserCannotHurt : zapCannotHurt;\n", """            // S-469: a chain of true damage (the Photon Spire) can hurt every creature, so it skips none.
            const chainType = this.getDefenderDef(def.type)?.damageType;
            const cannot = chainType === 'true' ? () => false : chainType === 'laser' ? laserCannotHurt : zapCannotHurt;
""")
rep(R, S, "this.damageCreature(cr, (cr.glowDps || 0) * dt, { damageType: 'true', isDot: true, source: cr.glowOwner });", "// S-469: a level may weaken the glow (trapPower.gammaray), as in the game.\n        this.damageCreature(cr, (cr.glowDps || 0) * trapPowerFor(this.level, 'gammaray') * dt, { damageType: 'true', isDot: true, source: cr.glowOwner });")
T = 'src/balance/testPlans.ts'
rep(R, T, "  photon: 'a',\n", "  photon: 'a',\n  photonspire: 'a',\n")
rep(R, T, "  voidhulk: ['photon', 'phasesniper', 'ion'],\n", "  voidhulk: ['photon', 'phasesniper', 'ion'],\n  // S-469: the Swarm's card says a photon chain; the Knight's says a photon. The rest are the ones that work in the Lab.\n  nullswarm: ['photonspire', 'prism', 'chrono'],\n  mirrorknight: ['photonspire', 'arclance', 'phasesniper'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'photon'\n", "t !== 'photon' && t !== 'photonspire'\n")
# ---- cards
rep(R, 'src/data/intel.ts', "  // S-452 (Claude, W8-L1 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-469 (Claude, W8-L2 brief). New Spanish lines for the Spanish teacher review.
  nullswarm: {
    id: 'nullswarm',
    does: 'A tight cloud of tiny beasts that moves like one beast. It is fast and not hard to hurt.',
    beats: 'Zap can not hurt it, so do not set a shock trap for it. Null swarms keep close, so a photon chain can jump from one to the next.',
    esDoes: 'Una nube apretada de bestias diminutas que se mueve como una sola bestia. Es rápida y no es difícil hacerle daño.',
    esBeats: 'La descarga eléctrica no le hace daño, así que no le pongas una trampa eléctrica. Los enjambres van muy juntos, así que una cadena de fotones puede saltar de uno a otro.',
  },
  mirrorknight: {
    id: 'mirrorknight',
    does: 'A slow knight in plates of glass. A beam bounces off the glass, so the ion beam and the sky beam can not hurt it.',
    beats: 'The plates and the shell make shots and darts weak. A photon goes right through the plates.',
    esDoes: 'Un caballero lento con placas de espejo. Los rayos de luz rebotan en ellas, así que el rayo de iones y el rayo del cielo no le hacen daño.',
    esBeats: 'Las placas y el escudo debilitan los disparos y los dardos. Un fotón atraviesa las placas.',
  },
  // S-452 (Claude, W8-L1 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-452 (Claude). New lines for the Spanish teacher review.\n  photon: {", """  // S-469 (Claude). New lines for the Spanish teacher review.
  photonspire: {
    nameEs: 'Torre de Fotones',
    descEs: 'Lanza un fotón que salta de bestia en bestia en una cadena. Las placas no lo paran, y el espejo no lo hace rebotar. Ponla donde las bestias se juntan.',
    spec: {
      a: {
        nameEs: 'Red de Fotones',
        descEs: 'Una cadena más larga que alcanza a más bestias.',
      },
      b: {
        nameEs: 'Arco de Fotones',
        descEs: 'Una cadena corta con golpes mucho más fuertes.',
      },
    },
  },
  // S-452 (Claude). New lines for the Spanish teacher review.
  photon: {""")
# ---- the game: the chain
rep(R, E, "'arclance' | 'gammaray' | 'phasesniper';\n  // S-242", "'arclance' | 'gammaray' | 'phasesniper' | 'photonspire';\n  // S-242")
rep(R, E, "      } else if (def.type === 'photon') {\n", """      } else if (def.type === 'photonspire') {
        // S-469 Photon Spire: ground and air. One photon hits the first creature, then jumps to the closest one within chainRange, up
        // to chain creatures, each jump 86% of the one before (never under 55%). True damage, so no creature is skipped and no coat,
        // shell, glass or sand cuts it. Same targets, timing and jumps as the Balance Lab (behavior 'tesla', true damage). Change no
        // number here without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 10) * this.RANGE_UNIT_PX;
          const first =
            this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              ),
              def.targetMode
            )[0] || null;
          if (first) {
            def.cd = 1 / (st.rate || 1.2);
            def.recoil = 0.2;
            def.facingLeft = first.x < def.pad.x;
            const reach = (st.chainRange || 4.5) * this.RANGE_UNIT_PX;
            const struck: CreatureRuntime[] = [first];
            while (struck.length < Math.max(1, st.chain || 4)) {
              const prev = struck[struck.length - 1];
              let next: CreatureRuntime | null = null;
              let best = reach;
              for (const cand of this.creatures) {
                if (!cand.alive || struck.includes(cand) || !this.canTarget(cand)) continue;
                const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);
                if (d <= best) {
                  best = d;
                  next = cand;
                }
              }
              if (!next) break;
              struck.push(next);
            }
            // S-469 look: AI Studio may restyle. One thin pale gold line from the star at the top of the spire to each creature in
            // turn, gone in a quarter of a second. No flash, no shake.
            let px = def.pad.x;
            let py = def.pad.y - 86;
            struck.forEach((cr, hop) => {
              const ty = cr.y - (this.isFlying(cr) ? 34 : 22);
              this.lightningArcs.push({
                points: [
                  { x: px, y: py },
                  { x: cr.x, y: ty },
                ],
                color: '#fcd98a',
                coreColor: '#fffbeb',
                width: (def.spec === 'b' ? 3.4 : 2.6) - hop * 0.2,
                age: 0,
                life: 0.25,
                style: 'photonspire',
              });
              px = cr.x;
              py = ty;
              this.damageCreature(cr, Math.round((st.dmg || 16.2) * Math.max(0.55, Math.pow(0.86, hop))), {
                damageType: 'true',
                source: def.type,
                sourceDef: def,
              });
            });
            sound.sfx('zap', 60);
          }
        }
      } else if (def.type === 'photon') {
""")
rep(R, E, "      if (arc.style === 'gammaray') {\n", """      if (arc.style === 'photonspire') {
        // S-469 look: AI Studio may restyle. A thin gold line with a soft edge and a small dot where it lands. It only fades; in calm
        // motion it holds steady for its quarter second.
        const p0 = arc.points[0];
        const p1 = arc.points[arc.points.length - 1];
        const a = this.isCalmMotion() ? 0.8 : alpha;
        ctx.save();
        ctx.shadowBlur = 0;
        for (const [color, width, share] of [
          [arc.color, arc.width * 2.6, 0.28],
          ['#b7791f', arc.width * 1.5, 0.75],
          [arc.coreColor, arc.width * 0.8, 0.95],
        ] as Array<[string, number, number]>) {
          ctx.globalAlpha = a * share;
          ctx.strokeStyle = color;
          ctx.lineWidth = width;
          ctx.beginPath();
          ctx.moveTo(p0.x, p0.y);
          ctx.lineTo(p1.x, p1.y);
          ctx.stroke();
        }
        ctx.globalAlpha = a * 0.8;
        ctx.fillStyle = arc.color;
        ctx.beginPath();
        ctx.arc(p1.x, p1.y, arc.width * 1.7, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
        continue;
      }

      if (arc.style === 'gammaray') {
""")
rep(R, E, "        this.damageCreature(cr, (cr.glowDps || 0) * dt, { damageType: 'true', isDot: true, source: 'gammaray'", "        // S-469: a level may weaken the glow (trapPower.gammaray). The ray's own hit stays.\n        this.damageCreature(cr, (cr.glowDps || 0) * trapPowerFor(this.level, 'gammaray') * dt, { damageType: 'true', isDot: true, source: 'gammaray'")
rep(R, E, "  private triggerStormMechZapNoEffect(cr: CreatureRuntime, isDot = false) {\n    if (cr.type !== 'stormmech') return;\n", """  // S-469: when "No effect" was last shown over a Null Swarm. They come in packs, so one mark stands for the pack.
  private swarmNoEffectAt = -9;

  private triggerStormMechZapNoEffect(cr: CreatureRuntime, isDot = false) {
    if (cr.type === 'nullswarm') {
      if (this.clock - this.swarmNoEffectAt >= 1.6) {
        this.swarmNoEffectAt = this.clock;
        this.spawnFloatingText(cr.x, cr.y - 60, 'No effect', '#cbd5e1', 0.68);
      }
      return;
    }
    if (cr.type !== 'stormmech') return;
""")
rep(R, E, "this.buildSel === 'tesla' || this.buildSel === 'prism' || this.buildSel === 'drone'\n            ? 108", "this.buildSel === 'tesla' || this.buildSel === 'prism' || this.buildSel === 'photonspire' || this.buildSel === 'drone'\n            ? 108")
rep(R, E, "        : def.type === 'tesla' || def.type === 'prism'\n        ? 108", "        : def.type === 'tesla' || def.type === 'prism' || def.type === 'photonspire'\n        ? 108")
# ---- the creatures' looks: the Swarm skims low over the road like a Glyph Wisp; the Knight walks like the Obsidian Knight
rep(R, E, "cr.type === 'riftwraith' || cr.type === 'voidhulk'\n          ? '#a78bfa'", "cr.type === 'riftwraith' || cr.type === 'voidhulk' || cr.type === 'nullswarm' || cr.type === 'mirrorknight'\n          ? '#a78bfa'")
rep(R, E, "        : cr.type === 'glyphwisp'\n        ? 15\n", "        : cr.type === 'glyphwisp'\n        ? 15\n        : cr.type === 'nullswarm'\n        ? 18\n        : cr.type === 'mirrorknight'\n        ? 26\n")
rep(R, E, "        : cr.type === 'obsidianknight' || cr.type === 'rockcharger' || cr.type === 'riotmech' ||", "        : cr.type === 'obsidianknight' || cr.type === 'mirrorknight' || cr.type === 'rockcharger' || cr.type === 'riotmech' ||")
repn(E, "      : cr.type === 'obsidianknight'\n      ? calmLocomotion\n", "      : cr.type === 'obsidianknight' || cr.type === 'mirrorknight'\n      ? calmLocomotion\n", 2)
repn(E, "      : cr.type === 'glyphwisp'\n      ? calmLocomotion\n", "      : cr.type === 'glyphwisp' || cr.type === 'nullswarm'\n      ? calmLocomotion\n", 2)
rep(R, E, "        : cr.type === 'obsidianknight' || cr.type === 'vaultguardian'\n        ? 102\n", "        : cr.type === 'obsidianknight' || cr.type === 'vaultguardian' || cr.type === 'mirrorknight'\n        ? 102\n")
rep(R, E, "        : cr.type === 'glyphwisp'\n        ? 54\n", "        : cr.type === 'glyphwisp'\n        ? 54\n        : cr.type === 'nullswarm'\n        ? 52\n")
rep(R, E, "cr.type === 'wisp' || cr.type === 'glyphwisp' || cr.type === 'bat'", "cr.type === 'wisp' || cr.type === 'glyphwisp' || cr.type === 'nullswarm' || cr.type === 'bat'")
# ---- pictures
SP = 'src/game/sprites.ts'
rep(R, SP, "  | 'riftwraith'\n  | 'voidhulk'\n", "  | 'riftwraith'\n  | 'voidhulk'\n  | 'photonspire'\n  | 'nullswarm'\n  | 'mirrorknight'\n")
g = re.search(r"^  voidhulk: '/src.*\n", open(f'{R}/{SP}', encoding='utf8').read(), re.M).group(0)
rep(R, SP, g, g + "  photonspire: '/src/assets/images/sprite_photon_spire_1798314556808.jpg', // S-469\n  nullswarm: '/src/assets/images/sprite_null_swarm_1798314681570.jpg', // S-469\n  mirrorknight: '/src/assets/images/sprite_mirror_knight_1798314786137.jpg', // S-469\n")
for f in ('sprite_photon_spire_1798314556808', 'sprite_null_swarm_1798314681570', 'sprite_mirror_knight_1798314786137'): assert os.path.exists(f'{R}/src/assets/images/{f}.jpg'), f
print('S-469 applied')
