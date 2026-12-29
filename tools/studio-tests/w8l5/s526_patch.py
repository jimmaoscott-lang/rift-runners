"""S-526 (Claude, Dec 29): the Photon Fortress, the Rift Champion and the Heart of the Rift with its call, in the game and the Lab. Apply after
S-524. Lab source: tools/power-plan/step9w8l5/setup.mts; the call goes to the west and the east rift (roads 0 and 1), as the card says (the
stage 1 Lab patch used the east rift and the pit by mistake). Usage: python3 s526_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
# The Heart's picture: the Rift Behemoth look (Mr. Scott, Dec 29). sprite_holes.py finds three closed pale spots: two are the glowing crack and stay,
# one is white background between the legs and is cleared below. HEART_H: how tall it is drawn (the Void Hulk is 130, the Vault Keeper 156).
HEART_PIC = os.environ.get('HEART_PIC', 'sprite_rift_behemoth_1798512013508.jpg'); HEART_H = 184
def repn(path, old, new, n):
    p = f'{R}/{path}'; s = open(p, encoding='utf8').read(); assert s.count(old) == n, (path, s.count(old), old[:90]); open(p, 'w', encoding='utf8').write(s.replace(old, new))
L = 'src/data/level1.ts'
rep(R, L, "  | 'starfall'\n  | 'nova';", "  | 'starfall'\n  | 'nova'\n  | 'fortress';")
rep(R, L, "  | 'gloommoth'\n  | 'prismdrake';", "  | 'gloommoth'\n  | 'prismdrake'\n  | 'riftchampion'\n  | 'heartrift';")
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("        name: 'Nova Shell',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-526: Photon Fortress (World 8 Level 5), the last tower. Its reach is 30 (780 px): from a
  // spot near the middle of the map it covers the whole road. It loads for about eight seconds, then one wide
  // blast of light lands on its target, ground or air. Its damage is true damage: no coat or shell takes anything off it. It can not aim
  // at a hidden creature, and its blast hurts one that stands near its target. No limit on how many (Mr. Scott, Dec 28, after the balance
  // test). Both specialties open with the tower. The planned numbers (Power Plan, locked Dec 9), with Final Light's blast 5 wide (planned
  // 4 was weaker than the tower it is built on). The Balance Lab fights it as behavior 'ember' with true damage. Do not change without Claude.
  fortress: {
    id: 'fortress',
    name: 'Photon Fortress',
    shortName: 'Fortress',
    desc: 'It can reach the whole road from one spot. It takes a long time to load, and then one wide blast lands on the leader. No coat and no shell can stop it. It takes a lot of cash to build one.',
    kind: 'tower',
    cost: 360,
    up: [240, 360],
    behavior: 'ember',
    damageType: 'true',
    levels: [
      { dmg: 159, range: 30, rate: 0.12, splash: 6 },
      { dmg: 229, range: 30, rate: 0.12, splash: 6 },
      { dmg: 318, range: 30, rate: 0.12, splash: 6 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Dawn Fortress',
        desc: 'A much wider blast, and it loads a bit faster.',
        cost: 450,
        stats: { dmg: 339.2, range: 30, rate: 0.13, splash: 8 },
      },
      b: {
        id: 'b',
        name: 'Final Light',
        desc: 'One huge blast on a tight spot. It hits the heart hard.',
        cost: 450,
        stats: { dmg: 583, range: 30, rate: 0.12, splash: 5 },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'starfall',\n  'nova',\n];", "  'starfall',\n  'nova',\n  'fortress',\n];")
rep(R, L, "/** S-362: towers that start on \"strong\"", """// S-526 (Claude, W8-L5 brief; Mr. Scott, Dec 28): the Heart of the Rift's call. Under each of these shares of its health one Rift Champion
// steps out of each of these roads' rifts: 0 is the west rift, 1 the east rift. The game engine and the Balance Lab both read this. Do not
// change without Claude.
export const HEART_RULES = {
  callAt: [0.66, 0.33],
  callRoads: [0, 1],
  callHp: 1,
} as const;

/** S-362: towers that start on \"strong\"""")
rep(R, L, "    flying: true,\n    armor: 0.3,\n    laserResist: 1,\n  },\n};", """    flying: true,
    armor: 0.3,
    laserResist: 1,
  },
  // S-526: World 8 Level 5 creatures. The Rift Champion walks in a thick coat (45% off every hit) and a shell (shielded, the S-255 rule),
  // the planned numbers (Power Plan, locked Dec 9). The Heart of the Rift is the last boss: a coat, a shell and the call (HEART_RULES); no
  // Golem or net can hold it. Health 6,000 from the smart plans (planned 12,000). Do not change without Claude.
  riftchampion: {
    id: 'riftchampion',
    name: 'Rift Champion',
    hp: 900,
    speed: 1.1,
    anchor: 5,
    shards: 18,
    hit: 18,
    size: 1.2,
    armor: 0.45,
    shielded: true,
  },
  heartrift: {
    id: 'heartrift',
    name: 'The Heart of the Rift',
    hp: 6000,
    speed: 0.38,
    anchor: 25,
    shards: 200,
    hit: 18,
    size: 1.6,
    isBoss: true,
    slowResist: 0.7,
    gravityResist: 0.95,
    armor: 0.5,
    shielded: true,
    noHold: true,
  },
};""")
rep(R, 'src/components/BattleHUD.tsx', "'starfall', 'nova'].includes(snap.selectedDef.type)", "'starfall', 'nova', 'fortress'].includes(snap.selectedDef.type)")
rep(R, 'src/data/loadoutGroups.ts', "'starfall'] },", "'starfall', 'fortress'] },")

# ---- the Lab
SIM = 'src/balance/sim.ts'
rep(R, SIM, "  KEEPER_RULES,\n", "  KEEPER_RULES,\n  HEART_RULES,\n")
rep(R, SIM, "      } else if (cr.type === 'ironwarden') {\n", """      } else if (cr.type === 'heartrift') {
        // S-526 The call (as in the game): under each share in HEART_RULES.callAt a Rift Champion steps out of each side rift.
        const k = cr.summonsUsed;
        if (k < HEART_RULES.callAt.length && cr.hp / Math.max(1, cr.maxHp) < HEART_RULES.callAt[k]) {
          cr.summonsUsed += 1;
          for (const road of HEART_RULES.callRoads) this.spawnCreature('riftchampion', HEART_RULES.callHp, 0, 0, false, road);
        }
      } else if (cr.type === 'ironwarden') {
""")
T = 'src/balance/testPlans.ts'
rep(R, T, "  nova: 'a',\n", "  nova: 'a',\n  fortress: 'b',\n")
rep(R, T, "  prismdrake: ['gammaray', 'sonic', 'arclance'],\n", "  prismdrake: ['gammaray', 'sonic', 'arclance'],\n  // S-526: what goes past the champion's shell and what goes past the Heart's, as their cards say.\n  riftchampion: ['gammaray', 'arclance', 'nova'],\n  heartrift: ['fortress', 'phasesniper', 'arclance'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'starfall' && t !== 'nova'\n", "t !== 'starfall' && t !== 'nova' && t !== 'fortress'\n")

# ---- cards
rep(R, 'src/data/intel.ts', "  // S-505 (Claude, W8-L4 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-526 (Claude, W8-L5 brief). New Spanish lines for the Spanish teacher review.
  heartrift: {
    id: 'heartrift',
    does: 'The beast that opens each rift. It comes up out of the pit in the final wave. It is huge and slow, and a thick shell stops most of each shot. When it is hurt, it sends for help: champions march out of the west rift and the east rift.',
    beats: 'A photon blast goes past the shell. Keep some towers on the last road for the champions.',
    esDoes: 'La bestia que abre cada rift. Sale del pozo en la última oleada. Es enorme y lenta, y un escudo grueso para casi todo cada disparo. Cuando la hieres, pide ayuda: salen campeones del rift del oeste y del rift del este.',
    esBeats: 'Una explosión de fotones atraviesa el escudo. Deja algunas torres en el último camino para los campeones.',
  },
  riftchampion: {
    id: 'riftchampion',
    does: 'The strongest beast that fights for the heart. It has a thick coat and a shell, so most shots do not hurt it much.',
    beats: 'A slow ring gives each tower more time to hit it. A zap, a beam or a photon blast goes past the shell.',
    esDoes: 'La bestia más fuerte que pelea por el corazón. Tiene una capa gruesa y un escudo, así que casi ningún disparo le hace mucho daño.',
    esBeats: 'Un anillo que frena les da a las torres más tiempo para darle. Una descarga eléctrica, un rayo láser o una explosión de fotones atraviesan el escudo.',
  },
  // S-505 (Claude, W8-L4 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-505 (Claude). New lines for the Spanish teacher review.\n  nova: {", """  // S-526 (Claude). New lines for the Spanish teacher review.
  fortress: {
    nameEs: 'Fortaleza de Fotones',
    descEs: 'Alcanza todo el camino desde un solo lugar. Tarda mucho en cargar, y luego una explosión ancha cae sobre el primero de la fila. Ninguna capa ni escudo la puede parar. Cuesta mucho construirla.',
    spec: {
      a: {
        nameEs: 'Fortaleza del Alba',
        descEs: 'Una explosión mucho más ancha, y carga un poco más rápido.',
      },
      b: {
        nameEs: 'Luz Final',
        descEs: 'Una explosión enorme en un lugar pequeño. Le pega fuerte al corazón.',
      },
    },
  },
  // S-505 (Claude). New lines for the Spanish teacher review.
  nova: {""")

# ---- the game
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  KEEPER_RULES,\n", "  KEEPER_RULES,\n  HEART_RULES,\n")
rep(R, E, "      } else if (cr.type === 'ashtitan') {\n        // S-279 The Ashfall Titan. Eruption", """      } else if (cr.type === 'heartrift') {
        // S-526 The Heart of the Rift. The call: under each share of its health in HEART_RULES.callAt one Rift Champion steps out of each
        // side rift. Same rule as the Balance Lab. No flash and no shake.
        const k = cr.summonsUsed;
        if (k < HEART_RULES.callAt.length && cr.hp / Math.max(1, cr.maxHp) < HEART_RULES.callAt[k]) {
          cr.summonsUsed += 1;
          for (const road of HEART_RULES.callRoads) {
            this.spawnCreature('riftchampion', HEART_RULES.callHp, 0, 0, false, road);
            const at = this.paths[road].pointAt(0.03);
            this.spawnFloatingText(at.x, at.y + 24, 'CHAMPION!', '#ddd6fe', 1.1);
          }
          this.spawnFloatingText(cr.x, cr.y - 128, 'IT CALLS FOR HELP!', '#ddd6fe', 1.1);
        }
      } else if (cr.type === 'ashtitan') {
        // S-279 The Ashfall Titan. Eruption""")
# the tower: the Nova Bomb's shot with its own picture
rep(R, E, "      } else if (def.type === 'nova') {\n        // S-505 Nova Bomb: ground and air.", "      } else if (def.type === 'nova' || def.type === 'fortress') {\n        // S-526: the Photon Fortress fires the same way: its own numbers, a very long reach, and a ball of light in place of a shell.\n        // S-505 Nova Bomb: ground and air.")
rep(R, E, "              arcHeight: 150, // S-505 look: AI Studio may restyle (a high, calm arc)\n", "              arcHeight: def.type === 'fortress' ? 210 : 150, // S-505 look: AI Studio may restyle (a high, calm arc)\n")
rep(R, E, "          this.rings.push({\n            x: p.tx,\n            y: p.ty,\n            r0: calm ? r : Math.min(22, r * 0.14),\n", """          // S-526 look: AI Studio may restyle. The Photon Fortress: one soft pale gold ring with a dark brown edge, to the exact edge of the blast.
          if (p.sourceDef?.type === 'fortress')
            this.rings.push({
              x: p.tx,
              y: p.ty,
              r0: calm ? r : Math.min(22, r * 0.14),
              r1: r,
              color: '#fde68a',
              lineWidth: calm ? 3 : isNovaShell ? 3 : 4,
              age: 0,
              life: 0.8,
              fillAlpha: calm ? 0 : 0.12,
              still: calm,
              photonStyle: true,
              fortressStyle: true,
            });
          else
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: calm ? r : Math.min(22, r * 0.14),
""")
rep(R, E, "this.damageCreature(cr, p.dmg, { damageType: 'true', source: 'nova', sourceDef: p.sourceDef });", "this.damageCreature(cr, p.dmg, { damageType: 'true', source: p.sourceDef?.type === 'fortress' ? 'fortress' : 'nova', sourceDef: p.sourceDef });")
rep(R, E, "  novaStyle?: boolean;\n", "  novaStyle?: boolean;\n  /** S-526 look-only flag: the Photon Fortress's ring, pale gold with a dark brown edge so it shows on the pale road. */\n  fortressStyle?: boolean;\n")
rep(R, E, "        if (r.novaStyle) {\n          // S-508 look", """        if (r.fortressStyle) {
          // S-526 look: AI Studio may restyle. Never flashes, no shadowBlur.
          if (r.fillAlpha && !r.still && rad > 2) {
            ctx.globalAlpha = fade * r.fillAlpha;
            ctx.fillStyle = '#fef3c7';
            ctx.beginPath();
            ctx.arc(rx, ry, rad, 0, Math.PI * 2);
            ctx.fill();
          }
          for (const [color, wide, a] of [['#3f2a07', r.lineWidth + 4.2, 0.8], [r.color, r.lineWidth, 0.95]] as Array<[string, number, number]>) {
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
        if (r.novaStyle) {
          // S-508 look""")
rep(R, E, "    for (const p of this.projectiles) {\n      if (p.kind === 'nova') {\n", """    for (const p of this.projectiles) {
      if (p.kind === 'nova' && p.sourceDef?.type === 'fortress') {
        // S-526 look: AI Studio may restyle. A round ball of pale gold light with a dark edge, and a soft shadow where it will land. No blink.
        const size = p.sourceDef.spec === 'b' ? 13 : p.sourceDef.spec === 'a' ? 19 : 16;
        const prog = Math.max(0, Math.min(1, p.progress));
        ctx.save();
        ctx.fillStyle = `rgba(41, 28, 8, ${(this.isCalmMotion() ? 0.22 : 0.1 + 0.26 * prog).toFixed(3)})`;
        ctx.beginPath();
        ctx.ellipse(p.tx, p.ty + 8, size * 1.5, size * 0.8, 0, 0, Math.PI * 2);
        ctx.fill();
        for (const [color, rad] of [['#3f2a07', size + 2.4], ['#f59e0b', size], ['#fde68a', size * 0.74], ['#fffbeb', size * 0.42]] as Array<[string, number]>) {
          ctx.fillStyle = color;
          ctx.beginPath();
          ctx.arc(p.x, p.y, rad, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();
        continue;
      }
      if (p.kind === 'nova') {
""")
rep(R, E, "      // S-365 look: Orbital Laser dish glows softly in the same steady blue while its beam is on (no blink, no shadowBlur).\n", """      // S-526 look: AI Studio may restyle. The Photon Fortress's lamp is dark after a shot and grows slowly brighter, once, until the next one.
      // The dark shade lies over the painted glass and lifts. Off when it is jammed and in calm motion.
      if (def.type === 'fortress' && (def.jamTimer || 0) <= 0 && !this.isCalmMotion()) {
        const load = Math.max(0, Math.min(1, 1 - Math.max(0, def.cd) * (this.getDefenderStats(def).rate || 0.12)));
        const ease = load * load * (3 - 2 * load);
        const lampW = drawW * 0.3;
        const lampH = drawH * 0.3;
        const lampY = -drawH * 0.735;
        if (ease < 0.98) {
          ctx.save();
          ctx.globalAlpha = 0.72 * (1 - ease);
          ctx.fillStyle = '#1c1917';
          this.roundRect(ctx, -lampW * 0.5, lampY - lampH * 0.5, lampW, lampH, 4);
          ctx.fill();
          ctx.restore();
        }
        if (ease > 0.02) {
          const glow = this.getFortressGlowSprite();
          const gw = drawW * (0.4 + ease * 0.85);
          ctx.save();
          ctx.globalAlpha = 0.06 + ease * 0.6;
          ctx.drawImage(glow, -gw * 0.5, lampY - gw * 0.5, gw, gw);
          ctx.restore();
        }
      }

      // S-365 look: Orbital Laser dish glows softly in the same steady blue while its beam is on (no blink, no shadowBlur).
""")
rep(R, E, "  private getNovaCoreGlowSprite(): HTMLCanvasElement {\n", """  // S-526 look: the soft gold light round the Photon Fortress's lamp, drawn once and reused.
  private fortressGlowCache: HTMLCanvasElement | null = null;
  private getFortressGlowSprite(): HTMLCanvasElement {
    if (this.fortressGlowCache) return this.fortressGlowCache;
    const off = document.createElement('canvas');
    off.width = 96;
    off.height = 96;
    const c = off.getContext('2d')!;
    const grad = c.createRadialGradient(48, 48, 2, 48, 48, 48);
    grad.addColorStop(0, 'rgba(255, 251, 235, 0.95)');
    grad.addColorStop(0.34, 'rgba(253, 230, 138, 0.62)');
    grad.addColorStop(0.7, 'rgba(251, 191, 36, 0.2)');
    grad.addColorStop(1, 'rgba(251, 191, 36, 0)');
    c.fillStyle = grad;
    c.fillRect(0, 0, 96, 96);
    this.fortressGlowCache = off;
    return off;
  }

  private getNovaCoreGlowSprite(): HTMLCanvasElement {
""")
rep(R, E, "this.buildSel === 'prism' || this.buildSel === 'photonspire' || this.buildSel === 'drone'", "this.buildSel === 'prism' || this.buildSel === 'photonspire' || this.buildSel === 'fortress' || this.buildSel === 'drone'")
rep(R, E, "def.type === 'tesla' || def.type === 'prism' || def.type === 'photonspire'\n", "def.type === 'tesla' || def.type === 'prism' || def.type === 'photonspire' || def.type === 'fortress'\n")
# the creatures: colors, falls, sizes, walks
rep(R, E, "cr.type === 'gloommoth' || cr.type === 'prismdrake'\n          ? '#a78bfa'", "cr.type === 'gloommoth' || cr.type === 'prismdrake' || cr.type === 'riftchampion' || cr.type === 'heartrift'\n          ? '#a78bfa'")
rep(R, E, "cr.type !== 'gloommoth' && cr.type !== 'prismdrake') {\n        this.spawnBurst", "cr.type !== 'gloommoth' && cr.type !== 'prismdrake' && cr.type !== 'riftchampion' && cr.type !== 'heartrift') {\n        this.spawnBurst")
rep(R, E, "            ? 'THE KEEPER FALLS!'\n", "            ? 'THE KEEPER FALLS!'\n            : cr.type === 'heartrift'\n            ? 'THE HEART BREAKS!'\n")
rep(R, E, "        } else {\n          this.spawnExplosion(cr.x, cr.y - 26, 175, 'boss', { shake: 15, crater: true });\n", """        } else if (cr.type === 'heartrift') {
          // S-526 look: AI Studio may restyle. The Heart cracks down the middle, and its two halves lean apart and go dark over 1.4 seconds. No
          // flash, no bright rings, no screen shake.
          this.heartBreakups.push({ x: cr.x, y: cr.y, facingLeft: cr.vx < -0.05, age: 0, life: 1.4 });
          this.spawnFloatingText(cr.x, cr.y - 96, bossTitle, '#fbbf24', 1.45);
        } else {
          this.spawnExplosion(cr.x, cr.y - 26, 175, 'boss', { shake: 15, crater: true });
""")
rep(R, E, "      } else if (cr.type === 'mirrorknight') {\n        // S-472 look: Mirror Knight sinks", "      } else if (cr.type === 'riftchampion') {\n        // S-526 look: AI Studio may restyle. The Rift Champion sinks to one knee and its plates come apart, as the Mirror Knight's do.\n        this.mirrorKnightBreakups.push({ x: cr.x, y: cr.y, facingLeft: cr.vx < -0.05, age: 0, life: 0.7, champion: true });\n      } else if (cr.type === 'mirrorknight') {\n        // S-472 look: Mirror Knight sinks")
rep(R, E, "  private mirrorKnightBreakups: Array<{ x: number; y: number; facingLeft: boolean; age: number; life: number }> = [];", "  private mirrorKnightBreakups: Array<{ x: number; y: number; facingLeft: boolean; age: number; life: number; champion?: boolean }> = []; // S-526: champion\n  private heartBreakups: Array<{ x: number; y: number; facingLeft: boolean; age: number; life: number }> = []; // S-526")
rep(R, E, "    this.mirrorKnightBreakups = [];\n", "    this.mirrorKnightBreakups = [];\n    this.heartBreakups = []; // S-526\n")
rep(R, E, "    for (let i = this.mirrorKnightBreakups.length - 1; i >= 0; i--) {\n", """    for (let i = this.heartBreakups.length - 1; i >= 0; i--) {
      const fx = this.heartBreakups[i]; // S-526
      fx.age += dt;
      if (fx.age >= fx.life) this.heartBreakups.splice(i, 1);
    }
    for (let i = this.mirrorKnightBreakups.length - 1; i >= 0; i--) {
""")
rep(R, E, "    for (const fx of this.mirrorKnightBreakups) {\n", "    for (const fx of this.heartBreakups) items.push({ y: fx.y - 2, draw: () => this.drawHeartBreakup(ctx, fx) }); // S-526\n    for (const fx of this.mirrorKnightBreakups) {\n")
rep(R, E, "  private drawMirrorKnightBreakup(\n    ctx: CanvasRenderingContext2D,\n    fx: { x: number; y: number; facingLeft: boolean; age: number; life: number }\n  ) {\n    const sprite = this.sprites?.sprites['mirrorknight'];", "  private drawMirrorKnightBreakup(\n    ctx: CanvasRenderingContext2D,\n    fx: { x: number; y: number; facingLeft: boolean; age: number; life: number; champion?: boolean }\n  ) {\n    const sprite = this.sprites?.sprites[fx.champion ? 'riftchampion' : 'mirrorknight']; // S-526")
rep(R, E, "  // S-472 look: Mirror Knight sinks to one knee and its mirrored plates crumble softly over ~0.6s (no bright flash; calm motion fades gently in place).\n", """  // S-526 look: AI Studio may restyle. The Heart of the Rift falls in two halves that lean apart, sink a little and fade. Calm motion: it fades in place.
  private drawHeartBreakup(ctx: CanvasRenderingContext2D, fx: { x: number; y: number; facingLeft: boolean; age: number; life: number }) {
    const sprite = this.sprites?.sprites['heartrift'];
    if (!sprite) return;
    const p = Math.max(0, Math.min(1, fx.age / Math.max(0.01, fx.life)));
    const drawH = 184;
    const drawW = drawH * (sprite.width / Math.max(1, sprite.height));
    const lean = this.isCalmMotion() ? 0 : p * p;
    ctx.save();
    ctx.translate(fx.x, fx.y);
    if (fx.facingLeft) ctx.scale(-1, 1);
    ctx.globalAlpha = Math.max(0, 1 - p * p);
    for (const side of [-1, 1]) {
      ctx.save();
      ctx.translate(side * lean * 26, lean * 12);
      ctx.rotate(side * lean * 0.34);
      ctx.beginPath();
      ctx.rect(side < 0 ? -drawW * 0.6 : 0, -drawH, drawW * 0.6, drawH * 1.2);
      ctx.clip();
      ctx.drawImage(sprite.canvas, -drawW * 0.5, -drawH * 0.9, drawW, drawH);
      ctx.restore();
    }
    ctx.restore();
  }

  // S-472 look: Mirror Knight sinks to one knee and its mirrored plates crumble softly over ~0.6s (no bright flash; calm motion fades gently in place).
""")
rep(R, E, "      if (cr.type === 'overlord' || cr.type === 'vaultkeeper') {\n        // S-365 and S-367 look", "      if (cr.type === 'overlord' || cr.type === 'vaultkeeper' || cr.type === 'heartrift') {\n        // S-365 and S-367 look")
rep(R, E, "      cr.type === 'ashtitan' || cr.type === 'overlord' || cr.type === 'vaultkeeper'\n        ? 52\n", "      cr.type === 'ashtitan' || cr.type === 'overlord' || cr.type === 'vaultkeeper'\n        ? 52\n        : cr.type === 'heartrift'\n        ? 72\n")
rep(R, E, "        : cr.type === 'mirrorknight'\n        ? 26\n", "        : cr.type === 'mirrorknight' || cr.type === 'riftchampion'\n        ? 26\n")
rep(R, E, "          ? 'rgba(147, 197, 253, 0.8)' // S-362: a steady pale blue ring\n", "          ? 'rgba(147, 197, 253, 0.8)' // S-362: a steady pale blue ring\n          : cr.type === 'heartrift'\n          ? 'rgba(196, 181, 253, 0.8)' // S-526: a steady pale violet ring\n")
rep(R, E, "cr.type === 'overlord' || cr.type === 'vaultkeeper' || cr.type === 'vaultguardian' || cr.type === 'voidhulk'", "cr.type === 'overlord' || cr.type === 'vaultkeeper' || cr.type === 'heartrift' || cr.type === 'riftchampion' || cr.type === 'vaultguardian' || cr.type === 'voidhulk'")
repn(E, "      : cr.type === 'voidhulk'\n      ? calmLocomotion\n", "      : cr.type === 'voidhulk' || cr.type === 'heartrift'\n      ? calmLocomotion\n", 2)  # a heavy walk on four legs
repn(E, "      : cr.type === 'mirrorknight'\n      ? calmLocomotion\n", "      : cr.type === 'mirrorknight' || cr.type === 'riftchampion'\n      ? calmLocomotion\n", 2)
rep(R, E, "        : cr.type === 'vaultkeeper'\n        ? 156\n", "        : cr.type === 'vaultkeeper'\n        ? 156\n        : cr.type === 'heartrift'\n        ? 184\n        : cr.type === 'riftchampion'\n        ? 112\n")
rep(R, E, "    if (cr.type === 'vaultkeeper') {\n      const nameTop", "    if (cr.type === 'vaultkeeper' || cr.type === 'heartrift') {\n      const nameTop")
SP = 'src/game/sprites.ts'
rep(R, SP, "  | 'gloommoth'\n  | 'prismdrake'\n", "  | 'gloommoth'\n  | 'prismdrake'\n  | 'fortress'\n  | 'riftchampion'\n  | 'heartrift'\n")
row = re.search(r"^  prismdrake: '.*\n", open(f'{R}/{SP}', encoding='utf8').read(), re.M).group(0)
rep(R, SP, row, row + "  fortress: '/src/assets/images/sprite_photon_fortress_1798502295624.jpg', // S-526\n  riftchampion: '/src/assets/images/sprite_rift_champion_1798502549541.jpg', // S-526\n  heartrift: '/src/assets/images/" + HEART_PIC + "', // S-526\n")

rep(R, SP, "  rifthydra: [[0.678, 0.222], [0.513, 0.316], [0.451, 0.775]],\n", "  rifthydra: [[0.678, 0.222], [0.513, 0.316], [0.451, 0.775]],\n  // S-526: between the Rift Champion's body and its staff; between the Heart's front and back legs.\n  riftchampion: [[0.643, 0.546]],\n  heartrift: [[0.469, 0.828]],\n")
print('S-526 applied')
