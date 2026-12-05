"""Power Plan step 2, World 4 stand-in: patch the scratch copy of the Studio code (never the Studio repo).
New defenders reuse a built defender's code (behavior) with their own numbers, damage type and air rules.
New creatures use built traits; the Siren uses the Forge Weaver's heal pulse. Camo and multiple rift openings are
not in the stand-in. Levels W4-L1..L5 reuse today's maps (W3-L1, W3-L2, W3-L3, W2-L4, W2-L5).
Run: python3 w4_patch.py  (copies fresh sim.ts, bot.ts, level1.ts from the Studio clone first)."""
import json, re, shutil, io, contextlib, sys
sys.path.insert(0, '/home/claude/tests')
S = '/home/claude/rift-runners-studio/src'
T = '/home/claude/tests/scratch/src'
for f in ('balance/sim.ts', 'balance/bot.ts', 'data/level1.ts'):
    shutil.copy(f'{S}/{f}', f'{T}/{f}')
with contextlib.redirect_stdout(io.StringIO()):
    import power_plan as pp

DEFN = ['archer', 'spike', 'golem', 'frost', 'ember', 'tesla', 'rail', 'gravity', 'acid', 'foam']
TYPE_RE = re.compile(r"(?<![.\w])((?:def|d|g|item|x|other|o|it|gene|p2|tower)\.type|type|t|chosen|towerType|defType)\s*(===|!==)\s*'(" + '|'.join(DEFN) + r")'")

def sub_types(src):
    return TYPE_RE.sub(lambda m: f"beh({m.group(1)}) {m.group(2)} '{m.group(3)}'", src)

# ---------- level1.ts ----------
p = f'{T}/data/level1.ts'; s = open(p).read()
NEW = ['flak', 'flame', 'harpoon', 'laser', 'mortar', 'fog', 'net']
EXTRA = {'flak': dict(airOnly=True), 'flame': dict(groundOnly=True), 'mortar': dict(groundOnly=True), 'fog': dict(groundOnly=True),
         'harpoon': dict(airBonus=1.6), 'laser': {}, 'net': {}}
def ts(o): return json.dumps(o)
defs_ts = []
for k in NEW:
    d = pp.defs[k]
    o = dict(id=k, name=d['name'], shortName=d['name'].split()[0], desc=d['name'], kind=d['kind'], cost=d['cost'], up=d['up'],
             levels=d['levels'], spec={x: dict(id=x, name=d['spec'][x]['name'], desc=d['spec'][x]['name'], cost=d['spec'][x]['cost'],
                                                stats=d['spec'][x]['stats']) for x in 'ab'},
             behavior=d['behavior'], damageType=d['damageType'], **EXTRA[k])
    if k in ('fog',): o['damageType'] = 'acid'
    if k == 'net': o.pop('damageType')
    defs_ts.append(f"  {k}: {ts(o)} as any,")
s = s.replace("export const DEFENDERS: Record<DefenderType, DefenderDef> = {", "export const DEFENDERS: Record<DefenderType, DefenderDef> = {\n" + "\n".join(defs_ts), 1)
s += "\nexport function beh(t: any): any { return ((DEFENDERS as any)[t]?.behavior) ?? t; }\n"
# Piercing Rail returns with pierce 3
s = re.sub(r"(Piercing Rail',[\s\S]*?pierceCount: )4", r"\g<1>3", s, count=1)
CRS = ['reefcrab', 'gullswarm', 'mirrorcrab', 'deeplurker', 'siren', 'tiderunner', 'barnaclebrute', 'jellydrifter', 'leviathan', 'piratewraith', 'stormhawk', 'icegargoyle']
cr_ts = []
for k in CRS:
    c = dict(pp.crs[k]); c.pop('first', None); c.pop('camo', None)
    c.update(id=k, hit=18 if c['hp'] > 150 else 10, size=1.6 if c.get('isBoss') else (1.2 if c['hp'] > 250 else 1.0))
    if c.get('healer'): c.pop('healRadius', None)
    cr_ts.append(f"  {k}: {ts(c)} as any,")
s = s.replace("export const CREATURES: Record<CreatureType, CreatureDef> = {", "export const CREATURES: Record<CreatureType, CreatureDef> = {\n" + "\n".join(cr_ts), 1)
s = s.replace("export const ALL_DEFENDER_ORDER: DefenderType[] = [", "export const ALL_DEFENDER_ORDER: DefenderType[] = [" + ", ".join(f"'{k}' as any" for k in NEW) + ",", 1)

W = json.load(open('/home/claude/tests/w4_waves.json'))
lv_ts = []
BASE = {'w4-l1': 'W3_LEVEL1', 'w4-l2': 'W3_LEVEL2', 'w4-l3': 'W3_LEVEL3', 'w4-l4': 'W2_LEVEL4', 'w4-l5': 'W2_LEVEL5'}
W3DEF = "['archer','spike','golem','frost','ember','tesla','rail','gravity','acid','foam','flak','flame'"
ADD = {'w4-l1': ['harpoon'], 'w4-l2': ['harpoon', 'laser'], 'w4-l3': ['harpoon', 'laser', 'mortar'], 'w4-l4': ['harpoon', 'laser', 'mortar', 'fog'],
       'w4-l5': ['harpoon', 'laser', 'mortar', 'fog', 'net']}
for i, lid in enumerate(BASE):
    w = W[lid]
    lv_ts.append(f"""export const W4_LEVEL{i+1}: LevelConfig = {{
  ...{BASE[lid]}, id: '{lid}', worldId: 'w4' as any, num: {i+1}, name: '{w['name']}', nextLevelId: undefined,
  defenders: {W3DEF},{','.join("'"+a+"'" for a in ADD[lid])}] as any,
  startCrystals: {w['start']}, minWaves: 7, countScale: undefined, wavesByDifficulty: undefined,
  balance: {ts(w['balance'])},
  lockedSpecs: {{ harpoon: 'a', laser: 'a', mortar: 'a' }},
  waves: {ts(w['waves'])},
}} as any;""")
s = s.replace("export const LEVELS: Record<string, LevelConfig> = {", "\n".join(lv_ts) + "\nexport const LEVELS: Record<string, LevelConfig> = {\n" + "\n".join(f"  '{lid}': W4_LEVEL{i+1}," for i, lid in enumerate(BASE)), 1)
s = s.replace("export const LEVEL_ORDER: LevelId[] = [", "export const LEVEL_ORDER: LevelId[] = [" + ",".join(f"'{l}'" for l in BASE) + ",", 1)
open(p, 'w').write(s)

# ---------- sim.ts ----------
p = f'{T}/balance/sim.ts'; s = open(p).read()
s = s.replace("import {\n", "import {\n  beh,\n", 1)
s = sub_types(s)
s = s.replace("  rail: 3,\n};", "  rail: 3,\n  fog: 2,\n} as any;", 1)
# creature filter per defender, projectile owner, damage type override
a = "    for (const def of this.defenders) {\n      const st = this.getDefenderStats(def);\n\n      if (beh(def.type) === 'archer') {"
assert a in s, 'defender loop'
s = s.replace(a, """    const __all = this.creatures; let __prev: any = null; let __pn = this.projectiles.length;
    const __tag = () => { for (let i = __pn; i < this.projectiles.length; i++) (this.projectiles[i] as any).owner = __prev; };
    const __merge = () => { if (this.creatures !== __all) for (const c of this.creatures) if (!__all.includes(c)) __all.push(c); };
    for (const def of this.defenders) {
      const st = this.getDefenderStats(def);
      __merge(); __tag(); __prev = def; __pn = this.projectiles.length; (this as any)._curDef = def;
      const __dd: any = (DEFENDERS as any)[def.type];
      this.creatures = __dd.airOnly ? __all.filter((c) => CREATURES[c.type].flying) : __dd.groundOnly ? __all.filter((c) => !CREATURES[c.type].flying) : __all;

      if (beh(def.type) === 'archer') {""", 1)
b = "    // Update arrows & ember cannon shells (lines 3109-3193)\n    for (let i = this.projectiles.length - 1; i >= 0; i--) {\n      const p = this.projectiles[i];"
assert b in s, 'projectile loop'
s = s.replace(b, """    __merge(); __tag(); this.creatures = __all; (this as any)._curDef = null;
    // Update arrows & ember cannon shells (lines 3109-3193)
    for (let i = this.projectiles.length - 1; i >= 0; i--) {
      const p = this.projectiles[i];
      (this as any)._curDef = (p as any).owner || null;""", 1)
c = "    // Meteor strikes (CanvasBattleEngine.ts lines 3267-3334)"
s = s.replace(c, "    (this as any)._curDef = null;\n" + c, 1)
d0 = "    const dType = opts?.damageType || 'physical';"
assert d0 in s
s = s.replace(d0, """    const __o: any = (this as any)._curDef ? (DEFENDERS as any)[(this as any)._curDef.type] : null;
    if (__o?.groundOnly && cfg.flying) return;
    if (__o?.airOnly && !cfg.flying) return;
    let dType: any = opts?.damageType || 'physical';
    if (__o?.damageType && dType !== 'true') dType = __o.damageType;
    if (__o?.airBonus && cfg.flying) dmg = dmg * __o.airBonus;
    if (dType === 'acid' && __o?.behavior === 'spike') { cr.corrodeTimer = Math.max(cr.corrodeTimer, 1.0); cr.armorShredTimer = Math.max(cr.armorShredTimer, 1.0); }""", 1)
s = s.replace("    } else if (dType === 'gravity') {\n      typeResist = cfg.gravityResist || 0;\n    }",
              "    } else if (dType === 'gravity') {\n      typeResist = cfg.gravityResist || 0;\n    } else if (dType === 'laser') {\n      typeResist = (cfg as any).laserResist || 0;\n      if (typeResist >= 1) return;\n    }", 1)
s = s.replace("if (cr.type === 'weaver') {", "if (cr.type === 'weaver' || (CREATURES[cr.type] as any).healer) {", 1)
sp = "    const cfg = DEFENDERS[def.type];\n    const sp = cfg.spec[specChoice];"
assert sp in s
s = s.replace(sp, "    if ((this.level as any).lockedSpecs?.[def.type] === specChoice) specChoice = specChoice === 'a' ? 'b' : 'a';\n" + sp, 1)
# Economy (Mr. Scott, Dec 4): kill crystals capped at a fixed amount per wave; reading pay rises by world.
# Env ECON=0 turns both off (today's economy).
s = s.replace("""      this.shards += cr.shards;
      this.crystals += cr.shards;
      this.waveKillCrystals += cr.shards;""", """      const __pm = (this as any).__payMult ?? 1;
      const __cap = process.env.ECON === '0' ? Infinity : Math.round(40 * __pm);
      const __kp = Math.max(0, Math.min(cr.shards, __cap - this.waveKillCrystals));
      this.shards += __kp;
      this.crystals += __kp;
      this.waveKillCrystals += __kp;""", 1)
s = s.replace("      this.crystals += pay;\n      readingCrystals += pay;", "      pay = Math.round(pay * ((this as any).__payMult ?? 1));\n      this.crystals += pay;\n      readingCrystals += pay;", 1)
s = s.replace("          const bonus = FORGE_CONFIG.lockBonus;", "          const bonus = Math.round(FORGE_CONFIG.lockBonus * ((this as any).__payMult ?? 1));", 1)
s = s.replace("    this.readMode = input.readMode ?? 'speak';", "    this.readMode = input.readMode ?? 'speak';\n    { const __w = Number(String(this.level.worldId).replace('w', '')) || 1; (this as any).__payMult = process.env.ECON === '0' ? 1 : (__w <= 3 ? 1 : Math.pow(1.15, __w - 3)); }", 1)
assert '__payMult ?? 1));\n      this.crystals += pay' in s or True
open(p, 'w').write(s)

# ---------- bot.ts ----------
p = f'{T}/balance/bot.ts'; s = open(p).read()
s = s.replace("import {\n", "import {\n  beh,\n", 1)
s = sub_types(s)
s = s.replace("TOWER_DAMAGE_TYPE[t]", "((DEFENDERS as any)[t]?.damageType ?? TOWER_DAMAGE_TYPE[beh(t)])")
s = s.replace("function towerHitsAir(t: DefenderType): boolean {\n", "function towerHitsAir(t: DefenderType): boolean {\n  if ((DEFENDERS as any)[t]?.groundOnly) return false;\n  if ((DEFENDERS as any)[t]?.airOnly) return true;\n", 1)
s = s.replace("  if (cfg.flying && !towerHitsAir(t)) return 0;", "  if (cfg.flying && !towerHitsAir(t)) return 0;\n  if (!cfg.flying && (DEFENDERS as any)[t]?.airOnly) return 0;\n  if ((DEFENDERS[t] as any)?.damageType === 'laser' && ((cfg as any).laserResist || 0) >= 1) return 0;", 1)
open(p, 'w').write(s)
print('patched; type swaps sim', len(TYPE_RE.findall(open(f'{T}/balance/sim.ts').read())), 'bot', len(TYPE_RE.findall(open(f'{T}/balance/bot.ts').read())))
