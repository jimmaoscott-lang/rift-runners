"""S-437 (Claude, Dec 24): the Phase Sniper, the Vault Drake and the Vault Keeper with its Sand Form, in the game and the Lab.
Sand Form: under two thirds and under one third of its health the Keeper turns to sand for 3 seconds and follows the Sand Wraith
rule. The Phase Sniper sees hidden creatures by itself (seesHidden) and lights no ring for the others. Apply once after S-435.
The three pictures are stand-ins (Arc Lance, Lava Drake, Vault Guardian) until Mr. Scott's are banked.
Lab source: tools/power-plan/step9w7l5/patch_keeper.py and setup.mts. Usage: python3 s437_patch.py ROOT"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
def repn(path, old, new, n):
    p = f'{R}/{path}'; s = open(p, encoding='utf8').read()
    assert s.count(old) == n, (path, s.count(old), old[:80]); open(p, 'w', encoding='utf8').write(s.replace(old, new))

rep(R, L, "  | 'gammaray'\n  | 'ion';", "  | 'gammaray'\n  | 'ion'\n  | 'phasesniper';")
rep(R, L, "  | 'sandwraith'\n  | 'shadowtwin';", "  | 'sandwraith'\n  | 'shadowtwin'\n  | 'vaultdrake'\n  | 'vaultkeeper';")
rep(R, L, "  // S-420: a hit from this tower makes a creature of sand (phase) solid", "  // S-437: this tower can aim at a hidden creature anywhere in its reach. It lights no ring for other towers (the Phase Sniper).\n  seesHidden?: boolean;\n  // S-420: a hit from this tower makes a creature of sand (phase) solid")
s = open(f'{R}/{L}', encoding='utf8').read()
i = s.index("        name: 'Ion Spear',"); j = s.index("\n};\n", i)
s = s[:j] + """
  // S-437: Phase Sniper (World 7 Level 5). One slow, strong shot with a very long reach, ground or air. Its damage is true
  // damage: no coat, shield or sand takes anything off it (a Rune Golem's rune shell still cuts it). It sees hidden creatures by itself (seesHidden). Ghost Round is locked on
  // Keeper Throne (lockedSpecs) and opens in World 8. At most 3 on the field (DEFENDER_FIELD_LIMITS). The planned numbers (Power
  // Plan, locked Dec 9). The Balance Lab fights it as behavior 'rail' with true damage. Do not change without Claude.
  phasesniper: {
    id: 'phasesniper',
    name: 'Phase Sniper',
    shortName: 'Sniper',
    desc: 'It has a very long reach and takes one strong shot at a time. No coat of metal or gold can stop the shot. It can hit a beast made of sand. It can see a hidden beast with no ring of light.',
    kind: 'tower',
    cost: 220,
    up: [150, 220],
    behavior: 'rail',
    damageType: 'true',
    seesHidden: true,
    levels: [
      { dmg: 41.2, range: 14, rate: 0.55, hitsAir: true },
      { dmg: 59.4, range: 14, rate: 0.55, hitsAir: true },
      { dmg: 82.5, range: 14, rate: 0.55, hitsAir: true },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Ghost Round',
        desc: 'The shot goes on to hit three beasts in a row.',
        cost: 290,
        stats: { dmg: 88, range: 15, rate: 0.55, pierceCount: 3, hitsAir: true },
      },
      b: {
        id: 'b',
        name: 'Void Round',
        desc: 'One huge shot. It hits the keeper hard.',
        cost: 290,
        stats: { dmg: 154, range: 15, rate: 0.5, hitsAir: true },
      },
    },
  },""" + s[j:]
open(f'{R}/{L}', 'w', encoding='utf8').write(s)
rep(R, L, "  'gammaray',\n  'ion',\n];", "  'gammaray',\n  'ion',\n  'phasesniper',\n];")
rep(R, L, "  ion: 'World 8', // S-420\n", "  ion: 'World 8', // S-420\n  phasesniper: 'World 8', // S-437\n")
rep(R, L, "/** S-362: towers that start on \"strong\"", """// S-437 (Claude, W7-L5 brief; Mr. Scott, Dec 24): the Vault Keeper's Sand Form. Under each of these shares of its health it turns
// to sand for sandSeconds, once each. While it is sand it follows the Sand Wraith rule (phaseStops). The game engine and the
// Balance Lab both read this. Do not change without Claude.
export const KEEPER_RULES = {
  sandAt: [0.66, 0.33],
  sandSeconds: 3,
} as const;

/** S-362: towers that start on \"strong\"""")
i_old = "    splitsInto: { type: 'glyphwisp', count: 2 },\n  },\n};"
rep(R, L, i_old, i_old[:-3] + """  // S-437: World 7 Level 5 creatures. The Vault Drake is a flier made of sand (phase). Health 300 (planned 420, the Rule 3 fix).
  // The Vault Keeper is the World 7 boss: a thick coat, a shell (shielded, the S-255 rule) and Sand Form (KEEPER_RULES); no Golem
  // or net can hold it. Health 4,400 from the smart plans (planned 8,200; Mr. Scott said yes Dec 24). Do not change without Claude.
  vaultdrake: {
    id: 'vaultdrake',
    name: 'Vault Drake',
    hp: 300,
    speed: 1.3,
    anchor: 3,
    shards: 10,
    hit: 18,
    size: 1.2,
    flying: true,
    phase: true,
  },
  vaultkeeper: {
    id: 'vaultkeeper',
    name: 'The Vault Keeper',
    hp: 4400,
    speed: 0.42,
    anchor: 20,
    shards: 150,
    hit: 18,
    size: 1.6,
    isBoss: true,
    slowResist: 0.65,
    gravityResist: 0.95,
    armor: 0.55,
    shielded: true,
    noHold: true,
  },
};""")
rep(R, 'src/components/BattleHUD.tsx', "'gammaray', 'ion'].includes(snap.selectedDef.type)", "'gammaray', 'ion', 'phasesniper'].includes(snap.selectedDef.type)")

# ---- the Lab
SIM = 'src/balance/sim.ts'
rep(R, SIM, "  OVERLORD_RULES,\n", "  OVERLORD_RULES,\n  KEEPER_RULES,\n")
rep(R, SIM, "  chrono: 2,\n};", "  chrono: 2,\n  // S-437: Phase Sniper, at most 3 (the game reads this list too).\n  phasesniper: 3,\n};")
rep(R, SIM, "  phaseBrokenUntil: number;\n", "  phaseBrokenUntil: number;\n  /** S-437: the Vault Keeper is sand until this time (KEEPER_RULES). */\n  sandUntil?: number;\n")
rep(R, SIM, "  private canTarget(cr: CreatureRuntime): boolean {\n    if (cr.cfg.phase && this.aimingDef && phaseStops(cr.cfg, this.getDefenderDef(this.aimingDef.type)?.damageType, cr.phaseBrokenUntil > this.simClock)) return false;\n",
"""  /** S-437: is this creature sand right now? Always for a Sand Wraith or a Vault Drake; for a few seconds for the Vault Keeper. */
  private isSand(cr: CreatureRuntime): boolean {
    return Boolean(cr.cfg.phase) || (cr.sandUntil || 0) > this.simClock;
  }

  private canTarget(cr: CreatureRuntime): boolean {
    if (this.aimingDef && this.isSand(cr) && phaseStops({ phase: true }, this.getDefenderDef(this.aimingDef.type)?.damageType, cr.phaseBrokenUntil > this.simClock)) return false;
""")
rep(R, SIM, "    if ((cr.cfg as any).camoEasyVisible && this.difficulty === 'easy') return true;\n    return camoVisible", "    if ((cr.cfg as any).camoEasyVisible && this.difficulty === 'easy') return true;\n    // S-437: the Phase Sniper sees hidden creatures by itself.\n    if (this.aimingDef && (this.getDefenderDef(this.aimingDef.type) as { seesHidden?: boolean } | undefined)?.seesHidden) return true;\n    return camoVisible")
rep(R, SIM, "    if (phaseStops(cfg, dType, cr.phaseBrokenUntil > this.simClock)) return;", "    const sandNow = this.isSand(cr); // S-437\n    if (phaseStops({ phase: sandNow }, dType, cr.phaseBrokenUntil > this.simClock)) return;")
rep(R, SIM, "    if (cfg.phase && ownerCfg?.breaksPhase) {", "    if (sandNow && ownerCfg?.breaksPhase) {")
rep(R, SIM, "              if (phaseStops(cr.cfg, 'acid', cr.phaseBrokenUntil > this.simClock)) continue;", "              if (phaseStops({ phase: this.isSand(cr) }, 'acid', cr.phaseBrokenUntil > this.simClock)) continue;")
rep(R, SIM, "      } else if (cr.type === 'ironwarden') {\n", """      } else if (cr.type === 'vaultkeeper') {
        // S-437 Sand Form (as in the game): under each share in KEEPER_RULES.sandAt it turns to sand for sandSeconds.
        const k = cr.summonsUsed;
        if (k < KEEPER_RULES.sandAt.length && cr.hp / Math.max(1, cr.maxHp) < KEEPER_RULES.sandAt[k]) {
          cr.summonsUsed += 1;
          cr.sandUntil = this.simClock + KEEPER_RULES.sandSeconds;
        }
      } else if (cr.type === 'ironwarden') {
""")
T = 'src/balance/testPlans.ts'
rep(R, T, "  ion: 'b',\n", "  ion: 'b',\n  phasesniper: 'b',\n")
rep(R, T, "  shadowtwin: ['lens', 'radar', 'ion'],\n", "  shadowtwin: ['lens', 'radar', 'ion'],\n  // S-437: the Drake's card says light, the sniper and the ion beam; the boss card is not a shopping list.\n  vaultdrake: ['ion', 'prism', 'phasesniper'],\n  vaultkeeper: [],\n")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'gammaray' && t !== 'ion'\n", "t !== 'gammaray' && t !== 'ion' && t !== 'phasesniper'\n")

# ---- cards
rep(R, 'src/data/intel.ts', "  // S-420 (Claude, W7-L4 brief). New Spanish lines for the Spanish teacher review.\n", """  // S-437 (Claude, W7-L5 brief). New Spanish lines for the Spanish teacher review.
  vaultkeeper: {
    id: 'vaultkeeper',
    does: 'The oldest and strongest beast in the vault. It is huge and slow, in a thick coat of gold with a shell. No one can hold it in place. Hurt it, and it turns to sand for a moment.',
    beats: 'Light, a zap and the sniper go past the shell. When it is sand, just light or the sniper can hurt it, until the ion beam makes it solid.',
    esDoes: 'La bestia más antigua y más fuerte de la bóveda. Es enorme y lenta, con una capa gruesa de oro y un escudo. Nadie puede sujetarla. Si la hieres, se vuelve arena por un momento.',
    esBeats: 'La luz, una descarga eléctrica y el francotirador atraviesan el escudo. Cuando es arena, solo la luz o el francotirador le hacen daño, hasta que el rayo de iones la vuelve sólida.',
  },
  vaultdrake: {
    id: 'vaultdrake',
    does: 'A fast drake made of sand that can fly. Shots and blasts go right past it.',
    beats: 'Light can hurt it, and the sniper can, too. The ion beam makes it solid for a moment, and then each cannon can hit it.',
    esDoes: 'Un dragón pequeño y rápido hecho de arena que puede volar. Los disparos y las explosiones lo atraviesan sin hacerle daño.',
    esBeats: 'La luz le hace daño, y el francotirador también. El rayo de iones lo vuelve sólido por un momento, y entonces todos los cañones le dan.',
  },
  // S-420 (Claude, W7-L4 brief). New Spanish lines for the Spanish teacher review.
""")
rep(R, 'src/data/ellSpanish.ts', "  // S-420 (Claude). New lines for the Spanish teacher review.\n  ion: {", """  // S-437 (Claude). New lines for the Spanish teacher review.
  phasesniper: {
    nameEs: 'Francotirador de Fase',
    descEs: 'Tiene un alcance muy largo y hace un solo disparo fuerte a la vez. Ninguna capa de metal o de oro puede parar el disparo. Puede darle a una bestia hecha de arena. Puede ver a una bestia escondida sin un anillo de luz.',
    spec: {
      a: {
        nameEs: 'Disparo Fantasma',
        descEs: 'El disparo sigue y les da a tres bestias seguidas.',
      },
      b: {
        nameEs: 'Disparo del Vacío',
        descEs: 'Un solo disparo enorme. Le pega fuerte al guardián.',
      },
    },
  },
  // S-420 (Claude). New lines for the Spanish teacher review.
  ion: {""")

# ---- the game
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  OVERLORD_RULES,\n", "  OVERLORD_RULES,\n  KEEPER_RULES,\n")
rep(R, E, "  solidVis?: number;\n", "  solidVis?: number;\n  /** S-437: seconds of Sand Form left (the Vault Keeper). sandVis is the look, 0 (gold and stone) to 1 (sand). */\n  sandT?: number;\n  sandVis?: number;\n")
rep(R, E, "  private canTarget(cr: CreatureRuntime): boolean {\n    if (this.aimingDef && phaseStops(CREATURES[cr.type], DEFENDERS[this.aimingDef.type]?.damageType, (cr.solidT || 0) > 0)) return false;\n",
"""  // S-437: is this creature sand right now? Always for a Sand Wraith or a Vault Drake; for a few seconds for the Vault Keeper.
  private isSand(cr: CreatureRuntime): boolean {
    return Boolean(CREATURES[cr.type].phase) || (cr.sandT || 0) > 0;
  }

  private canTarget(cr: CreatureRuntime): boolean {
    if (this.aimingDef && phaseStops({ phase: this.isSand(cr) }, DEFENDERS[this.aimingDef.type]?.damageType, (cr.solidT || 0) > 0)) return false;
    // S-437: the Phase Sniper sees hidden creatures by itself. It lights no ring, so other towers still need one.
    if (this.aimingDef && DEFENDERS[this.aimingDef.type]?.seesHidden) return true;
""")
rep(R, E, "      phaseStops(cfg, dType, (cr.solidT || 0) > 0) // S-420: sand\n", "      phaseStops({ phase: this.isSand(cr) }, dType, (cr.solidT || 0) > 0) // S-420, S-437: sand\n")
rep(R, E, "    const breaksPhase = cfg.phase && opts?.sourceDef ?", "    const breaksPhase = this.isSand(cr) && opts?.sourceDef ?")
rep(R, E, "(phaseStops(CREATURES[cr.type], 'acid', (cr.solidT || 0) > 0)) continue;", "(phaseStops({ phase: this.isSand(cr) }, 'acid', (cr.solidT || 0) > 0)) continue;")
# the shell ring at most once a second, as on the Overlord
rep(R, E, "      if (cr.type === 'overlord') {\n        // S-365 and S-367 look:", "      if (cr.type === 'overlord' || cr.type === 'vaultkeeper') {\n        // S-365 and S-367 look (S-437: the Vault Keeper too):")
rep(R, E, "            ? 'THE OVERLORD FALLS!'\n", "            ? 'THE OVERLORD FALLS!'\n            : cr.type === 'vaultkeeper'\n            ? 'THE KEEPER FALLS!'\n")
rep(R, E, "          : cr.type === 'overlord' || cr.type === 'gunship'\n          ? '#93c5fd'\n", "          : cr.type === 'overlord' || cr.type === 'gunship'\n          ? '#93c5fd'\n          : cr.type === 'vaultdrake'\n          ? '#e4c38c'\n          : cr.type === 'vaultkeeper'\n          ? '#fcd34d'\n")
rep(R, E, """      if (CREATURES[cr.type].phase) {
        if ((cr.solidT || 0) > 0) cr.solidT = Math.max(0, (cr.solidT || 0) - dt);
""", """      if (CREATURES[cr.type].phase || cr.type === 'vaultkeeper') {
        // S-437: the Vault Keeper's Sand Form runs out. Its look fades to sand and back over about half a second.
        if ((cr.sandT || 0) > 0) cr.sandT = Math.max(0, (cr.sandT || 0) - dt);
        if (cr.type === 'vaultkeeper') {
          const toSand = (cr.sandT || 0) > 0 && !((cr.solidT || 0) > 0);
          cr.sandVis = Math.max(0, Math.min(1, (cr.sandVis || 0) + (toSand ? dt / 0.5 : -dt / 0.5)));
        }
        if ((cr.solidT || 0) > 0) cr.solidT = Math.max(0, (cr.solidT || 0) - dt);
""")
rep(R, E, "          if (cr.sandGrainCd <= 0 && (cr.solidVis || 0) < 0.7 &&", "          if (cr.sandGrainCd <= 0 && (cr.solidVis || 0) < 0.7 && (cr.type !== 'vaultkeeper' || (cr.sandVis || 0) > 0.3) &&")
rep(R, E, "              y: cr.y - 12 - Math.random() * 44,\n", "              y: cr.y - (cr.type === 'vaultdrake' ? 40 : 12) - Math.random() * (cr.type === 'vaultkeeper' ? 100 : 44),\n")
rep(R, E, "      if (CREATURES[cr.type].phase && !calmLocomotion && cr.sandGrains", "      if (!calmLocomotion && cr.sandGrains")
rep(R, E, "      if (CREATURES[cr.type].phase && (cr.solidVis || 0) > 0.01) {", "      if ((cr.solidVis || 0) > 0.01) {")
rep(R, E, "      } else if (cr.type === 'ashtitan') {\n        // S-279 The Ashfall Titan. Eruption", """      } else if (cr.type === 'vaultkeeper') {
        // S-437 The Vault Keeper. Sand Form: under each share of its health in KEEPER_RULES.sandAt it turns to sand for
        // sandSeconds, once each. Same rule as the Balance Lab. The look is a slow fade (sandVis), never a flash.
        const k = cr.summonsUsed;
        if (k < KEEPER_RULES.sandAt.length && cr.hp / Math.max(1, cr.maxHp) < KEEPER_RULES.sandAt[k]) {
          cr.summonsUsed += 1;
          cr.sandT = KEEPER_RULES.sandSeconds;
          this.spawnFloatingText(cr.x, cr.y - 124, 'TURNS TO SAND!', '#f5e1bc', 1.1);
        }
      } else if (cr.type === 'ashtitan') {
        // S-279 The Ashfall Titan. Eruption""")
rep(R, E, "      } else if (def.type === 'arclance') {\n        // S-386 Arc Lance:", """      } else if (def.type === 'phasesniper') {
        // S-437 Phase Sniper: one slow, strong shot at one creature, ground or air (Ghost Round: up to pierceCount in a line). The
        // same shot as the Rail Turret with true damage, so no coat, shield or sand cuts it, and it aims at hidden creatures by
        // itself (canTarget). The Balance Lab fights the same way (behavior 'rail', damageType 'true'). Change no number here
        // without Claude.
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 14) * this.RANGE_UNIT_PX;
          const primary = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) => cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode,
            true
          )[0];
          if (primary) {
            def.cd = 1 / (st.rate || 0.55);
            def.recoil = 0.6;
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
            // S-437 look: AI Studio may restyle. One thin pale blue line from the barrel to the target, gone in under 0.3 s. No flash.
            const last = hits[hits.length - 1];
            this.lightningArcs.push({
              points: [
                { x: def.pad.x + (def.facingLeft ? -32 : 32), y: def.pad.y - 88 },
                hits.length > 1
                  ? { x: muzzleX + ux * (dist + 95), y: muzzleY + uy * (dist + 95) }
                  : { x: last.x, y: aimY(last) },
              ],
              color: '#7dd3fc',
              coreColor: '#e0f2fe',
              width: def.spec === 'b' ? 3 : 1.7 + def.level * 0.2,
              age: 0,
              life: 0.26,
              style: 'phasesniper',
            });
            const baseDmg = st.dmg || 41.2;
            hits.forEach((cr, idx) => {
              this.damageCreature(cr, idx === 0 ? baseDmg : Math.round(baseDmg * 0.85), {
                damageType: 'true',
                source: def.type,
                sourceDef: def,
              });
            });
            sound.sfx('rail', 70);
          }
        }
      } else if (def.type === 'arclance') {
        // S-386 Arc Lance:""")
rep(R, E, "| 'arclance' | 'gammaray';\n  // S-242", "| 'arclance' | 'gammaray' | 'phasesniper';\n  // S-242")
rep(R, E, "      if (arc.style === 'gammaray') {\n", """      if (arc.style === 'phasesniper') {
        // S-437 look: AI Studio may restyle. A thin, straight, soft-edged pale blue line that fades out (no shadowBlur, no flash).
        const p0 = arc.points[0];
        const p1 = arc.points[arc.points.length - 1];
        ctx.save();
        ctx.shadowBlur = 0;
        ctx.lineCap = 'round';
        for (const [color, k, a] of [['#38bdf8', 3, 0.16], [arc.color, 1.3, 0.7], [arc.coreColor, 0.55, 0.9]] as const) {
          ctx.globalAlpha = alpha * a;
          ctx.strokeStyle = color;
          ctx.lineWidth = Math.max(1, arc.width * k);
          ctx.beginPath();
          ctx.moveTo(p0.x, p0.y);
          ctx.lineTo(p1.x, p1.y);
          ctx.stroke();
        }
        ctx.restore();
        continue;
      }

      if (arc.style === 'gammaray') {
""")
rep(R, E, "this.buildSel === 'gammaray' || this.buildSel === 'ion'\n", "this.buildSel === 'gammaray' || this.buildSel === 'ion' || this.buildSel === 'phasesniper'\n")
rep(R, E, "def.type === 'gammaray' || def.type === 'ion'\n        ? 104", "def.type === 'gammaray' || def.type === 'ion' || def.type === 'phasesniper'\n        ? 104")
rep(R, E, "def.type === 'ion' || def.type === 'foam'", "def.type === 'ion' || def.type === 'phasesniper' || def.type === 'foam'")
# looks: a slow fade to sand, sizes, shadows, movement. The Drake floats like the Gunship; the Keeper walks like the Overlord.
rep(R, E, "      ctx.globalAlpha = 0.62 + 0.18 * Math.sin(cr.animPhase * 1.7);\n    }\n", "      ctx.globalAlpha = 0.62 + 0.18 * Math.sin(cr.animPhase * 1.7);\n    }\n    // S-437 look: AI Studio may restyle. The Vault Keeper fades to a see-through sand look over about half a second, and back.\n    if ((cr.sandVis || 0) > 0) ctx.globalAlpha *= 1 - 0.36 * (cr.sandVis || 0);\n")
rep(R, E, "      cr.type === 'ashtitan' || cr.type === 'overlord'\n        ? 52\n", "      cr.type === 'ashtitan' || cr.type === 'overlord' || cr.type === 'vaultkeeper'\n        ? 52\n")
rep(R, E, "        : cr.type === 'gunship' || cr.type === 'vaultguardian' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'\n        ? 34\n", "        : cr.type === 'gunship' || cr.type === 'vaultguardian' || cr.type === 'runegolem' || cr.type === 'gildedbeetle'\n        ? 34\n        : cr.type === 'vaultdrake'\n        ? 26\n")
rep(R, E, "          ? 'rgba(147, 197, 253, 0.8)' // S-362: a steady pale blue ring\n", "          ? 'rgba(147, 197, 253, 0.8)' // S-362: a steady pale blue ring\n          : cr.type === 'vaultkeeper'\n          ? 'rgba(252, 211, 77, 0.8)' // S-437: a steady gold ring\n")
repn(E, "cr.type === 'gundrone' || cr.type === 'gunship'\n", "cr.type === 'gundrone' || cr.type === 'gunship' || cr.type === 'vaultdrake'\n", 3)
rep(R, E, "cr.type === 'overlord' || cr.type === 'vaultguardian' ||", "cr.type === 'overlord' || cr.type === 'vaultkeeper' || cr.type === 'vaultguardian' ||")
s = open(f'{R}/{E}', encoding='utf8').read()
n = 0
for m in re.findall(r"      : cr\.type === 'overlord'\n      \? calmLocomotion\n", s): n += 1
assert n == 2, n
s = s.replace("      : cr.type === 'overlord'\n      ? calmLocomotion\n", "      : cr.type === 'overlord' || cr.type === 'vaultkeeper'\n      ? calmLocomotion\n")
m = re.findall(r"      : cr\.type === 'gunship'\n      \? calmLocomotion\n", s); assert len(m) == 2, len(m)
s = s.replace("      : cr.type === 'gunship'\n      ? calmLocomotion\n", "      : cr.type === 'gunship' || cr.type === 'vaultdrake'\n      ? calmLocomotion\n")
open(f'{R}/{E}', 'w', encoding='utf8').write(s)
rep(R, E, "        : cr.type === 'ashtitan' || cr.type === 'overlord'\n        ? 150\n        : cr.type === 'gunship'\n        ? 82\n", "        : cr.type === 'ashtitan' || cr.type === 'overlord'\n        ? 150\n        : cr.type === 'vaultkeeper'\n        ? 156\n        : cr.type === 'gunship'\n        ? 82\n        : cr.type === 'vaultdrake'\n        ? 80\n")
SP = 'src/game/sprites.ts'
t = open(f'{R}/{SP}', encoding='utf8').read()
rep(R, SP, "  | 'sandwraith'\n  | 'shadowtwin'\n", "  | 'sandwraith'\n  | 'shadowtwin'\n  | 'phasesniper'\n  | 'vaultdrake'\n  | 'vaultkeeper'\n")
g = re.search(r"^  shadowtwin: '.*\n", t, re.M).group(0)
pic = lambda k: re.search(r"^  %s: '([^']+)'" % k, t, re.M).group(1)
rep(R, SP, g, g + f"  // S-437 stand-ins until Mr. Scott's three pictures are in: point each one at its own file then.\n  phasesniper: '{pic('arclance')}', // S-437 stand-in for sprite_phase_sniper_\n  vaultdrake: '{pic('lavadrake')}', // S-437 stand-in for sprite_vault_drake_\n  vaultkeeper: '{pic('vaultguardian')}', // S-437 stand-in for sprite_vault_keeper_\n")
print('S-437 applied')
