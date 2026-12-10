# S-152 and S-152B prewrite (the game engine). Usage: python3 -I s152_engine.py STUDIO_ROOT PART   (A then B)
import sys, re
p = sys.argv[1] + '/src/game/CanvasBattleEngine.ts'; s = open(p).read(); PART = sys.argv[2]
def rep(part, a, b, n=1):
    global s
    if part != PART: return
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)

# 1. imports
rep("B", "  specOpensLabel,\n", "  specOpensLabel,\n  FROSTFANG_RULES,\n")
# 2. runtime fields (optional, so no creation site changes)
rep("B", "  kills: number;\n  supportCount: number;\n}\n\ninterface CreatureRuntime {",
    "  kills: number;\n  supportCount: number;\n  /** S-152B Frost Breath: seconds this tower stays frozen (it does nothing while frozen). */\n  frozenTimer?: number;\n}\n\ninterface CreatureRuntime {")
rep("B", "  foamSourceDef?: DefenderRuntime | null;\n}\n",
    "  foamSourceDef?: DefenderRuntime | null;\n  /** S-152B Frost Ward: seconds of ice shell left (adds armor; any fire hit melts it). */\n  frostWard?: number;\n  /** S-152B Frostfang Wyrm: seconds left on the ground after a Frost Breath swoop. */\n  swoopTimer?: number;\n  /** S-152B Frostfang Wyrm: torn wing, on the ground for good. */\n  landed?: boolean;\n}\n")
rep("A", "  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak';", "  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame';")
# 3. isFlying helper + every runtime flying test goes through it
if PART == 'A':
    s, n1 = re.subn(r"!!CREATURES\[(\w+(?:\.\w+)?)\.type\]\.flying", r"this.isFlying(\1)", s)
    s, n2 = re.subn(r"CREATURES\[(\w+(?:\.\w+)?)\.type\]\.flying", r"this.isFlying(\1)", s)
    assert (n1, n2) == (1, 15), (n1, n2)
rep("A", "  private sortTargetsByPriority(\n",
    "  // S-152: is this creature in the air right now? Use this at EVERY place that asks whether a creature flies\n  // (aim, splash, traps, golems), never CREATURES[type].flying, so a creature that lands is treated as landed.\n  private isFlying(cr: CreatureRuntime): boolean {\n    return !!CREATURES[cr.type].flying;\n  }\n\n  private sortTargetsByPriority(\n")
rep("A", "          const cfg = CREATURES[cr.type];\n          if (cfg.flying && !st.hitsAir) continue;",
    "          const cfg = CREATURES[cr.type];\n          if (this.isFlying(cr) && !st.hitsAir) continue;")
if PART == 'A': print('left .flying:', [l.strip()[:90] for l in s.split(chr(10)) if '.flying' in l])
rep("B", "  private isFlying(cr: CreatureRuntime): boolean {\n    return !!CREATURES[cr.type].flying;\n  }",
    "  // S-152B: the Frostfang Wyrm is on the ground during a swoop and after its wing is torn.\n  private isFlying(cr: CreatureRuntime): boolean {\n    return !!CREATURES[cr.type].flying && !cr.landed && !((cr.swoopTimer || 0) > 0);\n  }")
# 4. damage: ward armor, fire melts the ward
rep("B", "    const shieldArmor = cr.shieldTimer > 0 ? 0.25 : 0;",
    "    // S-152B: a Frost Ward counts like a shield (the two do not stack).\n    const shieldArmor = cr.shieldTimer > 0 || (cr.frostWard || 0) > 0 ? FROSTFANG_RULES.wardArmor : 0;")
rep("B", "    if (dType === 'fire') {\n      cr.burnTimer = Math.max(cr.burnTimer, 2.0);\n    }",
    "    if (dType === 'fire') {\n      // S-152B: any fire hit melts a Frost Ward (this hit was still cut by it; the next is not).\n      if ((cr.frostWard || 0) > 0) {\n        cr.frostWard = 0;\n        // S-152B look: AI Studio may restyle\n        this.spawnFloatingText(cr.x, cr.y - 62, 'WARD MELTED!', '#fb923c', 0.9);\n      }\n      cr.burnTimer = Math.max(cr.burnTimer, 2.0);\n    }")
# 5. timers
rep("B", "      if (cr.shieldTimer > 0) {\n        cr.shieldTimer = Math.max(0, cr.shieldTimer - dt);\n      }",
    "      if ((cr.frostWard || 0) > 0) cr.frostWard = Math.max(0, (cr.frostWard || 0) - dt);\n      if ((cr.swoopTimer || 0) > 0) cr.swoopTimer = Math.max(0, (cr.swoopTimer || 0) - dt);\n      if (cr.shieldTimer > 0) {\n        cr.shieldTimer = Math.max(0, cr.shieldTimer - dt);\n      }")
# 6. abilities
ABIL = r"""      } else if (crCfg.frostWard) {
        // S-152B Frost Witch: Frost Ward on up to 3 nearby creatures (the boss first, then the toughest).
        // She cannot ward herself or another Witch.
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = FROSTFANG_RULES.wardEvery;
          const auraR = FROSTFANG_RULES.wardRange * this.RANGE_UNIT_PX;
          const allies = this.creatures
            .filter(
              (a) =>
                a.alive &&
                a !== cr &&
                !CREATURES[a.type].frostWard &&
                Math.hypot(a.x - cr.x, a.y - cr.y) <= auraR
            )
            .sort(
              (a, b) =>
                (CREATURES[b.type].isBoss ? 1 : 0) - (CREATURES[a.type].isBoss ? 1 : 0) || b.maxHp - a.maxHp
            )
            .slice(0, FROSTFANG_RULES.wardCount);
          for (const ally of allies) {
            ally.frostWard = Math.max(ally.frostWard || 0, FROSTFANG_RULES.wardSeconds);
          }
          if (allies.length > 0) {
            // S-152B look: AI Studio may restyle
            this.rings.push({
              x: cr.x,
              y: cr.y - 20,
              r0: 10,
              r1: auraR * 0.7,
              color: '#7dd3fc',
              lineWidth: 3,
              age: 0,
              life: 0.45,
              fillAlpha: 0.06,
            });
          }
        }
      } else if (cr.type === 'frostwyrm') {
        // S-152B The Frostfang Wyrm. Frost Breath: freezes the closest tower in reach (not traps) and swoops to the
        // ground. Torn wing: under 3/4 health it lands for good. Witch call: at 2/3 and 1/3 health, 2 Frost Witches.
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          const reach = FROSTFANG_RULES.breathRange * this.RANGE_UNIT_PX;
          let best: DefenderRuntime | null = null;
          let bestD = Infinity;
          for (const d of this.defenders) {
            if (d.type === 'spike' || (d.frozenTimer || 0) > 0) continue;
            const dd = Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y);
            if (dd <= reach && dd < bestD) {
              bestD = dd;
              best = d;
            }
          }
          if (best) {
            best.frozenTimer = FROSTFANG_RULES.breathFreeze;
            cr.abilityCd = FROSTFANG_RULES.breathEvery;
            cr.swoopTimer = FROSTFANG_RULES.swoopSeconds;
            // S-152B look: AI Studio may restyle
            this.rings.push({
              x: best.pad.x,
              y: best.pad.y - 30,
              r0: 8,
              r1: 46,
              color: '#bae6fd',
              lineWidth: 4,
              age: 0,
              life: 0.5,
              fillAlpha: 0.18,
            });
            this.spawnFloatingText(cr.x, cr.y - 96, 'FROST BREATH!', '#7dd3fc', 1.2);
            this.spawnFloatingText(best.pad.x, best.pad.y - 84, 'FROZEN', '#bae6fd', 1.0);
            sound.sfx('frost', 120);
          }
        }
        const frac = cr.hp / Math.max(1, cr.maxHp);
        if (!cr.landed && frac < FROSTFANG_RULES.landAt) {
          cr.landed = true;
          // S-152B look: AI Studio may restyle
          this.shakeTimer = Math.max(this.shakeTimer, 0.3);
          this.shakeStrength = Math.max(this.shakeStrength, 7);
          this.spawnBurst(cr.x, cr.y - 10, '#bae6fd', 16);
          this.spawnFloatingText(cr.x, cr.y - 110, 'TORN WING! IT IS ON THE GROUND', '#fbbf24', 1.2);
        }
        const calls = FROSTFANG_RULES.callCount;
        if (
          (cr.summonsUsed === 0 && frac < FROSTFANG_RULES.callAt[0]) ||
          (cr.summonsUsed === calls && frac < FROSTFANG_RULES.callAt[1])
        ) {
          cr.summonsUsed += calls;
          for (let k = 0; k < calls; k++) {
            this.spawnCreature('frostwitch', FROSTFANG_RULES.callHp, Math.max(0.01, cr.s - 0.02), k === 0 ? -18 : 18);
          }
          // S-152B look: AI Studio may restyle
          this.spawnFloatingText(cr.x, cr.y - 124, 'WITCH CALL!', '#c4b5fd', 1.1);
        }
      } else if (cr.type === 'ironwarden') {
        // The Iron Warden boss: periodic Iron Aegis warhammer slam shields nearby escorts & spawns Cinder Imps
"""
rep("B", "      } else if (cr.type === 'ironwarden') {\n        // The Iron Warden boss: periodic Iron Aegis warhammer slam shields nearby escorts & spawns Cinder Imps\n", ABIL)
# 7. frozen towers do nothing
rep("B", "      if (def.recoil > 0) def.recoil = Math.max(0, def.recoil - dt * 2.6);\n\n      const st = this.getDefenderStats(def);\n",
    "      if (def.recoil > 0) def.recoil = Math.max(0, def.recoil - dt * 2.6);\n\n      // S-152B Frost Breath: a frozen tower does nothing until it thaws.\n      if ((def.frozenTimer || 0) > 0) {\n        def.frozenTimer = Math.max(0, (def.frozenTimer || 0) - dt);\n        continue;\n      }\n\n      const st = this.getDefenderStats(def);\n")
# 8. flame tower: fire, impact, draw
FIRE = r"""      } else if (def.type === 'flame') {
        // S-152 Flamethrower: ground only. Each shot hits its target and every ground creature within its splash.
        // The timing and the hit rule match the Balance Lab (a cannon shot with a short flight); the stream of
        // fire is only how it is drawn.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 4.2) * this.RANGE_UNIT_PX;
          const inRange = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) =>
                cr.alive &&
                !this.isFlying(cr) &&
                this.canTarget(cr) &&
                Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode
          );
          const target = inRange[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 3.0);
            def.recoil = 0.3;
            def.facingLeft = target.x < def.pad.x;
            this.projectiles.push({
              kind: 'flame',
              sourceDef: def,
              sx: def.pad.x,
              sy: def.pad.y - 58,
              x: def.pad.x,
              y: def.pad.y - 58,
              tx: target.x,
              ty: target.y - 16,
              target,
              progress: 0,
              duration: Math.max(
                0.28,
                Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)
              ),
              arcHeight: 0,
              dmg: st.dmg || 12,
              splashRadius: (st.splash || 2.0) * this.RANGE_UNIT_PX,
              color: def.spec === 'b' ? '#60a5fa' : '#fb923c',
            });
            sound.sfx('cannonFire', 260);
          }
        }
"""
rep("A", "      } else if (def.type === 'acid') {\n        def.cd -= dt * rateBoost;", FIRE + "      } else if (def.type === 'acid') {\n        def.cd -= dt * rateBoost;")
rep("A", "p.kind === 'ember' || p.kind === 'acid' || p.kind === 'foam' ? 14 : p.kind === 'flak' ? 34 : 22);",
    "p.kind === 'ember' || p.kind === 'acid' || p.kind === 'foam' || p.kind === 'flame' ? 14 : p.kind === 'flak' ? 34 : 22);")
HIT = r"""        } else if (p.kind === 'flame') {
          // S-152: the fire lands. Ground creatures within the splash take fire damage; fliers take none.
          const r = p.splashRadius || 0;
          // S-152 look: AI Studio may restyle
          if (!this.isCalmMotion()) this.spawnBurst(p.tx, p.ty, p.color, 4);
          for (const cr of this.creatures) {
            if (!cr.alive || this.isFlying(cr)) continue;
            if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
              this.damageCreature(cr, p.dmg, { damageType: 'fire', source: 'flame', sourceDef: p.sourceDef });
            }
          }
        } else if (p.kind === 'acid') {
          const shredSec = p.armorShred || 2.5;
          if (p.splashRadius) {
            this.rings.push({"""
rep("A", "        } else if (p.kind === 'acid') {\n          const shredSec = p.armorShred || 2.5;\n          if (p.splashRadius) {\n            this.rings.push({", HIT)
DRAW = r"""      if (p.kind === 'flame') {
        // S-152 look: AI Studio may restyle (a short stream of fire from the nozzle to where the shot is now)
        ctx.save();
        ctx.lineCap = 'round';
        ctx.globalAlpha = 0.85;
        ctx.strokeStyle = p.color;
        ctx.lineWidth = 9;
        ctx.beginPath();
        ctx.moveTo(p.sx, p.sy);
        ctx.lineTo(p.x, p.y);
        ctx.stroke();
        ctx.strokeStyle = '#fef08a';
        ctx.lineWidth = 3.5;
        ctx.beginPath();
        ctx.moveTo(p.sx, p.sy);
        ctx.lineTo(p.x, p.y);
        ctx.stroke();
        ctx.restore();
        continue;
      }

      if (p.kind === 'flak') {
        // S-144 look: AI Studio may restyle (small bright shell)"""
rep("A", "      if (p.kind === 'flak') {\n        // S-144 look: AI Studio may restyle (small bright shell)", DRAW)
# 9. the boss group comes only in the Final Wave
rep("B", "    for (const grp of waveDef.groups) {\n      const startAt = grp.delay !== undefined ? Math.max(0.6, grp.delay) : t;",
    "    for (const grp of waveDef.groups) {\n      // S-152B: a finalOnly group (the Frostfang Wyrm) comes only in the Final Wave.\n      if (grp.finalOnly && !this.finalWave) continue;\n      const startAt = grp.delay !== undefined ? Math.max(0.6, grp.delay) : t;")
# 10. boss fall title
rep("B", "const bossTitle = cr.type === 'ironwarden' ? 'IRON WARDEN FALLS!' : 'THORNKING FALLS!';",
    "const bossTitle =\n          cr.type === 'ironwarden'\n            ? 'IRON WARDEN FALLS!'\n            : cr.type === 'frostwyrm'\n            ? 'THE WYRM FALLS!'\n            : 'THORNKING FALLS!';")
# 11. tower heights and the look of wards and frozen towers
rep("A", "this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak'",
    "this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak' || this.buildSel === 'flame'")
rep("A", "def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak'\n",
    "def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak' || def.type === 'flame'\n")
rep("B", "    items.sort((a, b) => a.y - b.y);\n    for (const it of items) {\n      it.draw();\n    }\n  }\n",
    """    items.sort((a, b) => a.y - b.y);
    for (const it of items) {
      it.draw();
    }

    // S-152B look: AI Studio may restyle (ice ring on a warded creature, ice shell on a frozen tower)
    for (const cr of this.creatures) {
      if (!cr.alive || !((cr.frostWard || 0) > 0)) continue;
      ctx.save();
      ctx.strokeStyle = 'rgba(125, 211, 252, 0.9)';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.ellipse(cr.x, cr.y - 22, 20 * CREATURES[cr.type].size, 26 * CREATURES[cr.type].size, 0, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }
    for (const def of this.defenders) {
      if (!((def.frozenTimer || 0) > 0)) continue;
      ctx.save();
      ctx.fillStyle = 'rgba(186, 230, 253, 0.35)';
      ctx.strokeStyle = 'rgba(125, 211, 252, 0.95)';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.ellipse(def.pad.x, def.pad.y - 40, 30, 50, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    }
  }
""")
open(p, 'w').write(s); print('engine patched')
