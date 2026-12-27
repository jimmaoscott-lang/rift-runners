"""S-505 (Claude, Dec 27): the Nova Bomb, the Gloom Moth and the Prism Drake, in the game and the Balance Lab, with Mr. Scott's three
pictures. Apply after S-502. The numbers are the Power Plan's (locked Dec 9) and the brief's jam numbers. Usage: python3 s505_patch.py ROOT"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]; L = 'src/data/level1.ts'; E = 'src/game/CanvasBattleEngine.ts'
def rd(p): return open(f'{R}/{p}', encoding='utf8').read()
rep(R, L, "  | 'photonspire'\n  | 'starfall';", "  | 'photonspire'\n  | 'starfall'\n  | 'nova';")
rep(R, L, "  | 'rifthydra'\n  | 'shadelord';", "  | 'rifthydra'\n  | 'shadelord'\n  | 'gloommoth'\n  | 'prismdrake';")
s = rd(L); i = s.index("        name: 'Star Spear',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-505: Nova Bomb (World 8 Level 4). It loads for about six seconds, then lobs one shell that bursts over a very wide patch of road,
  // ground and air. Its damage is true damage: no coat, shell, glass or sand takes anything off it. It can not aim at a hidden creature,
  // and its blast hurts one that stands near its target. Both specialties open with the tower. The planned numbers (Power Plan, locked
  // Dec 9). The Balance Lab fights it as behavior 'ember' with true damage. Do not change without Claude.
  nova: {
    id: 'nova',
    name: 'Nova Bomb',
    shortName: 'Nova',
    desc: 'It loads slowly. Then one blast hits a very wide patch of road. Plates and shells do not make it weak. It has a middle reach, and it is costly. Its job is a swarm.',
    kind: 'tower',
    cost: 300,
    up: [200, 300],
    behavior: 'ember',
    damageType: 'true',
    levels: [
      { dmg: 193.6, range: 9, rate: 0.16, splash: 5 },
      { dmg: 278.8, range: 9, rate: 0.16, splash: 5 },
      { dmg: 387.2, range: 9, rate: 0.16, splash: 5 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Supernova',
        desc: 'A wider blast.',
        cost: 380,
        stats: { dmg: 424.1, range: 9.5, rate: 0.17, splash: 6 },
      },
      b: {
        id: 'b',
        name: 'Nova Shell',
        desc: 'A much harder hit on a tiny patch.',
        cost: 380,
        stats: { dmg: 645.4, range: 9.5, rate: 0.15, splash: 3.5 },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'photonspire',\n  'starfall',\n];", "  'photonspire',\n  'starfall',\n  'nova',\n];")
rep(R, L, "    camo: true,\n    camoEasyVisible: true,\n    shielded: true,\n  },\n};\n\nexport const HERO_POWERS", """    camo: true,
    camoEasyVisible: true,
    shielded: true,
  },
  // S-505: World 8 Level 4 creatures. The planned health, speed and pay (Power Plan, locked Dec 9). The Gloom Moth (planned id riftleech;
  // Mr. Scott named it Dec 27) crawls on the ground in swarms and jams the closest tower with the Hornet Drone's rule and its own
  // numbers: within 4.5, every 4 seconds, for 2 seconds; never a road trap or a Golem. The Prism Drake flies, has a coat (30% off every
  // hit), and a laser does nothing to it and never aims at it. Do not change without Claude.
  gloommoth: {
    id: 'gloommoth',
    name: 'Gloom Moth',
    hp: 380,
    speed: 1.4,
    anchor: 2,
    shards: 9,
    hit: 18,
    size: 1.2,
    jam: { range: 4.5, every: 4, seconds: 2 },
  },
  prismdrake: {
    id: 'prismdrake',
    name: 'Prism Drake',
    hp: 560,
    speed: 1.3,
    anchor: 3,
    shards: 12,
    hit: 18,
    size: 1.2,
    flying: true,
    armor: 0.3,
    laserResist: 1,
  },
};

export const HERO_POWERS""")
rep(R, 'src/components/BattleHUD.tsx', "'photonspire', 'starfall'].includes(snap.selectedDef.type)", "'photonspire', 'starfall', 'nova'].includes(snap.selectedDef.type)")
rep(R, 'src/data/loadoutGroups.ts', "'rocket', 'plasma', 'missile']", "'rocket', 'plasma', 'missile', 'nova']")
# ---- the Lab
T = 'src/balance/testPlans.ts'
rep(R, T, "  starfall: 'a',\n", "  starfall: 'a',\n  nova: 'a',\n")
rep(R, T, "  shadelord: ['radar', 'phasesniper', 'tesla'],\n", "  shadelord: ['radar', 'phasesniper', 'tesla'],\n  // S-505: a wide blast and a slow tower for the moths, as their card says; what hits the sky without a beam for the drake.\n  gloommoth: ['nova', 'chrono', 'mortar'],\n  prismdrake: ['gammaray', 'sonic', 'arclance'],\n")
P = 'src/balance/planned/plannedLevels.ts'
rep(R, P, "t !== 'photonspire' && t !== 'starfall'\n", "t !== 'photonspire' && t !== 'starfall' && t !== 'nova'\n"); rep(R, P, "name: 'Leech Hollow'", "name: 'Blackout Hollow'")
rep(R, 'src/balance/planned/plannedCreatures.ts', '"name": "Rift Leech"', '"name": "Gloom Moth"')
# ---- cards
rep(R, 'src/data/intel.ts', "  // S-483 (Claude, W8-L3 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-505 (Claude, W8-L4 brief). New Spanish lines for the Spanish teacher review.
  gloommoth: {
    id: 'gloommoth',
    does: 'A ground beast of the rift that comes in swarms. It crawls and does not fly. When a moth gets close to a tower, it jams that tower for a few seconds.',
    beats: 'It can not reach a tower that stands well back from the road. It can not jam a road trap or a golem. One wide blast can stop a whole swarm. A tower that slows the swarm gives the blast time to load.',
    esDoes: 'Una bestia terrestre de la grieta que llega en enjambres. Se arrastra y no vuela. Cuando una polilla se acerca a una torre, la bloquea por unos segundos.',
    esBeats: 'No alcanza a una torre que está bien lejos del camino. No puede bloquear una trampa del camino ni un gólem. Una explosión ancha puede parar a todo un enjambre. Una torre que frena al enjambre le da tiempo a la explosión para cargar.',
  },
  prismdrake: {
    id: 'prismdrake',
    does: 'A beast with plates that flies over the hollow.',
    beats: 'No beam can hurt it. Build a tower that can hit the sky and does not use a beam.',
    esDoes: 'Una bestia con placas que vuela sobre la hondonada.',
    esBeats: 'Ningún rayo láser puede hacerle daño. Construye una torre que pueda darle a lo que vuela y que no use un rayo láser.',
  },
  // S-483 (Claude, W8-L3 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-483 (Claude). New lines for the Spanish teacher review.\n  starfall: {", """  // S-505 (Claude). New lines for the Spanish teacher review.
  nova: {
    nameEs: 'Bomba Nova',
    descEs: 'Carga despacio. Luego una sola explosión golpea un tramo muy ancho del camino. Las placas y los escudos no la debilitan. Tiene un alcance medio y es cara. Su trabajo es un enjambre.',
    spec: {
      a: {
        nameEs: 'Supernova',
        descEs: 'Una explosión más ancha.',
      },
      b: {
        nameEs: 'Proyectil Nova',
        descEs: 'Un golpe mucho más fuerte en un tramo muy pequeño.',
      },
    },
  },
  // S-483 (Claude). New lines for the Spanish teacher review.
  starfall: {""")
# ---- the game: the Nova Bomb's shell
rep(R, E, "| 'rocket' | 'plasma' | 'photon' | 'starfall';\n", "| 'rocket' | 'plasma' | 'photon' | 'starfall' | 'nova';\n")
rep(R, E, "  starfallStyle?: boolean;\n", "  starfallStyle?: boolean;\n  /** S-505 look-only flag: the Nova Bomb's ring, pale blue with a dark edge so it shows on the pale road. */\n  novaStyle?: boolean;\n")
rep(R, E, "      } else if (def.type === 'starfall') {\n        // S-483 Starfall", """      } else if (def.type === 'nova') {
        // S-505 Nova Bomb: ground and air. One big shell flies in an arc to the creature it picks and bursts over the splash where it
        // lands. True damage, so no coat, shell or sand cuts it. Target and timing match the Balance Lab (an Ember Cannon shot). Change
        // no number here without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 9) * this.RANGE_UNIT_PX;
          const target =
            this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              ),
              def.targetMode
            )[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 0.16);
            def.recoil = 0.6;
            this.projectiles.push({
              kind: 'nova',
              sourceDef: def,
              sx: def.pad.x,
              sy: def.pad.y - 74,
              x: def.pad.x,
              y: def.pad.y - 74,
              tx: target.x,
              ty: target.y - 16,
              target,
              progress: 0,
              duration: Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              arcHeight: 150, // S-505 look: AI Studio may restyle (a high, calm arc)
              dmg: st.dmg || 193.6,
              splashRadius: (st.splash || 5) * this.RANGE_UNIT_PX,
              color: '#bfdbfe',
            });
            sound.sfx('cannonFire', 80);
          }
        }
      } else if (def.type === 'starfall') {
        // S-483 Starfall""")
rep(R, E, "p.kind === 'photon' || p.kind === 'starfall' ? 14", "p.kind === 'photon' || p.kind === 'starfall' || p.kind === 'nova' ? 14")
rep(R, E, "        } else if (p.kind === 'starfall') {\n          // S-483: the bolts land.", """        } else if (p.kind === 'nova') {
          // S-505: the shell bursts. Every creature within the splash, ground or air, takes true damage.
          const r = p.splashRadius || 0;
          // S-505 look: AI Studio may restyle. One soft pale blue ring opens to the exact edge of the blast and fades once in 0.7 seconds.
          // No flash, no shake. Calm motion: a plain thin ring that does not move.
          const calm = this.isCalmMotion();
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: calm ? r : Math.min(24, r * 0.16),
            r1: r,
            color: '#bfdbfe',
            lineWidth: calm ? 2 : 4,
            age: 0,
            life: 0.7,
            fillAlpha: calm ? 0 : 0.12,
            still: calm,
            photonStyle: true,
            novaStyle: true,
          });
          for (const cr of this.creatures) {
            if (!cr.alive) continue;
            if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
              this.damageCreature(cr, p.dmg, { damageType: 'true', source: 'nova', sourceDef: p.sourceDef });
            }
          }
          sound.sfx('explosion', 60);
        } else if (p.kind === 'starfall') {
          // S-483: the bolts land.""")
rep(R, E, "        ctx.shadowBlur = 0;\n        if (r.still) {\n          if (r.starfallStyle) {", """        ctx.shadowBlur = 0;
        if (r.novaStyle) {
          // S-505 look: AI Studio may restyle. A dark blue edge under a pale blue ring, and a light wash inside while it opens.
          if (r.fillAlpha && rad > 2) {
            ctx.globalAlpha = fade * r.fillAlpha;
            ctx.fillStyle = r.color;
            ctx.beginPath();
            ctx.arc(rx, ry, rad, 0, Math.PI * 2);
            ctx.fill();
          }
          for (const [color, wide, a] of [['#1e2a4a', r.lineWidth + 3.2, 0.6], [r.color, r.lineWidth, 0.9]] as Array<[string, number, number]>) {
            ctx.globalAlpha = fade * a;
            ctx.strokeStyle = color;
            ctx.lineWidth = wide;
            ctx.beginPath();
            ctx.arc(rx, ry, rad, 0, Math.PI * 2);
            ctx.stroke();
          }
          ctx.restore();
          continue;
        }
        if (r.still) {
          if (r.starfallStyle) {""")
rep(R, E, "  private drawProjectiles(ctx: CanvasRenderingContext2D) {\n    for (const p of this.projectiles) {\n", """  private drawProjectiles(ctx: CanvasRenderingContext2D) {
    for (const p of this.projectiles) {
      if (p.kind === 'nova') {
        // S-505 look: AI Studio may restyle. A round shell of dark glass with a pale core and a dark edge, and a soft shadow on the ground
        // that shows where it will land. It never blinks.
        const size = p.sourceDef?.spec === 'b' ? 15 : p.sourceDef?.spec === 'a' ? 18 : 16;
        ctx.save();
        ctx.fillStyle = `rgba(15, 23, 42, ${(0.12 + 0.3 * Math.min(1, p.progress)).toFixed(2)})`;
        ctx.beginPath();
        ctx.ellipse(p.tx, p.ty + 8, size * 1.5, size * 0.8, 0, 0, Math.PI * 2);
        ctx.fill();
        for (const [color, rad] of [['#0f172a', size + 2.5], ['#475569', size], ['#94a3b8', size * 0.62], ['#e0f2fe', size * 0.32]] as Array<[string, number]>) {
          ctx.fillStyle = color;
          ctx.beginPath();
          ctx.arc(p.x, p.y, rad, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();
        continue;
      }
""")
rep(R, E, "this.buildSel === 'missile' || this.buildSel === 'plasma'\n", "this.buildSel === 'missile' || this.buildSel === 'plasma' || this.buildSel === 'nova'\n")
rep(R, E, "def.type === 'rocket' || def.type === 'missile' || def.type === 'plasma'\n        ? 104", "def.type === 'rocket' || def.type === 'missile' || def.type === 'plasma' || def.type === 'nova'\n        ? 104")
# ---- the creatures' looks: the moth scuttles like the Crystal Spider; the drake flies like the Vault Drake
s = rd(E); n = 0; k = 0; out = []; draw = False
for l in s.split('\n'):
    if 'private drawCreatureSprite(' in l: draw = True
    if draw and re.fullmatch(r"\s+(\? |: )?cr\.type === 'vaultdrake'", l): l += " || cr.type === 'prismdrake'"; n += 1
    elif draw and "|| cr.type === 'gunship' || cr.type === 'vaultdrake'" in l: l = l.replace("|| cr.type === 'vaultdrake'", "|| cr.type === 'vaultdrake' || cr.type === 'prismdrake'"); n += 1
    elif draw and re.fullmatch(r"\s+: cr\.type === 'crystalspider'", l): l += " || cr.type === 'gloommoth'"; k += 1
    out.append(l)
assert (n, k) == (7, 4), (n, k)
open(f'{R}/{E}', 'w', encoding='utf8').write('\n'.join(out))
rep(R, E, "cr.type === 'rifthydra' || cr.type === 'shadelord'\n          ? '#a78bfa'", "cr.type === 'rifthydra' || cr.type === 'shadelord' || cr.type === 'gloommoth' || cr.type === 'prismdrake'\n          ? '#a78bfa'")
rep(R, E, "{ x: cr.x + (droneFaceLeft ? -14 : 14), y: cr.y - 36 },", "{ x: cr.x + (droneFaceLeft ? -14 : 14), y: cr.y - (cr.type === 'gloommoth' ? 20 : 36) }, // S-505: a moth is on the ground")
# ---- pictures
SP = 'src/game/sprites.ts'
new = lambda k: '/' + os.path.relpath(sorted(glob.glob(f'{R}/src/assets/images/{k}_*.jpg'))[-1], R)
rep(R, SP, "  | 'rifthydra'\n  | 'shadelord'\n", "  | 'rifthydra'\n  | 'shadelord'\n  | 'nova'\n  | 'gloommoth'\n  | 'prismdrake'\n")
g = re.search(r"^  shadelord: '/src.*\n", rd(SP), re.M).group(0)
rep(R, SP, g, g + f"  nova: '{new('sprite_nova_bomb')}', // S-505\n  gloommoth: '{new('sprite_gloom_moth')}', // S-505\n  prismdrake: '{new('sprite_prism_drake')}', // S-505\n")
print('S-505 applied')
