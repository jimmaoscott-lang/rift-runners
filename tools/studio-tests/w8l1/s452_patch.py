"""S-452 (Claude, Dec 25): the Photon Cannon, the Rift Wraith and the Void Hulk, in the game and the Balance Lab. Apply after S-451.
The numbers are the Power Plan's (locked Dec 9). Usage: python3 s452_patch.py ROOT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]; L = 'src/data/level1.ts'; E = 'src/game/CanvasBattleEngine.ts'
def repn(path, old, new, n):
    p = f'{R}/{path}'; s = open(p, encoding='utf8').read(); assert s.count(old) == n, (path, s.count(old), old[:90]); open(p, 'w', encoding='utf8').write(s.replace(old, new))
rep(R, L, "  | 'ion'\n  | 'phasesniper';", "  | 'ion'\n  | 'phasesniper'\n  | 'photon';")
rep(R, L, "  | 'vaultdrake'\n  | 'vaultkeeper';", "  | 'vaultdrake'\n  | 'vaultkeeper'\n  | 'riftwraith'\n  | 'voidhulk';")
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("        name: 'Void Round',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-452: Photon Cannon (World 8 Level 1). A slow, wide blast of light that can reach two roads, ground and air. Its damage is true
  // damage: no coat, shell or sand takes anything off it. Both specialties open with the tower. The planned numbers (Power Plan,
  // locked Dec 9). The Balance Lab fights it as behavior 'ember' with true damage. Do not change without Claude.
  photon: {
    id: 'photon',
    name: 'Photon Cannon',
    shortName: 'Photon',
    desc: 'It sends out a wide blast of light that can reach two roads. Thick plates do not stop the blast, and it can hurt a wraith or a jet. It takes a long time to load, so set it where a lot of beasts pass.',
    kind: 'tower',
    cost: 260,
    up: [175, 260],
    behavior: 'ember',
    damageType: 'true',
    levels: [
      { dmg: 47, range: 11, rate: 0.45, splash: 3.0 },
      { dmg: 67.7, range: 11, rate: 0.45, splash: 3.0 },
      { dmg: 94, range: 11, rate: 0.45, splash: 3.0 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Photon Burst',
        desc: 'A much wider blast.',
        cost: 340,
        stats: { dmg: 94, range: 11.5, rate: 0.48, splash: 4.0 },
      },
      b: {
        id: 'b',
        name: 'Photon Lance',
        desc: 'A tight blast with twice the power.',
        cost: 340,
        stats: { dmg: 188.1, range: 12, rate: 0.42, splash: 1.8 },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'ion',\n  'phasesniper',\n];", "  'ion',\n  'phasesniper',\n  'photon',\n];")
old = "    armor: 0.55,\n    shielded: true,\n    noHold: true,\n  },\n};\n\nexport const HERO_POWERS"
rep(R, L, old, """    armor: 0.55,
    shielded: true,
    noHold: true,
  },
  // S-452: World 8 Level 1 creatures, the planned numbers (Power Plan, locked Dec 9). The Rift Wraith follows the Sand Wraith rule
  // (phase): only light or true damage hurts it until an Ion Beam makes it solid. The Void Hulk is slow and thickly plated, and a
  // slow does half as much to it. Do not change without Claude.
  riftwraith: {
    id: 'riftwraith',
    name: 'Rift Wraith',
    hp: 420,
    speed: 1.4,
    anchor: 3,
    shards: 9,
    hit: 18,
    size: 1.2,
    phase: true,
  },
  voidhulk: {
    id: 'voidhulk',
    name: 'Void Hulk',
    hp: 1500,
    speed: 0.6,
    anchor: 6,
    shards: 26,
    hit: 18,
    size: 1.2,
    slowResist: 0.5,
    armor: 0.55,
  },
};

export const HERO_POWERS""")
rep(R, 'src/components/BattleHUD.tsx', "'ion', 'phasesniper'].includes(snap.selectedDef.type)", "'ion', 'phasesniper', 'photon'].includes(snap.selectedDef.type)")
# ---- the Lab
T = 'src/balance/testPlans.ts'
rep(R, T, "  phasesniper: 'b',\n", "  phasesniper: 'b',\n  photon: 'a',\n")
rep(R, T, "  vaultkeeper: [],\n", "  vaultkeeper: [],\n  // S-452: the Wraith's card says light and the ion beam; the Hulk's says the light cannon.\n  riftwraith: ['ion', 'photon', 'prism'],\n  voidhulk: ['photon', 'phasesniper', 'ion'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'ion' && t !== 'phasesniper'\n", "t !== 'ion' && t !== 'phasesniper' && t !== 'photon'\n")
# ---- cards
rep(R, 'src/data/intel.ts', "  // S-437 (Claude, W7-L5 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-452 (Claude, W8-L1 brief). New Spanish lines for the Spanish teacher review.
  riftwraith: {
    id: 'riftwraith',
    does: 'A fast wraith from inside the rift. Shots and blasts go right past it.',
    beats: 'Light can hurt it, and the ion beam makes it solid for a moment. It has more health than a sand wraith.',
    esDoes: 'Un espectro rápido que viene de dentro de la grieta. Los disparos y las explosiones lo atraviesan sin hacerle daño.',
    esBeats: 'La luz le hace daño, y el rayo de iones lo vuelve sólido por un momento. Tiene más vida que un espectro de arena.',
  },
  voidhulk: {
    id: 'voidhulk',
    does: 'A giant beast with thick plates from head to foot. It is slow, and frost can not slow it much more.',
    beats: 'The light cannon goes right through the plates. Start to hit it early and do not stop.',
    esDoes: 'Una bestia gigante con placas gruesas de la cabeza a los pies. Es lenta, y la escarcha no puede frenarla mucho más.',
    esBeats: 'El cañón de luz atraviesa las placas. Empieza a pegarle pronto y no pares.',
  },
  // S-437 (Claude, W7-L5 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-437 (Claude). New lines for the Spanish teacher review.\n  phasesniper: {", """  // S-452 (Claude). New lines for the Spanish teacher review.
  photon: {
    nameEs: 'Cañón de Fotones',
    descEs: 'Lanza una explosión ancha de luz que puede alcanzar dos caminos. Las placas gruesas no paran la explosión, y puede hacerle daño a un espectro o a un jet. Tarda mucho en cargar, así que ponlo donde pasan muchas bestias.',
    spec: {
      a: {
        nameEs: 'Estallido de Fotones',
        descEs: 'Una explosión mucho más ancha.',
      },
      b: {
        nameEs: 'Lanza de Fotones',
        descEs: 'Una explosión estrecha con el doble de fuerza.',
      },
    },
  },
  // S-437 (Claude). New lines for the Spanish teacher review.
  phasesniper: {""")
# ---- the game: the shot
rep(R, E, "'cryo' | 'rocket' | 'plasma';\n  // S-235", "'cryo' | 'rocket' | 'plasma' | 'photon';\n  // S-235")
rep(R, E, "      } else if (def.type === 'mortar') {\n", """      } else if (def.type === 'photon') {
        // S-452 Photon Cannon: ground and air. A slow ball of light that bursts over the splash where it lands. True damage, so no
        // coat, shell or sand cuts it. Target and timing match the Balance Lab (an Ember Cannon shot). Change no number here
        // without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 11) * this.RANGE_UNIT_PX;
          const target =
            this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              ),
              def.targetMode
            )[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 0.45);
            def.recoil = 0.6;
            def.facingLeft = target.x < def.pad.x;
            // S-452 look: the ball starts at the mouth of the barrel.
            const mx = def.pad.x + (def.facingLeft ? -20 : 20);
            const my = def.pad.y - 70;
            this.projectiles.push({
              kind: 'photon',
              sourceDef: def,
              sx: mx,
              sy: my,
              x: mx,
              y: my,
              tx: target.x,
              ty: target.y - 16,
              target,
              progress: 0,
              duration: Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              arcHeight: 26,
              dmg: st.dmg || 47,
              splashRadius: (st.splash || 3) * this.RANGE_UNIT_PX,
              color: '#fde68a',
            });
            sound.sfx('cannonFire', 60);
          }
        }
      } else if (def.type === 'mortar') {
""")
rep(R, E, "p.kind === 'cryo' || p.kind === 'plasma' ? 14", "p.kind === 'cryo' || p.kind === 'plasma' || p.kind === 'photon' ? 14")
rep(R, E, "        } else if (p.kind === 'plasma') {\n          // S-279:", """        } else if (p.kind === 'photon') {
          // S-452: the light bursts. Every creature within the splash, ground or air, takes true damage.
          const r = p.splashRadius || 0;
          // S-452 look: AI Studio may restyle. One soft gold ring opens to the exact edge of the blast and fades in half a second.
          // No flash, no shake. Calm motion: a plain thin ring that does not move.
          const calm = this.isCalmMotion();
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: calm ? r : 14,
            r1: r,
            color: '#fcd98a',
            lineWidth: calm ? 2 : 4,
            age: 0,
            life: 0.5,
            fillAlpha: calm ? 0 : 0.14,
            still: calm,
          });
          for (const cr of this.creatures) {
            if (!cr.alive) continue;
            if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
              this.damageCreature(cr, p.dmg, { damageType: 'true', source: 'photon', sourceDef: p.sourceDef });
            }
          }
          sound.sfx('explosion', 40);
        } else if (p.kind === 'plasma') {
          // S-279:""")
rep(R, E, "    for (const p of this.projectiles) {\n      if (p.kind === 'plasma') {\n", """    for (const p of this.projectiles) {
      if (p.kind === 'photon') {
        // S-452 look: AI Studio may restyle. A pale gold ball of light with a soft, steady edge. It never blinks.
        const size = p.sourceDef?.spec === 'a' ? 1.2 : p.sourceDef?.spec === 'b' ? 0.85 : 1;
        ctx.save();
        ctx.translate(p.x, p.y);
        const glow = ctx.createRadialGradient(0, 0, 2, 0, 0, 22 * size);
        glow.addColorStop(0, '#fffbeb');
        glow.addColorStop(0.4, 'rgba(253, 230, 138, 0.85)');
        glow.addColorStop(1, 'rgba(245, 158, 11, 0)');
        ctx.fillStyle = glow;
        ctx.beginPath();
        ctx.arc(0, 0, 22 * size, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#fffbeb';
        ctx.strokeStyle = '#d99a2b';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(0, 0, 9 * size, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.restore();
        continue;
      }
      if (p.kind === 'plasma') {
""")
rep(R, E, "this.buildSel === 'ion' || this.buildSel === 'phasesniper'\n", "this.buildSel === 'ion' || this.buildSel === 'phasesniper' || this.buildSel === 'photon'\n")
rep(R, E, "def.type === 'ion' || def.type === 'phasesniper'\n        ? 104", "def.type === 'ion' || def.type === 'phasesniper' || def.type === 'photon'\n        ? 104")
rep(R, E, "def.type === 'phasesniper' || def.type === 'foam'", "def.type === 'phasesniper' || def.type === 'photon' || def.type === 'foam'")
# ---- the creatures' looks: the Wraith floats like the Sand Wraith with violet wisps; the Hulk walks like the Vault Guardian, with dust
rep(R, E, "          : cr.type === 'vaultkeeper'\n          ? '#fcd34d'\n          : '#a3e635';", "          : cr.type === 'vaultkeeper'\n          ? '#fcd34d'\n          : cr.type === 'riftwraith' || cr.type === 'voidhulk'\n          ? '#a78bfa'\n          : '#a3e635';")
rep(R, E, "            const palette = ['#f5e1bc', '#e4c38c', '#cfa468'];\n", "            // S-452 look: a Rift Wraith leaves violet wisps in place of sand.\n            const palette = cr.type === 'riftwraith' ? ['#ddd6fe', '#a78bfa', '#7c6bd6'] : ['#f5e1bc', '#e4c38c', '#cfa468'];\n")
rep(R, E, "      ctx.globalAlpha = 0.64 + 0.36 * sv;\n", "      // S-452 look: the Rift Wraith is dark, so it is drawn a little less see-through and shows up on the grey rock.\n      const seeThrough = cr.type === 'riftwraith' ? 0.8 : 0.64;\n      ctx.globalAlpha = seeThrough + (1 - seeThrough) * sv;\n")
rep(R, E, "            ctx.fillStyle = '#5c4427';\n", "            ctx.fillStyle = cr.type === 'riftwraith' ? '#2e2550' : '#5c4427';\n")
rep(R, E, "      if (cr.type === 'vaultguardian' && !this.isCalmMotion() &&", "      if ((cr.type === 'vaultguardian' || cr.type === 'voidhulk') && !this.isCalmMotion() &&")
rep(R, E, "      cr.type === 'ashtitan' || cr.type === 'overlord' || cr.type === 'vaultkeeper'\n        ? 52\n", "      cr.type === 'ashtitan' || cr.type === 'overlord' || cr.type === 'vaultkeeper'\n        ? 52\n        : cr.type === 'voidhulk'\n        ? 48\n")
rep(R, E, "        : cr.type === 'sandwraith' || cr.type === 'shadowtwin'\n        ? 24\n", "        : cr.type === 'sandwraith' || cr.type === 'riftwraith' || cr.type === 'shadowtwin'\n        ? 24\n")
rep(R, E, "cr.type === 'vaultkeeper' || cr.type === 'vaultguardian' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'", "cr.type === 'vaultkeeper' || cr.type === 'vaultguardian' || cr.type === 'voidhulk' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'")
repn(E, "        : cr.type === 'sandwraith'\n        ? 'rgba", "        : cr.type === 'sandwraith' || cr.type === 'riftwraith'\n        ? 'rgba", 1)
repn(E, "        : cr.type === 'sandwraith'\n        ? calmLocomotion\n", "        : cr.type === 'sandwraith' || cr.type === 'riftwraith'\n        ? calmLocomotion\n", 1)
repn(E, "      : cr.type === 'sandwraith'\n      ? calmLocomotion\n", "      : cr.type === 'sandwraith' || cr.type === 'riftwraith'\n      ? calmLocomotion\n", 2)
repn(E, "      : cr.type === 'vaultguardian'\n      ? calmLocomotion\n", "      : cr.type === 'vaultguardian' || cr.type === 'voidhulk'\n      ? calmLocomotion\n", 2)
rep(R, E, "        : cr.type === 'sandwraith'\n        ? 88\n", "        : cr.type === 'sandwraith'\n        ? 88\n        : cr.type === 'riftwraith'\n        ? 98\n        : cr.type === 'voidhulk'\n        ? 122\n")
rep(R, E, "cr.type === 'runegolem' || cr.type === 'gildedbeetle'\n      ? 60\n", "cr.type === 'runegolem' || cr.type === 'gildedbeetle' || cr.type === 'voidhulk'\n      ? 60\n")
# ---- pictures
SP = 'src/game/sprites.ts'
rep(R, SP, "  | 'vaultdrake'\n  | 'vaultkeeper'\n", "  | 'vaultdrake'\n  | 'vaultkeeper'\n  | 'photon'\n  | 'riftwraith'\n  | 'voidhulk'\n")
g = re.search(r"^  vaultkeeper: '/src.*\n", open(f'{R}/{SP}', encoding='utf8').read(), re.M).group(0)
rep(R, SP, g, g + "  photon: '/src/assets/images/sprite_photon_cannon_1798226651233.jpg', // S-452\n  riftwraith: '/src/assets/images/sprite_rift_wraith_1798226765276.jpg', // S-452\n  voidhulk: '/src/assets/images/sprite_void_hulk_1798226902733.jpg', // S-452\n")
for f in ('sprite_photon_cannon_1798226651233', 'sprite_rift_wraith_1798226765276', 'sprite_void_hulk_1798226902733'): assert os.path.exists(f'{R}/src/assets/images/{f}.jpg'), f
print('S-452 applied')
