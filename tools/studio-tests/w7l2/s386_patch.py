"""S-386 (Claude, Dec 23): Arc Lance, Rune Golem (rune shell) and Glyph Wisp, in the game and the Lab. Apply once to a
scratch Studio copy after S-381 and S-382. The three pictures are stand-ins until Mr. Scott's are banked: the prompt tells
AI Studio to point the three lines at the new files. Usage: python3 -I s386_patch.py ROOT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'orbital'\n  | 'chrono';", "  | 'orbital'\n  | 'chrono'\n  | 'arclance';")
rep(R, L, "  | 'vaultguardian'\n  | 'tombswarm';", "  | 'vaultguardian'\n  | 'tombswarm'\n  | 'runegolem'\n  | 'glyphwisp';")
rep(R, L, """        desc: 'Time speeds up for the beasts in the ring. They rust and crack.',
        cost: 215,
        stats: { range: 9.5, slow: 0.45, dps: 30 },
      },
    },
  },
};
""", """        desc: 'Time speeds up for the beasts in the ring. They rust and crack.',
        cost: 215,
        stats: { range: 9.5, slow: 0.45, dps: 30 },
      },
    },
  },
  // S-386: Arc Lance (World 7 Level 2). One straight bolt at one creature, ground or air, far down the road, like a Rail
  // Turret, and the bolt is a zap: it cracks a rune shell and does nothing to a Storm Mech. The planned cost, reach and
  // damage (Power Plan, locked Dec 9); it fires once a second (planned 0.7; W7-L2 brief), Breaker Lance 0.9. Arc Spear is
  // locked on Rune Hall (lockedSpecs) and opens in World 8. The Balance Lab fights it as a Rail Turret with zap damage
  // (behavior 'rail', damageType 'electric'). Do not change without Claude.
  arclance: {
    id: 'arclance',
    name: 'Arc Lance',
    shortName: 'Arc',
    desc: 'It shoots a bolt of sparks far down the road. The bolt is a zap, so it cracks a rune shell. It hits one beast at a time, so aim it at the strongest beast.',
    kind: 'tower',
    cost: 190,
    up: [130, 190],
    behavior: 'rail',
    damageType: 'electric',
    levels: [
      { dmg: 38.7, range: 12.0, rate: 1.0 },
      { dmg: 55.8, range: 12.0, rate: 1.0 },
      { dmg: 77.4, range: 12.0, rate: 1.0 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Arc Spear',
        desc: 'The bolt goes through up to four beasts in a line.',
        cost: 260,
        stats: { dmg: 84.4, range: 12.5, rate: 1.0, pierceCount: 4 },
      },
      b: {
        id: 'b',
        name: 'Breaker Lance',
        desc: 'A much harder bolt. It strips the metal coat from a beast, too.',
        cost: 260,
        stats: { dmg: 126.6, range: 12.5, rate: 0.9, armorShred: 4 },
      },
    },
  },
};
""")
rep(R, L, "  'orbital',\n  'chrono',\n];", "  'orbital',\n  'chrono',\n  'arclance',\n];")
rep(R, L, "  /** S-268: the first shot that hurts it starts a charge", """  /** S-386: a rune shell (the Rune Golem). A zap breaks it for a few seconds; any other hit does a third (RUNE_RULES). */
  runeShield?: boolean;
  /** S-268: the first shot that hurts it starts a charge""")
rep(R, L, """export const CHARGE_RULES = { sprintSeconds: 2, speedMult: 2, restSeconds: 3 };
""", """export const CHARGE_RULES = { sprintSeconds: 2, speedMult: 2, restSeconds: 3 };

// S-386 (Claude, W7-L2 brief; Mr. Scott, Dec 22: only a zap breaks it): the rune shell of a creature with runeShield (the
// Rune Golem). While the shell is up, every hit that is not a zap does passShare of its harm, light and blasts too. A zap
// does full harm and breaks the shell for downSeconds; each zap starts that time again. Then the shell grows back. The
// game engine and the Balance Lab both read this. Do not change without Claude.
export const RUNE_RULES = { passShare: 0.33, downSeconds: 4 } as const;
""")
p = open(f'{R}/src/balance/planned/plannedCreatures.ts', encoding='utf8').read()
def plan(id_, drop):
    blk = re.search(r'"%s": \{(.*?)\n  \}' % id_, p, re.S).group(1)
    return '\n'.join(f"    {k}: {v}," for k, v in re.findall(r'"(\w+)": ([^,\n]+)', blk) if k not in ('id', 'name', 'first', *drop))
s = open(f'{R}/{L}', encoding='utf8').read(); i = s.index("  tombswarm: {\n    id: 'tombswarm',"); j = s.index('\n  },\n};', i)
new = f"""
  }},
  // S-386: World 7 Level 2 creatures, the planned numbers (Power Plan, locked Dec 9). The Rune Golem has a rune shell
  // (RUNE_RULES) in place of the planned plain shield. The Glyph Wisp walks the road and is hidden (camo); it is plainly
  // visible on Easy, as every hidden creature is (Mr. Scott, Dec 20). Do not change without Claude.
  runegolem: {{
    id: 'runegolem',
    name: 'Rune Golem',
{plan('runegolem', ('shielded', 'shieldRegrows'))}
    runeShield: true,
  }},
  glyphwisp: {{
    id: 'glyphwisp',
    name: 'Glyph Wisp',
{plan('glyphwisp', ())}
    camoEasyVisible: true,"""
s = s[:j] + new + s[j:]; open(f'{R}/{L}', 'w', encoding='utf8').write(s)

rep(R, 'src/components/BattleHUD.tsx', "'radar', 'missile', 'orbital'].includes(snap.selectedDef.type)", "'radar', 'missile', 'orbital', 'arclance'].includes(snap.selectedDef.type)")

SIM = 'src/balance/sim.ts'
rep(R, SIM, "  railCannotHurt,\n", "  railCannotHurt,\n  RUNE_RULES,\n")
rep(R, SIM, "  shielded?: boolean;\n", "  shielded?: boolean;\n  runeShield?: boolean;\n")
rep(R, SIM, "    if (dType === 'rail' && railCannotHurt(cfg)) return;\n", """    if (dType === 'rail' && railCannotHurt(cfg)) return;
    // S-386: the rune shell (Rune Golem). A zap breaks it for a few seconds; any other hit is cut while it is up. As in the game.
    if (cfg.runeShield) {
      if (dType === 'electric') (cr as any).runeDownUntil = this.simClock + RUNE_RULES.downSeconds;
      else if (!((cr as any).runeDownUntil > this.simClock)) dmg = dmg * RUNE_RULES.passShare;
    }
""")

E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  railCannotHurt,\n", "  railCannotHurt,\n  RUNE_RULES,\n")
rep(R, E, "  /** S-373: seconds left of the Chrono Tower's pale tint. */\n", """  /** S-386: seconds the Rune Golem's shell stays broken (0 or none = the shell is up). */
  runeDown?: number;
  /** S-386 look: how clearly the shell is drawn (0 to 1), a soft glint when it cuts a hit, and when the last glint began. */
  runeVis?: number;
  runeGlint?: number;
  runeGlintAt?: number;
  /** S-373: seconds left of the Chrono Tower's pale tint. */
""")
rep(R, E, "    const ignoresArmor = Boolean(opts?.armorPierce) || dType === 'true' || dType === 'acid';\n    const armorFactor", """    // S-386: the rune shell (Rune Golem, RUNE_RULES). A zap does full harm and breaks it for a few seconds; any other hit is
    // cut to a third while it is up. The Balance Lab does the same.
    let runeHit = false;
    if (cfg.runeShield) {
      if (dType === 'electric') {
        if (!((cr.runeDown || 0) > 0)) this.spawnFloatingText(cr.x, cr.y - 74, 'SHELL CRACKED!', '#5eead4', 0.95);
        cr.runeDown = RUNE_RULES.downSeconds;
      } else if (!((cr.runeDown || 0) > 0)) {
        dmg = dmg * RUNE_RULES.passShare;
        runeHit = true;
        if (cr.resistTextCd <= 0) {
          cr.resistTextCd = 2.6;
          this.spawnFloatingText(cr.x, cr.y - 56, 'RUNE SHELL', '#99f6e4', 0.78);
        }
        // S-386 look: a soft glint on the ring of runes, at most once a second of real time; none in calm motion.
        if (!this.isCalmMotion() && this.clock - (cr.runeGlintAt ?? -9) >= 1) {
          cr.runeGlintAt = this.clock;
          cr.runeGlint = 0.4;
        }
      }
    }

    const ignoresArmor = Boolean(opts?.armorPierce) || dType === 'true' || dType === 'acid';
    const armorFactor""")
rep(R, E, "    const heavilyResisted = shieldHit || typeResist >= 0.4", "    const heavilyResisted = shieldHit || runeHit || typeResist >= 0.4")
rep(R, E, """      if (cr.armorShredTimer > 0) {
        cr.armorShredTimer = Math.max(0, cr.armorShredTimer - dt);
      }
""", """      if (cr.armorShredTimer > 0) {
        cr.armorShredTimer = Math.max(0, cr.armorShredTimer - dt);
      }
      // S-386: the broken rune shell grows back. The ring fades out in about 0.4 s and in again in about 0.8 s.
      if (CREATURES[cr.type].runeShield) {
        if ((cr.runeDown || 0) > 0) cr.runeDown = Math.max(0, (cr.runeDown || 0) - dt);
        if ((cr.runeGlint || 0) > 0) cr.runeGlint = Math.max(0, (cr.runeGlint || 0) - dt);
        const up = !((cr.runeDown || 0) > 0);
        cr.runeVis = Math.max(0, Math.min(1, (cr.runeVis ?? 1) + (up ? dt / 0.8 : -dt / 0.4)));
      }
""")
rep(R, E, "      } else if (def.type === 'spike') {\n        const rangePx = (st.radius || st.range || 2.2)", """      } else if (def.type === 'arclance') {
        // S-386 Arc Lance: one straight bolt of zap at one creature, ground or air (Arc Spear: up to pierceCount in a line).
        // The same shot as the Rail Turret with zap damage, so it breaks a rune shell and does nothing to a Storm Mech. The
        // Balance Lab fights the same way (behavior 'rail', damageType 'electric'). Change no number here without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 12) * this.RANGE_UNIT_PX;
          const primary = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode,
            true
          )[0];
          if (primary) {
            def.cd = 1 / (st.rate || 1);
            def.recoil = 0.5;
            def.facingLeft = primary.x < def.pad.x;
            const aimY = (c: CreatureRuntime) => c.y - (this.isFlying(c) ? 34 : 24);
            const muzzleX = def.pad.x + (def.facingLeft ? -26 : 26);
            const muzzleY = def.pad.y - 62;
            const dx = primary.x - muzzleX;
            const dy = aimY(primary) - muzzleY;
            const dist = Math.max(1, Math.hypot(dx, dy));
            const ux = dx / dist;
            const uy = dy / dist;
            const pierceMax = st.pierceCount || 1;
            const hits: CreatureRuntime[] = [primary];
            if (pierceMax > 1) {
              const beamLen = Math.min(rangePx * 1.15, dist + 240);
              const extras: Array<{ cr: CreatureRuntime; proj: number }> = [];
              for (const cand of this.creatures) {
                if (!cand.alive || cand === primary) continue;
                const rx = cand.x - muzzleX;
                const ry = aimY(cand) - muzzleY;
                const proj = rx * ux + ry * uy;
                if (proj < 16 || proj > beamLen) continue;
                if (Math.abs(rx * -uy + ry * ux) <= 38) extras.push({ cr: cand, proj });
              }
              extras.sort((a, b) => a.proj - b.proj);
              hits.push(...extras.slice(0, pierceMax - 1).map((x) => x.cr));
            }

            // S-386 look: AI Studio may restyle. A thin blue-white bolt from the lance tip and a small spark where it lands; no
            // screen flash. Calm motion: one plain line, no flicker and no sparks.
            const calm = this.isCalmMotion();
            const endDist = pierceMax > 1 ? Math.min(rangePx * 1.12, Math.max(dist + 95, 220)) : dist;
            const tip = { x: def.pad.x + (def.facingLeft ? -30 : 30), y: def.pad.y - 84 };
            const end = { x: muzzleX + ux * endDist, y: muzzleY + uy * endDist };
            const boltColor = def.spec === 'b' ? '#c4b5fd' : '#7dd3fc';
            this.lightningArcs.push({
              points: [tip, end],
              color: boltColor,
              coreColor: '#f0f9ff',
              width: def.spec ? 4 : 2.6 + def.level * 0.4,
              age: 0,
              life: 0.26,
            });
            if (!calm) {
              this.lightningArcs.push({
                points: this.buildJaggedArcPoints(tip.x, tip.y, end.x, end.y, 9),
                color: boltColor,
                coreColor: '#ffffff',
                width: 1.4,
                age: 0,
                life: 0.2,
              });
            }

            const baseDmg = st.dmg || 38.7;
            hits.forEach((cr, idx) => {
              if (!calm) this.spawnBurst(cr.x, aimY(cr), '#bae6fd', idx === 0 ? 6 : 3);
              this.damageCreature(cr, idx === 0 ? baseDmg : Math.round(baseDmg * 0.85), {
                armorShred: st.armorShred,
                damageType: 'electric',
                source: def.type,
                sourceDef: def,
              });
            });
            sound.sfx('zap', 60);
          }
        }
      } else if (def.type === 'spike') {
        const rangePx = (st.radius || st.range || 2.2)""")
# Hidden creatures: the wisp fades like the Cloud Ray and is plain on Easy.
rep(R, E, "      if (cr.type === 'cloudray') {\n        const targetAlpha", "      if (cr.type === 'cloudray' || cr.type === 'glyphwisp') {\n        const targetAlpha")
rep(R, E, "    if (cr.type === 'cloudray') {\n      if (!(CREATURES", "    if (cr.type === 'cloudray' || cr.type === 'glyphwisp') {\n      if (!(CREATURES")
# Sizes, shadow, walk
rep(R, E, "        : cr.type === 'gunship' || cr.type === 'vaultguardian'\n        ? 34\n", "        : cr.type === 'gunship' || cr.type === 'vaultguardian' || cr.type === 'runegolem'\n        ? 34\n        : cr.type === 'glyphwisp'\n        ? 15\n")
rep(R, E, "cr.type === 'overlord' || cr.type === 'vaultguardian'\n        ? 'rgba(15, 10, 24, 0.56)'", "cr.type === 'overlord' || cr.type === 'vaultguardian' || cr.type === 'runegolem'\n        ? 'rgba(15, 10, 24, 0.56)'")
rep(R, E, """      : cr.type === 'vaultguardian'
      ? calmLocomotion
        ? 0
        : 2.2 -""", """      : cr.type === 'glyphwisp'
      ? calmLocomotion
        ? -8
        : -8 + Math.sin(cr.animPhase * 0.7) * 2.5
      : cr.type === 'vaultguardian' || cr.type === 'runegolem'
      ? calmLocomotion
        ? 0
        : 2.2 -""")
rep(R, E, """      : cr.type === 'vaultguardian'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.42) * 0.034""", """      : cr.type === 'glyphwisp'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.6) * 0.05
      : cr.type === 'vaultguardian' || cr.type === 'runegolem'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.42) * 0.034""")
rep(R, E, "        : cr.type === 'obsidianknight' || cr.type === 'vaultguardian'\n        ? 102\n", "        : cr.type === 'obsidianknight' || cr.type === 'vaultguardian'\n        ? 102\n        : cr.type === 'runegolem'\n        ? 106\n        : cr.type === 'glyphwisp'\n        ? 54\n")
rep(R, E, "cr.type === 'riotmech' || cr.type === 'stormmech'\n      ? 60\n", "cr.type === 'riotmech' || cr.type === 'stormmech' || cr.type === 'runegolem'\n      ? 60\n")
rep(R, E, "      : cr.type === 'wisp' || cr.type === 'bat' || cr.type === 'eelstrike'", "      : cr.type === 'wisp' || cr.type === 'glyphwisp' || cr.type === 'bat' || cr.type === 'eelstrike'")
# The ring of runes
rep(R, E, "      // S-365 look: thin blue shell ring around the Skyport Overlord's body", """      // S-386 look: the Rune Golem's shell: a faint teal ring round its body with eight small rune marks. It fades out when a
      // zap breaks the shell and fades back in when the shell grows back. The marks drift round once every 16 seconds; still
      // in calm motion. No flashing. AI Studio may restyle.
      if (cfg.runeShield && (cr.runeVis ?? 1) > 0.02) {
        const vis = cr.runeVis ?? 1;
        const glint = calmLocomotion ? 0 : Math.sin((Math.max(0, Math.min(0.4, cr.runeGlint || 0)) / 0.4) * Math.PI);
        const sy = -drawH * 0.47;
        const rX = drawW * 0.5;
        const rY = drawH * 0.5;
        ctx.save();
        ctx.fillStyle = `rgba(45, 212, 191, ${(vis * (0.07 + glint * 0.07)).toFixed(3)})`;
        ctx.strokeStyle = `rgba(94, 234, 212, ${(vis * (0.62 + glint * 0.28)).toFixed(3)})`;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.ellipse(0, sy, rX, rY, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.strokeStyle = `rgba(204, 251, 241, ${(vis * (0.85 + glint * 0.15)).toFixed(3)})`;
        ctx.lineCap = 'round';
        const turn = calmLocomotion ? 0 : (this.clock * Math.PI * 2) / 16;
        for (let k = 0; k < 8; k++) {
          const a = turn + (k * Math.PI) / 4;
          const mx = Math.cos(a) * rX;
          const my = sy + Math.sin(a) * rY;
          ctx.beginPath();
          ctx.moveTo(mx, my - 5);
          ctx.lineTo(mx, my + 5);
          if (k % 2 === 0) {
            ctx.moveTo(mx, my - 5);
            ctx.lineTo(mx + 4, my - 1);
          } else {
            ctx.moveTo(mx - 4, my);
            ctx.lineTo(mx + 4, my);
          }
          ctx.stroke();
        }
        ctx.restore();
      }

      // S-365 look: thin blue shell ring around the Skyport Overlord's body""")
# Tower picture size and facing
rep(R, E, "this.buildSel === 'rail' || this.buildSel === 'harpoon' || this.buildSel === 'laser'\n", "this.buildSel === 'rail' || this.buildSel === 'harpoon' || this.buildSel === 'laser' || this.buildSel === 'arclance'\n")
rep(R, E, "def.type === 'rail' || def.type === 'harpoon' || def.type === 'laser'\n        ? 104", "def.type === 'rail' || def.type === 'harpoon' || def.type === 'laser' || def.type === 'arclance'\n        ? 104")
rep(R, E, "(def.type === 'golem' || def.type === 'rail' || def.type === 'foam'", "(def.type === 'golem' || def.type === 'rail' || def.type === 'arclance' || def.type === 'foam'")

rep(R, L, "  drone: 'World 7',\n", "  drone: 'World 7',\n  arclance: 'World 8', // S-386\n")
S = 'src/game/sprites.ts'
rep(R, S, "  | 'chrono'\n  | 'vaultguardian'\n  | 'tombswarm'\n", "  | 'chrono'\n  | 'vaultguardian'\n  | 'tombswarm'\n  | 'arclance'\n  | 'runegolem'\n  | 'glyphwisp'\n")
t = open(f'{R}/{S}', encoding='utf8').read()
url = lambda k: re.search(r"^  %s: '([^']+)'" % k, t, re.M).group(1)
tomb = re.search(r"^  tombswarm: '[^']+',.*\n", t, re.M).group(0)
rep(R, S, tomb, tomb + f"  arclance: '{url('harpoon')}', // S-386: stand-in, wants sprite_arc_lance_\n"
    f"  runegolem: '{url('vaultguardian')}', // S-386: stand-in, wants sprite_rune_golem_\n"
    f"  glyphwisp: '{url('wisp')}', // S-386: stand-in, wants sprite_glyph_wisp_\n")

T = 'src/balance/testPlans.ts'
rep(R, T, "  chrono: 'b',\n", "  chrono: 'b',\n  arclance: 'b',\n")
rep(R, T, "  tombswarm: ['chrono', 'rocket', 'mortar'],\n", "  tombswarm: ['chrono', 'rocket', 'mortar'],\n"
    "  // S-386: the Golem's card says a zap cracks its shell; the Wisp's says a ring of light.\n"
    "  runegolem: ['arclance', 'tesla', 'shocktrap'],\n  glyphwisp: ['lens', 'radar', 'tesla'],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "&& t !== 'chrono'\n", "&& t !== 'chrono' && t !== 'arclance'\n")

rep(R, 'src/data/intel.ts', "  // S-373 (Claude, W7-L1 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-386 (Claude, W7-L2 brief). New Spanish lines for the Spanish teacher review.
  runegolem: {
    id: 'runegolem',
    does: 'A slow, strong golem with a glowing shell of runes. While the shell is up, most hits do little harm.',
    beats: 'A zap cracks the shell for a moment. Then it grows back, so zap it again.',
    esDoes: 'Un gólem lento y fuerte con un caparazón de runas que brilla. Mientras el caparazón está activo, casi todos los golpes hacen poco daño.',
    esBeats: 'Una descarga eléctrica rompe el caparazón por un momento. Luego vuelve a crecer, así que dale otra descarga.',
  },
  glyphwisp: {
    id: 'glyphwisp',
    does: 'A little, pale wisp, and the fastest beast in the vault. It is hidden in the darkness.',
    beats: 'You can not hit it until it is inside a ring of light.',
    esDoes: 'Un fuego fatuo pequeño y pálido, y la bestia más rápida de la bóveda. Está escondido en la oscuridad.',
    esBeats: 'No puedes darle hasta que esté dentro de un anillo de luz.',
  },
  // S-373 (Claude, W7-L1 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', """        descEs: 'El tiempo corre más rápido para las bestias del anillo. Se oxidan y se agrietan.',
      },
    },
  },
};""", """        descEs: 'El tiempo corre más rápido para las bestias del anillo. Se oxidan y se agrietan.',
      },
    },
  },
  // S-386 (Claude). New lines for the Spanish teacher review.
  arclance: {
    nameEs: 'Lanza Eléctrica',
    descEs: 'Dispara un rayo de chispas muy lejos por el camino. El rayo es una descarga eléctrica, así que rompe un caparazón de runas. Le da a una bestia a la vez, así que apunta a la más fuerte.',
    spec: {
      a: {
        nameEs: 'Lanza Perforante',
        descEs: 'El rayo atraviesa hasta cuatro bestias en fila.',
      },
      b: {
        nameEs: 'Lanza Rompedora',
        descEs: 'Un rayo mucho más fuerte. También le quita la capa de metal a una bestia.',
      },
    },
  },
};""")
print('S-386 applied')
