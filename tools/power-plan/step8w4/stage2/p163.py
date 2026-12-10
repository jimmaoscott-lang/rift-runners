# S-163 (stage 2, Dec 10): World 4 rules, the Harpoon Gun (fliers first, pin), the Reef Crab and the Gull Swarm,
# the robot's air-bonus fix, and the Test 82 Lab leftovers (Harpoon in the Air and Damage lists, Reef Crab and Gull
# Swarm Intel, a warning for any creature with no Intel entry). Usage: python3 -I p163.py STUDIO_ROOT
import re, sys

R = sys.argv[1]


def edit(rel, pairs):
    p = f'{R}/{rel}'
    t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        n = t.count(a)
        assert n == 1, (rel, a[:110], n)
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)


# ------------------------------------------------------------------ level1.ts
edit('src/data/level1.ts', [
    ("  | 'flak'\n  | 'flame';\n\nexport interface DefenderDef {",
     "  | 'flak'\n  | 'flame'\n  | 'harpoon';\n\nexport interface DefenderDef {"),
    ("  // S-152: Flamethrower. groundOnly: aims at and damages creatures on the ground only (its splash too).\n  groundOnly?: boolean;\n",
     "  // S-152: Flamethrower. groundOnly: aims at and damages creatures on the ground only (its splash too).\n  groundOnly?: boolean;\n"
     "  // S-163: Harpoon Gun. Damage times airBonus against a creature in the air (the Balance Lab reads it too).\n  airBonus?: number;\n"),
    # Firestorm: the burn was never built in the game or the Lab; the text says what it does.
    ("        name: 'Firestorm',\n        desc: 'A wider fire that keeps burning. Opens in World 4.',",
     "        name: 'Firestorm',\n        desc: 'A wider blast of fire that hits harder.',"),
    ("""        name: 'Blue Flame',
        desc: 'A hotter, narrower flame that hits harder.',
        cost: 185,
        stats: { dmg: 37.8, range: 4.4, rate: 3.2, splash: 1.6 },
      },
    },
  },
};
""", """        name: 'Blue Flame',
        desc: 'A hotter, narrower flame that hits harder.',
        cost: 185,
        stats: { dmg: 37.8, range: 4.4, rate: 3.2, splash: 1.6 },
      },
    },
  },
  // S-163: Harpoon Gun (World 4). Numbers from the Balance Lab's planned data (Power Plan, locked Dec 9).
  // Its job (W4-L1 brief, Mr. Scott Dec 10): it aims at fliers first, hits fliers 1.6 times as hard, and a hit pins a
  // flier (not a boss) in place (HARPOON_RULES). Anchor Harpoon pierces armor. Chain Harpoon opens in World 5.
  // Do not change without Claude.
  harpoon: {
    id: 'harpoon',
    name: 'Harpoon Gun',
    shortName: 'Harpoon',
    desc: 'Long range. Spears fliers first and pins them in place for a moment.',
    kind: 'tower',
    cost: 130,
    up: [90, 135],
    behavior: 'rail',
    damageType: 'arrow',
    airBonus: 1.6,
    levels: [
      { dmg: 15.9, range: 10.5, rate: 0.9 },
      { dmg: 22.9, range: 10.5, rate: 0.9 },
      { dmg: 31.9, range: 10.5, rate: 0.9 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Chain Harpoon',
        desc: 'Hits up to 3 in a line.',
        cost: 195,
        stats: { dmg: 36.2, range: 11.0, rate: 0.9, pierceCount: 3 },
      },
      b: {
        id: 'b',
        name: 'Anchor Harpoon',
        desc: 'A heavy harpoon that punches through armor.',
        cost: 195,
        stats: { dmg: 60.8, range: 11.0, rate: 0.72, armorPierce: true },
      },
    },
  },
};

// S-163 (Claude, W4-L1 brief, Mr. Scott Dec 10): the Harpoon Gun's pin. A Harpoon hit holds a flier (never a boss) in
// place for pinSeconds; the same creature can be pinned again pinCooldown seconds after the pin starts. The game
// engine and the Balance Lab both read these. Do not change without Claude.
export const HARPOON_RULES = {
  pinSeconds: 1.5,
  pinCooldown: 4,
} as const;
"""),
    ("  flak: 'World 4',\n  flame: 'World 4',\n};", "  flak: 'World 4',\n  flame: 'World 4',\n  harpoon: 'World 5',\n};"),
    ("  'flak',\n  'flame',\n];\n\nexport const CREATURES", "  'flak',\n  'flame',\n  'harpoon',\n];\n\nexport const CREATURES"),
    ("""    slowResist: 0.6,
    gravityResist: 0.95,
    armor: 0.4,
  },
};
""", """    slowResist: 0.6,
    gravityResist: 0.95,
    armor: 0.4,
  },
  // S-163: World 4 creatures, the planned numbers (Power Plan, locked Dec 9). Do not change without Claude.
  reefcrab: {
    id: 'reefcrab',
    name: 'Reef Crab',
    hp: 300,
    speed: 0.95,
    anchor: 3,
    shards: 7,
    hit: 18,
    size: 1.2,
    armor: 0.5,
    fireResist: 0.3,
  },
  gullswarm: {
    id: 'gullswarm',
    name: 'Gull Swarm',
    hp: 40,
    speed: 2.6,
    anchor: 1,
    shards: 1,
    hit: 10,
    size: 1.0,
    flying: true,
  },
};
"""),
    ("  defenders: [...W3_LEVEL6.defenders],\n  lockedSpecs: { ...W3_LEVEL6.lockedSpecs },\n  realWords: W4_L1_REAL_WORDS,",
     "  // S-163: the Harpoon Gun joins. World 4 rules: Storm Flak and Firestorm open; Chain Harpoon opens in World 5.\n"
     "  defenders: [...W3_LEVEL6.defenders, 'harpoon'],\n  lockedSpecs: { harpoon: 'a' },\n  realWords: W4_L1_REAL_WORDS,"),
])
# CreatureType union: add after the last member
p = f'{R}/src/data/level1.ts'
t = open(p, encoding='utf-8').read()
m = re.search(r"export type CreatureType =\n(?:  \| '[a-z]+'\n)*  \| '([a-z]+)';", t)
assert m, 'CreatureType'
last = m.group(1)
t = t.replace(m.group(0), m.group(0)[:-1] + "\n  | 'reefcrab'\n  | 'gullswarm';", 1)
open(p, 'w', encoding='utf-8').write(t)

# ------------------------------------------------------------------ sprites.ts (banked art, Studio e11ea87)
p = f'{R}/src/game/sprites.ts'
t = open(p, encoding='utf-8').read()
assert t.count("  | 'flame'\n") == 1
t = t.replace("  | 'flame'\n", "  | 'flame'\n  | 'harpoon'\n", 1)
assert t.count("  | 'frostwyrm'\n") == 1
t = t.replace("  | 'frostwyrm'\n", "  | 'frostwyrm'\n  | 'reefcrab'\n  | 'gullswarm'\n", 1)
a = "  frostwyrm: '/src/assets/images/sprite_frostfang_wyrm_boss_1796913510250.jpg',\n"
assert t.count(a) == 1
t = t.replace(a, a + "  reefcrab: '/src/assets/images/sprite_reef_crab_1796921121809.jpg',\n  gullswarm: '/src/assets/images/sprite_gull_swarm_1796921123206.jpg',\n")
m = re.search(r"  flame: '/src/assets/images/[^']+',\n", t)
assert m, 'flame sprite'
t = t.replace(m.group(0), m.group(0) + "  harpoon: '/src/assets/images/sprite_harpoon_gun_1796921119202.jpg',\n", 1)
open(p, 'w', encoding='utf-8').write(t)

# ------------------------------------------------------------------ CanvasBattleEngine.ts
E = 'src/game/CanvasBattleEngine.ts'
edit(E, [
    ("interface CreatureRuntime {\n  id: string;\n",
     "interface CreatureRuntime {\n  id: string;\n  // S-163: Harpoon pin. pinTimer = seconds left held in place; pinCd = seconds until it can be pinned again.\n"
     "  pinTimer?: number;\n  pinCd?: number;\n  pinBy?: DefenderRuntime | null;\n"),
    ("      if (cr.freezeImmuneTimer > 0) {\n        cr.freezeImmuneTimer = Math.max(0, cr.freezeImmuneTimer - dt);\n      }\n",
     "      if (cr.freezeImmuneTimer > 0) {\n        cr.freezeImmuneTimer = Math.max(0, cr.freezeImmuneTimer - dt);\n      }\n"
     "      // S-163: Harpoon pin timers (a landed or grounded flier drops the pin).\n"
     "      if ((cr.pinCd || 0) > 0) cr.pinCd = Math.max(0, (cr.pinCd || 0) - dt);\n"
     "      if ((cr.pinTimer || 0) > 0) {\n"
     "        cr.pinTimer = this.isFlying(cr) ? Math.max(0, (cr.pinTimer || 0) - dt) : 0;\n"
     "        if (cr.pinTimer > 0 && cr.pinBy && !this.isCalmMotion()) {\n"
     "          // S-163 look: AI Studio may restyle (the harpoon line holding the flier)\n"
     "          this.lightningArcs.push({\n"
     "            points: [\n"
     "              { x: cr.pinBy.pad.x, y: cr.pinBy.pad.y - 58 },\n"
     "              { x: cr.x, y: cr.y - 34 },\n"
     "            ],\n"
     "            color: '#d6b98c',\n"
     "            coreColor: '#f5e6c8',\n"
     "            width: 2.2,\n"
     "            age: 0,\n"
     "            life: 0.05,\n"
     "          });\n"
     "        }\n"
     "      }\n"),
    ("      cr.s += cr.speed * cr.slowMult * dashMult * pathUnitFactor * dt;\n",
     "      // S-163: a pinned flier holds still.\n"
     "      if (!((cr.pinTimer || 0) > 0)) cr.s += cr.speed * cr.slowMult * dashMult * pathUnitFactor * dt;\n"),
    # Overcharge Beam pierces armor from World 4 (Dec 5 decision; the Lab's World 4 numbers assume it)
    ("""              this.damageCreature(target, hitDmg, {
                damageType: 'electric',
                source: def.type,
                sourceDef: def,
              });
              sound.sfx('zap', 60);""", """              this.damageCreature(target, hitDmg, {
                damageType: 'electric',
                source: def.type,
                sourceDef: def,
                // S-163: World 4 rule. The Overcharge Beam punches through armor from World 4 on.
                armorPierce: this.worldNum() >= 4,
              });
              sound.sfx('zap', 60);"""),
    # lock bonus pays the world reading scale (World 4: x1.15)
    ("    const bonusAmount = fresh.length * FORGE_CONFIG.lockBonus;\n",
     "    // S-163: World 4 rule. Reading pay (and the lock bonus) rises 15% a world from World 4.\n"
     "    const bonusAmount = fresh.length * Math.round(FORGE_CONFIG.lockBonus * readingPayScale(this.level));\n"),
    # Harpoon firing branch, before the Rail branch
    ("      } else if (def.type === 'rail') {\n        def.cd -= dt * rateBoost;\n",
     """      } else if (def.type === 'harpoon') {
        // S-163 Harpoon Gun: one spear (Chain Harpoon: up to 3 in a line). Fliers in range come first, then the
        // usual target order. A flier takes airBonus times the damage, and a hit pins a flier (not a boss) for
        // HARPOON_RULES.pinSeconds, once every pinCooldown seconds per creature. Arrow damage; Anchor Harpoon pierces
        // armor. The Balance Lab fights the same way (behavior 'rail' plus the pin).
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 10.5) * this.RANGE_UNIT_PX;
          const sorted = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) =>
                cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode,
            true
          );
          const inRange = [...sorted.filter((cr) => this.isFlying(cr)), ...sorted.filter((cr) => !this.isFlying(cr))];
          const primary = inRange[0] || null;
          if (primary) {
            def.cd = 1 / (st.rate || 0.9);
            def.recoil = 0.6;
            def.facingLeft = primary.x < def.pad.x;
            const muzzleX = def.pad.x + (def.facingLeft ? -24 : 24);
            const muzzleY = def.pad.y - 58;
            const ty = primary.y - (this.isFlying(primary) ? 34 : 24);
            const dx = primary.x - muzzleX;
            const dy = ty - muzzleY;
            const dist = Math.max(1, Math.hypot(dx, dy));
            const ux = dx / dist;
            const uy = dy / dist;
            const pierceMax = st.pierceCount || 1;
            const hitTargets: CreatureRuntime[] = [primary];
            if (pierceMax > 1) {
              const lineLen = Math.min(rangePx * 1.15, dist + 240);
              const extras: Array<{ cr: CreatureRuntime; proj: number }> = [];
              for (const cand of this.creatures) {
                if (!cand.alive || cand === primary) continue;
                const cy = cand.y - (this.isFlying(cand) ? 34 : 24);
                const rx = cand.x - muzzleX;
                const ry = cy - muzzleY;
                const proj = rx * ux + ry * uy;
                if (proj < 16 || proj > lineLen) continue;
                if (Math.abs(rx * -uy + ry * ux) <= 38) extras.push({ cr: cand, proj });
              }
              extras.sort((a, b) => a.proj - b.proj);
              for (const ex of extras) {
                if (hitTargets.length >= pierceMax) break;
                hitTargets.push(ex.cr);
              }
            }
            // S-163 look: AI Studio may restyle (the spear and its line)
            this.lightningArcs.push({
              points: [
                { x: muzzleX, y: muzzleY },
                { x: primary.x, y: ty },
              ],
              color: '#d6b98c',
              coreColor: '#f8fafc',
              width: def.spec === 'b' ? 4.6 : 3.4,
              age: 0,
              life: 0.22,
            });
            const baseDmg = st.dmg || 15.9;
            const airBonus = DEFENDERS.harpoon.airBonus || 1;
            hitTargets.forEach((cr, idx) => {
              const flying = this.isFlying(cr);
              const hitDmg = (idx === 0 ? baseDmg : Math.round(baseDmg * 0.85)) * (flying ? airBonus : 1);
              this.damageCreature(cr, hitDmg, {
                armorPierce: Boolean(st.armorPierce),
                damageType: 'arrow',
                source: def.type,
                sourceDef: def,
              });
              if (cr.alive && flying && !CREATURES[cr.type].isBoss && !((cr.pinCd || 0) > 0)) {
                cr.pinTimer = HARPOON_RULES.pinSeconds;
                cr.pinCd = HARPOON_RULES.pinCooldown;
                cr.pinBy = def;
                this.recordSupportEffect(cr, def.type, def);
              }
              this.spawnBurst(cr.x, cr.y - (flying ? 34 : 24), '#e7d3a8', 6);
            });
            sound.sfx('arrow', 50);
          }
        }
      } else if (def.type === 'rail') {
        def.cd -= dt * rateBoost;
"""),
    # drawn heights
    ("        : cr.type === 'stormhawk'\n        ? 60\n",
     "        : cr.type === 'stormhawk'\n        ? 60\n        : cr.type === 'reefcrab'\n        ? 98\n        : cr.type === 'gullswarm'\n        ? 64\n"),
    ("            : this.buildSel === 'rail'\n            ? 104\n",
     "            : this.buildSel === 'rail' || this.buildSel === 'harpoon'\n            ? 104\n"),
    ("        : def.type === 'rail'\n        ? 104\n        : def.type === 'tesla'\n        ? 108\n",
     "        : def.type === 'rail' || def.type === 'harpoon'\n        ? 104\n        : def.type === 'tesla'\n        ? 108\n"),
])
# engine imports: HARPOON_RULES (level1) and readingPayScale (battleOrders); a worldNum helper
p = f'{R}/{E}'
t = open(p, encoding='utf-8').read()
m = re.search(r"import \{([^}]*)\} from '\.\./data/level1';", t)
assert m, 'level1 import'
names = m.group(1)
assert 'FROSTFANG_RULES' in names
t = t.replace(m.group(0), m.group(0).replace('FROSTFANG_RULES', 'FROSTFANG_RULES,\n  HARPOON_RULES', 1), 1)
assert t.count("import { DEFENDER_FIELD_LIMITS, TRAIL_MIN_PROGRESS, waveKillCapForWorld } from '../balance/sim';") == 1
t = t.replace("import { DEFENDER_FIELD_LIMITS, TRAIL_MIN_PROGRESS, waveKillCapForWorld } from '../balance/sim';",
              "import { DEFENDER_FIELD_LIMITS, TRAIL_MIN_PROGRESS, waveKillCapForWorld } from '../balance/sim';\n"
              "import { readingPayScale } from '../data/battleOrders';", 1)
a = "  private isFlying(cr: CreatureRuntime): boolean {"
assert t.count(a) == 1
t = t.replace(a, "  // S-163: the level's world number (World 4 rules switch on from 4).\n"
                 "  private worldNum(): number {\n    return Number(String(this.level.worldId).replace('w', '')) || 1;\n  }\n\n" + a, 1)
open(p, 'w', encoding='utf-8').write(t)

# ------------------------------------------------------------------ RuneForgePanel: word pay x readingPayScale (World 4 rule)
edit('src/components/RuneForgePanel.tsx', [
    ("""      if (effRevealed) return FORGE_CONFIG.shown;
      const base =
        cur.kind === 'rune'
          ? FORGE_CONFIG.rune
          : mode === 'speak'
          ? FORGE_CONFIG.speak
          : FORGE_CONFIG.real;
      if (effTries > 0 || effHelp) {
        const refBase = cur.kind === 'rune' ? FORGE_CONFIG.rune : FORGE_CONFIG.real;
        const share =
          settings.difficulty === 'expert' && effTries === 1 && !effHelp
            ? FORGE_CONFIG.expertSecondShare
            : FORGE_CONFIG.helpShare;
        return Math.round(refBase * share);
      }
      return base;
    },
    [cur.kind, revealed, settings.difficulty, tries, usedHelp]""", """      if (effRevealed) return FORGE_CONFIG.shown;
      // S-163: World 4 rule. Reading pay rises 15% a world from World 4 (1 in Worlds 1 to 3), like the Balance Lab.
      const scale = readingPayScale(level);
      if (effRevealed) return Math.round(FORGE_CONFIG.shown * scale);
      const base =
        cur.kind === 'rune'
          ? FORGE_CONFIG.rune
          : mode === 'speak'
          ? FORGE_CONFIG.speak
          : FORGE_CONFIG.real;
      if (effTries > 0 || effHelp) {
        const refBase = cur.kind === 'rune' ? FORGE_CONFIG.rune : FORGE_CONFIG.real;
        const share =
          settings.difficulty === 'expert' && effTries === 1 && !effHelp
            ? FORGE_CONFIG.expertSecondShare
            : FORGE_CONFIG.helpShare;
        return Math.round(Math.round(refBase * share) * scale);
      }
      return Math.round(base * scale);
    },
    [cur.kind, level, revealed, settings.difficulty, tries, usedHelp]"""),
])
p = f'{R}/src/components/RuneForgePanel.tsx'
t = open(p, encoding='utf-8').read()
assert "readingPayScale" not in t.split('const calcPayout')[0]
for a, b in [("                ? `Rune (+${FORGE_CONFIG.rune})`\n",
              "                ? `Rune (+${Math.round(FORGE_CONFIG.rune * readingPayScale(level))})`\n"),
             ("      if (effRevealed) return FORGE_CONFIG.shown;\n      // S-163",
              "      // S-163")]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
a = "import { getWordGloss } from '../data/ellSpanish';\n"
assert t.count(a) == 1
t = t.replace(a, "import { readingPayScale } from '../data/battleOrders';\n" + a, 1)
open(p, 'w', encoding='utf-8').write(t)

# App: the lock bonus flash shows the same amount the engine pays
edit('src/App.tsx', [
    ("  const flashLockBonus = useCallback((patterns: PatternKey[]) => {\n",
     "  // S-163: payScale = the level's reading pay scale (World 4 rule), so the flash shows what the engine pays.\n"
     "  const flashLockBonus = useCallback((patterns: PatternKey[], payScale = 1) => {\n"),
    ("      amount: patterns.length * FORGE_CONFIG.lockBonus,\n",
     "      amount: patterns.length * Math.round(FORGE_CONFIG.lockBonus * payScale),\n"),
    ("        flashLockBonus(newlyLocked.map((lk) => lk.vowel));\n",
     "        flashLockBonus(newlyLocked.map((lk) => lk.vowel), readingPayScale(activeLevel));\n"),
    ("  nextBattleOrder,\n} from './data/battleOrders';\n",
     "  nextBattleOrder,\n  readingPayScale,\n} from './data/battleOrders';\n"),
])

# ------------------------------------------------------------------ BattleHUD target buttons
edit('src/components/BattleHUD.tsx', [
    ("{['archer', 'lens', 'ember', 'tesla', 'rail', 'acid', 'foam', 'flak', 'flame'].includes(snap.selectedDef.type) && (",
     "{['archer', 'lens', 'ember', 'tesla', 'rail', 'acid', 'foam', 'flak', 'flame', 'harpoon'].includes(snap.selectedDef.type) && ("),
])

# ------------------------------------------------------------------ intel.ts (English and Spanish)
edit('src/data/intel.ts', [
    ("""    esBeats:
      'Baja en picada cuando lanza su aliento, así que las torres de tierra tienen su turno. Hiérela y cae al suelo, donde todas las torres pueden golpearla.',
  },
};""", """    esBeats:
      'Baja en picada cuando lanza su aliento, así que las torres de tierra tienen su turno. Hiérela y cae al suelo, donde todas las torres pueden golpearla.',
  },
  // S-163 (Claude, W4-L1 brief). New Spanish lines for the Spanish teacher review.
  reefcrab: {
    id: 'reefcrab',
    does: 'A slow sea beast with a shell like stone. Fire and arrows bounce off it.',
    beats: 'Acid melts the shell. The Rail Turret and the Overcharge Beam punch right through it.',
    esDoes: 'Una bestia marina lenta con un caparazón como de piedra. El fuego y las flechas rebotan.',
    esBeats: 'El ácido derrite el caparazón. La Rail Turret y el Overcharge Beam lo atraviesan.',
  },
  gullswarm: {
    id: 'gullswarm',
    does: 'A fast flock of rift gulls. Each gull is small, but they come in big numbers.',
    beats: 'Flak breaks the flock. The Harpoon Gun spears fliers first.',
    esDoes: 'Una bandada rápida de gaviotas del rift. Cada gaviota es pequeña, pero llegan muchas.',
    esBeats: 'El Flak rompe la bandada. El Harpoon Gun ataca primero a los voladores.',
  },
};"""),
])

# ------------------------------------------------------------------ ellSpanish.ts: Spanish tower text
edit('src/data/ellSpanish.ts', [
    ("""        nameEs: 'Tormenta de Fuego',
        descEs: 'Un fuego más amplio que sigue ardiendo. Se abre en el Mundo 4.',""",
     """        nameEs: 'Tormenta de Fuego',
        descEs: 'Una ráfaga de fuego más amplia que golpea más fuerte.',"""),
    ("""      b: {
        nameEs: 'Llama Azul',
        descEs: 'Una llama más caliente y angosta que golpea más fuerte.',
      },
    },
  },
};""", """      b: {
        nameEs: 'Llama Azul',
        descEs: 'Una llama más caliente y angosta que golpea más fuerte.',
      },
    },
  },
  // S-163 (Claude, Dec 10). New lines for the Spanish teacher review.
  harpoon: {
    nameEs: 'Cañón Arpón',
    descEs: 'Largo alcance. Ataca primero a los voladores y los sujeta en su lugar por un momento.',
    spec: {
      a: {
        nameEs: 'Arpón de Cadena',
        descEs: 'Golpea hasta 3 en línea.',
      },
      b: {
        nameEs: 'Arpón Ancla',
        descEs: 'Un arpón pesado que atraviesa la armadura.',
      },
    },
  },
};"""),
])

# ------------------------------------------------------------------ Balance Lab: sim.ts (pin, fliers first, World 4 rules), bot.ts (air bonus)
edit('src/balance/sim.ts', [
    ("    if (ownerCfg?.airOnly && !isFlying) return;\n",
     "    if (ownerCfg?.airOnly && !isFlying) return;\n"
     "    // S-163: the Harpoon pins a flier (never a boss) in place, once every pinCooldown seconds per creature.\n"
     "    if (ownerCfg?.id === 'harpoon' && isFlying && !cfg.isBoss && !((cr as any).pinNext > this.simClock)) {\n"
     "      (cr as any).pinnedUntil = this.simClock + HARPOON_RULES.pinSeconds;\n"
     "      (cr as any).pinNext = this.simClock + HARPOON_RULES.pinCooldown;\n"
     "      this.recordSupport('harpoon', cr);\n"
     "    }\n"),
    ("      cr.s += cr.speed * cr.slowMult * dashMult * PATH_UNIT_FACTOR * dt;\n",
     "      // S-163: a pinned flier holds still.\n"
     "      if (!((cr as any).pinnedUntil > this.simClock)) cr.s += cr.speed * cr.slowMult * dashMult * PATH_UNIT_FACTOR * dt;\n"),
    ("""          const primary = inRange[0] || null;
          if (primary) {
            def.cd = 1 / (st.rate || 0.72);""", """          // S-163: the Harpoon aims at fliers in range first.
          if (def.type === 'harpoon') {
            const fl = inRange.filter((c) => this.isCreatureFlying(c));
            if (fl.length) inRange.splice(0, inRange.length, ...fl, ...inRange.filter((c) => !this.isCreatureFlying(c)));
          }
          const primary = inRange[0] || null;
          if (primary) {
            def.cd = 1 / (st.rate || 0.72);"""),
    ("    this.powerPlanRules = Boolean(input.powerPlanRules);\n",
     "    // S-163: World 4 rules. A real World 4+ level runs the Power Plan's rules (reading pay x1.15 a world, Overcharge\n"
     "    // pierces armor, the rest as planned), so the Lab plays it the way the game now does. Worlds 1 to 3 unchanged.\n"
     "    this.powerPlanRules = Boolean(input.powerPlanRules) || (Number(String(level.worldId).replace('w', '')) || 1) >= 4;\n"),
])
p = f'{R}/src/balance/sim.ts'
t = open(p, encoding='utf-8').read()
m = re.search(r"import \{([^}]*)\} from '\.\./data/level1';", t)
assert m and 'FROSTFANG_RULES' in m.group(1), 'sim level1 import'
t = t.replace(m.group(0), m.group(0).replace('FROSTFANG_RULES', 'FROSTFANG_RULES,\n  HARPOON_RULES', 1), 1)
open(p, 'w', encoding='utf-8').write(t)

edit('src/balance/bot.ts', [
    ("  let mult = Math.max(0.22, armorFactor * typeFactor);\n  if (activePowerPlanCtx && dType === 'frost' && cfg.frostWeak) {\n",
     "  let mult = Math.max(0.22, armorFactor * typeFactor);\n"
     "  // S-163: count a tower's air bonus against fliers (before this the robot never tried the Harpoon).\n"
     "  if (cfg.flying && (def as any)?.airBonus) mult *= (def as any).airBonus;\n"
     "  if (activePowerPlanCtx && dType === 'frost' && cfg.frostWeak) {\n"),
])

# ------------------------------------------------------------------ testPlans.ts: lists, Intel, missing-Intel warning, default spec
edit('src/balance/testPlans.ts', [
    ("  flak: 'b',\n  flame: 'b',\n};", "  flak: 'b',\n  flame: 'b',\n  harpoon: 'b',\n};"),
    ("const AIR: readonly DefenderType[] = ['archer', 'ember', 'tesla', 'rail', 'flak'];\nconst DMG: readonly DefenderType[] = ['rail', 'tesla', 'ember', 'flame', 'acid', 'flak', 'archer'];",
     "// S-163: the Harpoon Gun joins both lists.\n"
     "const AIR: readonly DefenderType[] = ['archer', 'ember', 'tesla', 'rail', 'flak', 'harpoon'];\n"
     "const DMG: readonly DefenderType[] = ['rail', 'tesla', 'ember', 'flame', 'acid', 'flak', 'harpoon', 'archer'];"),
    ("  frostwitch: ['flame', 'ember'],\n  frostwyrm: [],\n};",
     "  frostwitch: ['flame', 'ember'],\n  frostwyrm: [],\n  reefcrab: ['acid', 'rail', 'tesla'],\n  gullswarm: ['flak', 'harpoon', 'tesla'],\n};\n\n"
     "/** S-163: creatures in a level's waves (every difficulty) that have no INTEL entry. The Lab warns about them. */\n"
     "export function missingIntel(levelId: LevelId): CreatureType[] {\n"
     "  const L = LEVELS[levelId];\n"
     "  if (!L) return [];\n"
     "  const lists = [L.waves, ...Object.values(L.wavesByDifficulty || {})];\n"
     "  const seen = new Set<CreatureType>();\n"
     "  for (const ws of lists) for (const w of ws || []) for (const g of w.groups) seen.add(g.type);\n"
     "  return [...seen].filter((c) => !(c in INTEL));\n"
     "}"),
    ("    const recomputeAlarms = (includeUnused: boolean): string[] => {\n      const alarms: string[] = [];\n",
     "    const recomputeAlarms = (includeUnused: boolean): string[] => {\n      const alarms: string[] = [];\n"
     "      // S-163: a creature with no INTEL entry makes the Intel cards and Counter plans skip it.\n"
     "      for (const c of missingIntel(levelId)) {\n"
     "        alarms.push(`WARNING no Intel entry: ${CREATURES[c]?.name ?? c} (Intel cards plan skips it)`);\n"
     "      }\n"),
])
p = f'{R}/src/balance/testPlans.ts'
t = open(p, encoding='utf-8').read()
if 'CREATURES' not in re.search(r"import \{([^}]*)\} from '\.\./data/level1';", t).group(1):
    m = re.search(r"import \{([^}]*)\} from '\.\./data/level1';", t)
    t = t.replace(m.group(0), m.group(0).replace('{', '{\n  CREATURES,', 1), 1)
open(p, 'w', encoding='utf-8').write(t)

# ------------------------------------------------------------------ Power Plan keeps the planned Harpoon (tower order and numbers as locked)
edit('src/balance/planned/plannedLevels.ts', [
    ("// the Flamethrower the second (S-152).\nexport const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter((t) => t !== 'flak' && t !== 'flame');",
     "// the Flamethrower the second (S-152), the Harpoon Gun the third (S-163).\n"
     "export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(\n"
     "  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon'\n);"),
])
print('S-163 applied')
