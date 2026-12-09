# usage: firstwave.py ROOT 'w7-l1:airship=3[,type=n]'  adds S98_FIRST_WAVE (creature held back until wave n)
import sys,re
root,spec=sys.argv[1:3]
p=f'{root}/src/balance/planned/plannedLevels.ts'; s=open(p).read()
lvl,rest=spec.split(':')
facs=', '.join(f"{k}: {v}" for k,v in (kv.split('=') for kv in rest.split(',')))
anchor="function applyS98WaveFixes("
add=f"""// Fix round 4 (Dec 8, 2026): a creature listed here first appears in this wave number (1-based) on that level;
// its groups in earlier waves are left out. W7-L1: without the Chrono Tower, the Wave 1 and 2 Airships leaked.
const S98_FIRST_WAVE: Partial<
  Record<PlannedW5ToW8LevelId, Record<string, number>>
> = {{
  '{lvl}': {{ {facs} }},
}};

"""
assert s.count(anchor)==1; s=s.replace(anchor, add+anchor)
old="""  const factors = S98_WAVE_COUNT_FACTORS[levelId];
  if (!factors) return waves;
  return waves.map((wave) => ({
    ...wave,
    groups: wave.groups.map((g) => {"""
new="""  const factors = S98_WAVE_COUNT_FACTORS[levelId] ?? {};
  const firstWave = S98_FIRST_WAVE[levelId] ?? {};
  if (!S98_WAVE_COUNT_FACTORS[levelId] && !S98_FIRST_WAVE[levelId]) return waves;
  return waves.map((wave, waveIdx) => ({
    ...wave,
    groups: wave.groups.filter((g) => waveIdx + 1 >= (firstWave[String(g.type)] ?? 1)).map((g) => {"""
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s); print('ok')
