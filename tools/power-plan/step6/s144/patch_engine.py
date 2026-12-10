import sys
root = sys.argv[1]
p = root + '/src/game/CanvasBattleEngine.ts'; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]; s = s.replace(a, b)

rep("  kind: 'arrow' | 'ember' | 'acid' | 'foam';\n  sourceDef?: DefenderRuntime;",
    "  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak';\n  sourceDef?: DefenderRuntime;")

# 1. Locked specialty cannot be bought (reward rule)
rep("""    } else if (!def.spec && specChoice) {
      const sp = cfg.spec[specChoice];
      if (this.crystals < sp.cost) {""", """    } else if (!def.spec && specChoice) {
      const sp = cfg.spec[specChoice];
      // S-144 reward rule: a locked specialty (for example Storm Flak in World 3) cannot be bought here.
      const opens = specOpensLabel(this.level, def.type, specChoice);
      if (opens) {
        this.callbacks.onToast(`${sp.name}: ${opens}.`);
        sound.sfx('soft');
        return;
      }
      if (this.crystals < sp.cost) {""")

# 2. Flak firing branch, placed right before the acid branch in the defender loop
rep("""            // Fiery muzzle flash blast & smoke kickback
            this.spawnExplosion(def.pad.x, def.pad.y - 58, 28, 'fire', { shake: 0, light: true });
            this.spawnBurst(def.pad.x, def.pad.y - 56, '#fbbf24', 8);
            sound.sfx('cannonFire', 60);
          }
        }
      } else if (def.type === 'acid') {""", """            // Fiery muzzle flash blast & smoke kickback
            this.spawnExplosion(def.pad.x, def.pad.y - 58, 28, 'fire', { shake: 0, light: true });
            this.spawnBurst(def.pad.x, def.pad.y - 56, '#fbbf24', 8);
            sound.sfx('cannonFire', 60);
          }
        }
      } else if (def.type === 'flak') {
        // S-144 Flak Cannon: aims at flying creatures only. Splash (base and Storm Flak) hurts fliers only.
        // Seeker Flak has no splash: one heavy shell at one flier.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 10) * this.RANGE_UNIT_PX;
          const inRange = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) =>
                cr.alive &&
                !!CREATURES[cr.type].flying &&
                this.canTarget(cr) &&
                Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode
          );
          const target = inRange[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 0.9);
            def.recoil = 0.6;
            def.facingLeft = target.x < def.pad.x;
            this.projectiles.push({
              kind: 'flak',
              sourceDef: def,
              sx: def.pad.x,
              sy: def.pad.y - 60,
              x: def.pad.x,
              y: def.pad.y - 60,
              tx: target.x,
              ty: target.y - 34,
              target,
              progress: 0,
              duration: Math.max(0.2, Math.min(0.45, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 900)),
              arcHeight: 24,
              dmg: st.dmg || 16,
              splashRadius: st.splash ? st.splash * this.RANGE_UNIT_PX : 0,
              color: def.spec === 'b' ? '#fde68a' : '#e2e8f0',
            });
            // S-144 look: AI Studio may restyle
            this.spawnBurst(def.pad.x, def.pad.y - 60, '#e2e8f0', 6);
            sound.sfx('cannonFire', 45);
          }
        }
      } else if (def.type === 'acid') {""")

# 3. Landing: flak before acid in the projectile update
rep("""          sound.sfx('explosion', 55);
        } else if (p.kind === 'acid') {
          const shredSec = p.armorShred || 2.5;""", """          sound.sfx('explosion', 55);
        } else if (p.kind === 'flak') {
          // S-144: flak bursts in the air. Only flying creatures take damage (splash and Seeker shell alike).
          const r = p.splashRadius || 0;
          // S-144 look: AI Studio may restyle
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: 6,
            r1: r > 0 ? r : 22,
            color: p.color,
            lineWidth: 4,
            age: 0,
            life: 0.3,
          });
          if (!this.isCalmMotion()) this.spawnBurst(p.tx, p.ty, '#cbd5e1', r > 0 ? 10 : 5);
          if (r > 0) {
            for (const cr of this.creatures) {
              if (!cr.alive || !CREATURES[cr.type].flying) continue;
              if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
                this.damageCreature(cr, p.dmg, { damageType: 'physical', source: 'flak', sourceDef: p.sourceDef });
              }
            }
          } else if (p.target.alive && CREATURES[p.target.type].flying) {
            this.damageCreature(p.target, p.dmg, { damageType: 'physical', source: 'flak', sourceDef: p.sourceDef });
          }
          sound.sfx('explosion', 35);
        } else if (p.kind === 'acid') {
          const shredSec = p.armorShred || 2.5;""")

# 4. Flak shell drawing: before the acid drawing
rep("""      if (p.kind === 'acid') {
        ctx.save();
        ctx.translate(p.x, p.y);

        // Bright green glowing acid aura""", """      if (p.kind === 'flak') {
        // S-144 look: AI Studio may restyle (small bright shell)
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.fillStyle = p.color;
        ctx.strokeStyle = '#334155';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(0, 0, 5.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.restore();
        continue;
      }

      if (p.kind === 'acid') {
        ctx.save();
        ctx.translate(p.x, p.y);

        // Bright green glowing acid aura""")

# 5. Sprite height: flak like the cannons (ghost preview and placed tower)
rep("""            : this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam'
            ? 104""", """            : this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak'
            ? 104""")
rep("""        : def.type === 'ember' || def.type === 'acid' || def.type === 'foam'
        ? 104""", """        : def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak'
        ? 104""")
open(p, 'w').write(s)
print('ok')
