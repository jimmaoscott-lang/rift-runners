"""S-483 (Claude, Dec 27): the Starfall Array, the Rift Hydra and the Shade Lord, in the game and the Balance Lab. Apply after S-480.
The numbers are the Power Plan's (locked Dec 9). The three pictures are older ones standing in until the art is banked; the prompt tells
AI Studio to point the lines at the new pictures. Usage: python3 s483_patch.py ROOT   (env NOFAN=1 leaves the third swarm of a hydra on
top of the second, as the Lab draft had it: only for built_vs_draft.mts)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]; L = 'src/data/level1.ts'; E = 'src/game/CanvasBattleEngine.ts'; S = 'src/balance/sim.ts'
def repn(path, old, new, n):
    p = f'{R}/{path}'; s = open(p, encoding='utf8').read(); assert s.count(old) == n, (path, s.count(old), old[:90]); open(p, 'w', encoding='utf8').write(s.replace(old, new))
rep(R, L, "  | 'photon'\n  | 'photonspire';", "  | 'photon'\n  | 'photonspire'\n  | 'starfall';")
rep(R, L, "  | 'nullswarm'\n  | 'mirrorknight';", "  | 'nullswarm'\n  | 'mirrorknight'\n  | 'rifthydra'\n  | 'shadelord';")
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("        name: 'Photon Arc',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-483: Starfall Array (World 8 Level 3). Photon bolts fall from the sky on a wide patch of road, ground and air, from very far
  // away. Its damage is true damage: no coat, shell, glass or sand takes anything off it. Its blast hurts a hidden creature that
  // stands near one it can see; it can not aim at a hidden creature. Both specialties open with the tower. The planned numbers (Power
  // Plan, locked Dec 9). The Balance Lab fights it as behavior 'ember' with true damage. Do not change without Claude.
  starfall: {
    id: 'starfall',
    name: 'Starfall Array',
    shortName: 'Starfall',
    desc: 'It rains photon bolts from the sky on a wide patch of road. It has a very long reach, so it can hit the far side of the map. Plates and shells do not make it weak. It can not hit what it can not see.',
    kind: 'tower',
    cost: 290,
    up: [195, 290],
    behavior: 'ember',
    damageType: 'true',
    levels: [
      { dmg: 30.6, range: 13, rate: 0.7, splash: 3.6 },
      { dmg: 44, range: 13, rate: 0.7, splash: 3.6 },
      { dmg: 61.1, range: 13, rate: 0.7, splash: 3.6 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Meteor Rain',
        desc: 'A wider rain of bolts.',
        cost: 370,
        stats: { dmg: 64.5, range: 14, rate: 0.72, splash: 4.6 },
      },
      b: {
        id: 'b',
        name: 'Star Spear',
        desc: 'One much harder bolt on a tiny spot.',
        cost: 370,
        stats: { dmg: 129, range: 14, rate: 0.6, splash: 2.4 },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'photon',\n  'photonspire',\n];", "  'photon',\n  'photonspire',\n  'starfall',\n];")
rep(R, L, "    laserResist: 1,\n    shielded: true,\n  },\n};\n\nexport const HERO_POWERS", """    laserResist: 1,
    shielded: true,
  },
  // S-483: World 8 Level 3 creatures, the planned numbers (Power Plan, locked Dec 9). When a Rift Hydra falls, three Null Swarm come out
  // where it was (the Airship rule). The Shade Lord is hidden until a Radar Tower or a Sentinel Lens shows it (the Phase Sniper sees it
  // alone), wears a shield (the Obsidian Knight rule) and is plainly visible on Easy. Do not change without Claude.
  rifthydra: {
    id: 'rifthydra',
    name: 'Rift Hydra',
    hp: 900,
    speed: 0.9,
    anchor: 4,
    shards: 18,
    hit: 18,
    size: 1.2,
    splitsInto: { type: 'nullswarm', count: 3 },
  },
  shadelord: {
    id: 'shadelord',
    name: 'Shade Lord',
    hp: 600,
    speed: 1.2,
    anchor: 4,
    shards: 14,
    hit: 18,
    size: 1.2,
    camo: true,
    camoEasyVisible: true,
    shielded: true,
  },
};

export const HERO_POWERS""")
rep(R, 'src/components/BattleHUD.tsx', "'photon', 'photonspire'].includes(snap.selectedDef.type)", "'photon', 'photonspire', 'starfall'].includes(snap.selectedDef.type)")
rep(R, 'src/data/loadoutGroups.ts', "'ion', 'photon', 'photonspire']", "'ion', 'photon', 'photonspire', 'starfall']")
# ---- the Lab
T = 'src/balance/testPlans.ts'
rep(R, T, "  photonspire: 'a',\n", "  photonspire: 'a',\n  starfall: 'a',\n")
rep(R, T, "  mirrorknight: ['photonspire', 'arclance', 'phasesniper'],\n", "  mirrorknight: ['photonspire', 'arclance', 'phasesniper'],\n  // S-483: a blast or a chain for the Hydra's three small ones; a way to see the Shade Lord first, then a zap that passes its shield.\n  rifthydra: ['starfall', 'mortar', 'photonspire'],\n  shadelord: ['radar', 'phasesniper', 'tesla'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'photon' && t !== 'photonspire'\n", "t !== 'photon' && t !== 'photonspire' && t !== 'starfall'\n")
if not os.environ.get('NOFAN'):
    A = "cr.type === 'crystalspider' ? (i - 1) * 18 :"
    rep(R, S, A, "cr.type === 'crystalspider' || cr.type === 'rifthydra' ? (i - 1) * 18 :"); rep(R, E, A, "cr.type === 'crystalspider' || cr.type === 'rifthydra' ? (i - 1) * 18 :")
# ---- cards
rep(R, 'src/data/intel.ts', "  // S-469 (Claude, W8-L2 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-483 (Claude, W8-L3 brief). New Spanish lines for the Spanish teacher review.
  rifthydra: {
    id: 'rifthydra',
    does: 'A big, slow beast of the rift. When it drops, it splits into three tiny beasts, and those three are a null swarm.',
    beats: 'Zap can not hurt a null swarm. So a hydra is two jobs: drop the big beast, then stop the three.',
    esDoes: 'Una bestia grande y lenta de la grieta. Cuando cae, se divide en tres bestias diminutas, y esas tres son un enjambre nulo.',
    esBeats: 'La descarga eléctrica no le hace daño a un enjambre nulo. Así que una hidra son dos trabajos: tumbar a la bestia grande y luego parar a las tres.',
  },
  shadelord: {
    id: 'shadelord',
    does: 'A hidden beast that is fairly quick. You can not see it or aim at it until the radar or the lens shows it. The sniper can hit it with no help.',
    beats: 'The shell makes plain shots and darts weak. Blasts, zap, beams and photons go right past the shell.',
    esDoes: 'Una bestia oculta bastante rápida. No puedes verla ni apuntarle hasta que el radar o la lente la muestre. El francotirador puede darle sin ayuda.',
    esBeats: 'El escudo debilita los disparos simples y los dardos. Las explosiones, las descargas, los rayos y los fotones pasan el escudo.',
  },
  // S-469 (Claude, W8-L2 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-469 (Claude). New lines for the Spanish teacher review.\n  photonspire: {", """  // S-483 (Claude). New lines for the Spanish teacher review.
  starfall: {
    nameEs: 'Lluvia de Estrellas',
    descEs: 'Hace llover rayos de fotones del cielo sobre un tramo ancho del camino. Tiene un alcance muy largo, así que puede darle al otro lado del mapa. Las placas y los escudos no la debilitan. No puede darle a lo que no puede ver.',
    spec: {
      a: {
        nameEs: 'Lluvia de Meteoros',
        descEs: 'Una lluvia de rayos más ancha.',
      },
      b: {
        nameEs: 'Lanza Estelar',
        descEs: 'Un solo rayo mucho más fuerte en un punto pequeño.',
      },
    },
  },
  // S-469 (Claude). New lines for the Spanish teacher review.
  photonspire: {""")
# ---- the game: the falling bolts
rep(R, E, "| 'rocket' | 'plasma' | 'photon';\n", "| 'rocket' | 'plasma' | 'photon' | 'starfall';\n")
rep(R, E, "      } else if (def.type === 'photonspire') {\n", """      } else if (def.type === 'starfall') {
        // S-483 Starfall Array: ground and air. Bolts of light fall on the creature it picks and burst over the splash where they land.
        // True damage, so no coat, shell or sand cuts it. Target and timing match the Balance Lab (an Ember Cannon shot). Change no
        // number here without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 13) * this.RANGE_UNIT_PX;
          const target =
            this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              ),
              def.targetMode
            )[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 0.7);
            def.recoil = 0.3;
            this.projectiles.push({
              kind: 'starfall',
              sourceDef: def,
              sx: target.x,
              sy: target.y - 16,
              x: target.x,
              y: target.y - 16,
              tx: target.x,
              ty: target.y - 16,
              target,
              progress: 0,
              duration: Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              arcHeight: 0,
              dmg: st.dmg || 30.6,
              splashRadius: (st.splash || 3.6) * this.RANGE_UNIT_PX,
              color: '#fde68a',
            });
            sound.sfx('cannonFire', 60);
          }
        }
      } else if (def.type === 'photonspire') {
""")
rep(R, E, "p.kind === 'plasma' || p.kind === 'photon' ? 14", "p.kind === 'plasma' || p.kind === 'photon' || p.kind === 'starfall' ? 14")
rep(R, E, "        } else if (p.kind === 'photon') {\n          // S-452: the light bursts.", """        } else if (p.kind === 'starfall') {
          // S-483: the bolts land. Every creature within the splash, ground or air, takes true damage.
          const r = p.splashRadius || 0;
          // S-483 look: AI Studio may restyle. One soft gold ring opens to the exact edge of the blast and fades in half a second (the
          // Photon Cannon's ring). No flash, no shake. Calm motion: a plain thin ring that does not move.
          const calm = this.isCalmMotion();
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: calm ? r : Math.min(18, r * 0.16),
            r1: r,
            color: '#fde68a',
            lineWidth: calm ? 1.8 : 3,
            age: 0,
            life: 0.5,
            fillAlpha: calm ? 0 : 0.1,
            still: calm,
            photonStyle: true,
          });
          for (const cr of this.creatures) {
            if (!cr.alive) continue;
            if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
              this.damageCreature(cr, p.dmg, { damageType: 'true', source: 'starfall', sourceDef: p.sourceDef });
            }
          }
          sound.sfx('explosion', 40);
        } else if (p.kind === 'photon') {
          // S-452: the light bursts.""")
rep(R, E, "  private drawProjectiles(ctx: CanvasRenderingContext2D) {\n    for (const p of this.projectiles) {\n", """  private drawProjectiles(ctx: CanvasRenderingContext2D) {
    for (const p of this.projectiles) {
      if (p.kind === 'starfall') {
        // S-483 look: AI Studio may restyle. Thin pale gold streaks with a dark brown edge (so they show on a pale road) fall straight
        // down and land together: three over the blast, five for Meteor Rain, one thick one for Star Spear. Calm motion: the streaks
        // stand still where they will land. They never blink.
        const spec = p.sourceDef?.spec;
        const calm = this.isCalmMotion();
        const r = p.splashRadius || 0;
        const spots: Array<[number, number]> =
          spec === 'b'
            ? [[0, 0]]
            : spec === 'a'
            ? [[0, 0], [-0.62, -0.2], [0.6, 0.18], [-0.24, 0.44], [0.28, -0.46]]
            : [[0, 0], [-0.55, 0.16], [0.52, -0.18]];
        const long = spec === 'b' ? 78 : 52;
        const wide = spec === 'b' ? 5 : 2.8;
        const up = calm ? 0 : (1 - Math.min(1, p.progress)) * 260;
        ctx.save();
        ctx.lineCap = 'round';
        for (const [ox, oy] of spots) {
          const x = p.tx + ox * r;
          const y = p.ty + oy * r - up;
          for (const [color, w] of [['#5c3508', wide + 3.2], ['#fde68a', wide], ['#fffbeb', wide * 0.4]] as Array<[string, number]>) {
            ctx.strokeStyle = color;
            ctx.lineWidth = w;
            ctx.beginPath();
            ctx.moveTo(x, y - long);
            ctx.lineTo(x, y);
            ctx.stroke();
          }
        }
        ctx.restore();
        continue;
      }
""")
rep(R, E, "this.buildSel === 'phasesniper' || this.buildSel === 'photon'\n", "this.buildSel === 'phasesniper' || this.buildSel === 'photon' || this.buildSel === 'starfall'\n")
rep(R, E, "def.type === 'phasesniper' || def.type === 'photon'\n        ? 104", "def.type === 'phasesniper' || def.type === 'photon' || def.type === 'starfall'\n        ? 104")
# ---- the creatures' looks: the Hydra walks like the Void Hulk; the Shade Lord walks like the Mirror Knight and fades in like the Shadow Twin
rep(R, E, "cr.type === 'nullswarm' || cr.type === 'mirrorknight'\n          ? '#a78bfa'", "cr.type === 'nullswarm' || cr.type === 'mirrorknight' || cr.type === 'rifthydra' || cr.type === 'shadelord'\n          ? '#a78bfa'")
rep(R, E, "      } else if (cr.type === 'cloudray' || cr.type === 'glyphwisp' || cr.type === 'shadowtwin') {".replace('      } else', '    } else'), "    } else if (cr.type === 'cloudray' || cr.type === 'glyphwisp' || cr.type === 'shadowtwin' || cr.type === 'shadelord') {")
rep(R, E, "      if (cr.type === 'cloudray' || cr.type === 'glyphwisp' || cr.type === 'shadowtwin') {\n        const canSee", "      if (cr.type === 'cloudray' || cr.type === 'glyphwisp' || cr.type === 'shadowtwin' || cr.type === 'shadelord') {\n        const canSee")
rep(R, E, "        : cr.type === 'voidhulk'\n        ? 52\n", "        : cr.type === 'voidhulk'\n        ? 52\n        : cr.type === 'rifthydra'\n        ? 44\n        : cr.type === 'shadelord'\n        ? 28\n")
rep(R, E, "cr.type === 'vaultguardian' || cr.type === 'voidhulk' || cr.type === 'runegolem'", "cr.type === 'vaultguardian' || cr.type === 'voidhulk' || cr.type === 'rifthydra' || cr.type === 'shadelord' || cr.type === 'runegolem'")
repn(E, "      : cr.type === 'voidhulk'\n      ? calmLocomotion\n", "      : cr.type === 'voidhulk' || cr.type === 'rifthydra'\n      ? calmLocomotion\n", 2)
repn(E, "      : cr.type === 'mirrorknight'\n      ? calmLocomotion\n", "      : cr.type === 'mirrorknight' || cr.type === 'shadelord'\n      ? calmLocomotion\n", 2)
rep(R, E, "        : cr.type === 'voidhulk'\n        ? 130\n", "        : cr.type === 'voidhulk'\n        ? 130\n        : cr.type === 'rifthydra'\n        ? 116\n        : cr.type === 'shadelord'\n        ? 108\n")
rep(R, E, "cr.type === 'gildedbeetle' || cr.type === 'voidhulk'\n      ? 60\n", "cr.type === 'gildedbeetle' || cr.type === 'voidhulk' || cr.type === 'rifthydra'\n      ? 60\n")
rep(R, E, "        } else if (cr.type === 'shadowtwin') {\n          // S-423 look:", """        } else if (cr.type === 'rifthydra') {
          // S-483 look: AI Studio may restyle. One soft violet ring where the hydra splits; no ring in calm motion. Keep SPLIT!
          if (!this.isCalmMotion()) {
            this.rings.push({ x: cr.x, y: cr.y, r0: 14, r1: 64, color: '#a78bfa', lineWidth: 3, age: 0, life: 0.5 });
          }
          this.spawnFloatingText(cr.x, cr.y - 90, 'SPLIT!', '#38e0ff', 1.1);
        } else if (cr.type === 'shadowtwin') {
          // S-423 look:""")
# ---- pictures: stand-ins until the art is banked
SP = 'src/game/sprites.ts'
rep(R, SP, "  | 'nullswarm'\n  | 'mirrorknight'\n", "  | 'nullswarm'\n  | 'mirrorknight'\n  | 'starfall'\n  | 'rifthydra'\n  | 'shadelord'\n")
sp = open(f'{R}/{SP}', encoding='utf8').read(); url = lambda k: re.search(r"^  %s: '([^']+)'" % k, sp, re.M).group(1); g = re.search(r"^  mirrorknight: '/src.*\n", sp, re.M).group(0)
rep(R, SP, g, g + f"  starfall: '{url('photon')}', // S-483 stand-in: point this at the newest sprite_starfall_array_ picture\n  rifthydra: '{url('voidhulk')}', // S-483 stand-in: point this at the newest sprite_rift_hydra_ picture\n  shadelord: '{url('obsidianknight')}', // S-483 stand-in: point this at the newest sprite_shade_lord_ picture\n")
print('S-483 applied')
